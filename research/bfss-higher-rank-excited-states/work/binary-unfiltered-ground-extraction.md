# Binary unfiltered ground extraction

Date: 2026-10-25. Batch: 108. The [entry](../ENTRY.md) and current next-step item 2 were read fully. The actual parent derivative estimate and the joint valuation of the physical source remove the center energy filter from the fixed ground-channel extraction. The proof uses each source coefficient with its own differential order; it does not convert the aggregate negative-Sobolev estimate into an $L^2$ estimate.

The new inputs are the [physical eigenstate derivative estimate](physical-eigenstate-momentum-tail.md) and the [joint remainder valuation](binary-joint-remainder-valuation.md). The actual global column, its source identities, and its moving parameter domains are those of the [global ground construction](binary-global-ground-column.md) and [moving response symbol](binary-moving-response-symbol.md). The stationary division and parent moment inputs are retained from [stationary ground extraction](binary-stationary-ground-extraction.md).

## Result

Fix $8/9<\alpha<1$ and one global ground column $\mathcal I=\mathcal I_{R_*}$, with its onset chosen once large enough for the finite weighted derivative family below. Keep this map fixed throughout. Write

$$
h=-\tfrac12\Delta_C+a_{R_*}A,\qquad A=G\mathcal MG>0,
\qquad m=\sqrt{3/2}|C|,\qquad
\rho_c=\langle C\rangle,\quad \rho_p=\langle X\rangle.
\tag{UGE1}
$$

Suppose $H_{\rm phys}\Psi=E\Psi$, $E>0$, and put $g=\mathcal I^*\Psi$ on $|C|>R_*$. Then

$$
\boxed{
\|\rho_c^t g\|<\infty
\qquad\text{for every }0\le t<2+\frac92\alpha.
}
\tag{UGE2}
$$

There is no center energy or momentum filter in (UGE2). The concrete choice $\alpha=17/18$ gives every $t<25/4$. Given any requested $t<13/2$, one may choose $\alpha$ sufficiently close to one first; this remains a statement about the resulting fixed map, not coherence of a changing family of maps.

More precisely, for any parent moment $0\le b<5/2$ and any

$$
\mu<\frac12+\frac92\alpha,
\qquad 1\le\sigma:=\mu+b<8,
\tag{UGE3}
$$

the conclusion holds at $t=\sigma-1$, with a bound by $C\|\rho_p^b\Psi\|$. Constants may depend on the fixed map, energy, strict weights and finite derivative orders. They are not uniform over the entire parent point spectrum. A smooth inner localization of $g$ also has its first and second ordinary center derivatives at this same weight.

## Physical derivative graph

The new parent estimate supplies, for every fixed $L$,

$$
\sum_{|\nu|\le L}
\|\rho_p^{b-|\nu|/2}\partial_X^\nu\Psi\|
\le C_{L,b,E}\|\rho_p^b\Psi\|.
\tag{UGE4}
$$

The derivative is Cartesian and acts on the entire physical spinor. No charge or channel projection is present in this premise. The accepted parent moment theorem gives its hypothesis for every $b<5/2$ in the actual SU(3) problem.

We need to transport (UGE4) through the actual extraction. On the binary tube, use the exact physical chart pullback, including the positive half-density and the fermionic gauge action. Its slow coordinate derivatives are bounded combinations of physical derivatives of no greater order, with lower-order matrix and density terms. The first derivative of the coordinate map is bounded; its higher fixed derivatives have the inverse-radius factors furnished by the homogeneous normal chart and its uniformly separated inverse matrices. The fast normal coordinate is restricted to the fixed tube, and $|B|\lesssim K=m^\alpha\ll m$. Thus physical and foot radii are comparable at each output point, and the chart transfers (UGE4) to the joint slow derivatives in $(C,B)$, with the same half-power cost per derivative. This uses the full coordinate chain rule; $p_C$ is not identified with one Cartesian parent momentum.

The normalized finite fast source sections and their fixed source enlargements have differentiated slow norms bounded by inverse powers of $m$. Differentiating a normalized Gaussian or finite oscillator word introduces bounded finite oscillator moments and a factor $m^{-1}$; the actual separated Clifford projections and Kato maps have the same differentiated bounds. Their fast normal collars are exponentially small after each fixed derivative. Taking a partial inner product with these sections therefore preserves the graph in (UGE4).

## Bounded graph and exact Gram transport

The full fast graph also preserves this graph. Its properly supported kernels have spatial scales $m$ in $C$, $K$ in $B$, and momentum caps $\Lambda=m^{(3\alpha+1)/2}$. A commutator with an ordinary slow derivative differentiates the coefficients and the moving cutoff symbols. In the sum of input and output derivatives the Fourier phase terms cancel. Hence a center commutator costs $m^{-1}$, and a child commutator costs at most $K^{-1}$ or $m^{-1}$. Both are smaller than the allowed half-power derivative cost.

The actual finite fast profiles remain at the output base point, so their differentiated terms are precisely the partial-inner-product terms just described. Rescaled Schur estimates, with the fixed radius conjugations, control the resulting operators. This includes the common inner buffers and every proper kernel cutoff.

The exact bounded positive normalization is not replaced by a finite matrix. For $X=X_R^f$, use the convergent series for $(1+X^*X)^{-1/2}$. Each prescribed derivative commutator is the convergent sum of products with that derivative assigned to one or more factors. The number of assignments is polynomial in the series index, while the small operator norm gives geometric decay. The same proof works after the finite weight conjugations required here. Choose the fixed onset once for this finite family. The exact remainder consequently preserves the derivative graph and retains the common left and right boundary buffers; no small boundary tail is cut to create a new domain.

The normal-form unitary is a finite-time first-order evolution. Its actual child velocities are $O(m^{-3}\rho_B+m^{-5}\rho_B^3+m^{-5})$ and its center velocities are $O(m^{-2}+m^{-4}\rho_B^2)$ on $\rho_B\lesssim K$. The complete flow preserves comparable radius, and all its needed differentiated coefficients are bounded. The chain rule only mixes joint slow derivatives of total order no greater than the original order. The symmetric half-density and neutral matrix transport add bounded lower-order terms. Thus it preserves the same graph, including derivatives in $B$ generated by a center derivative of the coordinate change.

These facts give the following precise transport statement for the full adjoint fast map $\mathcal F^*$ and for every fixed finite source extraction $\mathcal B_\ell^*$ occurring in its Hamiltonian defect:

$$
\boxed{
\sum_{|\eta|\le L}
\|\rho_c^{b-|\eta|/2}\partial_{C,B}^\eta
\mathcal B_\ell^*\Psi\|
\le C_{L,b,\ell}\|\rho_p^b\Psi\|.
}
\tag{UGE5}
$$

Here the norm includes all remaining child variables. The complete source enlargement is fixed and finite. For the exact normalization remainders the statement is an operator graph bound, obtained from the convergent series, rather than a truncation of the output. Nonlocal products use weighted kernel bounds; no common spatial support is assigned to their two endpoints.

The final moving maps $T(C)$, $D(C)=G-aY(C)$ and the finite ground Gram $N(C)$ have bounded center derivatives, with the stated inverse-radius factors. Therefore (UGE5) also proves the initial, weaker regularity

$$
\sum_{|\eta|\le L}
\|\rho_c^{b-|\eta|/2}\partial_C^\eta g\|
\le C_{L,b}\|\rho_p^b\Psi\|
\tag{UGE6}
$$

on every smooth inner localization. In particular all literal inner currents below are actual $L^2$ functions. The improvement of their spatial weight comes from the source estimate next, not from (UGE6) alone.

## Termwise adjoint source

Let $\mathfrak E=H_{\rm phys}\mathcal I-\mathcal I h$. After left-ordering the finite center derivatives, a finite source term has the form

$$
\mathcal B_\ell A_{\ell,\eta}(C)p_C^\eta u,
\qquad
\|\partial_C^k A_{\ell,\eta}(C)\|
\le C_k m^{-k}w_{\ell,\eta}(m).
\tag{UGE7}
$$

The column $A_{\ell,\eta}$ already contains the literal child derivatives applied to the complete ground or response source. Its norm is into the full child coefficient space. It is not a ground-output compression.

The adjoint of (UGE7) is $p_C^\eta(A_{\ell,\eta}^*\mathcal B_\ell^*\Psi)$. In each product-rule term, $k$ derivatives fall on the column and at most $|\eta|-k$ on the extracted parent vector. Equations (UGE5) and (UGE7) show that the required radius charge is at most

$$
m^{|\eta|/2}w_{\ell,\eta}(m).
\tag{UGE8}
$$

A derivative falling on the column improves this bound: its factor $m^{-k}$ replaces a possible $m^{k/2}$ parent cost. This is the termwise conversion that the high-order negative-Sobolev estimate alone could not justify.

The companion joint valuation proves

$$
\sum_{\eta}m^{|\eta|/2}
\|\partial_C^k A_\eta^{\rm ret}(C)\|
\le C_km^{-5-k}
\tag{UGE9}
$$

for the complete retained ground remainder. It uses the actual joint count $d+2(j_B+j_C)\le n+1$, the nonlinear deficit, the complete through-five cancellation, scalar odd-momentum parity, and the exceptional static force and vacuum factors. The allowed borderlines are $m^{-6}p_C^2$ and $m^{-7}p_C^4$, both of which cost $m^{-5}$ under (UGE8). No unspecified maximum differential order is charged to their sum.

The remaining slowest term is the actual moving proper ground cutoff. Its first-order coefficient is $m^{-1}K^{-s}$, $s<9/2$, so (UGE8) gives

$$
m^{-1/2}K^{-s}.
\tag{UGE10}
$$

The response parameter current is better than order five after this charge; its multiplier and homological terms are also better. The retained response remainder is $O(m^{-15/2+\epsilon})$ under the joint valuation. The separate finite ground Gram current has the extra squared ground tail and is better than five. All of these statements retain the complete response and its continuous-child output.

## Cap and nonlocal remainder

Child-cap source tails already have arbitrary fixed inverse powers from the actual ground and moving response derivative tables. Their prescribed finite center derivatives retain this property. A finite half-derivative charge in the adjoint is paid by choosing that source power in advance.

For the internal center caps one must instead keep the actual operator. A differentiated momentum transition at $\Lambda=m^\beta$, $\beta=(3\alpha+1)/2>1/2$, acting on an adjoint-extracted parent vector has the gain

$$
\Lambda^{-L}m^{L/2}=m^{-L(\beta-1/2)}
\tag{UGE11}
$$

by (UGE5). This pays every fixed polynomial source factor by choosing a sufficiently large but finite $L$. Derivatives of the moving symbol, supported in the same high-frequency transition, have their additional inverse-radius factors. The normal-form covariable shift is $o(\Lambda)$, so larger nested plateaus contain it. Proper kernel tails obey their weighted integration-by-parts estimates. Thus the omitted center frequencies are controlled after actual graph transport; an estimate for the Cartesian parent Fourier tail is not used as an identification of channel covariables.

The exact deep graph and positive-Gram source remainder has the phase-supported operator estimate $O(m^{-12})$ from the chosen depth. Its adjoint is estimated in that weighted operator norm. It is not multiplied by $m^{J/2}$. Its off-cap pieces are handled by (UGE11), and its boundary buffers retain their exact vanishing. Fast normal collars remain smaller than every prescribed power.

Combining (UGE8)--(UGE11) gives the full, unregularized source theorem

$$
\boxed{
\|\rho_c^{b+\mu}\mathfrak E^*\Psi\|_{\{|C|>2R_*\}}
\le C_{b,\mu,E}\|\rho_p^b\Psi\|,
\qquad \mu<\frac12+\frac92\alpha.
}
\tag{UGE12}
$$

The adjoint initially defined by exterior tests is now represented there by this weighted $L^2$ function. This conclusion uses the actual parent eigen-equation through (UGE4); it is not an operator bound on arbitrary physical $L^2$ input.

## Unfiltered stationary equation

Choose a fixed smooth radial $\zeta$ equal to zero below $2R_*$ and one above $3R_*$. The exact stationary identity is

$$
(h-E)(\zeta g)
=-\zeta\mathfrak E^*\Psi+[T_C,\zeta]g=:f.
\tag{UGE13}
$$

The inner current is now a compactly supported $L^2$ function by (UGE6). Equations (UGE12)--(UGE13) give $f\in L^2_\sigma$, $\sigma=b+\mu<8$, with norm bounded by $C\|\rho_p^b\Psi\|$. The [positive-energy division theorem](binary-center-positive-division.md) applies directly to $\zeta g$, with no spectral regularization:

$$
\|\rho_c^{\sigma-1}\zeta g\|
+\sum_{1\le|\eta|\le2}\|\rho_c^{\sigma-1}\partial_C^\eta(\zeta g)\|
\le C\|\rho_p^b\Psi\|.
\tag{UGE14}
$$

The compact inner remainder has every radius weight in $L^2$. Taking $b<5/2$ and $\mu<1/2+(9/2)\alpha$ proves (UGE2). The same argument without the parent moment input gives every $t<-1/2+(9/2)\alpha$.

For clarity, the full complementary forcing is still present. With $\Pi=\mathcal I\mathcal I^*$ and $q=(1-\Pi)\Psi$,

$$
\mathfrak E^*\Psi=\mathfrak E^*\mathcal I g+\mathfrak E^*q.
\tag{UGE15}
$$

The proof estimates their complete sum by applying (UGE4) to the actual eigenvector $\Psi$. It does not assume that $q$ separately satisfies an eigen-equation or the parent derivative ladder. The free-shell numerator in the division remains $f-a_{R_*}A\zeta g$, with its $L^2$-forced shell cancellation.

## Proper ground and high-frequency remainder

The previous stationary result proved, in the same fixed physical frame, that the corrected and uncorrected proper ground extractions differ by a vector of weight $b+q_0$ for every $q_0<19/4$. That is stronger than the weight in (UGE14). Consequently (UGE2) also holds for the actual uncorrected normalized proper ground extraction $(\mathcal I^{(0)})^*\Psi$.

In particular, if $\phi\in C_c^\infty(\mathbb R)$ is any fixed actual center spectral filter, its weighted bounded functional calculus gives

$$
\rho_c^t(1-\phi(h))g\in L^2,
\qquad 0\le t<2+\frac92\alpha.
\tag{UGE16}
$$

Thus the off-energy high-frequency remainder left by the earlier filtered argument is controlled at this weight. The filtered component retains its separately proved stronger range. This result does not assert rapid decay of the entire unfiltered coefficient to all orders.

## Scope

The filter is removed for the actual fixed-map ground extraction, with a half-power loss relative to the strongest filtered tail. The loss comes from the single center derivative in the moving proper child cutoff, acting on the parent derivative graph. The finite high-order canonical remainder does not impose the aggregate $J/2$ loss.

No changing-map coherence, separate complementary eigen-equation, channel completeness or point-spectrum exclusion is inferred. The full complementary parent vector and the remaining matching problem are not removed by this stronger ground-channel regularity. These new deductions await independent review.
