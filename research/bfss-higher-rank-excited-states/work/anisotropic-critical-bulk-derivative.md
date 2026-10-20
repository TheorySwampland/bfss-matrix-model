# Critical bulk derivative in canonical coordinate

Date: 2026-10-20. Batch: 066. The unit [ENTRY](../ENTRY.md) was reread in full.

This note proves a weighted \(C^1\) statement for the actual coupled dynamics on the central part of a high stable band, with a fixed positive detuning from both neighboring resonances. It includes the child oscillator, radial momentum, energy constraint, and section displacement produced by the coordinate changes. The statement is stronger than a scalar adiabatic estimate on this restricted interval.

The fixed detuning is essential to the proof given here. The note does not extend the derivative estimate through the portions between a fixed detuning and the intrinsic endpoints at distance \(M\widehat\kappa_n\). Thus it does not by itself verify the whole-flight hypothesis of the [critical-strip criterion](anisotropic-critical-strip-covering.md).

## Canonical normalization

The exact symmetric equations and energy are

$$
u''=-(3e^2+2w^2+u^2)u,\qquad
w''=-4w^3-2u^2w,\qquad
e''=-6eu^2,
$$

$$
H=2u'^2+2w'^2+e'^2+u^4+4u^2w^2+6e^2u^2+4w^4.
\tag{1}
$$

Use canonical momenta \(p_u=4u'\), \(p_w=4w'\), and \(p_{\mathrm{old}}=2e'\). Write the exact child action and angle as

$$
\beta=\alpha\theta,\qquad
K=\frac{8a^3}{3\alpha},\qquad
\alpha=\frac{\pi}{2\mathsf K},\qquad
H_c(K)=4a(K)^4,\qquad
\omega_c(K)=H_c'(K)=2a(K)\alpha.
\tag{2}
$$

Here \(\mathsf K=K(1/2)\) is the elliptic quarter-period, and \(w=a\,\operatorname{cn}(\beta/\alpha\mid1/2)\). The full child period is \(2\pi\) in \(\beta\). The quadratic transverse coefficient has period \(\pi\).

Let \(\lambda=\sqrt3 e\), and introduce the free transverse normalization

$$
\begin{pmatrix}u\\p_u\end{pmatrix}
=N(e)\begin{pmatrix}Q\\P\end{pmatrix},
\qquad
N(e)=
\begin{pmatrix}
(2\sqrt\lambda)^{-1}&0\\
0&2\sqrt\lambda
\end{pmatrix}.
\tag{3}
$$

The factor in (3) is symplectic. Its radial momentum correction is already significant for differentiation: the new radial momentum divided by two is \(e'-uu'/e\), before adding the smaller Floquet corrections.

The canonical transverse action used below is

$$
I=\frac{Q^2+P^2}{2}.
\tag{4}
$$

Thus \(I=2J[1+o(1)]\), where \(J=A/(\sqrt3e)\) is the physical action in the preceding notes. This factor of two is retained throughout.

## Fixed-detuning frozen frame

Fix \(0<\delta<1/2\). The bulk consists of an interval between the \(n\)-th and \((n+1)\)-st resonance on which the unfolded frozen frequency satisfies

$$
n+\delta
\le \frac{\Omega(e,K)}{\omega_c(K)}
\le n+1-\delta.
\tag{5}
$$

The actual child action lies in a neighborhood of \(K_H\) of size \(O(nv^2)\). A parameter neighborhood of width \(c_\delta/n\) therefore suffices for the frozen construction when \(v\) is on the critical exponential scale.

For every fixed finite derivative order, the frozen equation admits a real symplectic frame

$$
T(e,K,\beta)=N(e)S(e,K,\beta)
\tag{6}
$$

with zero winding in \(\beta\), periodic with period \(\pi\), and

$$
S=R(\chi)(I_2+E),\qquad
\|\chi\|_{C^k}\le C_{\delta,k}n^{-1},\qquad
\|E\|_{C^k}\le C_{\delta,k}n^{-2}.
\tag{7}
$$

The norm in (7) includes the indicated fixed number of \(e,K,\beta\) derivatives. The symmetric part is the small part of \(E\); moving a still smaller rotation between \(E\) and \(\chi\) has no effect on the estimates. The frame reduces the frozen oscillator to a rotation at its physical, unfolded frequency \(\Omega\), for which

$$
\Omega=\sqrt3e+O_\delta(n^{-1}),\qquad
\Omega_e=\sqrt3+O_\delta(n^{-2}),\qquad
\Omega_K=O_\delta(n^{-1}).
\tag{8}
$$

The corresponding fixed finite higher derivatives have the same high-frequency bounds needed below.

Here is a construction that explains the derivative assertion, rather than inferring it from a pointwise Floquet estimate. For the frozen equation \(u''+(\lambda^2+b(t,K))u=0\), solve the Riccati equation formally with

$$
r=i\lambda-\frac{b}{2i\lambda}
+\frac{b'}{4(i\lambda)^2}+\cdots.
\tag{9}
$$

Truncating at an arbitrarily high fixed order gives a periodic WKB frame with a phase of size \(O(n^{-1})\), a symmetric correction of size \(O(n^{-2})\), and a residual as small as a prescribed inverse power of \(n\), with any prescribed finite number of derivatives. Its mean phase gives the frequency in (8). The distance in (5) bounds the inverse eigenvalue separation of the monodromy by a constant depending on \(\delta\). Correct the approximate frame using the exact monodromy eigenspaces and propagate over one period. A fixed number of parameter or phase derivatives of this correction costs at most a fixed power of \(n\). Choosing the WKB order first, sufficiently high, preserves (7)–(8).

This argument also preserves the half-period symmetry and the zero-winding choice. It is only a fixed-detuning argument; its constants are not claimed to remain bounded as \(\delta\) shrinks with \(n\).

The small derivative \(\Omega_K\) in (8) is especially important. Homogeneity gives another direct check. If \(r=e/a\) and \(\Omega=a\nu(r)\), then

$$
\Omega_K=a_K\,[\nu-r\nu_r]=O(n^{-1}).
\tag{10}
$$

The apparent derivative of the large folded carrier \(n\omega_c\) has canceled. Keeping that carrier as an independent term would give the wrong estimate.

## Exact canonical completion

The frozen frame must be completed in the child and radial coordinates before differentiating a flight. This completion can be written exactly.

Let \(\mathsf J=\left(\begin{smallmatrix}0&1\\-1&0\end{smallmatrix}\right)\), let \(Z=(Q,P)^T\), and define the quadratic connection

$$
C_i(e,K,\beta,Z)
=\frac12 Z^TT^T\mathsf J T_iZ,
\qquad i=e,K,\beta.
\tag{11}
$$

Use the mixed-parameter map

$$
z_{\mathrm{old}}=TZ,\qquad
p_{\mathrm{old}}=p+C_e,\qquad
K_{\mathrm{old}}=K+C_\beta,\qquad
B=\beta+C_K,\qquad e_{\mathrm{new}}=e.
\tag{12}
$$

For sufficiently small \(I\), the equation defining \(B\) determines \(\beta\) smoothly. The map is exactly symplectic. Indeed, using the symmetric transverse Liouville form,

$$
\lambda_{\perp}
=\frac12(p_u\,du-u\,dp_u),
$$

one obtains

$$
\begin{aligned}
\lambda_{\mathrm{old}}
&=p\,de+K\,d\beta+\lambda_{\perp,\mathrm{new}}-C_K\,dK\\
&=p\,de+K\,dB+\lambda_{\perp,\mathrm{new}}-d(KC_K).
\end{aligned}
\tag{13}
$$

No approximate extension of a fiberwise symplectic map is used in (12)–(13).

Let \(H_2(e,K,\beta,z)\) denote the quadratic transverse part of the physical Hamiltonian. Frozen reducibility is exactly the quadratic identity

$$
H_2(e,K,\beta,TZ)+\omega_c(K)C_\beta
=\Omega(e,K)I.
\tag{14}
$$

Before replacing the old \(\beta\) by its implicit expression in the new variables, the transformed Hamiltonian is consequently

$$
\begin{aligned}
H={}&\frac{p^2}{4}+H_c(K)+\Omega I
+\frac p2 C_e+\frac14 C_e^2\\
&+H_c(K+C_\beta)-H_c(K)-\omega_c(K)C_\beta\\
&+H_2(e,K+C_\beta,\beta,TZ)-H_2(e,K,\beta,TZ)
+u^4.
\end{aligned}
\tag{15}
$$

Equations (7) and (11) give \(C_i=O_{C^k}(I/n)\) and \(u^2=O_{C^k}(I/n)\). Every remainder on the last two lines of (15), as well as \(C_e^2/4\), is \(O_{C^k}(I^2/n^2)\). For the quadratic difference this follows by differentiating at fixed physical \(z\):

$$
\partial_KH_2(e,K,\beta,z)
=8a a_K\operatorname{cn}(\beta/\alpha)^2u^2
=O(I/n).
\tag{16}
$$

Multiplication by \(C_\beta=O(I/n)\) gives the required bound. This organization avoids differentiating a folded frequency.

In polar canonical coordinates

$$
Z=\sqrt{2I}\,(\cos\phi,-\sin\phi)^T,
$$

the exact Hamiltonian therefore has the form

$$
H=\frac{p^2}{4}+H_c(K)+\Omega(e,K)I
+pI\,a(e,K,B,\phi)+I^2r,
\tag{17}
$$

where \(a=O_{C^k}(n^{-1})\), \(r=O_{C^k}(n^{-2})\). The coefficient \(r\) may depend smoothly on bounded \(p,I\). Replacing \(\beta\) by \(B+O(I/n)\) in the quadratic connection only contributes another term of this indicated remainder size.

The mean and nonzero Fourier modes of \(a\) have different sizes. Its leading term is the traceless free-scaling connection, proportional to \(n^{-1}\sin(2\phi)\). Its trace, including all its child-phase modes, is \(O_{C^k}(n^{-2})\). The mean trace may be retained; it is not discarded as an oscillation.

More explicitly, the free contribution is \(C_e=QP/(2e)\). Relative to the corrected radial variable already used in the endpoint note,

$$
p_{\mathrm{vir}}=e'-\frac{3euu'}{3e^2+2w^2},
$$

the difference \(p/2-p_{\mathrm{vir}}\) consists of a child-periodic trace of size \(O(I/n^2)\) and a transverse traceless part of size \(O(I/n^3)\), with the same fixed-detuning derivative control. The first part comes from \(\chi_e\), and the second from the symmetric WKB correction and the difference between \(1/e\) and \(3e/(3e^2+2w^2)\). This is the radial averaging correction that would be missed by differentiating the physical-action force directly.

## Quadratic slow-motion normal form

The \(pI\,a\) term in (17) cannot simply be integrated in absolute value for a weighted derivative estimate. Remove its angle-dependent quadratic part by a canonical transformation.

For quadratic functions of \(Z\), the homological operator is

$$
\mathcal L=\omega_c\partial_B+\Omega\partial_\phi.
\tag{18}
$$

Their Fourier modes have transverse harmonics \(0,\pm2\); their child harmonics are even. The only denominators for the traceless part are

$$
2(m\omega_c\pm\Omega),\qquad m\in\mathbb Z.
\tag{19}
$$

Condition (5) bounds the small denominators in (19) away from zero by \(c_\delta\). More is available for the modes that determine the size of the inverse. For \(|m|\le n/2\), these denominators have size at least \(cn\). For \(|m|>n/2\), use a sufficiently high fixed number of child-phase derivatives in (7). The Fourier tail is then smaller than any chosen power of \(n^{-1}\). The finite powers of \(n\) generated by differentiating the denominators are absorbed by choosing that derivative order first.

The trace modes have no \(\phi\)-dependence and start at size \(O(n^{-2})\). Divide their nonconstant child modes by \(2m\omega_c\), and leave the full mean in the integrable part. Thus

$$
\mathcal L f_1=a-\langle a\rangle,\qquad
\|f_1\|_{C^k}\le C_{\delta,k}n^{-2}.
\tag{20}
$$

The generating Hamiltonian \(pI f_1\), with its sign chosen to cancel the nonconstant term, removes the oscillatory part of \(pI\,a\). Its bracket with \(\Omega I\) through the radial pair produces a quartic term \(I^2\Omega_e f_1\), of size \(O(I^2/n^2)\). Its bracket with \(p^2/4\) produces a term of type \(p^2I\), with coefficient \(O(n^{-2})\). The transverse quadratic bracket with the term being removed is no larger. The other new terms have higher weighted degree, with \(p\) assigned degree one and \(I\) degree two.

Apply the same quadratic homological argument to the angle-dependent \(p^2I\) term, using a generator \(p^2I f_2\). No quartic homological equation is solved. In particular, possible secondary resonances of quartic harmonics in the middle of the stable band are retained in the remainder.

The resulting exact Hamiltonian, on a sufficiently small neighborhood of the critical tube, is

$$
H=\overline H+R,
$$

$$
\overline H
=\frac{p^2}{4}+H_c(K)+\Omega I
+pI\,a_0(e,K)+p^2I\,b_0(e,K),
\tag{21}
$$

$$
R=I^2r_4+p^3I\,r_{31}+pI^2r_{12}+I^3r_{03},
\tag{22}
$$

with

$$
\|a_0\|_{C^k}+\|b_0\|_{C^k}
+\|r_4\|_{C^k}\le C_{\delta,k}n^{-2}.
\tag{23}
$$

The other coefficients and the finite number of their derivatives used below are bounded by a polynomial in \(n\). The decomposition is exact by retaining the integral Taylor remainders of the two near-identity canonical flows. Terms containing additional powers of \(p\) or \(I\) may be included in these coefficient functions.

There is no accumulated inverse exponentially small gap in (21)–(23), because the interval has fixed detuning. The mean connections \(a_0,b_0\) remain in \(\overline H\).

## Weighted actual flight

Choose bulk sections \(e_L,e_R\) within (5), with \(L=e_R-e_L\) bounded above and below by positive constants. Keep a compact input rectangle with positive action and a fixed radial speed margin. Let \(v\) be on the critical scale, so \(v\) decreases exponentially with \(n\), and set

$$
\sigma=\frac{p}{2v},\qquad
\iota=\frac{I}{v^2},\qquad
\psi=(n+1)B-\phi.
\tag{24}
$$

The action and speed coordinates belong to fixed compact positive intervals. Assume the limiting radial law has margin

$$
\sigma^2-\sqrt3 L\iota\ge \rho_0^2>0.
\tag{25}
$$

The energy equation determines \(K\) smoothly. Since \(I=O(v^2)\), \(\Omega=O(n)\), and \(p=O(v)\),

$$
K-K_H=O(nv^2).
\tag{26}
$$

The derivative with respect to \(K\) of the energy equation is \(\omega_c+O(v^2/n)\), bounded away from zero. Thus this reduction includes all variations of the child amplitude, including those caused by angle-dependent remainders.

Use \(e\) as independent variable. Its velocity is \(H_p=v\sigma+o(v)\), so it is positive on the bootstrap region supplied by (25). The actual equations are

$$
\sigma_e=-\frac{H_e}{2vH_p},\qquad
\iota_e=-\frac{H_\phi}{v^2H_p},\qquad
B_e=\frac{H_K}{H_p},\qquad
\psi_e=\frac{(n+1)H_K-H_I}{H_p}.
\tag{27}
$$

In particular the radial equation is differentiated in canonical form. It is not obtained by substituting physical action into an already averaged force.

Let

$$
D_v=\operatorname{diag}(1,1,v,v).
\tag{28}
$$

For tangent vectors this means using

$$
(\delta\sigma,\delta\iota,v\,\delta B,v\,\delta\psi).
$$

The integrable \(e\)-flow of \(\overline H\), and its first two derivatives in this weighted sense, are bounded uniformly on the speed-margin region. The large common angular velocities have been removed from this statement by the weights and by the next-resonance combination in (24). In particular, the numerator \((n+1)\omega_c-\Omega\) is bounded, and its apparently large \(K\)-derivative only multiplies the \(O(nv^2)\) variation in (26).

The contribution of \(I^2r_4\) to the normalized action vector field is \(O(v/n^2)\). At fixed \(\psi\), a derivative in \(B\) acts on its old transverse phase as

$$
\partial_B\big|_\psi
=\partial_B\big|_\phi+(n+1)\partial_\phi.
\tag{29}
$$

Thus one power of \(n\) is lost in a child-angle derivative. After applying the tangent weight \(D_v\), the resulting variational coefficient is \(O(n^{-1})\). This is why the derivative conclusion below is stated with \(n^{-1}\), rather than \(n^{-2}\).

All other contributions of \(I^2r_4\) to the weighted variational equation are no larger. For example its radial contribution has size \(O(v^2/n^2)\) before differentiation, while its relative angular contribution has weighted size \(O(v^2/n^2)\). Terms of type \(p^3I\) and \(pI^2\) contribute at most \(P_\delta(n)v\) to the weighted variational matrix. Terms of type \(I^3\) are smaller.

Consequently the difference between the actual and integrable \(e\)-vector fields has weighted first derivative bounded by

$$
\varepsilon_n
=C_\delta n^{-1}+P_\delta(n)v
\longrightarrow0.
\tag{30}
$$

This is a uniform estimate on the bootstrap region and for all phases. Variation of constants followed by Gronwall, first for the trajectory and then for the weighted variational equation, gives the same bound for the section maps. The reference vector field has bounded weighted second derivative and no angle dependence, so the comparison of its derivative along the two trajectories introduces no additional fast-phase loss.

The resulting \(C^0\) bound closes the positive-speed bootstrap from (25). Every state in a slightly smaller input rectangle therefore reaches the output bulk section.

## Explicit limiting map and twist

Put \(\omega_H=2a_H\alpha\) and

$$
D_n=(n+1)\omega_H-\sqrt3e_L.
\tag{31}
$$

On the fixed-detuning bulk, \(D_n-\sqrt3z\) is bounded below by a positive constant depending on \(\delta\), for \(0\le z\le L\).

Define

$$
\mathcal B_n(\sigma,\iota)
=\omega_H\int_0^L
\frac{dz}{\sqrt{\sigma^2-\sqrt3\iota z}},
$$

$$
\Psi_n(\sigma,\iota)
=\int_0^L
\frac{D_n-\sqrt3z}
{\sqrt{\sigma^2-\sqrt3\iota z}}\,dz.
\tag{32}
$$

The leading section map is

$$
F_{0,n}:
(\sigma,\iota,B,\psi)
\longmapsto
\left(
\sqrt{\sigma^2-\sqrt3L\iota},
\iota,
B+\frac{\mathcal B_n}{v},
\psi+\frac{\Psi_n}{v}
\right).
\tag{33}
$$

Choose continuous lifts of the output angles. Equations (8), (21), and (26) compare the integrable map with (33). Together with (30), the actual map \(F_n\) satisfies

$$
\boxed{
\sup\left|D_v(F_n-F_{0,n})\right|
+\sup\left\|
D_v(DF_n-DF_{0,n})D_v^{-1}
\right\|
\le C_\delta n^{-1}+P_\delta(n)v.
}
\tag{34}
$$

The constants depend on the fixed detuning, the scalar rectangle, and the speed margin. They are independent of the child and transverse phases.

In particular, the actual action twist has a definite sign:

$$
\boxed{
v\,\partial_\iota\psi_{\mathrm{out}}
=
\frac{\sqrt3}{2}\int_0^L
\frac{z(D_n-\sqrt3z)}
{(\sigma^2-\sqrt3\iota z)^{3/2}}\,dz
+o(1)>0.
}
\tag{35}
$$

The strict lower bound is uniform on the chosen compact rectangle. It is a derivative of the actual coupled section map in the adapted coordinates, rather than a derivative inferred from its scalar \(C^0\) limit.

## Section displacement and endpoint interpretation

The exact completion (12) keeps \(e\) unchanged. The two subsequent quadratic normal-form flows move \(e\) by \(O(I/n^2)=O(v^2/n^2)\), with polynomially bounded higher derivatives. Therefore a fixed physical section becomes a smooth slightly displaced section in the final normal-form coordinates.

At a positive speed of order \(v\), its hitting-time correction is \(O(v/n^2)\). Relative-angle and child-angle corrections, and their weighted derivatives, are \(O(n^{-1})+P_\delta(n)v\) or smaller. This follows directly by differentiating the section equation and dividing by \(H_p\ge c v\); the section displacement carries the compensating factor \(v^2\). Including these endpoint maps preserves (34).

The same estimate holds for intrinsic bulk sections specified by \(e/a\), after using (26): their displacement from the \(a_H\) sections and all derivatives needed here are polynomial in \(n\) times \(v^2\). Their hitting corrections therefore also fall within the \(P_\delta(n)v\) error.

The natural endpoint radial coordinate is the completed canonical momentum, or \(p_{\mathrm{vir}}\) followed by its explicit smaller connection correction. The uncorrected physical speed differs by a leading transverse oscillation of size \(I/n\). A claim that every physical-coordinate derivative is uniformly close to (33) would therefore require additional endpoint conversion and is not made here.

Likewise the action in (34) is the adapted frozen invariant action with its canonical completion and subsequent near-identity corrections. The relation \(I=2J[1+O(n^{-2})]\) does not license differentiating the physical-action flight as if that correction were constant.

## Remaining tail obligation

The new frozen Fourier–Schur estimate in the [frozen-metric derivative note](anisotropic-frozen-metric-derivative.md) controls its phase derivatives at distance \(h\) from a gap by

$$
C n^{-2}+P(n)\frac{e^{-\gamma n}}{h},
\qquad \gamma<\pi.
\tag{36}
$$

Taking \(h=\widehat\kappa_n^{3/4}\) and \(\gamma>3\pi/4\) makes this phase bound small. That is useful new input beyond a raw finite-period estimate.

Its mixed parameter derivatives, however, carry additional inverse powers of \(h\). Consequently (36) alone does not prove the bounds on the canonical connections, higher correction, and section variation needed to extend (34) down to that scale. At fixed-\(M\) intrinsic endpoints, the resonant squeeze is itself \(O(M^{-1})\), and its parameter derivative can be much larger. The relevant control there must be integrated along the tail and matched with the [endpoint metric and Weber phase](anisotropic-critical-endpoint-coordinate.md).

The result established in this note is the actual weighted \(C^1\) central-bulk block, with the positive twist (35). The two endpoint portions and their composition with the critical window remain separate obligations before applying an infinite-strip argument.
