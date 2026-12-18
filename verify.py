"""Offline integrity checks for Cryptography, Volume I, using the Python standard library."""
from pathlib import Path
import hashlib
import importlib.util
import json
import sys
import os
from concurrent.futures import ThreadPoolExecutor

ROOT = Path(__file__).resolve().parent
IGNORE = {'.git', '.venv', '__pycache__', '.pytest_cache'}

def require(condition, message):
    if not condition:
        raise SystemExit(message)

def main():
    inventory = json.loads((ROOT / 'SHA256SUMS.json').read_bytes())
    expected = set(inventory) | {'SHA256SUMS.json'}
    paths = set()
    def collect(directory, prefix):
        with os.scandir(directory) as listing:
            for entry in listing:
                if entry.name in IGNORE:
                    continue
                name = prefix + entry.name
                require(not entry.is_symlink(), 'Unexpected symbolic link ' + name)
                if entry.is_dir(follow_symlinks=False):
                    collect(entry.path, name + '/')
                elif entry.is_file(follow_symlinks=False):
                    paths.add(name)
    collect(ROOT, '')
    require(expected == paths, 'Check missing or added files ' + repr(sorted(expected ^ paths)[:8]))
    for name, checksum in inventory.items():
        if name.startswith('entries/') and name != 'entries/A01/verify.py':
            continue
        with (ROOT / name).open('rb') as f:
            result = hashlib.file_digest(f, 'sha256').hexdigest()
        require(result == checksum, 'Checksum mismatch ' + name)
    catalog = json.loads((ROOT / 'catalog.json').read_bytes())
    ids = [row['id'] for row in catalog]
    require(ids == sorted(set(ids)) and len(ids) == 118, 'Unexpected catalog')
    for item in catalog:
        require(item['global_id'] == 'CRY-01-' + item['id'], 'Wrong global identifier')
        require(item['collection'] == 'Cryptography, Volume I', 'Wrong volume')
    volume=json.loads((ROOT/'volume.json').read_bytes())
    require(volume.get('identifier')=='CRY-01' and volume.get('entries')==len(ids),'Volume identity')
    require(volume['licenses']=={'software':'MIT','manuscripts':'CC-BY-4.0'},'Volume licenses')
    if 'version' in volume:
        require(volume['version']=='1.0.0' and [item['file'] for item in volume['downloads']]==
                ['cry-01-v1.0.0.zip','cry-01-individual-entries-v1.0.0.zip','SHA256SUMS.txt'],'Release names')
    runs=json.loads((ROOT/'RUNS.json').read_bytes())
    require([sum(c["extended"]==v for c in runs["commands"]) for v in [False,True]]==[225,35],"Command totals")
    require(len({c["id"] for c in runs["commands"]})==260 and len(runs["supplementary"])==44,"Check totals")
    sample = ROOT / 'entries' / ids[0] / 'verify.py'
    spec = importlib.util.spec_from_file_location('entry_verifier', sample)
    check = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(check)
    def verify_entry(row):
        k = row['id']
        base = ROOT / 'entries' / k
        prefix = 'entries/' + k + '/'
        actual = {p[len(prefix):] for p in paths if p.startswith(prefix)}
        code = (base / 'verify.py').read_bytes()
        require(code == sample.read_bytes(), 'Different verifier ' + k)
        record = (base / 'SHA256SUMS.json').read_bytes()
        require(hashlib.sha256(record).hexdigest() == inventory[prefix + 'SHA256SUMS.json'], 'Inventory mismatch in ' + k)
        manifest = json.loads(record)
        for name, digest in manifest.items():
            require(inventory[prefix + name] == digest, 'Checksum table mismatch in ' + k)
        def get(name):
            return (base / name).read_bytes()
        require(check.inspect_record(manifest, actual, get)['id'] == k, 'Wrong identifier ' + k)
        item = json.loads(get('ENTRY.json'))
        local = json.loads(get("CHECKS.json"))
        require([{a:b for a,b in j.items() if a!="ids"} for j in runs["commands"] if k in j["ids"]]==local["commands"],k+" execution mismatch")
        require([j for j in runs["supplementary"] if j["id"]==k]==local["supplementary"],k+" supplementary mismatch")
        for key in row:
            require(item[key] == row[key], 'Catalog mismatch in ' + k + ' for ' + key)
        require(item['version'] == '1.0.0', 'Wrong edition ' + k)
    require({name.split('/')[1] for name in paths if name.startswith('entries/')} == set(ids), 'Unexpected entry directory')
    with ThreadPoolExecutor(max_workers=6) as pool:
        for number, _ in enumerate(pool.map(verify_entry, catalog), 1):
            if number % 25 == 0:
                print('Checked', number, 'entries', file=sys.stderr, flush=True)
    print(json.dumps(dict(version='1.0.0', status='pass', entries=len(ids), files=len(paths)), indent=2))

if __name__ == '__main__':
    import argparse, subprocess
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument('--entry', action='append', help='short ID or global ID, repeatable')
    p.add_argument('--strict', action='store_true', help='strict verification is always enabled')
    p.add_argument('--work-dir', type=Path)
    p.add_argument('--suite', action='append')
    p.add_argument('--exact-text', action='store_true', help='rebuild and require normalized text equality')
    for option in ['--deep','--replay','--rebuild','--supplementary']:
        p.add_argument(option, action='store_true')
    args = p.parse_args()
    main()
    ids = [v['id'] for v in json.loads((ROOT/'catalog.json').read_text('utf8'))]
    requested = [v.removeprefix('CRY-01-') for v in args.entry] if args.entry else ids
    require(set(requested) <= set(ids), 'Unknown entry')
    if args.suite:
        selected = {key:{row["suite"] for row in json.loads((ROOT/'entries'/key/'record.json').read_bytes())["commands"] if args.deep or not row["extended"]} for key in requested}
        require(set(args.suite)<=set().union(*selected.values()), "No matching suite. Check its name or use --deep.")
        requested=[key for key in requested if set(args.suite)&selected[key]]
    if args.replay or args.deep or args.suite or args.rebuild or args.exact_text or args.supplementary:
        options = [key for key in ['--deep','--replay','--rebuild','--supplementary'] if getattr(args,key[2:])]
        if args.exact_text:options.append('--exact-text')
        for name in args.suite or []:
            options.extend(['--suite',name])
        if args.work_dir:
            options.extend(['--work-dir',str(args.work_dir.resolve())])
        for key in requested:
            subprocess.run([sys.executable,'-B','verify.py',*options], cwd=ROOT/'entries'/key, check=True)
