"""Optimize the local corrections for a fixed class vector, using the quadratic score."""
from trial import *
from scipy.sparse import vstack,kron,bmat
from scipy.linalg import eigh
from collections import defaultdict
def rawdata(file):
    return {f:complex(int(g),int(h)) for f,g,h in [l.split() for l in Path(file).read_text().splitlines()]}
def rawops(side,file):
    data=defaultdict(lambda:np.zeros((2,12,12),complex))
    for line in Path(file).read_text().splitlines():
        l,m,w,a,i,j,x,y=line.split()
        if int(l)==side:data[int(m),w][int(a),int(i),int(j)]=complex(int(x),int(y))
    for (d,w),Z in data.items():
        if d:Z[1]=Z[0].conj().T
    return data
def sparse(A):
    A=A.tocsr();A.data[abs(A.data)<1e-16]=0;A.eliminate_zeros();return A
def local(Z,side,b,od):
    C=Z.tocoo()
    a=C.col//144;u=C.col//12%12;v=C.col%12
    if side:u,v=v,u
    l=(a^(od[C.row]*side))==b
    return coo_matrix((C.data[l],(u[l],C.row[l]*12+v[l])),shape=(12,Z.shape[0]*12)).tocsr()
def nonloc(A,side,b,od):
    C=A.tocoo()
    a=b^(od[C.col//12]*side);u=C.row;v=C.col%12
    if side:u,v=v,u
    return coo_matrix((C.data,(C.col//12,a*144+12*u+v)),shape=(len(od),288)).tocsr()

class Rotation:
 def __init__(self,side,model,raw,extra=False):
    self.side=side
    self.K=model.K
    self.data=raw
    if extra:
        for m in range(2):
            for j in range(4-side):
                self.data[m,'d'+str(j)]
    self.list=list(self.data)
    self.M=len(self.list)
    self.ds=np.array([(-1)**(i//3 if side else i) for i in range(12)])
    self.do=np.array([(-1)**(i if side else i//3) for i in range(12)])
    self.P=[sim.refl(side,b) for b in range(2)]
    self.Q=[sim.refl(1-side,b) for b in range(2)]
    self.tr=[]
    for m,w in self.list:
        T=sim.watch(side,w)
        changes=[(l+12*f,h+12*(f^m),T[h,l]) for h,l in zip(*np.nonzero(T)) for f in range(2)]
        rows=[];cols=[];vals=[]
        for n,x in enumerate(model.L0):
            e=sum(x[12:])%2
            for l,h,val in changes:
                if not x[l] or (h>=12 and x[h] and l!=h):continue
                t=list(x);t[l]-=1
                p=(sum(t[12:l])+sum(t[12:h])+side*m*(e^(l//12)))%2
                t[h]+=1
                y=model.occ.setdefault(tuple(t),len(model.occ))
                rows.append(y);cols.append(n);vals.append((-1)**p*sqrt(x[l]*t[h])*val)
        self.tr.append((vals,(rows,cols)))
    self.basis()
 def basis(self):
    D=np.array(self.ds)
    pp=np.flatnonzero(D==1);nn=np.flatnonzero(D==-1)
    r=0;aa=[];bb=[];vv=[];old=[]
    for g,(d,w) in enumerate(self.list):
        for a in range(2-d):
            for i,j in zip(*np.nonzero(D[:,None]!=D)):
                if d==0 and D[i]!=1:continue
                for z in (1,1j):
                    L=np.zeros((2,12,12),complex)
                    L[a,i,j]=z
                    L[a^d,j,i]=np.conj(z)
                    L=np.array([(L[t]-self.P[t^d]@L[t]@self.P[t])/2 for t in range(2)])
                    for b,u,v in zip(*np.nonzero(L)):
                        aa.append((b^d)*144*self.M+u*12*self.M+g*12+v)
                        bb.append(r);vv.append(L[b,u,v]/self.K)
                    old.append((self.data[d,w][a,i,j]/z).real/10000)
                    r+=1
    T=coo_matrix((vv,(aa,bb)),shape=(2*144*self.M,r)).tocsr()
    self.basis0=[T[b*144*self.M:(b+1)*144*self.M] for b in range(2)]
    self.v0=np.array(old)
    self.r=r
 def initialize(self,V,od):
    self.od=od
    # V is the fixed state in the spectral branch coordinates
    self.B=[];self.Bh=[];H=0;self.goal=0
    for b in range(2):
        parts=[]
        for (d,w),tr in zip(self.list,self.tr):
            E=coo_matrix(tr,shape=(len(od),len(V))).tocsr()
            U=E@csc_matrix(V.reshape(len(V),288))
            a=b^d if not self.side else b
            W=local(sparse(csc_matrix(U)),self.side,a,od)
            parts.append(W.multiply(np.tile(self.do,len(od))[None,:]))
        W=vstack(parts).tocsr()
        Wt=W.conj().T.tocsr()
        self.B.append(W);self.Bh.append(Wt)
        # Quadratic form J(I+T), split by parity on the spectator pair
        G0=np.zeros((12*self.M,)*2,complex)
        G1=G0.copy()
        for e in (0,1):
            ii=np.flatnonzero(od==e)
            J=(12*ii[:,None]+np.arange(12)).ravel()
            L=W[:,J].tocsr()
            u0=L.multiply(np.tile(self.do,len(ii))[None,:]).tocsr()
            G0+=(u0@L.conj().T).toarray()
            M=kron(eye(len(ii),format='csr'),csc_matrix(self.Q[b^e].T*self.do[None,:]),format='csr')
            G1+=((L@M)@L.conj().T).toarray()
            del M
        Op=kron(csc_matrix(self.P[b]),csc_matrix(G0.T),format='csr')+kron(csc_matrix(self.P[b]*self.ds[None,:]),csc_matrix(G1.T),format='csr')
        S=self.basis0[b]
        H=H+(S.conj().T@(Op@S)).toarray().real
    assert norm((H-H.T).ravel())<1e-9
    self.hes=(H+H.T)*.5
    ev,B=eigh(self.hes)
    report('rot',self.side,self.M,self.r,'nnz',sum(p.nnz for p in self.B),'hes',ev[0],ev[-1],ev[-10])
    self.eigen=ev,B
 def lin(self,Z):
    out=np.zeros(self.r)
    for b in range(2):
        J=(local(Z,self.side,b,self.od)@self.Bh[b]).toarray()
        out+=(self.basis0[b].conj().T@J.ravel()).real
    return out
 def forward(self,x):
    Y=0
    for b in range(2):
        M=(self.basis0[b]@x).reshape(12,12*self.M)
        z=csc_matrix(M)@self.B[b]
        Y=Y+nonloc(z,self.side,b,self.od)
    return sparse(Y)
 def export(self,x):
    lines=[]
    T=np.array([(S@x).reshape(12,self.M,12).transpose(1,0,2) for S in self.basis0])
    for g,(m,w) in enumerate(self.list):
        for a in range(2-m):
            Z=T[m^a,g]*10000*self.K
            for i,j in zip(*np.nonzero(abs(Z)>.5)):
                z=Z[i,j]
                lines.append(f'{self.side} {m} {w} {a} {i} {j} {round(z.real)} {round(z.imag)}')
    return lines

class Pair:
 def __init__(self,path='v2.dat',rot=legacy/'rot.dat',K=179,N=90,extra=False):
    u=Family(K,N,words=rawdata(path));self.K=K
    self.A,self.B=[Rotation(side,u,rawops(side,rot),extra) for side in range(2)]
    od=np.array([sum(w[12:])%2 for w in u.occ])
    def branch(Z):
        V=(Z@u.a0).reshape(len(u.L0),2,144)
        return np.stack([V[:,0]+V[:,1],V[:,0]-V[:,1]],axis=1)/sqrt(2.)
    V=branch(u.Z)
    for r in self.A,self.B:r.initialize(V,od)
    def base(side):
        # Pad the embeddings after extending the coordinate space
        Z=u.diag(u.Z,side,True)
        Z=Z[:288*len(u.L0)]
        T=csc_matrix(branch(Z).reshape(len(u.L0),288))
        T.resize((len(od),288))
        return T
    L,M=base(0),base(1)
    self.a0=np.sum(L.conj().multiply(M)).real
    self.goal=self.A.lin(M),self.B.lin(L)
    self.A.goal,self.B.goal=self.goal
    self.A.orig=self.A.forward(self.A.v0)
    self.B.orig=self.B.forward(self.B.v0)
    self.value(self.A.v0,self.B.v0,verbose=True)
 def value(self,x,y,verbose=False):
    A,B=self.A,self.B
    aa=x@A.goal;bb=y@B.goal
    cx=x@A.hes@x/2;cy=y@B.hes@y/2
    xy=y@B.lin(A.forward(x))
    if verbose:report('components',np.array([self.a0,aa,bb,cx,cy,xy])/4)
    p=(self.a0+aa+bb+cx+cy+xy)/4
    return self.K*(p-.5)-.5*sqrt(self.K)
 def solve(self,rho=1e-5,it=10):
    A,B=self.A,self.B
    x=A.v0;y=B.v0
    def update(U,V,y):
        ev,R=U.eigen
        target=U.goal+U.lin(V.forward(y))
        shrink=rho
        v=R@((R.T@target)/(shrink-ev))
        return v
    for j in range(it):
        x=update(A,B,y)
        y=update(B,A,x)
        if j in (0,1,3,it-1):report('iteration',j,rho,self.value(x,y),norm(x),norm(y))
    return x,y
 def emit(self,name,x,y):
    Path(name).write_text('\n'.join(self.A.export(x)+self.B.export(y))+'\n')
if __name__=='__main__':
    pair=Pair('v2.dat',extra=False)
    for j,rho in enumerate((1e-4,1e-5,1e-6,1e-7,1e-8)):
        x,y=pair.solve(rho,8)
        pair.emit(f'd{j}.dat',x,y)
