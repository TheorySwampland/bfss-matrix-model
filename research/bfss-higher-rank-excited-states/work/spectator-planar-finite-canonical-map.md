# Spectator planar finite canonical map

Date: 2026-10-22. Batch: 077. Status: an exact finite canonical transport from the actual planar unstable-side exit, through its inward radial return, to a transverse signed-profile section; the constants below are analytic compact-segment bounds, not numerical enclosures. The unit [ENTRY](../ENTRY.md) was read fully. Inputs are the accepted [actual side-return theorem](spectator-planar-side-return.md), [full nonlinear block](spectator-planar-hyperbolic-block.md), and [occupied characteristic geometry](spectator-occupied-characteristic-geometry.md). No earlier certificate, spectrum calculation, numerical integration, or audit is repeated.

The finite side-return orbit supplies a smooth canonical map on all forty-four tangential position-momentum pairs at fixed energy. It also supplies a full ninety-dimensional symplectic variational flow before taking a section. The section at the first zero of the signed planar profile is transverse because its normal momentum is nonzero. This fact preserves the transverse variables but does not identify the endpoint with the occupied invariant manifold.

## Actual finite segment

Write the full scalar phase space as

$$
q=(s,c,a,b)\in\mathbb R^{5+7+3+30},\qquad
H(q,p)=T(p)+V_4(q),\qquad
T(p)=\frac12p^{\mathsf T}Gp,
$$

$$
G=\operatorname{diag}\left(I_5,-\mu I_7,-\frac{3\mu}{2}I_3,\frac12 I_{30}\right),
\qquad
\lambda=p\cdot dq,\qquad
\omega=-d\lambda=\sum_jdq_j\wedge dp_j.
\tag{1}
$$

All coordinates, including the six perpendicular spatial copies in \(b\), remain present. The compact symmetry group is \(K=\mathrm{SO}(3)\times\mathrm{SO}(6)\), with its actual moment map denoted by \(J_K\).

Fix a sufficiently small unstable side of the accepted block and the positive axial branch of its actual nonlinear unstable manifold. The side-return theorem gives an exact orbit \(\gamma\) in the invariant sector

$$
s=x e_s,\qquad c=y e,\qquad a=b=0,
\qquad H=J_K=0,
\tag{2}
$$

where \(e_s,e\) are unit profiles. At its side exit, \(y=R>0\) and \(\dot y>0\). It later crosses \(y=R\) with \(\dot y<0\), and reaches \(y=0\) at a finite time, with \(x>0\) throughout and

$$
p_c=p_e e,\qquad p_e=-\frac{\dot y}{\mu}>0
\quad\text{at }y=0.
\tag{3}
$$

The orbit and momentum remain finite through this zero. These statements about the finite segment are inputs from the accepted nonlinear theorem; the discussion below does not infer a later crossing or a bounded future orbit.

One can use either the outgoing unstable side or the outgoing radial section \(\rho=|c|=R\) as the source. On \(H=E\), either is an eighty-eight-dimensional transverse section near the base point. They are related by a short smooth flow map. Imposing both equations simultaneously would remove an additional dimension and would not give the full canonical source. We therefore fix one source at a time. The inward radial event and the final signed-profile event are composed on their specified local hitting branches; no section is imposed at the intervening radial maximum.

## Full variational transport

Let \(\Phi^t\) be the full Hamiltonian flow and let \(M(t,z)=D_z\Phi^t(z)\). Along any orbit in a sufficiently small neighborhood of the finite segment,

$$
\dot M=A(t)M,\qquad M(0)=I_{90},\qquad
A(t)=
\begin{pmatrix}
0&G\\-D^2V_4(q(t))&0
\end{pmatrix}.
\tag{4}
$$

For \(\mathbb J=\begin{pmatrix}0&I\\-I&0\end{pmatrix}\), symmetry of the full Hessian gives

$$
A^{\mathsf T}\mathbb J+\mathbb JA=0,
\qquad M^{\mathsf T}\mathbb JM=\mathbb J.
\tag{5}
$$

Thus the fixed-time linear transport is symplectic in all ninety dimensions, with the actual indefinite kinetic matrix. No coordinate character, constraint direction, or orientation variation is discarded.

Choose a compact normalized tube containing the base segment and all sufficiently nearby finite flights. After shrinking its source neighborhood, their durations lie in a positive interval \([T_-,T_+]\). Put

$$
L=\sup_{\mathrm{tube}}\|DX_H\|,
\qquad B=\sup_{\mathrm{tube}}|X_H|.
$$

Both constants are finite. Gronwall's inequality, applied forward and backward, gives

$$
\|M(t,z)\|\le e^{LT_+},\qquad
\|M(t,z)^{-1}\|\le e^{LT_+}.
\tag{6}
$$

These are bounds for the full Hessian along the actual finite flight. They do not use the principal-ray linearization outside its neighborhood.

## Section derivative

Let the source and target be local hypersurfaces \(h_i=0\) and \(h_f=0\), transverse to \(X_H\), and let \(\mathcal T(z)\) be the selected finite hitting time. The implicit function theorem defines

$$
P(z)=\Phi^{\mathcal T(z)}(z),\qquad
d\mathcal T(v)=-\frac{dh_f\,Mv}{dh_f(X_H)},
$$

$$
DP(v)=\left(I-\frac{X_H\otimes dh_f}{dh_f(X_H)}\right)Mv,
\tag{7}
$$

where the target quantities are evaluated at \(P(z)\). Formula (7) also gives a rank-eighty-nine ambient extension; its kernel is the flow direction. It is not a ninety-dimensional symplectic matrix.

Suppose on the selected source and target patches that

$$
|dh_j(X_H)|\ge c_j>0,\qquad \|dh_j\|\le N_j,
\qquad j=i,f.
$$

Using (6) in (7), and applying the same argument to the reverse hitting branch, gives on the fixed-energy tangent spaces

$$
\|DP\|\le\left(1+\frac{BN_f}{c_f}\right)e^{LT_+},\qquad
\|(DP)^{-1}\|\le\left(1+\frac{BN_i}{c_i}\right)e^{LT_+}.
\tag{8}
$$

Consequently every singular value is bounded away from zero and infinity in the induced tangent norms. The constants exist on a common sufficiently small normalized neighborhood because the base flight is finite and both endpoint crossings are transverse. No numerical value or certified neighborhood radius is asserted here.

The exact form identity for a variable-time map is

$$
P^*\omega=\omega+d\mathcal T\wedge dH.
\tag{9}
$$

On the fixed-energy sections \(\Sigma_i^E=\{h_i=0,H=E\}\) and \(\Sigma_f^E=\{h_f=0,H=E\}\), the restricted forms are nondegenerate and (9) says

$$
P_E^*\omega_f=\omega_i.
\tag{10}
$$

Nondegeneracy follows because the kernel of \(\omega\) on a regular energy surface is exactly \(\mathbb R X_H\), and the section is transverse to that line. The map therefore retains forty-four canonical pairs. The energy and its conjugate flow-time coordinate supply the remaining pair in a full local canonical flow box. Equations (5), (9), and (10) distinguish these three descriptions without conflating their dimensions.

In Darboux coordinates the determinant of \(DP_E\) is exactly one. Equivalently, the map preserves \(\omega_i^{44}/44!\). This is a statement about the intrinsic section volume, not an ambient determinant of the rank-eighty-nine matrix in (7).

## Signed-profile root

At the endpoint (3), choose

$$
r=\ell_e(c)=\langle e,c\rangle,\qquad
c=r e+c_\perp,\qquad
p_c=p_r e+\eta_\perp,
$$

$$
Y=(s,c_\perp,a,b),\qquad
\eta=(p_s,\eta_\perp,p_a,p_b).
\tag{11}
$$

The vector \(Y\) has \(5+6+3+30=44\) components. In these coordinates,

$$
\lambda=p_r\,dr+\eta\cdot dY,
\qquad H=-\frac\mu2p_r^2+H_{\mathrm{tan}}(r,Y,\eta),
$$

$$
H_{\mathrm{tan}}=
\frac12|p_s|^2-\frac\mu2|\eta_\perp|^2
-\frac{3\mu}{4}|p_a|^2+\frac14|p_b|^2
+V_4(s,r e+c_\perp,a,b).
\tag{12}
$$

The signed section \(r=0\) is transverse at the base point because

$$
X_H r=-\mu p_r<0.
\tag{13}
$$

On a neighborhood where the radicand remains strictly positive, the inward branch of \(H=E\) is

$$
p_r=\pi_+(r,Y,\eta;E)
:=\sqrt{\frac{2}{\mu}\bigl(H_{\mathrm{tan}}(r,Y,\eta)-E\bigr)}>0.
\tag{14}
$$

In particular, \(\Sigma_e^E=\{r=0,H=E,p_r>0\}\) carries the explicit canonical form

$$
\lambda_e=\eta\cdot dY,\qquad
\omega_e=\sum_{j=1}^{44}dY_j\wedge d\eta_j.
\tag{15}
$$

Only the one signed component \(r\) has been set to zero. For neighboring full data, the other six components \(c_\perp\) generally do not vanish. Requiring all seven components of \(c\) to vanish would destroy this open forty-four-pair section.

On the branch (14), using \(r\) as the local independent variable gives the Hamiltonian \(-\pi_+\):

$$
\frac{dY}{dr}=-\partial_\eta\pi_+,
\qquad
\frac{d\eta}{dr}=\partial_Y\pi_+.
\tag{16}
$$

The stationary Hamilton–Jacobi equation is correspondingly

$$
\partial_r S=\pi_+(r,Y,\partial_Y S;E).
\tag{17}
$$

This normal root is a valid endpoint chart. A single radial or signed-profile root need not cover the earlier radial turning point, where its normal velocity vanishes; the full flow and the section composition already pass through that point smoothly.

The same root gives the exact local principal-symbol factorization

$$
H-E=-\frac\mu2(p_r-\pi_+)(p_r-\pi_-),
\qquad \pi_-=-\pi_+.
\tag{18}
$$

It therefore identifies the incoming scalar characteristic branch for a microlocal first-order construction. Since \(H_{\mathrm{tan}}-E\) is not globally positive, (18) does not define a global positive operator square root. Quantization would still require an operator realization, its lower-order terms, and local phase or amplitude choices. The present result supplies its full classical canonical relation and root symbol.

## Exact action

Let \(D(q,p)=q\cdot p\). Quartic homogeneity and Hamilton's equation give

$$
\dot D=2T-4V_4=6T-4H,
\qquad \lambda(X_H)=2T.
\tag{19}
$$

For a flight of constant energy \(E\) and duration \(\mathcal T\), its abbreviated action and Hamilton action are therefore exactly

$$
W:=\int_\gamma\lambda
=\frac{D_f-D_i}{3}+\frac{4E}{3}\mathcal T,
$$

$$
S_{\mathrm{Ham}}:=\int_0^{\mathcal T}(p\cdot\dot q-H)\,dt
=\frac{D_f-D_i}{3}+\frac E3\mathcal T.
\tag{20}
$$

In particular, the zero-energy action is the endpoint expression \(W=(D_f-D_i)/3\), with no unevaluated path integral. On a smooth family of the selected flights,

$$
dW=P^*\lambda_f-\lambda_i+\mathcal T\,dE.
\tag{21}
$$

This follows either by endpoint variation or by differentiating the flow action. At fixed energy, (21) proves exact symplecticity, not merely preservation of the two-form.

There is a stronger homogeneous primitive. Set

$$
\beta=\lambda-\frac13dD
=\frac23p\cdot dq-\frac13q\cdot dp.
$$

Then

$$
\mathcal L_{X_H}\beta=\frac13dH,
\qquad \beta(X_H)=\frac43H,
$$

$$
P^*\beta_f-\beta_i
=\frac{\mathcal T}{3}\,dE+\frac{4E}{3}\,d\mathcal T.
\tag{22}
$$

On the zero-energy characteristic surface, \(\beta\) is horizontal and flow invariant. Every finite local hitting map considered here thus obeys

$$
\boxed{P_0^*\beta_f=\beta_i.}
\tag{23}
$$

This applies in particular to the actual inward radial section followed by the signed-profile section. It also applies to the full exit-to-section composition.

The action in (20) is a smooth scalar function of the initial section datum on this local hitting branch. Representing it as a type-I generating function of initial and final configuration variables additionally requires the corresponding projection of the canonical graph to be nonsingular. That projection is not established here. At a caustic one uses a mixed generating function or a local phase family; the symplectic map and the endpoint action remain defined.

## Homogeneous bound

For \(R>0\), let \(\mathcal D_R(q,p)=(Rq,R^2p)\). The exact identities are

$$
H\circ\mathcal D_R=R^4H,\quad
J_K\circ\mathcal D_R=R^3J_K,\quad
\mathcal D_R^*\omega=R^3\omega,\quad
\mathcal D_R^*\lambda=R^3\lambda,\quad
\mathcal D_R^*\beta=R^3\beta,
$$

$$
\Phi^t\mathcal D_R=\mathcal D_R\Phi^{Rt}.
\tag{24}
$$

Normalize the base exit radius to one and use dilated source, tube, and target patches. At zero energy the resulting maps and hitting times satisfy

$$
P_R=\mathcal D_RP_1\mathcal D_R^{-1},\qquad
\mathcal T_R(\mathcal D_Rz)=R^{-1}\mathcal T_1(z),
\qquad \frac{T_-}{R}\le\mathcal T_R\le\frac{T_+}{R}.
\tag{25}
$$

For an energy family, the reference energy on the right is \(E/R^4\). Define the tangent norm at scale \(R\) by

$$
\|(\delta q,\delta p)\|_R^2
=R^{-2}|\delta q|^2+R^{-4}|\delta p|^2.
\tag{26}
$$

Conjugating (8) by \(D\mathcal D_R\) shows that the upper and inverse bounds in these norms are independent of \(R\). For the ambient derivative extension in (7), the physical-coordinate block sizes are

$$
DP_R=
\begin{pmatrix}
O(1)&O(R^{-1})\\O(R)&O(1)
\end{pmatrix},
\qquad
\partial_q\mathcal T_R=O(R^{-2}),\qquad
\partial_p\mathcal T_R=O(R^{-3}).
\tag{27}
$$

All constants are uniform on the chosen normalized patches. Their values may depend on the selected unstable side and base flight. They are not asserted uniformly over all side exits or all exterior trajectories. The intrinsic section volume rescales by \(R^{3\cdot44}=R^{132}\), while the hitting map preserves that volume between its two sections.

The action scales by \(R^3\), consistently with (20) and (24). Thus any subsequent semiclassical use of the normalized action has the natural parameter \(\hbar/R^3\); this scaling statement does not itself establish a quantum propagation estimate.

The full Clifford coefficient \(F(q)\) is linear in \(q\). Along the dilated orbit \(q_R(t)=Rq_1(Rt)\), its transport coefficient satisfies the exact identity

$$
F(q_R(t))\,dt=F(q_1(\tau))\,d\tau,
\qquad \tau=Rt.
\tag{27a}
$$

Consequently the matrix transport equation with generator \(-iF(q(t))\), or with any fixed common prefactor, has the same endpoint propagator on the dilated segment after changing time to \(\tau\). This holds for the full matrix equation, including its time ordering. It is an identity for classical and subprincipal transport; it does not control the error of a quantum Fourier integral construction.

## Orientation and moment

A fixed linear section \(\ell_e(c)=0\) is a chart near the chosen orientation. Under \(g\in K\), the covariant section and hitting map are

$$
\ell_{ge}(gc)=\ell_e(c),\qquad
P_{ge}=gP_e g^{-1},
\tag{28}
$$

with the same rotated source convention. A finite atlas covers the compact orientation orbit. This keeps orientation as part of the full phase variables; it does not freeze it or pass to a quotient.

Alternatively, the phase-space section

$$
h_{\mathrm{inv}}(q,p)=\langle c,p_c\rangle=0
\tag{29}
$$

is globally \(K\)-invariant. At the endpoint (3),

$$
X_Hh_{\mathrm{inv}}
=-\mu|p_c|^2-\langle c,\partial_cV_4\rangle
=-\mu|p_c|^2<0.
\tag{30}
$$

The selected crossing near this endpoint is used in (29). It is not the earlier zero of \(h_{\mathrm{inv}}\) at the radial maximum. The full source-to-(29) map can be chosen \(K\)-equivariant on invariant neighborhoods of the compact base orbit. A short local flow then gives the explicit signed-section coordinates (11)–(15). This separates a global equivariant section from a convenient local configuration section.

The full Hamiltonian flow preserves \(H,J_K\), and the isotropy subgroup of every point: equivariance gives one inclusion of stabilizers, and the inverse flow gives the other. It also preserves

$$
\operatorname{rank}d(H,J_K),
\tag{31}
$$

because \((H,J_K)\circ\Phi^t=(H,J_K)\) and \(D\Phi^t\) is invertible. Thus the finite map is defined at the symmetric base point and on nearby full constrained points, with all actual moment values retained. The base isotropy does not require pretending that the full zero-moment set is a regular manifold.

Between invariant sections, the map restricts to each smooth constraint piece and preserves its induced form; upon reduction it gives a symplectic map on each corresponding smooth reduced stratum. It does not turn the entire singular zero-moment quotient into one Darboux chart. The local signed-profile chart instead describes the unreduced forty-four-pair section, on which any moment constraints are still explicit restrictions.

## Occupied comparison

At the base endpoint, \(c=0\) but \(p_c\ne0\). The accepted occupied invariant symplectic manifold has

$$
c=p_c=b=p_b=0.
\tag{32}
$$

The endpoint is therefore outside that manifold. Since (32) is invariant and the finite Hamiltonian flow has unique solutions, an orbit outside it cannot enter it at a finite regular time. Merely sharing the configuration equation \(\ell_e(c)=0\) does not give phase-space matching to it.

There is a concrete scale-sensitive separation. At the base endpoint, \(c=a=b=0\), so zero energy gives

$$
\frac\mu2|p_c|^2=H_s
=\frac12p_x^2+\frac\kappa4x^4,
\qquad
|p_c|=\sqrt{\frac{2H_s}{\mu}}
\ge\sqrt{\frac\kappa{2\mu}}\,x^2.
\tag{32a}
$$

Thus the endpoint's negative-kinetic normal momentum is comparable to the square of its shear amplitude. For a full nearby endpoint, write

$$
H=H_s(s,p_s)-\frac\mu2|p_c|^2+\mathcal R,
\qquad
H_s=\frac12|p_s|^2+V_4(s,0,0,0),
$$

$$
\mathcal R=-\frac{3\mu}{4}|p_a|^2+\frac14|p_b|^2
+V_4(s,c,a,b)-V_4(s,0,0,0).
\tag{32b}
$$

On a compact positive shear-energy band \(E_-\le H_s\le E_+\), a sufficiently small neighborhood of the base endpoints has \(|\mathcal R|\le E_-/2\). Every zero-energy point in that neighborhood then satisfies

$$
|p_c|\ge\sqrt{\frac{E_-}{\mu}}>0.
\tag{32c}
$$

Under dilation this lower bound grows as \(R^2\); its normalized version is independent of \(R\). Hence this actual endpoint neighborhood is disjoint from sufficiently shrinking occupied tubes in the normalized \((c,p_c)\) directions. Matching to such a tube at a later time requires additional momentum transfer beyond the finite segment proved here.

In fact, the occupied manifold lies at \(p_r=0\) in the signed section, where (13) loses transversality and the positive root in (14) reaches its boundary. The present branch is separated from that boundary by a positive local normal-momentum bound. A common signed configuration equation can organize later comparisons, but the occupied point is not in this transverse root chart. No reinjection into an occupied tube, repeated itinerary, or quantum estimate near that glancing boundary follows from the finite map alone.

## Conditional next-section identity

There is one further exact restriction on any later finite homogeneous section map, should such a map be established. Restrict to the invariant two-coordinate sector at a signed \(c\)-zero section, with \(x>0\), and put

$$
\eta_x=\frac{p_x}{x^2}.
$$

Here \(\lambda=p_x\,dx\), \(D=xp_x\), and hence

$$
\beta=-\frac{x^3}{3}\,d\eta_x.
\tag{33}
$$

Any actual homogeneous finite map between two such zero-energy sections, remaining on the positive \(x\) side and with the same coordinate convention, has the form

$$
x_f=A(\eta_x)x_i,\qquad
\eta_{x,f}=f(\eta_x),\qquad A(\eta_x)>0.
$$

Applying (23) gives the exact identity

$$
\boxed{A(\eta_x)^3f'(\eta_x)=1.}
\tag{34}
$$

In particular, its reduced direction map is strictly increasing wherever this finite branch exists. Its action is again \((D_f-D_i)/3\). Equation (34) constrains a subsequent map; it does not prove that a subsequent crossing occurs.
