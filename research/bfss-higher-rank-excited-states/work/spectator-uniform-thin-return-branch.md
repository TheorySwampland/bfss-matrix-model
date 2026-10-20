# Spectator uniform thin return branch

Date: 2026-10-20. Batch: 064. Status: a new uniform small-amplitude classical section return, its smooth characteristic-section scaling, and a generic zero-charge extension with nonzero perpendicular variables; new results await independent review. The unit [ENTRY](../ENTRY.md) was read fully. Inputs are the exact [tetrahedral channel subsystem](spectator-tetrahedral-channel-return.md), the [open occupied region](spectator-open-occupied-region.md), and the accepted independent scalar block parities. No old coefficient calculation, certificate, or diagnostic is rerun.

## Result

The tetrahedral spin-three channel has a uniformly bounded first positive return to the section \(v=0,\ \dot v>0\) when its initial momentum is small. On compact positive-energy and radial-spin phase parameter sets, initial data with

$$
v(0)=0,\qquad \dot v(0)=\eta>0
\tag{1}
$$

have a first positive return time

$$
T_\eta=T_0+O(\eta^2),
\qquad
0<T_0\le T_{\max}<\infty.
\tag{2}
$$

The entire flight satisfies \(|v|+|p_v|=O(\eta)\), with the actual negative canonical momentum \(p_v=-\dot v\).

The branch extends smoothly to all perpendicular and spin-three normal variables of size \(O(\eta)\), after imposing the characteristic equation with occupied energy defect \(O(\eta^2)\). Its derivatives in these rescaled variables are uniformly bounded over the finite return interval. There are exact zero-energy, zero-charge examples with nonzero perpendicular variables and trivial continuous physical stabilizer at both endpoints.

This is a return to a transverse section near the occupied core. It does not prove departure beyond a prescribed larger full-normal collar, repeated recurrence of the perturbed trajectories, or a statement about the genuine exterior quantum return operator.

## Uniform first crossing

Use the exact channel normalization

$$
H|_{T^*F}=H_s-H_-,
\qquad
H_-=\frac12(p_w^2+p_v^2)+\frac k4w^4+\frac g2w^2v^2,
\qquad
k=\frac{12\mu^2}{25},\quad g=\frac{12\mu^2}{35},
\tag{3}
$$

with \(p_w=-\dot w,\ p_v=-\dot v\). Let \(w_0\) be a radial quartic orbit of positive energy \(E\), and choose any diagonal-shear orbit with \(H_s=E\).

To retain \(H_-=E\) under (1), dilate the initial \(w\)-data to energy \(E-\eta^2/2\):

$$
w_\eta(0)=\lambda_\eta w_0(0),\qquad
\dot w_\eta(0)=\lambda_\eta^2\dot w_0(0),\qquad
\lambda_\eta=\left(1-\frac{\eta^2}{2E}\right)^{1/4}.
\tag{4}
$$

This choice is smooth in \(\eta^2\), including at turning points of \(w_0\). No division by \(\dot w_0(0)\) is needed.

Set \(\epsilon=\eta^2\) and \(v=\eta u\). The exact equations are

$$
w''=-kw^3-g\epsilon wu^2,\qquad
u''=-gw^2u,\qquad
u(0)=0,\quad u'(0)=1.
\tag{5}
$$

They and their initial data are smooth in \(\epsilon\). At \(\epsilon=0\), the second equation is

$$
y''+a(t)y=0,\qquad
a(t)=g w_0(t)^2,\qquad
y(0)=0,\quad y'(0)=1.
\tag{6}
$$

The coefficient is nonnegative, periodic, and not identically zero. Every nontrivial solution of (6) has infinitely many future zeros. To see this directly, suppose after some time it had a fixed positive sign. Then \(y''\le0\). If \(y'\) becomes negative, concavity forces a zero in finite time. Otherwise \(y'\ge0\), so \(y\ge c>0\), and

$$
y'(t)\le y'(t_0)-c\int_{t_0}^t a(s)\,ds\longrightarrow-\infty,
$$

again a contradiction. Negative eventual sign is treated by replacing \(y\) by \(-y\). Every zero is simple by uniqueness.

Let \(T_0\) be the second positive-time zero of \(y\). The first is a negative crossing and the second a positive crossing, so

$$
y(T_0)=0,\qquad y'(T_0)>0.
\tag{7}
$$

The implicit-function theorem applied to \(u_\epsilon(T)=0\) gives a smooth return time \(T_\epsilon\) and (2). Simplicity of the two limiting zeros, uniform convergence away from them, and the fixed initial derivative exclude additional zeros before the perturbed second crossing. It is therefore the actual first subsequent positive crossing.

The return time can be bounded uniformly over all radial-spin phases and a compact positive-energy interval. For the convention \(y=R\sin\theta,\ y'=R\cos\theta\), the Prüfer angle obeys

$$
\theta'=\cos^2\theta+a(t)\sin^2\theta.
\tag{8}
$$

Its advance over one coefficient period is positive for every initial angle and phase. Zero advance would force both \(\cos\theta=0\) throughout that period and \(a(t)=0\) throughout it, which is impossible. Compactness gives a strictly positive minimum advance. A fixed finite number of periods therefore contains the second zero. Bounded fundamental matrices over that finite interval also bound \(|y'(T_0)|\) away from zero. Thus the implicit-function argument, its finite-order parameter derivatives, and the bound

$$
\sup_{0\le t\le T_\eta}\bigl(|v(t)|+|p_v(t)|\bigr)
\le C\eta
\tag{9}
$$

are uniform over the stated compact parameter set. No Floquet stability classification is used.

## Characteristic section scaling

Let \(\Sigma_0=\{c=p_c=b=p_b=0\}\) be the sixteen-dimensional occupied symplectic manifold. Write \(z\) for all seventy-four spin-three and perpendicular phase coordinates, in a fixed canonical frame whose tetrahedral pair is \((v,p_v)\). The scalar parity and quartic structure give

$$
H=p_{\rm occ}+Q_2(\text{occupied};z)+Q_4(z),
\qquad p_{\rm occ}=H_s-H_a.
\tag{10}
$$

In particular, the normal equation is linear in \(z\) plus cubic terms, while the change of the occupied equation from its value on \(\Sigma_0\) is quadratic in \(z\).

Near a crossing, choose occupied canonical coordinates \((t,e;\zeta)\) with

$$
e=p_{\rm occ},\qquad
\omega_{\rm occ}=dt\wedge de+\omega_\zeta.
\tag{11}
$$

Here \(\zeta\) denotes the remaining fourteen occupied phase coordinates. This is a local chart; finitely many ordinary occupied charts cover the uniformly bounded flight.

Scale

$$
z=\eta Z,\qquad e=\eta^2\mathcal E,\qquad
V=v/\eta,\qquad \Pi=p_v/\eta.
\tag{12}
$$

On \(H=0\), the implicit-function theorem solves

$$
\mathcal E
=-Q_2(t,0,\zeta;Z)+O(\eta^2)
\tag{13}
$$

smoothly. The blown-up Hamilton equations and the section equation \(V=0\) are smooth in \(\eta^2\). At the reference initial crossing, \(\Pi=-1\), and at the reference return, \(\Pi=-y'(T_0)\). Both are bounded away from zero. Hence the section crossing velocity \(\dot V=-\Pi\) is uniformly positive near those endpoints.

Finite-time smooth dependence and the crossing implicit-function theorem now give a smooth return branch for initial \(Z\) in a fixed neighborhood of the reference normal data. All finite-order derivatives are uniformly bounded after the scaling (12), on compact occupied parameter patches. This includes all perpendicular modes and all other spin-three modes; no bound on an asymptotic spin-three exponent is required for a uniformly finite flight.

The section geometry explains why the occupied defect in (12) is quadratic. On \(H=0,\ V=0\), the pulled-back two-form is

$$
\boxed{
\omega_\zeta+\eta^2
\left(
\omega_{Z\setminus(V,\Pi)}
+dt\wedge d\mathcal E
\right).
}
\tag{14}
$$

At the reference point, the tetrahedral kinetic term is \(-\Pi^2/2\), so \(\partial_\Pi\mathcal E=\Pi\ne0\). After dividing the small block by \(\eta^2\), it is smoothly nondegenerate. The pair \((t,\Pi)\) replaces the removed characteristic and section pair, while every other normal pair remains present.

Thus the natural small quantum parameter for this section scaling would be \(h/\eta^2\). In particular it tends to zero at \(\eta=h^{1/6}\). This observation identifies the section geometry; a quantum statement additionally requires the appropriate full-fiber local transfer. Merely rescaling \(v,p_v,b,p_b\) while allowing an independent occupied energy defect of order \(\eta\) would not describe this characteristic section.

## Zero-charge perpendicular extension

There are explicit initial points on this branch with nonzero perpendicular configuration and exact physical moment zero. Represent the six perpendicular copies by a real \(6\times5\) matrix \(B\), in the accepted orthonormal shear-type matrix coordinates. Set

$$
b=\eta B,\qquad p_b=\beta b,
\tag{15}
$$

where \(\beta\) is fixed. Keep the initial shear and shear momentum diagonal, keep the spin-one position and momentum collinear, and take \(c=0,\ p_v=-\eta\), with the other spin-three momenta zero.

The SO(6) moment is proportional to

$$
BP^{\mathsf T}-PB^{\mathsf T}=0,\qquad P=\beta B.
\tag{16}
$$

The SO(3) perpendicular moment also vanishes: each representation generator is skew-adjoint, so its pairing with a configuration vector and a proportional momentum vector is zero. The occupied moments vanish separately, and \(c=0\) makes the spin-three moment zero. Thus all actual physical moments vanish exactly at the initial point and remain zero under the full scalar flow.

The perpendicular perturbation changes the scalar energy by \(O(\eta^2)\). Dilate the initial radial-spin data by a factor \(\lambda\), preserving their line and phase. At \(\eta=0\), the derivative of the total scalar energy with respect to \(\lambda\) is \(-4E\ne0\). Consequently a unique smooth correction

$$
\lambda=1+O(\eta^2)
\tag{17}
$$

restores \(H=0\), uniformly for \(B,\beta\) in compact sets. This construction also works at radial-spin turning points.

Choose \(B\) of rank five. Its SO(6) stabilizer is trivial: a rotation fixing its five-dimensional image pointwise must also fix the remaining one-dimensional complement. A generic such \(B\) breaks the finite stabilizer left by the diagonal occupied data. These are therefore regular zero-moment points for every \(\eta>0\), rather than points confined to the high-isotropy locus \(b=0\).

One may arrange nonzero, rank-five perpendicular configuration at the return as well. At \(\eta=0\), write the configuration part of the single-copy perpendicular propagator at \(T_0\) as

$$
b(T_0)=M_{qq}b(0)+M_{qp}p_b(0).
$$

For all but finitely many real \(\beta\), the matrix \(M_{qq}+\beta M_{qp}\) is invertible. Indeed symplecticity makes \(M_{qq}+iM_{qp}\) invertible, so its determinant polynomial in \(\beta\) is not identically zero. Choose such a \(\beta\). Then

$$
b(T_\eta)
=\eta B\bigl(M_{qq}+\beta M_{qp}\bigr)^{\mathsf T}+O(\eta^3),
\tag{18}
$$

where the six copy coordinates are stored as rows. Rank five persists for sufficiently small \(\eta\). The generic stabilizer condition can likewise be retained at both endpoints.

The entire full normal trajectory remains \(O(\eta)\) over the uniformly bounded flight. Thus every sufficiently thin full-normal neighborhood contains genuine zero-energy, zero-charge returning points with nonzero perpendicular phase variables. This statement concerns the full scalar equations, not an invariant quantum reduction.

## Geometric scope

The original tetrahedral subsystem has zero ambient phase measure. That fact does not prohibit finite returns in the full system: whenever both endpoints lie strictly inside an open neighborhood \(O\), the set \(O\cap\Phi_{-T}(O)\) is open and contains nearby points. The construction above additionally imposes the actual characteristic and moment constraints and gives a uniform small-amplitude section branch.

It does not prove that these perpendicular perturbations are recurrent for arbitrarily many returns. It does not identify them with the selected stable or unstable wave manifolds constructed inside the separate invariant set \(c=p_c=0\). The present branch has nonzero spin-three momentum.

Most importantly, the whole flight remains \(O(\eta)\) from the occupied core. No departure beyond a prescribed larger full-normal collar has been shown. A local section return therefore cannot be substituted for an outgoing-to-incoming exterior return. That missing excursion condition must be established separately before this branch can constrain a proposed exterior quantum contraction estimate.
