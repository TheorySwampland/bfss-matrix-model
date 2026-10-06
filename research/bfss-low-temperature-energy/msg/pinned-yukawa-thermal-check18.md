# Yukawa instrument thermal check

Status: complete independent review. **PASS.**

Lacia read the complete [24-equation thermal source](pinned-yukawa-thermal18.md), every supporting paragraph, the [instrument task](pinned-yukawa-instrument-task18.md), [entry](../ENTRY.md), and [problem](../input/problem.md). The complete [kinetic derivation](pinned-yukawa-kinetic18.md), [kinetic check](pinned-yukawa-kinetic-check18.md), and [independent work mechanism](pinned-yukawa-work-mechanism-check18.md) were also read. The stated work theorem is an established input; its sharper constant in thermal source (4) agrees with the independent mechanism. No correction to the thermal source is required.

## Physical work input

Source (1)–(4) pass. The physical inequality \(H\ge M\) is applied on the complete singlet space. It gives
\[
F^2\le32NdR^2=\frac{64d}{m^2}M
\le\frac{64d}{m^2}H.
\]
No ambient gauge-invariant state is substituted for physical support. Bounded spectral functions of \(F\) preserve the latter and fermion parity.

The normalized Gaussian Kraus density has raw variance \(N^2\). Its channel has the stated unitary variance \(1/(4N^2)\), including off-diagonal position kernels. Scalar multiplication observables and spectral functions of \(F\) are fixed. The linked work mechanism retains the matrix connection and proves the exact upper bound quoted in source (4). Its positive kinetic contribution is \(30d/N^2\), and its cross bound contains \(30d\langle T\rangle\langle\|\mathsf h\|^2\rangle/N^4\) under the square root. With \(\|\mathsf h\|\le6R\), the actual moment bounds give \(O(\sqrt N)\). Finiteness is established before passivity supplies nonnegativity; no scalar IMS cancellation is invoked.

## Branch and entropy

Source (5)–(6) pass with the displayed constants. For the scalar spectral-pointer law, \(y=f+NG\) and \(|j-y/N|\le1/2\). Therefore
\[
(f/N-j)^2\le2G^2+\frac12,\qquad
\mathbb E j^2\le2\mathbb E(y/N)^2+\frac12
=\frac{2\langle F^2\rangle}{N^2}+\frac52.
\]
The discrete Gaussian comparison then gives precisely the entropy bound in (5). It can be justified by finite coarsening before passing to the complete countable law, so finite label entropy is not assumed in advance.

Since \(H\ge0\) and the output energy is finite, positive trace Tonelli proves that every positive-probability bin has finite \(H\)-energy and that its weighted energy is \(E+w_N\). Coercivity gives separate finite kinetic, quartic, and mass moments before entropy is used. At a smaller positive inverse temperature, the Gibbs entropy bound gives finite output entropy and finite average branch entropy. The fixed-cut oscillator estimate likewise gives finite reduced entropies and averages, without asserting transport across that cut.

The finite random-unitary mixture has nonnegative entropy gain. The ordinary Gibbs logarithm and finite energy give
\[
D(\bar\rho\Vert\rho)=\beta w_N-\Delta S.
\]
Countable Holevo information satisfies \(0\le\chi\le H_J\), hence \(H_J+\delta S\ge0\). Thus every entropy subtraction in (6) and the subsequent recorded identity is finite and has the stated sign.

## Positive translated pin and record

Source (7)–(12) pass. The form estimate
\[
W_{j,u}\le\frac{128d}{m^2N^2}H+2(j+u/N)^2I
\]
makes every positive translated pin finite on, and form-norm equivalent to, the original \(\mathcal Q(H)\). This is a quadratic matrix pin; no radial quartic domain or \(F^4\) moment is needed. The same estimate makes \(F\) infinitesimally form bounded.

Spectral calculus gives the uniform translated lattice bound. Physical Golden–Thompson and positive-pin min–max yield both the finite heat sum and the individual upper bound in (9). Original branch trials provide the integrable lower bound in (10), so the weighted logarithms are absolutely summable.

The upper weighted interval in (11) is the countable log-sum inequality:
\[
\sum_jp_j f_{j,a,u}\le\log\sum_j Z_{j,a,u}-H_J.
\]
The lower interval keeps the original branch entropy and the actual energy \(E+w_N\). These facts prove the exact recorded identity (12), including its \(-H_J-\delta S\) term. In particular its bound applies directly at each translated center family. The reference law is explicitly \(r_{j,a,u}\), its divergence is retained, and the original \(p_j\) is not changed.

## Strength comparison

Source (13)–(14) pass. The strength-\(\kappa\) Gibbs state first has a finite positive-pin moment by the smaller-temperature heat trace. It is therefore a legitimate trial at strength \(\kappa/2\). Its Gibbs inequality has the sign
\[
\frac{\beta\kappa}{2}\langle W_{j,u}\rangle_{\Gamma_{j,\kappa,u}}
\le f_{j,\kappa/2,u}-f_{j,\kappa,u}.
\]
The centers remain \(Nj+u\) at both strengths. Applying the upper and lower intervals in (11), with \(H_J+\delta S\ge0\), gives exactly
\[
P_u=\frac{2\ell_{\kappa/2}}{\beta}+2w_N+2\kappa B_u.
\]
This controls genuine Gibbs-reference moments under the actual label law; it is not a transfer of an unbounded observable from small relative entropy alone.

## Source and countable derivative

Source (15)–(20) pass. Completing the square gives
\[
u(h)=-\frac{hN^2}{2\kappa},\qquad
s_j(h)=hNj-\frac{h^2N^2}{4\kappa}.
\]
The normalized state equals the translated positive-pin state, while its log partition function must include \(-\beta s_j(h)\). Consequently the quadratic scalar in \(\Psi\) has the positive sign \(+\beta h^2N^2/(4\kappa)\). The label second moment controls all scalar averages.

For \(|h|\le b/N\), the translation is at most \(b/(2\kappa)\) bin widths. Minkowski gives the stated \(B_b\). Conditional ordinary variance is bounded by the deviation from that individual translated center, so (17) controls the average of the within-reference Kubo–Mori covariances.

The larger-band dominator is correct in detail. On \(|h|\le b'/N\),
\[
\langle W_{j,u(h)}\rangle_j
\le2v_j+\frac{(b')^2}{2\kappa^2}.
\]
Temperature convexity, the positive-pin upper heat bound, and the original branch trial yield exactly \(M_j\) in (18). Its actual average is finite. The two successive square bounds give
\[
\langle F^2\rangle_{\widehat\Gamma_j(h)}
\le4N^2j^2+\frac{(b')^2N^2}{\kappa^2}
+\frac{2N^2}{\kappa}M_j=L_j.
\]
Thus the finite actual label second moment and \(M_j\) make \(p_jL_j\) summable. This is a genuine per-bin uniform dominator, not merely a pointwise bound on the summed derivatives.

The common-form Duhamel argument applies at fixed rank because \(F^2\) is controlled by \(H\), and the positive translated Hamiltonian dominates \(H\). Smaller-temperature heat traces control the insertions. The first derivative is bounded by \(\beta\sqrt{L_j}\), whose actual average is finite by Cauchy–Schwarz; the second is bounded by \(\beta^2L_j\). The heat-logarithm and scalar bounds also dominate the functions. Dominated differentiation therefore proves (20), including band endpoints by restriction from the larger band. No reference label law is differentiated and no unrestricted linear-source heat sum is required.

## Two normalized costs

Source (21)–(24) pass. For the actual linear Hamiltonian the finite Gibbs cross-energy identity is
\[
D(\Pi_{h_0}\Vert\Pi_{h_1})
=\Psi(h_1)-\Psi(h_0)-(h_1-h_0)\Psi'(h_0).
\]
The finite moments and logarithm envelopes justify the countable sum before subtraction. Taylor's integral formula supplies the factor \(1/2\), in either orientation.

The adjacent-rank values are exact:
\[
c_N=\frac{3(N-2)}{N^2-1}\le\frac3N,\qquad
d_{N-1}=N(N-2).
\]
Thus \(b=3\) contains both \(0\) and \(-c_N\). The initial recorded comparison applies directly to both associated translated reference laws via (12). Independently, the fixed-actual-law reference divergence is bounded in both directions by \(9\beta^2P_3/(2\kappa)\). These are distinct estimates and no triangle inequality combines their states.

Since \(P_3=O(1+w_N)\), each numerator in (24) is \(O(1+w_N)\). With \(w_N=O(\sqrt N)\), division by \(N(N-2)\) gives the displayed \(O(N^{-3/2})\), and all three nonnegative allowances are summable. The more general condition \(\sum(1+w_N)/N^2<\infty\) is sufficient as stated.

## Scope verdict

The complete source proves an actual physical instrument with finite countable branches and a summable recorded-reference cost, together with a summable finite Yukawa source remainder at the physical coefficient. Its resulting covariance bound is \(O(N^{5/2})\); an \(O(N^2)\) bound is not inferred.

The source correctly keeps the separate first-order heat change, the nonproduct corner-channel issue, and the failure of automatic corner-charge preservation outside this theorem. It does not claim a full rank-pressure comparison, unpinned susceptibility theorem, or the original thermal limit. The linked optional finite-width curvature bridge is properly left conditional. No mathematical defect was found, and no source or frozen file was edited in this review.
