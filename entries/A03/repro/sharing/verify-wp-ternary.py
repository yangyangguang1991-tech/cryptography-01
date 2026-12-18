"""Independent checker for wp-ternary-certificate.json (standard library only).
No SAT search and no import from the search program.
Rebuilds the mathematical constraints using Cartesian products and projections.
Checks a complete two-branch proof tree by unit propagation.
"""
from itertools import product, combinations
from pathlib import Path
import json, sys, hashlib

if not __debug__:
    raise SystemExit("Verification requires Python without -O or -OO.")


def require(condition, message=""):
    if not condition:
        raise AssertionError(message)


def expected_clauses():
    words=list(product(range(3),repeat=4))
    def number(word):
        return sum(value*(3**i) for i,value in enumerate(word))
    def variable(secret,word):
        return secret*81+number(word)+1
    expected={frozenset([1]),frozenset([86])}
    for a in words:
        for b in words:
            if sum(x!=y for x,y in zip(a,b)) <= 1:
                expected.add(frozenset([-variable(0,a),-variable(1,b)]))
    for retained in combinations(range(4),2):
        for a in words:
            # These are exactly the opposite-secret witnesses compatible with
            # privacy and perfect reconstruction, not a linearity assumption.
            witnesses=[b for b in words
                       if all(a[i]==b[i] for i in retained)
                       and sum(x!=y for x,y in zip(a,b))==2]
            for secret in (0,1):
                expected.add(frozenset([-variable(secret,a)]+
                             [variable(1-secret,b) for b in witnesses]))
    return expected

def unit_closure(clauses, assignment):
    assigned=dict(assignment)
    while True:
        implications={}
        for clause in reversed(clauses):
            if any(assigned.get(abs(lit)) == (lit>0) for lit in clause):
                continue
            unknown=[lit for lit in clause if abs(lit) not in assigned]
            if not unknown:
                return assigned,True
            if len(unknown)==1:
                lit=unknown[0]
                var=abs(lit)
                value=lit>0
                if var in implications and implications[var] != value:
                    return assigned,True
                implications[var]=value
        if not implications:
            return assigned,False
        assigned.update(implications)

def check_tree(node,clauses,assignment,stats):
    stats["visited_nodes"]+=1
    assigned, contradiction=unit_closure(clauses,assignment)
    if contradiction:
        stats["closed_by_unit_propagation"]+=1
        return
    require(set(node)=={"split","true","false"}, "Unjustified leaf")
    var=node["split"]
    require(type(var) is int and 1<=var<=162)
    require(var not in assigned, "Split variable is already fixed")
    for truth,child in ((True,node["true"]),(False,node["false"])):
        branch=dict(assigned)
        branch[var]=truth
        check_tree(child,clauses,branch,stats)

def check_controls(controls):
    for key,threshold in (("ternary_2_of_3",2),("quaternary_3_of_4",3)):
        supports=[{tuple(x) for x in group} for group in controls[key]]
        require(len(supports) == 2 and all(supports))
        alphabet = threshold + 1
        require(all(len(x) == alphabet and all(type(t) is int and 0 <= t < alphabet for t in x)
                    for group in supports for x in group), "Malformed control word")
        n=len(next(iter(supports[0])))
        for size in range(n+1):
            for subset in combinations(range(n),size):
                projections=[{tuple(x[i] for i in subset) for x in group}
                             for group in supports]
                if size<threshold:
                    require(projections[0]==projections[1], (key,"privacy",subset))
                else:
                    require(not(projections[0]&projections[1]), (key,"correctness",subset))

def main():
    path=Path(sys.argv[1]) if len(sys.argv)>1 else Path(__file__).with_name("wp-ternary-certificate.json")
    cert=json.loads(path.read_text(encoding="utf-8"))
    require((cert["n"],cert["q"],cert["threshold"],cert["variables"])==(4,3,3,162))
    require(all(type(cert[key]) is int for key in ("n","q","threshold","variables")), "Expected integer parameters")
    clauses=cert["clauses"]
    require(all(all(type(lit) is int and 1<=abs(lit)<=162 for lit in cl) for cl in clauses))
    expected=expected_clauses()
    actual={frozenset(cl) for cl in clauses}
    require(actual==expected, "CNF differs from independently generated model")
    require(len(clauses)==len(actual)==1703)
    stats={"visited_nodes":0,"closed_by_unit_propagation":0}
    check_tree(cert["proof"],clauses,{},stats)
    require(stats["visited_nodes"] == 329 and stats["closed_by_unit_propagation"] == 165, "Unexpected proof tree size")
    check_controls(cert["positive_controls"])
    print(json.dumps({"verified":True,"status":"UNSAT","cnf_clauses":len(clauses),
                      **stats,"positive_controls_verified":True,
                      "certificate_sha256":hashlib.sha256(path.read_bytes()).hexdigest()}))
if __name__=="__main__":
    main()
