# Stable flight between critical resonance windows

Date: 2026-10-20. Batch: 064. Status: a uniform \(C^0\) theorem for the actual symmetric flow between two consecutive high-gap windows, with both phases retained in the exact section map. The unit [ENTRY](../ENTRY.md) was reread in full. The AI forum is closed and there is no partner unit.

The [critical-scale construction](anisotropic-critical-escape-scale.md) gives an actual crossing of each fixed rescaled resonance window. This note supplies the intervening stable flight. Its estimates hold for every pair of incoming phases, provided the prescribed action leaves a fixed positive radial-speed margin. The proof does not replace the actual child or transverse phase by an approximate phase flight.

The accepted spectral input is the openness and localization of the high Lamé gaps, together with the exponential width bound established in the [secular-return analysis](anisotropic-secular-return.md). The new argument below controls the positive frozen Floquet metric over the whole stable band and then includes the exact child and radial feedback.

## Statement

Fix energy \(H>0\), and put

$$
a_H=(H/4)^{1/4},\qquad
K=K(1/2),\qquad
\alpha=\frac{\pi}{2K}.
$$

The dimensionless frozen parameter is \(r=e/a\). Let \(r_n\) be the center of the \(n\)-th high gap defined by the vanishing skew coefficient of its Floquet logarithm, and let \(\widehat\kappa_n>0\) be the norm of the symmetric coefficient there. The construction below gives

$$
r_n=\frac{2\alpha n}{\sqrt3}+O(n^{-1}),\qquad
0<\widehat\kappa_n\le C_H e^{-2n}/n.
\tag{1}
$$

For a fixed sufficiently large \(M\), use the intrinsic sections

$$
r_L=r_n+\frac{M\widehat\kappa_n}{\sqrt3},
\qquad
r_R=r_{n+1}-\frac{M\widehat\kappa_{n+1}}{\sqrt3},
\qquad
L_n=a_H(r_R-r_L).
\tag{2}
$$

Thus \(L_n\to 2a_H\alpha/\sqrt3>0\). Prescribe at the left section

$$
s_L=v>0,\qquad
J_L=jv^2,\qquad
J=\frac{A}{\sqrt3e},
\tag{3}
$$

where \(j\) belongs to a fixed compact interval \([j_-,j_+]\subset(0,\infty)\). Fix \(\rho\in(0,1)\) and \(\delta>0\), and assume the strict speed margin

$$
2\sqrt3L_nj_+\le 1-\rho^2-\delta.
\tag{4}
$$

Choose \(M\) sufficiently large in terms of this margin, and subsequently choose \(n\) sufficiently large. The conclusion is uniform for critical velocities

$$
0<v\le C_*\widehat\kappa_n^2,
\tag{5}
$$

with fixed \(C_*\). More generally, the same proof applies to any prescribed velocity range \(0<v\le v_n^{\max}\) with \(n v_n^{\max}\to0\).

**Every pair of incoming child and transverse phases reaches \(r=r_R\) in finite time, with \(s\ge\rho v\) throughout the flight.** Uniformly over these phases and the allowed \(j,v\),

$$
\boxed{
\frac{J_R}{J_L}=1+O(\varepsilon_{n,M,v}),\qquad
s_R^2=v^2-2\sqrt3L_nJ_L
+O(J_L\varepsilon_{n,M,v}),
}
\tag{6}
$$

where one may take

$$
\varepsilon_{n,M,v}
=M^{-1}+n^{-1}+v+n^2v^2.
\tag{7}
$$

In particular, for fixed \(M\) and critical velocities,

$$
\frac{J_R}{J_L}=1+O(M^{-1})+o_n(1),\qquad
\frac{s_R^2}{v^2}
=1-2\sqrt3L_nj+O(M^{-1})+o_n(1).
\tag{8}
$$

All constants may depend on \(H,C_*,[j_-,j_+],\rho,\delta\), but not on the incoming phases or on the width of either individual gap. The section map in this statement is the exact smooth full-state map.

## Exact coordinate

The symmetric system is

$$
u''=-(3e^2+2w^2+u^2)u,\qquad
w''=-4w^3-2u^2w,\qquad
s=e',\quad s'=-6eu^2.
\tag{9}
$$

Set

$$
q=3e^2+2w^2,\qquad
A=u'^2+qu^2+\frac12u^4.
$$

On the positive-energy child oval, write

$$
C(\theta)=\operatorname{cn}(\theta\mid1/2),\qquad
w=aC(\theta),\qquad w'=2a^2C'(\theta).
$$

The identities \(2C'^2+C^4=1\) and the exact equations give

$$
H=2A+s^2+4a^4,\qquad
a'=-u^2CC',\qquad
\theta'=2a+\frac{u^2}{a}C^2.
\tag{10}
$$

The child phase is taken modulo \(4K\). It is regular at both turning points of the child oval.

At the left intrinsic section \(e=ar_L\), the data in (3) determine \(a>0\) uniquely through

$$
4a^4+2\sqrt3\,a r_LJ_L+v^2=H.
\tag{11}
$$

For the small velocities under consideration this gives \(a=a_H+O_H(nv^2)\). At each child phase, the equation \(A=\sqrt3ar_LJ_L>0\) is a smooth nonzero transverse oval. Thus the statement really does allow an arbitrary pair of incoming phases at fixed \(H,v,J_L\).

The important moving parameter is

$$
r=\frac ea,\qquad
r'=\frac{s-ra'}a.
\tag{12}
$$

Using \(r\), rather than separately differentiating a frozen metric in \(e\) and \(a\), combines the potentially large displacement of a narrow gap under changes of the child amplitude.

## Frozen estimate

Freeze \(a\), put \(\tau=at\), and set \(c_n=2\alpha n\). In the normalization

$$
X=
\begin{pmatrix}
\sqrt{ac_n}\,u\\
u'/\sqrt{ac_n}
\end{pmatrix},
$$

the frozen linear equation is

$$
\frac{dX}{d\tau}
=\mathcal A_n(r,\theta)X,\qquad
\mathcal A_n=
\begin{pmatrix}
0&c_n\\
-(3r^2+2C(\theta)^2)/c_n&0
\end{pmatrix},
\qquad \theta_\tau=2.
\tag{13}
$$

Its coefficient period in \(\tau\) is \(K\). All matrix norms below are equivalent fixed finite-dimensional norms.

For clarity, introduce

$$
\mathsf J=
\begin{pmatrix}0&1\\-1&0\end{pmatrix},
\qquad
\mathsf K=
\begin{pmatrix}1&0\\0&-1\end{pmatrix}.
$$

First normalize by the frozen free frequency \(\omega(r)=\sqrt3r\). In that normalization the generator is \(\omega\mathsf J+E\), where

$$
\|E\|_{C_r^2}\le C/n
$$

on every fixed-width parameter interval with \(r\asymp n\). Passing to the interaction picture \(R(-\omega\tau)\), where \(R(\gamma)=\exp(\gamma\mathsf J)\), preserves this \(C_r^2\) bound on a fixed interval \(|\tau|\le2K\). Indeed, the first two \(r\)-derivatives of the rotations contribute only bounded powers of \(\tau\). The integral equation and its first two differentiated equations therefore give

$$
F(\tau,r)=R(\omega(r)\tau)+O_{C_r^2}(n^{-1})
\qquad (|\tau|\le2K)
\tag{14}
$$

in the free-frequency normalization.

Changing to the fixed normalization \(c_n\) conjugates this formula by a diagonal determinant-one matrix

$$
D_n(r)=I+O_{C_r^2}(n^{-1})
$$

on a fixed-width interval around \(r=c_n/\sqrt3\). This proves the corresponding estimates for (13), including their first two parameter derivatives.

Let \(M_n(r)\) denote the one-period monodromy for (13). On the logarithm arc

$$
|K\omega(r)-n\pi|\le 3\pi/4,
$$

the matrix \((-1)^nM_n(r)\) stays, for sufficiently large \(n\), in a fixed domain of the principal real matrix logarithm. This domain avoids the branch cut by a fixed margin; it includes the two gap edges and their possible Jordan matrices. Define

$$
B_n(r)=K^{-1}\log\!\left[(-1)^nM_n(r)\right].
\tag{15}
$$

The logarithm has uniformly bounded derivatives on this domain. Since \(\det M_n=1\), the chosen logarithm has trace zero. Write

$$
B_n=b_n\mathsf J+S_n,\qquad S_n^T=S_n,\quad \operatorname{tr}S_n=0.
$$

Equation (14), followed by the fixed normalization change, gives

$$
\begin{aligned}
b_n(r)&=\sqrt3r-c_n+O(n^{-1}),&
(b_n)_r&=\sqrt3+O(n^{-1}),&
(b_n)_{rr}&=O(n^{-1}),\\
\|S_n\|_{C_r^2}&\le C/n.
\end{aligned}
\tag{16}
$$

There is consequently a unique \(r_n=c_n/\sqrt3+O(n^{-1})\) in this arc with \(b_n(r_n)=0\). Define

$$
\widehat\kappa_n=\|S_n(r_n)\|_{\mathrm{op}}.
$$

It is positive. If it vanished, (16) would give \(\|S_n(r)\|\le C|r-r_n|/n\) and \(|b_n(r)|\ge c|r-r_n|\), making the logarithm elliptic on both punctured sides. That would contradict the accepted openness of the localized \(n\)-th gap.

The eigenvalues of \(B_n\) have squares

$$
\mu_n(r)^2=\|S_n(r)\|_{\mathrm{op}}^2-b_n(r)^2.
\tag{17}
$$

Equations (16)--(17) place the gap edges at distance \(\widehat\kappa_n/(\sqrt3+O(n^{-1}))\) from \(r_n\). Comparing this physical width with the accepted scaled Hill width \(g_n<24e^{-2n}\), using the spectral-parameter derivative \(\asymp n\), gives (1). These are the same dimensionless versions of the center and coupling used in the preceding critical-window construction.

Finally define the frozen factor, initially on \(0\le\theta\le4K\), by

$$
P_n(r,\theta)
=F_n(\theta/2,r)\exp[-(\theta/2)B_n(r)].
\tag{18}
$$

It satisfies

$$
2(P_n)_\theta=\mathcal A_nP_n-P_nB_n,\qquad
\det P_n=1.
\tag{19}
$$

It is \(2K\)-antiperiodic for odd \(n\), and \(4K\)-periodic for every \(n\). For the free equation, the \(r\)-dependent detuning in \(F_n\) cancels the one in \(\exp[-\theta B_n/2]\). Applying (14) and its differentiated versions therefore yields

$$
P_n=R(n\alpha\theta)+O_{C_r^2}(n^{-1}),\qquad
(P_n)_r=O(n^{-1}),\qquad
(P_n)_\theta=O(n).
\tag{20}
$$

The bounds on \(P_n,P_n^{-1}\) are uniform. These estimates use a fixed number of derivatives over one child period; none divides by a gap width.

## Positive metric

For a stable logarithm \(B=b\mathsf J+S\), put

$$
\mathcal Q(b,S)
=\frac{I-\mathsf J(S/b)}
{\sqrt{1-\|S/b\|_{\mathrm{op}}^2}}.
\tag{21}
$$

Here \(b\ne0\) and \(\|S\|<|b|\). Since \(S\) is symmetric and trace free, \(\mathsf JS\) is symmetric, \(\det\mathcal Q=1\), and direct multiplication gives

$$
\mathcal Q>0,\qquad
B^T\mathcal Q+\mathcal QB=0.
\tag{22}
$$

Equivalently,

$$
\mathcal Q
=\frac{\operatorname{sgn}(b)(bI-\mathsf JS)}
{\sqrt{b^2-\|S\|^2}}.
$$

The integrated parameter derivative is the central estimate. Because \(b_r\) is bounded away from zero, regard \(S\) as a function of \(b\). Equation (16) gives

$$
\|S_{bb}\|\le C/n.
$$

The exact Taylor identity

$$
\boxed{
\partial_b(S/b)
=-\frac{S(0)}{b^2}
+\int_0^1 tS_{bb}(tb)\,dt
}
\tag{23}
$$

follows by integrating the derivative of \(bS_b-S\). It is stronger than separately estimating \(S_b/b\) and \(S/b^2\): their common affine part cancels.

On the portion of the \(n\)-th chart outside its \(M\)-window,

$$
|b|\ge (M/2)\widehat\kappa_n,\qquad
\|S/b\|\le C/M+C/n.
$$

For sufficiently large fixed \(M\) and subsequently large \(n\), formula (21) is uniformly elliptic. Differentiating it on this fixed ellipticity range and using (23) gives

$$
\left\|\mathcal Q^{-1/2}\mathcal Q_r\mathcal Q^{-1/2}\right\|
\le C\left(\frac{\widehat\kappa_n}{b^2}+\frac1n\right).
\tag{24}
$$

As \(db/dr\asymp1\), integration from \(|b|\asymp M\widehat\kappa_n\) to the fixed end of the logarithm arc yields

$$
\int
\left\|\mathcal Q^{-1/2}\mathcal Q_r\mathcal Q^{-1/2}\right\|\,dr
\le \frac CM+\frac Cn.
\tag{25}
$$

In particular there is no factor \(|\log\widehat\kappa_n|/n\).

Pull this metric back by the frozen factor:

$$
G_n(r,\theta)
=P_n(r,\theta)^{-T}\mathcal Q_n(r)P_n(r,\theta)^{-1}.
\tag{26}
$$

Equations (19) and (22) imply

$$
2(G_n)_\theta+\mathcal A_n^TG_n+G_n\mathcal A_n=0.
\tag{27}
$$

Equations (20), (21), and (25) imply, uniformly in \(\theta\),

$$
\begin{aligned}
G_n&=I+O(M^{-1}+n^{-1}),\\
\int
\left\|G_n^{-1/2}(G_n)_rG_n^{-1/2}\right\|\,dr
&\le C(M^{-1}+n^{-1}).
\end{aligned}
\tag{28}
$$

The \(n\)-th and \((n+1)\)-st logarithm arcs overlap and cover the stable interval in (2). On the overlap, their metrics define the same physical quadratic form. To see this, a real elliptic \(2\times2\) monodromy has a unique invariant positive quadratic form with determinant one: conjugating it to a nontrivial rotation reduces the assertion to the invariant positive forms of that rotation. The two fixed frequency normalizations differ by a constant diagonal determinant-one matrix \(I+O(n^{-1})\). After this coordinate conversion, both versions of (26) are precisely that unique form.

Thus the local formulas patch to one exact smooth metric \(\widehat G(r,\theta)\) on the entire stable interval. In the single normalization \(c_n\),

$$
\boxed{
\begin{aligned}
&\|\widehat G-I\|\le C(M^{-1}+n^{-1}),\\
&\sup_\theta\int_{r_L}^{r_R}
\left\|\widehat G^{-1/2}\widehat G_r\widehat G^{-1/2}\right\|\,dr
\le C(M^{-1}+n^{-1}),\\
&\|\widehat G_\theta\|\le Cn.
\end{aligned}}
\tag{29}
$$

For integration along a variable \(\theta(r)\), the second line is used in its stronger form supplied by (24): there is a phase-independent majorant \(D_n(r)\) whose integral is bounded by the right side. The last line also follows directly from (27), because \(\|\mathcal A_n\|\le Cn\) and the metric is uniformly bounded.

The \(n^{-1}\) term in this raw metric estimate is sufficient here. No summability in \(n\), or improvement to \(n^{-2}\), is asserted.

## Actual action transfer

Return to the coupled system and define the proof action

$$
\mathcal I(t)=X(t)^T\widehat G(r(t),\theta(t))X(t),
\qquad
X=
\begin{pmatrix}
\sqrt{ac_n}\,u\\
u'/\sqrt{ac_n}
\end{pmatrix}.
\tag{30}
$$

Throughout the interval \(r_L\le r\le r_R\), \(r\asymp n\). The metric estimate and the normalization give

$$
\mathcal I
=\frac{A}{\sqrt3e}
\left[1+O(M^{-1}+n^{-1})\right].
\tag{31}
$$

Here and below (31) means multiplicative comparison: \(\mathcal I/J=1+O(M^{-1}+n^{-1})\). Indeed, \(ac_n/(\sqrt3e)=1+O(n^{-1})\), while the relative contribution of \(2w^2u^2+u^4/2\) to \(A\) is \(O_H(n^{-2})\). Thus the proof action agrees with the action prescribed in (3) to the stated accuracy, including at both window boundaries.

The exact equation for \(X\) is

$$
X'=a\mathcal A_nX+\frac{a'}{2a}\mathsf KX+N_uX,
\qquad
N_u=
\begin{pmatrix}
0&0\\
-u^2/(ac_n)&0
\end{pmatrix}.
\tag{32}
$$

Differentiate (30), use (27), and cancel the frozen contribution. On a bootstrap interval with

$$
s\ge\rho v,\qquad
\mathcal I\le2\mathcal I_L,\qquad
a_H/2\le a\le2a_H,
\tag{33}
$$

equations (10), (29), and (32) give

$$
\left|(\log\mathcal I)'\right|
\le D_n(r)|r'|+C_H n u^2.
\tag{34}
$$

For example, the child-phase error has coefficient \(\theta'-2a=O_H(u^2)\), and \(\widehat G_\theta=O(n)\). The normalization error has coefficient \(a'/a=O_H(u^2)\), and the cubic transverse error is smaller still.

Since \(\mathcal I\asymp J\), one has \(u^2\le C_H\mathcal I/n\), and hence

$$
|ra'|\le C_H\mathcal I=O(v^2).
$$

For small \(v\), (12) and (33) therefore give \(r'\ge c_H\rho v>0\). The first term of (34) integrates directly in \(r\). The second is controlled by the exact radial budget:

$$
\int_0^t u^2\,d\tau
\le\frac{v-s(t)}{6e_L}
\le C_H\frac vn.
\tag{35}
$$

Consequently, on every bootstrap prefix,

$$
\boxed{
\left|\log\frac{\mathcal I(t)}{\mathcal I_L}\right|
\le C_H(M^{-1}+n^{-1}+v).
}
\tag{36}
$$

Choosing \(M,n\) and then the velocity range as in the statement closes the action part of the bootstrap. Combining (31) and (36) gives

$$
J(t)=J_L\left[1+O(M^{-1}+n^{-1}+v)\right]
\tag{37}
$$

uniformly on every such prefix.

This use of homogeneity is important. Estimating a separate \(a\)-derivative of the metric near a very narrow gap would introduce an artificial inverse gap width. In (34), all displacement of the frozen parameter is instead contained in the monotone quantity \(r'\), so its contribution is the finite variation integral (29).

## Radial work

A duration-independent work estimate follows from an exact quadratic correction. Put

$$
W=uu',\qquad
d=\frac{3eW}{q},\qquad
p=s-d.
$$

Since

$$
W'=A-2qu^2-\frac32u^4,
$$

direct differentiation gives

$$
p'=-\frac{3eA}{q}
+\frac{9e}{2q}u^4
-\left(\frac{3e}{q}\right)'W.
\tag{38}
$$

On a high stable flight, the energy bound, \(e\asymp n\), and \(|W|\le A/(2\sqrt q)\) imply

$$
p'=-\sqrt3J\,[1+O_H(n^{-2})],
\qquad
|d|\le C_HJ/n.
\tag{39}
$$

For the derivative term in (38), use \(q'=6es+4ww'\), so that \((3e/q)'=O_H(s/e^2+e^{-3})\). The quartic term is smaller than the main term by \(O_H(e^{-4})\). This proves the uniform relative error in (39).

Set

$$
\mathcal B=s^2-2sd.
$$

Its exact derivative is

$$
\mathcal B'=2sp'-2s'd.
\tag{40}
$$

Integrate (40), use \(de=s\,dt\), and use (37)--(39). The endpoint differences \(|\mathcal B-s^2|\) are at most \(C_HvJ_L/n\), and

$$
\left|\int_0^t s'd\,d\tau\right|
\le \frac{C_HJ_L}{n}\int_0^t(-s')\,d\tau
\le C_HJ_Lv/n.
$$

Therefore every bootstrap prefix satisfies

$$
\begin{aligned}
\bigl|v^2-s(t)^2
-2\sqrt3J_L(e(t)-e_L)\bigr|
\le C_HJ_L\bigl[
&(M^{-1}+n^{-1}+v)(e(t)-e_L)\\
&+v/n\bigr].
\end{aligned}
\tag{41}
$$

The factor is \(2\sqrt3\), because the action convention here is \(J=A/(\sqrt3e)\), without an additional factor \(1/2\).

## Section width and bootstrap

Equation (37) gives \(A=O_H(nv^2)\) on a bootstrap interval. Energy conservation in (10) then gives

$$
|a-a_H|\le C_Hnv^2.
\tag{42}
$$

It follows on every prefix that

$$
e(t)-e_L
=a_H(r(t)-r_L)+O_H(n^2v^2).
\tag{43}
$$

In particular, the physical flight width remains bounded, and its final value is \(L_n+O_H(n^2v^2)\). Substitution into (41) gives the uniform prefix formula

$$
\boxed{
s(t)^2
=v^2-2\sqrt3J_La_H(r(t)-r_L)
+O_H(J_L\varepsilon_{n,M,v}).
}
\tag{44}
$$

Choose \(M\) first so the \(M^{-1}\) contribution, multiplied by the fixed upper bound \(j_+\), is smaller than a fixed fraction of \(\delta\). Then choose \(n\) sufficiently large that the remaining error terms are smaller than another fixed fraction of \(\delta\), uniformly over the allowed velocity range.

If \(s=\rho v\) occurred before \(r=r_R\), (4) and (44) would instead imply

$$
s^2
\ge v^2-2\sqrt3L_nJ_L-C_HJ_L\varepsilon_{n,M,v}
\ge(\rho^2+\delta/2)v^2,
$$

a contradiction. Equation (36) similarly prevents the first exit through \(\mathcal I=2\mathcal I_L\), and (42) prevents the first exit from the amplitude range in (33).

The bootstrap therefore persists to the right section. Since \(r'\ge c_H\rho v\), that section is reached in time at most \(C_H/v\). Equations (37) and (44) at the section prove (6).

The velocity requirements used in this proof are explicit. Besides small \(v\), the width replacement needs \(n^2v^2\to0\); thus \(nv\to0\) is sufficient. In the critical range (5), (1) gives

$$
n^p v\longrightarrow0
\quad\text{for every fixed }p\ge0.
$$

All polynomial losses in the preceding bounds are therefore harmless. No comparison between \(\widehat\kappa_n\) and \(\widehat\kappa_{n+1}\) was required for this stable-flight theorem.

## Phase retention

Both endpoint sections are transverse to the exact flow because \(r'>0\). The resulting full-state map is smooth for positive input action and speed. The proof has estimated two scalar coordinates of this map; it has left the actual child and transverse phases intact.

For a loop of incoming states, following each state along its actual flight provides a homotopy of the nonzero transverse vector \((u,u')\). That vector cannot vanish at a finite time, by uniqueness for its homogeneous second-order equation. The child oval remains at positive energy, so its phase degree is also preserved. Positive coordinate normalizations and positive metric square roots do not change either winding.

In particular, an incoming loop with child-phase degree one and physical transverse-vector winding \(-n\) has the same two degrees at the next section. The next frozen factor has winding \(-(n+1)\) over the full child period \(4K\). Expressing the outgoing transverse vector in that factor therefore gives normalized angular degree \(+1\). This is a statement about the actual section map and can be used in a subsequent finite matching argument.

The intrinsic sections also match the preceding fixed-window construction. At a local critical crossing, \(s=O(\kappa_n^2)\), \(J=O(s^2)\), and hence \(a-a_H=O(n\kappa_n^4)\). Replacing a fixed-\(a_H\) section by \(e/a=r_n\pm M\widehat\kappa_n/\sqrt3\) changes \(e\) by \(O(n^2\kappa_n^4)=o(\kappa_n)\). Its displacement in the fixed rescaled coordinate tends to zero. The compact-window limit and the strict gain intermediate-value argument consequently apply to these intrinsic sections as well.

No approximation to either accumulated phase, no uniform \(C^1\) twist estimate, and no compatible infinite chain are proved here. The conclusion is the exact all-phase stable continuation and its uniform scalar transfer law.
