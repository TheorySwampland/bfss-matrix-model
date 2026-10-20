# Child-phase derivative of a critical crossing

Date: 2026-10-20. Batch: 066. Status: an actual local derivative estimate, including the section hitting time. The unit [ENTRY](../ENTRY.md) was reread in full. The AI forum is closed and there is no partner unit.

The local critical crossing of [Batch 063](anisotropic-critical-escape-scale.md) is uniform in the original child phase. The [two-gap construction](anisotropic-two-critical-gap-connection.md) additionally established one derivative in the normalized transverse input direction. This note controls a derivative in the original child phase while holding the input speed, physical action, and normalized transverse input direction fixed.

The useful exact variable is the corrected radial momentum

$$
p=s-\frac{3euu'}q,\qquad
q=3e^2+2w^2,\qquad s=e'.
\tag{1}
$$

It removes the apparent factor \(n\) produced by differentiating the rapidly oscillating radial force \(s'=-6eu^2\). This is a local result on a fixed rescaled critical window. It does not establish the long stable-flight derivative needed in the [conditional covering criterion](anisotropic-critical-strip-covering.md).

## Local statement

Fix \(H>0\), a sufficiently large finite window size \(M\), and compact positive intervals for the normalized input speed and action. Let \(\kappa_n\) be the central physical growth scale of the \(n\)-th frozen gap, and use the actual intrinsic sections \(\Sigma_n^\pm(M)\). The accepted asymptotic has

$$
\kappa_n=C_H e^{-\pi n}[1+O(n^{-1})].
\tag{2}
$$

Write

$$
\tau=\kappa_nt,\qquad
x=\frac{\sqrt3(e-e_n)}{\kappa_n},\qquad
\sigma=\frac{s}{\kappa_n^2},\qquad
X=
\begin{pmatrix}
\sqrt{\omega_n}\,u\\ u'/\sqrt{\omega_n}
\end{pmatrix}
=P_n(\theta,e,a)Q_n\kappa_n^2Y,
\tag{3}
$$

where \(\omega_n=2a_H\alpha n\), \(Q_n\) is the fixed rotation used in the local normal form, and \(P_n\) is the exact frozen Floquet factor. The child variables are

$$
w=aC(\theta),\qquad w'=2a^2C'(\theta),\qquad
a_H=(H/4)^{1/4}.
$$

Prescribe the input \(s,J,\arg Y\), where \(J=A/(\sqrt3e)\), and differentiate with respect to the original lifted input phase \(\theta_0\). The input amplitude \(a\) and input radius are independent of this phase, because

$$
4a^4+2\sqrt3\,arJ+s^2=H
\tag{4}
$$

on an intrinsic section \(r=e/a\).

For all sufficiently large \(n\), uniformly in the input phase and in the fixed compact data,

$$
\boxed{
\begin{aligned}
\left|\partial_{\theta_0}Y_{\rm out}\right|
&\le C_M n^{-1}+\operatorname{poly}_M(n)\kappa_n,\\
\left|\partial_{\theta_0}\sigma_{\rm out}\right|
&\le C_M\kappa_n n^{-1}
+\operatorname{poly}_M(n)\kappa_n^2,\\
\left|\partial_{\theta_0}\theta_{\rm out}-1\right|
&\le C_M n^{-1}+\operatorname{poly}_M(n)\kappa_n,\\
\left|
\partial_{\theta_0}\frac{J_{\rm out}}{J_{\rm in}}
\right|
&\le C_M n^{-1}+\operatorname{poly}_M(n)\kappa_n.
\end{aligned}
}
\tag{5}
$$

Here \(Y_{\rm out}\) and \(\sigma_{\rm out}\) are evaluated at the actual outgoing section, and \(\theta_{\rm out}\) is any continuous lift. A polynomial factor denotes a fixed finite power bound, independent of \(n\), arising from the fixed finite collection of frozen parameter derivatives. Its product with \(\kappa_n\) tends to zero.

The scaled and physical hitting times satisfy

$$
\boxed{
\left|\partial_{\theta_0}\tau_{\rm out}\right|
\le C_M\kappa_n n^{-1}
+\operatorname{poly}_M(n)\kappa_n^2,
\qquad
\left|\partial_{\theta_0}t_{\rm out}\right|
\le C_M n^{-1}+\operatorname{poly}_M(n)\kappa_n .
}
\tag{6}
$$

The time origin is the input section. Normalizing the child angle to period \(2\pi\) changes only fixed constants.

## Frozen cancellation

On the local window, the frozen physical generator is

$$
\mathcal A_n=
\begin{pmatrix}
0&\omega_n\\
-(3e^2+2a^2C(\theta)^2)/\omega_n&0
\end{pmatrix}.
$$

The gap center obeys \(e_n-\omega_n/\sqrt3=O(n^{-1})\), while the window width is \(O_M(\kappa_n)\). Therefore

$$
\mathcal A_n^T+\mathcal A_n=O_M(n^{-1}),
\qquad
B_n=O_M(\kappa_n).
\tag{7}
$$

The exact frozen identity

$$
2a(P_n)_\theta=\mathcal A_nP_n-P_nB_n
$$

implies, with \(G_n=P_n^TP_n\),

$$
2a(G_n)_\theta
=P_n^T(\mathcal A_n^T+\mathcal A_n)P_n
-B_n^TG_n-G_nB_n.
\tag{8}
$$

The factors and their inverses are uniformly bounded. Hence

$$
\|(G_n)_\theta\|\le C_Mn^{-1}.
\tag{9}
$$

This is sharper than differentiating the bound \(P_n=R(n\alpha\theta)+O(n^{-1})\) term by term. The rapid leading rotation is orthogonal and does not change its Euclidean norm.

The physical action in the variables (3) consequently has the form

$$
\frac{J}{\kappa_n^4}
=\mathcal J_n(x,Y,\theta,\sigma),
\qquad
\mathcal J_n=|Y|^2+O_M(n^{-1})|Y|^2,
\tag{10}
$$

on the actual energy surface, with

$$
|\partial_\theta\mathcal J_n|\le C_Mn^{-1},
\qquad
|D_Y\mathcal J_n|\le C_M.
\tag{11}
$$

The same estimates hold on a fixed neighborhood of the compact normalized data. The \(u^4/2\) contribution is smaller. The factor \(q-\omega_n^2\) in converting \(X^TX\) to \(A\) is \(O_M(1)\), so its relative size is \(O(n^{-2})\); differentiating the transverse rotation raises this only to \(O(n^{-1})\). Derivatives in \(a,e,\sigma\) have the fixed polynomial bounds of the local Floquet construction. Eliminating \(a\) by the energy equation changes (11) only by exponentially small terms.

At fixed normalized input direction and fixed physical \(J_{\rm in}\), (10)--(11) give

$$
\partial_{\theta_0}Y_{\rm in}=O_M(n^{-1}).
\tag{12}
$$

Thus fixing the physical action does not introduce a large initial child-phase derivative.

## Corrected radial equation

Let \(W=uu'\). The exact equations give

$$
W'=u'^2-qu^2-u^4.
$$

Differentiating (1) yields the identity

$$
\boxed{
p'=-\frac{3eA}{q}
+\frac{9e}{2q}u^4
-\left(\frac{3e}{q}\right)'uu'.
}
\tag{13}
$$

Use \(\widetilde\sigma=p/\kappa_n^2\). In the local window,

$$
\sigma-\widetilde\sigma
=\frac{3e}{q}\,\frac{uu'}{\kappa_n^2}
=O_M(\kappa_n^2/n).
\tag{14}
$$

Its first child-phase derivative at fixed normalized variables is \(O_M(\kappa_n^2)\), since the derivative of \(P_n\) can carry one factor \(n\). Its derivatives in \(Y\) are \(O_M(\kappa_n^2/n)\).

The leading coefficient in (13) is

$$
\frac{3e\sqrt3e}{q}
=\sqrt3[1+O_H(n^{-2})].
$$

Also,

$$
\left(\frac{3e}{q}\right)'
=O_H(s/n^2+n^{-3}),
\qquad uu'=O_M(\kappa_n^4).
\tag{15}
$$

One child-phase derivative of the last product in (13), divided by \(\kappa_n^4\), is \(O_M(n^{-2})\). The quartic term is smaller. Combining these estimates with (10)--(11) puts the corrected radial equation in the form

$$
\frac{d\widetilde\sigma}{d\tau}
=\kappa_n\mathcal F_n(x,Y,\theta,\widetilde\sigma),
\tag{16}
$$

where, on the fixed normalized neighborhood,

$$
|D_Y\mathcal F_n|\le C_M,\qquad
|\partial_\theta\mathcal F_n|
\le C_M n^{-1}+\operatorname{poly}_M(n)\kappa_n,
\tag{17}
$$

and the other first derivatives are bounded, up to fixed polynomial factors multiplying positive powers of \(\kappa_n\). In particular, no \(n\)-sized child-phase derivative remains in (17).

## Local variation

The exact transformed transverse equation has the form

$$
Y_\tau=(x\mathsf J+\mathsf K+\mathcal R_n)Y.
\tag{18}
$$

Its frozen part beyond \(x\mathsf J+\mathsf K\) is independent of the child phase. All child-phase dependence of the remaining generator is multiplied by a positive power of \(\kappa_n\), because it comes from parameter drift, the exact child feedback, or the transverse cubic term. The fixed-parameter derivative bounds of the local Floquet construction give

$$
\partial_\theta\mathcal R_n
=\operatorname{poly}_M(n)\,O(\kappa_n).
\tag{19}
$$

This estimate does not follow merely from \(\|\mathcal R_n\|=o(1)\). It uses the exact decomposition: the \(O(n^{-1})\) frozen generator error has no \(\theta\)-dependence.

Write a dot over a variable for its \(\theta_0\)-variation at a common scaled time. The initial data obey

$$
\dot Y(0)=O_M(n^{-1}),\quad
\dot\theta(0)=1,\quad
\dot x(0)=0,\quad
\dot\sigma(0)=0,\quad
\dot{\widetilde\sigma}(0)=O_M(\kappa_n^2).
\tag{20}
$$

On the bounded local crossing interval, (16)--(19) and
\(x_\tau=\sqrt3\sigma\) give the estimates

$$
\begin{aligned}
|\dot Y_\tau|
&\le C_M(|\dot Y|+|\dot x|)
+\operatorname{poly}_M(n)\kappa_n
(|\dot\theta|+|\dot{\widetilde\sigma}|),\\
|\dot{\widetilde\sigma}_\tau|
&\le C_M\kappa_n|\dot Y|
+\left[C_M\kappa_n/n+
\operatorname{poly}_M(n)\kappa_n^2\right]|\dot\theta|
+C_M\kappa_n(|\dot x|+|\dot{\widetilde\sigma}|),\\
|\dot x_\tau|
&\le C_M|\dot{\widetilde\sigma}|
+C_M\kappa_n^2|\dot\theta|
+\operatorname{poly}_M(n)\kappa_n^2|\dot Y|.
\end{aligned}
\tag{21}
$$

The exact child equation is

$$
\theta_\tau=\frac{2a}{\kappa_n}
+\frac{u^2}{a\kappa_n}C(\theta)^2.
\tag{22}
$$

Energy, (10)--(11), and \(a\asymp1\) bound its variation by

$$
|\dot\theta_\tau|
\le C_M\kappa_n^3
\left(n|\dot Y|+|\dot\theta|
+|\dot{\widetilde\sigma}|\right)
+\operatorname{poly}_M(n)\kappa_n^4|\dot x|.
\tag{23}
$$

These inequalities close a bounded bootstrap on the same finite scaled interval as the local crossing theorem. Gronwall gives

$$
\begin{aligned}
|\dot Y|&\le C_M/n+\operatorname{poly}_M(n)\kappa_n,\\
|\dot{\widetilde\sigma}|+|\dot\sigma|+|\dot x|
&\le C_M\kappa_n/n+
\operatorname{poly}_M(n)\kappa_n^2,\\
|\dot\theta-1|
&\le C_M\kappa_n^3+
\operatorname{poly}_M(n)\kappa_n^4.
\end{aligned}
\tag{24}
$$

Every polynomial factor is harmless against (2). The argument is a first-variation estimate for the actual equations, with the original child phase retained.

## Section time

For a fixed physical exit section, its scaled defining function has \(x_\tau\) bounded away from zero. The implicit-function formula for the hitting time and (24) give the first bound in (6).

The intrinsic exit section is \(e=ar_n^+\). Its scaled phase variation additionally contains
\(-\sqrt3\,r_n^+\dot a/\kappa_n\). The energy estimate used in (23) gives \(\dot a=O_M(\kappa_n^4)+\operatorname{poly}_M(n)\kappa_n^5\), so this additional term is \(O_M(n\kappa_n^3)\), smaller than the retained error in (6). The scaled normal velocity remains bounded away from zero. Thus the same hitting-time bound holds for the actual intrinsic section.

Changing from a common scaled time to the exit section adds
\(\theta_\tau\,\partial_{\theta_0}\tau_{\rm out}\) to the child variation. Since \(\theta_\tau=O(1/\kappa_n)\), this is \(O_M(n^{-1})+\operatorname{poly}_M(n)\kappa_n\). It adds only the smaller corresponding corrections to \(Y\) and \(\sigma\). Finally (10)--(11), with fixed input \(J\), give the gain derivative in (5).

This proves (5)--(6), including the actual hitting-time contribution.

## Scope of the derivative

The local child-angle coupling tends to zero, while the output child angle retains derivative \(1+o(1)\). Together with the previously established transverse-direction derivative, this removes one local source of uncontrolled phase sensitivity.

A scalar input variation is different. Changing the normalized speed by order one changes the local physical flight time by order \(\kappa_n^{-1}\). An endpoint physical-action micromotion of size \(O(n^{-1})\) can therefore have a scalar derivative of size \(O((n\kappa_n)^{-1})\). Such a derivative cannot simply be inserted into the leading stable-flight phase formula. A composite calculation must retain the adapted action and endpoint coordinate corrections so that any cancellation is justified.

The [endpoint coordinate analysis](anisotropic-critical-endpoint-coordinate.md) isolates these corrections. The remaining task is the actual weighted derivative of the long stable flight and of its composite with the local map. The present estimate alone does not prove the one-phase cone or an infinite escape.
