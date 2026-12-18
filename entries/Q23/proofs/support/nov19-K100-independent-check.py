"""Independent exact audit of the K100 necessary-moment witness.

Reimplements word rewriting, true pair orbits, column orbit values,
Reynolds averaging, matrix inversion, and principal-minor PSD tests.
Only the candidate sector N/G matrices are obtained from the frozen reduced
coefficient module; their origin is irrelevant once all lifted entries and
PSD are checked independently. Never writes outside nov19-K100-*.
"""
from fractions import Fraction as F
from itertools import product, permutations, combinations
from pathlib import Path
from math import prod
import json, hashlib, random, time
from npa_reduced_general import evaluate_exact

ROOT=Path(__file__).resolve().parent
SRC=ROOT/'nov19-algebra-K100-h130-exact-witness.json'

def normal(w):
    w=list(w);sg=1
    while True:
        for i in range(len(w)-1):
            if w[i]==w[i+1]:
                del w[i:i+2];break
            if w[i][0]=='c' and w[i+1][0]=='b':
                if w[i][1]!=w[i+1][1]:sg=-sg
                w[i],w[i+1]=w[i+1],w[i];break
        else:return sg,tuple(w)

def rename(w):
    names={};out=[]
    for kind,j in w:
        if j not in names:names[j]=len(names)
        out.append((kind,names[j]))
    return tuple(out)

def canon(w):
    options=[]
    for r,s in product(range(2),repeat=2):
        v=w[::-1] if r else w
        if s:v=tuple(('b' if kind=='c' else 'c',j) for kind,j in v)
        sign,v=normal(v);options.append((rename(v),sign))
    key=min(a for a,b in options);signs={b for a,b in options if a==key}
    return (0,()) if len(signs)==2 else (signs.pop(),key)

def basis(n):
    out=[()]+[((kind,i),) for kind in 'bc' for i in range(n)]
    out += [((kind,i),(kind,j)) for kind in 'bc' for i in range(n) for j in range(n) if i!=j]
    out += [(('b',i),('c',j)) for i in range(n) for j in range(n)]
    assert len(out)==3*n*n+1 and len(set(out))==len(out)
    return out

def pair_pattern(u,v):
    joined=rename(u+v)
    return joined[:len(u)],joined[len(u):]

def falling(n,r):return prod(n-i for i in range(r))

def determinant(A):
    a=[list(row) for row in A];n=len(a);ans=F(1)
    for j in range(n):
        pivot=next((i for i in range(j,n) if a[i][j]),None)
        if pivot is None:return F(0)
        if pivot!=j:a[pivot],a[j]=a[j],a[pivot];ans=-ans
        d=a[j][j];ans*=d
        for i in range(j+1,n):
            if a[i][j]:
                c=a[i][j]/d
                for k in range(j+1,n):a[i][k]-=c*a[j][k]
    return ans

def psd_all_minors(A):
    n=len(A);assert all(A[i][j]==A[j][i] for i in range(n) for j in range(n))
    count=0;rank=0
    for size in range(1,n+1):
        for indices in combinations(range(n),size):
            value=determinant([[A[i][j] for j in indices] for i in indices])
            assert value>=0,('negative principal minor',indices,value)
            count+=1
            if value>0:rank=max(rank,size)
    return dict(dimension=n,principal_minors=count,rank=rank)

def inverse(A):
    n=len(A);a=[list(row)+[F(i==j) for j in range(n)] for i,row in enumerate(A)]
    for col in range(n):
        pivot=next(i for i in range(col,n) if a[i][col]);a[col],a[pivot]=a[pivot],a[col]
        d=a[col][col];a[col]=[x/d for x in a[col]]
        for i in range(n):
            if i!=col:
                c=a[i][col];a[i]=[x-c*y for x,y in zip(a[i],a[col])]
    return [row[n:] for row in a]

def mm(A,B):return [[sum(x*y for x,y in zip(row,col)) for col in zip(*B)] for row in A]

def group_pattern(w,colors):
    names={};out=[]
    for kind,j in w:
        g=colors[j];names.setdefault(g,{})
        names[g].setdefault(j,len(names[g]))
        out.append((kind,g,names[g][j]))
    return tuple(out)

def specs(K):
    b=lambda j:('b',j);c=lambda j:('c',j)
    ident=tuple(range(4));swap02=(2,1,0,3)
    syms=[]
    for a,bv in product(range(2),repeat=2):
        p=list(ident)
        if a:p[0],p[2]=p[2],p[0]
        if bv:p[1],p[3]=p[3],p[1]
        syms.append((tuple(p),(-1)**(a+bv)))
    anti=[]
    for q in permutations((0,2,3)):
        p=list(ident)
        for i,j in zip((0,2,3),q):p[i]=j
        anti.append((tuple(p),(-1)**sum(q[i]>q[j] for i in range(3) for j in range(i+1,3))))
    raw=[('trivial',(K,),1,[0,0,0,0],[(ident,1)],
          [(),(b(0),),(c(0),),(b(0),c(0)),(b(0),b(1)),(b(0),c(1)),(c(0),c(1))]),
         ('standard',(K-1,1),1,[0,0,1,0],[(ident,1),(swap02,-1)],
          [(b(0),),(c(0),),(b(0),c(0)),(b(0),b(2)),(b(0),c(2)),(c(0),c(2)),(b(0),b(1)),(b(0),c(1)),(c(0),c(1))]),
         ('symmetric',(K-2,2),2,[0,0,1,1],syms,
          [(b(0),b(1)),(b(0),c(1)),(c(0),c(1))]),
         ('antisymmetric',(K-2,1,1),1,[0,0,1,2],anti,
          [(b(0),b(2)),(b(0),c(2)),(c(0),c(2))])]
    for name,sizes,factor,groups,perms,seeds in raw:
        columns=[]
        for seed in seeds:
            counts={}
            for perm,sign in perms:
                key=group_pattern(tuple((kind,perm[j]) for kind,j in seed),groups)
                counts[key]=counts.get(key,0)+sign
            col={}
            for key,count in counts.items():
                if count:
                    rs=[len({j for _,h,j in key if h==g}) for g in range(len(sizes))]
                    orbit_size=prod(falling(n,r) for n,r in zip(sizes,rs))
                    col[key]=F(count*factor*sizes[0]*(sizes[0]-1),orbit_size)
            columns.append(col)
        yield name,sizes,columns

def lifted_entry(u,v,sizes,columns,C,K):
    r=len({j for _,j in u+v});total=F(0);mass=0
    for colors in product(range(len(sizes)),repeat=r):
        remaining=list(sizes);ways=1
        for g in colors:
            ways*=remaining[g];remaining[g]-=1
        if not ways:continue
        pu=group_pattern(u,colors);pv=group_pattern(v,colors)
        vu=[col.get(pu,F(0)) for col in columns];vv=[col.get(pv,F(0)) for col in columns]
        total+=ways*sum(vu[i]*C[i][j]*vv[j] for i in range(len(vu)) for j in range(len(vv)))
        mass+=ways
    assert mass==falling(K,r)
    return total/mass

def main():
    start=time.time();data=json.loads(SRC.read_text());K=data['K'];den=int(data['denominator'])
    assert K==100 and den>0
    h=F(data['target_eigenvalue']);assert h==130
    keys=tuple(tuple(tuple(p) for p in w) for w in data['keys'])
    y=tuple(F(int(v),den) for v in data['numerators']);vals=dict(zip(keys,y))
    assert len(keys)==len(y)==19 and y[0]==1
    def mean(w):
        sg,key=canon(w);return sg*vals[key] if sg else F(0)
    hw=lambda j:[(('b',j),),(('c',j),),(('b',j),('c',j))]
    basis4=basis(4);patterns=sorted({pair_pattern(u,v) for u in basis4 for v in basis4})
    assert len(patterns)==148
    entry_count=sum(falling(K,len({j for _,j in u+v})) for u,v in patterns)
    assert entry_count==(3*K*K+1)**2
    # Matrix candidates are imported, but no moment/orbit/PSD helper is imported.
    module_keys,arrays=evaluate_exact(K,split_swap=False);assert module_keys==keys
    reconstructed=[F(0)]*len(patterns);frames=[F(0)]*len(patterns);reports=[]
    weights=(1,K-1,K*(K-3)//2,(K-1)*(K-2)//2)
    for (name,sizes,columns),array,weight in zip(specs(K),arrays,weights):
        n=len(columns)
        G=[[F(int(array[0,i,j])) for j in range(n)] for i in range(n)]
        N=[[sum(y[a]*int(array[a,i,j]) for a in range(19)) for j in range(n)] for i in range(n)]
        gcheck=psd_all_minors(G);assert gcheck['rank']==n
        ncheck=psd_all_minors(N)
        J=inverse(G);assert mm(G,J)==[[F(i==j) for j in range(n)] for i in range(n)]
        C=mm(mm(J,N),J)
        for i,(u,v) in enumerate(patterns):
            reconstructed[i]+=weight*lifted_entry(u,v,sizes,columns,C,K)
            frames[i]+=weight*lifted_entry(u,v,sizes,columns,J,K)
        reports.append(dict(sector=name,gram=gcheck,moment=ncheck))
    for (u,v),value,frame in zip(patterns,reconstructed,frames):
        assert value==mean(u[::-1]+v),(u,v,value,mean(u[::-1]+v))
        assert frame==F(u==v)
    # Explicit fresh labels test, summing every one of the 300 Hamiltonian terms.
    rng=random.Random(19112026);actual_basis=basis(K)
    representatives=[(),(('b',0),),(('c',0),),(('b',0),('c',0)),(('b',0),('b',1)),(('b',0),('c',1)),(('c',0),('c',1))]
    rows=representatives+rng.sample(actual_basis,120)
    for row in rows:
        w=row[::-1]
        assert sum((mean(w+t) for j in range(K) for t in hw(j)),F(0))==h*mean(w)
    H=sum((mean(t) for j in range(K) for t in hw(j)),F(0));assert H==h
    H2=sum((mean(s+t) for i in range(K) for s in hw(i) for j in range(K) for t in hw(j)),F(0))
    assert H2==h*h
    # Re-derive disagreement equality-pattern factors independently.
    dw=lambda i:[((('b',i),),1),((('c',i),),-1)]
    a=sum((s*t*mean(u+v) for i in range(K) for u,s in dw(i) for v,t in dw(i)),F(0))
    q=sum((s*t*mean(u+v) for i in range(K) for j in range(K) for u,s in dw(i) for v,t in dw(j)),F(0))
    # Five equality-pattern representatives can be counted independently by set partitions.
    dhd=F(0)
    triples={rename((('i',i),('j',j),('k',k))) for i,j,k in product(range(3),repeat=3)}
    assert len(triples)==5
    for triple in triples:
        i,j,k=[x[1] for x in triple];mult=falling(K,len({i,j,k}))
        dhd+=mult*sum((s*t*mean(u+v+w) for u,s in dw(i) for v in hw(j) for w,t in dw(k)),F(0))
    energy=dhd+K*q;r=K*a-q
    gram=[[a,q],[q,K*q-energy/4]];gram_report=psd_all_minors(gram)
    assert gram_report['rank']==2 and 4*K*r-energy>0
    assert energy>=0
    out=dict(passed=True,K=K,h=str(h),certificate_sha256=hashlib.sha256(SRC.read_bytes()).hexdigest(),
             basis_size=len(actual_basis),ordered_patterns=len(patterns),implied_entry_count=entry_count,
             sectors=reports,full_entry_lift_exact=True,identity_frame_exact=True,
             eigenstate_rows_directly_checked=len(rows),full_eigenstate_column_by_seven_orbits=True,
             H=str(H),H2=str(H2),variance=str(H2-H*H),disagreement_gram=gram_report,
             disagreement_a=str(a),disagreement_q=str(q),disagreement_r=str(r),
             disagreement_energy=str(energy),disagreement_energy_nonnegative=True,
             disagreement_refinement=str(4*K*r-energy),winning_value=str(F(1,4)+h/(4*K)),
             physical_realizability_claimed=False,elapsed_seconds=time.time()-start,
             independence='Imports only frozen candidate coefficient matrices; reimplements orbit columns and all verification operations.')
    (ROOT/'nov19-K100-independent-verification.json').write_text(json.dumps(out,indent=2)+'\n')
    print(json.dumps(out,indent=2))

if __name__=='__main__':main()
