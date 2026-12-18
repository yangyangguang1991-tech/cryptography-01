"""Certify an upper bound on the infinite fourth-order relaxation by integer Gram factors."""
import argparse
from fractions import Fraction
from hashlib import sha256
import json
from pathlib import Path


def audit(data, witness):
    tb=data.read_bytes();wb=witness.read_bytes()
    tab=json.loads(tb);fac=json.loads(wb)
    names=[tuple(map(tuple,w)) for w in tab["variables"]]
    assert tab["level"]==4 and names[0]==()
    h=[0]*len(names);traces=[];sizes=[]
    assert len(fac["factors"])==len(tab["blocks"])
    for block,rows in zip(tab["blocks"],fac["factors"]):
        n=len(block["rows"]);assert n==len(rows)
        assert len({len(row) for row in rows})==1
        assert all(type(v) is int for row in rows for v in row)
        tr=0;pos=0
        for i,r in enumerate(rows):
            for j in range(i,n):
                value=sum(x*y for x,y in zip(r,rows[j]))
                if i==j: tr+=value
                else: value*=2
                for var,c in block["upper_row_major"][pos]:
                    h[var]+=c*value
                pos+=1
        assert pos==len(block["upper_row_major"])
        traces.append(tr);sizes.append(n)
    a=names.index(((0,0),));z=names.index(((0,0),(1,0)))
    choices=[]
    for scale in (-h[z],Fraction(-h[a],2)):
        if scale<=0: continue
        res=list(h);res[0]=0;res[a]+=2*scale;res[z]+=scale
        error=sum(map(abs,res))
        win=(1+Fraction(h[0]+error,scale))/4
        choices.append((win,Fraction(scale),Fraction(error)))
    win,scale,error=min(choices)
    assert Fraction(1,2)<=win<Fraction(557,1000)
    return dict(verified=True,kernel_sha256=sha256(tb).hexdigest(),witness_sha256=sha256(wb).hexdigest(),
                fourth_level_upper=str(win),objective_multiplier=str(scale),
                l1_residual_over_multiplier=str(error/scale),traces_over_multiplier=[str(Fraction(x,scale)) for x in traces],
                psd_dimensions=sizes,consequence="The limsup of the unrestricted finite-dimensional physical game is at most this rational number.")


if __name__=="__main__":
    p=argparse.ArgumentParser(description=__doc__);base=Path(__file__).resolve().parent
    p.add_argument("--data",type=Path,default=base/"level4-integer-sdp.json")
    p.add_argument("--witness",type=Path,default=base/"dual-factors.json")
    p.add_argument("--write",type=Path)
    o=p.parse_args();result=audit(o.data,o.witness)
    if o.write: o.write.write_text(json.dumps(result,indent=2)+"\n",encoding="utf-8")
    print(json.dumps(result))
