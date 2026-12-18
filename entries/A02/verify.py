"""Verify a self-contained release using only Python 3.11 or later."""
from pathlib import Path, PurePosixPath
import ast, hashlib, json, re, sys, posixpath
from urllib.parse import unquote,urlsplit
BASE=Path(__file__).resolve().parent
def need(ok,label):
    if not ok:raise ValueError(label)
def inspect_record(manifest,files,get):
    def read(n):return get(n).decode('utf-8-sig')
    def payload(n):return json.loads(read(n))
    def link(doc,target):
        u=urlsplit(target)
        if u.scheme in ('https','http'):return
        need(not u.scheme and not u.netloc and not u.path.startswith('/'),target)
        if not u.path:return
        path=posixpath.normpath(posixpath.join(posixpath.dirname(doc),unquote(u.path)))
        need('..' not in PurePosixPath(path).parts and (path in files or any(k.startswith(path+'/') for k in files)), doc+' -> '+target)
    index=payload('ENTRY.json')
    need(set(manifest)|{'SHA256SUMS.json'}==files,'Unexpected or missing files')
    need(len(files)==len(set(n.lower() for n in files)),'Case collision')
    need({'README.md','ENTRY.json','CITATION.cff','LICENSE','LICENSES/MIT.txt','LICENSES/CC-BY-4.0.txt','REPRODUCE.md','RIGHTS.md','PROVENANCE.json','THIRD_PARTY.md','REFERENCES.md','REVIEW.md',index['id']+'.pdf','verify.py'}<=files,'Missing publication component')
    gid = 'CRY-01-' + index['id']
    need(index['global_id'] == gid and index['collection_id'] == 'CRY-01', 'Identifier')
    need(read('README.md').startswith('# '+gid+' '), 'Title identifier')
    need(index['collection'] == 'Cryptography, Volume I', 'Volume')
    need(index['version'] == '1.0.0' and gid in read('CITATION.cff'), 'Citation')
    need(index['source_sha256'] == manifest[index['primary']], 'Primary evidence hash')
    need(index['statement'] and index['references'],'Claim or sources missing')
    need('CC-BY-4.0' in read('CITATION.cff') and 'MIT' in read('CITATION.cff'),'CFF')
    links=0
    for n,h in manifest.items():
        need(n.isascii() and '..' not in PurePosixPath(n).parts and not n.startswith('/'),n)
        content=get(n)
        need(hashlib.sha256(content).hexdigest()==h,n)
        if n.endswith('.py'):ast.parse(content,filename=n)
        if n.endswith('.json'):json.loads(content)
        if n.endswith('.md'):
            for url in re.findall(r'\]\(([^)\n]+)\)',read(n)):link(n,url);links+=1
    need(index['primary'] in files,'Primary evidence')
    proof = payload("CHECKS.json")
    need(proof["identifier"]==gid, "Execution record identifier")
    listed = payload("record.json")["commands"]
    key = lambda v: (v["suite"],tuple(v["argv"]),v["extended"])
    need(sorted(map(key,listed)) == sorted(map(key,proof["commands"])), "Command coverage")
    for group in ("commands","supplementary"):
        for row in proof[group]:
            if group == "commands":
                source = "repro/"+row["suite"]+"/"+row["argv"][0]
                need(row["status"]=="PASS" and row["code"]==0 and manifest[source]==row["program_sha256"],source)
                need(manifest[row["output"]]==row["published_log_sha256"],row["output"])
                if "certificate_source_sha256" in row:
                    need(manifest["repro/paired/main.tex"] == row["certificate_source_sha256"] == manifest["papers/paired-channels/main.tex"],"Channel data")
            else:
                need(row["passed"] and row["code"]==0 and manifest[row["command"]]==row["source"],row["command"])
                need(manifest[row["output"]]==row["log_sha256"],row["output"])
            need(manifest[row["replay_output"]]==row["replay_sha256"],row["replay_output"])
    next_page = index['article_pages']+1
    for row in index["papers"]:
        need(row["start"] == next_page and row["end"] >= next_page,"Page map")
        need(row["path"] in files and row["path"][:-3]+"tex" in files,"Missing manuscript")
        next_page = row["end"]+1
    need(next_page==index["pages"]+1,"Length of reading copy")
    need({r["path"] for r in payload('PROVENANCE.json')["files"]}==set(manifest)-{"PROVENANCE.json"},"Provenance coverage")
    for path in index['supporting_files']:need(path in files,path)
    for cmd in index['commands']:
        path=next((item for item in cmd.split() if item.endswith(('.py','.ps1','.mjs','.cjs'))),None)
        if path:need(path.removeprefix('./') in files,path)
    for name in index['tex_sources']:
        text=read(name)
        for p in re.findall(r'\\includegraphics(?:\[[^\]]*\])?\{([^{}]+)\}',text):
            path=posixpath.join(posixpath.dirname(name),p)
            need(path in files or path+'.pdf' in files,path)
    for record in payload('PROVENANCE.json')['files']:
        n=record['path']
        need(manifest[n]==record['sha256'],n)
        if n.endswith(('.py','.cpp','.cs','.cjs','.mjs','.ps1')):need(record['license']=='MIT',n)
        if n.endswith(('.pdf','.tex','.md')):need(record['license']=='CC-BY-4.0',n)
    return {'id':index['id'],'status':'pass','files':len(files),'local_and_external_links':links}
def verify(root):
    manifest=json.loads((root/'SHA256SUMS.json').read_bytes())
    files=set()
    for p in root.rglob('*'):
        name=p.relative_to(root)
        if set(name.parts)&{'.git','.venv','__pycache__','.pytest_cache'}:continue
        need(not p.is_symlink(),str(p))
        if p.is_file():files.add(name.as_posix())
    return inspect_record(manifest,files,lambda k:(root/k).read_bytes())

import argparse, os, shutil, subprocess, tempfile, time
HERE=BASE
SCRATCH=None

def command(args,d):
    return subprocess.run(args,cwd=d,env=environment(),stdout=subprocess.PIPE,stderr=subprocess.STDOUT)

def environment():
    env = dict(os.environ, PYTHONDONTWRITEBYTECODE="1", PYTHONUTF8="1",
               OPENBLAS_NUM_THREADS="1", OMP_NUM_THREADS="1", MKL_NUM_THREADS="1")
    for name in ("PYTHONOPTIMIZE","PYTHONPATH","PYTHONHOME"):
        env.pop(name,None)
    return env

def run(job,tmp,src):
    k = job["suite"]
    folder = tmp/k
    file,*extra = job["argv"]
    args = ["node"] if file.endswith((".mjs",".cjs")) else [sys.executable,"-B","-X","utf8","-u"]
    print("Running",k,file,*extra,flush=True)
    start = time.monotonic()
    out = command(args+[file]+extra,folder)
    text = out.stdout.decode("utf-8",errors="replace")
    if out.returncode:
        print(text if len(text)<=4200 else text[:1200]+"\n...\n"+text[-3000:])
        raise SystemExit("Replay failed in "+k)
    if k=="sharing" and file=="verify-wp-ternary.py":
        proof = json.loads(text)
        need(proof["status"]=="UNSAT" and proof["visited_nodes"]==329
             and proof["cnf_clauses"]==1703 and proof["verified"],"Ternary certificate")
    if k=="spectator" and file=="box.py":
        # Exclude timings. Check every archived input hash and exact coefficient.
        def core(s):
            return [l.strip() for l in s.splitlines() if re.match(r"^(?:input |W |\d+ \d+ -?\d+)",l)]
        old = core((src/k/"box.log").read_text("utf-8"))
        if len(old)!=16 or core(text)!=old:
            raise SystemExit("The integer box data changed")
        (folder/"box.log").write_bytes(out.stdout)
    if k=="cubic" and file=="integer.py" and "lower score 537376682259633" not in text:
        raise SystemExit("Unexpected lower score")
    for p in folder.rglob("*.json"):
        original = src/k/p.relative_to(folder)
        if original.is_file() and json.loads(original.read_bytes())!=json.loads(p.read_bytes()):
            raise SystemExit("Generated JSON differs from the supplied data in "+str(p.name))
    if job.get("contains") and job["contains"] not in text:
        raise SystemExit("Missing expected output in "+k)
    print(text.strip()[-310:],flush=True)
    print("PASS in %.2f s"%(time.monotonic()-start),flush=True)

def replay(base,deep,selected):
    jobs = json.loads((base/"record.json").read_text("utf-8"))["commands"]
    jobs = [j for j in jobs if (deep or not j["extended"]) and (not selected or j["suite"] in selected)]
    if not jobs:
        if selected: raise SystemExit("No command selected. See REPRODUCE.md and --deep.")
        print("No routine executable check for this entry. Read the local note.")
        return
    with tempfile.TemporaryDirectory(dir=SCRATCH, prefix="crypto-") as t:
        p = Path(t)
        src = base/"repro"
        shutil.copytree(src,p/"repro")
        for job in jobs:
            if job["suite"]=="spectral" and job["argv"][0]=="dec01b-rebuild-word-tables.py":
                (p/"repro"/"spectral"/"rebuilt.json").unlink(missing_ok=True)
            run(job,p/"repro",src)

def check_invalid_certificates(work, receipt):
    # All mutations take place in an isolated supplementary run.
    folder = work / "repro" / "sharing"
    original = (folder / "wp-ternary-certificate.json").read_bytes()
    controls = receipt["negative_controls"]
    names = ["empty root", "absent clause", "split on a fixed variable",
             "missing child", "missing support for the control example"]
    need([c["change"] for c in controls] == names, "Control list")
    for ix, item in enumerate(controls):
        case = json.loads(original)
        if ix == 0:
            case["proof"] = {}
        elif ix == 1:
            case["clauses"].pop()
        elif ix == 2:
            case["proof"]["split"] = 1
        elif ix == 3:
            del case["proof"]["true"]
        else:
            case["positive_controls"]["quaternary_3_of_4"][0] = []
        data = (json.dumps(case, indent=2, ensure_ascii=False) + "\n").encode("utf8")
        need(hashlib.sha256(data).hexdigest() == item["mutated_input_sha256"], item["change"])
        fault = work / "invalid-example.json"
        fault.write_bytes(data)
        result = command([sys.executable, "-I", "-B", str(folder / "verify-wp-ternary.py"), str(fault)], work)
        output = result.stdout.decode("utf8", "replace").strip().splitlines()
        need(result.returncode != 0 and output and output[-1] == item["exception"]
             and "AssertionError" in output[-1], "Unexpected response to " + item["change"])
    print("PASS. All five malformed certificates were rejected.", flush=True)

def supplementary(base):
    checks = json.loads((base/"CHECKS.json").read_bytes())["supplementary"]
    if not checks:
        print("No supplementary calculation for this entry.")
        return
    for row in checks:
        rel = row["command"]
        print("Running supplementary check",rel,flush=True)
        with tempfile.TemporaryDirectory(dir=SCRATCH,prefix="supp-") as temp:
            work=Path(temp)
            branches = {PurePosixPath(rel).parts[0]}
            if row['id'] in ['Q23','Q07','Q04','Q02','Q03','Q11','H02']:
                branches.add('repro')
            for branch in branches:
                shutil.copytree(base/branch, work/branch,ignore=shutil.ignore_patterns('receipts'))
            if rel.endswith(".cpp"):
                compiler=next((p for p in ["g++","clang++","c++","zig"] if shutil.which(p)),None)
                if not compiler:
                    raise SystemExit("R06 requires a C++17 compiler with signed 128-bit integers.")
                exe=work/("support-count.exe" if os.name=='nt' else "support-count")
                args=[compiler]+(["c++"] if compiler=="zig" else [])
                subprocess.run([*args,"-O3","-std=c++17",rel,"-o",str(exe)],check=True,cwd=work,env=environment())
                subprocess.run([str(exe),"counts.json"],cwd=work,check=True,env=environment())
                need(json.loads((work/'counts.json').read_bytes())==json.loads((work/'repro/six/six-checks.json').read_bytes()),"Support count")
            else:
                out=command([sys.executable,"-s","-B","-X","utf8",rel],work)
                text=out.stdout.decode("utf-8","replace")
                print(text.strip()[-640:],flush=True)
                need(out.returncode==0,"Calculation failed "+rel)
                if row["id"]=="A03":
                    need("Ternary supports excluded" in text and "PASS" in text, rel)
                    check_invalid_certificates(work, row)
                if row["check_id"]=="S015":
                    need("unit bounds" in text and "0.53730" in text, rel)
                if row["check_id"]=="S016":
                    need("25921 nodes 40000 coefficients" in text and "537312762906904" in text
                         and "PASS old-state exclusion at K=179" in text, rel)
                if row["id"]=="Q24":
                    need("PASS. Joint success 6548962500861/13085741926084" in text, rel)
                if row["check_id"]=="S025":
                    val=json.loads(text)
                    need(val['verified'] and val['games']==368 and val['newly_checked']==132 and
                         val['matched_by_stationary_mixtures']==367 and
                         val['exceptional_values']==["704/501","352/255","352/255"] and
                         val["table_sha256"]==hashlib.sha256((work/"proofs/three-port.json").read_bytes()).hexdigest(),rel)
                if row["id"]=="Q16":need(json.loads(text)['all_passed'],rel)
                if row["check_id"] in ("S019","S020","S021","S022","S023","S024"):
                    val=json.loads(text)
                    need(val.get("verified") is True,rel)
                    if row["check_id"] in ("S019","S022","S023","S024"):
                        need(val["verified_counts"]==30 and val["rows"]["70"]==[23,61],rel)
                    if row["check_id"]=="S020":
                        need(val["positive_pivots"]==7 and val["zero_remainder"]==2 and
                             val["transfer"]=="27781665601761/50000000000000",rel)
                    if row["check_id"]=="S021":
                        need(val["tables"]==128 and val["acceptance"]=="11/12",rel)
                if row["id"]=="Q23" and row["check_id"]!="S020":need("All additional transfer tests passed" in text,rel)
                if row["id"]=="Q21":need("PASS 4095" in text,rel)
                if rel=="proofs/layers.py":
                    need("6186" in text and "PASS" in text,rel)
                elif 36 <= int(row["check_id"][1:]) <= 41:
                    val=json.loads(text)
                    need(val["verified"] and val==json.loads((base/row["replay_output"]).read_bytes()),rel)
                elif rel=="proofs/example.py":
                    val=json.loads(text)
                    need(val["verified"] and val["entry"]==row["id"] and
                         val["example"]==row["expected_example"],rel)
                elif row["id"].startswith("F"):need("Passed " in text,rel)
            print("PASS",row['check_id'],flush=True)

def geometry(original, other, tolerance=5.0):
    """Advisory comparison. A bijection of equal glyphs is weaker than text equality."""
    from collections import defaultdict
    try:
        import pymupdf as fitz
    except ImportError:
        try:
            import fitz
        except ImportError:
            raise SystemExit("Install PyMuPDF to investigate a cross-version text mismatch.")
    def glyphs(page):
        words=defaultdict(list)
        for block in page.get_text("rawdict")["blocks"]:
            for line in block.get("lines",[]):
                for span in line["spans"]:
                    for c in span["chars"]:
                        if c["c"].strip():
                            words[c["c"]].append(c["origin"])
        return words
    import math
    largest=0.0
    with fitz.open(str(original)) as a, fitz.open(str(other)) as b:
        need(0<len(a)==len(b),"Different page counts")
        for k in range(len(a)):
            pa,pb=a[k],b[k]
            need(max(abs(x-y) for x,y in zip(pa.rect,pb.rect))<=0.1,"Page size differs")
            x,y=glyphs(pa),glyphs(pb)
            need(x and x.keys()==y.keys(),"Character set differs on page "+str(k+1))
            for c,ps in x.items():
                qs=y[c]
                need(len(ps)==len(qs),"Character count differs on page "+str(k+1))
                if ps==qs:continue
                adj=[[j for d,j in sorted((math.dist(pt,t),j) for j,t in enumerate(qs)) if d<=tolerance] for pt in ps]
                owner={}
                def augment(i,seen):
                    for j in adj[i]:
                        if j in seen:continue
                        seen.add(j)
                        if j not in owner or augment(owner[j],seen):
                            owner[j]=i
                            return True
                    return False
                need(all(augment(i,set()) for i in range(len(ps))),"Character placement differs on page "+str(k+1))
                largest=max(largest,max(math.dist(ps[i],qs[j]) for j,i in owner.items()))
    return largest

def rebuild(base,exact=False):
    sources = [base/"article.tex"]+sorted((base/"papers").glob("*/main.tex"))
    for src in sources:
        with tempfile.TemporaryDirectory(dir=SCRATCH, prefix="tex-") as d:
            label=src.relative_to(base).as_posix()
            shutil.copyfile(src,Path(d)/"source.tex")
            for count in range(1,7):
                r = command(["pdflatex","-no-shell-escape","-halt-on-error","-interaction=nonstopmode","source.tex"],d)
                if r.returncode:
                    print(r.stdout.decode("utf-8","replace")[-1400:])
                    raise SystemExit("Could not build "+label)
                log=(Path(d)/"source.log").read_text("utf-8",errors="replace")
                if count>=2 and not re.search("Rerun to get|may have changed|rerunfilecheck Warning:|Please rerun",log,re.I):
                    break
            else:
                raise SystemExit("References did not stabilize for "+label)
            need(not re.search("undefined references|undefined citations|multiply defined|Missing character|duplicate ignored",log,re.I),label+" has unresolved TeX diagnostics")
            if not shutil.which("pdftotext"):
                if exact: raise SystemExit("Exact comparison requires pdftotext.")
                print("BUILD ONLY. No Poppler comparison for",label)
                continue
            def pages(f):
                data = subprocess.check_output(["pdftotext","-enc","UTF-8","-layout",str(f),"-"])
                return [" ".join(p.split()) for p in data.decode("utf-8").split("\f")]
            a,b=src.with_suffix(".pdf"),Path(d)/"source.pdf"
            x,y=pages(a),pages(b)
            need(len(x)==len(y),label+" page count mismatch")
            diff=[k+1 for k,(u,v) in enumerate(zip(x,y)) if u!=v]
            if not diff:
                print("MATCH. Normalized page text",label,"passes",count,flush=True)
            else:
                print("TEXT DIFFERENCE",label,"pages",diff,flush=True)
                if exact: raise SystemExit("Exact page text required. Check the engine, fonts and Poppler.")
                dist=geometry(a,b)
                print("LAYOUT ONLY. Paired identical characters within %.3f pt. Inspect these pages." % dist,flush=True)

def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--strict",action="store_true",help="strict verification is always enabled")
    parser.add_argument("--supplementary",action="store_true",help="run the independent examples and supplementary checks")
    parser.add_argument("--replay",action="store_true",help="run the listed routine checks")
    parser.add_argument("--deep",action="store_true",help="include expensive certificate reconstructions")
    parser.add_argument("--suite",action="append",help="replay only the specified suite, repeatable")
    parser.add_argument("--exact-text",action="store_true",help="recompile and require identical normalized page text")
    parser.add_argument("--rebuild",action="store_true",help="recompile the note and technical papers in temporary folders")
    parser.add_argument("--entry",action="append",help="select a catalogue ID, repeatable")
    parser.add_argument("--work-dir",type=Path,help="existing writable folder for temporary copies, useful on restricted systems")
    args = parser.parse_args()
    global SCRATCH
    if args.work_dir:
        SCRATCH = args.work_dir.resolve()
        if not SCRATCH.is_dir(): raise SystemExit("Invalid --work-dir")
    if not __debug__: raise SystemExit("Enable Python assertions.")
    if args.entry and {i.removeprefix("CRY-01-") for i in args.entry} - {json.loads((HERE/'ENTRY.json').read_text('utf8'))['id']}:
        raise SystemExit('Unexpected local entry')
    print(json.dumps(verify(HERE),indent=2),flush=True)
    if args.replay or args.deep or args.suite: replay(HERE,args.deep,args.suite)
    if args.supplementary: supplementary(HERE)
    if args.rebuild or args.exact_text: rebuild(HERE,args.exact_text)
if __name__=='__main__':main()
