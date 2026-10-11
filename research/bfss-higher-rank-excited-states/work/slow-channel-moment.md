# Slow channel moment

Date: 2026-10-12. Status: an actual BFSS fast-complement moment estimate and an explicit sufficient slow-source criterion; no unrestricted positive-eigenfunction moment theorem is claimed.

## Batch 007 update

The [weighted covariant charge defect](weighted-covariant-charge-defect.md) now supplies actual weighted extraction, and [weighted normalized-charge transfer](weighted-normalized-charge-transfer.md) controls exact superspin/color projection errors in physical slow position. Statements below describing extraction as only unweighted, or weighted superspin transfer as still missing, record the earlier batch-006 state.

The new [fractional channel criterion](fractional-channel-moment.md) proves that, away from the explicitly excluded internal thresholds and under the stated finite-channel assumption, $\langle y\rangle^{3/2}(1+K)^{-1}(K-E)u\in L^2$ implies $\langle y\rangle^{1/2}u\in L^2$. The two-power criterion retained below remains sufficient but is superseded as the target for proving only a first center moment; its residual regularization is specified separately in that argument. The later [high-superspin theorem](high-superspin-first-moment.md) supplies the stronger actual residual and global reconstruction for SU(3), $\kappa_3\ge13$, and $E\notin\Sigma_9$. The resulting full first spatial moment is proved in that scope; unrestricted labels and threshold energies remain open. Statements below about the missing weighted package describe the earlier general problem.

## Result

The moment problem can be narrowed further than transverse exponential localization alone. On every fixed separated-center chart, the part of an actual eigenfunction orthogonal to an exact fast kernel already has a finite first spatial moment. A finite chart cover and dyadic localization leave only the fast-line coefficients as possible carriers of an infinite first moment.

For SU(3), [covariant-fast-moment.md](covariant-fast-moment.md) constructs a common rotation- and color-conjugation-covariant fast line with the same property. Its construction avoids the first-moment loss incurred by replacing a noncommuting-block fast line directly with the scalar-center oscillator vacuum.

A simple Fourier argument then identifies a sufficient quantitative target for the remaining amplitudes. Away from the relevant internal point thresholds, a channel's form residual with **two powers of relative radius** implies a finite second, hence first, relative moment. The existing BFSS extraction estimates are unweighted small-error estimates and have not yet been upgraded to this bound. The distinction is essential: no free channel equation is asserted for the exact amplitudes.

At thresholds, [zero-mode-moment.md](zero-mode-moment.md) supplies the separate inverse-square criterion and proves first moments for actual internal zero modes. Positive excited-cluster thresholds still require control of the effective inverse-square term or an actual exterior Hardy estimate after resolving lower open channels.

## Fast-complement estimate

Fix $N$, an eigenfunction $H_N\psi=E\psi$, and a unit-spinor charge $Q_v$. Use the source's compact separated-center charts on a dimensionless annulus. A finite cover suffices for the compact normalized commuting locus. On each chart, the accepted [exact slice and fast-line formula](../input/openai/threshold-bound-state/sections/04-fast-analysis.tex) gives an exact kernel projection $P_v(b)$ and a uniform complementary gap.

Let $R=2^j$, and let $u_{a,j}$ be the unitary slice/dilation image of $\zeta_{a,j}\psi$, where the physical cutoffs form a squared partition with bounded overlap, are supported at $r\asymp R$, and satisfy $|\nabla\zeta_{a,j}|\leq C/R$. The quantitative projection calculation in [positive-energy-projection.md](positive-energy-projection.md), equation (7), gives

\[
\|(1-P_v)u_{a,j}\|^2
\leq\frac C R\left(q_H[\zeta_{a,j}\psi]+
\|\zeta_{a,j}\psi\|^2\right).
\tag{1}
\]

Its fixed-slice proof uses only the displayed remainder types $t^2$, $tp_t$, and $R^{-3/2}tp_b$, the fast gap, and the slow-fast anticommutator. These have the same form for every partition in the accepted source; the SU(3) intrinsic moving-slice construction is not needed for this fixed-chart statement.

The local eigenfunction IMS identity is

\[
q_H[\zeta\psi]
=E\|\zeta\psi\|^2+
\frac12\|\nabla\zeta\,\psi\|^2.
\tag{2}
\]

Summing (1) with the weight $R$ therefore gives

\[
\boxed{\sum_{a,j}2^j\|(1-P_v)u_{a,j}\|^2<\infty.}
\tag{3}
\]

All bounds are applied to compactly supported localized eigenfunctions, so (2) requires no separate kinetic or potential moment. A remaining cutoff supported on a normalized cone separated from the commuting locus has all radial moments by [transverse-eigenfunction-localization.md](transverse-eigenfunction-localization.md), since $V_4/\sqrt{1+r^2}\geq cr^3$ there.

Because $P_v$ is fiberwise orthogonal and $r\asymp2^j$ on each annulus, this proves the exact equivalence

\[
\int(1+r)|\psi|^2<\infty
\quad\Longleftrightarrow\quad
\sum_{a,j}2^j\|P_vu_{a,j}\|^2<\infty.
\tag{4}
\]

The right side concerns charge-dependent line coefficients in the chosen chart direct sum. It is not yet an exact global free-channel spectral decomposition. In particular, a fixed $v$ projection is not an intertwiner of the full Spin(9) action. The separate SU(3) covariant construction addresses ordinary rotation and color conjugation; weighted transfer of the nonlocal normalized-charge superspin projection remains part of a sharp superspin channel reduction.

## A nonthreshold Fourier criterion

Let $K\geq0$ be a self-adjoint internal Hamiltonian on a Hilbert space $\mathcal V$, and let

\[
H_C=-\frac12\Delta_y+K,
\qquad y\in\mathbb R^d.
\]

Assume that, for some $\delta>0$, $K$ has only finitely many eigenvalues of finite multiplicity below $E$, and

\[
\sigma(K)\cap(E-\delta,E+\delta)=\varnothing.
\tag{5}
\]

Continuous internal spectrum above $E+\delta$ is allowed. Put $\langle y\rangle=(1+|y|^2)^{1/2}$. If $u\in L^2(\mathbb R^d;\mathcal V)$ and its regularized form residual

\[
g=(1+H_C)^{-1/2}(H_C-E)u
\tag{6}
\]

is well defined distributionally and satisfies

\[
\langle y\rangle^2g\in L^2,
\tag{7}
\]

then

\[
\boxed{\langle y\rangle u\in L^2.}
\tag{8}
\]

In particular, $\int\langle y\rangle|u|^2<\infty$. One has the estimate

\[
\|\langle y\rangle u\|
\leq C_{E,K,\delta}\left(\|u\|+
\|\langle y\rangle^2g\|\right).
\tag{9}
\]

Here is a direct proof. Fourier transform in $y$ and decompose $K$ spectrally. For an open internal eigenvalue $e<E$, with $t=e+|\xi|^2/2$, equation (6) reads

\[
\widehat u_e(\xi)=\frac{\sqrt{1+t}}{t-E}\widehat g_e(\xi).
\tag{10}
\]

Condition (7) gives $\widehat g_e\in H^2_\xi$. Its trace on the sphere $|\xi|^2/2=E-e$ must vanish: otherwise (10) cannot be locally square integrable. In tubular coordinates around that sphere, multiplication by a smooth nonzero factor reduces the problem to dividing an $H^2$ function $G(s,\omega)$ with zero trace at $s=0$ by $s$. The identity

\[
\frac{G(s,\omega)}s=\int_0^1\partial_sG(ts,\omega)\,dt
\]

and its first derivatives show that this quotient belongs to $H^1$. For example, its normal derivative is $\int_0^1t\,\partial_s^2G(ts,\omega)\,dt$; the $L^2$ bound follows from $\int_0^1t^{1/2}dt<\infty$. Tangential derivatives use $\int_0^1t^{-1/2}dt<\infty$. Away from the sphere the multiplier in (10) is smooth with bounded first derivatives. There are only finitely many open eigenvalues.

On the closed internal spectral subspace $K\geq E+\delta$, the multiplier $\sqrt{1+t}/(t-E)$ and its first $\xi$ derivatives are uniformly bounded, also as $e\to\infty$. The spectral theorem proves the same $H^1$ conclusion there. Plancherel now gives (8) and (9).

The vanishing trace used here follows from the assumed $L^2$ eigenfunction amplitude. It is not an extra radiation-positivity assumption, and (8) is a decay statement, not an exclusion of embedded eigenvalues.

## BFSS hypothesis package

For an actual positive BFSS eigenfunction, the criterion would prove the missing first moment if the following three properties were established for a compatible collection of exact cluster extractions.

* **Moment-preserving reconstruction.** The eigenfunction is reconstructed from the extracted amplitudes up to a remainder with finite first moment, and the cluster center radius is comparable with $r$ on the corresponding tube. Equation (3) proves this for the charge-dependent fast complements; the SU(3) covariant note strengthens its symmetry compatibility.
* **Weighted channel residual.** For each extracted amplitude $u_C$, the regularized residual in (6), with the exact internal block Hamiltonian $K_C$, satisfies (7), with a summable estimate over all charts and annuli. Derivatives of cluster cutoffs, collision overlaps, changes of fast frame, and coupling to the fast complement must be included in this residual. The existing unweighted form comparison and form-Weyl transfer do not prove (7).
* **A label-compatible nonthreshold gap.** The internal channels that remain after the full ordinary or superspin/color projection satisfy (5). If exact superspin is used, its normalized-charge projection must transfer with an error of finite first moment, rather than merely $o(1)$ in norm. A scalar spatial cutoff does not exactly preserve superspin.

This is a sufficient package for the specified BFSS amplitudes, not an asserted application of a many-body theorem to a polynomial Hamiltonian. It also supplies a practical error budget: establishing two relative-radius powers on the actual form residual is enough; a complete exponential asymptotic expansion is unnecessary for the first-moment objective.

For example, an exact finite-channel exterior equation whose smooth uniformly elliptic differential corrections have coefficients $O(\langle y\rangle^{-2})$, together with uniform elliptic regularity and the stated reconstruction property, meets the stronger condition $\langle y\rangle^2(H_C-E)u_C\in L^2$. This is an illustrative sufficient realization of the package. Such an equation has not been derived here for arbitrary BFSS eigenfunctions, and a leading scalar-vacuum compression alone does not establish it.

## Threshold and rank distinction

For SU(3) ordinary $\lambda_3>4$, every permitted $2+1$ internal type obeys $\mu_2\geq\lambda_3-2>2$. The unit's exact exterior analysis makes the reducing sum of these internal SU(2) sectors compact. Its channel thresholds are therefore locally finite, and an energy distinct from this label-compatible internal spectrum has the gap (5). The exact total Spin(9) projection commutes with the channel Hamiltonian and a radial relative weight. Color conjugation is handled by the established channel convention. These statements identify the gap input; they do not prove the weighted residual input.

For the sharp SU(3) superspin threshold, the admitted internal types instead obey $\mu_2\geq\lambda_3$. The [sharp superspin exterior proof](superspin-exterior-threshold.md) transfers that condition in an unweighted positive energy window. It cannot simply be reused inside a radial moment argument without a weighted transfer estimate.

For $N\geq5$, the full continuum $[0,\infty)$ in each known joint symmetry sector concerns the spectrum of the full operator and its available channels. It does not mean that every positive energy is a subsystem threshold. Conversely, the supplied unbounded SU(2) excited sequences give proper-cluster channels with arbitrarily large internal thresholds, so no fixed energy lies above all thresholds. An energy-by-energy nonthreshold argument needs local information about the admissible proper-cluster point spectra; there is no universal uppermost threshold to remove.

At an actual channel threshold, division by a nonzero momentum sphere in (10) is replaced by the singularity at zero relative momentum. The angular/inverse-square indicial parameter becomes decisive. In mass-normalized dimension $d=9(k-1)$, a coefficient $a/(2r^2)$ gives

\[
\nu^2=\frac{(d-2)^2}{4}+a,
\qquad L^2:\ \nu>1,
\qquad \int r|u|^2<\infty:\ \nu>\frac32.
\]

The free angular operator is nonnegative and leaves a large margin in $d\geq9$. This margin is usable only after the effective inverse-square coefficient and the coupling to lower open channels are controlled. The accepted zero-mode exterior estimate separately gives actual internal zero modes moments of every order $p<5$, as shown in [zero-mode-moment.md](zero-mode-moment.md). Neither fact proves a first moment for every positive threshold eigenfunction.

The remaining dynamical task is therefore specific: a weighted, full-label channel equation on all cluster overlaps. The transverse estimate and (3) have already removed fast-excited tails as an independent first-moment obstruction.
