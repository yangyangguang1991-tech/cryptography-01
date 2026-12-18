"""Independent exact comparison with Eric Culf's published NPA2.m.

Each nonzero assignment below is transcribed from the public 211-line source.
Integer entry labels compare every coefficient at once, without floating point.
No local NPA builder is imported.
"""
from itertools import permutations, product
from pathlib import Path
import json
import numpy as np

K=17

def normal(w):
    parity=sum(a=='c' and b=='b' and i!=j
               for k,(a,i) in enumerate(w) for b,j in w[k+1:])%2
    out=[]
    for family in ('b','c'):
        stack=[]
        for a,i in w:
            if a!=family:continue
            if stack and stack[-1]==i:stack.pop()
            else:stack.append(i)
        out.extend((family,i) for i in stack)
    return (-1 if parity else 1),tuple(out)

def relabel(w):
    labels={}
    return tuple((a,labels.setdefault(i,len(labels))) for a,i in w)

def canonical(w):
    options=[]
    for swap,reverse in product((False,True),repeat=2):
        v=w[::-1] if reverse else w
        if swap:v=tuple(('c' if a=='b' else 'b',i) for a,i in v)
        sign,v=normal(v)
        options.append((relabel(v),sign))
    key=min(v for v,s in options)
    signs={s for v,s in options if v==key}
    return (0,()) if len(signs)==2 else (signs.pop(),key)

def word(s,env):
    if s=='I':return ()
    kind,*labels=s.split(':')
    return tuple((a,env[i]) for a,i in zip(kind,labels))

# Each group is run over mutually distinct i,j,k,l, exactly as in NPA2.m.
patterns={1:'''
1 I b:i; 1 b:i I; 1 I c:i; 1 c:i I
1 b:i bc:i:i; 1 bc:i:i b:i; 1 c:i bc:i:i; 1 bc:i:i c:i
2 I bc:i:i; 2 bc:i:i I; 2 b:i c:i; 2 c:i b:i
''',2:'''
1 b:i bc:i:j; 1 bc:i:j b:i; -1 c:i bc:j:i; -1 bc:j:i c:i
1 b:i bb:i:j; 1 bb:i:j b:i; 1 c:i cc:i:j; 1 cc:i:j c:i
2 bc:i:j bb:i:j; 2 bb:i:j bc:i:j; -2 bc:i:j cc:j:i; -2 cc:j:i bc:i:j
3 b:i b:j; 3 c:i c:j; 3 bc:i:i bc:i:j; 3 bc:i:j bc:i:i
-3 bc:i:i bc:j:i; -3 bc:j:i bc:i:i
3 I bb:i:j; 3 bb:i:j I; 3 I cc:i:j; 3 cc:i:j I
4 b:j bc:i:i; 4 bc:i:i b:j; -4 b:i bc:j:i; -4 bc:j:i b:i
4 c:j bc:i:i; 4 bc:i:i c:j; 4 c:i bc:i:j; 4 bc:i:j c:i
4 c:i bb:i:j; 4 bb:i:j c:i; -4 c:i bb:j:i; -4 bb:j:i c:i
4 b:i cc:i:j; 4 cc:i:j b:i; -4 b:i cc:j:i; -4 cc:j:i b:i
6 bc:i:i bc:j:j; -6 bb:i:j cc:j:i; -6 cc:j:i bb:i:j
7 bc:i:j bc:j:i; -7 bb:i:j cc:i:j; -7 cc:i:j bb:i:j
10 b:i bb:j:i; 10 bb:j:i b:i; 10 c:i cc:j:i; 10 cc:j:i c:i
12 bc:i:j bb:j:i; 12 bb:j:i bc:i:j; -12 bc:i:j cc:i:j; -12 cc:i:j bc:i:j
15 bb:i:j bb:j:i; 15 cc:i:j cc:j:i
''',3:'''
3 bc:i:j bc:i:k; 3 bc:j:i bc:k:i; 3 bb:i:j bb:i:k; 3 cc:i:j cc:i:k
5 b:i bc:j:k; 5 bc:i:j b:k; -5 bc:i:j c:k; -5 c:i bc:j:k
5 c:i bb:j:k; 5 bb:j:k c:i; 5 b:i cc:j:k; 5 cc:j:k b:i
8 bc:i:j bc:k:i; 8 bc:i:j bc:j:k
-8 bb:i:j cc:i:k; -8 cc:i:k bb:i:j; 8 bb:i:j cc:k:j; 8 cc:k:j bb:i:j
11 b:i bb:j:k; 11 bb:j:k b:i; 11 c:i cc:j:k; 11 cc:j:k c:i
13 bc:i:i bb:j:k; 13 bb:j:k bc:i:i; 13 bc:i:j bb:k:j; 13 bb:k:j bc:i:j
13 bc:i:i cc:j:k; 13 cc:j:k bc:i:i; -13 bc:i:j cc:k:i; -13 cc:k:i bc:i:j
14 bc:i:j bb:j:k; 14 bb:j:k bc:i:j; -14 bc:i:j cc:i:k; -14 cc:i:k bc:i:j
16 bb:i:j bb:k:i; 16 bb:k:i bb:i:j; 16 cc:i:j cc:k:i; 16 cc:k:i cc:i:j
17 bb:i:j bb:k:j; 17 cc:i:j cc:k:j
''',4:'''
9 bc:i:j bc:k:l; 9 bb:i:j cc:k:l; 9 cc:k:l bb:i:j
18 bb:i:j bb:k:l; 18 cc:i:j cc:k:l
'''}

def main():
    basis=[()]+[((a,i),) for a in ('b','c') for i in range(K)]
    basis += [((a,i),(b,j)) for a,b in [('b','c'),('b','b'),('c','c')]
              for i in range(K) for j in range(K) if a!=b or i!=j]
    idx={w:i for i,w in enumerate(basis)}
    n=len(basis);assert n==868
    author=np.eye(n,dtype=np.int8)*19
    inverse={():19}
    assignments=0
    for r,block in patterns.items():
        parsed=[]
        for line in block.replace('\n',';').split(';'):
            if line.strip():
                g,left,right=line.split();parsed.append((int(g),left,right))
        for labels in permutations(range(K),r):
            env=dict(zip('ijkl',labels))
            for g,left,right in parsed:
                u,v=word(left,env),word(right,env)
                i,j=idx[u],idx[v]
                assert author[i,j] in (0,g),(r,g,u,v,author[i,j])
                author[i,j]=g;assignments+=1
                if labels==tuple(range(r)):
                    sg,key=canonical(u[::-1]+v)
                    assert sg
                    expected=sg*g
                    assert key not in inverse or inverse[key]==expected
                    inverse[key]=expected
    assert len(inverse)==19,len(inverse)
    assert np.array_equal(author,author.T)
    cache={};checked=0
    for i,u in enumerate(basis):
        for j,v in enumerate(basis):
            pattern=(len(u),relabel(u+v))
            if pattern not in cache:
                sg,key=canonical(u[::-1]+v)
                cache[pattern]=0 if not sg else sg*inverse[key]
            expected=cache[pattern]
            assert int(author[i,j])==expected,(u,v,int(author[i,j]),expected)
            checked+=1
    witness=json.loads((Path(__file__).parent/'npa17-primal-witness.json').read_text())
    keys=[tuple((a,i) for a,i in w) for w in witness['keys']]
    nums=witness['numerators'];den=witness['denominator']
    gnums={}
    for key,coded in inverse.items():
        if key:gnums[abs(coded)]=(1 if coded>0 else -1)*nums[keys.index(key)]
    assert (2*gnums[1]+gnums[2])*17*5000000000==126237889791*den
    result=dict(K=K,dimension=n,coefficient_entries_checked=checked,
        distinct_ordered_index_patterns=len(cache),nonzero_source_assignments=assignments,
        all_19_coefficient_matrices_match=True,source_precision='cvx_precision low',
        source_objective='maximize 2*g1+g2; probability=(1+opt)/4',
        author_g_numerators=[gnums[i] for i in range(1,19)],denominator=den,
        source_url='https://raw.githubusercontent.com/denis-rochette/Towards-Unconditional-Uncloneable-Encryption/main/conjecture/NPA2.m')
    (Path(__file__).parent/'npa17-author-model-audit.json').write_text(json.dumps(result,indent=2))
    print(json.dumps(result))

if __name__=='__main__':main()
