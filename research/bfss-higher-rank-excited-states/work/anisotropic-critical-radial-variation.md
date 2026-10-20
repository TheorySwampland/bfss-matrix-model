# Critical radial variation on a shrinking tail

Date: 2026-10-20. Batch: 067. The unit [ENTRY](../ENTRY.md) was reread in full.

This note proves the radial and child-clock part of the outgoing shrinking-tail estimate. It uses a provisional bound for the variation of the actual transverse vector after removal of the **frozen** dispersion phase. It does not assume that the actual and frozen transverse transfers are already close. The result is a pair of functional inequalities that can be closed together with the transverse equation.

The exact radial identity and its three corrections are from the [tail-interface note](anisotropic-critical-tail-interface.md). The present note supplies the mixed derivative bookkeeping missing there.

## Parameter and derivative

Write

$$
\kappa=\widehat\kappa_n,\qquad
S=\mathcal S_n\asymp\kappa^2,\qquad
y=r-r_n,\qquad y_0=M\kappa,\qquad h=\kappa^\nu,
\qquad \frac23<\nu<1.
\tag{1}
$$

Here \(M\) is fixed and sufficiently large. The radial estimate itself works throughout the indicated range of \(\nu\); the transverse comparison may impose a smaller range. All estimates concern \(y_0\le y\le h\), for \(n\) sufficiently large after \(M\) has been fixed.

The input variables are

$$
\xi=(c,\zeta,\beta_0,\vartheta_0),\qquad
s_0=cS,\qquad I_0=\zeta s_0^2,
\tag{2}
$$

with \(c,\zeta\) in fixed positive compact intervals. The energy determines the initial child amplitude \(a_0\). Derivatives \(D=D_\xi\) are taken at fixed intrinsic radius \(r=r_n+y\), and the angles are differentiated in local lifts. These are derivatives of actual section maps. In particular, the section time is allowed to depend on \(\xi\).

Use the notation of the tail-interface note:

$$
U=Q_n^{1/2}P_n^{-1}X,\qquad I=|U|^2,\qquad
U=\sqrt I\,v_\vartheta,\qquad
v_\vartheta=(\cos\vartheta,-\sin\vartheta)^T.
$$

Let

$$
\Phi_0(y)=\frac{a_0^2}{s_0}
\int_{y_0}^{y}\omega_n(r_n+\eta)\,d\eta,
\qquad
V(y)=\frac{R(-\Phi_0(y))U(y)}{\sqrt{I_0}}.
\tag{3}
$$

The rotation convention is the one for which the principal equation is \(U_r=F\omega_n\mathsf J U\). In (3), \(V\) is the actual vector; only the phase removed from it is frozen.

The already established \(C^0\) tail bounds give

$$
s\asymp S,\quad I\asymp S^2,\quad
|V|\asymp1,\quad |s/s_0-1|\le Cy,\quad
F=\frac{a^2}{s-ra_t}\asymp S^{-1}.
\tag{4}
$$

For a current endpoint \(Y\le h\), put

$$
\begin{aligned}
K_V(Y)&=\sup_{y_0\le y\le Y}\|DV(y)\|,\\
K_p(Y)&=\sup_{y_0\le y\le Y}
\frac{\|D(p(y)/p_0-1)\|}{y},\\
K_\beta(Y)&=\sup_{y_0\le y\le Y}
\frac{S\|D\beta(y)\|}{y+S}.
\end{aligned}
\tag{5}
$$

The corrected momentum is \(p=s-d\), where

$$
d=\frac{3rX_1X_2}{a(3r^2+2C(\beta/\alpha)^2)}.
\tag{6}
$$

Thus \(p_0\) is a function of the input phases even when \(s_0\) is held fixed. We retain this dependence.

Constants below depend on the energy and fixed input compact set. A symbol \(P(n)\) denotes a fixed polynomial, enlarged a finite number of times if necessary. For fixed \(M\), define

$$
\eta_n=
P(n)\left[
h+\frac{h^3}{S}
+\kappa\left(1+\log\frac{h}{y_0}\right)
\right].
\tag{7}
$$

Then \(\eta_n\to0\). No estimate in this note replaces a fixed \(M^{-1}\) error by an error tending to zero with \(n\).

## Functional estimate

On every prefix of the tail, the exact equations imply

$$
\boxed{
K_p
\le C(1+K_V)+\eta_n K_p
+\left(\frac CM+\frac Cn+\eta_n\right)K_\beta,
}
\tag{8}
$$

$$
\boxed{
K_\beta
\le C+ChK_p+CnhK_\beta+P(n)h^2K_V.
}
\tag{9}
$$

Consequently, for fixed \(M\) and all sufficiently large \(n\),

$$
\boxed{K_p+K_\beta\le C_M(1+K_V).}
\tag{10}
$$

This conclusion is conditional only on the value of \(K_V\), not on a bound for a derivative of the actual dispersion correction. In a coupled argument, a transverse estimate with a small coefficient multiplying \(1+K_V+K_p+K_\beta\) can therefore close (10).

## Variation supplied directly by the frame

From (2)–(4),

$$
\frac{\|DI\|}{I}\le C(1+K_V),
\qquad
\|D\vartheta\|
\le C\left(1+\frac{y^2}{S}+K_V\right).
\tag{11}
$$

Indeed, \(I=I_0|V|^2\), while the angle of \(U\) is the sum of the angle of \(V\) and the fixed-reference phase. Since \(\omega_n\asymp y\), its integral is \(O(y^2)\), and \(D(a_0^2/s_0)=O(S^{-1})\). Formula (11) does not differentiate the actual phase integral.

The physical correction (6) satisfies

$$
|d|\le CI/n,
\qquad
\frac{\|Dd\|}{S}
\le \frac{CS}{n}
\left(1+K_V+n\|D\beta\|+\|D\vartheta\|+\|Da\|\right).
\tag{12}
$$

The factor \(n\) in the child derivative is real: \(P_n\) contains the \(n\)-th rotation. It must not be discarded merely because \(d\) is small in \(C^0\).

The exact energy relation, written using the physical action \(J\), is

$$
4a^4+s^2+2\sqrt3\,arJ=H.
\tag{13}
$$

On the tail,

$$
J=Ih_{\rm phys}(r,\beta,\vartheta)+O(I^2/n^3),
$$

$$
h_{\rm phys}=O(1),\qquad
(h_{\rm phys})_\vartheta=O(\kappa/y+n^{-1}),
\qquad
(h_{\rm phys})_\beta=O(n^{-1}+y).
\tag{14}
$$

The last bound follows by differentiating \(P_n^TWP_n\) as a whole, as in the [endpoint-coordinate note](anisotropic-critical-endpoint-coordinate.md). Estimating \(P_{n,\beta}\) separately would lose it.

Differentiate (13), use (11)–(14), and absorb the small coefficient of \(Da\). This gives the useful bounds

$$
\frac{\|Ds\|}{S}
\le C\left[
1+yK_p+(y+S)K_\beta
+\frac Sn(1+K_V)+\frac{y^2}{n}
\right],
\tag{15}
$$

$$
\begin{aligned}
\|Da\|\le C\big[
&nS^2(1+K_V)+S^2yK_p\\
&+S(y+S)(1+ny)K_\beta
+nS\kappa y+Sy^2
\big].
\end{aligned}
\tag{16}
$$

For (15), use \(p=p_0(1+(p/p_0-1))\), \(p_0\asymp S\), and \(Dp_0/S=O(1)\). The occurrences of \(Da\) in (12) are harmless after (16). This establishes (15)–(16) without a bound for \(K_p\) or \(K_\beta\).

Since \(ra_t=O(I)\), its source derivative obeys

$$
\frac{\|D(ra_t)\|}{S}
\le CS\left[
1+K_V+n\|D\beta\|+\|D\vartheta\|+\|Da\|
\right].
$$

It follows that

$$
\frac{\|DF\|}{F}
\le C\left[
1+yK_p+n(y+S)K_\beta
+S(1+K_V)+y^2
\right]+P(n)\|Da\|.
\tag{17}
$$

The \(n(y+S)K_\beta\) term comes from the feedback in \(s-ra_t\), rather than from the averaged radial force.

## Coefficient estimate for the radial correction

Write \(q(y)=\kappa/y^2+n^{-1}+S\). The exact coordinate equations give

$$
|I_r|/I+|\varepsilon_\vartheta|\le Cq(y),
\qquad
|\varepsilon_\beta|\le CS/n.
\tag{18}
$$

Their differentiated forms can be bounded as follows:

$$
\begin{aligned}
\frac{\|D I_r\|}{I}+\|D\varepsilon_\vartheta\|
\le {}&
Cq(y)\bigl(1+K_V+\|D\vartheta\|\bigr)\\
&+C(1+nS)\|D\beta\|\\
&+P(n)S\left(\frac{\|Ds\|}{S}+\|Da\|\right),
\end{aligned}
\tag{19}
$$

$$
\|D\varepsilon_\beta\|
\le \frac{CS}{n}
\left[
1+K_V+\frac{\|DF\|}{F}+\|Da\|
+n\|D\beta\|+\|D\vartheta\|
\right].
\tag{20}
$$

The coefficient \(1\), rather than \(n^{-1}\), before \(D\beta\) in (19) is deliberate. The connection \(P_n^{-1}P_{n,r}\) is \(O(n^{-1})\), but its first child derivative is only \(O(1)\). The metric part \(Q_n^{1/2}{}_rQ_n^{-1/2}\) is independent of \(\beta\). The nonlinear part is \(O(S)\), with child derivative \(O(nS)\). These facts give (19) directly from the quadratic expression for \(I_r\) and the angular expression for \(\varepsilon_\vartheta\). Formula (20) follows from the explicit child-clock remainder

$$
\varepsilon_\beta
=\frac{\alpha u^2 C(\beta/\alpha)^2}{s-ra_t}.
$$

The exact correctors are

$$
K_f=\frac{\sqrt3I}{2\alpha a}
\partial_\beta^{-1}(H_p-\overline H_p),
\qquad
K_s=\frac{\sqrt3I}{2a\omega_n}
\operatorname{Im}(h_2e^{2i\vartheta}),
$$

$$
K_2=-\frac{\omega_n}{2\alpha}
\partial_\beta^{-1}\partial_\vartheta K_f,
\qquad L=K_f+K_s+K_2.
\tag{21}
$$

All primitives have zero child mean. The following table lists bounds after division by \(I\). Derivatives hold the other displayed state variables fixed.

| Coefficient | Size | One child derivative | Radial derivative | Speed derivative |
| --- | --- | --- | --- | --- |
| \(K_f\) | \(C/n\) | \(C/n\) | \(C(\kappa/(ny^2)+n^{-1})\) | \(C/n^2\) |
| \(K_s\) | \(C(\kappa/y^2+1/(ny))\) | \(0\) | \(C(\kappa/y^3+1/(ny^2))\) | \(C/(n^2y)\) |
| \(K_2\) | \(Cy/n\) | \(Cy/n\) | \(C(n^{-1}+\kappa/(ny))\) | \(Cy/n^2\) |

The size bounds also hold after a fixed number of transverse-angle derivatives. One child derivative of the radial or speed derivative has the displayed bound. An additional child derivative can cost a factor \(n\); in particular, \((K_f)_{\beta\beta}=O(I)\) and \((K_2)_{\beta\beta}=O(Iy)\). Derivatives in \(a\) have the corresponding size bound.

These estimates follow from the explicit formulas, not from a variation estimate for the trajectory. For example,

$$
\partial_s W_p=O(n^{-2}),
$$

because the only quadratic speed dependence is the displayed \(s/a^2\) term in \(k_t\) in the tail-interface note. This explains the last column. The \(r\)-derivative of the child fluctuation is bounded by \(C(\kappa/(ny^2)+n^{-1})\); the singular factor comes from differentiating \(Q_n^{-1/2}\) against a child fluctuation of size \(n^{-1}\). The factors \(y^{-1}\) in the slow corrector come from \(\omega_n^{-1}\), with \(\omega_n\asymp y\) and \(\omega_n'=O(1)\).

The raw radial derivatives needed in the coefficient chain satisfy

$$
|s_r|\le CS,\qquad |a_r|\le CS/n,
$$

$$
\|Ds_r\|
\le C\left[
S(1+K_V+yK_p)+n(y+S)K_\beta+y^2
\right]+P(n)S\|Da\|,
\tag{22}
$$

$$
\|Da_r\|
\le C\left[
\frac Sn(1+K_V+yK_p)+(y+S)K_\beta+\frac{y^2}{n}
\right]+P(n)S\|Da\|.
\tag{23}
$$

Thus the large raw derivative of \(s_r\) is always multiplied by the small speed-derivative column of the table when it occurs in \(\mathfrak D L\).

## Integration of the corrected equation

The exact identity is

$$
\begin{aligned}
(p+L)_r={}&-\frac{\sqrt3F}{a}Ih_0+R_4
+\partial_rL+a_rL_a+s_rL_s+I_rL_I\\
&+\varepsilon_\beta\partial_\beta(K_f+K_2)
+\varepsilon_\vartheta\partial_\vartheta L
+F\omega_n\partial_\vartheta K_2.
\end{aligned}
\tag{24}
$$

We differentiate its integral from \(y_0\) to \(y\), including both correction endpoints. Divide by \(S\), and then by \(y\). Applying (11), (15)–(23) gives the following bounds. Each row is an upper bound for that row's contribution to this normalized derivative.

| Term in the integrated identity | Bound |
| --- | --- |
| The mean force \(-\sqrt3FIh_0/a\) | \(C(1+K_V)+\eta_n(K_p+K_\beta)\) |
| The two endpoints of \(L\) | \(C(1+K_V)+\eta_nK_p+(C/n+\eta_n)K_\beta\) |
| \(\partial_rL\) | \(C(1+K_V)+\eta_nK_p+(C/(nM)+\eta_n)K_\beta\) |
| \(a_rL_a+s_rL_s\) | \(\eta_n(1+K_V+K_p+K_\beta)\) |
| \(I_rL_I\) | \(C(1+K_V)+\eta_nK_p+(C/M+C/n+\eta_n)K_\beta\) |
| \(\varepsilon_\beta\partial_\beta(K_f+K_2)\) | \(\eta_n(1+K_V+K_p+K_\beta)\) |
| \(\varepsilon_\vartheta\partial_\vartheta L\) | \(C(1+K_V)+\eta_nK_p+(C/M+C/n+\eta_n)K_\beta\) |
| \(F\omega_n\partial_\vartheta K_2\) and \(R_4\) | \(\eta_n(1+K_V+K_p+K_\beta)\) |

The following explicit integrals identify the worst powers and the fixed \(M\) term in this table.

First, the child derivative in (19), multiplied by \(K_s/I\), contributes at most

$$
C\left(\frac{\kappa}{y}+\frac1n
+\frac{S\kappa}{y^2}+\frac{S}{ny}\right)K_\beta
\tag{25}
$$

to the derivative of \(I_r(K_s)_I/S\). The same leading expression arises from differentiating \(\varepsilon_\vartheta(K_s)_\vartheta/S\). Since

$$
\frac1y\int_{y_0}^{y}\frac{\kappa}{\eta}\,d\eta
=\frac1M\frac{\log(y/y_0)}{y/y_0}
\le\frac1{eM},
\qquad
\frac1y\int_{y_0}^{y}\frac{d\eta}{n}\le\frac1n,
\tag{26}
$$

this is the source of \(C/M+C/n\). It is not a vanishing-in-\(n\) estimate at fixed \(M\).

Second, differentiating \(\partial_rK_s\) in the transverse angle gives the normalized integrand

$$
C S\left(\frac{\kappa}{y^3}+\frac1{ny^2}\right)
\frac{y^2}{S}
=C\left(\frac{\kappa}{y}+\frac1n\right).
\tag{27}
$$

The terms where the derivative acts on \(I_r\) or on the angle dependence of its coefficient contain

$$
C\left(\frac{\kappa}{y^2}+\frac1n+S\right)
\left(\kappa+\frac yn\right).
\tag{28}
$$

The most singular integral in (28) is

$$
\int_{y_0}^{y}\frac{\kappa^2}{\eta^2}\,d\eta
\le\frac{\kappa}{M}\le\frac y{M^2}.
\tag{29}
$$

The remaining terms are bounded by \(Cy\), or by \(\eta_n y\) when they multiply a radial or clock feedback norm. These estimates account for the apparently dangerous metric singularity without assuming a small derivative of the actual phase.

Third, the principal term left after the second child correction satisfies

$$
\frac{|F\omega_n(K_2)_\vartheta|}{S}
\le Cy^2/n.
$$

Its explicit child derivative therefore contributes

$$
\frac Cn\int_{y_0}^{y}\eta^2
\frac{\eta+S}{S}\,d\eta\,K_\beta
\le Cy\left(\frac{h^3}{nS}+\frac{h^2}{n}\right)K_\beta.
\tag{30}
$$

Its transverse-angle derivative contributes \(Cyh^4/(nS)\), and its coefficient derivatives are smaller than \(\eta_n y(1+K_V+K_p+K_\beta)\). Formula (30) is why \(\nu>2/3\) is sufficient for this radial argument. Stopping after \(K_f+K_s\) would leave a larger detuning power.

Finally, the endpoint slow correction has the bound

$$
\frac{\|DK_s(y)\|}{S}
\le C S\left(\frac{\kappa}{y^2}+\frac1{ny}\right)
\left(1+K_V+\frac{y^2}{S}\right)
+\text{small feedback terms}.
\tag{31}
$$

The phase contribution is \(C(\kappa+y/n)\le Cy(M^{-1}+n^{-1})\). At the initial endpoint the reference phase is zero and all input angle derivatives are bounded. This endpoint is also \(O(y(1+K_V))\). The primitive \(K_f\) contributes at most \(CyK_\beta/n\) through its child derivative. These observations give the endpoint row of the table.

For the remaining rows, substituting the coefficient table and (22)–(23) leaves only products of the same powers, with an additional factor \(S/n\), \(y/n\), \(h\), or a polynomial in \(n\) multiplying an exponentially small factor. In particular, the \(n(y+S)K_\beta\) term in \(Ds_r\) meets \((K_s)_s/I=O((n^2y)^{-1})\), giving a normalized integrand \(O(S/n)K_\beta\), rather than an unsuppressed radial feedback. The bound \(|R_4|\le CI^2/(n^3S)\) and its raw phase derivatives are smaller still.

The mean force has no explicit angle dependence: \(h_0=h_0(r,a,s)\), \(h_{0,s}=O(n^{-2})\). Its differentiated integral is therefore controlled directly by (11), (16), and (17). Dividing the integral identity by \(p_0\), instead of \(S\), changes constants only. The derivative of \(1/p_0\) multiplies \(p-p_0=O(Sy)\), so it contributes \(Cy\). This proves (8).

## Child clock and physical speed

Differentiate the exact child equation

$$
\beta_r=2\alpha F+\varepsilon_\beta.
$$

Using (17), (20), and (16), integrate from the initial section and multiply by \(S\). The principal contributions are

$$
S\|D\beta(y)\|
\le C(S+y)
+Cy^2K_p+Cn(y^2+Sy)K_\beta
+P(n)h^2(y+S)K_V.
\tag{32}
$$

The terms \(S(1+K_V)+y^2\) in (17) contribute at most \(CSy(1+K_V)+Cy^3\). They fit (32) because \(S\le Ch^2\) and \(y\le h\). The terms from \(Da\) and from \(\varepsilon_\beta\) have additional powers of \(S\) and fit the same bound. Division by \(y+S\) proves (9).

For large \(n\), absorb \(CnhK_\beta\) in (9). Substitute the resulting bound in (8). The coefficient of \(K_p\) is then at most

$$
\eta_n+
Ch\left(C/M+C/n+\eta_n\right),
$$

which tends to zero. The coefficient of \(K_V\) stays bounded because \(P(n)h^2\to0\). This proves (10), including uniformity over all prefixes.

The exact identity

$$
\frac{s}{s_0}-1
=\frac{p_0}{s_0}\left(\frac p{p_0}-1\right)
+\frac{d-d_0}{s_0}
\tag{33}
$$

and (12) now give

$$
\boxed{
\left\|D\left(\frac{s(y)}{s_0}-1\right)\right\|
\le C_M y(1+K_V),\qquad
S\|D\beta(y)\|\le C_M(y+S)(1+K_V).
}
\tag{34}
$$

Here \(D(p_0/s_0)=O(S)\), and \(D d_0/S=O(S)\); their phase dependence has been included. The corresponding \(C^0\) bound is already part of (4).

## Dispersion drift and section time

Let \(F_0=a_0^2/s_0\). The exact factorization

$$
\frac F{F_0}
=\left(\frac a{a_0}\right)^2
\frac{s_0}{s-ra_t}
\tag{35}
$$

shows, using (12), (16), and (34), that

$$
\left|\frac F{F_0}-1\right|\le C(y+S),
\qquad
\left\|D\left(\frac F{F_0}-1\right)\right\|
\le P(n)y(1+K_V).
\tag{36}
$$

The polynomial permits the genuine \(nD\beta\) dependence of \(ra_t\). Since \(\omega_n\asymp y\),

$$
\boxed{
\int_{y_0}^{h}
\left(
|(F-F_0)\omega_n|
+\|D[(F-F_0)\omega_n]\|
\right)dy
\le P(n)\frac{h^3}{S}(1+K_V)=o_n(1)(1+K_V).
}
\tag{37}
$$

Thus the dispersion drift has a small \(C^1\) integral before any actual-phase rotation is introduced. This is the useful form for a Duhamel equation in the frame (3).

The section time is recovered exactly from

$$
T(y)=\int_{y_0}^{y}\frac{F}{a}\,d\eta.
$$

Equations (16), (17), and (10) imply

$$
S\|DT(y)\|\le C_M y(1+K_V).
\tag{38}
$$

Consequently, the fixed-\(r\) derivative semantics used throughout already include the hitting-time derivative. No fixed-physical-time variation has been substituted for it.

## Prefix scale and scope

The prefix bound is \(Cy\), where \(y\) is the distance from the gap center. It is not a uniform \(C(y-y_0)\) bound. The latter generally fails for the physical speed variation: at the initial section the normalized raw radial force contains \(\cos^2(n\beta-\vartheta)\), whose child derivative has size \(n\). On sufficiently short prefixes the derivative of \(s/s_0-1\) can therefore grow like \(n(y-y_0)\). The finite correction endpoints in (24) accommodate this initial oscillation while still giving (34).

The proved result is the actual radial-clock estimate (8)–(10), its physical-speed consequence, and the small drift integral (37), all conditional on the provisional norm \(K_V\). A separate transverse estimate is needed to bound \(K_V\) uniformly and compare \(V\) with the frozen transfer. This note does not by itself establish the full stable return map or an infinite critical survivor.
