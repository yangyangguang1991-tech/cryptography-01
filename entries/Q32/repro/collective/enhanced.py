"""Third-moment refinement using the companion check.py. Python 3.10+."""
import check as base


def verify(K=180):
    base.K = K
    H = base.H = 4*base.D*base.D*base.R*K
    apply,inner,merge,log = base.apply,base.inner,base.merge,base.log
    Z = base.initial()
    W = inner(Z,Z)*H**4
    assert W > 0
    B = apply(0,Z,True,False)
    C = apply(1,Z,True,False)
    X = apply(0,Z)
    Y = apply(1,Z)
    U = merge(merge(Z,B,H),X)
    V = merge(merge(Z,C,H),Y)
    L0 = inner(U,V)*H**2
    L1 = 0
    B4 = 0
    C3 = 0
    log("Linear action",base.size(X),base.size(Y))
    del U,V,Z,B,C
    for side,T in enumerate((X,Y)):
        F = apply(side,T,True,False)
        G = apply(1-side,T,True,False)
        L1 += H*inner(T,F)+inner(F,G)
        del F
        O = apply(side,(Y,X)[side],True,False)
        J = apply(side,T)
        C3 += H*inner(J,T)+inner(J,G)+inner(J,O)
        B4 += inner(J,J)
        log("Quadratic action",side,base.size(J))
        del J,G,O
    L = 8*L0+4*L1-4*C3-13*B4
    for name,x in zip(("L0","L1","B4","C3","L"),(L0,L1,B4,C3,L)):
        assert type(x) is type(W) is int
        print(name, x*10**15//W)
    gap = L-16*W
    print("Scaled surplus",gap*K*10**12//(32*W))
    assert gap > 0 and K*gap**2 > (16*W)**2
    log("Strict physical violation",K)


if __name__ == '__main__':
    if not __debug__:
        raise RuntimeError('Run without -O')
    verify()
