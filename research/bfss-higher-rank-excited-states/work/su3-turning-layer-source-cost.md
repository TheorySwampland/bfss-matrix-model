# SU(3) turning layer source cost

Date: 2026-10-25. Batch: 098. An actual compact Cauchy lift in a boundary turning layer has bulk norm \(O_b(E^{-1/2})\), but its physical volume residual has matching upper and lower bounds of order \(E^{1/6}\). The lower bound includes the full matrix potential. It concerns this constructed lift, not every possible lifting procedure. The resulting direct pure-boundary-source estimate retains an \(E^{1/6}/\zeta\) bulk loss and supplies no new inverse gain on the turning strip.

The research [entry](../ENTRY.md) was read fully. The physical unit-ball operator and coefficient bounds are those of [core residue](su3-retained-core-residue.md). The radial transformation and literal boundary/volume source splitting are those used in [Cauchy source flux](su3-cauchy-source-flux.md). The new step here is the shrinking-layer scale and a matching lower bound on its actual volume source. No frame or outgoing-flux construction is repeated. These deductions await independent review.

## Actual turning strip

Fix \(b\ge0\), and let the physical boundary section \(h\) be supported in full spherical degrees satisfying

\[
|(\ell+35)^2-2E|\le bE^{2/3},
\qquad
E\ge\max\{64,(1+b)^3\}.
\tag{1}
\]

The statement is vacuous if this finite physical degree range is empty. Set

\[
c_b=\frac1{16\sqrt{1+b}},
\qquad
\delta=c_bE^{-1/3}\le\frac1{64},
\qquad
a_\ell=(\ell+35)^2-\tfrac14.
\tag{2}
\]

On \(1-\delta\le r\le1\), use the same physical radial transformation \(u=r^{-71/2}v\). Let \(v_\ell\) solve the exact free radial equation

\[
v_\ell''+\left(2E-\frac{a_\ell}{r^2}\right)v_\ell=0,
\qquad
v_\ell(1)=0,\qquad v_\ell'(1)=2.
\tag{3}
\]

Here the radial coefficient may change sign; no oscillatory energy monotonicity is used.

## Uniform scaled construction

Put \(s=(1-r)/\delta\) and \(v_\ell(r)=\delta w_\ell(s)\). The scaled equation has coefficient

\[
q_\ell(s)=\delta^2\left(2E-\frac{a_\ell}{(1-\delta s)^2}\right),
\qquad
|q_\ell(s)|
\le bc_b^2+\tfrac14c_b^2E^{-2/3}+12c_b^3
\le\frac1{128}.
\tag{4}
\]

Indeed, \(a_\ell\le3E\), and \((1-\delta s)^{-2}-1\le4\delta\). The initial data are \(w_\ell(0)=0\), \(w_\ell'(0)=-2\). Its Volterra equation
\(w_\ell(s)=-2s-\int_0^s(s-t)q_\ell(t)w_\ell(t)\,dt\)
therefore gives \(\|w_\ell\|_\infty\le3\) and \(\|w_\ell'\|_\infty\le3\), uniformly in the entire degree strip.

Choose a real smooth cutoff \(\chi_\delta\), zero for \(r\le1-\delta\), one for \(r\ge1-\delta/2\), with
\(|\chi_\delta'|\le6/\delta\), \(|\chi_\delta''|\le48/\delta^2\).
Define

\[
J_{E,b}h
=r^{-71/2}\chi_\delta(r)\sum_\ell v_\ell(r)h_\ell,
\qquad
J_{E,b}h|_\Sigma=0,
\qquad
\tfrac12\partial_nJ_{E,b}h|_\Sigma=h.
\tag{5}
\]

The cutoff is flat at its inner end, so this is an actual physical Dirichlet operator-domain vector on the ball. Radial operations commute with the gauge action and retain every Clifford component.

For \(W=V+F\), the full physical residual is

\[
\begin{aligned}
f_{E,b}h&=(H_{\Omega,D}-E)J_{E,b}h,\\
r^{71/2}f_{E,b}h
&=-\chi_\delta'\sum_\ell v_\ell'h_\ell
-\tfrac12\chi_\delta''\sum_\ell v_\ell h_\ell
+W\chi_\delta\sum_\ell v_\ell h_\ell.
\end{aligned}
\tag{6}
\]

On this collar, \(\|W\|\le29\). The bounds \(|v_\ell|\le3\delta\), \(|v_\ell'|\le3\), orthogonality of spherical degrees and the exact transformed measure \(dr\) give

\[
\boxed{
\|J_{E,b}h\|\le3\delta^{3/2}\|h\|,
\qquad
\|f_{E,b}h\|
\le\left(90\delta^{-1/2}+87\delta^{3/2}\right)\|h\|
\le128\delta^{-1/2}\|h\|.
}
\tag{7}
\]

The constants do not grow with the number of degrees, their multiplicity or the size of the Clifford carrier.

## Matching lower bound with the physical potential

For each admitted degree, let \(p_\ell\) solve the same exact free radial equation (3), now with
\(p_\ell(1)=1\), \(p_\ell'(1)=0\). Its scaled Volterra equation and (4) give \(|p_\ell|\le2\). The physical collar test

\[
P_h(r\omega)
=r^{-71/2}\sum_\ell p_\ell(r)h_\ell(\omega)
\quad(1-\delta<r<1)
\qquad\text{satisfies}\qquad
\|P_h\|\le2\sqrt\delta\,\|h\|.
\tag{8}
\]

This is a collar test, not a globally imposed exterior solution. Both \(J_{E,b}h\) and its radial derivative vanish at the inner collar boundary. Green's identity at the outer boundary therefore gives the exact pairing

\[
\langle P_h,f_{E,b}h\rangle
=-\|h\|^2+\langle P_h,WJ_{E,b}h\rangle.
\tag{9}
\]

The full matrix term is controlled, not dropped:

\[
|\langle P_h,WJ_{E,b}h\rangle|
\le174\delta^2\|h\|^2
\le\tfrac14\|h\|^2.
\tag{10}
\]

Consequently Cauchy--Schwarz in the actual collar Hilbert space proves

\[
\boxed{
\frac38\,\delta^{-1/2}\|h\|
\le\|f_{E,b}h\|
\le128\,\delta^{-1/2}\|h\|.
}
\tag{11}
\]

Equivalently, its source norm is between
\((3/8)c_b^{-1/2}E^{1/6}\|h\|\) and
\(128c_b^{-1/2}E^{1/6}\|h\|\).
Thus the positive source power is not an artifact of a loose cutoff estimate for this lift. Equation (11) is not a lower bound for the resolvent applied to that source, and does not exclude cancellation after a different physical construction.

## Consequence for the pure boundary source

Let \(g_{E,b}=\iota J_{E,b}\) be zero extension and \(\iota f_{E,b}\) the literal volume source. The physical source identity remains
\((H-E)g_{E,b}=\iota f_{E,b}+\tau_\Sigma^*h\).
The nonnegative physical form obeys
\(q_H[g_{E,b}h]\le(9c_b^3+384\delta)\|h\|^2\le7\|h\|^2\).
At \(z=E+i\zeta\), \(0<\zeta\le1\), the exact source separation and the real-energy spectral contraction give the completed physical estimate

\[
\boxed{
\|(H-E-i\zeta)^{-1}\tau_\Sigma^*h\|
\le
3c_b^{3/2}E^{-1/2}\|h\|
+\frac{128c_b^{-1/2}E^{1/6}}{\zeta}\|h\|.
}
\tag{12}
\]

The resolvent here is the full physical resolvent, and the boundary force is interpreted in the physical form dual. Every exterior point and continuous branch remains. The first term comes from the response to the combined source; the second is the unchanged actual volume-source reinjection. No lower bound on that reinjection, real-axis outgoing inverse, or completed boundary Schur inverse is inferred.

The constructed turning-layer lift therefore supplies precise polynomial control, but no useful small volume mismatch: its \(E^{1/6}\) residual cost is sharp within this construction. Resolving the remaining strip requires information about the separate volume response or another construction that changes that source.
