// Run with Node.js: node verify-qubit-refinement.mjs [optional-output.json]
// No dependencies. Exact Q(sqrt(7)) identities plus floating-point checks.
import fs from 'node:fs';
import path from 'node:path';
import { fileURLToPath } from 'node:url';

const abs = x => x < 0n ? -x : x;
const gcd = (x, y) => { x = abs(x); y = abs(y); while (y) [x, y] = [y, x % y]; return x; };
function Q(a, b = 0n, d = 1n) {
  a = BigInt(a); b = BigInt(b); d = BigInt(d);
  if (d === 0n) throw new Error('Zero denominator');
  if (d < 0n) { a = -a; b = -b; d = -d; }
  const g = gcd(gcd(a, b), d);
  return { a: a / g, b: b / g, d: d / g };
}
const add = (x, y) => Q(x.a * y.d + y.a * x.d, x.b * y.d + y.b * x.d, x.d * y.d);
const neg = x => Q(-x.a, -x.b, x.d);
const sub = (x, y) => add(x, neg(y));
const mul = (x, y) => Q(x.a * y.a + 7n * x.b * y.b, x.a * y.b + x.b * y.a, x.d * y.d);
const divInt = (x, d) => Q(x.a, x.b, x.d * BigInt(d));
const sq = x => mul(x, x);
const printQ = x => `(${x.a} + ${x.b} sqrt(7)) / ${x.d}`;
const zero = x => x.a === 0n && x.b === 0n;
const one = Q(1n), aExact = Q(7n, -4n, 21n), u2 = Q(4n, 0n, 7n), v2 = Q(4n, 8n, 63n);
const oneSeventh = Q(1n, 0n, 7n);
const exactResiduals = {
  unitBlochNorm: sub(add(add(sq(aExact), u2), v2), one),
  weightOneWalshNormSquared: sub(add(divInt(sq(add(one, aExact)), 16n), divInt(v2, 4n)), oneSeventh),
  weightTwoWalshNormSquared: sub(divInt(u2, 4n), oneSeventh),
  weightThreeWalshNormSquared: sub(divInt(sq(sub(one, mul(Q(3n), aExact))), 16n), oneSeventh),
  weightThreeWalshCoefficient: sub(divInt(sub(one, mul(Q(3n), aExact)), 4n), Q(0n, 1n, 7n))
};

const sqrt7 = Math.sqrt(7);
const a = (sqrt7 - 4) / (3 * sqrt7), u = 2 / sqrt7, v = 2 * Math.sqrt(1 + 2 * sqrt7) / (3 * sqrt7);
const dot = (x, y) => x.reduce((sum, z, i) => sum + z * y[i], 0);
const norm = x => Math.sqrt(dot(x, x));
const z = [0, 0, 1];
const basis = [1, 2, 4];
const f = [[1, 0, 0], [-0.5, Math.sqrt(3) / 2, 0], [-0.5, -Math.sqrt(3) / 2, 0]];
const g = f.map(([x, y]) => [-y, x, 0]);
const r = Array(8);
r[0] = z; r[7] = z.map(x => -x);
for (let i = 0; i < 3; i++) {
  r[basis[i]] = z.map((w, j) => a * w + u * f[i][j] + v * g[i][j]);
  r[7 ^ basis[i]] = z.map((w, j) => -a * w + u * f[i][j] - v * g[i][j]);
}
function parity(x) { let p = 0; while (x) { p ^= x & 1; x >>= 1; } return p; }
const c = Array.from({ length: 8 }, (_, s) => [0, 1, 2].map(j =>
  r.reduce((sum, vector, x) => sum + (parity(s & x) ? -1 : 1) * vector[j] / 8, 0)));
const predicted = Array(8);
predicted[0] = [0, 0, 0]; predicted[7] = z.map(w => w / sqrt7);
for (let i = 0; i < 3; i++) {
  predicted[basis[i]] = z.map((w, j) => (1 + a) * w / 4 - v * g[i][j] / 2);
  predicted[7 ^ basis[i]] = f[i].map(w => u * w / 2);
}
const numeric = {
  maxUnitNormSquaredResidual: Math.max(...r.map(vector => Math.abs(dot(vector, vector) - 1))),
  meanBlochNorm: norm(c[0]),
  maxWalshFormulaResidual: Math.max(...c.flatMap((vector, s) => vector.map((w, j) => Math.abs(w - predicted[s][j])))),
  maxNonzeroWalshNormSquaredResidual: Math.max(...c.slice(1).map(vector => Math.abs(dot(vector, vector) - 1 / 7))),
  securityDistance: c.slice(1).reduce((sum, vector) => sum + norm(vector), 0) / 14,
  exactSecurityDistanceNumeric: 1 / (2 * sqrt7),
  // For M_x=tau_x/4, Tr(tau_x^2)=(1+|r_x|^2)/2.
  attainingPovmSuccess: r.reduce((sum, vector) => sum + (1 + dot(vector, vector)) / 64, 0),
  guessingProbabilityUpperBound: 1 / 4,
  dimensionOneExactMaximum: 1 / 7
};
numeric.securityDistanceResidual = Math.abs(numeric.securityDistance - numeric.exactSecurityDistanceNumeric);
numeric.povmSuccessResidual = Math.abs(numeric.attainingPovmSuccess - 1 / 4);
const tolerance = 1e-12;
const passedExact = Object.values(exactResiduals).every(zero);
const residualKeys = ['maxUnitNormSquaredResidual', 'meanBlochNorm', 'maxWalshFormulaResidual',
  'maxNonzeroWalshNormSquaredResidual', 'securityDistanceResidual', 'povmSuccessResidual'];
const passedNumeric = residualKeys.every(key => numeric[key] < tolerance);
const result = {
  statement: 'n=3, independent uniform nonzero seed, H_min(X|E)>=2: exact optimum 1/(2 sqrt(7)); minimum attaining side-information dimension 2.',
  provenance: 'Internal exact derivation and executable checks; originality and priority not established. Numerical checks are not a replacement for the proof.',
  exactArithmeticField: 'Q(sqrt(7)), represented with BigInt rational coefficients',
  exactIdentityResiduals: Object.fromEntries(Object.entries(exactResiduals).map(([key, value]) => [key, printQ(value)])),
  exactIdentitiesPassed: passedExact,
  numericalTolerance: tolerance,
  numericalChecks: numeric,
  numericalChecksPassed: passedNumeric,
  blochVectorsByIntegerInput: r,
  walshVectorsByIntegerSeed: c,
  allChecksPassed: passedExact && passedNumeric
};
const output = process.argv[2] ? path.resolve(process.argv[2]) : path.join(path.dirname(fileURLToPath(import.meta.url)), 'qubit-refinement-results.json');
fs.writeFileSync(output, JSON.stringify(result, null, 2) + '\n');
console.log(JSON.stringify({ output, allChecksPassed: result.allChecksPassed, numericalChecks: numeric }, null, 2));
if (!result.allChecksPassed) process.exitCode = 1;
