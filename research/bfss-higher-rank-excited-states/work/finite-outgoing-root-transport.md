# Finite outgoing root transport

Date: 2026-10-16. Batch: 051. Status: a finite outer construction with an explicit original-energy defect smaller than $h^{1/3}$, and a collar estimate for matching it to a prepared inner construction. The outer construction uses four symbolic factorization steps and eight Duhamel corrections. It does not assume moment preservation for an exact nonlinear polynomial evolution. The inner construction and its boundary seminorms are separate inputs. The deduction awaits independent review. The unit [ENTRY](../ENTRY.md) was read in full.

The physical chart, exact central phase, full transverse Hessian, periodic quadratic transport, and Clifford normalization are those of [the nonlinear physical detector](nonlinear-stationary-physical-detector.md), [the periodic transport](periodic-metaplectic-flux-transport.md), and [the exact eikonal](exact-periodic-outgoing-eikonal.md). All 32 transverse directions, the fixed ordinary representation, and the entire Clifford fiber are retained.

For the interface with [the prepared inner finite transport](prepared-inner-finite-transport.md), this construction uses the exact central graph, its phase $S$, the full Hessian, and the complete matrix coefficient in the same $U_4+U_5$ chart as the inner construction. In particular the graph and these coefficients are transported by $U_5$ before the outer factorization is performed. Its weighted-five canonical change preserves the leading quartic symbol, removes no angular mean, preserves the weighted scaled derivative bounds, and creates no order-$h$ constant on the core. The full quadratic forward moment proof applies in this chart: the change affects the higher coefficient orders already retained in its integrable perturbation bounds. Thus the overlap on $[r_1,2r_1]$ uses one common phase, flux variable, and full-fiber datum; it does not compare amplitudes from two different charts.

## Statement and entry datum

Set

$$
\varepsilon=h^{1/3},\qquad T_h=\varepsilon^{-4}(P_h-1),\qquad
r_1=h^{11/60},\qquad r_1\le r\le 2\delta,
\tag{1}
$$

where $\delta$ is fixed and sufficiently small. A fixed real original-energy displacement $x$ can be included throughout by replacing $P_h-1$ with $P_h-1-\varepsilon^4x$.

Use the exact central phase and positive outgoing branch, and normalize the transverse amplitude to radial measure

$$
d\mathfrak m=\frac{\varepsilon\,dr}{r^2}.
\tag{2}
$$

The entry datum at $r_1$ is periodic or equivariant with the already imposed half-return lift. It has bounded fixed finite polynomial and angular Sobolev seminorms at the scales

$$
\begin{aligned}
\sigma(r)&=\sqrt{h/r},\\
q_{\mathrm{even}}&\sim\sigma,\qquad p_{\mathrm{even}}\sim r\sigma,\\
q_{\mathrm{odd}}&\sim\varepsilon,\qquad p_{\mathrm{odd}}\sim r\varepsilon,\\
d(r)&=h+\varepsilon^2r^3,\qquad \delta J\sim d(r).
\end{aligned}
\tag{3}
$$

Here a scale means a norm bound for ordered products of the indicated observables. The slightly broader angular scale $d(r)$ permits an angular derivative of order one at entry. It is sufficient on this outer interval. No projection onto an isolated angular Fourier mode is required there.

Only a fixed finite ladder is used: the eighth correction requires forty additional polynomial factors beyond the seminorm being estimated; the Taylor remainder and cutoff estimates require a further fixed number. One may take polynomial and angular seminorms through order 512 to cover these operations, the finite symbol-composition estimates in the physical chart, and the cutoff estimate below. This number is deliberately nonoptimal and independent of $h$.

From this datum one obtains an actual smooth physical tube $W_{\mathrm{out},h}$, before its longitudinal endpoint cutoffs, with

$$
\boxed{
\|(T_h-x)W_{\mathrm{out},h}\|_{\mathrm{interior}}
\le C\left(h^{3/8}+h^{13/24}
+h^{3/5}\sqrt{|\log h|}\right)=o(h^{1/3}).
}
\tag{4}
$$

The estimate applies with the same finite seminorms to the finite polynomial and charge factors needed for the accepted selection. Its boundary value in the flux variable is the specified datum. Its $L^2$ mass on each radial dyadic collar is $O(\varepsilon/r)$.

## Why the outer interval matters

At a smaller entry $r_0=\varepsilon L$ with $L=h^{-\alpha}$ and $\alpha<1/12$, one has

$$
\frac{r_0^4}{h}=\varepsilon L^4\longrightarrow0.
\tag{5}
$$

A nonzero angular Fourier mode has $\delta J=hm$. Its small coefficient in a vector does not place its wavefront inside $|\delta J|\ll r_0^4$. For one sign of $m$, the scalar radial root is nonreal; for the other sign its radial momentum is of order $\sqrt h$, outside the cone $p_r\asymp r_0^2$. Thus a small norm of $\delta Jv$ alone cannot justify outgoing root factorization at $r_0$.

On the present interval,

$$
\mu(r)=\frac h{r^4}\le h^{4/15},\qquad
\frac h{r^3}\le\mu(r).
\tag{6}
$$

The angular energy band now contains many Fourier modes. An ordinary smooth microlocal cutoff to $|\delta J|<cr^4$ is compatible with the calculus. Equation (5) is the reason the inner periodic preparation cannot be replaced by a root argument based only on a small angular moment.

## Weighted symbol bound

Remove the exact central phase. On a sufficiently small outgoing cone use the scaled fluctuation variables

$$
\widehat\rho=\frac{p_r-S_r}{r^2},\qquad
\widehat j=\frac{J-S_\theta}{r^4},\qquad
\widehat q=\frac q r,\qquad
\widehat p=\frac p{r^2}.
\tag{7}
$$

The normalized principal symbol $(p-1)/r^4$ has uniformly bounded fixed derivatives in these variables, in $\theta$, and under $r\partial_r$. Its derivative with respect to $\widehat\rho$ is bounded below by a positive constant after restricting the cone.

These statements follow directly from the actual weighted vanishing, rather than from replacement of the excursion by a polynomial. The central equation is exact. The radial kinetic term, the quartic potential, and the transverse quadratic have weight four when positions have weight one and their momenta have weight two. The exact invariant central subsystem eliminates scalar terms linear in transverse fluctuations. The complete smooth remainder has weighted order at least five; after division by $r^4$, every fixed derivative in (7) has an additional nonnegative power of $r$. The fast-action term is $\Omega r^4\widehat j+O(r^8\widehat j^2)$. The exact phase has the differentiated bounds stated in the eikonal note, so its substitution preserves these estimates. This is a finite derivative assertion on a compact scaled cone.

The physical order-$h$ matrix coefficient has no unremoved constant on the core. Its central value is $h[r\overline F_1+O(r^2)]$, and the full transverse coefficient is the accepted smooth finite-fiber coefficient. Hence its central size divided by $r^4$ is $h/r^3\le\mu$. The fixed-representation cone terms of size $h^2/r^2$ have normalized size $(h/r^3)^2\le\mu^2$. Their weighted derivatives have the same bounds. The compact graph remainder of size $O(h^2)$ is kept separately.

For tangential Weyl products, the canonical parameter of a transverse pair is $h/r^3$, while that of $(\theta,J)$ is $h/r^4$. Radial differentiation in factorization costs $h/r^3$. Thus every one of the fixed symbolic-composition steps costs at most $\mu$. A partition into radial dyadic collars has uniformly bounded weighted derivatives and preserves these estimates.

## Four-step symmetric factorization

The scalar implicit-function theorem on the compact scaled cone gives the actual outgoing root $p_r=S_r+a_0(r,\theta,q,p,\delta J)$. The root and its fixed scaled derivatives are uniformly bounded, with $a_0=O(r^2)$. There is a positive scalar factor $e_0\asymp r^2$ such that

$$
p-1-\varepsilon^4x
=e_0(r,\theta,q,p,p_r,\delta J)
\bigl(p_r-S_r-a_0\bigr).
\tag{8}
$$

It can be obtained by integrating $\partial_{p_r}p$ between the root and the given momentum. In particular, this division is uniform and divides by the scalar radial velocity, not by an eigenvalue of a Clifford matrix.

Starting with $Q_0$ of principal symbol $\sqrt{e_0}\asymp r$, perform four finite Weyl corrections to obtain, microlocally on a smaller outgoing cone,

$$
P_h-1-\varepsilon^4x
=Q_h^*(hD_r-A_h)Q_h+R_{4,h},
\qquad A_h=A_h^*,
\tag{9}
$$

after the central phase has been removed. Here $A_h$ is tangential, $Q_h$ has an elliptic finite parametrix, and

$$
R_{4,h}\in r^4\mu^4\mathcal S,
\tag{10}
$$

where $\mathcal S$ denotes the uniform finite weighted symbol class just established. Parametrix errors are chosen in the same class.

For clarity, the finite recursion is algebraic. At a step with self-adjoint residual symbol $b$, restrict $b$ to the scalar root and absorb its negative into the Hermitian correction to $A_h$, divided by $e_0$ there. The remaining symbol vanishes at that root. Divide it by $p_r-S_r-a_0$ by the integral formula, and absorb half of this quotient into the correction to each of $Q_h$ and $Q_h^*$. The errors from composing these corrections gain one factor $\mu$. Repeating this operation four times gives (10). All corrections use the complete matrix symbols. There is no matrix spectral decomposition.

The symmetric form is also useful for the first quantum term. For real scalar $q$ and $t$, the first-order Weyl contributions in $q\#t\#q$ cancel. Thus there is no spurious scalar first-order contribution of size $h/r^2$ to the radial root. The genuine order-$h$ central matrix transport is the one already included in the accepted full-fiber transport. The remaining quantum corrections start at the size bounded, in logarithmic radial evolution, by $h/r^5$ below.

For a unit-flux packet, (10) has original-energy norm

$$
\begin{aligned}
\|\varepsilon^{-4}R_{4,h}W\|
&\le C\varepsilon^{-7/2}h^4r_1^{7/2-16}\\
&=Ch^{13/24}.
\end{aligned}
\tag{11}
$$

This follows by integrating $r^8(h/r^4)^8$ in the measure (2). The finite symbolic estimate is used only on the stated cone; its complement is handled by finite moments below.

## Finite Taylor remainder

Put $\kappa(r)=\varepsilon/r$. On the packet scales (3), every scaled fluctuation in (7), except the already removed central radial momentum, has moment size at most $C\kappa$. In particular,

$$
\frac{d(r)}{r^4}
=\frac h{r^4}+\frac{\varepsilon^2}{r}
\le C\frac\varepsilon r,
\qquad r\ge r_1,
\tag{12}
$$

because $\varepsilon^2/r_1^3=h^{7/60}\to0$. The even width is smaller: $\sigma/r=(\varepsilon/r)^{3/2}$. The transverse commutator in the scaled variables is $h/r^3=\kappa^3$, and the angular commutator costs $\mu\le C\kappa$. Consequently the same estimates hold for ordered products and their finite ordering corrections.

Taylor-expand the finite root symbol $A_h$ in transverse and angular momentum fluctuations through degree five. Retain its exact central term, linear angular transport, complete transverse quadratic, and complete central matrix transport. The integral Taylor formula and the uniform finite derivatives of the root give a remainder bounded by $Cr^2\kappa^6$ in the required finite moment norms. Multiplication by the two factors $Q_h$ converts this to an energy-symbol bound $Cr^4\kappa^6$. The same conclusion holds for the finite quantum corrections, since their extra factors $\mu$ are bounded and their scaled derivatives are uniform.

Thus the original-energy Taylor error is

$$
\begin{aligned}
\|\mathcal E_{\mathrm{Taylor}}\|
&\le C\left(\varepsilon^{-7}
\int_{r_1}^{2\delta}r^6(\varepsilon/r)^{12}\,dr\right)^{1/2}\\
&\le C(\varepsilon/r_1)^{5/2}
=Ch^{3/8}.
\end{aligned}
\tag{13}
$$

The expansion here is only in fluctuations around the exact central cylinder. Its coefficients retain their complete smooth dependence on $r$ and $\theta$.

## Polynomial generator bound

Let $U_2(r,s)$ be the exact quadratic, circle-flow, and full central finite-fiber transport, with the scalar flux density extracted. Let $B(r)$ be the remaining polynomial generator from the degree-five root, expressed with measure $dr/r$. It is an operator of finite polynomial and angular differential degree at most five. No evolution generated solely by $B$ is assumed.

Define $\mathsf M_k(r)$ by taking all ordered products through degree $k$ of the normalized observables in (3). The accepted exact quadratic bounds imply

$$
\mathsf M_k(r)(U_2(r,s)v)\le C_k\mathsf M_k(s)(v),
\qquad r\ge s\ge r_1.
\tag{14}
$$

For the angular observable, conjugation of $hD_\theta$ by the metaplectic factor adds a quadratic connection of size at most $C(hr^2+\varepsilon^2r^3)$. The full finite-fiber connection has size $O(hr)$. Both are bounded by $Cd(r)$. The circle map has bounded fixed angular derivatives, and $d(s)\le d(r)$. These facts prove the angular part of (14), including products. The transverse part is the exact forward metaplectic moment estimate. This use of forward bounds does not require a uniformly bounded inverse in the noncanonical flat scaling.

For each fixed required $k$,

$$
\mathsf M_k(r)(B(r)v)
\le C_k\lambda(r)\mathsf M_{k+5}(r)(v),
\tag{15}
$$

where a sufficient majorant is

$$
\lambda(r)=
\sqrt{\varepsilon/r}+\sqrt{h/r^3}
+\varepsilon/r+h/r^5+\varepsilon^2/r^3+\varepsilon.
\tag{16}
$$

The terms in (16) can be checked directly. Scalar cubic terms have an even factor by the exact odd involution. Their energy sizes $r\sigma\varepsilon^2$ and $r\sigma^3$, divided by $hr$, give the first two terms. Scalar quartics give $\varepsilon^4/(hr)=\varepsilon/r$. The leading finite-fiber fluctuation gives $\sigma/r+\varepsilon$. For the nonlinear root terms, the quantity entering the scalar energy root has moment size at most

$$
|\delta J|+|H_2|+|hF_{\mathrm{central}}|
\lesssim h+r^2\varepsilon^2.
\tag{17}
$$

Its squared term in logarithmic radial evolution is bounded by

$$
\frac{(h+r^2\varepsilon^2)^2}{hr^5}
\le C\left(h/r^5+\varepsilon^2/r^3+\varepsilon/r\right).
\tag{18}
$$

Higher retained root powers gain the small factor $h/r^4+\varepsilon^2/r^2$. The finite quantum terms after the symmetric first-order cancellation have the same majorant, starting with $h/r^5$. Smooth higher weighted coefficients add bounded factors, or positive powers of $r$. Differentiating the fixed polynomial operators in a normalized moment commutator retains these bounds because their scaled commutators are bounded. This establishes (15) for the finite ladder used here.

Two different integrals are needed:

$$
q_h:=\int_{r_1}^{2\delta}\lambda(r)\,\frac{dr}{r}
\le Ch^{3/40},
\qquad
\varepsilon^{-1/2}\|\lambda\|_{L^2(dr)}
\le C\sqrt{|\log h|}.
\tag{19}
$$

For the first bound, the potentially largest contributions are $\sqrt{\varepsilon/r_1}=h^{3/40}$ and $h/r_1^5=h^{1/12}$. For the second bound, the mixed cubic term gives the logarithm. The $h/r^5$ and $\varepsilon^2/r^3$ contributions are respectively $O(h^{1/120})$ and $O(h^{1/24})$. Thus they do not introduce an adverse power of $h$ into the stationary residual.

## Eight Duhamel correction

Write the prescribed normalized entry amplitude as $v_*$. Define exactly nine terms on the common finite moment domain:

$$
\begin{aligned}
v_0(r)&=U_2(r,r_1)v_*,\\
v_{j+1}(r)&=-i\int_{r_1}^rU_2(r,s)B(s)v_j(s)\,\frac{ds}{s},
\qquad 0\le j\le7,\\
v^{[8]}(r)&=\sum_{j=0}^8v_j(r).
\end{aligned}
\tag{20}
$$

Equations (14)--(19) give, for the fixed seminorms needed,

$$
\mathsf M_k(r)(v_j(r))\le C_{k,j}q_h^j.
\tag{21}
$$

This is proved by eight successive finite integrals, using five additional factors at each step. It neither asserts convergence of an infinite Dyson series nor invokes a self-adjoint extension of a cubic or higher polynomial differential operator.

The logarithmic transport defect of (20) is exactly the last insertion $Bv_8$, up to the Taylor remainder already counted. If the flux variable in (9) is $u=\sqrt\varepsilon\,v^{[8]}$, then $Q_h^{-1}u$ has measure (2). The original-energy norm of this last insertion is bounded by

$$
\begin{aligned}
\|\mathcal E_{\mathrm{Dyson}}\|
&\le Cq_h^8\varepsilon^{-1/2}
\|\lambda\|_{L^2(dr)}\\
&\le Ch^{3/5}\sqrt{|\log h|}.
\end{aligned}
\tag{22}
$$

The factor $\varepsilon^{-1/2}$ follows from the full stationary normalization: $hD_r-A_h$ contributes $hB/r$, $Q_h^*$ contributes $r$, the amplitude contributes $\sqrt\varepsilon$, and the conversion to original energy contributes $\varepsilon^{-4}$. Since $h=\varepsilon^3$, their product is $\varepsilon^{-1/2}$ in the $L^2(dr)$ norm. Omitting this factor would give an incorrect residual budget.

Combining (11), (13), and (22) gives (4) in the physical chart. The compact bounded $O(h^2)$ graph remainder contributes $O(\varepsilon^2\sqrt{\varepsilon/r_1})$, which is smaller than the displayed terms.

## Cone cutoff

Every term in (20) has bounded finite moments by (21). Smooth cutoffs to a smaller fixed scaled cone therefore have tails bounded by a fixed power of $\kappa(r_1)=h^{3/20}$. The radial moment follows by differentiating the finite integral formula, or by its first-order equation: relative to the central radial momentum, its controlling parameters are

$$
\frac h{r_1^4}+\frac{\varepsilon^2}{r_1^2}
=O(h^{4/15}).
\tag{23}
$$

This also proves outgoing radial microlocalization to any one fixed required power, using only finitely many differentiated moments. It is not inferred from a small undifferentiated residual.

For example, 32 extra moments give a cone-tail bound $O(\kappa(r_1)^{32})$. Even the deliberately crude original-energy estimate $\varepsilon^{-4}\kappa(r_1)^{32}\sqrt{\varepsilon/r_1}$ is $O(h^{85/24})$. The finite differential graph and commutator factors needed here consume fewer than this margin; the allotted finite moment ladder includes them. Thus cone, compact-chart, and equivariant cutoffs can be imposed with error $o(h^{1/3})$. The factorization and its parametrix are used only after these cutoffs. There is no asserted outgoing root on an illegal angular sideband.

## Switch collar

Suppose a prepared inner tube $W_{\mathrm{in}}$ is available on an overlap $[r_1,2r_1]$. The required input is its actual outgoing microlocalization there, its bounded entry seminorms (3), and an actual original-energy residual $e_{\mathrm{in}}=(T_h-x)W_{\mathrm{in}}$. A bulk residual estimate without the microlocal and boundary information is insufficient.

Set $u_{\mathrm{in}}=Q_hW_{\mathrm{in}}$, and choose (20) to have the same flux datum at the start of the overlap. On this collar, factorization gives

$$
(hD_r-A_h)u_{\mathrm{in}}
=Q_h^{-*}\left(\varepsilon^4e_{\mathrm{in}}-R_{4,h}W_{\mathrm{in}}\right).
\tag{24}
$$

For the comparison alone, extend the actual tangential symbol $A_h$ smoothly and self-adjointly outside the compact cone. For each fixed $h$, this is a bounded self-adjoint tangential operator and its radial evolution is $L^2$ unitary. No moment property of that exact evolution is used. Applying its elementary Duhamel estimate to $u_{\mathrm{in}}$ and the explicitly constructed finite sum gives

$$
\sup_{r_1\le r\le2r_1}
\|u_{\mathrm{out}}-u_{\mathrm{in}}\|
\le C\varepsilon r_1^{-1/2}
\left(\|e_{\mathrm{in}}\|+\|e_{\mathrm{out}}\|
+h^{13/24}\right).
\tag{25}
$$

Here the norms on the right are over the collar. The factors are $h^{-1}$ from Duhamel, $r_1^{1/2}$ from Cauchy--Schwarz in $r$, $r_1^{-1}$ from $Q_h^{-*}$, and $\varepsilon^4$ from the energy scaling.

Choose a switching cutoff with derivative $O(r_1^{-1})$. In flux variables its leading current is $\varepsilon^{-4}Q_h^*h\chi'(u_{\mathrm{out}}-u_{\mathrm{in}})$. Its norm is at most $C\varepsilon^{-1}r_1^{1/2}$ times the left side of (25). Therefore

$$
\|e_{\mathrm{switch}}\|
\le C\left(\|e_{\mathrm{in}}\|+\|e_{\mathrm{out}}\|
+h^{13/24}\right)+o(h^{1/3}).
\tag{26}
$$

The finite full pseudodifferential commutator has the same estimate: commuting the elliptic factors and their parametrices past the radial cutoff adds the small parameters in (6), and the fixed graph moments control the resulting terms. This is a collar estimate for the complete current. It requires no separate assertion that matching values automatically matches second-order conormal data.

## Dependency and boundary

The outer result uses the actual weighted-four principal vanishing, the absence of an unremoved order-$h$ core matrix constant, the exact outgoing central phase, the accepted full quadratic forward moment bound, and the actual prepared entry seminorms. The weighted symbol, finite implicit root, four-step factorization, fifth-degree Taylor remainder, and eighth Duhamel correction are explicitly accounted for above. The separate [prepared inner construction](prepared-inner-finite-transport.md) supplies its residual and boundary/microlocal estimate on the full overlap. The assembled physical source and detector conclusion is recorded in [the target-height response](target-height-compact-core-response.md).

No conclusion here identifies a compact source, proves its centered graph bound, computes reflection from the subsequent excursion, or supplies a real-axis radiation Gram. Those statements do not follow from the outer factorization alone.
