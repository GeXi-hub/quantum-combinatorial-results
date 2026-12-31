# Quantum information and combinatorial mathematics — selected results and proofs

**[Fixed research references and incremental update citations](RESEARCH_UPDATES.md)**


**gexi · 2026-12-23 · v1.5.0**

[![DOI](https://zenodo.org/badge/DOI/10.5281/zenodo.25552388.svg)](https://doi.org/10.5281/zenodo.25552388) · [All versions (concept DOI)](https://doi.org/10.5281/zenodo.25552387) · [ORCID](https://orcid.org/0009-0009-3316-5622)

**[Download the complete V1.5.0 archive](Quantum_Combinatorial_Results_v1.5.0.zip)** · 159 files including citation metadata · SHA-256: `5d0bb2ea2bfb4558a46d0694b0b1e8c9b538adb7b0f0c35ed798840615462dac`

## 31 December — order-six idempotent quantum Latin square classification

[Three classification results, rigorous proof extracts and full reproducibility materials](liqls-order6-2026-12-31/LIQLS_ORDER6_CLASSIFICATION.md). The maximum size of a common-diagonal pointwise-orthogonal order-six family is two; the exact paired cardinalities are (6,6), (6,8), (8,8), (10,10); the single-square spectrum has only one remaining undecided cardinality, 36. The exact certificate streams were replayed successfully on 31 December. This increment is separate from, and does not alter, the 30 December fixed DOI.


## 30 December — historical research proof supplement

[Seven reviewed research directions](HISTORICAL_RESULTS_2026-12-30.md) · [Complete proof and verification archive](Historical_Quantum_Research_2026-12-30.zip) · [Fixed DOI 10.5281/zenodo.25791844](https://doi.org/10.5281/zenodo.25791844). Includes common-support mixed QMDS codes, full-body correlations, CP combinatorial superoperators, idempotent quantum Latin squares, Rényi-order rigidity and a fixed-spectrum witness, Barker–Golay correspondence, and scoped AME rank/moment bounds. These are verified portions, not seven claims of worldwide priority or new ordinary AME existence points. Earlier fixed versions remain unchanged.

## 28 December — AME structural spectrum recovery

[Four infinite families and four additional parameters](AME_SCHMIDT_RECOVERED.md) · [31 finite examples](AME_SCHMIDT_POINTS.csv) · [Exact field verifier](AME_Schmidt_verify.py) · [Replay](AME_SCHMIDT_RECHECK.log) · [Checksums](AME_SCHMIDT_SHA256.txt). The operator-Schmidt argument gives continuous LU-inequivalent, nonstabilizer and indecomposable examples on specified homogeneous composite dimensions. Prior ordinary existence and previously implied joint structural properties are credited; ordinary AME counts do not change.

## 28 December — MSA v76 historical proof recovery

[Three grouped results and strict proofs](MSA_V76_RECOVERED.md) · [Ledger](MSA_V76_RESULTS.csv) · [Verification](MSA_V76_VERIFICATION.zip) · [Replay](MSA_V76_RECHECK.log) · [Checksums](MSA_V76_SHA256.txt). Adds the exact largest-entry optimum, disjoint-support bounds and odd-family optimum, and four-party fixed-support pure-code boundary classifications. Earlier MSA M1/M2 existence and two-row phase results are not repeated. These are scoped mathematical results, not new unrestricted AME existence parameters. No new DOI.

## Live update — 25 December 2026

**Eleven-party AME structure and support constraints.** Eight scoped statements have been reviewed and added in two proof modules. These are not new ordinary AME existence parameters.

| Research statement | Scope and proof |
|---|---|
| Saturated-point affine closure and the weight-six direction subspace | [S1](dec25-ame11-support-proof.md#support-closure), [S2](dec25-ame11-support-proof.md#saturation-bound) |
| At most 81 saturated atoms; affine rigidity above 78 | [S2](dec25-ame11-support-proof.md#saturation-bound) |
| General support: 972 or at least 981 | [S3](dec25-ame11-support-proof.md#support-gap) |
| Strictly non-saturated support: 972 or at least 999 | [S3](dec25-ame11-support-proof.md#support-gap) |
| Rigidity at 972: flat weights, index-four OA, minimum distance four | [S3](dec25-ame11-support-proof.md#support-gap) |
| Exact maximum of 444 maximally mixed five-site reductions on ternary Golay support | [G1](dec25-golay-obstructions.md#golay-cut-maximum) |
| At least five occupied Golay cosets for a hypothetical AME(11,3) | [G2](dec25-golay-obstructions.md#golay-four-cosets) |
| Specific Dodecacode–Golay coupling excluded for AME(11,6) | [G3](dec25-golay-obstructions.md#dodecacode-golay-coupling) |

[Exact finite verification scripts](AME11_972_verify.py) · [Golay verifier](AME11_Golay_verify.py) · [Independent replay log](dec25-ame11-recheck.log). The previous support bounds 844 and 919 are superseded, not added as separate results. AME(11,3) and AME(11,6) remain open. The fixed V1.5.0 DOI refers to the earlier archived release, not this increment.

### Supplement: eight-party six-level extremal construction

[Explicit 32-of-35 cut construction](dec25-eight-party-cut-bound.md#eight-six-construction) (64 of 70 four-site marginals), with a [tight two-party unitary upper bound](dec25-eight-party-cut-bound.md#two-site-bound) for a binary-layer product. The base case is independently certified; the full odd-multiplier family is not asserted here. [Exact verifier](verify_ame86_32cuts.py) · [Replay log](ame86-replay.log). AME(8,6) remains open.

## Live update — 23 December 2026

[Restricted AME graph classifications and encoding obstructions](dec23-ame-structure-increment.md): unweighted circulant classification for 8–29 parties; weighted circulant enumeration; fixed-vertex extension obstruction; restricted AME(11,6) and AME(13,42) support constraints. The verification log records exact reruns. These are structural results, not new AME existence parameters or general nonexistence claims. The frozen v1.5.0 DOI does not describe this later increment. [Proofs and reproducibility](dec23-ame-structure-increment.md) · [Certificate collection](dec23-structure-certificates.json) · [Recheck log](dec23-structure-recheck.log).

## Research highlights

We investigate the mathematical structure of multipartite quantum states and related combinatorial designs, deriving exact classifications, constructions, bounds and equality conditions.

- **Quantum entanglement:** classify seven-party five-dimensional stabilizer states into 32 unmarked and 125 marked classes in the stated equivalence model; prove the unrestricted eight-qutrit bound of 33 maximally entangled balanced cuts and characterize its equality spectrum.
- **Uniform states and quantum arrays:** determine the flat rank spectrum of seven-qubit three-uniform mixed states, and study fixed-basis rank spectra, extreme points, support restrictions and restricted QOA/QMOA models.
- **Combinatorial mathematics and quantum codes:** develop modular constructions and phase-completion criteria for magic solution arrays; derive orthogonal-array capacity, toric-design and quantum-code bounds; analyze specified complex Hadamard and MUB phase models.

Version 1.5.0 contains **54 result-and-proof notes** across six research areas, with exact verification programs, certificates and literature comparisons. Known results are credited; the archive distinguishes new-result candidates from established constructions and does not claim worldwide priority.

Browse the six subject collections directly via the theorem links below. The complete ZIP preserves all individual proofs, original source-code and certificate paths, and the manifest.

This is a selected results-and-proofs collection, organized by mathematical subject. The separate AME parameter-existence and strict double-sum QMOA parameter-existence collections are out of scope. Single-sum projection ranks, fixed-basis spectra, extremality, classification, sparse support bounds, and restricted nonexistence results remain in this comprehensive collection. No manuscript PDF, full TeX paper, or private audit ledger is included.

## 1. AME and uniform-state structure

### Open-parameter structural increment — 26 December 2026

[Statements, full proofs, literature scope and exact verifiers](dec26-ame-structural-results.md).

- A hypothetical AME(8,6) must have at least **1836** nonzero amplitudes and at most 756 saturated amplitudes in any local orthonormal product basis.
- The specific G3 five-sector model of seventeen qutrits has minimum eight-uniform mixed-state rank 27; no unrestricted rank or AME nonexistence claim.
- Six-qutrit two-body purity inequality and a conditional negative-spectrum bound relevant to AME(11,3).

[Enumeration](AME86_check.py) · [G3 certificate](AME17_G3_five_sectors.py) · [Purity certificate](AME11_purity_check.py) · [Replay log](dec26-ame-recheck.log). These four living structural statements leave ordinary AME parameter counts and the frozen V1.5.0 archive and DOI unchanged.


- [Seven-party five-dimensional stabilizer classification](01-ame-uniform-structure.md#result-01): 32 unmarked and 125 marked local-Clifford/permutation classes, with exact verification (`01-ame-uniform-structure/ame7_5_stabilizer_classification/README.md`, in the archive).
- [Eight-qutrit balanced cuts](01-ame-uniform-structure.md#result-02): maximum 33 of 35 and equality structure for unrestricted pure states; stabilizer optimum and attainment already public (Dahbi and Gupta et al.).
- [Adjacent flat marginal purity](01-ame-uniform-structure.md#result-03): exact bound and equality spectrum.
- [Eight-qubit four-uniform purity bound](01-ame-uniform-structure.md#result-04): purity at most 3/16 and rank at least 6; no attainment claim.
- [Nonnegative balanced isometries](01-ame-uniform-structure.md#result-05): minimum environment rank, transport-tree identity, finite purity optimum and a 5-to-3 example.
- [Weighted mixed states](01-ame-uniform-structure.md#result-06): odd-dimensional family and a weighted block advantage.
- [First integer-layer marginal spectra](01-ame-uniform-structure.md#result-07): exact finite Kronecker-positive counts, no continuous optimum claim.
- [Binary-labelled two-coset LU equivalence](01-ame-uniform-structure.md#result-08): exact prime-field nested-code criterion and seven-party inequivalent pair.
- [Coset-state spectra and natural Weyl stabilizers](01-ame-uniform-structure.md#result-09).
- [Fiber-rounded support bound](01-ame-uniform-structure.md#result-10): arbitrary complex amplitude support lower bounds and 48-term exact minimum in a specified family.
- [Heterogeneous mixed-state spectral optimum](01-ame-uniform-structure.md#result-11): majorization and strict separation from flat spectrum at (737,3,3,3,3).

- [Nine-ququart projective-measurement obstruction (credited stabilizer-space lemma)](01-ame-uniform-structure.md#result-12).
- [Seven-qubit odd-rank shadow bound](01-ame-uniform-structure.md#result-13).
- [Ten-ququart mother-code images](01-ame-uniform-structure.md#result-14).
- [Marked abelian p-group coset LU equivalence](01-ame-uniform-structure.md#result-15), fixed data and marked-set condition only.
- [Mixed binary–odd-prime phase cut restriction](01-ame-uniform-structure.md#result-16), including nonlinear control and the common-basis trace-distance bound.
- [Positive-weight binary-first-party irredundant support](01-ame-uniform-structure.md#result-17).
- [Arbitrary-weight (3,3,4,4,m) distance obstruction](01-ame-uniform-structure.md#result-18).
- [Twenty- and twenty-three-position diagonal support](01-ame-uniform-structure.md#result-19).
- [Four locally rigid heterogeneous two-uniform LU classes](01-ame-uniform-structure.md#result-20), with four exact root and full-Jacobian certificates.
- [Twenty-position Gram rank and 23-position Schmidt-rank restrictions](01-ame-uniform-structure.md#result-21).
- [Opposite singular-face normal form and Bloch angle bounds](01-ame-uniform-structure.md#result-22), including exact polynomial exclusion.
- [Eight-ququart phase-curve neighborhood rigidity](01-ame-uniform-structure.md#result-23): fixed rank-16 exceptional cut, not global AME nonexistence.

## 2. QOA/QMOA structure (no strict double-sum QMOA existence theorems)

- [Eight-ququart fixed-basis rank spectrum and extreme points](02-qoa-qmoa-structure.md#result-01), certificates (`02-qoa-qmoa-structure/ququart8_extreme_states/README.md`, in the archive).
- [General even-party fixed-basis rank spectra](02-qoa-qmoa-structure.md#result-02): superregular and shared-infinity constructions; exact restricted ranks and extremal spectra.
- [Seven-qubit three-uniform projection ranks](02-qoa-qmoa-structure.md#result-03): single-sum only; rank 2 is explicit in Kłobus et al. and all even ranks are public-derived. Odd-rank attainability and the resulting complete classification are candidates.
- [Complement-shadow and minimum-support restrictions](02-qoa-qmoa-structure.md#result-04).

- [GHZ-orbit exact restricted minima](02-qoa-qmoa-structure.md#result-05).
- [Saturation of the row-rank bound](02-qoa-qmoa-structure.md#result-06).
- [Fixed evaluation basis ranks](02-qoa-qmoa-structure.md#result-07).
- [Six-party fixed graph-label restrictions](02-qoa-qmoa-structure.md#result-08).
- [Fixed eight-ququart defect extensions and packing](02-qoa-qmoa-structure.md#result-09).

- [Full-frequency Butson eight-block bound](02-qoa-qmoa-structure.md#result-10): fixed model only, analytic arbitrary-dyadic compression and exact certificates.

## 3. Magic solution arrays

- [Exact modular existence and support](03-msa.md#result-01).
- [Two-row fixed-representation phase completion](03-msa.md#result-02).
- [Five-party nonconstant probability weights](03-msa.md#result-03), including heterogeneous weights.
- [Six-party nonconstant probability weights](03-msa.md#result-04), exact determinant, polynomial and interval checks (`03-msa/verify_six_body.py`, in the archive).
- [Carry-preserving modular-sum recursion](03-msa.md#result-05).

- [Exact modular product criterion](03-msa.md#result-06).
- [Four-party modular-phase criteria and obstruction](03-msa.md#result-07).
- [Odd-party ordinary modular-sum support](03-msa.md#result-08).

## 4. Combinatorial designs

- [Three-wise independence and mixed-level capacity](04-combinatorial-design.md#result-01).
- [Refined OA capacities](04-combinatorial-design.md#result-02): coprime, high-order net, Latin squares of all orders at least three, and strength-three cases.
- [Four-wise independence and orthogonal-factor capacity](04-combinatorial-design.md#result-03).
- [Positive weighted projective toric designs with swap symmetry](04-combinatorial-design.md#result-04).
- [Classical IrMOA arithmetic obstruction](04-combinatorial-design.md#result-05), restricted necessary condition.

- [Three-color quotient label capacity and common-kernel rigidity](04-combinatorial-design.md#result-06).

## 5. Quantum codes

- [Exact MSA packing and fixed four-party extension](05-quantum-codes.md#result-01).
- [Common nonconstant MSA representations of nested QMDS codes](05-quantum-codes.md#result-02).
- [Carry-compatible MSA Fourier code](05-quantum-codes.md#result-03).
- [Sparse mixed-alphabet supports and code dimension](05-quantum-codes.md#result-04).

- [GF(9) Hermitian nesting and logical-weight obstructions](05-quantum-codes.md#result-05).

## 6. Complex Hadamard matrices and mutually unbiased bases

- [Dimension-12 phase compatibility and triple invariants](06-hadamard-mub.md#result-01), exact certificate (`06-hadamard-mub/verify_mub12.py`, in the archive). The underlying five-MUB existence is known.
- [Sparse continuous phase completion and local rigidity](06-hadamard-mub.md#result-02), exact certificate (`06-hadamard-mub/verify_local_completion.py`, in the archive).

## Proof and scope

Each result note supplies a proof or a specified finite exact proof with its certificate. These are selected notes, not all theorems from the seven source documents. Version 1.5.0 replays all 23 executable verification entry points and reviews the 54 result notes. The repeated zero-phase two-row classification has been consolidated into the phase-completion note; two-coset ray uniqueness is a cited lemma of the LU criterion. The 36m-run ternary OA bound remains outside the collection because two key articles could not be checked in full; its weaker determinant corollary is not a second independent result. The private ledger remains separate. References and coverage boundaries are provided in the notes and [COVERAGE.md](COVERAGE.md). The word “candidate” does not establish global priority or a completed peer review. Known ingredients and explicit identical results are credited and not claimed as new. Supporting computations are provided as research proof certificates, not as formal proof-assistant verification. See [verification log](VERIFICATION.txt) and [checksums](SHA256SUMS).

Across all 405 indexed source entries, 180 are selected in whole or in their indicated parts (including source rows consolidated into the same proof or corollary), 72 are proof dependencies, 85 are routed to separate QMOA existence work, 38 are explanatory lines, 28 are known/background, and two remain excluded from selection: one coverage-deferred bound and its weaker consequence. These are not counts of distinct novel theorems. A separate private audit records exact scope and unresolved coverage.



Original code is licensed under [MIT](LICENSE-CODE), and original proofs and research data under [CC BY 4.0](LICENSE-RESULTS.md), with third-party rights retained. See [citation metadata](CITATION.cff). This release contains results and proofs only, not complete manuscripts.
