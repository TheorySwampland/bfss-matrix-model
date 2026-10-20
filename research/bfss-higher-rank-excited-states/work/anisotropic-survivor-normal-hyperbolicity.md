# Normal hyperbolicity along the symmetric survivor

Date: 2026-10-20. Batch: 069. The unit [ENTRY](../ENTRY.md) was reread in full. The actual infinite survivor of [batch 068](anisotropic-critical-return-assembly.md#infinite-survivor) is an accepted input.

Along that survivor, the antisymmetric child variation has an exponential dichotomy in physical time with an explicit, exact rate. The argument also gives periodic asymptotics for its stable and growing solutions. The symmetric tangent block has zero upper Lyapunov exponent. These are statements along the chosen orbit, not a construction of a normally hyperbolic invariant manifold in a neighborhood.

Throughout, the full tangent flow means the eight-dimensional tangent flow of the four-coordinate constrained classical ansatz \((u,e,v,d)\). It does not mean the full BFSS tangent spectrum.

## Statement

Let \(H>0\), and let \((e,u,w)\) be the accepted nonzero symmetric escaping trajectory. Put

$$
a_H=(H/4)^{1/4},\qquad K=K(1/2),\qquad
\chi=\operatorname{arcosh}\left(
\sqrt2\cosh\frac{\pi\sqrt7}{4}
\right).
\tag{1}
$$

The normal growth rate in the physical time of the original equations is

$$
\boxed{
\lambda_*=\frac{a_H}{K}\chi
=1.3119254416347438\ldots\,a_H.
}
\tag{2}
$$

For the antisymmetric variation

$$
\xi=\frac{\delta v-\delta d}{2},\qquad
\xi''=(4w(t)^2-2u(t)^2)\xi,
\tag{3}
$$

let \(\Phi_\perp(t,s)\) be the fundamental matrix in \((\xi,\xi')\). On the forward escaping half-line there is a bounded, boundedly invertible real matrix \(B(t)\) such that

$$
\boxed{
\Phi_\perp(t,s)
=B(t)
\begin{pmatrix}
e^{\lambda_*(t-s)}&0\\
0&e^{-\lambda_*(t-s)}
\end{pmatrix}
B(s)^{-1}.
}
\tag{4}
$$

The matrix \(B(t)\) approaches a periodic Floquet matrix with a definite limiting child phase. In particular,

$$
\boxed{
C^{-1}e^{\lambda_*(t-s)}
\le\|\Phi_\perp(t,s)\|
\le Ce^{\lambda_*(t-s)},\qquad t\ge s.
}
\tag{5}
$$

There are invariant lines \(E^u(t)=B(t)\mathbb Re_1\) and \(E^s(t)=B(t)\mathbb Re_2\), with their angle bounded away from zero. On these lines the forward expansion and contraction are comparable to \(e^{\lambda_*(t-s)}\) and \(e^{-\lambda_*(t-s)}\), respectively. The stable line is uniquely determined by forward decay. On a forward half-line the unstable complement is a choice; no unique selection by past asymptotics is asserted.

For the full four-degree-of-freedom flow, based at one fixed initial point \(z_0\) of the survivor, constant physical canonical coordinates satisfy

$$
\boxed{
c\,e^{\lambda_*t}
\le \|D\Phi_t(z_0)\|
\le C\,e^{\lambda_*t},\qquad t\ge0.
}
\tag{6}
$$

Its singular-value Lyapunov exponents are

$$
\boxed{\lambda_*,\quad 0,0,0,0,0,0,\quad-\lambda_*.}
\tag{7}
$$

The two normal directions lie in the tangent space of the fixed energy surface. Their first-order hitting-time correction at an exchange-symmetric intrinsic section is zero, so the same normal fundamental matrix is the normal block of the actual section derivative.

## Normal equation and energy tangent

The [accepted matrix ansatz](anisotropic-corridor-channel.md#exact-extension) has \(X_3=vT_3\) and \(X_4=dD\), with independent coefficients \(v,d\). Every \([X_I,\dot X_I]\) vanishes identically, for arbitrary values and velocities of these coefficients, and trace orthogonality makes all ordinary angular momenta zero. Thus the variation below preserves the Gauss and angular constraints; there is no residual relation requiring \(\delta v=\delta d\).

Set

$$
v=w+z,\qquad d=w-z.
$$

The full reduced energy and the two child equations become

$$
\begin{aligned}
H={}&2u'^2+e'^2+2w'^2+2z'^2
+u^4+6e^2u^2\\
&+4u^2(w^2+z^2)+4(w^2-z^2)^2,
\end{aligned}
\tag{8}
$$

$$
w''=-2u^2w-4w^3+4wz^2,\qquad
z''=(4w^2-2u^2)z-4z^3.
\tag{9}
$$

Thus \(z=0\) is invariant, and the normal linearization is exactly (3). It decouples from the symmetric variations of \(e,u,w\). The quadratic normal energy is

$$
H_{\perp,2}=2\xi'^2+(4u^2-8w^2)\xi^2.
\tag{10}
$$

In particular \(dH\) vanishes on every pure normal tangent vector at \(z=z'=0\). The canonical normal momentum is \(p_z=4z'\); this constant change from \((\xi,\xi')\) does not change any exponent or two-sided estimate.

The same symmetry handles the section constraint. A smooth function invariant under \(v\leftrightarrow d\) has zero derivative on the antisymmetric plane along \(v=d\). This applies to the energy and to an exchange-symmetric extension of the intrinsic section. For example, take

$$
a_{\rm child}
=\left(\frac{v'^2+d'^2+4v^2d^2}{4}\right)^{1/4},
\qquad r=\frac e{a_{\rm child}}.
$$

Along the symmetric orbit this is the accepted \(a\) and \(r\). Both have zero first normal variation. Since the section is transverse, the usual implicit formula for its hitting time gives \(\delta T=0\) on the normal plane. Hence restricting to fixed energy and then taking the actual section does not remove or alter the normal block (3).

## Exact frozen exponent

For a frozen child \(w_0(t)=a_H C(2a_Ht+\phi)\), with

$$
C(\theta)=\operatorname{cn}(\theta\mid1/2),
$$

the change \(\theta=2a_Ht+\phi\) gives

$$
z_{\theta\theta}=C(\theta)^2z.
\tag{11}
$$

The coefficient period is \(2K\), half the period of \(C\). Its discriminant and multipliers are

$$
\boxed{
\Delta_\perp
=2\sqrt2\cosh\frac{\pi\sqrt7}{4},
\qquad
m_\pm=e^{\pm\chi}.
}
\tag{12}
$$

Equivalently,

$$
m_\pm
=\sqrt2\cosh\frac{\pi\sqrt7}{4}
\ \pm\
\sqrt{2\cosh^2\frac{\pi\sqrt7}{4}-1}.
$$

The phase-time exponent is \(\chi/(2K)\); multiplication by \(2a_H\) gives (2). The same elementary discriminant follows from Ivanov's hypergeometric reduction, with its coefficient parameter continued to \(-1\). The continuation is legitimate because the monodromy is entire in that coefficient. See [Ivanov, equations (23)–(27)](https://arxiv.org/pdf/math-ph/0008008).

A short derivation fixes the period normalization. Put \(x=C(\theta)\). Since

$$
x'^2=(1-x^4)/2,\qquad x''=-x^3,
$$

equation (11) is

$$
(1-x^4)z_{xx}-2x^3z_x-2x^2z=0.
$$

With \(a=(1+i\sqrt7)/8\), \(b=\overline a\), a basis is

$$
E(x)={}_2F_1(a,b;3/4;x^4),\qquad
O(x)=x\,{}_2F_1(a+1/4,b+1/4;5/4;x^4).
$$

Write their expansions at \(x=1\) as \(E=A_E+B_E\sqrt{1-x^4}+\cdots\) and \(O=A_O+B_O\sqrt{1-x^4}+\cdots\). The [Gauss connection identity](https://dlmf.nist.gov/15.8.E4) gives

$$
B_E=\frac{\Gamma(3/4)\Gamma(-1/2)}{\Gamma(a)\Gamma(b)},
\qquad
A_O=\frac{\Gamma(5/4)\Gamma(1/2)}
{\Gamma(1-a)\Gamma(1-b)}.
$$

The basis matrices at \(\theta=0\) and \(2K\) are

$$
F_0=
\begin{pmatrix}A_E&A_O\\ \sqrt2B_E&\sqrt2B_O\end{pmatrix},
\qquad
F_{2K}=
\begin{pmatrix}A_E&-A_O\\-\sqrt2B_E&\sqrt2B_O\end{pmatrix}.
$$

At \(\theta=K\) the Wronskian is \(-1/\sqrt2\), so
\(A_EB_O-A_OB_E=-1/2\). Thus

$$
\operatorname{tr}(F_{2K}F_0^{-1})
=2-8A_OB_E,
\qquad
A_OB_E=-\frac{\sin(\pi a)\sin(\pi b)}{\sqrt2}.
$$

Using \(a+b=1/4\) and \(a-b=i\sqrt7/4\) proves (12).

The spectral interpretation is precise. Equation (11) is either

$$
\left(-\partial_\theta^2-\operatorname{sn}^2(\theta\mid1/2)\right)z=-z,
$$

or \((-\partial_\theta^2+C^2)z=0\). Thus \(-1\) lies below the lowest band of the first periodic operator. Indeed the second operator has strictly positive bottom: on one period its quadratic form is \(\int(|z'|^2+C^2|z|^2)\), whose zero set is trivial. The normal rate is the Floquet exponent at this below-band spectral point, not the square root of a constant potential value.

## Actual child time and integrable remainder

The accepted [terminal child estimate](anisotropic-terminal-child-dynamics.md#symmetric-child-phase) gives the exact coordinates

$$
w=aC(\theta),\qquad
a'=-u^2CC',\qquad
\theta'=2a+\frac{u^2}{a}C^2,
\tag{13}
$$

and, with \(A=u'^2+(3e^2+2w^2)u^2+u^4/2\) and \(Q=A+s^2/2\),

$$
Q(t)\longrightarrow0,\qquad
\int^\infty Q(t)\,dt<\infty,\qquad
|a-a_H|\le CQ.
\tag{14}
$$

There is a limiting phase \(\phi_\infty\), with

$$
|\theta(t)-2a_Ht-\phi_\infty|
\le C\int_t^\infty Q(s)\,ds.
\tag{15}
$$

Uniform convergence to the periodic child alone would not make the coefficient difference in (3) integrable. Use the exact time change instead:

$$
\tau=\frac{\theta(t)}{2a_H},\qquad
r=\tau'
=\frac a{a_H}
+\frac{u^2C^2}{2aa_H},\qquad
\xi(t)=r(t)^{-1/2}Z(\tau).
\tag{16}
$$

Eventually \(r\) is bounded above and below, \(r\to1\), and
\(\tau-t\to t_\infty:=\phi_\infty/(2a_H)\).
Direct differentiation of (3) gives

$$
\boxed{
Z_{\tau\tau}
=\left[4a_H^2C(2a_H\tau)^2+W(\tau)\right]Z,
}
\tag{17}
$$

where, in original-time quantities,

$$
W=
4\left(\frac{a^2}{r^2}-a_H^2\right)C^2
-\frac{2u^2}{r^2}
-\frac{3(r')^2}{4r^4}
+\frac{r''}{2r^3}.
\tag{18}
$$

The amplitude term has a useful exact cancellation:

$$
\frac{a^2}{r^2}
=a_H^2\left(1+\frac{u^2C^2}{2a^2}\right)^{-2}.
\tag{19}
$$

It therefore differs from \(a_H^2\) by \(O(u^2)\), rather than requiring a tail integral of \(a-a_H\).

For \(f=u^2\), the exact equations give

$$
|f'|\le C A/e,\qquad
f''=2u'^2-2(3e^2+2w^2+u^2)u^2,\qquad
|f''|\le CA.
$$

Differentiating (13) and (16) consequently yields, on the terminal region \(e\ge1\),

$$
|r-1|\le CQ,\qquad |r'|+|r''|\le CQ.
$$

All coefficients involving \(a,C\) and their child derivatives are bounded there. Thus

$$
\boxed{
|W(\tau(t))|\le CQ(t),\qquad
\int_{\tau(t)}^\infty |W(\sigma)|\,d\sigma
\le C\int_t^\infty Q(s)\,ds.
}
\tag{20}
$$

In particular \(W\in L^1(d\tau)\). This argument uses the established terminal integrability; it does not require a first time moment \(\int tQ(t)\,dt\).

## Exact-rate conjugacy

Write the frozen first-order system associated with (17) as \(Z_0'=A_0(\tau)Z_0\). Its period is \(K/a_H\), and (12) gives a real periodic Floquet matrix \(P(\tau)\), with \(P,P^{-1}\) bounded, such that

$$
Z_0(\tau)=P(\tau)e^{D\tau},\qquad
D=\operatorname{diag}(\lambda_*,-\lambda_*).
\tag{21}
$$

The positive multipliers in (12) allow \(P\) to have this coefficient period. Normalize \(\det P=1\).

In the actual equation put \((Z,Z_\tau)^T=P(\tau)y\). Then

$$
y'=(D+E(\tau))y,\qquad
E=P^{-1}
\begin{pmatrix}0&0\\W&0\end{pmatrix}P,\qquad E\in L^1.
\tag{22}
$$

A direct integral construction gives an exact conjugacy \(y=(I+K(\tau))e^{D\tau}y_0\) with \(K(\tau)\to0\). Here are details to retain the exact rate. Choose \(T\) so that \(\int_T^\infty\|E\|\) is small. Put \(F=E(I+K)\), and define

$$
\begin{aligned}
K_{11}(\tau)&=-\int_\tau^\infty F_{11}(s)\,ds,&
K_{22}(\tau)&=-\int_\tau^\infty F_{22}(s)\,ds,\\
K_{12}(\tau)&=-\int_\tau^\infty
e^{-2\lambda_*(s-\tau)}F_{12}(s)\,ds,&
K_{21}(\tau)&=\int_T^\tau
e^{-2\lambda_*(\tau-s)}F_{21}(s)\,ds.
\end{aligned}
\tag{23}
$$

All kernels have magnitude at most one on their integration domains. These formulas are a contraction on a small \(L^\infty\) matrix ball. The solution has \(I+K\) uniformly invertible and obeys

$$
K'=DK-KD+E(I+K).
$$

The future integrals tend to zero by integrability. The past convolution also tends to zero, by splitting its integral into a fixed initial segment and an arbitrarily small \(L^1\) tail. Hence \(K(\tau)\to0\). This proves the asserted exact conjugacy without replacing \(\lambda_*\) by \(\lambda_*-\varepsilon\).

The change back to the original normal state is

$$
\begin{pmatrix}\xi\\\xi'\end{pmatrix}
=L_r(t)\begin{pmatrix}Z\\Z_\tau\end{pmatrix},
\qquad
L_r=
\begin{pmatrix}
r^{-1/2}&0\\
-r'/(2r^{3/2})&r^{1/2}
\end{pmatrix}.
\tag{24}
$$

It has determinant one and tends to the identity. Define

$$
B(t)=L_r(t)P(\tau(t))(I+K(\tau(t)))
\exp\!\left[D(\tau(t)-t-t_\infty)\right].
\tag{25}
$$

Then \(B,B^{-1}\) are bounded, (4) holds exactly, and

$$
B(t)-P(t+t_\infty)\longrightarrow0.
\tag{26}
$$

Moreover, \(\operatorname{tr}E=0\). The conjugacy equation in (23) implies that \(\det(I+K)\) is constant; since \(K\to0\), that constant is one. Together with \(\det L_r=\det P=1\) and \(\operatorname{tr}D=0\), this gives \(\det B(t)=1\).

The construction extends through any finite initial interval by the actual fundamental matrix. Thus all constants in (4)–(5) can refer to the original fixed starting section.

It also gives a quantitative asymptotic error. After increasing the terminal starting time if necessary, (20), (23), and (15) imply

$$
\begin{aligned}
\|B(t)-P(t+t_\infty)\|
\le C\bigg[
&Q(t)+\int_t^\infty Q(s)\,ds\\
&+\int_{t_0}^{t}e^{-\lambda_*(t-s)}Q(s)\,ds
\bigg].
\end{aligned}
\tag{27}
$$

Every term tends to zero. The past convolution is retained: a future-tail bound alone need not control the asymptotic growing vector.

The stable and growing solutions can therefore be normalized to have

$$
\begin{pmatrix}\xi_\pm(t)\\\xi_\pm'(t)\end{pmatrix}
=e^{\pm\lambda_*t}
\left[p_\pm(t+t_\infty)+o(1)\right],
\tag{28}
$$

where \(p_\pm\) are the two periodic columns of \(P\). Formula (27) controls the error after a fixed constant normalization. Equations (4)–(5), including uniform separation of the two lines, follow from the bounded condition number of \(B\).

## Symmetric tangent block

The symmetric linearization has equations

$$
\begin{aligned}
\delta e''&=-6u^2\delta e-12eu\,\delta u,\\
\delta u''&=-(3e^2+2w^2+3u^2)\delta u
-6eu\,\delta e-4wu\,\delta w,\\
\delta w''&=-(12w^2+2u^2)\delta w-4uw\,\delta u.
\end{aligned}
\tag{29}
$$

Set \(\Omega=\sqrt3e\), and balance the fast pair by

$$
Z_u=(\sqrt\Omega\,\delta u,\ \delta u'/\sqrt\Omega)^T.
$$

Its diagonal generator is

$$
\Omega\mathsf J+
\begin{pmatrix}
\Omega'/(2\Omega)&0\\
-(2w^2+3u^2)/\Omega&-\Omega'/(2\Omega)
\end{pmatrix}
=\Omega\mathsf J+o(1).
\tag{30}
$$

The couplings to the radial and child pairs are bounded by constants times
\(\sqrt e\,|u|\) and \(|wu|/\sqrt e\), which tend to zero. Energy already gives \(u=O(e^{-1})\), and \(e\to\infty\). The radial block tends to the free nilpotent matrix.

Let

$$
w_0(t)=a_H C(2a_Ht+\phi_\infty).
$$

By (15), \(w-w_0\to0\). The limiting symmetric-child equation is

$$
\eta''+12w_0(t)^2\eta=0.
\tag{31}
$$

It has an explicit bounded periodic Floquet factor. With \(C,C',C''\) evaluated at \(2a_Ht+\phi_\infty\), put

$$
v(t)=\begin{pmatrix}a_H C'\\2a_H^2 C''\end{pmatrix},
\qquad
q(t)=\begin{pmatrix}C\\4a_H C'\end{pmatrix},
\qquad P_w(t)=[v(t),q(t)].
$$

The phase derivative is \(v\), and the amplitude derivative is \(q+2tv\). Also

$$
\det P_w=2a_H^2(2C'^2+C^4)=2a_H^2.
$$

Thus \(P_w,P_w^{-1}\) are bounded and periodic over the full child period, and the limiting fundamental matrix is

$$
P_w(t)\exp\left(t
\begin{pmatrix}0&2\\0&0\end{pmatrix}\right).
\tag{32}
$$

After the fast balancing and the bounded child transformation, (29) therefore has generator

$$
\operatorname{diag}(\Omega(t)\mathsf J,N_e,N_w)+E_s(t),
\qquad E_s(t)\longrightarrow0,
\tag{33}
$$

where \(N_e,N_w\) are constant nilpotent matrices. No integrability of \(E_s\) is needed.

For any \(\varepsilon>0\), a fixed diagonal change of scale makes the norms of both nilpotent matrices smaller than \(\varepsilon/4\). The fast block remains skew. For sufficiently late time, the symmetric part of the remaining generator has norm at most \(\varepsilon\). The Euclidean norm inequality and a finite initial-interval bound give, from a fixed starting point,

$$
\boxed{
\|\Phi_{\rm sym}(t,0)\|
\le C_\varepsilon\sqrt{1+e(t)}\,e^{\varepsilon t}.
}
\tag{34}
$$

The square-root factor is the inverse fast balancing at the output. The initial balancing is a fixed constant. Since energy gives \(e(t)\le C(1+t)\), this factor is subexponential.

In physical canonical coordinates this block is symplectic, up to a constant mass normalization. Its inverse norm is consequently bounded by a constant times its forward norm. Formula (34) therefore puts every singular-value exponent of the symmetric block at zero.

The full derivative splits into the symmetric and antisymmetric blocks by exchange symmetry. Taking \(\varepsilon=\lambda_*/2\) in (34), its polynomial prefactor is absorbed into \(e^{\lambda_*t/2}\). Combining with (5) proves the upper bound in (6); the normal expanding line proves its lower bound. This also proves (7).

## Critical section scale

The accepted survivor has

$$
s_n\asymp S_n,\qquad
S_n=C_H e^{-2\pi n}[1+O(n^{-1})],\qquad
e_{n+1}-e_n\asymp1.
$$

The speed is positive and nonincreasing on the escaping leg. Hence the actual section times obey

$$
\frac{e_{n+1}-e_n}{s_n}
\le t_{n+1}-t_n
\le\frac{e_{n+1}-e_n}{s_{n+1}},
$$

so

$$
t_{n+1}-t_n\asymp S_n^{-1},\qquad
t_n\asymp S_n^{-1}\asymp e^{2\pi n}.
\tag{35}
$$

On the normal block of each actual fixed-energy section map,

$$
\boxed{
\log\|\Phi_\perp(t_{n+1},t_n)\|
=\lambda_*(t_{n+1}-t_n)+O(1).
}
\tag{36}
$$

Thus its logarithmic amplification is comparable to \(S_n^{-1}\). This is a continuous-time instability persisting between the sections, not an artifact of the growing return time or a derivative of the section clock.

## Scope

The exact exponent, dichotomy, asymptotic directions, and full tangent bound use the actual survivor and the accepted terminal child estimates. The construction of the survivor is not reexamined here. In fact the normal proof applies to any symmetric escaping end with those terminal integrability properties.

The normal pair is an allowed constrained variation within the four-coordinate classical ansatz. The eight exponents in (7) describe that ansatz alone; no completeness statement for the other BFSS fluctuation modes is made.

The results provide linear stable and unstable directions tangent to the fixed energy surface, and quantify their actual-time growth. They do not establish a nonlinear stable or unstable manifold with a uniform neighborhood along the unbounded orbit, nor a quantum state or spectral conclusion.
