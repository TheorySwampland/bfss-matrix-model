# SU(3) Cauchy source flux

Date: 2026-10-25. Batch: 097. The compact radial Cauchy lift in the physical unit ball has exactly zero integrated radial flux. Its two free radial components carry equal opposite flux. The literal combined boundary and volume source has a complete physical response of mass at most \(3E^{-1/2}\), with form energy at most ten, uniformly in the nonreal height. This gain applies to the combined source. The separate boundary and volume coefficients cancel exactly against every admitted on-shell physical test, so the construction supplies no outgoing sign or independent bound for the volume mismatch.

The research [entry](../ENTRY.md) was read fully. The physical unit-ball operator, conormal sign and coefficient bounds are those of [core residue](su3-retained-core-residue.md). The complete source interpretation is consistent with [direct low pole column](su3-low-pole-column.md). This note examines the literal Cauchy lift and its source; it does not repeat the neighboring-band Gram or the new wide-band frame construction. These deductions await independent review.

## Literal physical lift

Let \(E\ge2^{16}\), and let \(h\) be a physical boundary section supported in full spherical degrees

\[
\ell+35\le\sqrt E.
\qquad
a_\ell=(\ell+35)^2-\tfrac14.
\tag{1}
\]

The boundary space retains the full allowed Clifford carrier and gauge constraint. On \(3/4\le r\le1\), let the real scalar \(v_\ell\) solve

\[
v_\ell''+\left(2E-\frac{a_\ell}{r^2}\right)v_\ell=0,
\qquad
v_\ell(1)=0,\qquad v_\ell'(1)=2.
\tag{2}
\]

Write \(h=\sum_\ell h_\ell\). With a real radial cutoff \(\chi\), zero below \(3/4\), one above \(7/8\), and \(|\chi'|\le16\), \(|\chi''|\le512\), the lift is

\[
J_Eh(r\omega)
=r^{-71/2}\chi(r)\sum_\ell v_\ell(r)h_\ell(\omega),
\qquad
J_Eh|_\Sigma=0,\qquad
\tfrac12\partial_nJ_Eh|_\Sigma=h.
\tag{3}
\]

All radial operations commute with the physical symmetry actions. The literal potential \(W=V+F\) is retained in its volume residual. After the unitary radial transformation, this residual is

\[
\begin{aligned}
f_Eh&=(H_{\Omega,D}-E)J_Eh,\\
r^{71/2}f_Eh
&=-\chi'\sum_\ell v_\ell'h_\ell
-\tfrac12\chi''\sum_\ell v_\ell h_\ell
+W(r,\omega)\chi\sum_\ell v_\ell h_\ell.
\end{aligned}
\tag{4}
\]

Thus neither the cutoff current nor the physical matrix multiplication is omitted. The derivative of
\(|v_\ell'|^2+(2E-a_\ell/r^2)|v_\ell|^2\)
is \(2a_\ell r^{-3}|v_\ell|^2\ge0\). Since the coefficient is at least \(2E/9\) on the collar, the endpoint data give
\(|v_\ell'|\le2\), \(|v_\ell|\le3\sqrt2/\sqrt E\).
With the physical radial measure and \(\|W\|\le29\), the common bounds are

\[
\boxed{\|J_Eh\|\le\frac3{\sqrt E}\|h\|,
\qquad \|f_Eh\|\le32\|h\|.}
\tag{5}
\]

These are estimates for the actual differential source (4).

## Exact opposite radial flux

For a field \(u=r^{-71/2}w\), define the integrated outward radial current by

\[
\mathfrak j_r(u)
=r^{71}\operatorname{Im}
\int_\Sigma\langle u,\partial_ru\rangle\,d\omega
=\operatorname{Im}\langle w,w'\rangle_{L^2(\Sigma)}.
\tag{6}
\]

The extra derivative of \(r^{-71/2}\) contributes only a real term. In (3), different degrees are orthogonal and each \(v_\ell\) and \(\chi\) is real. Therefore

\[
\boxed{\mathfrak j_r(J_Eh)=0
\quad\text{at every radius, for every complex physical }h.}
\tag{7}
\]

This is an integrated flux assertion; no vanishing of every pointwise tangential current is required.

The cancellation can be resolved into exact radial components. Put
\(\kappa_\ell=\sqrt{2E-a_\ell}\), and let \(w_{\ell,\pm}\) solve the same real equation (2), with data
\(w_{\ell,\pm}(1)=1\), \(w_{\ell,\pm}'(1)=\pm i\kappa_\ell\).
Then \(w_{\ell,-}=\overline{w_{\ell,+}}\), and uniqueness gives

\[
v_\ell=\frac{w_{\ell,+}-w_{\ell,-}}{i\kappa_\ell}.
\tag{8}
\]

The Wronskian current of \(w_{\ell,\pm}\) is the constant \(\pm\kappa_\ell\). Define the two local radial pieces of (3) using the two terms in (8). Their currents are exactly

\[
\boxed{
\mathfrak j_r(J_{E,+}h)
=\chi(r)^2\sum_\ell\frac{\|h_\ell\|^2}{\kappa_\ell},
\qquad
\mathfrak j_r(J_{E,-}h)
=-\chi(r)^2\sum_\ell\frac{\|h_\ell\|^2}{\kappa_\ell}.
}
\tag{9}
\]

The interference current vanishes in this conjugate radial basis. The cutoff changes these two currents by equal opposite amounts. Equivalently, the integrated continuity identity for each literal source is
\(\partial_r\mathfrak j_r=-2\operatorname{Im}\langle r^{71/2}u,r^{71/2}(H-E)u\rangle\);
the \(W\) term contributes zero imaginary pairing because it is Hermitian.

The pieces in (8)--(9) are exact free radial components used to describe this lift. They are not asserted to be outgoing solutions of the full matrix Hamiltonian or physical scattering channels. The full \(W\) remains in (4).

## Complete source and bounded response

Let \(\iota\) denote zero extension from the ball and put \(g_Eh=\iota J_Eh\). Its zero trace makes it a genuine global physical form vector, although its nonzero conormal prevents it from being a global operator-domain vector. Green's formula gives the exact form-dual source

\[
\boxed{
\mathcal F_Eh:=(H-E)g_Eh
=\iota f_Eh+\tau_\Sigma^*h.
}
\tag{10}
\]

The sign is positive for the outward interior conormal \(\partial_n/2\). Since \(J_Eh\) is Dirichlet, (5) also gives

\[
q_H[g_Eh]
=E\|J_Eh\|^2+\operatorname{Re}\langle J_Eh,f_Eh\rangle
\le\left(9+\frac{96}{\sqrt E}\right)\|h\|^2
\le10\|h\|^2.
\tag{11}
\]

For \(z=E+i\zeta\), \(\zeta>0\), the full physical response to the combined source is

\[
\begin{aligned}
\mathcal U_E(z)h
&=(H-z)^{-1}\mathcal F_Eh\\
&=g_Eh+i\zeta(H-z)^{-1}g_Eh
=(H-E)(H-E-i\zeta)^{-1}g_Eh.
\end{aligned}
\tag{12}
\]

The first line is interpreted through the form-dual inverse, while the last line is a bounded spectral multiplier applied to \(g_Eh\). Since
\(|(t-E)/(t-E-i\zeta)|\le1\) for real \(t\), the actual nonnegative physical Hamiltonian yields

\[
\boxed{
\|\mathcal U_E(E+i\zeta)h\|
\le\frac3{\sqrt E}\|h\|,
\qquad
q_H[\mathcal U_E(E+i\zeta)h]\le10\|h\|^2.
}
\tag{13}
\]

The entire physical exterior is present in (12)--(13). This uses its ordinary nonreal self-adjoint resolvent, without an exterior outgoing inverse, a spectral gap or a point-spectrum exclusion.

## Separate source cancellation

Equation (12) gives the exact separation

\[
(H-z)^{-1}\tau_\Sigma^*h
=\mathcal U_E(z)h-(H-z)^{-1}\iota f_Eh.
\tag{14}
\]

Thus the small complete response in (13) does not bound the separate volume response in (14).

More precisely, let \(\psi\) be any actual physical homogeneous test at energy \(E\) for which the compact Green pairing is defined. This includes an actual physical \(L^2\) eigenvector if one exists. Since \(g_Eh\) is compactly supported, (10) gives

\[
\boxed{
\langle\psi,\iota f_Eh\rangle
=-\langle\tau_\Sigma\psi,h\rangle.
}
\tag{15}
\]

The two sources have exactly opposite on-shell coefficients. If \(\psi\) is a normalized physical eigenvector at \(E\), their nonreal response coefficients are

\[
\begin{aligned}
\langle\psi,(H-E-i\zeta)^{-1}\tau_\Sigma^*h\rangle
&=\frac{i}{\zeta}\langle\tau_\Sigma\psi,h\rangle,\\
\langle\psi,(H-E-i\zeta)^{-1}\iota f_Eh\rangle
&=-\frac{i}{\zeta}\langle\tau_\Sigma\psi,h\rangle.
\end{aligned}
\tag{16}
\]

No eigenvector is asserted to exist. If an actual radiating generalized mode is separately supplied, its compact source pairings obey the same cancellation (15); the lift itself constructs no such mode.

The compact vector \(g_Eh\) is an exact real-energy solution for the combined source (10), and its flux is zero. Consequently conormal coverage by this lift cannot by itself select outgoing current or remove the volume mismatch. An estimate for that separate physical volume response remains necessary.
