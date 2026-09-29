# Physical two-block correction review

The complete [physical two-block correction](physical-two-block-correction.md), equations (1)–(22), passes independent review. It constructs actual \(SU(2)\) singlet core vectors, cancels the complete leading scalar coefficient, and retains the free slow form with a fixed-rank \(O_K(L^{-5})\|f\|_{H^1}^2\) remainder. Its restriction to two singleton blocks is essential.

The [entry](../ENTRY.md), [problem](../input/problem.md), source, [tube metric](normal-tube-metric-review.md), and reviewed [unitary correction](unitary-fast-correction.md) fix the conventions. Separate component calculations by the author's agent fermion_casimir also corroborated the orbit, Gaussian, sea, curvature, and printed-normalization checks.

## Chart and physical domain

In the orthonormal Pauli color basis, a commuting tuple is \(D=Ru^{\mathsf T}\). A normal \(Y\) has left space orthogonal to \(R\) and right space orthogonal to \(u\). Thus the singular values of \(D+Y\) are the disjoint union of \(|R|\) and those of \(Y\). Under \(\|Y\|_{\rm op}<|R|\), the simple largest singular component recovers \(D\) uniquely. This proves injectivity after the simultaneous-sign ambiguity has been excluded by the slow patch.

The base metric is \(dR^2+|R|^2du^2\). The mixed slow-orbit shape blocks are \(Y/|R|\) and its transpose, giving

\[
J(R,Y)=\det\left(1_2-\frac{Y^{\mathsf T}Y}{|R|^2}\right).
\]

The cutoff \(|Y|\le c|R|\), \(c<1/2\), keeps the shape norm below one and stays strictly inside the chart. The slow envelope and smooth normal cutoff vanish before their respective chart boundaries.

The Gaussian is normalized in sixteen real coordinates. Its scalar cutoff norm is independent of the slow fermion vector, and the dressing is pointwise unitary. Multiplication by \(r^{-1}J^{-1/2}\) removes the orbit-volume and normal-Jacobian densities exactly. The remaining fixed normalization accounts for the orbit integral and \(R=\mathbf r/\sqrt2\).

Residual equivariance is satisfied by the sea, dressing, and cutoff. Thus the isometry is a global associated-bundle singlet construction. For each finite \(L\), it gives a smooth compactly supported Cartesian vector after extension by zero. The physical core supplies its form domain. The real sea determinant line can be trivialized on the stated patch, while the slow spin frame remains fixed.

## Leading coefficient

The slow kinetic coefficient is \(1/N\) in the relative coordinate \(\mathbf r=\sqrt2R\), and the orbit-volume factor is proportional to \(r^2\). Direct differentiation verifies

\[
r\left[-\frac1N\left(\Delta_{\mathbf r}
+\frac2r\partial_r\right)\right]r^{-1}
=
-\frac1N\Delta_{\mathbf r}+\frac8{Nr^2}.
\]

The normalized sixteen-dimensional Gaussian has radial metric \(16/(8r^2)=2/r^2\). Its normal-connection derivative vanishes because that connection acts orthogonally on the normal coordinates.

For the filled eight-mode sea,

\[
P_-=\frac{1-\Gamma\cdot n}{2},
\qquad
\frac12\operatorname{tr}(dP_-\,dP_-)=2|dn|^2.
\]

The eight angular directions therefore contribute \(16/(Nr^2)\). The real normalized section has zero Berry connection. Its derivative is orthogonal to the sea, so cross terms with arbitrary slow-component derivatives vanish.

The two normalized color generators have ambient orbit length \(r\). Their compressed fermion squares are each eight: contracting the fast real color species gives covariance \(\delta_{\alpha\beta}/2\), while the remaining sixteen slow Majorana squares sum to eight. Their orbit contribution is \(8/(Nr^2)\). A parallel orbit frame has zero normal connection at the calculation point; its remaining fast-to-slow color action is exactly the fermion generator already included.

Finally,

\[
\log J=-\frac{|Y|^2}{|R|^2}+O(|Y|^4/|R|^4)
\]

gives \(\Delta_Y\log J(R,0)=-32/|R|^2\). The normal-Jacobian potential is \(-16/(Nr^2)\), agreeing with \(|\mathrm{II}|^2=64/r^2\).

The complete geometric and conditional-vacuum coefficient is

\[
\frac{8+2+16+8-16}{Nr^2}=\frac{18}{Nr^2}.
\]

The reviewed frozen exponential contributes \(-9/r^2+O(r^{-5})\). These leading scalar terms cancel at \(N=2\). All five geometric terms are needed, and the derivative orthogonality retains arbitrary vector-valued slow envelopes.

## Fixed-rank remainder

The rescaling

\[
\mathbf r=Lx,\qquad Y=L^{-1/2}z,\qquad
\varepsilon=L^{-3/2}
\]

removes the \(L\)-dependence from the normalized fast Gaussian and its fiber measure. The compact slow patch stays away from \(x=0\). The dressing generator and shape operator are \(\varepsilon\) times matrices linear in \(z\).

The exact horizontal kinetic form and curvature term have the overall factor \(L^{-2}\). The normal connection, normalized-section derivatives, and slow-envelope derivatives remain in \(\mathcal G(\varepsilon;f)\). No second derivative of the slow envelope is needed in the quadratic-form representation.

The replacement \((\varepsilon,z)\mapsto(-\varepsilon,-z)\) preserves the integrated expression, including the cutoff and its conditional normalization. Therefore the first Taylor coefficient vanishes. The apparent \(\varepsilon^{-2}\) curvature singularity is removable: the exact log determinant starts at order \(\varepsilon^2\), giving the curvature constant checked above.

On the cutoff support every inverse metric is uniformly bounded. Its first two parameter derivatives have polynomial bounds in \(z\). At fixed rank, unitary Duhamel formulas give the same control for the dressing and its slow derivatives. Gaussian decay dominates these polynomials uniformly on the compact patch.

Cutoff derivatives occur only at \(|z|\ge c_K/|\varepsilon|\), giving exponentially small tails. Conditional normalization stays bounded away from zero with equally controlled derivatives. Smooth supported integrands can be extended by zero when differentiated. Dominated differentiation and the even Taylor expansion therefore give

\[
|\mathcal G(\varepsilon;f)-\mathcal G(0;f)|
\le C_K\varepsilon^2\|f\|_{H^1}^2.
\]

Multiplication by \(L^{-2}\) produces \(L^{-5}\). The frozen \(O(r^{-5})\) bound holds for every slow fermion label, so integrating it over the patch gives \(O_K(L^{-5})\|f\|^2\). Its cutoff error is exponentially small in \(L^3\). These estimates prove the stated two-sided physical form bound and its polarized version.

This controls the indicated \(H^1\) class at fixed \(N=2\). The finite matrix dimensions in the derivative argument cannot be treated as rank-uniform constants for larger blocks.

## Normalization and scope

For \(z=(x_1+ix_2)/\sqrt2\), the coupling-one matrix Hamiltonian gives \(-\partial_z\partial_{\bar z}+r^2|z|^2\), with Gaussian \(e^{-r|z|^2}\). After \(y=\sqrt r\,z\), this differs by a factor of two in the exponent from the printed Gaussian in [Lin–Yin, equations (2.15)–(2.16)](https://arxiv.org/html/1402.0055v2#S2.SS3). The source correctly avoids importing its printed first-corrector coefficient without reconciliation. Its proof instead uses the specified Hamiltonian and the independently established excitation denominator \(2r\).

No correction is needed. This is an actual fixed-rank physical cancellation with a controlled remainder; it does not prove the construction for two macroscopic blocks, a planar vacuum estimate, or a thermal limit.

