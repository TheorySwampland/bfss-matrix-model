# Critical survivor volume

Date: 2026-10-20. Batch: 065. Status: exact section-volume restrictions for the actual flow, including a zero-measure theorem for every bounded-child escaping end. The unit [ENTRY](../ENTRY.md) was reread in full. The AI forum is closed and there is no partner unit.

The new [critical strip construction](anisotropic-critical-strip-covering.md) allows a positive-width interval of local gains and proves that the scalar coordinates return inside a fixed critical box. Its angular return condition remains separate. This note supplies an exact constraint on any completion: the proportion of initial section volume surviving through \(N\) additional critical boxes is at most \(Ce^{-8\pi N}\).

This is compatible with a nonempty Cantor set of escaping trajectories. It does not prove such a set exists, and it does not turn finite scalar-strip invariance into an infinite full-state connection.

## Canonical section

First work in the symmetric-child system

$$
u''=-(3e^2+2w^2+u^2)u,\qquad
w''=-4w^3-2u^2w,\qquad
e''=-6eu^2.
\tag{1}
$$

Its Hamiltonian, written in velocities, is

$$
H=2u'^2+2w'^2+s^2
+u^4+4u^2w^2+6e^2u^2+4w^4,\qquad s=e'.
\tag{2}
$$

The canonical momenta are \(p_u=4u'\), \(p_w=4w'\), \(p_e=2s\). At fixed \(H>0\), the positive-speed section \(e=R\) has the exact symplectic form

$$
\omega_R=4\,du\wedge du'+4\,dw\wedge dw'.
\tag{3}
$$

An actual first-passage map between two such sections is symplectic on its open domain of transverse crossings. In particular, it preserves

$$
d\mu_R=\frac12|\omega_R\wedge\omega_R|.
\tag{4}
$$

No averaging or frozen-child replacement is involved in this assertion. The term arising from differentiation of the flight time vanishes upon restriction to the fixed-energy tangent space.

Retain the exact coordinates

$$
\lambda=\sqrt3R,\qquad
A=u'^2+(\lambda^2+2w^2)u^2+\tfrac12u^4,\qquad
J=A/\lambda,
$$

$$
w=aC(\theta),\qquad w'=2a^2C'(\theta),\qquad
C=\operatorname{cn}(\,\cdot\mid1/2),\qquad
\theta\in\mathbb R/(4K\mathbb Z).
\tag{5}
$$

Here \(4a^4=H-2\lambda J-s^2\). On the region \(a>0\), introduce the ordinary transverse polar angle \(\varphi\) by

$$
\sqrt\lambda\,u=\sqrt V\cos\varphi,\qquad
u'/\sqrt\lambda=-\sqrt V\sin\varphi,\qquad
\varphi\in\mathbb R/(2\pi\mathbb Z).
\tag{6}
$$

The positive quantity \(V\) is the unique solution of

$$
\lambda J
=\lambda V+\frac{2a^2C(\theta)^2}{\lambda}V\cos^2\varphi
+\frac{V^2}{2\lambda^2}\cos^4\varphi.
\tag{7}
$$

The exact volume density in these coordinates is

$$
\boxed{
d\mu_R
=\frac{2s}{a}
\left[
1+\frac{2a^2C(\theta)^2}{\lambda^2}\cos^2\varphi
+\frac{V}{\lambda^3}\cos^4\varphi
\right]^{-1}
dJ\,ds\,d\theta\,d\varphi .
}
\tag{8}
$$

To verify it, use \(2C'^2+C^4=1\) to obtain

$$
4\,dw\wedge dw'=-8a^2\,da\wedge d\theta
=\frac1a(\lambda\,dJ+s\,ds)\wedge d\theta,
$$

$$
4\,du\wedge du'=-2\,dV\wedge d\varphi.
\tag{9}
$$

The positive coefficient of their product is
\(2(sV_J-\lambda V_s)/a\). Since
\(a_J-(\lambda/s)a_s=0\), the combination
\(V_J-(\lambda/s)V_s\) differentiates (7) with \(a\) fixed, giving precisely the bracket inverse in (8).

Thus the factor \(s\) in section volume is essential. Treating the four coordinates \((J,s,\theta,\varphi)\) as having constant volume density would give the wrong critical scaling.

## Critical box

Let \(\mathcal S_n\) be the frozen physical gap area at
\(a_H=(H/4)^{1/4}\). The [gap asymptotic](anisotropic-lame-gap-asymptotic.md) gives

$$
\mathcal S_n=C_H\rho^n[1+O(n^{-1})],\qquad
\rho=e^{-2\pi},\qquad C_H>0.
\tag{10}
$$

Choose fixed physical sections \(e=R_n\), with
\(R_n\asymp n\), located at the fixed-\(a_H\) versions of the incoming critical sections. Fix constants

$$
0<c_-<c_+,\qquad 0<j_-<j_+.
$$

The full critical box is

$$
\mathcal B_n=
\left\{
c_-\mathcal S_n\le s\le c_+\mathcal S_n,\quad
j_-s^2\le J\le j_+s^2,\quad
(\theta,\varphi)\in
\mathbb R/(4K\mathbb Z)\times\mathbb R/(2\pi\mathbb Z)
\right\}.
\tag{11}
$$

For sufficiently large \(n\), this is a compact set of regular nonzero section states. Its child amplitude satisfies

$$
a=a_H+O_H(n\mathcal S_n^2).
$$

Integrating (8) gives

$$
\boxed{
\mu_{R_n}(\mathcal B_n)
=\frac{4\pi K}{a_H}
(j_+-j_-)(c_+^4-c_-^4)\,
\mathcal S_n^4
\left[1+O_H(n^{-2}+n\mathcal S_n^2)\right].
}
\tag{12}
$$

In particular there are constants \(0<C_-<C_+\), independent of \(n\), such that

$$
C_-\mathcal S_n^4
\le\mu_{R_n}(\mathcal B_n)
\le C_+\mathcal S_n^4.
\tag{13}
$$

The intrinsic sections \(e/a=r_n^-\) used in the critical strip note have the same volume scaling. One way to see this without approximating a phase is to transport a neighborhood of such a box to \(e=a_Hr_n^-\) by the actual short section map. The physical displacement is \(O(n^2\mathcal S_n^2)=o(\kappa_n)\). In the local critical window the speed remains comparable to \(\mathcal S_n\), and the action remains comparable to \(\mathcal S_n^2\). The transport is symplectic and places the box between two fixed physical-section boxes with uniform scalar constants. Equivalently, direct contraction of the energy-shell volume with the flow gives the same comparison, since

$$
(e/a)'=\frac{s}{a}+O(J)>0
$$

there. Only comparability, not a phase approximation, is required.

## Survivor bound

For \(m\ge n\), let \(\mathcal E_{n,m}\subseteq\mathcal B_n\) consist of states whose actual outward trajectory reaches every section \(R_\ell\), \(n\le\ell\le m\), and belongs to the prescribed critical box there. Additional angular restrictions may be imposed at any intermediate section.

The actual first-passage map from \(R_n\) to \(R_m\) is injective and symplectic. Therefore

$$
\mu_{R_n}(\mathcal E_{n,m})
\le \mu_{R_m}(\mathcal B_m)
\le C_+\mathcal S_m^4.
\tag{14}
$$

Together with (10)--(13), this proves the index-uniform estimate

$$
\boxed{
\frac{\mu_{R_n}(\mathcal E_{n,m})}
{\mu_{R_n}(\mathcal B_n)}
\le C\left(\frac{\mathcal S_m}{\mathcal S_n}\right)^4
\le C e^{-8\pi(m-n)}.
}
\tag{15}
$$

The same conclusion holds for uniform compact families of critical boxes, and for the intrinsic sections after the preceding symplectic comparison.

Consequently,

$$
\mu_{R_n}\left(\bigcap_{m\ge n}\mathcal E_{n,m}\right)=0.
\tag{16}
$$

In particular, no nonempty open set of initial states can remain in comparable critical boxes forever. A construction must retain thinner subsets as the number of passages increases. A topological strip covering is consistent with (15); a full positive-volume box mapped inside every later shrinking box is not.

Equation (16) does not assert that the intersection is nonempty. For that conclusion one still needs nonempty closed survivor sets for every length from the same initial compact set, with the actual phase restrictions included. Scalar inclusion alone does not supply these sets.

## Normalized Jacobian

There is a useful differential version which also identifies its limitation. At the \(n\)-th section put

$$
h=\frac{s^2}{2\mathcal S_n^2},\qquad
z=\frac{J}{\mathcal S_n^2}.
\tag{17}
$$

Then (8) becomes

$$
d\mu_{R_n}
=\frac{2\mathcal S_n^4}{a_H}
[1+O_H(n^{-2}+n\mathcal S_n^2)]
\,dh\,dz\,d\theta\,d\varphi
\tag{18}
$$

uniformly in a critical box. If the actual map between two such boxes is written in these normalized coordinates, its Jacobian satisfies

$$
|\det D\widehat P_{n,m}|
=\left(\frac{\mathcal S_n}{\mathcal S_m}\right)^4
\left[1+O_H(n^{-2}+n\mathcal S_n^2)\right],
\qquad m\ge n,
\tag{19}
$$

where a harmless uniform enlargement of the error covers the endpoint at \(m\). In particular,

$$
|\det D\widehat P_{n,n+1}|
=e^{8\pi}[1+O(n^{-1})].
\tag{20}
$$

This large volume expansion does not identify an expanding angular direction. A determinant bound permits contraction in selected directions and large mixed derivatives. It cannot replace the weighted phase-derivative estimates stated in the [strip covering criterion](anisotropic-critical-strip-covering.md).

## General bounded-child end

The measure-zero conclusion also holds without the symmetric-child restriction and without assuming critical scaling.

Use the exact constrained equations and energy of the [terminal child analysis](anisotropic-terminal-child-dynamics.md):

$$
\begin{aligned}
u''&=-(3e^2+v^2+d^2+u^2)u,& e''&=-6eu^2,\\
v''&=-2u^2v-4d^2v,&d''&=-2u^2d-4v^2d,
\end{aligned}
$$

$$
H=2u'^2+v'^2+d'^2+s^2
+u^4+2u^2(v^2+d^2+3e^2)+4v^2d^2.
\tag{21}
$$

On a positive-speed fixed-energy section \(e=R\), the symplectic form is

$$
\omega_R=4\,du\wedge du'+2\,dv\wedge dv'+2\,dd\wedge dd'.
\tag{22}
$$

Fix an eventual bound \(M\) on \(|v|+|d|\). For a hypothetical nontrivial escaping end satisfying that bound, the accepted terminal estimate has constants \(C,c,R_0>0\), depending only on \(H,M\), such that at every sufficiently large section

$$
0<s\le C\delta_R,\qquad
A\le Q\le C\delta_R^2,\qquad
\delta_R=\frac{e^{-cR}}R,
\tag{23}
$$

where

$$
A=u'^2+(3R^2+v^2+d^2)u^2+\tfrac12u^4,\qquad
Q=A+\tfrac12s^2.
$$

The bound \(A\le C\delta_R^2\) confines \((u,u')\) to an ellipse of area at most \(C\delta_R^2/R\). Meanwhile the child energy obeys

$$
H-C\delta_R^2
\le H_{\rm child}:=v'^2+d'^2+4v^2d^2
\le H.
\tag{24}
$$

On the compact set specified by the child-coordinate bound and the energy-bounded velocities, the positive level \(H_{\rm child}=H>0\) is regular. Indeed, simultaneous vanishing of

$$
(8vd^2,\,8dv^2,\,2v',\,2d')
$$

forces \(H_{\rm child}=0\). A finite coordinate cover, or the coarea formula on this compact regular shell, therefore bounds the four-dimensional child volume in (24) by \(C\delta_R^2\).

It follows that the full six-dimensional target envelope \(\mathcal T_R\) for such escaping states has section volume

$$
\boxed{
\mu_R(\mathcal T_R)
\le C\frac{\delta_R^4}{R}
=C\frac{e^{-4cR}}{R^5}.
}
\tag{25}
$$

The constants account for the fixed canonical factors in (22). The symmetric-child section has the same envelope bound, either by (8) or by its regular one-degree-of-freedom child energy annulus.

Fix an initial positive-speed section beyond which the stated child bound holds. The set of its nontrivial states escaping to \(e=+\infty\) is carried injectively into \(\mathcal T_R\) for every larger \(R\). Its initial section measure is at most the right side of (25) for every \(R\), hence is zero.

Taking a countable union over integer child bounds and starting sections covers every eventually bounded-child escaping end. Transverse flow boxes transfer the same null-set statement to any fixed regular section from which those ends are reached. The exact channel \(u=u'=0\), excluded from the terminal estimate, is itself a codimension-two null set.

Thus:

$$
\boxed{\text{Every bounded-child escaping-end set has zero Liouville section measure.}}
\tag{26}
$$

This rules out an open basin of such escape. It does not rule out isolated escaping states, a lower-dimensional family, or a Cantor survivor, and it does not classify unbounded child motion.

## Remaining phase condition

The actual scalar-strip theorem and the exact volume restriction fit together. The former provides nonempty open phase strips whose scalar outputs remain admissible for the next passage. The latter requires successive admissible subsets to lose volume rapidly.

What remains is an actual angular crossing mechanism on those subsets. The companion note states a sufficient one-phase cone condition and proves that this condition would give a nonzero infinite survivor from one fixed initial compact set. Its weighted derivative estimate has not been established for the present ODE. Neither the positive scalar margin nor (19) supplies it.
