# Eight six-level parties: explicit 32-cut construction and a tight scoped upper bound

**Research increment, 25 December 2026.** The following is a restricted extremal result, not AME(8,6) existence or an unrestricted optimum.

<a id="eight-six-construction"></a>
## E1. Explicit state attaining 64 maximally mixed four-site marginals

Index sites by 0 through 7 and compute coordinates in $\mathbb Z_6$. Let
$$A=\begin{pmatrix}0&1&1&1\\-1&0&1&1\\-1&-1&0&1\\-1&-1&-1&0\end{pmatrix},\quad M=[I_4\mid A],$$
$$C=\begin{pmatrix}0&2&0&1&2&2\\1&0&0&0&0&2\\1&0&1&2&0&0\\1&0&0&0&0&2\\0&2&0&1&2&2\\2&1&1&1&1&0\end{pmatrix}.$$
Let $\xi=\exp(2\pi i/6)$ and $F(r,t)=\sum_{s=0}^5\xi^{ts+2C_{rs}}$. With $e_j$ the standard row vectors define
$$|\Psi\rangle=\frac1{216}\sum_{x\in\mathbb Z_6^4}\sum_{t\in\mathbb Z_6}F(x_2-x_0,t)|xM+t(e_0+e_2)\rangle.$$
This normalized state has exactly 6480 nonzero product-basis coefficients and 32 of its 35 complementary balanced bipartitions are maximally entangled. The six failed four-party marginals arise from cuts with sides containing site zero listed below.

| Cut side | Schmidt rank |
|---|---:|
| 0,1,2,7 | 36 |
| 0,2,3,5 | 36 |
| 0,2,4,6 | 324 |

**Proof.** Start with $6^{-2}\sum_x|xM\rangle$ and apply the two-site unitary on 0 and 2 taking $|i,j\rangle$ to $6^{-1}\sum_t F(j-i,t)|i+t,j+t\rangle$. The difference $j-i$ is invariant and on each difference block the matrix is circulant, diagonalized by the six-point Fourier transform with unimodular eigenvalues $\xi^{2C_{rs}}$, up to order. Hence it is unitary and normalizes the state. The three listed cuts place both touched sites on the same side, preserving the initial Schmidt ranks. For the equal-amplitude linear-code state the rank across $S|T$ is $|\pi_S C_0||\pi_T C_0|/|C_0|$, $C_0=\{xM\}$. Indeed the flattening is, after reordering by projection-kernel cosets, a disjoint union of all-ones blocks. Enumerating the two projection sets verifies the listed ranks.

The [standalone verifier](verify_ame86_32cuts.py) enumerates all coefficients and all 35 cuts by direct integer contraction, preserving the exact cyclotomic arithmetic $\xi^2=\xi-1$ with pairs representing $a+b\xi$. For each success the unnormalized Gram entries are exactly 36 on all 1296 diagonal entries and zero off diagonal, since $216^2/1296=36$. All three failed cuts and no others fail, verifying every cut rather than relying on random tests or floating-point tolerances. Each three-set has five four-set extensions, at most three of which can be failed (one per failed complementary pair); tracing a successful extension proves three-uniformity. Thus $Q_{\rm ex}(8,6)\ge64$.

<a id="two-site-bound"></a>
## E2. At most 64 for one two-party unitary on a binary-layer product

For any eight-qubit pure state and any eight-party $q$-dimensional pure state, regroup corresponding parties to local dimension $2q$. Apply a single arbitrary joint unitary supported on two of the resulting eight parties. The output has at most 32 successful balanced cuts (64 maximally mixed four-site marginals). At $q=3$ this is sharp by E1: the Chinese remainder theorem identifies the initial equal-amplitude $\mathbb Z_6$ code state with the product of its mod-2 and mod-3 equal-amplitude code states.

**Proof.** Every five-set $J$ in an eight-qubit pure state contains a four-set with nonmaximally mixed marginal. Otherwise its five four-site reductions are all maximally mixed, so in a Pauli expansion $32\rho_J=I+H$ only weight-five Pauli terms occur. The complementary three-site state is maximally mixed (trace a complementary successful four-site reduction, using purity across the balanced cut); thus $\rho_J^2=\rho_J/8$ and $H^2=2H+3I$. Spin flip $X\mapsto Y^{\otimes5}X^T Y^{\otimes5}$ changes the sign of each weight-five Pauli term, and so gives $H^2=-2H+3I$, a contradiction. This five-set obstruction is consistent with the known eight-qubit extremal bound.

The untouched six sites contain six five-sets, each of which includes a failed four-set in the qubit layer. Each failed four-set can cover only two of those five-sets; hence there are at least three distinct failed four-sets wholly on untouched sites, belonging to different complementary cuts. Product marginals on these sets cannot be maximally mixed if the binary factors fail, and the unitary leaves them unchanged. The number of successful complementary cuts is therefore at most 35−3. Likewise any joint unitary confined in total to at most three sites cannot make all cuts succeed, since a five-set of untouched positions remains. This is not an obstruction to a sequence of gates whose combined support is larger. □

## Evidence and literature boundary

[Replay log](ame86-replay.log): 1,505,952 exact coefficient-pair contributions, 35 cuts, 32 successes. Run `python3 verify_ame86_32cuts.py` with assertions enabled; no packages or empirical tolerance are needed.

[Zhang et al., Extremal Maximal Entanglement, arXiv:2411.12208](https://arxiv.org/abs/2411.12208) establishes the eight-qubit extremal number 56; the binary-layer obstruction is not a new eight-qubit extremal result. [Gupta et al., arXiv:2612.03319](https://arxiv.org/abs/2612.03319) studies related near-AME constructions in other dimensions. [Open Quantum Problems E14](https://openquantumproblems.com/p/E14) records the unrestricted open questions. Targeted searches did not locate the exact six-level state or the scoped sharp two-site result; no claim of worldwide priority. The full odd-multiplier family and local deformation claims are deferred pending separate review. In particular the 32-cut construction does not solve AME(8,6).

ChatGPT assisted with organizing research records, developing and checking mathematical arguments, developing and running verification programs, literature searches, and archive preparation. Code MIT; original proofs and data CC BY 4.0. Third-party sources retain their rights.
