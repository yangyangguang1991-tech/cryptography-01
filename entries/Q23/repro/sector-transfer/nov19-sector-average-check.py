"""Independently expand the eight-term same-key square in orbit averages.

Use this script alongside the frozen witness. No numerical optimization,
source matrices, or supplied polynomial coefficients enter the check.
"""
from collections import defaultdict
from fractions import Fraction as F
from hashlib import sha256
from itertools import product
from pathlib import Path
import json


def signed_key(word):
    def form(w):
        exponent = sum(a == "c" and b == "b" and i != j
                       for n, (a, i) in enumerate(w) for b, j in w[n+1:])
        result = []
        for family in "bc":
            stack = []
            for a, i in w:
                if a != family:
                    continue
                if stack and stack[-1] == i:
                    stack.pop()
                else:
                    stack.append(i)
            result.extend((family, i) for i in stack)
        labels = {}
        return tuple((a, labels.setdefault(i, len(labels))) for a, i in result), (-1)**exponent

    other = {"b":"c", "c":"b"}
    symmetries = [form(tuple((other[a] if swap else a, i) for a, i in w))
                  for w in (word, word[::-1]) for swap in (False, True)]
    key = min(k for k, _ in symmetries)
    signs = {sign for k, sign in symmetries if k == key}
    return key, next(iter(signs)) if len(signs) == 1 else 0


def grouped_labels(count):
    """Set partitions for an ordered list, with exact injective multiplicity."""
    def build(labels, distinct):
        if len(labels) == count:
            yield tuple(labels), distinct
            return
        for i in range(1, distinct+2):
            yield from build(labels+[i], max(i, distinct))
    yield from build([], 0)


def falling(n, count):
    result = 1
    for i in range(count):
        result *= n-i
    return result


def coefficients(k):
    if k < 3:
        raise ValueError("The two distinct free labels require at least three keys.")
    # Label 0 is fixed; labels 1 and 2 within one word are sampled
    # without replacement from the k-1 other keys.
    terms = [(95, ()), (3, (("b",1),)), (-70, (("b",1),("b",0))),
             (-14, (("b",1),("b",2))), (-11, (("b",1),("c",2))),
             (87, (("c",1),)), (24, (("c",1),("c",0))),
             (-100, (("c",1),("c",2)))]
    middle = [(1, ()), (1, (("b",0),)), (-1, (("c",0),)),
              (-1, (("b",0),("c",0)))]
    coeff = defaultdict(F)
    for (left_weight,left), (right_weight,right) in product(terms, repeat=2):
        a = max((i for _,i in left), default=0)
        b = max((i for _,i in right), default=0)
        denominator = 4*falling(k-1,a)*falling(k-1,b)
        normalization = 0
        for labels, distinct in grouped_labels(a+b):
            if len(set(labels[:a])) != a or len(set(labels[a:])) != b:
                continue
            multiplicity = falling(k-1,distinct)
            normalization += multiplicity
            l = tuple((t,labels[i-1] if i else 0) for t,i in left)[::-1]
            r = tuple((t,labels[a+i-1] if i else 0) for t,i in right)
            scale = F(left_weight*right_weight*multiplicity,denominator)
            for c, word in middle:
                key, sign = signed_key(l+word+r)
                coeff[key] += scale*c*sign
        assert 4*normalization == denominator
    return {key:v for key,v in coeff.items() if v}


if __name__ == "__main__":
    root = Path(__file__).resolve().parent
    source = root / "nov19-l3local-eigenstate-face-K4096-H5008.json"
    data = json.loads(source.read_bytes())
    keys = [tuple(map(tuple,w)) for w in data["moment_keys"]]
    mu = {w:F(int(v),int(data["moment_denominator"])) for w,v in zip(keys,data["moment_numerators"])}
    coeff = coefficients(data["K"])
    assert set(coeff) <= set(keys) and all(len(w) <= 6 for w in coeff)
    expectation = sum(v*mu[w] for w,v in coeff.items())
    assert -F(121,100) < expectation < -F(6,5)
    result = dict(K=data["K"], witness_sha256=sha256(source.read_bytes()).hexdigest(),
                  definition="P* E_(+,-) P with E_(+,-)=(I+b0)(I-c0)/4",
                  coefficients_in_witness_order=[str(coeff.get(w,0)) for w in keys],
                  nonzero_coefficients=len(coeff), exact_expectation=str(expectation),
                  strict_bound="-121/100 < expectation < -6/5", verified=True)
    (root/"nov19-sector-average-check.json").write_text(json.dumps(result,indent=2)+"\n",encoding="utf-8")
    print(result["strict_bound"], "nonzero coefficients", len(coeff))
