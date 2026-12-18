"""Exact two-coordinate, two-sided disclosure tests with an adaptive public transcript."""
from collections import Counter
from fractions import Fraction as F
from itertools import product
from pathlib import Path
import json
import random
from entropy_tools import cmi, combine, nonnegative, entropy, marginal, logform

DIR=Path(__file__).resolve().parent
rng=random.Random(691286)
def sites(x,missing):
    out=[]
    q=2
    for a,b in product(range(4),repeat=2):
        if max(a,b)<2: h=a^b;z=('s',h);ww=F(1)
        elif min(a,b)>=2:
            if a!=b:continue
            h=a-2;z=('s',h);ww=F(2)
        else:
            h=max(a,b)-2;z=('c',a,b);ww=x
        u=(0 if a<2 and missing=='A' else a)
        v=(0 if b<2 and missing=='B' else b)
        prob=min(1,1/x) if z[0]=='c' else F(1)
        out.append((a,b,u,v,z,('g',h),ww*prob))
        if prob<1:out.append((a,b,u,v,z,z,ww*(1-prob)))
    return out

def main():
    cases=rounds=hidden=key_bounds=intersections=strict_improvements=0
    for ncase in range(36):
        x=[F(1),F(3,2),F(2)][ncase%3]
        omissions=[('A','B'),('B','A'),('A','A'),('B','B')][(ncase//3)%4]
        cells=list(product(sites(x,omissions[0]),sites(x,omissions[1])))
        tables=[]
        for l in range(3):
            tables.append({(s,r,t):rng.randrange(2) for s,r,t in product(range(16),range(2),range(1<<l))})
        law=Counter()
        strict=ncase%3==0
        for c1,c2 in cells:
            av,bv,u,v=[4*c1[col]+c2[col] for col in range(4)]
            raw=(c1[4],c2[4]); garbled=(c1[5],c2[5])
            for ra,rb in product(range(2),repeat=2):
                msgs=[];hist=0
                for j in range(3):
                    val=(v if strict else bv) if j%2 else (u if strict else av)
                    msg=tables[j][val,(rb if j%2 else ra),hist]
                    msgs.append(msg);hist=hist*2+msg
                # The final decisions can depend on all the original symbols.
                ka=msgs[1]^int(av==5 and ra)
                kb=msgs[1]^int(bv==5 and rb)
                law[av,bv,u,v,raw,garbled,*msgs,ka,kb]+=c1[6]*c2[6]/4
        X=(0,);Y=(1,);U=(2,);V=(3,);Z=(4,);J=(5,);Fhist=();A=(9,);B=(10,)
        total=combine();start=cmi(law,U,V,J)
        assert not start
        for j in range(3):
            msg=(6+j,)
            before=cmi(law,U,V,J+Fhist);after=cmi(law,U,V,J+Fhist+msg)
            ca=cmi(law,X,msg,U+Fhist);cb=cmi(law,Y,msg,V+Fhist)
            assert not (ca if j%2 else cb)
            assert nonnegative(combine((1,before),(1,ca),(1,cb),(-1,after)))
            total=combine((1,total),(1,ca),(1,cb));Fhist+=msg
            rounds+=1
        assert not cmi(law,X,Y,U+Fhist) and not cmi(law,X,Y,V+Fhist)
        assert total==combine((1,cmi(law,X,Fhist,U)),(1,cmi(law,Y,Fhist,V)))
        if strict:assert not total
        z=sum(law.values());err=sum(w for a,w in law.items() if a[9]!=a[10])/z
        assert err<F(1,2)
        fano=combine((1,entropy([err,1-err])),(err,logform(2)))
        left=combine((1,entropy(list(marginal(law,B+Z+Fhist).values()))),
                     (-1,entropy(list(marginal(law,Z+Fhist).values()))))
        assert nonnegative(combine((1,start),(1,total),(2,fano),(-1,left)))
        # Recover ALL four possible schedules on this same transcript. For two
        # coordinates the primal polymatroid intersection is a two-variable LP.
        joint=Counter()
        for sample,w in law.items():
            xx,yy=sample[:2]
            def mask(raw,bits):
                digits=divmod(raw,4)
                return tuple(0 if v<2 and (bits>>j)&1 else v for j,v in enumerate(digits))
            joint[(xx,yy,sample[6:9],*(mask(xx,i) for i in range(4)),
                   *(mask(yy,i) for i in range(4)))]+=w
        aa=[cmi(joint,(0,),(2,),(3+i,)) for i in range(4)]
        bb=[cmi(joint,(1,),(2,),(7+i,)) for i in range(4)]
        def least(*forms):
            opt=forms[0]
            for y in forms[1:]:
                if nonnegative(combine((1,opt),(-1,y))):opt=y
            return opt
        assert not aa[0] and not bb[0]
        for costs in (aa,bb):
            assert nonnegative(combine((1,costs[1]),(1,costs[2]),(-1,costs[3])))
        primal=least(aa[3],bb[3],combine((1,least(aa[1],bb[1])),(1,least(aa[2],bb[2]))))
        dual=least(*(combine((1,aa[i]),(1,bb[3-i])) for i in range(4)))
        assert primal==dual
        assert nonnegative(combine((1,dual),(2,fano),(-1,left)))
        strict_improvements+=(dual!=least(aa[3],bb[3]))
        intersections+=1
        hidden+=bool(total);cases+=1;key_bounds+=1
    result=dict(exact=True,adaptive_two_sample_protocols=cases,round_bounds=rounds,
                final_secret_entropy_bounds=key_bounds,positive_disclosure_protocols=hidden,
                exact_polymatroid_intersections=intersections,strictly_better_than_both_global_schedules=strict_improvements,
                schedules=['AB','BA','AA','BB'],seed=691286)
    (DIR/'discussion-checks.json').write_text(json.dumps(result,indent=2)+'\n')
    print(json.dumps(result),flush=True)
if __name__=='__main__':main()
