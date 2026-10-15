# Nonlinear stationary physical detector

Date: 2026-10-16. Batch: 049. Status: assembly of the exact nonlinear stationary tube and its physical Green comparison. The derivative and periodic-entry companion estimates are incorporated below; the resulting forced response concerns a fixed small outgoing phase-space section at a fixed nonreal original-energy offset. It does not assert a real-axis width, net escape, eigenvalue, or resonance. The deduction awaits independent review.

The unit [ENTRY](../ENTRY.md) was read in full. The starting physical source and entry response are the accepted [growing detector](quartic-growing-physical-detector.md). The exact central phase is the [periodic outgoing eikonal](exact-periodic-outgoing-eikonal.md); the full transverse dynamics and unit-flux normalization are in [nonlinear transverse transport](nonlinear-transverse-flux-transport.md). The full quadratic, flat, finite-fiber and differentiated transport are supplied by [periodic metaplectic transport](periodic-metaplectic-flux-transport.md). The other new inputs are the [unitary entry comparison](unitary-quartic-entry-comparison.md) and the exact [Green gluing](stationary-outgoing-green-gluing.md).

## Result and normalization

Keep

$$
\varepsilon=h^{1/3},\qquad E=\varepsilon^{-4},\qquad
T_h=E(P_h-1),\qquad R_h(z)=(T_h-z)^{-1},
\qquad z=x+i\eta,\quad\eta>0,
\tag{1}
$$

with $z$ fixed in original energy units. Put $L=h^{-1/30}$ and $r_0=\varepsilon L$. Choose one sufficiently small fixed $\delta>0$ inside the exact outward cone. The original physical Hamiltonian is unitarily equivalent to $EP_h$, so the whole physical resolvent obeys $\|R_h(z)\|\le\eta^{-1}$.

Let $u$ be the complete outgoing quartic profile used in the growing-detector theorem, including its full Clifford module, equivariance, inherited half-return, and required $c^2w$ forcing. Let

$$
f_*=\chi_{R_*}(K-z)u,\qquad F_h=I_hf_*,\qquad
\widehat F_h=F_h/\|F_h\|,
\tag{2}
$$

where $R_*$ is the already fixed source radius and $I_h$ is the same linear compact transfer as in that theorem. In particular $\|F_h\|$ has positive upper and lower bounds. There are actual physical probes $J_{\delta,h}$, microlocal near the outgoing section $r\asymp\delta$, such that

$$
\|J_{\delta,h}\|\le C_\delta\varepsilon^{-1/2},
\qquad
|\langle J_{\delta,h},R_h(z)F_h\rangle|\ge b>0
\tag{3}
$$

for all sufficiently small allowed $h$. Consequently, for the physical orthogonal projection onto their one-dimensional span,

$$
\boxed{
\|\Pi_{\delta,h}R_h(z)\widehat F_h\|
\ge c_{\delta,z,u}\sqrt\varepsilon
=c_{\delta,z,u}h^{1/6}
=c_{\delta,z,u}E^{-1/8}.
}
\tag{4}
$$

The construction and estimate persist uniformly under the actual finite occupation/superspin/carrier selection described at the end. The source is the new forced source (2), not an identification of the earlier completed-core column with a deficiency direction.

## Exact chart and outgoing cylinder

Use the same equivariant cubic gauge as the compact transfer. Resum its first periodic weight-four correction by the exact compact-generator unitary of the [entry comparison](unitary-quartic-entry-comparison.md), including both the scalar principal primitive and the complete matrix linear-normal primitive. Thus the scalar quartic is averaged and the leading order-$h$ matrix term is its full angular mean. The off-orbit matrix holonomy remains in this mean; no eigenspace or extra Floquet condition is imposed.

There is no omitted order-$h$ constant central term. The accepted leading graph map already contains the exact scalar Bohr/Maslov and complete Clifford orbit transport. Its post-gauge expression starts with $\varepsilon^{-1}D_\theta+K_4(\theta)$ after original-energy scaling, with no weighted-three scalar or matrix term. The fixed representation has zero group velocity on the breathing orbit, and the possible $Q\eta$ coupling is excluded by the actual symmetry. The new periodic generator has scalar weight four and matrix part $h$ times a linear normal function, both vanishing on the core; its exact conjugation preserves the absence of a constant order-$h$ symbol. Therefore the complete central finite-fiber coefficient is $h[r\overline F_1+O(r^2)]$, with the corresponding weighted derivative bounds. The bounded $O(h^2)$ symbol remainder is treated separately. Allowing an unresolved $hO(1)$ term here would invalidate the longitudinal estimate.

The conjugated physical principal symbol is retained exactly. On the constrained central subsystem it has

$$
p_{\rm cl}=h_0(J)+p_r^2/4-r^4/21+R_5,
\tag{5}
$$

with the complete smooth weighted remainder. The exact outgoing eikonal in this chart is

$$
S(\theta,r)=J_0\theta+\frac{2r^3}{3\sqrt{21}}+s(\theta,r),
\quad s=O(r^4),\quad s_r=O(r^3),\quad s_\theta=O(r^5).
\tag{6}
$$

Its finite differentiated bounds hold uniformly down to $r=0$. The graph satisfies the exact central energy equation and has the same fast action and inherited phase-line monodromy as the original core. Its radial velocity is $v_r=r^2/\sqrt{21}(1+O(r))$.

The compact group orbit of this cylinder supplies the 12 angular cone directions. Its 32 transverse variables comprise 22 even massive directions, three odd massive directions, and seven odd flat directions. The exact involution fixing $b,s$ and reversing $a,c$ is preserved by the chart. All coefficients and initial data below respect the actual finite isotropy and half-return lifts.

On the cylinder solve the exact scalar Liouville equation for the half-density and the complete time-dependent quadratic transport along its characteristics. The latter uses the exact 32-dimensional Hessian and the full central order-$h$ finite-fiber symbol, including representation-connection terms. The periodic metaplectic companion proves uniform positive flux density and the required differentiated bounds. Normalize it so that its radial squared norm has measure comparable to

$$
d\mathfrak m=\frac{\varepsilon\,dr}{r^2}.
\tag{7}
$$

The leading transverse boundary datum at $r=r_0$ is the actual quartic forced profile at normal radius $L$, in the fully resummed periodic chart. It is independent of the fast angle in that chart. In particular the order-$r$ Clifford micromotion is already included; omitting it would give an unacceptable shifted boundary term.

## Full transverse and longitudinal defect

Let $U_2(r,s)$ denote the resulting periodic quadratic and finite-fiber transport, including the longitudinal circle flow and its density. It acts on the full transverse and finite-fiber space. In the scaled moment norms, the exact evolution has

$$
q_{\rm even}=O(\sigma),\quad p_{\rm even}=O(r\sigma),
\quad q_{\rm odd}=O(\varepsilon),\quad p_{\rm odd}=O(r\varepsilon),
\qquad \sigma=\sqrt{h/r}.
\tag{8}
$$

These hold for every fixed polynomial moment required by the finite operator calculation. In particular the odd massive displacement $O(r\varepsilon)$ is retained. No false width $\sigma$ is imposed on that part.

Write $B_3(r)$ for the complete radial-generator component linear in an even massive fluctuation and quadratic in the odd fluctuations. In the interaction moment norms it has size $C\sqrt{\varepsilon/r}$ with measure $dr/r$. Use the explicit first correction

$$
v(r)=U_2(r,r_0)v_0
-i\int_{r_0}^{r}U_2(r,s)B_3(s)U_2(s,r_0)v_0\,\frac{ds}{s}.
\tag{9}
$$

The integral has every needed finite moment bounded by $CL^{-1/2}$. It is a finite Duhamel correction on the quadratic domain, not an assumed cubic-polynomial unitary evolution. Its radial and angular derivatives are included in the periodic-transport companion. In particular one integration by parts in the fast angle treats the allowed oscillatory relative $O(r)$ correction in $B_3$; differentiating only its undifferentiated norm would be insufficient.

For the physical stationary expression before radial cutoffs, (9) cancels the only transverse term with nondecaying stationary $L^2$ cost. The actual transverse remainder satisfies

$$
\|\mathcal R_{\rm tr}\|
\le C\left[
L^{-1/2}\sqrt{\log(\delta/r_0)}+L^{-1/2}+L^{-1}
+\sqrt{\varepsilon\delta}\right].
\tag{10}
$$

All norms here and below are in the physical unit-flux normalization. This is the calculation of the preceding nonlinear-transverse note: scalar cubics contain an even fluctuation, the remaining quartic fluctuation coefficients are bounded on the fixed chart, and the leading linear finite-fiber fluctuation is in the even block. Higher central terms have already been retained in the exact phase, Hessian, and central matrix transport.

The periodic metaplectic construction controls the actual radial and angular derivatives, rather than inferring them from the forward cocycle norm. For its quadratic part one may use

$$
\|\partial_rv_2\|\le C(r^{-1}+\varepsilon^{-1}),\qquad
\|\partial_r^2v_2\|\le C(r^{-2}+\varepsilon^{-2}),
\tag{11}
$$

in the required moment norms, together with its mixed, angular, and third-order versions. Its full flat-sector periodic correction has entry size

$$
\chi_0=O(r_0^2+r_0^3/\varepsilon),
\tag{12}
$$

not merely the massive size $O(r_0^2)$. The shifted term contributes $h^2\chi_0/r^4$ before converting to original energy. Its resulting norm is $O(L^{-5/2}+L^{-3/2})$. The order-$r$ fiber micromotion was already removed by the exact entry chart, so it creates no larger transient. The Liouville half-density and differentiated cubic integral have the same or smaller allowed costs.

For completeness, expansion of the exact smooth symbol about the central Lagrangian requires more than the pure radial second derivative. Write its longitudinal momentum increments as $\delta p_r=hD_r$ and $\delta J=hD_\theta$, after removing (6). The first-order transport contains their linear terms and the complete transverse quadratic. The remaining quadratic longitudinal terms, their mixed terms, and the at-least-cubic longitudinal remainder are controlled by the companion's finite moment bounds. The coefficients linear in $\delta p_r$ and quadratic in transverse fluctuations have size $O(r\varepsilon^2)$ on (8); those linear in $\delta J$ have size $O(r^2\varepsilon^2)$. These follow from the weighted-five remainder and the exact invariant central subsystem. Ordering derivatives of these coefficients produces smaller terms of the same allowed class. Thus, including the cone connection and group-angular terms,

$$
\|\mathcal R_{\rm long}\|
\le C\left[L^{-1/2}+L^{-3/2}+L^{-5/2}
+\varepsilon L^{-7/2}+\varepsilon^2L^{-1/2}\right]+o(1).
\tag{13}
$$

Only finitely many longitudinal Taylor factors are used to estimate fluctuations of the exact symbol around the exact path. This is not a truncation of the central excursion. On radial dyadic charts the small parameter is $h/r^3\le L^{-3}$, and the flat scaled parameter is at most $\varepsilon/r\le L^{-1}$. Smooth coefficient remainders and ordering commutators therefore admit the same finite moment estimates. The physical compact graph-FIO remainder, already bounded before squeezing, contributes $O(\varepsilon^2L^{-1/2})$ after multiplication by $E$.

The wave and its residual can be cut off to the actual cone tube with an arbitrarily small error in every fixed graph norm used here. Indeed its relative odd and even widths are at most $L^{-1}$ and $L^{-3/2}$; uniform Schwartz moments permit choosing the fixed number of moments large enough for any prescribed power of $h$. The fast and compact group coordinates remain periodic or equivariant throughout.

Combining (10) and (13), the resulting uncut stationary germ $W_h$ has norm $O(L^{-1/2})$ on $r_0<r<2\delta$, and

$$
\|(T_h-\overline z)W_h\|_{\rm interior}=o(1).
\tag{14}
$$

The fixed $\overline z$ term itself costs only $O(|z|L^{-1/2})$. The statement is a residual estimate on this interval, before its explicit inner and outer cutoff currents are added.

## Entry collar comparison

Matching only the value at $r_0$ would not suffice. The old quartic amplitude contains its exact parameter-dependent forced transport. The datum $v_0$ in (9) is that actual amplitude at $r_0$, and both the old and new constructions contain the same leading $c^2w$ forcing on the entire collar $r_0<r<2r_0$.

On this collar, the integral of the leading mixed cubic generator is $O(L^{-1/2})$. The difference between its old exact forced evolution and the first Duhamel correction (9) is therefore $O(L^{-1})$ by the second iterated integral, with its differentiated moment versions. The other cubic terms involving an odd massive factor have integral $O(L^{-1})$ or smaller there. Changes of the exact quadratic coefficients from their quartic values have moment size $O(\varepsilon L^2)$ over a fixed logarithmic collar. The scalar phase change is $O(\varepsilon L^4)$ by (6).

Consequently, after stripping the common outgoing quartic phase and density and writing $y=r/\varepsilon$, the collar amplitude and radial conormal differences satisfy

$$
\begin{aligned}
A_L&\le C(\varepsilon L^4+\varepsilon L^2+L^{-1}),\\
B_L&\le C(\varepsilon L^3+\varepsilon L+L^{-2}).
\end{aligned}
\tag{15}
$$

The differentiated periodic corrections are retained in $B_L$; their shifted entry terms obey (12), rather than being discarded. The full inner current comparison has the scale

$$
\|\Delta J_{\rm entry}\|
\le C\left[\sqrt L\,A_L+L^{-3/2}B_L+L^{-5/2}A_L\right]+o(1)
\le C(\varepsilon L^{9/2}+L^{-1/2})+o(1).
\tag{16}
$$

The leading term is the radial current of the common phase; the second term retains the differentiated amplitude, and the third is the second cutoff derivative. The complete commutator of the exact conjugated operator has this bound as well: its principal velocity is the displayed one times $1+O(r_0)$, its mixed fluctuation terms obey (8), and its higher commutator terms gain the small dyadic parameters. The compact $O(h^2)$ graph remainder has its already stated bounded-operator cost. This is a comparison of the full current, not a replacement of the conormal by scalar velocity.

At $L=h^{-1/30}$ both terms in (16) tend to zero. Retaining only an unmatched $O(L^{-1/2})$ amplitude error would instead have left an order-one current error and would not prove the result.

## Physical gluing and response

Choose $\chi_{\rm in}$ decreasing from one to zero on the entry collar, and $\chi_\delta$ decreasing on a fixed collar $r\asymp\delta$. Use $\kappa=\chi_\delta-\chi_{\rm in}=(1-\chi_{\rm in})\chi_\delta$. This difference makes the commutator splitting exact even for the smooth pseudodifferential chart operator. Apply $\kappa$ to $W_h$ and transfer by the exact periodic unitary and physical graph map. The transverse and physical cutoffs make the resulting vector $V_h$ a smooth physical domain vector for each fixed $h$. The [entry-unitary source-row estimate](unitary-quartic-entry-comparison.md#original-energy-graph-estimate) and (16) give the exact operator identity

$$
(T_h-\overline z)V_h
=-J_{{\rm entry},h}+J_{\delta,h}+e_h,
\qquad
\|V_h\|=O(L^{-1/2}),\quad \|e_h\|=o(1).
\tag{17}
$$

$J_{{\rm entry},h}=(T_h-\overline z)\widehat I_ha_L-\widehat I_hb_L$ is the complete source row of the resummed entry probes. Its pairing with $R_h(z)F_h$ differs by $o(1)$ from the accepted growing detector: the bounded probe differences are $O(h^{5/12})$, and their original-energy graph differences are $O(h^{1/12})$. The physical cutoffs in (17) are the transported cutoffs; using them retains the exact full conjugated commutator. The three error terms in (17) are precisely the bulk residual, the physical realization error, and the differentiated entry mismatch in [Green gluing, equation (13)](stationary-outgoing-green-gluing.md#cutoff-construction). The complete outer current obeys

$$
\|J_{\delta,h}\|
\le C_\delta\sqrt{\delta/\varepsilon}.
\tag{18}
$$

Indeed its leading factor is the original radial velocity $r^2/(\sqrt{21}\varepsilon)$ times a cutoff derivative $O(\delta^{-1})$, and its squared local mass is $O(\varepsilon/\delta)$. The differentiated-amplitude terms and bounded FIO remainder are smaller by (11)--(13).

Put $Z_h=R_h(z)F_h$. Self-adjointness and (17) give, with inner products conjugate-linear in their first argument,

$$
\langle J_{\delta,h},Z_h\rangle
=\langle J_{{\rm entry},h},Z_h\rangle
+\langle V_h,F_h\rangle-\langle e_h,Z_h\rangle.
\tag{19}
$$

No sharp support separation is required: $|\langle V_h,F_h\rangle|=O(L^{-1/2})$. The last term is $o(1)$ by the whole physical resolvent bound. The accepted entry pairing has a uniform positive modulus, so (19) proves (3), and (18) then proves (4).

## Actual finite selection and scope

For an actual denominator-cleared finite frame map $A_h$, use the same selected source and the selected vector $A_hV_h$. These maps commute exactly with $T_h$ and are uniformly bounded on the fixed compact phase neighborhood containing the entire small-$\delta$ excursion and its compact group translates. The constructed errors have negligible tails in every fixed graph norm required by their finite polynomial/charge factors. Hence (17)--(19) remain valid after applying $A_h$, with uniform constants over the actual finite choice. The accepted common fourth-jet source supplies the selected positive entry flux floor; no approximation of $A_h$ by its limiting map on the fixed physical section is used.

The probe in (4) follows the exact outward classical branch to a fixed small phase-space section. A graph-FIO probe does not imply sharp support in a configuration-space annulus. The lower bound concerns the forced response of the whole physical Hamiltonian at $E+z$ with fixed $\operatorname{Im}z>0$. It neither excludes a reflected component from the subsequent excursion nor evaluates the normal reflection contraction. No uniform passage to $\operatorname{Im}z=0$, positive on-shell width, or conclusion about the target positive point spectrum is made.
