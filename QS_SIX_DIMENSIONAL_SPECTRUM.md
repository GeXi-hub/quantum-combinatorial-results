# An explicit six-dimensional equal-entanglement subspace
Historical research from EE6_316_R3, December 2026. The following existence construction is independently checked; no unrestricted minimality assertion is made.

There exists a six-dimensional complex subspace of C^7⊗C^n with common positive Schmidt weight list (95,64,64,64,64,64,48)/463 whenever n≥41.

Proof. Set a=95/463,b=64/463,c=48/463, γ=(a−b)(b−c), ξ=b(a+c−b)/γ=316/31, ρ=(ξ−1)/20=57/124. For x=(u,v)∈C⊕C^5 and q_x=||x||² define
$$z(x)=(\sqrt{1-\rho}q_x+i\sqrt\rho(|u|^2-\|v\|^2),2\sqrt\rho\bar u v).$$
Direct expansion yields ||z(x)||²=q_x². Write z_j(x)=x*L_jx with L₁=diag(√(1−ρ)+i√ρ,(√(1−ρ)−i√ρ)I₅) and L_{j+1}=2√ρ E_{1,j+1}. Then R=Σ L_jL_j*=diag(ξ,1,1,1,1,1). Polarize
$$\Phi(xx^*)=\begin{pmatrix}(a+c-b)q_x&\sqrt\gamma z(x)^*\\\sqrt\gamma z(x)&b q_xI_6\end{pmatrix}.$$
The trace is q_x. Five eigenspaces perpendicular to z give eigenvalue bq_x; the remaining two-dimensional block has trace (a+c)q_x and determinant ac q_x². The Choi matrix in output grouping has lower diagonal block bI₃₆ and cross-block Gram γR^T, so its Schur complement is (γ/b)(ξ I₆−R^T)≥0 of rank 5. Consequently Φ is CPTP, with Choi rank 36+5=41. Factorizing the Choi matrix gives a Stinespring isometry into C⁷⊗C⁴¹ whose image has the required fixed reduced spectrum. Pad the environment for n≥41. This does not assert impossibility for n<41.

The exact Schur complement check accompanies this note. Choi's criterion and the general channel representation are known tools, see [Choi 1975](https://doi.org/10.1016/0024-3795(75)90075-0) and [Liu et al.](https://arxiv.org/abs/2612.03033); the explicit weight list and verified construction are the scoped entry. 


**Reproducibility:** the complete module (`subspace/`) with scripts and replay logs is included in the [fixed supplementary archive](Historical_Quantum_Research_2026-12-30.zip) and at [Zenodo](https://doi.org/10.5281/zenodo.25791844).
