# Spectator global radial turn

Date: 2026-10-22. Batch: 076. Status: exact fixed-energy, arbitrarily large radial turning trajectories in the full scalar characteristic surface, and a nonreturn obstruction near the free tetrahedral channel; new deductions await independent review. The unit [ENTRY](../ENTRY.md) was read fully. The accepted input is the [exact tetrahedral invariant subsystem](spectator-tetrahedral-channel-return.md#exact-invariant-subsystem) and its [finite outward-excursion theorem](spectator-tetrahedral-channel-return.md#finite-excursion). No numerical calculation, old certificate, or finite-flight enclosure is rerun.

## Result

Fix any positive occupied shear energy \(E\). The actual full scalar system has \(H=J=0\) trajectories that cross an arbitrarily large positive mass-radius sphere outward, turn, cross the same sphere inward, and subsequently reach one fixed compact phase set depending only on \(E\). In fact, every mass-radius sphere larger than the explicit compact bound below admits such a trajectory.

The radius is the positive absolute kinetic-mass radius

$$
I_+(q)=q^{\mathsf T}|G|^{-1}q
=|s|^2+\frac1\mu|c|^2+\frac2{3\mu}|a|^2+2|b|^2.
\tag{1}
$$

The ordinary Euclidean configuration radius also has strict local maxima at arbitrarily large values on the same fixed-energy family. Thus an outward radial sign, even at a large radius and on the exact \(H=J=0\) surface, is not a global nonreturn criterion for either radius.

These examples are actual trajectories in an invariant subsystem of the forty-five-coordinate model. They are not asserted to arise from the nonlinear unstable-side exit constructed near the planar escape family. The missing connecting flight remains essential.

## Exact characteristic sector

Use diagonal shear, one fixed spin-one axis, the unit tetrahedral cubic \(e\), and \(b=0\), with

$$
a=\sqrt{\frac{3\mu}{2}}\,w e_3,\qquad
c=\sqrt\mu\,v e,\qquad
p_w=-\dot w,\quad p_v=-\dot v.
$$

The accepted exact restriction is

$$
H=H_s-H_-,
\qquad
H_s=\frac12|\dot s|^2+\frac\kappa4|s|^4,
$$

$$
H_-=\frac12(\dot w^2+\dot v^2)+V_-,
\qquad
V_-=\frac k4w^4+\frac g2w^2v^2,
\qquad
k=\frac{12\mu^2}{25},\quad g=\frac{12\mu^2}{35}.
\tag{2}
$$

Its actual physical-time equations are

$$
\ddot w=-kw^3-gwv^2,\qquad
\ddot v=-gw^2v.
\tag{3}
$$

Choose a circular shear orbit in the diagonal Cartan plane with

$$
H_s=E,\qquad
r_s=|s|=\left(\frac{4E}{3\kappa}\right)^{1/4},
\qquad
|\dot s|^2=\frac{4E}{3}.
\tag{4}
$$

Its physical angular momentum vanishes because both its position and momentum matrices are diagonal. The spin-one and cubic positions and momenta are each collinear, and \(b=0\). Hence all \(SO(3)\) and \(SO(6)\) moments vanish identically. Setting \(H_-=E\) gives exact full \(H=J=0\).

Although the two negative-sign Hamiltonian coordinates obey the confining-sign equations (3), their actual momenta and their contribution to the full kinetic energy retain the negative signs in (2). No positive kinetic replacement of the full model is made.

## Exact radial virial

On this sector, \(I_+=r_s^2+w^2+v^2\). Homogeneity of \(V_-\) and conservation of \(H_-=E\) give the new exact identity

$$
\boxed{\qquad
\ddot I_+=4E-12V_-,
\qquad -8E\le\ddot I_+\le4E.
\qquad}
\tag{5}
$$

Indeed,
\(\ddot I_+=2(\dot w^2+\dot v^2)-2(kw^4+2gw^2v^2)\), which is (5). The shear contribution is zero because its radius is constant.

For comparison, the full signed kinetic-mass expression

$$
I_G=q^{\mathsf T}G^{-1}q
$$

satisfies, for the complete quartic Hamiltonian \(H=\mathsf T+V_4\),

$$
\ddot I_G=4\mathsf T-8V_4
=12\mathsf T\qquad\text{on }H=0.
\tag{6}
$$

It is not a positive radius. On the present sector,

$$
I_G=r_s^2-w^2-v^2=2r_s^2-I_+,
\qquad
\mathsf T=V_--\frac E3,\qquad
V_4=\frac E3-V_-.
\tag{7}
$$

Thus (6) gives the negative of (5), and its kinetic factor has either sign on the actual characteristic surface.

## Arbitrarily large turning apex

For any \(V>0\), define \(W=W(V)>0\) by

$$
\frac k4W^4+\frac g2W^2V^2=E,
\qquad
\boxed{\quad
W^2
=\frac{\sqrt{g^2V^4+4kE}-gV^2}{k}
=\frac{4E}{\sqrt{g^2V^4+4kE}+gV^2}.
\quad}
\tag{8}
$$

Use the exact apex data

$$
w(0)=W,\quad v(0)=V,\qquad
\dot w(0)=\dot v(0)=0.
\tag{9}
$$

They have \(H_-=E\), and the resulting full trajectory satisfies all the constraints just described. Equation (5) gives

$$
\boxed{\quad
\dot I_+(0)=0,\qquad
\ddot I_+(0)=-8E<0.
\quad}
\tag{10}
$$

The radius therefore increases immediately before the apex and decreases immediately after it. Both negative-factor coordinates are even in time, so the radial turn is symmetric even though the independent shear circle continues rotating.

At fixed \(E\),

$$
W^2=\frac{2E}{gV^2}+O(V^{-6}),\qquad
I_+(0)=r_s^2+V^2+\frac{2E}{gV^2}+O(V^{-6})
\longrightarrow\infty.
\tag{11}
$$

No energy dilation or collapse of the occupied energy band is used.

There is a sharper statement for a prescribed sphere. Put
\(A=(4E/k)^{1/4}\). The apex value \(W(V)^2+V^2\) increases strictly from \(A^2\) to infinity. In fact, for \(Y=V^2\),

$$
\frac{d}{dY}(W^2+Y)
=1-\frac gk
+\frac{g^2Y}{k\sqrt{g^2Y^2+4kE}}
>1-\frac gk=\frac27.
\tag{12}
$$

Fix any \(R>\sqrt{r_s^2+A^2}\). First choose the unique \(V\) whose apex has \(I_+(0)=R^2\), and then increase \(V\) slightly. Smooth dependence and the nondegenerate maximum (10) give two nearby transverse crossings of \(I_+=R^2\), one with \(\dot I_+>0\) and the other with \(\dot I_+<0\). Thus every such large sphere has an actual same-trajectory outgoing and incoming pair at this fixed \(E\).

At the apex the full quartic potential is exactly

$$
V_4=-\frac{2E}{3},\qquad \mathsf T=\frac{2E}{3}.
\tag{13}
$$

The mechanism is not the vanishing of \(V_4\) there.

## Euclidean radius and opposite curvatures

The ordinary configuration radius on this sector is

$$
I_{\rm eucl}=|q|^2
=r_s^2+\frac{3\mu}{2}w^2+\mu v^2.
$$

At the same apex,

$$
\begin{aligned}
\dot I_{\rm eucl}(0)&=0,\\
\ddot I_{\rm eucl}(0)
&=-3\mu kW^4-5\mu gW^2V^2\\
&=-10\mu E-\frac{\mu k}{2}W^4<0.
\end{aligned}
\tag{14}
$$

Its apex value tends to infinity as \(V\to\infty\). It therefore also admits arbitrarily large outward-to-inward radial turns. More generally, every fixed positive block weighting
\(r_s^2+\alpha w^2+\beta v^2\), with \(\alpha,\beta>0\), has strictly negative second derivative at (9):

$$
-2\alpha kW^4-2g(\alpha+\beta)W^2V^2<0.
\tag{15}
$$

Even radius and radial velocity together do not determine the sign of the positive-mass curvature. For any apex (9), compare the second exact characteristic state

$$
w=0,\qquad
v=\sqrt{W^2+V^2},\qquad
\dot w=\sqrt{2E},\qquad
\dot v=0,
\tag{16}
$$

with the same shear circle. It has the same \(I_+\), the same \(\dot I_+=0\), and the same factor energies and physical charges, but \(V_-=0\) and
\(\ddot I_+=4E>0\). Both curvature endpoints in (5) are therefore realized at the same arbitrarily large radius by actual full constrained data.

## Finite compact return

The apex family has a direct finite return proof, without a recurrence theorem. For \(t>0\), while \(v>0\), equation (3) gives \(\ddot v\le0\), and the initial data make it strictly negative immediately. Thus \(\dot v\) becomes negative and stays bounded above by a negative constant until the first zero of \(v\). That zero occurs at a finite time \(T_V>0\). Evenness gives the corresponding zero at \(-T_V\).

A quantitative bound follows from

$$
\delta=\left((k+g)W^2+gV^2\right)^{-1/2}.
$$

On \(0\le t\le\delta\), a closed elementary bootstrap gives
\(w(t)\ge W/2\) and \(v(t)\ge V/2\): while both are positive and decreasing,
\(|\ddot w|\le W(kW^2+gV^2)\) and
\(|\ddot v|\le gW^2V\). Consequently

$$
\dot v(\delta)\le-\frac{gW^2V\delta}{8}.
$$

Concavity up to the zero, together with the energy velocity bound, gives

$$
\boxed{\qquad
\frac{V}{\sqrt{2E}}
\le T_V
\le\delta+\frac{8}{gW^2\delta}<\infty.
\qquad}
\tag{17}
$$

At large \(V\), the displayed upper bound is \(O_E(V^3)\); no sharp asymptotic return time is claimed.

At either zero of \(v\), all phase variables lie in the same fixed compact set

$$
\mathcal K_E=
\left\{
\begin{array}{l}
\text{the shear circle (4)},\quad v=0,\quad b=p_b=0,\\[2pt]
\frac12(\dot w^2+\dot v^2)+\frac k4w^4=E
\end{array}
\right\}.
\tag{18}
$$

In particular,

$$
I_+\le r_s^2+A^2,\qquad
|p|^2\le\frac{4E}{3}+\frac{2E}{\mu}
\quad\text{on }\mathcal K_E.
\tag{19}
$$

The momentum estimate uses the actual negative-block canonical momenta:
\(p_a=-\sqrt{2/(3\mu)}\,\dot w\,e_3\) and
\(p_c=-\dot v\,e/\sqrt\mu\). This is a compact phase return, not merely a configuration return. Its spin-three momentum need not be small.

## Returning data near the free channel

There is a further finite-cap obstruction to replacing outward radial motion by nonreturn. Fix \(R>A\) and the same shear phase. For small \(\epsilon>0\), take

$$
\begin{aligned}
w&=\epsilon,&\dot w&=0,\\
v&=\sqrt{R^2-\epsilon^2},&
\dot v&=
\sqrt{2E-\frac k2\epsilon^4
-g\epsilon^2(R^2-\epsilon^2)}.
\end{aligned}
\tag{20}
$$

These are exact \(H_-=E\) data and hence full \(H=J=0\) data. Their mass radius is exactly \(r_s^2+R^2\), and
\(\dot I_+=2v\dot v>0\). As \(\epsilon\to0\), they converge in the full physical phase space to the outward free-channel point

$$
w=\dot w=0,\qquad v=R,\qquad \dot v=\sqrt{2E}.
\tag{21}
$$

The latter escapes linearly forever. Every member of (20), however, has nontrivial \(w\). The accepted finite outward-excursion theorem therefore forces its \(v\)-excursion to turn and return to \(v=0\), hence to the compact bound (19). Since \(R>A\), it returns inside its initial mass-radius sphere after first moving outward.

Thus returning constrained data approach the free escaping point at every finite outward cap of this sector. No neighborhood of that point can be declared nonreturning solely from the outward radial sign and the conserved \(H,J\) values. This is a new finite-cap density consequence; it does not assert that all nearby data return.

## Relation to the planar unstable exit

The tetrahedral profile here has \(Q_{c,0}=0\), whereas the planar profile of the accepted finite-time escape family has \(Q_{c,0}\ne0\). These are different actual invariant sectors. The construction above supplies neither a connecting orbit from the batch-075 unstable-side boundary nor a classification of trajectories after that boundary is crossed.

What it does rule out is a global shortcut based only on large positive radius and outward radial velocity on \(H=J=0\). A nonreturn claim for a particular planar unstable exit still needs an actual connecting map into a suitable forward region, or a further invariant/coercive condition that excludes the returning sector exhibited here. The signed virial (6) and the positive radii (1), (14) do not provide that missing condition by themselves.

All conclusions are classical statements about the full scalar model through an exact lower-dimensional embedding. They do not specify a quantum boundary condition, a reducing Hilbert-space sector, or an unrestricted exterior incoming estimate.
