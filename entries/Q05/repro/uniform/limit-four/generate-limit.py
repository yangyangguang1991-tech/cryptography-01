"""Generate all integer moment coefficients for the infinite-label hierarchy at any fixed level."""
import argparse
from collections import Counter
from functools import lru_cache
from itertools import combinations, permutations
import json
from pathlib import Path


def shapes(t, anchors=0):
    output=[]
    for length in range(t+1):
        for split in range(length+1):
            def visit(word,next_label):
                p=len(word)
                if p==length:
                    output.append(word)
                    return
                side=int(p>=split)
                for i in range(next_label+1):
                    if word and word[-1]==(side,i):
                        continue
                    visit(word+((side,i),),next_label+(i==next_label))
            visit((),anchors)
    return tuple(output)


def normalized(letters):
    parity=0
    right_counts=Counter()
    stack=([],[])
    for side,i in letters:
        if side==0:
            parity+=(right_counts.total()-right_counts[i])
        else:
            right_counts[i]+=1
        if stack[side] and stack[side][-1]==i:
            stack[side].pop()
        else:
            stack[side].append(i)
    labels={}
    word=tuple((a,labels.setdefault(i,len(labels))) for a in (0,1) for i in stack[a])
    return (-1)**(parity%2),word


@lru_cache(None)
def orbit(word):
    swap=tuple((1-a,i) for a,i in word)
    choices=[normalized(x) for x in (word,word[::-1],swap,swap[::-1])]
    chosen=min(w for sign,w in choices)
    signs={s for s,w in choices if w==chosen}
    return (signs.pop() if len(signs)==1 else 0),chosen


def arity(word):
    return len(set(i for _,i in word))


@lru_cache(None)
def kernel(a,b,match):
    r=arity(a)
    assign={j:i for i,j in match}
    number=r
    for j in range(arity(b)):
        if j not in assign:
            assign[j]=number
            number+=1
    sign,word=normalized(a[::-1]+tuple((side,assign[j]) for side,j in b))
    change,name=orbit(word)
    return sign*change,name


def coefficients(t=4):
    types=shapes(t)
    variables={():0}
    blocks=[]
    written=0
    for j in range(t+1):
        marks=[(i,perm) for i,a in enumerate(types) for perm in permutations(range(arity(a)),j)]
        entries=[]
        for row,(i,left) in enumerate(marks):
            for k,right in marks[row:]:
                c=Counter()
                match=tuple(zip(left,right))
                for n in range(j+1):
                    coef=(-1)**(j-n)
                    for sub in combinations(match,n):
                        sign,name=kernel(types[i],types[k],tuple(sorted(sub)))
                        if sign:
                            index=variables.setdefault(name,len(variables))
                            c[index]+=sign*coef
                entry=sorted((v,n) for v,n in c.items() if n)
                entries.append(entry)
                written+=len(entry)
        blocks.append(dict(overlap=j,rows=marks,upper_row_major=entries))
    return dict(level=t,encoding="zero-based (side,label), 0=Bob and 1=Charlie. y_empty=1. Each term is [variable,integer].",
                symmetries="label permutations, real adjoint and receiver exchange",
                word_types=types,variables=tuple(variables),
                four_times_win=dict(constant=1,terms=[[variables[((0,0),)],2],[variables[((0,0),(1,0))],1]]),
                blocks=blocks,nonzero_integer_terms=written)


if __name__=="__main__":
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument("--level",default=4,type=int)
    p.add_argument("--write",required=True,type=Path)
    opts=p.parse_args()
    if opts.level<1:
        p.error("level must be a positive integer")
    c=coefficients(opts.level)
    opts.write.write_text(json.dumps(c,separators=(",",":"))+"\n",encoding="utf-8")
    print(json.dumps(dict(level=c["level"],block_sizes=[len(b["rows"]) for b in c["blocks"]],
                          variables=len(c["variables"]),terms=c["nonzero_integer_terms"])))
