# Spectator tetrahedral channel return

Date: 2026-10-20. Batch: 063. Status: an exact nonzero-spin-three scalar subsystem, a nonlinear return theorem, and almost-everywhere phase recurrence on a finite-area return section; new results await independent review. The unit [ENTRY](../ENTRY.md) was read fully. Inputs are the accepted [pure spin-three quartic](active-spin-three-quartic.md), [complete mixed tensor](spectator-confined-quantum-route.md#complete-transverse-coefficient), and [independent scalar block parities](spectator-hyperbolic-nonlinear-extension.md#exact-fixed-factor). No previous coefficient certificate is rerun.

## Result

The full scalar Hamiltonian has an invariant four-configuration-coordinate subsystem with diagonal shear, one radial spin-one coordinate, and one tetrahedral spin-three coordinate. Every point of this subsystem has zero physical angular momentum. Its characteristic dynamics is a bounded shear oscillator coupled only through the equality of energies to

$$
\ddot w=-kw^3-gwv^2,\qquad
\ddot v=-gw^2v,\qquad
k=\frac{12\mu^2}{25},\quad g=\frac{12\mu^2}{35}.
\tag{1}
$$

Here \(v\) is the rescaled spin-three coordinate. The positive conserved energy is

$$
E=\frac12(\dot w^2+\dot v^2)+\frac k4w^4+\frac g2w^2v^2>0.
\tag{2}
$$

Every solution outside the exact free channel \(w=\dot w=0\) returns to a fixed compact phase set infinitely often in both time directions. If \(v\not\equiv0\), these returns are the infinitely many simple crossings of \(v=0\). Every individual excursion into \(v>0\) or \(v<0\) turns and returns in finite time. The proof below gives an explicit finite amplitude bound for each excursion.

The positive-crossing section has a globally defined invertible area-preserving first-return map and finite area. Its product with any fixed compact invariant shear torus therefore gives almost-everywhere recurrence to the initial full phase point. In particular, every arbitrarily thin \((c,p_c)\) collar contains a positive-measure set, relative to this lower-dimensional section, of recurrent trajectories with nontrivial spin-three motion. Separately, there are returning trajectories with arbitrarily large excursions at fixed energy.

The continuous flow has infinite energy-surface measure and infinite mean first-return time. No uniform bound on successive excursions, ambient positive-measure claim in the full system, quantum reducing subspace, or full exterior operator estimate follows.

## Exact invariant subsystem

Let \(S\) be a diagonal real trace-free \(3\times3\) matrix, with

$$
s_i=S_{ij}T_j,\qquad |s|^2=2\operatorname{tr}S^2.
$$

Use the unit tetrahedral harmonic cubic \(e=C^\star/\sqrt6\), where

$$
C^\star_1=e_{23}+e_{32},\qquad
C^\star_2=e_{31}+e_{13},\qquad
C^\star_3=e_{12}+e_{21}.
$$

The corresponding polynomial is \(\sqrt6\,x_1x_2x_3\), and its tensor norm is one. Define the configuration space

$$
F=\{S\text{ diagonal and trace-free},\quad a=z e_3,\quad c=u e,\quad b=0\}.
\tag{3}
$$

Thus \(\dim F=4\). The momenta obey the same linear restrictions.

Full-gradient invariance follows from an exact symmetry fixed space. Let

$$
R=\operatorname{diag}(\epsilon_1,\epsilon_2,\epsilon_3),
\qquad \epsilon_i\in\{\pm1\},\quad \epsilon_1\epsilon_2\epsilon_3=1.
$$

Combine the physical action of \(R\) with independent spin-one parity whenever \(\epsilon_3=-1\). The resulting action on \(a\) is \(\epsilon_3Ra\), whose common fixed line is \(\mathbb R e_3\). The common fixed shear is diagonal. Among degree-three harmonic tensors, invariance under all three diagonal half-turns forces each monomial to have three odd exponents, so the fixed cubic line is precisely \(\mathbb R e\). The perpendicular \(\mathrm{SO}(6)\) fixed space is \(b=0\). The established independent scalar parities and physical rotational invariance make these transformations symmetries of the full scalar Hamiltonian. Their cotangent fixed space \(T^*F\) is therefore invariant, including every complementary Hamilton equation.

For \(c=u e\),

$$
Q_c=\frac{u^2}{3}I,\qquad n_c=u^2,\qquad
\operatorname{tr}(SC_i)=0.
\tag{4}
$$

Consequently the accepted pure term \(\frac92\|Q_{c,0}\|^2\) and the complete \(s^2c^2\) term both vanish on \(F\). The mixed spin-one term restricts to

$$
\frac4{35}(3a^{\mathsf T}Q_ca-2|a|^2n_c)
=-\frac4{35}z^2u^2.
$$

The exact restricted scalar Hamiltonian is therefore

$$
H|_{T^*F}
=H_s-\frac{3\mu}{4}p_z^2-\frac\mu2p_u^2
-\frac4{75}z^4-\frac4{35}z^2u^2,
\qquad
H_s=\frac12|p_s|^2+\frac\kappa4|s|^4.
\tag{5}
$$

All other scalar mixed terms either vanish at \(b=0\), or are the accepted vanishing \(s^2a^2\) term. The fixed-space argument, rather than restriction of the polynomial alone, proves that no omitted component is forced.

Make the canonical rescaling

$$
z=\sqrt{\frac{3\mu}{2}}\,w,\qquad
u=\sqrt\mu\,v,\qquad
p_w=\sqrt{\frac{3\mu}{2}}\,p_z,\qquad
p_v=\sqrt\mu\,p_u.
$$

Then

$$
H|_{T^*F}=H_s-H_-,
\qquad
H_-=\frac12(p_w^2+p_v^2)+\frac k4w^4+\frac g2w^2v^2.
\tag{6}
$$

The actual momenta have negative velocity signs:
\(p_w=-\dot w\), \(p_v=-\dot v\). Hamilton's equations for \(H_s-H_-\) give (1), with the positive conserved value \(H_-=E\) in (2).

The physical moment map vanishes identically on \(T^*F\). The diagonal shear and its momentum commute, \(a,p_a\) are collinear, and \(c,p_c\) are collinear; each of their rotational moment contributions is zero. The perpendicular contribution is zero. Choosing any diagonal-shear orbit with \(H_s=E\) therefore gives an exact full scalar trajectory on

$$
H=0,\qquad J=0.
\tag{7}
$$

One may in particular choose a circle or an eccentric central orbit in the diagonal shear plane, which is the exact Cartan polarization used by the occupied construction.

## Finite excursion

The following argument applies to every \(k,g,E>0\), including their actual values in (1). Energy gives

$$
|\dot w|,|\dot v|\le\sqrt{2E},\qquad
|w|\le(4E/k)^{1/4}.
\tag{8}
$$

Thus all solutions are global: \(v\) grows at most linearly on a finite time interval, and the smooth vector field cannot develop a finite-time singularity. Unless \(w\equiv0\), uniqueness also gives

$$
(w(t),\dot w(t))\ne(0,0)
\quad\text{at every finite time}.
\tag{9}
$$

Consider an outward positive-channel passage beginning at \(t_0\), with
\(v(t_0)=v_0>0\), \(\dot v(t_0)>0\), and \(w\not\equiv0\). Define

$$
H_w=\frac12\dot w^2+\frac k4w^4+\frac g2v^2w^2
=E-\frac12\dot v^2.
$$

While \(v>0\) and \(\dot v>0\),

$$
\dot H_w=g v\dot v\,w^2\ge0,\qquad
H_w\ge h_0:=H_w(t_0)>0,\qquad
\ddot v=-g v w^2\le0.
\tag{10}
$$

Suppose first that the outward passage lasted forever with bounded \(v\). Then \(v\to L\ge v_0>0\) and, by concavity, \(\dot v\to0\). All four phase coordinates would be bounded. A convergent sequence of phase points at times \(t_n\to\infty\), together with continuous dependence over every fixed subsequent time interval, would give a limiting solution with \(v\equiv L\), \(\dot v\equiv0\). Its \(v\) equation forces \(w\equiv0\), and hence \(\dot w\equiv0\). This contradicts the inherited lower bound \(H_w\ge h_0\).

It remains to exclude an outward passage with \(v\to+\infty\). Put

$$
D=w\dot w,\qquad
P=\dot v-\frac{D}{2v}.
\tag{11}
$$

The exact identities are

$$
\dot D=2H_w-\frac{3k}{2}w^4-2gv^2w^2,
\qquad
\dot P=-\frac{H_w}{v}+\frac{3k}{4v}w^4
+\frac{D\dot v}{2v^2}.
\tag{12}
$$

Energy also implies, for \(v>0\),

$$
w^2\le\frac{2E}{gv^2},\qquad
|D|\le\frac{2E}{\sqrt g\,v}.
$$

Hence

$$
\dot P
\le-\frac{h_0}{v}
+\frac{3kE^2}{g^2v^5}
+\frac{\sqrt2\,E^{3/2}}{\sqrt g\,v^3}.
\tag{13}
$$

Choose

$$
R=\max\left\{
v_0,\
\left(\frac{4\sqrt2\,E^{3/2}}{\sqrt g\,h_0}\right)^{1/2},\
\left(\frac{12kE^2}{g^2h_0}\right)^{1/4}
\right\}.
\tag{14}
$$

Once \(v\ge R\), (13) gives

$$
\dot P\le-\frac{h_0}{2v},\qquad
P\ge-\frac{E}{\sqrt g\,R^2}.
\tag{15}
$$

But (8) gives
\(v(t)\le v(t_R)+\sqrt{2E}(t-t_R)\), so
\(\int_{t_R}^{\infty}dt/v(t)=\infty\). Integrating (15) contradicts its lower bound. Thus the outward passage must end at a finite turning time.

At that time \(\dot v=0\), while (9) holds. In a sufficiently short interval with \(v>0\), the integral of \(g v w^2\) is strictly positive, even if \(w\) vanishes exactly at the turning time. Therefore \(\dot v\) becomes strictly negative. Concavity then keeps it bounded above by a fixed negative value until the trajectory crosses \(v_0\), and subsequently zero, both in finite time.

There is also an explicit excursion bound. If \(v\) reaches \(R\), integrate (15), use \(P(t_R)\le\sqrt{2E}+E/(\sqrt gR^2)\), and use \(dt/v\ge dv/(\sqrt{2E}\,v)\) during the outward passage. This gives

$$
\log\frac{v}{R}
\le\frac{4E}{h_0}
+\frac{4\sqrt2\,E^{3/2}}{h_0\sqrt g\,R^2}
\le\frac{4E}{h_0}+1.
$$

If the turn occurs before \(R\), the same final bound is automatic. Thus

$$
\boxed{\quad
v_{\max}\le R\exp\left(\frac{4E}{h_0}+1\right).
\quad}
\tag{16}
$$

The sign symmetry \(v\mapsto-v\) gives the negative-channel statement. The bound depends on the transverse energy \(h_0\) of the particular excursion and degenerates as the exact free channel is approached.

## Compact return

Suppose \(w\not\equiv0\) and \(v\not\equiv0\). If \(v\) eventually kept one sign, take that sign positive. A negative value of \(\dot v\) would force a finite zero crossing by concavity. A zero value of \(\dot v\) would become negative by (9). An eternally positive value would contradict the finite-excursion theorem. Hence \(v\) has infinitely many future zeros. Time reversal gives infinitely many past zeros.

At each zero, \(\dot v\ne0\): the initial data \(v=\dot v=0\) would instead give \(v\equiv0\) by uniqueness. The zeros cannot accumulate at a finite time, since that would give both \(v=0\) and \(\dot v=0\) there. At every crossing the phase point lies in

$$
\mathcal K_E=
\left\{
H_s=E,\quad
v=0,\quad
\frac12(p_w^2+p_v^2)+\frac k4w^4=E
\right\}
\subset T^*F.
\tag{17}
$$

This is a fixed compact set in the actual full scalar phase space. Thus the claimed compact returns follow. For \(v\equiv0\), both factors are bounded and the conclusion of return to a compact set is immediate.

The exception \(w\equiv0\) is an exact invariant free channel:

$$
v(t)=v(0)+\dot v(0)t,\qquad
|\dot v(0)|=\sqrt{2E}.
\tag{18}
$$

Conversely, there are returning trajectories with arbitrarily large excursions at the same \(E\). Take

$$
v(0)=0,\quad w(0)=\epsilon>0,\quad
\dot w(0)=0,\quad
\dot v(0)=\sqrt{2E-\frac k2\epsilon^4}.
\tag{19}
$$

For every fixed finite time interval, these solutions converge as \(\epsilon\to0\) to the free solution \(w=0\), \(v=\sqrt{2E}\,t\). Therefore, for any prescribed \(A>0\), sufficiently small nonzero \(\epsilon\) gives an excursion beyond \(v=A\). Each such excursion nevertheless returns to \(v=0\) in finite time by the theorem. Adding any fixed shear orbit of energy \(E\) makes every one of these examples satisfy (7).

## Finite-area return map

On \(H_-=E\), take the positive-crossing section

$$
\Sigma_E^+=\{v=0,\ \dot v>0\}.
$$

It is parametrized by \(x=(w,p_w)\), with

$$
\mathcal D_E=
\left\{(w,p_w):\ \frac12p_w^2+\frac k4w^4<E\right\},
\qquad
p_v=-\sqrt{2E-p_w^2-\frac k2w^4}.
\tag{20}
$$

The origin \(x=0\) is exactly the free channel. On
\(\mathcal D_E^\ast=\mathcal D_E\setminus\{0\}\), the finite-excursion theorem and time reversal give a finite next and previous positive crossing for every point. Thus the first-return map

$$
\mathcal P_E:\mathcal D_E^\ast\longrightarrow\mathcal D_E^\ast
\tag{21}
$$

is globally defined and invertible. The crossings are transverse, so its return time \(\tau(x)>0\) and the map are smooth locally. The restricted canonical two-form on the section is \(dw\wedge dp_w\); Hamiltonian flow and restriction to a fixed energy give

$$
\mathcal P_E^\ast(dw\wedge dp_w)=dw\wedge dp_w.
\tag{22}
$$

In particular, \(\mathcal P_E\) preserves ordinary area on the bounded domain \(\mathcal D_E^\ast\), whose total area is finite.

Here the finite-measure recurrence argument is elementary. For a measurable set \(A\), let \(B\subset A\) consist of points having no future return to \(A\). The sets \(\mathcal P_E^nB\), \(n\ge0\), are disjoint and have equal measure, so finite total area forces \(B\) to have measure zero. Points of \(A\) with only finitely many returns belong to the countable union of backward images of \(B\), also a null set. Applying this to a countable basis of open sets proves that almost every \(x\in\mathcal D_E^\ast\) has an increasing sequence \(n_j\) with

$$
\mathcal P_E^{n_j}x\longrightarrow x.
\tag{23}
$$

This is recurrence to the initial phase point, stronger than the compact-crossing conclusion (17).

To retain the shear phase, let \(\mathcal T_s\subset\{H_s=E\}\) be any fixed compact invariant diagonal-shear torus with its finite invariant measure \(\nu_s\). A regular fixed nonzero shear-angular-momentum torus has the usual invariant Haar measure in angle coordinates; a shear circle has its invariant periodic measure. Write its flow as \(\Phi_s^t\). The full return map on this actual zero-energy, zero-charge subsystem is

$$
\mathcal R_E(q,x)
=\left(\Phi_s^{\tau(x)}q,\ \mathcal P_E x\right),
\qquad q\in\mathcal T_s,\quad x\in\mathcal D_E^\ast.
\tag{24}
$$

It preserves the finite product measure \(\nu_s\,dw\,dp_w\): first integrate over the shear variable, using invariance under each fixed time \(\tau(x)\), and then use (22). The same recurrence proof therefore gives almost-everywhere return arbitrarily close to the initial full scalar phase point. Return times along an infinite sequence tend to infinity, since otherwise the simple zeros of \(v\) would accumulate at a finite time.

For every \(\eta>0\), the section strip

$$
\mathcal U_\eta
=\left\{x\in\mathcal D_E^\ast:
0<2E-p_w^2-\frac k2w^4<\eta^2\right\}
\tag{25}
$$

has positive area. On it, \(c=0\) and
\(|p_c|=|\dot v|/\sqrt\mu<\eta/\sqrt\mu\). Almost every initial point of \(\mathcal T_s\times\mathcal U_\eta\) returns arbitrarily close to itself, and hence visits this same thin spin-three phase collar infinitely often. The occupied energy mismatch after setting \(c=p_c=0\) is only \(\dot v^2/2=O(\eta^2)\); at \(E>0\), a change of the occupied energy of that size reaches the zero-energy occupied core. Thus these sections also lie within \(O(\eta)\) of that characteristic core. The recurrence statement is relative to the displayed lower-dimensional product measure. It does not say that almost every trajectory elsewhere reaches every thin strip.

## Infinite mean return time

Finite section area does not make the continuous-flow energy-surface measure finite. For the negative factor, the natural positive Liouville energy measure is

$$
d\lambda_E
=\delta(H_--E)\,dw\,dv\,dp_w\,dp_v.
$$

Integrating over the two momenta gives

$$
\lambda_E(H_-^{-1}(E))
=2\pi\int_{\frac k4w^4+\frac g2w^2v^2<E}dw\,dv
=\infty.
\tag{26}
$$

Indeed, at large \(|v|\), the allowed \(w\)-interval has width
\(2\sqrt{2E/g}/|v|+o(|v|^{-1})\), whose integral diverges. The free channel \(w=p_w=0\) and the invariant oscillator \(v=p_v=0\) have zero \(\lambda_E\)-measure. Every other point belongs to a unique flow segment between successive positive crossings, up to the section itself. In the corresponding flow coordinates, the invariant measure is

$$
d\lambda_E=dt\,dw\,dp_w.
$$

This follows directly by solving the energy constraint for \(p_v\), obtaining the factor \(1/|p_v|\), and using \(|dv|=|p_v|\,dt\) locally. The suspension therefore gives the exact extended-integral identity

$$
\int_{\mathcal D_E^\ast}\tau(x)\,dw\,dp_w
=\lambda_E(H_-^{-1}(E))
=\infty.
\tag{27}
$$

Thus almost-everywhere recurrence of the finite-area return map coexists with infinite mean return time. No integrability of \(\tau\) was used in the product-measure proof of (24).

## Scope

The explicit large-excursion family (19) starts with spin-three momentum of order one. The recurrence result (25) supplies thin-collar recurrence independently; it does not show that these thin-collar trajectories make an excursion beyond any prescribed larger collar. It also does not identify return along the selected unstable/stable fibers of the occupied construction. All these examples lie in a proper scalar invariant subsystem and have zero ambient phase measure in the full 90-dimensional system.

Neither compact crossing nor almost-everywhere recurrence gives a uniform bound on all successive excursion heights or return times of one solution. The exact linearized equation about \(v=0\) has the known elliptic Lamé coefficient \(10/7\), but no nonlinear stability or KAM assertion is used here. The actual characteristic flow contains both a nonzero-spin-three recurrent sector and the exact escaping channel; an exterior argument must distinguish them.
