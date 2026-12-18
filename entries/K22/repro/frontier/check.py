"""Independent rational checks of the five-label proof. No dependencies."""
from fractions import Fraction as F
from collections import Counter

cases = Counter()


def add(x,y):
    return (x[0]+y[0], x[1]+y[1])


def mul(x,y):
    return (x[0]*y[0]-x[1]*y[1], x[1]*y[0]+x[0]*y[1])


def times(r,x):
    return (r*x[0], r*x[1])


def conj(x):
    return (x[0], -x[1])


def sq(x):
    return sum(y*y for y in x)


def check_equal_scores(R,d,alpha,rad):
    # U=A+i*alpha, V=B+i/alpha. r = sqrt(1+alpha^2) is rational.
    p,mu = R-d,1-R
    source = [(p,[(1,1),(-1,-1)],0),
              (mu/2,[(1,1),(-1,1)],rad),
              (mu/2,[(1,-1),(-1,-1)],rad),
              (d/2,[(1,1)],alpha+1/alpha),
              (d/2,[(-1,-1)],alpha+1/alpha)]
    corr = leak = den = F(0)
    numerator = (0,0)
    for mass,cells,norm in source:
        mean = (0,0)
        leak += mass*abs(sum(A for A,B in cells))/len(cells)
        for A,B in cells:
            U,V = (A,alpha),(B,1/alpha)
            numerator = add(numerator,times(mass/len(cells),mul(conj(U),V)))
            mean = add(mean,mul(U,V))
            corr += mass*A*B/len(cells)
        assert sq(mean) == (len(cells)*norm)**2
        den += mass*norm
    assert corr == R and leak == d
    assert den == 1+R and numerator == (1+R,0)
    cases["equality"] += 1


def disks(R,d,a,c,s,radii,ell,absB):
    if abs(ell)>1:
        return
    p,mu,k = R-d,1-R,1+R
    u = (a*c,a*s)
    assert c*c+s*s == 1
    A = 1+a*a+2*ell*a*c
    B = add(add(mul(conj(u),conj(u)),(R,0)),times(k*ell,conj(u)))
    assert absB>=0 and sq(B) == absB**2
    T = sum((1+sign*ell)*rad/2 for sign,rad in zip((1,-1),radii))
    L = sum(radii)/2
    assert 1+a*a*s*s <= L*L <= 1+a*a
    assert A-T*T == (1-ell**2)*a*a*c*c/(L*L)
    J = (1-ell**2)*c*c/(L*L-c*c)
    assert (T-a-ell*c)*(T+a+ell*c) == (1-c*c)*(1+J)
    # Intersection of the two noncentral disks by the center distance.
    assert sq(add(conj(u),times(-R,u))) <= (mu*a*L+d*radii[0]*radii[1])**2
    F0 = a*a+R+k*ell*a*c
    Q = 4*R-(k*ell)**2
    assert F0**2-absB**2 == a*a*s*s*Q
    H = times(1/A if absB<=p*A else p/absB,B)
    average = F(0)
    for sign,rad in zip((1,-1),radii):
        z = add(u,(sign,0))
        assert sq(z) == rad**2
        residual = add(add(conj(u),(sign*R,0)),times(-1,mul(H,z)))
        average += (1+sign*ell)*(sq(residual)-(mu*a+d*rad)**2)/2
    assert average<=0 and sq(H)<=p*p
    if absB<=p*A:
        cases["interior"] += 1
        return
    assert average == 2*p*(F0-absB)-2*mu*a*d*(T-a-ell*c)
    if Q<=0:
        cases["nonpositive Q"] += 1
        return
    z = 2*(F0+absB)/Q
    w = R*z
    u1,u2 = k*ell*z/2, a*c
    D = w-a*a
    H0 = D-4*u1*u2/(k*z)
    assert z>=1 and D>=0 and (z-1)*D == (u1+u2)**2
    assert A == 1+w-H0 and H0*k*z >= (u1-u2)**2
    assert absB == w-R+D-2*u1*(u1+u2)/z
    assert w*J*k**3*z >= mu**2*u2**2
    # Desired target, removing the only remaining square root.
    margin = mu*d*w*(1+J)/(p*R) + 1-A-a*a
    assert margin>=0 and margin**2>=4*a*a*A
    if w>=(R+p)/(1-p):
        cases["large w"] += 1
        return
    if R<=F(1,3):
        assert 2*u1*(u1+u2)+2*mu*mu*u2*u2/(k*k) >= 2*(u1+u2/2)**2
        cases["first square"] += 1
    else:
        assert R*H0*z+2*u1*(u1+u2) >= (3*u1+u2)**2/4
        cases["second square"] += 1


def main():
    params = [F(1,1000), F(1,15), F(1,5), F(1,4), F(3,10),
              F(1,3), F(2,5), F(41,100), F(70,169)]
    for t in params:
        assert 0<t and (1-t*t)>2*t
        d = 8*t**3/((1+t*t)*(1-3*t*t))
        R = t*t*(3-t*t)/(1-3*t*t)
        k,p,mu = 1+R,R-d,1-R
        assert 0<d<R<1
        assert R == t*t+d*(1+t*t)**2/(4*t)
        excess = mu*d/(2*p*R)-1
        assert excess>0 and excess**2 >= k/(R+p)
        check_equal_scores(R,d,2*t/(1-t*t),(1+t*t)/(1-t*t))
        for j in (1,2,4,6,9,11,15,18,19):
            q = F(j,20)
            x,y = (1-q*q)/(1+q*q),2*q/(1+q*q)
            for r in [F(i,12) for i in range(-11,12)]:
                # Select rational scores with rational |B0| using a
                # Pythagorean parameter. Include imaginary and oblique rays.
                m,n = 2*r/(1-r*r),(1+r*r)/(1-r*r)
                a = y/x
                disks(R,d,a,F(0),F(1),(1/x,1/x),m*(R-a*a)/(k*a),n*abs(R-a*a))
                c,s = x*x-y*y,2*x*y
                disks(R,d,F(1),c,s,(2*x,2*y),m*mu*s/k-c,n*mu*s)
    assert all(cases[key] for key in ["equality","first square","second square",
                                      "nonpositive Q","interior","large w"])
    print("PASS",dict(cases))


if __name__ == "__main__":
    main()
