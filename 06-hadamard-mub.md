# Hadamard Mub

Author: gexi. Version 1.5.0.

All proof notes below are reproduced from the full [versioned archive](Quantum_Combinatorial_Results_v1.5.0.zip). Paths to associated code and data refer to the original archive layout. The complete original folder structure, verification scripts, and checksums are retained in the ZIP.

<a id="result-01"></a>
## 1. Dimension-12 phase compatibility and triple invariants
Original result file: `06-hadamard-mub/phase-compatibility.md`

# A 162-vertex phase-basis compatibility graph in dimension 12

Let $G=\mathbb Z_6\times\mathbb Z_2$, $U$ its normalized character matrix, $B_f=\operatorname{diag}(f)U$, $\zeta=e^{\pi i/3}$ and $\omega=\zeta^2$. In the lexicographic order on $G$ put
$$
S_1=\{(0,1),(3,0)\},\quad S_2=\{(2,0),(5,0)\},\quad
S_3=\{(2,1),(5,1)\},\quad S_4=\{(4,0),(4,1)\}.
$$
For $\epsilon\in\mathbb F_2$, $c\in\mathbb F_3^4$, let
$$ f_{\epsilon,c}(x,y)=(-1)^{\epsilon(x\bmod2)y}\omega^{\sum_j c_j1_{S_j}(x,y)}.$$
Define linear maps $L_0c=(c_1,c_4,c_2-c_3,c_1+c_2+c_3+c_4)$ and $L_1c=(c_2,c_3+c_4,c_1+c_3,c_1+c_2+c_4)$ over $\mathbb F_3$.

**Theorem.** $B_{f_{\epsilon,c}}$ and $U$ are mutually unbiased if and only if the four coordinates of $L_\epsilon c$ are nonzero. The 162 phase bases are mutually distinct even after phase and column permutation. In labels $(\epsilon,L_1c)$ their compatibility graph is the Cayley graph with difference set
$$\{0\}\times(\{\pm e_i\}\cup T_- )\quad\cup\quad\{1\}\times T,$$
where $T=\{\pm1\}^4$ and $T_-=\{t\in T:\prod_i t_i=-1\}$. It has 2592 edges, 6264 triangles, 3888 four-cliques and no five-cliques.

**Proof.** Two diagonal Fourier bases are unbiased exactly when the quotient phase function has zero periodic autocorrelation at every nonzero shift: by character orthogonality this is equivalent to constant squared Fourier magnitude 12 for the unnormalized transform. Exponents of $f$ are $3\epsilon(x\bmod2)y+2\sum c_j1_{S_j}$ modulo six. Represent $a+b\zeta$ by $(a,b)$; the six roots become $(1,0),(0,1),(-1,1),(-1,0),(0,-1),(1,-1)$. The exact finite proof in verify_mub12.py (`verify_mub12.py`, in the complete archive) enumerates the 162 possibilities and eleven shifts, checks that both coordinates of the autocorrelation vanish exactly for the stated condition, and checks the claimed graph edges on every unordered pair by that same criterion. Equality of two Fourier-type bases up to column permutation and phases implies their phase ratio is a scalar times a character (compare the constant character column); every pair difference is explicitly checked against those character exponents. The verifier counts cliques by a depth-first increasing-vertex recursion: each step appends one vertex from the intersection of all previous neighborhoods with vertices larger than the appended index; thus every clique is counted exactly once, and termination exhausts all possible extensions. The verified counts are 162, 2592, 6264 and 3888 for sizes 1–4 with no other sizes. This is an exhaustive integer proof, not floating-point sampling. ∎

# Two inequivalent five-MUB configurations and a continuous-family exclusion

Take A and B to consist of the coordinate basis plus the four Fourier-diagonal bases defined by the exponent vectors A and B in the verifier (the first vector is zero). Their mutual unbiasedness is checked by the same exact autocorrelation identity. For five bases $\mathcal M$ define $T(\mathcal M)$ to count triples of rays from distinct bases whose cyclic three-projector trace has zero real part, counting the ten unordered basis triples once. Then
$$T(A)=4896,\qquad T(B)=5184.$$
Consequently they are neither unitarily nor antiunitarily equivalent, allowing relabeling of bases/rays.

Moreover $B$ is neither unitarily nor antiunitarily equivalent to any point of the specific published one-parameter family in *More mutually unbiased bases*, arXiv:2609.40311v1, Supplement I.1.

**Proof.** The cyclic product is unchanged under common unitary and conjugated under antiunitary or an odd reordering of its three rays; zero real part is invariant. In the verifier the product is computed in $\mathbb Z[\zeta]$ (discarding positive normalization factors), with multiplication $(a,b)(c,d)=(ac-bd,ad+bc+bd)$, real part zero iff $2a+b=0$. It runs through all $10\cdot12^3$ triples, obtaining the exact counts above.

For the published family use the four exponent vectors PUB, obtained from its Eqs. (8)–(10), with the coordinate basis fixed; **the seed and its one-parameter deformation are prior work**, not new constructions. Its common unitary deformation of all four Fourier bases is $Q(t)=I+(e^{it}-1)vv^*$, $v=(e_1-e_6)/\sqrt2$ with zero-based row labels, exactly the published rows 2 and 7 in one-based indexing. The affected entries occur where the two rows are opposite, so those entries get a factor $e^{it}$ and all the others remain fixed. Thus only triples involving the coordinate basis may change, and each cyclic trace is multiplied by $e^{iwt}$ for $w\in\{-1,0,1\}$. For moving terms $|a+b\zeta|^2=a^2+ab+b^2=12$; the six integer solutions are $(-4,2),(-2,-2),(-2,4),(2,-4),(2,2),(4,-2)$. Their angles are odd multiples of $\pi/6$, so a moving term can have zero real part only for $t\in(\pi/3)\mathbb Z$. The verifier counts 4656 fixed real-zero terms; for each of $w=\pm1$ the counts in the six listed positions are respectively 60, 96, 60, 60, 96, 60. Direct substitution at the six special points gives 4896 at 0 and $\pi$, 4968 at the other four; at all nonspecial points the total is 4656. None equals 5184. This excludes the entire specified continuous family, not just sampled points. ∎

**Coverage:** ordinary five-MUB existence in dimension 12, the public seed and its row-pair deformation are already covered by https://arxiv.org/html/2609.40311v1. Here the new-result candidates are the specified 162-phase graph, exact clique counts, and the invariant exclusion of that *particular* family. Equal invariant values do not prove equivalence, and no assertion of classification of all five-MUB sets or world-first inequivalence is made. Other published families would need separate comparison.

## Simultaneous row-pair deformation for the two specified configurations

For either of the two configurations A and B above, let $U_0,\ldots,U_3$ be the four noncoordinate bases. With zero-based row indices the six disjoint pairs
$$
(r_j,s_j)=(2,3),(1,6),(8,9),(4,10),(5,11),(0,7)
$$
are equal-or-opposite entrywise in every column of each $U_a$. For arbitrary real parameters $t_1,\ldots,t_6$, put $v_j=(e_{r_j}-e_{s_j})/\sqrt2,\ P_j=v_jv_j^\dagger$ and $Q(t)=I+\sum_j(e^{it_j}-1)P_j$. The coordinate basis together with $Q(t)U_a$, $a=0,\ldots,3$, is again a set of five mutually unbiased bases.

**Proof.** The row-pair differences in $\mathbb Z_6\times\mathbb Z_2$ are nonzero elements of order two. For both A and B, each of the four phase vectors has row-pair exponent differences in $\{0,3\}$ modulo six; this is verified entry by entry by the attached exact check (`verify_er_pairs.py`, in the complete archive). Hence every character factor on the row difference is $+1$ or $-1$. The six disjoint pairs give mutually orthogonal rank-one projections, so $Q$ is unitary. On each pair the equal-entry direction is unchanged and the opposite-entry direction simply gains its corresponding scalar phase; magnitudes are unchanged. Thus each transformed basis is unbiased to the coordinate basis. Common left multiplication preserves all the other pairwise overlaps exactly. ∎

The public preprint [arXiv:2609.40311v1](https://arxiv.org/html/2609.40311v1) already constructs a one-parameter family by this rank-one row-pair technique (Supplement I.1), and the general ER deformation method is prior work. This note records only the explicitly checked six disjoint common pairs for both specified A/B configurations and their simultaneous deformation; it does not claim six independent parameters in the quotient by equivalence, a new general ER method, or a new five-MUB existence theorem.

---

<a id="result-02"></a>
## 2. Sparse continuous phase completion and local rigidity
Original result file: `06-hadamard-mub/local-completion.md`

# Sparse continuous completion, quantitative rigidity and a finite distance graph

Let $G=\mathbb Z_6\times\mathbb Z_2$, in lexicographic coordinate order, $\zeta=e^{i\pi/3}$, and $U$ be its normalized character matrix. Write $B_f=\operatorname{diag}(f)U$. Fix the coordinate basis and the three bases with phases $w_a=\zeta^{E_a}$, $a=0,1,2$, and let $w_3=\zeta^{E_3}$, where

$$
\begin{array}{c|rrrrrrrrrrrr}
E_0&0&0&0&0&0&0&0&0&0&0&0&0\\
E_1&0&2&5&2&2&4&5&0&0&0&5&4\\
E_2&0&5&5&2&4&3&5&0&0&3&1&0\\
E_3&0&3&5&5&2&3&3&3&2&5&5&3
\end{array}
$$

These phases are **published** in *More mutually unbiased bases*, [arXiv:2609.40311v1](https://arxiv.org/abs/2609.40311), equations (8)–(10) in the original manuscript. The following concern only a fixed Fourier model.

## Theorem 1. Continuous sparse completion

If $f$ has unit-modulus entries, $B_f$ is unbiased to all three fixed Fourier-type bases, and $f$ differs from $w_3$ at at most five positions (literal coordinate differences, not minimized over gauges), then $f=w_3$ or exactly one of the following modifications of $w_3$. Indices start at zero.

| positions | multiplier exponents of $\zeta$ |
|---|---|
| 0,4,7,10 | 2,4,2,4 |
| 1,5,6,11 | 4,2,4,2 |
| 2,3,5,11 | 4,4,2,2 |
| 4,8,9,10 | 4,2,2,4 |

**Proof.** For $a=0,1,2$ put $q_a=w_3\overline{w_a}$, $f=w_3(1+\delta)$, and let $A$ be the support of $\delta$. The Fourier transform of the cyclic autocorrelation $C_g(t)=\sum_x g(x+t)\overline{g(x)}$ is the squared modulus of the unnormalized Fourier transform. Consequently a unit-modulus $g=f\overline{w_a}$ gives unbiased bases iff $C_g(t)=0$ for all $t\ne0$. The constant term for $q_a$ is zero by the published seed (also checked exactly by direct summation). Subtraction gives
$$
\sum_x q_a(x+t)\overline{q_a(x)}
[\delta_{x+t}+\overline{\delta_x}+\delta_{x+t}\overline{\delta_x}]=0.
$$
Write $\delta_x=a_x+i\sqrt3 b_x$, and replace each unordered pair product $\delta_y\overline{\delta_x}$, $x<y$, by an independent complex variable $u_{xy}+i\sqrt3 v_{xy}$; use its conjugate for reversed order. This produces an integer real matrix $R=[L\ Q]$ with two rows per equation (scaled $2\Re,2\Im/\sqrt3$). Every solution lies in the projection of the real kernel onto the $2|A|$ original coordinates. Conversely the projection is used only as a necessary condition, not as sufficient for nonlinear feasibility.

The attached exact certificate constructs the matrix directly for every support, computes an integer basis spanning the rational kernel, and computes the dimension of its projected column space. Since all entries are rational, the same basis spans the real kernel. The exact counts are:

| size | dimension 0 | dimension 1 | dimension 2 |
|---:|---:|---:|---:|
|1|12|0|0|
|2|66|0|0|
|3|220|0|0|
|4|491|4|0|
|5|737|53|2|

For a one-dimensional projected space generated by $(a_x,b_x)$, a nonzero real multiple $s$ lies on all unit circles only if
$s=-2a_x/(a_x^2+3b_x^2)$ at every nonzero pair. Exactly four size-four branches are feasible. Of the 53 size-five branches, 18 fail the circle condition, 5 fail the original correlation equations, and 30 give previously found smaller-support solutions. All remaining tests use rational arithmetic in $\mathbb Q(i\sqrt3)$.

For the two-dimensional supports the projected bases (each entry is a pair) are:

- $A=(1,5,6,9,11)$: $v=((-1,0),(-1,0),(-3/2,-1/2),(-1,1),(0,0))$, $w=((-3,-1),(-3,1),(-3,-1),(0,0),(-3,1))$.
- $A=(2,3,5,7,11)$: $v=((3/2,1/2),(1,0),(0,0),(1,-1),(1,0))$, $w=((3/2,1/2),(0,-1),(-3,1),(3,-3),(0,1))$.

For $sv+tw$ in the first case the circles at coordinates 9 and 11 force $s,t\in\{0,1/2\}$; at coordinate 1 both choices with $s=1/2$ fail. In the second case the circles at coordinates 5 and 7 force $t\in\{0,1/2\}$, $s+3t\in\{0,-1/2\}$; the circle at coordinate 2 rules out $(-1/2,0),(-2,1/2)$. Thus the remaining pairs are respectively $(0,0),(0,1/2)$ and $(0,0),(-3/2,1/2)$. Direct exact substitution in the original autocorrelations gives only the specified solutions. All support sizes, including the empty support, have been considered. ∎

## Theorem 2. Quantitative three-coordinate rigidity

For any unit-modulus $f=w_3\lambda$ differing from $w_3$ on a set $A$ of size at most three, define $\mathcal E_a=12^{-2}\sum_{t\ne0}|C_{f\bar w_a}(t)|^2$. Then
$$
\sum_{a=0}^2\mathcal E_a\ge \frac1{72}\sum_{x\in A}|\lambda(x)-1|^2.
$$

**Proof.** Retain only equations with $t\notin A-A$; the quadratic part vanishes. With $v=(a_x,b_x)_{x\in A}$ the retained real and imaginary rows $R_r,R_i$ give $2\Re C=R_rv$, $2\Im C/\sqrt3=R_iv$. For all 298 nonempty supports of size at most three, the certificate checks
$R_r^TR_r+3R_i^TR_i-8\operatorname{diag}(1,3,\ldots,1,3)\succeq0$
by exact rational Schur elimination. A negative diagonal fails; a zero diagonal requires a zero row; a positive diagonal reduces PSD to PSD of the Schur complement. These operations prove the equivalence and terminate. Divide the resulting quadratic-form inequality by $4\cdot144$; the empty support is immediate. ∎

## Theorem 3. Finite Hamming graph

Take $w_3$ and modifications 1 and 3 of Theorem 1, multiply each by all 12 characters and all six scalar sixth roots. The 216 distinct phase vectors, adjacent when exactly four coordinates differ, form eight components each isomorphic to the line graph of the Pappus graph, with 432 total edges.

**Proof.** Represent each vector by its twelve integer exponents modulo six. Enumerate all vectors and all unordered pairs; the certificate checks the distinct count, degrees four and eight components of size 27. Each component has 18 triangles, every vertex is in exactly two, and adjacency is precisely co-membership in a triangle. The intersection graph on these triangles is isomorphic to the incidence graph of the nine points of $\mathbb F_3^2$ and nine lines of the three directions $x=c,y=c,x+y=c$, i.e. the Pappus graph. The supplied exhaustive isomorphism search extends injective partial vertex maps while preserving adjacency and nonadjacency, and verifies existence in every component. Unique triangle pairs represent the 27 edges; reversing the construction yields the line graph. ∎

## Theorem 4. Local isolation in the fixed Fourier phase model

With the scalar phase of each variable basis fixed by its coordinate-zero phase, the five completions of Theorem 1 are individually locally isolated. With all three nonconstant Fourier-type phases allowed to vary together, the original seed is also locally isolated, with $U$ and the coordinate basis fixed.

**Proof.** The real Jacobian of the vanishing autocorrelations, after removing a harmless common factor $i$ and using real/imaginary scaling as before, has entries determined by
$$
Z(d(u)-d(u-t))-Z(d(u+t)-d(u)),\quad
Z(j)=(2\Re\zeta^j,2\Im\zeta^j/\sqrt3),
$$
where $d=E_b-E_a$. A variable phase at $u\ne0$ of basis $j$ multiplies this by $\mathbf1_{j=b}-\mathbf1_{j=a}$. Use pairs $(a,3)$ for fixed completions and all pairs $0\le a<b\le3$ for the joint model. The certificate constructs these integer matrices and checks ranks modulo 13: $11,11,11,11,11$ and $33$, respectively. Full column rank over the field implies full real rank by a nonzero integer minor. Select a square nonsingular subsystem and use the inverse function theorem in real phase coordinates. Its zero is isolated, and therefore so is that of the full system. No quantitative isolation radius is asserted. ∎

**Exact finite certificate:** verify_local_completion.py (`verify_local_completion.py`, in the complete archive), Python 3 with SymPy; run output (`local-completion.log`, in the complete archive). No floating-point tolerance or numerical eigenvalues are used.

**Coverage:** the cited preprint, including Supplemental Material I.1, explicitly supplies the seed and a continuous common-row-pair deformation which need not stay in the fixed Fourier phase model. Its full text does not state the above sparse continuous classification, restricted coercivity constant, Pappus distance graph, or these Jacobian ranks. Targeted searches for dimension-12 MUB phase completion and rigidity found no matching result. General autocorrelation, ER-pair, graph and inverse-function techniques are known. These are precise restricted candidate contributions, not a general classification of MUBs, not 216 inequivalent sets, and not an assertion of new five-MUB existence.

---
