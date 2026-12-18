# K16 / Mathematical review

Exact decorrelation by an appended parity block

[Statement](K16.pdf) · [Proof guide](EVIDENCE.md) · [Reproduction](REPRODUCE.md)

## Critical step and boundary cases

The prefix scores are fixed before comparing the necessary suffix test with the optimum. A constant record handles zero joint moment. Changing a sign reduces the remaining case to positive moment.

Since $`\nu^2-\lambda=1/(x+1)^2`$, a positive suffix length gives $`\lambda^d<\nu^{2d}`$. Both signed reserves must be checked after the possible sign reversal. The suffix actively changes the local rules, which distinguishes the construction from ignoring additional observations.

The additive length cost depends on the noise parameter. The suffix can change the output, so the argument gives no uniform finite length.

[Article and hypotheses](article.pdf) · [Source](article.tex) · [Execution record](CHECKS.json)

These are editorial checks of the arguments. Source links identify proof steps. The manuscripts and their finite certificates contain the proofs. This review is neither a formal verification nor an external referee report.

## [014 · Exact erasure by a class parity in the four-letter source](papers/class-parity/main.pdf)

[TeX source](papers/class-parity/main.tex)

[Lines 66 to 128](papers/class-parity/main.tex#L66-L128)  
Conditioning on the active set leaves independent fair signs. The constant Fourier coefficient gives the required product average even for functions coupling sites.

[Lines 130 to 196](papers/class-parity/main.tex#L130-L196)  
Check both sign reserves using the squared bound on delta. The threshold test uses the truncated reward, not its untruncated substitute. Rescaling the cutoff gives the additive length bound.

[Lines 198 to 255](papers/class-parity/main.tex#L198-L255)  
The covariance quadratic has roots on opposite sides of the prior. The explicit block calculation supplies a bounded positive joint moment and a diverging parity coefficient.

[Lines 256 to 286](papers/class-parity/main.tex#L256-L286)  
Small support for an optimizing distribution and two-point approximation are distinct conclusions. The truncated comparison fails by 23/1600.

Further derivation in this text  
[Line 174](papers/class-parity/main.tex#L174) · [Lines 221 to 225](papers/class-parity/main.tex#L221-L225)

## [032 · A partial-transpose proof of covariance domination for all powers of a four-letter source](papers/covariance/main.pdf)

[TeX source](papers/covariance/main.tex)

[Lines 67 to 171](papers/covariance/main.tex#L67-L171)  
Expand the partial transpose on shared and private forms. The apparent indefinite term is the transpose of a positive square.

[Lines 173 to 246](papers/covariance/main.tex#L173-L246)  
Telescoping works because both end matrices stay positive under transpose. Product evaluation is across entire words. Strict positivity of the orientation kernel gives the full zero set.

[Lines 248 to 306](papers/covariance/main.tex#L248-L306)  
The private Walsh projections commute with orientation exchange. For unequal noises the determinant is necessary since a negative quadratic loss dominates the fourth-order term.

[Lines 308 to 422](papers/covariance/main.tex#L308-L422)  
Regression and second-moment truncation give separate thresholds. The rare peak has growing second moment despite a bounded first moment.

Further derivation in this text  
[Line 388](papers/covariance/main.tex#L388)

## [075 · A sharp tensor remainder and a harmonic test for the four-letter source](papers/harmonic-remainder/main.pdf)

[TeX source](papers/harmonic-remainder/main.tex)

[Lines 64 to 107](papers/harmonic-remainder/main.tex#L64-L107)  
Check the two endpoint roots and the positive branch of the square root.

[Lines 109 to 176](papers/harmonic-remainder/main.tex#L109-L176)  
Transposition is simultaneous on a whole word. Averaging over light signs removes the residual product term.

[Lines 178 to 248](papers/harmonic-remainder/main.tex#L178-L248)  
The local extremum follows by taking the chord excess and optimizing over the endpoint classes. The small-parameter limit and the class sign give the two sharpness tests.

[Lines 250 to 311](papers/harmonic-remainder/main.tex#L250-L311)  
A single contrast permits the improved coefficient. Higher products use the original bound. Centering the squared residual yields the stated harmonic radius.

## Boundary of the claim

The suffix changes the functions being binarized. Ignoring extra samples does not confer the same benefit.

## Scope of the verification

The signed terms align on the active coordinates. The suffix of the construction changes the rule, so it cannot certify the unmodified function.

## Model and boundary checks

The strict and closed tails have different roles in assigning the threshold atom. After the private mass is removed, both sign capacities still exceed one quarter. The extra length depends on the given parameter.

## Additional checks

The threshold test uses r positive after a possible sign change. Both unused sign masses exceed one quarter, and the signal attenuation bound is at most 9/16. The suffix cost increment works since both nu<1 and lambda/nu<1.

### [class-parity](papers/class-parity/main.tex)

Using $`\nu^2-\lambda=1/(x+1)^2`$ gives residual masses at least 7/25 and 3/10. The real-part product has a purely imaginary unpaired phase term. For even lengths each of the sixteen surviving terms lies between zero and one half and a light-light term is positive.

### [covariance](papers/covariance/main.tex)

The telescoping inequality uses a partial transpose on the entire second word. The two real scores can be entangled across their own sites, so a single-site transpose would not suffice. Translating the scores recovers every variance direction by a limit. The imported allocation uses the same residual sign budgets.

### Execution record

Each distinct calculation ran in a fresh working directory with assertions enabled. Shared calculations have one identifier across entries. The [local record](CHECKS.json) gives the arguments, times, program hashes and output hashes. For instructions and scope, see [Reproduction](REPRODUCE.md).

| ID | Suite | Mode | Result | Output |
| --- | --- | --- | --- | --- |
| C092 | raw | Routine | Pass | [Replay](repro/receipts/raw/check.py.txt) |
| C093 | global | Routine | Pass | [Replay](repro/receipts/global/check.py.txt) |

The mathematical assessment is an AI-assisted editorial review. The computations verify their specified tasks. They do not confer external peer review, certify general analytic arguments or establish priority.
