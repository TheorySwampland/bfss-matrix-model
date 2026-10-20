# Spectator free-c nonlinear escape

Date: 2026-10-20. Batch: 066. Status: actual nonlinear Gaussian stable fibers, a zero-energy and zero-charge escaping family of dimension \(23\), and its exterior section map; these new deductions await independent review. The unit [ENTRY](../ENTRY.md) was reread fully. Accepted inputs are the [full normal Gaussian dichotomy](spectator-free-c-normal-dichotomy.md), [exact free-c family with perpendicular motion](spectator-tetrahedral-feedback.md#exact-escape-with-perpendicular-motion), and the [separate scalar parity](spectator-hyperbolic-nonlinear-extension.md#exact-fixed-factor). No unchanged coefficient, certificate, diagnostic, or independent review is rerun.

## Result

There are actual solutions of the complete \(90\)-dimensional scalar Hamilton equation that escape with

$$
c(t)=(y_0+vt)e+O(e^{-\beta t^2/2}),\qquad v>0,
\tag{1}
$$

and are not confined to the exact linear configuration subspace of the accepted free channel. The construction retains the entire scalar equation and all normal momenta. Its six independent nonlinear stable parameters move in the cubic shape and off-diagonal shear directions and select the complementary data by a convergent future integral.

For a reference with nonzero perpendicular motion, the same construction also retains the actual \(cb\) cross-block and its nonlinear feedback. The resulting local family has dimension \(23\) on the exact characteristic set \(H=J=0\). Its intersection with a sufficiently far exterior section \(|c|=R\) has dimension \(22\). On the generic stratum, quotient by the eight-dimensional physical rotation orbit gives dimensions \(15\) and \(14\), respectively.

These are dimensions of a constructed family, not of an open escape set. Arbitrary perpendicular spatial polarization and the other center data are not retained. In particular, a strong stable fiber over the \(b=0\) reference stays in \(b=0\) by symmetry; this fact is stated rather than hidden inside a full-space stable-manifold assertion.

## Exact reference family

Fix a tetrahedral frame and a unit perpendicular spatial vector \(u\in S^5\). In that frame, let

$$
s=s(S),\qquad S\in\mathcal D,\qquad
b=B\otimes u,\qquad B\in\mathcal D,\qquad
a=0,\qquad c=ye,
\tag{2}
$$

with the momenta in the same linear spaces. The accepted exact Hamiltonian on this invariant subspace is

$$
H=H_+(m)-\frac{\mu}{2}p_y^2,\qquad
m=(s,B,p_s,p_B)\in T^*(\mathcal D_s\times\mathcal D_B),
\tag{3}
$$

where

$$
H_+(m)=\frac12|p_s|^2+\frac14|p_B|^2+V_+(s,B),
\qquad
V_+\ge\beta_b(|s|^2+|B|^2)^2,\quad \beta_b>0.
\tag{4}
$$

Every positive level of \(H_+\) is compact. Thus its complete flow \(m(t)\), and every time derivative of its coordinates, are bounded. Put

$$
v(m)=\sqrt{2\mu H_+(m)},\qquad
y(t)=y_0+v(m)t,\qquad p_y=-v(m)/\mu.
\tag{5}
$$

This gives an exact forward free-c escape with \(H=J=0\). All zero-charge statements hold before quotient: the Cartan configuration and momentum matrices commute, and one perpendicular spatial polarization has zero \(\operatorname{SO}(6)\) moment.

Work locally in a compact positive energy band

$$
0<E_-\le H_+(m)\le E_+<\infty,
\tag{6}
$$

with \(y_0\) in a bounded interval. The band is used for uniform constants, and does not constrain an individual solution to be periodic. Allow the tetrahedral frame to rotate by \(\operatorname{SO}(3)\), and allow \(u\) to vary.

On the stratum where \((B,p_B)\ne(0,0)\), these references form a smooth local family \(\mathcal A\) of dimension

$$
\dim\mathcal A
=\underbrace{8}_{m}
+\underbrace{1}_{y_0}
+\underbrace{3}_{\text{tetrahedral frame}}
+\underbrace{5}_{u}
=17.
\tag{7}
$$

The discrete tetrahedral identifications and \((B,p_B,u)\sim(-B,-p_B,-u)\) do not affect the local dimension. Choosing nonzero \(B,p_B\) arbitrarily small at a fixed time makes this reference family arbitrarily close there to the \(b=0\) shear escape. Smallness of the perpendicular factor for all subsequent time is not asserted.

## Full nonlinear equation

Let \(q_0(t)\) be one reference from (2)–(5), and use

$$
G=\operatorname{diag}\left(I_s,-\mu I_c,-\frac{3\mu}{2}I_a,\frac12I_b\right).
$$

For the difference between an actual solution and its reference, set

$$
X=(x,w),\qquad
x=q-q_0,\qquad
w=\frac{\dot q-\dot q_0}{t}
=\frac{G(p-p_0)}{t},\qquad
\tau=\frac{t^2}{2}.
\tag{8}
$$

Choose \(t\ge T\) with \(T\) sufficiently large. The equation is exactly

$$
\frac{dX}{d\tau}=\mathcal A_m(\tau)X+\mathcal N_m(\tau,X),
\tag{9}
$$

where

$$
\mathcal N_m(\tau,X)
=
\begin{pmatrix}
0\\
-t^{-2}G\left[
\nabla V_4(q_0+x)-\nabla V_4(q_0)-D^2V_4(q_0)x
\right]
\end{pmatrix}.
\tag{10}
$$

Because \(V_4\) is quartic, \(q_0=O(t)\), and its other factors are bounded, there is a uniform bound on the band (6):

$$
\begin{aligned}
|\mathcal N_m(\tau,X)|
&\le C\left(t^{-1}|X|^2+t^{-2}|X|^3\right),\\
|D_X\mathcal N_m(\tau,X)|
&\le C\left(t^{-1}|X|+t^{-2}|X|^2\right).
\end{aligned}
\tag{11}
$$

This is the actual polynomial remainder; no cutoff Hamiltonian or omitted normal coordinate is used.

The accepted Gaussian principal matrix is unchanged by a bounded nonzero \(B\):

$$
\mathcal A_m(\tau)
=
\begin{pmatrix}0&I\\ A_2(v)&0\end{pmatrix}
+O(t^{-1}).
\tag{12}
$$

Indeed, the only terms quadratic in the large tetrahedral amplitude are the accepted cone Hessian. The \(c^2b^2\) Hessian in the \(b\) variables is zero on that cone. Its \(cb\) cross-block is now generally nonzero, but is only \(O(t)\) in the acceleration equation, hence \(O(t^{-1})\) in (12). The shear cross-block has the same order. Every \(b\) coordinate and momentum is included in (9)–(12).

The principal eigenvalues are therefore still

$$
\pm v\sqrt{\frac{24\mu}{5}}\quad(3\text{ each}),\qquad
\pm v\sqrt{12\mu}\quad(3\text{ each}),\qquad
\pm iv\sqrt{\frac{12\mu}{35}}\quad(3\text{ each}),\qquad
0\quad(72\text{ algebraically}).
\tag{13}
$$

Applying the accepted asymptotic gap argument to (12), choose constants

$$
0<\gamma<\beta<\alpha
<\sqrt{2\mu E_-}\sqrt{\frac{24\mu}{5}}.
\tag{14}
$$

After increasing \(T\), the stable rank-six projection \(P_s(\tau)\) and a complementary rank-eighty-four projection \(P_{cu}(\tau)\) have propagators satisfying

$$
\|\Psi_s(\tau,\sigma)\|\le C e^{-\alpha(\tau-\sigma)},\qquad
\|\Psi_{cu}(\sigma,\tau)\|\le C e^{\gamma(\tau-\sigma)},
\qquad \tau\ge\sigma\ge\tau_T.
\tag{15}
$$

The complementary estimate includes all center directions. It does not assume that their physical-time motion is bounded.

## Exact stable fiber

For \(\xi\in E_s(\tau_T)\), solve

$$
\begin{aligned}
X(\tau)={}&\Psi_s(\tau,\tau_T)\xi\\
&+\int_{\tau_T}^{\tau}
\Psi_s(\tau,\sigma)\mathcal N_m(\sigma,X(\sigma))\,d\sigma\\
&-\int_\tau^\infty
\Psi_{cu}(\tau,\sigma)\mathcal N_m(\sigma,X(\sigma))\,d\sigma.
\end{aligned}
\tag{16}
$$

The projections are included in the notation for the propagators. Use the Banach norm

$$
\|X\|_\beta
=\sup_{\tau\ge\tau_T}
e^{\beta(\tau-\tau_T)}|X(\tau)|.
\tag{17}
$$

On \(\|X\|_\beta\le r\), with \(r\) bounded, (11) and (15) bound the nonlinear map and its Lipschitz constant by

$$
\frac{Cr^2}{T}
\left(\frac1{\alpha-\beta}+\frac1{2\beta-\gamma}\right),
\qquad
\frac{Cr}{T}
\left(\frac1{\alpha-\beta}+\frac1{2\beta-\gamma}\right),
\tag{18}
$$

respectively. For sufficiently small \(|\xi|\), take \(r=2C|\xi|\) and make the second expression less than \(1/2\). The contraction gives a unique solution of (16) and

$$
\boxed{
|q(t)-q_0(t)|
+\frac{|G(p(t)-p_0(t))|}{t}
\le C|\xi|e^{-\beta(t^2-T^2)/2},
\qquad t\ge T.
}
\tag{19}
$$

It remains in the tube on which (11) was proved, for all future time. Hence it is an actual global forward solution of the unmodified scalar Hamilton equation.

At \(t=T\), the graph has the explicit form

$$
X(T)=\xi+h_{m,T}(\xi),\qquad
P_s(\tau_T)h_{m,T}=0,\qquad
h_{m,T}(\xi)=O(T^{-1}|\xi|^2),
\tag{20}
$$

with

$$
h_{m,T}(\xi)
=-\int_{\tau_T}^\infty
\Psi_{cu}(\tau_T,\sigma)\mathcal N_m(\sigma,X(\sigma))\,d\sigma.
\tag{21}
$$

Equations (16) and (21) make the selected complementary initial data concrete. In canonical variables, the graph correction in position is \(O(T^{-1}|\xi|^2)\), and its momentum correction is \(O(|\xi|^2)\). The linear stable momentum is of order \(T|\xi|\), as required by the Gaussian modes. Thus a disk inside a prescribed small Euclidean phase neighborhood uses a scaled radius of order \(T^{-1}\) times that neighborhood radius.

The solution and graph are smooth in \(\xi\). They are also smooth in the local reference parameters. On the compact positive-factor band, every fixed finite derivative order of the reference flow grows at most \(C_k e^{C_k t}\). Derivatives involving \(v\), \(y_0\), or the physical frame add at most polynomial factors in \(t\). These factors are absorbed by any fixed arbitrarily small loss in the Gaussian margin in (14). Differentiating (16), with such margins, gives the smooth dependence at each finite order.

There is a unique asymptotic reference in \(\mathcal A\). Gaussian closeness of two references first forces their tetrahedral direction, radial velocity, and radial intercept to agree. Their remaining bounded factors obey a smooth finite-dimensional flow whose inverse derivative grows at most \(e^{Ct}\). Applying that inverse to a Gaussian difference forces their initial factor data to agree as well. Consequently the six-dimensional fibers assemble locally into an embedded stable family

$$
W^s(\mathcal A),\qquad
\dim W^s(\mathcal A)=17+6=23.
\tag{22}
$$

Its asymptotic projection to \(\mathcal A\) intertwines the actual flows wherever the local charts overlap.

## Constraint and perpendicular feedback

The scalar Hamiltonian and physical moment map are conserved polynomial functions. The reference grows only linearly in configuration and has bounded momentum. Equation (19), including its canonical momentum factor \(t\), therefore implies

$$
\lim_{t\to\infty}\bigl(H(q(t),p(t))-H(q_0(t),p_0(t))\bigr)=0,
$$

and the same limit for every component of \(J\). Conservation gives the exact identities

$$
\boxed{H|_{W^s(\mathcal A)}=0,\qquad J|_{W^s(\mathcal A)}=0.}
\tag{23}
$$

This argument does not replace the physical momentum constraint with a principal-order version.

The \(\operatorname{SO}(5)\) subgroup fixing \(u\) fixes a reference (2) and acts trivially on its six-dimensional stable principal space. Separate \(a\)-parity also fixes that space. Equivariance and uniqueness in (16) imply

$$
a=p_a=0,\qquad
b=\widetilde B\otimes u,\qquad p_b=\widetilde P_B\otimes u
\tag{24}
$$

throughout its stable fiber. The matrices \(\widetilde B,\widetilde P_B\) need not remain diagonal. Thus the construction keeps one perpendicular spatial polarization, while allowing the actual color-shape feedback associated with non-diagonal perturbations.

This feedback is visible without a new coefficient calculation. At a diagonal reference \(B\), the accepted tensor gives

$$
\delta\ddot B\big|_{cb}
=-\alpha_0\,
\Pi_{\operatorname{Sym}_0}
\frac{B\,DQ_0(c_0)[\delta c]+DQ_0(c_0)[\delta c]\,B}{2},
\qquad \alpha_0=\frac{36\mu}{5}.
\tag{25}
$$

Since \(DQ_0(c_0)\) maps the three cubic shape directions onto the off-diagonal matrices, (25) is nonzero for generic \(B\) and shape variation. Its order is \(t|\delta c|\). The reciprocal derivative in the cubic equation is retained in the same Hessian and in (10). The fiber is therefore not obtained by setting that reciprocal force to zero after leaving the diagonal reference subspace.

For the special \(B=p_B=0\) reference, full perpendicular rotational invariance forces \(b=p_b=0\) throughout the stable fiber. Its existence is still a nonlinear statement about the full equation, but it supplies no nonzero perpendicular data. Formula (24) likewise makes clear why the nonzero-\(B\) extension does not give arbitrary thirty-component perpendicular scattering.

## Exterior section map

Fix one outward reference and a large \(R\), and let

$$
T_R=\frac{R-y_0}{v}>T.
\tag{26}
$$

Use the stable graph (20) based at \(T_R\). For each small \(\xi\in E_s(\tau_{T_R})\), let \(z_\xi(t)\) be its actual solution. There is a unique time \(t_R(\xi)\) near \(T_R\) such that

$$
|c_\xi(t_R(\xi))|=R.
\tag{27}
$$

The section map is the explicit construction

$$
\boxed{
\mathfrak S_R(m,\text{frame},u,\xi)
=z_\xi(t_R(\xi)).
}
\tag{28}
$$

Here references are identified by time translation before applying (28): one may choose the representative \(y_0=0\), shifting \(m\) by the positive-factor flow at the same time. The displayed section parameters then have dimensions \(8+3+5+6=22\).

To justify the unique crossing and its order, the common half-turn symmetry of each reference splits the six stable directions into the three nontrivial characters. Their radial cubic component is zero. Consequently (20), and its version based at any later time, imply

$$
\begin{aligned}
\langle c_\xi(t)-c_0(t),e\rangle
&=O\!\left(t^{-1}|\xi|^2e^{-\beta(t^2-T_R^2)}\right),\\
\langle \dot c_\xi(t)-\dot c_0(t),e\rangle
&=O\!\left(|\xi|^2e^{-\beta(t^2-T_R^2)}\right).
\end{aligned}
\tag{29}
$$

The transverse cubic displacement is \(O(|\xi|e^{-\beta(t^2-T_R^2)/2})\), and its velocity is \(O(t|\xi|e^{-\beta(t^2-T_R^2)/2})\). Thus

$$
|c_\xi(T_R)|-R=O(R^{-1}|\xi|^2),\qquad
\frac d{dt}|c_\xi(t)|
=v+O\!\left(|\xi|^2e^{-\beta(t^2-T_R^2)}\right).
\tag{30}
$$

For small \(\xi\), the latter derivative is at least \(v/2\). Smooth dependence and the implicit-function theorem give

$$
t_R(\xi)=T_R+O\!\left(\frac{|\xi|^2}{vR}\right).
\tag{31}
$$

The construction can be made on a slightly earlier tail so that both signs of the small crossing-time correction are covered. After this crossing, \(|c_\xi|\) is strictly increasing and tends to infinity. In particular, these points never return across the same exterior section.

The complete local section image has dimension \(22\): the flow direction is transverse to (27), so taking the section reduces (22) by one. At a generic point the physical rotation orbit has dimension \(3+5=8\), because the tetrahedral frame has discrete stabilizer and the occupied perpendicular vector has stabilizer \(\operatorname{SO}(5)\). Hence the physical quotient of this section image has dimension \(14\). These counts refer to the generic nonzero-perpendicular stratum; the \(b=0\) stratum has a larger stabilizer and is not assigned that generic dimension.

## Scope

The new content is an actual nonlinear escape construction with a convergent graph formula, not merely a conditional invariant-manifold criterion. The construction uses the complete scalar vector field in (9)–(11), including its center complement, and proves exact physical constraints and a monotone exterior crossing.

It selects the complementary initial data needed for Gaussian asymptotics. It does not retain arbitrary center initial conditions, prove persistence of a whole neighborhood, or provide a codimension-six escape basin. The perpendicular family is restricted to one spatial polarization by the exact symmetry in (24), even though all perpendicular equations enter the construction. A larger center-stable scattering family would require new control of the retained nonlinear center dynamics.

No quantum reducing subspace, transported full-fiber quantum state, real approximate eigenvalue, or self-adjoint realization at infinity follows from this scalar stable family.
