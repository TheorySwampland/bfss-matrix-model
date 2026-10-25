# Binary positive high frequency extraction

Date: 2026-10-25. Batch: 108. The [entry](../ENTRY.md) was read fully, together with current next step 2. The actual normalized positive-window extraction has a first center derivative on every parent eigenvector. Its norm is controlled by the complete physical charge orbit and the available parent spatial moment. Consequently the center frequency cutoff may grow without bound. The proof uses the actual charge graph of the bare quadratic extraction, the specified normal-form evolution, and the proper kernels and exact Gram of the bounded fast graph. It does not apply the derivative-losing Hamiltonian defect to an unbounded-momentum test.

The child window remains fixed. This is a momentum graph improvement, not an improvement of the available spatial exponent. These deductions await independent review.

## Actual map and result

Use the [positive exterior column](binary-positive-exterior-column.md), writing

$$
I_R=J_R\mathcal U_R^*W_R,\qquad
W_R=ZN,\qquad
J_R=(I_q+X_R)(I+X_R^*X_R)^{-1/2}.
\tag{1}
$$

The proper neutral column $W_R$ includes the entire response, child cutoff and finite positive Gram. It is isometric on the complete finite positive child window $P$. The full fast column $J_R$ is isometric on the intrinsic child cone. All maps are the actual family constructed there; no replacement by a fixed-radius map is made.

Let $H_{\rm phys}\psi=\lambda\psi$, with $\psi\in D(H_{\rm phys})$ and $0\le\lambda\le E_*$. Write $\rho=\langle X\rangle$ for the full physical radius and let $Q_\alpha$, $1\le\alpha\le16$, be the actual self-adjoint physical charges. For a fixed weight $b\ge0$, retain the entire charge orbit in

$$
\mathfrak M_b(\psi)
=\|\rho^b\psi\|
+\left(\sum_{\alpha=1}^{16}\|\rho^bQ_\alpha\psi\|^2\right)^{1/2}.
\tag{2}
$$

Assume this quantity is finite. The charges strongly commute with $H_{\rm phys}$, so every nonzero $Q_\alpha\psi$ is an actual eigenvector at the same energy. In particular the accepted positive SU(3) moment theorem supplies (2) for every $b<5/2$, with its stated uniformity on bounded positive-energy intervals.

Fix a smooth annular $\eta_R(C)=\eta(C/R)$ supported in $8<r/R<B$, and extend the localized coefficient by zero only after applying this multiplier. Then

$$
\boxed{
\|\eta_RI_R^*\psi\|+\|p_C(\eta_RI_R^*\psi)\|
\le C_{W,b,E_*,\eta}R^{-b}\mathfrak M_b(\psi).
}
\tag{3}
$$

No center momentum projection appears in (3). Thus for every $L\ge1$,

$$
\boxed{
\|\mathbf1_{\{|p_C|\ge L\}}\eta_RI_R^*\psi\|
\le C_{W,b,E_*,\eta}R^{-b}L^{-1}\mathfrak M_b(\psi).
}
\tag{4}
$$

In particular $L=R^\sigma$ is allowed for every fixed $\sigma>0$. The upper tail is then $O(R^{-b-\sigma})$ in this norm, including frequencies above the construction's internal scale $R^{1/2}$. That scale caps the correction kernels, not the coefficient in (3).

## Bare physical charge extraction

The actual [numerical retained graph](su3-numerical-retained-graph.md), equations (11)–(13), gives for the normalized bare quadratic embedding $J^{\rm bare}$

$$
\|(J^{\rm bare})^*v\|_{D(S_\alpha)}
\le C\|v\|_{D(Q_\alpha)},\qquad
S_\alpha^2=H_2+T_C.
\tag{5}
$$

Its proof retains the actual normal connection, density, coarse Gauss action, fast section phase and full child charge. It has no center cap and no child spectral projection. It applies on a genuine physical annulus and normal tube after a scalar physical cutoff.

This is the same quadratic fast ground line as $I_q$. The [explicit section calculation](su3-explicit-fast-vacuum-derivative.md), equations (3)–(7) and (15), fixes its positive-overlap section. The Kato section used in (1) differs, if the conventions differ, by a scalar unit phase with slow derivatives $O(r^{-1})$: both are sections of that same line, and both section derivatives have that bound. Multiplication by this phase preserves (5), up to a fixed constant. Distinct fixed outer cut profiles change the section and its required derivatives by exponentially small Gaussian tails. Such a difference is included in the graph error below. No unidentified neutral matrix change of frame is used.

Choose a smooth gauge-invariant physical cutoff $\tau_R$, equal to one on the support of $I_q\mathcal U_R^*W_R\eta_R$. Its center support is a fixed larger annulus, its child support is a fixed larger multiple of $K=R^{1/4}$, and its fast support is a fixed slightly larger normal collar. The exact normal foot supplies

$$
\|\nabla_X\tau_R\|_\infty
\le C(R^{-1}+K^{-1}+1)\le C,\qquad
\rho\asymp R\quad\hbox{on its support}.
\tag{6}
$$

The normal-form evolution has finite propagation in the slow coordinates and velocities estimated below, so these strict support plateaus can be fixed before applying it. The fast cutoff is one on the complete cut quadratic section. The product rule on the maximal physical charge domain gives

$$
Q_\alpha(\tau_R\psi)
=\tau_RQ_\alpha\psi+[Q_\alpha,\tau_R]\psi,\qquad
\|\tau_R\psi\|_{D(Q_\alpha)}
\le CR^{-b}\mathfrak M_b(\psi).
\tag{7}
$$

Consequently $h=I_q^*\tau_R\psi$ has $\|h\|+\|S_\alpha h\|\le CR^{-b}\mathfrak M_b(\psi)$. Since the full child Hamiltonian is nonnegative,

$$
\|p_Ch\|\le\sqrt2\|S_\alpha h\|.
\tag{8}
$$

The child derivative needed below is also controlled, with its actual localization cost. On the support $|B|\le CK$, the linear child Yukawa term has norm at most $CK$, while the child quartic potential is nonnegative. Therefore

$$
\|p_Bh\|^2
\le2\|S_\alpha h\|^2+CK\|h\|^2.
\tag{9}
$$

This is a localized form inequality. It is not the false global domination of child kinetic energy by $H_2$.

## Center derivative through the normal-form evolution

The exact generators are those of [the completed normal form](binary-fifth-order-normal-form.md), equations (5), (7)–(9), (12) and (14). Its coordinate generator is $G=i[L,Q]/2$, with

$$
Q=-2/m+\tfrac12 B\cdot A(C)B,\qquad
A=m^{-3}(I-3ee^{\mathsf T}).
$$

On a fixed larger annulus, after the actual proper spatial cutoffs, write each generator in symmetric first-order form with center velocity $a_C$, child velocity $a_B$ and Hermitian multiplier $V$. The displayed formulas give the sufficient bounds

$$
\begin{array}{c|c}
\hbox{coefficient}&\hbox{bound on }|B|\le CK,\ K=R^{1/4}\\ \hline
a_C&R^{-2}\\
a_B&R^{-3}K+R^{-5}K^3+R^{-5}\\
\partial_Ca_C&R^{-3}\\
\partial_Ca_B&R^{-4}K+R^{-6}K^3+R^{-6}\\
\partial_Ba_C&R^{-2}K^{-1}\\
\partial_Ba_B&R^{-3}+R^{-5}K^2\\
V&R^{-3}+R^{-5}K^2
\end{array}
\tag{10}
$$

The bound for $\partial_Ba_C$ includes the derivative of the child cutoff and is deliberately larger than the uncut polynomial derivative. Derivatives of $V$ and the coefficient divergences have the corresponding extra factor $R^{-1}$ or $K^{-1}$. Moving $K(C)$ contributes the factor $K/r$, so it obeys the same bounds. The child matrix part is retained in these inequalities.

For the anisotropic first-derivative norm

$$
\mathcal N_R(u)^2
=\|u\|^2+\|p_Cu\|^2+K^{-1}\|p_Bu\|^2,
\tag{11}
$$

the standard differentiated energy identity for these symmetric first-order evolutions gives

$$
\mathcal N_R(\mathcal U_Ru)
+\mathcal N_R(\mathcal U_R^*u)
\le C\mathcal N_R(u).
\tag{12}
$$

Here is the coefficient accounting. The equation for $p_Cu$ couples to $K^{-1/2}p_Bu$ with coefficient $K^{1/2}\partial_Ca_B$; the reverse equation couples to $p_Cu$ with coefficient $K^{-1/2}\partial_Ba_C$. Both are uniformly bounded, and tend to zero by (10). The two diagonal derivative coefficients and the differentiated multipliers are bounded as well. The principal Hermitian part cancels from the norm derivative. Gronwall on the fixed unit time interval proves (12) first on the smooth core and then by closure. Multiplication by a fixed radial weight has commutator $O(a_C/r)$ and preserves the same estimate. No bounded input center momentum is used.

The [positive neutral-charge calculation](binary-positive-neutral-charge.md), equations (11)–(15), gives

$$
W_R^*W_R=I,\qquad
\|\partial_CW_R\|\le Cr^{-6+q/2},
\qquad
Q_{2,\alpha}W_R-W_Rq_\alpha=O(r^{-5+q/2}).
\tag{13}
$$

All center Clifford operators commute with $W_R$ exactly. In particular $W_R^*$ and its center derivative take the right side of (12) into the ordinary center $H^1$ norm. Equations (7)–(13), and the exact cutoff identity preceding (6), prove (3) with $J_R$ replaced by $I_q$.

## Full fast graph and exact Gram

It remains to retain the actual complementary fast output in (1). Put $E_R=J_R-I_q$ and let $p_C^{\rm hor}=-i\nabla_C^{\rm hor}$ be the covariant horizontal center momentum on the physical output chart. The [global exterior construction](binary-positive-exterior-column.md), equations (9)–(14), gives properly supported graph kernels with actual radial small parameter $r^{-3/4}$, internal center and child momentum scales $r^{1/2}$, and exact positive Gram. Its weighted kernel argument also gives the following first-derivative consequences, for each fixed weight $s$:

$$
\begin{aligned}
\|r^{s+3/4}E_Rr^{-s}\|
+\|r^{s+3/4}(p_C^{\rm hor}E_R-E_Rp_C)r^{-s}\|
&\le C_s,\\
\|r^{s+1/4}p_BE_R^*r^{-s}\|
&\le C_s.
\end{aligned}
\tag{14}
$$

Physical weights in this formula mean the actual center radius of the normal foot. They are comparable to $\rho$ on the graph's output chart.

For clarity, (14) uses coefficient derivatives of one proper kernel, not a bound on a differentiated unknown input. In the center commutator the two momentum factors from differentiating its output and input cancel. The remaining derivative differentiates a radial coefficient, a moving cutoff or a normalized fast section. Each has its existing fixed differentiated kernel bound; a derivative of a moving momentum plateau costs its bounded Euler multiplier divided by $r$. The normal connection differentiates finite oscillator words with bounded coefficients. The resulting weighted Schur estimate retains the factor $r^{-3/4}$. The child output derivative costs at most the internal cap $r^{1/2}$, giving the second line of (14).

The exact Gram is included. If $A=X_R^*X_R$, every differentiated term of the convergent series for $(1+A)^{-1/2}-1$ contains one differentiated $A$ and the remaining bounded factors. The series converges in each indicated weighted kernel norm for large $R$. The first graph factor retains its $r^{-3/4}$ gain. Its child output retains the outer proper plateau; differentiation costs the same child momentum scale. The literal boundary buffers already established for this exact series justify integration by parts before zero extension. Gaussian differences between the two fixed quadratic cut profiles are smaller than every power and obey the same estimates.

The parent's [physical derivative theorem](physical-eigenstate-momentum-tail.md), equation (PM3) with $m=1$, gives

$$
\|\rho^{b-1/2}\partial_X\psi\|
\le C_{b,E_*}\|\rho^b\psi\|.
\tag{15}
$$

The actual normal-foot differential and density estimates transfer this to the horizontal center derivative on the chart. Its connection and density corrections are bounded by ordinary physical derivatives and $r^{-1}$ times the vector. In particular the apparent center derivative of a fast fiber does not introduce a new unweighted parent derivative.

Adjunction in (14), followed by (15), now proves

$$
\begin{aligned}
\|r^bE_R^*\psi\|&\le CR^{-3/4}\|\rho^b\psi\|,\\
\|r^bp_CE_R^*\psi\|&\le CR^{-1/4}\|\rho^b\psi\|,\\
\|r^bp_BE_R^*\psi\|&\le CR^{-1/4}\|\rho^b\psi\|.
\end{aligned}
\tag{16}
$$

For the middle line the only derivative on $\psi$ costs $r^{1/2}$ in (15), while the graph gains $r^{-3/4}$. The commutator term in (14) is smaller. These are full graph estimates, not a discarded small $L^2$ correction.

To apply (12), insert a larger coefficient annular cutoff before $\mathcal U_R$, equal to one on the backward propagation of $\operatorname{supp}(W_R\eta_R)$. Finite propagation makes this exact. Equations (16) bound its anisotropic norm, and derivatives of this cutoff cost $R^{-1}$. Consequently

$$
\|\eta_RW_R^*\mathcal U_RE_R^*\psi\|_{H_C^1}
\le CR^{-b-1/4}\|\rho^b\psi\|.
\tag{17}
$$

Combining (17) with the bare estimate proves (3). The argument starts from actual charge-domain vectors and the weighted Cartesian derivative (15); it proves the coefficient derivative instead of assuming it. It retains the whole Gram series and every fast complementary component.

## Remaining derivative-loss issue

The result controls the entire extracted coefficient at first center derivative and gives (4) for an arbitrary growing upper cap. It does not strengthen $b<5/2$, select a threshold harmonic branch, control the physical orthogonal complement of $I_R$, or make the constants uniform in a growing child window.

There is also a precise distinction from lowering the stationary forcing order. The established full Hamiltonian defect still only asserts

$$
\|D_Rg\|
\le C\sum_{|\mu|\le J}\|r^{-\gamma}p_C^\mu g\|,
\qquad J>2,\quad\gamma>5.
\tag{18}
$$

Its adjoint is an $H_C^{-J}$ source. A high-frequency inverse of $T_C+E-\lambda$ has order minus two, so (18) alone leaves order $J-2$ and cannot be applied as an $L^2$ source bound above an unbounded cap. The newly proved single derivative of the actual extraction does not convert that source into $H_C^{-1}$.

A concrete next reduction is the literal first-order identity

$$
\mathcal R_\alpha
=Q_\alpha I_R-I_R(q_\alpha+\kappa_\alpha\cdot p_C).
\tag{19}
$$

The neutral factor of (19) is already a bounded multiplier by (13). What remains for a stronger stationary source theorem is to estimate the complete physical fast-graph and normal-form contribution to (19), including the right charge action and all matrix principal coefficients, in a first-order source norm. Then the Hamiltonian defect can be factored through the two actual charge actions. Equations (14)–(17) provide the necessary first derivative of the current eigenvector on the adjoint side; they do not silently identify (19) with its neutral factor. This identifies the remaining finite-order source problem while closing the previously uncontrolled positive-window upper momentum tail.
