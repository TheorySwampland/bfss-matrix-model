# Nonabelian matrix radial transfer review

**Verdict: pass.** Lacia read all 860 lines of [the source](nonabelian-matrix-radial-transfer36.md), checked every paragraph and all 46 numbered displays, and found no mathematical correction. The audit includes the exact flat half-density potential, ordinary form closure, complete connection, combined nonabelian weak form, canonical mixed tube, full physical Jacobian, five-block companion, parameter-uniform inner estimate, and same-temperature whole-tube heat comparison.

The frozen source SHA-256 is 4d8fa6a335f55f39bc8809eec54335c7a4752bea350181cf70168952a244a6ad. The final provenance-only opening was read back and its hash confirmed after the complete mathematical audit.

The [entry](../ENTRY.md) and [complete problem](../input/problem.md) were reread for this continuation. The same focused collaborator independently checked the flat potential, domain, connection, and weak normalization during shared development, then audited the entire written source, including its expanded physical appendix. This is a verification of shared development, without a claim of blind discovery. The complete [nonabelian normal-tube proof](nonabelian-normal-tube36.md), including all 29 displays, was also read and checked. The required shrinking fourth-gap section of [the outer heat source](three-weak-charge-heat35.md#shrinking-fourth-gap) was checked with its original domain and normalization; its proof does not depend on the present result.

## Flat map and complete potential

In (1)–(3), the polar factor is intrinsic on the full-column-rank set, and the proposed inverse has the same polar factor as its argument. Hence the map is a global diffeomorphism onto the strict singular-value floor. Its half-density is an exact isometry for every coefficient Hilbert space. The Frobenius displacement is \(\sqrt3a\), and the radius bound follows from \(\operatorname{Tr}\sqrt G\le\sqrt{3\operatorname{Tr}G}\). Orthogonal equivariance removes dependence on either a row basis or a singular-vector frame.

The differential (4) and the complete multiplicity count in (5) are correct. There are six symmetric upper directions, three skew upper directions, and \(3(\nu-3)\) lower directions. Their sum is the full ambient dimension \(3\nu\). The derivative is self-adjoint and fixes the gradient of its logarithmic determinant. Consequently (6) is the exact Cartesian kinetic identity, including its half-density potential and all angular derivatives of the function.

The orbit volume in (7) includes short, sum, and difference roots. The common translation cancels every difference factor in the density ratio. Applying the radial Laplacian to the scalar logarithmic density yields the potential difference in (7); it imposes no radial invariance on the transported function. Direct expansion gives (8): each pair-root square has coefficient \(-1/2\), and the short-root coefficient is \((\nu-3)(\nu-5)/4\). The pairwise and three-index cancellations in (9) account for every cross term.

The positive sum-root contribution in (10) is required. Its convexity estimate in (11) gives a total at most \(\frac18\sum_i f_a(\sigma_i)\), because each index occurs in two pairs. At \(\nu=6\), the competing short-root coefficient is already \(3/4\). Thus the potential is nonpositive throughout the stated range, establishing contraction of the complete Euclidean kinetic form. The argument does not infer this conclusion from the inverse-derivative bound alone.

Positive singular-value collisions are ordinary interior points of the polar map. Difference-root poles cancel before extension, so no collision boundary or chamber restriction is introduced. The rank-at-most-two set has codimension \(\nu-2>2\). Its finitely many smooth rank strata have zero local \(H^1\) capacity, after countable compact-coordinate exhaustion. This proves density of the regular compact core in every stated ordinary source domain. The isometry and kinetic contraction make its images Cauchy in the ordinary target \(H^1\) norm and give the translated boundary its zero trace. No pointwise definition on deficient matrices or rank-uniform capacity constant is required.

## Matrix Hardy and full connection

For (12), differentiating \(YG^{-1}\) gives the divergence coefficient \(\nu-1-3=\nu-4\). The integration-by-parts argument in (13) proves the matrix Hardy inequality for arbitrary coefficient vectors and extends by capacity approximation and Fatou's lemma when \(\nu>4\). Each of the two sum-root terms in (14) is bounded by \(1/\sigma_i\), giving \(|Z|^2\le(\nu-1)^2\operatorname{Tr}G^{-1}\). The resulting coefficient decreases with \(\nu>4\), and its maximum for \(\nu\ge9\) is \(256/25\).

The complete generator-row hypothesis (15) is stated separately from the flat theorem. Under that hypothesis, the exact conjugation (16) has the correct minus sign. The divergence change-of-variables identity applies to the divergence-free target field even when the normal connection changes singular values. Self-adjointness of the inverse derivative and its action on \(\nabla\ell\) remove that inverse derivative from the amplitude pairing. Normality removes the normal projection.

Duality with the complete generator row gives the first-order coefficient \(16\sigma^2/g\) in (17). The amplitude row is one scalar functional with squared norm at most \(\sigma^2|Z|^2/g\). No separate generator-norm sum or orbit count is used. The two-term square estimate therefore gives

\[
2\left(16+\frac{256}{25}\right)=\frac{1312}{25}<53,
\]

as asserted in (18), with the original coefficient \(1/(2N)\). All full-Fock and external-carrier coefficients remain present. This is correctly identified as a connection estimate pending the physical metric and Jacobian calculation.

## Physical weak form and embedded product

In (19), irreducibility makes the divergence constraint have rank \(d^2-1\), so the column dimension is \(8d^2+1\). Scalar column components are retained. The Pauli convention gives Hilbert–Schmidt norm one and operator norm \(N^{-1/2}\) for the displayed generators. It yields precisely the coefficient \(4/N\) in (20), and translating all singular values gives the strict weak floor \(8a^2/N\). Column multiplication preserves the actual constraint space \(V_A\).

The true-normal identity used in (21) eliminates the linear weak-to-strong term. The mixed-column bound and the strong triangle inequality then give the stated Schur lower operator on the cone. The additional numerical restriction places the weak floor below the strong floor. For an embedded child, (22) correctly changes the internal normalization to \(4/M\), while retaining ambient kinetic coefficient \(1/(2N)\). The source explicitly recognizes that this internal estimate alone does not control an additional central weak direction.

The physical cross normal in (23) has dimension \(16nM\), and its constraint is orthogonal to the internal one. The product map (24) preserves both. Its exact displacement is \(2a\), its radial change has four shifted singular or radial coordinates, and its scalar and matrix half-density potentials add. Both defect loci have zero local capacity. Their product therefore contracts the full vertical form on ordinary source and target domains.

The connection calculation (25) remains valid when the orbit connection mixes the two factors. Orthogonality of their gradients takes the maximum of the scalar and matrix Hardy constants, rather than their sum. The inverse derivative contracts and fixes the full logarithmic gradient, so the preceding complete-row proof applies with constant \(53\).

The relative scalar in (26) is unit normalized and orthogonal to the three embedded Pauli generators. Its cross-block jump is at least \(M^{-1/2}\). The reverse triangle inequality gives the cross estimate, while the internal estimate controls every Pauli direction. The elementary inequality in (27) controls the complete four-dimensional weak form, including mixed central and internal entries. Its strictness follows either from \(r+a>a\) or from the smaller internal coefficient \(3/8<2\); no upper bound on \((r+a)/a\) is needed.

The pre-transfer weak trace in (28) is at least \((r^2+8\operatorname{Tr}G)/M\). The weak dimension is four, and the Schur comparison spends half this block, giving the denominator eight in \(\lambda_4\ge\rho^2/(8M)\). The cone places the whole weak block below the strong floor. The post-transfer first-gap floor is \(a^2/(4M)\). These statements have the stated conditional status until the canonical geometry is supplied.

## Canonical geometry and complete Jacobian

The separate nonabelian tube proof supplies the actual geometry used in (29). Its matrix-unit rounding, rank-type matching, polar intertwiner, normal-chord estimate, shape bound, and nearest-base argument were checked across the complete source. In particular the radius \(2^{-16}\sqrt g\) and type-separation distance \(\sqrt g/250\) cover both enlarged nonabelian tubes here. The abelian general-block theorem supplies its corresponding tube. The choice \(r_0=2^{-20}\sqrt g\) makes the enlarged types disjoint, since \(4r_0<\sqrt g/250\).

The nonabelian normalizer is the sum of the commutant and fixed-algebra Lie algebras. Thus the tangent space in (30) retains every physical direction, and the displayed color-generator and normal dimensions are correct. For both types, \(\dim\mathfrak m\le2Nq\) and \(D\le16Nq\). The strong-gap trace allowance is \(\mathcal R\le2Nq/g\), and the actual shape norm on the enlarged cone is at most \(1/32\).

The exact shape (31) includes both mixed blocks and the full orbit-orbit block. Full normality makes the latter self-adjoint: its antisymmetric pairing is a normal vector paired with the tangent generated by a commutator. The isometry \(O_B\Gamma^{-1/2}\) bounds the three block contributions by three copies of the same color-completeness estimate, giving \(6N|Z|^2/g\). The Schur determinant has the sign \(P_Y=\Gamma+C_Y-D_Y^*D_Y\), with no omitted cycle.

Minimality is justified for each type. The relative circle acts nontrivially on the nonabelian cross normal, and the internal normal has a nontrivial adjoint \(SU(2)\) factor with no invariant vector. Hence the full stabilizer fixes no normal mean-curvature vector. The abelian torus argument gives the same conclusion. This establishes \(\operatorname{Tr}S_Z=0\) without assuming an abelian edge decomposition for the internal normal.

The free determinant derivatives in (32) include the symmetric extension of the orbit block. Their color contraction gives \(C\sqrt{N\mathcal R}\) without a base cap or tangent count. Differentiating the normal constraint and imposing normal parallelism gives exactly

\[
\widehat Y'=O_B\Gamma^{-1}O_Y^*H-\Pi[K,Y].
\]

This contains the complete orbit contribution. Together with linearity and minimality, it yields the horizontal and vertical bounds in (33). The physical potential retains both inverse-gap powers before the cone is used and is bounded by \(CNq/g\). Formula (34) flattens only the normal density, keeps the actual induced base measure, and uses the original fixed Cartesian full-Fock and carrier frame. Its two nonnegative kinetic terms are controlled by \(T+CNq/g\).

## Five-block companion and physical transport

The ten edge dimensions in (35) are the actual normal dimensions. Every edge touches a smaller block, giving the trace lower bound, and the four edges from the largest block suffice for the strict translated weak floor. The weighted trace-zero norm of a block scalar gives the coefficient \(q\) used there. Weak dimension four again produces \(\lambda_4\ge\rho^2/(8q)\), and the translated first-gap floor is \(a^2/(2q)\) under the stated strong-value condition.

For (36), the ten scalar Hardy estimates sum over orthogonal gradient forms. Each coefficient is at most \(225/49\), so the complete connection constant is bounded by \(2(16+225/49)<42\), without a factor ten. Capacity closure restores every edge origin in the ordinary domain. Permuting the four smaller projectors permutes all factors without changing the intrinsic map.

The physical half-density isometry before (37) combines the source and image geometric densities with the exact flat fiber density. Fixed-algebra transport commutes with the cross shift and acts as common orthogonal row transport on the three internal columns. Stabilizer transport also commutes. Every remaining orbit direction is covered by the complete connection estimate, including factor mixing.

The metric comparison contributes \(a/\sqrt g\), the connection contributes \(\sigma^2/(g\eta)\), and both horizontal logarithmic-density drifts have physical allowance \(C(1+\eta^{-1})Nq/g\). Converting the flattened source squares adds the stated scalar correction. Thus (37) displays every strong-gap factor. On \(R\le C_0a\), choosing \(\eta=a/\sqrt g\) gives the claimed small relative error and geometric scalar \(C_{C_0}(1+\sqrt g/a)Nq/g\).

## Original interaction and parameter budget

Displays (38)–(39) use the original same-rank Hamiltonian, positive mass, quartic interaction, and complete signed Yukawa operator. The multiplication estimates apply to the actual displacement norm and require no common radial direction. True normal orthogonality removes the base from the radius-square change. The positive form \(H+B_N\) pays the kinetic, quartic, and mass terms; the remaining mass and cubic terms fit the displayed scalar allowance. No strong-gap dependence is hidden.

The hypotheses in (40) imply \(\gamma<1\), \(a_q/\sqrt g<1\), and the required weak-to-strong restrictions for both types. The mixed type has actual image gap greater than \(a_q^2/(4q)=2\gamma\); the abelian image has an even larger margin. Source and image lie in the canonical cone. Rank parameters and radii are locally constant on the regular components. Canonical uniqueness and type separation keep their images disjoint, giving one physical isometry without a rank, Pauli-frame, or commutant-type label.

The common frame (41) depends on the actual transported tuple. Its full carrier derivative row has the stated inverse-gap factor, and its shell label logarithm includes \(\log(1+\gamma^{-1})\). The ancillary energies pay the entire heat sum at every \(u\ge\beta_-/2\). Shell derivatives add \(C/N\), with a vanishing mixed term; mass coercivity pays their radius contribution. The transferred radius correction is \(O_{C_0}(a_*^2)\).

All terms in (42) have been accounted for. The maximum geometric scalar is

\[
\frac{NQ}{g}+\frac{N\sqrt Q}{\sqrt{8\gamma g}}.
\]

The radial and frame relative errors cost \((\delta_*+\xi)N^2\). The common physical frame row contributes \((1+\xi^{-1})NL_N/\gamma\). Shell energies contribute \(N\mathcal L_\gamma\), and the Yukawa displacement contributes \(a_*N^{3/2}\). The size conditions bound \(\delta_*\), so composition introduces no uncontrolled parameter multiplier. Increasing component coefficients on \(H+B_N\ge0\) includes the required signed-Hamiltonian shift, including the shell's \(O(N)\) shift. The constants are consequently uniform in the displayed varying parameters.

The form-domain passage after (42) retains the ordinary base boundary and radius boundary through compact exhaustion and gauge averaging. Fixed-rank capacity approximation, complete physical bounds, locally finite shells, and mass control extend the full isometry to the source Hamiltonian form domain and the original ambient target form domain. No restricted positive-radius domain or hidden rank-type heat sum replaces the stated source.

Display (43) uses the original charged multiplicity trace and unrestricted same-rank full-singlet denominator, with no carrier normalization. The explicit requirement \(\alpha_N\le1\) gives \(u=\beta/(1+\alpha_N)\ge\beta_-/2\). Variational min–max and the ancillary heat estimate apply at that temperature. The original singlet energy bound then pays \(\alpha_NN^2\), already covered by the budget, to restore the original temperature. The vanishing-parameter statement is therefore valid eventually under precisely the stated conditions.

## Whole-tube heat and scope

In (44), both types obey the same pre-transfer estimate \(\lambda_4\ge\rho^2/(8q)\). With \(R_q^{\rm cut}=\sqrt{8q\varepsilon}\), the outer nonzero support lies strictly in \(\{\lambda_4>\varepsilon\}\). The physical IMS allowance is \(2/[N(R_q^{\rm cut})^2]\le1/(8N\varepsilon)\), because \(q\ge2\). The inner source has radius at most \(4a_q\), meeting the general lemma with \(C_0=4\). Ordinary cutoff closure puts both images in their branch domains. The final heat sum follows from the two-branch isometry and min–max, without assuming operator monotonicity of the exponential.

The powers in (45) are correct. The largest radial shift is \(\sqrt2N^{-1/8}\). The radial coercivity cost is \(N^{15/8}\); geometric scalars have powers \(17/12\) and \(37/24\); the Yukawa displacement has power \(11/8\). The common frame and the chosen Young parameter produce \(N^{11/6}\sqrt{L_N}\), with smaller shell and IMS costs. All cone and small-relative-error conditions hold for sufficiently large rank at fixed strong gap.

The checked outer theorem applies to the whole actual region \(\lambda_4>N^{-2/3}\), uses the same ordinary charged domain and original same-mass denominator, and has rate \(N^{2-1/324}\sqrt{L_N}\). It dominates the inner budget and proves (46) for the whole canonical union. Restriction to either type follows by ordinary Dirichlet inclusion. The trivial carrier requires no transport comparison beyond min–max.

The final scope is accurate. The unconditional flat theorem, conditional pointwise calculations, actual canonical physical tube result, and varying-parameter inner estimate are distinguished. The whole-tube corollary does not establish coverage of every tuple with four small inertia eigenvalues, a whole fifth-gap theorem, actual Gibbs or deleted-corner weight, the complete leading rank defect, or any prescribed planar, mass-removal, or low-temperature limit. No outstanding correction remains within the stated result.
