"""Compare compressed operator identities with direct tripartite matrices and joint probabilities."""
from pathlib import Path
import json
import numpy as np


def cliffords(k):
    x=np.array([[0,1],[1,0]],complex);y=np.array([[0,-1j],[1j,0]],complex)
    z=np.diag([1.,-1.]);eye=np.eye(2);m=k//2
    def chain(a):
        v=np.ones((1,1))
        for q in a:v=np.kron(v,q)
        return v
    items=[chain([z]*j+[a]+[eye]*(m-j-1)) for j in range(m) for a in (x,y)]
    if k%2:items.append(chain([z]*m))
    return items


def run():
    rng=np.random.default_rng(261211);tests=identities=0
    def normal(shape):return rng.normal(size=shape)+1j*rng.normal(size=shape)
    def refl(d):
        q,_=np.linalg.qr(normal((d,d)));z=np.ones(d);z[::2]=-1
        return (q*z)@q.conj().T
    for k in (3,4,5,6):
        ga=cliffords(k);da=ga[0].shape[0];db=2;dc=3;d=da*db*dc
        eye=np.eye(d);a=np.array([np.kron(g,np.eye(db*dc)) for g in ga]);ia=np.eye(da)
        for uniform in (False,True):
            p=np.ones(k) if uniform else rng.uniform(.1,1,k);p/=p.sum();r=np.linalg.norm(p)
            br=[refl(db) for _ in range(k)];cr=[refl(dc) for _ in range(k)]
            b=np.array([np.kron(ia,np.kron(t,np.eye(dc))) for t in br]);c=np.array([np.kron(ia,np.kron(np.eye(db),t)) for t in cr]);
            s=(b+c)/2;e=(b-c)/2
            op=lambda m,v:np.einsum('kij,j->ki',m,v)
            for pure_product in (False,True):
                if pure_product:psi=np.kron(normal(da),normal(db*dc))
                else:psi=normal(d)
                psi/=np.linalg.norm(psi)
                ap=op(a,psi);sp=op(s,psi);ep=op(e,psi)
                m=(ap.conj()@sp.T).real*p
                sg=(sp.conj()@sp.T).real*np.outer(p,p);g=(ep.conj()@ep.T).real*np.outer(p,p);h=sg+g
                loss=float(p@np.sum(abs(ep)**2,axis=1));assert abs(np.trace(h)-r*r)<1e-12
                if pure_product:assert np.linalg.matrix_rank(m,tol=1e-10)<=1
                joint=0
                for i in range(k):
                    for z in (-1,1):
                        vec=(eye+z*a[i])@((eye+z*b[i])@((eye+z*c[i])@psi))/8
                        joint+=p[i]*float(np.vdot(vec,vec).real)
                assert abs(2*joint-1-(np.trace(m)-loss))<2e-12
                for rank in range(1,k+1):
                    for use_svd in (False,True):
                        if use_svd:v=np.linalg.svd(m)[2].T[:,:rank]
                        else:v=np.linalg.qr(rng.normal(size=(k,rank)))[0]
                        left,sv,right=np.linalg.svd(m@v,full_matrices=False);u=left@right
                        gram=v.T@g@v
                        eigen=np.linalg.eigvalsh(gram);nuclear=float(np.sqrt(np.maximum(eigen,0)).sum())
                        target=np.trace(v.T@h@v)-2*np.trace(gram)+nuclear**2
                        assert sv.sum()**2<=target+2e-10
                        # Direct matrix products for the polarized disagreement identity.
                        ref=np.einsum('ia,ijk->ajk',u,a);ss=np.einsum('ia,i,ijk->ajk',v,p,s);ee=np.einsum('ia,i,ijk->ajk',v,p,e)
                        X=(ref@ss).sum(axis=0);Y=(ref@ee).sum(axis=0)
                        assert np.max(abs(X@X-Y@Y-(ss@ss-ee@ee).sum(axis=0)))<2e-12
                        identities+=1
                        cap=sum(sorted(p,reverse=True)[:rank])*max(0,1-2/rank)
                        assert sv.sum()**2<=r*r+cap*loss+1e-12
                        tests+=1
    return dict(random_seed=261211,operator_identities=identities,compressed_nuclear_bounds=tests,
                referee_axes=[3,4,5,6],receiver_dimensions=[2,3],tolerance=2e-10)


if __name__=='__main__':
    record=run();Path(__file__).with_name('correlation-checks.json').write_text(json.dumps(record,indent=2)+'\n',encoding='utf8');print(record)
