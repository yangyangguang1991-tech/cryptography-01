"""Integer verifier for the cross-site physical strategy. Python 3.10+."""
from itertools import product
from collections import defaultdict
from math import factorial, prod, isqrt
from pathlib import Path
from time import perf_counter

root = Path(__file__).resolve().parent
K = 179
N = 90
D = 387
R = 10_000
H = 4*D*D*R*K
stamp = perf_counter()
log = lambda *items: print(*items, 't', round(perf_counter()-stamp,2), flush=True)

def put(d,k,x,y):
    if x==0 and y==0:
        return
    a,b = d.get(k,(0,0))
    if a+x or b+y:
        d[k] = a+x,b+y
    else:
        del d[k]


def phase(x,y,n):
    return ((x,y),(-y,x),(-x,-y),(y,-x))[n%4]


def adjoint(A):
    return {(i,j):(x,-y) for (j,i),(x,y) in A.items()}


def multiply(A,B):
    C = {}
    for (i,j),(a,b) in A.items():
        for (q,k),(c,d) in B.items():
            if q == j:
                put(C,(i,k),a*c-b*d,a*d+b*c)
    return C


def reflection(side,branch):
    if side==0:
        isolated=[(0,1,-1),(6,11,-1),(7,10,-1)]
        left, right = [2,4,8],[3,5,9]
        block = [[191,238,238],[-238,289,-98],[238,98,-289]]
    else:
        isolated=[(0,3,-1),(7,11,-1),(8,10,1)]
        left, right = [1,2,6],[4,5,9]
        block = [[289,-98,-238],[98,-289,238],[238,238,191]]
    B = {(i,j):(0,D*s*(-1)**branch) for i,j,s in isolated}
    for a,i in enumerate(left):
        for b,j in enumerate(right):
            B[i,j] = block[a][b],0
    d, e = (0,0,2),(0,-1,1)
    u = ([d[b]+e[t*(k+1)] for b,t,k in product(range(3),range(2),range(2))]
         if not side else
         [-d[s*(j+1)]-e[h] for s,j,h in product(range(2),range(2),range(3))])
    if branch:
        B = {(i,j):phase(x,y,u[i]-u[j]) for (i,j),(x,y) in B.items()}
    B.update(adjoint(B))
    assert B == adjoint(B)
    assert multiply(B,B) == {(i,i):(D*D,0) for i in range(12)}
    return B


raw = list(product(range(2),range(2),range(3)))
modes = [{(0,t,t):1,(1,t,2*t):s} for s in (1,-1) for t in (0,1)]
modes += [{(k,t,h):1} for k,t,h in raw if h != t*(1+k)]
charge = []
for m in modes:
    c = {(t,int(h>0)) for k,t,h in m}
    assert len(c)==1
    charge.append(c.pop())
base = {(side,a):reflection(side,a) for side,a in product(range(2),repeat=2)}


def emitter(side,w):
    op = {}
    index = int(w[1])
    if w[0]=='d':
        op[index,index]=0
    else:
        (i,j) = ((index,index+2) if side==0 else ((0,index+1) if index<2 else (1,2)))
        assert w[0] in 'xy' and j<4-side
        op[i,j] = int(w[0]=='y')
        op[j,i] = -op[i,j]
    terms = []
    for l,src in enumerate(modes):
        for h,dst in enumerate(modes):
            value = {}
            for (k,t,c),u in src.items():
                for (j,z,b),v in dst.items():
                    if j != k or ((t != z) if side else (c != b)):
                        continue
                    key = (b,c) if side else (2*z+k,2*t+k)
                    if key in op:
                        put(value,0,*phase(u*v*(2//len(dst)),0,op[key]))
            if value:
                terms.append((l,h,*value[0]))
    return terms


def definitions():
    groups = defaultdict(dict)
    rows=(root/'rot.dat').read_text('ascii').splitlines()
    assert len(rows)==1212
    for line in rows:
        side,d,w,a,i,j,x,y = line.split()
        assert side in ('0','1') and d in ('0','1') and a in ('0','1')
        assert 0<=int(i)<12 and 0<=int(j)<12
        assert (int(i)%2!=int(j)%2 if side=='0' else (int(i)//3)%2!=(int(j)//3)%2)
        idx = (int(side),int(d),w,int(a))
        assert (int(i),int(j)) not in groups[idx]
        groups[idx][int(i),int(j)] = int(x),int(y)
    for (side,d,w,a),B in list(groups.items()):
        if d:
            assert a == 0
            groups[side,d,w,1] = adjoint(B)
        else:
            assert B == adjoint(B)
    jumps = defaultdict(dict)
    for (side,d,w,a),Z in groups.items():
        M,L = base[side,a^d],base[side,a]
        B = {k:(D*D*x,D*D*y) for k,(x,y) in Z.items()}
        for k,(x,y) in multiply(multiply(M,Z),L).items():
            put(B,k,-x,-y)
        assert multiply(M,B) == {k:(-x,-y) for k,(x,y) in multiply(B,L).items()}
        for l,h,u,v in emitter(side,w):
            for f in range(2):
                A = jumps[side,a,l+12*f,h+12*(f^d)]
                for k,(x,y) in B.items():
                    put(A,k,u*x-v*y,u*y+v*x)
    for (side,a,l,h),B in jumps.items():
        d = l//12 ^ h//12
        C = adjoint(jumps[side,a^d,h,l])
        assert B.keys()==C.keys()
        for k,(x,y) in B.items():
            u,v=C[k]
            assert x*len(modes[h%12])==u*len(modes[l%12])
            assert y*len(modes[h%12])==v*len(modes[l%12])
    return jumps


def active(side,a,l,h,A):
    change = (a ^ (l//12) ^ (h//12)) if not side else a
    bycol = [[] for _ in range(12)]
    for (i,j),(x,y) in A.items():
        assert 0<=i<12 and 0<=j<12
        bycol[j].append((i,x,y))
    out = []
    for b,c in product(range(12),repeat=2):
        if side:
            out.append(tuple((144*change+12*b+j,x*(-1)**(b%2),y*(-1)**(b%2)) for j,x,y in bycol[c]))
        else:
            out.append(tuple((144*change+12*j+c,x*(-1)**(c//3),y*(-1)**(c//3)) for j,x,y in bycol[b]))
    return out


def transition_tables():
    jumps = definitions()
    tables = {}
    for side,e,a in product(range(2),repeat=3):
        u = (a^e) if side else a
        L = active(side,a,0,0,base[side,u])
        T = [[] for _ in range(24)]
        for (s,b,l,h),B in jumps.items():
            if s==side and b==u and B:
                A = active(side,a,l,h,B)
                T[l].append((h,A,(-1)**((e^(l//12))*side*(l//12 ^ h//12))))
        for row in T:
            row.sort(key=lambda a:a[0])
        tables[side,e,a] = L,T
    return tables

def initial():
    z={}
    centres=list(product(range(2),range(3),range(2)))
    data=(root/'state.dat').read_text('ascii')
    assert len(data.splitlines())==8500
    for line in data.splitlines():
        word,real,imag=line.split()
        assert word[0] in 'ABCDEFGHIJKL' and all('c'<=w<='x' for w in word[1:])
        j,b,s=centres[ord(word[0])-65]
        x=[0]*24
        for v in word[1:]:
            x[ord(v)-97]+=1
        x[1]=N-int(b>0)-sum(x[l]*charge[l%12][0] for l in range(2,24))
        assert x[1]+s+sum(x[l]*charge[l%12][1] for l in range(2,24)) == N
        x[0]=K-sum(x)
        assert min(x)>=0 and max(x[12:])<=1
        re,im=int(real),int(imag)
        for l,n in enumerate(x):
            if not n:
                continue
            y=x[:];y[l]-=1
            col=z.setdefault(bytes(y),{})
            for (k,t,h),v in modes[l%12].items():
                for a in (0,1):
                    phase0=v*(-1)**(sum(y[12:l])+a*(l//12))
                    key=144*a+12*(4*b+2*t+k)+6*s+3*j+h
                    put(col,key,re*phase0,im*phase0)
    return z


def apply(side,z,include=False,linear=True):
    out={}
    for x,row in z.items():
        e=sum(x[12:])%2
        U,V=tables[side,e,0],tables[side,e,1]
        if include:
            col=out.setdefault(x,{})
            LO,LP=U[0],V[0]
            for j,(r,s) in row.items():
                r*=H//D;s*=H//D
                for i,u,v in (LO[j] if j<144 else LP[j-144]):
                    put(col,i,r*u-s*v,r*v+s*u)
        if not linear:
            continue
        for l,count in enumerate(x):
            if not count:
                continue
            changes0=U[1][l]
            changes1=V[1][l]
            for (h,Z0,c),(hh,Z1,cc) in zip(changes0,changes1,strict=True):
                assert h==hh and c==cc
                n=x[h]+(h!=l)
                if h>=12 and n>1:
                    continue
                y=bytearray(x)
                y[l]-=1;y[h]+=1
                key=bytes(y)
                sign=c*(-1)**(sum(x[12:l])+sum(y[12:h]))
                col=out.setdefault(key,{})
                factor=sign*n
                for j,(r,s) in row.items():
                    for i,u,v in (Z0[j] if j<144 else Z1[j-144]):
                        put(col,i,factor*(r*u-s*v),factor*(r*v+s*u))
    return {k:v for k,v in out.items() if v}


def amplitude(x):
    n=factorial(K-1)//prod(factorial(v) for v in x)
    return n<<(sum(x[:4])+sum(x[12:16]))


def inner(z,w):
    if len(w)<len(z):
        return inner(w,z)
    total=0
    for x,row in z.items():
        target=w.get(x)
        if not target:
            continue
        acc=0
        for j,(a,b) in row.items():
            u,v=target.get(j,(0,0))
            acc+=a*u+b*v
        if acc:
            total+=amplitude(x)*acc
    return total


def merge(z,w,t=1):
    out={}
    for x,row in z.items():
        out[x]={j:(r*t,s*t) for j,(r,s) in row.items()}
    for x,row in w.items():
        col=out.setdefault(x,{})
        for j,(a,b) in row.items():
            put(col,j,a,b)
    return out


def size(z):
    return len(z),sum(map(len,z.values()))


tables=transition_tables()

def verify():
    z=initial()
    log('initial',size(z))
    W=inner(z,z)*H**4
    assert W>0 and type(W) is int
    B=apply(0,z,True,False)
    C=apply(1,z,True,False)
    X=apply(0,z)
    Y=apply(1,z)
    U=merge(merge(z,B,H),X)
    V=merge(merge(z,C,H),Y)
    A0=inner(U,V)*H**2
    log('first',size(X),size(Y),A0*10**16//W)
    del U,V,z,B,C
    A1=B4=C3=E3=0
    def dotJ(u,v):
        total=0
        for k in u.keys()&v.keys():
            e=sum(k[12:])%2
            left=tables[0,e,0][0],tables[0,e,1][0]
            right=tables[1,e,0][0],tables[1,e,1][0]
            acc=0
            # Re < J u, T v >, omitting the two common scales 1/D
            out={}
            for j,(r,s) in u[k].items():
                for i,x,y in left[j//144][j%144]:
                    put(out,i,r*x-s*y,r*y+s*x)
            for j,(r,s) in v[k].items():
                for i,x,y in right[j//144][j%144]:
                    t0=out.get(i)
                    if t0:
                        acc+=t0[0]*(r*x-s*y)+t0[1]*(r*y+s*x)
            total+=amplitude(k)*acc
        return total
    WH=[]
    for side,T in enumerate((X,Y)):
        F=apply(side,T,True,False)
        G=apply(1-side,T,True,False)
        A1 += H*inner(T,F)+inner(F,G)
        del F
        log('computing second',side)
        J=apply(side,T)
        log('second',side,size(J))
        C3+=H*inner(J,T)+inner(J,G)
        del G
        O=apply(side,(Y,X)[side],True,False)
        E3+=inner(J,O)
        del O
        B4+=inner(J,J)
        WH.append(J)
    del X,Y
    for tag,x in zip(('A0','A1','C3','E3','B4'),(A0,A1,C3,E3,B4)):
        assert type(x) is int
        print(tag,x*10**15//W)
    # Joint success >= (A0 + A1/2 - C3/8 - E3/2 - 113 B4/200)/4
    # Here the last charge consists of 63/200 + 1/8 + 1/8.
    L=200*A0+100*A1-25*C3-100*E3-113*B4
    gap=L-400*W
    log('coarse L',L*10**15//W,'pass',gap>0 and K*gap**2>(400*W)**2)
    # Retain +<X^2, JT Y^2>/4 exactly and use 11 B4/25 for other losses.
    JT=dotJ(*WH)
    Q=D**2
    L=Q*(200*A0+100*A1-25*C3-100*E3-88*B4)+50*JT
    assert type(JT) is type(L) is int
    print('JT',JT*10**15//(Q*W))
    print('lower score',L*10**15//(800*Q*W))
    gap=L-400*Q*W
    assert gap>0 and K*gap**2>(400*Q*W)**2
    log('STRICT ADVANTAGE',K)
if __name__=='__main__':
    if not __debug__:raise RuntimeError('enable assertions')
    verify()
