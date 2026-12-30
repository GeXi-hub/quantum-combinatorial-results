# Mixed quantum MDS codes with a common orthogonal-array support

Research record dated 2026-12-26; curated and verified for incremental release 2026-12-30. This record concerns a specified support model, not an unrestricted length bound for mixed quantum codes.

## Model and exact distance criterion

Let \(q\ge4\) and let \(A\) be an index-one orthogonal array \(OA(q^3,6,q,3)\). Its rows \(x\) are six-tuples on an alphabet of size \(q\). Every three columns project bijectively onto all triples, and hence distinct rows differ in at least four coordinates. Put \(D=2^r\), \(r\ge1\), and choose a unitary \(U_x\in U(D)\) for every row. Define the isometric encoder
\[
V|\psi\rangle=q^{-3/2}\sum_{x\in A}|x\rangle\otimes U_x|\psi\rangle .
\]
Its physical dimensions are \(q^{[6]}2^{[r]}\), where brackets indicate repetitions, and its logical dimension is \(D\). For a subset \(S\) of classical coordinates and a tuple \(a\) on them, write \(A(S,a)=\{x\in A:x_S=a\}\).

**Lemma.** The image code has distance at least four if and only if for every nonidentity Hermitian \(r\)-qubit Pauli string \(P\) and every \(S,a\) with \(|S|+\operatorname{wt}(P)\le3\),
\[
\sum_{x\in A(S,a)}U_x^\dagger P U_x=0. \tag{1}
\]

**Proof.** The orthogonal computational basis \(|x\rangle\) makes \(V^\dagger V=I_D\). The Knill–Laflamme criterion for detection of all operators supported on at most three sites is \(V^\dagger O V=\lambda(O)I_D\). It suffices to use classical matrix units and Hermitian Pauli strings on the remaining sites. Since different rows have distance at least four, the classical matrix unit has no surviving off-diagonal row contribution. Diagonal matrix units yield precisely the fiber sum divided by \(q^3\). The sum has trace zero when \(P\ne I\); therefore a scalar sum must be zero. For \(P=I\) the sum is a scalar automatically. This proves the equivalence.

The code meets the mixed-alphabet Singleton bound for distance four: partition into two disjoint triples of the six \(q\)-level sites and the remaining \(r\) qubits. For clarity, purify a maximally mixed logical state with a reference \(R\). Each correctable triple, say \(A\) or \(B\), is decoupled from \(R\). Purity and subadditivity yield \(S(R)+S(A)=S(BC)\le S(B)+S(C)\) and \(S(R)+S(B)\le S(A)+S(C)\), where \(C\) consists of the qubits. Adding gives \(S(R)\le S(C)\le r\log 2\). As the isometry has dimension \(2^r\), equality holds. Distance cannot be five or greater: for \(r\ge2\), use disjoint sets of four sites consisting of the six \(q\)-sites and two qubits, leaving at most \(r-2\) qubits, giving \(D\le2^{r-2}\). For \(r=1\), a partition into three and four correctable sites would give \(S(R)\le0\). Thus its parameters are exactly \(((6+r,2^r,4))_{q^{[6]}2^{[r]}}\).

Let \(R_2(6,q)\) denote the largest attainable \(r\) in this model (zero if no positive \(r\) is attained).

## Theorem 1. Length bound for arbitrary row unitaries

\[
R_2(6,q)\le\left\lfloor\frac{(q-1)(q-4)}3\right\rfloor. \tag{2}
\]

**Proof.** Fix one classical coordinate \(i\) and one of its symbols. The corresponding fiber \(B\) has \(q^2\) rows, and deletion of coordinate \(i\) gives a strength-two array on the other five coordinates. Work in \(\bigoplus_{x\in B}\mathbb C^D\). Identify the alphabet with an abelian group of order \(q\) and take its \(q-1\) nontrivial characters \(\chi\). Consider the maps
\[
T_0\psi=q^{-1}(U_x\psi)_{x\in B},\quad
T_{j,\chi}\psi=q^{-1}(\chi(x_j)U_x\psi)_{x\in B}\quad(j\ne i),
\quad T_P\psi=q^{-1}(P U_x\psi)_{x\in B},
\]
where \(P\) ranges over the \(3r\) single-qubit nonidentity Paulis. Each is an isometry. Orthogonality between the character maps follows from strength two. Orthogonality between the Pauli maps follows from (1), since \(P^\dagger Q\) is a scalar multiple of a nonidentity Pauli of weight at most two for distinct \(P,Q\). Orthogonality between a character map and a Pauli map follows by grouping \(x\) by \(x_j\) and applying (1) with \(S=\{i,j\}\). Orthogonality to \(T_0\) follows from the same arguments. Thus there are \(1+5(q-1)+3r\) mutually orthogonal \(D\)-dimensional subspaces inside dimension \(q^2D\). Dividing by \(D\) proves (2).

The upper bound applies to the entire common-support model, including entangling row unitaries. It is the ordinary mixed Rao counting bound in the product-Pauli special case; it does not assert that all distance-four quantum codes on the same physical dimensions have such a support.

## Theorem 2. A finite-field construction

Let \(q=4^m\), \(m\ge1\), and put \(W=\mathbb F_q^3\), viewed as a \(3m\)-dimensional \(\mathbb F_4\)-space. Take six vectors \(h_i\) of \(\mathbb F_q^3\), any three independent. For example take six distinct representatives from
\[
\{(1,t,t^2):t\in\mathbb F_q\}\cup\{(0,0,1),(0,1,0)\}.
\]
In characteristic two every three are independent by the Vandermonde determinant (for the two extra points or either single extra point, the corresponding determinants reduce to a nonzero difference or its square, or to 1). Set \(x_i(v)=h_i\cdot v\). These rows are an index-one array of strength three. In the \(\mathbb F_4\)-linear dual \(W^*\), set
\[
E_i=\{v\mapsto\mathrm{Tr}_{\mathbb F_q/\mathbb F_4}(\alpha x_i(v)):\alpha\in\mathbb F_q\}.
\]
Every \(E_i\) has dimension \(m\) and any three have direct sum \(W^*\), by trace nondegeneracy and independence of the corresponding \(h_i\).

Choose \(r\) distinct one-dimensional \(\mathbb F_4\)-subspaces \(L\) of \(W^*\) satisfying:

1. No \(L\) is contained in any \(E_i+E_j\) for \(i\ne j\).
2. The images of the \(L\)'s in \(W^*/E_i\) are distinct one-dimensional subspaces for every \(i\).
3. Any three \(L\)'s span dimension three.

Then a mixed quantum MDS code \(((6+r,2^r,4))_{q^{[6]}2^{[r]}}\) exists in the model above.

**Proof.** For each \(L\) take a nonzero spanning functional \(f_L\). Identify \(\mathbb F_4\) with \(\mathbb F_2^2\), and let \(W(a)\) be the corresponding four Pauli labels, up to irrelevant phases. Define \(U_v=\bigotimes_L W(f_L(v))\). For any nonidentity Pauli supported on \(J\), its conjugation by \(U_v\) multiplies it by a character of the form
\[
(-1)^{\mathrm{Tr}_{4/2}(\sum_{L\in J}\alpha_L f_L(v))},\quad \alpha_L\in\mathbb F_4^\times .
\]
Indeed Pauli commutation is the nondegenerate alternating bilinear form on \(\mathbb F_2^2\); every nonzero linear functional on \(\mathbb F_4\) is trace pairing with a unique nonzero \(\alpha_L\).

If \(x_S=a\) is fixed, the corresponding fiber of \(W\) is an affine coset of \(\bigcap_{i\in S}\ker x_i\). Its annihilator over \(\mathbb F_4\) is \(\sum_{i\in S}E_i\); trace-to-\(\mathbb F_2\) of a nonzero \(\mathbb F_4\)-linear functional is nontrivial on that subspace unless the functional vanishes there. The character sum is therefore zero unless \(\sum_{L\in J}\alpha_L f_L\in\sum_{i\in S}E_i\). Such membership is impossible when \(|J|+|S|\le3\): for one Pauli and at most two classical coordinates use condition 1; for two Paulis and at most one classical coordinate use condition 2 and distinct lines; for three Paulis and no classical coordinate use condition 3. Equation (1) and the Singleton argument complete the proof.

### Corollary. Infinite family with an explicit sufficient range

For \(q=4^m\ge64\),
\[
R_2(6,q)\ge\lfloor q^{3/2}/5\rfloor.
\]
Consequently every integer \(1\le r\le\lfloor q^{3/2}/5\rfloor\) gives the exact distance-four parameters above.

**Proof.** There are \((q^3-1)/3\) projective points in \(W^*\). Deleting the 15 projective subspaces from \(E_i+E_j\) removes at most \(15(q^2-1)/3\), so the admissible point pool has size at least \(N_0=(q^3-15q^2+14)/3\). If \(t\) points have been selected, forbid existing points, points mapping to the same projective point modulo each \(E_i\), and points collinear with two selected ones. Each selected point contributes at most \(q\) projective points in \(E_i+L\) outside \(E_i\), and each projective line through two selected points has three further points. Thus at most
\[
t+6tq+3\binom t2
\]
points are forbidden. For \(t<q^{3/2}/5\), this quantity divided by \(q^3\) is less than
\[
1/(5q^{3/2})+6/(5\sqrt q)+3/50
\le1/2560+3/20+3/50<49/192\le N_0/q^3 .
\]
The greedy construction therefore reaches at least the claimed size. Subsets retain all three conditions.

## Theorem 3. Explicit 46-party witness

There is a code
\[
((46,2^{40},4))_{16^{[6]}2^{[40]}}
\]
in the model. In particular \(40\le R_2(6,16)\le60\).

**Proof.** Identify \(W=\mathbb F_4^3\oplus\mathbb F_4^3\); the 16-symbol alphabet is \(\mathbb F_4^2\). Take all six hyperoval vectors \(h=(1,t,t^2)\) for \(t\in\mathbb F_4\), \((0,0,1)\), and \((0,1,0)\). The \(i\)-th coordinate is \(x_i(u,v)=(h_i\cdot u,h_i\cdot v)\). The spaces \(E_i\) in the dual are spanned by \((h_i,0),(0,h_i)\). Represent \(\mathbb F_4\) by digits \(0,1,2,3\), with \(2=\omega\), \(3=\omega+1\), \(\omega^2+\omega+1=0\). The following 40 nonzero vectors span the selected lines (one vector per six-digit string):

~~~text
011301 011313 011320 011332
013101 013110 013122 013133
102031 102113 102212 102330
103022 103131 103233 103320
110023 110103 110233 110313
112032 112130 112201 112303
120022 120112 120202 120332
121031 121130 121223 121322
131032 131113 131230 131311
133023 133120 133202 133301
~~~

Exact rank tests give rank five for \(E_i+E_j+L\), rank four for \(E_i+L+L'\), and rank three for three distinct selected lines. The files points40.txt and verify_rank.py reproduce all 600, 4,680, and 9,880 respective tests, as well as the 20 hyperoval triple ranks. Independently, verify_core.py checks equivalent span, quotient-projection, and collinearity conditions. Hence Theorem 2 applies and (2) supplies the upper bound. This is not a claim of optimality at \(q=16\).

## Equality constraint and a limitation of aggregate weight tests

At equality in (2) before taking the floor, \(3r=(q-1)(q-4)\). For two different support rows \(x,y\) agreeing in \(t\in\{1,2\}\) classical coordinates, write \(M=U_xU_y^\dagger\). Then \(M\) is supported only on Pauli weight
\[
w=\frac{3r+q(t-1)-4}{4}. \tag{3}
\]
To prove this, take a fiber at a coordinate where the two rows agree. The block matrix formed by the maps in Theorem 1 is a square unitary. The orthogonality of its distinct block rows gives
\[
[q(t-1)-4]M+\sum_{P:\mathrm{wt}(P)=1}PMP=0.
\]
Indeed the character sum is \(q-1\) at an equal symbol and \(-1\) otherwise. The Pauli conjugation sum multiplies a weight-\(w\) Pauli component by \(3r-4w\). This yields (3).

For \(q=16,r=60\), this requires weights 44 and 48 at \(t=1,2\), respectively. There is no corresponding constraint at \(t=0\) from the fiber argument. A useful warning comes from the aggregate Pauli weight enumerator: expand \(U_xU_y^\dagger=\sum_P c_P(x,y)P\) in the normalized Hilbert–Schmidt Pauli basis and define
\[
A_{t,w}=q^{-3}\sum_{x,y:t(x,y)=t}\sum_{\mathrm{wt}(P)=w}|c_P(x,y)|^2 .
\]
The \(q\)-ary and 4-ary Krawtchouk transforms of \(A\) obey
\[
B_{a,b}=\sum_{t,w}A_{t,w}K_a^{(q,6)}(6-t)K_b^{(4,r)}(w)\ge0,\qquad
B_{a,b}=0\quad(1\le a+b\le3),
\]
where \(K_j^{(s,n)}(w)=\sum_i(-1)^i(s-1)^{j-i}\binom wi\binom{n-w}{j-i}\) (out-of-range binomials are zero). In fact \(B_{a,b}\) is
\[
\frac1{q^3 D}\sum_{\chi,Q}\left\|\sum_{x\in A}\chi(x)U_x^\dagger Q U_x\right\|_F^2,
\]
with the characters of classical weight \(a\) and Hermitian Pauli strings \(Q\) of weight \(b\); expanding this sum and using the Pauli commutation eigenvalues gives the stated transform. Vanishing follows from (1), or the ordinary strength-three condition when \(b=0\).

For each fixed row, counting agreement pairs gives \(15(q-1)\) rows with \(t=2\), \(6(q^2-1)-30(q-1)\) with \(t=1\), one with \(t=6\), and the remainder with \(t=0\). At \(q=16,r=60\), the nonnegative formal distribution
\[
A_{6,0}=1,\ A_{2,48}=225,\ A_{1,44}=1080,\ 
A_{0,26}=6480/221,\ A_{0,44}=9315/4,\ A_{0,52}=10215/26,\ A_{0,60}=2655/68
\]
(all other entries zero) satisfies the above agreement counts, weights and all 427 transform conditions exactly. The attached verify_core.py confirms this using rational arithmetic. Thus these aggregate necessary conditions alone do not exclude equality; this formal distribution does **not** establish a realizable quantum code.

## Scope and references

The finite certificates here verify the specific 40-point construction and aggregate necessary-condition feasibility. The analytic bound and greedy range are proved above. The exact optimum \(R_2(6,16)\) is unresolved within the source record. Separate classical OA exceptional-pair rigidity calculations in the original research concern restricted separable complete-mapping and affine fiber models, and do not prove general OA rigidity, general quantum-code nonexistence, or nonattainment of \(r=60\). They are not included as new mathematical claims in this quantum-code module.

The foundational tools are established: Knill and Laflamme, *Theory of quantum error-correcting codes*, [Phys. Rev. A 55, 900 (1997)](https://doi.org/10.1103/PhysRevA.55.900); Wang, Yu, Fan and Oh, *Quantum error-correcting codes over mixed alphabets*, [Phys. Rev. A 88, 022328 (2013)](https://doi.org/10.1103/PhysRevA.88.022328); Huber and Grassl, *Quantum codes of maximal distance and highly entangled subspaces*, [Quantum 4, 284 (2020)](https://doi.org/10.22331/q-2020-06-18-284); Pang et al., *Near MDS and near quantum MDS codes via orthogonal arrays*, [Quantum Sci. Technol. 9, 025018 (2024)](https://doi.org/10.1088/2058-9565/ad332b); Chen, Pang, Yan and Zhu, *m-QMDS codes over mixed alphabets via orthogonal arrays*, [AIMS Mathematics 11, 35855–35886 (2026)](https://doi.org/10.3934/math.20261390). Mixed orthogonal-array Rao bounds are standard; see Brouwer, Cohen and Nguyen [J. Stat. Planning Inference](https://doi.org/10.1016/j.jspi.2004.12.012).

This is a proved construction and a model-specific analysis, not a certification of first discovery. The product-Pauli construction is equivalent to a classical mixed OA condition; an earlier independently constructed mixed OA could establish the same abstract code parameters even if its quantum description differed. The particular witness, greedy estimate and arbitrary-unitary formulation are recorded as scoped research results, with literature coverage provisional.

## Reproducibility

Run both commands with Python 3 (standard library only):

~~~bash
python3 verify_core.py
python3 verify_rank.py
sha256sum -c SHA256SUMS
~~~

The exact certificate files are a subset of the 2026-12-26 R2 verification package, not the full manuscript or its restricted classical OA archive. The rerun output is in verification.log.



**Reproducibility:** the complete module (`qmds/`) with scripts and replay logs is included in the [fixed supplementary archive](Historical_Quantum_Research_2026-12-30.zip) and at [Zenodo](https://doi.org/10.5281/zenodo.25791844).
