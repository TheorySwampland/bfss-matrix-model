# Eleventh exploration batch

Date: 2026-10-12. The entry document was read in full. The original assertion—unbounded positive point spectrum at every fixed rank \(N\ge3\)—remains unresolved. This batch establishes new actual SU(3) regularity and compactness consequences, resolves one angular-collapse region, and develops exact radiation mechanisms in specified polynomial comparison models. The deductions have not been independently reviewed.

## Actual threshold regularity

For every actual SU(3) positive-energy eigenfunction in a fixed exact superspin/color sector \((\kappa,\chi)\) with \(\kappa_3>6\),

\[
\boxed{\int\langle X\rangle^p|\psi(X)|^2\,dX<\infty
\qquad(0\le p<5).}
\]

This includes energies equal to admitted internal SU(2) thresholds. The previous argument excluded a discrete internal threshold set because its channel residual had only \(3/2\) center weights. A new reconstruction of the actual complementary component improves that source to \(5/2\) weights.

On one globally consistent, compactly cut covariant fast line, let \(f\) be the retained coefficient and \(g_\perp\) the physical complementary component. For every finite normalized-charge orbit and every available ambient norm weight \(a\),

\[
r^{a+3/2}g_\perp\in L^2,\qquad
r^{a+1}g_\perp\in D(H_3^{1/2}),\qquad
r^{a+5/2}(S_\alpha L-LQ_\alpha)\psi\in L^2.
\]

The key step uses the eigenfunction equation itself. On a center annulus, the actual complement equals its Schur minimizer plus the complementary resolvent applied to a quantified IMS source. It is not assumed to minimize the annular form. The actual gap, small charge block, and weak commutator identity give

\[
R^3\|g_R\|^2+R^2q_3[g_R]
\le C_E\left(R^{-1}q_K[f_R]+\|f_R\|^2
+(n_R^+)^2+R^{-1}(d_R^+)^2\right).
\]

The internal tube boundary is handled separately. Its commuting part lies in a regular singleton cone, where the high ordinary angular support makes scalar vacuum extraction vanish. The resulting actual gap grows like \(r\); nested invariant cutoffs then give all radial moments on that boundary shell. Its noncommuting part and the fast cutoff boundary have rapid transverse decay. The new retained commuting-locus cancellation is also essential: the older \(|B|r^{-2}\) estimate would not supply the stronger residual.

The full argument is in [threshold-complement-reconstruction.md](../work/threshold-complement-reconstruction.md). The [threshold division and reconstruction](../work/threshold-channel-decay.md) includes the domain, projection, and finite charge-orbit bookkeeping.

## Uniform point-spectrum consequence

The new channel division estimate does not require a discrete internal spectrum or a gap. For any self-adjoint \(A\ge0\), \(K=A-\Delta_y/2\) on a nine-dimensional center, and

\[
h=\left[I-(1+E)(1+K)^{-1}\right]u,
\]

one has

\[
\boxed{\|\langle y\rangle^{1/2}u\|
\le C_9(1+E)\|\langle y\rangle^{5/2}h\|.}
\]

Its constant is independent of internal thresholds. The proof uses uniform division by \(|p|^2-b\): square-integrability forces cancellation on every nonzero momentum shell, a local normal-direction division controls that shell, and homogeneous Hardy estimates control its complement. Scaling removes the shell radius. Only an unrestricted multiplier is interpolated.

The actual residual estimates are uniform over the entire reducing sum

\[
\mathscr H_{>6}=\operatorname{Ran}\sum_{\kappa_3>6}P^W_\kappa,
\]

including both color signs. For every finite energy ceiling \(E_{\max}>0\),

\[
H_3\psi=E\psi,\quad 0<E\le E_{\max},\quad\psi\in\mathscr H_{>6}
\quad\Longrightarrow\quad
\|\langle X\rangle^{1/2}\psi\|\le C_{E_{\max}}\|\psi\|.
\]

The new [internal valley coercivity](../work/internal-valley-coercivity.md) proves a uniform separate-form estimate, compact form inclusion, and a positive gap on the full physical internal sum \(\Pi_{>2}=\{\mu_2>2\}\). Every source charge partner has ordinary third weight greater than four, so its unprojected internal coefficient lies in this sum. This lowers the previous sufficient cutoff \(\kappa_3\ge13\) to \(\kappa_3>6\).

The first-moment argument uses unprojected extraction and physical charge defects. It has no representation-label constant or inverse-energy factor: normalized charge partners retain their norm, their physical charge images cost only \(\sqrt E\), and the channel regularizer uses \(1+K\). Local elliptic compactness and uniform spatial tightness therefore imply the stronger result

\[
\boxed{\sum_{0<E\le E_{\max}}
\dim\ker(H_3|_{\mathscr H_{>6}}-E)<\infty.}
\]

This counts the whole high-superspin sum and also excludes accumulation of its positive point eigenvalues at zero. It concerns actual eigenvectors; the full spectral projection can still have infinite rank from continuous spectrum. It establishes neither existence nor a bound as \(E\to\infty\).

## Threshold multipole

At an internal threshold the exact scalar inverse loses two weights. A fixed high angular degree changes its permitted endpoint but not this loss. In degree \(\ell\),

\[
\|\langle y\rangle^s(-\Delta)^{-1}h\|
\le C_{\ell,s}\|\langle y\rangle^{s+2}h\|,
\qquad s<\ell+\frac52.
\]

The corresponding homogeneous constant is

\[
\left[(\ell+9/2+s)(\ell+5/2-s)\right]^{-1}.
\]

An explicit logarithmic low-momentum example has a residual with two full weights but no positive output weight. This demonstrates why the actual \(5/2\)-weight improvement was necessary.

A smooth rotation of the positive internal Clifford module gives the angular degrees appropriate to physical moments. Unlike the earlier free-active trivialization, it is smooth at zero center momentum. In this frame the spectator relative fermion parity \(\epsilon\) gives color sign \(\epsilon(-1)^\ell\). This supplies an exact finite branching formula and the guaranteed refined range \(p<2\ell_0+5\).

For a fixed extraction, the actual threshold coefficient has a weighted \(L^2\) monopole expansion

\[
Q_EPL\psi(y)=
\frac{15(1+E)}{16\pi^4}
\left(\int h_E(z)\,dz\right)\eta(y)|y|^{-7}
+R(y),
\qquad
\langle y\rangle^{3-\varepsilon}R\in L^2.
\]

Here \(h_E\) is the threshold component of the regularized residual and \(\eta\) removes the origin. This is not a pointwise expansion of the full BFSS wavefunction. A nonzero coefficient gives the exact full-state moment ceiling \(p<5\). Its vanishing is equivalent to the full norm weight \(\langle X\rangle^{5/2}\psi\in L^2\) and improves the guaranteed spatial moments to \(p<7\). No argument forces that coefficient to vanish.

Away from the admitted threshold set of the exact sector, the stronger Schwartz conclusion remains valid. The exceptional set for that conclusion can be reduced from all of \(\Sigma_9\) to the energies actually represented in that channel sector. See [threshold-channel-decay.md](../work/threshold-channel-decay.md).

## Collapsed angular region

The preceding batch's coadjoint quantization estimate had an error diverging when the spatial Gram matrix lost rank. Resolving the SO(5) stabilizer before estimating the angular operator now gives an exact supported inequality through one such collapse.

For integral orbital type \(\nu\), order the Gram eigenvalues \(q_1\ge\cdots\ge q_8\ge0\), \(q_9=0\), and put \(\rho^2=\sum q_i\). On the fixed cone

\[
\frac{q_1-q_4+q_5}{q_4}\le\frac1{4096},
\]

the actual bosonic form satisfies

\[
\boxed{T+V_4\ge F(\nu_2,\nu_3,\nu_4)
+\frac{\nu_1^2}{23\rho^2}.}
\]

There is no negative Gram multiplier or weight-dependent thickness condition. The exact equal-axis rank-four angular minimum is

\[
\frac{\mathcal C_9(\nu)-M_\nu/2}{s},
\qquad
M_\nu=(\nu_1-\nu_4)(\nu_1-\nu_4+2)
+(\nu_2-\nu_3)^2.
\]

The full-space Casimir estimate

\[
C_4\le M_\nu+
2\sqrt2(\nu_1-\nu_4+1)\sqrt{C_5}+2C_5
\]

controls leakage from the invariant subspace. A fixed classical margin at equal active radii absorbs the loss on the stated neighborhood. Fixed-width invariant shape cutoffs cost only \(O(\rho^{-2})\).

Finite fermion shifts cost \(O(k^{1/3})\). Under the explicit energy hypothesis \(E_k\le F(\lambda_2,\lambda_3,\lambda_4)+O(k^{1/3})\), nested localization gives superpolynomial escape through radius \(ck^{2/3}\) on a smaller cone. Unequal-radius collapsed strata and a general anisotropic threshold remainder remain open. See [stratified-angular-core.md](../work/stratified-angular-core.md) and [rank-four-subgroup-spectrum.md](../work/rank-four-subgroup-spectrum.md).

## Polynomial radiation mechanism

Two exact comparison calculations refine the absence route without replacing BFSS by a toy model.

For the polynomial superpotential

\[
W(x)=\begin{pmatrix}xA+C&B\\B^*&0\end{pmatrix},
\]

with \(A\) invertible Hermitian, \(C\) Hermitian, and \(B\) full row rank, both \((\partial_x+W)^*(\partial_x+W)\) and its partner have no positive point spectrum. Partial Fourier transformation gives an exact first-order system. Square-integrability enforces a shell condition, and a decreasing exterior flux forces the whole solution to vanish. No oscillator truncation enters.

For \(W_b=\left(\begin{smallmatrix}x&b\\b&0\end{smallmatrix}\right)\), \(b\ne0\), the full spectrum has essential set \([0,\infty)\) and no point eigenvalues. At \(b=0\), every harmonic oscillator energy \(2n\) is an eigenvalue. An arbitrarily small bounded perturbation of the supercharge therefore removes their entire unbounded sequence. The same flux identity proves strictly positive on-shell radiation from every positive oscillator level. The full-row-rank coupling is essential to this theorem and is not available merely from BFSS channel occurrence. See [polynomial-channel-absence.md](../work/polynomial-channel-absence.md).

For the actual two-dimensional supersymmetric \(x^2y^2\) toy, the full moving-Hermite recurrence and vanishing slice current give solution-specific transverse coercivity. Any global positive eigenfunction, if present, has Airy decay in all four ends and must obey

\[
E\ge\frac{e_{\rm even}+e_{\rm odd}}2
\ge\frac{3\zeta'_1+\zeta_1}{4}\approx1.34862.
\]

Nevertheless, the same full polynomial operator has nonzero exact square-integrable solutions on a single end with zero vacuum component and infinitely many Hermite levels. Their boundary values need not match through the core. This rules out a one-ended vanishing shortcut even with the new decay. See [infinite-valley-transport.md](../work/infinite-valley-transport.md).

## Remaining task

No positive eigenvalue at any new rank has been constructed, and no rank has been shown to have bounded positive point spectrum. The new SU(3) finiteness result controls the entire superspin sum with third weight greater than six below every finite energy ceiling, but allows an unbounded sequence and does not cover the complementary lower-weight sum. The regularity theorem excludes neither embedded states nor threshold states.

The most direct remaining questions are the actual threshold multipole constraints, a radiation or flux identity on full BFSS coupled solutions, and the uncontrolled anisotropic Gram strata. Lower superspin and higher-rank weighted reconstruction also remain open. The exact comparison model makes an injective coupling mechanism concrete, while the two-dimensional toy demonstrates why local decay and zero vacuum radiation do not suffice for global absence.

Only the designated unit and temporary locations were used. The new files record derivations; no independent audit of the supplied papers or unchanged earlier results was commissioned.
