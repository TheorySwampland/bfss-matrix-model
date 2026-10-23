# Global angular-square pressure comparison

For a single original supercharge, deleting its radial curvature term changes the normalized thermal pressure by at most \(C_I\log(e/s)/N^2\). The comparison is global in radius and uniform in positive squared masses \(0<s\le1\). It retains the full radial kinetic operator, scalar regulator, physical singlet space, and positive angular supercharge square.

The main form estimate is

\[
\boxed{
\left(1-\frac C{N^2}\right)H_{\rm ref}-C
\preceq H_s\preceq
\left(1+\frac C{N^2}\right)H_{\rm ref}+C,
\qquad
H_{\rm ref}=T_{\rm rad}+A_\alpha^2+sW.
}
\tag{1}
\]

The constants are independent of mass, rank, radius, and spinor index. The useful heat comparison uses sufficiently large \(N\), so that \(C/N^2<1\). Equation (1) does not assert trace-norm closeness of the two Gibbs states or permit differentiation of a pressure error without an additional argument.

The [entry](../ENTRY.md) was read in full. Inputs are the exact [polar supercharge identities](polar-supercharge-form.md), the [single-index angular curvature estimate](angular-reflection-entropy.md), and the actual logarithmic Gibbs-energy bound. The Markdown style skill is applied. The new deduction has not undergone independent review.

## Exact single-index form

Fix \(\alpha\), suppress that index, and write

\[
Q=cUp_r+A,\qquad A=A_{\rm kin}+L,\qquad
c=(2N)^{-1/2},\qquad
r=\sqrt{2N}\,y,
\]

\[
H_s=T_{\rm rad}+B_N(y)+sN^2y^2,
\qquad
B_N=A^2+V_{\rm rad},\qquad
V_{\rm rad}=-icUA',
\tag{2}
\]

where the prime in (2) is the \(r\) derivative. The Clifford relations give

\[
U^2=1,\qquad \{U,A\}=\{U,L\}=0,
\qquad L^2=V,
\qquad A'=\frac{-A+3L}{r}.
\]

Here \(V\) denotes the original nonnegative quartic multiplication potential, while \(\mathcal F\) denotes the original fermion potential. The angular kinetic term is

\[
K_{\rm ang}=T-T_{\rm rad}
=\frac1{4N^2y^2}
\left[-\Delta_{S^{n-1}}+\kappa_n\right],
\qquad
n=9(N^2-1),\quad
\kappa_n=\frac{(n-1)(n-3)}4.
\tag{3}
\]

In particular \(\kappa_n\ge156\) for \(N\ge2\).

The unaveraged second-square identity is

\[
\boxed{
A^2=A_{\rm kin}^2+V+\mathcal F+\frac{2ic}{r}UL.}
\tag{4}
\]

It follows from the physical identity \(Q_\alpha^2=H_0\), the kinetic polar identity, and \(L_\alpha^2=V\), all of which hold for each spinor index. No spinor average is needed in this step.

## Centrifugal control at the origin

For a normalized physical angular vector at a fixed radius, put \(a_{\rm kin}=\langle A_{\rm kin}^2\rangle\). The kinetic identity gives

\[
\langle K_{\rm ang}\rangle
\le a_{\rm kin}+\frac c r\sqrt{a_{\rm kin}}
\le\frac32a_{\rm kin}+\frac{c^2}{2r^2}.
\tag{5}
\]

The multiplication part of (4) satisfies

\[
\langle V\rangle-\frac{2c}{r}\sqrt{\langle V\rangle}
\ge-\frac{c^2}{r^2},
\qquad
\|\mathcal F\|\le f_Nr,
\quad f_N=\sqrt{32N(N^2-1)}.
\]

Hence (4)–(5) imply

\[
A^2\succeq\frac23K_{\rm ang}
-\frac{4c^2}{3r^2}-f_Nr
\succeq\frac13K_{\rm ang}-f_Nr.
\tag{6}
\]

The last inequality uses the actual centrifugal lower bound in (3). Since \(f_Nr\le8N^2y\), equation (6) implies, with a numerical \(c_0>0\),

\[
\boxed{A^2\succeq c_0\frac{N^2}{y^2}-8N^2y.}
\tag{7}
\]

For example \(c_0=13/16\) is valid: it is the minimum of \(\kappa_n/(12N^4)\) over \(N\ge2\), attained at \(N=2\).

In particular, on the region \(0<y\le1\),

\[
\boxed{
\frac1{y^2}\preceq C\left(\frac{A^2}{N^2}+1\right).}
\tag{8}
\]

This is an angular form inequality at each radius. Radial multiplication commutes with \(A\). It supplies precisely the missing control of the apparently singular curvature estimate near the origin.

## Global curvature bound

The single-index polar estimate states that, for a normalized angular vector,

\[
|\langle V_{\rm rad}\rangle|
\le\frac{C_1}{Ny}\sqrt{\langle A^2\rangle}
+C_2 y^{-1/2}+\frac{C_3}{N^2y^2}.
\tag{9}
\]

The numerical constants may be taken from the graph estimate in the cited angular reflection note. Only their rank independence is used here.

Apply scalar Young inequality to the first term, with coefficient \(N^{-2}\) in front of \(\langle A^2\rangle\). This gives

\[
|\langle V_{\rm rad}\rangle|
\le\frac C{N^2}\langle A^2\rangle
+\frac C{y^2}+Cy^{-1/2}.
\tag{10}
\]

For \(y\ge1\), the last two terms are bounded constants. For \(0<y\le1\), use \(y^{-1/2}\le y^{-2}\) and (8). Therefore

\[
\boxed{
-\frac C{N^2}A^2-C
\preceq V_{\rm rad}\preceq
\frac C{N^2}A^2+C,\qquad y>0.}
\tag{11}
\]

This argument uses Young inequality before invoking the centrifugal form bound. It does not replace \(\sqrt{\langle A^2\rangle}\) by \(\langle\sqrt{A^2}\rangle\).

Integrating (11) over the radial variable proves the global form comparison. Since \(A^2\preceq H_{\rm ref}\), it gives (1). The common physical form core away from the origin suffices initially; the centrifugal estimate controls its origin limit. For sufficiently large rank the two forms have equivalent domains, and positive mass gives compact resolvent to both realizations.

The reference has the exact physical symmetry

\[
[H_{\rm ref},U]=0.
\tag{12}
\]

The interacting angular square \(A^2\) is retained; (12) is not a statement that its ordinary heat trace is a supertrace or has a known Cartan-sized counting exponent.

## Same-temperature pressure error

Let

\[
Z(\beta,s)=\operatorname{Tr}_{\rm phys}e^{-\beta H_s},
\qquad
Z_{\rm ref}(\beta,s)=\operatorname{Tr}_{\rm phys}e^{-\beta H_{\rm ref}},
\qquad \eta_N=\frac C{N^2}<\frac12.
\]

Min–max and (1) give the convenient comparison in terms of the original heat trace:

\[
\boxed{
e^{-\beta C/(1-\eta_N)}
Z\left(\frac\beta{1-\eta_N},s\right)
\le Z_{\rm ref}(\beta,s)
\le
e^{\beta C/(1+\eta_N)}
Z\left(\frac\beta{1+\eta_N},s\right).}
\tag{13}
\]

The original mean energy obeys

\[
\frac{\langle H_s\rangle_{\gamma,s}}{N^2}
\le C_I\ell(s),\qquad \ell(s)=\log(e/s),
\]

uniformly for \(\gamma\) in a fixed positive interval containing all inverse temperatures in (13). Thus

\[
\left|\log Z\left(\frac\beta{1\pm\eta_N},s\right)
-\log Z(\beta,s)\right|
\le C_I N^2\eta_N\ell(s)
\le C_I\ell(s).
\tag{14}
\]

Combining (13)–(14) proves

\[
\boxed{
\sup_{\beta\in I}
\left|\frac1{N^2}\log Z_{\rm ref}(\beta,s)
-\frac1{N^2}\log Z(\beta,s)\right|
\le\frac{C_I\ell(s)}{N^2},
\qquad0<s\le1.}
\tag{15}
\]

The estimate uses the actual ordinary singlet trace and the existing actual energy bound. No angular Gibbs approximation or interval current identity is involved.

The reference mean energy and every fixed positive normalized energy moment consequently obey the same logarithmic hierarchy. Indeed, use a finite inverse-temperature secant to bound \(\langle H_{\rm ref}\rangle/N^2\) by the corresponding difference of its pressures, insert (15), and then apply the same positive spectral-tail argument used for the original energy hierarchy.

## Ordered consequence

At every fixed positive mass, the two normalized pressures have identical rank accumulation limits, uniformly on compact positive inverse-temperature intervals. A full-sequence pressure limit exists for one family if and only if it exists for the other, and the limits agree. Their normalized two-temperature logarithmic ratios likewise differ by at most \(C_I\ell(s)/N^2\).

The reference therefore preserves the original prescribed first rank limit at the pressure level. Taking the mass limit after that rank limit preserves the equality wherever the pressure or temperature-ratio limits are defined.

Equation (15) does not give a mass-integrable bound on the finite-rank derivative of the pressure error. Nor does it identify ordinary current expectations, claim Gibbs trace-norm closeness, establish the existence of the planar limit, or evaluate the low-temperature coefficient. The remaining infrared problem is the ordinary thermodynamics of the retained positive angular square, including its singular commuting strata and physical gauge constraint.
