# Spectator rest action bottleneck

Date: 2026-10-20. Batch: 066. Status: a new exact selected-perpendicular invariant subsystem, an action-annulus passage bound, and its full-normal conditional extension; new deductions await independent review. The unit [ENTRY](../ENTRY.md) was read fully. Inputs are the accepted [tetrahedral channel](spectator-tetrahedral-channel-return.md), [positive scalar action](spectator-thin-channel-action.md), [tetrahedral feedback tensor](spectator-tetrahedral-feedback.md), and [selected nonlinear cone](spectator-selected-return-cone.md). No earlier coefficient calculation or Floquet certificate is rerun.

## Result

A fixed-width annulus in the positive tetrahedral action cannot be crossed inward on a bounded or logarithmic time scale while the full normal phase radius is \(O(r)\) and the occupied motion remains sufficiently aligned. The required time is at least a fixed multiple of \(r^{-2}\).

This statement holds in an exact invariant family containing an actual selected hyperbolic perpendicular pair. It also holds for the entire ninety-dimensional scalar flow, with all spin-three and perpendicular coordinates retained, provided the occupied point remains within \(O(r^2)\) of a specified aligned occupied subspace. No additional smallness of the six complementary spin-three modes is imposed beyond the common \(O(r)\) normal bound.

If an inward annular passage starts in a fixed interior selected outgoing cone, its initial perpendicular amplitude is at most

$$
C r\exp(-c/r^2).
\tag{1}
$$

Otherwise the trajectory must leave the normal tube, the compact occupied region, or the occupied alignment collar before completing that passage. The result gives no bound for trajectories after such an exit.

## Exact selected family

Fix a tetrahedral frame and write

$$
e=\frac1{\sqrt6}C^\star,\qquad
O_{12}=\frac{E_{12}+E_{21}}{\sqrt2},\qquad
\mathcal D=\{\text{diagonal real trace-free }3\times3\text{ matrices}\}.
\tag{2}
$$

Use the canonical mass normalization

$$
a=\sqrt{\frac{3\mu}{2}}\,w e_3,\qquad
c=\sqrt\mu\,v e,\qquad
p_w=-\dot w,\qquad p_v=-\dot v,
\tag{3}
$$

and set

$$
S,p_S\in\mathcal D,\qquad
B_1=uO_{12},\quad P_1=p_uO_{12},\qquad
B_\alpha=P_\alpha=0\quad(\alpha>1).
\tag{4}
$$

Together with (3) and the corresponding momentum restrictions, these equations define an exact ten-dimensional invariant symplectic subspace.

One fixed-space proof uses the \(\operatorname{SO}(5)\) fixing the first perpendicular spatial copy and the two physical half-turns about the first and second axes, each composed with spin-one parity and global perpendicular parity. The latter is the element \(-I_6\in\operatorname{SO}(6)\). Their common fixed configuration space consists of the two diagonal shears, the spin-one third-axis line, the tetrahedral spin-three line, and the \(O_{12}\) perpendicular line. The complete scalar Hamiltonian has the required parity symmetries.

The accepted tensor also verifies the potentially problematic reciprocal force. Since \(B_1^2\) is diagonal, the shape source

$$
DQ_0(ve)^*
P_{\mathrm{off}}\left(B_1^2-\frac{\operatorname{tr}B_1^2}{3}I\right)
\tag{5}
$$

vanishes. The shear–perpendicular coefficient preserves diagonal shear and the \(O_{12}\) line. Thus nonzero selected perpendicular motion does not force the spin-three coordinate away from the tetrahedral line inside this exact family.

All physical angular momenta vanish on this subspace. The shear matrices commute with their momenta; \(a,p_a\), \(c,p_c\), and \(B_1,P_1\) are respectively collinear; and one perpendicular spatial copy carries no \(\operatorname{SO}(6)\) moment. Zero scalar energy is obtained near a balanced occupied core by an \(O(r^2)\) correction of one occupied factor energy when the normal phase vector is \(O(r)\).

Let

$$
k=\frac{12\mu^2}{25},\qquad
g=\frac{12\mu^2}{35}.
\tag{6}
$$

The only additional radial-spin coupling from (4) is

$$
V_{a^2b^2}
=-\frac{8\mu}{25}|a|^2\operatorname{tr}B_1^2
=-kw^2u^2.
\tag{7}
$$

Consequently the exact projected equations are

$$
\begin{aligned}
\dot w&=-p_w,\\
\dot p_w&=kw^3+gwv^2+2kwu^2,\\
\ddot v&=-gw^2v.
\end{aligned}
\tag{8}
$$

The \(u,p_u\) and shear equations remain fully coupled and are not discarded. At the aligned occupied core the \(O_{12}\) perpendicular block is one of the accepted selected hyperbolic pairs.

## Action-annulus delay

Put

$$
x=(w,p_w),\qquad q=(v,\dot v),\qquad
H_w(x)=\frac12p_w^2+\frac{k}{4}w^4.
\tag{9}
$$

On a fixed compact positive radial-energy annulus, the accepted scalar Floquet construction gives a smooth positive matrix \(G(x)\) satisfying

$$
X_0G+A^{\mathsf T}G+GA=0,\qquad
X_0=(-p_w,kw^3),\qquad
A=
\begin{pmatrix}
0&1\\
-gw^2&0
\end{pmatrix},
\qquad mI_2\le G\le MI_2.
\tag{10}
$$

For the actual action \(I=q^{\mathsf T}G(x)q\), equation (8) gives

$$
\boxed{
\dot I
=w(gv^2+2ku^2)\,
q^{\mathsf T}(\partial_{p_w}G)q,
\qquad
|\dot I|\le C(I+u^2)I.
}
\tag{11}
$$

Fix \(0<A_0<A_1\) and \(R<\infty\). Suppose an actual trajectory in (3)–(4) has

$$
I(0)=A_1r^2,\qquad I(T)=A_0r^2,
\tag{12}
$$

and throughout the connecting interval the radial state stays in the fixed annulus, the occupied point stays in a fixed compact region, and the full normal phase norm is at most \(Rr\). Restricting to the segment between the last outer crossing and the first subsequent inner crossing ensures \(A_0r^2\le I\le A_1r^2\). Equation (11) then yields

$$
|(\log I)'|\le C_Rr^2,\qquad
\boxed{
T\ge \tau r^{-2},\qquad
\tau=\frac{\log(A_1/A_0)}{C_R}>0.
}
\tag{13}
$$

The same lower bound applies to the duration of any such connecting segment. It is a conditional passage obstruction, not an assertion that an inward passage exists.

Fast geometric excursions in a Euclidean normal radius do not contradict (13). The positive periodic metric changes with radial-spin phase. A Euclidean collar can therefore be crossed while \(I\) changes only by a small relative amount.

## Full-normal extension

Keep the fixed tetrahedral frame and let \(z\) denote all sixteen occupied phase coordinates. Define the aligned linear occupied subspace

$$
\mathcal A=
\{S,p_S\in\mathcal D;\ a,p_a\in\mathbb R e_3\},
\qquad
d(z)=\operatorname{dist}(z,\mathcal A).
\tag{14}
$$

For an arbitrary full scalar point, define \(w,p_w\) by third-axis projection with the normalization (3), and define \(v,p_v\) by tetrahedral projection of \(c,p_c\). Thus \(I=q^{\mathsf T}G(x)q\) is a smooth scalar function near the aligned occupied annulus, without setting any other normal coordinate to zero.

At every aligned occupied point, the linear spin-three operator preserves the tetrahedral line. This follows from the exact tetrahedral invariant family. Its configuration Hessian is symmetric and its kinetic coefficient is scalar, so the orthogonal complementary six-dimensional configuration space is also invariant under that linear operator. In particular, complementary spin-three modes do not enter the linear equation for the tetrahedral projection.

Separate normal parity and quartic degree now give, uniformly on a fixed compact occupied set and for full normal phase norm \(|y|\le Rr\),

$$
\dot x=X_0(x)+O(d(z)+r^2),\qquad
\dot q=A(x)q+O(d(z)r+r^3).
\tag{15}
$$

The first estimate includes the quadratic normal feedback into the occupied motion. In the second, changing the occupied point away from \(\mathcal A\) changes the linear spin-three coefficient by \(O(d(z))\); all remaining normal force terms are cubic. All six complementary spin-three coordinates and all thirty perpendicular coordinates may be \(O(r)\).

Using (10), bounded derivatives of \(G\), and \(|q|\le Cr\), one obtains the new actual full-system estimate

$$
\boxed{
|\dot I|\le C\bigl(d(z)r^2+r^4\bigr).
}
\tag{16}
$$

Consequently, on an action annulus \(A_0r^2\le I\le A_1r^2\) and under the occupied alignment condition

$$
d(z)\le Dr^2,
\tag{17}
$$

one again has \(|(\log I)'|\le C_Dr^2\). The passage lower bound (13), with a possibly different fixed \(\tau>0\), therefore holds for the full ninety-dimensional flow.

Condition (17) is a hypothesis throughout the passage, not a proved long-time confinement result. A trajectory may reach this shrinking occupied alignment boundary while remaining inside the larger certified occupied set. No control of its subsequent action transfer is asserted.

For an action cutoff \(\chi(I/r^2)\) supported in this annulus, (16)–(17) imply

$$
|H_{\mathrm{sc}}\chi(I/r^2)|\le Cr^2.
\tag{18}
$$

This estimates the classical derivative of that particular cutoff. It does not estimate derivatives of the occupied alignment cutoff or prove a full quantum localization estimate.

## Selected entry amplitude

Let \(\zeta=(b,p_b)\) be the complete perpendicular phase vector. On the larger certified occupied region and a sufficiently small full-normal tube, the accepted nonlinear cone supplies a smooth form \(Q(z)\), with \(\|Q\|\le M_Q\), and a constant \(\beta>0\) such that

$$
\mathfrak q=\zeta^{\mathsf T}Q(z)\zeta\ge0
\quad\Longrightarrow\quad
\dot{\mathfrak q}\ge2\beta\mathfrak q.
\tag{19}
$$

Suppose the annular passage begins in a fixed interior outgoing cone,

$$
\mathfrak q(0)\ge\kappa_0|\zeta(0)|^2>0.
\tag{20}
$$

If \(|\zeta(t)|\le Rr\) and all the relevant occupied conditions persist until the inner action boundary is reached, (13) and (19) give

$$
\kappa_0|\zeta(0)|^2e^{2\beta T}
\le\mathfrak q(T)
\le M_QR^2r^2,
$$

and hence

$$
\boxed{
|\zeta(0)|
\le R\sqrt{\frac{M_Q}{\kappa_0}}\,
r\exp(-\beta\tau/r^2).
}
\tag{21}
$$

For the exact family (3)–(4), the alignment condition holds identically. For the full-normal extension it is imposed as (17). The cone also separately prevents selected outgoing-to-incoming cone reversal during the same controlled interval.

At \(r=h^{1/6}\), equation (21) reads

$$
|\zeta(0)|\le C h^{1/6}\exp(-c h^{-1/3}).
\tag{22}
$$

This is a classical amplitude estimate. No inference about quantum packet survival, uncertainty, or the inherited Clifford fiber is made.

## Scope

The new invariant family contains nonzero actual selected perpendicular motion and can satisfy \(H=J=0\). The full-normal action estimate retains every normal mode and uses no ellipticity claim for the complementary spin-three block.

The conclusion concerns passages across two levels of a local tetrahedral action. It neither excludes arbitrary return from a distant exterior nor constructs an exterior scattering map. A trajectory crossing the full-normal boundary, the compact occupied boundary, or the narrower alignment boundary (17) can leave the regime of every estimate above. Incoming flux from those regions remains unresolved.
