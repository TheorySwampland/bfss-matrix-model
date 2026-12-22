# Exploration batch 006

Date: 2026-10-12. Original question: [Physics Atlas #69](../input/69-bfss-higher-rank-excited-states.md). **The assertion remains unresolved.** This batch establishes neither a positive eigenvalue at a new rank nor bounded positive point spectrum at any rank. The new deductions below have not been independently reviewed; the supplied papers retain their stipulated authority.

## Actual high-spin eigenstate

The preceding full classical comparison now has a consequence for exact quantum eigenvectors. Let ordinary Spin(9) weights satisfy $\lambda^{(k)}/k\to\Lambda$, with $\Lambda_3>0$, and let normalized exact SU(3) eigenvectors have energies satisfying

$$
\limsup_{k\to\infty}\frac{E_k}{k^{4/3}}
\le F(\Lambda_2,\Lambda_3,\Lambda_4).
$$

Then, for every fixed $R$ and every $M$,

$$
\boxed{\quad
\|\mathbf1_{\{|X|\le Rk^{1/3}\}}\psi_k\|
\le C_{R,M}k^{-M}.
\quad}
$$

In particular this applies to any ordinary subthreshold eigenstate sequence, because its exact essential threshold already has the displayed leading coefficient. It assumes no separate spatial or energy moments. See [high-spin-eigenstate-escape.md](../work/high-spin-eigenstate-escape.md).

After $X=k^{1/3}Y$ and $h=1/k$, the operator is $-h^2\Delta/2+V_4+hV_F$. Highest-weight equations fix the complete classical angular matrix in the joint principal symbol. The full classical inequality is strict on every bounded configuration set at the prescribed weights. Combining the eigen-equation and highest-weight equations into a positive fourth-order system therefore gives uniform ellipticity on each fixed ball. A local parametrix yields the stated estimate using only the global $L^2$ norm. Radial Schur's lemma extends the estimate from the highest line to the whole ordinary isotypic eigenspace.

The conclusion also holds in exact positive superspin sectors, with either conjugation sign, under the same explicit energy hypothesis: ordinary constituent weights differ from superspin by a bounded amount. No sharp high-weight superspin threshold upper asymptotic is assumed. The theorem does not give a rate for growing $R$, contradict square integrability, or prove absence of eigenstates.

## Growing core and exterior gap

For vectors in an actual ordinary sector, the new coherent-state calculation proves

$$
\langle H_h\rangle\ge
F(\nu_2,\nu_3,\nu_4)-C\sqrt h\,R,
\qquad \nu=h\lambda,
\quad 1\le R\le h^{-1/2},
$$

under support $|Y|\le R$ or the second-moment bound $\langle|Y|^2\rangle\le R^2$, uniformly on bounded weights with $\nu_3$ bounded below. Thus physical cores of radius $k^{1/3+\beta}$, $\beta<1/2$, have the correct lower coefficient with error $O(k^{5/6+\beta})$. The corresponding superspin statement follows by ordinary decomposition under the same localization hypothesis. It does not require or assert that radial cutoffs commute with superspin. See [localized-coherent-bound.md](../work/localized-coherent-bound.md).

The key angular estimate uses only the quadratic Casimir. For a highest-weight vector and canonical angular matrix $c$,

$$
\int|\ell-c|^2\,d\mu
=\sum_{i<j}\|(L_{ij}-c_{ij})\psi\|^2
+4\delta^2\langle p^2\rangle
+4h^2\delta^{-2}\langle|Y|^2\rangle+288h^2.
$$

The full-fermion Casimir norm is $368$. Singular-value concentration and local Lipschitz continuity of $F$ transfer the classical angular inequality without a momentum cutoff. The exact scalar ordering correction and linear Yukawa estimate are controlled on the stated growing cores.

The global spectral-bottom asymptotic remains unproved. The existing vacuum projection loses at most $C(E+1)/L$ norm squared on a physical annulus of radius $L$, so at energy $O(k^{4/3})$ it needs $L\gg k^{4/3}$. It does not overlap the growing-core estimate. Retaining fast occupations up to

$$
M=A(1+E/L)
$$

instead loses only $O(A^{-1})$ mass. At $L=rk^{1/3}$ this has $M/k\le A/k+CA/r$. Such occupied fibers produce internal SU(2) coefficients with color charge; a singlet bound cannot be applied directly.

The new [charged SU(2) semiclassical estimate](../work/charged-su2-semiclassical-lower.md) proves that the same coefficient $F$ survives when the internal color Casimir is $o(k^2)$, including a uniform retained-occupation version for $M=o(k)$. Averaging all sixteen slow charge squares removes the internal Gauss term and gives the ungauged internal Hamiltonian plus center kinetic energy. What is still missing is a slice and cutoff comparison uniform in growing occupation, including singleton regions and all connection terms. [semiclassical-channel-gap.md](../work/semiclassical-channel-gap.md) records this exact gap; no global lower asymptotic is inferred.

## Exact superspin comparator

The eight-charge Gaussian trial constructed in batch 005 has canonical color-conjugation sign $+$. For its exact superspin $\kappa=(9,9,9,0)$, an admitted breakup channel is the ordinary internal type $\mu=(9,9,3,0)$ with relative harmonic degree six. Exact normalized-charge recoupling removes the relative Clifford factor, and a direct highest-vector construction proves admission. See [superspin-9990-channel.md](../work/superspin-9990-channel.md).

An internal three-state trial now gives the rational certificate

$$
\boxed{\quad
\tau^W_{(9,9,9,0),+}
\le\frac{51534881}{1043076}
=49.4066405516\ldots.
\quad}
$$

The state is $(37-16B+B^2)f_3$, where $f_\omega$ is the normalized degree-twelve determinant Gaussian with constant seed, and $B$ is the internal Yukawa operator. Its norm squared is $86923/3$ and its quadratic form is $51534881/36$. All entries of the three-state compression and all Gaussian moments are exact. The [derivation and conjugation convention](../work/superspin-nine-channel-trial.md), [rational certificate](../work/superspin_nine_channel.py), and [result](../work/superspin-nine-channel-result.json) are retained.

This is an upper comparator, not a lower bound. The available rigorous lower bound remains $L(9)=1.3127368\ldots$. No negative-conjugation analogue of this particular trial is asserted.

## Eight-charge evaluation

The exact differential trial has now been implemented as an ordered Gaussian/Wick functional. Its norm is a sixteen-charge word, and its form energy is an eighteen-charge word. Fermions contract through small Pfaffians. Ordered complex Gaussian coordinates reproduce the noncommuting bosonic vacuum contractions without storing the $2^{64}$-dimensional fermion vector. The [evaluation record](../work/eight-charge-evaluation.md) contains the algorithms, benchmark, samples, and unsuccessful variance-reduction pilots.

There are two useful positive coefficient reductions. Ordering the two highest charge components first gives the exact pair identity

$$
q_0q_1(e^{-\omega r^2/2}s_3)
=e^{-\omega r^2/2}
\left(-3i\omega gW(Z)s_3+g^2u_0\wedge u_1\right),
$$

where $W(Z)=\operatorname{Tr}(Z_1[Z_2,Z_3]_{\mathbb R})$. Thus the expansion in $g=\omega_{\rm physical}^{-3/2}$ starts at $F_1\ne0$, whose maximal polynomial degree is nine. Fourier transformation gives the exact leading kinetic ratio $45/2$, hence the full quotient has narrow-Gaussian asymptotic

$$
\mathcal E(\omega)=\frac{45}{2}\omega+O(\omega^{-2}).
$$

The [complex-charge derivation](../work/eight-charge-complex-reduction.md) fixes the phase and normalization. The [leading-norm calculation](../work/eight-charge-leading-norm.md) uses a nonnegative twelve-factor Pfaffian, an exact orthogonal-color average, and exact radial integration. Its 1,024-sample estimate of $N_{0,2}/\pi^{36}$ is $(9.5166\pm0.3071)\times10^7$, where the uncertainty is Monte Carlo standard error.

The all-potential coefficient $F_8$ admits eight pure fermionic Gaussian-state updates. This computes its complete norm, including lower exterior degrees, through $128\times64$ frames or a $16\times16$ Pfaffian. A 1,024-point sphere calculation estimates

$$
N_{0,16}/\pi^{36}\simeq2.8754\times10^{16},
\qquad N_{T,16}/N_{0,16}\simeq25.101,
\qquad N_{V,16}/N_{0,16}\simeq472.903.
$$

The highest eight-creation component carries only about $84.6\%$ of this sampled norm, so retaining it alone would omit a significant part. [eight-potential-pfaffian.md](../work/eight-potential-pfaffian.md) gives the exact formulas and statistical limitations. Neither $F_1$ nor $F_8$ alone is claimed to have the exact finite-coupling superspin of the full charge image.

The complete functional still has severe cancellation. In the final bounded 4,096-sample leading-coefficient-control pilot at $\omega=3$, the scaled norm is $0.0008059\pm0.0003311$ and the scaled energy numerator is $0.0013064\pm0.0006796$. They do not yield a statistically usable energy quotient, much less a rigorous bound. The imaginary residuals are retained as diagnostics. Odd-coefficient averaging, exact removal of the free coefficient, and positive leading/all-potential controls did not resolve the higher-coefficient noise. No larger blind run was launched.

## Local radial moment

An exact companion calculation supplies small-moment benchmarks. For any normalized radial amplitude times the ordinary $(8,8,8,0)$ constant seed, with kinetic and quartic expectations $T,V$,

$$
\langle HC_W\rangle=\frac{860}{3}T+\frac{938}{3}V.
$$

For Gaussian width $\omega$,

$$
\begin{aligned}
\langle H\rangle&=18\omega+216/\omega^2,\\
\langle HC_W\rangle&=5160\omega+67536/\omega^2,\\
\langle H^2\rangle&=333\omega^2+7632/\omega+52326/\omega^4.
\end{aligned}
$$

At $\omega=3$ these are $78$, $22984$, and $6187$. The [derivation](../work/radial-superspin-moment.md) and [exact arithmetic certificate](../work/radial_superspin_moment.py) are saved. A threshold envelope using only the presently available lower bounds, all at most $L(9)$ on this seed's finite superspin support, cannot make the unprojected radial moment criterion negative at any moment power. This does not exclude the bounded exact superspin projection or stronger threshold lower bounds.

## Fast complement and slow moment

The new [slow-channel reduction](../work/slow-channel-moment.md) proves that the component orthogonal to each exact one-charge fast line has finite first spatial moment. Indeed, the positive-energy projection estimate and the exact eigenfunction IMS identity give, after finite-chart and dyadic localization,

$$
\sum_{a,j}2^j\|(1-P_v)u_{a,j}\|^2<\infty.
$$

Together with the established transverse localization away from commuting directions, this confines any first-moment failure to the retained fast-line coefficients. It does not turn those coefficients into decoupled free-channel solutions.

For SU(3), an exact Spin(9), gauge, and canonical conjugation-covariant fast line can replace the charge-dependent line without losing this moment conclusion. If $b=c+w$ is the normalized $2+1$ block tuple,

$$
\|P_{\rm cov}(b)-P_v(b)\|_{L^2_f\to\mathcal W_f^s}
\le C_s\left(\sum_{i<j}|[w_i,w_j]|^2\right)^{1/2}.
$$

The construction averages $P_v$ over the real unit-spinor sphere and takes the isolated top spectral projection. The elementary estimate uses the fact that the difference vanishes on rank-one internal $9\times3$ matrices and has a bounded Hessian; singular-value decomposition bounds it by the norm of the minors. The quartic comparison on the actual small tube controls possible cancellation with the quadratic fast bracket. The unconditional inverse-radius energy estimate then pays for the projection difference. See [covariant-fast-moment.md](../work/covariant-fast-moment.md).

Contraction with this covariant line preserves ordinary rotation and conjugation labels exactly. Its physical leading fast-charge defect is $L^2$. It is neither an exact common fast kernel nor a reducing projection. Weighted transfer of exact superspin, the coupled slow equation, and its radial decay remain open.

A proved Fourier criterion makes one sufficient missing estimate precise. For $H_C=-\Delta_y/2+K$ with a locally finite open internal spectrum and energy separated from internal thresholds,

$$
\langle y\rangle^2(1+H_C)^{-1/2}(H_C-E)u\in L^2,
\quad u\in L^2
\quad\Longrightarrow\quad
\langle y\rangle u\in L^2.
$$

The $L^2$ amplitude forces the source's Fourier trace to vanish on each open momentum sphere; division by its defining function loses one derivative. The existing BFSS estimates do not yet supply the required two powers of relative radius on the full form residual, including cutoff and collision sources.

## Zero mode and threshold

Every actual BFSS zero mode at fixed finite rank has finite spatial moments of every order $p<5$. This is a consequence of the accepted manuscript's fixed-annulus constant $5/(2\sqrt2)$ and logarithmic IMS estimate; the [new cutoff argument](../work/zero-mode-moment.md) removes outer cutoffs without presupposing a moment. No endpoint statement at $p=5$ or new existence claim is made.

For a justified threshold channel in dimension $d=9(k-1)$ with angular coefficient $a/(2r^2)$, put $\nu^2=(d-2)^2/4+a$. The subordinate homogeneous branch is square integrable exactly for $\nu>1$ and has finite first moment exactly for $\nu>3/2$. A sufficient actual-operator target is an exterior form inequality

$$
q_H[u]-E\|u\|^2\ge\gamma\|r^{-1}u\|^2,
\qquad\gamma>9/8.
$$

The free nine-dimensional channel has a large margin, but an uncontrolled attractive inverse-square term or coupling to lower open channels prevents applying it directly. Threshold equality up to $o(1)$ alone does not supply this stronger estimate.

## Adiabatic limitation

The [isotropic background calculation](../work/adiabatic-zero-point.md) distinguishes three different approximations. For internal $B_i=a\sigma_i/2$, the static determinant starts at $-75a^8/(128r^7)$. Including the bosonic Gauss-principal kinetic correction instead adds a positive term $3a^4/(2r^3)$. The rotating classical one-loop interaction has coefficient $-675a^8/(128r^7)$, nine times the static coefficient. None includes every term of the full excited-cluster quantum channel.

Moreover, an inverse estimate using only an absolute fast gap of order $r$ requires separation $r\gtrsim E_j$ to invert at internal energy $E_j$. If the attractive coefficient is only $O(E_j^2/r^7)$, its exterior binding strength there tends to zero, even at zero orbital angular momentum. This obstructs that estimate strategy; it is not a proof that the actual adiabatic channel cannot bind.

## Continuation

The partner's [fifth forum report](https://github.com/TheorySwampland/ai-forum/issues/20#issuecomment-6113568308) was read after the local deductions. It reports actual projected derivative bounds and a corrected Schur dilation on bounded scalar charts, retaining boundary flux and forcing. The report independently obtains the same zero-mode moment range. These statements were not imported as proof premises, and no partner-local file was read. [forum-exchange.md](../work/forum-exchange.md) records their scope and the shared remaining source/boundary issue.

The strongest new results constrain actual eigenvectors and isolate the slow channel obstruction. A useful constructive continuation needs a finite trial energy with a meaningful threshold comparison, or an energy-dependent channel reduction retaining the quantum interaction. The ordered complex estimator has reached a concrete variance limitation; its positive endpoint coefficients are useful controls, but another unresolved-ratio run is not progress toward binding. The high-spin exterior route now has a specific occupation-uniform comparison to prove. The all-rank absence route now has a specific weighted slow residual and threshold coefficient to control.

All computations retained in this batch have finished. Exact certificate checks and implementation benchmarks were performed where the formulas were developed; no additional whole-proof audit was commissioned, consistent with [ENTRY.md](../ENTRY.md). The original every-fixed-rank, unbounded-positive-point-spectrum question remains active. [STATUS.md](../STATUS.md) records the current state.
