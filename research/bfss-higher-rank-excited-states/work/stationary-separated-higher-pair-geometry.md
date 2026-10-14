# Stationary separated higher-pair geometry

Date: 2026-10-14. Batch: 044. Status: actual zero-angular-momentum geometry for the separated two-switch \(D\to P_{004}\) route, including its force-generated separation, the chronological intermediate occupation, and continuity of the nonzero principal transfer coefficient. The batch-043 Clifford tensor is reused without recalculation. This note supplies the geometry and principal coefficient; the stationary operator estimate requires the separate positive-root Fourier integral construction. The unit [ENTRY](../ENTRY.md) was read in full.

## Original contact data

Use the same fixed-energy source family and fixed odd envelope \(g_\epsilon(R,C)\) as [the stationary contact source](stationary-contact-source-family.md). Its support satisfies

$$
|R-R_0|<\epsilon,\qquad
\epsilon/4<|C|<3\epsilon/4,
\tag{1}
$$

with \(\epsilon>0\) fixed before \(h\to0\). Its central principal contact data are \(q=0\), \(p_R=p_C=0\), and \(p_q=\nu_E(R,C)u\). The outgoing \(D\) principal Lagrangian starts from this same contact section and follows the actual \(D\) Hamiltonian. It is not assigned a new bend or a different incoming momentum.

For the present calculation write

$$
R=\sqrt2\,a,\qquad
C=\sqrt{2/3}\,x,\qquad
q=\sqrt{2/3}\,z\,u,
\qquad
s=2a,\quad
r_{12}=\sqrt{(a+x)^2+z^2},\quad
r_{23}=\sqrt{(a-x)^2+z^2}.
\tag{2}
$$

The body axis of the long root is allowed to rotate. The exact reduced principal kinetic energy is

$$
\boxed{
K=\frac{p_a^2}{4}+\frac34(p_x^2+p_z^2)
+\frac{(xp_z-zp_x)^2}{4a^2}.
}
\tag{3}
$$

The final term is essential when \(x\ne0\). Holding the long axis fixed and retaining only the first two terms changes the zero-angular-momentum trajectory.

All four relevant branches have this same kinetic energy, with potentials

$$
\begin{aligned}
V_D&=2r_{12}+2r_{23},\\
V_{022}&=2r_{23}+2s,&
V_{202}&=2r_{12}+2s,&
V_{004}&=4s.
\end{aligned}
\tag{4}
$$

The two elementary transfer gaps are

$$
\delta_{12}=2(s-r_{12}),\qquad
\delta_{23}=2(s-r_{23}).
\tag{5}
$$

Thus \(\delta_{12}\) is the \(D\to022\) gap and the \(202\to004\) gap; \(\delta_{23}\) is the \(D\to202\) gap and the \(022\to004\) gap.

Put \(a(0)=A>0\), \(x(0)=X\), \(z(0)=0\), \(p_a(0)=p_x(0)=0\), and

$$
w=\frac32p_z(0)=\sqrt{3/2}\,\nu_E(R,C)>0,
\qquad
\varepsilon=X/A,\qquad
\mu=A/w^2,\qquad \rho=wt/A .
\tag{6}
$$

Here \(\varepsilon\) is the dimensionless shape asymmetry, distinct from the envelope width \(\epsilon\). For the fixed-energy source,
\(w^2=3(E-4A)/(1+X^2/(3A^2))\).
Large speed means choosing a sufficiently large fixed energy, followed by the limit \(h\to0\).

## Free coincidence

An explicit Cartesian realization makes the angular constraint visible. Let \(\mathbf A\) be the half long-root vector and \(\mathbf M\) the displacement of the middle center from the midpoint of the other two. Their kinetic energy is
\(|\dot{\mathbf A}|^2+|\dot{\mathbf M}|^2/3\), and the initial zero-angular-momentum velocities are

$$
\mathbf A(0)=Ae,\qquad
\mathbf M(0)=Xe,\qquad
\dot{\mathbf A}(0)=-\frac{Xw}{3A}u,\qquad
\dot{\mathbf M}(0)=wu .
\tag{7}
$$

In the absence of the potential force they give exactly

$$
\mathbf A=Ae-\frac{Xwt}{3A}u,\qquad
\mathbf M=Xe+wt\,u.
\tag{8}
$$

The long length is \(s=2|\mathbf A|\), and the short lengths are
\(r_{12}=|\mathbf A+\mathbf M|\),
\(r_{23}=|\mathbf A-\mathbf M|\).
A direct calculation gives

$$
\boxed{
\begin{aligned}
r_{12}^2-s^2
&=A^2\left(1-\frac{2\varepsilon}{3}
-\frac{\varepsilon^2}{3}\right)(\rho^2-3),\\
r_{23}^2-s^2
&=A^2\left(1+\frac{2\varepsilon}{3}
-\frac{\varepsilon^2}{3}\right)(\rho^2-3).
\end{aligned}}
\tag{9}
$$

Every sufficiently small asymmetric free ray therefore reaches the simultaneous equilateral corner at \(\rho=\sqrt3\). The fact that the original profile avoids \(C=0\) does not by itself prove separated crossings. The actual force is needed, and the sign of its correction determines the chronology.

## Actual force calculation

On the \(D\) branch the Cartesian equations are

$$
\begin{aligned}
\ddot{\mathbf A}
&=-\frac{\mathbf A+\mathbf M}{r_{12}}
-\frac{\mathbf A-\mathbf M}{r_{23}},\\
\ddot{\mathbf M}
&=-3\left(
\frac{\mathbf A+\mathbf M}{r_{12}}
-\frac{\mathbf A-\mathbf M}{r_{23}}\right).
\end{aligned}
\tag{10}
$$

They preserve total angular momentum and are equivalent to (3)--(4). For \(X=0\), write
\(\mathbf A/A=a(\rho)e\), \(\mathbf M/A=z(\rho)u\).
To first order in \(\mu\),

$$
\begin{aligned}
a(\rho)&=1+\mu a_1(\rho)+O(\mu^2),\\
z(\rho)&=\rho+\mu z_1(\rho)+O(\mu^2),\\
a_1(\rho)&=-2\left[\rho\operatorname{arsinh}\rho
-\sqrt{1+\rho^2}+1\right],\\
z_1(\rho)&=-3\rho\sqrt{1+\rho^2}
-3\operatorname{arsinh}\rho+6\rho.
\end{aligned}
\tag{11}
$$

Consequently the symmetric equilateral event occurs at

$$
\rho_c=\sqrt3+\mu(2\sqrt3-3\ell)+O(\mu^2),
\qquad \ell=\operatorname{arsinh}\sqrt3.
\tag{12}
$$

For the first variation in \(\varepsilon\), put

$$
\mathbf A/A=a(\rho)e+\varepsilon f(\rho)u+O(\varepsilon^2),
\qquad
\mathbf M/A=\varepsilon g(\rho)e+z(\rho)u+O(\varepsilon^2).
$$

The initial data are \(f(0)=0\), \(f'(0)=-1/3\), \(g(0)=1\), \(g'(0)=0\). Linearizing (10) along the leading free ray gives

$$
f=-\rho/3+\mu f_1+O(\mu^2),\qquad
g=1+\mu g_1+O(\mu^2),
\qquad
f_1''=\frac{8\rho}{3(1+\rho^2)^{3/2}},
\quad
g_1''=-\frac{8\rho^2}{(1+\rho^2)^{3/2}}.
\tag{13}
$$

With zero initial correction and derivative, integration yields

$$
f_1=\frac83(\rho-\operatorname{arsinh}\rho),\qquad
g_1=-8\left[\rho\operatorname{arsinh}\rho
-2\sqrt{1+\rho^2}+2\right].
\tag{14}
$$

The body asymmetry is \(x=\mathbf A\cdot\mathbf M/|\mathbf A|\). Evaluate it at the zero of the mean gap
\((\delta_{12}+\delta_{23})/2\); this event agrees with (12) up to even \(O(\varepsilon^2\mu)\) corrections. Equations (11)--(14) give

$$
\boxed{
x_{\rm event}
=X\left[\mu C_*+O(\mu^2+\mu\varepsilon^2)\right],
\qquad
C_*=22-\frac{29}{\sqrt3}\ell.
}
\tag{15}
$$

The absence of a term independent of \(\mu\) also follows from the exact free identity (9). The error is odd in \(X\), by the exchange of the two short roots.

The sign is strict and can be fixed without numerical inference:

$$
\frac{\ell}{\sqrt3}
=\frac23\sum_{n=0}^{\infty}\frac{3^{-n}}{2n+1}
>\frac{2152}{2835}>\frac{22}{29},
\qquad
C_*<-\frac{38}{2835}<0.
\tag{16}
$$

For reference \(C_*=-0.0500338927274\ldots\). Its small magnitude explains why a force-free or fixed-axis approximation gives a misleading crossing picture.

## Ordered broken flow

Along the actual \(D\) flow both root-transfer slopes are

$$
\dot\delta_i
=-\sqrt3\,w\,[1+O(|\varepsilon|+\mu)],
\qquad i=12,23,
\tag{17}
$$

in fixed neighborhoods of their events. The implicit function theorem and (15) imply

$$
\boxed{
t_{23}-t_{12}
=\frac Aw\left[
\frac{2C_*}{\sqrt3}\mu\varepsilon
+O(\mu^2|\varepsilon|+\mu|\varepsilon|^3)
\right].
}
\tag{18}
$$

Equivalently, the leading term is \(2C_*AX/(\sqrt3w^3)\), with error
\(O(A^2|X|/w^5+|X|^3/(Aw^3))\), uniformly for \(A\) in a compact positive interval. For sufficiently large fixed \(w\) and sufficiently small fixed nonzero \(X/A\),

$$
\boxed{
\begin{array}{ll}
X>0:&D220\longrightarrow M202\longrightarrow P004,\\
X<0:&D220\longrightarrow M022\longrightarrow P004.
\end{array}}
\tag{19}
$$

The first switch changes the Hamiltonian. The second event must therefore be followed on \(M202\) or \(M022\), not on a continuation of the \(D\) ray. At the first event the two branches have equal principal energy, and their position and momentum agree. The force changes by the gradient of the first gap. Over the interval
\(\Delta t=O(A|X|/w^3)\), the resulting position difference from the unswitched trajectory is \(O(\Delta t^2)\). By (17), the second event time changes by only

$$
O(\Delta t^2/w)=O(A^2X^2/w^7).
\tag{20}
$$

This is smaller than the separation in (18).

The sign of the immediate force correction is also favorable. At the central equilateral point,

$$
d\delta_{12}=(3,-1,-\sqrt3),\qquad
d\delta_{23}=(3,1,-\sqrt3),\qquad
G^{-1}=\operatorname{diag}(1/2,3,3/2).
$$

Their kinetic inner product is \(6\). Switching at the first crossing changes the remaining gap acceleration by \(-6+o(1)\), so it assists the downward second crossing. Both branches remain nonglancing in the same forward normal direction, by the positive free normal velocity and continuity.

The short-short resonance may also occur in this corridor; it is not silently removed from the retained occupation-four cluster. Its slope is nonzero on the fixed lobes. For example,

$$
\frac{d}{dt}\,2(r_{23}-r_{12})
=\frac{4Xw}{\sqrt3A}
+O\!\left(\frac{|X|}{w}+\frac{X^2w}{A^2}\right)
\tag{21}
$$

near its event. It does not form either minimal two-transfer route in (19). Its analytic effect belongs to the complete retained-cluster estimate.

Choosing the existing envelope parameter \(\epsilon\) sufficiently small, then fixing it, gives a positive lower bound for the separation on its two supports. The lower bound is of order \(\epsilon/w^3\), not \(\epsilon/w\). All constants may depend on the fixed energy and shape width; no estimate uniform as \(\epsilon\to0\) is asserted.

## Principal coefficient and Weyl relation

Let \(\mathcal B_X\) be the chronological product of the actual two canonical pair-transfer matrices, with the full \(D\) internal transport before the first crossing and the full intermediate transport between the two crossings. Remove only the ordinary final diagonal propagation. The physical scalar actions and flux half densities remain attached to their actual branch canonical maps.

The two orders at the symmetric corner have the same minimal external tensor. Therefore the batch-043 result implies the one-sided coefficient limits

$$
\mathcal B_X\longrightarrow
\frac12 M(s_*)U_w\qquad (X\to0^\pm),
\tag{22}
$$

where \(M\) is the complete two-order sum, including the fermionic input columns, in [the stationary higher-pair transfer](stationary-higher-pair-transfer.md). No Clifford contraction is repeated here. In particular,

$$
\left\langle p_*,\frac12M(s_*)U_w\mathcal R_C\right\rangle
=\frac{4\sqrt{5\lambda}}{s_*^4}+O(w^{-2})\ne0
\tag{23}
$$

for sufficiently large fixed \(w\).

In physical Hamilton time a single canonical Hamiltonian vertex \(h^2B\) contributes \(-ihB\) to the interaction equation. At two separated simple crossings with slopes \(\alpha_1,\alpha_2<0\), their full Fresnel factors give the leading multiplier

$$
\frac{2\pi i h^3}{\sqrt{|\alpha_1\alpha_2|}}\,\mathcal B_X.
\tag{24}
$$

The positive-root spatial equation has the vertex and time change needed to recover this same Hamilton-time expression; arbitrary normalization of a scalar normal root must not change this factor. As \(X\to0^\pm\), (22)--(24) tend

$$
-\frac{i\pi h^3}{\alpha_*}\,
M(s_*)U_w,
\tag{25}
$$

the batch-043 simultaneous-crossing coefficient. This is a limit of principal coefficients after the appropriate actions and transports are identified. A uniform passage asymptotic when the separation is comparable to \(\sqrt h\) would require a separate coalescing-crossing construction. The fixed \(\epsilon\), then \(h\to0\), regime here avoids that issue.

The actual contact symbol depends smoothly on \((R,C)\), equals the known nonzero multiple of \(\mathcal R_C\) at \(C=0\), and uses the original aspect-adapted source. The branch trajectories, stopping times, pair-transfer tensors and internal transports are smooth on each fixed lobe. Equations (22)--(23) therefore supply a nonzero lower bound for the selected composed principal coefficient on sufficiently small fixed support of the original \(g_\epsilon\). There is no new power of \(h\) from a squeezed shape localization.

The compensated Weyl involution acts on the reduced coordinates by
\((a,x,z,p_a,p_x,p_z)\mapsto(a,-x,z,p_a,-p_x,p_z)\).
It exchanges the two gaps and the two intermediate occupations in (19). The full canonical transfer and transport are equivariant. Taking the detector on one lobe and its actual Weyl image on the other preserves \(\Lambda=(6,6,6,0)\) and \(C=-1\). The two disjoint supports of the odd scalar profile do not cancel their squared norm. No independent sign choice for a labeled-fiber detector is inserted.

## Scope and inventory

This note proves that the existing off-symmetric source has an actual chronological two-switch path, with a nonzero selected principal coefficient. It supplies the geometric input needed for a selected secondary \(O(h^3)\) stationary map and the isolated composed \(h^{13/3}\) law. It does not by itself prove either operator estimate, the physical full-state separation from every other history, or a global radiation statement.

Only this Markdown note was created in this branch during batch 044. The writer read the exact unit entry, the relevant own-unit source/flow notes, and the already established transport and transfer notes. No previous certificate, ODE integrator, or symbolic solver was run. The formulas (11)--(18) were derived analytically.

The child calculation used one inline \(\texttt{uv run --no-project python}\) evaluation of \(\ell\) and \(C_*\). Its sole descendant used two inline elementary Python checks of the same constants and a rational lower bound for the logarithm. They made no file changes or persisted scripts. The writer's final check was limited to the new note's display delimiters and whitespace. No STATUS, report, ENTRY, or commit was changed. All child work and subprocesses were stopped after delivering the calculation.
