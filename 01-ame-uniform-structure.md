# Ame Uniform Structure

Author: gexi. Version 1.5.0.

All proof notes below are reproduced from the full [versioned archive](Quantum_Combinatorial_Results_v1.5.0.zip). Paths to associated code and data refer to the original archive layout. The complete original folder structure, verification scripts, and checksums are retained in the ZIP.

<a id="result-01"></a>
## 1. Seven-party five-dimensional stabilizer classification
Original result file: `01-ame-uniform-structure/ame7_5_stabilizer_classification/RESULTS.md`

# Seven-party five-dimensional stabilizer AME classification
## Exact results

Let $V=\mathbb F_5^2$ with standard alternating form. Classify the
7-dimensional totally isotropic subspaces of $V^7$ having minimum symplectic
weight 4. Equivalence is under $G=SL(2,5)^7\rtimes S_7$, or under
$G_1=SL(2,5)^7\rtimes\operatorname{Stab}_{S_7}(1)$ when coordinate 1 is marked.

**Theorem.** There are exactly **32** classes under $G$ and exactly **125**
classes under $G_1$. These are stabilizer AME(7,5) classes; phases are
absorbed by local Weyl transformations. No claim of classification under
arbitrary local unitaries or of nonstabilizer AME states is made.

| Automorphism group order | Unmarked | Marked |
|---:|---:|---:|
| 2 | 4 | 84 |
| 4 | 19 | 33 |
| 8 | 2 | 3 |
| 10 | 0 | 2 |
| 20 | 2 | 1 |
| 24 | 2 | 2 |
| 28 | 2 | 0 |
| 40 | 1 | 0 |
| Sum | 32 | 125 |

The total number of labelled subspaces is **13,146,690,355,200,000,000**.
This agrees with the group-order mass calculated independently for both
classification groups.

## Verification outline

Projection to the first three coordinates is surjective: otherwise its
symplectic orthogonal gives a nonzero codeword of weight at most three.
Its kernel is a line $K$ on the remaining four coordinates with nonzero
component in every coordinate; normalize it to the span of four copies
of $(0,1)$. The quotient $K^{\perp_s}/K$ is six-dimensional and symplectic.
The code is the inverse image of the graph of an anti-symplectic isomorphism
from the first three coordinates to this quotient. Modulo input local
symplectic bases, this is equivalent to an ordered decomposition into
three pairwise orthogonal nondegenerate 2-planes.

For each plane, its inverse image $R$ in $K^{\perp_s}$ must project
surjectively to each one output coordinate and injectively to each pair
of output coordinates. Conversely, these conditions exclude all
nonzero codewords of weight below four, by considering input weights
0, 1, 2, and 3. Thus exact enumeration of such plane triples is exhaustive.

The supplied programs enumerate 279150 admissible first planes, 23 orbits
under the output kernel stabilizer, 8284 standardized triples and
91725000 weighted ordered triples. Local basis changes and the
coordinate permutations generate the equivalence relations. Independently,
minimum-weight codeword lines provide canonical local symplectic-product
signatures; the alternative projective-point enumeration and orbit mass
calculation reproduce the counts and group orders. All 5495 restrictions
from the 157 representatives in the two lists to triples of coordinates
have rank six. See README and verification.log for precise algorithms.

## Application to a restricted nineteen-party symmetry
For a hypothetical stabilizer AME(19,5) whose label space is invariant
under a pure coordinate permutation of cycle type $3^6 1$, projection
onto the fixed space by $P=(I+\sigma+\sigma^2)/3$ gives a Lagrangian
fixed subspace. Compress the six cycles, multiply the corresponding
second symplectic coordinates by 3, and mark the single fixed party.
A compressed codeword of weight at most 3 would lift to weight at most 9,
contradicting the original minimum weight 10. Hence the compressed
space lies in one of the 125 marked classes. This is only a necessary
condition within the stated symmetry; it is not an existence proof for
AME(19,5).

## Prior literature and scope
- Danielsen, *Graph-based classification of self-dual additive codes over
  finite fields* (2009), https://doi.org/10.3934/amc.2009.3.329, and
  https://www.codetables.de/larsed/nonbinary/ . Complete classification for
  local size 5 stops at length 6 in this database. The length-7 circulant
  searches include codes equivalent to class 29 (class 30 also occurs in
  the search space).
- Grassl, public code entry
  https://www.codetables.de/QECC/QECC.php?n=7&k=0&q=25 :
  the published generator is equivalent to unmarked class 9.
- Shi, Zhang, Zhao and Li, arXiv:2608.01011,
  https://arxiv.org/abs/2608.01011 : existence of seven-party AME for all
  local dimensions at least 3, with a five-dimensional representative in
  class 29.
- Existing representatives and existence results are explicitly credited.
  The complete class counts, exact equivalence classification and group
  distributions, rather than individual prior states, are the claimed
  contribution. No assertion that all other representatives were previously
  unknown is made. Searches cannot establish absolute priority.

---

<a id="result-02"></a>
## 2. Eight-qutrit balanced cuts
Original result file: `01-ame-uniform-structure/eight-qutrit-balanced-cuts.md`

# R1. Eight qutrits: exact maximum of maximally entangled balanced cuts

For a pure state on eight qutrits put $p_S=\operatorname{Tr}\rho_S^2$. Call an unordered 4|4 bipartition good when its reduced density matrix is $I_{81}/81$. There are 35 such cuts. **The maximum is 33.** In any state attaining 33, the reduced density matrices of the two exceptional cuts have nine eigenvalues $1/9$ and all other eigenvalues zero (on either side).

Let $F_i$ exchange the two copies of site $i$. Since the positive operators $I-F_i$ commute, the swap trick gives

$$0\le \operatorname{Tr}\left[(|\psi\rangle\langle\psi|)^{\otimes2}\prod_{i=1}^8(I-F_i)\right]=\sum_{S\subseteq[8]}(-1)^{|S|}p_S.$$

It suffices to consider states with at least 33 good cuts. At most four of the 70 four-subsets are then bad. Every triple belongs to five four-subsets, so every triple has at least one good extension and its marginal is $I_{27}/27$. All smaller marginals are also flat. Complementary reductions of a pure state have equal purities. Inserting the flat values up to size three and provisionally setting all size-four purities to $1/81$ gives

$$2(1-8/3+28/9-56/27)+70/81=-32/81.$$

For any four-subset, let $\lambda$ be the largest eigenvalue and $u$ a corresponding unit eigenvector. After tracing out one qutrit, the reduction of $|u\rangle\langle u|$ has rank at most three and hence has a largest eigenvalue at least $1/3$. Since $\rho_S\succeq\lambda |u\rangle\langle u|$, and the actual three-party marginal is $I_{27}/27$, it follows that $\lambda\le1/9$. Thus $p_S\le1/9$. Each bad unordered cut can increase the provisional alternating sum by at most $2(1/9-1/81)=16/81$. Positivity requires at least two bad cuts. Equality in the count forces equality of both purities and their spectral caps, so every positive eigenvalue equals $1/9$. This proves the unrestricted bound and equality spectrum.

The optimal 33-cut count within the stabilizer class was established by Zakaria Dahbi, *Exact entanglement trade-offs in qutrit and composite-dimensional stabilizer states*, arXiv:2605.05167v3 (2026), as explicitly credited by Gupta et al., arXiv:2612.03319, the Open Cases subsection on eight qutrits, Eq. (41) and Fig. 10. Attainment is therefore prior. An explicit phase witness from the research notes is

$$3^{-5/2}\sum_{a,b,c,d,e\in\mathbb F_3}\omega^{de}|e+a,e-a,a+b,a-b,b+c,b-c,c+d,c-d\rangle,$$

where $\omega=\exp(2\pi i/3)$. The support is injective because 2 is invertible. To check a four-subset, group the 243 support terms by their complementary four labels. Each entry of its unnormalized marginal is an integer combination $n_0+n_1\omega+n_2\omega^2$ obtained by pairing terms in a group. It vanishes precisely when $n_0=n_1=n_2$. Its diagonal must be 3 for maximal mixing. The supplied exact verifier (`../verification/verify.py`, in the complete archive) calculates every entry of all 70 marginals using this exact criterion; the four exceptional subsets are $1234,5678,1278,3456$. Each exceptional purity is exactly $1/9$. This computational witness is not needed for priority of the upper-bound proof; its attainment is already known.

## Literature comparison (2026-12-22)

Gupta, Kandpal, Paul, Shankar, Lakshminarayan, Dhomkar, [arXiv:2612.03319](https://arxiv.org/abs/2612.03319), Eq. (41), 66–68 ordered four-subsets. The unrestricted 68 possibility was identified as unresolved.

Final comparison (2026-12-23): Gupta et al. explicitly credit Dahbi, [arXiv:2605.05167v3](https://arxiv.org/abs/2605.05167v3), with the stabilizer optimum and explicitly leave open the unrestricted 68-ordered-cut case. The unrestricted 33-cut upper bound by swap positivity and general equality spectrum are the retained candidate contributions, not the stabilizer optimum or its attainment.

---

<a id="result-03"></a>
## 3. Adjacent flat marginal purity
Original result file: `01-ame-uniform-structure/adjacent-flat-marginals.md`

# R3. Exact purity with adjacent proportional flat marginals

Let $s\ge3$, $N\ge1$, $a=(s+1)N$, $b=sN$, and suppose $\rho_A=I_a/a$, $\rho_B=I_b/b$. Define $c=b/a$, $\delta=1/[s(s+1)]$, and $H=(s^3+1)/[s(s+1)^2]$. Then $\operatorname{Tr}\rho^2\le H$, with equality possible for every $N$ and with the asserted spectrum.

Write $\lambda_1$ for the greatest eigenvalue, $\psi$ a unit eigenvector, and $\epsilon=c-\lambda_1\ge0$. Nonzero Schmidt spectra agree, so $\lambda_1\psi_B\preceq I_b/a$. Put $D=I_b/a-\lambda_1\psi_B$, a positive operator of trace $\epsilon$ bounded by $I_b/a$. In the remainder $\tau=\rho-\lambda_1|\psi\rangle\langle\psi|$, the A marginal has the eigenvalues of $D$ together with $N$ copies of $1/a$; the B marginal is $D+(1/b-1/a)I_b$. By eigenvalue monotonicity, the weighted Schmidt eigenvalues $\theta_i$ of a second eigenvector satisfy $\sum_{i>N}\theta_i\le\epsilon$ (from A) and $\sum_{i\le N}\theta_i\le\delta+\epsilon$ (from B). Hence every remaining eigenvalue is at most $\delta+2\epsilon$.

If $\lambda_1<H$, then purity is at most $\lambda_1<H$. Otherwise $0\le\epsilon\le c-H=(s-1)/[s(s+1)]$. We obtain

$$\operatorname{Tr}\rho^2\le(c-\epsilon)^2+(\delta+2\epsilon)(1-c+\epsilon)=H+\epsilon[\{1-2s(s-1)\}/(s(s+1))+3\epsilon].$$

The bracket is no greater than $-(2s-1)(s-2)/[s(s+1)]<0$. Equality therefore requires $\lambda_1=c$ and every remaining positive eigenvalue equal to $\delta$, giving exactly $s$ remaining eigenvalues. For attainment, use an isometry $V$ from $\mathbb C^{s+1}$ into $\mathbb C^s\otimes\mathbb C^{s+1}$ defined by $V|j\rangle=|j,0\rangle$ for $0\le j<s$ and $V|s\rangle=s^{-1/2}\sum_{j<s}|j,j+1\rangle$. Apply it to one half of a maximally entangled state of dimension $s+1$ and trace out the environment. The output marginals are flat and the environment spectrum is $(s,1/s,\ldots,1/s)/(s+1)$. Tensoring with a dimension-$N$ Bell state and regrouping preserves this spectrum and realizes the dimensions $a,b$.

## Literature comparison (2026-12-22)

Rudolph, [On extremal quantum states of composite systems with fixed marginals](https://arxiv.org/abs/quant-ph/0406021); Bryan et al., [Quantum 3, 115 (2019)](https://doi.org/10.22331/q-2019-01-06-115).

Fixed-marginal convex/extremal-state background known; precise purity and equality spectrum not located in the targeted comparison.

---

<a id="result-04"></a>
## 4. Eight-qubit four-uniform purity bound
Original result file: `01-ame-uniform-structure/eight-qubit-purity-bound.md`

# R4. Purity bound for four-uniform eight-qubit mixed states

Let $A_j=\sum_{\mathrm{wt}(P)=j}|\operatorname{Tr}(\rho P)|^2$ over unphased Hermitian Pauli strings on eight qubits. Four-uniformity gives $A_0=1$, $A_1=\dots=A_4=0$, and $256\operatorname{Tr}\rho^2=\sum_jA_j$. Put $\tilde\rho=Y^{\otimes8}\bar\rho Y^{\otimes8}$, with entrywise conjugation in the computational basis. Define the nonnegative sums $B_i=256\sum_{\mathrm{wt}(E)=i}\operatorname{Tr}(\rho E\rho E)$ and $S_i=256\sum_{\mathrm{wt}(E)=i}\operatorname{Tr}(\rho E\tilde\rho E)$. Direct Pauli expansion gives $B_i=\sum_jK_i(j)A_j$ and $S_i=\sum_j(-1)^jK_i(j)A_j$ with $K_i(j)=z^i (`1+3z`, in the complete archive)^{8-j}(1-z)^j$.

Comparing coefficients at $j=0,5,6,7,8$ gives the exact identity

$$48-256\operatorname{Tr}\rho^2=\frac38 B_1+\frac18 B_2+\frac12 S_0+\frac14 S_1\ge0.$$

Thus purity is at most $3/16$ and rank at least $\lceil16/3\rceil=6$. The identity is checked by the exact verifier (`../verification/verify.py`, in the complete archive). No assertion is made that equality, or rank 6, is attainable.

## Literature comparison (2026-12-22)

Kłobus et al., arXiv:1906.01311; Huber et al., [J. Phys. A 51, 175301 (2018)](https://doi.org/10.1088/1751-8121/aaade5), shadow inequality methods.

Nonnegative Pauli/shadow tools known; exact stated purity bound not located in targeted searches. No sharpness claim.

---

<a id="result-05"></a>
## 5. Nonnegative balanced isometries
Original result file: `01-ame-uniform-structure/nonnegative-balanced-maps.md`

# Nonnegative balanced isometries: exact environment rank and purity

Let $V:\mathbb C^q\to\mathbb C^s\otimes\mathbb C^r$ be an isometry with real nonnegative entries in fixed product bases, $q\ge s\ge2$, and
$\operatorname{Tr}_E VV^*= (q/s)I_s$. Write $z_{ax}=(v_{aex})_e$,
$w_{ax}=\|z_{ax}\|^2$, and $\sigma=q^{-1}\sum_{ax}z_{ax}z_{ax}^*$.

## Minimum rank

Allow the environment dimension to vary, or fix any environment dimension at least the attained minimum (padding with unused coordinates). The least possible rank of $\sigma$ is
$$
r_+(q,s)=\left\lceil\frac{q+s-\gcd(q,s)}s\right\rceil.
$$

**Proof.** Nonnegativity and orthogonality of input columns imply that two different inputs at the same output have disjoint environment supports. Nonnegativity and the off-diagonal zero condition for the output marginal likewise imply disjoint environment supports for the same input at two distinct outputs. The positive cells form a bipartite graph with output mass $q/s$ and input mass 1. Each component with $a$ outputs and $b$ inputs satisfies $aq=bs$, so there are at most $g=\gcd(q,s)$ components; there are at least $q+s-g$ positive edges. Some output has degree at least $r_+$; its nonzero environment vectors are orthogonal and belong to the range of $\sigma$.

Conversely intersect the (s) successive intervals of length (q/s) partitioning ([0,q)) with the (q) unit intervals; the intersection lengths are the transport weights. Write (q=ms+u), (0\le u<s). The starting fractional parts of output intervals are exactly (0,g/s,\ldots,1-g/s). Hence maximum output degree is (m) if (u=0), (m+1) if (u=g>0), and (m+2) if (u>g). The latter follows because an interval needs (m+2) unit intervals exactly when starting fraction plus (u/s) exceeds 1. Input degree is at most 2 (1 in the divisible case). Bipartite edge coloring with maximum degree many colors assigns one color to each positive cell; use its square-root weight as the corresponding entry of (V). Column orthogonality and the marginal equations follow from proper coloring and the prescribed weights. The maximum degree is precisely the stated ceiling. The construction uses that many environment coordinates, proving equality. ∎

## Defect conservation in a transportation tree

Suppose (q=(r-1)s-t), (1\le t<s), (gcd(s,t)=1), and the positive transportation support is a tree of maximum degree at most (r). Let (L) be the number of input leaves,
(B=\sum_{x:\deg x\ge2}(\deg x-2)), and (K=(r-2)s-L). Then (B,K\ge0) and (B+K=t-1). In an (r)-coordinate environment representation, at most (t+1) occupied cells are in excess of one per positive edge.

**Proof.** Each input leaf contributes unit weight, and output mass equals (r-1-t/s); at most (r-2) such leaves are incident at an output. Counting tree edges via input degrees yields (q+s-1=2q-L+B). Substitute (q=(r-1)s-t) to obtain the identity. The (rs) possible output/environment cells may each be assigned to at most one input. At least (q+s-1=rs-t-1) cells must be occupied, one per edge, yielding the bound on excess. ∎

## Exact finite maximum of purity in the one-defect case

For (r,s\ge3), (q=(r-1)s-1), define a path of (2s) vertices with weights (w_{2i}=s-i,\ w_{2i+1}=i+1), (0\le i<s). Let (F_s) be the maximum sum of squared color totals over proper three-colorings of this path. Then
$$
\max\operatorname{Tr}\sigma^2=
\frac{(r-2)s^4-2s^3+F_s}{s^2q^2}.
$$
In particular, for (s=r=3,q=5), the maximum is (101/225), with spectrum ((8,6,1)/15).

**Proof.** Hold the normalized nonnegative environment directions on each positive edge fixed. All transports in the corresponding face preserve orthogonality by disjoint support. The objective is convex in the weights, so some vertex of the face attains at least the original value. An alternating perturbation on a positive cycle would contradict vertexhood. Coprimality forces the forest to be connected. The defect identity at (t=1) forces exactly (r-2) input leaves of weight one at every output and all nonleaf inputs to have degree two. Contract these degree-two inputs: the resulting tree on outputs has maximum degree two, hence is a path. Its interior input weights are the complementary pairs ((s-i)/s,i/s) for (1\le i<s), by successively subtracting the row mass (r-1-1/s). There are at most two excess environment cells.

One may eliminate split environment directions without decreasing purity. With only one split edge, the remaining contribution is diagonal and the objective depends affinely on the squared coordinates of its unit direction. With two split edges, each uses two colors. If their color pairs are disjoint or intersect in one color, the cross term is respectively zero or bilinear in the two squared-coordinate proportions; maxima occur at endpoints. If the pairs coincide, the cross term is at most twice the product of their weights, with equality when the directions coincide. Choose both to be the same coordinate with the larger remaining diagonal mass; this also maximizes both linear terms. Edges with overlapping colors cannot be adjacent, so all these replacements are legal. This leaves a proper edge coloring.

Scale weights by (s). For each color let its mass be (M_c) and deficit (D_c=s^2-M_c). Each output has (r-2) leaf edges contributing (s) per used color; for the two other colors the deficits come from the complements of the core edge weights (and missing endpoint colors). In order along the core path, these deficits form the stated (2s)-vertex weighted path: first a missing color of weight (s), then the complementary deficits (1,s-1,2,s-2,\ldots,s-1,1), then a missing color of weight (s). Consecutive vertices correspond either to distinct colors at an output or to distinct colors on the two incident edges of a degree-two input. Conversely every proper path coloring using at most (r) colors specifies the core colors and the missing endpoint colors, with the remaining (r-2) colors filled by weight-(s) leaves at each output. Thus (\sum D_c=s(s+1)) and
$$
\sum M_c^2=(r-2)s^4-2s^3+\sum D_c^2.
$$
If four or more colors have positive total deficit, choose one of least total (A). Recolor each of its vertices, one at a time, to an active other color not used by its at most two neighbors. A recipient total (B\ge A) remains at least the decreasing donor total. For a vertex of weight (w), the improvement is (2w(B-A)+2w^2>0). Eliminate that color and repeat until only three remain. Three colors are available because (r\ge3). Hence the maximum is (F_s), and the preceding constructions attain it. Dividing by (s^2q^2) proves the formula. For an exact computation fix the first color to 0 and track the previous color and the totals of colors 0 and 1; append each next weight to either of the other colors. The third total is determined by the fixed sum. For (s=3) path weights are (3,1,2,2,1,3). A single color has weight at most 8, by checking independent sets of this six-vertex path. With two colors both totals are 6. With three positive integer totals summing to 12 and bounded by 8, their squared sum is at most (8^2+3^2+1^2=74) (transfer mass towards the largest subject to the bound); colors (0,1,0,1,2,0) attain this. Substitution gives the stated spectrum and purity. ∎

**Coverage boundary.** The transport polytope and bipartite edge-coloring arguments are classical. These statements concern fixed-basis nonnegative isometries only, and do not assert unrestricted complex marginal-spectrum optima. Targeted searches did not identify the exact restricted rank formula or one-defect purity recurrence; they remain novelty candidates, not verified worldwide priority. See the transportation-polytope literature (e.g. https://www.math.ucdavis.edu/~deloera/researchsummary/mathordecomposable.pdf).

---

<a id="result-06"></a>
## 6. Weighted mixed states
Original result file: `01-ame-uniform-structure/weighted-mixed-states.md`

# Weighted two-uniform states on (2,2,q,q)

## Odd q

For each odd integer $q=2h+1\ge3$, there is a two-uniform mixed state of rank $(q+1)^2/4$, purity $(4q-3)^2/(4q^4)$, and computational support $(q+1)^2$ (the number of nonzero diagonal entries).

**Proof.** Choose independent uniform $U,V\in\mathbb Z_q$. Set $C=(U+V)/2$, $D=(U-V)/2$. Label $U$ by a bit $A$, taking 0 on positive representatives $1,\dots,h$, 1 on negative representatives, and splitting zero evenly. Label $V$ similarly by $B$. The bits are independent and uniform. Conditional on either $U$ or $V$, each of $C,D$ is uniform; the labeling randomness is independent, and the transformation $(U,V)\mapsto(C,D)$ is bijective. Thus all six two-coordinate distributions are uniform.

Partition the $2(h+1)$ labeled $U$ atoms into the pairs $(0,i),(1,-\pi(i))$ for $0\le i\le h$, where $\pi(i)=i+1\pmod{h+1}$; do the same for $V$. The two underlying values in any pair differ (the only possible equality would require both zero). Products of pairs give disjoint four-word blocks. If two words differ only in one labeled input, then one bit and both $C,D$ differ. If both differ, both bits differ and at least one of $C,D$ differs by bijectivity. Hence the distance is at least three within each block. Form an unnormalized ket for each block with amplitudes the square roots of the specified probabilities, and sum their projectors. Tracing to any two systems kills all within-block off-diagonal terms; different blocks have no cross terms, so all two-body reductions are flat. The block vectors are mutually orthogonal and nonzero. Each single-variable pair has mass $3/(2q)$ for exactly two pairs and $2/q$ for the other $h-1$. The nonzero eigenvalues are their pairwise products, giving the rank, support count and purity $[2(3/2)^2+4(h-1)]^2/q^4=(4q-3)^2/(4q^4)$. ∎

## A finite strict advantage of weighted blocks

On $(2,2,3,3)$ a rank-four two-uniform state with flat spectrum exists. In contrast, an equal-weight, nonrepeated strength-two array partitioned into blocks of internal distance at least three needs at least nine blocks.

Take the following four blocks, where each parenthesis specifies the integer weight out of 36:

- 0000(4), 0112(2), 1011(2), 1120(1)
- 0121(4), 0012(2), 1102(2), 1020(1)
- 1022(4), 0011(2), 1101(2), 0120(1)
- 1110(4), 0102(2), 1001(2), 0020(1)

The 16 words are distinct. Each block has total weight 9; each pair within a block differs in at least three places. The six two-coordinate projections have constant integer multiplicity-weight 9, 6, 6, 6, 6, 4 respectively, in lexicographic order of coordinate pairs. These assertions can be checked by summing four short lists, or with the supplied exact verifier. The same square-root block construction gives the claimed state. For the equally weighted classical array, the number of rows is divisible by 4, 6 and 9 and is at most 36; it is therefore 36. Within a distance-three block the first two coordinates cannot agree, hence each block contains at most four rows. At least nine blocks are required. ∎

**Scope:** not a claim of global optimality over all quantum states, or of double-sum QMOA existence. Ordinary uniform mixed states and the IrMOA method are established; the specific weighted spectrum and restricted comparison remain candidates. See Kłobus et al., https://arxiv.org/abs/1906.01311.

---

<a id="result-07"></a>
## 7. First integer-layer marginal spectra
Original result file: `01-ame-uniform-structure/kronecker-integer-layer.md`

# First integer layer of the 4-by-7 flat marginal spectrum

For partitions $\alpha=(7^4)$, $\beta=(4^7)$, and $\gamma\vdash28$ with at most three parts, exactly 23 of the 80 possible $\gamma$ have positive Kronecker coefficient $g(\alpha,\beta,\gamma)$. Among those, the largest squared normalized part sum $\sum_i(\gamma_i/28)^2$ is $43/98$, attained at $(14,12,2)$ with coefficient 2.

**Proof (finite exact enumeration).** For a cycle type $\nu\vdash28$ let $z_\nu=\prod_j j^{m_j}m_j!$. The character formula is
$$g(\alpha,\beta,\gamma)=\sum_\nu\chi_\alpha(\nu)\chi_\beta(\nu)\chi_\gamma(\nu)/z_\nu.$$
As $\beta$ is the conjugate partition, $\chi_\beta(\nu)=(-1)^{28-\ell(\nu)}\chi_\alpha(\nu)$. Use the bead set $B=\{\lambda_i+\ell-i:1\le i\le\ell\}$ for each partition. The Murnaghan–Nakayama recurrence for first cycle length $d$ takes the sum of recursions replacing each $x\in B$ with $y=x-d\ge0$ not already in $B$, with sign $(-1)^{|\{b\in B:y<b<x\}|}$. The empty cycle type returns 1 if $B=\{0,\ldots,\ell-1\}$ and 0 otherwise. All partitions and cycle types are enumerated in nonincreasing order without duplication. Multiplying the character sum by $28!$ gives an exact integer sum, checked for divisibility and nonnegativity before division. The dependency-free certificate verify_kronecker.py (`verify_kronecker.py`, in the complete archive) implements precisely this recurrence and verifies all counts; comparing squared sums gives 344 at $(14,12,2)$, yielding $344/28^2=43/98$. ∎

**Scope and literature:** This is a finite Kronecker-positive integer-layer calculation; positivity of the coefficient implies compatible spectra by the known quantum marginal theorem (Christandl, Harrow, Mitchison, *On Nonzero Kronecker Coefficients and their Consequences for Spectra*, https://arxiv.org/abs/quant-ph/0511029). No saturation is assumed and this finite maximum is not an upper bound for continuous spectra or for higher integer layers. The particular counts remain provisional as to literature priority.

---

<a id="result-08"></a>
## 8. Binary-labelled two-coset LU equivalence
Original result file: `01-ame-uniform-structure/two-coset-lu.md`

# Local-unitary equivalence of binary-labelled MDS coset states

Let $p$ be an odd prime, $k\ge1$, and $C,C'$ be linear $[2k,k,k+1]_p$ MDS codes. Let $\operatorname{dist}(w,C)=\operatorname{dist}(w',C')=k$, and let $D=C+\langle w\rangle,D'=C'+\langle w'\rangle$. Define the normalized states on a binary label and $2k$ data sites of dimension $p$:
$$
|C+u\rangle=p^{-k/2}\sum_{c\in C}|c+u\rangle,\qquad
|\Psi(C,w)\rangle=2^{-1/2}(|0\rangle|C\rangle+|1\rangle|C+w\rangle).
$$

**Theorem.** With permutations of the data sites allowed, the two states are locally unitarily equivalent iff there is an invertible monomial matrix $M$ over $\mathbb F_p$ with $MC=C'$ and $MD=D'$. Without site permutations, require diagonal $M$.

**Proof.** For a set $S$ of $k$ data positions with complement $B$, the projection $C\to\mathbb F_p^B$ is bijective. Subtract the unique $c\in C$ with $c_B=w_B$ and write $e_S=(w-c)_S$. Each entry of $e_S$ is nonzero by the distance assumption. Direct partial trace yields
$\operatorname{Tr}_B|C+w\rangle\langle C|=p^{-k}X^{e_S}$,
where $X^v|x\rangle=|x+v\rangle$ denotes the tensor of translations. The two diagonal partial traces are $p^{-k}I$. As a special case of the marginal-spectrum theorem in coset-state-spectra.md (`coset-state-spectra.md`, in the complete archive), the half marginal of $\alpha|C\rangle+\beta|C+w\rangle$, for normalized $(\alpha,\beta)$, is $p^{-k}(I+\beta\bar\alpha X^{e_S}+\alpha\bar\beta X^{-e_S})$. These three translations are independent (distinct translation operators are Hilbert–Schmidt orthogonal; $p$ odd). Thus, by the same two-coset corollary there, the two displayed rays are exactly the $k$-uniform rays of the two-dimensional span.

Tracing out the binary label, any LU must map that span onto the corresponding target span, and the two rays onto the target rays. Since $p>2$, the binary site cannot exchange with a data site. Absorb any data permutation, and, if necessary, exchange the target binary labels and translate data by $-w'$, replacing $w'$ by $-w'$. The resulting product unitary $W=\bigotimes_i W_i$ maps each coset ray in order. Its conjugation of the cross partial trace must map $X^{e_S}$ to a scalar multiple of $X^{e'_S}$. Equality of nonzero simple tensors implies that for every $i\in S$, $W_iX^{e_{S,i}}W_i^\dagger$ is proportional to $X^{e'_{S,i}}$. These exponents are nonzero in the prime field. Raising to the inverse exponent establishes $W_iXW_i^\dagger\propto X^{m_i}$ for some nonzero $m_i$. Taking every site in a set $S$ yields $WX^uW^\dagger\propto X^{Mu}$ for all data translations $u$, with diagonal $M=\operatorname{diag}(m_i)$, plus the absorbed permutation if present. The translation stabilizer of the ray $|C\rangle$ is exactly $C$, so conjugation yields $MC=C'$. Since $X^w|C\rangle=|C+w\rangle$, comparing the second ray shows $Mw-w'\in C'$ (or $Mw+w'\in C'$ in the exchanged case). In particular $MD=D'$.

Conversely, $MC=C'$, $MD=D'$ imply $Mw=\gamma w'+c'$ with $\gamma\ne0,c'\in C'$. Replace $M$ by $\gamma^{-1}M$. Its coordinate permutation and symbol scalings take both coset support sets bijectively to their targets; their uniform positive amplitudes are preserved. This is a product of local symbol-permutation unitaries and the permitted data permutation. ∎

## An explicit inequivalent pair

For nested linear codes $C\subset D$ define $L(C,D)=\{z:z*c\in D\ \forall c\in C\}$, where $*$ is coordinatewise product. Its dimension is invariant under simultaneous monomial equivalence: for $M=P\Lambda$, $(Pz)*(Mc)=M(z*c)$, and applying the inverse gives equality $L(MC,MD)=P L(C,D)$.

Over $\mathbb F_{13}$ take the six evaluation points $0,1,\ldots,5$, $C$ the degree-at-most-two evaluation code, $g(t)=-5t^3$ and $h(t)=g(t)+25\mathbf1_{t=5}$. Then the above states with $w=g,h$ are inequivalent even allowing permutations.

**Proof.** Code $C$ is MDS by interpolation. Any received word agrees with some codeword at three points. The polynomial $g$ cannot agree with a quadratic at four points. For $h$, agreement at four points would include 5 and three distinct $j_1,j_2,j_3\in\{0,\ldots,4\}$. For the agreeing quadratic $Q$, $g-Q=-5\prod_{r=1}^3(t-j_r)$. Agreement at 5 requires $\prod_r(5-j_r)=5$ modulo 13. The ten possible products are $6,8,10,12,15,20,24,30,40,60$, none congruent to 5. Hence both distances equal 3.

For $D_g=C+\langle g\rangle$, a multiplier $z$ must be a cubic evaluation since $1\in C$, and $t^2z$ must also be cubic. Degree at most five and equality at six points imply the polynomial itself has degree at most three, forcing $z$ of degree at most one. All linear polynomials work; dimension two.

For $D_h$, every word agrees on the first five points with a cubic $P$ and at 5 has value $P(5)-5P_3$, where $P_3$ is its cubic coefficient. Let $z\in L(C,D_h)$ with first-five polynomial $P$. Since $tz\in D_h$, on five distinct points $tP$ agrees with a cubic, so its degree-four coefficient vanishes. Then $t^2z\in D_h$ likewise eliminates the quadratic coefficient of $P$. Write $P=a+bt$; $z(5)=a+5b$. But the cubic for $t^2z$ has leading coefficient $b$, requiring at 5 the correction $-5b$; the actual product has no correction. Hence $b=0$. Constants do work, so dimension one. The invariant and theorem exclude LU equivalence. ∎

**Coverage:** classical monomial equivalence and the coordinatewise-product multiplier invariant are standard tools. Burchardt–Raissi, *Stochastic local operations with classical communication of absolutely maximally entangled states*, Phys. Rev. A 102, 022413 (2020), [DOI](https://doi.org/10.1103/PhysRevA.102.022413), studies minimal-support uniform-state equivalences (including nonmonomial LU at an even balanced cut); its classification does not directly identify binary-labelled two-coset LU with simultaneous monomial equivalence of nested codes. Targeted search of the latter criterion and the literature on MDS-code AME equivalence did not locate that same statement or this pair. Only the stated prime-field, distance-$k$ criterion and the explicit restricted inequivalence are claimed as candidates; it is not a classification of all unlabelled AME states or general prime-power alphabets.

---

<a id="result-09"></a>
## 9. Coset-state spectra and natural Weyl stabilizers
Original result file: `01-ame-uniform-structure/coset-state-spectra.md`

# Coset-state marginal spectra and Weyl stabilizers

Let $R$ be a finite commutative ring of order $q$, $E\in R^{k\times 2k}$ with every $k$ columns invertible, and $C=\{xE:x\in R^k\}$. Let $H$ be an abelian group of order $r$ and $\phi:H\to(R,+)^{2k}$ a homomorphism inducing an injection into the quotient by $C$. Define
$$
\Omega_h=q^{-k/2}\sum_{x\in R^k}|xE+\phi(h)\rangle,\qquad
\Phi_a=\sum_{h\in H} a_h\Omega_h,\quad \sum_h|a_h|^2=1.
$$

**Theorem.** $r$ divides $q^k$. For every balanced cut the reduced eigenvalues are $r q^{-k}|\widehat a(\chi)|^2$, each repeated $q^k/r$ times, for $\chi\in\widehat H$, where $\widehat a(\chi)=r^{-1/2}\sum_h a_h\chi(h)$. The state is maximally entangled across all balanced cuts exactly when these character magnitudes squared are $1/r$. The purity on any balanced cut is $q^{-k}\sum_g|C_a(g)|^2$, with $C_a(g)=\sum_h a_{h+g}\bar a_h$.

**Proof.** The quotient has size $q^k$, which proves divisibility. Retain coordinates $S$ and trace their complement $B$. Identifying the matched complement symbols gives the unique shift
$$\beta_S(h)=\phi(h)_S-\phi(h)_B E_B^{-1}E_S.$$
Its kernel is zero by the quotient injection. The cross reduction is $q^{-k}X_{\beta_S(h-t)}$, where $X_v$ translates the retained alphabet by $v$. Thus $\rho_S=q^{-k}\sum_g C_a(g) X_{\beta_S(g)}$. Translation operators of distinct shifts are Hilbert-Schmidt orthogonal, proving the purity formula. The Fourier characters of $(R,+)^k$ diagonalize them simultaneously; restricting characters to the embedded subgroup $H$ is surjective, with precisely $q^k/r$ extensions per character. The eigenvalues of the translation sum are the Fourier transform of the autocorrelation, equal to $r|\widehat a(\chi)|^2$ (the inverse-character convention only permutes these values). This proves every assertion. ∎

**Corollary.** If $R=\mathbb F_p$ with $p$ odd, $w\notin C$, the two-dimensional span of $\Omega_0$ and the uniform ket on $C+w$ has precisely two $k$-uniform rays: the original two coset kets.

**Proof.** Use $H=(\mathbb F_p,+)$, $\phi(t)=tw$, with coefficients $a_0=\alpha$, $a_1=\beta$, others zero. The shifts $\beta_S(1)$, $-\beta_S(1)$ are distinct and nonzero by odd characteristic. The reduced matrix is $p^{-k}(I+\beta\bar\alpha X_{\beta_S(1)}+\alpha\bar\beta X_{-\beta_S(1)})$, so flatness is equivalent to $\alpha\bar\beta=0$. ∎

## Natural Weyl stabilizer count

Assume now $a_h=A(h)/\sqrt r$ with unit phases in $\mu_K$ and perfect periodic autocorrelation (zero at all nonzero shifts). Define $L_A$ as the set of $s\in H$ for which $A(t+s)/A(t)=\eta_s\chi_s(t)$ for a scalar $\eta_s$ and an additive character $\chi_s$. Then the number of projective Weyl operators fixing the ray of $\Phi_a$, in the natural additive-group Weyl system, equals
$$q^{2k}|L_A|/r.$$
Moreover $L_A$ is a subgroup and $s\mapsto\chi_s$ embeds into the character group of $H/KH$. In particular if $KH\ne0$, this state is not a pure stabilizer state in that Weyl system.

**Proof.** The support is the subgroup $D=C+\phi(H)$ of size $q^kr$. A Weyl operator $X_uZ_\chi$ stabilizing the ray must translate by $u\in D$. Comparing coefficients on each coset forces $\chi|_C=1$; on the quotient it forces exactly the given character-ratio condition (for the inverse convention, replace $s$ or the character by its inverse; the count does not change). For each admissible $s$ there are $q^k$ choices of $u$ and $q^{2k}/|D|$ extensions of the uniquely determined character on $D$. Multiplication yields the formula. Each ratio identity uniquely determines its character by setting $t=0$ first. Combining identities for shifts $s,s'$ gives the identity at $s+s'$ with character $\chi_s\chi_{s'}$, so the set is a subgroup and the map a homomorphism. If $\chi_s=1$, the autocorrelation at $s$ has modulus $r$, contradicting perfection unless $s=0$. Each ratio and scalar is a $K$th root, so $\chi_s$ vanishes multiplicatively on $KH$, yielding the claimed embedding. If $KH\ne0$, then $|L_A|\le|H/KH|<r$, and the stabilizer size is below the dimension $q^{2k}$. ∎

**Coverage:** Fourier autocorrelation, MDS code kets and Weyl stabilizers are standard tools. The statements give restricted, explicit marginal spectra and stabilizer counts; do not claim new AME parameter existence. Search comparison remains provisional. Background: https://doi.org/10.1103/PhysRevA.97.062326.

---

<a id="result-10"></a>
## 10. Fiber-rounded support bound
Original result file: `01-ame-uniform-structure/fiber-support-bound.md`

# Fiber-rounded support bounds for two-uniform pure states

Let $\psi=\sum_x a_x|x\rangle$ be two-uniform with local dimensions $d_i$, and let $L=1+\sum_i(d_i-1)$. Then
$$|\operatorname{supp}\psi|\ge\max_{i<j}d_id_j\left\lceil L/(d_id_j)\right\rceil.$$
In particular in dimensions $4^{4r}2^{20r}$ ($r\ge1$) the support has at least $32r+16$ entries. In dimensions $4^4 2^b$, $20\le b\le35$, the minimum possible support (among arbitrary complex amplitudes in a fixed product basis) is exactly 48.

**Proof.** With probabilities $p_x=|a_x|^2$, take the constant function and every nonconstant character of each individual coordinate (identify its alphabet with the cyclic group). They form an orthonormal family in $L^2(p)$ because all one- and two-coordinate distributions are uniform. Bessel's inequality on the unit point indicator $1_{\{x\}}/\sqrt{p_x}$ gives $Lp_x\le1$. Each fiber with fixed values of coordinates $i,j$ has total mass $1/(d_id_j)$ and therefore contains at least $\lceil L/(d_id_j)\rceil$ nonzero terms. Sum the disjoint fibers. With $4r$ ququarts and $20r$ qubits, $L=32r+1$; use a ququart pair.

For four ququarts and $b$ qubits, $L=13+b\in[33,48]$, so the lower bound is 48. For attainment, use the already published 48-run strength-two mixed OA with 35 binary and four quaternary columns (Sloane table entry 48.10). Its column contrasts and constant exhaust 48 orthogonal real functions (normalize each in the counting inner product). The orthogonal projection onto them is the identity. For different rows $x,y$, the kernel of this projection, multiplied by 48, is $1+\sum_j(d_j1_{x_j=y_j}-1)=0$. If $h_2,h_4$ count unequal entries of the two types, this means $2h_2+4h_4=48$ and $h_2+h_4=24-h_4\ge20$. Deleting up to 15 binary columns preserves distance at least five and strength two. The remaining 48 distinct words form an irredundant array; their equal superposition is two-uniform, since cross terms disappear upon tracing out the complement of any two columns, and the surviving diagonal is uniform. This attains 48. ∎

**Coverage:** pointwise probability bounds follow from existing pairwise-independence estimates, e.g. Gavinsky–Pudlák, https://arxiv.org/abs/1503.08154 (2016 journal version https://cmuc.karlin.mff.cuni.cz/cmuc1603/abs/gavinsky.htm). The basic 48-run array is explicitly published in Sloane's table https://neilsloane.com/doc/cent4.html, entry 48.10. Neither is new. The rounded fiber inequality and resulting exact *arbitrary-complex-amplitude support minimum*, not OA existence, are the precise candidates. This proof depends on the known OA and does not claim independent priority for its construction.

---

<a id="result-11"></a>
## 11. Heterogeneous mixed-state spectral optimum
Original result file: `01-ame-uniform-structure/heterogeneous-spectral-optima.md`

# Spectral majorization and a strict flat-rank obstruction

On local dimensions $(m,q,\ldots,q)$ with $n$ copies of $q$, $n\ge2k\ge4$, suppose there exist $L=q^{n-2k+2}$ orthonormal data states $\tau_v$ with all $k$-party marginals flat and cross reductions
$$\operatorname{Tr}_{T^c}|\tau_v\rangle\langle\tau_w|=\delta_{vw} I/q^{|T|}\quad (|T|\le k-1).$$
Write $m=tL+s$, $0\le s<L$. The spectrum
$$\lambda_*=(\underbrace{L/m,\ldots,L/m}_{t},s/m,0,\ldots)$$
(omit zero entries) majorizes that of every $k$-uniform mixed state and is attainable. Hence the least rank is $\lceil m/L\rceil$, the greatest purity is $(tL^2+s^2)/m^2$, and the least von Neumann or positive-order Rényi entropy is that of $\lambda_*$.

**Proof.** For a positive eigenvalue $\lambda$ and corresponding unit eigenvector $\psi$, the state majorizes $\lambda|\psi\rangle\langle\psi|$ in positive-semidefinite order. Keep the first party and any $k-1$ data parties, dimension $a=mq^{k-1}$, complement dimension $b=q^{n-k+1}$. Take the trace against the support projection of the eigenvector's reduction. Its rank is at most $b$, yielding $\lambda\le b/a=L/m$. Together with trace 1 this proves all the majorization inequalities. Split the first basis into groups of $L$ and, if needed, one group of $s$. In a group of size $h>0$, take the unit vector $h^{-1/2}\sum_{v=0}^{h-1}|e_v\rangle\tau_v$, with distinct first-party basis labels of that group. Mix these mutually orthogonal vectors with weights $h/m$. The reductions to data-only $k$ sets are flat by the assumed diagonal marginals; retaining the first party and $k-1$ data parties leaves exactly the diagonal first-party terms, each of weight $1/m$, by the cross condition. Thus $\lambda_*$ is attained. Schur convexity of purity and Schur concavity of the indicated entropies give the extrema. ∎

**Flat-rank restriction.** A rank-$r$ flat-spectrum bipartite state with $a$-dimensional marginal $I/a$ and complement of dimension $b$ satisfies $a\le rb$, and if $a<rb$ then $r\le b(rb-a)$.

Purify in an $r$-dimensional environment, which is itself flat. Its joint marginal with the $b$ system is $Q/a$ for a rank-$a$ projection $Q$. Thus $a\le rb$. If strictly less, the complement projection has partial trace over the $b$ system equal to $(b-a/r)I_r$, of full rank. The rank of this partial trace is at most $b\operatorname{rank}(I-Q)$, since each rank-one contribution has reduced rank at most $b$. This proves the restriction. ∎

**Concrete consequence.** In $(737,3,3,3,3)$ the minimum rank of a two-uniform mixed state is 82 with attainable spectrum $(9/737)^{\times81},8/737$, while every flat two-uniform mixed state has rank at least 83.

For the required nine data states use $x\in\mathbb F_3^4$, parameters $a,b\in\mathbb F_3$, and
$$\tau_{ab}=3^{-2}\sum_x \omega^{x_1x_2+x_2x_3+x_3x_4-x_4x_1+a(x_1-x_2)+b(x_3-x_4)}|x\rangle.$$
The three balanced cross matrices have determinants $1,2,1$ up to sign; hence tracing either side cancels every nontrivial off-diagonal entry. For a one-party cross reduction write $\delta$ for the retained-coordinate difference, $A,B$ for parameter differences. In positions 1–4 the coefficients of the three traced variables, ordered by ascending site, are respectively
$$(\delta-A,B,-\delta-B),\ (\delta+A,\delta+B,-B),\ (A,\delta-A,\delta-B),\ (-\delta+A,-A,\delta+B).$$
Each triple vanishes exactly at $\delta=A=B=0$. Character sums give the required cross reductions; tracing once more gives orthogonality. Apply the spectrum theorem with $n=4,k=2,q=3,L=9$. For $r=82$, $a=2211,b=27$, so $rb-a=3$ and the flat-rank restriction would require $82\le81$, a contradiction. Rank 83 attainability is not asserted. ∎

**Coverage:** the eigenvalue and purification bounds use standard Schmidt-rank and fixed-marginal tools; the exact majorizing spectrum under the given conditional-space hypothesis and the strict rank separation are candidates, rather than new ordinary QMOA existence. Known uniform mixed-state constructions: https://arxiv.org/abs/1906.01311.

## Flat projection ranks under the conditional-state hypothesis

Assume the same $L$ orthonormal data states as above. For $2\le m\le L^2$ and every $\lceil m/L\rceil\le r\le L$, a flat rank-$r$, $k$-uniform projection exists whose orthonormal rows all have the following explicit form. If the conditional states are all genuinely multipartite entangled, so are the rows, and if the conditional states are all full-support equal-modulus vectors in the same data basis, so are the rows.

**Proof.** Write $e=L u_e+v_e$ with $0\le e<m$, $0\le v_e<L$, $0\le u_e<r$. Let
$$
\phi_j=m^{-1/2}\sum_{e=0}^{m-1}e^{2\pi i j u_e/r}|e\rangle\,\tau_{v_e+j\bmod L},\quad 0\le j<r.
$$
For $j\ne j'$, at every $e$ the two conditional labels differ since $r\le L$. Consequently the rows are orthonormal. Data-only $k$-marginals of each row are flat. Keeping the first site and $k-1$ data sites, a cross term between $e,f$ can survive only if $v_e=v_f$, by the assumed conditional cross reductions; summing across $j$ kills the remaining terms with $u_e\ne u_f$ by cyclic character orthogonality, because both lie in $[0,r-1]$. This leaves the exact flat marginal of the normalized projector. Coefficient magnitudes are equal if the $\tau$'s have full equal moduli. To see genuine multipartite entanglement, if $\phi_j$ were product across a nontrivial cut dividing data between both halves, taking conditional components on the first site's basis would make the corresponding nonzero $\tau$'s product across that data cut, a contradiction. The only other cut is first site against all data, where $e=0,1$ have different conditional labels and nonzero coefficients, giving Schmidt rank at least two. ∎

For prime-power $q\ge n$, the conditional-state hypotheses (with GME) are satisfied by evaluation codes: write $h=\lfloor n/2\rfloor$, let $C_j$ be the length-$n$ evaluation code of polynomials of degree $<j$ on distinct field elements, and $C_{k-1}\subset C_h\subset C_{n-k+1}$. Take one uniform phased state over each coset of $C_h$ in $C_{n-k+1}$ for every character of $C_h$ trivial on $C_{k-1}$. There are $q^{n-k+1-h}q^{h-k+1}=L$ states. A cut of $h$ positions has each tuple appearing once in a coset and the complement projection injective (minimum distance $n-h+1>h$); hence all states are $h$-uniform and genuinely multipartite entangled. For a cross reduction on at most $k-1$ sites, equality on the traced complement between two words of the outer code forces equality everywhere by distance $k$. Distinct cosets therefore have zero cross reduction. Within one coset, distinct characters have nontrivial quotient trivial on $C_{k-1}$; since $C_{k-1}$ projects surjectively to the retained sites, the kernel of the retained-coordinate projection on $C_h$ has nontrivial restricted quotient character (subtract a suitable element of $C_{k-1}$ from any element where the character is nontrivial). Its sum over each fiber vanishes. Equal characters give flat diagonals. This verifies the conditional hypotheses. Tensor-product conditional states for composite $q$ whose prime-power factors are all at least $n$ give the same cross and marginal conditions by factorwise traces; $h$-uniformity ensures GME. The earlier explicit ternary four-site construction covers that example separately.

**Scope and coverage:** this is a restricted single-sum flat-rank construction complementing the majorization result, not strict double-sum QMOA existence. The proof uses standard evaluation codes, pure code spaces and cyclic phases. Searches of uniform mixed-state and MDS-code constructions have not located the identical conditional-space rank interval together with the individual row property; the candidate is this specific strengthened statement. No claim that all the above rows have full support or constant magnitudes without the additional stated hypothesis is made.

### Explicit row Schmidt spectrum and extensions of the conditional family

In the above cyclic row formula the Schmidt spectrum between first site and all data is $( (t+1)/m)^{\times s},(t/m)^{\times(L-s)}$ with zero entries omitted, where $m=tL+s,0\le s<L$: group first-site summands by remainder $v_e$, giving orthogonal first-site vectors of squared norm $(t+1)/m$ or $t/m$ and mutually orthogonal conditional kets. This is a row spectrum (not the global projector spectrum). When $m=tL$ for any integer $t\ge1$, not necessarily $t\le L$, use instead $t$ Fourier rows $m^{-1/2}\sum_{b\in\mathbb Z_t,v\in[L]}e^{2\pi ijb/t}|b,v\rangle\tau_v$. Their orthonormality, flat mean $k$-marginals, row GME and full equal modulus under the respective conditional assumptions follow by the same character sum and projection argument. They attain the minimum rank $t$.

For four data sites and $k=2$ the assumed $q^2$ simultaneous full-support equal-modulus conditional states exist for odd $q\ge3$ and $4\mid q$. Use the cyclic ring $R=\mathbb Z_q$ with $c=-1$ in odd dimension and $R=\mathbb F_q$ with $c\notin\{0,1\}$ in dimension a power of 2 at least four. With a nondegenerate additive character $\chi$ define
$$\tau_{ab}=q^{-2}\sum_{x\in R^4}\chi(x_1x_2+x_2x_3+x_3x_4+cx_4x_1+a(x_1-x_2)+b(x_3-x_4))|x\rangle.$$
Across the three balanced cuts the crossing determinants are, up to sign, $c,1-c,1$, all units; the character expansion therefore gives two-uniformity. With retained-coordinate difference $\delta$ and parameter differences $A,B$, the traced character coefficients are $(\delta-A,B,c\delta-B)$, $(\delta+A,\delta+B,-B)$, $(A,\delta-A,\delta-B)$, and $(c\delta+A,-A,\delta+B)$ for sites 1–4, respectively. Each triple vanishes exactly at $\delta=A=B=0$, giving the required cross reductions by character orthogonality. For $q=2^hu$ with $h\ge2$ and $u$ odd, tensor the two conditional families and combine corresponding sites. The equal-modulus condition is inherited, as are cross reductions. These statements concern the family and single-sum spectra, not double-sum existence.

---

<a id="result-12"></a>
## 12. Nine-ququart projective-measurement obstruction (credited stabilizer-space lemma)
Original result file: `01-ame-uniform-structure/small-stabilizer-code-obstruction.md`

# Projective-measurement obstruction for nine-ququart stabilizer AME states

**Corollary retained.** Projecting one ququart of a nine-ququart stabilizer AME state onto any pure vector with nonzero outcome probability cannot produce an eight-ququart AME state (with the same ququart structure). The auxiliary low-dimensional binary stabilizer-space bound is included as a proof lemma, not an original theorem: if the eight ququarts are identified with pairs of qubits, a four-uniform pure state cannot lie in a binary Pauli stabilizer code space of dimension at most four (at least fourteen independent checks).

**Proof.** Use the published nonexistence of an $[[8,0,5]]_4$ stabilizer code by Ball, Moreno and Simoens, which applies via their binary/ququart correspondence, not merely to $\mathbb F_4$-linear codes. If a state has at least fourteen independent stabilizers, use fourteen, encoding the four-dimensional common eigenspace by a Clifford operator from two logical qubits and fourteen fixed ancillas. For any nonidentity Pauli supported on at most four physical pairs, the compressed operator on the encoded space is either zero (anticommutes with one stabilizer) or a logical Pauli up to sign. It cannot be a nonzero scalar because the expectation in a four-uniform state must vanish. Thus the putative logical pure state satisfies a set of vanishing nonidentity Pauli coefficients.

Write its two-qubit projector as $(I+R)/4$ with $R=\sum_{P\ne I}r_P P$ and real coefficients in the Hermitian Pauli basis. Idempotence forces $R^2=3I+2R$. Some $r_P\ne0$. In the coefficient of $P$ on the left, squares of individual Paulis contribute only the identity; anticommuting pairs cancel. A nonzero coefficient therefore requires distinct commuting nonidentity $Q,T$ with $QT=\pm P$ and $r_Qr_T\ne0$. Their independence modulo phase gives a joint eigenspace of dimension one. Any such logical stabilizer projector has nonzero Pauli coefficients only on $I,Q,T,P$. Those three nonidentity coefficients were all nonzero for the original logical state, hence none belonged to its required vanishing set. The logical stabilizer state satisfies every required zero expectation. Clifford encoding yields a binary stabilizer state which is four-uniform on the grouped sites. By the cited correspondence this gives a forbidden $[[8,0,5]]_4$ stabilizer code, a contradiction.

If instead a smaller stabilizer space had contained the state, a larger four-dimensional space is obtained by forgetting excess independent checks. Finally, in a nine-ququart stabilizer AME state the eight-site reduction is a normalized rank-four stabilizer projection: tracing selects the stabilizer elements equal to identity on the ninth site; the Schmidt spectrum is flat of rank four by the one-site maximally mixed marginal. Every conditional vector on the eight sites lies in that range, so the previous obstruction applies. ∎

**Prior boundary.** Ball–Moreno–Simoens, *Stabilizer codes over fields of even order*, IEEE Transactions on Information Theory 71 (2025), 3707–3718, https://arxiv.org/abs/2401.06618 (and https://web.mat.upc.edu/simeon.michael.ball/stabilisereven.pdf), proves the stabilizer-state impossibility and the general binary correspondence. A further public source was found in this round: cngilliland, *EightCovers.md*, in https://gist.github.com/cngilliland/2faa41c6970a3632d4c4932558aac6e1 (accessed 2026-12-23), explicitly reports a stronger purity obstruction for any eight-ququart state with at least thirteen binary Pauli checks. In particular it claims exclusion of AME(8,4) with thirteen or more checks. Its entire chain of auxiliary classifications has not been independently reverified here; nevertheless the weaker fourteen-check exclusion is not claimed as original. The short two-logical-qubit proof above is retained as a self-contained lemma for the nine-party projective-measurement implication. Targeted searches did not locate that specific measurement implication stated explicitly; it is a corollary of the public stronger claim, not a new stabilizer nonexistence bound. Neither argument excludes general AME(8,4).

---

<a id="result-13"></a>
## 13. Seven-qubit odd-rank shadow bound
Original result file: `01-ame-uniform-structure/seven-qubit-odd-rank-shadow.md`

# Odd-rank spin-flip constraint for seven-qubit flat uniform mixtures

Let $P$ be an orthogonal projection of odd rank $r$ on seven qubits, with $P/r$ three-uniform. Define $A_j(P)=\sum_{\mathrm{wt}(E)=j}|\operatorname{Tr}(PE)|^2$ over the Hermitian Pauli tensor basis without phases. Then
$$A_5(P)+A_7(P)\ge64.$$
In particular the projection cannot be invariant under the seven-qubit spin flip.

**Proof.** Put $\Theta=Y^{\otimes7}K$ with conjugation $K$ in the computational basis. If $V$ is an isometry onto the image of $P$, the overlap with the flipped projection is $\operatorname{Tr}(P\Theta P\Theta^{-1})=\|V^*Y^{\otimes7}\bar V\|_F^2$. This matrix is skew-symmetric since $Y^t=-Y$, and a contraction since $V$ is an isometry and $Y$ unitary. Its rank is at most $r-1$ by the odd size, so the overlap is at most $r-1$. Conjugation by the spin flip multiplies every weight-$j$ Hermitian Pauli by $(-1)^j$. Parseval therefore gives
$$1\le r-\operatorname{Tr}(P\Theta P\Theta^{-1})
=2^{-6}\sum_{j\text{ odd}}A_j(P).$$
Three-uniformity forces $A_1=A_2=A_3=0$. The desired bound follows. Flip invariance would give overlap $r$, a contradiction. ∎

**Coverage.** Rains' quantum shadow enumerators and the standard spin-flip/Pauli identity are prior tools; the odd-dimensional skew contraction gives this specific additive gap. No assertion that odd rank is impossible. The V1.2.0 complete flat rank spectrum remains unchanged. Targeted literature search did not locate the displayed constraint under exactly these hypotheses.

---

<a id="result-14"></a>
## 14. Ten-ququart mother-code images
Original result file: `01-ame-uniform-structure/ten-ququart-mother-image.md`

# Four-uniform rank and purity in reductions of one ten-ququart mother state

Let $K=\mathbb F_{16}=\mathbb F_2[\alpha]/(\alpha^4+\alpha+1)$ using integer coefficient strings. Set $A_{ij}=a_{j-i\bmod5}$ with $a=(1,2,8,1,11)$, $G=[I_5\mid A]$. The Hermitian self-dual MDS code generated by $G$ gives a ten-ququart five-uniform stabilizer state $\Omega$. For any pair of removed sites denote the 16-dimensional Schmidt image on the other eight sites by $V(\mathbb C^4\otimes\mathbb C^4)$.

**Theorem.** In every such image, the maximum purity of a four-uniform density matrix is $1/4$ and the minimum nonzero rank of a four-uniform projection is four. For each of the 40 pairs not of the form $(i,5+i)$, every four-uniform projection has rank divisible by four.

**Proof.** The script `verification/verify_gf16_mother.py` verifies $AA^\dagger=I$ under fourth-power conjugation and all 252 five-column minors of $G$, so the mother code is self-dual and has distance six. Each six-coordinate support defines precisely one nonzero codeword line, since vanishing at four coordinates imposes four independent linear conditions on the five coefficients. On a specified pair $i,j$ in that support, normalize its $i$-coordinate to one and record slope $\lambda$ at $j$. The script independently enumerates all 210 four-coordinate zero sets by Gaussian elimination, accumulating the slopes on all 45 pairs. The slope set is $K^\times$ except for the five pairs $(i,5+i)$, where it is $K^\times\setminus\{6,7\}$. These two exceptional elements lie in $\mathbb F_4\setminus\mathbb F_2$. For any support with pair $i,j$, its complement together with $i,j$ is another six-support; Hermitian orthogonality gives the paired slope $\lambda^{-4}$. This also explains closure under that involution.

For a logical density matrix $\rho$ whose image is four-uniform, all Pauli coefficients $\operatorname{Tr}(\rho(E_a\otimes E_{\lambda a}))$ with $a\ne0$ and $\lambda$ in the slope set vanish. Indeed the minimum-weight stabilizer on the six-support has remaining data weight four. Its action compressed to the logical Schmidt image is the corresponding two-site Pauli transpose up to sign, by the stabilizer relation and maximally entangled Schmidt correspondence. Four-uniformity forces its expectation to zero.

For a complete slope set the only potentially nonzero labels have one coordinate zero. Thus a projection is $X\otimes I+I\otimes Y$ with Hermitian $X,Y$. If both are nonscalar the minimum, intermediate and maximum sums of their minimum/maximum eigenvalues give at least three distinct eigenvalues, impossible for a projection. One is scalar, so rank is divisible by four.

For all pairs, let $b(a,b)=\operatorname{Tr}_{K/\mathbb F_2}(ab^4)$ be the binary symplectic form. Every allowed nonzero pair of Pauli coefficients has $a+b\ne0$ and $b(a,b)=0$: for an exceptional slope this follows from $\lambda^4a^5\in\mathbb F_4$, whose absolute trace is zero. Choose identical two-qubit symplectic coordinates on both logical sites, with quadratic form $q(a)=x(a)\cdot z(a)$; $E_a^t=(-1)^{q(a)}E_a$ and $q(a+b)=q(a)+q(b)+b(a,b)$. Put $B_{a,b}=|\operatorname{Tr}\rho(E_a\otimes E_b)|^2$. Orthogonality gives $\sum B_{a,b}=16\operatorname{Tr}\rho^2$ and $B_{0,0}=1$. For each $u$ with $q(u)=1$, positivity of the trace of the product of two positive matrices gives
$$0\le 16\operatorname{Tr}\big(\rho(E_u\otimes E_u)\rho^t(E_u\otimes E_u)^*\big)
=\sum_{a,b}(-1)^{q(a)+q(b)+b(u,a+b)}B_{a,b}.$$
There are six $u$ with $q(u)=1$. Summing over all $u$ with sign $(-1)^{q(u)}$ gives the quadratic Gauss sum $4(-1)^{q(w)}$ for the character $(-1)^{b(u,w)}$ by translation and $\sum(-1)^q=4$. For $w\ne0$, the unweighted character sum is zero, so the sum over these six $u$ is $-2(-1)^{q(w)}$. For each allowed nonzero coefficient the combined sign is $-2$ by the orthogonality condition $b(a,b)=0$, whereas the identity coefficient has weight 6. Consequently $0\le 6-2(16\operatorname{Tr}\rho^2-1)$, proving the purity bound and hence rank at least four for flat states.

To attain it, project one removed site onto any pure vector. Five-uniformity of $\Omega$ leaves flat four-site reductions on the data and a flat one-site reduction on the other removed site. Tracing the other site gives a flat rank-four state on the data, in the specified Schmidt image. ∎

**Prior boundary.** Grassl–Rötteler, https://arxiv.org/abs/1502.05267, supplies known quantum MDS existence; Pauli shadow positivity and the stabilizer correspondence are also known. The result is the exact restricted rank/purity bound for this concrete mother code, verified on every pair, not a bound on arbitrary eight-ququart states or a claim of new ten-ququart AME existence. Targeted searches did not identify the identical mother-image purity and slope classification.

---

<a id="result-15"></a>
## 15. Marked abelian p-group coset LU equivalence
Original result file: `01-ame-uniform-structure/marked-abelian-coset-lu.md`

# Exact local-unitary criterion for fixed marked abelian p-group coset states

Fix $k\ge2$, a prime $p>2k$, integer $2k\times k$ matrix $E$ with every $k$-row determinant a unit modulo $p$, and integer column $w$ whose mod-$p$ word has Hamming distance $k$ from the column code of $E$. For a finite abelian $p$-group $G$ of order $q$, put $C_G=EG^k$, $h_G(t)=wt$ and $\Omega_t=q^{-k/2}\sum_{c\in C_G}|c+h_G(t)\rangle$. For $T\subset G$, $|T|=r\ge2$, assume (P): any normalized vector of coefficients supported on $T$ with all nonzero-shift periodic autocorrelations zero has singleton support. Define $P(G,T)=r^{-1}\sum_{t\in T}|\Omega_t\rangle\langle\Omega_t|$ and $\Psi(G,T)=r^{-1/2}\sum_{t\in T}|t\rangle\Omega_t$, where the label basis is indexed by $T$.

**Theorem.** For two groups $G,H$ of order $q$ and two such sets $T,T'$ with size $r$, each of the following is equivalent: (i) the labelled pure states are locally unitarily equivalent; (ii) the normalized projections on the data parties are locally unitarily equivalent; (iii) some group isomorphism $\alpha:G\to H$ and $b\in H$ satisfy $T'=\alpha(T)+b$. Permutations of equal-dimensional sites may also be allowed. This is a classification for the *same fixed* $E,w$, not all codes or AME states.

**Proof.** Invertibility of each $k$-row block extends to $G$, since multiplication by a prime-to-$p$ integer is a group automorphism. For a balanced split $A,B$ of data sites, define $\beta_A=w_A-E_AE_B^{-1}w_B$ in the localization of the integers at $p$. Every component is a unit: otherwise the unique mod-$p$ codeword matching $w_B$ would agree in at least $k+1$ places, forbidden by distance $k$. Thus differing labels give disjoint cosets at data distance exactly $k$, and fixing each label makes any $k$ data coordinates uniform. The labelled state is $k$-uniform by the minimum distance $k+1$ after labels are appended and by the projection counts. With $X_v$ the data translation,
$$\operatorname{Tr}_B|\Omega_t\rangle\langle\Omega_s|=q^{-k}X_{\beta_A(t-s)}.$$
This follows by shifting the unique codeword matching the difference on $B$ and matching its complementary coordinates. The translations for distinct differences are Hilbert–Schmidt orthogonal, so a normalized vector in the image of $P(G,T)$ is $k$-uniform iff its coefficients have zero autocorrelation at every nonzero shift. By (P) precisely the displayed coset rays have this property. Also $T$ cannot be the whole group: the inverse Fourier transform of a unit-modulus function not proportional to a character provides a counterexample to (P). Thus $r<q$, and the label site is distinguished by dimension. Taking its trace shows (i) implies (ii).

We next recover the local Weyl lines from any individual coset ray. Write $\widehat G$ for the character group and $W_G=G\times\widehat G$, identifiable with the lines spanned by the Weyl operators $X_gZ_\chi$; multiplication of lines gives this group. The code $C_G$ projects bijectively on any $k$ sites, as does its annihilator $C_G^\perp$ on the character sites: for any specified character coordinates on one half, a unique character on the other half cancels them on the graph of the bijection. On a set $B$ of $k+1$ data sites, fixing the other $k-1$ coordinates to the identity leaves $q$ codewords and $q$ annihilator elements. On each single remaining site the projections of those sets are bijective (any $k$ coordinates including that site determine the codeword or character). The reduction of $\Omega_0$ on $B$ is, by the stabilizer expansion,
$$q^{-(k+1)}\sum_{c\in C_G,\,\chi\in C_G^\perp:\,c_{B^c}=0,\,\chi_{B^c}=1}\bigotimes_{i\in B}X_{c_i}Z_{\chi_i}.$$
The expansion itself follows by applying the annihilator character average to project onto code words and the translation average to make the constant code superposition. Each factor at every site runs through an entire Weyl operator basis. On any two selected sites take the linear space obtained by all linear functional contractions against the other $k-1$ sites. It is exactly the span of $q^2$ corresponding simple tensor pairs: one other site's dual basis isolates every term, and the remaining functionals can be chosen nonzero there. In the two local bases, this span consists of diagonal coefficient matrices. A nonzero simple tensor has rank one, so its factor lines are exactly those $q^2$ Weyl lines. Translating to another coset changes only scalar phases, not this recovered set. Consequently local equivalence between any individual coset rays induces local isomorphisms of $W_G,W_H$. Since the dual of a finite abelian group has the same elementary divisors, $W_G\cong W_H$ implies $G\cong H$.

Now (ii) identifies coset rays by a single physical LU, giving a bijection $\pi:T\to T'$ and a common local Weyl group isomorphism on each site, with the corresponding permutation absorbed. For any balanced cut $A$, the map $i_A^G:t\mapsto[X_{\beta_A t}]$ into $(W_G)^A$ is a split injection with homomorphic left inverse $j_A^G$: take the translation index on any one site and multiply by that site's unit inverse. Cross-reduction covariance under the same LU yields
$$\Phi i_A^G(t-t_0)=i_{A'}^H(\pi(t)-\pi(t_0))$$
where $\Phi$ is the product of induced local line isomorphisms and $A'$ corresponds to $A$. Compose with the left inverses to obtain $f:G\to H$ and $g:H\to G$ transporting the entire difference lists in opposite directions. For a sufficiently large power $N$, $u=gf$, $v=fg$ have stable images and kernels. The Fitting decompositions $G=\operatorname{im}u^N\oplus\ker u^N$, $H=\operatorname{im}v^N\oplus\ker v^N$ follow since the restrictions on stable images are bijections and the orders multiply. Each difference is fixed by the relevant composition, hence lies in the stable image. The identities $fu=vf,gv=ug$ show that $f,g$ map their stable images to one another; their compositions there are bijective, so $f$ restricts to an isomorphism. Since the total groups were isomorphic, cancellation of elementary divisor multiplicities gives isomorphic stable kernels. Extending that restriction by any kernel isomorphism gives one group isomorphism carrying every marked difference simultaneously. Translation gives $b=\pi(t_0)-\alpha(t_0)$.

Conversely apply the coordinatewise basis permutation $x\mapsto\alpha(x)$ followed by $h_H(b)$. Integer multiples commute with the group isomorphism; hence every coset ray maps exactly to the target. This establishes (ii), and a simultaneous label permutation gives (i). ∎

## Binary labels and carry segments

For $T=\{0,\delta\}$ with $\delta\ne0$, (P) holds because $\delta\ne-\delta$ (odd $p$), so the two off-zero autocorrelations have just one term. Thus equivalence is the pointed group isomorphism condition. In particular, let $n$ base-$p$ digits be divided into consecutive carry segments of positive lengths $\ell_1,\ldots,\ell_b$ with zeros reset at segment boundaries; let the label enter only the top digit. In system coordinates $E=[I|M]$, $w=(0,w_{out})$ (subtract a codeword if necessary). In any carry segment, summing the digit equations $y_h=Mx_h+c_h-pc_{h+1}$ with powers of $p$ cancels all internal carries; the top carry is a multiple of the segment modulus. Therefore the group for the support is $G=\prod_j\mathbb Z/p^{\ell_j}\mathbb Z$ with marked element $\delta=p^{\ell_b-1}$ in the final factor and zero elsewhere. Two such schemes are LU equivalent iff their multiset of lengths and their last length agree: the elementary divisors determine the multiset, and the height of the marked element (largest $h$ with $\delta\in p^hG$) is the last length minus one. Conversely equal data allow a permutation of cyclic factors matching the marked factor, giving a group isomorphism. It follows that the class count for fixed $n$ is $\sum_{j=0}^{n-1}p_{\rm part}(j)$, where $p_{\rm part}$ is the integer partition function. For arbitrary nonzero marked elements, the count $\sum_{j=0}^n p_{\rm part}(j)p_{\rm part}(n-j)-p_{\rm part}(n)$ is the known pointed group count with the zero element removed, not a newly derived combinatorial formula.

**Literature boundary.** Van den Nest–Dehaene–De Moor, https://doi.org/10.1103/PhysRevA.71.062323, establishes related local Clifford rigidity methods; Ramadas–Lakshminarayan, https://doi.org/10.1088/1751-8121/adbf75, studies invariants and infinitely many OA-based LU classes. Calvert–Dutta–Prasad, https://arxiv.org/abs/1208.4902, gives general tuple degeneration/orbit results; Clark–Hou, *Electron. J. Combin.* 20(1), P45 (2013), gives the group enumeration. The source also identifies an unpublished 2026 Rudd manuscript on stabilizer AME rigidity; no independently retrievable public version was located in this search, so its alleged related Weyl-line recovery is not used as an unverified theorem. The proof above supplies that step independently. The specific fixed marked-set affine iff and carry-segment application are the retained candidates; no claim of novelty for the general orbit count, stabilizer recovery method, or bare existence.

---

<a id="result-16"></a>
## 16. Mixed binary–odd-prime phase cut restriction
Original result file: `01-ame-uniform-structure/hybrid-graph-cut-bound.md`

# Eight-party mixed binary–odd-prime phases: balanced-cut restriction

Write the local alphabet as $(x_i,y_i)\in\mathbb F_2\times\mathbb F_p$, $p$ odd prime, and put
$$|\Psi\rangle=(2p)^{-4}\sum_{x,y}(-1)^{q_G(x)}\omega^{q_C(y)+x^tBy+h(x)}|x,y\rangle,$$
where $q_A(z)=\sum_{i<j} A_{ij}z_i z_j$, $G,C$ are symmetric zero-diagonal matrices over the respective fields, $B$ is arbitrary over $\mathbb F_p$, $h$ is arbitrary with values in $\mathbb F_p$, and binary coordinates in the odd-prime exponent are embedded as 0 and 1.

**Theorem.** If a balanced cut $S|T$ is maximally entangled, both $G_{S,T}$ and $C_{S,T}$ are invertible over their respective fields. Hence at most 28 of the 35 unordered balanced cuts are maximally entangled. For $p=3$ the bound is attained within this model.

**Proof.** Write two rows of the flattening as $(a,b),(a',b')$ with binary/odd-prime labels. Let $e=b-b'$, $\delta=a-a'$ in $\mathbb F_p$ and $\bar\delta=a+a'$ in $\mathbb F_2$. Writing column labels $(u,w)$, the coefficient of $w$ in the row inner product's odd-prime exponent is $C_{S,T}^t e+B_{S,T}^t\delta$. If $C_{S,T}$ is singular choose equal binary rows and distinct odd-prime rows with $e$ a nonzero kernel vector. If $C_{S,T}$ is invertible but $G_{S,T}$ is singular, use distinct binary rows with difference $\bar\delta$ in its kernel and solve the displayed equation for $e$. In both cases summation over $w$ gives $p^4$; the sign depending on $u$ is constant. The remaining sum comprises 16 $p$th roots up to a nonzero constant. The cyclotomic polynomial implies its vanishing would require $p\mid16$, impossible. The two distinct rows are therefore not orthogonal.

Every qualifying cut is a maximally entangled cut of the binary graph state. By Zhang–Ning–Shi–Zhang, *Extremal Maximal Entanglement*, Phys. Rev. A 111, 052410 (2025), an eight-qubit pure state has at most 56 maximally mixed four-body reductions, i.e. 28 unordered balanced cuts. At $p=3$, choose the two graph matrices in `verification/verify_hybrid_cuts.py` and $B=h=0$. Each cut is maximally entangled exactly when both crossing matrices are invertible, by character orthogonality; the 35 exact determinant pairs yield 28. ∎

**Coverage.** The eight-qubit bound is explicitly prior, as is the mixed phase Ansatz (Hontarenko–Życzkowski, arXiv:2610.17170, Appendix E). The restricted invertibility implication for arbitrary $B,h$ is the result retained, not a new unrestricted upper bound or a new AME parameter. Its novelty is provisional.

## Common stabilizer-basis control: arbitrary branch selection

**Theorem.** For 2k parties of dimension mp, p prime, consider the normalized equal-control state
$$m^{-k}\sum_x e^{i\theta_x}|x\rangle|t_x\rangle,$$
where x ranges over all m-ary strings of length 2k and the t_x are arbitrary, possibly repeated eigenvectors from a single complete p-ary stabilizer basis. On a balanced cut S supporting j independent generators of that stabilizer group, write M=p^j, L=m^k, s=L mod M. The trace distance of the S marginal to its maximally mixed state is at least s(M−s)/(ML). If p does not divide m, every good cut is a good cut of the stabilizer basis. Thus for eight parties with m=2,p=3 there are at most 33 good cuts, with at least two at distance at least 1/24; two generators on a bad side give 7/72. For m=3,p=2 there are at most 28 good cuts, and inherited bad cuts have distance at least 1/162. These are restricted upper bounds, not an attainment claim at 33 in dimension six.

**Proof.** Measure the retained control string a and the j commuting stabilizers on S. Conditional on a, there are L equally weighted complementary control strings and each fixes one of M eigenvalue outcomes. The target distribution is uniform. Among integer counts totaling L, the total variation distance to uniform is minimized when they differ by at most one (moving an item from a larger to a smaller count cannot increase the distance). The minimum is s(M−s)/(ML). Averaging over a preserves it and the measurement is contractive for trace distance. If p does not divide m, take j=1 on any bad cut; the bound is positive. Apply the eight-qutrit bound in eight-qutrit-balanced-cuts.md (`eight-qutrit-balanced-cuts.md`, in the complete archive) and the known eight-qubit bound above. The stated numerical constants follow by substitution. ∎

**Nonlinear phase extension.** In the preceding graph phase theorem one may replace x^t B y by f(x)^t y for arbitrary f:F2^8→Fp^8. Indeed, singular C is excluded by the common-basis result. If C is invertible, divide the flattening into blocks indexed by binary strings a,b on its two sides. After removing the internal odd-prime graph phases, each block is a scalar sign times a pth root times Z(l_ab)F Z(r_ab), where F is the unitary p-ary Fourier matrix of C_ST. A nonzero binary row difference in the left kernel of G_ST makes the signs in the product of the two block rows independent of b. The relative products are Weyl matrices with pth-root scalar factors. Their sum of 16 terms cannot vanish: distinct Weyl matrices are linearly independent, and the sum of pth roots in each class vanishes only if the class count is divisible by p. This contradicts p not dividing 16. The 28-cut attainment from the preceding section still works at p=3.

**Coverage update (2026-12-23).** General graph-state stabilizer marginal formulas are prior, as are the eight-qubit extreme cut count and the qutrit example. No identical common-basis count or nonlinear Weyl-control obstruction was found in targeted public searches. This is not a claim of global priority.

**Final prior-work clarification (2026-12-23).** Dahbi, *Exact entanglement trade-offs in qutrit and composite-dimensional stabilizer states*, arXiv:2605.05167v3, also reports the 56-ordered-reduction maximum for binary–ternary product states in dimension six. The product specialization and its 28-cut attainment are not independently new. The retained claim concerns arbitrary permitted mixed control terms (including nonlinear modulation) and the common stabilizer-basis count with an explicit trace-distance obstruction; these need not be product states.

---

<a id="result-17"></a>
## 17. Positive-weight binary-first-party irredundant support
Original result file: `01-ame-uniform-structure/binary-weighted-irredundant.md`

# Positive-weight irredundant support with a binary first party

**Theorem.** Suppose $2\le b<q$ and a two-uniform pure state on $(2,b,q,q,q)$ has occupied product-basis strings of Hamming distance at least three. Then $b=ns,q=(n+1)s$ where $s=\gcd(b,q)$, its support has exactly $2bq$ strings, and their probabilities are $x/[n(n+1)^2s^2]$ for integers $1\le x\le n$. For each fixed first-party and one $q$-party value, each weight level occurs exactly $s$ times. Necessarily $q$ is even; if $n\ge2$ then $s\ge2$. For even $n\ge2$ the condition $s$ even is sufficient as well as necessary for such a support. For $n=1$ the support condition is equivalent to an ordinary index-one $OA(q^2,4,q,2)$.

**Proof of necessity.** Write the parties $A,B,C,D,E$. Make a simple bipartite graph with vertices $BC$ and $DE$, edges the occupied strings and edge colors $A$. Distance ensures each vertex has at most one edge of each color; each side's vertex weights are $1/(bq)$ and $1/q^2$. Every component is a path or even cycle; balancing vertex weights gives left/right counts $(ut,vt)$ for $u=b/s,v=q/s$ coprime and $t\ge1$. Cycles are impossible since $v>u$; paths have $0<(v-u)t\le1$. Thus $u=n,v=n+1,t=1$. Each path has $2n$ edges and there are $(n+1)s^2$ paths. In units $1/N$, $N=n(n+1)^2s^2$, the left vertex total is $n+1$, right $n$. From a right endpoint the edge weights are uniquely $x_{2j-1}=n-j+1,x_{2j}=j$ for $j=1,\ldots,n$. Every $BC$ vertex has two edges of opposite color; its partner involution changes $x$ to $n+1-x$. For $x<n$ each edge also has a unique $CD$ partner, opposite in $A$ with weight $n-x$, since the $CD$ weight total is $n$ and at most two distinct colors occur there. Composing the latter with the former gives a bijection between successive weight layers for fixed $A,C$. The $ABC$ projection is injective and full by the support count, so $ns$ strings occur there per fixed $A,C$ and each of the $n$ levels occurs $s$ times. The same argument interchanging $C,D,E$ proves the other layer counts. Fixed $AB$ total weight is $(n+1)^2s/2$, hence $q$ even. If $n\ge2,s=1$, a weight-one string has $CD$ and $CE$ partners both in the same singleton level $(1-A,C,n-1)$, forcing them to coincide, at distance at most two from the original string. For $n=1$, weights are uniform and combining $AB$ gives an index-one four-column OA, and conversely splitting one column of such an OA gives the support. ∎

**Proof of sufficiency for even $n,s$.** Let $G$ be an abelian group of order $s$, with a surjective homomorphism $\chi:G\to\mathbb F_2$, an element $v$ of order two with $\chi(v)=1$, and an endomorphism $L$ for which $F(c)=L(c)+\chi(c)v$ and $L+I$ are invertible. These exist: write $s=2^h u$, $u$ odd, and take $G=(\mathbb F_{2^h},+)\times\mathbb Z_u$, $v=(1,0)$. On the odd factor take $L=I,\chi=0$. For $h=1$ take $L=0,\chi(c)=c$ on the binary factor. For $h\ge2$ take $L(c)=\lambda c$ with $\lambda\ne0,1$, and choose a binary linear functional $\chi$ with $\chi(1)=1,\chi(\lambda^{-1})=0$. The latter two vectors are independent, and $F(c)=0$ has only the zero solution, proving the needed bijections.

Write $q_0=n+1$ (odd). For $\alpha\in\mathbb F_2$, $1\le x\le n$, $t\in\mathbb Z_{q_0}$, and $c,d\in G$, define
$$\ell=\begin{cases}x&\alpha=0\\n-x&\alpha=1\end{cases},\quad r=\begin{cases}x&\chi(c)+\alpha=0\\n+1-x&\chi(c)+\alpha=1\end{cases},\quad \beta=d+L(c)+((\alpha+x)\bmod2)v,\quad e=c+\beta.$$
Take the string $(\alpha,(r,\beta),(t,c),(t+\ell,d),(t-\ell,e))$ with probability $x/N$. Any two of the last three cyclic coordinates determine $t,\ell$ since 2 is invertible. The identities
$$\beta-d=F(c)+(r\bmod2)v,\qquad e-d=(L+I)c+((\alpha+x)\bmod2)v$$
follow from even $n$. For $ABC$ and $ABE$, recover $c$ directly or as $e-\beta$, then recover $x,d,t$; for $ABD$ the first identity recovers $c$. For $ACD,ACE$ the cyclic coordinates and $\alpha$ determine $x$; the group variables follow directly, and for $ADE$ use the second identity to determine $c$. For $BCD,BCE,BDE$ recover $c$ directly or as $e-\beta$; if $1\le\ell\le n-1$ the two possible $(\alpha,x)$ are $(0,\ell),(1,n-\ell)$, but their $r$ differ by one. At endpoints there is only one possibility. For $CDE$, the same two possible pairs have identical $x$ parity and opposite $\alpha$; the second identity distinguishes them by the nonzero $v$. Thus each triple of coordinates identifies at most one string, proving distance and the support count.

For completeness the integer weight totals at every fixed pair of values are as follows. For $AB$ the two possible weight values $r,n+1-r$ each give $s/2$ choices of $c$ and $q_0$ choices of $t$, with $d$ determined: total $s q_0^2/2$. For $AC,AD,AE$ each $x$ gives $s$ choices of the remaining group variable: total $snq_0/2$. For $BC,BE$, fix $c$ directly or by $e-\beta$, then the two colors give weights $r,n+1-r$, total $q_0$. For $BD$, the first identity fixes $c$ independently of color and gives the same total. For $CD,CE,DE$, fixing two cyclic coordinates fixes $t,\ell$; for each possible color the group equations uniquely determine the rest (for $DE$ use invertible $L+I$). The weights sum to $n$, including the endpoints $\ell=0,n$. These totals are $N$ divided by each corresponding pair dimension. Thus probabilities sum to one and all two-coordinate distributions are uniform. All off-diagonal two-site reduced entries vanish by distance, so taking square roots as amplitudes produces the desired pure state. ∎

In particular all these even-$n$ weighted constructions fail to admit an equal-weight irredundant mixed OA: any row number would be at least $\mathrm{lcm}(bq,q^2)=bq^2/s$, while projection onto $ABC$ requires at most $2bq$, giving $n+1\le2$. This is a distinction concerning representation and support, not general existence of the states or of double-sum arrays.

**Coverage.** Classical irredundant mixed OA constructions and marginal support bounds are known; see Shi–Shen–Chen–Zhang, arXiv:2006.04086. The exact forced weighted paths and layer multiplicities, primitive restriction, and sufficiency in this constrained even-$n$ case are the candidates retained; prior general uniform-state existence is not claimed as new.

---

<a id="result-18"></a>
## 18. Arbitrary-weight (3,3,4,4,m) distance obstruction
Original result file: `01-ame-uniform-structure/weighted-3344-support.md`

# Arbitrary positive-weight distance obstruction on (3,3,4,4,m)

**Theorem.** For every $m\ge2$, a two-uniform pure state on $(3,3,4,4,m)$ has two occupied basis strings of Hamming distance at most two in every product basis. No product basis makes its amplitudes simultaneously nonnegative up to a global phase.

**Proof.** Suppose the occupied strings have distance at least three. Fix a value of the last party and make a $3\times3$ table indexed by the first two parties. Each cell has at most one string; multiply its probability by $12m$ to obtain a weight. Row and column sums are four. Each of the two four-valued parties defines a partition into four groups, each of weight three, with no two cells in a group sharing a row or column. A group from one partition and a group from the other intersect in at most one cell, by distance. Each positive weight $w$ satisfies $2/3\le w\le3$: the row, column and two groups through it otherwise intersect only there, so their union has weight $14-3w\le12$.

We prove every weight is integral. A singleton group has weight three. Permute rows and columns to put it at the upper left. Its row and column each have exactly one additional weight of one, by the $2/3$ bound. The table is then
$$\begin{pmatrix}3&1&0\\1&s&3-s\\0&3-s&1+s\end{pmatrix},\qquad 0\le s\le2.$$
If $s$ is nonintegral, all six other weights are positive and none is three. These cells form edges between the other three groups of each partition, since the upper-left cell is a singleton in both. Every vertex has degree at least two and the graph is simple; hence it is a six-cycle (a disconnected simple bipartite 2-regular graph would require at least eight edges). Adjacent edges sum to three, and an edge of weight one forces alternating weights one and two. Contradiction.

Otherwise all groups have at least two cells and there are eight or nine occupied cells. For eight, put the missing cell at the lower right. The first partition is a matching of four pairs of occupied cells, each with distinct row and column. The exact rational enumeration `verification/verify_weighted_3344.py` recursively pairs the first remaining cell with every valid partner, yielding all eight matchings. It solves the row, column and group sums for each by Gaussian elimination; precisely two matchings admit all weights at least $2/3$, and both are integral.

For nine occupied cells the first partition has one triple, which can be normalized to the diagonal, and three pairs. The six off-diagonal cells split into the directed 3-cycles $F=\{01,12,20\}$ and $G=\{10,21,02\}$. Across the cycles the only allowed pairs are transpose pairs; the number of such pairs is odd. If there are three, every opposite pair sums to three. Adding each row and its corresponding column gives diagonal weight one; row/column sums then give one common weight $x$ on $F$, and $3-x$ on $G$. The three diagonal cells belong to different groups of the second partition; at least two must be in its two-cell groups. Weight one must be paired with weight two, so $x=1$ or 2. If there is just one transpose pair, relabel to make it $12,21$. The other pairs are $01,20$ and $10,02$. Solving the linear sums gives
$$\begin{pmatrix}1&x&3-x\\x&5/2-x&3/2\\3-x&3/2&x-1/2\end{pmatrix}.$$
At least one of the transpose pair belongs to a two-cell group of the other partition, which requires another weight $3/2$ elsewhere; the matrix forces $x\in\{1,3/2,2\}$ (the diagonal possibilities also give 1 or 2). Values 1 and 2 violate the $2/3$ bound, while $3/2$ leaves all diagonal weights one and all off-diagonal weights $3/2$, with no weight two to complete a second-partition pair containing a diagonal. This proves integrality.

Summing integer weights over all last-party layers for a fixed first-two value requires $12m/9=4m/3$ integral; for a fixed pair of four-valued coordinates it requires $12m/16=3m/4$ integral. Thus $12\mid m$. Every layer has at least four cells, but the projection onto the first two and one four-valued coordinate is injective, so $4m\le36$, contradiction. Nonnegative amplitudes preclude distance at most two: after tracing three common sites, a positive product of amplitudes contributes to a nonzero off-diagonal entry of a two-site marginal and cannot cancel. ∎

**Coverage.** Irredundant mixed orthogonal arrays and minimum-distance constructions of uniform states are known (Shi, Shen, Chen, Zhang, *Constructions of k-uniform states from mixed orthogonal arrays*, arXiv:2006.04086). The obstruction applies to arbitrary positive weights, not only equal weights or classical array rows. No identical arbitrary-weight restriction for this precise family was located in targeted searches; no unrestricted nonexistence is claimed.

---

<a id="result-19"></a>
## 19. Twenty- and twenty-three-position diagonal support
Original result file: `01-ame-uniform-structure/three-axis-weighted-support.md`

# Twenty- and twenty-three-position marginal support structure on (3,3,4,4,4)

Write a pure state as $\sum_{ijk} w_{ijk}\otimes|i,j,k\rangle$ where $w_{ijk}\in\mathbb C^9$. Assume the three pair marginals on the last three parties are maximally mixed. Put $p_{ijk}=16\|w_{ijk}\|^2$ and let $M$ count positive positions. Each line of the $4^3$ table has total weight one.

**Theorem.** If $M=20$, the table has twelve unit positions and a $2\times2\times2$ cube of positive weights alternating between $t$ and $1-t$, $0<t<1$. If $M=23$, the table is unique up to independent permutations of the four values on each axis and choice of one parameter $t\in(0,1)$. In each layer the pairs of last two indices are given by
| first index | unit weight | weight $t$ | weight $1-t$ |
|---|---|---|---|
| 0 | 23,32 | 00,11 | 01,10 |
| 1 | 13,31 | 02,20 | 00,22 |
| 2 | 33 | 01,10,22 | 11,02,20 |
| 3 | 03,12,21,30 | — | — |

There are 6912 labelled 23-position supports. This is a classification of the diagonal marginal constraints only.

**Proof.** If there are $16-\ell$ unit entries, then exactly $\ell$ lines of each direction contain fractional positive weights, at least two per such line. Thus $M\ge16+\ell$. For a fixed participating value on one axis, the total fractional weight of that layer equals the number of participating pairs along either of the other two axes, since the lines in the layer each sum to one or contain only a single unit entry. The numbers coincide and are at least two: with only one row and one column there would be just a unit entry. Consequently each axis participates in at most $\lfloor\ell/2\rfloor$ values. If fractional weights occur then every axis participates in at least two values, hence $\ell\ge4$. For $M=20$, this forces $\ell=4$, and the eight fractional cells must fill the cube of the two values on each axis. Adjacent weights are complementary, so they alternate by parity.

For $M=23$, $\ell\le7$. If $\ell\le5$, at most eight fractional positions give $M\le20$. If $\ell=6$, at most three values participate per axis. There must be at least one axis with three values, since two on all axes cannot give six pairs. If one axis has two values, both other axes have three and the two layers each contain all three of those values among the fractional positions (degree at least two and six pairs). Their excluded rows and columns are the same fourth values on the last two axes, which require a unit entry in both layers on the same line, impossible. If every axis has three participating values, all pair-support bipartite graphs are 2-regular on three vertices per side, i.e. six-cycles. But a participating layer has two rows and two columns, each requiring at least two fractional entries, hence contains a $2\times2$ rectangle. This yields a four-cycle in a six-cycle, impossible. Thus $\ell=7$, nine unit entries and fourteen fractional entries, with exactly two entries on every fractional line. Each axis must have three values because otherwise seven pairs exceed $2\cdot3$. For any axis the participating layer degrees are $2,2,3$. The first two layers therefore consist of two full $2\times2$ rectangles on the other three-by-three values. They cover exactly seven projected pairs and intersect in exactly one: projected pairs must each occur twice, and the third layer contains exactly six entries, which must be the nonintersection pairs. Relabel to make the rectangles $\{0,1\}^2$ and $\{0,2\}^2$. Completing unused line positions by unit entries now forces the displayed table. Propagating complementary weights along the lines determines all fractional positions from the entry at $(0,0,0)$; every $0<t<1$ is allowed. Combining either seven-cell fractional class with the unit entries yields two fourth-order Latin squares agreeing on nine cells, so the table is their convex combination. The labelled count follows from choosing, on each axis, the missing and degree-three values ($4\cdot3$ options), and matching the two degree-two values of the first axis independently to those on each other axis ($2!$ each). This gives $12^3\cdot4=6912$, also checked by enumerating all 576 Latin squares and their unions in `verification/verify_latin_trade7.py`. ∎

The classical Latin-square ingredients are known; the result concerns small positive-weight supports of the line-stochastic tensor. It makes no assertion about the other marginal constraints or existence of a pure state realizing this table. For rank-five exclusion and the additional quantum-vector restrictions, see three-axis-gram-rank.md (`three-axis-gram-rank.md`, in the complete archive).

---

<a id="result-20"></a>
## 20. Four locally rigid heterogeneous two-uniform LU classes
Original result file: `01-ame-uniform-structure/33444_local_classes/RESULTS.md`

# Four locally isolated two-uniform LU classes in dimensions (3,3,4,4,4)

All ten two-body reductions of one normalized state are exactly maximally mixed. The certificate defines its amplitudes by a Gaussian-integer matrix applied to the unique root of eight explicitly specified quadratic equations in a rational box. A direct rational rank test, followed by an integer contraction test, proves the result. Run assertion-enabled Python 3 with NumPy in this directory:

    python verify.py

No numerical solver or external algebra package is needed.

## The five-dimensional ansatz

Index the three ququarts by the four field elements represented as integers 0,1,2,3 corresponding to 0,1,ω,ω+1 with ω²=ω+1. Field addition is bitwise XOR. For the qutrit pair a,b, the syndrome labels (p,q), listed by rows, are

    (0,1) (2,3) (2,0)
    (1,2) (3,0) (3,3)
    (1,0) (3,2) (3,1)

Write W for the 36-by-5 Gaussian-integer matrix given as the arrays real and imag in certificate.json. For z∈C⁵ form a tensor by setting

    psi[a,b,c,c+s,c+ωs+p] = (−1)^Tr(qc) (W z)[4(3a+b)+s]

for a,b∈{0,1,2} and c,s∈F₄. The other entries vanish. Tr denotes the field trace F₄→F₂; its values on 0,1,2,3 are 0,0,1,1. Overall normalization is applied at the end. This formula defines a matrix Z from C⁵ to the physical space; it uses no representation-theoretic assumptions.

## Exact reduction of the ten marginal conditions

Write x=(Re z, Im z)∈R¹⁰. For each pair S, flatten the S factors first to get a matrix M_S(x) with d_S rows. The equation is

    d_S M_S(x) M_S(x)* − ||Zz||² I = 0.

The routine forms produces symmetric integer coefficient matrices for twice the real and imaginary parts of every upper-triangular entry for all ten pairs. Its output is read directly from Z, including all diagonal normalization subtractions. The eight selected entries have indices in the array selected (two parties, row, column, 0 for real or 1 for imaginary). The verifier checks by primitive integer elimination that their eight matrices K_j are independent, and that every remaining matrix belongs to their rational span. Hence all ten density requirements are equivalent in this ansatz to xᵀK_jx=0 for j=1,...,8.

## Exact root in a rational box

Set z₀=1. The eight variables are the real parts of z₁,...,z₄ followed by their four imaginary parts. Embed them in the corresponding eight positions of x by U. Let x₀ be the center array divided by 10¹⁵, R the inverse array divided by 10¹³, and r=10⁻¹⁰. Define, in maximum norm on the closed radius-r eight-cube,

    g(t) = t − R F(x₀ + Ut),       F_j(x)=xᵀK_jx.

The verifier uses exact integers to show

    ||RF(x₀)||∞ < r/4,
    ||I−R DF(x₀)U||∞ < 1/4,
    sup ||R(DF(x₀+Ut)−DF(x₀))U||∞ < 1/4.

For the last test the unmultiplied derivative variation is at most 2·8²·max_j,u,v |(K_j)_uv|·r in induced maximum norm. Thus g is a contraction of the cube into itself, with Lipschitz constant below 1/2. The fixed point solves F=0 since the second strict inequality makes R invertible. One row of Z uses only z₀ with nonzero coefficient, so the certified tensor can be normalized. The ten exact two-body density matrices are I₉/9, six copies of I₁₂/12, and three copies of I₁₆/16, in their corresponding spaces.

## Four distinct equivalence classes

Run python verify_four.py for four separate exact roots of the same ansatz. Their certificates use the same integer matrices, with four centers and four inverse approximations. For each state, form the invariant

    I = sum_{r=C,D,E} sum_{s=A,B} Tr[((rho_ABr)^{T_s})³].

Partial transposition in party s changes the local unitary transformation there to conjugation by the complex conjugate unitary. Each summand is therefore invariant under product unitaries. The sum also permits relabeling within the two qutrits and within the three ququarts.

At each exact rational center the script evaluates the invariant by integer matrix products and a rational division by the sixth power of the vector norm. The Frobenius norm of the Gaussian integer basis is less than 28. The unnormalized vector shift to the certified root is below 28√8·10⁻¹⁰. The central vector has norm at least one since one nonzero Gaussian integer entry multiplies the fixed coordinate z₀ alone. The normalized vector shift is below 2·28√8·10⁻¹⁰. For each summand the reduced density moves in Frobenius norm by at most twice this vector shift, by trace-distance contractivity; partial transposition preserves Frobenius norm. If H,H′ are partial transposes of normalized density matrices, both have Frobenius norm at most one, and |Tr(H³−H′³)| ≤ 3||H−H′||_F by telescoping and Cauchy–Schwarz. The total invariant changes by less than 36·2·28√8·10⁻¹⁰ < 10⁻⁶.

The certified open intervals are (0.02121,0.02124), (0.02239,0.02242), (0.01896,0.01900), and (0.02205,0.02208). They are disjoint, proving at least four inequivalent exact two-uniform pure states. This is a lower bound on the number of equivalence classes.

## Local rigidity in the full tensor space

The additional verifier verify_rigidity.py computes an exact lower bound of 1090 on the full real Jacobian rank at each of the four roots. For speed, the command can be run as OPENBLAS_NUM_THREADS=1 python verify_rigidity.py. The other two verification commands should also be run to establish the existence and the invariant values of the four roots.

Work in the ambient real 1152-dimensional vector space of all 576 complex amplitudes, imposing normalization as one of the marginal equations. For every Hermitian matrix H supported on any pair of parties impose the expectation of H at the normalized state (its prescribed scalar value). In real coordinates, its gradient is twice the realification of Hψ. Use all Hermitian matrix units on all ten pairs. Rows from those units also span the gradient of the norm constraint, since the identity is included in their span. Using the corresponding unnormalized state multiplies every gradient by the same nonzero scalar, leaving its rank unchanged.

For each root, rigid_pivots.json selects 1090 rows and columns of this Jacobian after omission of the uniform factor two. The verifier constructs A, the selected matrix evaluated at the rational center and rounded down to grid 10⁻⁶. A single exact-root matrix entry has error below 10⁻⁶+c·10⁻¹⁰, where c=max_j sum_k(|Re Z_jk|+|Im Z_jk|). Each Hermitian matrix-unit gradient entry is a signed component of the unnormalized amplitude or zero, so this entrywise bound applies directly. A floating-point inverse merely proposes a rational preconditioner R; integer arithmetic with explicit overflow checks certifies ||I−RA||∞ + ||R||∞·1090(10⁻⁶+c·10⁻¹⁰)<1. The true selected minor is consequently invertible. The conclusion uses no floating-point rank decision.

At a normalized two-uniform state, all 62 infinitesimal directions from the group U(1)×SU(3)²×SU(4)³ are independent. For local traceless Hermitian generators h_i and real c,

    ||(cI+Σ_i h_i)ψ||² = c² + Σ_i Tr(h_i²)/d_i,

by the one- and two-body marginals. These directions are tangent to the normalized solution set and lie in the Jacobian kernel. Its dimension is therefore exactly 62. The 1090 independent equations cut out a smooth real 62-dimensional manifold near the point. The local-unitary orbit lies in this manifold and has the same dimension, hence occupies a neighborhood of the point there. All exact solutions sufficiently close to the state are locally unitary equivalent to it. This is local rigidity for the unrestricted full amplitude tensor, not only for the five-parameter ansatz. The four isolated equivalence classes are proved to exist without asserting a global classification of every solution.

**Coverage and scope.** The explicit classification lower bound and full-amplitude local rigidity, not mere heterogeneous two-uniform existence or QMOA existence, are the retained results. The construction below is required to specify the four representatives. The literature search for heterogeneous uniform states, sparse support and local-unitary classification found no explicit four-class/rigidity result in these dimensions; prior orthogonal-array constructions (e.g. Pang et al., *Two and three-uniform states from irredundant orthogonal arrays*, npj Quantum Information 5, 52 (2019), https://doi.org/10.1038/s41534-019-0165-8) address a different question. This negative search is provisional, not a priority certification. Four distinct open invariant intervals and full Jacobian minors were rerun on 2026-12-23. The source summary referred to nine quadratics; the actual exact coefficient elimination proves eight independent real quadratic equations, as specified here.

---

<a id="result-21"></a>
## 21. Twenty-position Gram rank and 23-position Schmidt-rank restrictions
Original result file: `01-ame-uniform-structure/three-axis-gram-rank.md`

# Twenty-position Gram ranks and twenty-three-position vector restrictions

The support is in a fixed product basis of the three ququarts of a pure state on (3,3,4,4,4); the two qutrits are called A,B. Write v_ijk=4w_ijk using three-axis-weighted-support.md (`three-axis-weighted-support.md`, in the complete archive). The following results are necessary conditions, not existence claims. Unless specifically stated otherwise, only AB and the three ququart-pair reductions are required to be maximally mixed.

## Twenty positions: rank and singular faces

**Theorem.** At twenty occupied positions, the eight cube columns W have Gram matrix H=W*W of rank 6, 7 or 8. Opposite cube vertices have orthogonal coefficient vectors. The number of singular faces (four dependent columns) is at most 2, 1 or 0 respectively. At rank six, singular faces cannot lie on different coordinate axes.

**Proof.** From the line-stochastic support classification, the remaining 12 unit columns each have exactly one internal coordinate: replace the cube temporarily by one parity class, a Latin square. Every pair of axes using internal values has already been used by the cube, and each layer of an internal value contains two exterior unit cells. Thus there are three groups of four columns, indexed by the internal axis. Denote their matrices by V_i, their image projections by P_i, and put K=WW*, c=16/9, η=7/9. An exterior position has a unique projection onto any two axes, hence the off-diagonal two-party marginal equations make its vector orthogonal to any other position sharing one coordinate. Each exterior group is a two-level Latin square, so any two of its four columns share a coordinate and are orthogonal. Consequently

    P_1+P_2+P_3+K=cI_9.

On tracing out any of the three cube bits, H has partial trace I_4: the diagonal sums are one, and exterior terms cannot contribute to the off-diagonal sums since their vectors are orthogonal when sharing a coordinate. Thus H=I/2+T, where T has only weight-three Pauli coefficients. Three-qubit spin flip J=(iY)^⊗3 followed by conjugation satisfies JHJ^(-1)=I−H. Therefore H and K lie between zero and I, eigenvalues of H pair as λ,1−λ, tr H=4, and the exterior images span C^9.

For i≠j, V_i*P_j V_i and V_i*K V_i are diagonal. Indeed the Gram G of all twenty columns satisfies G²=cG. Two distinct columns p,q in group i share exactly one axis R. Each of the other two exterior groups and the cube has a common type (internal or external) with group i on exactly one axis, and those three axes are distinct. If that common axis is not R, p and q exhaust the two values of that type, so each summand in the corresponding block of (G²)_pq vanishes by the exterior orthogonality rule. The third block must vanish because G_pq=0. This proves diagonal compression for each group separately.

Let X_i=W*P_i W. It is block diagonal along the ith bit, since every exterior vector is orthogonal to the whole face sharing its internal value. Their sum is cH−H². The opposite-vertex entries of this sum vanish. Also H²−H is spin-flip invariant, so its Hermitian Pauli expansion has only even weights and cannot connect opposite vertices. Thus (c−1)H_x,complement(x)=0.

If an exterior unit column v in group i satisfies Kv=0, let S=P_j+P_k, D=P_j−P_k for the two other groups. Then Sv=ηv, (S−I)D=−D(S−I), D²=I−(S−I)². Hence d=Dv≠0, Sd=(2−η)d, d⊥v. The diagonal compression proved above gives P_i d=0. Therefore Kd=(5/9)d, and spectral pairing gives 4/9 in H. The plane span(v,d) is invariant under all projections: P_i fixes v and kills d, P_j v=(ηv+d)/2 and P_j d=(2−η)P_j v, similarly for P_k. At rank five H has zero and one each threefold, leaving just one 4/9,5/9 pair. Any second such v' would yield an invariant plane sharing the unique 5/9 line. Applying P_j to that line recovers v by the displayed formula, so the two planes coincide and v' is collinear with v. Distinct exterior columns cannot be collinear: within groups they are orthogonal and across groups the projection sum would have norm at least two. At rank five at most one exterior column is killed by K.

If a face has independent columns at rank five, the two exterior columns sharing its internal value have projections into ran W in the one-dimensional complement of this face. Their K^(1/2) images are collinear and orthogonal (diagonal compression), so one is zero. Six faces use disjoint pairs of exterior columns, hence at least five faces must be singular.

A singular face gives a unit kernel vector fixed on its bit and maximally entangled on the remaining two bits: its face matrix has only scalar and weight-two Pauli terms, invariant under the two-qubit spin flip J2 with J2²=I. Choose a J2-fixed kernel vector (real or imaginary combination with its flip); its two one-body reductions are spin-flip invariant, hence I/2. Positivity of H lifts the vector to ker H. Two such vectors from opposite faces of one axis are orthogonal; different-axis ones have overlap at most 1/2, since the shared fixed coordinates select one component of norm 1/sqrt(2) from each vector.

At rank five, at least five singular faces give two whole axes of singular faces. The two associated orthonormal pairs in the three-dimensional kernel have intersecting spans. Their 2-by-2 cross Gram has norm one and Frobenius norm at most one; thus it has rank one and every entry has modulus 1/2. Equality implies that the common third-bit component directions s_be for fixed first two coordinates coincide for the two pairs, with orthogonal directions along each row and column. In dimension two the directions have checkerboard form s_00=s_11 and s_01=s_10. Their four-dimensional span T consists of |be>⊗s_be and contains the whole three-dimensional kernel. A fifth singular face fixes the third bit to a computational label, so at least one of the directions is a computational vector and its orthogonal direction is the other. T is then one computational parity subspace. W restricted to T has rank one; all four columns are nonzero and collinear. Every exterior column shares a coordinate with one of them, so every exterior column is orthogonal to this line, contradicting the span property. Rank five is impossible.

At rank four H and K are projections and the 4/9,5/9 lemma excludes every exterior column from ker K. Each face's two corresponding exterior columns have nonzero mutually orthogonal projections into ran K, both orthogonal to the face. So each face rank is at most two. The two face matrices along any axis sum to I_4; both must then be rank-two projections (each lies between zero and I and their traces sum to four). H²=H forces its off-diagonal block across that axis to be zero. This holds on each axis, making H a diagonal projection, contradicting its strictly fractional diagonal. Since tr H=4, lower ranks are impossible.

At rank seven the kernel is one-dimensional, so the overlap bound excludes two singular faces. At rank eight no face is singular. At rank six, assume singular faces on axes 1,2, relabel both to zero. Their kernel vectors are (|00>s0+|01>s1)/sqrt(2) and (|00>t0+|10>t1)/sqrt(2), where s0,s1 and t0,t1 are orthonormal bases. Spin flip sends the second kernel vector to the unit-eigenvalue space and, on its entangled pair, preserves it up to phase. Orthogonality of kernel and unit-eigenvalue space gives s1⊥t0. Therefore t0 is parallel to s0 and t1 to s1. Change the third-bit basis to s0,s1 and adjust first and second computational phases to obtain W000=W011=W101. In these new bases order e=(000,011,101,110) and then their complements. Spin flip exchanges these parity blocks up to a consistent sign, so H has blocks [[L,B],[B*,I−conj(L)]], L=L*, B=B^t. Weight-three Pauli form yields a common even diagonal s, necessarily positive at rank six. Equality of the first three W columns forces all entries of their 3-by-3 L block to equal s, their L_{i,3}=a, and the first three rows of B to coincide, with each top-left entry z. Write B_33=h. The two matrices on the third bit with first-two-bit labels 00 versus 11 and 01 versus 10 are

    F1=[[a,z],[conj(h),−a]],   F2=[[-s,conj(z)],[z,s]].

They were diagonal in the original third-bit basis by opposite-vertex orthogonality. They remain simultaneously diagonalizable and traceless; F2≠0, so F1 is its scalar multiple. If z≠0 the scalar has modulus one and |a|=s; equality in Cauchy–Schwarz makes all four even columns collinear, rank ≤5. If z=0, F2 has distinct diagonal entries and its eigenbasis is unique up to permutation and phase. The new basis thus agrees with the original up to these changes. The three collinear positive columns use both values on every axis, so each exterior column is orthogonal to their common line, impossible. This proves the different-axis exclusion; at rank six at most two faces are singular. ∎

## Twenty-three positions: forced product and entangled vectors

**Theorem.** Assume now all ten two-party reductions are maximally mixed. For the 23-position support of the preceding note, each of the 21 pairs of fractional positions differing on just one axis has orthogonal vectors. At least three fractional vectors are product and at least three unit-weight vectors have Schmidt rank greater than one.

**Proof.** Fix two values of a varying axis. On the common cells of their other two coordinates define the inner products f_jk. The pair-marginal off-diagonal constraints force every row and column sum of f to vanish. For the first axis the intersections for (0,1),(0,2),(1,2) are respectively {00}, {01,10,11}, {02,20,22}; for the second and third axes they are {01,21,00} for (0,1), {10,12,22} for (0,2), {20} for (1,2) in the order of the remaining axes. All other intersections are empty. Each is a single edge or a three-edge path, so leaf elimination forces every f to vanish. On each singleton intersection, retaining A or B and the varying axis also gives UV*=V*U=0 for the two 3-by-3 coefficient matrices. Their local row and column spaces are orthogonal, so their ranks sum to at most three. The singleton pairs (000,100),(210,220),(201,202) are disjoint, giving at least three product vectors.

For the full-weight conclusion first prove a four-column lemma. Suppose four orthonormal vectors in C^3⊗C^3 have sum of projections with both local partial traces 4I/3, and three are products a_i⊗b_i. For the fourth coefficient matrix U,
UU*=4I/3−Σ a_i a_i*, U*U=4I/3−Σ conj(b_i)conj(b_i)*. The local Grams of the three product factors have the same spectra. Each pair has at most one nonorthogonal side; interchange sides so A has at most one nonorthogonal pair, say (1,2) with overlap s, 0≤s≤1/3 by positivity. If s>0 then b1,b2 are orthogonal, and the projection of b3 onto their span has norm s by equality of Gram square traces. Let z be its unit direction, w the orthogonal direction in that plane. U maps conj(w) to the 1/3 eigenline spanned by a3 and maps conj(z) into span(a1,a2) with squared norm 1/3−s²>0. If both overlaps of b3 with b1,b2 were nonzero, orthogonality of the fourth vector to the first two would make U conj(z) orthogonal to a1,a2, impossible. Thus only one pair on B overlaps, relabel to b1,b3, with modulus s. Align phases. In the sum and difference eigenvectors the singular values of U are sqrt(1/3−s), sqrt(1/3+s), and the moduli of a1 and conj(b1) coordinates are sqrt((1+s)/2), sqrt((1−s)/2). Orthogonality a1* U conj(b1)=0 forces (1+s)²(1/3−s)=(1−s)²(1/3+s); their difference −2s/3−2s³ excludes s>0. Hence both product-factor triples are orthonormal. U is a scaled 3-by-3 unitary with zero diagonal; row orthogonality forces a permutation matrix with phases supported on one of the two three-cycles. In suitable local bases the products are |00>,|11>,|22>, and the fourth is a maximally entangled vector supported on 10,21,02 (or reverse cycle). In particular not all four can be products.

Relabel the first support axis by 0→1,1→2,2→0,3→3, other two unchanged. Nine unit positions are D1=033,D2=303,D3=330 and the six permutations of 123. Label the even and odd permutations E_i,O_i according to the axis i containing 3. Any E_i and any O_j share a coordinate; uniqueness of their projected pair makes their vectors orthogonal. The slice with value 3 on axis i consists of an orthonormal four-set E_i,O_i,D_j,D_k, with both qutrit partial traces 4I/3 by the marginal equations. Each slice therefore needs entanglement. One entangled vector cannot cover all three slices. If only two entangled D vectors cover them, each is maximally entangled by the four-column lemma on a slice containing only it. Their common slice would need the remaining two product projections on A to sum to 2I/3, impossible by rank. Two permutations cannot cover all three slices.

The remaining possibility is exactly D1 and E1 entangled, by relabeling. From the first slice take D2=|00>,D3=|11>,O1=|22>, with E1 supported on 10,21,02 of equal modulus 1/sqrt(3) (interchange A,B if needed). The second slice has products D3,E2,O2. By the lemma, write O2=a⊗b, E2=a_perp⊗b_perp on the two local 0,2 planes. Its orthogonality O2⊥E1 forces a∥2 or b∥0; E2⊥O1 forces a∥2 or b∥2. Thus E2=|0>⊗v with v in span(0,2). On the third slice, in the local 1,2 planes, O3⊥E1 forces its A factor ∥1 or B factor ∥2; E3⊥O1 forces its A or B factor ∥2. Therefore E3=u⊗|1> with u in span(1,2). Put U=[D2,D3,E1], V=[E2,E3], both isometries. Let x=|v_0|²,y=|u_1|², D=diag(sqrt(1−x),sqrt(1−y)). After phases,
I−V*UU*V=D[I−ones(2,2)/3]D. If D is singular its minimum eigenvalue is zero; otherwise the Rayleigh quotient on D^(-1)(1,1)^t is at most 1/3. So ||U*V||²≥2/3. The sum of these five projections has norm 1+||U*V||≥1+sqrt(2/3)>16/9, contrary to the full frame identity Σ v_ijk v_ijk*=16I/9. Thus at least three unit-weight vectors are entangled. ∎

**Coverage.** Classical Latin-square supports and uniform-state constructions are known (Shi–Shen–Chen–Zhang, arXiv:2006.04086; Pang et al., npj Quantum Inf. 5, 52 (2019)). The spin-flip operations, projection algebra, and Cauchy–Schwarz are standard. The exact twenty-position rank range, face constraints and the two twenty-three-position Schmidt-rank counts above were not located as explicit matching statements in targeted searches through 2026-12-23. This is a provisional assessment. No minimal-support or general existence claim is made.

---

<a id="result-22"></a>
## 22. Opposite singular-face normal form and Bloch angle bounds
Original result file: `01-ame-uniform-structure/opposite-singular-face-normal-form.md`

# Rank-six Gram matrices with two opposite singular faces

Use the twenty-position notation and assumptions of three-axis-gram-rank.md (`three-axis-gram-rank.md`, in the complete archive). Let the first axis have two singular faces and rank H=6. Put c=16/9, η=7/9, β=5/9 and let Z_i denote the computational Z observable along the original ith axis.

**Theorem.** After changes of internal bases on the last two cube bits,
$$H=I_8/2+Z\otimes(|00\rangle\langle11|+|11\rangle\langle00|)/2+L\otimes|01\rangle\langle10|+L^*\otimes|10\rangle\langle01|,$$
where L=diag(ℓ,−ℓ), 0<|ℓ|<1/2. The angles θ_2,θ_3 between the original and new Z axes must satisfy, for i=2,3,
$$\sin^2\theta_i\ \ge\ \frac{173+540|\ell|^2}{378(1+2|\ell|)}>1/3.$$
This is a necessary condition only; feasibility of this remaining branch is not asserted.

**Proof: normal form and original-basis restrictions.** As in the rank proof, each singular face has a fixed-bit maximally entangled kernel vector; the two vectors span ker H. Spin flip takes either into the one-eigenspace, so their two-bit parts are orthogonal. Two orthogonal two-qubit maximally entangled vectors can jointly be transformed to Φ_-=(00−11)/sqrt(2) and Φ_+=(00+11)/sqrt(2): make one coefficient matrix I/sqrt(2); the other is a scaled traceless unitary, unitarily conjugate to a phase times Z/sqrt(2). Therefore the kernel is |0>Φ_-,|1>Φ_+ and the unit-eigenspace contains |0>Φ_+,|1>Φ_-. Their four-dimensional span and its orthogonal complement are invariant. The partial traces of H force on the latter (first bit tensored with span(01,10)) the two diagonal blocks I_2/2 and a traceless off-diagonal block L. This gives the displayed form before assuming diagonality; its remaining four eigenvalues are 1/2±s_1,1/2±s_2 where s_1,s_2 are the singular values of L. Thus ||L||<1/2. Conversely any such traceless L realizes the internal PSD, partial-trace and rank-six conditions, without claiming extendibility.

Write u=L_01,v=conj(L_10). The original antipodal orthogonality forces the two-bit operator F=u|01><10|+v|10><01| in the first-bit 01 block to have vanishing double-flip entries in the original basis. In Pauli coordinates its two factors lie in the XY plane, with coefficients proportional to the two conjugate circular vectors (1,i),(1,−i). Projection onto the planes perpendicular to the two original axes must kill this coefficient matrix. If precisely one of u,v is nonzero, neither circular vector can project to zero along a real axis, impossible. Otherwise the XY coefficient matrix is invertible, so neither projection can be injective on XY (the other cannot annihilate XY entirely). Both original axes are equatorial, with azimuths p,q, and contraction with their transverse directions yields v=−u exp(2i(p−q)). Conversely this condition kills all double-flip entries. When u=v=0 the antipodal constraint is automatic. For example L=[[0,1/4],[-1/4,0]] with both original axes X obeys the internal constraints and has eigenvalues 0,1/4,3/4,1 each twice. It need not extend to the twelve outer vectors.

## External projections and cubic traces

Let X_i=W*P_i W as before. Then X_i ker H=0, rk X_i≤4, 0≤X_i≤ηI (compress the frame identity to ran P_i), [X_i,Z_i]=0, and Σ X_i=cH−H². A preliminary angular bound valid even before diagonality follows from d=|0>Φ_-, r=|0>Φ_+, g=Wr, Kg=g. For i=2,3, X_i kills Z_i d, and |<r,Z_i d>|=|cos θ_i|, so <g,P_i g>≤η sin² θ_i. With B=P2+P3 and t=<g,Bg>, Bg=ηg−P1g gives ||Bg||²=η(1−η)+(2η−1)t. Since B≤cI, t≥η(1−η)/(c+1−2η)=14/99. Therefore sin² θ_2+sin² θ_3≥2/11.

For arbitrary rank-four projections P,Q in dimension nine, expanding the cube using cyclic trace gives Tr(P+Q−I)^3=−1. Take P=P_j,Q=P_k, D=ηI−K, so P+Q−I=D−P_i. Then
−1=Tr D³−3Tr D²P_i+3Tr DP_i−4.
The only i-dependent term is −3Tr[(H−βI)X_i]. Taking their average by the frame identity yields, for every i,
$$\operatorname{Tr}[(H-\beta I)X_i]=C=\tfrac13\operatorname{Tr}[(H-\beta I)(cH-H^2)]=89/486+(5/9)(s_1^2+s_2^2).$$

## Exclude all non-diagonal L

Assume u≠0; define δ=p−q, γ=cos(p+q). Write ℓ=L00. In the odd two-bit plane put
a=(exp(−ip)|01>+exp(ip)|10>)/sqrt(2),
b=(−exp(−ip)|01>+exp(ip)|10>)/sqrt(2),
a'=(exp(iq)|01>+exp(−iq)|10>)/sqrt(2),
b'=(exp(iq)|01>−exp(−iq)|10>)/sqrt(2).
On the two faces of axis 2, the image of X2 is in the span of |0>(Φ_+±a)/sqrt(2), |1>(Φ_-±b)/sqrt(2), because these exhaust the orthogonal complement of the two kernel constraints within each face. For X3 use a',b'. In first-bit 01 blocks, the even compressions of X2,X3 are scalar multiples t2,t3 of |Φ_+><Φ_-|, their odd compressions t2 ab*,t3 a'b'* (same scalars by expanding the face vectors). Since X1 has zero 01 block, and the even block of cH−H² vanishes there, t3=−t2. Put h=ℓv−u conj(ℓ). Reading the odd block of the identity gives
```
[[-h,ηu],[ηv,h]] = t2[[-1, exp(−iδ)γ], [−exp(iδ)γ,1]].
```
Hence t2=h. Substitution of v=−u exp(2iδ) yields 2γ Re(ℓ exp(iδ))=−η. This alone implies |γ|>η. The original parity weight is 1/2+(γ−η/γ)/4, so is in [4/9,5/9]; below the whole non-diagonal case is excluded, strengthening the earlier open-interval necessary condition.

By opposite phase adjustments in axes 2,3 and a swap of original labels if needed, take p=q=α/2 and γ=cos α>0. By first-bit phase adjustment take
L=[[-a+ik,r],[-r,a−ik]], 2aγ=η, r>0, k real.
Its norm squared is (a+r)²+k²<1/4, hence a≥7/18 and r<1/9. On either face of axis 2 the compression of H−βI to the two orthonormal directions just displayed has both diagonal entries −k sin α/2 and off-diagonal modulus rγ/2: substitute the vectors, giving diagonal 3/4+Re[(-a+ik)exp(iα)]/2−β, and the off-diagonal expectation of [[0,r],[-r,0]] on a,b divided by two. On axis 3 the diagonal sign reverses and the off-diagonal modulus is unchanged. Choose the axis with nonpositive diagonal. Its two compressed maximal eigenvalues are less than 1/18. Because X_i is block diagonal along its faces and positive with trace at most 4η, the cubic trace is at most 4η/18=84/486<89/486≤C. Contradiction. Thus L is diagonal.

## Diagonal branch

Put s=|ℓ|. In either fixed face along i=2,3, after the two kernel directions are removed the remaining two unit directions have H compression h_i I_2 where
h_2=1/2+sin² θ_2(1+2Re(ℓ exp(2iφ_2)))/4,
h_3=1/2+sin² θ_3(1+2Re(ℓ exp(−2iφ_3)))/4.
Here φ_i are the original axes' azimuths. For axis 2 at first bit 0 take the product of (cos(θ/2),exp(iφ)sin(θ/2)) and (exp(iφ)sin(θ/2),cos(θ/2)), orthogonal to Φ_-; insertion gives the first formula. At first bit 1 reverse the sign of the second factor's first entry to be orthogonal to Φ_+; opposite faces replace θ by π−θ, φ by φ+π. The first-bit block is diagonal, so there is no cross term. Interchange axes 2,3 for the conjugate formula. The cubic identity now implies (h_i−β)Tr X_i=89/486+10s²/9. Since Tr X_i≤4η and h_i≤1/2+(1+2s)sin² θ_i/4, rearrangement gives the stated angle bound; its strict comparison to 1/3 reduces to 540s²−252s+47>0 (negative discriminant).

Furthermore all X_i are block diagonal on the first bit. X1 is so by definition. H is so, hence X2_01=−X3_01=B, commuting with the original observables on both other bits. B is therefore diagonal in their original product basis and satisfies BΦ_+=B*Φ_−=0. Any nonzero diagonal coefficient would require its product vector to be orthogonal to both Φ_+,Φ_−, i.e. in span(01,10). Only the individual coordinate lines in that plane are product lines; both original axes would then be aligned with Z, violating the angle bound. Thus B=0. On every original face of axis i=2,3 and every first-bit value b, X_i has rank at most one, along a unit direction e_b,± and coefficient x_b,±∈[0,η]. The ± directions are orthogonal.

## Exclusion of L=0 by an exact polynomial certificate

Suppose L=0. Fix i=2 and write v=sin²θ_2/2, in [173/756,1/2]. On the three-dimensional image of each first-bit block H_b, the spectrum is 1,1/2,1/2. The two orthonormal e_b,± have squared projections v on its unit-eigenvalue line. Define
d=(z−1)(z−1/2)², F=(z−1)²d, G=(z−1)(z−1/2)(z−1+v/2), J=z−1+v.
Let s_b=x_b,+ +x_b,−, p_b=x_b,+ x_b,−, and A_b=F−s_b G+p_b J. The determinant identity is
$$z\det(zI_9-K-P_i)=A_0(z) A_1(z).$$
Indeed the resolvent identity (zI−K)^(-1)=z^(-1)[I+W(zI−H)^(-1)W*] and determinant lemma yield
det(zI−K−P_i)=det(zI−K)(1−1/z)^4 det[I−(z−1)^(-1)(zI−H)^(-1)X_i].
In each b block the compression of the resolvent to e_b,± has both diagonal entries v/(z−1)+(1−v)/(z−1/2)=G/((z−1)d). Its determinant is J/d by the inverse complementary-minor identity (the orthogonal third vector has H_b expectation 1−v). The block factor is A_b/F, and det(zI−K)=z³d², proving the identity. On the other hand the spectrum of P_j+P_k is 0 and 1±σ_m (the Gram of their two rank-four isometries); σ_m are singular values of V_j*V_k. Hence
A_0 A_1=z(z−c) product_m[(z−η)²−σ_m²].
Put A=s0+s1,B=p0+p1,C'=s0s1,D=s0p1+s1p0,E=p0p1. Expand the left into F²−AFG+BFJ+C'G²−DGJ+EJ². The roots 0,c and zero odd coefficients of degrees 1,3,5 in its quotient about η give five linear equations for A,B,C',D,E. The exact verifier `verification/verify_opposite_faces.py` reconstructs these equations, proves the determinant factorization, the incompatibility at determinant zeros via a coprime Cramer numerator, and imposes (2D−AB)²=(A²−4C')(B²−4E). It produces precisely four candidate polynomial factors. For each root v in the admissible interval, the four coefficients x_b,± must be the real roots of
p(x)=x⁴−Ax³+(B+C')x²−Dx+E
in [0,η]. Thus p(η)≥0 and the 3-by-3 Hankel moment matrix (m_{a+b}) for their power sums must have nonnegative determinant. The verifier applies exact Descartes interval transforms to isolate all nine roots of the factors in intervals (m/10^9,(m+1)/10^9), then reduces the relevant rational expression modulo its factor (inverting its denominator exactly) and certifies strictly negative transformed coefficients in each interval. The nine m values are 358324132,241907761,360031241,241906013,280383788,241913580,279996392,280727517,360031267. All nine contradict one of the two necessary inequalities. This rules out L=0, proving the theorem. ∎

**Reproduction.** Python 3 with SymPy, assertions enabled. The certificate reconstructs the linear system, factorizations and all isolation/inequality tests without relying on floating-point roots. All assertions were rerun 2026-12-23.

**Coverage.** Standard projection/Pauli theory and Descartes' sign rule are prior tools. Targeted searches for the fixed heterogeneous support, singular faces and LU normal form found no explicit identical restriction. The result is not a complete feasibility classification; its originality is provisional.

---

<a id="result-23"></a>
## 23. Eight-ququart phase-curve neighborhood rigidity
Original result file: `01-ame-uniform-structure/ququart-phase-curve-rigidity.md`

# Eight ququarts: local structure along a phase curve with 34 flat cuts

Use the field F4 with labels 0,1,2,3 for 0,1,alpha,1+alpha, alpha²=alpha+1, and character χ(t)=(-1)^Tr(t). Let A be the symmetric zero-diagonal 8-by-8 matrix with strict upper rows
`2333211 232213 32010 2201 320 12 3`.
Set G=4^(-4) sum_x χ(sum_{i<j} A_ij x_i x_j)|x>, |w>=Z(w)G, where Z(w)|x>=χ(w^t x)|x>. The 4^8 graph translates are orthonormal. Exactly 34 unordered balanced cuts have invertible crossing matrix A_UV; the remaining cut is U0|V0=1347|2568 and has crossing rank two. Write s=(0,1,2,1,1,0,0,0).

**Theorem.** G(t)=cos(t)|0>+i sin(t)|s> has the same 34 maximally mixed balanced cuts for all real t. At ordinary points (|cos(t)| ≠ |sin(t)|), every sufficiently close normalized state preserving these cuts is on this curve modulo product unitaries and phase. At every point, including the exceptional equal-modulus points, every sufficiently close normalized state preserving them has precisely sixteen nonzero squared Schmidt coefficients, all 1/16, on U0|V0. The same neighborhood property holds along the local-unitary orbit. This is a local statement, not a proof of global AME(8,4) nonexistence.

**Proof.** At a good cut U|V, the crossing flattening is a scaled Fourier unitary, with local diagonal phases removed. The translate w gives the matrix Z(w_U)X(A_UV^{-t}w_V)F up to its common normalization. Orthogonality of the Weyl matrices shows that a normalized state sum_w c_w|w> preserves this cut iff, for every z≠0,

    sum_w c_(w+z) conjugate(c_w) (-1)^B_U(z,w) = 0,
    B_U(z,w)=Tr(w_U^t A_UV^(-t) z_V).

Write Q_U(z)=B_U(z,z). Direct field arithmetic gives Q_U(s)=0 at all 34 cuts, proving the curve assertion. With M=A_U0,V0, let W be the labels with w_U0 in im M and w_V0 in im M^t. The Schmidt spaces of G on the bad cut are spanned (after removing internal phases) by the characters of those two images. Each has dimension 16; the translates with labels in W span their tensor product K, dimension 256. In particular s is in W.

For the real derivative at t=0 the surviving nonzero labels have Q_U(z) constant over the 34 cuts, with a single real component allowed for each. There are 121 such labels, exactly the 120 distinct one-party Pauli translates and s. The 120 are outside W. At a general point put a=cos t,b=sin t. For each representative z of a pair {z,z+s} other than {0,s}, put dc_z=x+iy, dc_(z+s)=v+iw and ε_z=(-1)^B_U(z,s). Differentiating the equations gives
| label | Q=0 | Q=1 |
|---|---|---|
| z | ax+ε_z bw=0 | ay−ε_z bv=0 |
| z+s | av+ε_(z+s)by=0 | aw−ε_(z+s)bx=0 |

For nonzero ab, each two-variable block has rows with slopes of absolute value |a/b| or |b/a| and sign ±. The rank is two exactly when there are at least two distinct slopes. The attached exact verifier enumerates 65,536 field labels, inverse tables on all good cuts and signs, comparing slopes symbolically. Over the 127 pairs within W and 32,640 outside W the nullity totals for (x,w),(y,v) are respectively (0,0),(48,72) at unequal absolute a,b and (63,71),(48,72) at equality. The excluded pair {0,s} supplies exactly two real normalized directions, from normalization and Re(c_s conjugate(c_0))=0. When ab=0, the direct t=0 count applies also by the local Pauli Z(s). Thus outside K the tangent dimension is exactly 120 everywhere; at ordinary points the entire normalized tangent dimension is 122.

Because all one- and two-party marginals are maximally mixed, the 120 traceless one-party Hermitian generator directions have positive definite real Gram matrix. They belong to K-perp: the stabilizer group H_L on U0, and H_R on V0, each has 16 elements, and their fixed spaces are the two Schmidt spaces. Every nonidentity element of either has support on all four of its parties, since G is three-uniform. Restriction to each single party is therefore a bijection modulo phase onto the 16 Pauli labels. Every nonidentity one-party Pauli anticommutes with some element of H=H_L H_R, so maps the common fixed space K into its orthogonal complement. At ordinary points take independent real constraints of rank ambient normalized dimension minus 122. By the implicit function theorem their zero locus is a local 122-dimensional manifold. The local-unitary/phase/curve image has full rank 122 in it, hence covers a neighborhood; the full solution set lies between this image and the manifold, proving local equality.

For all curve points p, split the real space K-perp into the local orbit tangent and a complement V. The map (g,k,v)↦g(k+v), with g in local SU(4)^8 coordinates, k in K, v in V, has invertible derivative at (I,p,0); here normalization is temporarily omitted. Write the good-cut constraints as zero expectations of supported nonidentity Hermitian Paulis. Those commuting with all H preserve K, so their derivative on V is zero. All other Pauli expectations vanish identically on K. The exact outside-K nullity count implies that the latter derivatives on V are injective. Select dim_R V independent expectations: their zero equations have the unique local solution v=0 for each k by the implicit function theorem, since they vanish on K itself. Thus locally every exact good-cut state is LU-equivalent to a member of K, also at the exceptional points. Union of the resulting neighborhoods and their LU images proves the stated property.

All exact good-cut states are three-uniform: every triple is contained in a good four-set. On the bad cut each K-state has Schmidt rank at most 16. For a largest eigenvalue λ of a four-party reduction, trace out one party of dimension four. The corresponding eigenvector reduction has rank at most four and maximal eigenvalue at least 1/4; positivity and three-uniformity yield λ/4 ≤ 1/64. Hence λ ≤ 1/16 and trace one forces exactly sixteen eigenvalues 1/16. The trace distance to I/256 is 15/16. ∎

**Reproduction.** Run `python verification/verify_ququart_phase_curve.py` (Python 3, NumPy, assertions enabled). All field and slope checks are integral.

**Coverage.** Gupta et al.'s published 34-cut Clifford construction is prior; no claim of new attainment. The public PrincipiaPhys draft *Balanced purity of eight ququarts*, v11 (17 December 2026), https://quanllm.com/principia-ame84-v11, Theorems 1–2 studies a different rank-64 exceptional-cut minimizer and its purity Hessian. It explicitly distinguishes the rank-16 construction and gives diagonal-phase restrictions for its rank-64 state; this does not state the rank-16 curve-neighborhood theorem above. No identical result was located in the targeted search through 2026-12-23. Novelty remains provisional.

A further informal public GitHub source, cngilliland, *EightThirteen.md* and *EightCovers.md*, https://gist.github.com/cngilliland/2faa41c6970a3632d4c4932558aac6e1, studies purity at 68 flat reductions and obstruction for at least thirteen checks. Those conditions do not supply a local neighborhood theorem for arbitrary amplitudes near this specified rank-16 phase curve. The separate fourteen-check obstruction is not claimed as original (see the revised measurement note).

---
