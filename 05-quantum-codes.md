# Quantum Codes

Author: gexi. Version 1.5.0.

All proof notes below are reproduced from the full [versioned archive](Quantum_Combinatorial_Results_v1.5.0.zip). Paths to associated code and data refer to the original archive layout. The complete original folder structure, verification scripts, and checksums are retained in the ZIP.

<a id="result-01"></a>
## 1. Exact MSA packing and fixed four-party extension
Original result file: `05-quantum-codes/msa-packing-and-four-party-extension.md`

# Disjoint MSA packings and fixed modular-sum quantum codes

## Theorem M4 — exact packing

For odd $d\ge1$ and $m\ge1$, the least number of positive entries in a normalized $(2d,md;(m+1)d)$-MSA is $2md$. The largest family of such arrays with pairwise disjoint positive supports has exactly $d$ members. For $d\ge3$ this packing gives a pure distance-two quantum code of dimension $d$ on physical dimensions $(2d,md,(m+1)d)$.

### Proof

Set $p_{0j}=(m-j)/(m(m+1))$, $p_{1j}=(j+1)/(m(m+1))$ for $j\in[m]$. Row, column and ordinary-sum marginals are $1/2,1/m,1/(m+1)$, respectively. For each $\tau\in\mathbb Z_d$, define
$$P^{(\tau)}_{di+u,dj+v}=\frac{p_{ij}}d\,1_{v=[u+\tau]_d}.$$
The first two marginals are uniform. For a modular sum residue $ds+r$, $0\le r<d$, there is a unique $u$ such that $2u+\tau\equiv r\pmod d$, and then a unique $v=[u+\tau]_d$. Writing $u+v=r+d\epsilon$, the high-digit antidiagonal is $i+j\equiv s-\epsilon\pmod{m+1}$. Its mass is $1/((m+1)d)$. Each array has $2md$ positive entries; distinct shifts have disjoint support. Conversely every entry is at most $1/((m+1)d)$, strictly less than the required column mass $1/(md)$, so each column has at least two positive entries. The total area is $2md^2$, giving at most $d$ disjoint arrays.

For each array form $|\psi_\tau\rangle=\sum_{x,y}\sqrt{P^{(\tau)}_{xy}}|x,y,[x+y]_{(m+1)d}\rangle$. Since the modulus is at least each of the first two dimensions, any two coordinates determine the third. Distinct triples therefore disagree in at least two coordinates, and disjoint support makes every one-party cross reduction between distinct codewords zero. The three uniform marginals give the diagonal cross-reduction condition $\operatorname{Tr}_{T^c}|\psi_\tau\rangle\langle\psi_\sigma|=\delta_{\tau\sigma}I_T/d_T$. These are the pure one-erasure Knill–Laflamme conditions. For two distinct logical labels, erasure of the first two parties cannot be corrected: the complementary third party is independent of the logical state by the pure one-erasure condition, so cannot itself recover a nontrivial logical qudit. Thus the code distance is exactly two.

**Scope.** The abstract code parameters also follow from the tensor product of the known boundary tripartite state and an odd-order cyclic Latin-square transversal code. The recorded extremal result is for MSA supports preserving ordinary integer modular addition.

## Theorem M5 — exact dimension in a fixed four-party support

Let $m\ge2,r,K\ge1$. Require $K$ orthonormal vectors on physical dimensions $(2,m,m+1,r)$ with all their support contained in the computational-basis labels $(i,j,i+j,u)$. Require the pure one-party cross-reduction condition on all four parties, without assuming common probability tables or common auxiliary maps. Such vectors exist if and only if
$$K\le r,\qquad rK\le m+1.$$
For $K\ge2$ the code distance is precisely two. If $r\le m+1$, the maximum logical dimension in this fixed representation is $\min(r,\lfloor(m+1)/r\rfloor)$; if $r>m+1$ no such vector exists.

### Proof

Write the vectors, indexed by $a\in[K]$, as
$$|\psi_a\rangle=\sum_{i,j}|i,j,i+j\rangle\otimes W_{ij}|a\rangle,$$
where $W_{ij}:\mathbb C^K\to\mathbb C^r$. Set $G_{ij}=W_{ij}^\dagger W_{ij}$. The first three pure cross-reduction conditions give matrix-valued row, column and ordinary antidiagonal sums $I_K/2,I_K/m,I_K/(m+1)$. In particular $G_{00}=I_K/(m+1)$, and
$$G_{0j}-G_{0,j-1}=-I_K/(m(m+1)).$$
Consequently $G_{ij}=p_{ij}I_K$ for the strictly positive boundary probabilities of M4. Write $W_{ij}=\sqrt{p_{ij}}V_{ij}$. Every $V_{ij}$ is an isometry, so $K\le r$. The fourth cross-reduction condition is
$$\sum_{i,j}p_{ij}V_{ij}XV_{ij}^\dagger=\operatorname{Tr}(X)I_r/r.$$
Vectorizing the isometries, this is the Choi identity $\sum p_{ij}|v_{ij}\rangle\langle v_{ij}|=I_{rK}/r$ with $\|v_{ij}\|^2=K$. Each summand is dominated by the right side, hence $p_{ij}K\le1/r$; use $p_{00}=1/(m+1)$.

Conversely set $n=m+1$, $\omega=e^{2\pi i/r}$, $\xi=e^{2\pi i/n}$. For $z\in[n]$ use the isometry
$$(V_z)_{u,a}=r^{-1/2}\omega^{ua}\xi^{z(uK+a)}\quad(u\in[r],a\in[K]).$$
The columns are orthonormal by the $r$-character sum since $K\le r$. Choose $W_{ij}=\sqrt{p_{ij}}V_{i+j}$. The first three cross reductions are diagonal because distinct valid triples differ in at least two positions; their diagonal elements are fixed by the row, column and antidiagonal sums and the isometry condition. The fourth cross reduction is
$$\frac1n\sum_z V_z|a\rangle\langle b|V_z^\dagger.$$
Its $(u,v)$ entry contains the character sum with frequency $uK+a-vK-b$. Because $0\le uK+a,vK+b<n$, it vanishes unless $u=v$ and $a=b$. Thus the fourth reduction is $\delta_{ab}I_r/r$. For $a\ne b$, the cross reduction retaining the third and fourth parties has at third coordinate zero the nonzero block $W_{00}|a\rangle\langle b|W_{00}^\dagger$; joint erasure of those parties is not correctable. This proves exact distance for $K\ge2$.

## Prior literature

The Knill–Laflamme criterion ([Phys. Rev. A 55 (1997), 900](https://doi.org/10.1103/PhysRevA.55.900)), Choi representations of channels, pure-state decomposition/majorization bounds, cyclic transversals, and the boundary tripartite amplitudes (Bryan et al., [Quantum 3, 115](https://doi.org/10.22331/q-2019-01-06-115)) are known tools. The fixed-support optima above are not bounds on unrestricted heterogeneous quantum codes. Their full historical literature comparison requires further work.

## Equal-amplitude obstructions and the two-row four-party matrix criterion

For an equal-amplitude one-uniform state with $S$ terms on $(i,j,[i+j]_n)$, $n\ge\max(l,m)$, necessarily
$$\operatorname{lcm}(l,m,n)\mid S,\qquad S\le\min(lm,n\min_z|E_z|),\qquad E_z=\{(i,j):i+j\equiv z\pmod n\}.$$
If $2\le l\le m<n\le l+m-1$ then $\Delta=l+m-n$, $\min|E_z|=\Delta$, and $2n\mid S(\Delta-1)$. In the same fixed support, any pure distance-two code has dimension at most $\min(l,m,\min_z|E_z|)$.

**Proof.** Every coordinate marginal requires equal numbers of support points at each symbol, giving divisibility and available-cell bounds. In the stated interval regime the folded diagonal counts have minimum $\Delta$ by the rising/constant/falling ordinary counts. The expected unwrapped sum minus the expected residue is $(l+m-2)/2-(n-1)/2=(\Delta-1)/2$, and the carry is either zero or one, so exactly $S(\Delta-1)/(2n)$ support points must have a carry. For the code, the one-site cross-reduction at a fixed coordinate says that the logical coefficient vectors on its fiber are mutually orthogonal and nonzero, hence the logical dimension is at most the fiber size. ∎

Consequences: equal-amplitude fixed-support states are impossible at $(4,7,8)$ ($\operatorname{lcm}=56>28$), at $(2d,md,(m+1)d)$ for odd $d\ge3$ and $m>d$ (the divisibility and smallest fiber imply $dm(m+1)\le (m+1)d^2$), and at $(8,12,16)$ (only $S=48$ could meet both bounds; the carry condition requires $32\mid144$, false). Nonconstant distance-two codes in the latter two cases follow from Theorem M4 and the Fourier lift of the two-row $(2,3;4)$ table with $d=4$ and pairs $(0,0),(1,3),(2,1)$. At $(4,7,8)$ a two-codeword example is given by the two disjoint probabilities with integer numerators
```
0 1 0 4 7 0 2     7 0 6 0 0 1 0
6 7 1 0 0 0 0     0 0 0 4 2 7 1
0 0 0 0 1 7 6     1 7 2 4 0 0 0
2 0 7 4 0 1 0     0 1 0 0 6 0 7
```
divided by 56. Each has row sums 14/56, column sums 8/56, residue sums 7/56. The supports are disjoint; as in Theorem M4 this proves the cross-reduction condition.

For four-party support $(i,j,i+j,u)$ at dimensions $(2,m,m+1,r)$, $m\ge2$, an equal-amplitude one-uniform state necessarily has $m(m+1)\mid S$ and $m\le r\le m+1$. Indeed let $N_{ij}$ count the auxiliary symbols at $(i,j)$; the unique two-row probability $N_{ij}/S=p_{ij}$ from Theorem M5 has smallest entry $1/(m(m+1))$ and largest $1/(m+1)$. Thus $S$ is divisible by $m(m+1)$ and $r\ge N_{00}=S/(m+1)\ge m$. The bound $r\le m+1$ is Theorem M5 for $K=1$. In particular every nontrivial code in Theorem M5 with $2\le r\le\lfloor(m+1)/2\rfloor$ is a fixed-support example with no equal-amplitude unit vector.

**Exact matrix criterion.** For $r=m$ or $m+1$ the equal-amplitude state exists iff there is an $r\times2m$ matrix $F$ of zero or unit-modulus entries, with exactly two columns of each support size $1,\ldots,m$, and $FF^*=m(m+1)I_r/r$. The necessity follows from $N_{00}\le r<2m$ forcing $S=m(m+1)$; collect the amplitude vectors on the auxiliary party after scaling by $\sqrt S$. Conversely place its columns according to $N_{0j}=m-j,N_{1j}=j+1$ and normalize. Distinct triples differ in at least two coordinates, so the first three marginals are the required uniform counts and the last marginal is $FF^*/S$.

Denote the matrix cases $r=m,m+1$ by $A_m,B_m$. They satisfy $A_k\Rightarrow A_{2k+1}$ and $B_k\Rightarrow B_{2k}$. For the first, order the columns of $A_k$ with an added zero column as two lists of weights $(0,1,\ldots,k)$ and $(1,\ldots,k)$ in a matrix $L$. Let $U=(H_{k+1}\mid0)$ where $H_s$ is the unnormalized Fourier matrix. Then $T=\begin{pmatrix}U&U\\L&-L\end{pmatrix}$ has Gram $2(k+1)I_{2k+1}$ and exactly two columns of each weight $1,\ldots,2k+1$. For the second, order $B_k$ as two lists of weights $(1,\ldots,k)$ for $L$, use $U=(H_k\mid0)$, and the same block formula gives $2kI_{2k+1}$ and two columns of each weight $1,\ldots,2k$. The base matrices are $A_1=(1,1)$, $B_1=I_2$, and $A_2=\begin{pmatrix}1&0&1&1\\0&1&1&-1\end{pmatrix}$.

There is no $B_3$. Indeed in that case $FF^*=3I_4$; each of the two weight-three columns of squared norm 3 must be orthogonal to every other column, since $\sum_c|v^*c|^2=9$ already equals the self contribution. A weight-one column forces their zeros to be in the same row. By row permutation and phases, write them $(0,1,1,1)^t,(0,a,b,c)^t$, with unit-modulus $a,b,c$ summing to zero, hence pairwise distinct. A weight-two column orthogonal to the first must occupy two of the last three rows with opposite entries; orthogonality to the second would force two of $a,b,c$ equal. Contradiction. ∎

These are restrictions on the stated fixed modular-sum representation, not nonexistence of arbitrary AME, equal-amplitude states in other bases, or unrestricted quantum codes. The numerical bounds are elementary consequences of the known pure-code condition and modular counts, and the recursions use ordinary Fourier orthogonality. The combined fixed-support equal-amplitude classification/recursion is the restricted candidate.

---

<a id="result-02"></a>
## 2. Common nonconstant MSA representations of nested QMDS codes
Original result file: `05-quantum-codes/nested-qmds-common-msa.md`

# Common nonconstant MSA representations of nested quantum MDS codes

## Theorem M7

Let $N\ge5$, $\gcd(q,(N-1)!)=1$, $q\ge2$, and $T=\lfloor(N-1)/2\rfloor$. There are nested pure quantum MDS codes
$$C_T\subseteq C_{T-1}\subseteq\cdots\subseteq C_2,\qquad C_t:((N,q^{N-2t},t+1))_q,$$
whose designated orthonormal bases all have the same strictly positive, nonconstant amplitude probability on an ordinary modular-sum graph (zero outside the graph).

### Construction and proof

Work in $R=\mathbb Z_q$. Put $\alpha_i=i-1$, $U_j(y)=\sum_{i=1}^N\alpha_i^j y_i$ for $j\ge1$, $U_0(y)=\sum_i y_i$, and $H=\{y:U_0(y)=0\}$. Every Vandermonde matrix with consecutive powers starting at 0 on distinct $\alpha_i$ is invertible, since every nonzero difference $\alpha_i-\alpha_{i'}$ is a unit under the gcd assumption. In particular $q\ge5$ and 2 is invertible.

Take a unit complex number $z\ne1$, and set
$$f(u)=1_{u=0}+(z-1)/q.$$
This has zero periodic autocorrelation at every nonzero shift: if $c=(z-1)/q$, direct expansion gives $\sum_u f(u)\overline{f(u+h)}=\delta_{h,0}+c+\bar c+q|c|^2=\delta_{h,0}$. Both values are nonzero and have different moduli because $0<|z-1|\le2$ and $q\ge5$.

The common probability table is $p(y)=q^{-(N-2)}|f(U_1(y))|^2$ on $H$. To see that it is normalized and has uniform marginals on every $N-2$ coordinates, fix any such coordinates. For each $u\in R$ there is a unique completion with $U_0=0,U_1=u$ by a $2\times2$ Vandermonde system. The resulting probability sum is $q^{-(N-2)}\sum_u|f(u)|^2=q^{-(N-2)}$. Under the last-coordinate relabeling $y_N\mapsto-y_N$, the support is the ordinary modular-sum graph; thus this gives a strictly positive nonconstant MSA on its free coordinates.

Let $Q(y)=\sum_{j=2}^{T-1}U_j(y)^2$ (empty sum is zero). For $2\le t\le T$ and $a=(a_t,\ldots,a_{N-t-1})\in R^{N-2t}$ define
$$|\psi_a^{(t)}\rangle=q^{-(N-2)/2}\sum_{y\in H}f(U_1(y))\omega^{Q(y)+\sum_{j=t}^{N-t-1}a_jU_j(y)}|y\rangle,$$
where $\omega=e^{2\pi i/q}$. These vectors share the probability table and quadratic phase.

Take any retained set $E$ of $t$ coordinates. In a cross reduction matrix element, the two strings have difference $h$ supported in $E$. If $U_0(h)\ne0$ their supports never coincide on the complementary coordinates. Otherwise let $\zeta_j=U_j(h)$. For fixed $y_E$, the varying complementary coordinates, subject to $U_0=0$, bijectively parameterize $(u_1,\ldots,u_{N-t-1})\in R^{N-t-1}$ where $u_j=U_j(y)$, by the appropriate invertible Vandermonde system. The cross reduction therefore sums a constant phase times
$$q^{-(N-2)} f(u_1)\overline{f(u_1+\zeta_1)}
\omega^{-2\sum_{j=2}^{T-1}\zeta_j u_j+\sum_{j=t}^{N-t-1}(a_j-b_j)u_j}.$$
Autocorrelation in $u_1$ forces $\zeta_1=0$; the character sums in $u_j$ for $2\le j<t$ force $\zeta_j=0$ because these indices belong to the quadratic phase and not to the encoding phase. With $U_0(h)=0$, the equations for powers $0$ through $t-1$ on $E$ form an invertible Vandermonde matrix, so $h=0$. Then every $\zeta_j=0$; the remaining character sums vanish unless $a=b$. When $a=b$ the sum equals $q^{-(N-2)}q^{N-t-2}=q^{-t}$. Hence
$$\operatorname{Tr}_{E^c}|\psi_a^{(t)}\rangle\langle\psi_b^{(t)}|=\delta_{ab}I_{q^t}/q^t.$$
This is the pure Knill–Laflamme condition for every $t$-party erasure and implies orthonormality, code dimension $q^{N-2t}$ and distance at least $t+1$. The quantum Singleton bound gives equality. The bases of level $t+1$ are precisely the level-$t$ vectors having $a_t=a_{N-t-1}=0$, so the nesting is exact.

## Scope and literature

The ring condition ensures classical Vandermonde MDS codes already exist. Classical nested MDS coset partitions and the standard quantum-code construction give the abstract code parameters and a nested chain; these are not novel existence parameters. Standard autocorrelation/character sequences and Knill–Laflamme are used here. The recorded property is the common *nonconstant* probability table and common phase representation of the designated bases, with full support on the fixed ordinary modular-sum relation. This does not assert new code equivalence classes or local-unitary inequivalence. Historical priority of the specific representation remains under comparison.

## Distance-two mother code and fixed-table optimum

For the probability table $p$ above, a distance-at-least-two pure code with a common probability table and logical dimension $q^{N-2}$ must have the constant table $p(y)=q^{-(N-1)}$ on $H$. Indeed the coefficient rows on each single-coordinate fiber are orthogonal with squared norms $1/q$; the resulting orthogonal projection has each diagonal entry at most 1. In a designated basis with shared probabilities this gives $qKp(y)\le1$. For $K=q^{N-2}$, the sum of all $q^{N-1}$ probabilities forces equality. More generally for any (not necessarily pure) distance-two code having that same uniform single-site probability table, the Knill–Laflamme reduced state is independent of the logical input but need not be diagonal. Here the support $H$ ensures its diagonality because two strings agreeing outside a site must agree there. Thus the pure-code argument does apply.

Keeping the same $f,Q$ and allowing all phases $\sum_{j=2}^{N-2}a_jU_j$ gives a pure distance-two code $C_1$ of dimension $K_0=q^{N-3}$ containing $C_2$. For any one-site cross reduction, support implies equal retained index; then using Vandermonde bijection on the complement, sum $|f(U_1)|^2$ to 1 and the independent characters over $U_2,\ldots,U_{N-2}$ give orthogonality and uniformity. Singleton excludes distance three since $K_0>q^{N-4}$. Setting $a_{N-2}=0$ recovers $C_2$. Take $|z-1|^2=1/K_0$ in $f$; the maximum probability equals $q^{-(N-2)}(1-(q-1)/(q^2K_0))$. The diagonal projection bound then gives $K\le\lfloor K_0/(1-(q-1)/(q^2K_0))\rfloor=K_0$ (the correction to $K_0$ is strictly below 1). This is exact optimality in the shared **fixed probability table** model, not for unrestricted codes.

---

<a id="result-03"></a>
## 3. Carry-compatible MSA Fourier code
Original result file: `05-quantum-codes/msa-fourier-lift.md`

# Carry-compatible Fourier coding from an arbitrary MSA

Let $P=(p_{ij})$ be a normalized MSA on $[l]\times[m]$ with modulus $n\ge\max(l,m)$: row, column, and modular-antidiagonal masses are $1/l,1/m,1/n$. For $d\ge2$ choose $K\ge2$ pairs $(a_s,b_s)\in\mathbb Z_d^2$ with each of the three lists $a_s,b_s,a_s-b_s$ having distinct entries. Let $\omega=e^{2\pi i/d}$. Then
$$\Psi_s=d^{-1}\sum_{i,j,u,v}\sqrt{p_{ij}}\,\omega^{a_su+b_sv}
 |di+u,dj+v,[d(i+j)+u+v]_{dn}\rangle$$
($0\le u,v<d$) form an orthonormal basis of a pure distance-two code on dimensions $(dl,dm,dn)$ with common probability table $p'_{di+u,dj+v}=p_{ij}/d^2$.

**Proof.** For any one retained party, equality of the other two symbols forces equality of all three: on the modular-sum support this uses $dl,dm\le dn$. Hence the cross reductions are diagonal. At fixed first coordinate $di+u$, their diagonal entries are
$$d^{-2}\omega^{(a_s-a_{s'})u}\sum_j p_{ij}\sum_v\omega^{(b_s-b_{s'})v}=\delta_{ss'}/(dl).$$
Similarly fixed second coordinate gives $\delta_{ss'}/(dm)$. At third coordinate $dz+r$ with $0\le r<d$, each $u$ forces $v=[r-u]_d$. Write $u+v=r+d\epsilon$. The high digits must satisfy $i+j\equiv z-\epsilon\pmod n$; the corresponding mass is $1/n$. Thus the diagonal entry is
$$(nd^2)^{-1}\omega^{(b_s-b_{s'})r}\sum_u\omega^{((a_s-b_s)-(a_{s'}-b_{s'}))u}=\delta_{ss'}/(dn).$$
This proves the one-site pure code constraints, and tracing again gives orthonormality. The code detects every single-site error by the pure Knill–Laflamme condition. Because $K\ge2$ and all three one-site marginals are independent of the logical input, recovery after erasing the other two sites would be impossible: the remaining single-site state carries no logical information. Thus the distance is exactly two. ∎

**Scope:** the low-digit Fourier code is equivalent to the familiar three-vertex graph encoding; the abstract parameters can already be obtained by tensor product. The specific common integer modular-sum table, including carry terms, is the representation claim, not new code parameters. Background: https://doi.org/10.1103/PhysRevA.97.062326 and Shen–Chen https://doi.org/10.1007/s11128-021-03034-y.

## Basis relation and recursive extension

For odd $d$ and pairs $(a_s,b_s)=(s,-s)$, the disjoint shifted low-digit supports $v=u+\tau$ yield a code basis $\Phi_\tau$ with probability $p_{ij}/d$ on those positions. Grouping the displayed Fourier formula by $\tau=v-u$ gives $\Psi_s=d^{-1/2}\sum_\tau\omega^{-s\tau}\Phi_\tau$, an exact Fourier change of logical basis, not a physical LU.

More generally start with any fixed-modular-sum pure distance-two code basis on $(l,m,n)$ satisfying the one-site cross-reductions, rather than one MSA state. Replace $\sqrt{p_{ij}}$ in the formula by its basis coefficient $c_{ij}^{(a)}$. Index new basis vectors by $(a,s)$. The same calculation holds: at each fixed high coordinate or high residue the old cross inner product is $\delta_{ab}$ times the uniform marginal mass; it is independent of the low-digit carry. The low-digit three character sums supply $\delta_{ss'}$. Hence the resulting pure distance-two code has logical dimension multiplied by the number of parameter pairs. The maximum such number is $d$ for odd $d$, $d-1$ for even $d$, the known cyclic Latin-square partial transversal size. Indeed a full transversal for even $d=2h$ contradicts the residue sum of $a_s-b_s$; $d-1$ is attained by $a_s=s$, $b_s=-s$ for $s<h$, $b_s=-s-1$ for $h\le s\le d-2$. The resulting three lists are distinct by direct parity counting. For $d$ odd, use all $(s,-s)$. This establishes the recursive representation without claiming new abstract code parameters.

---

<a id="result-04"></a>
## 4. Sparse mixed-alphabet supports and code dimension
Original result file: `05-quantum-codes/sparse-mixed-alphabet-codes.md`

# Sparse linear supports and mixed-alphabet quantum codes

Fix an integer $r\ge1$, local dimensions $4^{4r}2^{20r}$ (exponents count parties), and let $a=\lceil\log_4(32r+1)\rceil$, $Q=4^a$. There exists a binary-linear support of size $Q$ giving a two-uniform equal-amplitude pure state, with mixed-symbol row distance at least six. For $r_a=4^a/32-1$ ($a\ge3$), the least support size within binary-linear or binary-affine-linear supports of two-uniform pure states is precisely $4^a$. A quantum code on these mixed dimensions has a specified basis with each support of size $Q$ and dimension at least
$$K\ge 2^{28r-2a-h},\qquad h=\lceil\log_2(512r^2+4r+1)\rceil,$$
with minimum distance at least three. In particular this lower bound is of order $2^{28r}/r^3$.

**Proof of the support construction.** Index rows by $z\in\mathbb F_4^a$. Each nonzero linear form up to nonzero scalar defines a projective direction; there are $(Q-1)/3$ directions. Choose $4r$ directions as four-level columns, and from each remaining direction take up to three of its binary trace characters to obtain $20r$ binary columns. Distinct directions induce independent uniform four-level outputs, and two distinct binary traces of one uniform four-level output are independent as they are nonzero distinct linear forms over $\mathbb F_2$. Thus every pair of physical columns is uniform. The capacity holds since $Q-1\ge32r$.

To guarantee distance, first reserve the $2a$ directions $e_i,e_i+e_{i+1}$ cyclically (distinct because $a\ge3$), all three binary traces for each. These consume $6a\le20r$ binary columns: $4^{3r}\ge32r+1$ for every $r\ge1$ by induction, hence $a\le3r$. Avoid these directions for the quaternary columns; capacity is still enough by $(Q-1)/3\ge4r+\lceil20r/3\rceil$. Every nonzero row difference has at least three reserved directions on which evaluation is nonzero: if three or more coordinates are nonzero use the coordinate forms; if only one is nonzero use the two incident cyclic edges in addition; if exactly two are nonzero there is at least one cyclic edge joining a nonzero coordinate to a zero coordinate, in addition to the two coordinate forms. Each nonzero four-level value makes exactly two of the three traces nonzero. Distance is consequently at least six; the row map is injective and binary-linear. The equal-amplitude state is two-uniform because distinct terms have no common complementary labels after deleting two positions and all pairs are uniform.

**Restricted optimum.** For $r=r_a$, the lower bound in fiber support bound (`../01-ame-uniform-structure/fiber-support-bound.md`, in the complete archive) is $32r+16=4^a-16>4^a/2$. A binary-linear or affine-linear support size is a power of two. Since $32r+1=4^a-31>4^{a-1}$ for $a\ge3$, the construction chooses $Q=4^a$, proving the restricted minimum. This does not establish the unrestricted nonlinear optimum.

**Code.** Identify four-level letters with two binary coordinates, and let $G=\mathbb F_2^{28r}$, $S\le G$ the constructed support ($\dim S=2a$). The number of shifts supported on at most two physical blocks is
$$B=1+(32r)+\tfrac12((32r)^2-56r)=512r^2+4r+1.$$
Every nonzero such shift survives in the quotient $G/S$ because $S$ has minimum block distance six. For a uniformly chosen linear map $\overline H:G/S\to\mathbb F_2^h$, a given nonzero quotient vector is killed with probability $2^{-h}$. The union bound $(B-1)2^{-h}<1$ shows some map kills none of the nonzero shifts of weight at most two. Let $T$ be the preimage of its kernel. Then $S\le T$, $T$ avoids these short shifts, and $\dim T\ge28r-h$. Use the normalized equal superpositions of the disjoint $S$-cosets in $T$ as the logical basis. Each has support $Q$, and $K=|T/S|\ge2^{28r-h-2a}$. For a Weyl error acting on at most two physical blocks, a nontrivial translation component takes every word of $T$ outside $T$, so its compression vanishes. If translation is trivial but the character is nontrivial, its sum over $S$ vanishes by uniformity on the affected at most two blocks. The identity compresses to identity. Thus the Knill–Laflamme conditions for detection of errors on at most two blocks hold, giving distance at least three. Finally $Q<4(32r+1)$ and $2^h<2B$ (the latter follows from ceiling and $B>1$), yielding $K>2^{28r}/[8(32r+1)B]$. ∎

**Coverage:** finite-geometry OA constructions, linear-code quotient methods, the union bound and degeneracy-free Weyl error criteria are known. The specific support distance, binary-linear restricted optimum and simultaneous sparse-logical-basis/dimension guarantee are the candidates; no claim about stronger individual code parameters or exact nonlinear support optimum. The construction supplies no affirmative double-sum QMOA theorem.

---

<a id="result-05"></a>
## 5. GF(9) Hermitian nesting and logical-weight obstructions
Original result file: `05-quantum-codes/gf9-nested-obstructions.md`

# Two restrictions on length-six Hermitian GF(9) codes

Use $K=\mathbb F_3[i]$, $i^2=-1$, with conjugation $x\mapsto x^3$. Codes and duals below are $K$-linear.

**Theorem 1.** No Hermitian self-dual $[6,3,4]_9$ MDS code contains a $[6,2,5]_9$ subcode.

**Proof.** Put a generator in systematic form $[I_3|A]$. Self-duality gives $AA^\dagger=-I_3$, and hence $A^\dagger A=-I_3$. MDS implies every entry of $A$ is nonzero. Each entry norm is 1 or 2. A sum of three such norms equals 2 modulo 3 precisely when exactly one norm is 1. Thus each row and column has exactly one norm-one entry; permuting the last three coordinates places these on the diagonal. Multiplying coordinates by norm-one scalars makes all three diagonal entries 1. The remaining entries all have norm 2. Conjugation of $A$ by a diagonal norm-one matrix (a systematic basis change and a permitted coordinate scaling) normalizes the first two off-diagonal entries of its first row to $1+i$. The remaining four off-diagonal entries each have precisely four choices. The attached exact enumeration tests all $4^4$ candidates; exactly two satisfy $AA^\dagger=-I_3$, and every three columns of their systematic matrices are independent. A two-dimensional subcode is obtained by restricting row coefficients to a hyperplane annihilating a nonzero vector $h$. Its distance is 5 exactly when $h$ and each pair of columns are independent: otherwise the two corresponding zero coordinates are attainable for a nonzero coefficient vector. The three identity columns require all entries of $h$ nonzero, so normalize $h=(1,x,y)$ with $x,y$ nonzero. The script tests all 64 choices for each block; none works. ∎

**Theorem 2.** For the particular Hermitian self-orthogonal $[6,2,5]_9$ code with generator
$$G=\begin{pmatrix}1&1&1&1+i&1+i&1+i\\0&1&2&2+i&2i&1\end{pmatrix},$$
every nonzero logical Weyl index in $S^{\perp_H}/S$ has a representative of weight three. Consequently the rank-nine stabilizer eigenspace contains no three-uniform pure state (indeed its only three-uniform density operator is the normalized projector).

**Proof.** The six ratios of second to first entries are distinct (check arithmetic in $K$); hence any nonzero linear combination of rows vanishes at at most one coordinate. The code is MDS, and the exact script checks Hermitian self-orthogonality. Its Hermitian dual has distance three, since any two columns are independent. Each weight-three support gives precisely one projective line of such dual words. The quotient is two-dimensional over $K$. Subtract a unique combination of generator rows so that the first two coordinates vanish. The third and fourth coordinates then give injective coordinates on the quotient: if both vanish the resulting dual word has weight at most two, thus is zero. Enumerating the 20 three-subsets and the two nonzero normalized coordinates (64 trials apiece) produces representatives of all ten projective quotient lines. Scaling gives every nonzero quotient element. The exact output is `verification/gf9-nested.log`. The Hermitian trace construction identifies the quotient with the logical Weyl operators, a trace-orthogonal basis of operators on the nine-dimensional common eigenspace; all nonidentity logical Weyl expectations vanish for a three-uniform state by the weight-three representatives. Thus its logical state is $I_9/9$. This argument is independent of the common eigenvalue choice, which only changes phases. ∎

**Coverage.** Hermitian MDS and stabilizer constructions are standard, including quantum Singleton and known MDS parameters (Grassl–Rötteler, *Quantum MDS Codes over Small Fields*, arXiv:1502.05267). These are specific nesting and logical-weight obstructions, not nonexistence of an unrestricted state or code with known parameters. Targeted searches for these exact restrictions located no identical statement; priority remains provisional.

---
