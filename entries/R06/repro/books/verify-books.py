"""Verify every orbit and every column certificate with integer arithmetic."""
from fractions import Fraction as F
from importlib import import_module
from itertools import product
from pathlib import Path
import gzip
import json
import numpy as np

core=import_module('field-books')
root=Path(__file__).resolve().parent
unit=232792560*14


def read(name): return json.loads((root/name).read_bytes())


def check_orbits(records):
    a,b,s=(records[key].astype(np.uint64) for key in ('a','b','s'))
    assert np.all((a>0)&(b>0)&((a&b)==0))
    keys=(a<<16)+b
    assert len(np.unique(keys))==len(keys)
    least=keys.copy()
    fixed=np.zeros(len(a),dtype=int)
    masks=np.arange(65536,dtype=np.uint32)
    vertices=list(product(range(4),repeat=2))
    for bits in product(range(2),repeat=5):
        l,r,L,R,sw=bits
        def action(x,light,heavy):return (x^light) if x<2 else (x^heavy)
        def mapping(i,j,p,q):
            v,w=action(i,p,r),action(j,q,R)
            return (w,v) if sw else (v,w)
        # Light relabels on Bob are determined by Alice and the common heavy relabel.
        alice=[vertices.index(mapping(i,j,l,L)) for i,j in vertices]
        bob=[vertices.index(mapping(i,j,l^r,L^R)) for i,j in vertices]
        entries={(i,j):z for i,j,z,w in core.cells(2,False)}
        transform={}
        for (i,j),z in entries.items():
            other=entries[alice[i],bob[j]]
            assert transform.setdefault(z,other)==other
        assert len(set(transform.values()))==len(transform)==100
        trans=np.zeros(65536,dtype=np.uint64)
        for i,x in enumerate(alice): trans+=((masks>>i)&1).astype(np.uint64)<<x
        A=trans[a];B=trans[b]
        for k in ((A<<16)+B,(B<<16)+A):
            least=np.minimum(least,k);fixed+=(k==keys)
    assert np.all(keys==least) and np.all(fixed*s==64)
    assert int(s.sum())==3**16-2*2**16+1==42915650


def positive(P,Q):
    # Rational enclosures decide almost all quadratic signs. Ambiguous ones
    # are decided by the integer-square test, including cancellation to zero.
    assert max(abs(P).max(initial=0),abs(Q).max(initial=0))<2**53
    lo=128*P+np.where(Q>0,181,182)*Q
    hi=128*P+np.where(Q>0,182,181)*Q
    result=lo>0
    for i in np.flatnonzero((lo<=0)&(hi>0)):
        result[i]=core.sign((int(P[i]),int(Q[i])))>0
    return result


def max_column(U,V,P,Q):
    t=np.arange(len(P))
    ok=P+Q>0
    assert ok.any(axis=1).all() and ((U==0)&(V==0))[~ok].all()
    estimate=(U+np.sqrt(2.)*V)/np.where(ok,P+np.sqrt(2.)*Q,1)
    best=np.argmax(np.where(ok,estimate,-1),axis=1)
    for j in range(P.shape[1]):
        x=U[:,j]*P[t,best]+2*V[:,j]*Q[t,best]-U[t,best]*P[:,j]-2*V[t,best]*Q[:,j]
        y=V[:,j]*P[t,best]+U[:,j]*Q[t,best]-V[t,best]*P[:,j]-U[t,best]*Q[:,j]
        best[positive(x,y)&ok[:,j]]=j
    return tuple(Z[t,best] for Z in (U,V,P,Q))


def family(mode,reps,dictionary):
    weighted=mode=='weighted'
    one=read(mode+'-single.json')
    assert [(a,b) for a,b,_ in one]==list(product(range(1,16),repeat=2))
    for a,b,values in one:
        active=sorted({z for i,j,z,_ in core.cells(1,weighted) if a>>i&1}
                      &{z for i,j,z,_ in core.cells(1,weighted) if b>>i&1})
        theta={z:dictionary[idx] for z,idx in zip(active,values,strict=True)}
        assert core.check(a,b,theta,1,weighted)
    codes=np.frombuffer(gzip.decompress((root/(mode+'-codes.bin.gz')).read_bytes()),dtype='<u2')
    exceptions=({(a,b):v for a,b,v in read('weighted-exceptions.json')} if weighted else {})
    seen=set()
    rows=core.cells(2,weighted)
    sets=[0]*100
    for i,j,z,w in rows:sets[z]|=1<<i
    zs=[z for z in range(100) if sets[z].bit_count()>1]
    R=np.array([sets[z] for z in zs],dtype='int32')
    slots={z:index for index,z in enumerate(zs)}
    tables=[]
    for theta in dictionary:
        inv=core.inv(theta)
        vals=[k*unit for k in (*theta,*inv)]
        assert all(k.denominator==1 for k in vals)
        tables.append(list(map(int,vals)))
    tables=np.asarray(tables,dtype='int64')
    assert np.abs(tables).max()<2**41 and max(abs(w[0])+abs(w[1]) for _,_,_,w in rows)<=2
    position=0
    batches=0
    for start in range(0,len(reps),4096):
        a,b=(reps[k][start:start+4096].astype('int32') for k in ('a','b'))
        active=((a[:,None]&R)!=0)&((b[:,None]&R)!=0)
        counts=active.sum(axis=1)
        special=np.array([(int(i),int(j)) in exceptions for i,j in zip(a,b)])
        lengths=np.where(special,1,counts)
        offsets=position+np.cumsum(lengths)-lengths
        for row in np.flatnonzero(special):
            i,j=int(a[row]),int(b[row])
            assert codes[offsets[row]]==65535
            ids=[zs[h] for h in np.flatnonzero(active[row])]
            theta={h:core.unpack(v) for h,v in zip(ids,exceptions[i,j],strict=True)}
            assert core.check(i,j,theta)
            seen.add((i,j))
        a,b,active,offsets=(v[~special] for v in (a,b,active,offsets))
        position+=int(lengths.sum())
        pointers=np.where(active,offsets[:,None]+np.cumsum(active,axis=1)-1,0)
        indices=codes[pointers]
        assert np.all(indices[active]<len(tables))
        index=np.where(active,indices,0)
        A,B,C,E,U,V,W,Y=[np.zeros((len(a),16),dtype='int64') for _ in range(8)]
        for i,j,z,(u,v) in rows:
            ai=(a>>i)&1; bi=(b>>i)&1
            A[:,j]+=ai*u;B[:,j]+=ai*v;C[:,j]+=bi*u;E[:,j]+=bi*v
            if z not in slots:continue
            k=slots[z]
            P,Q,H,J=tables[index[:,k]].T
            useA=ai*active[:,k];useB=bi*active[:,k]
            U[:,j]+=useA*(P*u+2*Q*v);V[:,j]+=useA*(Q*u+P*v)
            W[:,j]+=useB*(H*u+2*J*v);Y[:,j]+=useB*(J*u+H*v)
        lhs=max_column(U,V,C,E);rhs=max_column(W,Y,A,B)
        for point in zip(*lhs,*rhs):
            a0,a1,b0,b1,c0,c1,d0,d1=map(int,point)
            p=(b0*d0+2*b1*d1)*unit**2-(a0*c0+2*a1*c1)
            q=(b0*d1+b1*d0)*unit**2-(a0*c1+a1*c0)
            assert core.sign((p,q))>=0,(mode,start)
        batches+=1
    assert seen==set(exceptions) and position==len(codes)
    return dict(single_overlapping_pairs=len(one),two_orbits=len(reps),two_ordered_pairs=int(reps['s'].sum()),
                exceptional_quadratic_certificates=len(seen),stream_entries=len(codes),batches=batches)


if __name__=='__main__':
    assert __debug__ and 181**2<2*128**2<182**2
    reps=np.frombuffer(gzip.decompress((root/'alice-orbits.bin.gz').read_bytes()),
                       dtype=np.dtype([('a','<u2'),('b','<u2'),('s','u1'),('rule','u1')]))
    check_orbits(reps)
    dictionary=[(F(n*a,d),F(n*b,d)) for n,d,a,b in read('quadratic-weights.json')]
    assert all(core.sign(t)>0 for t in dictionary)
    report={m:family(m,reps,dictionary) for m in ('uniform','weighted')}
    report.update(automorphisms_with_logical_exchange=64,support_edges=196,exact=True)
    (root/'book-checks.json').write_text(json.dumps(report,indent=2)+'\n',encoding='utf8')
    print(json.dumps(report),flush=True)
