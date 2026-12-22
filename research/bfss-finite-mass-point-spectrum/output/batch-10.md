# Tenth research batch

Date: 2026-10-12. **Physics Atlas #70 remains unresolved.** This batch proves a local 256-level count from persistence of one positive Dirichlet level across natural radii. It also transfers the actual eigenstate equation to physical block coefficients, with every source retained, and proves stronger weighted control of intrinsic fast feedback. The new deductions have not received a separate independent review.

## Target

The question remains whether exact positive eigenvalues occur at strictly increasing ranks with

$$
2N_j\varepsilon_j\longrightarrow\mu^2\in(0,\infty).
$$

No such sequence has been constructed, and no uniform exclusion for the full canonical operator has been proved. All rotation types, both fermion parities, and states without a positive radius moment remain in scope.

## Natural radius count

Let $\lambda_j(R)$ denote the ordered physical Dirichlet eigenvalues on the ball of radius $R$. The [new persistence theorem](../work/core-radius-flow.md) says that, for fixed $0<a\le b$, any indices $j_N\in\{1,\ldots,255\}$ satisfying

$$
a\le2N\lambda_{j_N}(R_1)
\le2N\lambda_{j_N}(R_0)\le b,
\qquad
\frac{R_1-R_0}{\sqrt N}\longrightarrow\infty
$$

force

$$
\boxed{\limsup_{N\to\infty}2N\lambda_{256}(R_1)\le b.}
$$

In particular this applies to $R_i=C_i s_N$, with $0<C_0<C_1$ and $s_N=\sqrt{N^2-1}N^{-1/6}$. No lower-cluster gap is assumed in this final statement. The level index may vary with rank.

The proof first treats a packet with indices $K+1,\ldots,J$ that remains in $[E_-,E_+]$, separated from lower levels by $g_{\rm lo}>0$ and from upper levels by $g=\Lambda-E_+>0$. Choose a collar of width $\ell$, and let $L=R_1-R_0-\ell$. Joint averaging of the first $J$ eigenvalue drops and their boundary pressure finds one radius where both are small. Comparing the inner and outer spectral subspaces in the charge form gives a uniform collar bound for every real charge direction and every normalized packet vector:

$$
\|\mathbf1_{\rm collar}Q_vH_D^{-1/2}w\|^2\le d^2,
\qquad
d^2=\frac{\alpha(1+E_+/g)}{E_-(1-\alpha/g)},
\qquad
\alpha=\frac{2\ell J E_+}{L}.
$$

The previous exact compression theorem supplies a completely leaking partner when $256\nmid(J-K)$. Its lower-cluster leakage is at most

$$
\eta=\frac{J^2E_+^2}{2E_-g_{\rm lo}^2L^2},
$$

or zero when $K=0$. Cutting off this partner in the controlled collar restores the Dirichlet form domain. The partner's exact interior equation, with its matrix potential retained, then yields the finite-radius inequality

$$
\boxed{
\Lambda\bigl[1-d^2-(\sqrt\eta+d)^2\bigr]
\le E_++\frac{2d^2}{\ell^2}.
}
$$

At mass energies and $\ell=\sqrt N$, $d^2=O(\sqrt N/(R_1-R_0))$ and $\eta=O(N/(R_1-R_0)^2)$. An isolated positive packet with a fixed upper mass gap therefore cannot persist unless its dimension is divisible by 256. This works at natural radii and does not estimate the Yukawa term by its norm.

To remove neighboring-gap hypotheses, suppose the 256th outer level stayed above $(b+\epsilon)/(2N)$. The clipped sum of the first 255 mass-scaled levels has a bounded total drop. On one of a fixed finite number of radius intervals, every clipped level changes very little. Empty intervals below $a$ and above $b$ then isolate a nonempty packet of dimension at most 255, contradicting the preceding result. A refinement above a separated $K$-dimensional lower cluster gives an explicit alternative: the seed level falls below $a/(2N)$, or 256 levels above that cluster fit below $(b+\epsilon)/(2N)$.

A [different construction](../work/core-propagation-count.md) reaches the same total-count conclusion through global finite propagation. Smooth functions of $\sqrt N Q_\alpha$ move norm only a distance of order $\sqrt N$, up to rapidly decreasing tails. A min--max constraint removes the near-zero global component of one inner-ball vector. Filter the remaining positive energy band, form its finite Clifford orbit, and average its rank-one operators. A nonzero eigenspace of that average has dimension divisible by 256 and remains localized inside the outer ball. Scalar IMS then supplies the Dirichlet trial space. This argument avoids boundary pressure and a gap between neighboring low levels.

Neither route proves the positive-level persistence premise. If an inner low level drops to zero on the mass scale as radius grows, the count conclusion need not follow. Nor is this an upper bound on the number of core levels: the lower bound on the 256th level needed for the earlier core-exclusion criterion remains unknown.

## Actual block equation

The [projected equation](../work/block-channel-equation.md) starts with the exact physical pair

$$
\Psi_0=\Psi,
\qquad \Psi_1=Q_v\Psi/\sqrt\varepsilon,
\qquad Q_v\Psi_j=\sqrt\varepsilon\,\Psi_{1-j}.
$$

The spinor $v$ is fixed on each discrete ordered-root branch. Localize both vectors by the same radial, root, and off-block cutoffs, transform by the exact slice density, and write $u_j=J\eta_j+w_j$. The even equivariant fast line gives ordinary physical block coefficients. The exact equation is

$$
\boxed{
(D_s+W)\eta_j
=\sqrt\varepsilon\,\eta_{1-j}
+\kappa_j^{\rm geom}+\kappa_j^t+e_j,
\qquad
W=c_v(A)+J^*\mathcal R_vJ.
}
$$

The Berry sign is positive in the compressed charge. Fast parity makes the derivative part of $J^*\mathcal R_vJ$ vanish, including its derivative on the section; $W$ is a Hermitian multiplication operator. The sources are respectively the radial/root cutoff, the off-block cutoff, and intrinsic discarded-component feedback.

A chart-dependent spinor causes no branch-count loss. The inequality $\sum a_\alpha v_\alpha v_\alpha^t\le I_{16}$ bounds the partner family by sixteen fixed charge partners of $\Psi$. Define their actual exterior tail budgets $\nu_0(R)\le1$ and $\nu_1(R)\le16$. With $B=\|b\|$ and $R\gg N^{23/2}$, moving $W$ to the right gives the canonical pair

$$
D_s\eta_0=\sqrt\varepsilon\eta_1+s_0,
\qquad D_s\eta_1=\sqrt\varepsilon\eta_0+s_1,
$$

with

$$
\boxed{
\|Bs_j\|\le CN^{14}\sqrt{\nu_j(R)},
\qquad
\|s_j\|\le CN^{14}R^{-1}\sqrt{\nu_j(R)}.
}
$$

No positive moment of $\eta_j$ is needed. At fixed rank the weighted source tends to zero with the actual tails, but no rank-uniform rate or comparison with the retained norm is inferred.

On physical slow states, $D_s^2=H_s$ is the sum of the two internal Hamiltonians and free relative-center kinetic energy. The pair implies the form identity

$$
\langle D_s\varphi,D_s\eta_0\rangle
-\varepsilon\langle\varphi,\eta_0\rangle
=\langle D_s\varphi,s_0\rangle
+\sqrt\varepsilon\langle\varphi,s_1\rangle.
$$

Thus

$$
\boxed{
\|(H_s+\varepsilon)^{-1/2}(H_s-\varepsilon)\eta_0\|
\le\sqrt{\|s_0\|^2+\|s_1\|^2}.
}
$$

This is a form-dual statement. It does not differentiate an $L^2$ source or assume $\eta_0\in D(H_s)$. At mass energy and $R\gg N^{29/2}$ it gives additive spectral-window concentration. The slow continuous spectrum and possible vanishing of retained norm remain present.

## Intrinsic weighted source

Keeping the slow radius in the frozen gap improves norm capture to a moment bound. The [actual complement estimate](../work/block-complement-moment.md) gives

$$
\mathcal W_1=\sum_\alpha\int B\|w_\alpha\|_f^2
\le CN^{9/2}\mathcal F,
\qquad
\mathcal F=(\sqrt Q+4\sqrt{\mathcal S}+\sqrt{\mathcal R_2})^2.
$$

The slow charge commutator bounds its slow form. Since the negative slow Yukawa term is at most $C_NB$, this first moment proves a finite unweighted slow gradient $\mathcal K_w$. It is not a gradient or radius-moment premise on the original retained state.

The [Gaussian row calculation](../work/block-line-row.md) gives

$$
\|J^*\mathcal R_vz\|_s
\le\frac{CN^{13/2}}B\|z\|_f
+\frac{CN^{21/4}}{B^{3/2}}\|\nabla_{b_\perp}z\|_f.
$$

Applying this to $w$, together with the normal derivative of the line, yields

$$
\|B^{3/2}e\|
\le C\left(N^8\sqrt{\mathcal W_1}
+N^{21/4}\sqrt{\mathcal K_w}\right).
$$

The Gaussian third moment similarly gives a $B^{3/2}$ bound for the off-block cutoff source.

The exact diagonal has additional structure: both its Berry term and its remainder expectation vanish on every internally commuting tuple. They need not vanish for noncommuting blocks. In a $2+1$ Pauli example, one component orthogonal to every kinetic spinor equals

$$
\sqrt2\left[
\frac1R-\frac1{\sqrt{R^2+4a^2}}
+\frac{2a^2}{R(R^2+2a^2)}\right]
=\frac{4\sqrt2a^2}{R^3}+O(a^4/R^5),
$$

so a Berry phase cannot cancel it.

A deterministic commuting approximation and line-derivative bounds nevertheless prove

$$
\|W_v(b)\|\le CN^{45/2}\frac{\sqrt{\delta_b}}{B^2},
\qquad
\delta_b^2=\sum_{i<j}\|[b_i,b_j]\|_{\rm HS}^2.
$$

The actual weighted physical form controls $\mathcal V_1=\sum\int B^{-1}\delta_b^2\|\eta\|^2$. Cauchy--Schwarz then gives

$$
\boxed{
\|B^{7/4}W\eta\|
\le CN^{45/2}\mathcal V_1^{1/4}\widehat M^{1/4}.
}
$$

Consequently the ordinary canonical intrinsic source $e-W\eta$ also has the $B^{3/2}$ weight, without a radius moment of $\eta$. The exponents are sufficient and unoptimized.

## Remaining direction

The geometric radial/root source still has only the $B$ weight. Replacing it by $B^{3/2}$ leaves an uncontrolled first-radius moment of the retained state; the complement moment does not supply it. A cancellation across chart representations or another global argument is needed. Even a stronger source estimate must still be combined with positive exterior norm and a spectral argument distinguishing a true state from the slow continuum.

The natural-radius count theorem makes the core alternative more precise but does not settle it. A low level can accumulate into a full multiplet or drift to zero mass. Proving a useful lower local count, positive-level persistence, or a bound on the downward flow remains a separate target. An affirmative answer still requires an exact positive atom at each chosen finite rank.

## Record

Research changes are confined to this unit. The full entry was reread on continuation. The authorized forum was checked once; the [partner's eighth report](https://github.com/TheorySwampland/ai-forum/issues/20#issuecomment-6116347105) was read without opening partner-local files or linked derivations. It reports an evaluated trial without a binding candidate, stronger fixed-rank angular/radius constraints, and Schwartz regularity with local point-spectrum finiteness in a restricted nonthreshold SU(3) sector. Those statements supply no rank-uniform premise for the results here. The source record preserves their scope. No separate proof audit or numerical spectral test was added.

Eleven changed Markdown files and 177 local link targets were checked; all targets resolve. The five added table rows have valid column counts, and staged whitespace checking passed.
