"""Check an integer SOS upper bound for a quadratic polynomial of the win operator."""
from fractions import Fraction as F
from hashlib import sha256
from pathlib import Path
from zipfile import ZipFile
import argparse
import importlib.util
import json


HERE = Path(__file__).resolve().parent


def library(name):
    spec = importlib.util.spec_from_file_location(name, HERE/name)
    obj = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(obj)
    return obj


def rational_root_cap(target, g, u, beta):
    def transform(x):
        return x+beta*(x-g)*(u-x)
    assert beta*(u-g) < 1 and target >= g
    if target >= u:
        return u
    denom = 10**12
    left, right = int(g*denom), int(u*denom)
    assert transform(F(left,denom)) <= target < transform(F(right,denom))
    while right-left > 1:
        mid = (left+right)//2
        if transform(F(mid,denom)) <= target:
            left = mid
        else:
            right = mid
    assert transform(F(left,denom)) <= target < transform(F(right,denom))
    return F(right,denom)


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--rebuild", action="store_true", help="expand every orbit product from its words")
    args = parser.parse_args()
    read = lambda p: json.loads((HERE/p).read_bytes())
    cert = read("dec01b-spectral-upper.json")
    assert cert["K"] == 100 and cert["beta"] == 32
    g, u, beta = F(cert["g"]), F(cert["u"]), cert["beta"]
    assert g == F(11,20) and u == F(138537,250000)
    history = read("nov19-d8-complete-audit.json")
    assert history["verified"] and F(history["exact_physical_upper"]) < u
    basepath = HERE/cert["base_columns_file"]
    assert basepath.name == "nov19-d8-complete-upper.json"
    digest = sha256(basepath.read_bytes()).hexdigest()
    assert digest == cert["base_columns_sha256"] == history["upper_certificate_sha256"]
    base = json.loads(basepath.read_bytes())
    keys = [tuple(map(tuple,w)) for w in base["moment_keys"]]
    idx = {w:i for i,w in enumerate(keys)}
    assert len(keys) == len(idx) == 3099 and keys[0] == ()
    spec = library("dec01b-spectrum-check.py")
    y0,y1,y2 = spec.probability_coefficients(100)
    D = int(cert["factor_denominator"])
    assert D > 0
    total = []
    for w in keys:
        v = D**2*(4*(1+beta*(g+u))*y1.get(w,0)-4*beta*y2.get(w,0)-(1+4*beta*g*u)*y0.get(w,0))
        assert F(v).denominator == 1
        total.append(int(v))
    operators = library("nov19-d8-audit.py")
    core = library("verify-moe-degree4-sos.py")
    cells_zip = None if args.rebuild else ZipFile(HERE/"dec01b-independent-cells.zip")
    oldD = int(base["factor_denominator"])
    oldtotal = [0]*len(keys)
    cells_count = 0
    for block, (meta, raw, factor, trusted) in enumerate(zip(base["meta"], base["columns"],
            cert["factor_numerators"], history["blocks"], strict=True)):
        sizes = tuple(meta["sizes"])
        cols = operators.parse_columns(raw,sizes,4 if block<24 else 5)
        oldfactor = base["factor_numerators"][block]
        dim = meta["dimension"]
        assert sum(sizes) == 100 and min(sizes)>0 and len(cols) == len(factor) == dim
        assert all(len(row) == dim and all(type(v) is int for v in row) for row in factor)
        col_digest = sha256(operators.packed([sizes,raw])).hexdigest()
        assert col_digest == trusted["columns_digest"]
        if cells_zip is None:
            cells = operators.calculate(cols,sizes,core,idx)
            assert sha256(operators.packed(cells)).hexdigest() == trusted["cells_digest"]
        else:
            packed = cells_zip.read(col_digest+".json")
            assert sha256(packed).hexdigest() == trusted["cells_digest"]
            cells = json.loads(packed)
        assert len(cells) == dim*(dim+1)//2
        for i,j,terms in cells:
            c = (1 if i==j else 2)*sum(x*y for x,y in zip(factor[i],factor[j],strict=True))
            d = (1 if i==j else 2)*sum(x*y for x,y in zip(oldfactor[i],oldfactor[j],strict=True))
            for w,m in terms:
                total[w] += c*m
                oldtotal[w] += d*m
        cells_count += len(cells)
        if block%2:
            core.coordinate.cache_clear()
            core.polynomial_pair.cache_clear()
        if block%12 == 11:
            print("Verified integer products through block",block+1,flush=True)
    if cells_zip is not None:
        cells_zip.close()
    assert len(history["blocks"]) == 53 and cells_count == 63411
    oldtotal[idx[(("b",0),)]] += 200*oldD**2
    oldtotal[idx[(("b",0),("c",0))]] += 100*oldD**2
    assert oldtotal == list(map(int,base["coefficients_scaled_by_D_squared"]))
    oldH = F(oldtotal[0]+sum(map(abs,oldtotal[1:])),oldD**2)
    oldcap = (100+oldH)/400
    assert oldcap == F(history["exact_physical_upper"]) == F(base["finite_cap"]) < u
    assert total == list(map(int,cert["coefficients_scaled_by_D_squared"]))
    remainder = F(sum(map(abs,total[1:])),D**2)
    upper = F(total[0],D**2)+remainder
    target = (1+upper)/4
    assert (remainder,upper,target) == tuple(F(cert[k]) for k in
            ("residual_l1","F_upper","probability_upper_before_inversion"))
    cap = rational_root_cap(target,g,u,beta)
    formal = F(read("dec01b-strong-point.json")["formal_probability"])
    strong = read("dec01b-strong-gram.json")
    assert strong["verified"] and F(strong["formal_score"]) == formal
    gap = formal-cap
    transfer = (100*cap-1)/99
    assert gap > F(4,10**6) and transfer+(1-transfer)/1245 < g
    out = {"old_bound_rederived": str(oldcap), "verified":True, "blocks":53, "cells":cells_count, "word_coordinates":len(keys),
           "integer_residual_l1":str(remainder), "f_lambda_upper":str(target), "physical_upper":str(cap),
           "formal_value":str(formal), "formal_minus_physical_lower":str(gap),
           "transferred_constant":str(transfer), "certificate_sha256":
           sha256((HERE/"dec01b-spectral-upper.json").read_bytes()).hexdigest()}
    (HERE/"dec01b-cut-audit.json").write_text(json.dumps(out,indent=2)+"\n",encoding="utf-8",newline="\n")
    print("PASS spectral SOS",float(target),float(cap),"gap",float(gap),flush=True)


if __name__ == "__main__":
    main()
