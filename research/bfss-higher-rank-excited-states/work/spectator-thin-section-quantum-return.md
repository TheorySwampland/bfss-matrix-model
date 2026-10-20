# Spectator thin-section quantum return

Date: 2026-10-20. Batch: 064. Status: an actual full-fiber finite-time return operator on shrinking tetrahedral and full-normal annular sections, with asymptotically preserved flux norm; this does not yet match the selected perpendicular exit collar or determine the real approximate spectrum. New results await independent review. The unit [ENTRY](../ENTRY.md) was read fully. Inputs are the accepted [occupied symplectic tube](spectator-occupied-region-quantum-tube.md), [unbounded-energy estimate](spectator-unbounded-energy-quantum-tube.md), [exact tetrahedral channel](spectator-tetrahedral-channel-return.md), and the new [normalized thin flight](spectator-thin-channel-flight.md). No unchanged coefficient certificate or old proof is rerun.

## Result

Fix a positive occupied energy band and an allowed occupied shape patch containing a diagonal shear orbit and a radial spin-one orbit. There is a family of actual characteristic trajectories with spin-three phase size \(r\), nonzero perpendicular perturbations permitted, and a return time

$$
T_r=T_0+O(r^2),\qquad 0<T_0<\infty,
\tag{1}
$$

between transverse sections

$$
\Sigma_r^\pm
\subset
\{v=0,\quad |p_v|\asymp r,\quad p=0\}.
\tag{2}
$$

Here \(c=\sqrt\mu\,v e\) in the tetrahedral direction \(e\), and \(p_v\) is its canonical momentum. Superscripts distinguish input and output patches; for the full positive-crossing return they have the same orientation. The patches include all complementary phase variables and are open in the full characteristic sections. They are not scalar quantum subspaces.

On the actual operator

$$
P_{h,\zeta}
=\tfrac12(hD)^{\mathsf T}G(hD)+\mathcal V_4
+h\bigl(F_1(s)+F_r(b)\bigr)-\zeta h^{4/3},
\qquad \zeta\in\mathbb R,
\tag{3}
$$

there is a flux-normalized microlocal return operator

$$
\mathcal R_{h,r}:
\mathscr H_{\Sigma_r^-}\longrightarrow
\mathscr H_{\Sigma_r^+}.
\tag{4}
$$

Its spaces contain all 44 tangential configuration variables, the full Clifford and intertwiner fiber, and the inherited covariance and identification conditions. On each nonzero allowed microlocal trace block,

$$
\mathcal R_{h,r}^*\mathcal R_{h,r}
=I+O(\vartheta^\infty),
\qquad
\vartheta=\frac h{r^2}\longrightarrow0,
\tag{5}
$$

after local cutoffs which equal one on the corresponding ray family. The statement is local over a uniformly finite flow interval; it uses no global self-adjoint extension of the minimal operator.

Choose bounded input and output section cutoffs equal to one near a central ray and its actual returned phase point. There are normalized full-fiber section data \(a_{h,r}\) such that

$$
\boxed{
\left\|
\Pi_+\mathcal R_{h,r}\Pi_-a_{h,r}
\right\|=1-o(1).
}
\tag{6}
$$

In particular, no fixed norm bound strictly below one holds for this actual return branch merely because its central scalar channel has zero ambient measure or its perpendicular linearized flow is hyperbolic. The output patch is centered at the actual returned occupied phase; it is not presumed identical to the input patch.

The new normalized flight supplies the same conclusion for a genuine exterior segment between full-normal radial sections. With

$$
\rho_E^2=E^{-1/2}|q_N|^2+E^{-1}|p_N|^2,
\tag{6a}
$$

choose a fixed regular level \(a\in(1,26/25)\) of its limiting rescaled radius. There are full outgoing and incoming patches on

$$
\{\rho_E=ar,\ p=0,\ H_p\rho_E>0\},
\qquad
\{\rho_E=ar,\ p=0,\ H_p\rho_E<0\},
\tag{6b}
$$

whose actual connecting trajectory stays outside \(\rho_E=ar\) and attains \(\rho_E>26r/25\). The full-fiber exterior transfer between these particular patches also satisfies (6).

The range includes \(r=\epsilon h^{1/6}\), with fixed small \(\epsilon>0\), for which \(\vartheta=\epsilon^{-2}h^{2/3}\). This is the normal scale at the base occupied energy in the preceding all-energy estimate.

The scope of (6) is precise. The trajectories stay within \(Cr\) of the occupied core over a finite interval. The annular gain is the fixed comparison \(26/25\); no arbitrarily prescribed larger normalized annulus is crossed here. The full radial sections in (6b) are distinct from the selected perpendicular hyperbolic exit and entrance sections. Contraction on that different section space remains open.

## Actual classical branch

The [uniform thin-return construction](spectator-uniform-thin-return-branch.md) uses the exact subsystem

$$
\ddot w=-kw^3-gwv^2,\qquad
\ddot v=-gw^2v,\qquad
k=\frac{12\mu^2}{25},\quad
g=\frac{12\mu^2}{35}.
\tag{7}
$$

Start with \(v(0)=0,\ \dot v(0)=r\), and reduce the radial spin energy from \(E\) to \(E-r^2/2\) by homogeneous dilation. With \(v=ru\), the exact equations are

$$
\ddot w=-kw^3-gr^2wu^2,\qquad
\ddot u=-gw^2u.
\tag{8}
$$

The initial data and vector field are smooth in \(r^2\). At \(r=0\),

$$
\ddot y+gw_0(t)^2y=0,\qquad
y(0)=0,\quad \dot y(0)=1.
\tag{9}
$$

The coefficient is nonnegative periodic with positive mean. Every nontrivial solution has infinitely many simple zeros: an eventually positive solution is concave, and either its derivative becomes negative and forces a crossing, or integrating its equation against a positive lower bound for the solution eventually makes that derivative negative. The negative case follows by sign reversal.

Let \(T_0\) be the second positive-time zero of \(y\). Its derivative is positive. The implicit-function theorem gives the exact first positive crossing in (1), with

$$
|v(t)|+|p_v(t)|\le Cr,\qquad
0\le t\le T_r,\qquad
|p_v(T_r)|\ge cr.
\tag{10}
$$

The constants are uniform on a compact initial-phase and positive-energy patch. A Prüfer-angle argument gives a common finite upper bound for the second zero, so this assertion does not rely on a Floquet stability classification.

Add \(b=rB,\ p_b=\beta b\), with a fixed sufficiently small generic matrix \(B\), and correct the occupied energy by \(O(r^2)\). Both physical moment contributions from this perpendicular perturbation vanish: \(p_b\) is proportional to \(b\), so the \(\mathrm{SO}(3)\) and \(\mathrm{SO}(6)\) angular momenta are zero. A local spin-momentum correction preserves \(p=0\). The full flow remains \(O(r)\) in normal phase over the same bounded interval, and its rescaled section velocity remains nonzero. The implicit-function theorem therefore extends (1) to an open full-dimensional section patch.

One can choose the \(6\times5\) coefficient matrix \(B\) of rank five. Its \(\mathrm{SO}(6)\) stabilizer is then trivial, and a generic choice removes the remaining finite Cartan stabilizer. This supplies regular zero-moment points on the actual returning branch. It avoids treating the high-isotropy locus \(b=0\) as if every fixed equivariant quantum sector had an arbitrary scalar fiber there.

The separate symmetric-flight construction has a turning point between opposite-sign crossings and equal endpoint spin-three momentum magnitudes. The quantum construction below applies to this uniformly finite transverse branch as well. Its excursion size is measured in the energy-normalized metric (6a); decreasing the fixed occupied energy does not enlarge that normalized ratio.

## Actual annular branch

The [thin-flight proof](spectator-thin-channel-flight.md#normalized-gain) gives, at every fixed \(E>0\), a symmetric exact scalar family with \(H=J=0\), endpoint radius \(r\), and intermediate radius strictly larger than \(26r/25\). Its new first-flight certificate establishes

$$
\frac{149}{64}<T_{\rm turn}<\frac{151}{64},
\qquad
\frac12<-F'(T_{\rm turn})<\frac{27}{50},
\qquad
\left(\frac{\rho_E(0)}{\rho_E(t_\pm)}\right)^2
>\frac{625}{567}>
\left(\frac{26}{25}\right)^2.
\tag{10a}
$$

These certified input values are not recomputed here. The full flight time converges to \(2T_{\rm turn}/(4kE)^{1/4}\). The rescaled phase trajectory is smooth in \(r^2\), and its endpoint crossings are simple.

Let \(R_0(t)\) be the limiting function \(\rho_E(t)/r\), on its limiting finite flight interval. Its endpoints have value one and its intermediate value exceeds \(26/25\). Choose a regular value

$$
1<a<26/25.
\tag{10b}
$$

Such a choice exists because the critical values of the smooth scalar function have measure zero. The connected component of \(\{R_0>a\}\) containing the specified intermediate point has two finite endpoints \(\tau_-<\tau_+\), with

$$
R_0'(\tau_-)>0,\qquad R_0'(\tau_+)<0.
\tag{10c}
$$

The implicit-function theorem gives nearby exact crossing times for small \(r\), and their interval lies strictly outside the boundary \(\rho_E=ar\). Its flow crosses a larger radius \(26r/25\). The normalized section velocities \(H_p(\rho_E/r)\) are bounded away from zero at both endpoints.

Transversality and smooth dependence extend this segment to open patches of the full 88-dimensional characteristic sections. Small full-rank perpendicular perturbations, with proportional momenta and the occupied energy correction already described, give regular zero-charge points on these patches. The strict gap in (10a) leaves room for those perturbations. This is a full-section return branch around the scalar flight, not a claim of ambient almost-everywhere recurrence.

The radial function depends on both position and momentum. Accordingly its quantum section is constructed by a local canonical flow box and the phase-space commutator

$$
\frac ih\left[P_{h,\zeta},
\chi\!\left(\rho_E/r-a\right)\right],
\tag{10d}
$$

with proper compact phase localization. An ordinary configuration-space boundary trace is not substituted for this expression. In the rescaled coordinates below, both the section and the transverse velocity are uniformly non-glancing. The same full-fiber finite-time construction proves (5) and (6) for the exterior segment (6b).

This is a narrow but actual annular exterior return. Its boundary level \(a\) is fixed once chosen, and its larger reached radius remains the stated \(26/25\) comparison. Nothing in this extraction changes those constants to an arbitrarily large collar factor.

## Section and flux

Use the canonically normalized tetrahedral coordinate \(v\) and write the remaining configuration variables as

$$
y=(s,c_\perp,a,b)\in
\mathbb R^5\oplus\mathbb R^6\oplus\mathbb R^3\oplus\mathbb R^{30}.
\tag{11}
$$

The actual differential expression has the form

$$
P_{h,\zeta}
=\frac{h^2}{2}\partial_v^2+
\mathcal A_h(v,y,hD_y)-\zeta h^{4/3},
\tag{12}
$$

where \(\mathcal A_h\) retains the complete tangential kinetic operator, all scalar couplings, and the full Clifford matrix. There is no omitted transverse oscillator.

On the positive-velocity branch \(p_v<0\), the classical flux is

$$
H_pv=-p_v=|p_v|>0.
\tag{13}
$$

Consequently the flux-normalized trace has principal factor

$$
|p_v|^{1/2}u\big|_{v=0}.
\tag{14}
$$

This is a microlocal trace on one non-glancing branch, not a claimed ordinary trace for every minimal-domain vector. The companion [actual quantum section note](spectator-tetrahedral-quantum-section.md) gives the full Green identity and the domain-safe formulation.

In particular, for a proper compact-phase smoothing self-adjoint \(B\), the form

$$
\mathcal J_B(u,v)
=\frac ih\left(
\langle P_{h,\zeta}u,Bv\rangle
-\langle Bu,P_{h,\zeta}v\rangle
\right)
\tag{15}
$$

is defined on the actual minimal domain. All scalar multiplication terms and the Hermitian Clifford matrix cancel from the Green boundary form. No extension boundary condition at normal infinity enters (15).

The trace space in (4) is the completion of the allowed microlocal Poisson data in this positive flux norm. Compact-equivariant saturation and projection retain the prescribed physical sector. No projection onto an instantaneous Clifford eigenspace is used.

For a fixed non-glancing finite-time branch, flux normalization gives the microlocal isometry of the return operator. This is the local quantum-monodromy construction of [Sjöstrand–Zworski, §4](https://math.berkeley.edu/~zworski/sz8.pdf); the shrinking-scale uniformity required here is supplied next.

## Uniform shrinking section

Scaling only the normal position and momentum would leave an uncontrolled tangential energy defect. In local occupied Darboux coordinates choose

$$
(\tau,I;z),\qquad p_\Sigma=I.
\tag{16}
$$

The flow coordinate \(\tau\) stays on a fixed interval. Translate the remaining occupied coordinates to the reference orbit and localize them in a fixed small patch. The normal expansion is

$$
p=I+Q_2(\tau,z;y_N)+R_4(\tau,z;y_N),
\qquad y_N=(b,p_b,c,p_c),
\tag{17}
$$

with \(R_4=O(|y_N|^4)\). Separate scalar parity is essential here.

Set

$$
y_N=rY,\qquad
I-\zeta h^{4/3}=r^2\mathcal I.
\tag{18}
$$

The characteristic equation becomes

$$
\mathcal I+Q_2(\tau,z;Y)+r^2\widetilde R_4(\tau,z;Y)=0.
\tag{19}
$$

All coefficients and finite derivatives are uniform on the relevant finite-time patches. For a single-parameter implementation, scale all eight occupied momenta about their reference values by \(r^2\) and leave all occupied positions unscaled. Scale all 37 normal pairs by \(r\). The pulled-back full symplectic form is then \(r^2\) times a fixed symplectic form. It is enough to test the operator norm on this smaller full-dimensional patch. The quantum parameter is

$$
\vartheta=h/r^2.
\tag{20}
$$

Equivalently, on \(v=0\) one can choose a tangential Darboux momentum \(J=p(0,y,0,\xi_y)\). The branch requires \(J\asymp r^2\), not an unrestricted \(O(r)\) interval. Its conjugate coordinate has fixed size. The section contains eight occupied pairs and 36 remaining normal pairs, for a total of 44. Every canonical area in the displayed scaling is of order \(r^2\).

In these coordinates the section is \(V=v/r=0\), and its rescaled velocity \(-\Pi_v\) is bounded away from zero. The exact first-return map has uniformly bounded derivatives by the finite-time construction above. The physical trace factor is

$$
|p_v|^{1/2}=r^{1/2}|\Pi_v|^{1/2}.
\tag{21}
$$

The factor \(r^{1/2}\), together with the unitary density rescaling, is retained when identifying the input and output Hilbert spaces.

After division by \(r^2\), the matrix term in (3) is \(\vartheta(F_1+F_r)\), a Hermitian subprincipal term for the rescaled problem. The scalar spectral shift has already been absorbed into (18). Fixed-chart quantization corrections and the actual scalar coefficients admit the usual full symbol expansion in this single-parameter local calculus. Solving the finite-time eikonal and transport equations for the actual Hamiltonian (19) gives a full-fiber Fourier integral operator with errors \(O(\vartheta^N)\) for any prescribed \(N\).

At the central tetrahedral ray \(b=0\), its Clifford transport solves

$$
i\frac{dU}{dt}=F_1(s(t))U,\qquad U(0)=I,
\qquad U(t)^*U(t)=I.
\tag{22}
$$

For a perturbed full ray the coefficient is \(F_1(s(t))+F_r(b(t))\), still Hermitian and still producing unitary transport. The scalar half-density factor accounts for the section Jacobian. Hyperbolic spreading in the perpendicular variables changes the transported packet shape, but does not remove flux norm from the full output section.

This proves (5) uniformly when \(r\to0\) and \(h/r^2\to0\), on the finite-time branch. It does not assert uniformity for arbitrarily many returns or a return time tending to infinity.

## Full-fiber packet

Take a squeezed coherent section packet supported strictly inside the input patch. In every occupied canonical pair, including \((\tau,I)\), its physical widths are

$$
\Delta q_{\rm occ}\asymp\sqrt\vartheta,\qquad
\Delta p_{\rm occ}\asymp r^2\sqrt\vartheta=r\sqrt h.
\tag{23}
$$

The normal section widths are \(r\sqrt\vartheta=\sqrt h\). At \(r=\epsilon h^{1/6}\), these are

$$
\Delta q_{\rm occ}\asymp h^{1/3},\qquad
\Delta p_{\rm occ}\asymp h^{2/3},\qquad
\Delta y_{N,\mathrm{section}}\asymp h^{1/2},
\tag{24}
$$

with fixed \(\epsilon\)-dependent factors. Thus the packet resolves the energy strip of width \(r^2\) and the normal geometry of width \(r\).

Its actual finite-time image remains concentrated near the returned phase point with transformed covariance. Choose the output cutoff equal to one on a fixed rescaled neighborhood of that point. Uniform finite-time propagation and (5) yield (6).

For the inherited sector, one can center at the regular zero-moment perturbations described above and saturate the construction under the compact actions. The group-orbit scale is resolved because \(r\gg\sqrt h\). Allowed finite intertwiner and identification data are retained. Projection can be performed with an arbitrarily high-order parametrix before normalization, so its polynomial normalization cost does not change the \(o(1)\) norm conclusion. The assertion concerns a nonzero allowed microlocal block; it does not insert an unavailable fiber at the singular \(b=0\) point.

The resulting objects are section data and local Poisson solutions. They are not normalized global minimal-domain approximate eigenvectors. Cutting a local solution off at its entry and exit leaves source terms, and (6) does not cancel them.

## Exact source of loss

For an exactly isometric model of the local return and self-adjoint section contractions \(0\le\Pi_\pm\le I\),

$$
\begin{aligned}
\|a\|^2-\|\Pi_+\mathcal R\Pi_-a\|^2
={}&
\langle a,(I-\Pi_-^2)a\rangle\\
&+\left\langle
\mathcal R\Pi_-a,
(I-\Pi_+^2)\mathcal R\Pi_-a
\right\rangle.
\end{aligned}
\tag{25}
$$

The microlocal formula has an \(O(\vartheta^N)\|a\|^2\) remainder. Both displayed terms are projection losses. The actual Clifford transport and the full section Jacobian supply no additional positive loss term. The packets above make both terms tend to zero.

This identifies what a later exterior argument must prove: leakage through a specified omitted section region, or a loss after many returns, rather than scalar recurrence or hyperbolic amplitude dilution alone.

## Selected incoming projection

There is a concrete projection loss on this same branch. The new [complete perpendicular transfer](spectator-tetrahedral-perpendicular-transport.md) proves that the actual linear perpendicular evolution along the thin flight differs from the occupied reference by \(O(r^2)\). If \(P_u,P_s,P_0\) are the accepted selected unstable, selected stable, and complementary projectors at the corresponding occupied phases, then

$$
\begin{aligned}
\|(I-P_u^+)\Phi_{b,r}P_u^-\|&\le Cr^2,\\
|P_u^+\Phi_{b,r}\xi_u|&\ge c|\xi_u|,
\qquad \xi_u\in E^u.
\end{aligned}
\tag{25a}
$$

The estimates apply also on the shorter annular flight interval: the coefficient comparison and bounded finite-time propagators used in that proof hold throughout the interval. Nearby nonlinear perpendicular data of size \(r\) have the same cone conclusion. Indeed, after \(b=rB\), separate parity makes the difference between the exact equation and its linear reference \(O(r^2)|B|\) on a bounded rescaled patch. Occupied displacement is \(O(r^2)\); the smooth bundle projectors change by the same amount. The dependence of the radial crossing time does not spoil invariance under the reference transfer.

Choose a fixed small \(\alpha>0\). Localize the input selected perpendicular phase vector \(\mathbf b=(b,p_b)\) to

$$
|P_s\mathbf b|+|P_0\mathbf b|
\le\alpha|P_u\mathbf b|,
\qquad
|P_u\mathbf b|\ge\delta r,
\tag{25b}
$$

with fixed \(\delta>0\). Localize the proposed incoming output to the stable cone

$$
|P_u\mathbf b|+|P_0\mathbf b|
\le\alpha|P_s\mathbf b|.
\tag{25c}
$$

For sufficiently small \(\alpha\) and \(r\), the actual return graph from the input support is disjoint from the output support, with a fixed separation in the rescaled variables. Let \(\Pi_U,\Pi_S\) be smooth section cutoffs with strictly separated supports of these types. The actual return Fourier integral operator therefore satisfies

$$
\boxed{
\|\Pi_S\mathcal R_{h,r}^{\rm ann}\Pi_U\|
=O_N\!\left((h/r^2)^N\right)
\quad\text{for every }N.
}
\tag{25d}
$$

This follows from nonstationary phase for the separated canonical graph, not from scalar amplitude decay. It holds with the full Clifford matrix and on every inherited trace block. The cutoff \(|P_u\mathbf b|\ge\delta r\) keeps the assertion away from the unresolved intersection at \(\mathbf b=0\).

Thus the complete annular return has norm approaching one, while its unstable-to-stable component on these particular patches is negligible. The norm-preserving packets and the selected incoming projection answer different questions. Formula (25d) is an actual local matching statement; it is not a bound for all exterior itineraries or all data in the tube collar.

## Why a quadratic return is insufficient

The logarithmic tube commutator controls the quartic normal remainder through its derivatives and a specially chosen bounded observable. That estimate does not imply that the actual propagation can be replaced by the quadratic propagator.

At \(r=\epsilon h^{1/6}\), the localized quartic operator has size \(O(r^4)=O(h^{2/3})\). A direct Duhamel comparison over time \(T\) would cost

$$
\frac{Tr^4}{h}
=O(Th^{-1/3}),
\tag{26}
$$

which is not small even for a fixed positive \(T\). In the rescaled construction the quartic contribution \(r^2\widetilde R_4\) has uniformly bounded derivatives and is kept in the eikonal equation; its potentially large phase is not discarded. This is why (5) applies to the actual return while a bare quadratic model would not suffice.

## Spectral implication and remaining target

Equation (6) defeats a fixed one-step norm deficit on the displayed complete section branch. It does not produce an approximate fixed vector of the return operator, does not put \(1\) in its spectrum, and does not settle

$$
\sigma_{\mathrm{ap}}(K_{\min})\cap\mathbb R\ne\varnothing.
\tag{27}
$$

The action phase, the full Clifford holonomy, the change in occupied phase, and the perpendicular covariance still enter a genuine matching equation.

A many-return loss remains possible. For example, a contraction \(M_h\) could have one-step norm tending to one and nevertheless satisfy \(\|M_h^{N_h}\|\le1-\delta\) for \(N_h\asymp\log(1/h)\). The elementary blocking identity then bounds \((I-M_h)^{-1}\) by \(N_h/\delta\) on that section space. No such estimate is proved here.

The concrete unresolved step is to identify the outgoing data forced by the logarithmic tube estimate with a full exterior section map and control its actual repeated return or leakage. The annular return constructed here retains the true operator and provides an actual norm-preserving exterior branch at a specified narrow radial shell. It does not yet identify the selected perpendicular outgoing-to-incoming map, nor control excursions beyond an arbitrarily larger padded collar.
