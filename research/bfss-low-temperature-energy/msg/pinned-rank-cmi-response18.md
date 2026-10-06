# Pinned rank conditional information

This message is owned by the shifted-Riesz branch. The complete [entry](../ENTRY.md), [problem](../input/problem.md), [new rank task](pinned-rank-next-task18.md), and frozen [pinned Gibbs comparison](../work/gaussian-pinned-gibbs.md) were read. The target is a new quantitative reduction of the actual retained rank expression using its recorded pin-label divergence, true pinned corner-plus-boundary state, and actual charge law. No frozen proof, canonical file, or commit is edited.

## Review division

The chain reviewer owns msg/pinned-cmi-chain-check18.md and investigates conditional relative entropy, actual charge labels, boundary-adjusted references, and recovery/CMI bounds. The modular reviewer owns msg/pinned-modular-check18.md and investigates the actual pinned marginal modular Hamiltonian, the Gram pin decomposition, and possible surviving interaction terms. Each has the full new task and owns only its message. This branch owns integration, independent checking, and the eventual candidate comparison.

Detailed communication remains in these owned message files. No independent lower-rank Gibbs state is substituted for a true pinned marginal. The available input is the full recorded divergence, including its label term, bounded by \(O_{m,I,\kappa}(N^2/n^2)\) at resolution \(1/n\). The finite/countable and fixed-mass qualifications are retained.

## Weighted correlation replacement

The following reduction has passed independent checks by both delegated reviewers and the parent. It exploits the actual overlap coefficient rather than dividing an arbitrary marginal relative entropy by the corner dimension. Use the same fixed natural corner dilation on every full state, write \(\mu_j\) for the actual joint branch, and write \(\nu_j\) for the true transformed full pinned Gibbs state. Let \(\nu_{A,j},\nu_{B,j}\) be its actual marginals. No product or lower-rank Gibbs reference is substituted.

Set
\[
\begin{gathered}
\mathfrak d=\sum_jp_jD(\mu_j\Vert\nu_j)
=\mathfrak D_{\rm pin}-D(p\Vert r),\\
\mathfrak d_A=\sum_jp_jD(\mu_{A,j}\Vert\nu_{A,j}),\qquad
\mathfrak d_B=\sum_jp_jD(\mu_{B,j}\Vert\nu_{B,j}).
\end{gathered}
\tag{1}
\]
Data processing gives \(0\le\mathfrak d_A,\mathfrak d_B\le\mathfrak d\). All three are finite by the frozen recorded-pin bound. The finite actual branch entropies then make the expectations of \(-\log\nu_j\), \(-\log\nu_{A,j}\), and \(-\log\nu_{B,j}\) finite and summable under the corresponding actual states.

Define the true pinned modular-correlation expectation by the finite difference
\[
\mathfrak C_{\rm pin}
=\sum_jp_j\left[
\operatorname{Tr}\mu_j\log\nu_j
-\operatorname{Tr}\mu_{A,j}\log\nu_{A,j}
-\operatorname{Tr}\mu_{B,j}\log\nu_{B,j}
\right].
\tag{2}
\]
This notation does not assert a self-adjoint realization of the sum of unbounded logarithms. Their separate actual-state cross entropies define the expression. Expanding the three finite divergences gives
\[
I(A:B\mid J)_\Omega
=\mathfrak C_{\rm pin}
+\mathfrak d-\mathfrak d_A-\mathfrak d_B.
\tag{3}
\]
Here the mutual information is that of the actual recorded branch ensemble. In particular the original charge law is retained:
\[
I(A:B\mid J)_\Omega
=\sum_jp_jH(r_{\lambda|j})+2L_A
+\sum_jp_j(C_{{\rm ch},j}+I_{{\rm mult},j}).
\tag{4}
\]
The charge and carrier terms in (4) are those of the original Gaussian branches. They are not replaced by the pinned reference's charge law.

Since \(\mathfrak d\ge\max\{\mathfrak d_A,\mathfrak d_B\}\), equation (3) yields the quantitative bounds
\[
\mathfrak C_{\rm pin}-\min\{\mathfrak d_A,\mathfrak d_B\}
\le I(A:B\mid J)_\Omega
\le\mathfrak C_{\rm pin}+\mathfrak d.
\tag{5}
\]
For a valid overlap coefficient \(\theta=\alpha\phi/\gamma\le\alpha=d_n/d\), this proves the uniform all-rank estimate
\[
\boxed{
\frac{\theta}{d_n}
\left|I(A:B\mid J)_\Omega-\mathfrak C_{\rm pin}\right|
\le\frac{\mathfrak D_{\rm pin}-D(p\Vert r)}d
=O_{m,I,\kappa}(n^{-2}).
}
\tag{6}
\]
The label divergence remains subtracted in this allowance. The factor \(\theta\le\alpha\) is essential. Without it, the available data-processing bound divided by \(d_n\) need not be uniform for \(N/n\to\infty\).

The original general overlap comparison before rewriting its mutual information into a joint Gibbs remainder gives the candidate retained upper bound
\[
\begin{aligned}
\mathcal K[\rho]\le{}&
\frac{\langle a_\lambda\rangle_\rho+2L_A
-\sum_jp_jR_{{\rm sec},j}
-\theta\mathfrak C_{\rm pin}
+2\theta\sum_jp_jh_j}{d_n}\\
&+\frac{\beta k}d
-\frac{1-\phi}{\gamma d}\sum_jp_jJ_{C,j}
+\varepsilon_{\rm cond}
+\frac{\theta}{d_n}\min\{\mathfrak d_A,\mathfrak d_B\}.
\end{aligned}
\tag{7}
\]
The final extra term is at most the right side of (6). This replaces the entire overlap-carrier mutual information, including charge coherence and conditional multiplicity correlation, by its expectation of the true pinned correlation logarithm at controlled all-rank cost. It does not bound that logarithm or assert that the complete right side vanishes. No full-rank Gibbs variation is applied to a charged corner.

## Pin-separation coordination

The parent has a sharper proposed separation proof in [the parent response](pinned-rank-response18.md#proposed-sharper-proof), with actual separation energy \(O(\kappa n)\). This improves the modular reviewer's independently found \(O(\kappa N)\) estimate. The new task here should use the sharper bound once independently checked, rather than duplicate its full Haar calculation.

For a prospective separated full physical reference \(\nu_j^{\rm sep}\), the same argument (1)–(6) applies with its actual marginals and its own recorded label law. If the proposed full-space comparison is proved, its normalized budget would be \(O(n^{-2}+n/N^2)\). Applying (6) twice would then control the difference between the two true modular-correlation expectations at the same weighted scale. This is a change between constrained full-rank references; it does not factor the original BFSS interaction or identify either corner with a rank-\(n\) Gibbs state. This extension remains conditional on the separately checked separation estimate.

## Full-rank resolution transfer

The root's [resolution refinement](pinned-resolution-refinement18.md) uses \(\epsilon=1/N\), obtaining a recorded true-pinned divergence bounded by a rank-independent constant. The old absolute \(\mathcal K\)-transfer estimate would then contain \(\log N/n^2\), and is not uniform over unrestricted \(N/n\). There is, however, a different one-sided complete-expression transfer that appears to remove this loss. The following new derivation needs independent checking.

For any positive resolution, the frozen exact pressure accounting gives
\[
\mathcal K[\rho]
=\sum_jp_j\mathcal K[\rho_j]
+\delta e_{N,n}+\frac{\mathfrak D_0}{d},
\qquad
\mathfrak D_0:=\sum_jp_jD(\rho_j\Vert\rho)
\le\beta e_\epsilon+H_J.
\tag{8}
\]
Here \(e_{N,n}\) is the entropy remainder, distinct from the IMS increase \(e_\epsilon\), and
\[
\delta e_{N,n}
=\frac{\delta H_{\rm ch}}{d_n}
+a_{N,n}\delta S_A
-\frac{\delta h}{\gamma d}
+\frac{\delta S_D}{d},
\qquad
a_{N,n}:=\frac1{\gamma d}-\frac1{d_n}
=\frac{N-n}{n\,d_n(N+1)}\ge0.
\tag{9}
\]
Average charge preservation gives \(\delta H_{\rm ch}\le0\). The actual-Gibbs forgotten entropy bound gives \(\delta S_A,\delta S_D\le b_\epsilon\le\beta e_\epsilon\). Finally the selected Cartan entropy is nonnegative, so \(\delta h=\sum_jp_jh_j-h\ge-h\); only the original \(h\le\Lambda(n-1)\) is used. Therefore
\[
\delta e_{N,n}
\le\frac{\Lambda N}{n(N+1)}
+b_\epsilon\left(a_{N,n}+\frac1d\right).
\tag{10}
\]
This bound spends no bin entropy at the corner scale. Combining it with (8) proves the proposed one-sided transfer
\[
\boxed{
\mathcal K[\rho]\le\sum_jp_j\mathcal K[\rho_j]
+\varepsilon_{\rm fine},
\quad
\varepsilon_{\rm fine}:=
\frac{\Lambda N}{n(N+1)}
+b_\epsilon\left(a_{N,n}+\frac1d\right)
+\frac{\beta e_\epsilon+H_J}{d}.
}
\tag{11}
\]
At \(\epsilon=1/N\), the actual radius bound gives \(e_\epsilon\le5C_R/2\), \(b_\epsilon\le C_{m,I}\), and \(H_J\le45\log N+C_{m,I}\). Thus
\[
\varepsilon_{\rm fine}
\le\frac{\Lambda}{n}
+C_{m,I}\frac{1+\log n}{n^2}
=O_{m,I}(n^{-1})
\qquad(N>n\ge2).
\tag{12}
\]
For uniformity, \(a_{N,n}\le1/(n d_n)\), \(d\ge n(n+2)\), and \(\log N/(N^2-1)\) decreases for \(N\ge2\). This does not assert a sharper absolute entropy transfer. It uses the sign of the charge-entropy change and the nonnegativity of the conditional Cartan entropy in the exact full-pressure identity. If correct, it makes the finer recorded reference usable in the complete original upper rank comparison, including extreme ratios, at the somewhat larger but still vanishing \(O(1/n)\) allowance.

## True pinned modular remainder

At the same fine resolution, let
\[
C_{\rm pin}
=45\log\!\left(1+\sqrt{\frac{\pi}{\beta\kappa}}\right)
+\frac52\beta C_R+\frac{225}{2}\beta\kappa .
\tag{13}
\]
The frozen pin estimate gives \(\mathfrak d=\mathfrak D_{\rm pin}-D(p\Vert r)\le C_{\rm pin}\), uniformly for all ranks. This is a bound on the original full pinned reference, without using the proposed separation theorem.

Use the actual branch corner charge law \(s_{j\lambda}\) and pinned marginal charge law \(q_{j\lambda}\):
\[
\mu_{A,j}=\bigoplus_\lambda s_{j\lambda}
\frac{I_{V_\lambda}}{d_\lambda}\otimes\sigma_{j\lambda},
\qquad
\nu_{A,j}=\bigoplus_\lambda q_{j\lambda}
\frac{I_{V_\lambda}}{d_\lambda}\otimes\zeta_{j\lambda}.
\tag{14}
\]
Let \(\Gamma_\lambda=e^{-\beta H_{n,m,\lambda}}/Z_\lambda\) remain the prescribed rank-\(n\) multiplicity Gibbs reference. Define two finite modular mismatch functionals, evaluated on the actual branches:
\[
\begin{aligned}
\mathfrak M_{\rm sec}
&=\sum_{j,\lambda}p_js_{j\lambda}
\operatorname{Tr}\sigma_{j\lambda}
\bigl(\log\zeta_{j\lambda}-\log\Gamma_\lambda\bigr),\\
\mathfrak M_{\rm joint}
&=\sum_jp_j\left[
\beta E_{A,j}
+\operatorname{Tr}\mu_j\log\nu_j
-\operatorname{Tr}\mu_{B,j}\log\nu_{B,j}
-L_j+\sum_\lambda s_{j\lambda}\log Z_\lambda
\right].
\end{aligned}
\tag{15}
\]
As in (2), each expression is defined through its separate finite expectations. The corner and boundary divergences to the true pinned marginals are finite by data processing. Their actual entropies are finite; hence the corresponding cross entropies are finite. The charge direct-sum formula makes \(\sum p_js_{j\lambda}[-\log q_{j\lambda}]\) and the multiplicity cross entropies finite. The original rank-\(n\) Gibbs cross entropies were proved summable in the frozen source. This establishes finiteness before (15) is subtracted.

Direct finite expansions give
\[
\begin{aligned}
\sum_jp_jR_{{\rm sec},j}
&=\mathfrak M_{\rm sec}
+\mathfrak d_A
-\sum_jp_jD(s_{j\cdot}\Vert q_{j\cdot}),\\
\sum_jp_jR_{{\rm joint},j}
&=\mathfrak M_{\rm joint}
+\mathfrak d-\mathfrak d_B.
\end{aligned}
\tag{16}
\]
The first additional term is the averaged multiplicity divergence, and the second is a conditional relative-entropy loss. Both are nonnegative and at most \(\mathfrak d\). Therefore for any fixed \(0\le\theta\le1\), not just \(\theta\le\alpha\), set
\(\mathfrak M_\theta=(1-\theta)\mathfrak M_{\rm sec}+\theta\mathfrak M_{\rm joint}\). Then
\[
\boxed{
0\le
\sum_jp_jR_{\theta,j}-\mathfrak M_\theta
\le\mathfrak D_{\rm pin}-D(p\Vert r)
\le C_{\rm pin}.
}
\tag{17}
\]
After division by \(d_n\), this controls the change to the explicit true-pinned modular remainders by \(O(n^{-2})\) uniformly over every \(N>n\). The mean-force mismatch itself has not been bounded by a small quantity or assigned a sign.

Equations (11) and (17), if independently confirmed, give a fine-resolution version of the complete overlap comparison:
\[
\begin{aligned}
\mathcal K[\rho]\le{}&
\frac{\langle a_\lambda\rangle_\rho+2(1-\theta)L_A
-\mathfrak M_\theta
-\theta\sum_jp_jH(s_{j\cdot})
+2\theta\sum_jp_jh_j}{d_n}\\
&+\frac{\beta k}d
-\frac{1-\phi}{\gamma d}\sum_jp_jJ_{C,j}
+\varepsilon_{\rm fine}.
\end{aligned}
\tag{18}
\]
Here \(\theta=\alpha\phi/\gamma\) is a valid fixed overlap coefficient. The nonnegative remainder in (17) has a negative sign in the upper comparison and can be retained if desired. All charges and conditional boundary states remain actual. No independent lower-rank Gibbs state has replaced the pinned marginal.

For the optional branch corner optimization, transform \(\nu_j\) by exactly the same selected local unitary as \(\mu_j\). All recorded, global, and marginal divergences are invariant. The actual joint output retains embedded \(SU(n)\)-singlet support, with a generally charged corner marginal. The same proof then uses \(\mathfrak M_\theta^{\rm out}\) in (18) and replaces \(k\) by \(\sum_jp_j(k_j-G_j)\). All other terms remain on the original physical Gaussian bins. This spends the corner work once and applies no full-rank Gibbs variation to a charged local output.

## Conditional-information refinement

The chain reviewer independently confirmed (8)–(18) and supplied the following useful refinement. Let \(D\) be the full Cartan color subspace and \(D^\perp\) its complete off-diagonal color complement. All species are retained. For the actual classical-bin ensemble,
\[
\mathcal I_D:=I(J:D^\perp\mid D)_\Omega=\chi_N-\chi_D\in[0,H_J].
\tag{19}
\]
Combine the global relative-entropy term with the \(D\)-entropy term before bounding them:
\[
\delta S_D+\mathfrak D_0
=\beta e_\epsilon-(\Delta_N-\Delta_D)+\mathcal I_D.
\tag{20}
\]
Thus the exact refined transfer is
\[
\begin{aligned}
\mathcal K[\rho]-\sum_jp_j\mathcal K[\rho_j]
={}&-\frac{I(J:\lambda)}{d_n}
+a_{N,n}(\Delta_A-\chi_A)
+\frac{h-\sum_jp_jh_j}{\gamma d}\\
&+\frac{\beta e_\epsilon-(\Delta_N-\Delta_D)+\mathcal I_D}{d}.
\end{aligned}
\tag{21}
\]
The actual-Gibbs phase channel gives \(\Delta_D\le\Delta_N\). Keeping the negative charge-information term and using only nonnegativity of selected Cartan entropy therefore proves
\[
\begin{aligned}
\mathcal K[\rho]
&\le\sum_jp_j\mathcal K[\rho_j]
-\frac{I(J:\lambda)}{d_n}+\varepsilon_{\rm CMI},\\
\varepsilon_{\rm CMI}
&:=\frac{\Lambda N}{n(N+1)}
+a_{N,n}b_\epsilon+\frac{\beta e_\epsilon+\mathcal I_D}{d}
\le\frac{\Lambda}{n}
+C_{m,I}\frac{1+\log n}{n^2}
\quad(\epsilon=1/N).
\end{aligned}
\tag{22}
\]
The label CMI is retained at full-rank normalization, and the mutual information between the bin and the actual charge has a favorable negative sign. The recorded divergence \(D(p\Vert r)\) in (13)–(17) is a different quantity and remains retained there. Equations (21)–(22) sharpen (11); they do not invoke a bound on a conditional branch entropy by a rank-uniform Gibbs constant.

For completeness, the matched local output does not by itself create an additional gain once its entire modular mismatch is kept:
\[
\mathfrak M_\theta^{\rm out}
=\mathfrak M_\theta-\beta\alpha\sum_jp_jG_j,\qquad
-\frac{\mathfrak M_\theta^{\rm out}}{d_n}
+\frac{\beta}{d}\sum_jp_j(k_j-G_j)
=-\frac{\mathfrak M_\theta}{d_n}+\frac{\beta k}{d}.
\tag{23}
\]
This exact cancellation follows by unitary invariance of the two actual-state pinned cross entropies and the fixed rank-\(n\) Gibbs energy change. The output version remains useful for retaining its precise nonnegative relative-entropy remainder, but no scalar work is counted as a second independent pressure improvement.

## Promotion assignment

The parent has read (8)–(18), and the expander branch independently derived the same one-sided fine-resolution transfer. Both assigned reviewers and their secondary checks now pass the new transfer, finite modular accounting, sharper label-CMI formula, and exact matched-work cancellation. Their full messages, including the latest fine-resolution audit sections, were read here.

The authorized source [Fine pinned rank comparison](../work/fine-pinned-rank-comparison.md) now exists with 27 numbered equations. It focuses on the \(1/N\) ensemble, the exact one-sided transfer, true-pinned sector/joint mismatch, retained bin/charge/boundary information, complete upper bound, and matched output. It does not extend the optional information-projection theorem or repeat the older weighted-correlation corollary. The chain reviewer owns the sole eventual work/fine-pinned-rank-comparison-review.md and will read the complete assembled source. The separate corner Gram-pin transport proof is assigned to the expander branch and will only be crosslinked after stabilization.

The complete author readback and parent complete-source read both pass. The initial source-only structural check passes all 27 ordered equation tags, paired mathematical delimiters/environments, controls, whitespace, and local links apart from the assigned pending review. The sole reviewer completed the full source read without a formula error and requested two hypothesis precisions; both are applied. The arbitrary-state paragraph now explicitly assumes an even full physical state, and the selected output unitary is explicitly energy-lowering with finite output form energy. No displayed equation changed.

The secondary full-source audit also passes every formula. Its additional output precisions are applied: the chosen local unitary is parity-preserving, and the invariance assertion is restricted to the recorded/marginal pinned-reference divergences and the four nonnegative quantities in source (20). The original \(R_{\rm joint}\) against its fixed lower-rank Gibbs factor is not called invariant; it changes by the extracted energy as already stated. The parent requests no further source expansion while the sole independent review completes.

The complete independent [fine comparison review](../work/fine-pinned-rank-comparison-review.md) is now written and was read here in full: all 27 source equations, 18 detailed review equations, and the full finite/support/output proof pass. The source review backlink resolves. After the companion author froze its transport pair, a narrow scope citation to [corner Gram pin transport](../work/corner-gram-pin-transport.md) was added in the source's final section; it explicitly states that the fine proof does not depend on transport and does not identify the two reference types. This citation uses the companion's stable introductory and final scope statements and changes no proof.

The final targeted structural check covers only the new source, its review, and this owned message: source tags 1–27, review tags 1–18, message tags 1–23, mathematical delimiters and environments, control characters, trailing whitespace, and 20 local targets/anchors pass before adding these two final message links. Those links resolve to the completed files just read. The parent has now read the complete review, including every equation and support/countable/output/scope argument, and accepted it together with the final source wording. The author confirms complete source and review readbacks and freezes the pair. No further source change is planned. No earlier frozen proof, canonical file, or commit was changed by this branch.
