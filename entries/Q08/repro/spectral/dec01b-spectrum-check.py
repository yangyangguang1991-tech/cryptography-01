"""Two exact expansions of the win operator and optional independent positivity replay."""
from collections import Counter
from fractions import Fraction as F
from hashlib import sha256
from itertools import product
from pathlib import Path
import argparse
import importlib.util
import json
import shutil
import subprocess
import sys
import tempfile


HERE = Path(__file__).resolve().parent


def library(name):
    spec = importlib.util.spec_from_file_location(name, HERE/name)
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


def probability_coefficients(k):
    """Each concrete label pair is counted, including terms of total degree zero."""
    core = library("verify-moe-degree4-sos.py")
    terms = [((), (("b", i),), (("c", i),), (("b", i), ("c", i))) for i in range(k)]
    result = []
    for d in range(3):
        counter = Counter()
        for labels in product(range(k), repeat=d):
            for parts in product(*(terms[i] for i in labels)):
                sign, key = core.coordinate(sum(parts, ()))
                if sign:
                    counter[key] += sign
        result.append({w: F(v, (4*k)**d) for w, v in counter.items() if v})
    return result


def schur_replay(point):
    files = ["nov19-d8-complete-primal-audit.py", "moe41-level4-reduction.json",
             "verify-moe-degree4-sos.py", "verify-moe-level4-reduction.py", "nov19-d8-centers.py"]
    with tempfile.TemporaryDirectory() as name:
        target = Path(name)
        for file in files:
            shutil.copyfile(HERE/file, target/file)
        shutil.copyfile(point, target/"nov19-d8-complete-point.json")
        subprocess.run([sys.executable, str(target/files[0])], cwd=target, check=True)
        data = json.loads((target/"nov19-d8-complete-primal-audit.json").read_bytes())
        assert data["verified"] and data["inequivalent_blocks"] == 52
        assert data["input_sha256"]["nov19-d8-complete-point.json"] == sha256(point.read_bytes()).hexdigest()
        assert data["formal_probability"] == "27707/50000"
        return data


def evaluate(point, coefficients):
    obj = json.loads(point.read_bytes())
    values = {tuple(map(tuple, w)): int(z) for w, z in zip(obj["moment_keys"], obj["numerators"], strict=True)}
    den = int(obj["denominator"])
    y = [sum(v*values[w] for w, v in terms.items())/den for terms in coefficients]
    return y


def transferred_range(point):
    obj = json.loads(point.read_bytes())
    d0 = int(obj["denominator"])
    v = {tuple(map(tuple,w)): F(int(j),d0) for w,j in zip(obj["moment_keys"],obj["numerators"],strict=True)}
    a = 200*v[(("b",0),)]
    d = 100*(1-v[(("b",0),("c",0))])
    score = F(obj["formal_probability"])
    assert a-d == 400*(score-F(1,2)) and d>0
    c = (a*a-400-d*d)/(4*d)
    assert c>0
    ends = []
    for n in range(2,301):
        if n<=100:
            above = 4*n*(score-F(1,2))**2>1
        else:
            above = c*c>n
        if above:
            ends.append(n)
    assert ends == list(range(86,132)) and F(131)<c*c<132
    return {"A":str(a),"d":str(d),"lower_endpoint":ends[0],"upper_endpoint":ends[-1],
            "exact_right_threshold":str(c*c)}


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--gram", action="store_true", help="also reconstruct and certify all 52 inequivalent blocks")
    args = parser.parse_args()
    point = HERE/"dec01b-spectral-point.json"
    cap = F(138537, 250000)
    former = json.loads((HERE/"nov19-d8-complete-audit.json").read_bytes())
    assert former["verified"] and F(former["exact_physical_upper"]) < cap
    coeff = probability_coefficients(100)
    y = evaluate(point, coeff)
    old = evaluate(HERE/"nov19-d8-complete-point.json", coeff)
    # The other implementation enumerates equality partitions, uses a different
    # sign-reduction algorithm, and computes all moments up to degree four.
    transfer = library("dec01-transfer-check.py")
    with tempfile.TemporaryDirectory() as name:
        tmp = Path(name)
        shutil.copyfile(point, tmp/"nov19-d8-complete-point.json")
        transfer.HERE = tmp
        other = transfer.scalar_moments()
    assert y == other[:3] and y[1] == F(27707, 50000)
    defect = cap*y[1]-y[2]
    assert defect < 0 and old[2]-old[1]**2 == F(43265054278037, 293337938638400000)
    result = {"verified": True, "K": 100, "point_sha256": sha256(point.read_bytes()).hexdigest(),
              "physical_cap_used": str(cap), "moments": list(map(str, other)),
              "ratio_second_to_first": str(y[2]/y[1]), "localizing_expectation": str(defect),
              "old_point_variance": str(old[2]-old[1]**2)}
    result["key_transfers"] = transferred_range(point)
    if args.gram:
        audit = schur_replay(point)
        (HERE/"dec01b-gram-audit.json").write_text(json.dumps(audit, indent=2)+"\n", encoding="utf-8", newline="\n")
    (HERE/"dec01b-spectrum-check.json").write_text(json.dumps(result, indent=2)+"\n", encoding="utf-8", newline="\n")
    print(result)


if __name__ == "__main__":
    main()
