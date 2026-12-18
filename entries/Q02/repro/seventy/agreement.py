"""Verify the two agreement directions at every key count via exact signs."""
from check import HERE,read,packfile,datafiles,ZipFile,sha256,positive,F,lcm
from pathlib import Path
import json,sys
def audit(K):
    if K<=69:
        hist=read(HERE/'history.json')[K-41]
        with ZipFile(packfile(K)) as z:
            a,b=[z.read(n) for n in datafiles(K)]
        assert hist['K']==K and hist['factors']==sha256(a).hexdigest() and hist['basis']==sha256(b).hexdigest()
        assert [hist[t] for t in ('terms','identities','strict_rows')]==[715082,3099,610]
    else:
        with ZipFile(packfile(K)) as z:a,b=[z.read(n) for n in datafiles(K)]
    D,B=map(json.loads,[a,b])
    assert K==D['K']==B['K']
    for ss,cols in enumerate(B['orbit_columns']):
        assert all(len(w)<=4 for col in cols for w,c in col)
        assert all(type(a) is int and type(b) is int for vec in D['N'][ss] for i,(a,b) in vec)
    assert B['meta'][1]['sizes']==[K] and B['meta'][3]['sizes']==[K-1,1]
    assert B['orbit_columns'][1][0]==[[[['b',0,0]],1],[[['c',0,0]],-1]]
    assert B['orbit_columns'][3][0]==[[[['b',0,0]],1],[[['b',1,0]],1-K],[[['c',0,0]],-1],[[['c',1,0]],K-1]]
    for s in [1,3]:
        assert D['N'][s][0]==[[0,[1,0]]]
        M=[[(F(x),F(y)) for x,y in row] for row in D['Z'][s]]
        x,y=M[0][0];M[0][0]=(x-F(1,10**16),y)
        den=lcm(*(z.denominator for row in M for p in row for z in p))
        U=[[int(x*den) for x,y in row] for row in M]
        V=[[int(y*den) for x,y in row] for row in M]
        positive(U,V,[[int(z) for z in r] for r in D['R_integer'][s]],K)
if __name__=='__main__':
    if not __debug__:raise RuntimeError('Enable assertions')
    m=int(sys.argv[1]) if len(sys.argv)>1 else 70
    for K in range(41,m+1):audit(K)
    print('PASS 41 through',m,'after subtracting 10^-16 from both diagonals')
