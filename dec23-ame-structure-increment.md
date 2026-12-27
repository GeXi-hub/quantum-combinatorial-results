# Restricted AME graph classifications and encoding obstructions

**gexi · 23 December 2026 — incremental proof record after comprehensive v1.5.0.** This is not an addition to the frozen Zenodo v1.5.0 archive. These are restricted classifications and obstructions, not new AME existence parameters in the AME atlas. The corresponding core low-rank AME existence increment is [here](https://github.com/GeXi-hub/ame-constructions-and-bounds-public/blob/643f630fa23d854b8f4e03d166cf16934e950527/docs/ame-dec23-quartic-results.md). ChatGPT assisted with organizing research records, developing and checking mathematical arguments, developing and running verification programs, literature searches, and archive preparation. It is not an author.

## D23-T4. Unweighted circulant graph states, 8 to 29 parties

For $8\le N\le29$, integer $d\ge2$, and a nonempty symmetric connection set $D=-D\subseteq\mathbb Z_N\setminus\{0\}$, take the zero-diagonal circulant adjacency with entries $0,1$ according to $D$. The graph state defined using the standard character of $\mathbb Z_d$ is AME if and only if $N\in\{13,17,29\}$, $D$ is the nonzero quadratic-residue or nonresidue connection set, and $\gcd(d,M_N)=1$, where $M_{13}=36$, $M_{17}=288$, and

$$M_{29}=2^9 3^5 5^3 7^4 11^2 13^2\,17\,19\,23\,31\,37\,41^2\,53\,59\,67\,71\,103\,107\,109\,139.$$

The character sum gives a necessary and sufficient cross-cut injectivity criterion modulo $d$. By the Chinese remainder theorem this is equivalent to full rank modulo every prime divisor of $d$, or to coprimality with the greatest common divisor of the maximal cut minors. The supplied integer minor certificates exclude 5,257 representatives after reduction by vertex-degree and multiplier symmetry; only three Paley representatives remain among 5,260 candidates. Their maximal-minor gcds yield the stated lcm values. The independent program and exact cut checks have been rerun. [Full proof note](dec23-unweighted-circulant-proof.md).

## D23-T5. Finite-field weighted circulant graph states

For odd $N=2k+1$ and the zero-diagonal symmetric circulant matrix over $\mathbb F_q$, the graph state is AME iff every $k$-row cut matrix has full row rank (nondegenerate trace pairing). Exhaustive half-row enumeration, with vertex multipliers, nonzero scalars and field Frobenius as symmetries, produces the following labelled row counts and minimum degrees within this class:

| $(N,q)$ | Successful labelled rows | Minimum degree |
|---|---:|---:|
| (13,5) | 116 | 6 |
| (13,9) | 110,736 | 6 |
| (15,5) | 0 | — |
| (15,7) | 144 | 8 |
| (15,8) | 2,352 | 8 |
| (15,9) | 9,632 | 8 |
| (17,5) | 20 | 8 |
| (17,7) | 210 | 8 |
| (17,8) | 336 | 16 |
| (17,9) | 0 | — |
| (19,5) | 0 | — |
| (19,7) | 0 | — |
| (19,9) | 0 | — |

For $q=8$ in $\mathbb F_2[t]/(t^3+t+1)$ the half-rows $(1,0,4,6,3,0,0)$ and $(1,2,5,1,5,2,2,2)$ attain the stated minima for $N=15,17$. The equivalent labelled-row counts are 28 and 4 orbits under the **specified** action, not local-unitary classification. The independent full reruns matched the original logs for $q=5,7,9$, and both implementations for $q=8$ passed. Existing AME(15,8) and AME(17,8) existence is credited; these are restricted enumeration results, not first proofs. [Full GF(8) proof note](dec23-weighted-gf8-proof.md) and [other weighted enumerations](dec23-unweighted-circulant-proof.md#附加计算).

## D23-T6. Fixed-vertex circular extension obstruction

Over GF(8), adjoining a fixed vertex to a 15- or 17-party symmetric circulant AME graph while preserving the original cyclic action cannot yield AME(16,8) or AME(18,8). Symmetry forces the new edge weights to be constant. A zero weight gives a product vertex; nonzero weights can be normalized. Projection of a hypothetical extended AME onto the new vertex would yield an old circulant AME graph; the 32 orbit representatives from D23-T5 exhaust the possibilities. Each extension has an exact rank-deficient cut. This proves an obstruction only to this ansatz, not general nonexistence. [Full proof note](dec23-weighted-gf8-proof.md).

## D23-T7. Restricted coding obstructions to AME(11,6) and AME(13,42)

**(i)** Fix the local splitting $\mathbb C^6=\mathbb C^2\otimes\mathbb C^3$. A state whose ternary support lies in a stabilizer code defined by a five-dimensional Hermitian self-orthogonal linear code over GF(9) cannot be AME(11,6), even with unrestricted binary support and coherent coupling. The classification of ternary self-dual additive codes ([Danielsen](https://arxiv.org/abs/1106.2428)) excludes a distance-six maximal extension; the resulting low-weight logical ternary Pauli algebra forces a rank-96 joint marginal on five binary positions and the logical qutrit, whereas its complement has dimension 64.

**(ii)** Fix the binary/ternary code spaces and original pairing of [Pandya v2, Appendix B](https://arxiv.org/abs/2612.00509v2). Under at most two arbitrary coordinate transpositions, there are 2,796 distinct pairings. Every six-uniform mixed state on the corresponding tensor-product support satisfies

$$\operatorname{Tr}(\rho^2)\le 13/96 < 1/7,\qquad \operatorname{rank}(\rho)\ge8.$$

The proof uses logical operator support constraints and positive maps to obtain linear inequalities in squared logical marginal coefficients; 2,796 rational dual certificates establish the uniform purity bound. They were rerun with the exact fixed inputs and all passed. Pandya's rank-eight example attains rank eight inside the prescribed collection. This excludes a seven-branch coupling with those fixed input spaces; it is not a proof of nonexistence of AME(13,42), and does not cover every coordinate pairing or possible code. Neither AME(11,6) nor AME(13,42) is solved. [Full scoped proof note](dec23-restricted-obstruction-proof.md).

## Source attribution and reproducing the checks

- [Original proof notes](dec23-unweighted-circulant-proof.md), [GF(8) proof](dec23-weighted-gf8-proof.md), [restricted support proof](dec23-restricted-obstruction-proof.md). The unweighted and weighted enumerations preserve the exact hypotheses and counts; original proof records retain their mathematical text. Related methods: [Helwig](https://arxiv.org/abs/1306.2879); [Pandya](https://arxiv.org/abs/2612.00509v2); [Hontarenko–Życzkowski](https://arxiv.org/abs/2609.11796v2). No global classification or priority assertion beyond these scoped results.
- [Exact recheck log](dec23-structure-recheck.log) records the reruns. [Plaintext certificate/source data](dec23-structure-certificates.json) and [verification runner](verify-dec23-structure.py) reproduce D23-T4–T6 and the finite dual checks in D23-T7. Use `python3 verify-dec23-structure.py --module unweighted`, `--module gf8`, or `--export NEW_DIRECTORY` to obtain the original files. Some enumerations are substantial. Original code MIT ([license](dec23-structure-MIT.txt)); original proofs and self-owned data CC BY 4.0.
- **External inputs for D23-T7(ii):** the supplied 2,796 rational dual certificates are derived verification data. We deliberately do not redistribute the fixed third-party stabilizer matrices or their encoded basis. Obtain the Appendix B data from Pandya's primary source and provide a local `pandya-input.json`: keys `S` (nine binary stabilizers packed as $x+2^{13}z$), `L` (eight binary logical basis labels in the original certificate's order, same encoding), `pi` (original zero-based 13-position pairing), and `R` (six strings, each seven GF(9) coefficient digits of the right-hand block of its systematic ternary generator, using $a+3b$ for $a+bi$ with $i^2=-1$). The checker requires the exact basis and ordering used by the 2,796 certificates; sorted compact JSON SHA-256 `905836aac7eb52000eb9268f009cc002c47761ca92b861c7a574c4ec7721b01d`. Run `python3 verify-dec23-structure.py --module targets --external-input /path/to/pandya-input.json`. No public download of the external matrices is provided. This increment's recheck used the original locally available input; third-party terms are preserved.

Cite this dated repository commit and specific proof material. The comprehensive frozen archive DOI [10.5281/zenodo.25552388](https://doi.org/10.5281/zenodo.25552388) remains unchanged; no new DOI or ZIP.
