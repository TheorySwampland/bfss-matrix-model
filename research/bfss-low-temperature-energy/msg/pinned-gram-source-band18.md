# Finite Gram source band

The [band suggestion](pinned-gram-band-suggestion18.md) yields a new finite-step theorem beyond the source-zero Gram covariance in the [pin-strength mechanism](pinned-susceptibility-mechanism18.md). The proof below keeps the original Gaussian bin law fixed, including during differentiation, and separately records the scalar from completing the pin square. Only a translated positive-pin partition sum is normalized. No unrestricted sum of source partition functions is required. The complete [independent check](pinned-gram-source-band-check18.md) passes all twenty equations and their domain, label, scalar, differentiation, and scope claims.

The established [Gaussian construction](../work/gaussian-gram-conditioning.md) and [pinned Gibbs comparison](../work/gaussian-pinned-gibbs.md) are inputs. Fix \(m>0\), \(\beta\in I\Subset(0,\infty)\), \(\kappa>0\), \(b\ge0\), and a fixed real symmetric flavor matrix \(A\). All norms on flavor matrices below are Frobenius norms unless indicated. At rank \(N\ge3\), take the original instrument at \(\epsilon=1/N\), with actual branches \(p_j,\rho_j\), raw centers \(C_j=j/N\), and original physical Gibbs state \(\rho=e^{-\beta H}/Z\). Every fermion and the original full-singlet space are retained. The constants are uniform in \(N\) for fixed \(m,I,\kappa,b,A\).

## Actual center and source scalar

Put
\[
G_A=N^2\operatorname{tr}(AQ),\qquad
W_j(h)=N^2\|Q-C_j(h)\|^2,\qquad
C_j(h)=C_j-\frac{hA}{2\kappa},\qquad |h|\le\frac bN.
\tag{1}
\]
The center translation in (1) uses the fixed target strength \(\kappa\), even when an auxiliary strength is introduced later. The exact source Hamiltonian and its scalar completion are
\[
\begin{aligned}
H_j^{\rm src}(h)&=H+\kappa W_j(0)+hG_A
=H+\kappa W_j(h)+s_j(h)I,\\
s_j(h)&=N^2\left[h\operatorname{tr}(AC_j)
-\frac{h^2\|A\|^2}{4\kappa}\right].
\end{aligned}
\tag{2}
\]
For any positive auxiliary strength \(\eta\), define the positive-pin family
\[
\begin{aligned}
\widetilde H_{j,\eta}(h)&=H+\eta W_j(h),&
\widetilde f_{j,\eta}(h)&=\log\operatorname{Tr}_{\rm phys}e^{-\beta\widetilde H_{j,\eta}(h)},\\
\widetilde\Gamma_{j,\eta}(h)&=
 e^{-\beta\widetilde H_{j,\eta}(h)-\widetilde f_{j,\eta}(h)},&
f_j(h)&=\widetilde f_{j,\kappa}(h)-\beta s_j(h),\\
\Gamma_j(h)&=e^{-\beta H_j^{\rm src}(h)-f_j(h)}
=\widetilde\Gamma_{j,\kappa}(h).
\end{aligned}
\tag{3}
\]
Thus the source reference state equals the translated-pin state in its own bin. Their heat logarithms differ by the nonconstant label scalar in (2).

The actual Gaussian pointer is \(Y=Q+N^{-1}G_{45}\), with zero mean noise, and its raw center differs from \(Y\) by at most \(\sqrt{45}/(2N)\). The original branches preserve multiplication expectations in mean. Consequently
\[
\begin{aligned}
\overline V(0)&:=\sum_jp_j\langle W_j(0)\rangle_{\rho_j}
\le\frac{225}{2},\\
\left\|\sum_jp_j\bigl(\langle Q\rangle_{\rho_j}-C_j\bigr)\right\|
&\le\frac{\sqrt{45}}{2N},\\
\overline V(h)&:=\sum_jp_j\langle W_j(h)\rangle_{\rho_j}
\le\frac{225}{2}
+\frac{b\sqrt{45}\|A\|}{2\kappa}
+\frac{b^2\|A\|^2}{4\kappa^2}
=:V_b.
\end{aligned}
\tag{4}
\]
The last line expands the square before averaging. Its cross term is \(hN^2\operatorname{tr}(A\sum_jp_j(\langle Q\rangle_j-C_j))/\kappa\); (4) controls its absolute value. One could instead use the larger constant \((\sqrt{225/2}+b\|A\|/(2\kappa))^2\), so no improvement from the mean rounding estimate is needed for the theorem.

## Translated recorded comparison

The centers \(C_j(h)\) form a translate of the same full lattice. The uniform shifted Gaussian lattice bound and the established positive-form Golden–Thompson argument give
\[
\begin{aligned}
0<\widetilde{\mathcal Z}_{\eta}(h)
&:=\sum_j e^{\widetilde f_{j,\eta}(h)}
\le C_{\rm lat}(\eta)Z,\\
C_{\rm lat}(\eta)
&=\left(1+\sqrt{\frac{\pi}{\beta\eta}}\right)^{45},\qquad
\widetilde r_j^{\eta,h}
=\frac{e^{\widetilde f_{j,\eta}(h)}}{
\widetilde{\mathcal Z}_{\eta}(h)}.
\end{aligned}
\tag{5}
\]
The sum is over the complete original lattice; the original actual law is not translated or reweighted. The positive pin is gauge invariant. Since \(H\ge0\) on the physical space, the common form sum \(H+\eta W_j(h)\) has finite heat trace by ordering, and has finite Gibbs energy, pin moment, and entropy using its heat trace at \(\beta/2\). All positive \(\eta\) and finite \(h\) have the same form domain, because the pin controls a positive radial quartic and translating its center changes only lower-degree terms.

Let \(e=e_{1/N}\le5C_R/2\), let \(\delta S_N=\sum_jp_jS(\rho_j)-S(\rho)\), and let \(H_J=H(p)\). With \(\Omega=\bigoplus_jp_j\rho_j\), the exact recorded identity is
\[
\begin{aligned}
\mathfrak D_{\eta,h}
&:=D\!\left(\Omega\middle\Vert
\bigoplus_j\widetilde r_j^{\eta,h}
\widetilde\Gamma_{j,\eta}(h)\right)\\
&=D(p\Vert\widetilde r^{\eta,h})
+\sum_jp_jD(\rho_j\Vert\widetilde\Gamma_{j,\eta}(h))\\
&=\log\frac{\widetilde{\mathcal Z}_{\eta}(h)}Z
+\beta\bigl(e+\eta\overline V(h)\bigr)
-\delta S_N-H_J\\
&\le\log C_{\rm lat}(\eta)+\beta e
+\beta\eta\overline V(h)
=:L_{\eta,h}.
\end{aligned}
\tag{6}
\]
The last line uses the established nonnegativity \(\delta S_N+H_J\ge0\). Every signed sum is finite before subtraction: the original branch energy has finite mean, (4) controls the mean translated pin, and
\(-\beta\langle\widetilde H_{j,\eta}(h)\rangle_{\rho_j}
\le\widetilde f_{j,\eta}(h)\le\log Z\).
These inequalities give absolute \(p_j\)-summability of the positive-pin heat logarithms; the original record and branch entropies are finite. The actual center second moment is finite, so \(\sum_jp_j|s_j(h)|<\infty\) and the source heat logarithms in (3) are also absolutely summable.

For clarity, the source scalar cancels in each branch Gibbs identity as follows:
\[
\begin{aligned}
D(\rho_j\Vert\Gamma_j(h))
&=-S(\rho_j)+\beta\langle H_j^{\rm src}(h)\rangle_{\rho_j}+f_j(h)\\
&=-S(\rho_j)+\beta\langle H+\kappa W_j(h)\rangle_{\rho_j}
+\widetilde f_{j,\kappa}(h).
\end{aligned}
\tag{7}
\]
Therefore (6) at \(\eta=\kappa\) is a true source-reference comparison using the explicitly stated translated-pin label law. It is not a claim about a natural source label law proportional to \(e^{f_j(h)}\). The unrestricted sum \(\sum_j e^{f_j(h)}\) is neither needed nor asserted finite. In particular a small rank can make the unpinned anisotropic mass in \(H+hG_A\) fail to be positive, although each individually pinned source Hamiltonian remains stable by (2).

## Two-strength bound throughout the band

Fix \(h\) and use the same centers \(C_j(h)\) for strengths \(\kappa/2\) and \(\kappa\). Subtracting the two finite original-branch Gibbs identities gives
\[
\begin{aligned}
\widetilde f_{j,\kappa/2}(h)
-\widetilde f_{j,\kappa}(h)
&=D(\rho_j\Vert\widetilde\Gamma_{j,\kappa/2}(h))
-D(\rho_j\Vert\widetilde\Gamma_{j,\kappa}(h))\\
&\quad+\frac{\beta\kappa}{2}
\langle W_j(h)\rangle_{\rho_j}.
\end{aligned}
\tag{8}
\]
The reference at strength \(\kappa\) is an admissible finite-energy trial at strength \(\kappa/2\), by the common domain and the already finite pin moment. Its Gibbs variational inequality gives
\[
\frac{\beta\kappa}{2}
\langle W_j(h)\rangle_{\Gamma_j(h)}
\le\widetilde f_{j,\kappa/2}(h)
-\widetilde f_{j,\kappa}(h).
\tag{9}
\]
Combining (6), (8), and (9) with the same original weights yields
\[
\boxed{
\begin{aligned}
\sum_jp_j\langle\kappa W_j(h)\rangle_{\Gamma_j(h)}
&\le\frac{2\log C_{\rm lat}(\kappa/2)}\beta
+2e+2\kappa\overline V(h)\\
&\le\frac{2\log C_{\rm lat}(\kappa/2)}\beta
+2e+2\kappa V_b
=:B_b=O_{m,I,\kappa,b,A}(1),
\qquad |h|\le b/N.
\end{aligned}}
\tag{10}
\]
The nonnegative label divergence at strength \(\kappa/2\) and the nonnegative branch divergence at strength \(\kappa\) have only been discarded in this upper bound. Neither reference label law replaces \(p_j\).

Set \(g_j(h)=N^2\operatorname{tr}(AC_j(h))\), which is a scalar within the individual bin. The quadratic multiplication inequality and the arithmetic-mean upper bound on the logarithmic mean give
\[
\begin{aligned}
(G_A-g_j(h))^2&\le N^2\|A\|^2W_j(h),\\
\operatorname{Cov}_{{\rm KM},\Gamma_j(h)}(G_A,G_A)
&\le\operatorname{Var}_{\Gamma_j(h)}(G_A)
\le\langle(G_A-g_j(h))^2\rangle_{\Gamma_j(h)}.
\end{aligned}
\tag{11}
\]
The Kubo–Mori covariance is centered within its own reference, with no factor of \(\beta\) in its definition. Therefore
\[
\boxed{
\sup_{|h|\le b/N}\sum_jp_j
\operatorname{Cov}_{{\rm KM},\Gamma_j(h)}(G_A,G_A)
\le\frac{B_b}{\kappa}N^2\|A\|^2.
}
\tag{12}
\]
This is an estimate for the original actual-label average of conditional covariances. It is not the covariance of an unrecorded mixture.

## Countable differentiation

At fixed \(j,N\), the source perturbation \(hG_A\) is infinitesimally form bounded relative to the positive quartic pin. Equation (11) also bounds its squared centered insertion by that pin. On any finite interval of \(h\), the source form has a uniform lower shift and a smaller-temperature heat trace. The common-domain Duhamel argument therefore yields
\[
f_j'(h)=-\beta\langle G_A\rangle_{\Gamma_j(h)},\qquad
f_j''(h)=\beta^2
\operatorname{Cov}_{{\rm KM},\Gamma_j(h)}(G_A,G_A).
\tag{13}
\]
One direct justification uses \(W_j(h)\le\widetilde H_{j,\kappa}(h)/\kappa\) to bound the centered insertion times the positive-pin heat semigroup by \(O(t^{-1/2})\). The two Duhamel insertion singularities are integrable, while the heat trace at a smaller inverse temperature controls the remaining trace factor. The scalar in (2) merely multiplies the heat operator and does not change this argument.

For an explicit countable dominator, use a slightly larger band \(|h|\le b'/N\), where \(b'>b\). Write \(E_j=\langle H\rangle_{\rho_j}\ge0\), \(V_j(0)=\langle W_j(0)\rangle_{\rho_j}\), and
\[
\begin{aligned}
M_j&=\frac2\beta[\log Z(\beta/2)]_+
+2E_j+4\kappa V_j(0)
+\frac{(b')^2\|A\|^2}{\kappa},\\
\kappa\langle W_j(h)\rangle_{\Gamma_j(h)}
&\le\langle\widetilde H_{j,\kappa}(h)\rangle_{\Gamma_j(h)}
\le M_j,\qquad
\sum_jp_jM_j<\infty.
\end{aligned}
\tag{14}
\]
Indeed inverse-temperature convexity bounds the middle energy by
\(2[\widetilde f_{j,\kappa}(h;\beta/2)-\widetilde f_{j,\kappa}(h;\beta)]/\beta\).
Its first logarithm is at most \(\log Z(\beta/2)\); its second is at least the negative original-branch trial energy. Finally
\(V_j(h)\le2V_j(0)+(b')^2\|A\|^2/(2\kappa^2)\),
which proves (14). No sharp rank bound on this dominator is required.

Since
\[
\begin{aligned}
\langle G_A^2\rangle_{\Gamma_j(h)}
&\le2N^4\|A\|^2\|C_j(h)\|^2
+\frac{2N^2\|A\|^2}{\kappa}M_j,\\
\|C_j(h)\|^2&\le2\|C_j\|^2
+\frac{(b')^2\|A\|^2}{2\kappa^2N^2},
\end{aligned}
\tag{15}
\]
the finite actual center second moment and (14) supply a common summable dominator for the absolute first derivative and the nonnegative second derivative in (13). The original-branch lower bound, the center-independent positive-pin upper bound, and (2) similarly dominate \(p_j|f_j(h)|\). Thus the fixed-weight pressure is twice continuously differentiable on the entire requested band, with the endpoints understood by restriction from the larger band:
\[
\boxed{
\begin{aligned}
\Phi_N(h)&=\sum_jp_j f_j(h),\\
0\le\Phi_N''(h)
&=\beta^2\sum_jp_j
\operatorname{Cov}_{{\rm KM},\Gamma_j(h)}(G_A,G_A)
\le\frac{\beta^2B_b}{\kappa}N^2\|A\|^2.
\end{aligned}}
\tag{16}
\]
The parameter-dependent scalar in (2) was retained in \(f_j\) before differentiation. No derivative of any reference label law occurs.

## Finite-step recorded remainder

Use the fixed-label reference records
\[
\Pi_h=\bigoplus_jp_j\Gamma_j(h).
\tag{17}
\]
They differ from the translated-pin records with label law \(\widetilde r^{\eta,h}\) in (6); their common labels are exactly the actual \(p_j\). For \(h_0,h_1\in[-b/N,b/N]\), the common-domain finite Gibbs identity gives
\[
\begin{aligned}
D(\Pi_{h_0}\Vert\Pi_{h_1})
&=\sum_jp_jD(\Gamma_j(h_0)\Vert\Gamma_j(h_1))\\
&=\Phi_N(h_1)-\Phi_N(h_0)
-(h_1-h_0)\Phi_N'(h_0),\\
D(\Pi_{h_1}\Vert\Pi_{h_0})
&=\Phi_N(h_0)-\Phi_N(h_1)
+(h_1-h_0)\Phi_N'(h_1).
\end{aligned}
\tag{18}
\]
All sums are finite by (14)–(16), so these are ordinary countable relative-entropy identities. Taylor's integral remainder and (16) bound both directions:
\[
\boxed{
\begin{aligned}
0\le D(\Pi_{h_0}\Vert\Pi_{h_1})
&\le\frac{\beta^2B_b\|A\|^2}{2\kappa}
N^2(h_1-h_0)^2,\\
0\le D(\Pi_{h_1}\Vert\Pi_{h_0})
&\le\frac{\beta^2B_b\|A\|^2}{2\kappa}
N^2(h_1-h_0)^2.
\end{aligned}}
\tag{19}
\]
In particular a source step \(|h_1-h_0|\le c/N\), with both endpoints in the band, has an \(O(1)\) actual-label average reference remainder. Dividing by \(d_N=N^2-1\), its bound is \(C c^2/(N^2-1)\). At successive ranks, using the separately defined actual law at each rank, these numerical allowances satisfy
\[
\sum_{N\ge N_0}
\frac{D(\Pi^{(N)}_{h_0}\Vert\Pi^{(N)}_{h_1})}{N^2-1}
\le Cc^2\sum_{N\ge N_0}\frac1{N^2-1}
=\frac{Cc^2}{2}\left(\frac1{N_0-1}+\frac1{N_0}\right),
\qquad N_0\ge3.
\tag{20}
\]
The same statement holds for the reverse direction. This is summability of the normalized allowances, not a relative-entropy chain identity between different ranks.

## Scope

Equations (12), (16), and (19) extend the proved source-zero Gram bound to a genuine shrinking source interval and provide its finite-step remainder. This is nonredundant: the source-zero covariance alone would not bound a finite step. The result uses the exact original branches, raw lattice centers, full physical references, and their original actual label law throughout.

The source is quadratic in scalar coordinates. The original Yukawa source is linear in scalar coordinates and quadratic in fermions; its connected Clifford-four contribution is unaffected by this completion of a Gram pin. Thus this theorem does not give an extensive Yukawa susceptibility, an original corner interaction bound, or the full-sequence thermal conclusion. No frozen source, canonical result, or commit was changed.

The complete source and independent check were read back after assembly. All twenty source tags, mathematical delimiters, environments, local links, whitespace, and control-character checks pass. The parent also read the complete source and passed every displayed equation and supporting paragraph. No mathematical correction was required; this message result is complete.
