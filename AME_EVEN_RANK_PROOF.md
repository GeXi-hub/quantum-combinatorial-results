# Conditional Schmidt rank and partial-transpose moment bounds for odd-party AME states

Research note, 26 December 2026; exact arithmetic replay, 30 December 2026. These are necessary constraints on constructions, not claims of nonexistence of any AME parameter.

## 1. Projection inequality

Write $\|\cdot\|_2$ for the Hilbert–Schmidt norm (ordinary trace). Let d be even, k=(d+1)/2, c=1/3+(d−2)(d−3)/12. For arbitrary orthogonal projections H_i on C^D,
$$D/4\le \left\|\sum_iH_i-kI\right\|_2^2+c\sum_{i\ne j}\|[H_i,H_j]\|_2^2.\tag{1}$$
To prove it, start with I/D and perform the d binary projective measurements in a uniformly random order. The count N of successful outcomes is integral, hence D E(N−k)^2≥D/4. Set $\mathcal D_i(X)=H_i XH_i+(I-H_i)X(I-H_i), B_i=I-\mathcal D_i$. These are Hilbert–Schmidt projections and $\|B_iH_j\|_2=\|[H_i,H_j]\|_2$. For fixed order i≺j the joint probability multiplied by D is $\langle H_i,\mathcal D_{(i,j)}H_j\rangle$, with composition over intermediate measurements. With all intermediate maps replaced by identities, D E(N−k)^2 is the first squared norm in (1). Half the difference expands by first and last B factors as
$$-\sum_{i\prec l\prec j}\langle B_lH_i,B_lH_j\rangle
+\sum_{i\prec l\prec p\prec j}\langle B_lH_i,\mathcal D_{(l,p)}B_pH_j\rangle.$$
Writing S=Σ_{i≠j}||B_i H_j||², the first sum averages to (S−Σ_l||Σ_{i≠l}B_lH_i||²)/6≤S/6. The second averages to at most (d−2)(d−3)S/24 by contraction and 2ab≤a²+b². Twice this bound proves (1).

## 2. Maximum matrix-space rank

**Theorem 1.** Let V_i be complex D×D matrices satisfying Σ_i V_i*V_i=Σ_i V_iV_i*=kI. Set r=max_x rank(Σ_i x_iV_i). For u>1 put h=u²/[16(u−1)] and C=d²+2c(ukd+hd(d−1)). Then
$$r/D\ge k/d+1/(4C).\tag{2}$$

Proof. Mix V_i by a Haar unitary. Almost surely each resulting V_i has rank r because a nonzero maximal minor is a polynomial; the two sums remain kI. Put P_i=V_i*V_i, H_i=supp P_i, K_i=supp(V_iV_i*), e=r−kD/d. The fourth moment E(\bar x_a x_b\bar x_c x_f)=(δ_abδ_cf+δ_afδ_cb)/[d(d+1)] gives E Tr P_i²=E Tr P_i=kD/d. Hence E||H_i−P_i||²=e and E||Σ_iH_i−kI||²≤d²e; the same holds for K_i.

The maximal-rank Schur complement of V_i+zV_j in the H_i,K_i splitting has identically zero lower block, so (I−K_i)V_j(I−H_i)=0. Thus A_ij=K_iV_jH_i=K_iV_j+V_jH_i−V_j and, by orthogonal blocks,
$$\sum_{i\ne j}\|A_{ij}\|_2^2=2kdr-(d+1)kD=2kde.$$
Moreover A_ij(I−H_j)=V_jH_i(I−H_j) and (I−K_j)A_ij=(I−K_j)K_iV_j are orthogonal blocks of A_ij. Let M=H_jH_i(I−H_j). Then MM*=Z−Z²≤H_j/4 for Z=H_jH_iH_j. For s>0, 1≤us+4h(1−s)² (complete the square). Applying this on supp P_j and tracing against MM* yields
$$\tfrac12\|[H_i,H_j]\|_2^2\le u\|V_jH_i(I-H_j)\|_2^2+h\|H_j-P_j\|_2^2.$$
Using adjoints gives the K version, with first term u||(I−K_j)K_iV_j||². Sum both estimates to obtain half the expected joint commutator sum ≤2(ukd+hd(d−1))e. Apply (1) to H and K and average; D/4≤Ce. This proves (2).

For a hypothetical AME(2t+1,d), fix one site a and divide the rest into two t-site systems A,B of equal dimension D=d^t. Write
$$|\psi\rangle=(kD)^{-1/2}\sum_i |i\rangle\operatorname{vec}(V_i).$$
Uniform A,B marginals imply the two scalar sums. Conditional Schmidt rank for a projection direction x is the rank of the corresponding linear combination. Maximal rank occurs almost everywhere. Taking u=5/4 when d=4 and u=32/25 when d=6 gives r/D≥2687/4248 and ≥18697/31952, respectively.

| Hypothetical parameter | D | Average-purity bound | Sharpened lower bound |
|---|---:|---:|---:|
| AME(11,6) | 7776 | 4536 | 4551 |
| AME(13,4) | 4096 | 2560 | 2591 |
| AME(13,6) | 46656 | 27216 | 27302 |
| AME(15,4) | 16384 | 10240 | 10364 |

These exclude only representations in which the *maximum over all projection directions* on a fixed cut is below the bound. Testing a fixed basis of directions alone is insufficient.

## 3. Third and fourth moments

**Theorem 2.** With the AME hypothesis above let P=Dρ_{aA}, Y=P^{Γ_a}, m=Tr(Y³)/D. Define
$$m_0=(3-d)/(d+1),\quad b=2k^3/[(d+1)(d+2)],\quad L=b[d+c(8kd+2(k+1)^2(d-1))].$$
Then m≥m_0+1/(4L). In particular m≥−1/5+24/8075 for d=4, and m≥−3/7+2/6125 for d=6. With α=2/(d+1) and a₄=Tr[(Y²−Y)²]/D,
$$\frac d{d-1}(1-m)^2\le a_4\le 2(1-\alpha)(1-m)+\alpha^2(d-1).\tag{3}$$

Proof. P_{ij}=V_i V_j*/k; P²=P, Tr_a P=I_D. The maps Z↦(Tr Z)I±Z^T are CP (Choi I±F≥0), so −I≤Y≤I and Tr Y=Tr Y²=D. The Hilbert–Schmidt Gram determinant for Y−I/d and Y²−Y proves the lower bound in (3). Expanding Tr[(I−Y²)(Y−αI)²]≥0 proves the upper bound.

For the gap, let
$$R_{abc}=\tfrac12(V_aV_b^*V_c+V_cV_b^*V_a-\delta_{ab}V_c-\delta_{bc}V_a),\quad W=\sum_{abc}\|R_{abc}\|_2^2.$$
Then R_abc=R_cba, Σ_a R_aac=0. Expanding and using the scalar sums gives W=k³D(m−m₀)/2: the unsymmetrized cubic sum of squared norms is k³D, its inner product with the reversed sum k³Dm, the symmetric term inner product with the delta sum 2k²D, and the delta sum norm² 2(d+1)kD. Under Haar mixing R'_{ijl}=Σ_{abc}U_{ia}\bar U_{jb}U_{lc} R_{abc}. Unitarity on j and the sphere fourth moment give EΣ_{i,j}||R'_{iij}||²=W/(d+1); the sixth moment gives EΣ_i||R'_{iii}||²=2W/[(d+1)(d+2)] (four of the six pairings vanish by contraction, two equal W by endpoint symmetry).

Now redefine H_i as the spectral projection of P_i=V_i*V_i on [1/2,∞). Let D_i=H_i−P_i, Δ=m−m₀. Since (1_{s≥1/2}−s)²≤2s(s−1)² and R_iii=V_i(P_i−I), EΣ_i||D_i||²≤bDΔ. For i≠j, U_ij=2R_iij, EΣ||U_ij||²=dbDΔ. The identity [P_j,P_i]=V_j*U_ij−U_ij*V_j and ||V_j||∞≤√k give EΣ||[P_i,P_j]||²≤4kdbDΔ. Use [H_i,H_j]=[P_i,P_j]+[D_i,P_j]+[H_i,D_j]. The last two arrays have joint mean square at most (k+1)²(d−1)bDΔ by the Hilbert–Schmidt triangle inequality and spectral widths k,1. Combining with 2(a²+b²), E||ΣD_i||²≤dbDΔ and (1) gives D/4≤LDΔ. This proves the gap, which uses more than linear three-copy positivity.

## Literature and scope

- Huber et al., [Bounds on absolutely maximally entangled states from shadow inequalities](https://arxiv.org/abs/1708.06298) (2018), already exclude AME(8,3), AME(12,4), AME(16,4). They are not new results here.
- Pandya, [Absolutely maximally entangled states of fifteen qutrits do not exist](https://arxiv.org/html/2612.37243v1), §5 and Appendix C.4, uses the symmetric triple-product sum and projection-integer obstruction at equality. The explicit even-dimensional gap is the candidate improvement here.
- Tyagi, [Noncommutative rank versus rank for matrix spaces of dimension s](https://hexagonmath.org/2612.07273v1) (24 Dec 2026), gives the baseline (d+1)/(2d) under scalar sums. The additional positive term in (2) is the candidate strengthening.

Exact arithmetic and permutation coefficients are checked by the accompanying script; the operator inequalities and the maximal-rank argument are analytic. No global novelty or general AME nonexistence conclusion is asserted.


**Reproducibility:** the complete module (`ame/`) with scripts and replay logs is included in the [fixed supplementary archive](Historical_Quantum_Research_2026-12-30.zip) and at [Zenodo](https://doi.org/10.5281/zenodo.25791844).
