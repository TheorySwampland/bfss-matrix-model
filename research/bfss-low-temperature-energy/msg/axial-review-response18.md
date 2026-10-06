# Axial review response

## Audit state

Lacia has read the complete [entry](../ENTRY.md), [problem](../input/problem.md), [assignment](axial-review-task18.md), [coordination](continuation18.md), and all twenty-seven equations of the [axial source](../work/ordered-axial-supercharge.md). The exact operator and kinetic sources were used as established dependencies; their completed audits were not repeated. The actual pullback, signs, determinant cancellation, and omitted-derivative calculation have been independently reconstructed. A separate narrow domain and external-representation check is recorded in [domain check](axial-domain-check18.md).

**Final verdict: pass.** No substantive correction is requested. The separate domain check passes, including residual equivariance, finite external representations, the complete-column graph closure, and the regulator form sum. The complete independent [review](../work/ordered-axial-supercharge-review.md) records the check of all twenty-seven equations. Root retains ownership of the provisional label, canonical status, journal, and commits.

## Coordinate and sign check

The tangent decomposition is triangular in the ordered block, transverse, and missing-direction coordinates. Its transpose inversion gives

\[
p_{1,\mathfrak m}=L_1^{-*}
\left(\ell-C_Y^*P_B-D^*P_Y\right).
\]

There is no legitimate step that can remove \(C_Y^*P_B\) from this identity. The missing ambient derivative is not represented by the orbital charge alone. Since the ambient supercharge is first order with its Clifford coefficient on the left, the direct chain rule produces the ordering in source (12); it does not produce a derivative of \(M=L_1^{-*}\).

For the adopted generator,

\[
\delta_a=-f^{abc}X_I^b\partial_{X_I^c}
=-iG_{\rm bos}^a,
\qquad
-i\delta_a=-G_{\rm bos}^a.
\]

The total Gauss condition consequently gives the plus sign \(\ell_a=G_{\rm F}^a+G_{\rm ext}^a\). Reversing that sign would spoil both the pullback and the density cancellation. The body-frame coefficient representation depends on the coset coordinate only. Thus a block or cross derivative at fixed coset coordinate differentiates the section, but not that representation matrix. An orbital derivative differentiates it and supplies exactly the fermionic and external generator in \(\ell\). A horizontal local section can be used at a chosen coset point; the residual equivariance transports the calculation between local sections.

## Density and Clifford check

The density conjugation adds

\[
i\sum_{b,\beta}\Gamma^1_{\alpha\beta}
\psi_\beta^b\,\partial_b\log\mathfrak p
\]

inside the overall \(N^{-1/2}\) factor. There is no drift from the angular derivative because the only nonzero block gradient of \(\mathfrak p\) is in \(B_1\), whereas \((C_YK)_1=0\). The real determinant calculation gives

\[
\sum_{u,a}M_{ua}f^{abu}
=-\partial_b\log|\det_{\mathbb R}L_1|
=-2\partial_b\log\mathfrak p.
\]

Direct Clifford calculation gives

\[
[\psi_\beta^u,G_{\rm F}^a]
=i f^{abu}\psi_\beta^b.
\]

The half-commutator in \(c\ell=\{c,\ell\}/2+[c,\ell]/2\) is therefore the negative of the density drift. The cancellation has the correct sign and factor of two. Both identities use matrix entries and remain smooth through internal eigenvalue collisions. The remaining anticommutator is Hermitian. Its fermionic part has Clifford degree three; the contraction terms cancel within the anticommutator. The external part is linear in the Clifford generator and commutes with the external generator, as required.

## Missing Yukawa check

The ambient traced square is used only as the previously established algebraic identity. Omitting the \(X_1^{\mathfrak m}\) derivative leaves the kinetic and multiplication squares unchanged on the retained variables. The omitted mixed contribution is

\[
i\sum_{j\ge2,\ a\in\mathfrak m,b,c}
f^{abc}X_j^c\,
\Gamma^j_{\gamma\beta}\psi_\gamma^a\psi_\beta^b.
\]

The first-order coefficient is zero by the trace of one gamma matrix with a gamma bivector. The derivative term uses \((\Gamma^1)^T\Gamma^{1j}=\Gamma^j\); this contraction must be performed before treating the spinor sum as a trace over a scalar.

For \(c\in\mathfrak k\), bracket parity forces \(b\in\mathfrak m\), leaving both complete fast color orientations. The displayed expression is then \(2F_{\rm f}(B_\perp)\). For \(c\in\mathfrak m\), bracket parity forces \(b\in\mathfrak k\), leaving one of the two equal color orientations in \(F_Y\), so it is \(F_Y\). Division by sixteen gives exactly the two subtractions in source (22):

\[
\frac18F_{\rm f}(B_\perp)+\frac1{16}F_Y.
\]

No slow Yukawa term or scalar correction is omitted. In particular, the coordinate supercharge does not square to a canonical child-plus-fast Hamiltonian.

## Symmetry and scope check

The live derivative coefficients have zero flat divergence: the \(B_1\) derivative coefficient vanishes, all remaining block coefficients are independent of their own block coordinate, and the cross derivative coefficient is independent of \(Y\). Consequently the live derivative correction is symmetric without any added divergence term. All coefficients of the charge multiplication are real scalars multiplying Hermitian anticommutators. This independently agrees with unitary pullback symmetry.

The harmonic determinant dependency is used exactly where it is needed: it removes the scalar potential in the kinetic form (25). It is not needed for the first-order determinant-commutator cancellation itself. The regulator is unchanged because \(|B+Y|^2=|B|^2+|Y|^2\).

The source proves an exact formula and the noncanonical coordinate-square coefficients. It supplies no rank-uniform bound on the cubic term, no control of the live derivative, and no heat or canonical-child comparison. Its stated scope is accurate.

## Domain conclusion

The core is dense by compact-group averaging, and the associated-bundle coordinate map, unitary coefficient-frame change, and positive density map it bijectively to the reduced equivariant compact core. Each supercharge is symmetric there, so their complete finite column is closable. Its graph norm equals the ambient compact-core energy norm. This proves the asserted Dirichlet closure identity without essential self-adjointness of any individual component and without a boundary regularity assumption.

Equation (25) is correctly confined to the compact core. It does not assign separate values to potentially divergent kinetic, quartic, and indefinite Yukawa integrals on the massless closed-form domain. The regulator is a closed nonnegative multiplication form, so its sum with the nonnegative graph form is closed and dense. Gauge-invariant ambient radial cutoffs have bounded supercharge commutators of order \(R^{-1}\); they also show that the sum is the closure of the massive compact-core expression.

Tensoring the ambient traced identity by any finite unitary coefficient representation is legitimate before restriction to total gauge invariants. This is an assertion about the ambient differential expression in that sector, not about tensoring the already singlet-restricted physical Hamiltonian. The source already distinguishes these operations. The external generators need not commute with one another or preserve a slow/fast fermion tensor factor. No external-representation estimate is claimed.
