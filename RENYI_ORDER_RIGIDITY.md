# Rényi-order rigidity and sharp finite exceptional-order sets

Historical research note, December 2026; analytic review and exact finite regression on 30 December. Let K be a finite-dimensional complex bipartite linear subspace. A(K) consists of positive finite orders α at which the Rényi entropy of the first reduced state is constant on the unit sphere of K; α=1 denotes von Neumann entropy. A fixed Schmidt spectrum includes multiplicities and zeros.

**Theorem.** Any irrational α∈A(K) forces fixed spectrum. If K has varying spectrum and maximum Schmidt rank r, then A(K)⊂Q_{>0}∖{1} and |A(K)|≤r−2. For every integer r>q≥1 there is a two-dimensional K⊂C^r⊗C^(2r) of varying full-rank spectrum with exactly A(K)={j/q:1≤j<r, j≠q}. Thus a set of positive finite orders universally forces fixed spectrum if and only if it is infinite, contains 1, or contains an irrational order.

### Proof: rigidity
Along a real line A+tB of coefficient matrices, the normalized reduced matrix has rational entries. On an unbranched interval of constant rank the positive eigenvalue functions f_i, with multiplicity, are algebraic and real analytic. The finite algebraic-function field they generate has a compact connected Riemann surface. If Σ_i f_i^α=C for positive irrational α, continue around any zero or pole P of these functions on the surface and return to a positive base point t_0. Writing v_i=ord_P(f_i)∈Z, subtraction of real parts gives
$$\sum_i f_i(t_0)^\alpha(1-\cos(2\pi\alpha v_i))=0.$$
Each term is nonnegative. Hence αv_i∈Z, forcing v_i=0. The f_i have trivial divisors, so are constant on the compact surface. The rational characteristic coefficients are constant globally and taking t=0 and ∞ gives the same spectrum for A and B. The α=1 result is already QS-001.

Choose a varying line with analytic distinct positive eigenvalues x_i and multiplicities m_i (d≤r distinct values), at a point where some x'_i≠0. The nonzero exponential polynomial F(u)=Σ_i m_ix'_i exp(u log x_i) has at most d−1 distinct real zeros: divide by one exponential, differentiate and induct using Rolle's theorem. Trace constancy gives F(0)=0, and each constant power-sum order α≠1 gives F(α−1)=0. There are at most d−2 such orders.

### Proof: sharp examples
For a rank-one qubit projection P take D=diag(1,−1), U=(2P−I)D∈SU(2). Then DUD=U*, tr U=2z with z=tr(DP). On C^r⊗C² define S(e_j⊗v)=e_{j+1}⊗v for j<r−1 and S(e_{r−1}⊗v)=e_0⊗Uv. Let J(e_j⊗v)=e_{r−1−j}⊗Dv. Then J=J*=J^{-1}, tr J=0 and JSJ=S*. With W a fixed isometry onto the +1 eigenspace of J of dimension r, set H=W*(S+S*)W/2. For −1<z<1, θ=arccos z, the eigenvalues of S are all rth roots of e^{±iθ}. J pairs conjugates, so H has eigenvalues cos((θ+2πk)/r), k=0,…,r−1. This holds at endpoints by continuity.

For h<r, H^h=2^{-h}Σ_a binom(h,a)W*S^{h−2a}W is affine in P: such shifts wrap at most once and blocks are I,U,U*. Its trace is constant by roots-of-unity cancellation. Set ε=1/(10q), M(P)=(I+εH)^q and Z=tr M(P) constant and positive. Since q<r, M is affine and extends homogeneously to a Hermiticity-preserving complex-linear map Φ on M₂ with tr Φ(X)=Z tr X. For Δ(X)=Φ(X)−tr(X)I and rank-one P, ||Δ(P)||≤η=(1+ε)^q−1≤exp(.1)−1<1/3. Each σ_x,σ_y is a difference of two projections, so ||Δ(E₁₂)||≤2η; the Choi matrix differs from I_{2r} in norm by at most 3η<1. It is strictly positive, of rank 2r. Φ/Z is CPTP; its Stinespring isometry realizes a two-dimensional subspace in C^r⊗C^{2r}.

Reduced eigenvalues are Z^{-1}(1+ε cos((θ+2πk)/r))^q, all positive, with maximum changing between z=1 and −1. For j<r, tr ρ^{j/q} is constant by the power trace identities. The upper bound shows no additional constant orders. For any finite rational set avoiding 1, choose a common denominator q and sufficiently large r so all orders are in the example. This proves universal forcing-set classification.

Prior work: [Blakaj–Wolf](https://arxiv.org/abs/2111.10363), [Blakaj–Manai](https://arxiv.org/abs/2302.09645) establish results on (non)semialgebraicity of entire entropy level sets; the latter distinguishes rational and irrational Rényi orders. Here the sharper claim concerns algebraic eigenvalue curves of all vectors in a complex subspace and finite sharp order sets, not novelty of the rational/irrational dichotomy itself. [Liu et al.](https://arxiv.org/abs/2612.03033) treats special equal-entanglement subspaces and the channel relation. Choi's CP criterion is standard. The existing von Neumann result is not re-counted. No global priority claim.


**Reproducibility:** the complete module (`subspace/`) with scripts and replay logs is included in the [fixed supplementary archive](Historical_Quantum_Research_2026-12-30.zip) and at [Zenodo](https://doi.org/10.5281/zenodo.25791844).
