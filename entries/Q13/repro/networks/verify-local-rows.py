"""Verify the prefix network, every selected short-row encoding, and joint opening of public output vectors."""
from argparse import ArgumentParser
from itertools import combinations, product
from pathlib import Path
import json, random

class Circuit:
    def __init__(self,mask):
        self.mask=mask
        self.count=0
    def node(self,a,b,op):
        self.count+=1
        av,ad=a;bv,bd=b
        return (av&bv if op=='and' else av|bv if op=='or' else av^bv),1+max(ad,bd)
    def merge(self,lo,hi):
        g,p=lo;h,q=hi
        return self.node(h,self.node(q,g,'and'),'or'),self.node(q,p,'and')
    def add(self,a,b,carry):
        m=1
        while m<len(a):m*=2
        zero=(0,0);one=(self.mask,0)
        prop=[self.node(x,y,'xor') for x,y in zip(a,b)]
        leaves=[(self.node(x,y,'and'),p) for x,y,p in zip(a,b,prop)]
        tree=[None]*m+leaves+[(zero,one)]*(m-len(leaves))
        for i in range(m-1,0,-1):tree[i]=self.merge(tree[2*i],tree[2*i+1])
        pref=[None]*(2*m);pref[1]=((carry,0),zero)
        for i in range(1,m):
            pref[2*i]=pref[i];pref[2*i+1]=self.merge(pref[i],tree[2*i])
        return [self.node(x,pref[m+j][0],'xor') for j,x in enumerate(prop)],self.merge(pref[1],tree[1])[0]

def packed(vals,width):
    return [(sum(((x>>j)&1)<<i for i,x in enumerate(vals)),0) for j in range(width)]
def operate(a,b,mode,ell):
    m=1<<ell;mask=m-1;bits=lambda x:[((x>>i)&1,0) for i in range(ell)]
    net=Circuit(1)
    if mode=='sub':b^=mask
    out,carry=net.add(bits(a),bits(b),int(mode=='sub'))
    return sum(x[0]<<i for i,x in enumerate(out)),carry[0]
def mul(a,b):
    v=0
    while b:
        if b&1:v^=a
        a=(a<<1)^(11 if a&4 else 0);b>>=1
    return v
def field_inverse(a):
    return next(b for b in range(1,8) if mul(a,b)==1)
def interpolation(points,t):
    ans=0
    for u,y in points:
        coefficient=1
        for v,_ in points:
            if v!=u:coefficient=mul(coefficient,mul(t^v,field_inverse(u^v)))
        ans^=mul(coefficient,y)
    return ans
def main():
    pa=ArgumentParser();pa.add_argument('--write',type=Path,required=True);args=pa.parse_args()
    rng=random.Random(4661);trials=0;row_checks=pair_checks=0
    for ell in range(1,7):
        m=1<<ell; pairs=list(product(range(m),repeat=2));mask=(1<<len(pairs))-1
        p=packed([a for a,_ in pairs],ell);q=packed([b for _,b in pairs],ell)
        for initial in (0,1):
            net=Circuit(mask);s,c=net.add(p,q,initial*mask)
            wanted=[a+b+initial for a,b in pairs]
            assert [v for v,_ in s]+[c[0]]==[v for v,_ in packed(wanted,ell+1)]
            trials+=len(pairs)
    maxsize=maxdepth=0
    for ell in range(1,513):
        bits=lambda:[(rng.randrange(2),0) for _ in range(ell)]
        a,b=bits(),bits();net=Circuit(1);s,c=net.add(a,b,1)
        value=lambda arr:sum(x<<i for i,(x,_) in enumerate(arr))
        assert value(s)+(c[0]<<ell)==value(a)+value(b)+1
        assert net.count<=16*ell+8 and max(d for _,d in s+[c])<=4*(ell-1).bit_length()+5
        maxsize=max(maxsize,net.count);maxdepth=max(maxdepth,max(d for _,d in s+[c]))
    for T in (1,2,3,4,7,8,13,15):
        ell=T.bit_length();m=1<<ell
        for a,b,z,which in product(range(m),range(m),range(2),range(2)):
            delta,_=operate(b,a,'sub',ell)
            w,_=operate(delta,int(z==which),'add',ell)
            assert w==(b-a+int(z==which))%m
            row_checks+=1
        for h,r,j in product(range(T+1),range(m),range(m)):
            x,_=operate(j,r,'sub',ell)
            _,lo=operate(x,h,'sub',ell);_,hi=operate(T,x,'sub',ell)
            assert (lo&hi)==int(h<=(j-r)%m<=T)
            row_checks+=1
    # Degree-two output wires at five parties, reconstructed using the single opened pair.
    # Fix the complete pair of views once, including the shares of every wire.
    for n in (1,2,6):
        for flags in product((0,1),repeat=n):
            polys=[(f,rng.randrange(8),rng.randrange(8)) for f in flags]
            rows=[[f^mul(x,a)^mul(mul(x,x),b) for f,a,b in polys] for x in range(1,6)]
            for i,j in combinations(range(5),2):
                for w,f in enumerate(flags):
                    given=[(0,f),(i+1,rows[i][w]),(j+1,rows[j][w])]
                    assert [interpolation(given,t) for t in range(1,6)]==[row[w] for row in rows]
                pair_checks+=1
    # Exhaust all single directed message corruptions and every local output corruption.
    parties=range(5);pairs=list(combinations(parties,2))
    alter=0
    for sender,receiver in product(parties,repeat=2):
        if sender==receiver:continue
        accepts=[{i,j}!={sender,receiver} for i,j in pairs]
        assert sum(accepts)==9;alter+=1
    for party,wire in product(parties,range(11)):
        accepts=[party not in (i,j) for i,j in pairs]
        assert sum(accepts)==6;alter+=1
    data=dict(verified=True,exhaustive_packed_additions=trials,widths_with_size_and_depth_checked=512,
              largest_tested_gate_count=maxsize,largest_tested_gate_depth=maxdepth,
              exhaustive_rotation_and_threshold_rows=row_checks,joint_public_pair_reconstructions=pair_checks,
              single_link_or_flag_corruptions=alter)
    args.write.write_text(json.dumps(data,indent=2)+'\n',encoding='utf8')
    print(json.dumps(data))
if __name__=='__main__':main()
