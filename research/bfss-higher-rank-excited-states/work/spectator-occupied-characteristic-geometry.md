# Spectator occupied characteristic geometry

Date: 2026-10-20. Batch: 062. Status: an exact coisotropic organization of the zero-charge occupied characteristic family, including the dilation pairing, action thickening, and radial/circular strata; new results await independent review. The unit [ENTRY](../ENTRY.md) was read fully. Inputs are the accepted [compact leaf geometry](spectator-general-polarization-geometry.md), [complete scalar expression](weighted-quartic-core-operator.md), and [full perpendicular splitting](spectator-full-polarization-neighborhood.md). No accepted coefficient computation or certificate is rerun.

## Result

The union over energy and polarization has a regular description in actual occupied coordinates, even where the individual isotropic leaves change dimension. Use

$$
\Sigma_0=T^*(\mathbb R_s^5\oplus\mathbb R_w^3),
\qquad
b=c=p_b=p_c=0,
\qquad \dim\Sigma_0=16,
$$

with \(w=\sqrt{2/(3\mu)}\,a\), \(p_s=\dot s\), and \(p_w=-\dot w\). The exact scalar Hamiltonian on this invariant symplectic submanifold is

$$
H=H_s-H_a,\qquad
H_s=\frac12|p_s|^2+\frac\kappa4|s|^4,\qquad
H_a=\frac12|p_w|^2+\frac k4|w|^4,
\qquad k=\frac{12\mu^2}{25}.
\tag{1}
$$

Let \(J=J_s+J_a\) be the actual physical \(\mathrm{SO}(3)\) moment map. Work in an open near-Cartan, near-circular occupied region with nonzero shear angular momentum, using strict outer bounds for polarization and eccentricity; the circular and radial-spin states are included in this open region. Define

$$
\boxed{\qquad
\mathcal Z=\{z\in\Sigma_0:J(z)=0,\ H(z)=0,\ H_s(z)>0\}.
\qquad}
\tag{2}
$$

This is a smooth twelve-dimensional coisotropic submanifold of \(\Sigma_0\). Its pulled-back symplectic form has rank eight, with

$$
\ker(\omega|_{\mathcal Z})
=\operatorname{span}\{X_{J_1},X_{J_2},X_{J_3},X_H\}.
\tag{3}
$$

Thus the actual occupied characteristic family is a clean constraint manifold. The individual circle and radial families are lower-dimensional strata inside a smooth \(\mathcal Z\); they are not singularities of (2).

A band of dilates of just one fixed isotropic leaf is smaller and has only a rank-two presymplectic form. If \(M\) is one of the compact leaves, \(m=\dim M\), and

$$
\iota(\lambda,z)=(\lambda q,\lambda^2p),\qquad
z=(q,p)\in M,\qquad \lambda>0,
$$

then

$$
\boxed{\qquad
\iota^*\omega=d(\lambda^3)\wedge\beta,\qquad
\beta=\alpha_M-\frac13d_M(p\cdot q),
\qquad d_M\beta=0,
\qquad}
\tag{4}
$$

where \(\alpha=p\cdot dq\) and \(\omega=d\alpha\) fix the convention in this note. The form \(\beta\) is nowhere zero and annihilates the actual scalar flow on \(M\). The dilation band therefore has dimension \(m+1\), rank two, and nullity \(m-1\), rather than being symplectic.

The full transverse symplectic quotient along \(\mathcal Z\) is particularly simple:

$$
(T\mathcal Z)^\omega/
\bigl(T\mathcal Z\cap(T\mathcal Z)^\omega\bigr)
\cong\mathcal B^{60}\oplus\mathcal C^{14}.
\tag{5}
$$

Here the orthogonal complement is taken in the full ninety-dimensional phase space. Its selected hyperbolic part has rank thirty-six. Its remaining rank thirty-eight consists exactly of the twenty-four perpendicular middle directions and all fourteen spin-three directions. There is no additional occupied normal direction in (5).

The selected perpendicular rates do not imply that \(\mathcal Z\) is a normally hyperbolic invariant manifold in the full system. The spin-three cocycle is retained and has no comparison estimate. The geometric statements (2)–(5) make no such domination claim.

## Regular constraint

Let \(P\) be the oriented two-plane in the shear representation spanned by \(s,p_s\). The accepted near-circular region has nonzero abstract shear angular momentum, so this span is two-dimensional at every phase, including radial turning points and the circular stratum.

The infinitesimal normalizer estimate from the compact geometry gives

$$
\|(I-\Pi_P)([\widehat\xi,E],[\widehat\xi,F])\|_{\rm F}
\ge(2-6d)|\xi|
\tag{6}
$$

for a trace-orthonormal frame \(E,F\) of \(P\), with \(d\le10^{-7}\). In particular, no nonzero infinitesimal physical rotation preserves \(P\).

If a physical rotation generator vanishes on the occupied state, it vanishes on both shear position and momentum and therefore preserves \(P\). Equation (6) makes it zero. By nondegeneracy of the occupied symplectic form, \(dJ\) consequently has rank three.

The Hamilton vector field is independent of those three rotation fields. Indeed, if \(X_H=X_{J_\xi}\) at the state, its shear components would give

$$
[\widehat\xi,s]=p_s,\qquad
[\widehat\xi,p_s]=-\kappa|s|^2s.
\tag{7}
$$

Both right sides lie in \(P\), so \(\xi\) infinitesimally preserves \(P\). Equation (6) gives \(\xi=0\), contradicting \(p_s\ne0\). Thus \((J,H)\) has differential rank four on (2).

The constraints satisfy

$$
\{J_i,J_j\}=\epsilon_{ijk}J_k,\qquad
\{H,J_i\}=0.
\tag{8}
$$

Their Hamilton fields are therefore tangent to the common zero level. The symplectic orthogonal of this codimension-four regular level in \(\Sigma_0\) is exactly their four-dimensional span. It lies in the level's tangent space, proving coisotropy, (3), and the rank count.

This argument uses actual Cartesian coordinates and remains valid when the spin-one angular momentum vanishes or the shear circle is reached. It also remains valid at a change of the finite plane normalizer. Finite physical point stabilizers can affect a subsequently chosen quotient, but not the smoothness of the unreduced \(\mathcal Z\).

On the free physical-action locus, reduction by \(\mathrm{SO}(3)\) gives a ten-dimensional occupied symplectic space. Its reduced zero-energy level has dimension nine and rank eight, with the scalar flow as its one-dimensional characteristic direction. At finite-isotropy loci the corresponding quotient can have orbifold identifications; no quotient is needed to define (2), (5), or the inherited operator.

## Exact dilation pairing

Write \(q=(s,w)\), \(p=(p_s,p_w)\), and \(D=p\cdot q\), retaining the negative actual spin-one momentum. Under the quartic dilation,

$$
q_\lambda=\lambda q,\qquad p_\lambda=\lambda^2p,
\qquad H(q_\lambda,p_\lambda)=\lambda^4H(q,p),
\qquad J(q_\lambda,p_\lambda)=\lambda^3J(q,p).
\tag{9}
$$

Every dilate of \(M\) therefore stays in \(\mathcal Z\). Since \(H_s=\mathcal E\) on \(M\) and \(H_s=\lambda^4\mathcal E\) on its image, the scale is recovered from the physical state. This makes \(\iota\) an embedding on a scale interval.

The parameter-dependent pullback of the canonical one-form has a term that is absent if one merely applies a fixed dilation:

$$
\iota^*\alpha
=\lambda^3\alpha_M+\lambda^2D\,d\lambda.
\tag{10}
$$

Because \(M\) is isotropic, \(d_M\alpha_M=0\). Differentiating (10) yields (4). Omitting its second summand would incorrectly replace \(\beta\) by \(\alpha_M\).

Let \(Y\) be the physical angular rotation of the shear orbit inside its fixed oriented shear plane. It is a globally defined circle direction on each leaf, independent of physical rotation of that plane. The canonical one-form gives

$$
\alpha_M(Y)=\ell_s>0,\qquad YD=0,\qquad
\beta(Y)=\ell_s.
\tag{11}
$$

Thus \(\beta\) is nowhere zero, establishing the rank and nullity in (4). It is a closed connection form, after division by \(\ell_s\), for this free shear-angle circle action. Locally there is an angular coordinate \(\vartheta\) with \(d\vartheta=\beta\), and (4) becomes \(d(\lambda^3)\wedge d\vartheta\). Globally \(\beta\) can have noncommensurate periods, so a single globally periodic angle conjugate to \(\lambda^3\) is not asserted.

The actual Hamilton flow lies in its kernel. Write \(H=T+V\), with the true indefinite quadratic kinetic form and quartic potential. The exact virial identities are

$$
\alpha(X_H)=2T,\qquad X_HD=2T-4V.
$$

Hence on \(M\subset\{H=0\}\),

$$
\beta(X_H)
=2T-\frac13(2T-4V)
=\frac43H=0.
\tag{12}
$$

The characteristic foliation of the dilation band can have nonclosed leaves; it must not be replaced by a global flow circle when the occupied frequencies are incommensurate.

The base-time scaling is also exact:

$$
\Phi_t(\iota(\lambda,z))
=\iota(\lambda,\Phi_{\lambda t}(z)).
\tag{13}
$$

On a compact scale band, differentiation in \(\lambda\) introduces the usual linear time shear. It does not add an exponential tangent rate. Physical selected rates scale by \(\lambda\); the dimensionless rates are unchanged.

## Independent occupied action

Consider first a fixed charged polarization \(P\), with \(\chi>0\), and a regular eccentric shear orbit. Allow the common positive energy \(E\) and shear angular momentum \(L\) to vary independently in a small open region. Exact charge cancellation requires

$$
L_a=\chi L,\qquad H_s=H_a=E.
\tag{14}
$$

For a positive central quartic factor of coefficient \(g\), define its radial action by

$$
I_r(E,L;g)
=\frac1\pi\int_{r_-}^{r_+}
\sqrt{2E-\frac g2r^4-\frac{L^2}{r^2}}\,dr.
\tag{15}
$$

The actual spin-one canonical radial and angular actions have the opposite signs. In local homogeneous action-angle coordinates, the pulled-back symplectic form on the fixed-\(P\) two-action saturation is

$$
\begin{aligned}
\omega_P={}&
dI_r(E,L;\kappa)\wedge d\theta_{r,s}
+dL\wedge d\theta_s\\
&-dI_r(E,\chi L;k)\wedge d\theta_{r,a}
-d(\chi L)\wedge d\theta_a.
\end{aligned}
\tag{16}
$$

Physical rotation directions lie in its kernel because the total moment map vanishes identically. The exact canonical one-form can differ from the action expression by an exact differential; this does not change (16).

The derivative of the four actions with respect to \(E\) has nonzero radial components, since

$$
\partial_E I_r(E,L;g)=\frac{T_r(E,L;g)}{2\pi}>0.
\tag{17}
$$

The derivative with respect to \(L\) has angular components \(1,-\chi\). Those two derivative rows are independent. Thus (16) has rank four. This saturation has dimension nine and nullity five: three physical rotation directions and two remaining angle combinations. The actual Hamilton flow is one of the latter.

Fixed normalized eccentricity instead imposes \(L/E^{3/4}=\text{constant}\), leaving just the dilation path. Its rank drops to the two in (4). The scale and radial action therefore cannot be counted as two independent canonical actions on that path.

Polarization supplies additional canonical variables. An elementary angular decomposition makes their origin visible. In a central shear plane write

$$
s=r u,\qquad
p_s=p_r u+\frac{L}{r}v,\qquad
|u|=|v|=1,\quad u\cdot v=0.
$$

Then

$$
\alpha_s=p_r\,dr+L\,v\cdot du.
\tag{18}
$$

For a local oriented plane frame \(E,F\), put
\(u=E\cos\theta+F\sin\theta\) and
\(v=-E\sin\theta+F\cos\theta\). Direct differentiation gives

$$
v\cdot du=d\theta+\eta_s,\qquad
\eta_s=F\cdot dE.
\tag{19}
$$

The curvature \(d\eta_s\) is nondegenerate on the six-dimensional oriented shear Grassmannian: at a plane, a tangent pair \((\delta E,\delta F)=(u_1,v_1)\in P^\perp\oplus P^\perp\) pairs with another such pair through
\(v_1\cdot u_2-v_2\cdot u_1\).
The spin-one angular variables have the analogous connection \(\eta_a\) on its oriented physical plane sphere, with the negative canonical coefficient. Thus the angular one-form is

$$
L_s(d\theta_s+\eta_s)-L_a(d\theta_a+\eta_a).
\tag{20}
$$

At fixed nonzero \(L_s,L_a\), impose the physical angular moment equation and reduce simultaneous rotations. The product angular shape space has dimension eight before these three constraints and three rotation directions; its regular reduced shape space has dimension two and a nondegenerate two-form. Locally this is one additional canonical polarization pair. Allowing the ratio \(L_a/L_s=\chi(P)\) to change supplies another action-angle pairing. These are the four additional symplectic ranks missing from the fixed-\(P\) rank-four model, giving the rank eight of \(\mathcal Z\).

Equations (18)–(20) explain why simply adjoining polarization coordinates to an isotropic fixed-parameter leaf is incorrect. They also explain how the same variables belong naturally to the clean characteristic manifold (2), with their canonical pairings retained.

## Endpoint stratum

The smoothness of \(\mathcal Z\) does not mean every distinguished subfamily has the same pulled-back rank. The exact counts are

| Occupied stratum | Dimension | Symplectic rank | Kernel dimension |
| --- | --- | --- | --- |
| \(\chi>0,\ e_s>0\) | \(12\) | \(8\) | \(4\) |
| \(\chi>0,\ e_s=0\) | \(10\) | \(6\) | \(4\) |
| \(\chi=0,\ e_s>0\) | \(10\) | \(4\) | \(6\) |
| \(\chi=0,\ e_s=0\) | \(8\) | \(2\) | \(6\) |

Here the strata include the allowed energy, angular-momentum, and polarization variations, not just one compact leaf.

The uncharged locus has \(J_s=0\) and \(J_a=0\) separately. The shear zero-moment manifold has dimension seven, rank four, and kernel the three independent shear rotation fields. The spin-one radial set has the actual parameterization

$$
w=Z e,\qquad p_w=\Pi e,\qquad
e\in S^2,\quad (Z,\Pi)\ne(0,0),
$$

modulo simultaneous sign. Its canonical form is

$$
\alpha_a=\Pi\,dZ,\qquad
\omega_a=d\Pi\wedge dZ.
\tag{21}
$$

It has dimension four, rank two, and two axis directions in its kernel. Their product therefore has dimension eleven, rank six, and nullity five. The regular constraint \(H_s-H_a=0\) adds one characteristic direction and removes two symplectic ranks, giving the third row. This locus has codimension two in the full \(\mathcal Z\).

The shear-circle condition is also a clean codimension-two condition. In actual shear coordinates set

$$
f=s\cdot p_s,\qquad
g=|p_s|^2-\kappa|s|^4.
\tag{22}
$$

The circle is \(f=g=0\). Their canonical Poisson bracket on that locus is

$$
\{f,g\}=2|p_s|^2+4\kappa|s|^4
=6\kappa|s|^4>0.
\tag{23}
$$

They commute with physical rotations, and their Hamiltonian derivatives vanish on the circular invariant set. Thus this is a second-class pair of constraints, removing two dimensions and two symplectic ranks while preserving the characteristic kernel. This gives the second and fourth rows. On an energy band bounded away from zero, the lower bound in (23) is uniform.

In particular, the \(\chi=0\) and \(e_s=0\) strata have codimension two each, and their intersection has codimension four. No collapsed radial or angular phase is retained to manufacture a fictitious constant-dimensional torus.

## Selected normal direction

Inside the full phase space,

$$
T\Sigma_{\rm full}|_{\Sigma_0}
=T\Sigma_0\oplus\mathcal B^{60}\oplus\mathcal C^{14}
\tag{24}
$$

is the actual invariant symplectic splitting of the variational equation at \(b=c=0\). Since \(\mathcal Z\) is coisotropic in \(\Sigma_0\), its symplectic orthogonal there is precisely its four-dimensional characteristic kernel. Taking the full orthogonal in (24) and then quotienting by that kernel proves (5).

The accepted certificate supplies, over the zero-charge near-Cartan core,

$$
\mathcal B^{60}=
\mathcal E^s_{18}\oplus\mathcal E^0_{24}\oplus\mathcal E^u_{18},
\tag{25}
$$

with fast and slow normalized rates \(a_+=1201/240000\) and \(a_0=1199/240000\). Dilation carries the selected spaces to those at the dilated state. In the coordinates normalized by the local amplitude, its estimates have exactly the same constants and rates. In fixed physical coordinates, constants are uniform on compact scale bands and rates acquire the factor \(\sqrt\kappa r_0\). There is no uniform positive physical rate as the occupied amplitude tends to zero.

The simultaneous [open occupied-region extension](spectator-open-occupied-region.md) supplies smooth selected bundles in actual occupied coordinates, including independent action changes and the radial/circular endpoints. Its base-derivative argument is local in invariant values, so it does not use singular action-angle charts at those endpoints. This makes (25) a smooth intrinsic selection on \(\mathcal Z\), not just a list of unrelated leafwise subspaces.

The rank-thirty-eight complement in (5) remains part of the normal dynamics. Only its perpendicular rank-twenty-four portion has the accepted slow envelope. No bound for its spin-three rank-fourteen portion is inferred. Accordingly neither a full normally hyperbolic theorem for \(\mathcal Z\), nor a smooth center manifold containing every complementary direction, follows from (25).

Within the exact invariant submanifold \(c=p_c=0\), the separate [fast asymptotic fiber construction](spectator-fast-asymptotic-fiber.md) gives genuine stable and unstable trajectories converging to the occupied family. This is a statement about actual full scalar trajectories on that invariant submanifold. It is not a foliation of a full neighborhood in the spin-three directions.

## Trapping and scale

Both positive factor energies are conserved on \(\Sigma_0\). Any closed positive energy band is compact in occupied position and momentum, and the shear plane and the normalized actions are invariant. Consequently a closed near-Cartan portion of \(\mathcal Z\) inside such a band is a compact invariant characteristic set, with invariant parameter boundary when a boundary is imposed.

Moving from one leaf to this larger core removes the artificial distinction between a fixed-energy leaf and its nearby exact dilates. It does not remove actual trapping: all those occupied trajectories remain bounded and characteristic. Across all scales, (9) places exact compact trapped families at arbitrarily large occupied amplitude.

The dilation parameter is a genuine canonical action direction only after its conjugate form in (4) is included. A cutoff in common occupied energy is constant along the core flow, while its full off-core Hamilton derivative can receive transverse coupling. Thus an estimate localized to this larger occupied region needs the actual boundary flux calculation; it cannot be obtained by declaring the energy boundary absent.

The full occupied core and the fast asymptotic fibers organize where an exterior propagation argument must act. They provide no no-return theorem after a trajectory leaves that region, no comparison with spin-three growth, and no unrestricted approximate-spectrum conclusion for the full Clifford operator.
