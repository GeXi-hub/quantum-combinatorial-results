# Qoa Qmoa Structure

Author: gexi. Version 1.5.0.

All proof notes below are reproduced from the full [versioned archive](Quantum_Combinatorial_Results_v1.5.0.zip). Paths to associated code and data refer to the original archive layout. The complete original folder structure, verification scripts, and checksums are retained in the ZIP.

<a id="result-01"></a>
## 1. Eight-ququart fixed-basis rank spectrum and extreme points
Original result file: `02-qoa-qmoa-structure/ququart8_extreme_states/RESULTS.md`

# Mathematical result statements

## Definitions and scope

On $H=(\mathbb C^4)^{\otimes 8}$, let $\mathcal F_4$ be the convex set of density
operators all of whose four-party reductions are $I_{256}/256$.
For a positive-rank projection $P$, call it four-uniform if
$P/\operatorname{rank}(P)\in\mathcal F_4$. An orthonormal row family with sum
of projectors $P$ is a single-sum QOA of strength four (S+O in the
manuscript's convention). The rank spectrum of a specified orthonormal basis
is the set of nonzero cardinalities of row subsets whose projection is
four-uniform.

## Main result 1 — Exact fixed-basis rank spectrum

There is a complete orthonormal basis $B$ of $H$, all of whose vectors
are three-uniform but not four-uniform and genuinely eight-party
entangled, for which

$$
\mathcal R(B)=\{2,3,\ldots,65534\}\cup\{65536\}.
$$

The basis is an orthogonal disjoint union of 10,240 compatible six-blocks
and 2,048 uniform two-blocks. Each six-block admits both a partition into
three uniform pairs and a partition into two uniform triples. More
precisely, for each $0\le j\le10240$, the complete basis can be partitioned
into $2j$ uniform triples and $32768-3j$ uniform pairs.

Construction and proof: use the symmetric zero-diagonal binary adjacency
matrix $\Gamma$ stored in data.py (two bits per party). In graph-basis
notation

$$
G_v=2^{-8}\sum_{x\in\mathbb F_2^{16}}
 (-1)^{\sum_{i<j}\Gamma_{ij}x_ix_j+v\cdot x}|x\rangle .
$$

Among the 70 balanced cuts, 58 have cross rank eight and 12 have cross
rank seven; the latter cuts have a unique nontrivial supported graph
stabilizer (supported on all four parties of that cut). Their defect map
$D:v\mapsto(a_T\cdot v)_T$ has rank 12 and kernel $K$ of dimension four.
Every subset of at most three parties contains no nontrivial supported
stabilizer, hence has a maximally mixed reduction. Balanced-cut reductions
have ranks 128 or 256. Thus every graph-basis vector and its local-unitary
images are three-uniform but not four-uniform and genuinely eight-party
entangled.

Take $R_1=Z_7X_8,\ R_2=Z_4,\ R_3=Y_{15}Y_{16}$ on three different physical
parties, with graph-label shifts $s_l=b_l+\Gamma a_l$.
Each defect stabilizer anticommutes with exactly one $R_l$.
The three shifts span $L$ with $L\cap K=0$; their sum $t$ reverses
every defect eigenvalue. Define $V(\theta)=\prod_l\exp(i\theta R_l)$.
A full-rank cut stays maximally mixed, and a defect reduction has form

$$
256^{-1}\left(I+(-1)^{a_T\cdot v}
 [\cos(2\theta)D_T+\sin(2\theta)E_T]\right),
$$

where $D_T,E_T$ are anticommuting Hermitian Pauli operators on the cut.
Labels differing by $t$ at the same angle cancel; three labels
differing by elements of $K$ at angles $0,\pi/3,2\pi/3$ also cancel.
The rotation leaves each graph-label $L$-coset invariant. In each
coset of $K\oplus L$, split the 16 elements of $K$ into five triples
and one singleton. Each triple uses one angle per $L$-coset. With the
four pairs of $L$ under translation by $t$, this gives 20 compatible
six-blocks and four two-blocks. There are 512 such cosets. Hence the
claimed fixed basis and block counts.
Choosing pairs gives all even ranks; opening one six-block into two
triples and selecting only one triple gives all odd ranks from 3 to
65533. Rank 1 is excluded in this basis because no single row is
four-uniform, and rank 65535 is excluded by taking the complement.
These exclusions do NOT apply to arbitrary bases; both endpoints
are equivalent to the separate AME(8,4) existence problem.

## Main result 2 — Continuous rank-three extremal spectra

For every positive probability triple $(w_1,w_2,w_3)$ with
$\max_jw_j<1/2$, an extreme point of $\mathcal F_4$ exists whose nonzero
spectrum is exactly that triple. Its support has injective restriction
of the partial trace at each of the 12 defect cuts of the graph above.

Proof: choose distinct kernel labels and a common angle
for each of the three rows so that
$\sum_j w_j e^{2i\theta_j}=0$, using the strict triangle
inequalities. The three rows are orthonormal as their labels lie in
different $L$-cosets. At each defect, the compressed identity and
the two rotated Pauli components span the three-dimensional real
diagonal subspace: the three circle points are distinct and not
antipodal. The three nonzero pair differences of kernel labels are
distinct. The local Pauli shifts on any defect cut contain $K$,
since their orthogonal complement is the one-dimensional stabilizer
kernel of the complementary cut. A Pauli with a specified pair
difference can be made to commute with the active rotation by
multiplying by the defect stabilizer if necessary. This Pauli and its
product with the active rotation detect the two real degrees of freedom
of the corresponding off-diagonal entry. Their coefficients can be
made nonzero by one common shift of all angles, avoiding finitely
many forbidden angles; the shift is a local unitary, so does not
alter injectivity. Distinct, non-antipodal circle points ensure the
required sine and cosine of the angle difference do not vanish for
the commuting rotation. Thus the compressed observables span all
Hermitian matrices on the support.

The standard support-perturbation characterization of extreme points
then applies: a positive density matrix is extreme in the affine
fixed-marginal set if and only if no nonzero Hermitian perturbation
on its support has all the prescribed reductions zero. This criterion
is prior convex geometry, not a new result here. The new content is
the exhibited support and continuous spectra.

## Main result 3 — Flat extreme ranks 2 through 16

For each integer $r=2,3,\ldots,16$, there is a four-uniform rank-$r$
projection $P_r$ with $P_r/r$ extreme in $\mathcal F_4$. In particular the
support contains no four-uniform pure state. These ranks are all
verified individually by the supplied independent exact-arithmetic
certificates.

The certificate is not a numerical tolerance test. Each row is a
graph-basis vector or a product of rotations by local Pauli operators
acting on such a vector. Integer angles are represented by roots of
unity. Graph-label supports lie in distinct cosets, and the phase
cancellation on each defect cut follows by exact cyclotomic polynomial
divisibility, not modular vanishing. To certify extremality, represent
a Pauli observation $Q=X^aZ^b$ in the graph basis. Its shift is
$b+\Gamma a$; its entry on $G_v$ is a nonzero common scalar times
$(-1)^{a\cdot v}$. The program directly expands the row coefficients
and the compressed $r$-by-$r$ matrices for all Pauli operators
supported on one of the 70 four-party cuts. Vectorization gives a
complex observation span. Reducing its cyclotomic coefficients into
a prime field with a primitive root of the required order gives full
column rank $r^2$ for each example. A nonzero minor after reduction
implies a nonzero exact complex minor. As the Pauli matrices can be
scaled to Hermitian matrices, this entails a full real Hermitian
observation span of dimension $r^2$, proving extremality.

Further results on the specified seed:

- Direct mixtures of unrotated graph-basis vectors have extreme rank
  at most 13, or at most 12 when weights are equal; both bounds are
  attained. The weighted rank-13 spectrum is $1/7$ once and $1/14$
  twelve times. The bound follows from the 12 defect sign equations
  and the trace equation, plus parity in the flat case. The constructions
  use explicitly assigned binary circulant sign matrices, verified by
  data.py and rank.cpp.
- The maximal number of nonempty disjoint anticommutation-cover
  directions from distinct single physical parties is seven (exhaustive
  finite check in graph_check.py). Consequently the same-kernel-coset
  construction has extreme rank at most $2\cdot7+1=15$ by its diagonal
  observation space dimension. Rank 15 attains this bound; rank 16
  uses two kernel cosets, so is not subject to it.
- Every example of rank 5, 6 or 7 in the supplied construction is
  uniquely determined on its support by the three specified four-party
  reductions 3457, 1256, 5678. At rank seven, any two reductions are
  insufficient since their joint diagonal observation space has dimension
  at most five. For the equal rank-three example, each defect individually
  determines the density matrix on its support; see verify.sh.

## Tensor-product consequence for specified extreme supports

Tensoring $h$ strict-triangle rank-three examples on identically labelled parties yields four-uniform extreme points of rank $3^h$ in local dimension $4^h$. Tensoring a certified rank-$r$ example, $r\in\{5,6,7\}$, with $h$ rank-three factors yields rank $r3^h$ in local dimension $4^{h+1}$.

Proof. Each reduced state is the tensor product of flat reduced states, proving uniformity. For the rank-three factors, the support-restricted marginal map on each chosen defect cut is injective and admits a linear left inverse. Apply those inverses factorwise to a hypothetical zero-marginal operator on the product support. In the rank-three-only case this directly proves it is zero. For the rank-$r$ base, using the three specified defect cuts gives the three base restricted marginal maps tensored with identity on the other support operator spaces; their joint injectivity, verified by the certificate, implies injectivity on the product by expanding in a basis of those other operator spaces. The support-perturbation criterion proves extremality. This concerns these specific supports, not arbitrary products of extreme points.

## Coverage and exclusions

Relevant prior work includes:

- Goyeneche et al., *Entanglement and quantum combinatorial designs*,
  https://doi.org/10.1103/PhysRevA.97.062326 (quantum arrays).
- Kłobus et al., arXiv:1906.01311, https://arxiv.org/abs/1906.01311
  (uniform mixed states).
- Zhang et al., arXiv:2408.15515v1,
  https://arxiv.org/html/2408.15515v1 (Example 15 includes ordinary
  rank-16 four-uniform state of eight ququarts).
- Grassl and Rötteler, *Quantum MDS Codes over Small Fields*,
  https://doi.org/10.1109/ISIT.2015.7282626 and
  https://arxiv.org/abs/1502.05267 (known quantum MDS mother codes;
  ordinary rank multiples of 4 in the eight-ququart problem, and
  ordinary existence in other stated families, are not claimed as new).
- Gupta et al., https://arxiv.org/abs/2612.03319 (68 of 70 balanced cuts
  maximally mixed in a Clifford seed, not a solution of AME(8,4)).
- General fixed-marginal extremality criterion is known; see
  Parthasarathy, Chiribella, and the spectrahedral face literature.

The demonstrated exact fixed-basis rank spectrum, continuous rank-three
extreme spectrum, verified flat extreme ranks 2–16 and scoped extremal
bounds are not equivalent to the previously known existence results.
No prior source with those same precise combined results was located in
the searches, which are not a proof of absolute priority. Do not read
the restricted bound 15 as a global bound on extreme ranks, or confuse
the single-sum condition with a double-sum QOA.

## Additional restrictions and a neighborhood of rank-seven spectra

For mixtures $\rho=\sum_i w_i|\phi_i\rangle\langle\phi_i|\in\mathcal F_4$, with positive weights and orthonormal vectors each in the specified seed graph state's local-unitary orbit, the weights are at most $1/2$, the purity is at most $1/2$, and equality of purity occurs exactly for two equal positive weights (attained by the uniform pairs above). If a weight equals $1/2$ and rank is at least three, the mixture is not extreme. In particular the feasible rank-three extreme spectra within this orbit class are precisely the positive strict triangles. Indeed each defect marginal is $P_i/128$ with rank-128 $P_i$; positivity gives $w_iP_i\le I/2$. Summing $w_i^2\le w_i/2$ proves the purity statement and equality condition. If $w_1=1/2$, all other $P_i$ at each defect lie in $\ker P_1$ and equal $I-P_1$ by rank. Each equal-weight pair $1,i$ therefore has flat defect marginals and flat other balanced marginals. The mixture is a convex combination of these different uniform pairs with coefficients $2w_i$, so is nonextreme if the rank exceeds two. Sufficiency for the strict triangles is Main result 2.

Every unit vector in the span of any three orthonormal local-unitary images of this seed is genuinely eight-partite entangled: each seed Schmidt spectrum on any nontrivial cut is flat on rank at least four, so the coefficient matrix of $\sum_i c_i\phi_i$ has operator norm at most $\sum_i|c_i|/2\le\sqrt3/2<1$. This excludes product vectors across every bipartition, and any density operator supported there is genuinely multipartite entangled, since every vector in any convex decomposition belongs to its support.

The number of different physical parties required for the disjoint anticommutation covering of the specified twelve defects is exactly three: the three given directions achieve this and the exact pattern enumeration in graph_check.py computes all cover cardinalities, with minimum three. This is a restricted graph fact.

Finally the uniform seven-entry spectrum admits a relative open neighborhood of spectra realized by extreme points in $\mathcal F_4$. Use the certified rank-seven configuration with the three rotating directions, seven distinct kernel labels and phases $\theta_{\ell j}^0=\pi\ell j/7$ ($\ell=1,2,3;\ j=0,\ldots,6$); see the certificate files. For each $\ell$, vary only the angles at rows 0 and 1. The map
$$
(w,x,y)\mapsto w_0 e^{2ix}+w_1 e^{2iy}+\sum_{j=2}^6 w_j e^{2i\theta_{\ell j}^0}
$$
vanishes at equal weights and $x=0,y=\pi\ell/7$. Its real $2\times2$ derivative in the angles has determinant $4\sin(2\pi\ell/7)/49\ne0$. The implicit function theorem gives simultaneous local continuous angle choices satisfying all three cancellation equations. Orthogonality persists because label cosets are disjoint; all balanced marginals remain flat by the cancellation formula for each active direction. The jointly injective map on Hermitian support operators to the three specified defect reductions has a nonzero $49\times49$ minor at the certified equal-weight point. Its entries are continuous in the adjusted angles; the minor stays nonzero after shrinking the neighborhood. The support perturbation criterion then proves extremality at every positive weight in that neighborhood. The nonzero spectrum is exactly the chosen weights, by orthonormality.

These are restricted results about the specified graph orbit, cover or perturbation neighborhood. The generic purity inequality from positive defect terms, Schmidt norm bound, support perturbation criterion, and inverse/implicit function theorem are known tools. Targeted searches did not locate the exact restrictions and the seven-weight neighborhood for this seed; no global purity bound or orbit classification is inferred.

## Fourier extension by product rows on added sites

Let $1\le\ell\le4$, $m_i\ge2$, $M=\prod_{i=1}^\ell m_i$, $2\le M\le208$. In local dimensions $(m_1,\ldots,m_\ell,4,\ldots,4)$ with eight ququarts there is a complete orthonormal basis with exact strength-four single-sum projection rank spectrum
$$
\{M,M+1,\ldots,M4^8-M\}\cup\{M4^8\}.
$$
Every row is a product of single-site vectors on the added sites and one three-uniform, non-four-uniform vector on the eight old sites.

**Proof.** For any orthonormal uniform strength-$k$ group $\phi_j$, $j=0,\ldots,s-1$, whose rows individually have strength $k-1$, with $M\le s$, use
$$
\eta_{a,j}=M^{-1/2}\sum_{x=0}^{M-1}e^{2\pi i x(a/M+j/s)}|x\rangle,\quad
\psi_{a,j}=\eta_{a,j}\otimes\phi_j,\quad 0\le a<M.
$$
For fixed $j$ the $\eta_{a,j}$ form an orthonormal basis; different $j$'s are orthogonal on the original systems. Writing $x$ in mixed radix $x=\sum_i x_i\prod_{t<i}m_t$ proves that $\eta_{a,j}$ is a product on the added sites. For fixed $a$, character orthogonality and $|x-y|<M\le s$ give $s^{-1}\sum_j|\eta_{a,j}\rangle\langle\eta_{a,j}|=I_M/M$. A $k$-site reduction containing no added sites is flat by uniformity of the old group; one containing any added sites has at most $k-1$ old sites, where each $\phi_j$'s reduction is the same flat state. Taking the tensor product and averaging the added-site factors proves uniformity of each group of size $s$ for fixed $a$.

Use the fixed basis of Main result 1, of size $D=4^8$. For $M=2$, partition it into two triples and 32765 pairs, covering sizes 2 and 3. For $M=3$, combine one triple and one pair into a five-block, retain one triple, and group remaining pairs into 16382 four-blocks. For $4\le M\le208$, use one block of each size from $M$ to $2M-1$, with remaining total $D-M(3M-1)/2=aM+b$, $a\ge1,0\le b<M$. Add $a-1$ blocks of size $M$ and one of size $M+b$. The count $h$ of odd block sizes is even, $h\le D/M\le16384$. Choose the basis partition from Main result 1 with $j=h/2\le10240$, obtaining $h$ triples and $(D-3h)/2$ pairs. Assemble each odd block using a triple and sufficient pairs; each even block from pairs. The counts sum to $D$, so the partition is possible. The bound on $M$ ensures $D-M(3M-1)/2\ge M$, since $M(3M+1)\le2D$ through 208.

Apply the Fourier extension to each block. All the new uniform groups partition a complete orthonormal basis, with each size $M,\dots,2M-1$ occurring at least $M$ times. The subset-sum lemma in general even fixed bases (`../general-even-fixed-bases.md`, in the complete archive) gives all the displayed ranks. In the other direction any $R$ selected rows have joint added-sites marginal of rank at most $R$ because each is a product across the added/old cut; if strength-four uniform, it must equal $I_M/M$ since $\ell\le4$. Hence $R\ge M$, and taking complements excludes the near-full ranks. ∎

Ordinary existence of uniform projections at these parameters can already follow from QMDS mother codes; the specific contribution here is the exact rank spectrum in one complete basis whose individual rows are products on the added sites and non-four-uniform on the eight old sites. The bound 208 is only the sufficient range of this block construction, not a general upper bound. This is a single-sum statement, not a double-sum QMOA existence claim.

---

<a id="result-02"></a>
## 2. General even-party fixed-basis rank spectra
Original result file: `02-qoa-qmoa-structure/general-even-fixed-bases.md`

# Exact fixed-basis rank spectra in even-party systems

Let $\mathcal F_k$ be the convex set of density operators with every $k$-site reduction flat, and call a positive-rank projection uniform when its normalization belongs to $\mathcal F_k$. All ranks in this note refer to subsets of **one specified complete orthonormal basis**; they imply single-sum projection results, not strict double-sum QMOA existence or nonexistence.

## Binary graph convention

Let $F=\mathbb F_{2^h}$, $q=2^h$, $\operatorname{tr}:F\to\mathbb F_2$. On $2k$ sites labelled $X_1,\ldots,X_k,Y_1,\ldots,Y_k$, let $[u,v]=\operatorname{tr}\sum u_i v_i$. For an $\mathbb F_2$-linear map $\mathcal A:F^k\to F^k$ with trace adjoint $\mathcal A^*$, use
$$
G_v=q^{-k}\sum_{x,y\in F^k}(-1)^{\operatorname{tr}(x^T\mathcal A y)+[v,(x,y)]}|x,y\rangle.
$$
The character basis is orthonormal. In binary coordinates this is a graph basis with a symmetric alternating adjacency operator $\Gamma(x,y)=(\mathcal A y,\mathcal A^*x)$. A Pauli $X^aZ^b$ translates its label by $b+\Gamma a$, up to scalar phases. For a cut $T$, the supported graph stabilizers are indexed by $a$ supported in $T$ with $\Gamma a$ also supported there. The graph-state projector expansion is the average of its commuting stabilizers, with signs $(-1)^{[v,a]}$. Partial trace retains only supported stabilizers and gives $q^{-|T|}$ times their sum. This follows by character orthogonality or directly by expanding the graph amplitudes. In particular a balanced cut of binary cross rank $kh$ is flat, and rank $kh-1$ has precisely a one-dimensional supported kernel and marginal $q^{-k}(I\pm D_T)$ with $D_T$ a nonidentity Hermitian Pauli.

## Theorem 1. Superregular parent matrix

Suppose $k\ge2,h\ge2$, and a $k\times k$ matrix $A$ over $F$ has every nonempty square submatrix invertible. There is a complete orthonormal basis of $D=q^{2k}$ vectors, all local-unitary images of one graph state, each $(k-1)$-uniform but not $k$-uniform, with uniform projection rank spectrum
$$
\{2,3,\ldots,D-2\}\cup\{D\}.
$$
Moreover every positive probability triple with maximum strictly below $1/2$ is the nonzero spectrum of a $k$-uniform extreme point, whose restriction of any defect-cut partial trace to its support operator space is injective. In mixtures of orthonormal local-unitary images of this graph state the rank-three extremal spectra are exactly these triples; its constructed rank-three support consists entirely of genuinely $2k$-partite entangled unit vectors.

**Proof.** Choose $\alpha,\beta\ne0$ with $\operatorname{tr}(\alpha\beta (A^{-1})_{11})=1$, possible by the nonzero cofactor and nondegenerate field trace. Use $\mathcal A y=Ay+\alpha e_1\operatorname{tr}(\beta y_1)$.

At any balanced cut, the cross operator of the unperturbed form is a direct sum of the two complementary square blocks of $A$ (one transposed); hence full rank by hypothesis. The perturbation crosses the cut only when $X_1,Y_1$ separate, then changes rank by at most one. The cut $X|Y$ is defective: $\mathcal A^*(\beta A^{-T}e_1)=0$, nonzero by invertibility and choice of trace. A defect containing $X_1$ but not $Y_1$ has unique nonzero supported kernel $a_T=(x,0)$. Its equation on the crossed $Y$ coordinates, with the unperturbed submatrix invertible, implies $\operatorname{tr}(\alpha x_1)=1$ and $\sum_i A_{i1}x_i=\beta$. Symmetrically the other defect type has $a_T=(0,y)$, $\operatorname{tr}(\beta y_1)=1$, $\sum_j A_{1j}y_j=\alpha$. Both types occur by complementary whole-half cuts. Every set of at most $k-1$ sites extends to a balanced cut not separating $X_1,Y_1$ (include both if either is present; otherwise choose neither), so every row is $(k-1)$-uniform and not $k$-uniform.

Let $s_X=(\alpha e_1,0), s_Y=(0,\beta e_1)$, $L=\langle s_X,s_Y\rangle_{\mathbb F_2}$, and $K=\{v:[v,a_T]=0\ \forall\text{ defects}\}$. The two defect types have pairings $(1,0)$ and $(0,1)$, so $L\cap K=0$. Moreover $K$ contains $(\mu A_{\cdot1},0)$ for $\operatorname{tr}(\mu\beta)=0$ and $(0,\nu A_{1\cdot}^T)$ for $\operatorname{tr}(\nu\alpha)=0$. Thus $\dim_{\mathbb F_2}K\ge2(h-1)\ge2$.

Let $R_X=Z^{s_X},R_Y=Z^{s_Y}$ be the local phase Paulis and $V(\theta)=e^{i\theta R_X}e^{i\theta R_Y}$, $t=s_X+s_Y$. Each rotation preserves each span of a graph-label $L$-coset. At defect $T$, exactly the rotation $R_T$ on the special site in $T$ anticommutes with $D_T$; the other acts outside. For a rotated row the marginal is
$$
q^{-k}\big(I+(-1)^{[v,a_T]}(\cos2\theta\,D_T+\sin2\theta\,iR_TD_T)\big).
$$
All nondefective cuts remain flat. Labels $v,v+t$ at the same angle cancel. Distinct labels in one $K$-coset at angles $0,\pi/3,2\pi/3$ also cancel. Partition $K$ into triples and at most two leftover singleton labels. In each coset of $K\oplus L$ assign the associated single angle to each entire $L$-coset. This yields a complete orthonormal basis: within a rotation coset use a common unitary, and distinct coset spans are orthogonal. For each triple of labels, the two pairs of $L/\langle t\rangle$ yield two six-blocks, each partitionable into three cancelling pairs or two cancelling triples. Each singleton leaves two cancelling pairs. There is at least one six-block because $|K|\ge4$. Selecting pairs gives every even rank; selecting one triple and pairs outside its six-block gives all odd ranks $3,\ldots,D-3$. No individual row is $k$-uniform, and the complement of a uniform projection is uniform when nonzero, so ranks $1,D-1$ are excluded in this basis.

For a strict triangle of positive weights $w_i$, choose $\theta_i$ with $\sum_i w_i e^{2i\theta_i}=0$; the circle points are distinct and not antipodal. Use labels $u_0=0,u_1,u_2$ with $u_1,u_2$ independent in $K$. Their rotations form orthonormal $\phi_i$ with the given $k$-uniform weighted mixture. To prove injectivity on any defect $T$, the attainable Pauli shifts from observables on $T$ form the space $W_T=\{b+\Gamma a:a,b\text{ supported in }T\}$. Its trace orthogonal complement is exactly the supported stabilizer-index space on $T^c$ (test $b$, then $a$, using self-adjointness), which is spanned by $a_{T^c}$. Hence $K\subset W_T$. Compressed $I,D_T,iR_TD_T$ have no off-diagonal entries by disjoint $L$-cosets; they span all real diagonal matrices because the three phase points are noncollinear. For a pair $i<j$, its difference $d=u_i+u_j\in K$ is unique among the three pairs. Pick a Hermitian Pauli $Q$ supported on $T$ translating by $d$; multiplying by $D_T$ and a suitable scalar phase if necessary makes it commute with $R_T$ without changing the shift. It commutes with the other rotation by disjoint support. With $\delta=\theta_j-\theta_i$, $\gamma=\langle G_{u_i}|Q|G_{u_j}\rangle$, $|\gamma|=1$, the compressed $Q,QR_T$ on this pair have entries $\gamma\cos^2\delta,\ i\gamma\sin\delta\cos\delta$, respectively, by expanding the two commuting rotations and using $L\cap K=0$. Their only possible nonzero entries are this pair and its conjugate, since shifts modulo $L$ distinguish all three pairs. Their ratio is nonzero imaginary, so both real off-diagonal dimensions are detected. Together the compressed observables span all Hermitian matrices on the three-dimensional support. The partial trace is injective there; the standard support perturbation criterion proves extremality and excludes a uniform pure state in this support.

All local-unitary images of the seed have defect marginals $2P_i/q^k$ for rank-$q^k/2$ projections. Positivity of the uniform mixture forces each weight $\le1/2$. If one weight is $1/2$, every other defect projection equals its complement (positive summands are supported on that complement and have the same rank). On nondefective cuts all rows are flat. Therefore the original mixture is a mixture of uniform equal-weight pairs containing that row, and for at least three positive weights it is nonextreme. This proves necessity for rank three. Finally, on every nontrivial cut the seed has flat nonzero Schmidt coefficients with Schmidt rank at least $q$ (small side size $<k$ is flat; balanced cuts have rank $\ge q^k/2$). Any unit vector $\sum c_i\phi_i$ on the rank-three support has coefficient operator norm $\le\sum|c_i|/\sqrt q\le\sqrt{3/q}<1$, so is entangled across every cut. ∎

The hypotheses apply when $q\ge2k$, using a Cauchy matrix on two disjoint $k$-sets. They also apply to $(k,q)=(3,4)$ using rows $(1,1,1),(1,\omega,\omega^2),(1,\omega^2,\omega)$, with $\omega^2+\omega+1=0$; any pair of rows have distinct coordinatewise ratios, and determinant is 1 by elementary row elimination. Ordinary uniform-state existence at the parent parameters is known from MDS codes; the additional content is the exact rank spectrum with every basis row non-$k$-uniform and the extremal spectra for the perturbed graph.

## Theorem 2. Shared infinity-point construction

Suppose $q=2^h\ge8$ and $2k=q+2$. There is a complete orthonormal basis of $D_0=q^{2k}$ vectors, all local-unitary images of the same $(k-1)$-uniform but not $k$-uniform graph state, whose uniform projection rank spectrum is exactly
$$
\{q,q+1,\ldots,D_0-q\}\cup\{D_0\}.
$$

**Proof of graph properties.** Select a binary hyperplane $H\subset F$ and $t\notin H$; let $P=(H\setminus\{0\})\cup\{t\}$, $Q=F\setminus P$. Each has $k-1$ elements. Index the $X$ sites by $\{\infty\}\cup P$ and $Y$ by $\{\infty\}\cup Q$. Set
$$
(\mathcal A y)_\infty=y_\infty^2+\sum_{b\in Q} y_b,\qquad
(\mathcal A y)_a=y_\infty+\sum_{b\in Q}\frac{y_b}{a+b}.
$$
This is binary-linear, with the adjoint of squaring equal to $x\mapsto x^{q/2}$. Each balanced cross cut decomposes into two complementary square blocks (one transposed with trace adjoints). Blocks containing no infinity coordinate are Cauchy and invertible; a block with just one infinity coordinate has a border of ones and is invertible: a row relation would give a rational function $c_0+\sum_{a\in I}c_a/(w+a)$ vanishing on $|I|+1$ distinct column points, forcing its numerator of degree at most $|I|$ to vanish identically. The column case follows by transposition. For a block containing both infinity coordinates let $I,J$ be its equally sized finite row and column sets. Eliminate the invertible Cauchy block $C_{I,J}$; the remaining kernel equation is $u^2+cu=0$, where $c=\mathbf1^TC_{I,J}^{-1}\mathbf1=\sum_{a\in I}a+\sum_{b\in J}b$, taking $c=0$ for empty sets. Indeed if $Cz=\mathbf1$, then $1+\sum_{b\in J}z_b/(w+b)=\prod_{a\in I}(w+a)/\prod_{b\in J}(w+b)$ by matching roots and leading coefficient; compare $w^{-1}$ terms. The adjoint Schur operator is $u^{q/2}+cu$, with nonzero kernel element $c^{-2}$ for $c\ne0$. Each defect therefore has rank deficiency one, separates the two infinity sites, and its supported kernel is confined to the half of the contained infinity site. The nonzero infinity component traverses all $F^\times$ for either type: given $c\ne0$, $P+c\ne P$ (if $c\in H$ the unique outside element changes; otherwise the unequal counts in the two cosets exchange). Hence some $a\in P,b=a+c\in Q$ can be used as $I=\{a\},J=\{b\}$, with Schur parameter $c$; $c\mapsto c^{-2}$ is a permutation. Every at-most-$(k-1)$-site set extends to a balanced cut not separating the two infinity sites, proving the claimed row uniformity; some defect exists as above.

Let $L$ be the labels supported only at the two infinity sites, and let $K$ consist of the labels
$$
((\mu^2,(\mu)_{a\in P}),(\nu^{q/2},(\nu)_{b\in Q})),\qquad \mu,\nu\in F.
$$
Each has size $q^2$ and $K\cap L=0$. For a defect containing $X_\infty$, its kernel $(x,0)$ satisfies $\sum_a x_a=x_\infty^{q/2}$, including the zero coordinates outside the cut. Thus $\operatorname{tr}(\mu^2x_\infty+\mu\sum_a x_a)=0$. For the other type the equation is $\sum_b y_b=y_\infty^2$, with the analogous trace identity. Hence $K$ is orthogonal to all defect kernels.

**Construction and completeness of ranks.** For each coset of $K\oplus L$, partition $K$ into sets of sizes between $q$ and $2q-1$, ensuring every size occurs at least once among all partitions. This is possible: for each $s=q+1,\dots,2q-1$ use a distinct coset and two sets of sizes $s,3q-s$ plus $q-3$ sets of size $q$; other cosets use $q$ sets of size $q$. There are $q^{2k-4}>q-1$ cosets. Index all such sets by $g=0,\dots,G-1$, with representative $v_g$, size $s_g$, elements $u_{g,j}$. Choose any bijection $\iota:F\to\{0,\dots,q-1\}$, a prime $N>2q+1+(G-1)(q-1)$, $\zeta=e^{2\pi i/N}$, $\omega_s=e^{2\pi i/s}$. On each infinity site put $U_{g,j}|x\rangle=\zeta^{g\iota(x)}\omega_{s_g}^{j\iota(x)}|x\rangle$. Define the rows by applying this unitary on both infinity sites to $G_{v_g+u_{g,j}+l}$ for $l\in L$. Diagonal local matrices are linear combinations of phase Paulis on these sites, preserving $L$-coset spans; for each $(g,j)$ the same unitary gives an orthonormal basis on its span. Distinct such spans are orthogonal and exhaust all labels.

Fix $g,l$ and vary $j$. At a defect, the label sign is fixed (since $K$ is orthogonal to all defects), and the nonidentity Pauli term at the contained infinity site is a translation by $a\ne0$ (a scalar phase multiplying such a translation would also suffice). Each local matrix element $|x+a\rangle\langle x|$ acquires $\zeta^{g\Delta}\omega_{s_g}^{j\Delta}$, $\Delta=\iota(x+a)-\iota(x)$, with $0<|\Delta|\le q-1<s_g$. Its sum over $j$ is zero. Thus these $s_g$-row groups are uniform. They partition the full basis, with at least $q^2$ groups of each size $s\in[q,2q-1]$.

For the required subset sums, the following elementary fact suffices: given a multiset $b_1\le\cdots\le b_m$ of integers from $M,\ldots,2M-1$, each occurring at least twice, with total $W$, its nonempty subset sums are exactly $[M,W-M]\cap\mathbb Z$ and $W$. For a fixed cardinality $j$, increasing ordered indices one at a time from the first $j$ to the last $j$ changes the sum by at most one, so all sums from $L_j=\sum_{i\le j}b_i$ to $U_j=\sum_{i>m-j}b_i$ occur. Define $g_j=U_j-L_{j+1}+1$, $1\le j\le m-2$. Then $g_1=0$, $g_{m-1-j}=g_j$, and $g_{j+1}-g_j=b_{m-j}-b_{j+2}\ge0$ up to the middle. Hence no gaps between consecutive intervals. A proper nonempty subset and complement each have weight at least $M$, giving the converse. Apply $M=q$.

**Exclusion of smaller ranks in this basis.** Suppose a subset of $1\le R<q$ rows has flat balanced reductions. At a defect with infinity shift $a\ne0$, for each $x$ the off-diagonal matrix element vanishes, giving $\sum_{g} b_g(x,a)\zeta^{g\Delta}=0$, with coefficients in $E=\mathbb Q(e^{2\pi i/M_0})$, $M_0=\operatorname{lcm}(q,\ldots,2q-1)$: the coefficients are finite sums of signed $\omega_{s_g}^{j\Delta}$. For fixed $x,a$, multiply by a power of $\zeta$ to make exponents nonnegative. The resulting polynomial has degree at most $(G-1)(q-1)<N-1$. Since $N$ is prime and coprime to $M_0$, $[E(\zeta):E]=N-1$ by the cyclotomic degree formula. Thus the polynomial is identically zero and its distinct exponent coefficients vanish separately. Every selected group must cancel separately at all defect elements.

Choose one nonempty group with $r_g\le R$ selected rows. Use the defects containing $X_\infty$. After extracting the common label sign from $v_g$ and the fixed nonzero matrix element on other sites, the varying sign is $(-1)^{\operatorname{tr}(l_X a)}$. Consequently for the diagonal local unitaries $V_i=Z^{l_X}U_{g,j}$ associated with each selected row, we have $\sum_i V_i X^a V_i^\dagger=0$ for every $a\ne0$, since all such shifts occur as defects. Since $q^{-1}\sum_{a\in F} X^a=|+\rangle\langle+|$, the uniform-superposition projector, averaging its conjugates gives $r_g^{-1}\sum_i V_i|+\rangle\langle+| V_i^\dagger=I_q/q$. The left rank is at most $r_g<q$, contradiction. The complement rules out the corresponding near-full ranks. ∎

Examples include $(2k,q)=(10,8),(18,16),(34,32)$. No global rank lower bound is asserted. In particular this is not an AME existence claim at the endpoint $2k=q+2$.

**Coverage:** standard graph-code and stabilizer descriptions, Cauchy/MDS constructions, graph-state cut ranks, and support perturbation extremality are prior work: Schlingemann–Werner [Phys. Rev. A 65, 012308](https://doi.org/10.1103/PhysRevA.65.012308); Grassl–Rötteler [arXiv:1502.05267](https://arxiv.org/abs/1502.05267); Goyeneche et al. [Phys. Rev. A 97, 062326](https://doi.org/10.1103/PhysRevA.97.062326); Kłobus et al. [arXiv:1906.01311](https://arxiv.org/abs/1906.01311). Searches on fixed-basis rank spectra, nonuniform rows and extreme uniform mixed states did not locate the precise perturbed-superregular or shared-infinity fixed-basis rank spectra above. The claimed candidate contributions are these exact restrictions and the explicit extreme support construction, not ordinary QOA parameters already implied by an AME basis or any strict double-sum existence theorem.

---

<a id="result-03"></a>
## 3. Seven-qubit three-uniform projection ranks
Original result file: `02-qoa-qmoa-structure/seven-qubit-rank-spectrum.md`

# R2. Complete flat rank spectrum for three-uniform seven-qubit mixed states

Let $P$ be a nonzero orthogonal projection on seven qubits. Require $\operatorname{Tr}_{T^c}P=rI_8/8$ for every triple, where $r=\operatorname{rank}P$. Such a projection exists exactly for $r\in\{2,3,\ldots,126\}\cup\{128\}$. Its range admits an orthonormal basis of genuinely seven-party entangled pure states.

On six qubits take the wheel graph with five cyclic vertices and a central vertex. Its graph-state basis $e_z=2^{-3}\sum_{x\in\mathbb F_2^6}(-1)^{\sum_{ij\in E}x_ix_j+z\cdot x}|x\rangle$ has 64 orthonormal members, each three-uniform. Every 3|3 crossing adjacency matrix has rank 3 over $\mathbb F_2$: place the center on one side; the other two chosen cycle vertices are either adjacent or nonadjacent. The two representative matrices are `[[1,1,1],[0,0,1],[1,0,0]]` and `[[1,1,1],[1,0,1],[1,1,0]]`. Orthogonality of binary characters proves flat marginals. The verification program also checks all 20 ordered choices of a side.

For $2\le r\le126$ take $s=\min(r,128-r)$ and $t=(r-s)/2$. Then $2\le s\le64$, $s+t\le64$. Number the six-qubit basis $e_0,\dots,e_{63}$ and put $u_j=(|0\rangle+e^{2\pi i j/s}|1\rangle)/\sqrt2$. Since $\sum_{j=0}^{s-1}|u_j\rangle\langle u_j|=sI_2/2$, the following is a rank-$r$ projection:

$$P=\sum_{j<s}|u_j\rangle\langle u_j|\otimes|e_j\rangle\langle e_j|+\sum_{s\le j<s+t} I_2\otimes|e_j\rangle\langle e_j|.$$

The triple reductions not including the new qubit are $rI_8/8$ by the six-qubit property; those including it are $(s/2+t)I_2\otimes I_4/4=rI_8/8$.

For genuine entanglement choose the block basis $v_j$ of this range starting with $u_0\otimes e_0,u_1\otimes e_1$, followed by the remaining one-dimensional blocks and standard basis of the two-dimensional blocks. The Fourier change of basis $\phi_\ell(z)=r^{-1/2}\sum_{j=0}^{r-1}z^j e^{2\pi i\ell j/r}v_j$, $|z|=1$, preserves the projection. The first two graph labels yield independent qubit vectors on the isolated-qubit cut. For each cut splitting the six original qubits, $v_0$ has a nonzero two-by-two minor in its flattening. The corresponding minor of $\sqrt r\phi_\ell(z)$ is a nonzero polynomial in $z$ of degree at most $2(r-1)$, because its constant term is that minor of $v_0$. Avoiding the finite union of roots gives genuine multipartite entanglement simultaneously. One explicit choice is $z=e^{2\pi i/257}$: coefficients lie in $\mathbb Q(\zeta_{\mathrm{lcm}(8,s,r)})$, and the extension degree of $\zeta_{257}$ is 256, greater than the polynomial degree. For $r=128$ the full GHZ basis works. Rank 1 is impossible by Huber–Gühne–Siewert; rank 127 would give a rank-1 solution by complementing $P$. Rank above 128 is impossible.

This is a flat mixed-state / single-sum result, not a double-sum QOA: orthogonality would make the normalized coherent row sum a three-uniform seven-qubit pure state, which does not exist.

## Literature comparison (2026-12-22)

Huber, Gühne, Siewert, [PRL 118, 200502 (2017)](https://doi.org/10.1103/PhysRevLett.118.200502), pure-state impossibility; Kłobus et al., [k-uniform mixed states](https://arxiv.org/abs/1906.01311), §V.K, known rank-two construction.

The rank-two construction in Kłobus et al., Eq. (28), has six independent commuting generators whose nonidentity products have weight four or six. Each of the 64 orthogonal joint sign projectors has rank 2 and triple marginal I₈/4. Taking sums of t sign sectors yields rank 2t with triple marginals 2t I₈/8. Thus all even ranks are public-derived (not separately enumerated in the paper). Odd-rank existence from 3 to 125 and the resulting complete classification, with the GME-row construction, are candidates within the searched sources. This is not a new seven-qubit AME nonexistence theorem.

---

<a id="result-04"></a>
## 4. Complement-shadow and minimum-support restrictions
Original result file: `02-qoa-qmoa-structure/necessary-conditions.md`

# Complement-projection and support constraints

## Complement-projection shadow inequality

If a two-uniform pure state exists on dimensions $(a,b,q,q,q)$, $2\le a\le b\le q<ab$, then
$$(a-1)(b-1)(q-1)+1 (`ab-q`, in the complete archive)\ge ab.$$

**Proof.** The reduction on the first three parties equals $P/q^2$, $P$ a rank-$q^2$ projection by flatness of the complementary two $q$-parties. Let $\sigma=(I-P)/(q(ab-q))$. All its marginals of sizes one and two are flat because those of both $I/(abq)$ and $P/q^2$ are flat. Its purity is $1/[q(ab-q)]$. On two copies let $F_i$ swap the copies of party $i$. The commuting operators $I-F_i$ are positive semidefinite; the product is positive. Taking its trace against $\sigma\otimes\sigma$ and using the swap identity yields
$$0\le 1-1/a-1/b-1/q+1/(ab)+1/(aq)+1/(bq)-1/[q(ab-q)].$$
Multiplication by $abq(ab-q)$ gives the asserted inequality. ∎
This is a complement-projection application of known shadow inequalities, not a claim that the shadow inequality itself is new.

## Support constraints for one heterogeneous factor

For a $k$-uniform pure state on $(m,q^{2k})$ ($m,q\ge2,k\ge2$) its nonzero support size $S$ in any product basis satisfies
$$S\ge\max(q^k,mq^{k-1}).$$
If all its nonzero magnitudes are equal, $\operatorname{lcm}(q^k,mq^{k-1})\mid S$. If equality holds in the lower bound, then $m\mid q$ for $m\le q$, and $q\mid m$ for $m\ge q$. In the latter case, if $k\ge3$, necessarily $q\ge k+2$.

**Proof.** Every pattern on any $k$ coordinates must have positive total probability. The largest marginal alphabet thus gives the lower bound. If all terms are equal, the number of words per marginal pattern must be an integer, giving divisibility. When the lower bound is attained each fiber of a largest marginal has one word and all nonzero squared amplitudes must coincide. Apply the divisibility to that value of $S$. When $m\ge q$ and $S=mq^{k-1}$, fix the first symbol. The remaining $q^{k-1}$ rows have every $(k-1)$-coordinate pattern exactly once. Fix $k-3$ further coordinates, leaving $q^2$ rows and $k+3$ data columns of strength two. Their constants and centered contrasts give $1+(k+3)(q-1)\le q^2$, hence $q\ge k+2$. ∎

For the classical irredundant mixed OA on the same dimensions, deletion of any $k$ columns must leave distinct rows; strength $k$ gives divisibility. Thus its row count $R$ satisfies $mq^k/\gcd(m,q)\mid R$ and $R\le\min(mq^k,q^{k+1})$. This is the elementary OA restriction, included only to distinguish the model.

**Coverage:** elementary support counting, Rao bounds and shadow positivity are prior tools. The specialized complement and minimum-support constraints are retained as restricted corollaries; no general nonexistence claim beyond their precise assumptions, and no affirmative QMOA result.

## Binary data sites with one heterogeneous factor

For $k\ge3$, no $k$-uniform pure state exists on $(m,2^{2k})$ for $m\ge2$. The new candidate within this statement is the explicit exclusion of the heterogeneous $m=3$ case; the homogeneous and QMDS endpoints are established or direct bounds.

**Proof.** A Schmidt cut of the first and $k-1$ binary sites gives $m\le4$. For $m=2$ use the established nonexistence of AME states of at least seven qubits (Huber–Gühne–Siewert, Phys. Rev. Lett. 118, 200502). For $k\ge4$, take a Schmidt cut with $k-2$ sites including the first, giving a code space of dimension $m2^{k-3}$ on $k+3$ complementary qubits. Flat marginals on the retained and any two of the complementary sites imply every traceless Pauli of weight at most two has zero compression to the code. Thus the images under identity and the $3(k+3)$ one-qubit Paulis are orthogonal, yielding $m(1+3(k+3))\le64$. For $m\ge3,k\ge4$ this fails. This is the ordinary pure quantum Hamming bound in this cut.

At $k=3$, let $\rho$ be the six-qubit marginal. For any $j\le3$, all reductions have purity $2^{-j}$; for $4\le j\le6$ their purity is $1/(m2^{6-j})$ by Schmidt equality with the complementary flat marginal. Write $A_i=\sum_{\mathrm{wt}(P)=i}(\operatorname{Tr}\rho P)^2$ over Hermitian Pauli tensors. Then $A_0=1,A_1=A_2=A_3=0$, and
$$\sum_{|J|=j}2^j\operatorname{Tr}\rho_J^2=\sum_{i=0}^j \binom{6-i}{j-i}A_i$$
by Pauli orthogonality and counting supersets. Substituting $j=4,5,6$ gives $A_4=15(4/m-1)$, $A_5=24-24/m$, $A_6=28/m-10<0$ for $m=3,4$, contradicting nonnegativity. ∎

The homogeneous exclusion and the $m=4$ endpoint follow from known AME and QMDS theory (Huber–Grassl, Quantum 4, 284 (2020)). The $m=3$ application is recorded as a restricted consequence; standard Hamming and Pauli weight enumerator tools are not re-claimed.

---

<a id="result-05"></a>
## 5. GHZ-orbit exact restricted minima
Original result file: `02-qoa-qmoa-structure/ghz-orbit-row-bounds.md`

# GHZ-orbit row bounds and exact restricted minima

Let $N\ge3$, $d\ge2$, and let each of $r$ normalized rows be locally unitarily equivalent to $d^{-1/2}\sum_{u=0}^{d-1}|u\rangle^{\otimes N}$. Assume the sum of their two-party reductions is $r I_{d^2}/d^2$ on every pair. No common local bases or row orthogonality are assumed for the lower bounds.

## Theorem 1

Always $r\ge N$ and $r\ge d$. If $r=N$, every position uses the same orthonormal basis (up to phases and permutations) across all rows, and $d\mid r$. If $d\ge3$ and $d\nmid r$, then
$$r(d-1)\ge N(d+1)-2.$$
If $d=2$, the lower bound is $N$ for $4\mid r$, $2N-2$ for $r\equiv2\pmod4$, and $2N-1$ for odd $r$.

**Proof.** Write the row as $d^{-1/2}\sum_u e^{i\theta_{au}}\bigotimes_j |v_{au}^{(j)}\rangle$ and let $P_{au}^{(j)}$ be the local basis projectors. Tracing out the nonempty complement of a pair gives
$$\sum_{a,u}P_{au}^{(i)}\otimes P_{au}^{(j)}=(r/d)I.$$
On the real space $E$ of functions on $(a,u)$ with each row sum zero, of dimension $r(d-1)$, take $W_j=\{(\operatorname{Tr}(AP_{au}^{(j)}))_{au}:A=A^*,\operatorname{Tr}A=0\}$. The preceding identity makes these spaces mutually orthogonal. Their dimensions $m_j$ are at least $d-1$ by restricting to one basis, hence $\sum m_j\le r(d-1)$. The full real span of the local projectors has dimension $m_j+1$, since the trace direction gives the constant function. The rank of each pair reduction is $d$, so $d^2\le rd$. At $r=N$, each span has dimension $d$ and is therefore the diagonal algebra in the first row's basis. All projectors belong to that basis and the displayed pair identity is integral in it, so $d\mid r$.

Suppose one position's projector span has dimension at most $d+1$. Its off-diagonal parts in the first basis span at most one real dimension. If nonzero, let $vv^*$ have nonzero off-diagonal part. If $v$ has at least three nonzero coordinates, any other projector $ww^*$ with nonzero off-diagonal part is proportional to it off the diagonal. On the support of $v$ this implies $(w_i/v_i)\overline{(w_j/v_j)}=c\ne0$ for all $i\ne j$, hence all ratios are equal and $w$ is proportional to $v$ (coordinates outside the support vanish). Thus the orthogonal basis containing $v$ can only contain other vectors supported on single coordinates outside its support, too few. Consequently $v$ has support of size two and all off-diagonal parts lie on that pair. All bases share the other $d-2$ coordinate projectors. For $d\ge3$, if two positions have $m_j\le d$, use a shared projector at each position in the pair identity; the left hand side is an integer and the right hand side is $r/d$. If $d\nmid r$, at most one such position exists, and the dimension sum gives the asserted inequality.

For $d=2$ use Bloch unit vectors $n_{aj}\in\mathbb R^3$: the pair equation is $B_i^tB_j=0$, where $B_j$ has rows $n_{aj}^t$. A rank-one $B_j$ has column space generated by a sign vector. Two sign vectors cannot be orthogonal in odd length. Three orthogonal sign vectors require length divisible by four: multiply all vectors by the first entrywise, then the counts of the four sign pairs of the other two equal $r/4$. Thus at most one rank-one space for odd $r$, and at most two for $r\equiv2\pmod4$. Summing the ranks gives the claimed bounds. ∎

## Theorem 2 — restricted exact minima for flat orthogonal row families

For five parties and $d=2,3,4$, the respective smallest numbers of GHZ-orbit rows satisfying the single-sum strength-two condition are $8,6,8$, even with orthogonality required. For prime-power $d\ge5$, and products of prime powers each at least five, the minimum is $d$. For seven qubits the smallest number for strength three is eight, with orthogonality. The residue bounds for seven qubits are $r\ge13$ for odd $r$ and $r\ge12$ for $r\equiv2\pmod4$.

**Proof.** All lower bounds follow from Theorem 1: at $d=2,3,4$ substitute $N=5$, and at $d=2,N=7$ use the residue bounds. For equality, use rows $d^{-1/2}\sum_{t\in G}|v_a+t\mathbf1\rangle$ for an abelian group $G$ of size $d$. Distinct shift-orbit representatives give orthogonal rows; the two-party condition holds precisely when every column difference is uniformly distributed. This follows because each tuple on a pair occurs once for each matching row difference, with weight $1/d$.

For $d=2$, take all $a,b,c\in\mathbb F_2$ and $v=(0,a+c,a,b,c)$. For $d=3$, use the first five columns of the matrix
```
000000
001122
010221
012012
022101
021210
```
over $\mathbb F_3$. For $d=4$ take the matrix over the two-bit additive group (addition XOR)
```
00000
01230
02023
03213
00332
01102
02311
03121
```
Every pair difference is balanced and the rows are distinct with first entry zero; these finite assertions are verified by direct counting (see verification script). For $d\ge5$ a prime power choose five distinct field elements $\lambda_j$ and $v_{a,j}=a\lambda_j$; the same assertions follow from invertible nonzero differences. Tensor products at each physical site preserve the GHZ orbit and the pair conditions for products of such prime powers.

For seven qubits use $v=(0,a,b,c,a+b,a+c,b+c)$ for all binary triples. Differences of distinct column functions are nonzero linear functionals, so the pair condition holds. For a binary GHZ row, every three-party reduction has only the identity and two-site terms in its Pauli expansion (it is the uniform mixture of a bit string and its complement); thus summing the pair conditions suffices for the triple condition. All eight rows are orthogonal. ∎

## Scope and prior work

Goyeneche et al., *Entanglement and quantum combinatorial designs*, Phys. Rev. A 97, 062326 (2018), https://doi.org/10.1103/PhysRevA.97.062326, develops QOA and GHZ-based constructions; difference matrices, generalized Hadamard matrices and OA evaluation constructions are classical. The specific achievement is the lower bound for **arbitrary independently rotated GHZ local bases**, especially the nondivisibility refinement, and the resulting restricted optima. Targeted searches for GHZ row minima and local-unitary QOA bounds on 2026-12-23 did not locate the same lower bound. This is not a new existence claim for ordinary AME or for double-sum QOA. The coherent-sum constructions from the source are reserved for the independent existence repository.

---

<a id="result-06"></a>
## 6. Saturation of the row-rank bound
Original result file: `02-qoa-qmoa-structure/row-rank-saturation.md`

# Rigidity at saturation of the single-sum row rank bound

On $N$ parties of dimension $d$, let $\phi_1,\ldots,\phi_r$ be unit vectors, and suppose for every $k$-site set $T$ that
$$\sum_a \rho_{a,T}=r I_{d^k}/d^k,\qquad \rho_{a,T}=\operatorname{Tr}_{T^c}|\phi_a\rangle\langle\phi_a|.$$
If $\operatorname{rank}\rho_{a,T}\le R$ and $rR=d^k$, then $\rho_{a,T}=\Pi_{a,T}/R$ with pairwise orthogonal rank-$R$ projections summing to $I$. The rows are automatically orthogonal. Moreover the normalized row sum is $k$-uniform if and only if every individual cross reduction $Y_{ab,T}=\operatorname{Tr}_{T^c}|\phi_a\rangle\langle\phi_b|$ is zero for $a\ne b$. Thus if the coherent sum is uniform, any independent row phases preserve it.

**Proof.** Rank subadditivity forces equality of all the individual ranks with $R$. Factor $\rho_{a,T}=X_aX_a^*$ with $X_a$ a $d^k\times R$ matrix. Concatenation gives a square matrix $X$ satisfying $XX^*=I/R$; hence $\sqrt R X$ is unitary. Its column blocks give the mutually orthogonal projections. Each row vector lies in the tensor extension of its marginal support, proving row orthogonality and $Y_{ab,T}=\Pi_{a,T}Y_{ab,T}\Pi_{b,T}$. Uniformity of the coherent sum is equivalent to $\sum_{a\ne b}Y_{ab,T}=0$. Multiplication on both sides by the two specified projections isolates an individual term. The converse and invariance under phase multiplication follow directly. ∎

The general rank inequality $d^k\le\sum_a\operatorname{rank}\rho_{a,T}$ also holds under coherent-sum uniformity alone, by applying matrix rank subadditivity to the flattenings. This elementary inequality is not a separate novelty claim. The saturation result does not extend to general non-minimal row decompositions.

**Coverage.** Related to the standard orthogonal-support equality in a rank-saturating Parseval frame and the pure Knill–Laflamme cross-reduction criterion, https://doi.org/10.1103/PhysRevA.55.900. The joint saturation/coherent-sum equivalence is a restricted structural candidate, not a new error-correction criterion or an existence conclusion.

---

<a id="result-07"></a>
## 7. Fixed evaluation basis ranks
Original result file: `02-qoa-qmoa-structure/fixed-evaluation-rank.md`

# Fixed nested evaluation basis: row-rank and row-count restriction

Let $q$ be a prime power, $q\ge 2k+1$, and $1\le s\le k$. Take $2k+1$ distinct field points. Partition all evaluations of polynomials of degree at most $k$ into cosets of the evaluation subspace of polynomials of degree below $s$; take the character basis of each coset, with uniform coefficient magnitudes. These rows are orthonormal (distinct cosets disjoint; characters orthogonal).

**Theorem.** Each row has, on every set of $j\le k$ sites, a flat marginal of rank $q^{\min(j,s)}$. Among subsets of this fixed basis with uniform mean $k$-marginals the row count is divisible by $q^{k-s}$, and the minimum is exactly $q^{k-s}$.

**Proof.** The complement has at least $k+1$ evaluation points, so distinct polynomials cannot agree there; all retained marginals are diagonal. On $j$ sites the low-degree coefficients project with rank $\min(j,s)$ by Vandermonde independence; fibers are equal, establishing the flat marginal. Each diagonal entry on $k$ sites for a row is either zero or $q^{-s}$. Hence $r q^{-k}$ must be an integer multiple of $q^{-s}$, forcing divisibility. Attainment: take the leading degree-$k$ coefficient fixed and vary every intermediate coefficient of degrees $s,\ldots,k-1$, with one fixed character per coset. Union of their supports gives the evaluation code of all degree-below-$k$ polynomials plus a fixed shift; every $k$-site tuple occurs once. Thus the mean marginal is exactly flat, with $q^{k-s}$ rows. ∎

The bound is for this fixed basis, not an arbitrary basis, and uses only the single-sum condition. MDS evaluation and character bases are standard; the precise fixed-basis row restriction accompanies the other fixed-basis spectra in this repository. The coherent-phase row-count extension is not included here.

---

<a id="result-08"></a>
## 8. Six-party fixed graph-label restrictions
Original result file: `02-qoa-qmoa-structure/six-party-graph-label-obstructions.md`

# Restricted six-party graph-basis label capacities

On six sites, use cyclic Weyl indices and graph states $|G_b\rangle=Z(b)|G_0\rangle$. For graph adjacency $A$ over $\mathbb Z_q$, require each selected state to be two-uniform and every two-site cross partial trace between distinct states to vanish. In a fixed graph basis, Weyl expansion implies that for every pair $T=\{i,j\}$ the selected labels are distinct modulo $S_T=\langle e_i,e_j,Ae_i,Ae_j\rangle$: a Weyl supported on $T$ shifts the graph label by an element of $S_T$, and conversely every such shift occurs. Two-uniformity gives $|S_T|=q^4$. These facts follow from character orthogonality, including for composite cyclic alphabets.

**Theorem 1.** For prime $p$, a uniform mixture of $m$ different states in one graph basis which is three-uniform and satisfies $p\nmid m$ consists entirely of three-uniform pure states.

**Proof.** Each graph stabilizer of nonzero index $v$ with weight at most three has expectation a $p$th root of unity in every basis vector. Its sum over the selected vectors would vanish. The cyclotomic polynomial $1+X+\cdots+X^{p-1}$ forces equal multiplicities of the $p$ roots, contradicting $p\nmid m$. Thus no such stabilizer exists. The stabilizer expansion shows that every basis state is three-uniform. ∎

For $q=2r$ with $r$ odd, use the CRT decomposition into the binary and $r$-ary graphs. Assume the binary graph state is three-uniform. For every $T$ each binary coset of $S_T^{(2)}$ can support at most $r^2$ labels, since the $r$-ary quotient has that size.

**Lemma.** For a multiset of $h$ binary labels $a_j$, if each of the four cosets for every such $T$ occurs at most $C$ times, then
$$h\le4C,\qquad16h\le h^2+15(4C-h)^2.$$
For $W_J=\{v:\operatorname{supp}(v,A_2v)\subset J\}$ and any five-site $J$, $16$ divides $\sum_{v\in W_J}F(v)^2$ with $F(v)=\sum_j(-1)^{a_j\cdot v}$.

**Proof.** For a four-site $K$, $W_K=(S_{K^c}^{(2)})^\perp$ has dimension 2 by two-uniformity; $W_J$ has dimension 4 by one-uniformity. Its 15 nonzero elements are partitioned into the nonzero elements of the five $W_K$ for $K\subset J$, because their pairwise intersections have weight at most three. For a nonzero $v\in W_K$, subtract coset multiplicities from $C$ and use the zero sum of its character across four cosets to obtain $|F(v)|\le4C-h$. Parseval on $W_J$ yields $\sum F^2=16\sum N_\chi^2\ge16h$ for multiplicities $N_\chi$, proving the claims. ∎

**Theorem 2.** At $q=6$, for grouping the selected labels into disjoint triples each with common binary label, the maximum number of groups is nine.

**Proof.** Apply the lemma with $C=3$ to group labels, since each binary coset can hold at most nine states. It excludes $h=11,12$ and implies $h\le10$. At $h=10$ equality in the lemma gives $F(v)=\pm2$ for all nonzero $v\in W_J$. In each four-coset partition the multiplicities must be $(3,3,3,1)$ up to order, as $(3,3,2,2)$ has a zero nontrivial Fourier coefficient. Thus if $t_0$ is the deficient coset, $F(v)/2=-(-1)^{t_0\cdot v}$ on its three nontrivial characters. Their product is $-1$. Multiplying over the five four-site subsets of $J$ gives product $-1$ over $W_J\setminus0$; the number $s$ of negative signs is odd. But Fourier inversion gives $16N_0=10+2(15-2s)=40-4s$, requiring $s\equiv2\pmod4$, contradiction.

For equality use the explicit matrix, nine base labels, and shifts $g$ in `verification/verify_six_party_labels.py`. Each group is $e+\{0,g,2g\}$. Exhaustive cyclic arithmetic checks that all 27 labels are distinct modulo each of the 15 support-shift subgroups, that both graph factors meet the required uniformity, and additionally every group's normalized projector is three-uniform by character cancellation. The group construction is only an attainment proof of the restricted upper bound, not a claim of general QMOA existence. ∎

**Theorem 3.** Under the binary three-uniformity hypothesis, there are at most $q^2-2$ selected labels. If the mixture is three-uniform, the size $q^2-1$ is impossible even without that hypothesis.

**Proof.** Put $C=r^2$ in the lemma. At $h=4r^2$ all cosets are saturated, $F(v)=0$ for nonzero $v\in W_J$, requiring $16\mid h$ by inversion, impossible for odd $r$. At $h=4r^2-1$ each coset has deficit zero except one with deficit one; hence $|F(v)|=1$ and Parseval requires $16\mid h^2+15$, contrary to $h\equiv3\pmod{16}$. These are the only sizes above the bound by $h\le4C$. If a mixture of $q^2-1$ labels is three-uniform, a binary stabilizer of weight at most three would have an odd number of $\pm1$ expectations summing to zero; hence there is no such stabilizer and the binary factor is three-uniform. ∎

**Coverage.** Graph/CRT and Weyl character calculations are classical ingredients; the Fourier capacity inequalities and precise restricted maximum nine, as well as the two excluded boundary sizes, are the results. Targeted searches for the exact six-party label model and capacities did not locate identical statements. This does not assert absence of a more general prior result. Graph-state background: Danielsen, *On Self-Dual Quantum Codes, Graphs, and Boolean Functions*; Goyeneche et al., Phys. Rev. A 97, 062326.

---

<a id="result-09"></a>
## 9. Fixed eight-ququart defect extensions and packing
Original result file: `02-qoa-qmoa-structure/ququart8_extreme_states/extension-classification.md`

# Fixed defect space: graph extension uniqueness and Lagrangian classification

Use the graph $\Gamma$, the twelve defect indicators $a_T$, and their kernel basis $F=[k_1,k_2,k_3,k_4]$ specified by `data.py` and checked by `graph_check.py`. A defect is one of the twelve four-site cuts with a one-dimensional supported stabilizer subspace. Let $b_T=\Gamma a_T$, $P=[a_T]_T$, $W=\operatorname{span}\{(a_T,b_T)\}$ in the 32-dimensional binary symplectic space, and $L_\Gamma=\{(x,\Gamma x)\}$. The exact checks give $\operatorname{rank}P=12$, $F$ a basis of $\ker P^t$, and $W\subset L_\Gamma$.

**Theorem 1.** Among alternating (symmetric zero-diagonal) graph matrices $\Gamma'$ with $\Gamma' a_T=b_T$ for all twelve indicators, requiring full crossing rank at cuts 1235, 1247, 1378, 1456, 1458, 1258 uniquely determines $\Gamma$.

**Proof.** Choose $E$ so $[P,E]$ is invertible and $F^tE=I$. For an alternating difference $\Delta=\Gamma'-\Gamma$ vanishing on $P$, the congruent matrix $[P,E]^t\Delta[P,E]$ has all blocks zero except an alternating $4\times4$ bottom-right block $S$. This is equivalent to $\Delta=FSF^t$. There are exactly 64 such $S$, indexed by the six upper-triangle bits. The finite proof in `verify_extensions.py` constructs each such difference and computes the six crossing ranks by binary elimination; only the all-zero upper triangle passes. The completeness of the enumeration follows from the congruence argument, and the script contains every input and no search heuristic. ∎

**Theorem 2.** There are exactly eight Lagrangian extensions of $W$ preserving the full balanced-cut defect dimensions. In fact the eight full-rank cuts 1247, 1235, 1236, 1238, 1478, 1356, 1358, 1458 already determine these possibilities. They are $\tau_{p_1}^{e_1}\tau_{p_2}^{e_2}\tau_{p_3}^{e_3}L_\Gamma$, $e_i\in\{0,1\}$, where $\tau_p(v)=v+[p,v]p$ and
$$p_1=(0,e_1),\quad p_2=(e_7+e_8,0),\quad p_3=(e_5,e_5+e_6)$$
(the $e_j$ in the coordinate vectors are standard unit vectors in $\mathbb F_2^{16}$). All eight are locally Clifford equivalent as symplectic subspaces.

**Proof.** The symplectic quotient of $W^\perp$ by $W$ has dimension eight. Coordinates $u=F^tx, y\in\mathbb F_2^4$ for the index $(x,\Gamma x+Fy)$ identify it with the standard symplectic space with form $u\cdot y'+u'\cdot y$. The kernel of the quotient coordinate map is precisely $W$, and the image of $L_\Gamma$ is $y=0$. For a cut $T$ with support subspace $V_T$, let $Q_T$ be the image of $V_T\cap W^\perp$. For any Lagrangian extension $L$, its image $\bar L$ satisfies
$$\dim(L\cap V_T)=\dim(W\cap V_T)+\dim(\bar L\cap Q_T).$$
Indeed the restricted quotient map is onto this intersection: a representative in $V_T\cap W^\perp$ of a class in $\bar L$ belongs to $L$ since $W\subseteq L$. Thus the required conditions are exactly $\bar L\cap Q_T=0$ on the selected cuts. The script computes every $Q_T$ by checking the coordinate support of $(x,\Gamma x+Fy)$ for all $x,y$; complementary cut dimensions agree for every Lagrangian by the symplectic dimension identity (or pure-state Schmidt ranks).

To enumerate all Lagrangians, start with the zero subspace in the quotient; for each totally isotropic subspace $S$ and every vector $v\notin S$ orthogonal to all of $S$, generate $S+\langle v\rangle$ and deduplicate the resulting sets. Every isotropic subspace has a chain constructed this way, so induction proves completeness. The exact counts for dimensions 1,2,3,4 are 255, 5355, 11475, 2295. Testing the eight intersections leaves precisely the eight images obtained from the displayed transvections, as checked by exact set equality. The $p_i$ lie in $W^\perp$ by the computed coordinates; each is local to a distinct site, hence the transvections commute and are implemented by local Pauli Clifford rotations. They fix $W$ pointwise and preserve all support subspaces. The script additionally checks all 35 complementary cut pairs. ∎

**Scope and coverage.** This classifies extensions of a fixed marked 12-dimensional space, *not* all states with the same cut pattern, and does not count stabilizer eigenvalue choices. Symplectic quotients, Witt's extension lemma, and graph-state Pauli calculus are standard; the six/eight particular cut conditions and exact one/eight classifications are the restricted results. Compare Ball–Moreno–Simoens, IEEE Trans. Inf. Theory 71 (2025), 3707–3718, https://arxiv.org/abs/2401.06618, for more general geometric stabilizer-code classification. Targeted literature search did not locate these fixed-data extension results.

## Theorem 3 — genuine entanglement of two extremal supports

The unrotated rank-12 and weighted rank-13 graph-basis supports in `data.py` contain only genuinely eight-party entangled nonzero vectors. Thus every density matrix supported in either space is genuinely multipartite entangled.

**Proof.** Let $v_j$ be their respective graph labels. The exact check `verify_extensions.py` tests all pairwise differences against every single-site Pauli shift $\Gamma a+b$ with $a,b$ supported on that site. None occurs. In the graph-state basis a Pauli with such indices sends label $v$ to $v+\Gamma a+b$ up to phase. Hence every one-site cross reduction between different selected graph states is zero. Each graph state is three-uniform, as shown by the cut tests in `graph_check.py`: every supported nontrivial stabilizer on a set of at most three sites would occur in a four-site set, whereas all nonzero defect stabilizers have support exactly four. Therefore every normalized vector of either support has maximally mixed one-site reductions.

For a cut with smaller side of size two to four, the graph-state Schmidt rank $m_T$ is at least 16 (three-uniformity on size two/three, and rank 128 or 256 on size four). Its nonzero spectrum is flat by the stabilizer marginal formula. The coefficient flattenings $M_j$ thus have operator norm $1/\sqrt{m_T}$. For a normalized combination with coefficients $c_j$, its largest Schmidt coefficient is at most $\sum |c_j|/\sqrt{m_T}\le\sqrt{13/16}<1$. No vector in the support is a product across any cut. Any positive-state decomposition uses only vectors in its support, so no such mixture is biseparable. ∎

The entanglement criterion and rank estimate are standard; the statement is about the two explicit extremal supports of this fixed graph.

## Theorem 4 — packing bound for the fixed common-angle rotations

In the graph and common-angle local rotation model of RESULTS.md, with each label used at most once, the maximum number of disjoint four-uniform triples is 20480; the maximum number of disjoint compatible sextuples (two triples per sextuple) is 10240.

**Proof.** The nontrivial defect coefficient in a rotated row on cut $T$ is a unit complex number $z_T(v)$, with $z_T(v)/z_{T_0}(v)=(-1)^{(a_T+a_{T_0})\cdot v}$ after harmless cut-specific constant normalization. This follows from the Pauli rotation formula and the fixed defect assignment checked by graph_check.py. Three unit complex numbers summing to zero form an equilateral triple: dividing by the first, the other two must have real part $-1/2$ and opposite imaginary parts. Their only real linear relation is proportional to their sum. For a uniform triple, applying the other cut's signs preserves the zero sum only if all three signs coincide. Thus the three labels must lie in a common fibre of the rank-11 map $v\mapsto P^tv\bmod\langle\mathbf1\rangle$. There are $2^{11}$ fibres of size $32$, by $\operatorname{rank}P=12$. Disjoint triples number at most $2^{11}\lfloor32/3\rfloor=20480$; disjoint compatible sextuples number at most half that. The full basis construction in RESULTS.md pairs complementary defect signatures and partitions the 32 paired labels into ten triples and two leftovers per fibre; the allowed angles and orthogonality are established in that construction and verified in graph_check.py. Hence both counts are attained. ∎

This is no upper bound for unequal angles at the three local sites, or for unrestricted quantum arrays.

---

<a id="result-10"></a>
## 10. Full-frequency Butson eight-block bound
Original result file: `02-qoa-qmoa-structure/butson_full_frequency_bound/RESULTS.md`

# Eight-block bound for a fixed seven-party full-frequency Butson model

**Theorem.** In the model below, for each s≥1 the maximum number of compatible full-frequency blocks of labels (p,ℓ,H), H∈BH(4,5·2^s), is exactly eight (200 conditional vectors). This is a bound on a specified restricted representation. It does not exclude larger partial-frequency constructions or general QMOAs; no QMOA existence corollary is included here.

Use ω=exp(2πi/5) and p,ℓ,u,v,r,x,y∈F5. Set z=(r+x,r+y,r−x+y+p,r), h_A=z1−z3,h_B=z1−z2. For a label (p,ℓ,H) its 25 conditional vectors, one for every (u,v), are
$$\frac1{4\sqrt{125}}\sum_{r,x,y,a,b}H_{ab}\omega^{(x^2+y^2)/2+ux+vy+\ell r+a h_A+b h_B}|a,b,z\rangle,$$
where 0≤a,b<4. Distinct conditional vectors require zero cross partial trace on every single retained party. The upper bound below uses only these cross conditions.

## 1. Necessary label and phase conditions

For two labels in the same p, ℓ must differ: retaining A and using every frequency difference in x,y, Fourier inversion would otherwise give a zero HK* (up to scalar and diagonal conjugation) for each x,y, contrary to invertibility. Hence a coset has at most five blocks. Retain one core and trace out the others. In the same p the core strings match; the auxiliary sum gives the Frobenius inner product. For different p let δ=p'−p. The core strings differ in just the retained coordinate, by ±δ. At its fixed value x,y vary freely, r is affine, and the other label's parameters differ by constants. Full frequency differences cancel every linear term of the quadratic phase difference. The remaining constraints are
$$\sum_{a,b}\overline{H_{ab}}K_{ab}\omega^{\delta L(a,b)}=0,\qquad L=0,-a,b,a+b.$$
The signs follow from the four possible core-coordinate differences (the changes of h_A,h_B calculated from z); same coset only requires L=0.

Normalize the top-left entry of each matrix to one. Let D=Z[1/2]/Z (dyadic phases modulo one). The relative matrix decomposes uniquely as exp(2πi X_ab)ω^F_ab with X∈D^16, X00=0. Write O(X) for the condition that in each class modulo 1/2 the difference of plus and minus sign counts is divisible by five. If n=2^s, Φ_5 is irreducible over Q(exp(2πi/n)); the five coefficient sums in the displayed equation must be equal. Moreover the first n/2 powers of exp(2πi/n) are rationally linearly independent. Thus every phase class has equal signed counts on the five fibers, which implies O(X). This holds even for equal cosets and implies distinct dyadic label vectors (O(0) fails).

## 2. Complete external set of cross-coset candidates

For a single Hadamard matrix, row/column orthogonality has four terms so at least one of the five exponent fibers is empty. All five coefficient sums must vanish. The five-exponent row/column differences therefore have even multiplicities in each fiber, and its dyadic component is itself Hadamard. Dephase the five-exponent part: of 5^9 arrays, exact enumeration in cubes.cpp gives 37 admissible cores. Scaling the exponents by nonzero δ preserves admissibility. The relative exponent configurations are among 37²·5^6 choices (two cores and relative row/column shifts). For each configuration and four L, a normalized sign string must have the same signed count in every fiber. Total 16 forces that count to be even, so each fiber size is even. Conversely for a true dyadic relative vector, independently flipping each class modulo half a turn preserves these equalities, producing all 2^(k−1) normalized binary strings for k classes. The generator supports of these flips are disjoint, none includes entry 00, and they can be read as XOR differences from the starting string. The C++ program examines every valid sign, every triple of such differences (zero directions allowed), checks disjointness and all corners. It verifies ≤11 valid strings per configuration, hence k≤4; finds 689 distinct cubes, of which classify.py retains 419 maximal cubes. All three-direction cubes have flips on whole rows 1,2,3, with row base sign either 0110 or its complement.

A phase vector in a cube can be written x/2+Σ t_i u_i for disjoint support indicators u_i and normalized base signs x. If its binary cube is contained in a larger enumerated cube, each old indicator is a disjoint union of the new supports, by comparing its corner to the common base. Assigning the same t_i to the new supports in that union and zero elsewhere embeds the old phase family in the larger one. Changing base corner only adds half-turns. Hence discarding nonmaximal cubes loses no actual phase vector, even when the containing cube came from another exponent configuration. The three-direction family is included in R={X:πX=R0}, with (πX)_ab=X_ab−X_a0 and R0 having each row (0,1/2,1/2,0).

The second necessary restriction comes from the single dyadic Hadamard. After dephasing, its first row and column are one. Each four-term row or column sum vanishes, requiring opposite pairs; every nonreal row/column thus has exactly two nonreal opposite entries. The nonreal support among the last 3×3 entries is a 2-regular bipartite graph. Intersecting row supports force all nonreal entries to share one phase modulo signs. A six-cycle would have each row's remaining noninitial real entry −1, and the common nonreal position of two rows contributes −1 to their inner product. The other two positions contribute ±(u−conj(u))≠0, impossible. Thus the nonreal support is a 2×2 rectangle. Removing its common phase preserves orthogonality: for differing rectangle membership the two shifted terms have opposite signs, and the other two cancel. Therefore each dephased matrix is a real sign Hadamard times one rectangular common phase (including zero). This agrees with the known order-four complex Hadamard family, but retains the unpermuted rectangle positions.

The program classify.py enumerates all six dephased real Hadamards and nine rectangles, finds 18 permitted templates, three per real template so the real case is included, and 162 distinct relative templates. For each non-special maximal cube (≤2 free parameters), match the dephased vector to the difference of two templates. If their rectangles differ, their equal-sized distinct supports each have an exclusive cell, so the two rectangle coefficients can be read off individually; if equal, read their difference. Elimination leaves E t=b modulo one, E integral, 2b=0, at most two variables. No parameter cutoff is imposed on the free directions. For one variable of rank one a nonzero coefficient |a|<128 bounds the dyadic denominators dividing 2a by 128. For two variables of rank two use a nonzero determinant |det|<128 and the adjugate formula. For rank one take gcd g of a nonzero row (a,b), with kernel direction (b/g,−a/g) having an odd coordinate. The program verifies g<128. Multiplication by odd integers on D is invertible, so shift along the kernel to zero that odd coordinate and solve the other parameter on the 128 grid (its dyadic denominator divides 2g times an odd number). Restore the free dyadic parameter along the kernel. Rank zero consistent in two variables would give a plane; exact enumeration verifies none. All isolated points lie on R or the output lines. Normalization of the first nonzero direction entry to one and verification of half-integer bases identify exactly the 33 lines in lines.txt.

Consequently all actual cross-coset differences lie in
S=R ∪ union_{j=0}^{32}{b_j/2+t d_j:t∈D}.
This is an external necessary set, not a realizability classification. geometry.py verifies nonzero two-direction minors of absolute value at most three (both before and after π unless projected parallel); parallel projected directions equal up to sign. Two lines can meet only at parameters of order at most four, by the adjugate argument. Their projections do not coincide. Each projected direction has a unit coordinate. Four-grid enumeration gives 51 duplicate line occurrences and four distinct points in R, at dyadic order ≤2; thus on grid n=2^s, |S_n\R|=33n−55 and |S_n|=n³+33n−55. On the non-special part L=S\R, π has fibers of size at most two, none at zero: different projected lines meet only at order≤4 unless parallel (disjoint); exact low-grid checks bound the fibers.

## 3. At least three occupied cosets

Translate a chosen label to zero; labels from other cosets lie in S, and differences of labels in distinct cosets lie in S. Make the undirected graph on S with edge x,y iff x−y∈S. At most one of x,y,x−y lies in R since two R points differ by a vector whose projection is zero. For three distinct line directions the verifier finds a nonzero 3×3 minor of absolute value≤3 when independent; hence triangular relations have all three parameters of dyadic order≤4. If dependent, any two directions are independent and a nonzero integral null vector has nonzero third coordinate. Multiplication by any nonzero integer on D is surjective, so shift along that direction to zero the third coordinate, after which the two-direction bound and low-grid check exclude the relation. For two points of the same line their difference is t d_j, which can intersect another line only at parameters≤4; the case of a coincident direction line is excluded by the nonzero base not parallel to its own direction. For a difference in R, unit projected direction entries give the corresponding low-grid check. For triangles involving R as a vertex, solve the projected relation between the other two line points: nonparallel projected directions require order≤4; parallel cases reduce to one difference parameter.

The exact checks establish that vertices of order>4 with neighbors occur only on lines 10,16,17,28, each adjacent only to its partner differing by half a turn in parameter and a single order-two vertex. All nonisolated R vertices are therefore covered by low-grid line differences. In the resulting finite low-order graph, two vertices with a common neighbor have ≤3 common neighbors; three such vertices have ≤2; there is no four-clique. The same bounds extend to the whole graph: a high-order vertex has degree≤2 and cannot be a common neighbor of two low-order vertices.

For three cosets of sizes a≥b≥c', anchor a label of the smallest. If b=1, a≤5 and c'=1; if b≥2, a≤3 by common-neighbor bounds, and b≥3 forces a≤2, impossible. Thus ≤7 labels. For four cosets anchor in the smallest, so a≤3; if b≥2, the other two groups together give a+c'≤3, forcing c'=1 and a≤2, whence ≤6. If b=1, a≤3 gives ≤6. Five cosets would give a four-clique. Thus eight labels can only require two or fewer cosets.

## 4. Two cosets and arbitrary dyadic orders

It remains to rule out sizes five and at least four. If all differences of the latter four labels project to zero, the four cross differences from any first-coset label have the same projection, which forces them into R (non-special fibers have size≤2). The differences among the five first-coset labels then have constant phase along each row. Condition O gives orthogonality of five four-dimensional row-phase vectors: each row contributes four identical signs, and a class of at most four row signs with difference divisible by five has zero difference. Impossible. Thus choose a difference y with πy≠0 between two of the latter labels. It satisfies O(y). There are five distinct witnesses x_i with x_i,x_i−y∈S and O(x_i−x_j). Mixed R–L witnesses have at most two per orientation (a single projected fiber), hence at least one L–L witness.

For a same-line witness y=t d_j. At order>4 distinct slope values cannot coincide modulo half-turn (slope difference is at most two); the verifier finds at least one multiplicity not divisible by five, excluding O. Order four is explicitly excluded, leaving only t=1/2. If order y≤4, two nonparallel witness parameters have order≤8 by the minor argument. Mixed witnesses have order≤4 by a projected unit coordinate. Same-line witnesses can be represented by two order-four points on that line, t=1/4,3/4, neither in R. Thus possible low-order y are among the 912 differences enumerated from order≤8 endpoints. There are at most two same-line directions for each y; in any O-clique each direction supports at most two points (their parameter differences must be half-turns), so a five-clique includes a witness of order≤8. High-order same-line points (order≥32) differ from that low-order witness with no different-slope collisions modulo half-turn: slope differences have magnitude≤2 and low-order denominators≤8. Same-slope sign relations are independent of the high parameter. Replacing it by an order-32 primitive parameter therefore preserves the O test. geometry.py finds no five-clique on the order-32 witness set and in particular excludes every order-32 witness interacting with an order≤8 one. This proves the low-order case at every dyadic order.

## 5. High-order compression lemma

Suppose O(y), πy≠0, and order y>4, with five distinct witnesses. Then a nonparallel L–L witness exists, yielding y=c+t d_i+u d_j with half-integer c. Preserve each original equal or opposite-half-turn coordinate relation of y, which preserves O even if classes merge. Fix the five witness memberships (line or R), and for each pair retain one unequal coordinate; additionally retain one nonzero coordinate each from πy and 4y. These are twelve noncongruences. Membership conditions can be expressed as integer linear congruences in t,u with absolute coefficients≤3 and half-integer right sides, as checked by bounds.py:
- For 526 ordinary nonparallel pairs, two coordinate differences recover the parameters with coefficients of t,u of magnitude≤2; substitution gives the residual coefficient bound≤3.
- For the two exceptional pairs (14,19),(23,27), after sign adjustment, coordinate types are respectively {(0,0),(1,1),(0,2)} and {(0,0),(1,1),(-1,1)}. Residual equalities only compare same types or the zero type. The two nonzero representative values solve a 2×2 system of determinant two; explicit half-division formulas recover the original solution with its correct branch on real lifts.
- For R–L, read a line parameter from a projected unit coordinate; the remaining equalities obey the same bound.
Witness coordinates obtained by substitution have half-integer coefficients of magnitude≤6 and constants of denominator≤4, including the case of adding y to the other endpoint. The twelve noncongruences thus have half-integer coefficients of magnitude≤12 and constants of denominator≤4.

Fix real lifts of t,u and all equalities to their original actual half-integer values, including the original half-division branches. If equality rank is two, Cramer gives dyadic denominator≤32 (determinant magnitude≤18, right side half-integer), and witnesses≤64. If rank one, use a primitive equation a0 t+b0 u=h. With any odd multiplier of the primitive row, h has denominator≤2 and |a0|+|b0|≤5; if all multipliers even they are ±2, h has denominator≤4 and the sum≤2. Choose a Bézout particular solution of the same denominator and add z(b0,−a0). Each of the twelve expressions has constant denominator≤4 or ≤8 respectively and slope magnitude≤60 or ≤24. Set z=1/256: nonzero slope gives a nonzero change strictly below 1/4 or 1/8, so the value is not an integer. Zero slopes preserve the original noncongruences. Reconstructed denominators are ≤512. If rank zero, choose t,u on the 256² grid. For each nonconstant noncongruence, multiply by two and fix one variable along a nonzero integer coefficient of magnitude≤24; the fraction of bad points is ≤gcd(coefficient,256)/256≤16/256. Twelve such bad sets cover strictly less than the whole grid. Constants preserve the original noncongruences. Again witnesses have order≤512.

Thus the original five distinct witnesses would survive on the order-512 grid, with O(y), nonzero πy, 4y≠0. We need not retain their mutual O conditions because the finite step rules out even five distinct candidates. Although membership in R can change, at most four mixed witnesses remain, so some L–L witness survives. pairs.cpp enumerates every unordered pair of the 33·512−55 non-special line points, filters O(y), nonzero πy and order>4, and counts differences up to sign. Since y≠−y, each unordered pair contributes exactly one oriented witness for the chosen sign. Add the two mixed fiber sizes at R0+πy and R0−πy (disjoint from each other and from L–L). Complete array keys are compared, so hash collision cannot invalidate counts. The exact maximum is four, contrary to five witnesses. This proves the upper bound for all s≥1.

## 6. Attainment in this block model

For p=0,1 and j=0,1,2,3 set ℓ=j and H_pj(a,b)=(-1)^(a·b+a·j) w_b^p where · is the binary bit dot product on two-bit labels, w=(1,−1,−ω^(-2),ω^(-2)). These are BH(4,10), hence permitted for every s≥1. Within each coset different j give zero Frobenius inner product by the a-character sum, and all four cross-coset L sums vanish because Σw=Σw_b ω^b=0 (the a-phase factor separates the b-sum). Retaining one auxiliary party, distinct cosets have disjoint core supports, and same-coset different labels cancel by the r-character; same-label different frequencies cancel by x,y characters. For a retained core, same-label different frequencies cancel by x,y characters with fixed retained coordinate, same-coset different labels have zero auxiliary inner product, and distinct cosets satisfy the four displayed L sums. Therefore eight mutually compatible full-frequency blocks exist. This is attainment of the restricted block bound, not an affirmative QMOA parameter theorem. ∎

**Verification.** From this directory run `sh run.sh`; Python 3.9+, C++17 compiler, several GB of RAM; assertions must remain enabled. Recomputed 2026-12-23: 37 cores, 689/419 cubes, 18 single and 162 relative templates, 33 lines, 912 low shifts, all 526 ordinary, 2 exceptional and 33 mixed coefficient bounds, 35,468,232 accepted shifts including low order, 17,728,692 high differences up to sign, maximum four candidates. The analytic dyadic compression and the finite computation are both necessary parts of the proof.

**Coverage.** The one-parameter classification of order-four complex Hadamards (Tadej–Życzkowski, Open Syst. Inf. Dyn. 13 (2006), arXiv:quant-ph/0512154) and vanishing sums of roots of unity (Lam–Leung, J. Algebra 224 (2000), 91–109) are prior tools. The exact external 33-line set and eight-block bound for this specified coset model were not located in targeted searches of full-frequency Butson/QMOA constructions. This is a provisional assessment, not a general bound on seven-party QMOA or a proof of absolute novelty.

---
