# Spectator planar shear matching

Date: 2026-10-20. Batch: 068. Status: an exact axial-shear equation, a signed cubic bend of the actual planar escape graph, and its complete cubic matching residual in the twelve-dimensional fixed system; these new deductions await independent review. The unit [ENTRY](../ENTRY.md) was reread fully. The accepted inputs are the [fixed attachment system, equations (32)–(37)](spectator-fixed-section-outgoing-map.md#concrete-reduced-attachment-system) and the local [planar-c escape family](spectator-planar-c-escape.md). No unchanged coefficient or certificate is rerun. The new polynomial expansion and its three homological identities were evaluated exactly with `uv run --with sympy`.

This note treats the planar-c channel. The earlier free-c family is not used as a candidate attachment.

## Actual axial equation

Use mass-unit shear and cubic coordinates

$$
x=\frac{A}{2\sqrt3}+\frac P2,\qquad
y=\frac{A}{2\sqrt3}-\frac P2,\qquad
\alpha=\frac r2+\frac{3h}{\sqrt{60}},\qquad
d=-\frac r2+\frac h{\sqrt{60}}.
\tag{1}
$$

Thus \(A\) is axial shear, \(P\) is planar shear, \(r\) is the planar cubic amplitude, and \(h\) is the orthogonal cubic shape in the accepted two-dimensional character. The cubic norm is \(r^2+h^2\). Keep the accepted spin-one amplitude \(z\) and the perpendicular amplitude \(b\) in the \(O_{12}\) direction.

The complete potential in this fixed system is

$$
\begin{aligned}
V={}&\frac\kappa4(A^2+P^2)^2-\frac4{75}z^4
+\frac{\kappa-4/7}{4}b^4
+\left(\frac23A^2+\frac\kappa2P^2\right)b^2
-\frac{8\mu}{25}z^2b^2\\
&+\frac34r^4-\frac3{10}h^2r^2
+\frac{6\sqrt{15}}{25}h^3r+\frac{63}{100}h^4\\
&+\frac{3\mu}{5}
\left[-3A^2h^2-15A^2r^2
+8\sqrt3APh^2-10P^2h^2-2\sqrt{15}P^2hr\right]\\
&-\frac8{35}z^2r^2-\frac8{175}z^2h^2
+\frac{6\mu}{5}b^2r^2-\frac{18\mu}{25}b^2h^2.
\end{aligned}
\tag{2}
$$

The kinetic energy, in velocity variables, is

$$
H_{\rm kin}
=\frac12(\dot A^2+\dot P^2)
-\frac1{3\mu}\dot z^2+\dot b^2
-\frac1{2\mu}(\dot r^2+\dot h^2).
\tag{3}
$$

Equations (2)–(3) retain the complete reciprocal perpendicular force. The fixed-space symmetry gives \(J=0\) identically, and their actual flow conserves \(H=H_{\rm kin}+V\). A zero-energy flight must be initialized on \(H=0\); the matching residual below does not substitute for that energy condition.

In particular, the exact axial equation is

$$
\boxed{
\ddot A=K_A(t)A-\eta P h^2,\qquad
\eta=\frac{24\sqrt3\,\mu}{5},
}
\tag{4}
$$

with

$$
K_A(t)
=18\mu r^2+\frac{18\mu}{5}h^2
-\kappa(A^2+P^2)-\frac43b^2.
\tag{5}
$$

The signed forcing \(-\eta P h^2\) is the concrete extra shear matching term. The plane \(A=h=0\) is not invariant when \(P\ne0\): the other cubic equation has

$$
\ddot h\big|_{h=0}
=-\frac{6\sqrt{15}\,\mu^2}{5}P^2r.
\tag{6}
$$

Thus retaining a planar shear while deleting the cubic shape would remove the very force that bends the axial matching graph.

There is a limited exact sign obstruction. On any interval where \(P\ge0\) and \(K_A\ge0\), initial \(A\le0\), \(\dot A\le0\) remain in that quadrant. If the forcing is nonzero, or one of those inequalities is strict, the trajectory cannot approach \(A=0\) from that quadrant while these sign conditions persist. This is an exterior quadrant statement, not a sign obstruction for all shooting data.

## Rescaled coordinate

Let \(u=T-t>0\) and \(\tau=-\log u\). For any physical coordinate \(q\), set

$$
\bar q=uq,\qquad
\bar q'=u^2\dot q-uq.
\tag{7}
$$

A prime denotes \(d/d\tau\). The positive planar ray is

$$
\bar r=r_*:=\sqrt{\frac2{3\mu}},\qquad
\bar r'=0,\qquad
A=P=z=b=h=0.
\tag{8}
$$

Write

$$
R=\bar r-r_*,\quad
a=uA,\quad p=uP,\quad k=uh,\quad Z=uz,\quad B=ub.
$$

Introduce the radial and axial linear coordinates

$$
\begin{aligned}
U_r&=\frac{R'+4R}{5},&
\rho&=\frac{R-R'}5,\\
U_a&=\frac{a'+5a}{7},&
\sigma&=\frac{2a-a'}7.
\end{aligned}
\tag{9}
$$

The unstable roots are \(1\) for \(U_r\) and \(2\) for \(U_a\). The ten stable variables are

$$
Y=(\rho,\sigma,p,p',k,k',Z,Z',B,B').
\tag{10}
$$

Their linear equations have the rates

$$
\rho'=-4\rho,\qquad \sigma'=-5\sigma,
$$

$$
p''+3p'+2p=0,\quad
k''+3k'+\frac{12}{5}k=0,\quad
Z''+3Z'+\frac{86}{35}Z=0,\quad
B''+3B'+\frac{14}{5}B=0.
\tag{11}
$$

The three oscillator frequencies squared, after removing \(e^{-3\tau/2}\), are respectively

$$
\nu_h^2=\frac3{20},\qquad
\nu_z^2=\frac{29}{140},\qquad
\nu_b^2=\frac{11}{20}.
\tag{12}
$$

The accepted local planar stable manifold is a smooth graph

$$
U_r=g_r(Y),\qquad U_a=g_a(Y),\qquad g_r,g_a=O(|Y|^2).
\tag{13}
$$

Varying \(T\) removes the radial time condition, leaving the genuine axial condition. The following formulas compute that condition for the actual polynomial (2).

## Quadratic radial phase

For \(m>0\), define the positive quadratic form

$$
\mathcal I_m^\nu(x,y)
=
\frac{(m^2+2\nu^2)x^2+2m xw+2w^2}
{m(m^2+4\nu^2)},
\qquad w=y+\frac32x.
\tag{14}
$$

If \(x_{\rm lin}(s)\) solves \(x''+3x'+(9/4+\nu^2)x=0\), then

$$
\mathcal I_m^\nu(x,y)
=\int_0^\infty e^{-(m-3)s}x_{\rm lin}(s)^2\,ds.
\tag{15}
$$

Its determinant in \((x,w)\) is \(1/[m^2(m^2+4\nu^2)]>0\). Use the abbreviations

$$
I_m^h=\mathcal I_m^{\nu_h}(k,k'),\qquad
I_m^z=\mathcal I_m^{\nu_z}(Z,Z'),\qquad
I_m^b=\mathcal I_m^{\nu_b}(B,B').
$$

The complete quadratic radial graph is

$$
\boxed{
g_{r,2}
=-\frac{\mu r_*}{5}\rho^2
+\frac{18\mu^2r_*}{55}\sigma^2
+\frac{3\mu r_*}{25}I_4^h
+\frac{16\mu r_*}{175}I_4^z
-\frac{12\mu^2r_*}{25}I_4^b.
}
\tag{16}
$$

The quadratic axial graph is

$$
\boxed{
g_{a,2}=-\frac{36\mu r_*}{77}\rho\sigma.
}
\tag{17}
$$

For a physical crossing state, (9) reads

$$
U_r(u)=\frac{u^2\dot r+3ur-4r_*}{5},\qquad
\rho(u)=\frac{2ur-r_*-u^2\dot r}{5}.
\tag{18}
$$

A practical radial phase choice is the local positive solution of

$$
U_r(u)=g_{r,2}(Y(u)).
\tag{19}
$$

Near the ray this solution is unique. At the ray,
\(u\,\partial_u U_r=r_*>0\). One initial approximation is the positive root of
\(\dot r\,u^2+3ru-4r_*=0\). The remaining radial graph error in (19) is \(O(|Y|^3)\). Its correction to \(u\) changes the axial residual only by \(O(|Y|^4)\), because \(u\,\partial_u U_a=O(|Y|)\). Thus quadratic radial phase accuracy is enough for the cubic axial condition below.

## Complete cubic axial graph

Put

$$
p_1=2p+p',\qquad p_2=-p-p',
\qquad
J_p=\frac{p_1^2}{9}+\frac{p_1p_2}{5}+\frac{p_2^2}{11}.
\tag{20}
$$

Thus \(p_{\rm lin}(s)=p_1e^{-s}+p_2e^{-2s}\). Define

$$
\begin{aligned}
\mathcal F(Y)={}&
\frac{K_\rho}{15}\rho^2+\frac{K_\sigma}{17}\sigma^2
+K_pJ_p
+K_h I_{10}^h+K_z I_{10}^z+K_b I_{10}^b\\
&+\frac{L_h}{6}(I_4^h-I_{10}^h)
+\frac{L_z}{6}(I_4^z-I_{10}^z)
+\frac{L_b}{6}(I_4^b-I_{10}^b),
\end{aligned}
\tag{21}
$$

where all coefficients are explicit:

| Coefficient | Value |
| --- | --- |
| \(K_\rho\) | \(-1014\mu/539\) |
| \(K_\sigma\) | \(-\kappa/7+864\mu^2/385\) |
| \(K_p\) | \(-\kappa/7\) |
| \(K_h\) | \(1062\mu/1925\) |
| \(K_z\) | \(384\mu/13475\) |
| \(K_b\) | \(-4/21-288\mu^2/1925\) |
| \(L_h\) | \(72\mu/175\) |
| \(L_z\) | \(384\mu/1225\) |
| \(L_b\) | \(-288\mu^2/175\) |

Then the full cubic term is

$$
\boxed{
g_{a,3}(Y)
=-\sigma\mathcal F(Y)
+\frac{24\sqrt3\,\mu}{35}
\left(p_1 I_6^h+p_2 I_7^h\right).
}
\tag{22}
$$

This includes both the spin-one and perpendicular feedback terms. At a small physical exterior crossing, choose \(u\) by (19), and evaluate

$$
\boxed{
\mathscr R_{\rm axial}
=U_a-g_{a,2}(Y)-g_{a,3}(Y).
}
\tag{23}
$$

The actual matching surface has

$$
\mathscr R_{\rm axial}=O(\epsilon^4),\qquad \epsilon=|Y|.
\tag{24}
$$

The error is local, with a finite constant on a sufficiently small fixed chart. Neither (24) nor an approximate numerical zero supplies a certified matching orbit without control of the remainder and of the intervening flight.

The graph is transverse to axial velocity. In the rescaled chart its defining function has derivative \(1/7+O(\epsilon)\) with respect to \(a'\). In physical coordinates this is \(u^2/7+O(u^2\epsilon)\), after the radial phase is chosen. Thus the remaining shear condition is a concrete nondegenerate scalar condition. Its pullback along a particular occupied phase-shooting curve still needs an actual crossing or derivative calculation.

## Signed bend

On the slice \(\sigma=0\), both the quadratic term and the first term of (22) vanish. Hence

$$
g_a(Y)
=\frac{24\sqrt3\,\mu}{35}
\left(p_1 I_6^h+p_2 I_7^h\right)+O(\epsilon^4).
\tag{25}
$$

No condition on \(\rho\) is required for this cubic statement. With \(w=k'+3k/2\),

$$
\begin{aligned}
I_6^h&=\frac{121}{732}k^2+\frac{10}{183}kw+\frac5{549}w^2,\\
I_7^h&=\frac{493}{3472}k^2+\frac5{124}kw+\frac5{868}w^2.
\end{aligned}
\tag{26}
$$

Both forms are positive definite. Consequently the cubic bend is positive whenever \(p_1,p_2\ge0\), at least one is positive, and \((k,k')\ne0\). Along a fixed nondegenerate ray in that cone, it dominates the fourth-order remainder as the amplitude tends to zero.

This explains the required compensation for the force in (4): the local escaping graph is shifted to positive \(U_a\), instead of the flat condition \(U_a=0\). It does not give a universal sign obstruction. For general data, \(\rho\sigma\), \(\sigma\mathcal F\), and the signs of \(p_1,p_2\) can change the residual. The local shooting variable remains available.

## Derivation of the jet

The rescaled axial equation has

$$
a''+3a'-10a=f_a,
$$

$$
\begin{aligned}
f_a={}&36\mu r_*Ra+18\mu R^2a
+\frac{18\mu}{5}k^2a
-\kappa(a^2+p^2)a-\frac43B^2a-\eta p k^2.
\end{aligned}
\tag{27}
$$

The quadratic radial nonlinearity is

$$
f_{r,2}
=9\mu r_*\rho^2-\frac{3\mu r_*}{5}k^2
-18\mu^2r_*\sigma^2-\frac{16\mu r_*}{35}Z^2
+\frac{12\mu^2r_*}{5}B^2.
\tag{28}
$$

In the diagonal coordinates (9),

$$
U_r'=U_r+f_r/5,\quad \rho'=-4\rho-f_r/5,\qquad
U_a'=2U_a+f_a/7,\quad \sigma'=-5\sigma-f_a/7.
\tag{29}
$$

Let \(L_sY\) be (11). The quadratic homological equations are

$$
Dg_{r,2}L_sY-g_{r,2}=f_{r,2}/5,
$$

$$
Dg_{a,2}L_sY-2g_{a,2}
=\frac{36\mu r_*}{7}\rho\sigma.
\tag{30}
$$

They give (16)–(17). At cubic order the actual graph equation is

$$
\begin{aligned}
Dg_{a,3}L_sY-2g_{a,3}
={}&f_{a,3}(0,Y)/7
+\frac{36\mu r_*}{7}
\bigl(\sigma g_{r,2}+\rho g_{a,2}\bigr)\\
&-Dg_{a,2}
\left(-f_{r,2}/5,-36\mu r_*\rho\sigma/7,0,\ldots,0\right).
\end{aligned}
\tag{31}
$$

Only the \(\rho,\sigma\) components of the quadratic stable vector field enter the last line, because \(g_{a,2}\) depends on those two variables alone.

The inverse is the convergent integral against \(-e^{-2s}\) along the stable linear flow. The term \(-\eta p k^2/7\) gives the positive last term of (22). The remaining terms give (21). One useful composition identity is

$$
\int_0^\infty e^{-7s}I_4^h(k_{\rm lin}(s),k'_{\rm lin}(s))\,ds
=\frac{I_4^h-I_{10}^h}{6},
\tag{32}
$$

and likewise for \(Z,B\). This follows by reversing the order in two convergent integrals. Exact polynomial substitution in (30) and (31), using \(\mu r_*^2=2/3\), gives zero residual in all three identities.

## Exact tail moment

The axial equation also gives an exact integral form of the matching condition along an actual planar tail. Let

$$
\mathcal M(t)=u^4\dot A+4u^3A,\qquad u=T-t.
$$

Direct differentiation of (4) gives

$$
\dot{\mathcal M}
=u^4\left[\left(K_A-\frac{12}{u^2}\right)A-\eta P h^2\right].
\tag{33}
$$

For a trajectory in the local planar escape family, \(\mathcal M(T)=0\). Therefore

$$
\boxed{
u(t)^4\dot A(t)+4u(t)^3A(t)
=\int_t^T u(s)^4
\left[
\eta P(s)h(s)^2
-\left(K_A(s)-\frac{12}{u(s)^2}\right)A(s)
\right]ds.
}
\tag{34}
$$

The integral converges in that local family. It contains the actual axial coefficient (5), including \(b^2\); it is not a condition obtained by deleting perpendicular feedback. Equations (16)–(24) are explicit local Taylor data for this future matching condition together with the radial phase choice.

## Evaluation and scope

The companion [tail helper](spectator-planar-shear-tail.py) implements (14), (16), (17), and (20)–(23). Its physical input order is named, not implicit: the coordinates are `A, P, z, b, r, h`, with velocity keys `dA, dP, dz, db, dr, dh`. It returns the quadratic radial phase residual, the cubic axial residual, its signed forcing contribution, and the stable-coordinate size.

For the negative planar ray, first apply exact c parity:

$$
(r,h,\dot r,\dot h)\longmapsto(-r,-h,-\dot r,-\dot h).
$$

The other coordinates are unchanged. The same formulas then apply. A different planar orientation requires the corresponding physical rotation or profile change; it must not be identified only by the total cubic norm.

This note supplies the actual single-shear matching mechanism and a nondegenerate local residual. It proves neither that a given outgoing occupied phase curve crosses that residual nor that a finite-cutoff numerical root lies on the exact graph. Those are separate connecting-flight questions. All statements remain within the exact twelve-dimensional physical fixed system, with its original \(H=0\) restriction where imposed; no quantum boundary condition or normalizable state is inferred.
