"""CRY-01-Q24. Exact verification of both rank minors and all 16 outcomes.
Copyright (c) 2026 Yang-Guang Yang. SPDX-License-Identifier: MIT.
Run with Python 3.11 or later. No nonstandard package or other file is used.
"""
from fractions import Fraction
from itertools import permutations, product
from math import prod

def check(ok):
    if not ok:
        raise ValueError("Exact witness identity failed")

def tr(M):
    return list(map(list, zip(*M, strict=True)))

def dot(a, b):
    return sum(x*y for x,y in zip(a,b,strict=True))

def mm(A,B):
    return [[dot(row,col) for col in tr(B)] for row in A]

def add(*terms):
    return [[sum(t*A[i][j] for t,A in terms) for j in range(len(terms[0][1][0]))]
            for i in range(len(terms[0][1]))]

def kron(A,B):
    return [[x*y for x in u for y in v] for u in A for v in B]

def det(M):
    n=len(M)
    s=0
    for order in permutations(range(n)):
        inv=sum(order[i]>order[j] for i in range(n) for j in range(i+1,n))
        s+=(-1)**inv*prod(M[i][order[i]] for i in range(n))
    return s

def square(A):
    return sum(dot(row,row) for row in A)

A=([[-2,0],[0,-2],[1,11]], [[0,0],[-4,4],[1,6]])
B=(tr(A[0]),add((-1,tr(A[1]))))
L=[[-1,-1],[3,4],[7,4],[5,-6],[0,5],[3,-2]]
S=sum(map(square,A))
G=mm(tr(L),L)
D=det(G)
check(S==199 and D==9089 and G==[[93,5],[5,98]])
I=[[int(i==j) for j in range(6)] for i in range(6)]
P=add((2,mm(mm(L,[[98,-5],[-5,93]]),tr(L))),(-D,I))
swap=[2*y+x for x in range(2) for y in range(3)]
Q=[[-P[i][j] for j in swap] for i in swap]
for M in [P,Q]:
    check(M==tr(M) and mm(M,M)==add((D**2,I)))
coords=list(product(range(2),repeat=2))
cols=[(0,0),(0,1),(0,2),(1,0)]
for M,index in [(P,lambda i,x:2*x+i),(Q,lambda i,x:3*i+x)]:
    minor=det([[M[index(i,x)][index(j,y)] for x,y in cols] for i,j in coords])
    check(minor==-389161722000016)
    print("Rank-four minor",minor)

W=[kron(A[j],B[k]) for j,k in coords]
check(sum(map(square,W))==S**2)
dist={}
for a,b in product([1,-1],repeat=2):
    # Normalized common eigenvector of Z tensor X and X tensor Z
    # with eigenvalues a and b has entries (1,a,b,-ab)/2.
    F=add(*zip((1,a,b,-a*b),W,strict=True))
    for u,v in product([1,-1],repeat=2):
        Y=mm(mm(add((D,I),(u,P)),F),add((D,I),(v,Q)))
        p=Fraction(square(Y),(8*S*D**2)**2)
        dist[a,b,u,v]=p
        print(a,b,u,v,p)
check(len(dist)==16 and sum(dist.values())==1)
score=sum(p for (a,b,u,v),p in dist.items() if (a,b)==(u,v))
check(score==Fraction(6548962500861,13085741926084) and score>Fraction(1,2))
print("PASS. Joint success",score)
