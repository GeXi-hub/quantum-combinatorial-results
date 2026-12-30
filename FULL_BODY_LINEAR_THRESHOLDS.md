# Full-body correlations of even-party pure and mixed quantum states: sufficient linear dimension thresholds

Research result from the 26 December 2026 V6 research record. The following conclusions are limited to the two stated sufficient dimension ranges; no claim is made that the thresholds are optimal.

Let $h_0=I,h_1,\ldots,h_{d^2-1}$ be a Hermitian basis of the single-site operators with $\operatorname{Tr}(h_a h_b)=d\delta_{ab}$. For a state $\rho$ on $(\mathbb C^d)^{\otimes n}$, put
$$
 A_j(\rho)=\sum_{|\alpha|=j}|\operatorname{Tr}(\rho h_\alpha)|^2,\qquad h_\alpha=\bigotimes_i h_{\alpha_i}.
$$
The full-body sector length is $A_n$. This is the convention of Eltschka and Siewert [1], and the sector lengths are invariant under local unitary transformations. 

**Theorem 1.** If $n=2k\ge14$ and $d\ge5n/2$, the maximum of $A_n$ over all density operators is $(d^2-1)^k$. Equality holds precisely for a tensor product of $k$ pure maximally entangled pairs, allowing a permutation of the sites and local unitary transformations.

**Theorem 2.** If $n=2k\ge14$ and $d\ge2n$, the same maximum and equality classification hold among pure states whose single-site reduced states all equal $I/d$. This lower dimension threshold is not asserted for mixed states with such marginals.

## Preliminary identities and estimates

Write $\mathcal X_i(T)=I_i\otimes\operatorname{Tr}_i(T)/d$ and $\Pi=\prod_i(1-\mathcal X_i)$. These are commuting orthogonal projections on the Hilbert--Schmidt operator space, and
$$
 A_n(\rho)=d^n\|\Pi(\rho)\|_2^2
 =d^n\sum_{S\subseteq[n]}(-1/d)^{|S|}\operatorname{Tr}(\rho_{S^c}^2).
$$
For a pure state $V=|v\rangle\langle v|$, complementary marginal purities agree. The square of the norm is convex, so a maximizer exists among pure states. On a maximally entangled pair the full-body sector length equals $d^2-1$; multiplicativity on tensor products gives the value $B=(d^2-1)^k$.

A maximally entangled pair product is determined by its full-body component for $d\ge3$. In suitable local bases it is an equal positive superposition on $m=d^k$ strings whose two entries on each pair agree. Join two strings when they differ at every site. The graph is regular and connected: for any two strings a third string differing from both in every pair exists. A state with the same full-body component has matrix entries $1/m$ on all graph edges, since the corresponding matrix units are traceless at every site. For every edge, positivity gives $p_x+p_y\ge2\sqrt{p_xp_y}\ge2/m$, with $p_x$ diagonal entries. Summing over edges shows equality throughout, and no diagonal weight outside the support. In a positive semidefinite Gram representation, equality forces equal Gram vectors on adjacent vertices, hence on the whole support. Thus the density operator is the original pure pair product.

Throughout the proof take a unit pure vector $v$, write $r_S=\operatorname{Tr}(\rho_S^2)$, and put
$$
 c=d^{-2},\quad R_j=\sum_{|S|=j}r_S,\quad a_i=dr_i-1,\quad A=\sum_i a_i,\quad q=1-A_n(V)/d^n.
$$
Suppose $q\le q_0=1-(1-c)^k$, i.e. the state's sector length is at least $B$.

**Moment estimate.** The squared coefficients of the orthogonal expansion of $V$, divided by $d^n$, define a probability distribution. Let $Z$ count its identity factors. Then $\Pr(Z>0)=q$, $\mathbb EZ=(n+A)c$, and $\mathbb EZ^2=(n+A+2R_2)c$, by complementary marginal purity. Cauchy--Schwarz yields $(\mathbb EZ)^2\le q\mathbb EZ^2$. For $u=1-c$, summing $u^j+u^{k-j}\le1+u^k$ for $1\le j<k$ gives $1/q_0\ge1/(kc)+(k-1)/(2k)$. Consequently
$$
 2R_2\ge n+3A+2A^2/n+n(n-2)/(2d^2). \tag{1}
$$

**Shared-system estimate.** For positive operators $K_j$ on a common system $i$ and mutually disjoint leaf systems $j$, put $s_j=\|K_j\|_\infty$ and assume $\|\operatorname{Tr}_iK_j\|_\infty\le p_j$. If $G_{jj}=s_j$, $G_{jh}=\sqrt{p_jp_h}$ for $j\ne h$, then
$$
 \|\sum_jK_j\|_\infty\le\lambda_{\max}(G)\le\max_j s_j+\sum_jp_j. \tag{2}
$$
Indeed factor $K_j=V_jV_j^*$ and expand $V_j=\sum_a|a\rangle_i\otimes V_{j,a}$. The off-diagonal block $V_j^*V_h$ factors through the direct sum with components $V_{j,a}^*\otimes I$ followed by the row of $I\otimes V_{h,a}$. The squared norms of these factors are at most $p_j,p_h$. The diagonal blocks have norms $s_j$; applying the Rayleigh quotient to the vector of block norms proves the first inequality, and $G\preceq\operatorname{diag}(s_j)+zz^t$, $z_j=\sqrt{p_j}$, proves the second.

**Weighted marginal estimate.** For $0<t<1$, define spectrally
$$
 X_i=\max(d\rho_i,tI),\quad b_i=\operatorname{Tr}(\rho_i X_i),\quad
 D_{ij}=(X_i+X_j)/2,\quad U_{ij}=X_i^{1/2}D_{ij}^{-1},\quad L_{ij}=X_iD_{ij}^{-1}.
$$
All operators on single sites are implicitly extended by identities. For Hermitian $\sigma$ put $T_{ij}(\sigma)=\operatorname{Tr}(L_{ij}\sigma L_{ij}\sigma)$. We have
$$
 1+a_i\le b_i\le1+(1+t^2/[4(1-t)])a_i,\quad
 2r_{ij}\le T_{ij}(\rho_{ij})+T_{ji}(\rho_{ij}). \tag{3}
$$
The first follows from $x(t-x)\le t^2(1-x)^2/[4(1-t)]$ for $0\le x\le t$, whose difference after multiplication by $4(1-t)$ equals $[t-(2-t)x]^2$. The second follows from $L_{ij}+L_{ji}=2I$ and convexity of the squared norm applied to $\rho_{ij}^{1/2}L_{ij}\rho_{ij}^{1/2}$.

Let $\sigma_{ij}$ be the marginal of an unnormalized pure vector $w$, with $\sigma_j\preceq\rho_j$. Put $K_j=U_{ij}\sigma_{ij}U_{ij}$ and $s_j=\|K_j\|_\infty$. Then
$$
 \operatorname{Tr}_i K_j\preceq I_j/d,\quad
 s_j\le\min(1,\|\sigma_{ij}\|_\infty/t),\quad t^2s_j^2\le T_{ij}(\sigma_{ij}),\quad
 \sum_jT_{ij}(\sigma_{ij})\le\operatorname{Tr}(X_i\sigma_i)\lambda_{\max}(G),
 \tag{4}
$$
where $G_{jj}=s_j$, $G_{jh}=1/d$ for $j\ne h$.
To show the partial-trace bound, take diagonal blocks $R_a$ of $\sigma_{ij}$ in the eigenbasis of $X_i$ with eigenvalues $x_a$. Write $W_a=d X_j^{-1/2}R_aX_j^{-1/2}$, so $\sum W_a\preceq I$. Define unit vectors $h_x(u)=\sqrt{2x}e^{-xu}$ in $L^2(0,\infty)$; their inner product is $f_x(y)=2\sqrt{xy}/(x+y)$. In the eigenbasis of $X_j$ with eigenvalues $y_b$, the isometry $J|b\rangle=|b\rangle\otimes h_{y_b}$ gives
$$
 d\operatorname{Tr}_iK_j=\sum_a f_{x_a}(X_j)W_af_{x_a}(X_j)
 =J^*\left(\sum_aW_a\otimes|h_{x_a}\rangle\langle h_{x_a}|\right)J\preceq I.
$$
Hence $s_j\le\operatorname{Tr}K_j\le1$. The spectral inequality $U_{ij}^{-1}\succeq\sqrt t I$ yields the remaining upper bound on $s_j$. Since $D_{ij}\succeq tI$, the identity
$$
 T_{ij}(\sigma_{ij})=\operatorname{Tr}(D_{ij}K_jD_{ij}K_j)
 =\langle X_i^{1/2}w,K_jX_i^{1/2}w\rangle
$$
gives the lower bound and (2) gives the sum bound. If all single-site marginals equal $I/d$, take $X_i=I,t=1,b_i=1$ directly.

**Overlapping edges.** For $K_{ij}=U_{ij}\rho_{ij}U_{ij}$, let $u$ be a unit top eigenvector, and $s=\|K_{ij}\|_\infty>0$. Then
$$
 \langle v,P_uv\rangle\ge ts,\quad
 \lambda_{ij}=\|\rho_{ij}\|_\infty\ge s-\sqrt{s(1-s)a_j}. \tag{5}
$$
Indeed $\rho_{ij}\succeq s U_{ij}^{-1}P_u U_{ij}^{-1}$, and $U_{ij}^{-2}\succeq X_j\succeq tI$ by the arithmetic-geometric mean inequality on eigenvalues. Put $\sigma=s\operatorname{Tr}_iP_u\preceq I/d$ by (4). Then $\lambda_{ij}\ge\operatorname{Tr}(\sigma X_j)\ge s+\operatorname{Tr}[(\sigma-sI/d)(d\rho_j-I)]$; since $\operatorname{Tr}(\sigma-sI/d)^2\le s(1-s)/d$, (5) follows. Both single-site top eigenvalues of the pure vector $u$ are at most $1/(ds)$. For two edges meeting at one vertex, the corresponding pure-vector projections have product norm at most $1/(d\sqrt{ss'})$: expand both vectors in coefficient matrices across their common vertex and bound the product by their two operator norms. Applying $\|P+Q\|_\infty\le1+\|PQ\|_\infty$ gives
$$
 t(s+s')\le1+1/(d\sqrt{ss'}). \tag{6}
$$
All orientations of the two edges are allowed.

**Matching estimate.** For a perfect matching $\mathcal M$, let $\mathcal C$ denote all nonmatching edges,
$$
 E_0=\sum_{f\in\mathcal M}(1-r_f),\quad H=\sum_{ih\in\mathcal C}(r_{ih}-c).
$$
Choose one maximally entangled pure state on each matching edge and let $V_0$ be their product projection, $\delta=1-\langle v,V_0v\rangle$. Then
$$
 A+E_0\le H+\bigl[n(n-2)c-2\Gamma/c\bigr]\delta,\qquad
 \Gamma=(k-1)c-1+(1-c)^{k-1}\ge0. \tag{7}
$$
For the operator-space projections define $\mathcal B_f=1-\prod_{i\in f}(1-\mathcal X_i)$ and $K=\sum_f\mathcal B_f-1+\prod_f(1-\mathcal B_f)$. On their common eigenbasis, $K$ counts the occurring pair events minus the union indicator, so $0\preceq K\preceq\sum_{ih\in\mathcal C}\mathcal X_i\mathcal X_h$. Write $\Delta=V-V_0$. The difference of the quadratic forms of $K$ at $V,V_0$ is $c(A+E_0)+q_0-q\ge c(A+E_0)$. Each nonmatching marginal of the complement of $V_0$ is $c$ times a projection whose extension contains the vector of $V_0$, giving $\|\mathcal X_i\mathcal X_h\Delta\|_2^2\le c(r_{ih}-c+2c\delta)$. Write $F_f$ for the pure maximally entangled projection on an edge. Then
$$
 K(V_0)=\sum_f cI_f\otimes\bigotimes_{g\ne f}F_g - V_0+\bigotimes_f(F_f-cI_f).
$$
Its eigenvalue on the vector of $V_0$ is $kc-1+(1-c)^k$, and the largest complementary eigenvalue is $c[1-(1-c)^{k-1}]$: with two or more zero eigenvalues of the factors $F_f$ the eigenvalue is at most $c^2$. Their difference is $\Gamma$, nonnegative by Bernoulli. Thus $2\operatorname{Tr}(\Delta K(V_0))\le-2\Gamma\delta$. Expanding the quadratic-form difference and summing the nonmatching bounds proves (7).

## Proof of Theorem 1

Assume $n\ge14,d\ge5n/2$. Put $r=2/5,y=1/n,t=4/5$, $B(a)=1+9a/5$, and abbreviate $T_{ij}=T_{ij}(\rho_{ij})$, $T_i=\sum_{j\ne i}T_{ij}$, $s_{ij}=\|U_{ij}\rho_{ij}U_{ij}\|_\infty$, $s_i=\max_j s_{ij}$.

### Row bound (exact interval certificate)

The following uniform estimate is verified by the exact interval proof described below:
$$
 T_i\le1+\kappa a_i+\alpha y-\beta\min(1/4,1-s_i),\quad
 (\kappa,\alpha,\beta)=(51/20,37/100,39/50). \tag{8}
$$
Fix $i$ and write $s=s_i,a=a_i$. By (4), $T_i\le B(a)[s+r(1-2y)]$. For $a\ge20$, the right side of (8) is at least $B(a)(1+r)$, so only $0\le a\le20$ remains. Let $U$ be the right side of (8) divided by $B(a)$, and $Q=U+ry$. If $U\ge s+r(1-2y)$, the bound holds. Otherwise use $ry\ge1/d$ for the positive off-diagonal entries of the matrix in (4); this increases its largest eigenvalue by the nonnegative-vector Rayleigh quotient. The resulting matrix is $\operatorname{diag}(s_{ij}-ry)+ry\mathbf 1\mathbf 1^t$. For $Q>s$, its top eigenvalue is below $U$ if $ry\sum_j(Q-s_{ij})^{-1}<1$, by the rank-one perturbation test.

Remove one entry equal to $s$. By (6) and $t^2\sum_j s_{ij}^2\le T_i$, the other entries are bounded above by $v_*$, with squared sum at most $h$, where
$$
 v_*=\min\left(s,\frac{1/t-s+\sqrt{(1/t-s)^2+4ry/t}}2\right),\qquad
 h=B(a)[s+r(1-2y)]/t^2-s^2 .
$$
Using $1/(Q-x)=1/Q+x/Q^2+x^2/[Q^2(Q-x)]$ and Cauchy--Schwarz shows that the perturbation test is implied by
$$
 \frac{ry}{Q-s}+r\left[\frac{1-2y}{Q}+\frac{\sqrt{y(1-2y)h}}{Q^2}+\frac{yh}{Q^2(Q-v_*)}\right]<1. \tag{9}
$$
The attached exact-rational script's `row` routine certifies (8) over $0<y\le1/14,0\le s\le1,0\le a\le20$. For each rational box, $U$ is nondecreasing in each of its three variables, since $\kappa>(9/5)(1+\alpha/14)$. The second expression in the minimum defining $v_*$ decreases with $s$ and increases with $y$. Bound the positive part of $h$ above and subtract the lower bound on $s^2$. To deal uniformly with the boundary $y=0$, the first term of (9) is
$$
 \frac{rB(a)}{J/y+\alpha+rB(a)},\quad J=1-s-\beta\min(1/4,1-s)+(\kappa-9s/5)a\ge0.
$$
For a box use upper bounds on $B(a),y$ and a lower bound on $J$; the expression increases in $B(a)$. Thus $Q>s$ when $y>0$. For the remaining terms of (9) bound numerators above and denominators below, using the monotonicity of $y(1-2y)$ on this interval. Square roots are enclosed using integer-square tests and upward rounding with denominator $10^{12}$. Bisect unsuccessful boxes until every terminal box satisfies a direct bound or (9). The historical certificate reports 433 terminal boxes, depth 23.

### Perfect matching

Combining (1), (3), (8) gives
$$
 (3-\kappa)A+\beta\sum_i\min(1/4,1-s_i)\le\alpha. \tag{10}
$$
At most one vertex has $s_i\le3/4$, since $\alpha/\beta<1/2$. Edges having some orientation with $s_{ij}>3/4$ cannot overlap by (6), since $d\ge35$ and $2t(3/4)>1+1/[35(3/4)]$. They cover at least $n-1$ vertices, hence by evenness form a perfect matching. Write $\epsilon_f=1-\lambda_f$, $e=\sum_f\epsilon_f$, $z=\alpha/\beta,m=(3-\kappa)/\beta,x=z-mA$. From (10), $A<0.83$. If all vertices have $s_i>3/4$, average (5) over both orientations and apply Cauchy--Schwarz to get $e\le(x+\sqrt{Ax})/2$. If one vertex fails the inequality, use one large orientation per edge; the truncated deficit of the exceptional vertex consumes $1/4$, giving $e\le x-1/4+\sqrt{A(x-1/4)}$. On $0\le mA\le z'$, the maximum of $z'-mA+\sqrt{A(z'-mA)}$ equals $z'(1+\sqrt{1+1/m})/2$ (substitute $mA=z'\sin^2\theta$). Both cases yield $e<0.32$.

The commuting top-eigenvector projections on all matching edges other than $f$ have joint success probability at least $1-\sum_{g\ne f}\epsilon_g$, and at most $\lambda_f$, by complementary spectra across the cut $f\mid f^c$. Thus $\epsilon_f\le e/2$. Put $l=1-e/2$; every matching top eigenvalue is at least $l$ and $E_0\ge2le$, since the remaining squared eigenvalues of each marginal sum to at most $\epsilon_f^2$.

### Nonmatching marginal estimate

The following estimate holds more generally with $r\ge n/d$, $n\ge14$:
$$
 p=r/14+\sqrt{rA/56},\quad M=r+\sqrt{rA},\quad
 B_* = \frac{r^2}{2l^2}\left[\frac{A(A+4e)}{14^2}+\frac{e(A+4e)}{14}\right],
$$
$$
 H\le r^2A/14+
 \left[\sqrt{B_*}+\sqrt e\left(\sqrt{e/2+M}+2\sqrt{pM/l}\right)\right]^2. \tag{11}
$$
Indeed $p_i=\|\rho_i\|_\infty\le1/d+\sqrt{a_i/d}$. Write $\epsilon_i=\epsilon_f$ for both endpoints of edge $f$. Then $\sum_i p_i\le M$ and $\sum_i\epsilon_i p_i\le2ep$, using $\sum_i\epsilon_i=2e,\sum_i\epsilon_i^2\le e^2,d\ge14/r$. On each nonmatching edge the decomposition into identity, one-site and two-site traceless components gives $r_{ih}-c=c(a_i+a_h)+\|\Pi_{ih}\rho_{ih}\|_2^2$, where $\Pi_{ih}$ removes both identity factors. The sum of the first terms is at most $r^2A/14$.

For fixed $i$ with partner $j$, write the Schmidt decomposition across $ij$ as $v=\sqrt\lambda\,u_{ij}\otimes z+\sqrt\epsilon\,\chi$, with $\epsilon=\epsilon_i,\lambda=1-\epsilon$, unit vectors in the first term and the normalized remainder. Omit the remainder when zero. For $h\ne i,j$ we have $\lambda u_i\preceq\rho_i$, $\lambda z_h\preceq\rho_h$, $\epsilon\chi_h\preceq\rho_h$.
* Main term: $d\operatorname{Tr}u_i^2-1\le(a_i+2\epsilon)/\lambda^2$, and similarly for $z_h$, using monotonicity of the square trace on positive operators. The squared norm of the projected main term is at most $(a_i+2\epsilon_i)(a_h+2\epsilon_i)/(d^2l^2)$. Summing over all ordered nonmatching edges and enlarging to all ordered pairs, the numerator sum is at most $A^2+4eA+neA+4ne^2$, since $\epsilon_i\le e/2$ and $\sum_i\epsilon_i^2\le e^2$. Divide by two for the undirected sum and use $d\ge n/r$; the result is at most $B_*$.
* Remainder: for fixed $i$ use (2) on the positive operators $\epsilon\chi_{ih}$, with top norms at most $\epsilon$ and leaf marginal norms at most $p_h$. Thus $\sum_h\|\epsilon\chi_{ih}\|_2^2\le\epsilon(\epsilon+M)$. Sum and divide by two to obtain $e(e/2+M)$.
* Cross terms: reshape $u_{ij}\otimes z,\chi$ across $ih$ and its complement as matrices $U,W$. Since $UU^*=u_i\otimes z_h$, $\|U\|_\infty\le\sqrt{p_ip_h}/\lambda$, $\|W\|_2=1$. The combined cross term has norm at most $2\sqrt{\epsilon_i p_ip_h/l}$. Sum its square over ordered edges and divide by two to obtain $4epM/l$.
Projection is contractive, so the triangle inequality on the direct sum over edges gives (11).

### Closing the argument

From $R_2=k-E_0+H+n(n-2)c/2$ and (1),
$$
 3A/2+2le\le H+r^2/4. \tag{12}
$$
Choose a maximally entangled vector $\phi_f$ in the local Schmidt bases of the top eigenvector on each matching edge. If $p_b'$ are its marginal eigenvalues before replacing the coefficients, then
$$
 1-(\sum_b\sqrt{p_b'/d})^2\le\sum_b(\sqrt{p_b'}-1/\sqrt d)^2
 \le d\operatorname{Tr}u_i^2-1\le(a_i+2\epsilon_i)/l^2.
$$
The bound on the first expression is the fidelity deficit of that top eigenvector with $\phi_f$. Average the endpoint estimates; add the matching edge failure probabilities using the union bound for commuting projections. For the product projection in (7) this gives
$$
 \delta\le (1+2/l^2)e+A/(2l^2). \tag{13}
$$
Using (7), $\Gamma\ge0$, and $E_0\ge2le$, we obtain
$$
 A+2le\le H+r^2\delta. \tag{14}
$$

To exclude $u=A+e>0$, put $v'=e/u$, so $0<u\le23/20,0\le v'\le1$. Let $h_*$ be the right side of (11) divided by $u$, and $\delta_*$ the right side of (13) divided by $u$. Here
$$
 B_*/u=\frac{ur^2}{2l^2}\left[\frac{(1-v')(1+3v')}{14^2}+\frac{v'(1+3v')}{14}\right].
$$
The attached script's `finish` routine covers the indicated rectangles by exact interval arithmetic, proving at least one of
$$
 h_*+r^2\delta_*<1+(2l-1)v',\qquad
 h_*+r^2/(4u)<3/2+(2l-3/2)v'
$$
on each box. These are contradictions to (14) and (12), respectively. Bound $A$ above by $\min(0.83,u_{\max}(1-v'_{\min}))$, and $e$ by $\min(0.32,u_{\max}v'_{\max})$. Since $l\ge0.84$, use lower bounds on $l,v'$ for the right sides. On boxes meeting $u=0$ use only the first test. The verification has 72 terminal boxes, maximum depth 10.

It follows that $A=e=0$. Thus every single-site marginal is maximally mixed, and every matching marginal is pure. A pure marginal factorizes from its complement by Schmidt decomposition, so the state is a product of maximally entangled pairs. Since these states attain $B$, this proves the pure-state maximum. By convexity the same value is an upper bound for all states. Any pure-state decomposition of a mixed extremizer would consist of pure extremizers with identical projected full-body components, by strict convexity of the squared norm between distinct vectors. Those components uniquely determine their pair-product state, as proved above. The mixed extremizer must therefore itself be pure.

## Proof of Theorem 2

It suffices by Theorem 1 to consider $2n\le d\le5n/2$. Now $A=0,X_i=I,t=1$, with $T_{ij}=r_{ij},s_{ij}=\lambda_{ij}$. Set $r=1/2$. In the row-bound proof use first the target $T_i\le1+0.8y$ and $h=s+r(1-2y)-s^2$. In a second pass use the first bound, hence $h=1+0.8y-s^2$, with target
$$
 T_i\le1+0.51y-0.78\min(0.29,1-s_i).
$$
The same rank-one test (9) with these constants is certified by `lmm`, historically with 4 and 57 terminal boxes, respectively. Keeping the final term of (1), using $n\ge14,n/d\ge2/5$, gives
$$
 \sum_i\min(0.29,1-s_i)\le[0.51-(3/7)(2/5)^2]/0.78<2(0.284).
$$
Edges with $s_{ij}>0.71$ are disjoint by (6); at most one vertex is uncovered, so evenness gives a perfect matching. Since $s_{ij}=s_{ji}$, $e<0.284$ (in fact half the displayed sum bounds $e$). As before $l=1-e/2$ and $E_0\ge2le$.

Here $\delta\le2e$: from $\lambda u_i\preceq I/d$, $p'_b\le1/(d\lambda)$, so $\sum_b\sqrt{p'_b/d}\ge\sqrt\lambda$. The matching projection then has success probability at least $\lambda^2$; the union bound yields $\delta\le\sum_f(1-\lambda_f^2)\le2e$.

For $e>0$, (11) yields
$$
 H/e\le h_0=\left[\sqrt{e/(28l^2)}+\sqrt{e/2+1/2}+2\sqrt{1/(56l)}\right]^2.
$$
The final rational interval routine `final_lmm` verifies that either $h_0+1/2<2l$ or $h_0+1/(16e)<2l$ holds on each of four terminal subintervals of $0<e\le0.284$. The first contradicts (14) with $A=0,\delta\le2e$; the second contradicts (12). Hence $e=0$, and all pair marginals are pure. The assumed single-site marginals prove each pair maximally entangled, completing the classification.

## Norm corollary

For $\mathcal T$, the real space of Hermitian operators with all single-position partial traces zero, the general identity
$$
 \max_{0\ne T\in\mathcal T}\frac{\|T\|_\infty^2}{\operatorname{Tr}T^2}
 =d^{-n}\max_{\rho}A_n(\rho)
$$
follows by choosing a unit eigenvector $v$ of an extreme absolute eigenvalue of $T$, and applying Cauchy--Schwarz to $\operatorname{Tr}[T\Pi(|v\rangle\langle v|)]$. Conversely, taking $T=\Pi(V)$ for a maximizing pure projection gives equality since $\operatorname{Tr}(TV)=\operatorname{Tr}T^2$. Equality holds precisely for the nonzero real multiples of such projected pure-state maximizers. Consequently, in the **unrestricted** range of Theorem 1 the ratio equals $(1-d^{-2})^{n/2}$. The restricted pure-state Theorem 2 alone does not imply the same unrestricted operator bound at its lower threshold.

## Verification and prior work

The accompanying exact rational verifier is extracted from the 26 December V6 certificate package. To check the scalar interval bounds for these two theorems, run `python3 verify_linear_thresholds.py` (Python 3.10+; standard library only). It verifies rational inequalities and subdivision coverage, not the analytic operator inequalities.

[1] C. Eltschka and J. Siewert, *Maximum N-body correlations do not in general imply genuine multipartite entanglement*, Quantum 4, 229 (2020), https://doi.org/10.22331/q-2020-02-10-229. This work already derives the standard GHZ and Bell product candidate values, and the exact extrema for two, three and four parties. The present record is specifically the sufficient linear thresholds and equality classification for arbitrary even n in the stated ranges.

Further background: P. Shor and R. Laflamme, https://doi.org/10.1103/PhysRevLett.78.1600; E. M. Rains, https://doi.org/10.1109/18.681316; N. Wyderka and O. Gühne, https://doi.org/10.1088/1751-8121/ab7f0a; P. Cieśliński et al., https://doi.org/10.1016/j.physrep.2024.09.009. The limited literature check did not identify these exact sufficient thresholds; it is not a universal priority certification. No assertion of fixed-body or asymptotic extremal results beyond the above theorems is made here.


**Reproducibility:** the complete module (`correlation/`) with scripts and replay logs is included in the [fixed supplementary archive](Historical_Quantum_Research_2026-12-30.zip) and at [Zenodo](https://doi.org/10.5281/zenodo.25791844).
