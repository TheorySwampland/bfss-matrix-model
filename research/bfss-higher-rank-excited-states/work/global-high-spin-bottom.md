# Global high-spin spectral bottom

Date: 2026-10-12. Status: a new full-operator derivation, pending independent review. The unit [ENTRY.md](../ENTRY.md) and current [STATUS.md](../STATUS.md) were read in full. This note closes the uniform exterior comparison identified in [semiclassical-channel-gap.md](semiclassical-channel-gap.md). It uses the authorized exact fast-slice identities, the completed classical SU(3) inequality, and the charged SU(2) semiclassical estimate. It does not establish a new point eigenvalue.

Subsequent result: the [ordinary rectangular exclusion theorem](rectangular-global-gluing.md) sharpens the leading asymptotic below to exact equality with the channel threshold for all sufficiently large ordinary $(k,k,k,k)$, and excludes an eigenvector at that threshold. The general anisotropic and exact superspin statements below retain their original scope.

## Result

Let $H=h_3$ be the specified physical SU(3) BFSS Hamiltonian, and let $H_\lambda$ denote its ordinary Spin(9) isotypic restriction. Suppose

$$
\frac{\lambda^{(k)}}k\longrightarrow\Lambda,
\qquad \Lambda_3>0.
$$

Then

$$
\boxed{
\lim_{k\to\infty}
\frac{\inf\sigma(H_{\lambda^{(k)}})}{k^{4/3}}
=
F(\Lambda_2,\Lambda_3,\Lambda_4)
=
\lim_{k\to\infty}
\frac{\inf\sigma_{\rm ess}(H_{\lambda^{(k)}})}{k^{4/3}}.
}
\tag{1}
$$

The essential-threshold equality was established in [su2-semiclassical-trial.md](su2-semiclassical-trial.md). The new assertion is the matching lower coefficient for the actual global spectral bottom.

In particular, if eigenvalues $E_k$ below those ordinary essential thresholds exist, then

$$
E_k=k^{4/3}F(\Lambda_2,\Lambda_3,\Lambda_4)+o(k^{4/3}),
\qquad
0\le\tau_{\lambda^{(k)}}-E_k=o(k^{4/3}).
\tag{2}
$$

Their existence is not proved. The result excludes a binding margin of order $k^{4/3}$, not a smaller positive margin or an embedded eigenvalue.

The same complete asymptotic holds in exact positive superspin sectors with either prescribed canonical color-conjugation sign. Write $F_\Lambda=F(\Lambda_2,\Lambda_3,\Lambda_4)$. If $\kappa^{(k)}/k\to\Lambda$ and $\Lambda_3>0$, then

$$
\boxed{
\lim_{k\to\infty}k^{-4/3}\inf\sigma(H^+_{\kappa^{(k)},\chi_k})
=\lim_{k\to\infty}k^{-4/3}\tau^W_{\kappa^{(k)},\chi_k}
=F_\Lambda,
\qquad \chi_k\in\{\pm1\}.
}
\tag{1W}
$$

Here $\tau^W$ is the actual essential threshold from the exact superspin exterior theorem. Its matching upper coefficient, including both conjugation signs and arbitrary integral or half-integral weight sequences, is proved in [superspin-threshold-asymptotic.md](superspin-threshold-asymptotic.md). The transfer of the global lower bound is explained below. Equation (2), with the corresponding exact threshold, therefore also holds for superspin/conjugation subthreshold eigenvalues.

## Strategy

The [coherent-state estimate](localized-coherent-bound.md) already gives the lower coefficient on every fixed scaled core $|X|\le Rk^{1/3}$. A global argument must control all larger radii uniformly.

The main simplification is to keep the oscillator occupation projection out of the full charge estimate. A simple scalar cutoff in the fast coordinate controls the exact slice remainder. After averaging the sixteen principal charge squares, the internal ungauged Hamiltonian is nonnegative. Its form commutes with the scalar-center bosonic occupation projection, which depends only on the centers. The occupation projection is used only inside this internal form. Thus no commutator of a growing occupation projection with the full charge is required.

The argument separates two exterior ranges. At very large radius, the established scalar-vacuum extraction is already uniform. At intermediate radius, the preceding internal-form projection retains the needed angular and color information.

## Annular normalization

Write $F_\Lambda=F(\Lambda_2,\Lambda_3,\Lambda_4)>0$ and fix $C_0>F_\Lambda+1$. Throughout the local argument put

$$
\overline E=C_0k^{4/3}.
$$

Consider a normalized vector of ordinary type $\lambda^{(k)}$, supported in a physical annulus $L\le|X|\le2L$ and in a small invariant neighborhood of the scalar $2+1$ stratum. It suffices to treat

$$
E=q_3(\Psi)\le\overline E.
\tag{3}
$$

A normalized vector of larger energy already satisfies the desired lower bound. All local statements therefore extend homogeneously to arbitrary localized vectors.

Use the intrinsic slice of [positive-energy-projection.md](positive-energy-projection.md). In the notation of the authorized source,

$$
X=Lx,\qquad h_{\rm src}=L^3,\qquad x=b+L^{-3/2}t.
$$

The flat slice wavefunction is denoted by $\psi$. The scalar block-center projection is $c=c(b)$, and the slow internal displacement satisfies $|b-c|\le\delta$. On the normalized annulus the outer center gap stays in a fixed compact interval bounded away from zero, uniformly as $\delta\downarrow0$.

For an orthonormal real spinor basis indexed by $\alpha=1,\ldots,16$, the physical charges have the exact local form

$$
Q_\alpha
=\sqrt L\,E_\alpha(b)+S_\alpha+\mathcal R_\alpha,
\qquad
S_\alpha=L^{-1}D_\alpha^s(L^3,0).
\tag{4}
$$

The physical form is $q_3(\Psi)=16^{-1}\sum_\alpha\|Q_\alpha\psi\|^2$; on physical vectors each individual square has the same value. The source's exact slice formula and its intrinsic extension give the following physical remainder types:

$$
\begin{gathered}
L^{-1}t^2,\qquad L^{-1}tp_t,\qquad
L^{-5/2}tp_b,\qquad L^{-1},\\
L^{-5/2}t^2p_t,\qquad L^{-4}t^2p_b.
\end{gathered}
\tag{5}
$$

Uniformly bounded smooth coefficients and the smaller density terms are understood. The last two types come from the moving intrinsic slice. All estimates below retain them.

The raw estimate, valid at arbitrary localized energy, is

$$
\|t\psi\|+\|p_t\psi\|+L^{-3/2}\|p_b\psi\|
\le C a_L,
\qquad
a_L=\left(1+\frac{\overline E}{L}\right)^{1/2}.
\tag{6}
$$

This is the quantitative version of the source's raw square estimate; it includes the fast bosonic and fermionic cancellation through the actual physical charge. It does not assume separate global energy expectations.

## Principal averaged form

At scalar centers, put

$$
Q_\alpha^0=\sqrt L\,E_\alpha(c)+S_\alpha,
\qquad
q_0(\eta)=\frac1{16}\sum_\alpha\|Q_\alpha^0\eta\|^2.
$$

The physical slice remains neutral under the residual central U(1). On that neutral fast space, the supplied exact oscillator identity gives

$$
E_\alpha(c)^2=H_f(c)\ge0
$$

independently of $\alpha$. It is a bosonic number operator plus a nonnegative fermionic occupation operator, with frequencies bounded above and below on the normalized annulus.

The slow coefficient need not be a physical SU(2) singlet. Before imposing its Gauss constraint, the average of all sixteen slow charge squares is nevertheless exactly

$$
\frac1{16}\sum_\alpha S_\alpha^2
=H_2^{\rm ung}+T_{\rm center}.
\tag{7}
$$

The internal Gauss terms have coefficients given by trace-free spinor gamma matrices and cancel in the average. In particular $H_2^{\rm ung}\ge0$ on the full internal core and on its nonnegative Friedrichs form closure. This is the ungauged identity used in [charged-su2-semiclassical-lower.md](charged-su2-semiclassical-lower.md), not a physical one-charge square identity imposed on charged coefficients.

All slow bracket multipliers anticommute with the fast charge. The cross term comes only from slow differentiation of the scalar fast coefficients:

$$
\frac1{16}\sum_\alpha\{E_\alpha(c),D_\alpha^s\}
=-\frac{i}{16}\sum_{\alpha,I}
\theta_s(\gamma^I v_\alpha)\,\partial_{b_I}E_\alpha(c).
\tag{8}
$$

In a local transverse frame, it is linear in $(t,p_t)$ with bounded Clifford coefficients. Writing it in bosonic creation and annihilation operators gives

$$
|\langle\eta,\mathcal C\eta\rangle|
\le C\|\eta\|\,\|\mathcal N_b^{1/2}\eta\|.
$$

There is no added vacuum constant in this bound: move each creation operator onto the other factor and use that its Clifford coefficient commutes with the bosonic annihilator. The physical cross term has coefficient $L^{-1/2}$. Young's inequality and $H_f\ge c\mathcal N_b$ consequently give

$$
\boxed{
q_0(\eta)\ge
q_2^{\rm ung}(\eta)+q_{\rm center}(\eta)
+(1-\epsilon)L\langle H_f\eta,\eta\rangle
-C\epsilon^{-1}L^{-2}\|\eta\|^2.
}
\tag{9}
$$

Taking, for example, $\epsilon=1/2$ and discarding the nonnegative center and fast forms yields $q_0(\eta)\ge q_2^{\rm ung}(\eta)-CL^{-2}\|\eta\|^2$. The companion [averaged-charge calculation](principal-slow-fast-square.md) records the local frame convention in detail.

A transverse frame need not exist globally over the center-direction sphere. Use a fixed finite partition $\sum_j\zeta_j(c)^2=1$ only while proving (9) and estimating the remainder in local frames. Its physical derivatives are $O(L^{-1})$. The physical IMS error is $O(L^{-2})$, while

$$
\sum_jq_2^{\rm ung}(\zeta_j\eta)=q_2^{\rm ung}(\eta)
\tag{10}
$$

exactly, because $H_2^{\rm ung}$ has no center derivatives. The frame-transport terms have type $tp_t/L$ and are already included in (5). Angular branching is applied only after the pieces have been recombined; no localized noninvariant center chart is assumed to retain the original Spin(9) type.

## Intermediate radius

Choose a large dimensionless parameter $A\ge1$. The intermediate range is

$$
rk^{1/3}\le L\le\sqrt A\,\overline E.
\tag{11}
$$

Set

$$
M=Aa_L^2,\qquad T=\sqrt M=\sqrt A\,a_L.
$$

Let $\rho_T(t)$ be an invariant scalar cutoff equal to one for $|t|\le T$, zero for $|t|\ge2T$, with gradient $O(T^{-1})$, and put $\eta=\rho_T\psi$. The norm $|t|$ is intrinsic to the fast normal fiber, so this cutoff preserves both gauge equivariance and the exact ordinary rotation type. From (6),

$$
\|\eta\|^2\ge1-\frac CA.
\tag{12}
$$

The charge commutator obeys

$$
\left(
\frac1{16}\sum_\alpha\|[Q_\alpha,\rho_T]\psi\|^2
\right)^{1/2}
\le C\left(\frac{\sqrt L}{T}+L^{-1}+TL^{-5/2}\right).
\tag{13}
$$

The first term comes from the leading fast derivative. The $tp_t/L$ and $t^2p_t/L^{5/2}$ terms give the other two. Slow derivatives commute with the radial fast cutoff in each orthonormal transverse frame. This is a scalar multiplication cutoff; no spectral-projection commutator is hidden in (13).

For $L$ in (11),

$$
\frac{\sqrt L}{T\sqrt{\overline E}}
=\frac{L/\overline E}{\sqrt A\sqrt{1+L/\overline E}}
\le A^{-1/4}.
\tag{14}
$$

The scalar-background replacement satisfies

$$
\sqrt L\,\|(E_\alpha(b)-E_\alpha(c))\eta\|
\le C\delta\sqrt L\,a_L
\le C\delta A^{1/4}\sqrt{\overline E}.
\tag{15}
$$

Here the first inequality is the exact linear-oscillator coefficient estimate from the source, with no fast-kernel projection.

On the support of $\eta$, (5)–(6) give

$$
\left(
\frac1{16}\sum_\alpha\|\mathcal R_\alpha\eta\|^2
\right)^{1/2}
\le
C\frac{\sqrt A\,a_L^2}{L}
\left(1+\frac{T}{L^{3/2}}\right).
\tag{16}
$$

For example, $t^2\eta$ and $tp_t\eta$ cost at most $CTa_L$, and $tp_b\eta$ costs at most $CTL^{3/2}a_L$. Each moving-slice quadratic derivative contributes at most $CL^{-5/2}T^2a_L$, smaller than the main bound by the factor $T/L^{3/2}$. Differentiating $\rho_T$ in the $p_t$ terms costs only a bounded additional term.

Uniformly for $L\ge rk^{1/3}$,

$$
\frac{T}{L^{3/2}}
\le C\sqrt A\left(r^{-2}+o_k(1)\right),
\qquad
\frac{\sqrt A\,a_L^2}{L\sqrt{\overline E}}
\le C\sqrt A\left(r^{-2}+o_k(1)\right).
\tag{17}
$$

For fixed $A$ and sufficiently large $r$, the cutoff stays in the fixed intrinsic chart, and (16) is small in units of $\sqrt{\overline E}$. The bounds remain true if its formal cutoff ball is larger than the original support: the original invariant tube cutoff already keeps the vector inside the chart.

Combining (13)–(17), the finite frame partition, and Minkowski's inequality in the direct sum of the sixteen charge spaces gives

$$
\left(\sum_j q_0(\zeta_j\eta)\right)^{1/2}
\le\sqrt E+
C\sqrt{\overline E}
\left(
A^{-1/4}+\delta A^{1/4}+\frac{\sqrt A}{r^2}+o_k(1)
\right).
\tag{18}
$$

All constants in these $2+1$ estimates are uniform as $\delta\downarrow0$, since the outer center gap stays uniformly positive.

## Internal-only occupation projection

Let $P_M(c)$ be the covariant spectral projection of the scalar-center bosonic number operator onto occupation at most $\lfloor M\rfloor$, retaining the whole finite fast fermion module. It preserves the residual gauge equivariance and the full ordinary Spin(9) type. It depends on the center and the fast fiber, but not on the internal SU(2) matrices or their fermions. Therefore

$$
[P_M(c),H_2^{\rm ung}]=0
\tag{19}
$$

as a direct-integral form statement. This is precisely why the projection is used only at this stage.

The number expectation of $\eta$ is at most $Ca_L^2$, again by (6) and the elementary cutoff derivative estimate. Hence

$$
\|P_M\eta\|^2\ge1-\frac CA.
\tag{20}
$$

Nonnegativity of $H_2^{\rm ung}$ and (19) give

$$
q_2^{\rm ung}(\eta)\ge q_2^{\rm ung}(P_M\eta).
\tag{21}
$$

There is no discarded negative internal contribution at high occupation.

Let $\mathfrak e_k(M)$ be the enlarged charged internal threshold defined in [charged-su2-semiclassical-lower.md](charged-su2-semiclassical-lower.md). Every internal coefficient of $P_M\eta$ has color Casimir bounded by $C(M+1)^2$, and its internal angular type obeys

$$
\mu_i\ge\lambda^{(k)}_{i+1}-C(M+1),
\qquad i=1,2,3.
$$

The exact rotation statement is applied to the recombined global vector $P_M\eta$. Consequently

$$
q_2^{\rm ung}(P_M\eta)
\ge\mathfrak e_k(M)\|P_M\eta\|^2.
\tag{22}
$$

The charged internal theorem supplies

$$
\lim_{\sigma\downarrow0}\liminf_{k\to\infty}
\frac{\mathfrak e_k(\lfloor\sigma k\rfloor)}{k^{4/3}}
\ge F_\Lambda.
\tag{23}
$$

Moreover, throughout the intermediate range,

$$
\frac Mk\le\frac Ak+\frac{C_0A}{r}.
\tag{24}
$$

For any prescribed internal error $\varepsilon>0$, choose $\sigma$ using (23), and then choose $r$ large enough that $C_0A/r<\sigma/2$. For all sufficiently large $k$, (22) is bounded below by $(F_\Lambda-\varepsilon)k^{4/3}\|P_M\eta\|^2$, uniformly in $L$.

Apply (9)–(10) and (20)–(22) to the left side of (18). Since $E\le\overline E$ and the displayed error parameters can be made small, this proves the intermediate annular lower bound

$$
\frac E{k^{4/3}}
\ge F_\Lambda-\varepsilon
-C\left(
A^{-1/4}+\delta A^{1/4}+\frac{\sqrt A}{r^2}
\right)-o_k(1).
\tag{25}
$$

The $A^{-1}$ norm loss and the $L^{-2}$ form error have been absorbed. Equation (25) is uniform in the entire interval (11).

## Very large radius

For

$$
L\ge\sqrt A\,\overline E
\tag{26}
$$

use the established covariant scalar-vacuum extraction $\phi_0$. Its actual slow coefficient is a physical SU(2) singlet coefficient, and the previously proved estimates are

$$
\begin{aligned}
q_s(\phi_0)^{1/2}
&\le(1+C\delta+CL^{-3/2})\sqrt E
+C(\delta+L^{-1}),\\
\|\phi_0\|^2
&\ge1-C\delta^2-C(1+E)/L.
\end{aligned}
$$

The extracted vector retains the exact ordinary type. Thus $q_s(\phi_0)\ge\tau_{\lambda^{(k)}}\|\phi_0\|^2$. Equations (3) and (26), together with the known threshold asymptotic, give uniformly in this range

$$
\frac E{k^{4/3}}
\ge F_\Lambda-C\delta-CA^{-1/2}-o_k(1).
\tag{27}
$$

The occupation argument and the vacuum argument overlap at the common boundary (26). No unsupported estimate is inserted between the classical core scale and the vacuum scale.

## Other annular region

Fix the small geometric tube width $\delta$ and use an invariant partition of each normalized annulus into a scalar $2+1$ tube, a regular three-singleton tube separated from the scalar $2+1$ stratum, and a region away from the commuting locus.

The [regular-singleton occupation calculation](regular-singleton-occupation.md) constructs an intrinsic covariant bosonic number operator $\mathcal N$ and proves, on the $\lambda^{(k)}$ isotype,

$$
\mathcal N\ge(\lambda^{(k)}_3-16)_+.
$$

The raw actual-energy estimate then gives the form inequality

$$
q_3(u_{\rm sing})
\ge L\left[\frac{(\lambda^{(k)}_3-16)_+}{C_\delta}-1\right]
\|u_{\rm sing}\|^2.
\tag{28}
$$

For $L\ge rk^{1/3}$, the coefficient divided by $k^{4/3}$ grows at least linearly in $r$. Thus for sufficiently large fixed $r$, this component has the required lower bound. This argument retains all finite fermion states and does not differentiate an occupation projection.

On the remaining compact normalized shape set, $V_4(X)\ge c_\delta L^4$ while $\|V_F(X)\|\le C L$. The kinetic term is nonnegative. Therefore

$$
q_3(u_{\rm nc})
\ge(c_\delta L^4-CL)\|u_{\rm nc}\|^2.
\tag{29}
$$

For $L\ge rk^{1/3}$ and sufficiently large $k$, the normalized coefficient is at least a positive constant times $r^4$. Again $r$ can be chosen so that it exceeds $F_\Lambda$.

The regular-singleton constants may deteriorate as $\delta\downarrow0$. This is harmless because $\delta$ is fixed before choosing $r$.

## Parameter order and global form

For a desired total error $\varepsilon_*>0$, choose parameters in this order.

1. Choose $A$ large enough that the $A^{-1/4}$ and $A^{-1/2}$ errors are small compared with $\varepsilon_*$.
2. Choose $\delta>0$ small enough that $\delta A^{1/4}$ and the far-vacuum error are small.
3. Choose the charged internal tolerance in (23), and then choose $r$ large enough for (24), the $\sqrt A/r^2$ error, the chart condition, and the lower bounds (28)–(29).
4. Finally choose $k$ large enough for all fixed-parameter limits and the convergence of the angular weights.

Equations (25), (27), (28), and (29) then give a lower bound $(F_\Lambda-\varepsilon_*)k^{4/3}$, up to a vanishing relative error, on every exterior annulus with $L\ge rk^{1/3}$.

Combine those annuli with an invariant radial dyadic partition and an interior cutoff supported in $|X|\le2rk^{1/3}$. All physical cutoffs used in this global partition commute with the gauge and ordinary rotation actions. Their total IMS error is bounded by

$$
C_\delta r^{-2}k^{-2/3}\|\Psi\|^2,
\tag{30}
$$

which is $o(k^{4/3})$. The fixed finite center-frame partitions used inside the local proof have already been absorbed into its $L^{-2}$ errors and do not alter the global angular argument.

On the interior piece, [localized-coherent-bound.md](localized-coherent-bound.md) with fixed scaled radius $2r$ gives

$$
q_3(u_{\rm core})
\ge k^{4/3}
\left[
F(\lambda^{(k)}_2/k,\lambda^{(k)}_3/k,\lambda^{(k)}_4/k)
-C_rk^{-1/2}
\right]\|u_{\rm core}\|^2.
\tag{31}
$$

Continuity of $F$ identifies its limit with $F_\Lambda$. Sum all localized inequalities and subtract (30). The result is

$$
\liminf_{k\to\infty}
k^{-4/3}\inf\sigma(H_{\lambda^{(k)}})\ge F_\Lambda.
$$

The known essential threshold supplies the opposite upper limit, proving (1).

## Domain and symmetry scope

The estimates can first be applied to smooth compactly supported physical vectors of the exact ordinary type. Compact-group projection preserves radial support and the physical core. The source's charge-domain closure and the IMS identity then extend the form inequalities to the physical closed form domain.

The intermediate cutoff $\rho_T$ is a bounded invariant scalar multiplication. The later $P_M(c)$ need not preserve the full charge domain; no such claim is made or needed. It is used only in the internal nonnegative direct-integral form, where it commutes with the internal Hamiltonian and preserves that form domain. This distinction removes the growing-band commutator issue rather than assuming it away.

The intermediate coefficient is allowed to be color charged, and (7), (21), and the charged internal theorem are applied before any internal singlet restriction. The full input remains physical and residual-U(1)-neutral throughout the charge comparison. No artificial removal of a fast fermion ground energy or of its bosonic cancellation is used.

For a positive superspin isotype $\kappa^{(k)}$, the exact factorization $U_{\rm ordinary}=V_{256}\otimes W_{\rm superspin}$ restricts ordinary constituents to bounded highest-weight shifts of $\kappa^{(k)}$. The ordinary lower result is uniform over those constituents: otherwise a sequence of offending constituents would itself have scaled highest weights tending to $\Lambda$ and contradict (1). Applying the ordinary lower result and summing the orthogonal constituent forms gives

$$
\liminf_{k\to\infty}
k^{-4/3}\inf\sigma(H^+_{\kappa^{(k)},\chi})
\ge F(\Lambda_2,\Lambda_3,\Lambda_4)
$$

when $\kappa^{(k)}/k\to\Lambda$, $\Lambda_3>0$, for either conjugation sign. The sign may vary with $k$. Ordinary spectral projections commute with the Hamiltonian and canonical conjugation, so this argument preserves the prescribed sign without requiring a position cutoff to preserve superspin.

The [exact superspin threshold asymptotic](superspin-threshold-asymptotic.md) provides nonzero channels in every such sector for all sufficiently large $k$ and gives $k^{-4/3}\tau^W_{\kappa^{(k)},\chi_k}\to F_\Lambda$. Since the spectral bottom is at most its essential threshold, it supplies the matching upper limit and proves (1W).

## Consequence

The global leading coefficient now equals breakup even after the full quantum and fermionic effects are retained. Any ordinary high-spin subthreshold eigenstate sequence, or any exact positive-superspin sequence with prescribed conjugation, therefore has energies of order $k^{4/3}$ with coefficient $F_\Lambda$, a subleading binding gap, and the [previously proved escape](high-spin-eigenstate-escape.md) from every fixed ball of radius $Rk^{1/3}$.

This sharp global asymptotic still permits subleading binding. It gives no sign for that correction, does not construct an eigenvector, and does not resolve the all-rank assertion about unbounded positive point spectrum. The remaining constructive task must produce a strict quantum comparison in the escaping channel or a different exact mechanism.
