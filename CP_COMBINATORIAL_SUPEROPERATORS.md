# Completely positive combinatorial superoperators
Research record: 2026-12-29. Verification: 2026-12-30.

## Scope and conventions

Write $M_d$ for the complex $d$-by-$d$ matrix algebra, with the ordinary, unnormalized Hilbert–Schmidt inner product. Let $D$ be the diagonal projection in the designated basis of $M_v$, with $v\ge2$.
We study the following matrix model, with positive real $r,k$ and real $\lambda$:
$$
S:M_b\longrightarrow M_v,\quad
S(I_b)=rI_v,\quad S^\dagger(I_v)=kI_b,
\quad SS^\dagger(X)=rX+\lambda(\operatorname{Tr}(X)I_v-D(X)).
\tag{1}
$$
The extra condition considered below is complete positivity (CP). This formulation is related to Goedicke's thesis, Definition 4.9, equations (4.4)–(4.6), [thesis](https://d-nb.info/1388280221/34#page=160). Our conventions for the identity action and real parameters are expressly those of (1). It is not the isotropic CP-map model used in the earlier QBD-014–019 records, nor should it be identified with the alternative categorical design composition in [arXiv:2312.09264](https://arxiv.org/abs/2312.09264).

Taking traces and substituting $I_v$ give
$$
 vr=bk,\qquad (v-1)\lambda=r(k-1).
\tag{2}
$$

## 1. Linear maps without the CP assumption

There is a complex-linear map satisfying (1) if and only if $b\ge v$ and $0<k\le v$, with $r,\lambda$ determined by (2).

**Proof.** The right side $G=SS^\dagger$ acts on the scalar subspace, the traceless diagonal subspace, and the off-diagonal subspace by $rk,r-\lambda,r$, respectively. Thus $k\le v$. Its rank is at least $v(v-1)+1>(v-1)^2$, hence $b\ge v$. Conversely let $L:M_v\to M_b$ be a Hilbert–Schmidt isometry sending $I_v/\sqrt v$ to $I_b/\sqrt b$. The positive semidefinite operator $G$ with the displayed eigenvalues admits a positive square root. Let $S=G^{1/2}L^\dagger$. Then $SS^\dagger=G$. The two identities on scalar matrices follow from (2) and the chosen isometry. $\square$

## 2. CP maps: the extreme parameter and rational interpolation

For a CP map, the images $S^\dagger(E_{ii})$ are positive semidefinite and hence their pairwise Hilbert–Schmidt inner products are nonnegative. By (1) these inner products are $\lambda$. Consequently $1\le k\le v$.

At $k=v$, a CP solution exists if and only if there are $v$ unitaries $U_i\in M_b$ such that the identity together with the $v(v-1)$ ordered quotients $U_iU_j^\dagger$ for $i\ne j$ form a pairwise Hilbert–Schmidt orthogonal family. In particular $b\ge v$.

**Proof.** Set $T=S^\dagger/k$, which is unital CP. At $k=v$, $T(E_{ii})$ have equal pairwise inner products equal to their squared norms. They therefore coincide, and their sum is $I_b$; each is $I_b/v$. Factor its positive Choi matrix as $[T(E_{ij})]=[A_iA_j^\dagger]$. The $A_i$ share a right Gram matrix: indeed the exact norm $\|T(E_{ij})\|_F^2=b/v^2$ gives $\operatorname{Tr}(A_i^\dagger A_i A_j^\dagger A_j)=b/v^2$, identical to both diagonal squared Gram norms. Equality in the Hilbert–Schmidt identity gives $A_i^\dagger A_i=A_j^\dagger A_j$. Restrict to the common support, of dimension $b$. Now $A_i=U_i/\sqrt v$, proving necessity of the stated quotient conditions. Conversely define $T(E_{ij})=U_iU_j^\dagger/v$; its Choi matrix is positive, $T(I_v)=I_b$, and quotient orthogonality gives each of (1), (2) for $S=vT^\dagger$. $\square$

For every odd prime power $q\ge v$, the extreme solution exists for $b=mq$, $m\ge1$. Over $\mathbb F_q$, shifts and characters give Weyl unitaries $W_{a,c}$; distinct labels are orthogonal. Choose $v$ distinct labels from $(t,t^2)$. Ordered differences are distinct since the nonzero first difference determines $t-u$, and dividing the second by the first gives $t+u$. Tensoring by $I_m$ preserves orthogonality.

For every rational $k\in[1,v]$, there are infinitely many dimensions $b$ admitting a CP solution. Let $w=(v-k)/(k(v-1))\$. Combine a unital representation $X\mapsto X\otimes I_l$ and an extreme solution $T$ in a block diagonal direct sum, choosing the first block to have dimension $wb$ (a multiple of (v)) and the second dimension $(1-w)b$ (a multiple of an odd prime power (q\ge v)). Choose any sufficiently divisible $b$; omit zero-sized blocks at the endpoints. Each block has normalized trace balance. Their Gram factors give the diagonal/off-diagonal coefficient $b/(vk)$ and the distinct-diagonal coefficient $(b/v-b/(vk))/(v-1)$. These are exactly $T^\dagger T$ required by (1), proving the assertion.

## 3. General necessary inequality and square integer classification

Let $d=b/v$, $p=d/k$, and $h=(d-p)/(v-1)$. For $k>1$, a CP solution necessarily satisfies
$$
\min\left\{
\frac{v(v^2-v+1)}{bk},
1+\frac{v(v-1)}{k-1}\left(\sqrt{vk/b}-1\right)
\right\}\le b.\tag{3}
$$
For $k=1$, a CP solution exists exactly when $v\mid b$. In a square model $b=v=n\ge3$, any CP solution with $k>1$ satisfies
$$
k>n-1+\frac1n.\tag{4}
$$
Thus the only possible integer values in a square model are $1,n$; for $n=2$ only (1) is possible. The endpoint $n$ is attained in the dimensions established below; this statement does not assert it for every $n$.

**Proof.** Normalize $T=S^\dagger/k$. We have $T^\dagger T(E_{ii})=pE_{ii}+h\sum_{j\ne i}E_{jj}$ and $T^\dagger T(E_{ij})=pE_{ij}$ for $i\ne j$. Factor the Choi matrix as $T(E_{ij})=A_iA_j^\dagger$, and put $G_i=A_i^\dagger A_i$. Since $\operatorname{Tr}G_i^2=p=\operatorname{Tr}(G_iG_j)$, all $G_i$ coincide with $G$, of rank $t\le b$. Work on its support. Put $B_{ij}=A_i^\dagger A_j$. Then
$$
\langle B_{ij},B_{kl}\rangle=\langle T(E_{ki}),T(E_{lj})\rangle,
$$
and the matrices $G/\sqrt p$ and $B_{ij}/\sqrt h\;(i\ne j)$ are Hilbert–Schmidt orthonormal. Since $T$ is unital, $\sum_{i,j}B_{ij}B_{ij}^\dagger=vG$. Extending the orthonormal matrices to an orthonormal basis of $M_t$ and summing their products with their adjoints gives
$$
\frac vh(G-G^2)+\frac{G^2}p\preceq tI_t\preceq bI_t.
$$
If $g$ is the maximum eigenvalue of $G$, then $1/k=p/d\le g\le\sqrt p$, because $\operatorname{Tr}G=d,\operatorname{Tr}G^2=p$. The scalar polynomial $f(g)=v(g-g^2)/h+g^2/p$ is concave, since $v/h>1/p$. Therefore $b\ge f(g)\ge\min(f(1/k),f(\sqrt p))$. Substitution yields (3).

In the square case $d=1$, set $N=n(n-1)+1$. The orthonormal family forces $t^2\ge N$, hence $t=n$. If $k\le n-1+1/n$, then $p\ge n/N>1/n$ (with $k>1$); $f(p)=Np\ge n$ while $f(\sqrt p)=1+n(n-1)\sqrt p/(1+\sqrt p)>n$, since $\sqrt p>1/(n-1)$ for $n\ge3$. In the full-rank nonuniform case $g>p$: equality of the largest eigenvalue with the sum of squares of trace-one eigenvalues would force them all equal, contradicting $p>1/n$. Concavity gives $f(g)>n$, contradiction.

For $n=2,k>1$, $t=2$, so $B_{12}$ is invertible. Trace balance gives $\operatorname{Tr} B_{12}=0$, while orthogonality to $B_{21}=B_{12}^\dagger$ gives $\operatorname{Tr} B_{12}^2=0$, contradicting invertibility by the two-dimensional characteristic identity. For $k=1$, $T^\dagger T=d\,\mathrm{id}$ and normalized trace balance imply equality in the CP Schwarz inequality for every $X$: the positive semidefinite difference $T(X^\dagger X)-T(X)^\dagger T(X)$ has zero trace. Thus $T$ is a unital *-representation of $M_v$ in $M_b$; such representations exist precisely when $v\mid b$. $\square$

## 4. Exact constructions in even dimensions

For $n=2^m$, identify labels with $\mathbb F_2^m$, let $i=\sqrt{-1}$, and choose a function $Q:\mathbb F_2^m\times\mathbb F_2^m\to\mathbb Z/4$.
Set
$$
U_a=\sum_x i^{Q(a,x)}|x\rangle\langle x+a|.
$$
These are unitaries. Ordered quotients with different nonzero differences have disjoint shift support; those with fixed $d\ne0$ are orthogonal precisely when the matrices
$$
H_d(a,x)=i^{Q(a,x)-Q(a+d,x+d)}
$$
have orthogonal rows. The order-eight phase table in the accompanying Python verifier supplies one exact example, checked by counting residues modulo four: for every row difference the numbers of 0s and 2s, and of 1s and 3s, coincide.

**Synthesis lemma.** Suppose $F(a,d,x)$ is an $\mathbb F_2$-trilinear form with $F(x,x,x)=0$, and for every nonzero $a,d$ the functional $F(a,d,\cdot)$ is nonzero. Then an order $2^m$ extreme CP solution exists.

**Proof.** We construct $Q$ for which
$$
Q(u,x)-Q(u+d,x+d)-Q(u+a,x)+Q(u+a+d,x+d)
\equiv 2F(a,d,x)+C(u,a,d)\pmod4,
$$
with $C$ independent of $x$. To see this, write the tensor of $F$ in the coordinate basis, with coordinate monomials $a_i d_j x_k$. The condition $F(x,x,x)=0$ means the coefficient parity is zero for each set of distinct indices in a monomial (by uniqueness of square-free multilinear polynomial expansion). Within each such set, the even-parity subspace is generated by differences of tensors that interchange adjacent slots; when there are two distinct indices one must also connect the two different multiplicity patterns. These are supplied by the following phase terms, as seen by expanding bit sums modulo four:
$$
\begin{array}{c|l}
2u_i u_j x_k & 2(a_i d_j+a_j d_i)x_k\\
2u_i x_j x_k & 2a_i(d_j x_k+d_k x_j)\\
u_i x_k\;(i\ne k) & 2a_i(d_i+d_k)x_k
\end{array}
$$
where each expression on the right omits an $x$-independent constant. Adjacent swaps connect all permutations of a fixed multiset, and the third row connects the two multiplicity patterns. Summing these generators supplies $Q$ for any allowed tensor. Each row-pair inner product in $H_d$ is now a constant phase times a nontrivial binary character sum, hence zero. Section 2 gives the required CP solution. $\square$

**Theorem.** For $m\ge2$, if $2\mid m$ or $3\mid m$, then the extreme parameter $k=v=b=2^m$ in (1) is attained.

**Proof.** On $K=\mathbb F_{2^m}$ let $\operatorname{Tr}$ denote the absolute field trace. If $m=2s$, take
$$
F(a,d,x)=\operatorname{Tr}(ad x^{2^{s+1}}).
$$
The diagonal equals the trace of the square of the relative norm to $\mathbb F_{2^s}$, which is zero since the extension has degree two. If $m=3s$, choose a nonzero $c$ with relative trace zero to $\mathbb F_{2^s}$, and take
$$
F(a,d,x)=\operatorname{Tr}(ca d^{2^s}x^{2^{2s}}).
$$
On the diagonal the product after $c$ is the relative norm, so trace transitivity gives zero. In both cases, for nonzero $a,d$ the coefficient of the Frobenius power of $x$ is nonzero; the trace pairing is nondegenerate and the Frobenius map is bijective. Thus the synthesis lemma applies. $\square$

A further square solution at $n=6$ follows using cyclic Weyl operators with labels
$$
\{(0,0),(1,0),(0,1),(1,2),(3,2),(5,3)\}\subset (\mathbb Z/6)^2,
$$
all 30 ordered differences being distinct. At $n=4$, the analogous labels $\{(0,0),(1,0),(0,1),(3,3)\}$ likewise work. These cyclic Sidon seeds are known (see references below). No assertion is made for unrestricted $n=10$, or other dimensions not covered by the constructions.

## Verification and coverage

Run `python verify_cyclic_cp.py` (Python 3, standard library only). The program verifies the fixed eight-dimensional phase table, two cyclic Sidon examples, and independently synthesizes phases by binary tensor elimination for field orders 4, 8, 16 and 64 (both quadratic and cubic at 64). It checks 256,030 exact row-pair identities for synthesized phases. These finite checks supplement the general proofs; they do not replace them.

- The odd-field parabola construction is classical Sidon-set prior art: L. Babai and V. T. Sós (1985), Proposition 5.1 and Remark 5.2, [original paper](https://real.mtak.hu/110564/1/1-s2.0-S0195669885800019-main.pdf).
- The order-4 and order-6 cyclic labels are also known, e.g. the 2019 [discussion of distinct ordered differences](https://math.stackexchange.com/questions/3491165/finding-n-elements-of-mathbbz-n-times-mathbbz-n-such-that-their-differe). They are included for completeness, not as novel seed constructions.
- The model is stored separately from earlier QBD isotropic CP-map result records. The proofs here establish their stated mathematical scope; global priority is not established and no blanket claim of originality is made.
- The order-8 cyclic-label obstruction is also reported in the 2020 follow-up to the cited distinct-differences discussion. The following exact enumeration independently checks the restrictions in orders 8 and 10; it does not establish global novelty or unrestricted nonexistence.


## 5. Restricted cyclic-Weyl exclusions in orders 8 and 10

Let $A$ be a subset of $(\mathbb Z/n)^2$ having distinct ordered differences, for $n=8,10$. The exact maxima are 7 and 9, respectively. Among sets containing zero, there are 35,840 of size 7 at order 8, and 125,280 of size 9 at order 10. Every one of these near-maximum sets satisfies $A+(A-A)=(\mathbb Z/n)^2$. Consequently no such Weyl family of 7 or 9 unitaries can be extended to a full extreme family by adjoining one arbitrary unitary. This does not exclude families using a different, non-Weyl construction: indeed Section 4 gives the unrestricted positive order-8 solution.

**Certificate.** Translate to contain zero. A primitive vector is one whose two coordinates together generate the unit ideal modulo $n$. For $n=8$, a set with no primitive nonzero label lies in the subgroup of even coordinates of size 16; distinct ordered differences imply $|A|(|A|-1)\le15$. For $n=10$, each nonprimitive label lies either in the subgroup of even coordinates or in the subgroup of coordinates divisible by five. Nonzero vectors from different subgroups have primitive difference. Hence, in the absence of any primitive difference, the set lies wholly in one subgroup, of size at most 25. More generally, any primitive difference can be translated to a primitive label. In counting sets through zero, if there is no primitive label but there is a primitive difference at $n=10$, both subgroups contain labels. The ordered difference condition bounds the number in the even subgroup by five and in the other by two (including zero individually), so their union has at most six labels. Thus every candidate of size 7 or 8 at $n=8$, or 9 or 10 at $n=10$, containing zero has a primitive nonzero label. An invertible linear map modulo $n$ sends any such label to $(0,1)$ (complete the primitive vector to a determinant-one basis using the Bezout identity). It suffices to enumerate sorted subsets containing these two fixed labels. For each new label, reject it exactly when an ordered difference is already used or repeats another new ordered difference. This procedure explores all possibilities.

The C++ certificate enumerates normalized sets and checks saturation. At $n=8$ it finds no size-8 set and 3,584 size-7 sets, all saturating; at $n=10$ it finds no size-10 set and 10,800 size-9 sets, all saturating. For the count through zero, let $C_j$ count normalized sets with $j$ primitive nonzero labels and let $P$ count all primitive vectors. By the transitive action of invertible linear maps the number through zero is $\sum_j PC_j/j$. The certificate computes this sum exactly (using common denominator 2520). Translation and invertible linear maps preserve saturation. Full output is in the accompanying log.

Finally, if an additional matrix $V$ extends the unitary Weyl family, the quotients $VW_a^\dagger$ must be orthogonal to each existing quotient and to the identity. By cyclicity of trace and the Weyl multiplication rule, $V$ must be orthogonal to every Weyl operator whose label lies in $A+(A-A)$. Saturation would make $V$ orthogonal to a basis of $M_n$, hence zero, contrary to unitarity.

Run the exact search using a C++17 compiler:
```sh
g++ -O3 -std=c++17 verify_weyl_exclusions.cpp -o verify_weyl_exclusions
./verify_weyl_exclusions
```


**Reproducibility:** the complete module (`cp/`) with scripts and replay logs is included in the [fixed supplementary archive](Historical_Quantum_Research_2026-12-30.zip) and at [Zenodo](https://doi.org/10.5281/zenodo.25791844).
