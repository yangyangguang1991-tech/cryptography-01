"""Orthogonal sparse actions, state residual and moment evaluation."""
from rotation import *
from scipy.sparse import vstack
from math import comb
def size(z):return (z.shape,z.nnz)
class Vector(Family):
 def __init__(self,path,K=179,N=90):
    path=Path(path)
    sim.d=path
    super().__init__(K,N,rawdata(path/'state.dat'))
    self.Z=sparse(self.Z@csc_matrix(self.a0[:,None])).tocsc()
    self.n=1
    self.tags=list(self.words)
 def op(self,source,side):
    col,oi,V=self.pack(source)
    out=[]
    nn=0
    T=csc_matrix((1,1),dtype=complex)
    labels=list(self.occ)
    for e in range(2):
        odd=np.array([sum(x[12:])%2 for x in labels])
        for m,t,M in self.ops[side][1]:
            changes=[(l+12*f,h+12*(f^m),t[h,l]) for h,l in zip(*np.nonzero(t)) for f in range(2)]
            rows=[];vals=[]
            for n in oi[odd[oi]==e]:
                x=labels[n]
                for l,h,val in changes:
                    if not x[l] or (h>=12 and x[h] and l!=h):continue
                    y=list(x);y[l]-=1
                    p=(sum(y[12:l])+sum(y[12:h])+side*m*(e^(l//12)))%2
                    y[h]+=1
                    w=self.occ.setdefault(tuple(y),len(self.occ))
                    rows.append((n,w));vals.append((-1)**p*sqrt(x[l]*y[h])*val)
            a,b=np.array(rows).T
            weights=np.array(vals)
            X=(M[e]@V).tocoo()
            J=np.argsort(oi[X.col])
            positions=oi[X.col[J]]
            lo,hi=np.searchsorted(positions,a),np.searchsorted(positions,a+1)
            r=np.repeat(np.arange(len(a)),hi-lo)
            idx=J[lo[r]+np.arange(len(r))-np.repeat(np.cumsum(hi-lo)-(hi-lo),hi-lo)]
            out.append((weights[r]*X.data[idx],None,288*b[r]+X.row[idx],col[X.col[idx]]))
            nn+=len(r)
            if nn>4000000:
                T.resize((288*len(self.occ),1))
                T=T+self.merge(out);out=[];nn=0
    T.resize((288*len(self.occ),1))
    if out:T=T+self.merge(out)
    T.data[abs(T.data)<1e-14]=0;T.eliminate_zeros()
    return T.tocsc()
 def add(self,*terms):
    shape=(288*len(self.occ),1)
    Y=csc_matrix(shape,dtype=complex)
    for Z in terms:
        Z.resize(shape);Y=Y+Z
    return Y
 def inner(self,X,Y):
    for z in [X,Y]:z.resize((288*len(self.occ),1))
    return np.sum(X.conj().multiply(Y)).real
 def init(self):
    self.T=[self.op(self.Z,i) for i in range(2)]
    self.O=[self.diag(self.Z,i,True) for i in range(2)]
    self.U=[self.add(self.T[i],self.O[i]) for i in range(2)]
    self.q=self.K*self.inner(*self.U)/4
    self.pr=self.K/2+sqrt(self.K)/2
    report('initial',self.q,self.q-self.pr,[size(z) for z in self.T])
 def moments(self):
    A1,B4,C3,upper=0.,0.,0.,0.
    for i,T in enumerate(self.T):
        F=self.diag(T,i)
        G=self.diag(T,1-i,True)
        O=self.diag(self.T[1-i],i)
        A1+=self.inner(F,G)
        W=self.op(T,i)
        C3+=self.inner(W,self.add(G,O))
        B4+=self.inner(W,W)
        report('moment',i,size(W),self.K*A1/8,self.K*C3/8,self.K*13*B4/32)
    q=self.q-self.pr+self.K*(A1-C3)/8; margin=self.K*13*B4/32
    report('bounds',q-margin,q+margin,'gain',q)
 def residual(self):
    R=self.diag(self.U[1],0,True)
    z=self.q
    for i,T in enumerate(self.T):
        G=self.diag(self.diag(T,1-i,True),i)
        z+=self.K*self.inner(T,G)/8
        H=self.add(G,self.U[1]*2) if i==0 else G
        S=self.op(H,i)
        R=self.add(R,S*.5)
        report('residual',i,size(S),size(R),z-self.pr)
    R=self.add(R*(self.K/4),-z*self.Z)
    self.project(R)
 def project(self,R):
    out=defaultdict(complex)
    keys=list(self.occ)
    # For each spectator row and decoded centre generate the full classes.
    options={}
    for a in range(288):
        flag=a//144;b=a//48%3;t=a//24%2;k=a//12%2
        s=a//6%2;j=a//3%2;h=a%3
        cen=chr(65+6*j+2*b+s)
        raw=leaf.index((k,t,h))
        choices=[]
        for l in np.flatnonzero(sim.R[raw]):
            q=l+flag*12
            choices.append((cen,int(b>0)+t,s+int(h>0),q,sim.R[raw,l]))
        options[a]=choices
    m=R.tocoo()
    group={}
    for idx,v in zip(m.row,m.data):
        if abs(v)<1e-11:continue
        p=idx//288
        if p not in group:
            x=keys[p]
            y1=self.N-sum(k*num[i%12][0] for i,k in enumerate(x))
            y2=self.N-sum(k*num[i%12][1] for i,k in enumerate(x))
            group[p]=x,y1,y2,''.join(chr(97+i)*k for i,k in enumerate(x) if i>1)
        x,y1,y2,suf=group[p]
        for c,q,r,h,f in options[idx%288]:
            if y1!=q or y2!=r or (h>=12 and x[h]):continue
            word=c+(suf if h<2 else ''.join(sorted(suf+chr(97+h))))
            out[word]+=v*f*sqrt((1+x[h])/self.K)*(-1)**sum(x[12:h])
    cur={k:v for k,v in out.items() if k in self.words}
    new={k:v for k,v in out.items() if k not in self.words}
    report('current',norm(list(cur.values())),'new',len(new),norm(list(new.values())))
    for n in range(10):
        b=sorted([abs(v) for k,v in new.items() if len(k)==n+1],reverse=True)
        if b:report('by n',n,len(b),b[:3],norm(b),norm(b[:100]))
    return new
if __name__=='__main__':
    u=Vector(sys.argv[1])
    u.init()
    if 'moment' in sys.argv:u.moments()
    if 'res' in sys.argv:u.residual()
