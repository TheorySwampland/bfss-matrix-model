# Breathing unstable branch on the central section

Date: 2026-10-14. Batch: 038. Status: a local past-asymptotic construction and explicit fixed-energy section geometry; no global intersection with the unbounded-return set is established. Pending independent review. The unit [ENTRY](../ENTRY.md) was read in full. This note addresses the remaining connection between the [local breathing instability](nonlinear-mixed-polarization.md) and the [nested unbounded-return construction](mixed-polarization-nested-return.md).

## Result

The local outgoing set of the principal breathing orbit does not already furnish a thin spanning curve in the small-action region used by the nested-return theorem. Its central-section endpoint has a strictly positive Weber action, with an energy-independent inverse-square coordinate

\[
\boxed{\qquad
x_B=\frac{\pi^2}{9\Gamma(3/4)^4}
=0.4863199144947725864\ldots.
\qquad}
\tag{1}
\]

The nested construction requires sufficiently large \(x=C_E/J_W^2\). Along the local outgoing branch, \(J_W\) is initially greater than its endpoint value, so \(x\) is initially **smaller** than (1). Energy rescaling does not remove this separation.

More explicitly, set \(a=(E/3)^{1/4}\). Near the positive breathing turning point, outgoing past-asymptotic section data obey

\[
\boxed{\quad
q=a-\frac{5}{7a}\varepsilon^2+O(\varepsilon^3),\qquad
p_q=-\frac{12a}{\sqrt{21}}\varepsilon+O(\varepsilon^2),
\qquad
\pi_d=8a\varepsilon+O(\varepsilon^2),
\quad}
\tag{2}
\]

where \(d=0\), \(\pi_d>0\), and \(\varepsilon>0\) measures the outgoing Floquet displacement. Equivalently,

\[
q=a-\frac{5p_q^2}{48a^3}+O(|p_q|^3),\qquad
\pi_d=-\frac{2\sqrt{21}}3p_q+O(p_q^2),
\qquad p_q<0.
\tag{3}
\]

The other endpoint follows from \((q,p_q)\mapsto(-q,-p_q)\). These are local geometric assertions on the actual fixed-energy section, not applications of the small-action Weber return map outside its validity range.

The endpoint phase happens to satisfy the formal Weber multiplier \(f=1\), and the outgoing germ enters its formal shrinking phase sector. Its action is nevertheless not small. Thus membership in that phase sector alone does not establish contraction or the desired global intersection.

## Past-asymptotic outgoing data

The exact subsystem is

\[
\ddot q=-2q^3-4qd^2,\qquad
\ddot d=-6q^2d,
\]

\[
H=\frac{p_q^2}{12}+\frac{\pi_d^2}{8}+3q^4+12q^2d^2,
\qquad p_q=6\dot q,\quad\pi_d=4\dot d.
\tag{4}
\]

Its breathing orbit at energy \(E=3a^4\) has \(d=\pi_d=0\). Use \((\theta,I,b,P)\) for the local canonical coordinates of the mixed-polarization normal form; \(P\) here is the slow momentum and is distinct from the physical \(p_q\). The established local Hamiltonian is

\[
H=h(I)+\frac{P^2}{16}-\frac{16}{21}b^4+O_w(5),
\qquad w(b)=1,\quad w(P)=2.
\tag{5}
\]

For fixed \(E\), the fast action is solved smoothly from the energy equation because \(h'(I)>0\). In an outgoing cone with \(b>0\), \(\alpha b^2<P<\beta b^2\), where

\[
0<\alpha<c_*<\beta,
\qquad c_*:=\frac{16}{\sqrt{21}},
\]

the exact reduced equations have the uniform form

\[
\dot b=\frac P8+O(b^3),\qquad
\dot P=\frac{64}{21}b^3+O(b^4).
\tag{6}
\]

The cone boundaries point inward under forward time, as proved in the local instability note. These facts also yield genuine past-asymptotic outgoing data, rather than merely initial data that leave a neighborhood:

1. Fix a small \(b=\delta>0\) and a fast angle \(\theta_0\). Vary \(P\) over \([\alpha\delta^2,\beta\delta^2]\), fixing the energy by the corresponding \(I\).
2. Under backward time, the two momentum endpoints exit through opposite cone boundaries. If every point exited in finite backward time, the two exit choices would give disjoint nonempty relatively open sets covering the connected initial interval. This is impossible.
3. Therefore at least one initial point stays in the cone for all backward time. The bounds \(c_1b^2\leq\dot b\leq c_2b^2\) imply \(b(t)\to0\) as \(t\to-\infty\); reaching \(b=0\) cannot occur in finite time. The energy equation keeps \(I\) in a compact neighborhood of the breathing action, so no additional boundary can terminate this argument.

This is an elementary backward shooting argument. It establishes a nonempty outgoing past-asymptotic set for each sufficiently small \(\delta\) and angle. It does not, by itself, assert uniqueness or a smooth graph parametrization of the entire parabolic unstable manifold.

Every such cone-trapped past-asymptotic trajectory has the same leading slope. Set \(z=P/b^2\) and use \(\eta=\log b\) as independent variable. Equation (6) gives

\[
\frac{dz}{d\eta}
=\frac{512}{21z}-2z+O(e^\eta)
=-\frac{2(z+c_*)}{z}(z-c_*)+O(e^\eta).
\tag{7}
\]

On the compact positive \(z\)-interval of the cone, the coefficient multiplying \(-(z-c_*)\) is bounded below by a positive constant. A bounded solution as \(\eta\to-\infty\) therefore satisfies, by variation of constants,

\[
z=c_*+O(b),\qquad
P=c_*b^2+O(b^3).
\tag{8}
\]

The same argument yields \(b(t)\sim\sqrt{21}/(2|t|)\) in backward time. The fast-action change on the fixed energy surface is higher order, and the fast angular-speed correction is integrable in backward time, so these trajectories approach the breathing orbit with an asymptotic phase. Reflection \(d\mapsto-d\), equivalently \((b,P)\mapsto(-b,-P)\), gives the other outgoing sign.

The section geometry below applies uniformly to these outgoing past-asymptotic data. A putative smooth unstable branch necessarily has this same germ.

## Actual central-section germ

Take the fixed section used in the nested-return theorem,

\[
\Sigma_E^+=\{d=0,\ \pi_d>0,\ H=E\}.
\]

Write the unit breathing functions as

\[
u=\operatorname{cn}(at\sqrt2\mid1/2),\qquad
r=\frac{d}{d(at)}u,\qquad
r'=-2u^3,\qquad r^2=1-u^4.
\]

The Floquet frame and the second-order radial cell, in the phase and action convention of the local normal form, give

\[
q=a u-\frac{2}{3a}u^3b^2+O_w(3),
\qquad
d=rb+\frac{u}{8a}P+O_w(3),
\tag{9}
\]

\[
p_q=6a^2r+O_w(2),\qquad
\pi_d=4ar'b+rP+O_w(2).
\]

At a section crossing with \(q>0\) and \(\pi_d>0\), choose the negative outgoing normal sign:

\[
b=-\varepsilon,\qquad
P=-c_*\varepsilon^2+O(\varepsilon^3).
\]

The condition \(d=0\) gives

\[
r=-\frac{c_*}{8a}\varepsilon+O(\varepsilon^2).
\tag{10}
\]

Consequently \(u=1-c_*^2\varepsilon^2/(256a^2)+O(\varepsilon^3)\). Combining this phase displacement with the radial cell in (9) gives

\[
q=a-\frac1a\left(\frac{c_*^2}{256}+\frac23\right)
\varepsilon^2+O(\varepsilon^3)
=a-\frac{5}{7a}\varepsilon^2+O(\varepsilon^3).
\]

The leading physical momenta from (9)–(10) give the other two statements in (2). The quadratic fast-action adjustment is already included in the radial cell; imposing fixed original breathing action before this transformation would not justify the coefficient \(5/7\).

The relevant crossings converge to the two turning points \((q,p_q)=(\pm a,0)\), rather than to arbitrary points of the section boundary. Indeed \(d=0\) and \(P/b=O(b)\) force \(r=O(b)\), hence \(u\to\pm1\).

Eliminating \(\varepsilon\) gives (3). As an independent energy consistency identity, its leading terms imply

\[
E-3q^4-\frac{p_q^2}{12}
=\frac76p_q^2+O(|p_q|^3)
=\frac{\pi_d^2}{8}+O(|p_q|^3).
\]

This checks that the section germ belongs to the prescribed energy surface, rather than to a nearby energy selected by a linear Floquet approximation.

## Weber action and phase at the germ

Use the exact linear canonical Weber coordinates of the nested-return note. Their action can be written particularly simply in physical central-section variables:

\[
\boxed{\qquad
J_W(q,p_q)=A_Eq^2-qp_q+\frac{p_q^2}{2A_E},
\qquad
A_E=\frac{12}{\pi}\Gamma(3/4)^2\sqrt{v/2},
\quad v=\sqrt{E/2}.
\qquad}
\tag{11}
\]

The coefficient of \(-qp_q\) follows exactly from \(\Gamma(3/4)\Gamma(5/4)=\pi\sqrt2/4\). The quadratic form is positive, with the canonical normalization inherited from \(J_W=(U^2+V^2)/2\).

At the positive breathing endpoint,

\[
J_B=A_Ea^2
=\frac{12}{\pi}\Gamma(3/4)^2(3/8)^{1/4}a^3.
\tag{12}
\]

At \(E=3\), a new 40-digit `mpmath` evaluation gives \(J_B=4.4885573783598450631\ldots\). Substituting (2) into (11) gives

\[
\boxed{\qquad
J_W=J_B+\frac{12a^2}{\sqrt{21}}\varepsilon
+O(\varepsilon^2).
\qquad}
\tag{13}
\]

In particular, for sufficiently small positive \(\varepsilon\),

\[
J_W\geq J_B+\frac{6a^2}{\sqrt{21}}\varepsilon>J_B.
\tag{14}
\]

This is a genuine local action lower bound, uniform over the outgoing past-asymptotic data considered above.

The phase at \((q,p_q)=(a,0)\), in the same rotated axes, is

\[
\phi_B=-\frac{3\pi}{8}\pmod{2\pi}.
\]

Since the central linear change is symplectic,

\[
d\phi=\frac{q\,dp_q-p_q\,dq}{2J_W}.
\]

Therefore

\[
\phi=\phi_B-\frac{6a^2}{\sqrt{21}J_B}\varepsilon
+O(\varepsilon^2),
\tag{15}
\]

and, for the formal Weber multiplier \(f(\phi)=3+2\sqrt2\cos(2\phi)\),

\[
f(\phi_B)=1,\qquad
f(\phi)=1-\frac{24a^2}{\sqrt{21}J_B}\varepsilon
+O(\varepsilon^2).
\tag{16}
\]

Thus the germ enters the formal shrinking phase sector, but at finite action bounded below by (14). Equation (16) is only a coordinate identity here: the small-action transfer formula \(J'=Jf(\phi)+O(J^{7/5})\) cannot be used to infer the actual return behavior at \(J\approx J_B\).

With \(C_E=(4\sqrt2/3)E^{3/2}\), equations (12)–(13) give

\[
x=\frac{C_E}{J_W^2}
=x_B\left[1-\frac{24a^2}{\sqrt{21}J_B}\varepsilon
+O(\varepsilon^2)\right],
\tag{17}
\]

where the simplification of \(C_E/J_B^2\) is exactly (1). Homogeneity cancels every power of \(a\). Hence going to high energy does not turn this local unstable section germ into a large-\(x\) input for the nested-return lemma.

Time reversal, followed by the reflection identifying the two central sections, sends \(p_q\mapsto-p_q\). It gives the corresponding stable germ. It does not produce an additional freely adjustable phase along the outgoing unstable germ.

## Precise remaining intersection condition

The nested-return theorem can be applied to a continuous segment of the true unstable set if a finite global iterate of that segment contains a curve satisfying all of the following in the fixed section coordinates:

* Its phase spans the chosen strict shrinking arc, with opposite endpoints on the two arc boundaries.
* Its whole inverse-square action lies in \(|x-X|\leq B X^{4/5}\) for one \(X\) above the uniform large-\(x\) threshold.
* The segment belongs to the actual past-asymptotic outgoing set on the same exact energy surface.

If such a segment is found, restriction and iteration in the nesting proof preserve membership in the unstable set, and compact nested preimages select an unbounded returning orbit asymptotic to the breathing orbit in backward time. This would establish the requested connection without choosing phases independently.

The local calculation above supplies none of these global spanning properties automatically. It instead places the local germ near the universal finite value \(x_B\), with its first displacement toward smaller \(x\). A proof of the bridge therefore requires a genuine finite global propagation or a separate global geometric argument. The local parabolic normal form, energy rescaling, and the small-action return asymptotic do not by themselves cover that intermediate region.

No broad numerical trajectory scan was performed. The new calculations in this batch were the exact section expansion and the resulting action/phase geometry. Neither intersection nor disjointness of the global unstable set and the unbounded-return set is established here.

## Research boundary

There are now two distinct rigorous classical constructions: outgoing trajectories asymptotic to the breathing orbit in backward time, and trajectories with indefinitely increasing returning excursion heights. This note identifies their local section geometry and the precise missing global connection. It provides no long-time quantum transport estimate and no conclusion about exact positive-energy BFSS eigenstates.
