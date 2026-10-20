# Spectator open occupied region

Date: 2026-10-20. Batch: 062. Status: a new analytic extension of the accepted full perpendicular certificate to an invariant open occupied symplectic region, with independent factor energies and spin angular momentum; new results await independent review. The unit [ENTRY](../ENTRY.md) was read fully. Inputs are the accepted [full polarization certificate](spectator-full-polarization-neighborhood.md), [actual fixed-parameter geometry](spectator-general-polarization-geometry.md), and [occupied Jacobi transport](spectator-full-polarization-quantum-tube.md#occupied-jacobi-transport). No old coefficient calculation, certificate validation, or diagnostic is rerun.

## Result

Keep the actual canonical variables

$$
w=\sqrt{\frac2{3\mu}}\,a,\qquad
k=\frac{12\mu^2}{25},\qquad
p_s=\dot s,\qquad p_w=-\dot w.
\tag{1}
$$

The exact occupied manifold

$$
\Sigma_0=\{b=c=p_b=p_c=0\}
\cong T^*(\mathbb R_s^5\times\mathbb R_w^3)
\tag{2}
$$

is invariant and symplectic, of phase dimension sixteen. Its Hamiltonian is

$$
p_0=H_s-H_a,\qquad
H_s=\frac12|p_s|^2+\frac\kappa4|s|^4,\qquad
H_a=\frac12|p_w|^2+\frac k4|w|^4.
\tag{3}
$$

Fix an energy band \(0<E_-<E_+\). The following strict inequalities define an invariant open subset \(\mathscr U\subset\Sigma_0\):

$$
\boxed{
\begin{gathered}
E_-<H_s<E_+,\qquad
0\le e_s<10^{-7},\qquad d_*(P)<10^{-7},\\
\left|\eta\right|<10^{-6},\qquad
\eta=\frac{H_a}{H_s}-1,\qquad
0\le\lambda_a<5\cdot10^{-4}.
\end{gathered}}
\tag{4}
$$

The invariant definitions, including the circular and radial loci, are given below. The spin-one plane is unrestricted. No relation between its angular momentum and the shear charge is imposed off the original core.

In the normalized time

$$
\tau=\Omega(H_s)t,\qquad
\Omega(H_s)=\sqrt\kappa
\left(\frac{4H_s}{3\kappa}\right)^{1/4},
\tag{5}
$$

the complete perpendicular phase space in each spatial copy has a smooth invariant symplectic splitting

$$
\mathbb R^{10}=E^s\oplus E^0\oplus E^u,
\qquad
(\dim E^s,\dim E^0,\dim E^u)=(3,4,3),
\tag{6}
$$

with the same accepted rates

$$
a_+=\frac{1201}{240000},\qquad
a_0=\frac{1199}{240000}.
\tag{7}
$$

Forward contraction on \(E^s\), backward contraction on \(E^u\), and the two-sided \(e^{a_0|\tau|}\) envelope on \(E^0\) hold uniformly over (4). Physical rates multiply these by \(\Omega(H_s)\). The six spatial copies give eighteen selected hyperbolic pairs. Smoothness holds on the actual open occupied region, including the circular-shear and radial-spin loci; it does not use singular action-angle coordinates there.

Every equal-energy, zero-charge core in the accepted fixed-polarization rectangle belongs to this region, provided its \(H_s\) lies in the band. The same is true of every energy dilation that remains in that band. Neither the zero-charge condition nor the characteristic condition \(p_0=0\) is imposed on all of \(\mathscr U\).

## Invariant parameter

The shear velocity angular-momentum magnitude is

$$
\ell_s^2=|s|^2|p_s|^2-(s\cdot p_s)^2,\qquad
\lambda_s=
\frac{\ell_s}{(4H_s/3)^{3/4}\kappa^{-1/4}}.
\tag{8}
$$

In (4), \(\ell_s>0\). Thus the oriented representation plane

$$
P=\operatorname{span}(s,p_s)
\tag{9}
$$

is a smooth conserved map into the oriented Grassmannian. The plane is equivalently expressed using the trace-orthonormal matrix coordinates of the accepted certificate.

Define \(e_s^2\) by

$$
\lambda_s^2=
\frac{3\sqrt3(1-e_s^2)}{(3+e_s^2)^{3/2}}.
\tag{10}
$$

The right side has nonzero derivative with respect to \(e_s^2\) at zero, so \(e_s^2\) is a smooth conserved function near the circular locus. The first shape inequality in (4) means the smooth inequality \(e_s^2<10^{-14}\); smoothness of \(e_s\) itself at zero is not needed.

Similarly,

$$
\ell_a^2=|w|^2|p_w|^2-(w\cdot p_w)^2,\qquad
\lambda_a^2=
\frac{\ell_a^2}{(4H_a/3)^{3/2}k^{-1/2}}
\tag{11}
$$

is smooth through the radial locus \(\ell_a=0\). The sign \(p_w=-\dot w\) does not change this squared magnitude.

Let

$$
E_0=\frac{\operatorname{diag}(1,1,-2)}{\sqrt6},
\qquad
E_{2c}=\frac{\operatorname{diag}(1,-1,0)}{\sqrt2}.
$$

The physical rotation invariant polarization distance used in (4) is

$$
\begin{aligned}
d_*(P)=\inf\bigl\{&
\|E-RE_0R^{\mathsf T}\|_{\rm F}
+\|F-RE_{2c}R^{\mathsf T}\|_{\rm F}:\\
&R\in\mathrm{SO}(3),\
(E,F)\text{ an oriented trace-orthonormal frame of }P
\bigr\}.
\end{aligned}
\tag{12}
$$

Its infimum is attained. It is continuous, conserved, and invariant under physical rotations. Consequently \(d_*<10^{-7}\) is open, and at every point a local smooth plane frame realizes a strict certificate bound of the same size. No claim that \(d_*\) is globally smooth is required.

Smooth invariant cutoffs can be constructed directly from the constants of central motion. On the Grassmannian, choose smooth local functions supported in the open set (12), combine them by a finite partition on the desired compact polarization subset, and average over physical rotations. The resulting function is both smooth and physically invariant. Composing it with the conserved plane map (9), and multiplying by smooth functions of \(H_s,H_a,e_s^2,\lambda_a^2\), gives a smooth cutoff conserved by the occupied flow. A smaller polarization neighborhood may alternatively use squared tubular distance to the compact Cartan orbit, where that distance is smooth. This avoids treating a nonsmooth infimum as a smooth symbol.

All quantities defining (4) are conserved, and the energy band bounds the occupied position and momentum variables. Thus compact invariant subsets can be chosen inside \(\mathscr U\). No radial or circular phase is artificially retained after its cycle collapses.

## Independent-energy coefficient

Normalize time by the shear energy as in (5). Use

$$
\omega^2=\frac{6\mu}{5\sqrt\kappa},\qquad
\nu=\alpha\omega,\qquad
\alpha=\operatorname{AGM}(1,1/\sqrt2)
\tag{13}
$$

from the accepted certificate. Its regular squared-radius lemma gives, for the spin-one angular momentum normalized at its own energy,

$$
\left\|
\mathcal R_{\lambda_a}
-\operatorname{cn}^2(\,\cdot\,/\alpha\mid1/2)
\right\|_\infty
\le2\lambda_a^2,\qquad
|\nu_{\lambda_a}-\nu|\le\lambda_a^2.
\tag{14}
$$

These bounds apply for \(\lambda_a\le1/100\), hence throughout (4). The phase convention in (14) is the fixed-period \(\psi\) convention of the accepted full certificate.

Quartic scaling makes the independent-energy spin contribution and phase speed exactly

$$
-\omega^2(1+\eta)^{1/2}\mathcal R_{\lambda_a}(\psi)I_5,
\qquad
\psi'=(1+\eta)^{1/4}\nu_{\lambda_a}.
\tag{15}
$$

Thus the stiffness amplitude and phase speed receive different energy factors. This is an exact periodic-profile comparison, with no secular replacement of the actual phase by a reference phase.

For \(|\eta|\le1/2\),

$$
|\sqrt{1+\eta}-1|\le|\eta|,\qquad
\sqrt{1+\eta}<\frac54,\qquad
|(1+\eta)^{1/4}-1|\le\frac12|\eta|,
\qquad
(1+\eta)^{1/4}<2.
\tag{16}
$$

Using the accepted \(\omega^2<0.65\) and \(\nu<1\), equations (14)–(16) give

$$
\|\Delta(\text{spin stiffness})\|
\le|\eta|+2\lambda_a^2,\qquad
|\psi'-\nu|\le|\eta|+2\lambda_a^2.
\tag{17}
$$

The shear turning-radius and angular-velocity bounds remain

$$
|R_s^2-1|\le2e_s,\qquad |\theta'-1|\le2e_s.
\tag{18}
$$

The accepted shear tensor estimate and the same orthogonal symplectic rotating frame consequently give the complete ten-dimensional generator bound

$$
\|A_{\rm new}-A_0\|
\le4e_s+5d_*+|\eta|+2\lambda_a^2.
\tag{19}
$$

The spin angular direction never enters the perpendicular stiffness, which depends on that factor only through its radius. Hence no alignment of its plane is used in (15)–(19).

## Retained Lyapunov margin

The accepted reference form satisfies

$$
\begin{gathered}
\operatorname{inertia}\mathcal Q=(3+,7-),\qquad
\|\mathcal Q\|<10000,\qquad
\|\partial_\theta\mathcal Q\|<128,\qquad
\|\partial_\psi\mathcal Q\|<11000,\\
(\partial_\theta+\nu\partial_\psi)\mathcal Q
+(A_0-\sigma I)^{\mathsf T}\mathcal Q
+\mathcal Q(A_0-\sigma I)
\ge\frac16I_{10},\qquad
\sigma=\frac1{200}.
\end{gathered}
\tag{20}
$$

Inserting (17)–(19), its total loss is bounded by

$$
\begin{aligned}
&128|\theta'-1|+11000|\psi'-\nu|
+20000\|A_{\rm new}-A_0\|\\
&\qquad\le
80256e_s+100000d_*+31000|\eta|+62000\lambda_a^2.
\end{aligned}
\tag{21}
$$

On the closed rectangle associated with (4), the last expression is at most

$$
0.0080256+0.01+0.031+0.0155
=0.0645256<\frac1{12}.
\tag{22}
$$

Therefore the exact flow on the larger occupied region obeys

$$
\boxed{
\frac{d\mathcal Q}{d\tau}
+(A_{\rm new}-\sigma I)^{\mathsf T}\mathcal Q
+\mathcal Q(A_{\rm new}-\sigma I)
\ge\frac1{12}I_{10}.
}
\tag{23}
$$

The reference lab stiffness and the rotating-frame generator are bounded with room below the accepted coarse bound \(\|A_{\rm new}-\sigma I\|<3\); the perturbation in (19) preserves that bound. Thus the same indefinite-form argument, with \(\delta=1/12\) and \(M=10000\), gives the shifted \(3+7\) dichotomy with contraction exponent \(1/240000\). Its symplectic partner construction gives (6)–(7), including the strict fast-to-middle gap. This step reuses the accepted argument and does not rerun its certificate.

The intrinsic separated-growth definitions make the splitting covariant under physical rotations, spatial-copy mixing, and the inherited canonical identifications. In particular, different local witnesses for (12) give the same invariant subspaces.

## Smooth dependence through the central locus

The coefficients of the perpendicular cocycle in ambient occupied Cartesian variables are smooth. Smoothness of the invariant splitting also requires control of the occupied base derivative; smooth coefficients and a uniform dichotomy alone are not sufficient.

First fix the four central invariant values

$$
(H_s,\ell_s,H_a,\ell_a)
\tag{24}
$$

at any point of \(\mathscr U\). Let \(K\) be their full joint level in the occupied phase space, including all SO(5) shear orientations and SO(3) spin orientations. This auxiliary compact set is used only to control the occupied flow; it need not satisfy the perpendicular polarization bound everywhere.

The accepted occupied Jacobi argument gives, on this fixed level,

$$
\sup_{m\in K}\|D\phi_{\pm t}(m)\|
\le C(1+|t|)^N.
\tag{25}
$$

For a regular planar factor, its action-angle Jacobi evolution has a linear frequency-action shear, while its out-of-plane equation has the two occupied components as a bounded fundamental pair. At a circle, the radial epicycle is elliptic and the angular term is secular. At a radial orbit, the longitudinal and transverse scalar monodromies have both eigenvalues one and at most linear growth of their powers. Compact phase parameters and compact group conjugation make these fixed-level bounds uniform on \(K\). No uniformity in a neighborhood of a degenerating action level is asserted in (25).

Write \(\widetilde\phi_\tau\) for the normalized occupied flow associated with (5). Since \(\Omega(H_s)\) is smooth and conserved, differentiating the time change adds a term linear in \(\tau\) to (25). Thus the same kind of fixed-level polynomial bound holds for \(D\widetilde\phi_{\pm\tau}\).

For any \(\epsilon>0\), choose a sufficiently large finite \(T\) such that

$$
\sup_K\|D\widetilde\phi_{\pm T}\|
<\frac12e^{\epsilon T}.
\tag{26}
$$

Smooth finite-time dependence and compactness give a neighborhood of \(K\) on which both inequalities remain strictly below \(e^{\epsilon T}\). This neighborhood contains one specified by sufficiently small variations of the four invariants (24): otherwise a sequence of nearby invariant levels outside that neighborhood would, by the compact energy bound, have a limit in \(K\). Such an invariant neighborhood \(U_\epsilon\) therefore satisfies

$$
\sup_{U_\epsilon}\|D\widetilde\phi_{\pm T}\|
<e^{\epsilon T}.
\tag{27}
$$

Iteration and a bound for intermediate times yield

$$
\sup_{U_\epsilon}\|D\widetilde\phi_{\pm\tau}\|
\le C_\epsilon e^{\epsilon|\tau|}.
\tag{28}
$$

Intersect \(U_\epsilon\) with \(\mathscr U\) when applying the perpendicular dichotomy. This remains invariant.

For each desired finite regularity order \(r\), choose \(\epsilon>0\) small enough that \(r\epsilon\) is strictly below the shifted dichotomy gap. A sufficiently long finite-time graph transform then contracts the highest derivative in its \(C^r\) section equation: the exponential contraction between its fast and slow spaces dominates the \(r\) factors of the inverse base derivative. Finite-time maps have bounded derivatives of every required order on compact subsets, so the lower derivative equations are controlled inductively. This proves local \(C^r\) regularity.

The neighborhood may shrink with \(r\). Since the argument applies at every point of \(\mathscr U\) for every finite \(r\), the invariant bundles are smooth throughout \(\mathscr U\). It neither assumes nor asserts a uniform polynomial bound for all flow derivatives on a neighborhood crossing a radial or circular action degeneracy.

There is also no singularity in the squared-radius phase used by the certificate at radial spin motion. In physical time,

$$
z=|w|^2,\qquad v=-2w\cdot p_w,\qquad
\dot z=v,\qquad \dot v=4H_a-3kz^2.
\tag{29}
$$

At the radial crossing \(z=v=0\), its vector field is nonzero because \(H_a>0\). The regular fixed-period squared-radius cycle therefore supplies smooth local phase coordinates there, even though a physical polar angle for the spin-one plane is unavailable.

## Charge and characteristic scope

On the accepted equal-energy, zero-charge core,

$$
H_a=H_s,\qquad
\ell_a=\chi(P)\ell_s,\qquad
\lambda_a=\rho\chi(P)\lambda_s\le2d_*.
\tag{30}
$$

Hence every such core in the strict polarization rectangle lies in (4), and every common energy dilation in the chosen band remains there.

Off the core, the two relaxed constraints must be distinguished. Energy mismatch gives

$$
p_0=H_s-H_a=-\eta H_s,
\tag{31}
$$

so \(\eta\ne0\) is off the occupied characteristic surface. An independent spin plane or angular momentum can instead make the total physical moment nonzero even when \(\eta=0\). Thus the whole of \(\mathscr U\) is neither zero charge nor characteristic.

This larger region is an auxiliary invariant symplectic neighborhood. It does not change the inherited fixed-type quantum domain. Its smooth scalar cutoffs and selected observables can be constructed equivariantly before restriction to that sector. Allowing off-charge points in the auxiliary geometry does not assert that fixed-type quantum states have classical mass at nonzero moment.

The result supplies a smooth open occupied base and its complete perpendicular fast/slow splitting. It does not by itself extend the previously proved quantum estimate, remove an exterior collar, or settle the unrestricted normal approximate spectrum.
