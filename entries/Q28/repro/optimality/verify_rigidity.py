"""Checks of the realification and sector isolation. Uses NumPy and verify_optimality.py."""
from verify_optimality import *
def realify(M):
    J=np.array([[0.,-1],[1,0]])
    return np.kron(M.real,np.eye(2))+np.kron(M.imag,J)
M,N=opt()
for H in (M,N):
    assert np.allclose(H@H.conj().T,np.eye(6))
    T=realify(H)
    assert np.allclose(T@T.T,np.eye(12))
    assert np.allclose(H[0,0],1j)
for H,i,j in ((M,[1],[2,4]),(N,[3],[1,2])):
    x=H[np.ix_(i,i)].item()
    assert abs(x)==.5
    A=H[np.ix_(j,j)]
    assert np.allclose(np.linalg.svd(A,compute_uv=False),[1,.5])
    assert np.allclose(A.diagonal(),[.75,-.75])
phi=np.diag([1.,-1.])/np.sqrt(2)
q=onescore(realify(M),realify(N),2,2,phi,True)
assert abs(q-17/32)<1e-12
print('Attaining singular values and realification',q)

# Nonuniform pure branches, including endpoints. Kets are real, observables may be complex.
bidx=[np.array([4*a+2*t+k for a in range(3) for t in range(2)]) for k in range(2)]
cidx=[np.array([6*s+b+3*j for s in range(2) for b in range(3)]) for j in range(2)]
weights=np.array([1.,.5,.5,.5])
checks=0
for u,v in product(np.linspace(0.,1.,21),repeat=2):
    gamma=4*np.kron([u,1-u],[v,1-v])
    r=np.sqrt(gamma*weights)
    f=np.maximum(r-min(r[1],r[2]),0)
    s=np.divide(f,r,out=np.zeros_like(r),where=(r>0))
    price=r*r*(1-s*s)
    for i,j in product(range(4),repeat=2):
        if i==j: continue
        m=2 if (i|j)<2 else 1
        n=2 if (i|j)%2==0 else 1
        assert price[i]+price[j]+1e-12>=np.sqrt(m*n*gamma[i]*gamma[j])*(1-s[i]*s[j])
    for L,R in [(M,N),(unit(6),unit(6))]:
        P=mat(L,bidx,1);Q=mat(R,cidx,1)
        st=source()
        # Sector index comes from the Bob label.
        for i in range(12):
            h=2*(i>=4)+(i%4)//2
            st[:,i,:]*=np.sqrt(gamma[h])
        T=(st+np.array([1,-1,-1,1])[:,None,None]*(P@st))/2
        T=(T+T[::-1]@Q.T)/2
        assert np.linalg.norm(T)**2<=.5+np.sqrt(u*(1-u)*v*(1-v))/8+1e-12
        checks+=1
print("Nonuniform tests",checks)
