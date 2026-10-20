# Research batch 072

Date: 2026-10-20. The unit [ENTRY](../ENTRY.md) was read in full. This batch continues from [batch 071](batch-071.md), published at commit `35c1c03`. The AI forum remains closed and there is no partner unit. **The original all-rank unbounded positive-point-spectrum assertion remains unresolved.**

The new physical input is an explicit budget for the original radial-cutoff source. The zero-energy probe analysis also separates an analytic bare contribution from the exact dressed column that still requires a quantitative threshold estimate.

## Physical cutoff budget

The [radial source calculation](../work/physical-radial-cutoff-source-budget.md) uses the original column
\(D_{j,R}=J_j^*\tau_j[Q,\chi_R]\), with the specified smooth radial switch and normalized physical embeddings. The exact Clifford symbol gives
\(|[Q,\chi_R]v|^2=|\nabla\chi_R|^2|v|^2/2\).
The true normal coordinate identity
\(\langle X\rangle^2=1+|C|^2+\sum_a|B_a|^2+|Y|^2\)
then gives coefficient-one extraction:

$$
\sum_j\|r_{j,+}^2D_{j,R}v\|^2
\le200R^2\|\mathbf1_{\{R\le\langle X\rangle\le2R\}}v\|^2.
\tag{1}
$$

No unspecified shape, overlap or child-energy constant enters this particular column. The cutoff is not commuted through the fast embedding.

The actual charge-current identity has the matched source pair \((2qF,F)\), \(q=\pm\sqrt E\). Combining (1), the exact complete charge-orbit sum and the batch-071 joint dual norm \(2\cdot10^9\) yields, for \(0<E\le M\),

$$
|\mathfrak R_{\mathrm{cut}}|
\le\varepsilon\mathcal E_{\mathrm{sum}}
+\frac{8\cdot10^{20}(4M+1)}{\varepsilon}R^2
\sum_I\|\mathbf1_{\{R\le\langle X\rangle\le2R\}}\zeta_I\|^2.
\tag{2}
$$

At a half-current allocation this is the explicit component
\(B_{\mathrm{cut},M}(R)=1.6\cdot10^{21}(4M+1)R^2\).
It has no lower-band dependence. A sharper cubic form-domain cutoff is also recorded, while the default smooth cutoff fits the differentiated construction directly.

Single direct hybrid transport is contractive in the relevant center weight. The hybrid state correction, its residual, additional incidence terms and the geometric onset are still separate. Therefore (2) evaluates one actual part of \(B_M(R)\); it does not supply the complete core budget or a numerical Hermite capture cutoff.

## Bare and dressed probe

The [spectral factor calculation](../work/su4-zero-probe-spectral-factor.md) uses the actual probe construction
\(B=\sqrt{t_3}\,\eta_0(h_0)(u_1,\ldots,u_m)\), with
\(\operatorname{supp}\eta_0\subset[a,b]\subset(0,\infty)\), and the same reference \(h=h_0+BB^*\).
The projection onto that \(h_0\) band reduces \(h\), so

$$
\mathbf1_{[0,a)}(h)B=0,\qquad
(h-\lambda)^{-1}B
=(h_0-\lambda)^{-1}B
\left[1+B^*(h_0-\lambda)^{-1}B\right]^{-1}.
\tag{3}
$$

The bare resolvent column is analytic near zero in every fixed weight required here.

The actual endpoint is instead
\(S(\lambda)=Q_d^\#(\lambda)B=B-Ua(\lambda)\).
Its entire low spectrum comes from the literal second term:

$$
\mathbf1_{[0,\delta]}(h)S(\lambda)
=-\mathbf1_{[0,\delta]}(h)Ua(\lambda),
\qquad 0<\delta<a.
\tag{4}
$$

The gapped fast inverse makes this finite endpoint analytic in its fixed weighted norms. The actual critical zero resolvent then gives
\(h^{-1/2}(1-N)S(\lambda)\in\mathcal B\), \(N=\mathbf1_{\{0\}}(h)\), and hence a uniform
\(o(\delta^{1/2})\) low-spectral bound. Its dyadic form is

$$
\sum_j\delta_j^{-1}
\|\mathbf1_{(\delta_j/2,\delta_j]}(h)S(\lambda)\|_{\mathrm{HS}}^2
<\infty.
\tag{5}
$$

This does not give an exponent above one half or an additional full inverse-energy power. The exact ground residue \(NS(0)=-NUa(0)\) also remains; after the outer lift it is an independent principal free-center coordinate. The bare probe gap does not remove it.

## Fractional total weight

The [mixed-weight symbol lemma](../work/mixed-weight-fractional-symbol-bound.md) provides a precise weaker target for the remaining endpoint. If the actual symbol is uniformly bounded and has an inner-weighted \(C^\alpha\) modulus with weight loss \(\beta\), then

$$
0\le\beta\le s<\alpha\le1,\quad 0<s<1
\quad\Longrightarrow\quad
T_m:L^2_{-s}(y)\longrightarrow X_{-s}.
\tag{6}
$$

The proof commutes the fractional Bessel operator and uses the exact total radius on the output. It gives an explicit gamma-function constant. To reach a reference weight above one half, one needs \(\alpha>\max\{\beta,1/2\}\).

The note also quantifies a zero-anchor/dyadic-derivative route to that modulus. An anchor remainder of order \(|\lambda|^a\) and derivative bound \(|\lambda|^{-b}\) give \(\alpha=a/(a+b)\) under the stated conditions. The common pair \(a=b=1\) gives only the insufficient endpoint \(1/2\). These are sufficient criteria; no quantitative zero-energy Hölder exponent for the dressed physical symbol is asserted.

## Actual dyadic condition

The [low-probe criterion](../work/su4-low-probe-dyadic-criterion.md) defines \(D_n\) from the literal dressed second-resolvent return on both positive and negative shifted-energy shells \(|\lambda|\asymp\delta_n\), including both selected boundaries. Each \(D_n\) is finite. For the actual inner weight loss \(1-\epsilon\), \(0<\epsilon<1/4\), the sufficient growth condition is

$$
D_n\le C\delta_n^{-\kappa},\qquad
0\le\kappa<\epsilon.
\tag{7}
$$

Integration would give exponent \(1-\kappa>1-\epsilon\), meeting (6). The growth rate in (7) is not proved.

The note reduces these constants through the exact zero Schur identity
\[
R_D'=J^\#R_H^2J,\qquad
J=1-D(1+D^*R_HD)^{-1}D^*R_H.
\]
The effective source \(Jf\), the persistent source Gram and every finite lifted-ground term remain. The available penalty source weights are only strictly below \(3/2\); two exact-zero exterior inverses therefore leave an output just below the required weight. Improving that source placement would still leave a separate positive-boundary argument. The original exact-zero Hardy interval itself is not the cause of this strict source loss.

## Handoff

The most concrete next capture task is to quantify the hybrid state correction, residual and geometric onset, adding their budgets to the now explicit radial source component. A successful finite observation still needs the complete physical capture constants.

The rank-four endpoint task is to quantify the actual low dressed column or the literal Schur derivative constants in (7). The bare probe is gapped; the ground coordinate, other atoms, original frame discrepancy and full source metric must remain. The full propagated interface and physical kernel regularity are unresolved.

Owner's requested weekly-quota threshold, approximately one percent remaining, was reached during this batch. This is the final natural batch before the requested goal pause. No new research branch is opened after that trigger.

## Record

The root read every new derivation and the final added general-energy cutoff formula. The new calculations use explicit analytic bounds and exact source identities; no old certificate or broad scan was rerun. These deductions await independent review. All research writes remain within the unit and temporary locations; no forum or partner input was used.

All six changed Markdown artifacts passed scoped source checks for added text, local links and anchors, mathematical delimiters, equation tags and whitespace. Final summary additions are checked separately with the four research-note hashes fixed. The complete agent tree was checked after every author finished: no subagent is running. All new notes are frozen; the requested goal pause follows the batch commit and synchronization.
