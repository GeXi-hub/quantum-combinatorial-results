# Msa

Author: gexi. Version 1.5.0.

All proof notes below are reproduced from the full [versioned archive](Quantum_Combinatorial_Results_v1.5.0.zip). Paths to associated code and data refer to the original archive layout. The complete original folder structure, verification scripts, and checksums are retained in the ZIP.

## 28 December — MSA v76 historical proof recovery

[Three grouped results and strict proofs](MSA_V76_RECOVERED.md) · [Ledger](MSA_V76_RESULTS.csv) · [Verification](MSA_V76_VERIFICATION.zip) · [Replay](MSA_V76_RECHECK.log) · [Checksums](MSA_V76_SHA256.txt). Adds the exact largest-entry optimum, disjoint-support bounds and odd-family optimum, and four-party fixed-support pure-code boundary classifications. Earlier MSA M1/M2 existence and two-row phase results are not repeated. These are scoped mathematical results, not new unrestricted AME existence parameters. No new DOI.

<a id="result-01"></a>
## 1. Exact modular existence and support
Original result file: `03-msa/existence-and-support.md`

# Exact existence and support of magic solution arrays

## Definition

Write $[h]=\{0,\ldots,h-1\}$ and $[x]_n$ for the least residue modulo $n$. A normalized $(a,b;n)$ magic solution array (MSA) is a probability table $P=(p_{ij})$ on $[a]\times[b]$ with row sums $1/a$, column sums $1/b$, and sums $1/n$ over each class $i+j\equiv s\pmod n$. The unnormalized MSA of Shen and Chen is $aP$. In probabilistic terms these are the uniform marginals of $X,J,[X+J]_n$.

## Theorem M1 — existence, strict positivity and support

Assume $1\le a\le b$, $n\ge1$, and $b=kn+r$, $0\le r<n$.

1. An MSA exists if and only if
   $$r(n-r)\le (a-1)b.$$
2. In the feasible range an everywhere-positive MSA exists except when $a\ge2$, $k\ge1$, $0<r<n$, and equality holds.
3. In that exceptional case the common zero entries are precisely
   $$r\le [j]_n<n,\qquad i+[j]_n\notin [r+a-1,n-1].$$
   There is a rational array positive at every other position, so the maximum number of positive entries is $ab-ka(a-1)$.

All existence statements admit rational probabilities.

### Proof

We use two ordinary-sum couplings. For lengths $A,B$, the largest possible uniform ordinary-sum interval $[A+B-1]$ is attained with every cell positive: draw $T$ uniformly on $[0,1]$ and, conditional on $T$, independently draw binomial variables with parameters $(A-1,T)$ and $(B-1,T)$. Their sum is conditionally binomial with $A+B-2$ trials, and integrating over $T$ makes each integer outcome equally likely. Each separate marginal is uniform by the same calculation, and all cell probabilities are positive rational beta integrals.

More generally an ordinary sum uniform on a centered integer interval of length $C$ is possible when $|A-B|+1\le C\le A+B-1$ and $A+B+C$ is odd. This follows from the known discrete joint mixability criterion for three uniform intervals with widths $A-1,B-1,C-1$: the largest width is at most the sum of the other two and the total width is even. Reflect the third variable in the constant-sum coupling. This use of the mixability criterion is credited below.

Necessity: $n=1$ or $r=0$ is immediate. If $r+a-1\ge n$, then $r(n-r)\le r(a-1)\le b(a-1)$. Otherwise the event $[J]_n<r$ implies $[X+J]_n<r+a-1$, whence
$$\frac{(k+1)r}{b}\le\frac{r+a-1}{n},$$
which gives the claimed inequality.

Sufficiency, including positivity:

* If $a=1$, feasibility is equivalent to $n\mid b$; if $r=0$ (including $n=1$) independent uniform $X,J$ works.
* If $a\ge n$, let $\alpha_u,\beta_v$ be the residue probabilities of independent uniform variables on $[a],[b]$. Each residue probability exceeds $1/(2n)$, since $\lfloor a/n\rfloor/a>1/(2n)$ and likewise for $b$. The table $\pi_{uv}=(\alpha_u+\beta_v-1/n)/n$ is strictly positive, has the specified residue marginals, and each modular antidiagonal sums to $1/n$. Split the residue probabilities equally among the original indices of each residue to obtain positive entries.
* If $b<n$, the criterion says $L=a+b-1\ge n$. Use the positive largest-interval coupling uniform on $[L]$; also choose a centered coupling with ordinary sum uniform on $[L-n,n-1]$, of length $L'=2n-L$. The latter satisfies $|a-b|+1\le L'\le L$ and $L'\equiv L\pmod2$ (since $b<n$). Mix these couplings with weights $L/(2n),L'/(2n)$. Residues below $L-n$ occur twice in the first interval and none in the second; the others occur once in each. Each residue has probability $1/n$. Positivity follows from the first mixture component.
* Let $2\le a<n\le b$, $0<r<n$. Set $V=[J]_n$, $e=n-r$, and
  $$\lambda_-=r/n,\quad \lambda_+=\min(1,(r+a-1)/n),\quad \lambda_*=(k+1)r/b.$$
  Within the short segment $[r]$ and long segment $[r,n-1]$, require $V$ to be conditionally uniform; their masses are $\lambda$ and $1-\lambda$. At $\lambda_-$ the independent uniform $X,V$ table is everywhere positive. At $\lambda_+$, if $e\ge a$, couple $X$ with the short segment so that its ordinary sum is uniform on $[r+a-1]$ using the largest-interval construction. On the long segment choose $X'=a-1-X$ and $W$ of length $e-a+1$ with largest uniform sum $V-r=X'+W$. Then $X+V=r+a-1+W$ is uniform on $[r+a-1,n-1]$, and positivity holds exactly at compatible cells. The mixture with masses $\lambda_+,1-\lambda_+$ gives uniform $X$ and modular sum. If $e<a$, use only the short segment: the preceding case of two lengths smaller than $n$ gives uniform modular sum since $a+r-1\ge n$.
  
  Feasibility says $\lambda_-<\lambda_*\le\lambda_+$. Interpolate the endpoint tables to $\lambda_*$. Each residue now has its correct multiplicity probability in $[b]$; distribute its column mass equally across its preimages. This preserves uniform $X$, uniform $J$ and uniform modular sum. Whenever $\lambda_*<\lambda_+$, positivity follows from the positive left-endpoint component. Equality of the two parameters can occur only when $e\ge a$ and the theorem's nontrivial equality condition holds.

For the exceptional case, $r,e\ge a$ follows from $re=(a-1)b$ with $k\ge1$: if either factor were at most $a-1$, the other would be strictly less than $b$, a contradiction. The inclusion $\{V<r\}\subseteq\{[X+V]_n<r+a-1\}$ is now an equality in probability. Thus $V\ge r$ forces $r+a-1\le X+V\le n-1$ (wrapping would produce a residue below $r+a-1$). The right-endpoint construction above is positive on exactly these cells of the long segment and all cells of the short segment. For each fixed row $i$ there are $a-1-i$ forbidden residues at the start of the long segment and $i$ at its end, each appearing $k$ times. The number of zeros is $ka(a-1)$.

Finally, all constraints have rational coefficients. A real feasible probability vector with a specified positive support admits a rational vector with the same support: solve the rational linear equalities on the allowed coordinates and approximate real free parameters by rational ones sufficiently closely to preserve positivity. This completes all assertions.

## Theorem M2 — higher-dimensional existence and precise support

For lengths $d_1,\ldots,d_s\ge1$ and modulus $q\ge1$, let $M=\max_i d_i$, fix $j$ with $d_j=M$, set $D=\sum_{i\ne j}(d_i-1)$, and write $M=kq+r$, $0\le r<q$. A probability array on $\prod_i[d_i]$ with each individual marginal and the ordinary sum modulo $q$ uniform exists if and only if
$$r(q-r)\le MD.$$
There is a strictly positive array except in the feasible equality case with $D\ge1,k\ge1,0<r<q$. In that case write $z=x_j$, $w=\sum_{i\ne j}x_i$, and $B=\prod_{i\ne j}d_i$. The exact common zeros are
$$r\le[z]_q<q,\qquad w+[z]_q\notin[r+D,q-1].$$
There are $kDB$ common zeros and $(M-kD)B$ simultaneously attainable positive entries. All feasible support claims can be realized rationally.

### Proof

If $q=1$ or $D=0$, use the independent distribution in the feasible cases. Otherwise for necessity write $Z=X_j$ and $0\le W=\sum_{i\ne j}X_i\le D$. If $r=0$ or $D\ge q-r$, the inequality is automatic. In the other cases $[Z]_q<r$ implies $[Z+W]_q<r+D$; comparison of probabilities yields $(k+1)r/M\le(r+D)/q$, as desired.

For sufficiency we use an exact deaggregation: if $W$ is uniform on $[1+A]$, where $A=\sum_{i\in I}(d_i-1)$, conditionally choose
$$\Pr((X_i)_{i\in I}=x\mid W=w)=\frac{\prod_{i\in I}\binom{d_i-1}{x_i}}{\binom A w}\quad\text{for }\sum_{i\in I}x_i=w.$$
This is the distribution of counts preceding a special item in a uniformly random permutation of $A+1$ items, grouped into classes of sizes $d_i-1$. The special item's relative position within each class is uniform, so every $X_i$ is uniform, and the indicated conditional probability is positive at every compatible tuple.

If $q\le M$, apply M1 to $Z,W$ with lengths $M,D+1$. When $D+1\le M$, its inequality is exactly the displayed one. When $D+1>M$, both lengths are at least $q$ and the positive residue construction in M1 applies. Then deaggregate $W$. If $q>M$, feasibility says $q\le1+\sum_i(d_i-1)$. Take a minimal index subset $I$ whose widths sum to at least $q-1$. Choose any $h\in I$; the lengths $d_h$ and $1+\sum_{i\in I\setminus\{h\}}(d_i-1)$ are both smaller than $q$, but their sum minus one is at least $q$. By M1 choose an everywhere-positive table, deaggregate, and add the remaining independent uniform variables. This proves existence and positivity outside the exceptional case.

At equality in the exceptional case, $D=r(q-r)/M<\min(r,q-r)$. The event inclusion above is saturated, so for $[z]_q\ge r$ the sum $w+[z]_q$ must lie between $r+D$ and $q-1$. Conversely M1 with lengths $D+1,M$, followed by deaggregation, gives positive probability at every other compatible tuple. For fixed other coordinates there are exactly $D$ forbidden residues among the $q-r$ residues in that segment, each occurring $k$ times; multiplying by $B$ proves the count. Rationality is preserved.

## Prior literature and scope

- Shen and Chen, *Absolutely maximally entangled states in tripartite heterogeneous systems*, Quantum Information Processing 20, 111 (2021), [DOI](https://doi.org/10.1007/s11128-021-03034-y): introduces magic solution arrays and the original tripartite application.
- Perchet, Rigollet and Le Gouic, *An Algorithmic Solution to the Blotto Game Using Multimarginal Couplings*, Operations Research 72 (2024), 2061–2075, [DOI](https://doi.org/10.1287/opre.2023.0049): known joint mixability theorem used in the ordinary-sum coupling. General beta-binomial couplings and deaggregation are standard.
- Wang and Wang, *Joint Mixability*, Mathematics of Operations Research 41 (2016), 808–826, [DOI](https://doi.org/10.1287/moor.2015.0755).

The explicit modular residue criterion and exact support counting are the results recorded here. The simpler no-wrap interval regime is an application of the known mixability theory; no claim of a new general coupling theorem or of a general classification of heterogeneous AME states is made. A targeted literature search on 2026-12-23 did not locate an identical full residue-and-support theorem; historical priority is not certified.

---

<a id="result-02"></a>
## 2. Two-row fixed-representation phase completion
Original result file: `03-msa/two-row-phase-completion.md`

# Fixed modular-sum phase completion for two-row arrays

## Theorem M3

Let $m,n\ge2$ and $Y=2P$ be an unnormalized $(2,m,n)$-MSA, so $y_{0j}+y_{1j}=2/m$. For each residue $s\in\mathbb Z_n$ set $J_s=\{j\in[m]:j\equiv s\pmod n\}$, $c_s=|J_s|$, $A_s=\sum_{j\in J_s}y_{0j}$. A state of the fixed form

$$|\psi\rangle=\sum_{i=0}^1\sum_{j=0}^{m-1}\sqrt{y_{ij}/2}\,e^{i\theta_{ij}}|i,j,[i+j]_n\rangle$$

is one-uniform for some phases if and only if $c_s\le2$ for every $s$, and $A_s=2/m$ whenever $c_s=2$.

Consequently phase-completable arrays exist exactly for $n=m$, $n=m+1$, $m=n+1$, or $m=2n$; in these four cases every MSA is phase-completable. Writing $x_j=my_{0j}/2$, all arrays have the following forms (the second row has fractions $1-x_j$).

| Parameters | Fractions |
|---|---|
| $n=m$ | $x_j=1/2$ |
| $n=m+1$ | $x_j=(m-j)/(m+1)$ |
| $m=n+1$ | $x_s=s/n$ for $1\le s<n$; $x_0=t,x_n=1-t$, $t\in[0,1]$ |
| $m=2n$ | $x_s=t_s,x_{s+n}=1-t_s$, $t_s\in[0,1]$ |

In the last two cases zero phases are possible precisely at vertices of the respective segment or cube. Hence the numbers of fixed-index zero-phase arrays in the four displayed cases are respectively 1, 1, 2 and $2^n$. This corollary is the canonical form of the former separate nonnegative classification, not an additional independent theorem.

### Proof

The one-party reductions on the first and third parties are automatically diagonal: equality of the two traced coordinates forces equality of the remaining coordinate. Their diagonal entries are fixed by the MSA. The second party has a block for each residue $s$; twice that block is the Gram matrix of column vectors
$$v_j=(\sqrt{y_{0j}}e^{i\theta_{0j}},\sqrt{y_{1j}}e^{i\theta_{1j}})^T,\qquad j\in J_s.$$
For a maximum mixed second party we require mutually orthogonal columns of squared norm $2/m$. Hence $c_s\le2$, and a two-column block is a scaled unitary, so $A_s=2/m$. Conversely if $c_s=2$ and the row sum condition holds, let $t=my_{0j}/2$. Choose its two-column block as
$$\sqrt{2/m}\begin{pmatrix}\sqrt t&\sqrt{1-t}\\\sqrt{1-t}&-\sqrt t\end{pmatrix}.$$
Single-column blocks need no restriction; this establishes the exact condition.

Write $B_s=mA_s/2$. The modular antidiagonal sum equals $A_s+2c_{s-1}/m-A_{s-1}=2/n$, hence
$$B_s-B_{s-1}=m/n-c_{s-1},\qquad \sum_s B_s=m/2.$$
For $m=kn+r$, $0\le r<n$, solving gives
$$B_s=\frac{m+r(n-r)}{2n}+\frac{sr}{n}-\min(s,r).$$
The existence criterion M1 excludes $n>m+1$, while $c_s\le2$ excludes $m>2n$. If $m=n+r$ with $2\le r<n$, then $c_0=c_1=2$ but $B_0-B_1=1-r/n>0$, contradicting $B_0=B_1=1$. Substituting each surviving parameter into the formula gives exactly the displayed table (and its entries are in $[0,1]$). All MSA equalities are satisfied by the row sums and difference recurrence. Nonnegative columns in a two-column orthogonal block must have disjoint support, which holds precisely when its parameter is zero or one.

## Scope and prior literature

Bryan et al., *Locally Maximally Entangled States of Multipart Quantum Systems*, Quantum 3, 115 (2019), [DOI](https://doi.org/10.22331/q-2019-01-06-115), and Shen and Chen (2021), [DOI](https://doi.org/10.1007/s11128-021-03034-y), already treat general tripartite LME/AME existence and relevant local-unitary classes. The $(2,m,m+1)$ boundary probabilities also occur in Bryan et al. This theorem concerns exactly the prescribed integer modular-sum representation, not new unrestricted AME parameters or new local-unitary classes. The two-column unistochastic completion is standard; the restricted parameter and matrix classification is the result recorded here.

---

<a id="result-03"></a>
## 3. Five-party nonconstant probability weights
Original result file: `03-msa/five-party-nonconstant-weights.md`

# Five-party ordinary modular-sum AME representations

## Theorem M6 — exact probability-weight condition in the indicated family

Let $q\ge2$, $g=\gcd(q,2)$ and $w=(w_0,\dots,w_{q-1})$ be a probability vector. On $x\in\mathbb Z_q^4$ put
$$S=x_1+x_2+x_3+x_4,\quad L=x_1-x_2-x_3+x_4,\quad Q=x_1x_2+x_2x_3+x_3x_4.$$
Let $p(x)=q^{-3}w_{L(x)}$ and, for arbitrary real phases $\theta_\ell$, define
$$|\Psi\rangle=q^{-3/2}\sum_x\sqrt{w_{L(x)}}e^{i\theta_{L(x)}}\omega^{Q(x)}|x,S(x)\rangle,\qquad \omega=e^{2\pi i/q}.$$
Then the following are equivalent:
- $p$ is a higher-dimensional MSA (with four free coordinates);
- $\sum_{\ell\equiv u\bmod g}w_\ell=1/g$ for every $u\in[g]$;
- some phases produce AME$(5,q)$;
- every choice of these phases produces AME$(5,q)$.

In particular, strictly positive nonconstant weight examples exist for every $q\ge3$: choose any positive nonuniform probability vector for odd $q$, and for even $q\ge4$ perturb two entries in the same parity class oppositely from uniform. For $q=2$ these particular weights must be uniform (a statement about this family).

### Proof

Each $L=\ell$ fiber has $q^3$ points; fixing one free coordinate leaves $q^2$ points within each fiber. To count $S=s,L=\ell$, put $u=x_1+x_4,v=x_2+x_3$. The equation $2u=s+\ell$ has $g$ solutions exactly when $s\equiv\ell\pmod g$. Each $(u,v)$ has $q^2$ preimages. Thus $\Pr(S=s)=g/q\sum_{\ell\equiv s\bmod g}w_\ell$. This proves the first equivalence and necessity for AME.

For sufficiency use the flat vectors
$$|\psi_t\rangle=q^{-2}\sum_x\omega^{Q(x)+tL(x)}|x,S(x)\rangle.$$
Set $f(\ell)=\sqrt{qw_\ell}e^{i\theta_\ell}$. Its Fourier expansion $f(\ell)=\sum_t c_t\omega^{t\ell}$ has $\sum_t|c_t|^2=1$; therefore $\Psi=\sum_t c_t\psi_t$. We analyze $R_J(t,t')=\operatorname{Tr}_{J^c}|\psi_t\rangle\langle\psi_{t'}|$ for retained pairs $J$.

Write $\delta=t-t'$. For two retained free coordinates the row minus column differences are $h,-h$ in their listed order because the traced fifth coordinate must agree. For a pair $i5$ both differences are $h$, since the other free coordinates agree. Fix the retained coordinates; for two retained free coordinates the remaining free coordinates in the trace run over two independent variables. For $i5$, eliminate the largest-index traced free coordinate via $S=s$. In each case the coefficient of these two summation variables in the phase difference $Q(x)-Q(x')+tL(x)-t'L(x')$ is displayed below. Terms not depending on the two variables are irrelevant to cancellation.

| Pair | Variables | Coefficients |
|---|---|---|
| $12$ | $x_3,x_4$ | $-h-\delta,\delta$ |
| $13$ | $x_2,x_4$ | $-\delta,-h+\delta$ |
| $14$ | $x_2,x_3$ | $h-\delta,-h-\delta$ |
| $23$ | $x_1,x_4$ | $h+\delta,-h+\delta$ |
| $24$ | $x_1,x_3$ | $h+\delta,-\delta$ |
| $34$ | $x_1,x_2$ | $\delta,h-\delta$ |
| $15$ | $x_2,x_3$ | $h-2\delta,-2\delta$ |
| $25$ | $x_1,x_3$ | $h,h-2\delta$ |
| $35$ | $x_1,x_2$ | $-h,-2\delta$ |
| $45$ | $x_1,x_2$ | $-h+2\delta,-h$ |

For example on pair $14$, the linear portion of the quadratic phase difference is $hx_2-hx_3$ and $L(x)=L(x')$. For pair $15$, substitute $x_4=s-x_1-x_2-x_3$; the two coefficients are $h-2\delta,-2\delta$. All other entries follow by the same substitution.

When $t=t'$, the coefficients both vanish only when $h=0$, giving $R_J(t,t)=I/q^2$. For $\delta\ne0$ the table forces cancellation unless $2\delta=0$. If $q$ is odd there is no such nonzero difference. If $q=2k$, the exceptional case $\delta=k$ gives the same $R_J^*$ independently of $t$: for the four pairs $12,13,24,34$ it is zero; for $i5$ it is diagonal with entries $q^{-2}(-1)^s$ for fifth-party sum label $s$ (since $L\equiv S\pmod2$); for $14$ and $23$ it only connects $(u,v)$ with $(u-k,v+k)$, with entries $q^{-2}(-1)^{u+v}$ and $q^{-2}(-1)^k$, respectively. These follow by substituting the forced differences from the table; in each surviving case $L(x)=L(x')$, so the common $t$ cancels.

Thus the reduction of $\Psi$ equals $I/q^2+R_J^*\sum_t c_t\overline{c_{t+k}}$ in the even case. Fourier orthogonality gives
$$\sum_t c_t\overline{c_{t+k}}=q^{-1}\sum_\ell(-1)^\ell|f(\ell)|^2=\sum_\ell(-1)^\ell w_\ell.$$
This vanishes exactly under the required parity balance, independently of the chosen phases. The odd case already gave $I/q^2$. Hence every two-party marginal is maximally mixed.

## Scope

Five-party AME existence is already known for all $q\ge2$. The graph-state and graph-code techniques used here are standard; the contribution recorded is the fixed ordinary modular-addition representation and its exact allowed probability profile, including the even-modulus balance constraint, not new AME parameters. No exhaustive historical priority claim is made.

## Heterogeneous five-party nonconstant tables (odd modulus)

Let $q\ge3$ be odd, $2\le r\le q$, $k\in\mathbb Z_q\setminus\{0\}$, and $\omega=e^{2\pi i/q}$. If a nonzero complex list $(\eta_i)_{i=0}^{r-1}$ satisfies $|\eta_i|<1/2$ and
$$
\sum_i\eta_i=\sum_i\eta_i\omega^{ki}=\sum_i\eta_i\omega^{-2ki}=0,
$$
then there exists a two-uniform state on dimensions $(r,q,q,q,q)$ in ordinary modular-sum representation with strictly positive nonconstant weights
$$
p_{iyzt}=(rq^3)^{-1}\big(1+2\Re(\eta_i\omega^{k(y-z)})\big).
$$
Such lists exist exactly when $r>|\{1,\omega^k,\omega^{-2k}\}|$. In particular this suffices for all $r\ge4$, and for $r\ge3$ if $3\mid q$ by choosing $k=q/3$. Neither condition is claimed necessary for other weight ansätze.

**Proof.** Let
$$
\phi_{ij}=q^{-3/2}\sum_{y,z,t}\omega^{(y-z)(t+j)+iz}|y,z,t,i+y+z+t\rangle.
$$
These four-site states satisfy $\operatorname{Tr}_{X^c}|\phi_{ij}\rangle\langle\phi_{i'j'}|=\delta_{ii'}\delta_{jj'}I_q/q$ for each single site $X$. Indeed in a one-site cross trace the two independent traced-variable character coefficients, writing $u=i-i'$, $v=j-j'$, are $(u-v,-u),(v,u),(v-u,2u-v),(v,u-v)$ for the four sites respectively; each vanishes precisely when $u=v=0$, when the retained row/column agree and there are $q^2$ terms. This also proves orthonormality. For same indices $i,j$, the two-site cuts $BC,BD,BE$ (using $B,C,D,E$ for $y,z,t,i+y+z+t$) have off-diagonal character coefficients $2h,h,-h$, respectively, where $h$ is the first retained difference; $q$ odd ensures only $h=0$ survives. Each diagonal has $q$ terms; complements yield the other three cuts. Thus each $\phi_{ij}$ is two-uniform.

Choose $A_i=\sqrt{(1+\sqrt{1-4|\eta_i|^2})/2}>0$, $B_i=\eta_i/A_i$. Then $|A_i|^2+|B_i|^2=1$, $B_i\bar A_i=\eta_i$. Set $\Xi=r^{-1/2}\sum_i|i\rangle(A_i\phi_{i0}+B_i\phi_{ik})$. The single-site cross identities prove flatness on the four pairs including the first site. For the remaining six pairs, diagonal branch terms are flat. In $\operatorname{Tr}_{UV^c}|\phi_{ik}\rangle\langle\phi_{i0}|$, the matching modular sum fixes retained coordinate differences either $h,-h$ for two free coordinates or $h,h$ for a free and sum coordinate. Subtract phases, eliminate a traced variable via the fixed sum coordinate $s=i+y+z+t$ if retained, and sum in the remaining variable. The resulting coefficients and surviving phases are:

| cut | coefficient | forced $h$ | remaining exponent |
|---|---|---|---|
|BC| $2h$ |0| $k(y-z)$ |
|BD| $h-k$ |$k$| $kt+k^2$ |
|CD| $k-h$ |$k$| $-kt-k^2+ki$ |
|BE| $-(h+k)$ | $-k$| $-ks+ki+2ky$ |
|CE| $h+k$ | $-k$| $ks-2ki-2kz$ |
|DE| $2(h+k)$ | $-k$| $0$ |

Each surviving term has magnitude $q^{-2}$. For each fixed retained row/column, the indices and phase apart from the specified factors $\omega^{ki},\omega^{-2ki}$ are independent of $i$. Thus the three assumed weighted sums kill all cross terms, including the conjugates. Expanding the amplitude yields the formula for $p$. The weights are positive and some $\eta_i\ne0$ produces nonconstant real parts across the powers of a character of odd order at least three. Finally the three equations are the evaluations of $G(T)=\sum_i\eta_iT^i$ at $1,\omega^k,\omega^{-2k}$; evaluation at $h$ distinct nodes has rank $\min(h,r)$ by the Vandermonde minors. A nonzero kernel vector can be scaled to meet the strict modulus bounds. ∎

**Coverage:** finite-abelian graph-code methods and the underlying generalized uniform states are known (Schlingemann–Werner, [Phys. Rev. A 65, 012308](https://doi.org/10.1103/PhysRevA.65.012308)). The specific three moment conditions and ensuing positive nonconstant modular-sum probability tables are the candidate result, not an ordinary heterogeneous existence classification. The six cross-phase expressions were independently re-expanded symbolically.

For completeness, the absence of nonconstant probability in the binary ordinary-sum representation is not restricted to the ansatz above. Any $N$-party binary state supported on $\{x:\sum_i x_i=0\bmod2\}$ and $\lfloor N/2\rfloor$-uniform has uniform computational-basis probability on that entire even-parity subspace: every nonconstant character on the subspace has a representative on at most $\lfloor N/2\rfloor$ sites, since a character equals its complementary character there. All those expectations vanish by uniformity, and Fourier inversion on the subspace forces uniform probability. This is a standard Fourier argument, not an independent contribution.

---

<a id="result-04"></a>
## 4. Six-party nonconstant probability weights
Original result file: `03-msa/six-party-nonconstant-weights.md`

# Nonconstant ordinary modular-sum probability tables for six-party states

Write $x\in\mathbb Z_q^5$, $S(x)=\sum_i x_i$, $\omega=e^{2\pi i/q}$. All the states below have support confined to the ordinary modular-sum constraint $z_6=S(x)$. A probability table in this representation is a high-dimensional MSA when the single-coordinate marginals, including that of the modular sum, are uniform. Here the stronger three-party diagonal uniformity follows from three-uniformity. The ordinary AME(6,q) existence problem is **not** claimed as new.

## 1. Two-valued positive weights and exact phase criterion

For $q\ge5$, $\gcd(q,6)=1$, put
$$
U=x_1+2x_2+3x_3+2x_4+x_5,\quad V=-x_1-x_2+x_4+x_5,\quad \Delta=\mathbf1_{U=V=0}.
$$
Then the state
$$
q^{-7/2}\sum_x(q^2\Delta(x)-2)|x,S(x)\rangle
$$
is three-uniform, with positive nonconstant probability $q^{-7}(q^2\Delta-2)^2$. More generally, weights $p_0,p_1\ge0$ at $\Delta=1,0$ with $p_0+(q^2-1)p_1=q^{-3}$ admit constant phases $0,\phi$ on the two classes iff
$$
2\sqrt{p_0p_1}\cos\phi+(q^2-2)p_1=0.
$$
Such $\phi$ exists exactly when $0\le p_1\le4/q^7$.

**Proof.** Let $H_0=\{z\in\mathbb Z_q^6:z_1+\cdots+z_5-z_6=0\}$, and let $C\subset H_0$ be the kernel of the three-row matrix
$$
A=\begin{pmatrix}1&1&1&1&1&-1\\1&2&3&2&1&0\\-1&-1&0&1&1&0\end{pmatrix}.
$$
The 20 three-column minors have absolute values in $\{1,2,3,4\}$, verified by exact code (`verify_six_body.py`, in the complete archive), so all are units modulo $q$. Thus $C$ has exactly one word extending each prescribed value of any three coordinates. On $H_0$ each such prescription has $N=q^2$ extensions, exactly one in $C$. For any balanced bipartition, group rows and columns by the compatible signed partial sums; the amplitude matrix has $q$ square blocks of size $N$. In each, membership in $C$ is a permutation matrix $P$. The unnormalized real amplitude block is $NP-2J$, with $J$ all ones. Since $PJ=JP^T=J$, $J^2=NJ$, its Gram matrix is $N^2 I$. Normalization $q^{-7/2}$ gives reductions $q^{-3}I$.

For the two phases the block is $(\sqrt{p_0}-e^{i\phi}\sqrt{p_1})P+e^{i\phi}\sqrt{p_1}J$. Its Gram matrix has off-diagonal coefficient $2\sqrt{p_0p_1}\cos\phi+(N-2)p_1$ at $J$ and diagonal $p_0+(N-1)p_1=q^{-3}$. Vanishing is necessary and sufficient. If $p_1>0$, solve the cosine condition iff $(N-2)^2p_1\le4p_0$, equivalently $N^2p_1\le4q^{-3}$; $p_1=0$ works automatically. The displayed real state is the endpoint $\phi=\pi$. Replacing $-2$ by $e^{i\theta}-1$ in the amplitude $q^2\Delta-2$ yields the continuous unitary reflection family with strict positivity and nonconstancy for $\theta\not\equiv0\pmod{2\pi}$. ∎

For comparison only, equal absolute real amplitudes on **all** $q^5$ positions are impossible for odd $q$: the balanced blocks would be real sign matrices of odd order $q^2$, whose distinct rows cannot have zero inner product. This is the classical Hadamard parity obstruction, not an independent novelty claim.

## 2. Two-function Fourier criterion

With the same $q,U,V$, let $H:\mathbb Z_q^2\to\mathbb C$ satisfy $\sum_{u,v}|H(u,v)|^2=q^2$. Then
$$
q^{-5/2}\sum_x H(U,V)|x,S(x)\rangle
$$
has uniform three-party diagonal marginals, and is three-uniform iff $|h(b,c)|=1$ for all $b,c$, where $h(b,c)=q^{-1}\sum_{u,v}H(u,v)\omega^{-bu-cv}$.

**Proof.** For any fixed three coordinates and prescribed $U,V$, the same unit minors of $A$ imply a unique completion, so the diagonal mass is $q^{-5}\sum|H|^2=q^{-3}$. Consider the state
$$
q^{-3/2}\sum_{a,b,c}h(b,c)|a+b-c,a+2b-c,a+3b,a+2b+c,a+b+c,a\rangle.
$$
The six coordinate linear forms have every triple invertible, by the same minors after the sign change of the last column. On either half of any balanced cut the three parameters are bijective to the retained coordinates; reductions are diagonal with eigenvalues $q^{-3}|h(b,c)|^2$. Thus the stated equivalence holds. Apply the positive normalized Fourier transform on the first five sites and its inverse on the last. Summing in $a$ gives the constraint $z_6=S(x)$, and summing in $b,c$ gives $q H(U,V)$, with total factor $q^{-5/2}$. Local unitaries preserve all marginal spectra. ∎

This is an explicit fixed-representation specialization of the known Fourier transform of phased minimal-support MDS states, not a new general AME construction method.

## 3. Single-function wheel-phase criterion

For every $q\ge2$, define $Q(x)=x_1x_2+x_2x_3+x_3x_4+x_4x_5+x_5x_1$, $L=x_2+x_3-x_4-x_5$. Given $\sum_t|c_t|^2=1$, set $f(l)=\sum_t c_t\omega^{tl}$. Then
$$
|\Psi_f\rangle=q^{-5/2}\sum_x f(L(x))\omega^{Q(x)}|x,S(x)\rangle
$$
is three-uniform iff, for every $h\ne0$ modulo $q$,
$$
\sum_t c_{t+h}\bar c_t\omega^{-ht}=\sum_t c_{t+h}\bar c_t\omega^{-2ht}=0. \tag{1}
$$

**Proof.** Normalization follows from the uniform fibers of $L$ and Parseval. Fourier transform the sixth site; the resulting phase corresponds to the wheel on six vertices, with center vertex 6 and five-cycle $1,\ldots,5$. For any balanced cut $A|B$, its integer cross matrix $C$ has determinant $\pm1$ (ten representatives checked in the exact certificate). Let $\ell=(0,1,1,-1,-1,0)^T$, $v=C^{-T}\ell_B$, $\gamma=\ell_A^T v$. Removing intra-half phases, the rescaled amplitude matrix is $\sum_t c_t W_t U_0$, where $U_0(a,b)=q^{-3/2}\omega^{a^TCb}$ is unitary and $(W_t g)(a)=\omega^{t\ell_A^T a}g(a+tv)$. Multiplication yields $W_{t+h}W_t^\dagger=\omega^{-\gamma ht}W_h$, so the Gram matrix is
$$
\sum_h W_h\sum_t c_{t+h}\bar c_t\omega^{-\gamma ht}.
$$
Each $\ell_B$ contains a unit entry, so $hv$ are distinct for distinct $h$; the $W_h$ have disjoint matrix supports. The identity coefficient is one. For cuts containing vertex 1, in lexicographic order the ten $\gamma$ values are $1,1,2,2,2,1,2,1,2,2$, exactly verified; complements have the same $\gamma$ by transposition. Thus (1) is necessary and sufficient, also for composite or even $q$. ∎

For odd $q$ with $d^2\mid q$, $d\ge3$, the period-$d$ choice $c_t=q^{-1/2}(1-2\mathbf1_{d\mid t})$ satisfies (1): sum over $t=u+dv$, whose inner sum vanishes unless $q/d\mid h$. In that case $d\mid h$ and $c_{t+h}\bar c_t=1/q$; the full nontrivial character sum vanishes. The Fourier amplitudes are $\sqrt q(d-2)/d$ at zero, $-2\sqrt q/d$ at nonzero multiples of $q/d$, zero elsewhere. Thus the nonzero weights are not all equal, but this example does not give strict positivity.

For $q=3$, (1) at $h=1$ makes $c_{t+1}\bar c_t$ constant. If zero, at most one $c_t\ne0$, giving flat $|f|^2=1$; otherwise all moduli are equal and phase ratios constant, giving one weight 3 and two zeros. For $q=4$, (1) at $h=2$ yields $\Re(c_2\bar c_0)=\Re(c_3\bar c_1)=0$. With all four nonzero, write $c_0=A,c_2=iC,c_1=Be^{i\phi},c_3=iDe^{i\phi}$ after a common phase, with $A,B,C,D$ nonzero real. At $h=1$ the equations are $(AB-CD)e^{i\phi}+(BC+AD)e^{-i\phi}=0$ and $(AB+CD)e^{i\phi}+i(AD-BC)e^{-i\phi}=0$. Equality of squared moduli in each and subtraction gives $8ABCD=0$, contradiction. Exactly three nonzero coefficients would give exactly two nonzero consecutive products; the two character equations have invertible two-column coefficient matrix, again impossible. With two nonzero coefficients, the indices must differ by two (otherwise one nonzero consecutive product); their real cross term is zero, giving $|f(l)|^2=1$. A single nonzero coefficient also gives weight one. These restrictions concern only the specified wheel ansatz, not general ordinary-sum states.

## 4. Exact strict-positive modulus-nine instance

For odd $q$, any vector $z$ such that $|z_t|=|(Fz)_t|=1$ gives a solution via
$$
f(l)=q^{-1/2}\omega^{-l^2/2}\sum_t z_t\omega^{-t^2+lt}, \tag{2}
$$
with $1/2$ interpreted modulo $q$; conversely every solution of (1) is of this form (up to scalar phase). Here $F_{st}=q^{-1/2}\omega^{st}$. Indeed with $D_\gamma=\operatorname{diag}(\omega^{\gamma t^2/2})$, (1) is the zero autocorrelation condition for $D_{-\gamma}c$, $\gamma=1,2$, or $|\sqrt q FD_{-\gamma}c|=1$. Set $c=q^{-1/2}D_1F^\dagger D_{-1}z$. The first condition is immediate. With $G_\pm=\sum_t\omega^{\pm t^2/2}$, the bijection $(t,u)\mapsto(t-u,t+u)$ and character orthogonality give $|G_\pm|=\sqrt q$. Completing the square gives $(FD_{-1}F^\dagger D_{-1}z)_s=(G_-/\sqrt q)\omega^{s^2/2}(Fz)_{-s}$. Similarly $\sqrt q Fc=(G_+/\sqrt q)f$ with (2). All transformations are invertible, giving the converse. This is an application of known biunimodular sequence theory.

For $q=9$, the following exact algebraic choice gives strictly positive, nonconstant weights. Let $\xi$ be the unique root of $X^4-17X^3-111X^2-113X+61$ in $(-1.947761853559,-1.947761853557)$; let $v=\sqrt{1-\xi^2/4}$ and $C=\xi/2+iv$. Define
$$
T=\frac{4\xi^3-78\xi^2-195\xi+22}{54}
 +iv\frac{-8\xi^3+156\xi^2+498\xi-179}{81},
\quad
P=\frac{-17\xi^3+300\xi^2+543\xi-287}{162}
 +iv\frac{\xi^3-30\xi^2+117\xi+40}{81}.
$$
Put $G(Z)=Z^3-TZ^2+P\bar T Z-P$. Let $t_A,t_B,t_D$ be the roots of the real cubic $H(t)=\Re((1-it)^3G((1+it)/(1-it)))$ in the disjoint intervals
$$
(-.582646,-.582642),\quad (.251491,.251496),\quad (-.961174,-.961170).
$$
Set $A,B,D=(1+it)/(1-it)$ respectively, and $z=(1,A,B,C,D,D,C,B,A)$.

**Exact proof of the instance.** The certificate checks opposite signs and a positive derivative for the quartic interval, the identities $|T|^2=2-\xi, |P|^2=1$, and $P\ne1$, by rational arithmetic and polynomial reduction. For $J(t)=(1-it)^3G((1+it)/(1-it))$, self-inversiveness gives $J=-P\bar J$ for real $t$. Therefore $\Re J=0$ implies $J=0$, since $P\ne1$. The cubic $H$ is nonzero of degree three; each interval has opposite endpoint signs by exact rational interval computations. Hence each contains precisely one root, and $A,B,D$ are distinct unit-circle roots of $G$, with elementary symmetric functions $T,P\bar T,P$.

Write $K=T\bar C+C\bar T+|T|^2$, $r_X=2\Re((1-\bar C)X)$, $s_X=2\Re(\bar T X)$ for $X\in\{A,B,D\}$. The first three power sums of $K+r_X$ and $s_X$ coincide. To check without numerical roots, use $\Sigma_j=A^j+B^j+D^j$, $\Sigma_0=3,\Sigma_1=T,\Sigma_2=T^2-2P\bar T,\Sigma_3=T^3-3TP\bar T+3P,\Sigma_{-j}=\bar\Sigma_j$, and expand $M_j(\lambda)=\sum_{u=0}^j\binom ju\lambda^u\bar\lambda^{j-u}\Sigma_{2u-j}$. The certificate reduces $\sum_{u=0}^j\binom ju K^{j-u}M_u(1-\bar C)-M_j(\bar T)$ to zero for $j=1,2,3$ in the rational polynomial ring with $\xi$'s quartic and $v^2=1-\xi^2/4$. Newton identities then give identical multisets. Rational intervals place $K+r_A,K+r_B,K+r_D$ respectively in $(2.9018,2.9021),(3.8233,3.8235),(1.1701,1.1703)$, and $s_D,s_A,s_B$ in the same respective intervals. Thus the matching is exact.

Because $z_t=z_{-t}$, the periodic correlations are real and $R_h=R_{9-h}$. Expanding the sums $\sum_t z_{t+h}\bar z_t$ for $h=1,2,3,4$ gives respectively
$$
K+r_A-s_D,\quad K+r_B-s_A,\quad \xi+|T|^2-2,\quad K+r_D-s_B .
$$
Each is zero; $R_0=9$. Fourier autocorrelation therefore gives $|Fz|=1$. For (2) with $\omega=e^{2\pi i/9}$, the certificate computes $|f(l)|^2$ by enclosing $r=2\cos(2\pi/9)$, the root $>1$ of $r^3-3r+1=0$ in $(1.532088886237,1.532088886239)$. It uses $\omega=r/2+i\sqrt{1-r^2/4}$, exact rational interval operations with square-root bounds checked by integer squares, and the above intervals for $A,B,C,D$. It proves the following strict bounds:

| $l$ | $|f(l)|^2$ |
|---|---|
|0| (1.238,1.241) |
|1,8| (0.353,0.355) |
|2,7| (2.477,2.480) |
|3,6| (0.728,0.731) |
|4,5| (0.318,0.321) |

Hence the probability table $9^{-5}|f(L(x))|^2$ is strictly positive and not constant, and the six-party state in Section 3 is three-uniform. All interval endpoints are rational; printed decimal approximations in the log are only explanatory. ∎

## 5. Dimension family preserving the representation

For $q\ge3$ with $9\mid q$ or with a prime divisor $p\ge5$, there is a strictly positive nonconstant ordinary modular-sum six-party probability table with a three-uniform phase completion.

**Proof.** Use respectively the modulus-nine example or Section 1 at $p$. At the complementary factor $n\ge2$ use the constant probability wheel state, three-uniform by the same unit cross determinants; $n=1$ needs no factor. The carry-preserving recursion (`carry-preserving-recursion.md`, in the complete archive) combines the two states and preserves positivity, nonconstancy and three-uniformity for arbitrary factors, including noncoprime ones. ∎

**Coverage:** Schlingemann–Werner, [Phys. Rev. A 65, 012308](https://doi.org/10.1103/PhysRevA.65.012308), already gives the relevant wheel graph code. Reflection matrices, unitary DFT, MDS arrays, two-basis biunimodular vectors and periodic sequences are established tools. Faugère, *Finding all the solutions of Cyclic 9 using Gröbner basis techniques* (2001), and the [public cyclic-nine data](https://homepages.math.uic.edu/~jan/Deflate/cyclic9.html) cover prior cyclic-nine solution theory; no claim is made to a novel cyclic root or its algebraic parametrization. The targeted search did not locate the same restricted nonconstant ordinary-sum MSA weights, the fixed wheel coefficients (1), the exact two-phase threshold, the modulus-nine positivity result in this representation, or its dimension-family consequence. These are candidate representation/weight results only. The known Hadamard parity obstruction and general Fourier/biunimodular correspondences are included as proof tools, not independent contributions. Neither the stated dimension family nor the order-four restriction is a complete general classification of six-party MSA probability tables. Exact checks (`verify_six_body.py`, in the complete archive), output (`six-body-verification.log`, in the complete archive).

---

<a id="result-05"></a>
## 5. Carry-preserving modular-sum recursion
Original result file: `03-msa/carry-preserving-recursion.md`

# Integer modular-sum recursion preserving uniformity

For $N\ge3$, $1\le t\le\lfloor N/2\rfloor$, let $\phi$ and $\chi$ be normalized $t$-uniform states of homogeneous local dimensions $m,n\ge2$, with ordinary integer modular-sum representations
$$\phi=\sum_{u\in[m]^{N-1}} A_u|u,[\sum u_i]_m\rangle,\quad
\chi=\sum_{v\in[n]^{N-1}} B_v|v,[\sum v_i]_n\rangle,$$
where $[m]=\{0,\ldots,m-1\}$ and brackets denote residues. Set $x_i=mv_i+u_i$. Then
$$\Xi=\sum_{u,v} A_uB_v|x,[\sum x_i]_{mn}\rangle$$
is $t$-uniform without a coprimality condition. Its probability table is the product of the two original tables, and strict positivity of both and nonconstancy of at least one imply the corresponding properties of the new table.

**Proof.** Normalization follows from the one-to-one free coordinates. For an arbitrary cut giving a $t$-body marginal, arrange its sides with the last coordinate on the column side. In the low-digit flattening let row label $a$ have free-coordinate sum $A(a)$; let column label $b$ have remaining free-coordinate sum $B(b)$ and last low digit $s_0$. Write $e(a)=[A(a)]_m$ and $e'(b)=[s_0-B(b)]_m$. On any nonzero matrix entry these residues coincide, and the last digit's carry is
$$\kappa(a,b)=g(a)+h(b),\quad
g(a)=(A(a)-e(a))/m,\quad h(b)=(B(b)+e'(b)-s_0)/m.$$
Both terms are integers defined on all row or column labels independently. Let $U,V$ be the old flattenings scaled by $m^{t/2},n^{t/2}$ and $W$ the new flattening scaled by $(mn)^{t/2}$. Order digits in blocks; denote by $R_j$ the permutation of the last high-digit column shifting it by $j$ modulo $n$ (choose the right-multiplication convention consistently). Directly from the carry identity,
$$W_{ab}=U_{ab} V R_{g(a)+h(b)}.$$
Zero blocks satisfy this identity independently of any carry interpretation. If the selected $t$ parties are the row side, $UU^*=VV^*=I$, then
$$ (WW^*)_{aa'}=(UU^*)_{aa'} V R_{g(a)-g(a')}V^*=\delta_{aa'}I.$$
If the selected parties are the column side, $U^*U=V^*V=I$, and
$$(W^*W)_{bb'}=(U^*U)_{bb'} R_{h(b')-h(b)}=\delta_{bb'}I.$$
Therefore all selected marginals are maximally mixed. Products of normalized probability tables give the positivity and nonconstancy claims. ∎

**Scope:** ordinary tensor products already preserve uniformity and yield the same abstract dimensions. The claim here is preservation of a specified *integer modular-sum representation*, including noncoprime factors, with its carry proof. This is not a new general AME existence theorem, and the constructed state is not claimed locally equivalent to the tensor product. Relevant prior MSA representation work: Shen–Chen, https://doi.org/10.1007/s11128-021-03034-y; exact coverage of the carry-preserving representation remains a candidate.

---

<a id="result-06"></a>
## 6. Exact modular product criterion
Original result file: `03-msa/modular-product-and-nonnegative-three-party.md`

# Modular product criterion

Use $M(l,m,n)$ for a nonnegative array with row sums 1, column sums $l/m$, and sums $l/n$ over each class $i+j\bmod n$. The normalized probability is the array divided by $l$.

## Theorem 1 — exact product criterion

Let $A\in M(l_1,m_1,n_1)$ and $B\in M(r,s,n_2)$, $N=n_1n_2$, $n_2\mid r$, $r\equiv s\pmod N$. Set $g=\gcd(r/n_2,n_1)$. The ordinary Kronecker array $C_{ri+k,sj+\ell}=A_{ij}B_{k\ell}$ belongs to $M(rl_1,sm_1,N)$ if and only if $B\in M(r,s,gn_2)$.

**Proof.** Row/column sums multiply. For a modular sum $S=s_2+n_2s_1$, first require $k+\ell=s_2+n_2c$. With $q=r/n_2$, the high-index constraint is $q(i+j)\equiv s_1-c\pmod{n_1}$ by the stated congruence. It has exactly $g$ residue solutions if $g\mid s_1-c$ and none else. Therefore the mass of the $S$-class of $C$ is $(g l_1/n_1)\sum_{k+\ell\equiv S\ (\mathrm{mod}\ gn_2)}B_{k\ell}$. This equals $r l_1/N$ for every $S$ precisely when the fine residue masses of $B$ are $r/(gn_2)$. ∎

The simultaneous radix extension with a balanced $d\times d$ array $K\in M(d,d,d)$ is the special case of independent low digits: $C_{di+u,dj+v}=A_{ij}K_{uv}$ has the required modular sum on modulus $dn$ because fixing the low sum fixes a carry and the high residue mass is independent of that carry. This is an elementary auxiliary operation, not a separate originality claim.

## Related specialization (not a separate theorem)

The fixed-index zero-phase two-row classification is the endpoint case of the exact phase-completion theorem in two-row-phase-completion.md (`two-row-phase-completion.md`, in the complete archive). That note is the sole canonical statement and proof of the classification and the counts of nonnegative arrays.

**Coverage:** Shen–Chen, https://doi.org/10.1007/s11128-021-03034-y, introduces the MSA tripartite construction. The exact finer-modulus product condition is the restricted candidate; the independent-low-digit product is a special case, not a new unrestricted AME classification.

---

<a id="result-07"></a>
## 7. Four-party modular-phase criteria and obstruction
Original result file: `03-msa/four-party-modular-phase.md`

# Four-party ordinary modular-sum phase criteria and obstructions

Here generalized AME means that the smaller Hilbert-space side of every bipartition is maximally mixed. It is **not** the assertion of all two-party marginals being maximally mixed in unequal dimensions.

## Theorem 1

For $X\subseteq\mathbb Z_q$, $|X|=r\le q$, and $|w(x,y,z)|=1$, consider the state with amplitudes $w/(q\sqrt r)$ on $(x,y,z,[x+y+z]_q)$, $y,z\in\mathbb Z_q$. Define matrices with rows $x\in X$ and columns in $\mathbb Z_q$:
$$H_t^{AB}(x,z)=w(x,t-x,z),\quad H_t^{AC}(x,y)=w(x,y,t-x),\quad H_t^{AD}(x,y)=w(x,y,t-y).$$
It is generalized AME iff $H_t^{UV}(H_t^{UV})^*=qI_r$ for all $t$ and all three families. In particular for $X=[r]$ and $w=\exp(2\pi i z(x+\alpha y)/q)$ the condition is exactly
$$r\le\min\{q/\gcd(q,\alpha),q/\gcd(q,\alpha-1)\}.$$
For $r=q$ and an arbitrary quadratic polynomial phase $\omega^{Q(x,y,z)}$ with mixed coefficients $A,B,C$ of $xy,xz,yz$, the criterion is that $A-B,A-C,B-C$ all be units modulo $q$.

**Proof.** Flatten across each of $AB|CD$, $AC|BD$, $AD|BC$. Respectively hold fixed $x+y=s-z$, $x+z=s-y$, $s-x=y+z$. Each flattening becomes a direct sum of the stated matrices divided by $q\sqrt r$. The smaller side is always the pair containing $A$, so their Gram equalities are equivalent to the generalized condition; one-site conditions follow by tracing. For the quadratic phase, remove independent row and column phases. The cross coefficients in the three blocks are $B-C,A-C,A-B$. The Fourier character sum vanishes for all distinct row differences iff those coefficients are units for $r=q$. For the displayed $z(x+\alpha y)$ and $X=[r]$, the cross coefficients are $1-\alpha,-\alpha,1$ up to sign. Their first nonzero annihilating differences are the additive orders given in the formula. ∎

## Theorem 2 — restrictions on phase classes

If $r\ge2$ and $w$ takes only values $\pm1$, the state of Theorem 1 can be generalized AME only when $4\mid q$. If $q=2m$ with $m$ odd and $r=q$, no phase separable under the CRT decomposition $\mathbb Z_q=\mathbb Z_2\times\mathbb Z_m$ can work. This includes $w=\exp(2\pi i P/q)$ for every integer-coefficient polynomial $P(x,y,z)$, of any degree.

**Proof.** Odd $q$ cannot give orthogonal real sign rows. Write $q=2m$, $m$ odd, pick distinct rows $a,b$, and let $u(y,z)=w(a,y,z)$, $v(y,z)=w(b,y,z)$. For each $t$, the sign products in the three sums
$$\sum_z u(t-a,z)v(t-b,z),\quad \sum_y u(y,t-a)v(y,t-b),\quad \sum_y u(y,t-y)v(y,t-y)$$
would each consist of $m$ negatives and $m$ positives, with product $-1$. Multiply all terms in the three families for the $m$ odd residues $t$: the right-hand product is $(-1)^{3m}=-1$. Yet for each $u(y,z)$ the number of appearances equals the number of odd values among $a+y,a+z,y+z$, an even number; similarly for $v$. The product is thus $1$, contradiction.

A CRT-separable phase factorizes the state into a four-qubit and four-$m$-level state under local coordinate permutations. Flat half-system marginals of the tensor product require flat half-system marginals of the qubit factor. This is impossible; on two copies the positive operator $\prod_{j=1}^4(I-F_j)$ would have expectation $2-8/2+6/4=-1/2$ by the swap identity, where $F_j$ swaps copies on site $j$. Integer polynomial evaluation respects each CRT component and the cyclic additive character factors over them, giving the last claim. This does not cover arbitrary nonseparable complex phases. ∎

## Theorem 3 — positive nonconstant table with sharp parameter restriction in the specified family

Let $d\ge3$, $2\le a\le d$, $0<\lambda<1/2$, $\omega=e^{2\pi i/d}$. For input $(x,u,v)\in[a]\times\mathbb Z_d^2$ use the amplitude
$$K_{xuv}=\frac{\omega^{v(x+2u)}}{d\sqrt a}
\begin{cases}\sqrt{1-\lambda}+\sqrt\lambda\,\omega^{v+2u},&x=0,\\1,&x>0.\end{cases}$$
The resulting ordinary modular-sum state is generalized AME iff $a<d/\gcd(d,2)$. Its table in the valid range is strictly positive and nonconstant.

**Proof.** Expand row zero as two character branches $t=0,1$ and the other rows as branch 0. For a pair of branches let $\delta=x-x'$, $\tau=t-t'$. On the AB flattening at $u'=u+\delta$ the variable $v$ has character coefficient $\tau-\delta$. On AC at $v'=v+\delta$ the variable $u$ has coefficient $2(\tau-\delta)$. On AD at $u+v=s-x=s'-x'$ the variable $v$ has coefficient $\delta-\tau$. For distinct branches (including distinct input rows), $1\le|\tau-\delta|\le a$, hence both it and twice it are nonzero mod $d$ if $a<d/\gcd(d,2)$. Every cross term vanishes; equal-branch weights sum in each row to 1 and diagonal Gram entries to $1/(ad)$. Conversely, put $h=d/\gcd(d,2)$; if $a\ge h$, the AC row indices $(0,0)$ and $(h-1,[1-h]_d)$ yield a nonzero character sum in branch 1 of row zero (coefficient $2h$), and zero in branch 0 (coefficient $2(h-1)$). No cancellation, so the required marginal fails. The zero-row amplitude factor has strictly positive modulus because $\sqrt{1-\lambda}>\sqrt\lambda$, and its square varies with $v$. ∎

## Theorem 4 — blockwise probability modification

Let $r\ge2$, $0<\lambda<1/2$, $b\le q$, and $b=\sum_\ell u_\ell v_\ell$ where every $u_\ell,v_\ell\ge r$ and one distinguished pair has both at least $r+1$. There is a strictly positive nonconstant probability table on $[r]\times[b]\times\mathbb Z_q$ for a generalized AME state on $(r,b,q,q)$ with ordinary modular sum. In a block write $y=B_\ell+i+u_\ell j$ for block start $B_\ell$ and low digits $i,j$; put $\zeta=e^{2\pi i/q}$ and $h_0=0,h_x=x+1$ for $x>0$. In ordinary blocks use $A_x=e^{2\pi i x(i/u_\ell+j/v_\ell)}\zeta^{h_x(z+u_\ell j)}$. In the distinguished block put $F_t=e^{2\pi it(i/u_\ell+j/v_\ell)}\zeta^{t(z+u_\ell j)}$, use $A_0=\sqrt{1-\lambda}F_0+\sqrt\lambda F_1$, $A_x=F_{x+1}$ for $x>0$. Normalize amplitudes by $\sqrt{rbq}$.

**Proof.** For AB cross reductions the trace variable $z$ removes distinct row indices (even across different blocks), since their character labels are disjoint; all labels are distinct modulo $q$ since $q\ge b\ge(r+1)^2$. Equal rows force equal $y$ by injectivity modulo $q$, and $\sum_z |A_x|^2=q$. For AC reductions sum over the matching $y$ within each block; the character in $i$ has difference $x-x'$ in ordinary blocks, or $t-t'$ in the distinguished one. For distinct rows or distinct zero-row branches this is nonzero modulo $u_\ell$; same-branch diagonal contributions give the block length. For AD, fix $s-x=h$ and substitute $z=h-y$ modulo $q$. Then $z+u_\ell j=h-B_\ell-i$, and the corresponding character in $j$ has difference $x-x'$ or $t-t'$ and vanishes in the same cases. All three marginals involving the first site are therefore flat and have the smaller dimension. Positivity and nonconstancy follow from the distinguished two-character combination. For $r=2$ the block lengths $9,12,13,15,16,17,18,19,20$ are obtained using $9$ plus combinations of $4,6$, or a single product with both factors at least 3; all integers $b\ge21$ are covered since $b-9\ge12$ is a sum of $4,6,9$ (even by $4,6$, odd after subtracting 9). ∎

## Theorem 5 — sharp obstruction in strictly increasing dimensions

Let $2\le a<b\le c<q$. If a generalized AME state on $(a,b,c,q)$ has support on $(x,y,z,[x+y+z]_q)$, necessarily $q\le b+c-a$, hence $aq<bc$. A constant table on all free coordinates is impossible.

**Proof.** At the AD|BC flattening fix $h=s-x=y+z$ modulo $q$. Its blocks have $a$ rows and $|E_h|$ columns, where $E_h=\{(y,z):y+z\equiv h\}$. If $aq\ge bc$, BC must be flat, requiring $|E_h|\le a$ in all blocks; at $h=b-1$, $|E_h|=b>a$. Thus AD must be flat and $|E_h|\ge a$ in each block. The ordinary diagonal lengths rise from 1 to $b$, remain at $b$, then decrease to 1. Folding modulo $q$ gives minimum $\max(0,b+c-q)$ (if $b+c>q$ this is attained at $h=q-1$; the double-covered early residues have the same count). This proves the inequality. A constant probability table would give independent uniform inputs whose expected primitive $q$-character of the sum equals $\prod_{d\in\{a,b,c\}}(1-\omega^d)/(abc(1-\omega)^3)\ne0$, contrary to the uniform last marginal. ∎

## Prior work and scope

Generalized AME and projection constructions are already known in heterogeneous systems; standard Fourier/complex Hadamard and graph-state methods give part of the phase conditions, and the abstract (4,6) AME is known (Rather et al., Phys. Rev. Lett. 128, 080507, https://doi.org/10.1103/PhysRevLett.128.080507). The four-party criteria, real-phase parity obstruction, sharp two-branch condition, explicit block weights and strict-dimension obstruction above are only claims about the specified ordinary integer modular-sum support. CRT separability is a direct use of known qubit nonexistence, and the unrestricted existence parameters are not claimed as novel. Targeted searches with the modular-sum and MSA terminology did not locate the entire fixed-model conclusions.

## Theorem 6 — carry-preserving heterogeneous recursion

Let $2\le l\le m\le n\le l+m-1$, $2\le a\le d$, and $P_{ij}$ a normalized $(l,m;n)$-MSA. Suppose the amplitudes $K_{xuv}$ on $(x,u,v,[x+u+v]_d)$ yield generalized AME on $(a,d,d,d)$. Then amplitudes $\sqrt{P_{ij}}K_{xuv}$ on
$$(x,di+u,dj+v,[x+d(i+j)+u+v]_{nd})$$
give generalized AME on $(a,ld,md,nd)$. The probability table is the product, hence strictly positive if both original tables are, and nonconstant if either is nonconstant. In particular Theorem 3 and $P_{0j}=(m-j)/(m(m+1)), P_{1j}=(j+1)/(m(m+1))$ give positive nonconstant representations at $(a,2d,md,(m+1)d)$ under its valid $a,d$ conditions.

**Proof.** The state is normalized by product probabilities. For AB, a cross-reduction between $(x,di+u)$ and $(x',di'+u')$ can occur only if $x+di+u=x'+di'+u'$ modulo $nd$. Under this condition the reduction is $\sum_j\sqrt{P_{ij}P_{i'j}}\sum_v K_{xuv}\overline{K_{x'u'v}}$. Reducing the congruence modulo $d$, the small state's AB flatness makes the inner sum vanish unless $x=x',u=u'$, when it equals $1/(ad)$. The congruence then forces $i=i'$ since $l\le n$. The row sum gives $1/(ald)$. AC follows by the corresponding column argument. For AD, retain $(x,s),(x',s')$; a nonzero term requires $h=s-x=s'-x'\pmod{nd}$. For each $u,v$ with $u+v=h\pmod d$, high digits must satisfy $i+j=(h-u-v)/d\pmod n$, including the carry. Sum their probabilities to $1/n$ by the MSA property. The remaining sum of $K_{xuv}\overline{K_{x'uv}}$ is a small-state AD entry, zero except for $x=x'$, equal to $1/(ad)$ then. Thus AD is flat. The pairs containing the first site have dimensions no larger than their complements because $a\le d$ and $l,m,n$ obey the triangle product constraints (in particular $n\le l+m-1\le lm$). The one-site marginals follow. The stated two-row probabilities have the required three uniform marginals by direct summation. ∎

The abstract dimensions alone also follow from an ordinary tensor product of a three-party and four-party state. The carry-preserving representation, without coprimality, is the precise retained result.

---

<a id="result-08"></a>
## 8. Odd-party ordinary modular-sum support
Original result file: `03-msa/odd-party-modular-sum-minimal-lu-support.md`

# Ordinary modular-sum representation with exact minimal LU support

Let $k\ge2$, $a,b\ge2$, $q=ab$, $\gcd(q,(2k-2)!)=1$. A $k$-uniform state at local dimensions $(a,b,q^{2k-1})$ (superscript counts factors) has the following explicit ordinary modular-sum representation; its minimum computational support size under all local unitaries is precisely $q^k$.

**Proof.** Work in $\mathbb Z_q$. The $k\times2k$ matrix with columns $(1,t,\ldots,t^{k-1})^t$ for $0\le t\le2k-2$ and the infinity column $(0,\ldots,0,1)^t$ has every $k$-column determinant a unit by the Vandermonde formula and the gcd hypothesis. Systematizing the first $k$ columns gives $[I_k|B]$ with every square minor of $B$ a unit. Normalize each column by its first entry to obtain $M$ with first row all 1 and the same minor property.

For inputs $i\in[a],j\in[b],v\in\mathbb Z_q^{k-2},y\in\mathbb Z_q^k$, put $\tau=i+aj$ and $s=[i+j+\sum v_\nu+\sum y_t]_q$. With $\omega=e^{2\pi i/q}$ set
$$|\Psi\rangle=q^{-(2k-1)/2}\sum_{i,j,v,y}\omega^{\sum_t(\tau M_{2t}+\sum_\nu v_\nu M_{\nu+2,t})y_t}|i,j,v,y,s\rangle.$$
The $q^{2k-1}$ inputs are distinct, so normalization holds. Apply positive Fourier transform to $s$ and inverse Fourier transform to every $y_t$. Character sums give exactly $q^k$ equal-modulus terms labelled by $(i,j,v,Y,h)$ with $Y_t=h+M_{2t}\tau+\sum_\nu v_\nu M_{\nu+2,t}$, and phase $\omega^{h(i+j+\sum v_\nu)}$. Before splitting $\tau$, the support is the MDS evaluation set $(u,uM)$ with $u=(h,\tau,v)$, up to coordinate permutation. Every $k$ coordinates determine $u$ uniquely. Thus distinct terms have Hamming distance at least $k+1$, which cannot decrease when a coordinate is split into $(i,j)$. For any retained $k$ coordinates, off-diagonal marginal entries vanish by this distance. The number of terms per specified tuple is 1 if neither split coordinate is retained, $b$ or $a$ if precisely $i$ or $j$ is retained, and $q$ if both are retained, because in the latter case $k-1$ original coordinates are fixed and one more can be chosen arbitrarily. All counts equal $q^k$ divided by the dimension of the retained subsystem, proving uniformity. Local Fourier transforms preserve it. On any $k$ all-$q$ sites the reduced rank is $q^k$, a lower bound for the product-basis support in any LU representation; the Fourier-transformed formula attains it. ∎

**Scope.** Known mixed orthogonal array and coordinate-splitting constructions already give the abstract parameters and minimum support, e.g. Shi–Shen–Chen–Zhang, IEEE Trans. Inf. Theory 68 (2022), 3115–3129, https://doi.org/10.1109/TIT.2022.3147810, and Feng–Jin–Xing–Yuan, IEEE Trans. Inf. Theory 69 (2023), 5845–5856, https://doi.org/10.1109/TIT.2023.3282221. The recorded refinement is the explicit Fourier phase preserving ordinary *integer* modular sum, not a new AME existence parameter.

---
