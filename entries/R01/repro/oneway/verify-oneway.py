"""Check the Renner--Wolf one-way threshold directly from the original four rows."""
from fractions import Fraction as F
from itertools import product
from pathlib import Path
import json

root = Path(__file__).resolve().parent


def channels(x):
    rows_y, rows_z = [], []
    for i in range(4):
        y, z = [F(0)]*4, [F(0)]*18
        for j in range(4):
            if max(i, j) < 2:
                weight, label = 1, i ^ j
            elif min(i, j) >= 2:
                if i != j:
                    continue
                weight, label = 2, i-2
            else:
                weight, label = x, 2+4*i+j
            y[j] += weight
            z[label] += weight
        norm = sum(y)
        rows_y.append([v/norm for v in y])
        rows_z.append([v/norm for v in z])
    return rows_y, rows_z


def push(rows, prior):
    return [sum(a*b for a, b in zip(col, prior)) for col in zip(*rows)]


def fisher(rows, prior, directions):
    q = push(rows, prior)
    v, w = (push(rows, direction) for direction in directions)
    return tuple(sum(a*b/m for a, b, m in zip(left, right, q) if m)
                 for left, right in ((v,v), (v,w), (w,w)))


def endpoint_certificate():
    y, z = channels(F(1,3))
    directions = ((F(1,2),F(1,2),F(-1,2),F(-1,2)), (0,0,F(1,2),F(-1,2)))
    samples = 0
    for i, j in product(range(1,24), repeat=2):
        p, d = F(1,3)+F(i,75), F(j-12,50)
        assert abs(d) < 1-p
        prior = (p/2, p/2, (1-p+d)/2, (1-p-d)/2)
        A, B, C = (a-b for a,b in zip(fisher(z,prior,directions),fisher(y,prior,directions)))
        P = 3*d**4+2*(7*p-3)*(1-p)*d*d+(2*p-1)**2*(6*p*p-8*p+3)
        D = 16*p*(1-d*d)*(2*p+1)*((3-2*p)**2-9*d*d)*((1-p)**2-d*d)
        assert D>0 and A*C-B*B==3*P/D and A>=0 and C>=0 and P>=0
        samples += 1
    p = F(1,2)
    prior = (p/2,p/2,p/2,p/2)
    A,B,C = (a-b for a,b in zip(fisher(z,prior,directions),fisher(y,prior,directions)))
    assert (A,B,C)==(0,0,F(1,8))
    # Equality of the rational functions follows by interpolation. A common
    # denominator for each entry has at most eight affine factors (3+2+3).
    # After clearing denominators both sides have total degree at most 22.
    return dict(grid=[23,23], independent_rational_priors=samples, cleared_degree_bound=22,
                central_matrix=[str(A),str(B),str(C)])


def check_degradation(x):
    y,z=channels(x)
    kernel=[[F(0)]*4 for _ in range(18)]
    kernel[0]=[F(1,4),F(1,4),F(1,2),F(0)]
    kernel[1]=[F(1,4),F(1,4),F(0),F(1,2)]
    for i in range(4):
        left=[y[i][j]-sum(z[i][k]*kernel[k][j] for k in (0,1)) for j in range(4)]
        flagged=sum(z[i][2:])
        assert min(left)>=0 and sum(left)==flagged
        for k in range(2,18):
            if z[i][k]:
                kernel[k]=[v/flagged for v in left]
    for i in range(4):
        assert push(kernel,z[i])==y[i]
    return str(x)


def witness():
    # Curvature for noisy preprocessing of the block bit, evaluated using
    # the four original marginal channels and the uniform raw prior.
    counts=[0,0,0]
    for k in range(48):
        t=F(k,48)
        x=t/(1-t)
        y,z=channels(x)
        v=(F(1,4),F(1,4),F(-1,4),F(-1,4))
        prior=(F(1,4),)*4
        gap=fisher(y,prior,(v,v))[0]-fisher(z,prior,(v,v))[0]
        assert gap==(1-2*t)**2-t
        counts[0 if gap>0 else 1 if gap==0 else 2]+=1
    return counts


report=dict(endpoint=endpoint_certificate(),blackwell_at_x=[check_degradation(x) for x in
            (F(1,2), F(3,5), F(1), F(3,2), F(20))], binary_witness_signs=witness(),
            one_way_positive='0 <= a < 1/24', degradation='a >= 1/16',
            known_strict_two_way_advantage='1/24 <= a < sqrt(2)/8')
(root/'oneway-checks.json').write_text(json.dumps(report,indent=2)+'\n',encoding='utf8')
print(json.dumps(report))
