# Two successive critical-gap contractions

Date: 2026-10-20. Batch: 064. Status: an actual connection through two successive high gaps and their intervening stable band. The unit [ENTRY](../ENTRY.md) was reread in full. The AI forum is closed and there is no partner unit.

This note connects two of the finite critical-speed contractions from [Batch 063](anisotropic-critical-escape-scale.md#actual-high-gap-transition) into one actual trajectory. It uses the new [fixed-order Lamé gap asymptotic](anisotropic-lame-gap-asymptotic.md) and the new [uniform stable-flight estimate](anisotropic-critical-stable-flight.md). Speed, action, original child phase, and transverse direction all belong to the same exact solution; separate scalar crossings are not concatenated.

The resulting two-gap connection does not establish infinite escape. The first contraction leaves a winding child-phase circle on which a second contraction can be forced. Imposing the second contraction does not preserve that circle, so this particular degree argument cannot simply be repeated.

## Exact setting and section

Work in the invariant symmetric-child system

$$
u''=-(3e^2+2w^2+u^2)u,\qquad
e''=-6eu^2,\qquad
w''=-4w^3-2u^2w,
$$

at fixed energy $H>0$. Retain

$$
s=e',\quad
A=u'^2+(3e^2+2w^2)u^2+\tfrac12u^4,\quad
Q=A+\tfrac12s^2,\quad
J=\frac{A}{\sqrt3e}.
$$

The exact child coordinates are

$$
w=aC(\theta),\qquad w'=2a^2C'(\theta),\qquad
C=\operatorname{cn}(\,\cdot\mid1/2),
$$

$$
4a^4=H-2Q,\qquad
a'=-u^2CC',\qquad
\theta'=2a+\frac{u^2}{a}C^2.
\tag{1}
$$

Set

$$
a_*=(H/4)^{1/4},\qquad
\alpha=\frac{\pi}{2K(1/2)},\qquad
\rho=e^{-2\pi},\quad \chi=\rho^2,\quad k=\frac18.
\tag{2}
$$

Let $\mathcal S_n$ and $\kappa_n$ be the physical frozen gap area and central growth scale at $a=a_*$ from Batch 063. The new asymptotic gives

$$
\rho_n:=\frac{\mathcal S_{n+1}}{\mathcal S_n}
=\rho[1+O(n^{-1})],\qquad
\kappa_n=C_H e^{-\pi n}[1+O(n^{-1})].
\tag{3}
$$

Use intrinsic radius $r=e/a$. Write $r_n$ for the dimensionless center of gap $n$, and $\bar\kappa_n=\kappa_n/a_*$. For a fixed large finite $M$, define the two local sections

$$
\Sigma_n^\pm(M):
\qquad r=r_n\pm M\bar\kappa_n/\sqrt3.
\tag{4}
$$

The stable flight is from $\Sigma_n^+(M)$ to $\Sigma_{n+1}^-(M)$. Its frozen physical length is

$$
L_n=L_n(M)
=a_*\left[
r_{n+1}-r_n-\frac{M}{\sqrt3}
(\bar\kappa_n+\bar\kappa_{n+1})
\right],
$$

$$
L_n\longrightarrow L_*=\frac{2a_*\alpha}{\sqrt3}>0.
\tag{5}
$$

For fixed $M$, these sections lie outside the respective gaps for large $n$. The actual crossings are transverse because
$r'=s/a-r a'/a=s/a+O(J)>0$ in the critical boxes below.

The Batch 063 local theorem remains valid on these sections. At its critical scale $s=O(\kappa_n^2)$ and $J=O(s^2)$, one has $a-a_*=O(n\kappa_n^4)$. Replacing the fixed-$a_*$ sections by (4) therefore moves their physical radii by $O(n^2\kappa_n^4)=o(\kappa_n)$, which tends to zero in the local scaled coordinate.

## Connection theorem

For the chosen $M$, define

$$
v_n=k\mathcal S_n,\qquad
\zeta_n=\frac{1-\rho_n^2}{2\sqrt3\,L_n\chi}.
\tag{6}
$$

Then

$$
\zeta_n\longrightarrow
\zeta_*=\frac{1-\rho^2}{2\sqrt3\,L_*\rho^2}
\in(0,\infty).
\tag{7}
$$

The limiting constant is large, but is fixed. It lies within a positive compact amplitude interval of the local theorem.

There is one sufficiently large finite $M$ such that, for every sufficiently large $n$, an actual nonzero energy-$H$ trajectory crosses

$$
\Sigma_n^-\ \longrightarrow\ \Sigma_n^+\
\longrightarrow\ \Sigma_{n+1}^-\
\longrightarrow\ \Sigma_{n+1}^+
$$

with positive radial speed and

$$
\boxed{
s(\Sigma_n^-)=v_n,\qquad
J(\Sigma_n^-)=\zeta_n v_n^2,
}
\tag{8}
$$

$$
\boxed{
J(\Sigma_n^+)=\chi J(\Sigma_n^-),\qquad
J(\Sigma_{n+1}^+)=\chi J(\Sigma_{n+1}^-).
}
\tag{9}
$$

The second input remains in a fixed critical compact set:

$$
\boxed{
\frac{s(\Sigma_{n+1}^-)}{\mathcal S_{n+1}}
\in[1/9,1/7],\qquad
\frac{J(\Sigma_{n+1}^-)}{s(\Sigma_{n+1}^-)^2}
\in[\zeta_*/2,2\zeta_*].
}
\tag{10}
$$

The first input child phase is selected by the construction. The theorem does not say that every child phase satisfies both contractions. A whole original-child circle satisfies the first contraction and reaches the second gap; at least one member satisfies the second contraction as well.

Within each narrow gap the relative radial-speed loss is $O_M(\kappa_j)$, $j=n,n+1$. Most of the speed reduction in this connection occurs during the stable flight.

## Direction regularity of the local map

The local theorem of Batch 063 states uniform $C^0$ convergence in the original child phase. The present construction also needs convergence after one derivative in the **transverse input direction**, holding the original child phase, input speed, and input action fixed. This limited derivative statement follows from the same scaled equations; it does not assert a uniform derivative in the original child phase.

At a fixed intrinsic section $r$, the prescribed speed $s$ and action $J$ determine $a$ through

$$
4a^4+2\sqrt3\,arJ+s^2=H.
\tag{11}
$$

Its derivative with respect to $a$ is positive. In particular $a$, and hence $e=ar$, are independent of both input phases when $r,s,J$ are fixed. The transverse level

$$
u'^2+(3e^2+2a^2C(\theta)^2)u^2+\tfrac12u^4
=\sqrt3eJ
$$

is a smooth nonzero oval. Its direction parametrization, after the normalization and Floquet transformation of Batch 063, is $C^1$-close to a Euclidean circle.

Here are the additional variational bounds. On a fixed normalized window, write

$$
X=P_n(\theta,e,a)Q_n\kappa_n^2Y,\qquad
\tau=\kappa_nt,\qquad
x=\sqrt3(e-e_n)/\kappa_n,\qquad
\sigma=s/\kappa_n^2.
$$

The fixed rotation $Q_n$ is the one chosen at $(a_*,e_n)$; it is not differentiated. The exact equations have

$$
Y_\tau=(x\mathsf J+\mathsf K+\mathcal R_n)Y,\qquad
x_\tau=\sqrt3\sigma,\qquad
\sigma_\tau=O_M(\kappa_n),
\tag{12}
$$

where $\|\mathcal R_n\|\le C_M[n^{-1}+\operatorname{poly}(n)\kappa_n]$.
All fast-phase dependence outside the frozen generator occurs in terms with a positive power of $\kappa_n$. Its finitely many derivatives have polynomial-in-$n$ bounds.

For a variation of the input direction, initially
$\delta\sigma=\delta a=\delta\theta=\delta x=0$ and $\delta Y=O(1)$. Differentiate the exact energy relation and (1) at a common value of $\tau$. On the bounded normalized window they give

$$
|\delta a|
\le C_M\left[
n\kappa_n^4|\delta Y|
+n^2\kappa_n^4|\delta\theta|
+\kappa_n^4|\delta\sigma|
+\operatorname{poly}(n)\kappa_n^5|\delta x|
\right].
\tag{13}
$$

The terms proportional to $\delta a$ on the right have been absorbed, using the exponential smallness of $\kappa_n$. Since
$\theta_\tau=2a/\kappa_n+O_M(\kappa_n^3/n)$, (13) keeps
$\delta\theta=O_M(n\kappa_n^3)$ while $\delta Y$ is bounded. The exact equation
$s'=-6eu^2$ then gives $\delta\sigma=O_M(\kappa_n)$: its derivative in $Y$ is bounded after extracting the factor $\kappa_n$, and its derivative in $\theta$ is $O(n)$, multiplied by the preceding small $\delta\theta$.
Consequently $\delta x=O_M(\kappa_n)$.

In the transverse variational equation these variations contribute $o_n(1)$ on the fixed window. Finite-interval Gronwall therefore closes the bounds and makes $\delta Y$ converge to the corresponding Weber variation. Changing to the exit section changes the scaled hitting time by $O_M(\kappa_n)$, because $x_\tau$ is bounded away from zero. The resulting exit variation of $\theta$ is bounded, even though $\theta_\tau=O(1/\kappa_n)$.

The physical action also retains the derivative estimate. Put $G=P_n^TP_n$. The frozen identity
$2a(P_n)_\theta=A_nP_n-P_nB_n$ gives

$$
2aG_\theta
=P_n^T(A_n^T+A_n)P_n-B_n^TG-GB_n.
\tag{14}
$$

At the high-gap center, $e-\omega_n/\sqrt3=O(1/n)$ in the fixed normalization $\omega_n=2a_*\alpha n$. Hence
$A_n^T+A_n=O(1/n)$; on the normalized critical window $B_n=O_M(\kappa_n)$, with the actual amplitude change contributing only a smaller term. Thus

$$
G_\theta=O_M(1/n).
$$

The bounded exit-phase variation therefore produces a vanishing derivative error in the physical action. The difference between $J$ and $X^TX$ has the same property directly from its defining formula. This proves

$$
\frac{J_{\mathrm{out}}}{J_{\mathrm{in}}}
\longrightarrow G_M(k,\varphi)
\quad\text{in }C^1_\varphi,
\tag{15}
$$

uniformly in the original input child phase and in the fixed normalized amplitude compact set. Here $G_M$ is the finite-window Weber action gain and $\varphi$ is the normalized transverse input direction. The moving intrinsic sections alter the preceding estimates only by smaller terms.

## First contraction and its child circle

For the full Weber scattering map at speed ratio $k$, the minimum action gain is

$$
m_-(k)=
\left(e^{1/k}-\sqrt{e^{2/k}-1}\right)^2,
\qquad m_+(k)=m_-(k)^{-1}.
$$

At $k=1/8$,

$$
m_-(1/8)<\chi=e^{-4\pi}<m_+(1/8).
\tag{16}
$$

For sufficiently large fixed $M$, the finite-window gain $G_M(k,\varphi)$ retains these strict inequalities. The equation $G_M(k,\varphi)=\chi$ has a regular root: the gain is a nonconstant positive quadratic form on the input unit circle, and an interior level is distinct from its two extremal levels.

Choose one such root and one short direction arc around it. By (15), for every sufficiently large $n$ and every original child angle

$$
\beta=\alpha\theta\in\mathbb R/(2\pi\mathbb Z),
$$

there is a unique exact root in this arc. It depends continuously and periodically on $\beta$. Therefore the data (8) admit a continuous original-child circle of actual first-gap crossings satisfying

$$
J(\Sigma_n^+)=\chi\zeta_n v_n^2
\tag{17}
$$

exactly. The first output speed satisfies

$$
s(\Sigma_n^+)=v_n[1+O_M(\kappa_n)]
\tag{18}
$$

uniformly on this circle.

This is a global circle because the root is selected in one fixed short normalized direction arc and is unique there. No choice of a branch among unrelated roots is made as the child phase goes around.

## Stable flight of the entire circle

The uniform stable-flight theorem gives, for all states in the first-output circle,

$$
\frac{J(\Sigma_{n+1}^-)}{J(\Sigma_n^+)}
=1+O(M^{-1})+o_n(1),
\tag{19}
$$

$$
\frac{s(\Sigma_{n+1}^-)^2}{v_n^2}
=1-2\sqrt3L_n\chi\zeta_n
+O(M^{-1})+o_n(1)
=\rho_n^2+O(M^{-1})+o_n(1).
\tag{20}
$$

The constants are uniform on the phase circle. The first-gap speed change in (18) is absorbed into the vanishing error. The stable theorem retains the exact phase maps and does not replace their large accumulated angles by leading scalar flight times.

The order of parameters is as follows.

1. Fix a sufficiently small tolerance $\delta>0$ so that the desired second speed interval $[1/9,1/7]$ and action interval in (10) have a strict margin.
2. Choose one sufficiently large but finite $M$ for the Weber margins and for the scalar error in (20) to be much smaller than $\delta\rho^2$.
3. Keep $M$ fixed. Choose $n$ sufficiently large for all $o_n(1)$ errors, the area ratio in (3), and the length in (5) to satisfy the same margins.

In particular,

$$
s(\Sigma_{n+1}^-)
=\rho_n v_n[1+O(\delta)]
=k\mathcal S_{n+1}[1+O(\delta)],
\tag{21}
$$

$$
\frac{J(\Sigma_{n+1}^-)}
{s(\Sigma_{n+1}^-)^2}
=\frac{\chi\zeta_n}{\rho_n^2}[1+O(\delta)].
\tag{22}
$$

Equations (7), (21), and (22) give (10). They also close the positive-speed bootstrap for every member of the circle. The fixed $O(M^{-1})$ error is not claimed to vanish merely by taking $n\to\infty$.

## Second contraction from the actual phase degree

Let $N$ denote the winding number of the nonzero physical transverse vector
$(u,u')$ along a closed parameter loop, and $d$ the winding number of the full child angle $\beta$.

On the first input circle, $d=1$. The normalized Floquet direction stays in the short root arc and has winding zero. The real Floquet factor $P_n$ has winding $-n$ over one full child period, with the clockwise rotation convention of Batch 063. Therefore

$$
N=-n
\tag{23}
$$

on this circle.

The actual flow through the first gap and the stable flight preserves both integers. The child amplitude stays positive, $(u,u')$ never vanishes by uniqueness, and all section crossings are transverse. Flow to the section is consequently a homotopy of the corresponding nonzero phase loops.

At $\Sigma_{n+1}^-$, pull the physical vector back by the actual $(n+1)$st Floquet factor. Its winding contribution is $-(n+1)d$. Variations of the other parameters lie in a contractible neighborhood and do not change that contribution. Hence

$$
\boxed{
\deg\left(\frac{Y_{n+1,\mathrm{in}}}
{|Y_{n+1,\mathrm{in}}|}\right)
=N+(n+1)d=1.
}
\tag{24}
$$

This is the degree of the actual second input direction, not an approximate flight phase.

For $k_2$ in the compact interval $[1/9,1/7]$, the Weber minimum gain is uniformly below $\chi$ and its maximum is uniformly above $\chi$. Choose $M$ large enough that the finite-window transfer has the same strict margins uniformly in this interval. Its two singular values are distinct.

Let $h_M(k_2)$ be a continuously oriented right singular vector for the smaller singular value. Such a choice exists over the parameter interval because it is contractible. Although the actual $k_2$ varies along the first-gain circle, subtracting the angle of $h_M(k_2)$ does not change the degree in (24).

The resulting relative input direction therefore attains both the minimizing direction and its perpendicular maximizing direction. By uniform local convergence, the actual second gain is strictly below $\chi$ at the first point and strictly above $\chi$ at the second. It is continuous on the same actual first-gain circle. The intermediate value theorem supplies at least one state with

$$
J(\Sigma_{n+1}^+)=\chi J(\Sigma_{n+1}^-).
$$

That state already satisfies the first contraction and all intervening equations. This completes the proof of (8)--(10).

## Why the degree argument stops here

The construction uses the freedom left after one exact gain condition. The second condition selects a subset of that circle. No connected winding circle of completed pairs is produced.

There is a local reason to expect its loss. In a compact critical-speed interval where $\chi$ remains strictly between the two Weber extremal gains, the normalized input directions satisfying a gain condition lie in disjoint short neighborhoods of regular Weber root graphs. Those root graphs have real angle lifts over the speed interval. For sufficiently high gaps the exact gain locus stays in the same neighborhoods.

Consequently, for any closed loop of completed pairs within these regular-root neighborhoods, each normalized input direction has winding zero. At the two gaps this would require simultaneously

$$
N=-nd,\qquad N=-(n+1)d.
$$

Thus $d=N=0$ on such a completed loop. This does not rule out folded sets, disconnected choices, or a covering relation using variation of the scalar parameters. It explains why the one-circle proof above supplies a finite pair but no immediate induction.

## Scope

The new gap asymptotic fixes the relative scales of successive critical crossings. The stable-flight estimate transports every point of the first-gain circle with the original phases and full feedback. The phase-degree argument then proves two exact successive contractions on one nonzero trajectory.

The output after the second gap remains at a critical action scale relative to its speed; no coasting conclusion from Batch 062 is imposed on it. To obtain infinite escape, one still needs a compatible sequence in the full section state, with a construction that survives the loss of the winding circle after two gain constraints. A universal exclusion would need an obstruction to that remaining mechanism.

Neither result is proved here. There is no claim of an infinite escaping trajectory, of universal bounded-child nonescape, or of a resolution of the higher-rank quantum BFSS spectral problem.
