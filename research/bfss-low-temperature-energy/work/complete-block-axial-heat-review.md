# Complete-block axial heat review

The [original independent review](../msg/live-block-axial-heat-review18.md) is preserved here with canonical links. The proof's mathematical displays and this review's mathematical content are unchanged.

## Verdict

**PASS.** All twenty-six numbered displays and the complete supporting prose of [the assembled physical heat theorem](complete-block-axial-heat.md) were read and checked. The result is an actual local singlet Dirichlet heat bound on the stated complete-block axial domain, with coefficient one on the full interacting slow Hamiltonian. Its factorized child traces are ordinary traces, including charged sectors. The proof does not establish a global thermal bound or permit replacement by child singlet traces.

The review read the complete [geometry proof](../msg/live-block-axial-geometry18.md), [interaction proof](../msg/live-block-axial-interaction18.md), [closed-domain check](../msg/live-block-axial-domain-check18.md), and [fixed-fiber matrix heat proof](../msg/live-block-axial-gt-check18.md). An additional analytical checker independently examined the assembled equations (16)–(26), including the dilation, multiplicity, and external-representation normalization. The final source explicitly states the measurable-kernel hypothesis required by its abstract heat statement and verifies that hypothesis for the actual positive-mass slow operator. No mathematical correction remains.

## Display audit

| Display | Result | Check |
| --- | --- | --- |
| (1) | PASS | The actual residual group retains one total trace constraint. The slow and fast real dimensions sum to `N^2-1`. |
| (2) | PASS | The fixed axial slice retains all nine block-diagonal matrices and eight cross-block matrices. |
| (3) | PASS | The strict spectral and Gram inequalities define the actual open product domain. Internal collisions remain allowed, and the fast cap is independent of the base point. |
| (4) | PASS | Ordered spectral projectors give the full associated bundle, including at internal collisions. Spectral ordering removes extra block permutations. |
| (5) | PASS | The positive Sylvester determinant is the partial Vandermonde. The transposed rectangular-block convention has the same eigenvalue gaps and determinant as the geometry source. |
| (6) | PASS | The square-root density gives an exact physical isometry, with coupled residual equivariance on coordinates and the complete fermion module. The quotient-volume constant creates no trace multiplicity. |
| (7) | PASS | Linear slice projection keeps coefficient one; harmonicity in the physical block metric removes the entire half-density term. The full angular derivative stays in the discarded nonnegative square. |
| (8) | PASS | The slow operator retains its actual Dirichlet boundary, full quartic, full slow Yukawa, inherited kinetic coefficient, and regulator. Relative-center fermions belong to this slow module. |
| (9) | PASS | The fast operator acts on the fixed cap and fast fermions. Its complete background Yukawa includes every transverse block matrix. |
| (10) | PASS | The imported quartic estimate retains multiblock triangle terms inside a positive square. The Clifford estimate controls all remaining `Y`-dependent fermion terms, including mixed slow-fast terms. |
| (11) | PASS | `R_0` is precisely the core comparison allowance. `E_f` is the independently established vacuum defect, with both available trace constants. |
| (12) | PASS | The common lower bound and full Fock heat bound apply to the actual Dirichlet cap. There are `8d_f` real bosonic modes and `8d_f` complex fermionic modes; no slow multiplicity enters. |
| (13) | PASS | The full Yukawa bound `c_{F,N}=24d` and scalar square completion give the displayed coercivity estimate at every fixed positive mass. This auxiliary shift is absent from the final heat allowance. |
| (14) | PASS | Images of physical form-Cauchy core sequences are Cauchy in both separately shifted closed comparison forms. Their common Hilbert limit is the isometric physical image. |
| (15) | PASS | The genuine physical closed-domain comparison precedes relaxation of residual equivariance. The positive fast mass can be discarded. The comparison image need not be invariant under the separate terms. |
| (16) | PASS | The canonical diagonal is the squared Hilbert–Schmidt norm of the half-time kernel. It does not depend on choosing values of a measurable kernel on a null diagonal. |
| (17) | PASS | Closed-form Golden–Thompson gives a positive sandwich. Its exact tensor kernel gives the displayed integral by Hilbert–Schmidt factorization and Tonelli, without matrix-kernel positivity. |
| (18) | PASS | Min–max under the physical isometry, followed by the uniform fast bound, gives the stated trace direction and scalar exponent. Every slow term keeps coefficient one. |
| (19) | PASS | Internal traceless blocks and weighted relative centers form the orthogonal decomposition for the physical metric. Only the common center is removed. |
| (20) | PASS | The dilation scale is `s_a=(n_a/N)^(1/3)`. Centers are separated before applying independent child dilations. |
| (21) | PASS | Kinetic, quartic, and Yukawa coefficients all scale by `s_a`; the canonical child mass is `m/s_a`. The coordinate dilation is unitary and intertwines the gauge action. |
| (22) | PASS | Factorization is performed only after whole-space enlargement. The relative sector has `9(k-1)` oscillators of frequency `m` and fermion multiplicity `2^(8(k-1))`, counted once. Rank-one internal factors equal one. |
| (23) | PASS | Combining the physical estimate with slow Dirichlet enlargement yields exactly the displayed ordinary-child bound. Replacing `E_f` by `4N^2L^2/r` is in the upper-bound direction. |
| (24) | PASS | Substituting `tau=ell/sqrt(r)` and using `d/N^2<1` gives the stated rank-uniform normalized allowance, which vanishes at fixed `L,ell`. |
| (25) | PASS | The ordinary child trace has representation dimension times multiplicity trace. Total residual invariance permits nontrivial slow and fast dual charges. |
| (26) | PASS | Tensoring the physical argument with the finite external space costs `dim R` after relaxation. For an irreducible isotypic trace, one additional `dim R` is required. |

## Closed-domain join

The crucial interface is the image inclusion in (14), not merely the compact-core differential inequality. The actual spectral domain and both Gram caps are imposed before the physical space is enlarged. A compact smooth physical core state restricts to a compact smooth section of the true product slice, and multiplication by the polynomial half-density preserves this property through internal eigenvalue collisions. Thus the initial image has the required base and fast Dirichlet boundary conditions.

The positive regulator controls the full Yukawa multiplication norms and the base radius. Together with (7) and (10), it controls both positive bosonic comparison potentials and both kinetic forms. The common fast lower bound makes its direct-integral form separately semibounded; the slow form is separately semibounded by mass absorption. Applying these controls to differences of core states passes the image inclusion to the physical form closure. This remains valid on the unbounded axial base. Neither boundedness of the partial Vandermonde nor a massless separate-integral closure is presumed.

The fixed Clifford factorization is also essential. Block-diagonal commutators preserve slow and fast colors, so the retained background Yukawa splits into even tensor factors. The complete `Y`-dependent Yukawa is removed by the explicit allowance in (10) before the fast term is treated as acting only on the fast fiber. Consequently the matrix heat factorization is applied to the actual operator produced by the physical comparison.

## Heat and normalization

The precise unbounded-form trace theorem used in the [fixed-fiber proof](../msg/live-block-axial-gt-check18.md) is Hiai's Corollary 3.9, equation (3.11), with the form-domain convention of Theorem 3.6 in [the primary paper](https://matwbn.icm.edu.pl/ksiazki/bcp/bcp38/bcp3818.pdf). The sandwich computation is exact for an infinite-dimensional fiber. Its proof uses finite input projections and normality of the positive trace, and its product-limit alternative uses strong convergence followed by lower semicontinuity. Neither argument assumes trace-norm convergence.

In the present application, the actual slow operator has finite heat trace at every positive time by an oscillator lower comparison and min–max. Its half-time heat operator therefore has a measurable Hilbert–Schmidt matrix kernel, and the canonical diagonal is finite almost everywhere by Tonelli. This verifies the explicit abstract hypothesis while retaining the actual slow Hamiltonian in the final trace. The optional fixed Dirichlet-eigenbasis argument uses genuine fast-cap form vectors and a base-independent projection; it introduces no moving-eigenvector derivative.

The slow color count includes all relative-center fermions. Accordingly, (22) already contains every slow Clifford degree of freedom: the child factors contain internal fermions, and the displayed center factor contains the remaining `8(k-1)` complex modes. Multiplying by another `2^(8d_s)` or another center factor would be incorrect. Likewise, the trace after residual relaxation is ordinary. The fiber gap alone does not furnish an invariant, coordinate-independent charged excitation model capable of replacing it by singlet child data.

## Scope and provenance

The source correctly identifies the associated-bundle geometry, harmonic partial Vandermonde, and matrix slow-heat mechanism as established ingredients. Its comparison with the earlier local cluster and canonical two-block results distinguishes their domain hypotheses, scalar Yukawa replacement or kinetic loss, and charged trace scope. The exact native-rank dilation is also already present in the cited external-charge result.

The assembled theorem combines the actual complete-block axial domain, transverse-only caps, unrestricted internal axial spread, the full coefficient-one slow reference, and the arbitrary-block ordinary-child product. For fixed block number, the stated block-scalar example has regulator cost of order `m^2 r^2 N^2`; this is compatible with the spectral gap and does not assert thermal coverage. Global localization, charged child control, regulator removal, and the prescribed thermal limit remain explicitly outside the theorem.

This review changes no main proof, old source, status record, journal, or commit.
