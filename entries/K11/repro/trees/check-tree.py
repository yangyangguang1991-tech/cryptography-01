"""Exact nonnegative filtering and recursive contraction from complete input tensors."""
from fractions import Fraction as F
from itertools import product
import json
import random

RAW = [(x, y, x ^ y) for x, y in product(range(2), repeat=2)]
RAW += [(2,2,0),(3,3,1)]
RAW += [(x,y,(x,y)) for x,y in product(range(4),repeat=2) if (x<2)!=(y<2)]


def solve(k):
    """Rational local witness for the all-ones normalization. All four row totals are positive."""
    def f(i,z):
        return k[i][1]-sum(k[i])*z
    def root(rows):
        return sum(k[i][1] for i in rows)/sum(sum(k[i]) for i in rows)
    target=root(range(4))
    a=[f(i,target) for i in range(4)]
    low, high=sorted([0,1],key=lambda i:a[i])
    neg, pos=sorted([2,3],key=lambda i:a[i])
    pooled={0:F(1),1:F(1)}
    for i in (0,1):
        for j in (2,3):
            pooled[i,j]=F(1)
    if a[low]<=-a[pos] and -a[neg]<=a[high]:
        for j in (2,3):
            share=(-a[j]-a[low])/(a[high]-a[low]) if a[high]!=a[low] else F(1,2)
            pooled[j,high]=share
            pooled[j,low]=1-share
        outputs=[pooled]
    elif a[neg]*a[pos]>=0:
        for j in (2,3):
            pooled[j,0]=pooled[j,1]=a[j]/(a[neg]+a[pos])
        outputs=[pooled]
    else:
        outputs=[]
        for j,polarity in [(neg,1),(pos,-1)]:
            # Solve each affine piece and keep a point on its own interval.
            for active in [[],[0],[1],[0,1]]:
                z=root([j]+active)
                if all((i in active)==(polarity*f(i,z)>0) for i in [0,1]):
                    break
            else:
                raise AssertionError("Missing root")
            block={j-2:F(1)}
            for i in active:
                block[j,i]=F(1)
            for x in [0,1]:
                residue=f(x^(j-2),z)
                if residue:
                    dest=neg if residue>0 else pos
                    block[x,dest]=-residue/f(dest,z)
            outputs.append(block)
    for _,_,label in RAW:
        if isinstance(label,tuple):
            leftover=1-sum(block.get(label,0) for block in outputs)
            assert leftover>=0
            if leftover:
                outputs.append({label:leftover})
    for _,_,label in RAW:
        assert sum(block.get(label,0) for block in outputs)==1
    assert all(0<=v<=1 for block in outputs for v in block.values())
    for block in outputs:
        matrix=raw_action(block)
        joint=[[sum(row[i]*k[i][b] for i in range(4)) for b in range(2)] for row in matrix]
        assert rank_one(joint)
    return outputs


def rank_one(rows):
    return all(a*d==b*c for a,b in rows for c,d in rows)


def raw_action(block):
    m=[[F(0)]*4 for _ in range(4)]
    for x,y,z in RAW:
        m[x][y]=block.get(z,F(0))
    return m


def transition(rng):
    return [[F(rng.randint(1,11)) for _ in range(2)] for _ in range(4)]


def factors(rows):
    unit=[[x/sum(r) for x in r] for r in rows]
    index=next((i for i,col in enumerate(zip(*unit)) if len(set(col))>1),None)
    if index is None:
        return [[sum(r)/2,sum(r)/2] for r in rows],[unit[0],unit[0]]
    ordered=sorted(unit,key=lambda r:r[index])
    l,h=ordered[0],ordered[-1]
    weights=[]
    for r,u in zip(rows,unit):
        alpha=(u[index]-l[index])/(h[index]-l[index])
        pair=[sum(r)*(1-alpha), sum(r)*alpha]
        assert all(x==pair[0]*ll+pair[1]*hh for x,ll,hh in zip(r,l,h))
        weights.append(pair)
    return weights,[l,h]


def random_tensor(rng,tree):
    # Assemble from the original full array of inputs. Every entry is an unnormalized weight.
    left=transition(rng)
    middle=[transition(rng) for _ in range(2)]
    tail=[transition(rng) for _ in range(4 if tree else 2)]
    tensor=[]
    for a,b,c,t in product(range(4),range(4),range(4),range(2)):
        if tree:
            tensor.append(sum(left[a][i]*middle[0][b][j]*tail[2*i+j][c][t]
                              for i,j in product(range(2),repeat=2)))
        else:
            tensor.append(sum(left[a][i]*middle[i][b][j]*tail[j][c][t]
                              for i,j in product(range(2),repeat=2)))
    return tensor


def check_tensor(tensor):
    # Store the unnormalized two-bit arrays for each actual raw prefix on Alice's side.
    # All accumulated rows must have a common direction, independently of prefix.
    def visit(actual,depth):
        if depth==3:
            assert rank_one(actual)
            return 1
        sample=next(row for row in actual if any(row))
        step=len(sample)//4
        k,_=factors([sample[i:i+step] for i in range(0,len(sample),step)])
        leaves=0
        for block in solve(k):
            m=raw_action(block)
            updated=[]
            for r in actual:
                for x in range(4):
                    row=[sum(m[x][y]*r[y*step+j] for y in range(4) if m[x][y])
                         for j in range(step)]
                    if any(row):
                        updated.append(row)
            assert updated
            assert all(x*updated[0][0]==v[0]*z for v in updated for x,z in zip(v,updated[0]))
            leaves+=visit(updated,depth+1)
        return leaves
    return visit([tensor],0)


def run():
    rng=random.Random(14293)
    labels=0
    for _ in range(1024):
        labels+=len(solve(transition(rng)))
    paths=[]
    for tree in [False,True]:
        for _ in range(3):
            paths.append(check_tensor(random_tensor(rng,tree)))
    return dict(verified=True, exact_arbitrary_filter_inputs=1024,
                positive_local_posteriors=labels, raw_three_copy_tensors=len(paths),
                terminal_posteriors_by_tensor=paths, total_terminal_posteriors=sum(paths))


if __name__=="__main__":
    print(json.dumps(run()))
