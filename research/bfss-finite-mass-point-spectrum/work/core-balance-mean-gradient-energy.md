# Energy cost of resolving the actual conditional balance mean

**Batch 86 continuation.** The [regressed calibration](core-balance-regressed-calibration.md) uses the controlled actual balance-observation bank without a scalar mean partition. The [graph-excess theorem](core-balance-graph-excess-calibration.md) gives a separate spectral variance-mixture constraint. Neither controls the actual conditional residual susceptibility or supplies the missing graph upper coefficient; the localization debit below remains valid.

A scalar observation that sorts the actual conditional balance mean into bins of width $\sqrt h$ has an exact form-energy debit proportional to $h$ times its weighted gradient energy. At the scalar well, when a small connected fourth-moment defect forces the mean roughness proved in the preceding batch, this debit has a strictly positive coefficient at scale $h$. It cannot be omitted while reusing the hypothesis $q_L=o(h)$ after that observation.

The original source energy is not bounded below by this observation cost. At native heat time $\tau/h$, a fixed $O(h)$ debit is an order-one source cost, so a heat comparison may still pay it. The result identifies the cost of a concrete mean-resolving construction, not a general prohibition on every heat route.

The accepted actual fourth-balance-moment bound also gives positive mass of conditional means at their natural $\sqrt h$ scale whenever the connected defect is small enough. This is a statement about the actual source measure; neither a Gaussian bosonic weight nor a Poincaré inequality is assumed. These batch-85 derivations are pending independent review.

## Actual source and weighted mean

Use the original native physical operator and complete covariance, possibly purified in an unchanged environment,

$$
L=-h^2\Delta+2\Phi+2U\ge0,\qquad
B=\Phi+2U,\qquad h=(N^2-1)^{-1},
\qquad \|\Psi\|=1,
\qquad e=q_L[\Psi].
\tag{1}
$$

The factorwise physical charge identities must actually hold. Let $p(y)=\|\Psi(y)\|^2$ and let $\sigma_y$ be its actual conditional fermion density. Define

$$
\mathfrak m(y)=\operatorname{Tr}\sigma_yB(y),\qquad
\mathcal M=\int p\,\mathfrak m^2,
\qquad
\mathcal D_m=\int p|\nabla\mathfrak m|^2,
\qquad X(y)=\mathfrak m(y)/\sqrt h.
\tag{2}
$$

The mean is gauge invariant. On the fixed bounded native cap, $B$ and its coefficient derivatives are bounded at each rank. For a regular actual input, on $\{p>0\}$ the conditional derivative formula is

$$
\partial_j\mathfrak m
=\operatorname{Tr}\sigma_y\partial_jB
+\frac2p\operatorname{Re}
\langle\partial_j\Psi,(B-\mathfrak m)\Psi\rangle.
\tag{3}
$$

This formula retains the conditional centering. It does not replace a variance-weighted derivative by the unweighted source energy. At fixed rank it proves finite weighted derivative energy when the input has the stated regularity: use the bounded multiplier $B-\mathfrak m$ and the actual $H^1$ norm. The product statements below can also be made by weighted form approximation; if the required weighted derivative energy is infinite, no finite form-energy bound is assigned to the corresponding observation.

The previous [local mean-current theorem](core-balance-local-mean-current.md#weighted-negative-norm-control) controls the coarse part of $X$ in the actual density's weighted gradient space. It does not bound $\mathcal D_m$ from above. The present argument uses its proved lower bound, rather than supplying the missing upper bound by a projection argument.

## Exact scalar observation cost

For a real scalar family $\{f_a\}$ with $\sum_a f_a^2=1$ and finite actual weighted derivative cost, the original physical charge product rule gives the exact source identity

$$
\boxed{\qquad
\sum_a q_L[f_a\Psi]
=e+h^2\int p\sum_a|\nabla f_a|^2.
\qquad}
\tag{4}
$$

The row $W\Psi=(f_a\Psi)_a$ retains the full source norm and covariance; it is not a replacement by independent branch states. Once the scalar functions are fixed, $W^*W=I$ on the original $L^2$ space. The form identity here concerns the actual inputs for which the displayed cost is finite; no uniform bound for all input vectors follows from a single density-weighted estimate.

For a profile partition $f_a(y)=\chi_a(X(y)/\delta)$, where $\delta>0$ and $\sum_a\chi_a(t)^2=1$, (4) becomes

$$
\boxed{\quad
\sum_a q_L[f_a\Psi]
=e+\frac h{\delta^2}
\int p\left[\sum_a|\chi_a'(X/\delta)|^2\right]
|\nabla\mathfrak m|^2.
\quad}
\tag{5}
$$

Thus the relevant quantity is the derivative speed of the actual profile partition, weighted against the actual mean roughness. It is not inferred from the number of branches alone.

A concrete partition genuinely sorts the mean into adjacent bins. For $k\in\mathbb Z$, set

$$
\chi_k(t)=
\begin{cases}
\cos\bigl(\frac\pi2(t-k)\bigr),&|t-k|\le1,\\
0,&|t-k|>1.
\end{cases}
\qquad
\sum_k\chi_k(t)^2=1,
\qquad
\sum_k|\chi_k'(t)|^2=\frac{\pi^2}{4}
\quad\text{a.e.}
\tag{6}
$$

At most two entries are nonzero at each position. The profiles are Lipschitz; the scalar charge product rule only needs their weak first derivatives. On the actual support, boundedness of $B$ makes only finitely many bins active at each rank. Their number is at most order $1+\|B\|_\infty/(\delta\sqrt h)$, but their total derivative cost is the exact expression below, independent of that count:

$$
\boxed{\qquad
\sum_k q_L\!\left[\chi_k\!\left(\frac{\mathfrak m}{\delta\sqrt h}\right)\Psi\right]
=e+\frac{\pi^2}{4\delta^2}\,h\mathcal D_m.
\qquad}
\tag{7}
$$

The cutoff functions in this construction depend on the actual conditional mean. They are fixed scalar multipliers once that mean has been chosen. The proof does not assert that their gradients satisfy the fixed native cutoff bounds used in the earlier two-temperature cover; equation (7) pays their actual gradients instead.

There is a norm-retaining phase version. For fixed real $t$, the actual physical vector $\Psi_t=e^{itX/\delta}\Psi$ obeys

$$
\boxed{\quad
\left(\frac{|t|\sqrt h}{\delta}\sqrt{\mathcal D_m}-\sqrt e\right)_+^2
\le q_L[\Psi_t]
\le
\left(\frac{|t|\sqrt h}{\delta}\sqrt{\mathcal D_m}+\sqrt e\right)^2.
\quad}
\tag{8}
$$

Indeed $Q_\alpha\Psi_t=e^{itX/\delta} [Q_\alpha\Psi+(t\sqrt h/\delta)c(E(\nabla\mathfrak m)e_\alpha)\Psi]$, and the added term has squared norm $t^2h\mathcal D_m/\delta^2$. The two triangle inequalities prove (8). The phase leaves every conditional fermion moment and the bosonic density unchanged, but it changes the actual derivative current and charge energy. It is not a construction of another low-energy source.

## Cost forced by the scalar-well moment constraint

Retain the actual connected fourth-moment defect $\mathcal W$ from [the conditional Gaussian-defect theorem](core-balance-gaussian-defect.md#actual-fourth-moment-defect). For a normalized actual sequence on shrinking scalar-well supports, with its scalar localization costs paid, assume

$$
r^2\to3,\qquad U\to4,\qquad
 e=o(h),\qquad \|B\Psi\|^2=O(h),\qquad
\mathcal W\le o(h).
\tag{9}
$$

These are the same actual hypotheses used for the previous mean-roughness theorem. Its conclusion is

$$
\liminf\mathcal D_m\ge D_*:=32(7-2\sqrt6)>0.
\tag{10}
$$

For every fixed bin width $\delta>0$, (7) therefore yields

$$
\boxed{\quad
\liminf\frac1h
\sum_k q_L\!\left[\chi_k\!\left(\frac{\mathfrak m}{\delta\sqrt h}\right)\Psi\right]
\ge\frac{\pi^2D_*}{4\delta^2}
=\frac{8\pi^2(7-2\sqrt6)}{\delta^2}.
\quad}
\tag{11}
$$

The same actual source cannot be assigned total post-observation energy $o(h)$ under this mean-resolving row. Equation (8) gives a corresponding lower bound $t^2D_*/\delta^2$ for $q_L[\Psi_t]/h$ when $t\ne0$.

A width $\delta_h\to0$ has the exact cost $\pi^2h\mathcal D_m/(4\delta_h^2)$. In particular it loses the original $o(h)$ form scale even more strongly. This is an actual energy-budget statement. It does not imply that the observed row has negligible projection on a low spectral interval: an energy lower bound alone does not control its spectral tail or Gram after projection.

At native heat time $\beta=\tau/h$, the extra source exponent contributed by (7) is

$$
\boxed{\qquad
\beta\left(\sum_kq_L[f_k\Psi]-e\right)
=\frac{\tau\pi^2}{4\delta^2}\mathcal D_m.
\qquad}
\tag{12}
$$

For fixed $\delta$ this is an order-one cost if $\mathcal D_m$ is bounded; no such upper bound is supplied here. Thus (11) prevents carrying over the $e=o(h)$ hypothesis for free, while leaving open a source bridge that explicitly pays the actual cost (12). A diverging cost need not be extensive unless its actual size is established.

## Actual mass outside a narrower mean tube

The stronger original-source module supplies a useful fourth-moment premise. Keep it explicit as

$$
\boxed{\qquad
\|B^2\Psi\|^2\le C_4h^2,
\qquad C_4<\infty.
\qquad}
\tag{13}
$$

For the original nonvanishing capped mass packet, this is the accepted [second constraint image bound](core-diffuse-position-energy.md), equation (1), after dividing by its actual retained norm. It is not assigned to an arbitrary low-energy factor or obtained from $\|B\Psi\|^2=O(h)$ alone.

Conditional scalar Jensen gives a fourth-moment bound for the actual local mean:

$$
\int pX^4
=\frac1{h^2}\int p\bigl(\operatorname{Tr}\sigma_yB\bigr)^4
\le\frac1{h^2}\int p\operatorname{Tr}\sigma_yB^4
\le C_4.
\tag{14}
$$

For any $a>0$, split $\int pX^2$ over $|X|\le a$ and its complement, then apply Cauchy–Schwarz on the latter. The exact actual-mass bound is

$$
\boxed{\qquad
\int_{|\mathfrak m|>a\sqrt h}p
\ge\frac{(\mathcal M/h-a^2)_+^2}{C_4}.
\qquad}
\tag{15}
$$

If $C_4=0$, (14) already forces $\mathcal M=0$, and the positive-well premise cannot hold; no division by zero is made.

More generally let the actual defect have a finite limiting upper coefficient $\limsup\mathcal W/h\le w_*<k_0$, where $k_0=8\sqrt6-8$. The preceding conditional-moment theorem gives $\liminf\mathcal M/h\ge k_0-w_*$. Thus

$$
\boxed{\quad
\liminf\int_{|\mathfrak m|>a\sqrt h}p
\ge\frac{(k_0-w_*-a^2)_+^2}{C_4}.
\quad}
\tag{16}
$$

For example $a^2=(k_0-w_*)/2$ gives the fixed positive lower mass $(k_0-w_*)^2/(4C_4)$. Neither coefficient is silently optimized or assumed small. A scalar observation supported in $|\mathfrak m|\le a\sqrt h$ must discard at least this mass when the displayed numerator is positive.

This is retained or discarded mass in the actual source density. For a mixed source row it is a trace-covariance statement, not a uniform lower bound on each input vector's Gram. Scalar multiplication leaves the conditional fermion state unchanged where the multiplier is nonzero, but reweights its spatial distribution; a small signed average $\mathcal W$ need not remain small in each selected branch without additional control.

## Domain and remaining control

The scalar phase and bin functions are gauge invariant because the actual conditional mean is. They preserve the native physical constraint. The charge product rule and IMS identity hold first for regular inputs and smooth profiles, then for the displayed Lipschitz profiles and finite weighted gradient by approximation on the actual source. No derivative of a fermion spectral projection is used. The resulting domain statement is source-specific, and no unproved form bound for $B\Psi$ or for a conditional projection is inserted.

The result gives two concrete limitations of localizing away the mean contribution: its natural-scale tail can have fixed actual mass, and an explicit mean-resolving scalar row pays an $h$-scale energy debit. It does not prove small unsmoothed $\mathcal M$ or $\mathcal W$, actual well avoidance, or a heat trace bound. The [current-transport theorem](core-balance-current-transport.md) separately retains the actual graph energy and non-Gaussian current response of the balance image. Further control of that response, or a complete source argument paying the observation cost, is still needed.

The own-unit entry was reread in full. Accepted inputs are the complete physical scalar product rule, the actual batch-84 mean-roughness theorem, batch-83 conditional moment inequality and original second constraint image bound at its stated scope. The scalar observation formula, exact bin and phase cost, and conditional mean-tail consequence are derived here. No other unit, forum, `AGENTS2.md`, old-note edit, shared metadata or commit is part of this work. The increasing-rank finite-mass point-spectrum question remains unresolved.
