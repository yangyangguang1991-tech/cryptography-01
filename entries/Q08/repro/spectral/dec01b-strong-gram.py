"""Integer congruence and row dominance for all 53 submitted Gram blocks."""
from fractions import Fraction as F
from hashlib import sha256
from pathlib import Path
from zipfile import ZipFile
import argparse
import gzip
import importlib.util
import json


HERE=Path(__file__).resolve().parent


def library(name):
    spec=importlib.util.spec_from_file_location(name,HERE/name)
    obj=importlib.util.module_from_spec(spec)
    spec.loader.exec_module(obj)
    return obj


def propose(matrix):
    import numpy as np
    n=len(matrix)
    scales=[1<<((matrix[i][i].bit_length()-1)//2) for i in range(n)]
    a=np.array([[matrix[i][j]/(scales[i]*scales[j]) for j in range(n)] for i in range(n)])
    inv=np.linalg.inv(np.linalg.cholesky((a+a.T)/2))
    top=max(scales)
    return [[round(float(inv[i,j])*2**44)*(top//scales[j]) for j in range(i+1)] for i in range(n)]


def check_congruence(matrix, triangular):
    n=len(matrix)
    assert len(triangular)==n and matrix == [list(v) for v in zip(*matrix)]
    assert all(len(row)==i+1 and row[-1]>0 for i,row in enumerate(triangular))
    assert all(type(c) is int for row in triangular for c in row)
    cols=list(zip(*matrix))
    transformed=[[sum(a*b for a,b in zip(row,col)) for col in cols] for row in triangular]
    off=[0]*n
    for i in range(n):
        diag=sum(a*b for a,b in zip(transformed[i],triangular[i]))
        off[i]-=diag
        for j in range(i):
            c=abs(sum(a*b for a,b in zip(transformed[i],triangular[j])))
            off[i]+=c
            off[j]+=c
    assert max(off)<0
    return n


def main():
    parser=argparse.ArgumentParser()
    parser.add_argument("--make-factors",action="store_true",help="use NumPy only to propose triangular integers")
    parser.add_argument("--fresh",action="store_true",help="recompute all cell polynomials from the words")
    args=parser.parse_args()
    read=lambda n: json.loads((HERE/n).read_bytes())
    point=read("dec01b-strong-point.json")
    catalog=read("nov19-d8-complete-audit.json")
    base=read("nov19-d8-complete-upper.json")
    assert catalog["verified"] and sha256((HERE/"nov19-d8-complete-upper.json").read_bytes()).hexdigest()==catalog["upper_certificate_sha256"]
    keys=[tuple(map(tuple,w)) for w in point["moment_keys"]]
    idx={w:i for i,w in enumerate(keys)}
    assert len(idx)==len(keys)==3099 and point["moment_keys"]==base["moment_keys"]
    nums=list(map(int,point["numerators"]))
    den=int(point["denominator"])
    assert nums[0]==den and max(map(abs,nums))==den>0
    h=F(100*(2*nums[idx[(("b",0),)]]+nums[idx[(("b",0),("c",0))]]),den)
    score=(100+h)/400
    assert h==F(point["H"]) and score==F(point["formal_probability"])
    assert score==F(55414587,100000000)
    gram=library("nov19-d8-audit.py")
    core=library("verify-moe-degree4-sos.py")
    factor_file=HERE/"dec01b-strong-congruences.json.gz"
    factors=[] if args.make_factors else json.loads(gzip.decompress(factor_file.read_bytes()))
    cache=None if args.fresh else ZipFile(HERE/"dec01b-independent-cells.zip")
    ranks=[]
    for s,(meta,raw,trusted) in enumerate(zip(base["meta"],base["columns"],catalog["blocks"],strict=True)):
        n=meta["dimension"]
        sizes=tuple(meta["sizes"])
        cols=gram.parse_columns(raw,sizes,4 if s<24 else 5)
        digest=sha256(gram.packed([sizes,raw])).hexdigest()
        assert digest==trusted["columns_digest"] and len(cols)==n
        if cache is None:
            cells=gram.calculate(cols,sizes,core,idx)
            assert sha256(gram.packed(cells)).hexdigest()==trusted["cells_digest"]
        else:
            bb=cache.read(digest+".json")
            assert sha256(bb).hexdigest()==trusted["cells_digest"]
            cells=json.loads(bb)
        mat=[[0]*n for _ in range(n)]
        for i,j,terms in cells:
            mat[i][j]=mat[j][i]=sum(v*nums[w] for w,v in terms)
        if args.make_factors:
            factors.append(propose(mat))
        ranks.append(check_congruence(mat,factors[s]))
        if s%2:
            core.coordinate.cache_clear()
            core.polynomial_pair.cache_clear()
        if s%12==11:
            print("Integer congruence verified through",s+1,flush=True)
    if cache is not None:
        cache.close()
    assert len(ranks)==len(factors)==53
    assert ranks==point["positive_definite_block_ranks"]+point["joint_block_ranks"]
    if args.make_factors:
        factor_file.write_bytes(gzip.compress(json.dumps(factors,separators=(",",":")).encode(),mtime=0))
    data={"verified":True,"K":100,"formal_score":str(score),"raw_blocks":53,"inequivalent_blocks":52,
          "all_congruences_strictly_diagonally_dominant":True,"block_ranks":ranks,
          "point_sha256":sha256((HERE/"dec01b-strong-point.json").read_bytes()).hexdigest(),
          "factors_sha256":sha256(factor_file.read_bytes()).hexdigest()}
    (HERE/"dec01b-strong-gram.json").write_text(json.dumps(data,indent=2)+"\n",encoding="utf-8",newline="\n")
    print("PASS exact independently checked Gram certificate",score,flush=True)


if __name__=="__main__":
    main()
