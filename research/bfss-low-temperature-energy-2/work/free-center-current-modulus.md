# Free center current modulus

A genuine product of free harmonic center coordinates and an interacting internal system has a uniform quadratic current-source bound after normalization by \(N^2\), provided the number of center coordinates is \(o(N^2)\) and the internal energy density is bounded. The estimate includes the full center angular current and its mixed internal-supercharge term. It does not require a decomposition into additive one-dimensional currents or commutation of the internal regulator with its supercharge.

The [entry](../ENTRY.md) was read in full. This supplies a positive comparison target for [centroid center frame](centroid-center-frame.md) and complements the [center source cusp](center-source-cusp.md): the product-center hypothesis below is substantive and is not implied by a small Clifford-reset energy cost.

## Product reference

Let \(r_N\) be a positive integer. Use center coordinates \(x\in\mathbb R^{r_N}\), momenta \(p=-i\nabla_x\), and Majoranas \(\psi_a\) with \(\{\psi_a,\psi_b\}=\delta_{ab}\). Suppose \(Q_i\) is a self-adjoint internal supercharge, strongly anticommuting with the center Majoranas, and independent of \(x,p\). Let \(H_i\ge Q_i^2\ge0\) be an internal Hamiltonian, independent of the center coordinates and commuting with their Clifford algebra. All operators act in a graded product representation, with any finite Clifford multiplicity included consistently in the internal trace. Assume \(H_i\) has finite heat trace on the inverse-temperature interval used below.

For \(s=m^2>0\), define

\[
Q_c=\frac1{\sqrt N}\sum_{a=1}^{r_N}\psi_ap_a,
\qquad C=\sqrt N\sum_{a=1}^{r_N}\psi_ax_a,
\qquad W_c=C^2=\frac N2|x|^2,
\]

\[
T_c=Q_c^2=\frac{p^2}{2N},
\qquad H_c=T_c+sW_c,
\qquad H_{\rm ref}=H_c+H_i,
\qquad J=i[Q_c+Q_i,C]=J_c+J_i.
\tag{1}
\]

Here \(J_i=2iQ_iC\). The source \(J\) is the current of the complete supercharge \(Q_c+Q_i\); it retains the cross term. The relation \(H_i\ge Q_i^2\) permits an additional nonnegative internal regulator. No commutation of that regulator with \(Q_i\) is assumed.

The ordinary product Gibbs state is \(\rho_{\rm ref}=Z_{\rm ref}^{-1}e^{-\beta H_{\rm ref}}\). Its current mean is

\[
\langle J\rangle_{\rm ref}=\frac{r_N}{2}.
\tag{2}
\]

Indeed \(J_c=r_N/2\) plus a center spin-angular term. The scalar oscillator Gibbs state has zero angular mean, and the term \(J_i\) has zero mean because it is linear in \(x\). These statements do not require tracing the internal Hamiltonian against an odd operator.

## Source comparison

The two free-center source squares give the quadratic-form inequalities

\[
H_c\pm mJ_c=(Q_c\pm imC)^*(Q_c\pm imC)\ge0,
\qquad \pm J_c\preceq H_c/m.
\tag{3}
\]

Also \(iQ_iC\) is self-adjoint and its square is \(Q_i^2W_c\). Since the two positive factors commute, Young's inequality in their joint spectral calculus gives, for \(a\in\mathbb R\), \(b>0\), and \(0<\eta<1\),

\[
\pm aJ_i\preceq \eta b sW_c+
\frac{a^2}{\eta b s}Q_i^2.
\tag{4}
\]

Set \(b=1-|a|/m\). Combining (3)–(4), and using \(Q_i^2\preceq H_i\), proves

\[
\boxed{
H_{\rm ref}-aJ
\succeq bT_c+b(1-\eta)sW_c+
\left(1-\frac{a^2}{\eta bs}\right)H_i.
}
\tag{5}
\]

This is an operator-form comparison for the full source. There is no claim that \(J_c\) and \(J_i\) commute. The right side is a product Hamiltonian, so min–max trace comparison applies whenever its coefficients are positive.

Choose \(\eta=1/2\), \(a=\theta/\beta\), and

\[
|\theta|\le\frac14\beta m,
\qquad b=1-\frac{|\theta|}{\beta m}\ge\frac34,
\qquad \delta_\theta=\frac{2\theta^2}{\beta^2bs}\le\frac16.
\tag{6}
\]

The center oscillator in (5) has frequency \(bm/\sqrt2\). Consequently

\[
\boxed{
\operatorname{Tr}e^{-\beta H_{\rm ref}+\theta J}
\le
\left[2\sinh\left(\frac{\beta bm}{2\sqrt2}\right)\right]^{-r_N}
Z_i\bigl(\beta(1-\delta_\theta)\bigr),
}
\tag{7}
\]

where \(Z_i(q)=\operatorname{Tr}e^{-qH_i}\), with the same Clifford multiplicity as at zero source. At zero source,

\[
Z_{\rm ref}=
\left[2\sinh\left(\frac{\beta m}{2}\right)\right]^{-r_N}Z_i(\beta).
\tag{8}
\]

## Quadratic modulus

Suppose

\[
\sup_{q\in[5\beta/6,\beta]}
\frac{\langle H_i\rangle_q}{N^2}\le M_{\beta,s}.
\tag{9}
\]

Integration of \(\partial_q\log Z_i(q)=-\langle H_i\rangle_q\) gives

\[
\frac{\log Z_i(\beta(1-\delta_\theta))-
\log Z_i(\beta)}{N^2}
\le\beta\delta_\theta M_{\beta,s}
\le\frac{8M_{\beta,s}}{3\beta s}\theta^2.
\tag{10}
\]

Put \(A=J-r_N/2\) and

\[
L_{N,\beta,s}(\theta)=\frac1{N^2}
\log\operatorname{Tr}\exp(\log\rho_{\rm ref}+\theta A).
\]

Since \(\langle A\rangle_{\rm ref}=0\), convexity gives \(L_{N,\beta,s}(\theta)\ge0\). Equations (7)–(10) give the two-sided-source upper bound

\[
\boxed{
0\le L_{N,\beta,s}(\theta)
\le C_{\beta,s}\frac{r_N}{N^2}
+\frac{8M_{\beta,s}}{3\beta s}\theta^2,
\qquad |\theta|\le\frac14\beta\sqrt s,
}
\tag{11}
\]

where, for example, one may use

\[
C_{\beta,s}=
\log\frac{\sinh(\beta\sqrt s/2)}
{\sinh(3\beta\sqrt s/(8\sqrt2))}
+\frac{\beta\sqrt s}{8}.
\tag{12}
\]

The first term in (11) is not a finite-\(N\) quadratic modulus; it comes from sacrificing half the center mass in (5). It vanishes after the rank limit whenever \(r_N=o(N^2)\). Thus the resulting rank-first source modulus is quadratic, uniformly on the displayed source interval. For \(\beta\) in a fixed compact positive interval and \(s\) bounded above, the coefficient (12) is bounded as \(s\downarrow0\).

For true block centers \(r_N=9(k-1)\le9(N-1)\), the discarded oscillator pressure is \(O(N^{-1})\) after normalization. The construction still requires an actual product-center reference; the number of coordinates alone does not establish it.

## Relative-entropy consequence

Let \(\rho\) be any density matrix on this same product space with finite \(D(\rho\Vert\rho_{\rm ref})\). The Gibbs variational principle and (11), applied with both signs, imply, for \(0<\theta\le\beta\sqrt s/4\),

\[
\boxed{
\frac{|\langle J\rangle_\rho-r_N/2|}{N^2}
\le
\frac{N^{-2}D(\rho\Vert\rho_{\rm ref})
+C_{\beta,s}r_N/N^2}{\theta}
+\frac{8M_{\beta,s}}{3\beta s}\theta.
}
\tag{13}
\]

At each fixed \(s>0\), a vanishing relative-entropy density and \(r_N=o(N^2)\) therefore imply a vanishing current density. There is no need to demand that the absolute relative entropy tend to zero.

For a mass-integrated conclusion, suppose locally uniformly on every fixed positive mass interval that

\[
\limsup_{N\to\infty}N^{-2}D(\rho\Vert\rho_{\rm ref})
\le d(s),\qquad
M_{\beta,s}\le M(s).
\]

Optimization of (13) gives, when the unconstrained optimizer belongs to its source interval, a current error of order

\[
\sqrt{\frac{d(s)M(s)}s}.
\tag{14}
\]

After division by \(s\), this is integrable if, for example, \(d(s)=O(s^p)\) with \(p>1\) and \(M(s)\) has only logarithmic growth. This is a sufficient condition, not a necessary exponent. At fixed \(s\), exact zero relative-entropy density already suffices for the rank-first comparison in (13).

## Remaining BFSS step

Equation (11) treats the complete free-center current, including its mixed internal term, and retains arbitrary internal interactions through \(H_i\ge Q_i^2\). It gives a usable reference modulus when such a product comparison has been justified.

For the actual centroid construction, the bosonic center–fiber Schur coupling, center-dependent off-block Hamiltonian, physical charged representation, and partition transition remain. No isometry or physical channel identifying those degrees of freedom with (1) has been constructed here. The source cusp example shows why the free-center hypothesis cannot be replaced by the existing Clifford-reset energy estimate. The main thermal proposition and the actual centroid-current bound remain unresolved.
