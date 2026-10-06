# Finite Gram source band check

Lacia read the complete entry, problem, [band suggestion](pinned-gram-band-suggestion18.md), [Gaussian pinned comparison](../work/gaussian-pinned-gibbs.md), and all twenty equations and supporting paragraphs of the [source draft](pinned-gram-source-band18.md). The complete argument passes independently. This check changes only this message; the completed pointwise response and frozen sources remain unchanged.

The result is a genuine finite-step improvement: for the original actual Gaussian law held fixed, the Gram-source covariance is \(O(N^2)\) throughout \(|h|\le b/N\), and the relative entropy between two references in that interval is \(O(N^2|h_1-h_0|^2)\) in either direction. The pin square completion does not apply to the unresolved Yukawa source.

## Scalar completion

Use the source notation and \(\epsilon=1/N\). A direct expansion gives

\[
\begin{aligned}
H+\kappa N^2\|Q-C_j\|^2+hN^2\operatorname{tr}(AQ)
&=H+\kappa N^2\|Q-C_j(h)\|^2+s_j(h),\\
C_j(h)&=C_j-\frac{hA}{2\kappa},\\
s_j(h)&=N^2\left[h\operatorname{tr}(AC_j)
-\frac{h^2\|A\|^2}{4\kappa}\right].
\end{aligned}
\tag{1}
\]

Thus the source state equals the positive-pin state at the translated center, while its heat logarithm is \(f_j(h)=\widetilde f_{j,\kappa}(h)-\beta s_j(h)\). The center in every auxiliary-strength comparison must remain the one in (1), with the fixed target \(\kappa\). The source does so.

The scalar is necessary when taking two derivatives. Once the common-domain Duhamel identities are justified as below,

\[
\begin{aligned}
\partial_h^2\widetilde f_{j,\kappa}(h)
&=\beta^2\operatorname{Cov}_{\rm KM,\Gamma_j(h)}(G_A,G_A)
-\frac{\beta N^2\|A\|^2}{2\kappa},\\
f_j''(h)
&=\beta^2\operatorname{Cov}_{\rm KM,\Gamma_j(h)}(G_A,G_A).
\end{aligned}
\tag{2}
\]

Indeed the translated pin has first derivative \(G_A-N^2\operatorname{tr}(AC_j(h))\) and second derivative \(N^2\|A\|^2/(2\kappa)\). Its first derivative differs from \(G_A\) by a scalar. The source uses only the linear-source \(f_j\) as a convex function of \(h\); it does not drop the scalar curvature in (2).

## Original mean pin

The actual joint pointer law is \(Y=Q+N^{-1}G_{45}\), with centered standard Gaussian noise. Its rounded center satisfies \(\|Y-C_J\|\le\sqrt{45}/(2N)\). The original Gaussian multiplication identity therefore gives

\[
\left\|\sum_jp_j(\langle Q\rangle_{\rho_j}-C_j)\right\|
=\|\mathbb E(Y-C_J)\|
\le\frac{\sqrt{45}}{2N}.
\tag{3}
\]

No state-dependent change of \(p_j\) is involved. Expanding the translated pin before averaging gives the exact expression

\[
\begin{aligned}
\overline V(h)
&=\overline V(0)
+\frac{hN^2}{\kappa}\operatorname{tr}\!\left[A\sum_jp_j(\langle Q\rangle_{\rho_j}-C_j)\right]
+\frac{h^2N^2\|A\|^2}{4\kappa^2}\\
&\le\frac{225}{2}
+\frac{b\sqrt{45}\|A\|}{2\kappa}
+\frac{b^2\|A\|^2}{4\kappa^2}
=V_b,\qquad |h|\le b/N.
\end{aligned}
\tag{4}
\]

In particular the last denominator is \(4\kappa^2\), as written in the source. The full \(O(1)\) estimate is at the original physical Yukawa coefficient; no coefficient selection or return step occurs.

## Translated lattice and record

For every matrix configuration and every real \(h\), in the forty-five Frobenius coordinates,

\[
\begin{aligned}
\sum_{j\in\mathbb Z^{45}}e^{-\beta\eta W_j(h)}
&=\sum_j\exp\!\left[-\beta\eta
\left\|NQ-j+\frac{NhA}{2\kappa}\right\|^2\right]\\
&\le\left(1+\sqrt{\frac\pi{\beta\eta}}\right)^{45}
=C_{\rm lat}(\eta).
\end{aligned}
\tag{5}
\]

The shift has no effect on the uniform lattice constant. The established positive-form Golden–Thompson passage, followed by the nonnegative trace sum, yields \(0<\widetilde{\mathcal Z}_{\eta}(h)\le C_{\rm lat}(\eta)Z\). These are gauge-invariant positive pins on the full physical Hilbert space. Their raw centers need not be positive semidefinite, and no projection or removal of bins is made.

With the translated positive-pin law \(\widetilde r^{\eta,h}\), the exact record is

\[
\begin{aligned}
\mathfrak D_{\eta,h}
&=D(p\Vert\widetilde r^{\eta,h})
+\sum_jp_jD(\rho_j\Vert\widetilde\Gamma_{j,\eta}(h))\\
&=\log\frac{\widetilde{\mathcal Z}_{\eta}(h)}Z
+\beta(e+\eta\overline V(h))-\delta S_N-H(p)\\
&\le\log C_{\rm lat}(\eta)+\beta e+\beta\eta\overline V(h).
\end{aligned}
\tag{6}
\]

The last sign follows from \(\delta S_N+H(p)\ge0\). Before subtraction, the trial lower bound and positive-pin upper bound give
\(-\beta\langle H+\eta W_j(h)\rangle_{\rho_j}\le\widetilde f_{j,\eta}(h)\le\log Z\).
The finite original energy mean and (4) therefore make the heat logarithms absolutely summable against \(p_j\). The established original record and branch entropies are finite. The scalar in (1) is also absolutely summable, since the actual center second moment is finite. Thus the source heat logarithms are summable as well.

The source scalar cancels separately in each conditional relative entropy. It does not cancel from a proposed natural source label law. The source correctly normalizes only \(\widetilde{\mathcal Z}_{\eta}(h)\) and makes no claim that \(\sum_j e^{f_j(h)}\) is finite. This distinction avoids any unproved positivity assumption on the unpinned anisotropic mass at small rank.

## Reference moment and covariance

Fix \(h\). The common positive quartic form domain and the heat trace at \(\beta/2\) ensure that the strength-\(\kappa\) Gibbs state has finite pin energy and is an admissible trial at strength \(\kappa/2\). Consequently

\[
\frac{\beta\kappa}{2}\langle W_j(h)\rangle_{\Gamma_j(h)}
\le\widetilde f_{j,\kappa/2}(h)-\widetilde f_{j,\kappa}(h).
\tag{7}
\]

Subtracting the two original-branch Gibbs identities expresses the right side as
\(D(\rho_j\Vert\widetilde\Gamma_{j,\kappa/2})-D(\rho_j\Vert\widetilde\Gamma_{j,\kappa})+(\beta\kappa/2)\langle W_j(h)\rangle_{\rho_j}\).
All countable sums are finite by (6). Discarding the indicated nonnegative branch and label divergences gives

\[
\sum_jp_j\langle\kappa W_j(h)\rangle_{\Gamma_j(h)}
\le\frac{2\log C_{\rm lat}(\kappa/2)}\beta
+2e+2\kappa\overline V(h)
\le B_b.
\tag{8}
\]

The constants match source (10), including the two copies of the original mean pin. The fact that \(\widetilde r^{\kappa/2,h}\) and \(\widetilde r^{\kappa,h}\) differ is harmless: neither is substituted for the fixed averaging law \(p\).

For the scalar \(g_j(h)=N^2\operatorname{tr}(AC_j(h))\), pointwise Cauchy–Schwarz gives \((G_A-g_j(h))^2\le N^2\|A\|^2W_j(h)\). The logarithmic-mean bound on Kubo–Mori covariance and the minimizing property of the ordinary mean imply

\[
\sum_jp_j\operatorname{Cov}_{\rm KM,\Gamma_j(h)}(G_A,G_A)
\le\frac{N^2\|A\|^2}{\kappa}
\sum_jp_j\langle\kappa W_j(h)\rangle_{\Gamma_j(h)}
\le\frac{B_b\|A\|^2}{\kappa}N^2.
\tag{9}
\]

Centering remains inside each reference. The covariance of a mixture would add unrelated label fluctuations and is not used.

## Countable differentiability

The source's explicit dominator is correct. For \(b'>b\), inverse-temperature convexity and the original branch trial bound give

\[
\begin{aligned}
\kappa\langle W_j(h)\rangle_{\Gamma_j(h)}
&\le\langle H+\kappa W_j(h)\rangle_{\Gamma_j(h)}\\
&\le\frac2\beta[\log Z(\beta/2)]_+
+2E_j+4\kappa V_j(0)+\frac{(b')^2\|A\|^2}{\kappa}
=M_j,
\quad |h|\le b'/N.
\end{aligned}
\tag{10}
\]

Here \(E_j=\langle H\rangle_{\rho_j}\) and \(V_j(0)=\langle W_j(0)\rangle_{\rho_j}\). The factor in the last term follows from \(V_j(h)\le2V_j(0)+(b')^2\|A\|^2/(2\kappa^2)\). Thus \(\sum_jp_jM_j<\infty\). The source's squared-moment estimate
\(\langle G_A^2\rangle\le2N^4\|A\|^2\|C_j(h)\|^2+2N^2\|A\|^2M_j/\kappa\)
then supplies a uniform summable dominator, since \(\sum_jp_j\|C_j\|^2<\infty\). Cauchy–Schwarz also dominates the first derivative.

At fixed bin and rank, the quadratic source is infinitesimally form bounded relative to the positive radial quartic. The squared insertion is controlled by the pin plus a scalar. The common-domain heat estimate at a smaller inverse temperature makes the two Duhamel insertions integrable. It therefore yields the two derivatives in source (13). The dominator in (10), on the larger band, permits both countable differentiations and continuity of the resulting derivatives. Hence the complete fixed-weight \(\Phi_N=\sum_jp_jf_j\) is \(C^2\) on a neighborhood of the stated closed band and obeys source (16). No reference-label derivative appears.

## Finite step and tail

For \(\delta=h_1-h_0\), the Gibbs logarithms give the signs directly:

\[
\begin{aligned}
D(\Gamma_j(h_0)\Vert\Gamma_j(h_1))
&=f_j(h_1)-f_j(h_0)-\delta f_j'(h_0),\\
D(\Gamma_j(h_1)\Vert\Gamma_j(h_0))
&=f_j(h_0)-f_j(h_1)+\delta f_j'(h_1).
\end{aligned}
\tag{11}
\]

The common-label record \(\Pi_h=\bigoplus_jp_j\Gamma_j(h)\) has no label-divergence contribution between its two endpoints. Each forward remainder is
\(\delta^2\int_0^1(1-t)f_j''(h_0+t\delta)\,dt\).
All integrands are nonnegative, so Tonelli alone also justifies averaging this formula. Using (9) and its factor \(\beta^2\) from (2) proves

\[
0\le D(\Pi_{h_0}\Vert\Pi_{h_1}),\,
D(\Pi_{h_1}\Vert\Pi_{h_0})
\le\frac{\beta^2B_b\|A\|^2}{2\kappa}
N^2\delta^2.
\tag{12}
\]

Both endpoints and their connecting segment lie inside the band. This verifies both orientations and the factor \(1/2\) in source (19), including \(h_0=0\). It is a remainder at the prescribed reference, rather than at a selected exceptional parameter.

For \(|\delta|\le c/N\), the remainder is \(O(1)\). The source's exact rank-normalized tail follows from

\[
\sum_{N\ge N_0}\frac1{N^2-1}
=\frac12\sum_{N\ge N_0}\left(\frac1{N-1}-\frac1{N+1}\right)
=\frac12\left(\frac1{N_0-1}+\frac1{N_0}\right).
\tag{13}
\]

This numerical summability uses each rank's own actual law and has no cross-rank relative-entropy chain interpretation. It also does not sum the first-order change of source free energy, which has not been removed from the physical Hamiltonian. The full Yukawa susceptibility and the original thermal limit remain outside the theorem.

## Review result

All source equations (1)–(20), countable finiteness statements, scalar signs, covariance factors, and scope restrictions pass. No source correction is required. The theorem adds a finite-step conclusion to the earlier source-zero Gram estimate while retaining the original physical model and original label law.
