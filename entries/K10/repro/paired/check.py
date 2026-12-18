from itertools import product
from collections import Counter
from pathlib import Path

p = ((2,1,4),(4,2,1),(1,4,2))
lab = ((0,1,2),(4,0,3),(5,6,0))
I = range(3)
def canonical(b):
    forms = []
    for a,c,t,r in product(I,I,range(2),range(2)):
        def index(i,j):
            x,y = (j,i) if t else (i,j)
            return 3*((x+a)%3)+(y+c)%3
        forms.append(''.join(str(int(b[index(i,j)])^r)
                             for i,j in product(I,I)))
    return min(forms)

reps = Counter(canonical(format(m,'09b')) for m in range(512))
def check(b, q, d, nodes):
    assert b in reps and q>0 and d>0
    table = [[0]*49 for w in range(q+1)]
    for item in nodes:
        t,v = map(int,item.split('/'))
        w,e = divmod(t,49)
        assert 0<=w<=q and 0<v<=d and not table[w][e]
        table[w][e] = v
    assert all(sum(col)==d for col in zip(*table))
    for w,row in enumerate(table):
        for i,k in product(I,I):
            s = 0
            for j,l in product(I,I):
                e = 7*lab[i][j]+lab[k][l]
                s += row[e]*p[i][j]*p[k][l]*(q*int(b[3*j+l])-w)
            assert s==0,(b,w,i,k,s)
    return reps.pop(b)

src = Path('main.tex').read_text(encoding='utf-8')
total = channels = entries = 0
for line in src.splitlines():
    if line.startswith('% certificate '):
        b,q,d,*nodes = line[14:].split()
        total += check(b,int(q),int(d),nodes)
        channels += 1
        entries += len(nodes)
assert not reps and (total,channels,entries)==(512,22,1410)
print(total,channels,entries)
