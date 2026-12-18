"""Exact three-port comparison for H02, Cryptography, Volume I.

Use Python 3.11+ with assertions enabled. No network, external solver or
floating point arithmetic is used. The witness table is checked after
all computations, never used to choose the optimum.
"""
from fractions import Fraction as F
from itertools import product
from math import factorial
from pathlib import Path
from importlib import util
import hashlib
import json
import sys

ROOT = Path(__file__).resolve().parents[1]
DATA = ROOT / "repro" / "asymptotic"
TABLE = ROOT / "proofs" / "three-port.json"
RATES = ((F(1,3), F(1,2), F(3,4)), (F(1,2), F(1,3), F(1,2)))


def load_module(name):
    spec = util.spec_from_file_location(name, DATA / (name + ".py"))
    obj = util.module_from_spec(spec)
    spec.loader.exec_module(obj)
    return obj


def evaluate(model, exceptional):
    g = model.game
    rate, degree = model.local_type(g.prefix[0][-1])
    n = len(g.chains)
    policies = list(product(*(tuple(sorted(v)) for v in g.actions)))
    assert len(policies) <= 24

    def limiting_row(fixed, end=()):
        # end[0] specifies the last call, end[1] the penultimate, etc.
        base = [{c:F(1) for c in col} for col in g.ids]
        for step in end:
            nxt = []
            for p,i in enumerate(step):
                a = model.q[i]
                nxt.append({c:(a*base[p][c]+(1-a)*(base[t][c] if t>=0 else 0))/rate
                            for c,t in g.column_next[p][i].items()})
            base = nxt
        row = []
        for c in range(n):
            p, order = 0, 0
            term, out = F(1), F(0)
            while p >= 0:
                i = fixed[p]
                a = model.q[i]
                if a > rate:
                    return None
                if a == rate:
                    order += 1
                    if order > degree+1:
                        return None
                else:
                    term /= 1-a/rate
                if order == degree+1:
                    out += term*base[p][c]
                term *= (1-a)/rate
                p = g.column_next[p][i][c]
            row.append(out/factorial(degree))
        return tuple(row)

    def solve(rows):
        matrix = list(rows)
        v, mix, prior = model.tail.game.saddle(matrix)
        assert min(mix+prior) >= 0 and sum(mix) == sum(prior) == 1
        assert max(sum(x*row[c] for x,row in zip(mix,matrix)) for c in range(n)) == v
        assert min(sum(x*y for x,y in zip(prior,row)) for row in matrix) == v
        return v,mix,prior

    rows = {}
    for policy in policies:
        row = limiting_row(policy)
        if row is not None:
            rows.setdefault(row,(policy,()))
    assert rows
    v,mix,prior = solve(rows)
    stationary = v
    limits = [str(v)]
    if exceptional:
        assert rate == F(3,4) and degree == 0 and len(policies) == 12
        assert len(g.chains) == 4 and stationary == F(704,501)
        # Reproduce the displayed six rows and both saddle certificates.
        def decode(query):
            i,j,k = [int(c)-1 for c in query]
            return i,j,0,2,k,1,2
        expected = ((0,216,0,432), (0,216,432,216), (0,432,0,270),
                    (432,270,0,270), (216,135,270,135), (216,180,180,180))
        displayed = [limiting_row(decode(p)) for p in ("112","113","212","232","312")]
        assert set(displayed) == set(rows) and len(rows) == 5
        displayed.append(limiting_row(decode("312"),(decode("212"),)))
        for row, target in zip(displayed,expected):
            assert tuple(135 * x for x in row) == target, (row, target)
        for weights, total, top in [((45,0,60,44,352,0),501,704),
                                    ((15,0,20,0,88,132),255,352)]:
            assert sum(weights) == total
            assert all(sum(w * r[c] for w,r in zip(weights,displayed)) == top
                       for c in range(4))
        assert min(sum(w * x for w,x in zip((45,120,176,160), r))
                   for r in displayed[:5]) == 704
        for delay in (1,2):
            for fixed in policies:
                for last in product(policies,repeat=delay):
                    row = limiting_row(fixed,last)
                    assert row is not None
                    rows.setdefault(row,(fixed,last))
            v,mix,prior = solve(rows)
            limits.append(str(v))
        assert v == F(352,255) < stationary
    # A saddle prior in the limiting matrix need not be a lower witness
    # for the original finite-horizon game. Check its actual optimal tail.
    actual,_ = model.values(prior)
    alternate = False
    if actual(0) != v:
        assert model.q == RATES[1] and v == 4
        prior = [F(int(chain[-1] in (1,4)),2) for chain in g.chains]
        alternate = True
    assert sum(prior) == 1 and min(prior) >= 0
    rep,steps = model.tail.construct(g,prior)
    assert max(rep) == rate and len(rep[rate]) == degree+1
    assert rep[rate][-1]/factorial(degree) == v
    if exceptional:
        assert [int(x*51) for x in prior] == [9,12,14,16]
        assert max(a for a,i in steps.values()) == 0
        assert {k:tuple(t) for k,t in rep.items()} == {
            F(1,3):(F(-9,85),), F(1,2):(F(-14,51),), F(3,4):(F(352,255),)}
    used = []
    for x,(row,(fixed,last)) in zip(mix,rows.items()):
        if not x:
            continue
        assert row == limiting_row(fixed,last)
        used.append(dict(weight=str(x), stationary=fixed, last_call_first=last,
                         payoffs=list(map(str,row))))
    return dict(rate=str(rate),degree=degree,coefficient=str(v),
                policy_class_values=limits,chains=g.chains,prefix_order=g.prefix,
                upper_mixture=used,lower_prior=list(map(str,prior)),alternate=alternate,
                tail_start=max(a for a,i in steps.values()),
                tail={str(s):list(map(str,t))for s,t in sorted(rep.items())})


def compute():
    helper = load_module("regularized")
    old = load_module("coefficient-game")
    tail = helper.load_tail(DATA)
    cases = []
    for mask in range(1,128):
        family = [s for s in range(1,8) if mask & (1<<(s-1))]
        for root in family:
            if any(s!=root and s & root == root for s in family):
                continue
            for j,q in enumerate(RATES):
                game = helper.Coefficients(family,root,q,tail)
                exceptional = family == [1,2,4,5,6,7] and j==0 and root==7
                record = evaluate(game, exceptional)
                try:
                    original = old.leading_game(game)
                    assert original["value"] == record["coefficient"]
                    covered = True
                except old.UnresolvedBase:
                    covered = False
                cases.append(dict(family=family,root=root,rates=list(map(str,q)),
                                  first_test_covers=covered,**record))
    assert len(cases) == 368 and sum(row["first_test_covers"] for row in cases) == 236
    assert sum(len(row["policy_class_values"])>1 for row in cases) == 1
    return cases


def main():
    if not __debug__:
        raise RuntimeError("Assertions must be enabled")
    records = compute()
    table = json.loads(TABLE.read_bytes())
    assert json.loads(json.dumps(records)) == table
    special, = [row for row in records if len(row["policy_class_values"])>1]
    print(json.dumps(dict(verified=True, games=len(records), first_test_covers=236,
                          newly_checked=132, matched_by_stationary_mixtures=367,
                          exceptional_values=special["policy_class_values"],
                          changed_priors=sum(row["alternate"] for row in records),
                          table_sha256=hashlib.sha256(TABLE.read_bytes()).hexdigest()),
                     sort_keys=True))


if __name__ == "__main__":
    main()
