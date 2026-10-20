# Critical endpoint coordinate and Weber tail

Date: 2026-10-20. Batch: 066. The unit [ENTRY](../ENTRY.md) was reread in full.

This note separates two possible sources of a fold in the centered angle used by the [critical-strip criterion](anisotropic-critical-strip-covering.md). The finite-window Weber root center can have a speed derivative of order \(M^2\). Its derivative in the normalized action coordinate is uniformly bounded, however. The physical-action micromotion at an endpoint therefore does not acquire an \(M^2\) multiplier through that action derivative.

The first part proves an exact endpoint coordinate statement on the energy surface: at fixed radial speed and frozen-metric action, the centered transverse phase is an orientation-preserving coordinate for sufficiently large fixed \(M\) and then large \(n\). The statement also holds with the corrected radial variable \(p=s-3euu'/(3e^2+2w^2)\) fixed. It does not estimate the derivative of the full stable-flight map.

The second part treats the Weber model. Its frozen metric and an explicit WKB rotation give a finite-window scattering matrix that converges in \(C^1\) with respect to speed. In this chart the regular gain-root center has a speed derivative bounded independently of \(M\). This is a model calculation, not a proof that the actual coupled return already satisfies the weighted derivative criterion.

## Gain-center derivative

Keep the notation of the critical-strip note:

$$
c_*=\frac18,\qquad
\rho=e^{-2\pi},\qquad
j_*=\rho^{-2}-1,\qquad
x=\frac{s}{c_*\mathcal S_n},\qquad
q=\frac{d_nJ}{j_*s^2}.
$$

The regular root center satisfies

$$
G_M(c_*x,\psi_{0,n}(x,q))
=G_{0,n}(x,q),
\qquad
G_{0,n}(x,q)
=\frac{1-(\rho_n/x)^2}{j_*q}.
\tag{1}
$$

Here \(G_M\) is the Euclidean action gain of the finite-window Weber transfer. The chosen root stays uniformly between its two extremal gains \(m_{-,M}(c)\) and \(m_{+,M}(c)\).

For a positive quadratic form on the unit circle,

$$
|\partial_\psi G_M|
=2\sqrt{(G_M-m_{-,M})(m_{+,M}-G_M)}
\tag{2}
$$

at a regular gain level. The full scattering margins and finite-window convergence therefore give a positive lower bound for (2), uniformly on the small scalar rectangle and for all sufficiently large \(M\).

Differentiating (1) in \(q\) gives the exact identity

$$
\boxed{
q\,\partial_q\psi_{0,n}
=-\frac{G_{0,n}}{\partial_\psi G_M}.
}
\tag{3}
$$

The right side is uniformly bounded independently of \(M\). In contrast,

$$
\partial_x\psi_{0,n}
=
\frac{\partial_xG_{0,n}
-c_*\partial_cG_M}
{\partial_\psi G_M}.
\tag{4}
$$

One has the elementary bound

$$
|\partial_x\psi_{0,n}|\le C(1+M^2).
\tag{5}
$$

Indeed, the Weber transfer and all of its subinterval transfers are uniformly bounded for \(c\) in the fixed compact interval: on the two exterior stable regions this follows from the frozen metric and its integrable variation, and on a fixed central interval it follows from a finite-time bound. Differentiating the transfer with respect to \(c\) then introduces an integral bounded by \(C\int_{-M}^M(1+|x|)\,dx\).

Thus the large derivative in (5) belongs to the speed direction. The target-center correction

$$
dZ=d\psi-(\partial_x\psi_{0,n})\,dx
-(\partial_q\psi_{0,n})\,dq
\tag{6}
$$

must retain this distinction. Bounding both scalar derivatives by a single norm and multiplying that norm by \(O(M^2)\) can create an apparent obstruction that is absent from the action term.

## Exact endpoint chart

Work at one of the intrinsic stable endpoints

$$
r=\frac ea
=r_n\pm\frac{M\widehat\kappa_n}{\sqrt3}.
$$

Use the exact frozen factor \(P_n(r,\beta)\) and positive logarithm metric \(Q_n(r)\) from the [stable-flight construction](anisotropic-critical-stable-flight.md), writing the child angle as \(\beta=\alpha\theta\). Put \(c_n=2\alpha n\), and define

$$
X=
\begin{pmatrix}
\sqrt{ac_n}\,u\\
u'/\sqrt{ac_n}
\end{pmatrix},
\qquad
V=Q_n(r)^{1/2}P_n(r,\beta)^{-1}X,
$$

$$
I=|V|^2,\qquad
V=\sqrt I
\begin{pmatrix}\cos\phi\\\sin\phi\end{pmatrix}.
\tag{7}
$$

The matrices in (7) have determinant one. At fixed frozen parameters the change is symplectic in the transverse two-dimensional fiber. A full canonical completion involving the child and radial coordinates is not asserted or needed for the endpoint result below.

For fixed \(M\) and sufficiently large \(n\),

$$
\|Q_n-I_2\|\le C(M^{-1}+n^{-1}),\qquad
P_n^TP_n=I_2+O(n^{-1}),
\tag{8}
$$

$$
\|\partial_\beta(P_n^TP_n)\|
\le C(n^{-1}+M\widehat\kappa_n).
\tag{9}
$$

The cancellation in (9) follows from the exact frozen identity. In the fixed normalization \(c_n\), the symmetric part of the frozen generator is \(O(n^{-1}+M\widehat\kappa_n)\), while the logarithm is \(O(M\widehat\kappa_n)\). Differentiating \(P_n^TP_n\) by that identity therefore gives (9), even though \(\partial_\beta P_n=O(n)\).

Fix \(s>0\), \(I>0\), and both angles in (7), with \(s\asymp\mathcal S_n\) and \(I\asymp\mathcal S_n^2\). The exact energy determines \(a\) near \(a_H\) by the implicit function theorem. This defines actual states on the energy surface, rather than states in an independently frozen linear equation.

### Physical action

The exact formula for the physical action is

$$
J=X^TW(r,\beta)X
+\frac{X_1^4}{2\sqrt3\,a^3c_n^2r},
\tag{10}
$$

where

$$
W(r,\beta)
=
\begin{pmatrix}
\dfrac{3r^2+2C(\beta/\alpha)^2}{\sqrt3c_nr}&0\\[6pt]
0&\dfrac{c_n}{\sqrt3r}
\end{pmatrix}.
\tag{11}
$$

At the endpoint,

$$
W-I_2=O(n^{-2}+M\widehat\kappa_n/n),
\qquad
\partial_\beta W=O(n^{-2}).
\tag{12}
$$

Substitute \(X=P_nQ_n^{-1/2}V\) into (10). Equations (8)–(12) give

$$
J=I\,h_{n,M}(\beta,\phi)+O_H(I^2/n^3),
\tag{13}
$$

$$
h_{n,M}=1+O(M^{-1}+n^{-1}),
\qquad
\partial_\phi h_{n,M}=O(M^{-1}+n^{-1}),
\tag{14}
$$

$$
\partial_\beta h_{n,M}
=O(n^{-1}+M\widehat\kappa_n).
\tag{15}
$$

For (15), differentiate the quadratic matrix \(P_n^TWP_n\), keeping the derivative of \(P_n^TP_n\) together. The terms involving \(W-I_2\) cost one factor \(n\), while (9) controls the remaining term. Separately estimating \(\partial_\beta P_n\) would lose this cancellation.

The quartic term and its phase derivatives are negligible in the critical scale. Solving energy for \(a\) does not change these bounds: its derivative in \(a\) is bounded away from zero near \(a_H\), and the only explicit \(a\)-dependence in (10) beyond the quadratic term has size \(O(I^2/n^3)\).

In particular, at fixed \(s,I\),

$$
\partial_\phi\log J=O(M^{-1}+n^{-1}),
\qquad
\partial_\beta\log J
=O(n^{-1}+M\widehat\kappa_n).
\tag{16}
$$

### Centered phase on the fiber

The normalized Floquet direction before the metric square root is

$$
Y=P_n^{-1}X=Q_n^{-1/2}V,
\qquad
\psi=\arg Y.
$$

Because \(Q_n\) is independent of the child phase at fixed \(r\),

$$
\partial_\phi\psi
=
\frac{1}
{v_\phi^TQ_n^{-1}v_\phi}
=1+O(M^{-1}+n^{-1}),
\qquad
\partial_\beta\psi=0,
\tag{17}
$$

where \(v_\phi=(\cos\phi,\sin\phi)^T\). The determinant-one property gives the first identity.

At fixed \(s,I\), the coordinate \(x\) is fixed, while

$$
\frac{\partial_\phi q}{q}
=\frac{\partial_\phi J}{J},
\qquad
\frac{\partial_\beta q}{q}
=\frac{\partial_\beta J}{J}.
$$

Combining (3), (6), and (16)–(17) gives the exact endpoint statement

$$
\boxed{
\partial_\phi Z
=1+O(M^{-1}+n^{-1})>0,
\qquad
\partial_\beta Z
=O(n^{-1}+M\widehat\kappa_n).
}
\tag{18}
$$

The inequality holds after choosing \(M\) sufficiently large and then \(n\) sufficiently large. It applies wherever the scalar coordinates lie in the rectangle on which the root center is defined; one may extend that rectangle slightly when describing an entire nearby phase fiber.

Thus physical-action micromotion alone does not fold the centered phase on a fixed-speed, fixed-metric-action fiber. In particular, the \(O(M^2)\) bound in (5) does not multiply the \(O(M^{-1})\) action micromotion in this calculation.

## Corrected radial coordinate

The same conclusion holds on a more natural radial fiber. Let

$$
d=\frac{3euu'}{3e^2+2w^2},
\qquad
p=s-d.
\tag{19}
$$

In the coordinates above,

$$
d=\frac{3rX_1X_2}
{a(3r^2+2C(\beta/\alpha)^2)}.
\tag{20}
$$

Fix \(p\asymp\mathcal S_n\) and \(I\asymp\mathcal S_n^2\). Set \(s=p+d\), and solve the exact energy equation for \(a\). The same implicit-function argument gives a smooth exact chart. Direct differentiation of (20) yields

$$
d=O_H(I/n),\qquad
\partial_\phi d=O_H(I/n),\qquad
\partial_\beta d=O_H(I).
\tag{21}
$$

The child derivative in (21) permits the factor \(n\) from differentiating \(P_n\). The induced change of \(a\) contributes smaller terms.

Consequently,

$$
\partial_\phi x=O_H(\mathcal S_n/n),
\qquad
\partial_\beta x=O_H(\mathcal S_n).
\tag{22}
$$

The identities for \(q=d_nJ/(j_*s^2)\) add only \(O(\mathcal S_n/n)\) and \(O(\mathcal S_n)\) to the respective logarithmic derivative bounds in (16). Therefore

$$
\boxed{
\begin{aligned}
\partial_\phi Z
&=1+O(M^{-1}+n^{-1})
+O((1+M^2)\mathcal S_n/n)>0,\\
\partial_\beta Z
&=O(n^{-1}+M\widehat\kappa_n)
+O((1+M^2)\mathcal S_n).
\end{aligned}
}
\tag{23}
$$

For fixed \(M\), the new terms vanish exponentially in \(n\). The centered phase is therefore also a valid oriented coordinate on a fixed-\(p\), fixed-\(I\) fast fiber.

Equations (18) and (23) are coordinate statements. They do not prove that the derivative of an actual incoming curve is carried predominantly along these fibers. The full return may still have a significant derivative in the transported \(p\) or \(I\), and that derivative must be estimated dynamically.

## Weber metric and WKB phase

This section concerns only the limiting Weber equation. Use

$$
\frac{dY}{dx}
=\frac{x\mathsf J+\mathsf K}{\nu}\,Y,
\qquad
\nu=\frac{\pi c}{2},
$$

$$
\mathsf J=
\begin{pmatrix}0&1\\-1&0\end{pmatrix},
\qquad
\mathsf K=
\begin{pmatrix}1&0\\0&-1\end{pmatrix},
\qquad
\mathsf S=-\mathsf J\mathsf K
=\begin{pmatrix}0&1\\1&0\end{pmatrix}.
\tag{24}
$$

The speed \(c\) belongs to a fixed compact interval in \((0,\infty)\). For \(|x|>1\), the positive frozen metric is

$$
Q(x)
=\frac{I_2+\mathsf S/x}{\sqrt{1-x^{-2}}}
=\exp(h(x)\mathsf S),
\qquad
h(x)=\operatorname{artanh}(1/x).
\tag{25}
$$

Set \(U=Q^{1/2}Y\). Since

$$
Q^{1/2}(x\mathsf J+\mathsf K)Q^{-1/2}
=\omega(x)\mathsf J,
\qquad
\omega(x)=\operatorname{sgn}(x)\sqrt{x^2-1},
$$

and \(h'(x)=-1/(x^2-1)\), the exact transformed equation is

$$
\boxed{
U_x=
\left[
\frac{\omega(x)}{\nu}\mathsf J
-\frac{\mathsf S}{2(x^2-1)}
\right]U.
}
\tag{26}
$$

On each exterior half-line choose a fixed reference point, for example \(x=2\) or \(x=-2\), and put

$$
\Phi(x,\nu)=\frac1\nu\int_{\pm2}^{x}\omega(t)\,dt,
\qquad
U=R(\Phi)V,
\qquad
R(\Phi)=e^{\Phi\mathsf J}.
\tag{27}
$$

Then

$$
V_x=A(x,\nu)V,\qquad
A=d(x)E(x,\nu),
$$

$$
d(x)=-\frac1{2(x^2-1)},\qquad
E=R(-\Phi)\mathsf S R(\Phi).
\tag{28}
$$

The coefficient is absolutely integrable on each tail. Its oscillation yields a stronger bound than absolute integration.

### Tail transfer and its derivative

For definiteness consider \(x\ge M\ge2\); the negative tail is identical after reversing its orientation. Let \(T_+(M,\nu)\) map \(V(M)\) to its limit \(V(+\infty)\). It exists because \(\|A\|\le Cx^{-2}\), and its subinterval transfers and inverses are uniformly bounded.

The anticommutation relation \(\mathsf JE=-E\mathsf J\) gives

$$
E_x=-2\Phi_x\mathsf JE,
\qquad
(\mathsf JE)_x=2\Phi_xE.
$$

Thus, with \(b=d/(2\Phi_x)\),

$$
A=(b\mathsf JE)_x-b_x\mathsf JE,
\qquad
b=O(\nu x^{-3}),\qquad
b_x=O(\nu x^{-4}).
\tag{29}
$$

Insert (29) into the integral formula for the tail transfer and integrate by parts. Differentiating a surrounding transfer factor costs \(A=O(x^{-2})\), so the extra integrand has size \(O(\nu x^{-5})\). The boundary term and the remaining integrals give

$$
\boxed{
T_+(M,\nu)=I_2+O(M^{-3}).
}
\tag{30}
$$

The constant is uniform for \(\nu\) in the fixed compact interval.

For the speed derivative, write

$$
\Phi(x,\nu)=\frac{\Xi(x)}{\nu},
\qquad
\Xi(x)=O(x^2).
$$

Differentiating (28) gives an oscillatory coefficient whose amplitude is

$$
2d(x)\frac{\Xi(x)}{\nu^2}=O(1).
$$

Its derivative in \(x\) is \(O(x^{-1})\), since \(d'=O(x^{-3})\), \(\Xi=O(x^2)\), and \(\Xi'=\omega=O(x)\). After division by \(\Phi_x\asymp x\), the primitive amplitude is \(O(x^{-1})\) and its derivative is \(O(x^{-2})\). Integrating by parts in the finite-interval variational formula, before taking the infinite endpoint, therefore gives a boundary amplitude \(O(M^{-1})\) and an integrable derivative of that amplitude. The derivatives of the surrounding transfer factors again contribute integrable terms. Hence

$$
\boxed{
\partial_\nu T_+(M,\nu)=O(M^{-1}).
}
\tag{31}
$$

The boundary term at a finite upper endpoint is \(O(R^{-1})\), so the differentiated transfers converge uniformly as \(R\to\infty\). This also justifies existence of the derivative in (31), rather than differentiating an unproved limiting formula. The incoming negative-tail transfer and the inverse transfers satisfy the same bounds.

### Finite-window scattering coordinate

Let \(T_M(\nu)\) be the original Weber transfer from \(-M\) to \(M\), and define the transfer in the metric/WKB coordinates by

$$
\widehat T_M(\nu)
=R(-\Phi_+(M,\nu))Q(M)^{1/2}
T_M(\nu)
Q(-M)^{-1/2}R(\Phi_-(-M,\nu)).
\tag{32}
$$

Composing (32) with the two tail transfers gives one \(M\)-independent scattering matrix \(T_\infty(\nu)\). At a fixed finite cutoff this composition is \(C^1\) in \(\nu\), by (31) and ordinary finite-interval parameter dependence. Using (30)–(31) on the exterior tails then gives

$$
\boxed{
\|\widehat T_M-T_\infty\|=O(M^{-3}),
\qquad
\|\partial_c\widehat T_M-\partial_cT_\infty\|
=O(M^{-1}).
}
\tag{33}
$$

The factor \(d\nu/dc=\pi/2\) is constant.

In particular the finite-window gain

$$
\widehat G_M(c,\varphi)
=\left|
\widehat T_M(c)
\begin{pmatrix}\cos\varphi\\\sin\varphi\end{pmatrix}
\right|^2
\tag{34}
$$

converges in \(C^1\) in speed and input direction. On a compact regular gain branch the angular derivative stays bounded away from zero. The implicit-function formula therefore produces a root center whose speed and action derivatives are bounded independently of \(M\).

The \(O(M^2)\) rotation of the raw minimizing direction has been absorbed into the explicit endpoint WKB phase. The frozen metric removes the larger endpoint anisotropy before that phase is differentiated. Both operations matter: an \(O(M^{-1})\) raw endpoint anisotropy can have a speed derivative of order \(M\) when composed with a phase of order \(M^2/c\), whereas (30) leaves only \(O(M^{-3})\) after the metric/WKB transformation.

## Scope of the new block

The exact endpoint calculation proves positivity of the centered angle on the relevant fast fibers and separates the action-center derivative from the speed-center derivative. The Weber calculation supplies a chart in which the regular root center has uniform \(C^1\) bounds as the finite window grows.

Neither result estimates the entire coupled stable-flight derivative. In particular, replacing physical action by the frozen-metric action does not automatically control its derivative after a long flight, and the WKB chart still has state-dependent endpoint and hitting-time derivatives when used in the actual system. Those terms must be included in any proof of the weighted \(C^1\) criterion.

No actual infinite survivor or universal obstruction to such a survivor is established here.
