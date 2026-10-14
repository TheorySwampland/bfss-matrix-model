# Batch 042: signed threshold obstruction and complete Clifford core

Date: 2026-10-14. The [ENTRY](../ENTRY.md) was read in full on continuation. This is a **progress** batch. The original assertion remains unresolved: no unbounded exact positive point spectrum has been established at a new rank. The exploration goal remains active. The new deductions await independent mathematical review.

## Result

The child threshold mesh now holds in the precise signed ordinary sector of the compact core. Together with the fixed-profile residual floor, it rules out the proposed operator-norm Rouché test on every geometrically admissible real-centered circle. A new compact complete Clifford frame gives exact relations between its two parity responses, while leaving their actual radiation width unevaluated. The local SU(4) reduction now includes a full noncommuting SU(3) child; global cluster overlap remains separate. The quartic normal analysis reaches widening supported tubes and identifies a larger critical family with comparable amplitudes. The stationary calculation proves a nonzero fixed-energy local prepared passage with a smaller remainder and an exact local physical correction. A finite annular expansion also identifies the first allowed actual threshold-tail coefficient and its energy derivative.

## Signed threshold and norm obstruction

The [signed child calculation](../work/signed-child-threshold-mesh.md) resolves the sign left open in batch 041. For the parent ordinary type $(6,6,6,0)$, the selected child $(a,4,0,0)$ couples through outer $44$ and relative harmonic degree $a$. Its parent conjugation sign is $(-1)^a$. The neutral occupation-two highest-weight vector admits even $a$, giving the plus sign. An explicit occupation-four root-exchange-odd vector admits odd $a$, giving the minus sign of the original compact core.

The actual child operator quasimode applies at either fixed occupation. In the minus family it gives genuine eigenvalues

$$
e_a^-=3\,2^{2/3}a^{2/3}+O(a^{-1/3}),\qquad a\ \text{odd}.
$$

Both signed admitted threshold sets therefore satisfy $\operatorname{dist}(E,\mathcal T_\chi)\le C_\chi E^{-1/2}$ at every sufficiently large energy. Covariant child-vacuum lifts and radial center packets give actual essential-ray singular sequences after imposing the exact parent type and sign and removing its finite carrier. An oscillator trial is used to locate actual child eigenvalues; the interacting eigenvectors need not preserve that trial occupation.

The root [norm obstruction](../work/core-resolvent-norm-obstruction.md) uses $E=h^{-4/3}$ and a fixed distortion angle $\varphi=2\theta$. In the outgoing wedge, with $z=x+iy$, $y\le0$, and intercept $x+y\cot\varphi\ge c>0$,

$$
\operatorname{dist}(z,\Sigma_{h,*})\le Ch^2.
$$

Any circle centered at a real scaled energy near one and avoiding the actual essential set must consequently have radius at most $Ch^2$. Finite-rank decoupling of the compact core preserves that essential set. Wherever the background inverse exists in the stated wedge,

$$
\|(B_{h,\theta}-z)^{-1}\|\ge ch^{-2}.
$$

This is the universal resolvent **lower** bound from spectral distance, valid for nonnormal operators. No inverse-distance upper estimate is used.

For a fixed nonzero compact equivariant quartic profile $\phi$, the actual transfer gives

$$
\delta_h=\|(P_h-\lambda_h)u_h\|
=h^{4/3}(d_\phi+o(1)),\qquad
 d_\phi=\|(\mathcal K_4-\langle\mathcal K_4\rangle_\phi)\phi\|>0.
$$

The strict positivity is the established fixed-support residual floor. At the bottom of every admissible real-centered circle of radius $r_h$, these facts give

$$
\frac{\delta_h^2}{r_h}
\sup_\Gamma\|(B_{h,\theta}-z)^{-1}\|
\ge c_\phi h^{-4/3}\longrightarrow\infty.
$$

Thus shrinking the circle cannot rescue the operator-norm majorant criterion for the present fixed profile. Larger circles intersect essential rays. An alternative core would need coupling $O(h^2)$ even to meet the necessary scale for this particular test. In original energy units the current coupling has a positive constant limit, admissible radius is at most $CE^{-1/2}$, and background norm is at least $cE^{1/2}$.

A large background norm does not force a large pairing with the actual compact source. Source-specific continuation, thin noncircular contours, a different threshold surface, or a substantially improved core are not excluded. Neither resonances nor real eigenvalues are ruled out by this obstruction.

## Complete compact Clifford core

The [frame construction](../work/compact-clifford-core-frame.md) upgrades the actual compact quasimode to a complete $256\dim V_\kappa$ Clifford and exact-superspin module. Finite energy-graph estimates for the original compact semiclassical construction allow all inverse powers in the positive-energy Clifford projectors and superspin averages to be cleared by local polynomials in the actual charges. The resulting vectors remain compactly supported in one fixed invariant ball. A maximizing component has a uniform normalization lower bound. The normalized frame is exactly orthonormal and retains the original conjugation sign.

With frame $J$, parity projections $\Pi_E,\Pi_O$, and its compact projection $\Pi=JJ^*$, write $a>0$ and $\Delta\ge0$ for its moment ratios. The charge and energy compressions are exactly

$$
J^*Q_\alpha J=a\Gamma_\alpha,\qquad
J^*P_hJ=a^2I+\Delta\Pi_E,
$$

and the charge leakage has Gram

$$
L_\alpha^*L_\beta
=\Delta\Pi_E\Gamma_\alpha\Gamma_\beta\Pi_E,
\qquad \Delta=O(h^{8/3}).
$$

Thus $\|[Q_\alpha,\Pi]\|=O(h^{4/3})$. Exact compact charge closure would force an impossible compactly supported positive BFSS eigenfunction, so $\Delta>0$. The selected complete module need not contain the original scalar core vector. Its ordinary constituents can have third row two; the previous high-row LAP cannot be transferred automatically.

The [parity response](../work/compact-core-parity-width.md) retains the complete physical background in each scalar multiplicity problem. Its exact spectral measures imply

$$
\boxed{F_E(z)=\frac{a^2F_O(z)}{z+F_O(z)}.}
$$

The identity continues wherever the actual compact-source continuation exists. Zeros of the denominator are retained background poles, not discarded factors. At an outgoing boundary where the odd conservative center obeys $F_O(e)=-i\gamma$, the even conservative value and width are

$$
A_E(e)=\frac{a^2\gamma^2}{e^2+\gamma^2},\qquad
\gamma_E(e)=\frac{a^2e\gamma}{e^2+\gamma^2}.
$$

A positive odd width therefore displaces the even conservative block strictly away from zero while both parity radiation forms remain positive. Simultaneous even and odd conservative kernels force zero width. No mechanism establishing such simultaneous kernels has been proved. The small leakage is multiplied by the unevaluated background response in the exact Feshbach commutator, so it does not force a small continued width. The integrated variance $\Delta$ is not an on-shell radiation value.

## Unrestricted three-plus-one reduction

The [ungauged SU(3) form](../work/su3-ungauged-balanced-form.md) extends the same previously constructed global child coordinate map to the full kinematical form domain, uniformly in arbitrary spectator representations. The trace over all sixteen charge squares remains positive before Gauss reduction. A true normal slice keeps the positive full coset kinetic form. It controls the complete gauge generator with its required inverse-radius weights.

Returning to the prescribed scalar-center map produces a position-dependent gauge shear. The exact supercharge chain rule contains $(d\Omega)G$ with the full orbital-plus-fermionic generator. Its off-block and residual components carry different radius weights and are estimated on the actual charge graph. Holomorphic continuation uses these differential coefficients, without treating a complex exponential of an unbounded gauge generator as bounded.

The [SU(3) static curvature estimate](../work/su3-commuting-curvature-bound.md) bounds a Banach-valued $C^2$ function vanishing on all commuting tuples by its Hessian bound times the commutator norm, including singular strata. The root [block induction](../work/commuting-curvature-induction.md) extends this to every fixed rank and every direct sum of child blocks:

$$
\|F(B)\|\le C_{N,m}\sup\|D^2F\|\,
\left(\sum_{i<j}\|[B_i,B_j]\|^2\right)^{1/2}.
$$

A spectral split has gap comparable to $|B|$, while $DF(0)=0$ cancels the corresponding denominator. The remaining block-scalar part commutes with the entire smaller algebra, allowing induction with all other noncommuting children retained. This is a static coefficient theorem; its operator-valued use requires the stated uniform graph-norm differentiability.

An independent [normal Gaussian construction](../work/normal-fast-gaussian-curvature.md) uses the exact external commutators, positive matrix square roots and Sylvester estimates. It supplies a covariant neutral even approximate fast line with charge defect $C\kappa(B)R^{-3/2}$ and averaged frozen trial energy $C\kappa(B)^2R^{-3}$. This energy bound is for the positive averaged frozen operator; the actual quadratic Hamiltonian has additional curvature terms and is not assigned the same bound.

These inputs close the [actual SU(4) local $3+1$ reduction](../work/su4-three-plus-one-reduction.md) on $|B|<\epsilon R$ with no child energy, angular, occupation or position cutoff. The full external Gauss metric is retained. The real fixed vacuum projection preserves the common physical form domain, and the complex complement has a direct coercive inverse with Hilbert norm $O(R^{-1})$. The Schur form is

$$
H_3^{\mathrm{phys}}(i\theta)+e^{-2i\theta}T_C-z
+O_{\mathcal V\to\mathcal V^*}(R^{-\beta_\theta}),
\qquad\beta_\theta>0.
$$

Together with the previous $2+2$ result, this supplies both binary local forms. A global SU(4) deformation still requires the actual $2+1+1$ overlap normal form, alignment of first derivatives, blending, and parametrix commutator control. No global essential-spectrum formula follows from this batch.

## Widening quartic tube

The [covariant multiplier](../work/perpendicular-widening-multiplier.md) strengthens the perpendicular critical-cone estimate to width $\omega(r)=\epsilon r^{1/4}$. Exact inherited compact covariance expresses the fifteen orbit-tangent derivatives through finite fiber action and weighted transverse derivatives. This improves the coefficient needed to repair the full kinetic form while retaining radial and all fourteen normal derivatives, every negative-kinetic coordinate, and the full Clifford multiplier.

For compact physical support in the stipulated tube and $r\ge R$, bounded real $\lambda$, small fixed $\epsilon$, and large $R$,

$$
\boxed{\|(\mathcal K_4-\lambda)u\|
\ge\frac{c}{\epsilon R^{-1/4}+R^{-1}}\|u\|.}
$$

The supported estimate extends by graph closure. The [localization companion](../work/perpendicular-widening-localization.md) records the exact collar derivative cost. A putative global Weyl family carrying fixed mass inside an annular tube must have normal and radial collar derivatives satisfying $N_R+(d/R)T_R\gtrsim\sqrt R$. Small collar mass alone cannot supply a global residual gap.

The [comparable profile](../work/perpendicular-varying-profile.md) identifies a twenty-dimensional full critical-zero family: the product of the tetrahedral spin-three cone and the perpendicular tripodal cone, with arbitrary amplitude ratio and relative color orientation. At aligned frames its complete dynamical matrix has six growing directions at every positive ratio. Exact signs of its cubic coefficients prove this without a numerical scan. At a rational intermediate ratio, a Bernstein certificate proves complex growing exponents while no nonzero purely real growing exponent exists.

A separate relative-color rotation makes an additional normal Hessian eigenvalue vanish at an explicit angle, approximately $15.4015$ degrees. The exact translated and rescaled full operator retains cubic, quartic and Clifford remainders, as well as affine inherited covariance. A profile localized near one chosen center is not automatically a physical section. The pure-perpendicular widening estimate does not control the three genuine relative-angle derivatives of this larger family. No quantum approximate eigenvector or quantum exclusion is claimed in that comparable-amplitude region.

## Stationary contact passage

The [fixed source family](../work/stationary-contact-source-family.md) uses a small fixed smooth odd shape envelope and the exact aspect-dependent dark embedding, in the signed ordinary core type $(6,6,6,0),\mathsf C=-1$. Energy fixes the central normal momentum. The actual scalar flow transports the source to the incoming section, including its nonzero shape momentum there. No shrinking longitudinal energy envelope is used.

The [retained passage theorem](../work/stationary-contact-retained-passage.md) now completes the through-focus estimate. With outer interval $\rho=h^{5/16}$ and inner matching radius $r_*=h^{3/5}$, it proves

$$
\mathscr O_{E,h}^{(2)}a_{E,\epsilon}
=h^{4/3}\mathcal V_{E,h}[g_\epsilon\mathsf K_E]
+O_{E,\epsilon}(h^{11/8}).
$$

The scalar Hamilton--Jacobi phase retains the full shape force and metric. Relative branch transport differs by $O(t^4)$. A regular finite-harmonic Herglotz/Bessel construction, with the frozen full diagonal internal generator retained, matches the two sides of the angular focus. Its matching error multiplies the interoccupation edge, giving $O(h^{57/40})$. A crude unselected inner estimate would be too large; the exact dark identity is used there.

The [history calculation](../work/stationary-contact-selected-history.md) retains the full neutral occupation cluster, both triangle orientations, exceptional occupations and all Cartan/fast decorations. Occupation support makes the two-first-vertex path to the detector zero, while all competing higher paths are smaller than the claimed remainder. Off-center quadratic amplitudes and smooth order-$h$ contact values are retained. Dividing by the exact relative gap and matching the original inverse-gap endpoint map cancels the quadratic boundary; its constant quotient has zero derivative. Both Cauchy rows and the physical flux maps are included. Their endpoint error is $h^2\rho^{-2}=h^{11/8}$, the limiting exponent.

The smooth coefficient at the central shape is the previously computed full Clifford/angular combination:

$$
\mathsf K_E(R_0,0)^*\mathsf K_E(R_0,0)
=\frac{4\lambda_0\chi c_0^2}{\nu_0^2\kappa_0^{2/3}}I_\sigma
=m_0^2I_\sigma>0.
$$

Smoothness permits a sufficiently small fixed shape support, followed by the limit $h\to0$. The selected output norm is then at least $(m_0/2)h^{4/3}$. The second-order physical reconstruction has actual stationary residual $O(h^3)$; this is a sharp-energy Poisson-jet statement, without substituting time propagation for a stationary inverse.

The independent [local Schur correction](../work/local-stationary-schur-correction.md) supplies that inverse. All finitely retained principal branches have a common local escape function, including coincident occupations and zero-momentum turning branches. A scalar positive-commutator estimate and Hilbert-space duality give a local $O(h^{-1})$ differential right inverse. The complete high-fast Dirichlet inverse gives an exact nonlocal Schur coefficient of size $O(h^2)$ on the full retained form space. Their product is $O(h)$, so an actual norm-convergent Neumann series solves the local equation.

An $O(h^3)$ physical residual consequently has a correction of size $O(h^2)$ in the physical Cartesian graph. Positivity of the full quartic potential gives its interior second-derivative estimate despite the scaled singular coefficient. The complete two-row Cauchy correction is $O(h^{3/2})$; a selected nonglancing patch has the stronger $O(h^2)$ bound. These errors are smaller than $h^{11/8}$, so the selected $h^{4/3}$ law persists in the resulting exact **local** physical stationary family.

The inverse obtained by duality is not one-way. It can change the incoming Cauchy data and introduce an opposite-sign component by a smaller order. Thus this construction is not the exact stationary scattering map with the original complete input held fixed. Matching to the global outgoing exterior map, controlling actual core matching vectors, and proving radiation injectivity remain open. The nonzero prepared local observation alone does not decide point spectrum.

## Actual threshold tail coefficient

The [finite Schur expansion](../work/positive-threshold-schur-coefficient.md) improves the actual binary tail on a specified class. Fix the complete finite child window and a finite ordinary sum with third row greater than four, retaining all lower open channels. For smooth slow annular profiles $f_R(y)=R^{-9/2}F(y/R)$,

$$
V_z[g_R,f_R]=R^{-3}\mathcal C_3(z)[G,F]
+O(R^{-4})p(G)p(F).
$$

This is a finite-order form expansion on these profiles, with constants depending on their smooth norms and the fixed child's Schwartz moments. It is not an exterior operator-norm expansion on arbitrary form data or a result uniform in a growing child window.

The signed fast scaling $\eta=R^{-1/2}$ obeys exact fast-boson reflection. A finite source-word inverse construction, with the actual complementary inverse applied to its residual, justifies the jet expansion. Together these eliminate the $R^{-5/2}$ and $R^{-7/2}$ terms; evenness alone would not exclude an absolute-value fractional power. The already established supersymmetric comparison cancels the earlier $R^{-2}$ term. Exact elimination of the high child complement changes the form only at $O(R^{-5})$, leaving this coefficient unchanged.

The energy-independent coefficient is specified by a full-fast Schur formula retaining all slice, density, connection and internal derivative terms. Its energy derivative is evaluated explicitly. In the trace-orthonormal center coordinate, with $d_0(x)=\sqrt{3/2}|x|$,

$$
\boxed{\partial_z\mathcal C_3(z)[G,F]
=-48\int d_0(x)^{-3}\langle G(x),F(x)\rangle\,dx.}
$$

The leading virtual state has one fast boson and one fast fermion excitation, hence excitation energy $2d_0$. The exact color contraction is $G=\operatorname{diag}(2,2,2,6)$; its imaginary covariance term vanishes. The resulting scalar acts on the whole admitted child and Clifford multiplicity. Its negative sign agrees with the exact physical identity $\partial_EV_E=-b^*(L_Q-E)^{-2}b$.

The coefficient is affine and nonconstant off shell. Its value at the physical threshold is still unevaluated: internal energy and other terms can cancel the explicit energy-dependent part there. No nonzero BFSS branch coefficient, full conormal expansion or meromorphic threshold continuation is inferred.

## Check and provenance

Work was confined to this research unit, temporary locations and necessary tool/skill resources. Parallel agents developed the signed child admission, complete Clifford frame, ungauged child and external reduction, quartic widening and critical family, threshold tail, and stationary passage. The root derived the norm obstruction and all-rank static induction and integrated the resulting scopes. No partner-unit content, other-task instruction or forum message was used.

The new [tail color certificate](../work/threshold-yukawa-metric.py) evaluates the complete virtual color contraction with exact arithmetic, with [output preserved](../work/threshold-yukawa-metric-output.txt). The new [comparable-profile certificate](../work/perpendicular-comparable-certificate.py) was executed with its [output preserved](../work/perpendicular-comparable-certificate.txt). Exact assertions cover the dynamical polynomial, rational sign bounds, Bernstein discriminant and relative-rotation calculation; the listed numerical transition values remain diagnostics. Unchanged certificates and trajectories were not rerun. All nineteen changed Markdown artifacts passed publication checks for local links and anchors, equation tags and delimiters, matrix environments, row endings, control characters, final newlines and whitespace after two extra-EOF-blank repairs. Both new Python sources passed AST parsing. The exact computation outputs are preserved; their unchanged computations were not rerun. These checks establish source integrity, not independent mathematical verification.

## Next direction

The target remains exact positive point spectrum at unbounded energy. The complete parity relation now gives a sharper possible mechanism, but its actual outgoing response and any simultaneous conservative crossing remain unevaluated. The signed threshold mesh must be retained in every contour proposal. The full quartic minimal operator remains open outside the supported widening tube, including the comparable critical family and uncontrolled collar derivative flux. Global SU(4) assembly still needs the overlap construction. [STATUS](../STATUS.md) records the continuing priority and the completed routes that should not be repeated without new evidence.
