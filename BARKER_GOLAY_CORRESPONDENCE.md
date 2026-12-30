# An explicit reversible Barker–Golay correspondence at lengths 3 and 11

Research record from the odd-length quaternary Golay study, December 2026; exact replay 30 December. This addresses the specified connection in Gibson–Jedwab question (iv), not a new admissible length or a general odd-length classification.

Let R_Y(u)=Σ_j Y_j conjugate(Y_{j+u}), where j ranges from 0 to |Y|−1−u, and L_Y=Re R_Y. Take c∈{1,5}, C=(1,−1) or (1,1,−1,1,−1,−1) respectively, and any binary palindrome D of length c. Interleave X_{2j}=C_j and X_{2j+1}=D_j. Define T_0=1, T_c=−i, T_j=T_{c−j}=i^j C_j for 1≤j≤(c−1)/2. Set
$$A_{2j}=(-i)^jT_j,\qquad A_{2j+1}=(-i)^jD_j,\qquad B_l=i^l\overline{A_l}.$$
Then X is binary Barker if and only if (A,B) is a quaternary Golay pair. The inverse on these specified pairs is D_j=i^j A_{2j+1}, C_j=A_{2j} for 0≤j≤(c−1)/2 and C_{c−j}=−C_j.

Proof. Put ξ=exp(πi/4), x_l=ξ^(−l)A_l and use the real inner product on C. Substitution gives R_A(u)+R_B(u)=2ξ^(−u)Σ_l x_l·x_{l+u}. Here x_{2j}=(-1)^jT_j, x_{2j+1}=(-1)^jξ^(−1)D_j. The sequence W_j=Re T_j−Im T_j is palindromic, including endpoints. At u=2k+1, multiplying the inner-product sum by √2(-1)^k gives
$$\sum_{j=0}^{c-1-k}W_jD_{j+k}-\sum_{j=0}^{c-1-k}D_jW_{j+k+1}=0$$
by reversing j and using the palindromes. At u=2k, the inner-product sum is (-1)^k(L_T(k)+R_D(k)); R_X(2k)=R_C(k)+R_D(k), hence
$$R_A(2k)+R_B(2k)=2i^k[R_X(2k)+L_T(k)-R_C(k)].$$
For c=1, R_C=(-1), L_T=(0). For c=5, T=(1,i,1,1,i,−i), R_C=(-1,0,1,−2,−1), L_T=(0,1,2,−1,0). Thus all even-lag Golay equations are equivalent to R_X(2k)=−1. Since C is antipalindromic and D palindromic, R_X at odd lags vanishes by reversal. Conversely, if X is Barker, |R_X(u)|≤1; the periodic correlation R_X(u)+R_X(n−u) is congruent to n mod 4 (the number of disagreements is even). At even u the complementary lag is odd and zero, so R_X(u)=−1 for n=3,11. This proves both implications.

Normalizing X_0=X_1=1 and exhaustively checking 2^(n−2) sign choices gives the unique normalized Barker sequences (1,1,−1) and (1,1,1,−1,−1,−1,1,−1,−1,1,−1). The output phase exponents are (002,010) and (00012013102,01222110310), the specified pairs in Gibson–Jedwab. The accompanying verifier checks all lags by exact arithmetic.

Reference: Gibson and Jedwab, [Quaternary Golay sequence pairs II: Odd length](https://doi.org/10.1007/s10623-010-9472-y), §5(iv). Known existence at lengths 3 and 11 is credited. Jedwab–Parker, [2009](https://doi.org/10.1002/jcd.20222), treats a related but distinct construction. The later general-pair enumeration in [Wang, arXiv:2612.18455](https://arxiv.org/abs/2612.18455) covers odd lengths through 35. The large historical computations for 37–53 are not asserted here as independently replayed. No claim is made that all five open questions are solved.


**Reproducibility:** the complete module (`golay/`) with scripts and replay logs is included in the [fixed supplementary archive](Historical_Quantum_Research_2026-12-30.zip) and at [Zenodo](https://doi.org/10.5281/zenodo.25791844).
