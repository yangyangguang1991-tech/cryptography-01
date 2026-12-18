"""Check the rational endpoint improvement after replaying the centre certificate."""
from contextlib import redirect_stdout
from fractions import Fraction as F
import importlib.util
import io
import json
from pathlib import Path
import shutil
from tempfile import TemporaryDirectory

ROOT = Path(__file__).resolve().parents[1] / "repro" / "sector-transfer"


def transpose(a):
    return list(map(list, zip(*a)))


def product(a, b):
    assert len(a[0]) == len(b)
    return [[sum(x*y for x, y in zip(row, col)) for col in transpose(b)] for row in a]


def inverse(a):
    n = len(a)
    m = [row + [F(i == j) for j in range(n)] for i, row in enumerate(a)]
    for i in range(n):
        assert m[i][i] > 0
        m[i] = [x/m[i][i] for x in m[i]]
        for j in range(n):
            if j != i:
                m[j] = [x - m[j][i]*y for x, y in zip(m[j], m[i])]
    return [row[n:] for row in m]


def psd_rank(a):
    assert a == transpose(a)
    n = len(a)
    while any(any(row) for row in a):
        i = next(j for j, row in enumerate(a) if row[j] > 0)
        p = [j for j in range(len(a)) if j != i]
        a = [[a[j][k] - a[j][i]*a[i][k]/a[i][i] for k in p] for j in p]
    return n - len(a)


def check():
    with TemporaryDirectory() as t:
        d = Path(t) / "data"
        shutil.copytree(ROOT, d)
        path = d / "nov19-center-independent-verify.py"
        spec = importlib.util.spec_from_file_location("centre", path)
        mod = importlib.util.module_from_spec(spec)
        spec.loader.exec_module(mod)
        with redirect_stdout(io.StringIO()):
            r = mod.verify()
        cert = json.loads((d / mod.CERT).read_bytes())
        base = json.loads((d / mod.BASE).read_bytes())
    k = 4096
    assert r["verified"] and r["K"] == k
    assert base["meta"][0]["sizes"] == [k]
    assert base["columns"][0][:3] == [[[[],1]],[[[["b",0,0]],1],[[["c",0,0]],1]],[[[["b",0,0],["c",0,0]],1]]]
    den = int(cert["gram_factor_denominator"])
    b = [[F(int(x),den) for x in row] for row in cert["gram_factor_numerators"][0]]
    assert len(b) == 9
    g = product(b, transpose(b))
    assert psd_rank(g) == 9
    v = [[F(i==0),F(i in (1,2))] for i in range(9)]
    s = inverse(product(product(transpose(v),inverse(g)),v))
    assert psd_rank(s) == 2
    a = product(product(v,s),transpose(v))
    diff = [[x-y for x,y in zip(row,col)] for row,col in zip(g,a)]
    assert psd_rank(diff) == 7
    upper = F(r["old_finite_cap_probability"])
    lam = F(r["spectral_multiplier"])
    bound = F(r["bounds"]["H"])
    c = F(27781665601761,50000000000000)
    lower = (1 + (k-1)*c)/k
    assert lower == F(22763184127842259,40960000000000000)
    assert 0 < lower < upper < 1 and (4*k)**2*s[1][1] < lam

    def gap(p):
        h = 4*k*p-k
        return h+lam*p*(upper-p)+s[0][0]+2*h*s[0][1]+h*h*s[1][1]-bound

    assert gap(lower) > 0 and gap(upper) > 0
    print(json.dumps(dict(verified=True, K=k, positive_pivots=7, zero_remainder=2,
                          lower=str(lower), upper=str(upper), transfer=str(c),
                          positive_endpoint_signs=[1,1], strictly_concave=True),sort_keys=True))


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Assertions must be enabled")
    check()
