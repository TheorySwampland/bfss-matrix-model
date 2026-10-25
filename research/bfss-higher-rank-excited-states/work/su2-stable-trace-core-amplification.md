# SU(2) stable trace core amplification

Date: 2026-10-25. Batch: 108. The [entry](../ENTRY.md) was read fully, together with the newest next step 2. This note follows the specific lowest-occupation exterior field constructed in the [exact stable singlet theorem](su2-exact-exterior-stable-singlet.md). Its local collar limit yields a nonzero actual boundary pairing after interior derivative estimates. If this field matches through the compact core, its interior norm must grow faster than every power of the exterior radius. The exact collar source can produce that amplification only through the rapidly small Dirichlet cluster identified in the companion [core spectral result](su2-rapid-ground-dirichlet-cluster.md).

This does not exclude matching of the original stable trace. It identifies the actual core spectral component that a proposed local collar argument would have to control. No new formal transport expansion or high-frequency boundary family is used. The new deductions await independent review.

## Original field and shifted interface

Use the same homogeneous proper radius \(r_{\rm ext}\) as the exterior construction, equal to the principal radius \(r\) throughout the scalar-section cone. Write

\[
\Omega_L=\{r_{\rm ext}<L\},\qquad
\Sigma_L=\partial\Omega_L,\qquad
\mathcal K=\ker\mathsf A\subset\mathcal G=\ker H,
\quad k=\dim\mathcal K.
\tag{CA1}
\]

Here \(\mathsf A\) is the actual scalar \(r^{-9}\) amplitude. The accepted [tail theorem](su2-ground-force-valley-response.md) and [core obstruction theorem](su2-ground-tail-core-obstruction.md) give
\(\mathcal K=\mathcal G\cap\mathscr S\). In particular every polynomially weighted derivative is bounded on the unit ball of this finite-dimensional space.

Let \(u_R\) be the exact exponentially decreasing Hamiltonian solution with the specified \(N=2\) CAR-top boundary seed in the exterior theorem, and retain its exact charge product

\[
\Psi_R=Q_1\cdots Q_{16}u_R.
\tag{CA2}
\]

The construction proves that \(\Psi_R\) is nonzero for large \(R\), is an even physical Spin(9) singlet, and satisfies all sixteen charge equations on the whole exterior \(\{r_{\rm ext}>R\}\). Choose fixed numbers
\(0<x_0<x_1\), and move the matching interface a short distance into that exterior:

\[
L_R=R+x_1R^{-1/2},\qquad
v_R=R^{-12}\Psi_R,
\qquad b_R=\gamma_{\Sigma_{L_R}}v_R.
\tag{CA3}
\]

This shift is necessary: the accepted construction supplies an interior collar limit, and the final charge product has no prescribed trace at its original inner boundary. The full interface in (CA3) lies in the domain of the exact field. The factor \(R^{-12}\) combines the charge-product scale \(R^{-8}\) with the boundary radial-density scale \(R^{-4}\).

## Derivative-controlled boundary pairing

In the principal cone use the actual half-density and fast normalization, and the variables
\(x=\sqrt R(r-R)\), \(t=\sqrt R Z\). The accepted construction gives

\[
u_R^{\rm sc}\longrightarrow
e^{-\kappa_0x}\Omega_{\rm top},
\qquad \kappa_0=\sqrt{4\sqrt2},
\tag{CA4}
\]

in local \(L^2\) on \(x>0\). This convergence alone is not a trace theorem. The following additional argument supplies the missing derivatives.

On every compact rescaled chart with \(x>0\), the equation \(Hu_R=0\), divided by \(R\), is a uniformly elliptic system with scalar principal part. Its coefficients converge smoothly to those of the frozen cylinder Hamiltonian. The exact singlet frame and residual gauge covariance are retained; they give smooth finite-fiber coefficients on these separated principal charts. Interior elliptic estimates, first applied on a slightly larger chart and then iterated, give uniform local \(H^m\) bounds for every fixed \(m\). Applying the same estimates to the difference from the smooth limit in (CA4) proves convergence in every local \(H^m\): the coefficient differences are smooth and tend to zero, and the original local \(L^2\) difference tends to zero.

The scaled charge coefficients also converge smoothly. Taking sixteen derivatives and then a trace at \(x=x_1\) is therefore justified by choosing \(m\) sufficiently large. In particular,

\[
R^{-8}\Psi_R^{\rm sc}|_{x=x_1}
\longrightarrow
(\sqrt2\kappa_0)^{16}e^{-\kappa_0x_1}
\Omega_{\rm vac}
\tag{CA5}
\]

in every fixed local tangential Sobolev norm. This is a consequence of exact interior regularity, not an assumed pointwise asymptotic trace.

Let \(\mathcal U_R\) denote the physical half-density and fast-dilation identification on this boundary. On fixed compact \(t\)-sets its measure is
\(L_R^8\,d\omega\,dt\), up to the smooth factor tending to one already included in the actual boundary identification. Choose a fixed nonnegative smooth invariant cutoff \(\zeta(t)\), with compact support and
\(\langle\zeta\Omega_{\rm vac},\Omega_{\rm vac}\rangle>0\), and define the physical boundary test

\[
\beta_R=R^{-4}\mathcal U_R^{-1}
(\zeta\Omega_{\rm vac}).
\tag{CA6}
\]

The fixed homogeneous singlet section is understood over the compact slow angular orbit. This test retains the residual gauge, Weyl and even-parity conditions. Its boundary norm is bounded above and below by positive constants. Equations (CA3) and (CA5), with the actual measure, yield

\[
\boxed{
\langle\beta_R,b_R\rangle_{\Sigma_{L_R}}
\longrightarrow
c_0:=(\sqrt2\kappa_0)^{16}e^{-\kappa_0x_1}
\langle\zeta\Omega_{\rm vac},\Omega_{\rm vac}\rangle>0.
}
\tag{CA7}
\]

No assertion about the whole boundary norm is needed for this nonzero matrix element. The boundary test is supported inside the region where all the derivative estimates were proved.

## Consequence of a hypothetical exact match

Suppose, along any unbounded set of radii, that \(b_R\) matches the original exterior field \(v_R\) to a global ground vector \(\psi_R\). Exponential exterior decrease forces \(\mathsf A\psi_R=0\), so \(\psi_R\in\mathcal K\). The uniform Schwartz bounds on \(\mathcal K\), followed by an ordinary local elliptic trace estimate on the moving compact boundary, imply, for every \(N\),

\[
|\langle\beta_R,\gamma\psi\rangle|
\le C_N R^{-N}\|\psi\|,
\qquad \psi\in\mathcal K.
\tag{CA8}
\]

For completeness, the trace estimate costs only a fixed polynomial in \(R\): the interface is a dilation of a fixed smooth compact hypersurface, the coefficients of \(H\) are polynomial, and a bounded-overlap collar cover gives the usual local trace bound. The arbitrarily high moments and derivatives on \(\mathcal K\) absorb that polynomial loss. Thus no exponential ground estimate is required for (CA8).

Combining (CA7) and (CA8) gives the actual amplification requirement

\[
\boxed{
\|\psi_R\|\ge c_N R^N
\quad\text{for every fixed }N,
\text{ along any unbounded matching sequence.}
}
\tag{CA9}
\]

The constants can depend on \(N\), but not on a matching radius. Since the unit ball of \(\mathcal K\) has uniformly vanishing tails, the same lower bound, with changed constants, holds for the interior Poisson solution
\(p_R=P_i(L_R)b_R=\psi_R|_{\Omega_{L_R}}\).

This does not contradict normalization of a global ground vector: the boundary amplitude in (CA7) has been fixed, so the required global normalization factor is allowed to diverge.

## Explicit collar source and actual core spectrum

Choose a fixed smooth function \(\chi(x)\) that vanishes near \(x\le x_0\) and equals one near \(x=x_1\). On the interior side of \(\Sigma_{L_R}\), define

\[
\ell_R=\chi\bigl(\sqrt R(r_{\rm ext}-R)\bigr)v_R,
\qquad
F_R=H\ell_R=[H,\chi_R]v_R.
\tag{CA10}
\]

The lift is zero below this thin collar, has exactly the trace \(b_R\), and uses only values of the actual exterior field. There is no continuation through the unknown core in its definition. The commutator is the complete Cartesian Schrödinger commutator, including the derivatives of the proper radius.

Both \(\ell_R\) and \(F_R\) have polynomially bounded \(L^2\) norms:

\[
\|\ell_R\|+\|F_R\|\le C R^{N_0}
\quad\text{for one fixed finite }N_0.
\tag{CA11}
\]

Here is a uniform justification, including the part of the proper collar outside the scalar cone. The exponential construction, with its weight centered at \(R\), bounds \(u_R\) there by a fixed power of \(R\); its explicit normalized boundary extension and its exact inverse have such bounds. On the full proper collar \(|B|\asymp R\), the quartic potential is \(O(R^4)\). Interior elliptic estimates on balls of radius \(cR^{-2}\), contained in a slightly larger collar, therefore give every fixed derivative with a polynomial loss. A bounded-overlap cover preserves that bound. Each of the sixteen charges has first-order part and a quadratic multiplier, and \(\chi_R\) has derivatives bounded by fixed powers of \(R\). Applying these finitely many operations proves (CA11). No fast-occupation truncation or estimate only on a Gaussian bra is used.

Let \(H_{L_R,D}\) be the full actual interior Dirichlet Hamiltonian. The exact Poisson formula is

\[
p_R=\ell_R-H_{L_R,D}^{-1}F_R.
\tag{CA12}
\]

Let \(\Pi_{\rm rap}(L_R)\) be its spectral projection onto the first \(k=\dim\mathcal K\) eigenvectors, with the zero projection when \(k=0\). The companion core spectral theorem gives, for every fixed \(\varepsilon>0\),

\[
\bigl\|H_{L_R,D}^{-1}(1-\Pi_{\rm rap})\bigr\|
\le C_\varepsilon L_R^{11+\varepsilon}.
\tag{CA13}
\]

Consequently the actual complementary part of this specific interior Poisson field obeys

\[
\|(1-\Pi_{\rm rap})p_R\|
\le C_\varepsilon R^{N_0+11+\varepsilon}.
\tag{CA14}
\]

If exact matching occurs, (CA9) and (CA14) force

\[
\boxed{
\frac{\|(1-\Pi_{\rm rap}(L_R))p_R\|}{\|p_R\|}
=O_N(R^{-N})\quad\text{for every }N.
}
\tag{CA15}
\]

The unknown matching amplitude is therefore concentrated in the actual rapidly small core Dirichlet cluster. This statement concerns the original lowest-occupation stable trace, not an arbitrary high boundary frequency.

To retain its source incidence explicitly, choose an orthonormal Dirichlet eigenbasis \(\phi_j^{(R)}\), with eigenvalues \(\lambda_j(R)>0\). The responsible vector is exactly

\[
\Pi_{\rm rap}p_R
=\Pi_{\rm rap}\ell_R
-\sum_{j=1}^{k}
\frac{\langle\phi_j^{(R)},F_R\rangle}{\lambda_j(R)}
\phi_j^{(R)}.
\tag{CA16}
\]

Neither these overlaps nor the small eigenvalues have been replaced by their norms or by a formal asymptotic coefficient. If matching occurs, their combined quotient norm must grow faster than every power, because the lift in (CA11) cannot account for (CA9). The present estimates do not decide whether that incidence happens.

## Limit of the local collar argument

The frozen common-charge vacuum at the outer interface has radial dependence \(e^{-\kappa_0x}\Omega_{\rm vac}\). On any finite inward collar the same function is smooth, has zero charge energy, and grows toward the inner endpoint. A free inner trace permits it. Thus the positive normal oscillator gap on a zero-trace exterior domain cannot give a strictly positive interior charge defect from the outer trace alone.

Equations (CA9)–(CA16) describe how this issue appears in the actual core: matching would require superpolynomial amplification through the rapidly small Dirichlet cluster. The local derivative-controlled limit neither rules that out nor supplies the missing overlaps. The companion theorem evaluates the scales and the dimension of the possible cluster in terms of \(\ker\mathsf A\); determining whether it is present, or evaluating (CA16), remains the unresolved low-dimensional core problem. All statements retain every charge and the full physical Clifford fiber, and tensor with the identity on a finite external center spectator.
