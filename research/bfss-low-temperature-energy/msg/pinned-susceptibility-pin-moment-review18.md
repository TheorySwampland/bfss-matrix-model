# Pinned susceptibility pin-moment review

## Verdict

PASS for equations (1)–(8) of [the susceptibility mechanism](pinned-susceptibility-mechanism18.md). The pin-strength comparison proves an \(O_{m,I,\kappa}(1)\) actual-label average of the pin energy in the genuine pinned Gibbs references. It also proves the stated \(O(N^2)\) average of the within-reference Kubo–Mori covariance for each quadratic scalar Gram source. The proof retains the original actual law \(p_j\), establishes the required reference moments before using the Gibbs trial state, and involves finite countable sums.

No correction to the displayed formulas is needed. The common-domain and retained-label details are supplied below. These results concern the physical Yukawa coefficient and Gram sources. They do not prove the desired upper Yukawa susceptibility along its coefficient interval, and they are not covariance bounds for an unrecorded mixture of the different reference states.

## Common form and Gibbs moment

Fix \(N,m,j\). Write \(H=H_{N,m}\) on the original full-singlet Hilbert space and choose any finite lower bound \(b\) for \(H\). The physical massless positivity permits \(b=0\), but that stronger fact is unnecessary here. The nonnegative multiplication form
\[
w_j[\psi]=\int N^2\|Q(X)-C_j\|_{\mathrm F}^2
\|\psi(X)\|_{\mathrm Fock}^2\,dX
\]
is gauge invariant. For every positive \(\kappa\), the form sum has the same dense domain
\[
\mathcal D_j=\mathcal D(q_H)\cap\mathcal D(W_j^{1/2}),
\qquad
q_{j,\kappa}=q_H+\kappa w_j.
\tag{1}
\]
After subtracting \(b\), both summands are nonnegative and closed. The intersection contains the dense invariant smooth compact core, and the form sum is closed. The form norms for any two positive strengths are equivalent. Thus using one Gibbs state as a trial for the other introduces no domain change.

The asserted quartic control can also be made explicit. Positivity of the Gram matrix gives \(R^4/(9N^2)\le\|Q\|^2\le R^4/N^2\), so
\[
\frac{R^4}{18}-N^2\|C_j\|^2
\le W_j
\le2R^4+2N^2\|C_j\|^2.
\tag{2}
\]
Consequently the pin multiplication form has the same domain as the radial quartic form, up to its finite center-dependent constant. None of these domain assertions requires a bound uniform in the individual center.

Form ordering gives \(H_{j,\kappa}\ge H\), hence a finite heat trace at every positive inverse temperature by min–max. In particular its heat trace at \(\beta/2\) is finite. Spectral calculus therefore gives
\(\operatorname{Tr}(H_{j,\kappa}-b)e^{-\beta H_{j,\kappa}}<\infty\).
The form inequality
\[
0\le\kappa W_j\le H_{j,\kappa}-b
\]
then proves
\[
\langle W_j\rangle_{\Gamma_{j,\kappa}}<\infty,
\qquad
\langle H_{j,\kappa}\rangle_{\Gamma_{j,\kappa}}<\infty,
\qquad
S(\Gamma_{j,\kappa})
=\beta\langle H_{j,\kappa}\rangle_{\Gamma_{j,\kappa}}
+f_j(\kappa)<\infty.
\tag{3}
\]
These are pointwise statements in each bin, proved before averaging or using the new pin bound. They avoid circularly using the desired estimate to justify its own Gibbs trial state.

For \(0<\kappa_0<\kappa_1\), (3) and the common form domain also give finite \(H_{j,\kappa_0}\) form energy in \(\Gamma_{j,\kappa_1}\). Its finite Gibbs relative-entropy identity is
\[
D(\Gamma_{j,\kappa_1}\Vert\Gamma_{j,\kappa_0})
=f_j(\kappa_0)-f_j(\kappa_1)
-\beta(\kappa_1-\kappa_0)
\langle W_j\rangle_{\Gamma_{j,\kappa_1}}\ge0.
\tag{4}
\]
This proves source equation (5) directly, without differentiation of an unbounded pin or passage through a family of truncations. The reference densities are faithful on the same original physical Hilbert space.

## Fixed actual law

The actual instrument at \(\epsilon=1/N\), including \(p_j,\rho_j,C_j\), is independent of the reference pin strength. Its completed bound supplies
\[
\sum_jp_j\langle W_j\rangle_{\rho_j}\le\frac{225}{2},
\qquad
\sum_jp_jD(\rho_j\Vert\Gamma_{j,\kappa})
\le L_\kappa-D(p\Vert r^\kappa)\le L_\kappa.
\tag{5}
\]
Both original-branch heat logarithm sums are absolutely convergent for each fixed positive strength. Thus the finite branch identities may be subtracted and averaged with these same \(p_j\), proving source equation (3). Form ordering gives \(f_j(\kappa_0)\ge f_j(\kappa_1)\) in every bin. Retaining the available label term, the slightly sharper averaged estimate is
\[
\begin{aligned}
0\le\sum_jp_j[f_j(\kappa_0)-f_j(\kappa_1)]
&\le L_{\kappa_0}-D(p\Vert r^{\kappa_0})
+\frac{225}{2}\beta(\kappa_1-\kappa_0)\\
&\le L_{\kappa_0}
+\frac{225}{2}\beta(\kappa_1-\kappa_0).
\end{aligned}
\tag{6}
\]
The only discarded branch term is the nonnegative average of \(D(\rho_j\Vert\Gamma_{j,\kappa_1})\). The final line also discards a nonnegative classical divergence. It neither identifies \(r^{\kappa_0}\) with \(r^{\kappa_1}\) nor replaces the actual weights by either reference law. This verifies source equations (2)–(4), including the claimed countable finiteness.

Combining (4) with (6) and choosing \(\kappa_0=\kappa/2\), \(\kappa_1=\kappa\) yields source equation (6):
\[
\sum_jp_j\langle\kappa W_j\rangle_{\Gamma_{j,\kappa}}
\le\frac{2L_{\kappa/2}}\beta+\frac{225}{2}\kappa
=B_\kappa.
\tag{7}
\]
The additional subtraction \(-2D(p\Vert r^{\kappa/2})/\beta\) can be retained, but is unnecessary for the asserted bound. An explicit uniform version is
\[
B_\kappa
\le\frac{90}{\beta}
\log\left(1+\sqrt{\frac{2\pi}{\beta\kappa}}\right)
+5C_R+225\kappa.
\tag{8}
\]
All constants here are bounded for fixed \(m>0\), \(\kappa>0\), and \(\beta\in I\Subset(0,\infty)\), independently of rank. Because the left side is a sum of nonnegative already-defined moments, (6) establishes its finite countable average directly. No transfer theorem for an unbounded observable from one small relative entropy is being assumed.

## Gram covariance

Let \(G_A=N^2\operatorname{tr}(AQ)\) for a fixed real symmetric \(A\), and set \(g_{A,j}=N^2\operatorname{tr}(AC_j)\). The pointwise inequality is
\[
(G_A-g_{A,j})^2
\le N^2\|A\|_{\mathrm F}^2W_j.
\tag{9}
\]
Thus \(G_A\) has a finite second moment in every \(\Gamma_{j,\kappa}\). The source uses the centered Kubo–Mori convention without a factor of \(\beta\). In a Gibbs eigenbasis, its quadratic form weights \(|(G_A-\langle G_A\rangle)_{ab}|^2\) by the logarithmic mean of the two density eigenvalues. That mean is bounded by their arithmetic mean. The resulting absolutely convergent positive sum gives
\[
\operatorname{Cov}_{\mathrm{KM},\Gamma_{j,\kappa}}(G_A,G_A)
\le\operatorname{Var}_{\Gamma_{j,\kappa}}(G_A)
\le\left\langle(G_A-g_{A,j})^2\right\rangle_{\Gamma_{j,\kappa}}.
\tag{10}
\]
Combining (9)–(10) with (7) proves source equation (7), with exactly \(N^2B_\kappa\|A\|_{\mathrm F}^2/\kappa\). Every expectation is on the genuine reference in its own bin, and the averaging weights remain the original \(p_j\).

For the pressure interpretation, a linear Hamiltonian perturbation \(H_{j,\kappa}+tG_A\) has the same form domain near \(t=0\). Indeed, for every \(\delta>0\), (9) gives
\[
|G_A-g_{A,j}|
\le\delta W_j+\frac{N^2\|A\|_{\mathrm F}^2}{4\delta}.
\tag{11}
\]
Consequently the source perturbation is infinitesimally form bounded, and a fixed local interval in \(t\) is bounded below by a positive-strength pinned form minus a finite scalar. More explicitly, (9) and \(\kappa W_j\le H_{j,\kappa}-b\) give the insertion bound \(\|(G_A-g_{A,j})e^{-s(H_{j,\kappa}-b)}\|=O(s^{-1/2})\). The corresponding first and second Duhamel integrals have integrable insertion singularities, while the heat trace at a smaller inverse temperature controls the remaining trace factors. This justifies the fixed-rank derivatives on the common domain. At the original point,
\[
\left.\frac{d^2}{dt^2}\log\operatorname{Tr}_{\rm phys}
e^{-\beta(H_{j,\kappa}+tG_A)}\right|_{t=0}
=\beta^2\operatorname{Cov}_{\mathrm{KM},\Gamma_{j,\kappa}}(G_A,G_A).
\tag{12}
\]
The factor \(\beta^2\) in the source is therefore correct. The averaged covariance bound itself requires no exchange of a derivative with the countable bin sum, and makes no claim of a rank-uniform susceptibility bound on an entire perturbed coefficient interval.

## Moment consequence and scope

Dividing (7) by \(\kappa N^2\) gives the first inequality in source equation (8). The pointwise bound \(\|Q\|^2\le2\|C_j\|^2+2\|Q-C_j\|^2\) gives its second inequality. The completed actual raw-center moment is bounded uniformly in rank. Therefore
\[
\sum_jp_j\left\langle\|Q\|_{\mathrm F}^2\right\rangle_{\Gamma_{j,\kappa}}
=O_{m,I,\kappa}(1),
\qquad
\kappa N^2\sum_jp_j
\left\langle\|Q\|_{\mathrm F}^2\right\rangle_{\Gamma_{j,\kappa}}
=O_{m,I,\kappa}(N^2).
\tag{13}
\]
This supplies precisely the previously unbounded averaged Gram term in the physical-coefficient thermal dilation curvature. It does not reverse the already proved lower Yukawa susceptibility inequality.

The covariance bound is \(\sum_jp_j\operatorname{Cov}_{\mathrm{KM},\Gamma_{j,\kappa}}\), with centering performed within each reference. It is not a bound on the covariance of \(\sum_jp_j\Gamma_{j,\kappa}\), whose variation of conditional means is additional information. Likewise, a Gram source is quadratic in scalar coordinates, whereas the Yukawa source retains fermionic and angular components. No upper bound on their remaining covariance is obtained by (9). The source states these limitations correctly.

All eight audited source equations and their domain and countable-sum claims pass. Only this assigned message file was written; no frozen source, canonical document, or commit was changed.
