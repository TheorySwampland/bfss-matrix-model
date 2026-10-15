# Finite-time quantum return

Date: 2026-10-16. Batch: 052. Status: construction of the quantum Poincaré operator, its full-fiber flux normalization, and a finite physical tube along any of the compact return segments specified below. A fixed collar comparison attaches it to the same batch-051 source construction without worsening its $O(h^{3/8})$ bulk error. The result concerns a finite returning corridor, not radiation to infinity or a return to the breathing-core incoming port. The deduction awaits independent review. The unit [ENTRY](../ENTRY.md) was read in full.

The entry is the actual selected tube of [target-height compact core response](target-height-compact-core-response.md), in its common exact $U_4U_5$ chart. The exact global central dynamics and the return theorem are in [global central return](central-branch-global-return.md). The smooth constrained phase slice, complete 32-mode cocycle, and global parity decomposition are supplied by [full transverse central return](full-transverse-central-return.md). No trajectory integration is repeated here.

## Compact return segment

In the exact central subsystem,

$$
H=\frac{p_x^2}{12}+\frac{p_d^2}{8}+3x^4+12x^2d^2,
\qquad \ddot d=-6x^2d.
\tag{1}
$$

Choose a point of the selected outgoing cylinder on the fixed small section $r=\delta$. Its local outward velocity is bounded below by $c\delta^2$. Thus it reaches $r=2\delta$ in a finite time, uniformly on the compact initial phase circle, if $\delta$ was chosen inside the established outward cone.

Every branch is nonaxial. The exact turnaround theorem supplies future crossings of $d=0$ after this local exit. At each such crossing,

$$
p_d\ne0.
\tag{2}
$$

Indeed $d=p_d=0$ at one time would, by uniqueness for (1), imply $d\equiv0$, contradicting the outgoing normal displacement. Select one post-exit crossing for a given initial phase. The implicit-function theorem then gives a smooth local hitting time and a canonical hitting map between energy sections on a neighboring phase arc. Shrink the arc so that its hitting time is bounded, its whole path lies in a fixed compact phase neighborhood, and $|p_d|\ge c_*>0$ at its returned section.

A finite collection of these arcs covers the initial phase circle. Its members may use different future crossings. This gives finitely many genuine local return maps; it does not claim a globally smooth first-crossing time or that all phases reach $|d|=1$. The observed large excursion in the saved continuation remains an illustrative, uncertified numerical branch.

All constants below may depend on this finite collection and on $\delta$, but are independent of $h$. Each segment has finite semiclassical time $T\le T_*$ and physical time $O(\varepsilon)$, where

$$
\varepsilon=h^{1/3},\qquad T_h=\varepsilon^{-4}(P_h-1).
\tag{3}
$$

## Regularity through the turn

The Hamilton vector field has no critical point on a positive principal energy surface. In the unreduced polynomial Hamiltonian this follows from the positive kinetic energy and Euler's identity for the quartic potential. The constrained phase slice remains smooth along the central segment as well. Since $(x,\dot x)$ never vanishes simultaneously, either the positions or momenta contain the irreducible principal $\mathfrak{su}(2)$ triple. Configuration gauge degeneration at $x=0$ therefore does not imply degeneration of the phase-space Gauss reduction.

The companion proves the stronger joint statement: the $SU(3)\times SO(9)$ phase stabilizer is the same $SO(4)$, up to finite factors, throughout a nonaxial central trajectory. Its constrained symplectic slice has dimension 68; the central four-dimensional subsystem leaves 64 normal symplectic dimensions. The $SO(4)$ covariance and the full quantum representation fiber are retained. A finite cover by phase-space gauge charts consequently supplies a smooth actual 32-mode normal bundle throughout the segment.

A turn of signed $d$ only invalidates the use of $d$ as a propagation coordinate at that point. If $p_d=0$ and $x\ne0$, then $\ddot d=-6x^2d\ne0$, so this particular coordinate turn is simple. If $x=0$ at the turn, uniqueness gives $\dot x\ne0$ and the leading expansion is instead

$$
d(t_*+s)=d_* -\tfrac12d_*\dot x_*^2s^4+O(s^5).
\tag{4}
$$

Thus an Airy model is not justified from $p_d=0$ alone. Even a simple $d$ turn need not be a caustic of the full central Lagrangian: its configuration Jacobian also contains the orbit-label Jacobi field. Neither this Jacobian nor a numerical Maslov index is assumed here.

The construction uses flow time and phase-space canonical charts. The graph of the Hamiltonian flow remains a smooth canonical graph through either kind of coordinate turn. A finite collection of mixed position-momentum phase charts handles configuration caustics. Their Maslov transition factors are retained by the continuous Fourier-integral/metaplectic lift.

## Quantum Poincaré operator

Let $\Sigma_+$ be an initial section patch and $\Sigma_R$ its selected returned patch, each oriented by the forward Hamilton field. Work at real original-energy offset $x$, so the principal spectral parameter is $1+\varepsilon^4x$. On the compact segment the physical operator has scalar real principal symbol and a smooth Hermitian full-fiber subprincipal symbol. Its ordinary-representation connection is part of that matrix symbol.

Near every point, a real-principal-type canonical chart reduces the characteristic surface to $\sigma=0$ with a nonvanishing scalar velocity. Quantizing the chart gives a local Poisson operator. Its leading matrix amplitude solves the full covariant equation

$$
i\frac{d\Gamma}{dt}=F_{\mathrm{full}}(\gamma(t))\Gamma,
\qquad \Gamma(0)=I.
\tag{5}
$$

Here the scalar half-density transport is separated and $F_{\mathrm{full}}$ includes Clifford and representation-connection terms. Since it is Hermitian, $\Gamma$ is unitary. Neither a fermion eigenvector nor a scalar replacement of its holonomy is used. Composing finitely many local Poisson constructions gives the section-to-section Fourier integral operator $\mathcal M_h(x)$ quantizing the actual hitting map.

The flux-normalized Poisson operators $K_+$ and $K_R$ satisfy, microlocally,

$$
K_j^*\frac{i}{h}[P_h,\chi_j]_+K_j=I,
\qquad j\in\{+,R\},
\tag{6}
$$

up to the chosen symbolic precision. Here the commutator is restricted to the oriented entrance edge of a flow box. For the exact microlocal operators the error is $O(h^\infty)$. The real-energy return map consequently satisfies

$$
\mathcal M_h(x)^*\mathcal M_h(x)=I+O(h^\infty)
\tag{7}
$$

on the initial patch. Equation (7) means preservation of the complete quantum flux, not an identity on a selected Clifford eigenspace.

For completeness, the mechanism is Green's identity on a flow tube. For two microlocal solutions, the difference of the two endpoint forms in (6) is the pairing of their operator residuals with the intervening solution. It vanishes to the prescribed precision. Positive scalar transversality permits normalization of the entrance form to the identity, and transport then gives the same return form. This argument also applies to the matrix amplitudes because the physical operator is self-adjoint. The standard microlocal flux construction and its invariance are described in [Sjöstrand–Zworski, Quantum Monodromy Revisited](https://math.berkeley.edu/~zworski/qmr.pdf); the present use is between two sections and does not require a closed orbit.

The $h$-dependent squeezing of the boundary datum does not change this construction. The phase and amplitudes are built as operators on fixed compact phase patches, and their remainder estimates are $L^2$ operator estimates. They are not obtained by differentiating the squeezed boundary profile in an unscaled norm. In particular the full canonical phase is retained rather than replaced by a quadratic phase over the whole excursion.

## Packet and complete quadratic trace

At a fixed $\delta$, the selected packet has even normal moments $O(\sqrt h)$ and odd normal moments $O(\varepsilon)$, including momenta. Its angular-action fluctuation is $O(\varepsilon^2)$, with a harmless additional $O(h)$ term. All constants depending on fixed powers of $\delta$ are absorbed here.

The global involution in the companion preserves 22 even and ten odd normal modes. The finite-time classical normal cocycle is a bounded symplectic map in each block. Consequently the exact quadratic propagation preserves the stated moment sizes; its leading transverse quantum factor is the continuous metaplectic lift of the complete 64-dimensional normal symplectic map. The full matrix factor is (5). Together with the central action, scalar section half-density, and inherited Maslov line, these determine the leading return amplitude.

There is a useful actual gain over an unrestricted squeezed packet. Scalar cubic terms contain an even normal fluctuation. On this family their largest quantum interaction is

$$
\frac{\varepsilon^2\sqrt h}{h}=h^{1/6},
\tag{8}
$$

while the largest pure-odd quartic interaction is $\varepsilon^4/h=\varepsilon$. The finite-fiber fluctuation contributes at most $O(\varepsilon)$ after division by $h$. A single finite-time Duhamel comparison against the exact physical propagator therefore gives an $O(h^{1/6})$ norm error for the full quadratic/metaplectic and central-matrix leading amplitude, in the fixed moment class. It uses only the moments of that quadratic approximation and the unitarity of the exact propagator. It does not assume nonlinear Schwartz preservation.

For a generic squeezed packet an allowed pure-odd cubic would instead have size $\varepsilon^3/h=1$. The global scalar parity excludes that term in this construction. The operator-level Poisson FIO remains the tool used for the smaller stationary defect below; equation (8) is a leading-amplitude description, not its residual estimate.

Higher fixed moments of the actual propagated packet also remain localized along the finite classical image. One can prove this directly with finite-time Egorov and Taylor expansion: an odd coordinate pulls back to a function whose linear part is odd, while an even normal coordinate has a linear even part and an odd contribution of degree at least two. The latter is $O(\varepsilon^2)=o(\sqrt h)$. The finite moment and cutoff orders required by the source construction are therefore admissible on the whole compact segment. No long-time or iterated-return stability estimate follows from this argument.

## Finite physical residual and current

For the physical extension it suffices to fix one finite symbolic budget. Retain the phase and full subprincipal transport and solve the finite additional amplitude equations so that the Poisson residual on every fixed flow box is $O(h^3)$ as an $L^2$ operator from its flux datum. Matching between the finitely many charts and normalizing the endpoint form are performed to that same precision. Smoothness on the compact segment supplies all required finite derivatives; no expanding time or shrinking characteristic velocity is present.

For normalized section amplitude $a_h$, the original-energy unit-flux wave is $\sqrt\varepsilon K a_h$. On a fixed compact segment this gives

$$
\|W_{\mathrm{glob},h}\|\le C\sqrt\varepsilon,
\qquad
\|(T_h-x)W_{\mathrm{glob},h}\|_{\mathrm{interior}}
\le Ch^3\varepsilon^{-7/2}=Ch^{11/6}.
\tag{9}
$$

The factors in the second estimate are the $h^3$ Poisson remainder, $\varepsilon^{-4}$ for original energy, and $\sqrt\varepsilon$ for physical flux. A finite $O(h^2)$ Poisson residual would already be sufficient here, but (9) fixes a single convenient budget.

Use smooth flow-box endpoint cutoffs. Since $[P_h,\chi]=O(h)$ on the fixed compact microlocal set, the complete original-energy current at either endpoint obeys

$$
\|J_h\|
\le C\varepsilon^{-4}h\sqrt\varepsilon
=C\varepsilon^{-1/2}.
\tag{10}
$$

This is the full commutator, including the fixed representation, subprincipal matrix, chart transitions, and its finite symbolic corrections. A configuration-space normal-velocity formula is not substituted at a caustic. All maps can be chosen equivariantly, or the exact commuting compact-group projectors can be applied to the resulting physical vectors. The actual denominator-cleared finite selections commute with the physical operator and are uniformly bounded on this fixed compact phase neighborhood; their finite graph factors are covered by the same finite cutoff budget.

## Fixed collar attachment

The old batch-051 outer wave has an actual local original-energy residual $O(h^{3/8})$ near its fixed $\delta$ section. Therefore merely matching its boundary value to a new homogeneous Poisson wave does not justify preserving its old current to an error smaller than $h^{2/3}$. An $O(h^{3/8})$ current discrepancy cannot be paired against the crude $h^{-2/3}$ resolvent bound.

Instead, extend or replace the old wave on a fixed overlap collar and retain its resulting residual in the original source identity. In a symmetric local factorization write

$$
P_h-1-\varepsilon^4x=Q_h^*(hD_s-A_h)Q_h+R_h,
\qquad A_h=A_h^*.
\tag{11}
$$

Here $Q_h$ and its inverse are uniformly bounded on the fixed collar, with constants allowed to depend on $\delta$. Choose the new Poisson datum equal to the old flux datum at the initial edge. Extend $A_h$ by a bounded self-adjoint compact symbol only for the $L^2$ comparison. Duhamel then gives, for the two flux variables,

$$
\sup_s\|u_{\mathrm{new}}-u_{\mathrm{old}}\|
\le C h^{-1}\varepsilon^4
\left(\|e_{\mathrm{old}}\|+\|e_{\mathrm{new}}\|
+\|e_{\mathrm{factor}}\|\right)
=C\varepsilon\left(\cdots\right).
\tag{12}
$$

All norms on the right are original-energy collar norms. No moment preservation for this auxiliary exact evolution is used. Multiplication by a switching cutoff produces a physical commutator factor $\varepsilon^{-4}h=\varepsilon^{-1}$, which cancels the $\varepsilon$ in (12). The complete switching error is consequently bounded by

$$
\|e_{\mathrm{switch}}\|
\le C\left(\|e_{\mathrm{old}}\|+\|e_{\mathrm{new}}\|
+\|e_{\mathrm{factor}}\|\right).
\tag{13}
$$

Finite radial pseudodifferential parametrices and their cutoff commutators satisfy the same estimate. Their remainders are put in $e_{\mathrm{factor}}$ at the fixed $O(h^3)$ symbolic budget. Thus attachment preserves the existing $O(h^{3/8})$ total bulk error.

For the full phase family, take a finite smooth partition of unity on the initial section subordinate to the return patches. Localize the actual boundary datum and solve the corresponding Poisson problems. Do not multiply the entire old stationary wave by a fixed phase cutoff and discard the resulting derivative term. The section trace and complete entrance-current map are linear, so the entrance data and currents of this finite decomposition sum to the original ones at the chosen matching precision. Perform (12)--(13) on the fixed collar before propagating each piece. Returned pieces may overlap; their finite sum remains an actual physical domain vector, with the sum of their complete currents as its terminal current. No positivity claim based on disjoint returned supports is needed.

## Same source and incoming-port separation

Write the batch-051 exact identity as

$$
(T_h-x)U_h=G_h+J_{\delta,h}+e_h,
\qquad \|e_h\|=O(h^{3/8}),\qquad \|U_h\|\le C.
\tag{14}
$$

The attachment above changes the wave only outside the shrinking source core. It yields

$$
(T_h-x)\widetilde U_h
=G_h+J_{R,h}+\widetilde e_h,
\qquad
\|\widetilde e_h\|=O(h^{3/8}),\quad
\|\widetilde U_h-U_h\|=O(\sqrt\varepsilon),
\tag{15}
$$

with the same $G_h$ and $\|J_{R,h}\|\le C\varepsilon^{-1/2}$. The compact source and its centered graph are not redefined. Equation (15), together with the original source sign, is the interface for the correlated resolvent inequality. Direct transfer of the old signed resolvent pairing by an unproved current identification is not used.

There is also exact phase-space separation from the breathing-core port along these fixed segments. Neither $(x,p_x)$ nor $(d,p_d)$ vanishes simultaneously. The combined matrix of positions and momenta has rank five throughout each central segment, whereas the breathing-core group orbit has rank three. Compactness of the chosen finite paths and of the symmetry groups gives a positive distance between their group translates and the core orbit. In particular the extension has negligible pairing with the shrinking-core source, at any fixed required microlocal order; the source sign in (15) is unchanged.

At a returned section $d=0$, condition (2) remains uniformly separated from zero on its chosen compact phase arc. Hence the exact microlocal return operator, cut off to that arc, has canonical relation disjoint from the shrinking breathing-core incoming extractor. Their composition is $O(h^\infty)$; at any prescribed finite precision this follows from a finite pseudolocality estimate. The finite Poisson approximation used in (15) keeps its stated residual and matching error explicitly, rather than silently replacing those errors by $O(h^\infty)$.

This is a statement about the propagated selected packet and its return operator. It does not assert that the complete forced resolvent has zero incoming-core component. Later excursions, interference, or transverse channel conversion can contribute to that resolvent. The returned flux at $d=0$, $p_d\ne0$ is also not an on-shell breakup flux, a breathing-core reflection coefficient, or a real-axis spectral width.
