# Spectator planar hyperbolic block

Date: 2026-10-22. Batch: 075. Status: a smooth equivariant nonlinear block for the complete forty-five-coordinate scalar Hamiltonian near its compact planar equilibrium orbit. The unit [ENTRY](../ENTRY.md) was reread fully. The accepted inputs are the [complete mass matrix and planar spectrum](spectator-planar-c-escape.md) and the [actual coupled attachment](spectator-planar-finite-flight.md). This note uses those results without rerunning a Hessian calculation, CAPD trajectory, spectrum script, or previous certificate. No numerical radius is computed.

There are smooth invariant scalar functions \(f_s,f_u\) in a sufficiently small full projective neighborhood, with the exact inequalities

$$
\boxed{
-11f_s\le V_{\log\rho}f_s\le-\delta_*f_s,\qquad
f_u\le V_{\log\rho}f_u\le5f_u,\qquad
\delta_*=\frac{15-\sqrt{105}}{10}.
}
\tag{1}
$$

Their zero sets are the local center-unstable and center-stable manifolds, respectively. The construction retains every nonlinear term. In particular, arbitrary fixed small stable and unstable widths can be chosen independently once their product block lies in the coordinate neighborhood.

## Homogeneous projective flow

Use the actual scalar Hamiltonian

$$
H(q,p)=\frac12p^{\mathsf T}Gp+V_4(q),\qquad
G=\operatorname{diag}\left(I_5,-\mu I_7,-\frac{3\mu}{2}I_3,\frac12I_{30}\right),
\quad q=(s,c,a,b).
\tag{2}
$$

Here \(V_4\) is the full homogeneous quartic, including all reciprocal couplings. Put

$$
A=\sqrt{\frac2{3\mu}},\qquad
\rho=|c|,\qquad
X=\frac{Aq}{\rho},\qquad
P=\frac{A^2Gp}{\rho^2},\qquad
g(X,P)=\frac{\langle X_c,P_c\rangle}{A^2}.
\tag{3}
$$

The projective manifold is

$$
\mathcal P=\{(X,P):|X_c|=A\},\qquad \dim\mathcal P=89.
\tag{4}
$$

For \(\rho>0\), the variables \((\rho,X,P)\) give all ninety physical phase coordinates. No energy, charge, or momentum condition has been imposed. With \(d\sigma/dt=\rho/A\), direct differentiation and quartic homogeneity give

$$
\frac{dX}{d\sigma}=P-gX,\qquad
\frac{dP}{d\sigma}=-G\nabla V_4(X)-2gP,\qquad
\frac{d\log\rho}{d\sigma}=g.
\tag{5}
$$

The first equation is tangent to \(|X_c|=A\), because
\(\langle X_c,P_c-gX_c\rangle=0\). In a neighborhood where \(g>0\), let
\(\tau=\log(\rho/\rho_{\rm ref})\). The exact projective vector field is

$$
V_{\log\rho}=\frac1g
\left(P-gX,\ -G\nabla V_4(X)-2gP\right).
\tag{6}
$$

The relation to physical time is

$$
\frac{d\tau}{dt}=\frac{\rho}{A}g,\qquad
\dot\rho=\frac{\rho^2}{A}g.
\tag{7}
$$

The physical symmetry group \(K=SO(3)\times SO(6)\) acts canonically and preserves \(G,V_4,\rho\). Thus (5)–(6) are equivariant and \(g\) is invariant.

## Compact normally hyperbolic orbit

Let \(e_c\) be the accepted trace-unit planar cubic. The equilibrium orbit in \(\mathcal P\) is

$$
\mathcal N=\{(AR e_c,AR e_c):R\in SO(3)/D_3\}.
\tag{8}
$$

It is a compact embedded three-manifold without boundary. The \(SO(6)\) factor fixes it. At every point of \(\mathcal N\), \(g=1\), so the time change in (6) does not change the linearization there.

The homogeneous scale direction removes exactly the radial clock root \(+1\) from the accepted ninety-dimensional rescaled spectrum. One way to see the quotient explicitly is to differentiate

$$
(Q,\Pi)\longmapsto
\left(\frac{AQ}{|Q_c|},\frac{A^2\Pi}{|Q_c|^2}\right).
\tag{9}
$$

At a planar equilibrium its kernel is the line spanned by \((Q_*,2\Pi_*)\), the radial \(+1\) eigenvector. The derivative intertwines the linearized projective field with the quotient by that line. All other directions remain, including the stable radial direction.

The coincidence with the clock eigenline is a statement at the limiting ray. Away from it, homogeneous amplitude normalization is distinct from quotienting the Hamiltonian time direction on an energy level; no such symplectic reduction is performed here.

Consequently the invariant splitting over \(\mathcal N\) is

$$
T\mathcal P|_{\mathcal N}
=T\mathcal N\oplus E^s\oplus E^u,\qquad
\operatorname{rank}E^s=83,\quad \operatorname{rank}E^u=3.
\tag{10}
$$

The center linearization is zero. The unstable eigenvalues are \(2,1,1\); every stable real part lies in
\([-5,-\delta_*]\). The normal linearizations are semisimple, as supplied by the accepted spectrum. These smooth bundles are \(K\)-equivariant.

The orbit is normally hyperbolic of every finite differentiability order: its tangent flow is the identity, whereas its normal stable and unstable rates are bounded away from zero uniformly on the compact orbit. The smooth normally hyperbolic invariant-manifold theorem therefore gives \(C^\infty\), locally invariant manifolds

$$
W^{cs}_{\rm loc}(\mathcal N),\qquad
W^{cu}_{\rm loc}(\mathcal N),
\tag{11}
$$

of dimensions \(86\) and \(6\), tangent respectively to \(T\mathcal N\oplus E^s\) and \(T\mathcal N\oplus E^u\). Their local intersection is \(\mathcal N\). They can equivalently be described by the uniform stable and unstable fiber constructions over \(\mathcal N\), so their local germs are \(K\)-invariant. The uniform normal gap and compactness allow one common neighborhood for the whole orbit.

## Simultaneous smooth straightening

In the bundle formulas below, \(s,u\) denote the \(83\)-dimensional stable and \(3\)-dimensional unstable variables. This \(s\) is distinct from the physical five-dimensional shear coordinate in (2), and \(u\) is not a remaining-time variable.

Choose an equivariant tubular coordinate map from a neighborhood of the zero section of \(E^s\oplus E^u\) to \(\mathcal P\), whose derivative realizes (10). In these preliminary coordinates, the two manifolds are smooth bundle graphs

$$
W^{cs}:\ u=h_{cs}(\theta,s),\qquad
W^{cu}:\ s=h_{cu}(\theta,u),\qquad \theta\in\mathcal N,
\tag{12}
$$

with \(h_{cs}(\theta,0)=h_{cu}(\theta,0)=0\) and vanishing first fiber derivatives at the zero section. The graph maps are equivariant. In each fiber apply the map

$$
(\theta,s,u)\longmapsto
\bigl(\theta,\ s+h_{cu}(\theta,u),\
u+h_{cs}(\theta,s)\bigr),
\tag{13}
$$

followed by the preliminary tubular map. Its derivative at the zero section is the identity. Compactness gives a uniform smaller neighborhood on which it is a diffeomorphism. In the resulting coordinates,

$$
\boxed{W^{cs}=\{u=0\},\qquad W^{cu}=\{s=0\}.}
\tag{14}
$$

This is a smooth equivariant straightening on the full \(89\)-dimensional projective chart, not a canonical coordinate claim. The bundles need not be trivial. The notation \(\theta,s,u\) refers to bundle coordinates over the whole compact orbit; no global orientation chart with an artificial boundary is introduced.

Choose metric-compatible invariant connections on the two bundles. Write their covariant fiber derivatives along the pulled-back vector field as \(F_s,F_u\). Invariance of the two axes gives the exact identities

$$
F_s(\theta,0,u)=0,\qquad F_u(\theta,s,0)=0.
$$

The fiberwise Hadamard formula consequently yields smooth endomorphisms

$$
\boxed{
\nabla_\tau s=A_s(\theta,s,u)s,\qquad
\nabla_\tau u=A_u(\theta,s,u)u,
}
\tag{15}
$$

for example
\(A_s=\int_0^1D_sF_s(\theta,rs,u)\,dr\). At the zero section these are the accepted normal linearizations \(L_s(\theta),L_u(\theta)\). All higher couplings remain in \(A_s,A_u\). The base component satisfies
\(F_\theta=O((|s|+|u|)^2)\), because its constant and linear normal terms vanish at the equilibrium orbit. Only its smoothness is needed for the estimates below.

## Invariant Lyapunov metric

The metric can be chosen to give the specific constants in (1). Start with a positive \(K\)-invariant fiber metric \(h_0\), obtained by compact-group averaging, and extend it Hermitianly to the complexified bundles. Let \(\Pi_\lambda^s\) be the spectral projectors of the semisimple stable linearization. Define the real positive metric

$$
h_s(v,w)=\operatorname{Re}
\sum_{\lambda\in\operatorname{spec}L_s}
h_0(\Pi_\lambda^sv,\Pi_\lambda^sw).
\tag{16}
$$

Conjugate eigenvalues are both included. This construction is smooth and equivariant because the projectors intertwine the group action. It makes distinct complex eigenspaces orthogonal and gives, for real \(s\),

$$
-10\,h_s(s,s)
\le 2h_s(s,L_ss)
\le-2\delta_*\,h_s(s,s).
\tag{17}
$$

For the unstable bundle use the analogous sum over its real eigenvalues \(1,2\). Then

$$
2\,h_u(u,u)
\le2h_u(u,L_uu)
\le4\,h_u(u,u).
\tag{18}
$$

Thus these are invariant Lyapunov metrics with both upper and lower linear bounds. Metric-compatible \(K\)-invariant connections used in (15) exist: start with compatible connections and average them over the compact group. Compatibility means that differentiating the squared norm introduces no additional unaccounted base-derivative term.

Set

$$
f_s=h_s(s,s),\qquad f_u=h_u(u,u).
\tag{19}
$$

These are smooth nonnegative \(K\)-invariant functions on the full projective neighborhood. Smoothness of (15) and compactness of \(\mathcal N\) give a radius \(\eta_0>0\) such that throughout

$$
\mathcal U_{\eta_0}
=\{\theta\in\mathcal N,\ f_s\le\eta_0^2,\ f_u\le\eta_0^2\}
\tag{20}
$$

the chart is defined, \(1/2<g<3/2\), and

$$
\|A_s-L_s\|_{h_s}\le\delta_*/2,\qquad
\|A_u-L_u\|_{h_u}\le1/2.
\tag{21}
$$

Since \(0<\delta_*<1\), (15)–(21) imply

$$
\begin{aligned}
V_{\log\rho}f_s
&=2h_s(s,A_ss)
\in[-(10+\delta_*)f_s,\,-\delta_*f_s]
\subset[-11f_s,\,-\delta_*f_s],\\
V_{\log\rho}f_u
&=2h_u(u,A_uu)\in[f_u,\,5f_u].
\end{aligned}
\tag{22}
$$

This proves (1) for the full nonlinear field. It uses neither a truncation of the vector field nor a comparison along only the reference orbit.

## Fixed width and signed face

For any fixed \(0<a,b\le\eta_0\), define the closed fiber block

$$
\mathcal B_{a,b}
=\{\theta\in\mathcal N,\ f_s\le a^2,\ f_u\le b^2\}.
\tag{23}
$$

At its stable side \(f_s=a^2\), the forward projective field points strictly inward, with
\(-11a^2\le V_{\log\rho}f_s\le-\delta_*a^2\). At its unstable side \(f_u=b^2\), it points strictly outward, with
\(b^2\le V_{\log\rho}f_u\le5b^2\). Both statements hold at a corner. The full compact orbit contributes no orientation side.

There is no condition \(b\ll a\), or \(a\ll b\). The exact factors in (15) remove additive forcing from the opposite bundle, so the relative widths do not enter the sign estimate. The only requirement is that the product block remain inside the fixed coordinate neighborhood.

Fixed anisotropy within a fiber is also possible. Positive weights, equal on conjugate eigenvalue pairs, may be inserted in the sums (16) and its unstable counterpart. The linear bounds (17)–(18) persist. After those weights are fixed, shrink \(\eta_0\) if necessary to recover (21). This permits invariant ellipsoidal fibers; it does not claim a uniform radius as metric weights tend to zero or infinity, or separate sign control for every individual coordinate face of an arbitrary rectangular box.

The block widths and functions are independent of \(\rho\), because (5) is homogeneous. Their lifts to physical phase space are invariant under
\((q,p)\mapsto(\lambda q,\lambda^2p)\). In physical time, a projective scalar \(f\) obeys the exact conversion

$$
X_Hf=\frac{\rho}{A}g\,V_{\log\rho}f.
\tag{24}
$$

The factor is strictly positive on this neighborhood. The signs of the two sides therefore agree in physical and logarithmic-radius time.

The radius \(\eta_0\) is an existence radius from smoothness and compactness, with no computed numerical lower bound. In particular, this note does not certify that the previously recorded finite cap at \(t_*=54.1323\) already lies in (20). The actual attached tail converges to \(\mathcal N\), so it enters this neighborhood at some sufficiently late radius. There it lies on \(u=0\). Points with \(u\ne0\) have an expanding unstable norm while they stay in the block; their later motion after an unstable-side exit is not classified here.

## Exact energy and moment identity

Define normalized energy and moments on \(\mathcal P\) by

$$
\mathcal E(X,P)=\frac12P^{\mathsf T}G^{-1}P+V_4(X),
\qquad
\mathcal J_\xi(X,P)=(G^{-1}P)\cdot(\xi X),
\quad \xi\in\mathfrak{so}(3)\oplus\mathfrak{so}(6).
\tag{25}
$$

The physical conserved quantities are exactly

$$
H=\left(\frac{\rho}{A}\right)^4\mathcal E,\qquad
J_\xi=\left(\frac{\rho}{A}\right)^3\mathcal J_\xi.
\tag{26}
$$

Consequently the full projective identities are

$$
\boxed{
V_{\log\rho}\mathcal E=-4\mathcal E,\qquad
V_{\log\rho}\mathcal J_\xi=-3\mathcal J_\xi.
}
\tag{27}
$$

In the intermediate \(\sigma\) time the right sides are instead \(-4g\mathcal E\) and \(-3g\mathcal J_\xi\). These identities survive the smooth straightening by pullback. They show that \(\mathcal E=\mathcal J=0\) is exactly invariant. Nonzero normalized levels are not constant; the conserved values are the weighted quantities (26).

Because (22) holds on the full neighborhood, its side inequalities also hold on the zero-energy, zero-moment subset. No regular-level or smooth-quotient assumption is needed for that restriction. The separate analysis of the moment constraints and their singular strata remains necessary for a reduction.

This construction supplies smooth invariant scalar geometry and signed faces for the actual nonlinear scalar flow with all forty-five coordinates and momenta. It does not make the straightening canonical, prove a nonlinear quantum propagation estimate, or impose a quantum boundary condition at infinity.
