"""Exact, independent finite checks of the one-round flat HV-SZK protocol.

No imports from the discovery implementation. Exhaustive checks are a
supplement to the all-parameter proof, not a replacement for it.
"""
from collections import Counter
from fractions import Fraction as Q
from itertools import product, combinations
from pathlib import Path
import hashlib, json, time


def quantizer(k, r):
    b = Q(2*r+1, 2*r)
    powers = [Q(1)]
    while powers[-1] < k:
        powers.append(powers[-1]*b)
    return b, powers


def bucket(m, powers):
    return next(a for a, v in enumerate(powers) if v >= m)


def output_bit(a, flag, d, other_flag, powers, r):
    return int(Q(flag, 1)/powers[a]**r < Q(other_flag, 1)/powers[d]**r)


def psm_real(table, i, y, M):
    out = Counter()
    for shift in range(M):
        for pad in range(1 << M):
            masked = sum((table[j ^ shift][y] ^ ((pad >> (j ^ shift)) & 1)) << j for j in range(M))
            record = (i ^ shift, (pad >> i) & 1, masked)
            assert (((masked >> record[0]) & 1) ^ record[1]) == table[i][y]
            out[record] += 1
    return out


def psm_sim(outbit, M):
    out = Counter()
    for index in range(M):
        for padbit in (0, 1):
            for rest in range(1 << (M-1)):
                word = (outbit ^ padbit) << index
                j = 0
                for pos in range(M):
                    if pos != index:
                        word |= ((rest >> j) & 1) << pos
                        j += 1
                out[index, padbit, word] += 1
    return out


def tv(P, R):
    return sum(abs(P.get(x, 0)-R.get(x, 0)) for x in P.keys() | R.keys())/2


def main():
    started = time.time()
    counts = Counter()
    # Every Boolean function on [M] x [2], all inputs and every uniform seed.
    for M in (1, 2, 4):
        ideal = [psm_sim(b, M) for b in (0, 1)]
        for bits in product((0, 1), repeat=2*M):
            table = [bits[2*i:2*i+2] for i in range(M)]
            for i, y in product(range(M), range(2)):
                assert psm_real(table, i, y, M) == ideal[table[i][y]]
                counts['PSM_all_inputs_and_all_seeds'] += 1

    supports = [set(c) for j in range(1, 4) for c in combinations(range(3), j)]
    for S, U in product(supports, repeat=2):
        m, n = len(S), len(U)
        d = 1-Q(len(S & U), max(m, n))
        for r in range(1, 5):
            b, powers = quantizer(3, r)
            a, e = bucket(m, powers), bucket(n, powers)
            error = optimal = Q(0)
            for x in product(range(3), repeat=r):
                f = int(all(v in S for v in x))
                g = int(all(v in U for v in x))
                p, q = Q(f, m**r), Q(g, n**r)
                ph, qh = Q(f, 1)/powers[a]**r, Q(g, 1)/powers[e]**r
                assert p/b**r <= ph <= p and q/b**r <= qh <= q
                guess = int(ph < qh)
                error += (p if guess else q)/2
                optimal += min(p, q)/2
                counts['quantized_pointwise_bounds'] += 1
            assert optimal == (1-d)**r/2
            assert error <= b**r*optimal < 2*optimal or optimal == error == 0
            assert error <= (1-d)**r
            counts['flat_risk_inequalities'] += 1

    # Full Arthur view: source bit, BOTH private oracle draws, and BOTH PSM
    # messages. The simulator has the same draws and replaces the decoded bit
    # by the private source bit. Uniform pads are exhaustively enumerated.
    small = [{0}, {1}, {0, 1}]
    b, powers = quantizer(2, 1)
    N = 2*len(powers)
    M = 1 << (N-1).bit_length()
    ideal = [psm_sim(bit, M) for bit in (0, 1)]
    for S, U in product(small, repeat=2):
        real, sim = Counter(), Counter()
        m, n = len(S), len(U)
        error = Q(0)
        for source in (0, 1):
            for xp, xq in product(S, U):
                x = xp if source == 0 else xq
                a, d = bucket(m, powers), bucket(n, powers)
                i = 2*a+int(x in S)
                qflag = int(x in U)
                table = [[output_bit(j//2, j%2, d, qflag, powers, 1)] if j < N else [0] for j in range(M)]
                actual = psm_real(table, i, 0, M)
                weight = Q(1, 2*m*n*M*(1 << M))
                for record, multiplicity in actual.items():
                    real[source, xp, xq, record] += weight*multiplicity
                for record, multiplicity in ideal[source].items():
                    sim[source, xp, xq, record] += weight*multiplicity
                if table[i][0] != source:
                    error += Q(1, 2*m*n)
        assert sum(real.values()) == sum(sim.values()) == 1
        assert tv(real, sim) == error
        counts['complete_private_sample_transcript_laws'] += 1

    # Joint batch decoder: maximize over the ENTIRE source vector, allowing
    # arbitrary centralized collusion, rather than assuming product strategies.
    for S, U in product(small, repeat=2):
        for r, T in ((1, 2), (2, 2), (1, 3)):
            space = list(product(range(2), repeat=r))
            def mass(x, support):
                return Q(int(all(v in support for v in x)), len(support)**r)
            best = Q(0)
            for batch in product(space, repeat=T):
                scores = []
                for bs in product((0, 1), repeat=T):
                    score = Q(1, 2**T)
                    for x, bit in zip(batch, bs):
                        score *= mass(x, U if bit else S)
                    scores.append(score)
                best += max(scores)
            distance = 1-Q(len(S & U), max(len(S), len(U)))**r
            assert best == ((1+distance)/2)**T
            counts['centralized_joint_decoder_optima'] += 1

    for eps in (Q(1, 10), Q(1, 3), Q(1, 2), Q(9, 10), Q(1)):
        for t in (1, 2, 4, 8, 16):
            delta = Q(1, 2**(t+2))
            T = 1
            while Q(1, 2)**T > delta: T += 1
            r = 1
            while (1-eps)**r > delta/T: r += 1
            assert T*(1-eps)**r <= delta
            assert Q(1, 2)**T <= delta
            assert Q(2*r+1, 2*r)**r < 2
            counts['security_parameter_choices'] += 1

    for e1, e2 in ((Q(0), Q(1, 5)), (Q(1, 10), Q(1, 2)), (Q(2, 5), Q(1, 2)),
                   (Q(4, 5), Q(9, 10)), (Q(9, 10), Q(99, 100)), (Q(1, 2), Q(1))):
        for security in (1, 2, 4, 8, 16):
            delta = Q(1, 2**(security+2))
            A = 1
            while Q(1, 2)**A > delta: A += 1
            a, b = 1-e1, 1-e2
            r = 1
            while (2*A+1)*(b/a)**r > delta: r += 1
            exact_T = 2*A/a**r
            T = (exact_T.numerator+exact_T.denominator-1)//exact_T.denominator
            assert T*b**r <= delta
            assert T*a**r >= 2*A
            counts['one_round_tolerant_parameter_bounds'] += 1

    # Dyadic likelihood quantization for the non-flat extension. Enumerate all
    # pairs on a rational 1/4 probability grid, with zeros and nonuniform laws.
    laws = [tuple(Q(v, 4) for v in (i, j, 4-i-j)) for i in range(5) for j in range(5-i)]
    for P, R in product(laws, repeat=2):
        for r in (1, 2, 3):
            K = 3**r
            for L in (2, 4, 8):
                cutoff = Q(1, 2**L)
                def rounded(x):
                    if x < cutoff: return Q(0)
                    return next(Q(1, 2**a) for a in range(L+1) if Q(1, 2**a) <= x)
                error = overlap = Q(0)
                for xs in product(range(3), repeat=r):
                    p = q = Q(1)
                    for x in xs: p *= P[x]; q *= R[x]
                    ph, qh = rounded(p), rounded(q)
                    if p >= cutoff: assert p/2 <= ph <= p
                    if q >= cutoff: assert q/2 <= qh <= q
                    guess = int(ph < qh)
                    error += (p if guess else q)/2
                    overlap += min(p, q)
                assert error <= overlap + K*cutoff/2
                counts['nonflat_dyadic_tensor_risk_bounds'] += 1

    result = dict(status='PASS', scope='Exact finite verification; general validity is proved analytically in flat-szk-proof.tex.',
                  checks=dict(counts), arithmetic='stdlib fractions.Fraction; all seeds and indicated inputs enumerated exactly',
                  independent_of='Does not import flat_szk_check.py or its functions.',
                  script_sha256=hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),
                  seconds=round(time.time()-started, 3))
    target = Path(__file__).with_name('flat-psm-independent-verification.json')
    target.write_text(json.dumps(result, indent=2)+'\n', encoding='utf-8')
    print(json.dumps(result, indent=2))


if __name__ == '__main__':
    main()
