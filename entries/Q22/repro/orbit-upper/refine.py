"""Numerical search only. Verification does not use any packages."""
import os,sys,json
os.environ['OPENBLAS_NUM_THREADS']='1'
os.environ['MKL_NUM_THREADS']='1'
from mobius import setup, entries, objective
import numpy as np
import scipy.sparse as sp
import time
from scipy.sparse.linalg import splu

def solve(config,file):
    blocks=setup(*config)
    n=[len(b) for _,b in blocks]
    print(config,'dims',n,flush=True)
    labels={():0}
    data=[]; ii=[]; jj=[]
    for l,(k,i,j,terms) in enumerate(entries(blocks)):
        for word,a in terms.items():
            data.append(a*(1 if i==j else np.sqrt(2.)))
            ii.append(l)
            jj.append(labels.setdefault(word,len(labels)))
    F=sp.csc_matrix((data,(ii,jj)),shape=(l+1,len(labels)))
    m=F.shape[1]-1
    print('shape',F.shape,'nnz',F.nnz,flush=True)
    c=np.zeros(m+1)
    for w,a in objective().items(): c[labels[w]]=a
    weights=np.concatenate([1/np.sqrt(np.array([len(y)*len(x) for j,y in enumerate(bl) for x in bl[:j+1]])*2**d) for d,bl in blocks])
    F1=sp.diags(weights)@F
    A=F1[:,1:].tocsr()
    b=F1[:,0].toarray().ravel()
    LU=splu((A.T@A).tocsc())
    print("lu",LU.nnz)
    heap=[]
    off=0
    for d in n:
        inds=np.tril_indices(d)
        sl=slice(off,off+d*(d+1)//2)
        inv=np.where(inds[0]==inds[1],1.,np.sqrt(2.))
        off=sl.stop
        heap.append((np.zeros((d,d)),inds,sl,inv))
    def positive(z):
        ans=np.empty_like(z)
        for B,idx,sl,inv in heap:
            B[idx]=z[sl]/inv
            ev,V=np.linalg.eigh(B)
            pos=ev>0
            A=V[:,pos]
            ans[sl]=((A*ev[pos])@A.T)[idx]*inv
        return ans
    X=positive(b)
    U=X*0
    rho=0.08
    start=time.time()
    best=10.
    for j in range(1,10001):
        if j in [6000,7500,8500,9500]:
            U*=2
            rho/=2
        x=LU.solve(A.T@(X-b-U)+c[1:]/rho)
        proj=A@x+b
        slack=1.75*proj-.75*X+U
        X=positive(slack)
        U=slack-X
        if j%100==0 or j==1:
            z=-rho*U*weights
            s=F.T@z+c
            primal=(1+c[1:]@x)/4
            resid=np.sum(abs(s[1:]))/4
            err=np.linalg.norm(proj-X)
            bound=s[0]/4+resid
            print(j,"time",round(time.time()-start,2),"val",primal,s[0]/4,"err",err,resid,"bound",bound,flush=True)
            if bound<best:
                best=bound
                save(file,config,n,z)
            if resid<1e-6:break

def save(file,config,n,z):
    total=0
    factors=[]
    for d in n:
        B=np.zeros((d,d))
        v=d*(d+1)//2
        B[np.tril_indices(d)]=z[total:total+v]/np.sqrt(2.)
        total+=v
        B+=B.T.copy()
        B[np.diag_indices(d)]/=np.sqrt(2.)
        ev,V=np.linalg.eigh(B)
        idx=ev>1e-11
        T=V[:,idx]*np.sqrt(ev[idx])
        factors.append(np.rint(10**11*T).astype(np.int64).tolist())
    if file:
        with open(file,'w',encoding='utf8') as f:
            json.dump([config,10**11,factors],f,separators=(',',':'))

if __name__=='__main__':
    if len(sys.argv)!=6:
        print('Optional search: python -B refine.py 4 4 all 4 trial.json')
        sys.exit(0)
    solve([int(sys.argv[1]),int(sys.argv[2]),sys.argv[3],int(sys.argv[4])],sys.argv[5])

