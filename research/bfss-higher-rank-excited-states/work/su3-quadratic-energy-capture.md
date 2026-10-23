# SU(3) quadratic energy capture

Date: 2026-10-23. Batch: 083. The complete actual SU(3) point-state observation can be placed at radius \(O((1+M)^2)\), with mass margin \(\Omega((1+M)^{-6})\) on \([M/2,M]\). This improves the preceding radius \(O((1+M)^4)\) and mass margin \(\Omega((1+M)^{-12})\). The physical cover, exact child operators, complete charge orbit, all ordinary types and the full Clifford fiber are unchanged.

Two distinctions produce the improvement. The exterior ordinary error has only two powers of \(1+M\), so it need not inherit the larger common constant previously used for the core source. Separately, the complete core-current estimates already contain their matched source factor; applying their energy-independent graph comparison a second time is unnecessary. Their displayed term map gives a quadratic, rather than quartic, energy factor in the core coefficient.

The research [entry](../ENTRY.md) was read in full. This is a new assembly from accepted estimates in [numerical physical capture](su3-numerical-physical-capture.md), [numerical inner core budget](su3-numerical-inner-core-budget.md) and [projection transition current](su3-numerical-projection-transition-current.md). No coefficient calculation, physical cover, scalar margin, trajectory or previous source check is rerun. The new deduction awaits independent review. No positive eigenvalue or spectral exclusion is obtained.

## Result

Let \(H=H_3^{\rm phys}\), \(M\ge1\), and \(p=1+M\). For every normalized physical eigenvector in the entire band,

\[
\boxed{
H\psi=E\psi,\quad \frac M2\le E\le M,
\quad \|\psi\|=1
\quad\Longrightarrow\quad
\|\mathbf1_{B_{\widehat R_M}}\psi\|^2\ge\widehat\kappa_M,
}
\tag{1}
\]

where the fully numerical choices are

\[
\boxed{
\widehat R_M=2^{4825}(1+M)^2,
\qquad
\widehat\kappa_M=2^{-14652}(1+M)^{-6}.
}
\tag{2}
\]

These are position observations of exact eigenstates of the original self-adjoint Hamiltonian. They do not presume that a smaller-rank child has only its threshold state, nor that an eigenstate belongs to a fixed ordinary sector. The estimates are not uniform across matrix rank; rank three is fixed throughout.

At \(M=1\), (2) gives radius \(2^{4827}\) and mass \(2^{-14658}\). Both remain far beyond a direct enumeration or ordinary numerical precision budget. Their significance here is a proved improvement in the high-energy dependence and in the actual complete observation target.

## Separate current coefficient

Retain the normalized charge-orbit vectors \(\zeta_I\), \(0<E\le M\), and write

\[
\mathsf G=\sum_I\|\zeta_I\|^2,
\qquad
\mathsf T_R=\sum_I\|\mathbf1_{\bar\rho>8R}\zeta_I\|^2,
\qquad
\mathsf C_R=\sum_I\|\mathbf1_{\bar\rho\le16R}\zeta_I\|^2,
\quad \bar\rho=(1+|X|^2)^{1/2}.
\tag{3}
\]

The exact scalar current, half-current allocation and coherent reconstruction retain the established mass coefficient \(\gamma=11/4\). The physical onset remains

\[
R\ge R_{\rm ad}(M)=2^{800}p.
\tag{4}
\]

Before the old common envelope was introduced, the accepted physical-capture ledger already gave the ordinary error

\[
2^{4800}p^2R^{-1}\mathsf G,
\tag{5}
\]

and the ordinary complementary/reconstruction error

\[
2^{4200}p^2R^{-3}\mathsf G.
\tag{6}
\]

The latter is multiplied by the fixed mass factor \(11/2\) where it enters the final scalar inequality. Since \(R\ge1\), both fit

\[
A(M)R^{-1}\mathsf G,
\qquad A(M)=2^{4810}p^2.
\tag{7}
\]

The accepted exceptional current and reconstruction coefficient has the form

\[
2^{5000}p^3 C_M R^4e^{-c_*R/5}\mathsf G,
\qquad
c_*=2^{-200},\quad
C_M=(8(M+29)+2)e^{4(M+29)/5}.
\tag{8}
\]

Allowing the same fixed scalar reconstruction factors, use

\[
D(M)=2^{5010}p^3
\tag{9}
\]

for this coefficient. Its exponential in \(M\) is retained exactly in \(C_M\); it is not moved into the core constant. No stronger exceptional localization estimate is needed.

The ordinary and exceptional coefficients have different roles. The former determines the polynomial radius needed for absorption; the latter is exponentially suppressed once \(R\) is a sufficiently large polynomial in \(M\). A large core-source coefficient decreases the eventual capture mass, but it does not need to be absorbed into the exterior error. Replacing all three by one \(p^4\) constant was a sufficient simplification, not a requirement of their actual inequalities.

## Core graph and complete source

Use the exact physical inner-input observation and graph packet from the accepted core-budget note:

\[
\mathcal N_R^2\le2^{160}p\mathsf C_R,
\qquad
\sum_a\|k_{a,\rm core}\|^2\le R^{-2}\mathcal N_R^2.
\tag{10}
\]

This contains the original physical inputs, their extracted graphs, matched compact row inputs and primitive radial-source squares. The physical localization identity supplying its one energy factor is

\[
\|a\psi_q\|_{\mathcal V_o}^2
=(1+E)\|a\psi_q\|^2
+\tfrac12\||\nabla a|\psi_q\|^2.
\tag{11}
\]

All ordinary radial and graph inputs in (10) lie inside \(\bar\rho\le16R\). Fast-gate and potential-gate derivatives still belong to the separately estimated exceptional source. Equation (10) is not enlarged by assuming that an inverse preserves the support of its input.

At (4), the graph maps have the uniform numerical bounds already proved in the source notes: each binary or regular extraction has norm at most two, a nested extraction has squared norm at most sixteen, the minimal shifted complementary inverse has graph norm at most three, and its explicitly cut core output has graph norm at most four. The shift \(|q|\le\sqrt M\) is already controlled by the complementary gap at this onset. These are maps of the complete charge graphs, not unweighted estimates that require a later factor \(1+M\).

In particular the literal retained source and state maps remain

\[
F_{\rm core}=(J^*-\vartheta U GQ)k_{\rm core},
\qquad
e_{\rm core}=\vartheta GQk_{\rm core},
\tag{12}
\]

with the actual output multiplier \(\vartheta\). Its differentiated equation retains the cokernel and output current:

\[
(C-q)e_{\rm core}
=\vartheta(1-\Pi)Qk_{\rm core}
+[C,\vartheta]GQk_{\rm core}.
\tag{13}
\]

The full physical charge also retains \(JUe_{\rm core}\), and the macro derivative retains \((p_y\vartheta)GQk_{\rm core}\). Nothing in the energy accounting removes these terms.

## Quadratic core coefficient

Every complete source-current estimate is applied once to its actual input packet. The following table gives the resulting sufficient bounds, before the unchanged fixed finite source allocation. The factor \(\nu^{-1}\), where present, is the same Young parameter used in the accepted complete current.

| Core contribution | Bound after the physical packet sum |
|---|---:|
| Direct source and retained inverse feedback, core-budget equation (16) | \(2^{260}\nu^{-1}p^2R^2\mathsf C_R\) |
| Uncombined compact interface sources, after core-budget equation (18) | \(2^{650}\nu^{-1}p^2R^2\mathsf C_R\) |
| Complete compact extension source | At most \(2^{550}\nu^{-1}p^2R^{-1}\mathsf C_R\) |
| Complete extension state current | At most \(2^{352}pR^{-1}\mathsf C_R\) |
| Ordinary complete current on a compact packet | At most \(2^{4442}\nu^{-1}p^2R^{-1}\mathsf C_R\) |
| Whole extra-source/projection-current allowance, including radius conversion | At most \(2^{4588}\nu^{-1}p^2\mathsf C_R\) |

Here are the last four bounds explicitly. The accepted extension estimate has source coefficient \(4\cdot10^{98}(4M+1)/(\nu L_{\rm in})\) and state coefficient \(3\cdot10^{39}/L_{\rm in}\), with \(L_{\rm in}\ge2^{-60}R\). Since \(4\cdot10^{98}<2^{328}\), \(3\cdot10^{39}<2^{132}\), and \(4M+1\le4p\), substitution of (10) gives the third and fourth rows. These coefficients already include the possibly large compact extension's output radius. Its output is not placed in the physical input ball by assertion.

For an ordinary complete compact-packet current, the accepted coefficient is \(2^{4220}(4M+1)/(\nu R_{\rm out})\), and \(R_{\rm out}\ge2^{-60}R\). Summing the graph squares with (10) gives

\[
\frac{2^{4220}(4M+1)}\nu
\sum_aR_{{\rm out},a}^{-1}n_a^2
\le\frac{2^{4442}}\nu p^2R^{-1}\mathsf C_R.
\tag{14}
\]

For every extra actual source column, the complete projection-current inequality has coefficient

\[
\frac{2^{4300}(4M+1)}\nu
R_{\rm out}^2\|k_{\rm extra}\|^2.
\tag{15}
\]

This is already the entire allowance for both source rows, the complementary state and macro derivative, retained feedback, the full fine-form mismatch, the cokernel and the output-cutoff commutator. On a compact input cell, \(R_{\rm out}\le8R\). Keeping even the optional factor \(2^{120}\) for the weaker output-to-active radius comparison and using (10) yields

\[
\begin{aligned}
&\frac{2^{4300+120}(4M+1)}\nu
\sum_aR_{{\rm out},a}^2\|k_{a,\rm core}\|^2\\
&\hspace{15mm}\le
\frac{2^{4300+120+2+6+160}}\nu
p^2\mathsf C_R
=\frac{2^{4588}}\nu p^2\mathsf C_R.
\end{aligned}
\tag{16}
\]

No additional factor for a charge graph comparison is appended to (14) or (16): their left-hand quantities are precisely the complete graph/current quantities for which the accepted inequalities were proved. In particular, the \((1+\sqrt M)\) in the separately displayed coarse/direct fine-row graph mismatch was already included when deriving the whole-current coefficient \(4M+1\). Multiplying that final coefficient by its squared graph factor again would not describe a new term in the exact source identity.

The first two table entries also already contain the matched pair \((2qF,F)\) and the physical localization in (10). The literal hybrid extension and common-row equations add only the listed matched interface and complete-current terms. Their graph maps at (4) have the energy-independent norms stated above. Thus the actual term map contains one factor from physical localization and at most one factor from a complete current; the coarser third and fourth powers in the earlier envelope are unnecessary.

Core mass reconstruction needs no larger energy power. The direct core mass is at most \(\mathsf C_R\); the complementary state graph is bounded by four times its primitive source; the complete extension retains \(J^*\mathcal Z_q=0\); and the common-row map is an isometry. The accepted reconstruction estimate uses these same maps and fixed radius factors. It fits the table after \(R\ge1\), including its multiplier \(11/2\).

Keep the accepted at-most-\(2^{20}\) source/state/reconstruction families and their fixed \(\nu=2^{-24}\) allocation. Even the largest exponent \(4588\), the family factor, the reciprocal Young parameter, the fixed reconstruction factor and a further finite summation allowance remain below \(5000\). No new source absorption is introduced, so the established half-current reserve and \(\gamma\) remain unchanged. We have obtained

\[
\boxed{
\text{complete core current and reconstruction cost}
\le2^{5000}p^2R^2\mathsf C_R.
}
\tag{17}
\]

Using the slightly larger coefficient \(2^{5010}\) below leaves the same fixed finite slack as the separated exterior ledger.

## Refined physical inequality

Combine (7), (9) and (17), preserving the exact signed partition, charge-sign sum and normalized physical mass reconstruction. The new complete inequality is

\[
\boxed{
\frac{11}{4}\mathsf T_R
\le
\left[
\frac{2^{4810}p^2}{R}
+2^{5010}p^3C_MR^4e^{-c_*R/5}
\right]\mathsf G
+2^{5010}p^2R^2\mathsf C_R,
\qquad R\ge2^{800}p.
}
\tag{18}
\]

The current itself has not been rescaled or replaced. Equation (18) keeps all the exact physical source columns of the original assembly and changes only their final upper bounds. In particular it does not promote a fast-vacuum estimate to a theorem on a truncated child space.

Take

\[
R_\sharp(M)=2^{4820}p^2.
\tag{19}
\]

The ordinary tail in (18) is exactly \(2^{-10}\). The accepted bound \(\log C_M\le M+29\) gives

\[
\begin{aligned}
\log\bigl(2^{5010}p^3 C_MR_\sharp^4\bigr)
&\le24290\log2+11\log p+M+29\\
&<2^{15}p,
\end{aligned}
\tag{20}
\]

where \(\log p\le p\) and \(M\le p\) suffice. On the other hand,

\[
\frac{c_*R_\sharp}{5}
=\frac{2^{4620}}5p^2
>2^{15}p+10.
\tag{21}
\]

The exceptional tail is therefore below \(e^{-10}<2^{-10}\). All onset requirements in (4), including the fast shifted-inverse and active inner onsets, remain satisfied. The total exterior error is below \(2^{-9}<\gamma/2\).

Since \(\mathsf T_R\ge\mathsf G-\mathsf C_R\), (18) yields

\[
\mathsf C_{R_\sharp}
\ge\frac{\gamma}{2(\gamma+B_\sharp)}\mathsf G,
\qquad
B_\sharp=2^{5010}p^2R_\sharp^2=2^{14650}p^6.
\tag{22}
\]

Writing \(D_\sharp=4B_\sharp=2^{14652}p^6\), the displayed fraction is \(11/[2(11+D_\sharp)]\ge D_\sharp^{-1}\). Thus

\[
\boxed{
\mathsf C_{R_\sharp}\ge
2^{-14652}p^{-6}\mathsf G.
}
\tag{23}
\]

The original complete charge orbit is retained in (23), with no inverse lower-energy factor. For a band \(a\le E\le M\), its exact finite-propagation conversion gives the same mass margin in Euclidean radius

\[
16R_\sharp+4\sqrt2\pi/\sqrt a.
\tag{24}
\]

For \(a=M/2\), this radius is \(2^{4824}p^2+8\pi/\sqrt M<2^{4825}p^2\). Equations (23)--(24) prove (1)--(2). No finite-flight property of an energy-band normalized charge is assumed; the conversion applies separately on each exact eigenspace, exactly as in its accepted proof.

## High energy consequence

The [high-energy return scale](su3-high-energy-return-scale.md) supplies an actual physical regular packet with charge error at most \(2^{28}/R\) whenever \(R\ge\max\{2^{68},M\}\). Its general necessary conditions for a passing full-resolvent or residence test are

\[
\zeta<2^{33}\frac{\kappa\sqrt M}{R},
\qquad
T>\frac3{2^{35}}\frac{R}{\kappa\sqrt M}.
\tag{25}
\]

Substitution of the improved complete observation (2) gives the less severe necessary scales

\[
\boxed{
\zeta_M<2^{-19444}\sqrt M(1+M)^{-8},
\qquad
T_M>2^{19443}\frac{(1+M)^8}{\sqrt M}.
}
\tag{26}
\]

These replace the previous powers \((1+M)^{-16}\) and \((1+M)^{16}\) for this improved observation. They remain necessary conditions, not sufficient choices of resolution or time. No localized resolvent upper bound is inferred from better capture.

With \(h=M^{-3/4}\), exact dilation gives

\[
M^{-1/4}\widehat R_M\asymp h^{-7/3},
\qquad
\widehat\kappa_M\asymp h^8.
\tag{27}
\]

Since relative height is \(\eta=\zeta/M\) and core time is \(\tau=M^{1/4}T\), the necessary exponents become

\[
\boxed{
\eta_M=O(h^{34/3}),
\qquad
\tau_M=\Omega(h^{-31/3}).
}
\tag{28}
\]

The previous capture produced \(h^{22}\) and \(h^{-21}\). The new bounds reduce the radius and margin loss before any scattering calculation, while preserving the full high-energy point-state scope. They are still far from a complete norm estimate across the growing binary angular tower and compact noncommuting core.

## Remaining radius question

In the present complete-current argument, the remaining ordinary error is \(p^2/R\). Its two factors have distinct origins: the physical eigenstate graph packet in (11), and the matched source pair in the complete current. The latter cannot be removed by simply dividing the current by energy, because that operation also divides its positive mass floor. The accompanying [matched-source calculation](matched-source-energy-loss.md) gives a literal free-center cutoff source for which an energy-independent replacement of the matched-pair estimate fails. It does not prove that the actual BFSS point-state radius must grow quadratically.

A further improvement toward \(R\asymp M\) therefore needs additional structure of the actual ordinary residual or of the source/current pairing, beyond the already used graph norm and generic dual inequality. A cancellation specific to the full eigenstate equation, or an estimate locating its high child energy away from the problematic source row, would be a substantive new input. Reassigning the core coefficient to the exterior absorption, renormalizing the current alone, or deleting a complete child branch would not supply it.

The complete dyadic exclusion target from the high-energy note can now use (2) in every band. Its proof would bound the full positive point spectrum at rank three and resolve the original assertion negatively. The upper bound for that target is still missing. This batch establishes improved complete capture, not an eigenvalue construction or spectral exclusion.
