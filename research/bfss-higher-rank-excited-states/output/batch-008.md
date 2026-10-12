# Exploration batch 008

Date: 2026-10-12. Original question: [Physics Atlas #69](../input/69-bfss-higher-rank-excited-states.md). **The assertion remains unresolved.** This batch completes the first numerical evaluation of the full eight-charge trial, strengthens the channel angular and spatial localization results, and proves Schwartz regularity in a specified high-superspin nonthreshold sector. None establishes a new-rank positive eigenvalue or an upper bound on its positive point spectrum. New deductions have not been independently reviewed.

## Complete trial evaluation

The full finite-coupling trial of exact superspin $(9,9,9,0)$ and canonical conjugation sign $+$ now has deterministic scalar amplitudes in every fermion grade. Its adjoint-charge image, used for the positive energy numerator, is also complete. The [evaluation entry](../work/eight-charge-full-energy.md) links the implementation, derivation, checks and raw integration data.

After removing the unit Gaussian and setting $g=\omega^{-3/2}$, write

$$
F_g=\frac1{16}q_1\cdots q_8s,
\qquad G_g=q_8^\dagger F_g.
$$

Exact charge anticommutation gives $q_8F_g=0$, so the physical Rayleigh quotient is

$$
E(\omega)=\omega\frac{M(g)}{N(g)},
\qquad N(g)=\mathbb E\|F_g\|^2,
\qquad M(g)=\frac12\mathbb E\|G_g\|^2,
\tag{1}
$$

where the expectation uses the normalized Gaussian bosonic measure. All norm grades $0,2,4,6,8$ and numerator grades $1,3,5,7,9$ are included.

The [forest expansion](../work/eight-charge-forest.md) indexes differentiated charge words by partitions into blocks of size at most three. Quadratic multiplication coefficients cannot receive more than two derivatives. The original fermion order and the nonzero cubic derivative block are retained. Connected components are contracted deterministically and combined as small exterior forms before taking an absolute square. Separating the cubic block's color and spin tensors reduces its largest stored block cache from about $582$ MB to $4.8$ MB. The slowest complete ninth-charge scalar amplitude takes about $15$ seconds on the available machine.

Specialized determinant formulas and exact finite-dimensional fermion sums make the dominant norm grades six and eight, and numerator grade nine, much cheaper. Remaining grades use the positive Slater estimator. Checks include the exact top-pair boundary, an interacting six-charge identity, independent high-grade formulas, and agreement of all ten amplitudes between the dense and factorized backends. These numerical checks validate the implemented identities at the recorded points; they do not provide interval error bounds.

The production integral uses four independent sample blocks with counts $(8,16,128,512)$. Norm and numerator contributions share a bosonic point and Haar flag within each block. A fixed positive mixture of three Gamma radius laws covers the full radial range, with importance weight at most ten. No noisy inner amplitude is squared, no fermion grade is omitted, and the separate four-point allocation pilot is excluded from the production statistics.

At $\omega=3$, [the complete production record](../work/eight-charge-positive-stratified-result.jsonl) gives

$$
\boxed{\widehat E(3)=94.7047\pm5.1227,}
\tag{2}
$$

where the error is the delta-method standard error. The $2,000$-replicate bootstrap percentile interval is $[85.3985,105.5892]$. The computation took about $305$ seconds with three workers. This estimate is well above the rigorous admitted-channel upper certificate

$$
\tau^W_{(9,9,9,0),+}\le\frac{51534881}{1043076}
=49.40664055\ldots.
$$

Thus this width supplies no numerical binding candidate. Equation (2) is a statistical energy estimate, not a rigorous spectral bound.

A subsequent [common-sample width screen](../work/eight-charge-width-curve.md) evaluates only norm grades six/eight and numerator grades seven/nine. Its partial ratios at $\omega=1,2,3,4,6$ are approximately $505.2,124.6,99.6,102.1,125.2$. A local refinement at $2.5,3.5,4.5$ gives approximately $103.9,99.7,106.2$. Widths three and $3.5$ differ by only $0.13\pm2.07$ in paired sampling; no tested width gives a clearly improving candidate, so no further full integration was launched. These partial ratios are neither full energies nor a full-family exclusion. A successful variational proof still needs a complete trial below a proved lower threshold, rather than below an upper certificate.

The new [coupling-polynomial evaluator](../work/eight-charge-forest-polynomial.md) carries coefficients through the tensor contractions directly. At the recorded lowest-grade points, nine norm coefficients cost $5.10$ seconds and ten numerator coefficients cost $34.62$ seconds, approximately $2.56$ fixed-coupling evaluations. It makes a future complete common-sample width curve practical without noisy inner amplitudes or polynomial interpolation of complete amplitudes. No integrated full-family polynomial or sign certificate has yet been computed.

## Exact relative angular degree

The [harmonic multiplicity formula](../work/minimal-channel-orbit.md) determines every scalar relative orbital degree in a Spin(9) channel. For dominant weights $\kappa,\mu$ with the same central parity, set

$$
D=\sum_{i=1}^4|\kappa_i-\mu_i|,
\qquad d_i=\min(\kappa_i,\mu_i)-\max(\kappa_{i+1},\mu_{i+1}),
\qquad m=\min(\kappa_4,\mu_4).
$$

If any $d_i<0$, no such channel occurs. Otherwise

$$
\boxed{
\sum_{\ell\ge0}\dim\operatorname{Hom}_{\operatorname{Spin}(9)}
(V_\kappa,V_\mu\otimes\mathcal H_\ell)t^\ell
=t^D\prod_{i=1}^3(1+t^2+\cdots+t^{2d_i})(1+t+\cdots+t^{2m}).
}
\tag{3}
$$

The character proof includes half-integral weights and the canonical conjugation sign $(-1)^\ell$. The least degree is $D$ and the greatest is $\kappa_1+\mu_1-\sum_{i=2}^4|\kappa_i-\mu_i|$. Both endpoint multiplicities are one.

Combine (3) with strict monotonicity of the internal classical minimum and the established quantum internal lower bound. If $\kappa^{(k)}/k\to\Lambda$, $\Lambda_3>0$, and an actual admitted internal channel has energy asymptotic to the minimal breakup coefficient, then

$$
\boxed{
\frac{\mu^{(k)}}k\to(\Lambda_2,\Lambda_3,\Lambda_4,0),
\qquad \frac{\ell_k}k\to\Lambda_1.
}
\tag{4}
$$

The [energy argument](../work/channel-orbit-energy.md) applies to every asymptotically optimal channel, not just the previously constructed upper trials. The same leading conclusion holds for ordinary channel labels after their bounded Clifford shifts.

For the three-row rectangle $\kappa=(k,k,k,0)$, the exact conditions reduce to $\mu_2=k$, $\mu_1\ge k\ge\mu_3\ge\mu_4$, and

$$
\mu_1-\mu_3+\mu_4\le\ell\le\mu_1+\mu_3-\mu_4
$$

with the fixed parity specified by (3). The sharp leading internal energy envelope at $\ell/k\to s$ is

$$
G(s)=
\begin{cases}
F(1,1,1-s),&0\le s\le1,\\
F(s,1,0)=3(s/2)^{2/3},&s\ge1.
\end{cases}
\tag{5}
$$

Physical internal channels attain this envelope for either prescribed sign. Its unique minimum is at $s=1$. Low relative degree therefore pays a positive leading internal energy penalty even when the fourth row of the total weight vanishes. A subleading correction to such a low-degree channel cannot lower it below the true minimum threshold.

## Quantitative radius gap

The [classical comparison](../work/classical-radius-gap.md) now has the explicit refinement

$$
\boxed{
H_{\rm cl}(X,P)\ge F(\lambda_2,\lambda_3,\lambda_4)
+\frac{\lambda_1^2}{11\sum_i\operatorname{Tr}X_i^2},
}
\tag{6}
$$

without imposing Gauss law. It strengthens the earlier strict but nonquantitative finite-configuration inequality. Since the exchange reduction need not preserve the radius, the proof applies that reduction to $H+t|X|^2$ and optimizes in $t$ afterward. The added term is affine in the exchange variables, so the reduction remains valid.

The coherent-state lower bound transfers (6) to the actual quantum form. With $h=k^{-1}$, $X=k^{1/3}Y$, and scaled radius $R$, choose the coherent position variance $\delta^2=hR$. The adverse form errors are bounded by $C_1\sqrt{hR}+C_2hR^3$, while the positive term is of order $R^{-2}$. For one sufficiently small fixed $\varepsilon>0$, it dominates throughout $R\le\varepsilon k^{1/5}$. This gives a positive physical core excess of order $k^{14/15}$ up to radius of order $k^{8/15}$.

To compare that excess with the actual threshold, the [rectangular Gaussian calculation](../work/rectangular-threshold-remainder.md) supplies, for $\kappa=(k,k,k,k)$ and either sign,

$$
\boxed{
\tau^W_{\kappa,\chi}
\le C_*(k+\tfrac72)(k+3)^{1/3}
=C_*k^{4/3}+O(k^{1/3}),
\qquad C_*=9\,2^{-4/3}.
}
\tag{7}
$$

The internal trial is $(\det Z)^{k-1}$ times the constant physical fermion highest vector of weight $(2,1,1,1)$ and a Gaussian. Its exact internal type is $(k+1,k,k,1)$. Formula (3) gives its three relative degrees $k,k+1,k+2$, covering both signs. The bound is an explicit upper remainder; no matching two-sided error rate is asserted.

The threshold error in (7) is smaller than the core excess. Nested radial eigenfunction localization identities then prove the actual [growing-radius escape theorem](../work/growing-radius-eigenstate-escape.md): every hypothetical normalized rectangular superspin subthreshold eigenstate satisfies, for every fixed $M$,

$$
\boxed{
\|\mathbf1_{\{|X|\le c_*k^{8/15}\}}\Psi_k\|
\le C_M k^{-M}.
}
\tag{8}
$$

The same $c_*>0$ works for all $M$ and both signs. At the endpoint exponent this is one sufficiently small prefactor, not every fixed prefactor. The proof uses ordinary constituents to localize radially and does not assume that radial cutoffs commute with superspin. It requires no prior spatial moment and still permits an eigenstate at larger separation.

## Actual exterior comparison

The [exterior estimate](../work/high-spin-exterior-barrier.md) now extracts the covariant slow coefficient from a localized physical state with

$$
q_s[f]^{1/2}\le(1+CR^{-3/2})q_3[\Psi]^{1/2}+CR^{-1}\|\Psi\|,
\qquad
\|f\|^2\ge\|\Psi\|^2-CR^{-1}(q_3[\Psi]+\|\Psi\|^2).
\tag{9}
$$

There is no fixed tube-width loss. For an ordinary four-row rectangle, the exact slow form also retains its true threshold and a relative centrifugal term with $\ell\ge(k-8)_+$. Combining these statements yields a full annular lower inequality and a localized complement gap of order $R$.

This does not establish a full exterior barrier above the threshold. The discarded-norm error costs $\tau_k E/R$, of order $k^{8/3}/R$ near threshold, whereas the desired angular term is of order $k^2/R^2$. Increasing separation worsens their ratio. A threshold-relative occupied-channel estimate and a full Schur comparison retaining the diagonal/off-diagonal cancellation remain missing. A common leading coefficient, or the orbital conclusion (4), cannot substitute for those estimates.

## Polynomial localization

The previous SU(3) first-moment theorem now extends to all polynomial moments. Let $\Pi_9$ be the original physical internal SU(2) reducing sum of ordinary types $\mu_2\ge9$, and let $\Sigma_9=\sigma(H_2|_{\Pi_9})$. For an actual positive-energy eigenfunction with exact labels $(\kappa,\chi)$,

$$
\boxed{
\kappa_3\ge13,\quad E>0,\quad E\notin\Sigma_9
\quad\Longrightarrow\quad
\langle X\rangle^a\psi\in L^2\text{ for every finite }a\ge0.
}
\tag{10}
$$

The [complete bootstrap](../work/high-superspin-polynomial-moment.md) proves a half-power gain at each step. The eigenfunction localization identity propagates an existing moment to the finite normalized-charge orbit. A source weight extended from the intrinsic center radius passes exactly through the global extraction, giving a weighted slow form and weighted internal first moment. It also raises the complete charge-defect weight by one power.

All defect vectors lie in the internal energy subspace $H_2\ge4$. The normalized signs and regularizers therefore have bounded center-momentum derivatives of every finite order. The [all-weight regularizer](../work/all-weight-channel-regularizer.md) transfers the exact superspin projection with one additional center power and preserves the high physical internal support needed by coercivity.

The [weighted fast-complement estimate](../work/weighted-fast-moment-bootstrap.md) gains half a power from the existing moment, including the physical tails created by the fiber projection. Weighted internal coercivity pays for the retained diagonal and slow-tube boundary; the inverse-radius quartic estimate controls the fast boundary. Dual regularization of the commutator and derivative sources then gives

$$
\langle y\rangle^{a+3/2}(1+K)^{-1}(K-E)PL\psi\in L^2.
$$

The [all-order shell-division theorem](../work/all-order-channel-division.md) loses exactly one momentum derivative, so the retained coefficient gains half a radius power. Recombining it with the projection error before returning to the physical tube preserves the original support. The forbidden singleton vacuum and noncommuting region are handled as in the first-moment proof. Iteration proves (10) without increasing the superspin cutoff or the exceptional set.

Finally, compact gauge averaging turns the physical eigen-equation into the ambient distributional equation with polynomial matrix coefficients. Unit-ball interior elliptic estimates have only polynomial growth in the ball's center. Together with (10), they give every polynomially weighted derivative norm and therefore

$$
\boxed{\psi\in\mathcal S(\mathbb R^{72};\mathscr F).}
\tag{11}
$$

No control of the constants as the order grows has been proved, so no exponential moment is asserted. Threshold energies, lower labels and other ranks remain outside this theorem. Rapid spatial decay by itself does not imply absence of an embedded eigenvalue.

## Local point-spectrum finiteness

The [uniform first-moment consequence](../work/high-superspin-point-spectrum.md) gives a direct spectral result. Fix one exact sector $(\kappa,\chi)$ with $\kappa_3\ge13$. For every compact set $I\subset(0,\infty)\setminus\Sigma_9$,

$$
\boxed{\sum_{E\in I}\dim\ker(H_{3,\kappa,\chi}-E)<\infty.}
\tag{12}
$$

The first-moment estimates are uniform over normalized eigenvectors with energies in $I$. Source charge norms are bounded by its maximum energy, normalized-charge constants by its positive minimum energy, and Fourier shell charts by its positive distance from $\Sigma_9$. This gives uniform spatial tightness. The ambient eigen-equation supplies uniform local $H^2$ bounds; Rellich compactness then makes that family precompact in $L^2$. An infinite orthonormal eigenfamily would contradict precompactness.

This concerns point spectrum only. The full spectral projection on $I$ can still have infinite rank because of continuous spectrum. There is no uniformity after summing over superspin labels, no threshold conclusion, and no exclusion of point eigenvalues tending to infinity.

## Direction and boundary

The trial route has moved from an unresolved pointwise amplitude to a complete statistically evaluated state, with an unfavorable result at the tested width. The channel route now identifies the angular degree of every asymptotically optimal channel and excludes a larger growing core for hypothetical rectangular subthreshold states. The regularity route gives Schwartz eigenfunctions and locally finite point spectrum in its stated fixed nonthreshold sector.

The original task still requires exact positive eigenvalues unbounded above at every fixed $N\ge3$, or a negative answer at at least one rank. No result in this batch meets either alternative. The most concrete remaining analytic target is a threshold-relative comparison of occupied channels with the full exterior operator; the finite-label trial route requires a qualitatively favorable complete energy comparison. None of the new results is a rank-uniform statement for partner question #70.
