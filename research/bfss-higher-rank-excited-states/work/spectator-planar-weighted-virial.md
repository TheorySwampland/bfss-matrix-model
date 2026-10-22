# Spectator planar weighted virial

Date: 2026-10-22. Batch: 076. Status: an obstruction to a global positive quadratic virial, an actual bounded zero-energy counterexample, and a conditional indefinite-virial escape criterion. The unit [ENTRY](../ENTRY.md) was reread fully. The accepted inputs are the [full quartic scalar Hamiltonian](weighted-quartic-core-operator.md), the exact [fixed-space potential and kinetic form](spectator-planar-shear-matching.md#actual-axial-equation), and the pure planar-c quartic in [planar-c escape](spectator-planar-c-escape.md#exact-ray-and-complete-hessian). No earlier computation or certificate is rerun.

These results concern the complete forty-five-coordinate quartic scalar flow. They do not classify the trajectories leaving the small unstable side of the batch 075 planar block. They show why a global positive-inertia argument cannot supply that classification, even on the exact zero-energy and zero-moment subset.

## General weighted inertia

Write

$$
H(q,p)=T(p)+V_4(q),\qquad
T=\frac12p^{\mathsf T}Gp,\qquad
G=\operatorname{diag}\left(I_5,-\mu I_7,-dI_3,\frac12I_{30}\right),
\quad d=\frac{3\mu}{2}>0.
\tag{1}
$$

The kinetic signature is \((35,10)\). For any constant real symmetric matrix \(W\), define

$$
I_W(q)=\frac12q^{\mathsf T}Wq.
$$

The exact identities for the full coupled flow are

$$
\boxed{
\dot I_W=q^{\mathsf T}WGp,\qquad
\ddot I_W=p^{\mathsf T}GWGp-q^{\mathsf T}WG\nabla V_4(q).
}
\tag{2}
$$

Equivalently, the force term is the directional derivative of \(V_4\) in the direction \(GWq\). When \(W>0\), the first term of \(\ddot I_W\) is positive, but it is not the kinetic energy \(T\). Conservation of \(H\) does not turn that term into a positive expression in \(H-V_4\).

For \(K=SO(3)\times SO(6)\)-invariant \(W\), the four inequivalent configuration blocks give

$$
W=\operatorname{diag}(w_sI_5,w_cI_7,w_aI_3,w_bI_{30}).
\tag{3}
$$

Positive definiteness means that all four weights are positive. Decompose the full quartic by its degrees in these four blocks,
\(V_4=\sum_{|\alpha|=4}V_\alpha\). Then

$$
\begin{aligned}
\ddot I_W={}&
w_s|p_s|^2+\mu^2w_c|p_c|^2+d^2w_a|p_a|^2
+\frac{w_b}{4}|p_b|^2\\
&-\sum_{|\alpha|=4}
\left(\alpha_sw_s-\alpha_c\mu w_c-\alpha_adw_a
+\frac{\alpha_b w_b}{2}\right)V_\alpha.
\end{aligned}
\tag{4}
$$

This formula includes every allowed mixed quartic. It does not require those mixed terms to have a common sign.

There is a simple uniqueness obstruction to an energy-based homogeneous virial. If, for all \((q,p)\),
\(\ddot I_W=aH+F(q)\) for a scalar \(a\), comparison of the quadratic momentum coefficients forces

$$
GWG=\frac a2G,\qquad W=\frac a2G^{-1}.
\tag{5}
$$

For this choice Euler homogeneity gives
\(\ddot I_W=aH-3aV_4\). Every nonzero such \(W\) is indefinite. Thus no positive definite quadratic configuration inertia admits this usual elimination of the kinetic term by the conserved energy.

## Obstruction on zero energy and charge

The obstruction is stronger than the failure of the formal identity. No positive definite configuration matrix \(W\) can make \(\ddot I_W\ge0\) everywhere on \(H=J=0\).

Choose the unit axial shear direction \(e_s\) and unit spin-one direction \(e_a\) used in the accepted fixed space. Their pure potentials and kinetic coefficients are

$$
V_4(xe_s)=\frac\kappa4x^4>0,\qquad
V_4(ye_a)=-\frac4{75}y^4<0,\qquad
g_s=1,\quad g_a=-d.
\tag{6}
$$

The gradients at these pure profiles stay in the respective one-dimensional directions. Put
\(w_s=e_s^{\mathsf T}We_s>0\) and \(w_a=e_a^{\mathsf T}We_a>0\). These definitions do not require \(W\) to be invariant.

For any \(E>0\), consider the following two exact phase points:

$$
\begin{array}{c|c|c}
&q&p\\ \hline
\mathrm{I}&(4E/\kappa)^{1/4}e_s&\sqrt{2E/d}\,e_a\\
\mathrm{II}&(75E/4)^{1/4}e_a&\sqrt{2E}\,e_s .
\end{array}
\tag{7}
$$

Both have \(H=0\). They also have zero \(SO(3)\) and \(SO(6)\) moment: in every irreducible block either the position or the momentum is zero. Equation (2) gives

$$
\ddot I_W\big|_{\mathrm I}=2E(dw_a-2w_s),\qquad
\ddot I_W\big|_{\mathrm {II}}=2E(w_s-2dw_a).
\tag{8}
$$

Their sum is \(-2E(w_s+dw_a)<0\), so at least one is strictly negative. This proves the assertion even for non-invariant \(W>0\). The homogeneous dilation
\((q,p)\mapsto(\lambda q,\lambda^2p)\) preserves \(H=J=0\) and multiplies \(\ddot I_W\) by \(\lambda^4\). Hence the failure occurs arbitrarily far out in phase space; removing a fixed compact set cannot restore a global nonnegative virial.

The charge constraints therefore do not repair the sign problem. In particular, no implication \(T\ge0\) is available on the actual zero-energy or zero-moment set.

## Actual recurrent occupied motion

There is also an actual bounded family that defeats a global nonreturn claim for every positive invariant quadratic inertia. In the exact fixed system set
\(c=b=0\), retain the two diagonal shear coordinates \(A_s,P_s\), and keep the spin-one coordinate \(z\) on its fixed axis. The restricted Hamiltonian is

$$
H_{\rm core}
=\frac12(\dot A_s^2+\dot P_s^2)
+\frac\kappa4(A_s^2+P_s^2)^2
-\frac{\dot z^2}{3\mu}-\frac4{75}z^4.
\tag{9}
$$

This is an exact invariant subsystem of the full polynomial flow. For any \(R>0\), choose

$$
A_s=R\cos(\sqrt\kappa Rt+\theta),\qquad
P_s=R\sin(\sqrt\kappa Rt+\theta).
\tag{10}
$$

Its shear energy is \(3\kappa R^4/4\). The spin-one equation

$$
\ddot z=-\frac{8\mu}{25}z^3
\tag{11}
$$

has a nonconstant periodic solution of amplitude \(Z>0\), with energy \(-4Z^4/75\). Choosing

$$
Z^4=\frac{225\kappa}{16}R^4
\tag{12}
$$

makes the complete trajectory have \(H=0\). Its moments also vanish exactly. The shear position and momentum matrices are both diagonal, so their physical rotational moment is zero despite the circle in the two-dimensional Cartan coordinate plane. The spin-one position and momentum are parallel, and the perpendicular sector is absent.

For the invariant matrix (3), this trajectory has

$$
I_W(t)=\frac{w_sR^2}{2}+\frac{w_a z(t)^2}{2}.
\tag{13}
$$

It crosses each intermediate value of this positive inertia outward and later inward, repeatedly. At a spin-one turning point,
\(\ddot I_W=-(8\mu/25)w_aZ^4<0\); at \(z=0\), \(\ddot I_W=w_a\dot z^2>0\). Since \(|q|\ge R\) throughout and \(R\) is arbitrary, these returns can occur entirely outside any prescribed compact configuration region.

This is not a claim that these occupied trajectories arise from a planar unstable-side exit. It is a direct counterexample to extending such an exit argument by a universal positive quadratic radius, using only large size, \(H=J=0\), and an initially outward crossing.

## Conditional indefinite virial

An indefinite inertia does retain a useful exact identity. Put

$$
\mathcal R(q)=-\frac12q^{\mathsf T}G^{-1}q
=\frac{|c|^2}{2\mu}+\frac{|a|^2}{3\mu}
-\frac{|s|^2}{2}-|b|^2.
\tag{14}
$$

Then

$$
\boxed{
\dot{\mathcal R}=-q\cdot p,\qquad
\ddot{\mathcal R}=6V_4-2H.
}
\tag{15}
$$

Suppose an \(H=0\) trajectory remains in a region with

$$
\mathcal R>0,\qquad
V_4\ge v\mathcal R^2,\qquad v>0,
\tag{16}
$$

and enters with \(\dot{\mathcal R}_0>0\). Then \(\dot{\mathcal R}\) stays positive as long as (16) holds, and

$$
\ddot{\mathcal R}\ge6v\mathcal R^2,\qquad
\dot{\mathcal R}^{\,2}
\ge\dot{\mathcal R}_0^{\,2}
+4v(\mathcal R^3-\mathcal R_0^3).
\tag{17}
$$

If the region is forward invariant for those data, the comparison time to infinity is bounded by

$$
\int_{\mathcal R_0}^{\infty}
\frac{dR}
{\sqrt{\dot{\mathcal R}_0^{\,2}+4v(R^3-\mathcal R_0^3)}}<\infty.
\tag{18}
$$

Thus a separately proved invariant phase-space cone satisfying (16) would give finite-time escape and no return across its \(\mathcal R\)-levels. Without invariance, the conclusion is the alternative: the trajectory exits that region or obeys the comparison blowup. A same-\(|c|\) section assertion would require additional control of that particular radius.

The potential inequality in (16) is available in a configuration cone near the planar shapes. On the unit planar orbit the accepted pure-c quartic is \(3/4\). By continuity, a small angular neighborhood \(\mathcal A\) has \(V_4(0,c,0,0)\ge|c|^4/2\). By uniform continuity of the complete homogeneous quartic, for a sufficiently small \(\varepsilon>0\),

$$
\frac{c}{|c|}\in\mathcal A,\qquad
|s|^2+|a|^2+|b|^2\le\varepsilon^2|c|^2
\quad\Longrightarrow\quad
V_4(q)\ge\frac14|c|^4.
\tag{19}
$$

After also taking \(\varepsilon^2\le1/(4\mu)\),

$$
\frac{|c|^2}{4\mu}\le\mathcal R
\le C_{\mathcal R}|c|^2,\qquad
C_{\mathcal R}=\frac1{2\mu}+\frac{\varepsilon^2}{3\mu}.
\tag{20}
$$

Hence (16) holds there with \(v=1/(4C_{\mathcal R}^2)\). This uses the full potential by uniform continuity; no adverse mixed term is discarded.

## Missing cone invariance

The configuration condition (19), zero energy and moments, and \(\dot{\mathcal R}>0\) do not make that cone forward invariant. The energy surface permits arbitrarily large positive and negative kinetic contributions to cancel at a fixed configuration.

For an explicit boundary test, fix a planar unit cubic \(e_c\), a unit shear profile \(e_s\), and

$$
c=Ce_c,\qquad s=\varepsilon Ce_s,\qquad a=b=0,\qquad C>0.
$$

Choose velocities \(\dot s=v_0e_s\), \(\dot c=w_0e_c\), with \(v_0,w_0>0\) and

$$
w_0=\sqrt{\mu(v_0^2+2V_4(q))}.
\tag{21}
$$

For sufficiently large \(v_0\), this is defined and gives exact \(H=0\). All moments vanish because each nonzero momentum is proportional to the position in its own block. If \(0<\varepsilon<1/\sqrt\mu\), then \(w_0/v_0\to\sqrt\mu\), and therefore

$$
\frac{d}{dt}\frac{|s|}{|c|}
=\frac{v_0-\varepsilon w_0}{C}>0,\qquad
\dot{\mathcal R}
=C\left(\frac{w_0}{\mu}-\varepsilon v_0\right)>0
\tag{22}
$$

for all sufficiently large \(v_0\). The state lies at the configuration ratio boundary and immediately crosses outward, even though the potential and indefinite-virial signs are favorable. This example does not claim membership in the small batch 075 phase block. It identifies the extra missing ingredient of a global gluing argument: momentum-dependent boundary inequalities, or another forward-invariant region, must be proved for the actual side data.

## Zero-potential degeneracy

The accepted [pure spin-three quartic](active-spin-three-quartic.md) has a trace-unit tetrahedral profile \(e_{\rm tet}\) with \(Q_0(e_{\rm tet})=0\). On the full pure-c cone,

$$
q=(0,Ce_{\rm tet},0,0),\qquad C>0,\qquad
V_4(q)=0,\qquad \nabla V_4(q)=0.
\tag{23}
$$

Thus \(p=0\) gives an actual stationary solution with \(H=J=0\) at every size \(C\). In particular, a strictly positive coercive quartic or acceleration bound cannot hold throughout the large-radius zero-energy set.

At the same configuration, choose a unit shear profile \(e_s\), for instance in the diagonal Cartan plane, and set

$$
p_s=P e_s,\qquad p_c=-\frac{P}{\sqrt\mu}e_{\rm tet},
\qquad p_a=p_b=0,\qquad P>0.
\tag{24}
$$

Then

$$
T=\frac{P^2}{2}-\frac{\mu}{2}\frac{P^2}{\mu}=0,\qquad
H=J=0,\qquad
\dot\rho=\sqrt\mu\,P,\qquad
|\dot q|=\sqrt{1+\mu}\,P.
\tag{25}
$$

The moments vanish because the shear position is zero and the cubic momentum is parallel to its position. The speed and outward cubic velocity are arbitrary despite \(H=V_4=T=0\). Hence \(V_4=0\) on zero energy neither forces \(p=0\) nor supplies a positive bound on the full momentum. For these data the homogeneous virial (15) has \(\ddot{\mathcal R}=0\) at that instant, while \(\dot{\mathcal R}=CP/\sqrt\mu>0\). The nonzero-momentum statement is an exact phase-point statement; persistence on the zero-potential cone is not assumed.

The conclusions of this note are therefore bounded. A global positive quadratic inertia cannot replace the post-side dynamics, and conserved moments do not cure that obstruction. The indefinite identity (15) provides a valid conditional escape comparison, but its invariant-cone hypothesis is additional work. Neither the periodic occupied example nor the cone boundary test decides which planar-side trajectories return; that is a separate actual-flow question.
