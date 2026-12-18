"""Exact score comparisons. No matrix computations are performed here."""
from fractions import Fraction as F

def wins(k,s):
    return s>F(1,2) and k*(2*s-1)**2>1

def main():
    assert [k for k in range(2,50) if (k-2)**2<=4*k]==list(range(2,8))
    assert not wins(256,F(17,32)) and wins(257,F(17,32))
    for k in (217,218):
        s=F(17,32)+F(4,7*k)
        margin=k*(2*s-1)**2-1
        assert wins(k,s)==(k==218)
        print("Refined score",k,s,"squared margin",margin)
    assert 2*49*218+2*7*128-12544>0
    for n,ok in ((537312762906904,False),(537376682259633,True)):
        s=F(n,10**15)
        assert wins(179,s)==ok
        print("K=179",s,"strictly above benchmark",ok)
    p=F(6212679,10**7)
    assert wins(17,p)
    assert F(621288389342,10**12)-p==F(20489342,10**12)
    print("PASS")
if __name__=="__main__":
    if not __debug__: raise SystemExit("Enable Python assertions")
    main()
