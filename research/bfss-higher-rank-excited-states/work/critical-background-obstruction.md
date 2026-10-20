# Critical background obstruction

Date: 2026-10-20. Batch: 067. Status: a universal lower bound for the actual physical critical resolvent constant at, and asymptotically near, every positive rank-two child opening. It rules out a threshold-uniform background certificate for the retained rational trial. It does not locate a child opening near that trial's numerical center, and therefore does not rule out its single-center certificate.

The unit [ENTRY](../ENTRY.md) was read fully. Inputs are the actual proper finite column and its weighted source estimate in [fixed type ladder](point-penalty-fixed-type-ladder.md), the leading moment normalization in [leading crossover](point-penalty-leading-crossover.md), and the parent-overlap estimate in [subcritical trial](point-penalty-subcritical-trial.md). No previous numerical search or independent audit was rerun.

## Physical test at an opening

Let \(\tau>0\) be an actual eigenvalue of the rank-two child. Fix a nonzero opening fiber, including the relative fermions, and the canonical relative coordinate \(y\in\mathbb R^9\), so that

$$
T=-\tfrac12\Delta_y,\qquad
W=I+X,\qquad
HW-W(\tau+T)=B.
\tag{1}
$$

Here \(W\) is the actual proper physical column, not a free comparison Hamiltonian. Its finite-order local bounds are \(X=O(r^{-3/2})\) and \(B=O(r^{-3})\), with \(r=\langle y\rangle\), and \(\rho/r\to1\) in its leading opening. The fixed collar has a bounded local differential realization.

Let \(P\) be any fixed finite sum of actual positive-energy point projections with \(\rho P\) bounded, and put \(Q=1-P\). It can be the whole point band used in a background estimate. For \(f\in C_c^\infty(\mathbb R^9\setminus\{0\})\) in the opening fiber, set

$$
f_R(y)=R^{-9/2}f(y/R),\qquad
v_R=Wf_R,\qquad u_R=Qv_R.
\tag{2}
$$

At a fixed profile, the proper-column estimates give

$$
\begin{aligned}
\|v_R\|&\longrightarrow\|f\|,\\
R\|\rho^{-1}v_R\|&\longrightarrow\||y|^{-1}f\|,\\
R\|\rho(H-\tau-i\epsilon R^{-2})v_R\|
&\longrightarrow\||y|(T-i\epsilon)f\|,\\
R^2\|(H-\tau)v_R\|&\longrightarrow\|Tf\|.
\end{aligned}
\tag{3}
$$

For example, the weighted source error satisfies
\(\|\rho Bf_R\|=O_f(R^{-2})\), whereas the weighted leading source in the third line is of order \(R^{-1}\). The unweighted source error is \(O_f(R^{-3})\). All finitely many derivative terms have the same or better order.

Removing the actual point band does not change the weighted leading limits. Indeed the column has output in \(\rho\ge c_fR\). If \(\psi_1,\ldots,\psi_d\) is an orthonormal basis of the finite point band, then

$$
\|Pv_R\|
\le
\left(\sum_{j=1}^d
\|\mathbf1_{\{\rho\ge c_fR\}}\rho\psi_j\|^2\right)^{1/2}
\|\rho^{-1}v_R\|
=o_f(R^{-1}).
\tag{4}
$$

The point-band energies are bounded and \(\rho P\) is bounded, so the weighted source correction
\(\rho(H-\tau-i\epsilon R^{-2})Pv_R\) is also \(o_f(R^{-1})\). Thus the second and third lines of (3) remain valid with \(u_R\). Moreover \(Q\) reduces \(H\), so the fourth line provides the upper bound
\(\limsup R^2\|(H-\tau)u_R\|\le\|Tf\|\). No assumed absence of a parent is used.

Suppose the actual reduced resolvent satisfies

$$
\sup_{0<\mu\le\mu_0}
\|\rho^{-1}Q(H-\tau-i\mu)^{-1}Q\rho^{-1}\|
\le K_Q(\tau),
\qquad \mu_0>0.
\tag{5}
$$

Apply (5) to the exact physical source
\(\rho(H-\tau-i\epsilon R^{-2})u_R\). Taking \(R\to\infty\), and then \(\epsilon\downarrow0\), proves

$$
K_Q(\tau)\ge
\sup_{0\ne f\in C_c^\infty(\mathbb R^9\setminus\{0\})}
\frac{\||y|^{-1}f\|}{\||y|Tf\|}.
\tag{6}
$$

The order of limits is useful: every test of the physical resolvent uses a strictly positive imaginary part, and no real-axis inverse is presumed.

## Sharp comparison constant

For the radial channel in dimension \(d\), write

$$
f(r,\Omega)=r^{-(d-2)/2}h(\log r)Y_0(\Omega),
\qquad \|Y_0\|_{L^2(S^{d-1})}=1.
\tag{7}
$$

Changing variable to \(t=\log r\) gives the exact identities

$$
\||y|^{-1}f\|=\|h\|_{L^2(\mathbb R)},\qquad
\||y|Tf\|
=\tfrac12\|(-\partial_t^2+(d-2)^2/4)h\|_{L^2(\mathbb R)}.
\tag{8}
$$

The quotient is at most \(8/(d-2)^2\). If
\(h_L(t)=L^{-1/2}h(t/L)\) for a fixed nonzero smooth compactly supported \(h\), then \(\|h_L''\|/\|h_L\|=O(L^{-2})\), and the quotient tends to that value. Each fixed \(L\) still gives an admissible annular test in (6).

Consequently the physical rank-three constant obeys

$$
\boxed{K_Q(\tau)\ge\frac8{49}.}
\tag{9}
$$

The constant is sharp for the corresponding homogeneous free weighted Newton inverse. Equation (9) is a lower bound for the full interacting physical constant, not a claim that the latter equals its free value.

In an admitted fixed ordinary Spin(9) type, let \(\ell_{\min}\) be the smallest scalar spherical-harmonic degree occurring in that opening fiber and type. Replacing the constant harmonic in (7) by an allowed degree-\(\ell\) harmonic replaces \((d-2)^2/4\) by \((\ell+(d-2)/2)^2\). Therefore

$$
\boxed{
K_Q^{\,\lambda}(\tau)\ge
\frac8{(2\ell_{\min}+7)^2}.}
\tag{10}
$$

The full physical opening allows a constant relative angular function, giving (9). Equation (10) requires an actual admitted angular component; it cannot be assigned to an unrelated ordinary type.

The same lower bound persists asymptotically near the opening. Let \(e_n\to\tau\), with the same finite point band \(P\) removed, and let \(K_Q(e_n)\) bound the reduced resolvent on any nonempty vertical interval \(0<\mu\le\mu_{0,n}\). Choose \(R_n\to\infty\) with \(|e_n-\tau|R_n^2\to0\), and choose \(\mu_n\le\mu_{0,n}\) with \(\mu_nR_n^2\to0\). The additional source term is negligible in (3), so

$$
\boxed{\liminf_{n\to\infty}K_Q(e_n)\ge\frac8{49}.}
\tag{11}
$$

The fixed-type version has the right side of (10). No rate or explicit neighborhood size follows without numerical bounds for the physical column and point-band tails.

## Consequence for a parent certificate

The preceding trial note used the sufficient background constant

$$
C_Q(e)=\max\{2K_Q(e),\mu_0^{-1}\}.
\tag{12}
$$

At an opening, or for a single constant uniform in the real energy over a window containing an opening, (9) forces

$$
\boxed{C_Q\ge\frac{16}{49}\simeq0.3265306.}
\tag{13}
$$

This is incompatible with the independently required value
\(C_I<0.01333877145\) for the [rational twelve-vector trial](yukawa-angular-trial.md). Its residual-moment product is approximately \(74.96942305\), so (13) makes the left side of the proposed strict certificate at least \(24.47\). That retained center is the trial's exact energy expectation; recentering the same vector at any different opening only increases its residual.

There is a lower bound even if one proves the interpolation inequality directly, without passing through (12). Suppose

$$
\|\rho^{-1}w\|^2
\le C\|(H-\tau)w\|\|w\|,
\qquad w\in QD(H).
\tag{14}
$$

For the normalized radial Gaussian in dimension \(d\),
\(f(y)\propto e^{-|y|^2/2}\),

$$
\||y|^{-1}f\|^2=\frac2{d-2},\qquad
\|Tf\|=\frac{\sqrt{d(d+2)}}4.
\tag{15}
$$

Approximate this Gaussian in the three norms of (15) by smooth annular profiles and use (3)--(4) in (14). This gives

$$
\boxed{
C\ge\frac8{7\sqrt{99}}\simeq0.1148615
\quad(d=9).}
\tag{16}
$$

Thus bypassing the particular conversion (12) does not make the current full-space threshold certificate feasible. In a degree-\(\ell\) angular channel, the Gaussian \(r^\ell e^{-r^2/2}Y_\ell\) gives

$$
C\ge
\frac8{(2\ell+7)\sqrt{(2\ell+9)(2\ell+11)}}.
\tag{17}
$$

For the present numerical requirement, the resolvent-based obstruction (10), (12) excludes \(\ell_{\min}\le13\), and the direct interpolation obstruction (17) already excludes \(\ell_{\min}\le8\). Neither inequality determines which child angular components occur at the trial's numerical center.

These restrictions concern the real-energy center at a known opening, or a background bound genuinely uniform in the real parameter through that opening. Merely removing all point atoms in an interval does not make a bound at one different center uniform on that interval. No actual child opening near \(86.67446904\) has been identified here. The single-center certificate for that energy remains unresolved.

## Quantitative finite-radius version

A finite-radius lower bound can be stated using explicit physical budgets. Let \(P=P_I\), where \(I\subset[e-w,e+w]\), and suppose

$$
M_1=\|\rho P\|<\infty,\qquad
M_2=\|\rho^2P\|<\infty.
\tag{18}
$$

For any actual test \(v\) for which the displayed norms exist, put
\(a=\|\rho^{-1}v\|\),
\(b=\|\rho(H-e-i\mu)v\|\), and
\(d=\|\rho^{-2}v\|\).
The estimates
\(\|Pv\|\le M_2d\) and
\(\|\rho(H-e-i\mu)Pv\|\le M_1\sqrt{w^2+\mu^2}\,M_2d\)
give

$$
\boxed{
\|\rho^{-1}Q(H-e-i\mu)^{-1}Q\rho^{-1}\|
\ge
\frac{(a-M_2d)_+}
{b+M_1M_2\sqrt{w^2+\mu^2}\,d}.}
\tag{19}
$$

Choosing \(v=Wf_R\) retains the physical return and all parent subtraction. Certified column bounds and certified \(M_1,M_2\) would turn (19) into a numerical exclusion neighborhood for a proposed small background constant. Those budgets are not evaluated here. The universal limit (9) is already unconditional at every actual opening under the accepted physical endpoint theorem.
