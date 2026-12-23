# Combinatorial Design

Author: gexi. Version 1.5.0.

All proof notes below are reproduced from the full [versioned archive](Quantum_Combinatorial_Results_v1.5.0.zip). Paths to associated code and data refer to the original archive layout. The complete original folder structure, verification scripts, and checksums are retained in the ZIP.

<a id="result-01"></a>
## 1. Three-wise independence and mixed-level capacity
Original result file: `04-combinatorial-design/three-wise-capacity.md`

# Orthogonal-factor capacity with three-wise independent parent variables

On a finite probability space let $X_i$ be uniform on $r_i$ levels, with every three (or fewer) mutually independent. Put $\mathcal A=\mathbb R1\oplus\bigoplus_i V_i$, where $V_i$ is the zero-mean space of functions of $X_i$. For an allowed balanced $p$-level factor every level indicator must belong to $\mathcal A$. Let $\operatorname{cap}_p$ denote the maximum cardinality of a mutually orthogonal family of such factors. For $p\ge3$, write $J=\{i:r_i=p\}$ and $\mathcal A_>=\mathbb R1\oplus\bigoplus_{r_i>p}V_i$. Then
$$\operatorname{cap}_p(\mathcal A)=|J|+\operatorname{cap}_p(\mathcal A_>).$$

**Proof.** Let a level indicator be $I=1/p+\sum_i g_i(X_i)$ with $Eg_i=0$. Write $h_j=E(I|X_j)=1/p+g_j(X_j)$ and $\nu_i=E g_i^2$. Conditional variance, using three-wise independence, yields $h_j(1-h_j)=\sum_{i\ne j}\nu_i$. If $h_j$ is nonconstant, its two possible values are $a,1-a$ with $0\le a<1/2$. Let $b$ count the high values. Because the mean is $1/p<1/2$, $b<r_j/2$; the mean equation reads $(r_j-2b)a=r_j/p-b$. For $r_j\le p$ nonconstancy requires $b\ge1$, which forces $r_j=p,b=1,a=0$. Then conditional variance vanishes, all other $g_i$ vanish, and $I$ is an original singleton level of $X_j$. Therefore every level either is a singleton of a parent with $r_j=p$, or belongs entirely to $\mathcal A_>$. A singleton and any such higher-space indicator intersect with probability $1/p^2$ by pairwise independence and linearity, so cannot be levels of one factor. Singletons of different parents likewise intersect. Every allowed factor is consequently one of the original $p$-level parents (up to relabeling), or belongs entirely to the larger-level space. These classes are mutually orthogonal, proving the capacity equality. ∎

**Coverage:** full-product Boolean degree-one classification and OA contrast-space orthogonality are established. This proof uses only three-wise independence and heterogeneous parent levels. Exact matching literature was not located in targeted comparison; status is candidate, not absolute priority.

---

<a id="result-02"></a>
## 2. Refined OA capacities
Original result file: `04-combinatorial-design/refined-oa-capacity.md`

# Capacity in uniformly refined orthogonal arrays

Let the base be a strength-two $\mathrm{OA}(N,m+1,q,2)$ ($q\ge2,m\ge1$) with columns $T,B_1,\ldots,B_m$. Replicate each labelled row $s$ times. Let $D=(T,k)$ where $k$ is the replica index. On the uniform replicated rows let $\mathcal A_s=\{a(D)+\sum_j u_j(B_j)\}$, with each $u_j$ centered. A balanced $q$-level factor is allowed when all its level indicators lie in $\mathcal A_s$; let $\operatorname{cap}_q$ be maximum size of a mutually orthogonal family of allowed factors. Write $\kappa_q(qs)$ for maximum size of mutually orthogonal balanced $q$-level factors on $qs$ equally weighted points.

**Boolean fiber reduction.** Let $I=a(D)+w$, $w=\sum_j u_j(B_j)$. On each $T$ fiber the mean of $w$ is zero by strength two. If $w$ is not constant there, being Boolean forces its two values to differ by exactly one and every replica to use the same unique translation making them 0 and 1. Thus on such a fiber the selected rows do not depend on replica. On constant fibers $w=0$, $I$ selects entire replica strata. Let $R$ count selected base rows in nonconstant fibers, and $A$ count selected replica strata in constant fibers. With $\ell=N/q$,
$$sR+\ell A=\ell s.$$
If $w$ is nonzero then some nonconstant fiber exists and $R>0$.

## Coprime replication

If $\gcd(s,\ell)=1$, then $\operatorname{cap}_q(\mathcal A_s)=m+1$.

**Proof.** For nonzero $w$ the identity implies $A<s$, and divisibility implies $A=0$, so the indicator descends entirely to the base. For $w=0$ the indicator is $D$-type. Strength two ensures $q\mid\ell$, hence $q$ is coprime to $s$. Two orthogonal factors each containing a $D$-type level would need their respective selected strata to intersect in exactly $s/q$ strata, impossible. At most one such factor exists. Others are entirely base-descending and their $(q-1)$-dimensional contrast spaces lie in the $(m+1)(q-1)$-dimensional base contrast space. There are at most $m+1$. If there are $m+1$, they exhaust that space; an exceptional factor would be orthogonal to $T$, in particular its $D$-type level would need exactly $s/q$ selections in each $T$ fiber, again impossible. This gives the upper bound, and the original base columns attain it. ∎

## Index-one high-order nets

If $N=q^2$ and $q>m^2$, then
$$\operatorname{cap}_q(\mathcal A_s)=\kappa_q(qs)+m,$$
with each allowed factor either wholly $D$-type or a relabeling of an original $B_j$.

**Proof.** In the fiber reduction assume $w\ne0$ and take a selected nonconstant base point $x$. Let $t$ count selected points in its $T$ fiber, and $n_j(b)$ count selected points with $B_j=b$ across nonconstant fibers. Conditional expectations using $T\perp B_j$ and pairwise independence imply $a(T(x),k)=t/q$ and $u_j(b)=n_j(b)/q-R/q^2$: the constant-fiber replica-stratum selection contributes identically to each $B_j$ conditional mean and the unconditional mean. Hence
$$q+mR/q=t+\sum_j n_j(B_j(x))\le R+m$$
because $x$ contributes $m+1$, other points in its $T$ fiber contribute one, and all others at most one (index one forbids sharing two parent levels). Also $R\le q$ by balance. As $q>m^2\ge m$, the inequality forces $R=q$, $A=0$, and equality in the counting: every two selected points agree in some parent coordinate. They form a $q$-clique in the OA net graph. If no line contains the clique, each line containing some clique points contains at most $m$ of them, since a point off that line can meet it via the other $m$ directions at most once each. Counting lines through a clique point then bounds the clique size by $1+(m+1)(m-1)=m^2$, contradiction. Thus the descending level is a full original line, necessarily a $B_j$ line if $w\ne0$. Lines of distinct original columns intersect; a $B_j$ line also intersects any nonempty $D$-type level (each $T$ fiber has exactly one point on it for every replica). So a full allowed factor is wholly $D$-type or wholly a relabeling of one $B_j$. All $B_j$ are orthogonal to each other and to all $D$-type factors; the latter have exact capacity $\kappa_q(qs)$. ∎

## Strength-three base, any replication

For a base of strength three, for every $s\ge1$,
$$\operatorname{cap}_q(\mathcal A_s)=\kappa_q(qs)+m.$$

**Proof.** For $q\ge3$ apply three-wise capacity (`three-wise-capacity.md`, in the complete archive) to the parent variables $D,B_1,\ldots,B_m$, which are three-wise independent (replica independent). If $s>1$ only $D$ has more than $q$ levels, giving the formula; if $s=1$ all are equal. For $q=2$, in the Boolean fiber reduction $\operatorname{Var}(w|T)=\sum_j E u_j^2$ is independent of $T$ by strength three. If $w\ne0$, all fibers are nonconstant, so the binary indicator and its complement descend to the base; otherwise both are $D$-type. Let $b$ count the base-descending factors not classified as $D$-type. Each has a one-dimensional contrast space, so $b\le m+1$. If $b\le m$, the claimed upper bound follows immediately. If $b=m+1$, their contrasts exhaust the base contrast space and force all $D$-type factors to be orthogonal to the base $T$, leaving at most $\kappa_2(2s)-1$ such factors. In all cases the upper bound is attained by taking the $B_j$ and an optimal $D$-type family. ∎

**Coverage:** the index-one net clique threshold $q>m^2$ is a known strict Erdős–Ko–Rado result for OA nets. It is used only as a tool (the simple line-count proof above is included for independence); the replica reduction and the stated exact restricted capacities are the specific contributions. The comparison to all replacement/capacity literature is incomplete. No unrestricted mixed orthogonal-array capacity or affirmative quantum-array existence is asserted.

## Latin-square base, all orders at least three

For a Latin-square array $\mathrm{OA}(q^2,3,q,2)$ with columns $T,B,C$, every $q\ge3$ and $s\ge1$ satisfy
$$
\operatorname{cap}_q(\mathcal A_s)=\kappa_q(qs)+2.
$$

**Proof.** The lower bound uses an optimal family on $D$ together with $B,C$; the high-order net proof above applies for $q\ge5$. Its first part, through the $q$-clique deduction, uses only $q>m=2$. Thus every allowed level is $D$-type or a full replicated $q$-point clique, not a $T$ line.

For $q=3$, a non-$D$ level meets at least two $T$ rows. Every disjoint $D$-type level lies in the remaining at most one row and, by balance, occupies the whole row. Hence any factor not wholly $D$-type descends entirely to the base. Its contrast space has dimension 2 in the 6-dimensional sum $V_T\oplus V_B\oplus V_C$. At most three such factors can be mutually orthogonal. If at most two, the claimed bound follows because the wholly $D$-type factors number at most $\kappa_3(3s)$. If three, their contrasts fill the base space; wholly $D$-type factors are then orthogonal to $T$ on the $3s$ equally weighted $D$ values, so their number is at most $\kappa_3(3s)-1$.

For $q=4$, any clique other than a line has at most two points on each line: an outside point can match that line via the other two directions at most twice. The six edges of its complete graph must be partitioned among the three directions into three perfect matchings (each direction accounts for at most two edges). Thus it is an intercalate (a $2\times2$ subsquare with exactly two symbols). Every order-four Latin square is isotopic to either the $\mathbb Z_4$ or $\mathbb F_2^2$ addition table. For completeness, the finite certificate (`verify_latin4.py`, in the complete archive) lists the four reduced squares by exact enumeration and checks isotopy to the two tables by row and column permutations and symbol relabelling.

For the cyclic table an intercalate has both row and column pairs equal to cosets of the order-two subgroup. For the elementary abelian table both pairs are cosets of the same one-dimensional subgroup: equality of the two diagonal symbols forces the row and column differences to agree. Two intercalates of different directions in the latter table always meet in exactly one point, since their row cosets and their column cosets each meet in one point. Thus disjoint intercalates have the same direction.

Classify allowed factors into: wholly $D$-type; mixed factors including both $D$-type and non-$D$ levels (H); and factors with no $D$-type levels (Q). A mixed factor cannot contain a $B$ or $C$ line, as those meet every $D$-type level. Its non-$D$ levels are disjoint intercalates. In a row pair occupied by one intercalate, any remaining points must be covered by the complementary intercalate, not by a $D$-type level which selects an entire row at some replica. Thus a mixed factor consists of two intercalates in one row pair and two $D$-type levels on the other row pair (the latter need not be whole rows). Its contrast space contains the nonzero $T$-contrast of the occupied pair against the other pair.

Without any H factor, the Q factors descend to the base, so there are at most three, by the dimension $9=3(4-1)$. If three, they exhaust the base space and reduce the $D$-type capacity by at least one, as in order three.

With an H factor, orthogonal Q factors cannot have a $B$ or $C$ line level: intersection with an intercalate must be exactly one bottom point (equivalently $s$ replicated points), but those lines meet an intercalate in zero or two. Hence each Q factor is a partition into four intercalates of one direction, and its contrast space contains the associated nonzero $T$-contrast. Two non-$D$ factors of the same direction cannot be orthogonal, because their contrast spaces contain the same nonzero vector up to scaling. In the cyclic case there is only one direction, so at most one non-$D$ factor. In the elementary abelian case there are three directions, whose $T$-contrasts are the three nontrivial real characters, forming a basis of $V_T$. Thus at most three non-$D$ factors, and if three, their contrasts contain all of $V_T$. Again all wholly $D$-type factors together with $T$ form an orthogonal family on the $4s$ equally weighted values of $D$. Combining the at-most-two case with the three-factor case proves the bound $\kappa_4(4s)+2$. ∎

**Additional coverage boundary:** Latin-square graph clique/intercalate facts and the order-four isotopy classification are known. Targeted searches for uniformly replicated Latin-square OA factor capacities did not find this exact small-order extension of the restricted replicated-space formula. It is retained only in this restricted function space, not as an unrestricted OA maximum and not as a new classification of Latin squares.

---

<a id="result-03"></a>
## 3. Four-wise independence and orthogonal-factor capacity
Original result file: `04-combinatorial-design/four-wise-independence.md`

# R7. Four-wise independence and restricted capacity additivity

Let $p\ge2$ be an integer and let finite variables $X_i$ be jointly independent in every subcollection of at most four, and let $U_i$ be their centered real function spaces. In $\mathcal A=\mathbb R1\oplus\bigoplus_i U_i$, call an equal-probability $p$-level factor allowed if its level indicators belong to $\mathcal A$. Define capacity as the maximum number of pairwise independent allowed factors. An indicator $I=c+\sum_i g_i(X_i)$ obeys $I^2-I=0$. For $i\ne j$ multiply this identity by $g_i g_j$ and take expectation. Four-wise independence and centering leave only $2E[g_i^2]E[g_j^2]=0$. Thus at most one block participates. Indicators from distinct blocks have positive joint probability and cannot be disjoint levels of one factor. Each factor therefore comes from a single block; factors in different blocks are independent, so capacity is exactly $\sum_i\operatorname{cap}_p(\mathbb R1\oplus U_i)$.

Three-wise independence does not force the indicator conclusion. Take three independent uniform signs $X_1,X_2,X_3$ and $X_4=X_1X_2X_3$. These four variables are three-wise independent. The function $f=(X_1+X_2+X_3-X_4)/2$ takes only the values $\pm1$ and is balanced. Its correlation with each of the first three variables is $1/2$, and with the fourth is $-1/2$. Hence the indicator $(1+f)/2$ lies in the allowed space but cannot depend on one block. This counterexample does not assert failure of every three-wise capacity formula.

## Literature comparison (2026-12-22)

Degree-one Boolean function classifications on product spaces are background.

Four-wise independence and the three-wise counterexample are stated with explicit proofs; additional historical comparison desirable.

---

<a id="result-04"></a>
## 4. Positive weighted projective toric designs with swap symmetry
Original result file: `04-combinatorial-design/toric-designs.md`

# R5. Positive weighted projective toric designs with coordinate-swap symmetry

A projective toric 4-design in $\mathbb T^4/\mathbb T$ has distinct nodes $z_j$ with positive weights $w_j$ summing to 1 and vanishing characters of every nonzero zero-sum integer exponent of positive mass at most 4. If its node set is invariant under a coordinate transposition, then its node count is at least 57.

Use $B_2=\{u\in\mathbb Z^4:\sum u_i=0,\sum\max(u_i,0)\le2\}$, of size 55. With $F_{u,j}=\sqrt{w_j}z_j^u$, character orthogonality gives $FF^*=I_{55}$ and at least 55 nodes. Average the weights under the transposition $\tau=(12)$, preserving positivity and all moments. It fixes 11 characters. The Gram matrix is real because $B_2=-B_2$. For 56 nodes, $F^*F=I-tt^T$ for some real unit vector $t$. The induced node permutation has $t$ as an eigenvector with eigenvalue $\varepsilon=\pm1$, so the number of fixed nodes is $11+\varepsilon$. The diagonal gives $55w_j=1-t_j^2$.

Set $x=\Re(z_1\bar z_2)$. Fixed nodes are exactly those with $x=1$. The kernel between a node and its transposed node is

$$f(x)=16x^4+32x^3+20x^2-8x-5.$$

Indeed multiplicities of $u_1-u_2$ from -4 through 4 are $1,4,9,8,11,8,9,4,1$. The only roots in $[-1,1]$ are $\alpha\in(-1/2,-2/5)$ and $\beta\in(9/20,1/2)$; the polynomial is negative between them. To check this, substitute $v=x+1/2$, giving $16v^4-4v^2-12v+1$, strictly decreasing on $x\le0$ since $64v^3-8v-12<0$ for $|v|\le1/2$, while on $x\ge0$ the second derivative of $f$ is positive. Signs at the four stated rational endpoints establish the intervals. Design moments give $E[x]=E[x^3]=0$, $E[x^2]=1/2$, $E[x^4]=3/8$.

For a nonfixed node, the Gram entry gives $w_j f(x_j)=-\varepsilon t_j^2$. If $\varepsilon=1$, all nonfixed $|x|\le1/2$, and fixed mass $p\le12/55$. The second moment demands $1/2\le p+(1-p)/4$, hence $p\ge1/3$, impossible. If $\varepsilon=-1$, the ten fixed nodes have $t_j=0$ and mass $p=2/11$. Nonfixed nodes lie outside $(\alpha,\beta)$, so $g(x)=(x+2/5)(x-9/20)(x+9/10)^2\ge0$ there. Yet the four moments give $E[g]=312/625$, $g(1)=27797/10000$; hence the nonfixed contribution is $312/625-(2/11)(27797/10000)=-31/5000$, impossible.

For 55 nodes, $F$ is square unitary, all weights equal $1/55$, and the node permutation is similar to the character permutation, giving exactly 11 fixed nodes. Nonfixed entries force $f(x)=0$, so $|x|<1/2$. Then $E[x^2]\le11/55+(44/55)/4=2/5$, a contradiction. This proves the symmetric-class bound. It does not exclude arbitrary asymmetrical 55- or 56-node designs and does not prove that 57 is achievable.

## Literature comparison (2026-12-22)

Iosue et al., [arXiv:2311.13479](https://arxiv.org/abs/2311.13479), general character-space bounds; Kovačević, [arXiv:2607.21037](https://arxiv.org/abs/2607.21037), root-lattice and B-set bounds.

For a finite subgroup or coset support without a swap requirement, Kovačević’s Corollary 6.1 gives a lower bound of 57. Every abelian group of order 57 or 58 is cyclic. Enumeration of 27,720 and 29,260 translated four-element subsets {0,a,b,c} at these orders, respectively, finds no set with all 35 sums i a+j b+k c (i,j,k nonnegative, i+j+k≤4) distinct modulo the order. At order 59 the subset {0,1,5,24} has all 35 sums distinct, giving the exact finite-group benchmark 59 through the character construction. The present theorem concerns general positive weighted nodes with swap symmetry, not finite subgroups alone. The subgroup benchmark is not a swap-symmetric attainment or an unrestricted optimality result. Full literature comparison remains open.

---

<a id="result-05"></a>
## 5. Classical IrMOA arithmetic obstruction
Original result file: `04-combinatorial-design/ir-moa-arithmetic-obstruction.md`

# Seven-column classical IrMOA: arithmetic obstruction

For a strength-two classical irredundant mixed orthogonal array with dimensions $(m,d,d,q,q,q,q)$, $m\ge2$, $2\le d\le q$, a necessary condition is
$$\operatorname{lcm}(md,mq,d^2,dq,q^2)\le d^2q^2\min(m,q).$$
If $\gcd(d,q)=1$, it is equivalent to
$$\operatorname{lcm}(m,dq)\le dq\min(m,q).$$

**Proof.** Each pair of columns of sizes $a,b$ contains every ordered symbol pair equally often, so $ab$ divides the row count $R$. Irredundancy means deleting any two columns leaves distinct rows. Deleting the first and one $q$-column gives $R\le d^2q^3$; deleting two $q$-columns gives $R\le md^2q^2$. Combine with the common multiple requirement. When $d,q$ are coprime, the lcm on the left factors as $dq\operatorname{lcm}(m,dq)$ by prime valuations. For example $(21,4,5)$ violates the inequality since $\operatorname{lcm}(21,20)=420>100$. ∎

**Coverage:** elementary specialization of classical divisibility and irredundancy bounds, not an independent strong originality claim. It rules out only classical equal-weight IrMOA, not QMOA or general quantum constructions. It is retained as a proved structural comparison, without any affirmative QMOA existence theorem.

---

<a id="result-06"></a>
## 6. Three-color quotient label capacity and common-kernel rigidity
Original result file: `04-combinatorial-design/three-color-label-capacity.md`

# Three-color label capacity in a five-dimensional quotient

**Theorem.** Let $Z\subset\mathbb F_5^5$ have three colors. Distinct labels are distinct modulo the all-ones vector $\mathbf1$. If the difference of two distinct labels is $te_i+\lambda\mathbf1$, require $\lambda=0$ and different colors. Then $|Z|\le343$.

**Proof.** Put $m=|Z|$, $Q=\mathbb F_5^5/\langle\mathbf1\rangle$, $\omega=e^{2\pi i/5}$. Each of 125 lines of any coordinate direction in $Q$ contains at most three labels, so $m\le375$. Write $A(w)=|\sum_{z\in Z}\omega^{w\cdot z}|^2$, $h=w\cdot\mathbf1$, $j(w)=\#\{i:w_i=0\}$. Put $T_i$ equal to the sum of squared occupancies of the 125 lines of direction $i$, and $T=\sum_iT_i\le15m$. Character summation on $w_i=0,w\cdot\mathbf1=h$ has annihilator (of its direction space) $\langle e_i,\mathbf1\rangle$. The label condition removes the $\mathbf1$ component of any contributing difference, so for every $h$,
$$\sum_{w\cdot\mathbf1=h}j(w) A(w)=125T.$$

For each pair of coordinate directions there are 25 quotient planes, a total of 250. In each plane let $n$ be occupancy, and split labels into actual planes according to the remaining three absolute coordinates; their occupancies are $n_c$. Define $Y=\sum n^2$, $X=\sum n_c^2$, $L=Y-X$. Character summation for $w_i=w_j=0$ with and without $h=0$ gives respectively
$$\sum_{h=0}\binom{j(w)}2 A(w)=25Y,\qquad\sum_w\binom{j(w)}2 A(w)=125X.$$
For $h\ne0$, $\binom j2\le j+2\mathbf1_{j=4}$. Subtract the sums and use the identity for $T$, giving $4Y-5L\le20T+(2/25)C_4$ where $C_4=\sum_{h\ne0,j=4}A(w)$. If $N_{ia}$ counts labels with coordinate $i$ equal to $a$, then $C_4=\sum_i(5\sum_a N_{ia}^2-m^2)$. Along a quotient line in direction $i$ actual labels differ only at $i$, so $N_{ia}\le125$. For $250\le m\le375$ convexity yields $\sum_aN_{ia}^2\le31250+(m-250)^2$ by filling entries up to 125. Consequently
$$4Y-5L\le300m+2(31250+(m-250)^2)-\tfrac25 m^2.\tag{1}$$

A quotient plane is a $5\times5$ grid of degree at most three in each row and column. Regard occupied cells as bipartite edges. In a connected component all remaining three absolute coordinates are identical, by the label condition. Hence $\ell=n^2-\sum_c n_c^2\le n^2-\sum_D |E(D)|^2$. If disconnected, a component using $a$ rows, $b$ columns leaves at most $5-a,5-b$ for the other components. The upper bound for total edges is
$$\min(ab,3a,3b)+\min((5-a)(5-b),3(5-a),3(5-b)).$$
For $1\le a,b\le4$ its matrix is $(13,11,9,6;11,13,12,9;9,12,13,11;6,9,11,13)$. Thus $n\ge14$ implies connectedness. Three or more nonempty components allow at most $3^2+1+1=11$ edges: positive row/column sizes sum to at most five on both sides and the maximum dot product is attained by placing both excesses on one component. At $n=13$ disconnected components must be two, with edge counts $12,1$ or $9,4$, as the diagonal entries attaining 13 in the matrix show. Thus $\ell\le72$ for $n=13$; at $n=12$ at most two components likewise give $\ell\le72$. At $n\le11$ there are at most five components, so Cauchy yields $\ell\le4n^2/5$. Since $n\le15$, these cases give
$$4n^2-5\ell\ge292n-3480+176\mathbf1_{n\text{ even}}.$$
Indeed at 15,14 equality holds, at 13 the bound is 316, at 12 the lower bound 216 exceeds the base 24 by 192, and at $n\le11$ the left side is nonnegative while the right side is negative. Summing over 250 planes with $\sum n=10m$ gives
$$4Y-5L\ge2920m-870000.$$
For $345\le m\le375$ this exceeds (1) (at 345 the difference is 960 and increases on the interval by differentiating the difference). At $m=344$ each direction pair has 25 plane sizes with even sum, so at least one size is even, giving ten additional terms of at least 176. The resulting lower bound 136240 exceeds the upper bound $136037.6$. Thus $m\le343$. ∎

No attainment at 343 is asserted. This is a bound for the stated colored quotient labels, not for general quantum arrays. Fourier orthogonality and bounded-degree grid counting are standard; targeted searches did not locate this precise bound.

## Rigidity of a common-kernel three-branch model

Let $\Gamma$ be the 5-cycle adjacency over $\mathbb F_5$, $P_i=\langle e_i,\Gamma e_i\rangle$, and $M_0=\Gamma\operatorname{diag}(v)-\operatorname{diag}(\Gamma v)$ with $v=(1,1,2,1,1)$. Suppose $M_1,M_2$ are linear maps with the same kernel $\langle\mathbf1\rangle$. Let $Z$ have distinct quotient labels. Assume for each nonzero label difference $\Delta$ and every $i$, whenever $M_b\Delta\in P_i$, at least one other $M_c\Delta$ equals $M_b\Delta$. This is the necessary condition from vanishing one-site graph-basis cross terms for three equal-nonzero-modulus branches: a Weyl supported on $i$ has a nonzero cross matrix element exactly at its graph-label shift, so a singleton nonzero term cannot cancel. Constant branch offsets do not affect differences.

**Theorem.** If $|Z|>125$, then $M_0=M_1=M_2$.

**Proof.** The weighted reference map has kernel equal to the constants because the recurrence $v_iv_{i+1}(z_{i+1}-z_i)$ is constant around the cycle and $\sum_i(v_iv_{i+1})^{-1}=4$ in $\mathbb F_5$. Its image lies in $v^\perp$, and its quotient image has dimension four. Also $M_0 e_i=v_i\Gamma e_i-(\Gamma v)_i e_i$ is nonzero; $P_i\cap v^\perp$ is one-dimensional since $v_i\ne0$. Hence $E_0=M_0^{-1}P_i$ on $Q$ is the coordinate direction $\langle e_i\rangle$. For any $b$, $E_b=M_b^{-1}P_i$ has dimension one or two by injectivity on $Q$ and dimension intersection. Every one-dimensional direction contains a selected nonzero difference by the pigeonhole principle on its 125 parallel lines. Thus $M_0$ agrees on $E_0$ with another map, say $M_1$. If $M_2$ does not agree there, a selected difference in $E_2$ must match $M_1$ and cannot lie in $E_0$. Therefore $E_1$ is two-dimensional. On $E_1$, the equality subspaces with $M_0$ and with $M_2$ are each of dimension one (the latter cannot contain $E_0$). All selected differences in $E_1$ lie in this union of directions. In a coset of $E_1$, three points with differences in two distinct directions from a fixed point would give a difference in neither, impossible. Thus each of 25 cosets holds at most five selected labels, contradicting $|Z|>125$. All three maps agree on $E_0$ for every $i$; these directions span $Q$, proving the result. ∎

The reference map is the weighted map just specified, not the unweighted 5-cycle Laplacian. The result requires the common kernel, the fixed graph and the precise cross-term condition.

---
