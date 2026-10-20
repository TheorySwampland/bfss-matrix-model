# Critical gain strip and conditional phase covering

Date: 2026-10-20. Batch: 065. The unit [ENTRY](../ENTRY.md) was reread in full.

There are two different conclusions in this note. The actual local transition and stable-flight theorems of [Batch 063](anisotropic-critical-escape-scale.md) and [Batch 064](anisotropic-critical-stable-flight.md) produce a positive-width phase strip whose normalized speed and action return to the interior of a fixed rectangle. A further weighted derivative hypothesis would make one phase expand across the next strip and would give an infinite survivor by nested compact intervals. That derivative hypothesis is not established here.

The construction does not impose an exact action gain at every gap. It retains a narrow interval of gains, which avoids reducing the first successful connection to an exact-level set before attempting the next connection. This distinction does not itself prove that the retained phase interval covers the next one.

## Actual scalar strip

Use the symmetric-child system, fixed energy \(H>0\), action convention

$$
s=e',\qquad
J=\frac{u'^2+(3e^2+2w^2)u^2+u^4/2}{\sqrt3e},
$$

and intrinsic sections \(\Sigma_n^\pm(M)\) of the [two-gap connection](anisotropic-two-critical-gap-connection.md). Let \(\mathcal S_n\) be the physical frozen area of gap \(n\), \(L_n\) the frozen stable-flight length from \(\Sigma_n^+(M)\) to \(\Sigma_{n+1}^-(M)\), and set

$$
\rho_n=\frac{\mathcal S_{n+1}}{\mathcal S_n},
\qquad
\rho=e^{-2\pi},
\qquad
d_n=2\sqrt3L_n.
$$

The accepted asymptotic gives

$$
\rho_n\longrightarrow\rho,\qquad
\frac{d_{n+1}}{d_n}\longrightarrow1,\qquad
L_n\longrightarrow L_*=\frac{2a_H\alpha}{\sqrt3}>0.
\tag{1}
$$

At the incoming section \(\Sigma_n^-(M)\), use scalar coordinates

$$
c=\frac{s}{\mathcal S_n},\qquad
j=\frac{d_nJ}{s^2},\qquad
c_*=\frac18,\qquad
j_*=\rho^{-2}-1,
$$

$$
x=\frac c{c_*},\qquad q=\frac j{j_*}.
\tag{2}
$$

The two remaining coordinates are the full original child angle \(\beta\in\mathbb R/(2\pi\mathbb Z)\) and a normalized transverse input angle \(\psi\in\mathbb R/(2\pi\mathbb Z)\) in the \(n\)-th Floquet chart. The input transverse energy oval provides these coordinates at fixed \(H,s,J\), as in Batch 064.

Choose a sufficiently small fixed \(a>0\), and write

$$
K=\{(x,q): |x-1|\le a,\quad |q-1|\le4a\}.
\tag{3}
$$

**Scalar-strip theorem.** There exist a sufficiently large fixed finite \(M\), an integer \(N\), a fixed \(\delta>0\), and smooth real angle centers

$$
\psi_{0,n}:K\longrightarrow\mathbb R,\qquad n\ge N,
$$

with the following property. Every actual initial state satisfying

$$
(x,q)\in K,\qquad
\beta\in\mathbb R/(2\pi\mathbb Z),\qquad
\psi=\psi_{0,n}(x,q)+z,\quad |z|\le\delta,
\tag{4}
$$

crosses the \(n\)-th critical window and the following stable flight with positive radial speed. At \(\Sigma_{n+1}^-(M)\), its normalized scalar coordinates belong to \(\operatorname{int}K\), with a margin independent of \(n\).

The theorem makes no assertion that the outgoing normalized transverse angle lies in the next strip.

### Model map

Let \(G_M(c,\psi)>0\) denote the finite-window Weber action gain. On the fixed compact set in (2)–(3), the actual gap gain converges uniformly to \(G_M\), uniformly also in the original child angle. The relative radial-speed change in the gap is \(o_n(1)\).

If the gap gain is \(G\), the leading stable-flight law gives

$$
s_{\mathrm{next}}^2=s^2-d_nGJ,\qquad
J_{\mathrm{next}}=GJ.
$$

Consequently the scalar model map is

$$
\boxed{
x_{\mathrm{next}}
=\frac{x}{\rho_n}\sqrt{1-Gj_*q},
\qquad
q_{\mathrm{next}}
=\frac{d_{n+1}}{d_n}
\frac{Gq}{1-Gj_*q}.
}
\tag{5}
$$

The second formula includes the action gain \(G\); dropping it would give an incorrect base map.

Define a desired gain by

$$
G_{0,n}(x,q)
=\frac{1-(\rho_n/x)^2}{j_*q}.
\tag{6}
$$

For sufficiently small \(a\), this is uniformly close to \(\rho^2\). At \(c=c_*=1/8\), the full Weber gain has minimum strictly below \(\rho^2\) and maximum strictly above it. Choose \(M\) sufficiently large to retain these strict inequalities for the finite-window transfer and for \(c=c_*x\) throughout the small rectangle.

A positive quadratic form on the input direction circle has a nonzero angular derivative at every level strictly between its two distinct extremal values. Choose a smooth, continuously oriented minimizing eigenvector over the compact \(c\)-interval. Such a choice exists because the two eigenvalues remain distinct and the interval is contractible. Measuring the angle from this vector, choose one of the regular roots of

$$
G_M(c_*x,\psi_{0,n}(x,q))
=G_{0,n}(x,q)
\tag{7}
$$

in a fixed quadrant. The root extends smoothly over all of \(K\), and its center has a real lift. The minimizing eigenvector itself may rotate many times as \(c\) varies when \(M\) is large; no fixed short arc in the original \(\psi\)-coordinate is required, and the already fixed rectangle does not need to shrink after choosing \(M\).

At the center (7), the map (5) becomes

$$
x_{\mathrm{next}}=1,\qquad
q_{\mathrm{next}}
=\frac{d_{n+1}}{d_n}
\frac{x^2/\rho_n^2-1}{j_*}
\longrightarrow
\frac{x^2-\rho^2}{1-\rho^2}.
\tag{8}
$$

The limiting second coordinate differs from \(1\) by

$$
\frac{x^2-1}{1-\rho^2}.
$$

For small \(a\), its absolute value is less than \(3a\) whenever \(|x-1|\le a\). Hence the entire center surface maps strictly inside \(K\). By compactness and regularity, a sufficiently narrow fixed strip \(|z|\le\delta\) retains a strict margin.

### Actual return

On this strip the leading remaining speed fraction

$$
1-G_M(c_*x,\psi)j_*q
$$

stays in a fixed compact subinterval of \((0,1)\) centered near \(\rho^2\). The stable-flight theorem therefore applies with a positive margin smaller than this fraction. Uniformly over both input phases, the actual scalar return differs from (5), with \(G=G_M\), by

$$
O_{K,\rho}(M^{-1})+o_n(1).
\tag{9}
$$

The constant in (9) is large but fixed. It includes the sensitivity of a square root and of the action ratio when the remaining speed fraction is near the small positive number \(\rho^2\).

The parameter order is essential. First choose \(M\) large enough that the stable-flight scalar error is smaller than the strict margin in (8), retaining the Weber gain margin. Then choose the strip width for that fixed \(M\), and finally choose \(N\) sufficiently large for all local-transition errors and the ratios in (1). Equivalently, before dividing by the remaining speed fraction, the error in the squared-speed balance must be much smaller than \(a\rho^2\).

This proves the actual scalar-strip theorem. Its width may be extremely small. Near a regular gain root, the speed requirement permits a gain variation of order \(a\rho^4\), and therefore a phase width of order \(a\rho^4/|\partial_\psi G_M|\). This is still a positive width independent of \(n\) after \(M\) is fixed.

## Centered return coordinate

Let

$$
D_n=K\times\mathbb T\times[-\delta,\delta]
$$

denote the actual incoming strip in (4), with coordinates \((b,\beta,z)\), where \(b=(x,q)\). The exact return to \(\Sigma_{n+1}^-(M)\) is defined on all of \(D_n\).

Write that return in the following coordinates:

$$
F_n(b,\beta,z)=\bigl(B_n(b,\beta,z),A_n(b,\beta,z),Z_n(b,\beta,z)\bigr).
\tag{10}
$$

Here \(B_n\in\operatorname{int}K\) is the outgoing scalar pair, \(A_n\in\mathbb T\) is the actual outgoing original child angle, and

$$
Z_n
=\psi_{\mathrm{next}}
-\psi_{0,n+1}(B_n)
\pmod{2\pi}
\tag{11}
$$

is the transverse angle **centered on the target strip**. The symbol \(A_n\) in (10) denotes a phase map, not the transverse quadratic energy.

The domain uses the source centering \(\psi=\psi_{0,n}(b)+z\), and the codomain uses (11). Thus all derivatives below are derivatives in the actual centered source and target coordinates. They include derivatives of the angle centers and of the section hitting times.

Angular derivatives are defined using local real lifts. Their values do not depend on the chosen lift. Along any interval curve, continuous lifts can be used throughout that curve even if its image winds many times.

## Conditional one-phase criterion

The following is a sufficient condition, not an estimate proved for the BFSS subsystem in this note.

Fix constants \(d_0,C>0\). Choose cone constants in the order

$$
0<\eta<\frac{d_0}{4C},
\qquad
K_0>\max\left\{1,\frac{4C(1+\eta)}{d_0}\right\},
$$

and then choose

$$
0<\varepsilon<
\min\left\{
\frac{d_0}{4K_0},
\frac{\eta d_0}{2(1+\eta+K_0)}
\right\}.
\tag{12a}
$$

Assume that, uniformly on \(D_n\) for all sufficiently large \(n\),

$$
\boxed{
\begin{aligned}
\mathcal S_n\,\partial_z Z_n&\ge d_0,\\
\mathcal S_n\|D_bZ_n\|&\le C,\\
\mathcal S_n\|D_{(b,z)}A_n\|&\le C,\\
\mathcal S_n\bigl(
|\partial_\beta Z_n|
+|\partial_\beta A_n|
+\|DB_n\|
\bigr)&\le\varepsilon.
\end{aligned}
}
\tag{12}
$$

The derivative \(DB_n\) includes all source variables. A reversal of the \(z\)-orientation changes the first inequality if the leading branch has negative sign.

The final line of (12) needs a sufficiently small bound, not convergence to zero. Bounds of size \(o_n(1)\) are sufficient special cases. Bounds of size \(O(M^{-1})+o_n(1)\) are also allowed when the actual constants satisfy (12a) for the chosen fixed \(M\). This matters for physical action coordinates at fixed-\(M\) endpoints: residual micromotion can leave a small weighted derivative even when the corresponding scalar error is small.

**Conditional covering theorem.** If the actual return maps satisfy (12) for all sufficiently large \(n\), then one nonzero actual trajectory crosses every sufficiently high critical strip and has \(e(t)\to+\infty\).

Only one expanding phase is needed for this criterion. It does not require an invertible two-phase twist matrix. It does require the transverse derivative of the centered return and control of the other derivative terms at the same scale.

### Cone estimate

For the fixed constants in (12a), consider the tangent cone

$$
\mathcal C_{\eta,K_0}
=\left\{
(h_b,h_\beta,h_z):
\|h_b\|\le\eta|h_z|,
\quad |h_\beta|\le K_0|h_z|
\right\}.
\tag{13}
$$

For a vector in this cone with \(h_z>0\), (12) gives

$$
dZ_n(h)
\ge
\frac{d_0-C\eta-\varepsilon K_0}{\mathcal S_n}\,h_z,
\tag{14}
$$

$$
|dA_n(h)|
\le
\frac{C(1+\eta)+\varepsilon K_0}{\mathcal S_n}\,h_z,
\tag{15}
$$

$$
\|dB_n(h)\|
\le
\frac{\varepsilon(1+\eta+K_0)}{\mathcal S_n}\,h_z.
\tag{16}
$$

The choices in (12a) make the denominator in (14) greater than \(d_0/2\). Dividing (15) and (16) by (14) then gives the respective cone bounds \(K_0\) and \(\eta\). Thus

$$
DF_n\mathcal C_{\eta,K_0}
\subseteq\mathcal C_{\eta,K_0},
\qquad
dZ_n(h)\ge\frac{d_0}{2\mathcal S_n}h_z.
\tag{17}
$$

In particular the orientation in the phase direction is preserved on such a curve.

### Nested curve

Fix one sufficiently large starting index \(N\), one \(b_0\in\operatorname{int}K\), and one original child angle \(\beta_0\). Start with the actual curve

$$
\gamma_N(z)=(b_0,\beta_0,z),
\qquad -\delta\le z\le\delta.
\tag{18}
$$

It is tangent to the cone. The scalar-strip theorem places the entire returned base inside \(K\). By (17), a real lift of the returned centered phase increases by at least

$$
\frac{d_0\delta}{\mathcal S_N}.
\tag{19}
$$

Increase \(N\) so that this quantity exceeds \(2\pi+2\delta\) for every later index as well. The lift then contains an interval

$$
[-\delta+2\pi k,\delta+2\pi k]
$$

for some integer \(k\). Strict monotonicity supplies a closed source subinterval mapping exactly across this next strip. Reparametrize its image by the target phase \(z\in[-\delta,\delta]\). The resulting curve remains tangent to the cone, by (17).

Repeat this selection at each subsequent section. Pulling every selected interval back to the original parameter in (18) gives a nested sequence of nonempty compact intervals

$$
I_N\supseteq I_{N+1}\supseteq I_{N+2}\supseteq\cdots
\subseteq[-\delta,\delta].
\tag{20}
$$

Their intersection is nonempty. For any \(z_\infty\) in this intersection, the single actual initial state \(\gamma_N(z_\infty)\) survives every finite sequence of returns. This constructs compatibility of the full states; it does not concatenate independently chosen scalar crossings.

The starting section \(N\) is fixed throughout the limiting argument. In particular \(s_N>0\) and \(J_N>0\) are fixed by \(b_0\), and the limit cannot collapse onto \(J_N=0\) by sending the starting index to infinity. The transverse vector remains nonzero at every finite time by uniqueness for its homogeneous second-order equation.

At the \(n\)-th section, the normalized box gives \(s_n\asymp\mathcal S_n\) and \(J_n\asymp\mathcal S_n^2\). The exact energy identity gives \(a_n-a_H=O_H(n\mathcal S_n^2)\), while \(r_n\asymp n\). Therefore \(e_n=a_nr_n\to+\infty\). Since energy bounds \(|e'|\le\sqrt H\), infinitely many such crossings cannot accumulate at a finite physical time. All intervening passages have positive radial speed, so the resulting trajectory has \(e(t)\to+\infty\) as \(t\to+\infty\).

## Leading phase coefficient

The constant-action flight model identifies a nonzero coefficient that could establish the first line of (12), but does not establish the actual weighted derivative estimate.

Let \(v\) be the speed just after gap \(n\), \(I>0\) the constant transverse action in the model, and \(L=L_n\). Put

$$
\mathfrak a=\frac{2\sqrt3LI}{v^2},
\qquad
s(\ell)=v\sqrt{1-\mathfrak a\,\ell/L},
\qquad 0\le\ell\le L.
\tag{21}
$$

The scalar-strip model has \(\mathfrak a=Gj\), near \(1-\rho^2\). With the clockwise convention for the physical transverse rotation, the detuning relative to the **next** resonance is, to leading order, \(\sqrt3(L-\ell)\). Its accumulated angle is

$$
F(v,\mathfrak a)
=\frac{\sqrt3L^2}{v}f(\mathfrak a),
\qquad
f(\mathfrak a)
=\int_0^1
\frac{1-y}{\sqrt{1-\mathfrak a y}}\,dy.
\tag{22}
$$

The original child-angle contribution and the local-window and tail phases have not been discarded from the actual map (10). Formula (22) computes only the leading constant-action bulk contribution.

Differentiation of the model integral gives

$$
f'(\mathfrak a)
=\frac12\int_0^1
\frac{y(1-y)}{(1-\mathfrak a y)^{3/2}}\,dy>0,
\qquad
f'(1)=\frac23.
\tag{23}
$$

Holding the input scalar pair fixed and differentiating the Weber gain branch therefore gives

$$
\boxed{
\mathcal S_n\,\partial_\psi F
=\frac{\sqrt3L_n^2}{c}
f'(Gj)\,j\,\partial_\psi G.
}
\tag{24}
$$

On a chosen regular branch, the right side is bounded away from zero after choosing its orientation. Thus the desired phase expansion has a definite leading sign; it is not a consequence of the child-phase winding argument alone.

The leading child-phase advance is

$$
\frac{\Omega L}{v}\,t(\mathfrak a),
\qquad
t(\mathfrak a)=\frac{2}{1+\sqrt{1-\mathfrak a}},
\qquad
t'(\mathfrak a)
=\frac{1}
{\sqrt{1-\mathfrak a}
(1+\sqrt{1-\mathfrak a})^2},
\tag{25}
$$

where \(\Omega=2a_H\alpha\). Its derivative relative to (24) can be of order \(\rho^{-1}\), but this is a fixed finite factor on the chosen rectangle. The cone permits such a large fixed child-phase slope through \(K_0\).

## Missing estimate

The actual scalar strip is proved. The implication from (12) to an infinite nonzero survivor is also proved as an abstract statement about the exact maps. The hypothesis (12) remains unproved for those maps.

In particular, the stable-flight bound \(J_{\mathrm{out}}/J_{\mathrm{in}}=1+O(M^{-1})+o_n(1)\) gives no derivative control of either accumulated phase. A small scalar error can accumulate a phase error of size \(O(\varepsilon/v)\), and differentiating an oscillatory error can change its scale. The \(C^1\) input-direction result for one compact critical window does not supply the full return-map estimates in (12).

One possible next block is to move the bulk boundaries farther from each edge, at detuning \(\kappa_n^p\) with \(0<p<1\), control the transition tails, and construct a sufficiently accurate canonical adiabatic action in the bulk. Any resulting phase estimates must include section hitting-time derivatives and the source and target center corrections in (11). Such a construction is not supplied here.

There is therefore no claim here of an actual infinite escaping solution, of universal bounded-child nonescape, or of a resolution of the quantum BFSS spectral problem.
