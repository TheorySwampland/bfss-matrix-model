# Spectator planar-c escape

Date: 2026-10-20. Batch: 066. Status: an actual nonlinear scalar escape manifold with complete transverse spectrum, physical constraint compensation, and a monotone exterior section map; the new deductions await independent review. The unit [ENTRY](../ENTRY.md) was read fully. Accepted inputs are the [complete scalar kinetic matrix](weighted-quartic-core-operator.md), [spin-three tensor quartic](active-spin-three-quartic.md), [shear and perpendicular tensor coupling](spectator-tetrahedral-feedback.md), and [spin-one tensor coupling](spectator-tetrahedral-channel-return.md#exact-invariant-subsystem). The new exact algebra is recorded in [the spectrum script](spectator-planar-c-escape-spectrum.py) and [its output](spectator-planar-c-escape-spectrum.txt). No earlier certificate is rerun.

This gives a concrete exterior in which the actual full equations have no future reentry. Its escape set has codimension three. An attachment from the selected outgoing tube to this set has not been established, and the set does not exhaust the complementary incoming data of the quantum return problem.

## Result

Use the canonical scalar coordinates \(q=(s,c,a,b)\), with dimensions \(5,7,3,30\), and all forty-five canonical momenta. Write

$$
H(q,p)=\frac12p^{\mathsf T}Gp+V_4(q),\qquad
G=\operatorname{diag}
\left(I_5,-\mu I_7,-\frac{3\mu}{2}I_3,\frac12I_{30}\right).
\tag{1}
$$

Let \(e\) be the trace-unit harmonic cubic

$$
C_{ijk}x_ix_jx_k=\frac12(x_1^3-3x_1x_2^2),
\qquad
\|e\|=1,
\qquad
A=\sqrt{\frac2{3\mu}}.
\tag{2}
$$

There is a local smooth, flow-invariant, eighty-seven-dimensional family \(\mathscr E\) of actual full scalar solutions with the following property. Every member has a finite forward endpoint \(T\) and an orientation \(R_\infty\in SO(3)/D_3\) such that, for every

$$
0<\delta<\delta_*:=\frac{15-\sqrt{105}}{10},
\tag{3}
$$

one has

$$
\begin{aligned}
(T-t)q(t)
&=A\,R_\infty e_c+O((T-t)^\delta),\\
(T-t)^2Gp(t)
&=A\,R_\infty e_c+O((T-t)^\delta).
\end{aligned}
\tag{4}
$$

Here \(e_c\) means that only the \(c\) block is nonzero in the limiting vector. The estimates concern all ninety phase variables. The nonlinear construction retains all quartic feedback, including arbitrary perpendicular positions and momenta in all six spatial copies.

The family contains exact \(H=J_{SO(3)}=J_{SO(6)}=0\) points with arbitrarily small, generic rank-five perpendicular position matrix and nonzero perpendicular motion. These are obtained by a specified local constraint correction below, rather than by assuming every member of \(\mathscr E\) has zero energy and charge.

Let \(\rho=|c|\). In a sufficiently small normalized exterior patch of \(\mathscr E\),

$$
\boxed{
\frac{\rho^2}{2A}\le\dot\rho\le\frac{2\rho^2}{A}.
}
\tag{5}
$$

Consequently its trajectories cross every larger section \(\rho=R\) once and never return to a smaller one. In particular this is genuine monotone escape in the full scalar equations, rather than an assertion only about a variational system.

The codimension is essential. Three growing shear modes must be adjusted to lie on \(\mathscr E\). They have not been shown to escape when perturbed away from this family. Finite-time divergence of these scalar characteristics gives no automatic domain, self-adjointness, or approximate-spectrum conclusion for the inherited minimal quantum operator.

## Exact ray and complete Hessian

For the profile (2), the tensor matrices are

$$
C_1=\frac12
\begin{pmatrix}1&0&0\\0&-1&0\\0&0&0\end{pmatrix},
\qquad
C_2=-\frac12
\begin{pmatrix}0&1&0\\1&0&0\\0&0&0\end{pmatrix},
\qquad C_3=0.
\tag{6}
$$

Thus

$$
Q=\operatorname{diag}\left(\frac12,\frac12,0\right),
\qquad
Q_0=\operatorname{diag}\left(\frac16,\frac16,-\frac13\right),
\qquad
V_4(e_c)=\frac34.
\tag{7}
$$

The pure-c gradient is \(\nabla_cV_4(e)=3e\). The remaining block gradients vanish at this profile by the accepted scalar symmetries. Hence

$$
q_*(t)=\frac{Ae_c}{T-t},\qquad
p_*(t)=-\frac{Ae_c}{\mu(T-t)^2}
\tag{8}
$$

is an exact full scalar trajectory. In its pure-c equation \(c''=\mu\nabla_cV_4(c)\), the coefficient identity is \(2A=3\mu A^3\). Its energy vanishes exactly:

$$
-\frac{A^2}{2\mu}+\frac34A^4=0.
\tag{9}
$$

All physical moments vanish because the only nonzero position and momentum profiles are proportional.

The complete Hessian at \(e_c\), in the actual mass-one coordinate metrics, is as follows. Entries in the \(b\) row occur in each of the six copies.

| Block | Hessian eigenvalue | Multiplicity |
| --- | ---: | ---: |
| \(c\), radial | \(9\) | \(1\) |
| \(c\), physical rotation | \(3\) | \(3\) |
| \(c\), other shape | \(-3/5\) | \(2\) |
| \(c\), other shape | \(-12/5\) | \(1\) |
| \(s\), axial | \(-18\mu\) | \(1\) |
| \(s\), off-axis | \(-9\mu\) | \(2\) |
| \(s\), planar trace-free | \(0\) | \(2\) |
| \(a\), planar | \(-4/35\) | \(2\) |
| \(a\), axial | \(-16/35\) | \(1\) |
| \(b\) | \(-12\mu/5\) | \(1\) |
| \(b\) | \(-6\mu/5\) | \(2\) |
| \(b\) | \(12\mu/5\) | \(2\) |

No mixed Hessian block is omitted. Separate perpendicular parity, spin-one time parity, and the accepted conjugation symmetry exclude such blocks at a pure-c point. Higher mixed terms remain in the nonlinear equations.

Here are direct reproducible reductions for this table. In the seven tensor coordinates \((\alpha,\beta,\gamma,d,\epsilon,z,\eta)\), use

$$
C_1=
\begin{pmatrix}
\alpha&\beta&\gamma\\
\beta&d&\epsilon\\
\gamma&\epsilon&-\alpha-d
\end{pmatrix},
\qquad
C_2=
\begin{pmatrix}
\beta&d&\epsilon\\
d&z&\eta\\
\epsilon&\eta&-\beta-z
\end{pmatrix},
$$

$$
C_3=
\begin{pmatrix}
\gamma&\epsilon&-\alpha-d\\
\epsilon&\eta&-\beta-z\\
-\alpha-d&-\beta-z&-\gamma-\eta
\end{pmatrix}.
\tag{10}
$$

Set \(n=\sum_i\operatorname{tr}C_i^2\), and retain the coordinate Gram matrix
\(\mathsf G_c=\frac12D^2n\). At
\((\alpha,d)=(1/2,-1/2)\), with the other coordinates zero, exact multiplication gives

$$
\operatorname{spec}
\left(\mathsf G_c^{-1}D^2\left[\frac92\operatorname{tr}Q_0^2\right]\right)
=\{9,\ 3^{[3]},\ (-3/5)^{[2]},\ -12/5\}.
\tag{11}
$$

The superscript denotes multiplicity. This generalized Hessian is necessary because the tensor coordinates in (10) are not orthonormal.

For the shear, write

$$
S=\begin{pmatrix}x&u&v\\u&y&w\\v&w&-x-y\end{pmatrix},
\qquad |s|^2=2\operatorname{tr}S^2.
$$

The accepted mixed tensor is

$$
V_{sc}
=36\mu\left[
-n\operatorname{tr}S^2
+3\operatorname{tr}(S^2Q)
-\sum_i(\operatorname{tr}SC_i)^2
\right].
$$

At (6) it reduces exactly to

$$
V_{sc}=-27\mu(x+y)^2-18\mu(v^2+w^2).
\tag{12}
$$

Using \(2\operatorname{tr}S^2\) gives the displayed shear eigenvalues. Similarly,

$$
V_{ac}
=\frac4{35}(3a^{\mathsf T}Qa-2n|a|^2)
=-\frac2{35}(a_1^2+a_2^2)-\frac8{35}a_3^2,
\tag{13}
$$

which proves the spin-one row.

Finally, the accepted complete perpendicular coupling is

$$
V_{bc}=\frac{36\mu}{5}\sum_{\alpha=1}^6
\operatorname{tr}(B_\alpha^2Q_0),
\qquad |b|^2=\sum_\alpha\operatorname{tr}B_\alpha^2.
\tag{14}
$$

Its Hessian is \((72\mu/5)\mathcal J_{Q_0}\), where
\(\mathcal J_QB=\Pi_0(BQ+QB)/2\). At (7), this Jordan operator has spectrum
\(\{-1/6,(-1/12)^{[2]},(1/6)^{[2]}\}\), giving the last three rows.

The script differentiates these polynomial expressions using their exact Gram matrices, computes the spectra over the rationals, and checks the dimension identities below. Its successful output is archived; no floating-point sign decision is used.

## Autonomous rescaling and mode count

Fix a possible blowup time \(T\), and put

$$
u=T-t,\qquad \tau=-\log u,\qquad
Q=u q,\qquad P=u^2Gp.
\tag{15}
$$

Quartic homogeneity gives the exact autonomous system

$$
Q'=P-Q,\qquad P'=-2P-G\nabla V_4(Q).
\tag{16}
$$

The prime denotes \(d/d\tau\). Its stationary manifold is

$$
\mathcal O=\{(ARe_c,ARe_c):R\in SO(3)/D_3\}.
\tag{17}
$$

The stabilizer is finite: the planar harmonic in (2) fixes its normal axis and three undirected in-plane symmetry axes. Thus the orbit has dimension three.

For a configuration variation \(\eta\), the linearized second-order equation is

$$
\eta''+3\eta'=L\eta,\qquad
L=-G D^2V_4(Ae_c)-2I.
\tag{18}
$$

Its full configuration spectrum is

| Block | \(L\) eigenvalue | Multiplicity |
| --- | ---: | ---: |
| \(c\) | \(4,\ 0,\ -12/5,\ -18/5\) | \(1,\ 3,\ 2,\ 1\) |
| \(s\) | \(10,\ 4,\ -2\) | \(1,\ 2,\ 2\) |
| \(a\) | \(-74/35,\ -86/35\) | \(2,\ 1\) |
| all \(b\) | \(-6/5,\ -8/5,\ -14/5\) | \(6,\ 12,\ 12\) |

For each eigenvalue \(\ell\), the first-order roots are

$$
\lambda_\pm(\ell)=\frac{-3\pm\sqrt{9+4\ell}}2.
\tag{19}
$$

In particular, the complete ninety-dimensional system has

$$
\boxed{
\dim E^-=83,\qquad
\dim E^0=3,\qquad
\dim E^+=4.
}
\tag{20}
$$

The positive roots are \(1\) in the radial c direction, \(1\) in two shear directions, and \(2\) in the remaining shear direction. The radial positive mode changes \(T\). The three zero roots are exactly the tangent of (17), and they are semisimple. Every other root has strictly negative real part; the least magnitude of a stable real part is \(\delta_*\) in (3), coming from the \(\ell=-6/5\) perpendicular block.

All sixty perpendicular phase directions are therefore stable in the rescaled system. This does not say their physical positions stay bounded. For example, the least decaying rescaled perpendicular mode permits physical growth of order \(u^{-1+\delta_*}\), slower than the leading c growth \(u^{-1}\). Its canonical momentum is retained and can grow at the corresponding differentiated rate.

The three shear instabilities are also retained. The pure-c ray is not an attracting open channel in the ninety-dimensional phase space.

## Nonlinear escape manifold

Fix one point \(Z_*=(ARe_c,ARe_c)\) of (17), and write
\(Z=Z_*+\eta\). Equation (16) takes the exact form

$$
\eta'=\mathcal A_R\eta+\mathcal N_R(\eta),
\qquad
\mathcal N_R(\eta)=O(|\eta|^2),
\tag{21}
$$

where \(\mathcal N_R\) includes every term of the actual full quartic. All bounds are uniform in the compact orientation orbit.

The following integral constructs solutions converging to this specified \(Z_*\). Let \(\Pi_-\) be the stable projector and \(\Pi_{0+}\) its center-plus-unstable complement. For \(v\in E^-\), solve

$$
\begin{aligned}
\eta(\tau)={}&e^{\mathcal A_R\tau}v
+\int_0^\tau
e^{\mathcal A_R(\tau-\sigma)}
\Pi_-\mathcal N_R(\eta(\sigma))\,d\sigma\\
&-\int_\tau^\infty
e^{\mathcal A_R(\tau-\sigma)}
\Pi_{0+}\mathcal N_R(\eta(\sigma))\,d\sigma.
\end{aligned}
\tag{22}
$$

The lower endpoint \(\tau=0\) is arbitrary after translating the autonomous time. On the stable range the forward kernel decays at every rate below \(\delta_*\); on the other range the backward kernel is bounded or decays. In the norm

$$
\|\eta\|_\delta=\sup_{\tau\ge0}e^{\delta\tau}|\eta(\tau)|,
$$

the quadratic remainder makes (22) a contraction in a sufficiently small ball. The second integral is convergent even on the zero eigenspace, because its integrand decays as \(e^{-2\delta\sigma}\). The solution has

$$
\eta(0)=v+h_R(v),\qquad
h_R(v)\in E^{0+},\qquad
h_R(v)=O(|v|^2).
\tag{23}
$$

The usual differentiated integral equations, or the equivalent local stable-manifold graph equations for this smooth autonomous vector field, give a smooth disk. This is an eighty-three-dimensional strong stable disk of the actual polynomial system. Rotating it gives an eighty-six-dimensional local center-stable manifold over (17). The limiting orientation is its asymptotic projection.

Return to physical variables at a fixed initial physical time \(t_0\), allowing \(T>t_0\) to vary. The map

$$
(T,R,v)\longmapsto
\left(
\frac{Q_R(v)}{T-t_0},
\frac{G^{-1}P_R(v)}{(T-t_0)^2}
\right)
\tag{24}
$$

has rank \(1+3+83=87\) near \(v=0\). The new \(T\)-direction is transverse to the center-stable manifold: at the ray it is the radial c positive mode in (19). Equation (24) defines \(\mathscr E\). Uniqueness of the original flow makes this family locally invariant, and (22) proves the asymptotics (4).

This construction adjusts three shear conditions after \(T\) has been allowed to vary. It does not throw away those modes from the original equation. The graph \(h_R\), and the corresponding graph after varying \(T\), contain their full nonlinear dependence on the remaining variables.

In particular, all sixty perpendicular coordinates may be used as free local graph coordinates. The stable tangent contains the entire perpendicular phase space, and the perpendicular coordinate projection has full rank there. Nonzero perpendicular perturbations generally generate c-shape and shear responses through (21). The construction includes those responses, rather than imposing a diagonal or rank-one perpendicular ansatz.

## Physical constraint correction

Every member of \(\mathscr E\) has conserved \(H\) and physical moments, but their values need not vanish. The stable modes explicitly provide the corrections needed for zero values.

Work first at the ray point with \(u=1\), so \(q=Ae_c\) and \(Gp=Ae_c\). The stable radial c root is \(-4\). Its variation has

$$
\delta Q=\varepsilon e_c,\qquad
\delta P=-3\varepsilon e_c.
$$

Using (1), (7), and \(A^2=2/(3\mu)\), its energy differential is

$$
\boxed{
dH=\frac{5A}{\mu}\,\varepsilon.
}
\tag{25}
$$

For the physical rotation charges, choose generators \(\xi_i\) and put
\(r_i=\xi_i(Ae)\). Their Gram matrix is positive definite because the stabilizer is finite. The stable rotation root is \(-3\), with

$$
\delta Q_c=r,\qquad \delta P_c=-2r.
$$

For the convention \(J_\xi=p\cdot\xi q\), its charge differential is

$$
\boxed{
dJ_{\xi_i}=\frac3\mu\langle r_i,r\rangle.
}
\tag{26}
$$

The radial mode has zero rotation charge, and the rotation modes have zero energy differential. Thus these four stable coordinates map invertibly to \((H,J_{SO(3)})\). Changing the fixed exterior scale multiplies the nonzero factors in (25)–(26) and does not change their rank.

For \(SO(6)\), the moment depends only on the perpendicular phase matrix. Use the full perpendicular projection as graph coordinates, prescribe a small generic rank-five matrix \(b\in\mathbb R^{6\times5}\), and take

$$
p_b=\lambda b
\tag{27}
$$

for any fixed real \(\lambda\). Then \(J_{SO(6)}=0\) exactly. Keeping these prescribed perpendicular coordinates fixed, use (25)–(26) and the implicit-function theorem to correct \(H,J_{SO(3)}\) by the four stable c coordinates. The required corrections are quadratic in the added stable data when these have no radial-energy or rotational-charge component at first order. They remain on \(\mathscr E\) by construction, and they do not change \(J_{SO(6)}\).

This produces actual \(H=J=0\) escaping trajectories with generic rank-five perpendicular positions; it does not require the perpendicular dynamics to remain proportional as in (27). Conservation propagates the initial zero charges. Small planar-shear stable data may also be prescribed, so occupied shear variables and their feedback need not vanish.

For clarity, at a nonzero generic rank-five b point the \(SO(6)\) configuration action is free: a skew \(6\times6\) matrix that annihilates the five-dimensional column span must vanish. Hence its moment differential has rank fifteen in the freely available perpendicular momentum variables. Equations (25)–(26) add four independent constraint directions. The constrained escape family is therefore locally sixty-eight-dimensional at these regular points:

$$
87-(15+3+1)=68.
\tag{28}
$$

Its quotient by the locally free eighteen-dimensional physical rotation group has dimension fifty, and its exterior section quotient has dimension forty-nine. At \(b=0\) the \(SO(6)\) moment has a singular zero level; these regular dimension counts are not asserted at that point.

## Exterior section and exact escape map

Let

$$
\Sigma_R^{\mathrm{out}}
=\{|c|=R,\ \dot{|c|}>0\}.
\tag{29}
$$

The appropriate full phase normalization on this section is

$$
\left(\frac qR,\frac{Gp}{R^2}\right).
\tag{30}
$$

For a fixed orientation \(U\in SO(3)\), its limiting normalized pair is

$$
(Ue_c,Ue_c/A).
\tag{31}
$$

Choose a small normalized patch of \(\mathscr E\cap\Sigma_{R_1}^{\mathrm{out}}\) with stable deviation \(\epsilon\) from its limiting orientation and ray. Equations (4) and (22) give, uniformly forward,

$$
u|c|=A+O(\epsilon u^\delta/u_1^\delta),
\qquad
u^2\dot{|c|}=A+O(\epsilon u^\delta/u_1^\delta).
\tag{32}
$$

After shrinking the patch, these relations imply (5). Every \(R_2>R_1\) is reached once at a finite time before \(T\). The actual flow defines a smooth section map

$$
\mathscr S_{R_2,R_1}:
\mathscr E\cap\Sigma_{R_1}^{\mathrm{out}}
\longrightarrow
\mathscr E\cap\Sigma_{R_2}^{\mathrm{out}}.
\tag{33}
$$

It preserves the physical constraint subset. In stable coordinates relative to the limiting orientation and blowup time, its deviation satisfies

$$
|\eta_{R_2}|
\le C_\delta\epsilon
\left(\frac{R_2}{R_1}\right)^{-\delta},
\qquad
t_{R_2}-t_{R_1}
=A\left(\frac1{R_1}-\frac1{R_2}\right)
+O\left(\frac{\epsilon}{R_1}\right).
\tag{34}
$$

These are coordinates on an actual nonlinear section map. They are not a replacement of that map by its linearization. The first estimate follows from (22) and
\(\tau_{R_2}-\tau_{R_1}=\log(R_2/R_1)+O(\epsilon)\); the second follows by subtracting \(u_{R_i}=A/R_i+O(\epsilon/R_i)\).

The derivative of \(|c|\) is strictly positive on the entire subsequent trajectory. Thus (33) has no later same-radius incoming branch. Its forward endpoint at infinity occurs at finite physical time, with

$$
T-t_{R_1}=\frac A{R_1}\bigl(1+O(\epsilon)\bigr).
\tag{35}
$$

Time reversal gives a separate incoming family emerging from such a finite past endpoint. It does not join the outgoing family through a finite phase-space point at infinity.

## Relation to the selected tube

The local selected-cone result concerns a bounded occupied energy band and a thin full normal radius. The present section is an exterior c-shape section. To compare units, for a fixed positive reference energy \(E\) put

$$
\bar q=E^{-1/4}q,\qquad
\bar p=E^{-1/2}p,\qquad
\bar R=E^{-1/4}R.
$$

On the ray,

$$
E^{-1/2}|p_c|
=\frac{\bar R^2}{A\mu},
\tag{36}
$$

so the complete normalized normal phase radius grows at least as this quantity for large \(\bar R\). No momentum component is hidden in a configuration-only escape claim.

This section differs both in shape and in scale from the positive tetrahedral thin-return section
\(v=0,\ p_v<0,\ |(b,p_b,c,p_c)|=O(r)\). The planar profile has \(Q_0\ne0\), whereas the tetrahedral profile has \(Q_0=0\).

If a trajectory from the selected outgoing tube is shown to enter the small patch of \(\mathscr E\cap\Sigma_R^{\mathrm{out}}\), its future cannot supply a same-radius incoming branch. Such an entry has not been proved here. The three required shear conditions, as well as the finite connecting flight through the intervening region, remain part of that matching problem.

Moreover \(\mathscr E\) has codimension three in full scalar phase space. Its zero-return property cannot be applied to an unrestricted boundary trace or to all terms in \(d_{\mathrm{other}}\). The complementary shear departures, other spin-three orientations, and other exterior trajectories remain unclassified.

The complete Hessian, nonlinear graph, physical constraint correction, and section map are new scalar information. They do not define a quantum reducing subspace, prove a full-fiber incoming estimate, select a boundary condition at infinity, or settle the unrestricted normal approximate spectrum.
