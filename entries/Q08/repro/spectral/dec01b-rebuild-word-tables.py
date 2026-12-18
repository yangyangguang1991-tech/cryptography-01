"""Reproduce all cells from the archived polynomial words, partitioned across cores."""
from collections import defaultdict
from concurrent.futures import ProcessPoolExecutor,as_completed
from hashlib import sha256
from pathlib import Path
from zipfile import ZipFile
import importlib.util
import json
import math
import os
import sys
import time

root=Path(sys.argv[1]).resolve() if len(sys.argv)>1 else Path(__file__).resolve().parent
output=Path(sys.argv[2]) if len(sys.argv)>2 else root/"dec01b-fresh-word-table-audit.json"
workers=int(sys.argv[3]) if len(sys.argv)>3 else 6


def load(name):
    spec=importlib.util.spec_from_file_location(name,root/name)
    obj=importlib.util.module_from_spec(spec)
    spec.loader.exec_module(obj)
    return obj


def initialize():
    global audit,core,base,idx,blocks,previous
    audit=load("nov19-d8-audit.py")
    core=load("verify-moe-degree4-sos.py")
    base=json.loads((root/"nov19-d8-complete-upper.json").read_bytes())
    idx={tuple(map(tuple,w)):i for i,w in enumerate(base["moment_keys"])}
    blocks={}
    previous=-1


def job(task):
    global previous
    b,lo,hi=task
    sizes=tuple(base["meta"][b]["sizes"])
    if previous!=b:
        core.polynomial_pair.cache_clear()
        core.coordinate.cache_clear()
        previous=b
    if b not in blocks:
        blocks[b]=audit.parse_columns(base["columns"][b],sizes,4 if b<24 else 5)
    cols=blocks[b]
    entries=[]
    for i in range(lo,hi):
        for j in range(i,len(cols)):
            terms=defaultdict(int)
            for left,a in cols[i].items():
                for right,c in cols[j].items():
                    for w,k in core.polynomial_pair(left,right,sizes).items():
                        terms[w]+=a*c*k
            entries.append([i,j,sorted((idx[w],v) for w,v in terms.items() if v)])
        if core.coordinate.cache_info().currsize>80000:
            core.coordinate.cache_clear()
        if core.polynomial_pair.cache_info().currsize>15000:
            core.polynomial_pair.cache_clear()
    return b,lo,entries


def main():
    initialize()
    started=time.monotonic()
    catalog=json.loads((root/"nov19-d8-complete-audit.json").read_bytes())
    tasks=[];sizes_by_block={};opened={}
    for b,meta in enumerate(base["meta"]):
        n=meta["dimension"]
        stride=4 if n>=120 else 8 if n>30 else max(2,n)
        sizes_by_block[b]=math.ceil(n/stride)
        opened[b]={}
        for lo in range(0,n,stride):
            tasks.append((b,lo,min(n,lo+stride)))
    tasks.sort(key=lambda e:(-sum(len(row) for row in base["columns"][e[0]][e[1]:e[2]])*
                             sum(len(row) for row in base["columns"][e[0]][e[1]:]),e[0]))
    print(len(tasks),"row batches;",workers,"processes",flush=True)
    allrows=0;seen=0;digest_by_block={}
    with ZipFile(root/"dec01b-independent-cells.zip") as archive,ProcessPoolExecutor(max_workers=workers,initializer=initialize) as pool:
        futures=[pool.submit(job,t) for t in tasks]
        for item in as_completed(futures):
            b,lo,entries=item.result();opened[b][lo]=entries
            if len(opened[b])==sizes_by_block[b]:
                records=sum((opened[b][key] for key in sorted(opened[b])),[])
                chunk=audit.packed(records)
                ref=catalog["blocks"][b]
                digest=sha256(chunk).hexdigest()
                assert digest==ref["cells_digest"]
                assert chunk==archive.read(ref["columns_digest"]+".json")
                digest_by_block[b]=digest
                allrows+=len(records)
                opened[b].clear()
                seen+=1
                if seen%6==0:
                    print("completed",seen,"blocks,",allrows,"cells,",round(time.monotonic()-started,1),"seconds",flush=True)
    assert seen==53 and allrows==63411
    result={"verified":True,"source":"explicit signed polynomial words, no input cell cache",
            "blocks":seen,"upper_triangle_cells":allrows,"compared_byte_for_byte":True,
            "column_word_file_sha256":sha256((root/"nov19-d8-complete-upper.json").read_bytes()).hexdigest(),
            "cell_digests_in_order":[digest_by_block[i] for i in range(seen)]}
    output.write_text(json.dumps(result,indent=2)+"\n",encoding="utf-8",newline="\n")
    print("PASS fresh polynomial expansion for every cell.",flush=True)


if __name__=="__main__":
    main()
