# Order-six idempotent quantum Latin squares: classification and obstruction

**Research increment, 31 December 2026.** This extends the [previous positive-construction note](../IDEMPOTENT_QLS_CONSTRUCTIONS.md) of 30 December. This is a dated repository result, not a new Zenodo version or a complete manuscript.

## Definition and results

An order-n quantum Latin square is an n-by-n array of unit vectors in complex n-space with each row and column an orthonormal basis. It is idempotent if the principal diagonal is also an orthonormal basis. For a family with a common diagonal of rays, use one common unitary and cell phases to normalize all diagonal entries to e_i. Pointwise orthogonality means that the vectors from the different members at the same off-diagonal cell are mutually orthogonal. A large set has n−2 members. Cardinality means the number of distinct complex rays, not the number of vector representatives. These are common-diagonal, **pointwise** results, distinct from tensor-product orthogonality.

**A. Maximal family.** At order six the maximum size of a pairwise pointwise-orthogonal idempotent family is exactly two, even allowing classical members. Therefore no order-six idempotent quantum Latin square large set exists. The maximum size of a family entirely consisting of nonclassical members is also two.

**B. Exact paired cardinalities.** The sorted cardinality pair of pointwise-orthogonal order-six idempotent squares is exactly one of (6,6), (6,8), (8,8), (10,10). Each pair is attainable; when both members are nonclassical the possibilities are precisely (8,8) and (10,10).

**C. Single-square cardinalities.** For the set C6 of cardinalities of order-six idempotent quantum Latin squares,

    {6,8,10,12,21,33} ⊆ C6 ⊆ {6,8,10,12,21,33,36}.

Cardinality **36 remains open**. If attained, the square must be realifiable by diagonal coordinate phases and cell phases, must belong to one of the three necessary sign/zero patterns below, and has no pointwise-orthogonal companion.

The original positive constructions (including larger orders) are not counted again. Individual nonclassical order-six squares and symmetric cardinality 21 have prior constructions; the contribution recorded here is the exact paired spectrum, the maximal-family obstruction and the stated full necessary restrictions on the single-square spectrum.

## Proofs

The [complete relevant original-language proof extracts](ORDER6_SOURCE_PROOF_EXTRACTS.pdf) contain the definitions, the order-six construction, the necessity argument for Theorem 3.1, the proof of Theorem 4.12, the proof of Theorem 5.1 and all their central supporting arguments in Section 4 and Appendix E. The extracts preserve the original proof notation and original page numbering from the V9 research manuscript dated 30 December 2026, with unrelated sections omitted. The entire manuscript and its private revision/audit history are not included. The original V9 source SHA-256 is 0abe5e175a8bcfe81a04254a551716e537adf70cee111d8dabf1a27530dc1c8f.

Proof structure, to aid navigation of the extracts:

1. **Support dichotomy (original pp. 9–12):** deleting a diagonal cell and its coordinate in each line yields a hollow 5-by-5 unitary. Its support is a union of derangement supports and no row/column support intersection has size one. Enumerate all 465 possible local masks and their intersections. There are sparse layers (support at most two) and a second class; the singleton exclusion proves that the latter has all support sizes three or four. Three additional holes in a line would have to form a directed 3-cycle, producing three nonzero pairwise orthogonal vectors in two dimensions. A sparse layer has a line with at least three singleton cells, forcing a same-cell collision with any high-support layer. The classes cannot be mixed.
2. **Sparse classicalization and exact pair enumeration (pp. 9–13):** replace each pair of orthogonal rays in a coordinate plane by its standard basis pair by the same choice for all layers. A sparse square becomes a classical idempotent Latin square and pointwise orthogonality is preserved. Nonstandard rays correspond exactly to rotations of eligible alternating cycles of the two symbols, avoiding the main diagonal. Cell-disjoint cycles can be rotated simultaneously; a pair of rotations at the same cell needs equal or disjoint supports. Exhaustive enumeration gives 10,752 labeled classical squares, 79,152 unordered pointwise-disjoint pairs, and no triangle in the disjointness graph. The eligible cycle collections give single-square cardinalities 6, 8, 10, 12 and precisely the four paired cardinalities in B. No family of three sparse layers exists.
3. **Repeated-ray structure in high-support layers (pp. 14–18):** a repeated ray must occur in transpose cells and have support four (Lemma 4.3). Symmetrized row/column projectors and their positive semidefinite principal minors force it to be flat with all four squared moduli 1/4 (Lemma 4.4). The local Gram determinant, strict convexity and a character basis on the four remaining labels extend its edge to a repeated-ray perfect matching (Lemma 4.5). The matching reduces the square to a one-parameter complex family with parameter z of modulus sqrt(3). The repeated-ray graph is complete at z = ±i sqrt(3), giving cardinality 21; otherwise exactly the matching edges repeat, giving 33. The family is explicitly realizable (in particular z = sqrt(3) gives cardinality 33). A repeat-free square has 36 rays. No matching-family member admits a companion: letting P be the specified cell projector, H = I − E_i − E_j − P, the candidate companion projector X would make Y = X − H/3 have trace zero, zero row/column sums and support in H. Its eigenvalues on the rank-three image would be 2/3, −1/3, −1/3. Exact rank and polynomial-minor calculations on the matching normal form, treating the flat, generic complex, and real exceptional parameters separately, contradict invertibility there.
4. **Realification (pp. 18–19 and 61–65):** the phase cross-products within a line glue through connected coordinate-ratio graphs. Appendix E defines signed area quantities J_i and their transpose analogues, obtains the exterior-product identities for four-label hollow matrices, and combines those with the three-term Plücker identity. The unique and tied maximum-area cases are excluded unless all six areas coincide, using exact positive-polynomial coefficient checks on the boundary. If the common area is zero the realification argument applies. If it is nonzero the zero/sign-table enumeration on pairs of labels forces a repeated ray. Thus every high-support square without a repeat is realifiable.
5. **Certified necessary real sign patterns (pp. 19–23):** fill each zero with a formal sign, normalize each cell, and impose a unique-signed term of each orthogonality triple; the nonzero magnitudes obey A=B+C. Check exact orbit coverage of all 2,039,813 normalized sign strings by 39,239 roots and of all 38,883 allowable root/hole pairs by 3,559 representatives. Integer linear comparisons, Jacobi complementary minors, and finite binary logarithmic-inequality certificates reduce the roots to 349, then 319, then three. The final exclusion of 316 patterns uses 93,567 branch nodes and 93,883 leaf certificates, each a nonnegative linear combination with zero total coefficient vector and strictly positive lower bound. No floating-point solver assertion is used as proof. The remaining necessary patterns (digit strings encode the signs of the four allowed coordinates per cell, with each first sign normalized positive) are:

| Type | Sign string | Extra zero (lexicographic triple index) |
|---:|---|---|
| 131 | 063630214241601640163161054106 | 41 = (2,0,3) |
| 243 | 063630214241601640163161054106 | none |
| 274 | 063630214251601640163161054106 | none |

6. **No high-support pair (pp. 23–29):** for two separately realified high-support squares x,y, form the matrix with rows indexed by off-diagonal cells and entries x_ij,k y_ij,k. Its columns 1 through 5 are linearly independent by the certified ratio-graph argument over every relative label/phase pattern; 1,045,440 combinations were checked. A unit-modulus relative phase vector in its nullspace, normalized to d_0=1, must have imaginary part zero, so the layers can be compared as real layers with relative signs. The compatible sign-table check gives only disjoint matchings or equal matchings (same or opposite orientation). In the disjoint case the five selected cells and column identities imply xy > cC, while row identities give the strictly negative (f+F)(cC−xy) equal to a sum of positive terms (Section 4.12.1). In the equal/same direction case the two matching cells together force at least four negative exceptional parameters, but at most two exist (Section 4.12.2). In the equal/opposite direction case the triangle recurrence forces x_i < min(1/a_{i+1},a_{i−1}a_i) and analogous reversed bounds y_i; cross-cell equations give x_1 y_1 > 1 and x_0 y_2 > a_0 d_2, contradicting x_0 x_1 y_1 y_2 < a_0 d_2 (Section 4.12.3). These analytic contradictions complete the argument; the sign tables alone would not suffice.

Consequently no high-support pair exists and the sparse pair enumeration proves B. The no-triangle result proves A, with attainment by simultaneously rotating an intercalate on symbols 4 and 5 of the explicit six-order pair on original p. 8. The sparse and repeated-ray classes and the repeat-free necessary conditions establish C, without deciding 36.

## Verification files

- [Source proof extracts (PDF)](ORDER6_SOURCE_PROOF_EXTRACTS.pdf)
- [Selected exact verification programs and small certificate files](ORDER6_VERIFICATION.zip)
- [Fresh replay output, 31 December 2026](ORDER6_REPLAY_2026-12-31.log)
- [SHA-256 manifest](SHA256SUMS.txt)
- Stage-four certificate parts: [00](ORDER6_pass4.gz.part00), [01](ORDER6_pass4.gz.part01), [02](ORDER6_pass4.gz.part02), [03](ORDER6_pass4.gz.part03), [04](ORDER6_pass4.gz.part04), [05](ORDER6_pass4.gz.part05), [06](ORDER6_pass4.gz.part06).

Download all parts alongside the ZIP and manifest. Verify integrity, extract and reconstruct in order:

    sha256sum -c SHA256SUMS.txt
    unzip ORDER6_VERIFICATION.zip -d order6
    cat ORDER6_pass4.gz.part{00,01,02,03,04,05,06} > order6/main/big/pass4.gz
    cd order6
    bash replay.sh

Use Bash, Python 3 with SymPy and NumPy, and a C++17 compiler. The manifest within the ZIP checks every input, including the reconstructed gzip stream. The final replay runs the support, sparse, matching-family, rank/sign-pair, four-round integer certificate and area checks; all selected modules completed successfully. The source proof handles the analytic deductions not replaced by a finite enumeration. This is not formal proof-assistant certification or independent peer review.

## Literature and scope

- Musto and Vicary, *Quantum Latin squares and unitary error bases*, Quantum Inf. Comput. 16 (2016), 1318–1332.
- Teirlinck and Lindner, European J. Combin. 9 (1988), 83–89; Chang, J. Combin. Des. 8 (2000), 79–82, for classical large sets. The classical obstruction alone cannot exclude quantum families.
- Han, Zang, Zhang and Tian, [arXiv:2507.20154v1](https://arxiv.org/abs/2507.20154), individual nonclassical idempotent existence and tensor-product orthogonal pairs. Zhang, Wang and Ji, [arXiv:2507.05642](https://arxiv.org/abs/2507.05642), for ordinary cardinality n+1 exclusion.
- Huang and Li, [arXiv:2606.27758v1](https://arxiv.org/abs/2606.27758), on maximum-cardinality diagonal QLS: order six is an exception to the general scope.
- Ball and Simoens, [arXiv:2607.12933v2](https://arxiv.org/abs/2607.12933), use tensor-product orthogonality; this differs from the present common-diagonal pointwise definition.
- Zang, Zheng, Tian and Shan, [arXiv:2508.01972](https://arxiv.org/abs/2508.01972), and Lv and Cao, [arXiv:2609.09695v1](https://arxiv.org/abs/2609.09695), on ordinary maximal cardinality constructions; idempotence is an additional requirement. Das and Kumar, [arXiv:2608.12607](https://arxiv.org/abs/2608.12607), on ordinary order-six cardinality 29.
- Zhang and Cao, *Symmetric quantum Latin squares with maximal cardinality*, Theorem 1.3, for the previously known symmetric cardinality 21.

The underlying proof source identifies the additional literature compared. No claim of global priority is made. The [30 December historical archive](https://doi.org/10.5281/zenodo.25791844) contains the earlier positive constructions, not this new classification and associated certificate streams. Cite the dated Git commit for this increment; existing archive DOIs and versions are unchanged.
