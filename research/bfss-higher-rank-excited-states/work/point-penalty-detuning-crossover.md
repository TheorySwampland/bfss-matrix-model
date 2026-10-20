# Point penalty detuning crossover

Date: 2026-10-20. Batch: 058. Status: a uniform detuning theorem for any actual rank-three parent band, an exact free threshold crossover, and a normalized physical opening upper limit. None proves that a parent eigenspace is nonzero. New deductions await independent review.

The unit [ENTRY](../ENTRY.md) was read fully. Inputs are the unrestricted [critical threshold bound](su3-positive-threshold-endpoint.md), [penalty block decomposition](point-penalty-continuum-scale.md#quantitative-parent-level-splitting), [strict-current nonthreshold scale](point-penalty-nonthreshold-scale.md), and [finite physical opening column](opening-threshold-fast-dressing.md#smooth-opening-gain-beyond-five-halves). No accepted calculation or certificate is rerun.

## Parent detuning

Let \(H=H_3\), \(\rho=\langle X\rangle\), and fix \(e_0>0\). Write

$$
P=\mathbf1_{\{e_0\}}(H),\qquad Q=1-P,\qquad d=\operatorname{rank}P,
$$

and let \(\lambda_j(\delta,e)\) be the ordered eigenvalues of the form

$$
\mathfrak a_{\delta,e}[u]
=\|(H-e)u\|^2+\delta\|\rho u\|^2.
\tag{1}
$$

Choose a fixed neighborhood of \(e_0\) with no other parent point energy. The established finite total point multiplicity on compact positive windows permits this choice. The case \(d=0\) is included.

There are \(K>0\), \(\kappa_0>0\) and an exponent

$$
\nu=
\begin{cases}
2/3,&\text{at a positive child threshold},\\
1/2,&\text{on a neighborhood avoiding child thresholds},
\end{cases}
\tag{2}
$$

such that the restriction of (1) to \(Q\mathcal H\), denoted \(T_{\delta,\kappa}\) at \(e=e_0+\kappa\), satisfies

$$
T_{\delta,\kappa}\ge K\delta^\nu,
\qquad |\kappa|\le\kappa_0.
\tag{3}
$$

At a threshold, this is the residual-moment consequence of the critical reduced LAP, whose constant is uniform throughout a neighborhood with precisely \(P\) removed. At a nonthreshold point, shrink the strict reduced-current spectral plateau and apply its residual-position uncertainty inequality uniformly for centers in its smaller interior. The coefficient controlling the current by \(\rho\) stays fixed. This does not use the pointwise theorem with the different projection \(P_{e_0+\kappa}\).

The rank-three moment theorem gives \(\rho^2P\) bounded. Put

$$
M=P\rho^2P|_{P\mathcal H},\qquad B=Q\rho^2P.
$$

The complete auxiliary form has the exact bounded off-diagonal decomposition

$$
A_{\delta,e_0+\kappa}
=
\begin{pmatrix}
\kappa^2 I+\delta M&\delta B^*\\
\delta B&T_{\delta,\kappa}
\end{pmatrix}.
\tag{4}
$$

Fix \(0<b<\sqrt{K/4}\). For all sufficiently small \(\delta\), uniformly on

$$
|\kappa|\le b\delta^{\nu/2},
\tag{5}
$$

the first \(d\) levels obey

$$
\boxed{
\lambda_j(\delta,e_0+\kappa)
=\kappa^2+\delta\mu_j+O(\delta^{2-\nu}),
\qquad 1\le j\le d,
}
\tag{6}
$$

where \(\mu_j\) are the eigenvalues of \(M\). Their joint projection satisfies

$$
\boxed{\|\Pi_{\delta,\kappa}-P\|\le C\delta^{1-\nu}.}
\tag{7}
$$

All remaining levels are at least \(K\delta^\nu\).

Indeed the trial space \(P\mathcal H\) places its \(d\) levels below \(K\delta^\nu/2\). The codimension argument using (3) places the next level above \(K\delta^\nu\). For any low eigenvector \(x+y\), its second row gives

$$
y=-\delta(T_{\delta,\kappa}-\lambda)^{-1}Bx,
\qquad
\|y\|\le C\delta^{1-\nu}\|x\|.
\tag{8}
$$

The first row is the finite-dimensional Schur equation

$$
\left[
\kappa^2 I+\delta M
-\delta^2B^*(T_{\delta,\kappa}-\lambda)^{-1}B
\right]x=\lambda x.
\tag{9}
$$

Its correction has norm at most \(C\delta^{2-\nu}\). The min-max or monotone Schur count gives (6), including coincident moment eigenvalues. Equation (8), equality of dimensions and the elementary graph-subspace estimate give (7).

Thus a threshold parent band remains separated in a detuning window of order \(\delta^{1/3}\), with error \(O(\delta^{4/3})\). A nonthreshold parent band remains separated in a window of order \(\delta^{1/4}\), with error \(O(\delta^{3/2})\). These are separation windows, not the energy resolution needed to see a linear penalty level.

## Energy resolution

For a true linear branch, its detuning cost in (6) must be no larger than order \(\delta\). Hence its energy grid must resolve order \(\sqrt\delta\). More precisely, for fixed \(c\in\mathbb R\),

$$
\frac{\lambda_j(\delta,e_0+c\sqrt\delta)}{\delta}
=c^2+\mu_j+O(\delta^{1-\nu}).
\tag{10}
$$

A nearest grid point with spacing \(\Delta e\) has detuning at most \(\Delta e/2\), so this contribution is at most \((\Delta e)^2/(4\delta)\). Spacing \(O(\sqrt\delta)\) preserves bounded linear quotients; spacing \(o(\sqrt\delta)\) recovers the actual moment eigenvalues.

In contrast, a moving center can satisfy (5) while
\(\sqrt\delta\ll|\kappa|\ll\delta^{\nu/2}\). Its isolated parent-derived branch then has leading size \(\kappa^2\), not \(\delta\). Failure to see a linear quotient at that moving center would not exclude the nearby parent state. This observation concerns an existing hypothetical parent band and does not identify its center.

## Exact free crossover

Consider the complete nine-dimensional free-center operator

$$
F_{\delta,\kappa}
=(-\Delta_x/2-\kappa)^2+\delta|x|^2,
\qquad \delta>0,\quad\kappa\ge0,
\tag{11}
$$

defined by its closed nonnegative form. Fourier transformation and
\(p=\delta^{1/6}q\) give the exact unitary scaling

$$
F_{\delta,\kappa}\simeq\delta^{2/3}\mathcal Q_a,
\qquad
\mathcal Q_a=-\Delta_q+(|q|^2/2-a)^2,
\qquad a=\kappa\delta^{-1/3}.
\tag{12}
$$

Write \(\nu_j(a)\) for the compact-resolvent eigenvalues of \(\mathcal Q_a\), counting all angular multiplicities. For every fixed \(j\),

$$
\boxed{
\frac{1+\sqrt a}{2\sqrt2}\le\nu_j(a)
\le C_j(1+\sqrt a),\qquad a\ge0.
}
\tag{13}
$$

Consequently the full free model has the sharp uniform scale

$$
c\bigl(\delta^{2/3}+\sqrt{\kappa\delta}\bigr)
\le\lambda_j(F_{\delta,\kappa})
\le C_j\bigl(\delta^{2/3}+\sqrt{\kappa\delta}\bigr).
\tag{14}
$$

Replacing \(|x|^2\) by \(\langle x\rangle^2\) adds precisely \(\delta\) to every level.

For the lower bound, the radial half-line operator in spherical degree \(\ell\) is

$$
-\partial_r^2+
\frac{(\ell+3)(\ell+4)}{r^2}
+(r^2/2-a)^2.
\tag{15}
$$

The \(12/r^2\) term at \(\ell=0\) is retained. If \(a\ge1\), put \(r_0=\sqrt{2a}\). On \(r\ge0\),

$$
(r^2/2-a)^2
=\frac{(r-r_0)^2(r+r_0)^2}{4}
\ge\frac a2(r-r_0)^2.
$$

Zero extension of the radial Dirichlet form to the line and the harmonic-oscillator inequality give a lower bound \(\sqrt{a/2}\). The centrifugal term is nonnegative.

If \(0\le a\le1\), then

$$
(r^2/2-a)^2\ge r^4/8-a^2,
\qquad r^4/8\ge r^2-2.
$$

The nine-dimensional oscillator \(-\Delta+r^2\) has lower bound nine, directly by summing its nine one-dimensional square factorizations. Thus \(\mathcal Q_a\ge7-a^2\ge6\). Combining the two regimes proves the explicit lower constant in (13).

For the upper bound when \(a\ge1\), select any fixed \(j\)-dimensional smooth trial space on \((-1,1)\), shift it to \(r_0\), and give it width \(w=\tfrac12a^{-1/4}\). Its support lies away from zero. In (15), the derivative cost is \(O_j(w^{-2})=O_j(\sqrt a)\), the quartic well cost is \(O(r_0^2w^2+w^4)=O(\sqrt a)\), and the centrifugal cost is \(O(a^{-1})\). Multiplication by \(r^{-4}\) and a normalized constant spherical harmonic gives the genuine nine-dimensional radial trial space. For \(0\le a\le1\), any fixed smooth radial trial space in \(1<r<2\) has uniformly bounded form. Min-max proves the upper bound.

## Angular splitting in the free model

The leading constant and the first angular correction can also be identified. For fixed \(\ell\), let \(\nu_{\ell,0}(a)\) be the lowest radial level in (15), and set \(c_\ell=(\ell+3)(\ell+4)\). As \(a\to\infty\),

$$
\boxed{
\nu_{\ell,0}(a)
=\sqrt{2a}+\frac{c_\ell-1/2}{2a}
+O_\ell(a^{-5/2}).
}
\tag{16}
$$

Here is a finite construction of the expansion. Put
\(R=\sqrt{2a}\), \(r=R+R^{-1/2}y\), and
\(\epsilon=R^{-3/2}\). After division by \(R\), the radial operator is

$$
-\partial_y^2+y^2+\epsilon y^3
+\epsilon^2\left(\frac{y^4}{4}
+\frac{c_\ell}{(1+\epsilon y)^2}\right),
\qquad y>-\epsilon^{-1}.
\tag{17}
$$

For the normalized oscillator ground state \(\phi_0\),
\(\langle y^4\rangle=3/4\), and

$$
y^3\phi_0
=\frac{3}{2\sqrt2}\phi_1+\frac{\sqrt3}{2}\phi_3.
$$

The second-order energy coefficient is therefore

$$
c_\ell+\frac3{16}
-\frac{9/8}{2}-\frac{3/4}{6}
=c_\ell-\frac12.
\tag{18}
$$

Polynomial times Gaussian corrections through order three solve the successive oscillator equations on \(\phi_0^\perp\). Their denominators are the fixed gaps \(2n\). The first and third energy coefficients vanish by reflection parity. Cutting the corrected vector to \(|\epsilon y|<1/2\) changes it by an exponentially small amount. Taylor expansion of the displayed centrifugal factor then gives residual \(O_\ell(\epsilon^4)\) for the energy \(1+(c_\ell-1/2)\epsilon^2\).

This approximate level is the ground level. On the entire half-line, the potential in (17) is at least \(y^2/4\), and its centrifugal term is positive. The second eigenvalue is therefore at least \(3/2\), by zero extension and min-max for \(-\partial_y^2+y^2/4\). The constructed level is near one. The spectral-distance estimate identifies it uniquely below \(3/2\), with error \(O_\ell(\epsilon^4)\). Multiplying back by \(R\) proves (16).

The ground radial level increases with \(\ell\), by the positive centrifugal comparison. Every radial excited level is at least \(3R/2\), while any fixed finite collection of angular ground levels is \(R+O(R^{-2})\). Thus for each fixed ordered index, (16) uses successive angular ground levels, with spherical multiplicities

$$
m_\ell=\binom{\ell+8}{8}-\binom{\ell+6}{8}.
\tag{19}
$$

The first multiplicities are one, nine and forty-four. In particular the first free level has correction \(23/(4a)\). At fixed \(\kappa>0\), the model with \(\delta\langle x\rangle^2\) has

$$
\lambda_{\ell,0}
=\sqrt{2\kappa\delta}
+\delta\left(1+\frac{c_\ell-1/2}{2\kappa}\right)
+O_\ell(\delta^{3/2}\kappa^{-5/2}).
\tag{20}
$$

Its linear subleading term must not be confused with a true parent band whose leading term is linear.

## Physical normalized opening limit

The free curve also gives a normalized upper limit for the actual rank-three penalty. Fix an actual positive SU(2) child eigenvalue \(\tau\), and fix \(a\ge0\). Then, on the full physical Hilbert space, for every fixed \(m\),

$$
\boxed{
\limsup_{\delta\downarrow0}
\delta^{-2/3}\lambda_m(\delta,\tau+a\delta^{1/3})
\le\nu_m(a).
}
\tag{21}
$$

One fixed unit internal child/center-Clifford vector suffices for this statement. Additional physical multiplicity could improve the ordered upper bound, but is unnecessary.

To prove (21), first choose an \(m\)-dimensional scalar trial space
\(\mathcal L\subset C_c^\infty(\mathbb R^9\setminus\{0\})\) for
\((-\Delta_z/2-a)^2+|z|^2\), whose largest form quotient is at most
\(\nu_m(a)+\varepsilon\). Such spaces are dense in the form domain. Smooth compact approximation is standard from Fourier truncation and spatial cutoff; removing a ball of radius \(b\) costs \(O(b^{9-4})\) in the squared second-derivative norm on each fixed smooth function, which tends to zero. This uses the actual dimension nine.

Put \(R=\delta^{-1/6}\), \(\kappa=aR^{-2}\), and

$$
f_R(y)=R^{-9/2}f(y/R),\qquad
v_R=W_\tau f_R,\qquad W_\tau=I_\tau+X_7.
\tag{22}
$$

The global covariant column, with its actual transition maps, is used; angular pieces are not treated as independent channels. On this fixed finite annular trial space, the accepted physical estimates give

$$
\begin{aligned}
X_7f_R&=O_{\mathcal L}(R^{-3/2}),\\
(H_3-\tau-\kappa)v_R
&=R^{-2}W_\tau[(T-a)f]_R+O_{\mathcal L}(R^{-3}),\\
\langle v_R,v'_R\rangle
&=\langle f,f'\rangle+o_{\mathcal L}(1).
\end{aligned}
\tag{23}
$$

All fixed center Sobolev norms are uniformly bounded; the finite child words are controlled by the actual positive-child Schwartz property. The inner cutoff lies below the trial support for large \(R\).

The trace-metric splitting of the physical radius and the normalized fast vacuum imply

$$
R^{-2}\langle \rho v_R,\rho v'_R\rangle
\longrightarrow\langle |z|f,|z|f'\rangle.
\tag{24}
$$

Indeed the child has fixed finite moments, the fast Gaussian radius is negligible compared with \(R\), and the center radius is exactly \(|y|\). The local differential correction is supported in the same padded annulus; its \(R^{-3/2}\) norm makes its weighted contribution after division by \(R\) tend to zero. The actual cut Gram tends to the identity.

Equations (23)--(24) show convergence of the complete finite trial form matrix:

$$
R^4\mathfrak a_{R^{-6},\,\tau+aR^{-2}}[W_\tau f_R]
\longrightarrow
\|(T-a)f\|^2+\||z|f\|^2,
\tag{25}
$$

uniformly on the unit sphere of \(\mathcal L\). Its Gram matrix converges to the identity as well. Min-max and then \(\varepsilon\downarrow0\) prove (21). This is stronger than an unspecified constant in the physical crossover upper bound. It is still only an upper limit; other physical channels or parent states can lower these eigenvalues.

If a parent eigenspace at \(\tau\) has dimension \(d\), it may be added to the trial space. Its rescaled diagonal tends to \(a^2 I_d\). Its overlap with the annular opening vectors tends to zero, and the penalty cross term is \(O(\delta)\) because \(\rho^2P_\tau\) is bounded. After multiplication by \(\delta^{-2/3}\), that cross term vanishes. Thus the same min-max argument permits the ordered union of \(d\) copies of \(a^2\) and the free opening trial levels on the right. This statement does not replace the physical lower estimate needed to identify a full spectral limit.

## Free comparison crossing and scope

There is exactly one \(a_*>0\) for which \(\nu_1(a_*)=a_*^2\), and

$$
\boxed{2<a_*<19/8.}
\tag{26}
$$

In fact \(\nu_1(a)-a^2\) is the ground energy of
\(-\Delta+r^4/4-ar^2\). It is continuous and strictly decreasing: testing at the previous normalized ground state decreases the quotient by
\((a'-a)\langle r^2\rangle>0\). At \(a=2\), the operator is the sum

$$
(-\Delta+r^2-9)+\frac14(r^2-6)^2.
$$

Both terms are nonnegative, and no nonzero function lies in both kernels, so compactness gives strictly positive ground energy. At \(a=19/8\), the normalized Gaussian \(e^{-r^2/2}\) has quotient zero but is not an eigenfunction of the quartic operator. Its ground energy is therefore strictly negative. Strict monotonicity proves uniqueness and (26).

This crossing is a property of the free comparison and the possible detuned parent parabola. It is not an evaluated physical crossing, nor evidence that a parent state exists. The normalized physical opening limit (21) and the actual detuning expansion (6) retain their different logical scopes.

The remaining two-parameter physical lower problem is precise: the critical rank-three estimate supplies a uniform \(\delta^{2/3}\) reduced floor, whereas fixed nonthreshold currents supply a square-root floor with constants not yet controlled as \(\kappa\downarrow0\). The free theorem (14) cannot be transferred through the full physical return without that additional uniform comparison. No exchange of the small-penalty limit, detuning limit and high-energy limit is made.
