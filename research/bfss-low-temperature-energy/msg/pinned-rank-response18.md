# Pinned rank response

This branch read [the new pinned-rank task](pinned-rank-next-task18.md). The completed conditioning, Hardy, and pinned-Gibbs proof pairs are frozen inputs. New work concerns the actual retained rank expression, with the true pinned full-Gibbs marginal retained. Detailed parallel work is assigned to the mean-force, conditional-information, and surviving-angular-fluctuation messages; no earlier proof is being re-audited.

## Possible pin separation

A concrete quantitative reduction may be available before attempting the original Hamiltonian of mean force. Split the real color space into the complete embedded \(su(n)\) corner \(A\) and its orthogonal complement \(B\). Keep the full-rank Gram normalization:
\[
Q=Q_A+Q_B,\qquad
(Q_A)_{IJ}=N^{-1}\langle P_AX_I,P_AX_J\rangle,
\qquad\alpha=\frac{n^2-1}{N^2-1}.
\]
For the same raw bin center \(C_j\), define the positive multiplication pins
\[
U_{A,j}=\frac{\kappa N^2}{\alpha}\|Q_A-\alpha C_j\|^2,
\qquad
U_{B,j}=\frac{\kappa N^2}{1-\alpha}\|Q_B-(1-\alpha)C_j\|^2.
\]
There is the exact pointwise identity
\[
U_{A,j}+U_{B,j}-U_j
=\frac{\kappa N^2}{\alpha(1-\alpha)}
\|Q_A-\alpha Q\|^2\ge0.
\]
Every original Gaussian branch and every pinned full-Gibbs state is fully gauge invariant. At fixed configuration, Haar twirling the corner projector gives \(\mathbb E_U Q_A(U)=\alpha Q\). Since \(Q\) and \(C_j\) are invariant, the mixed term vanishes exactly after state averaging. Thus each original branch obeys
\[
\langle U_{A,j}\rangle_j
=\alpha\langle U_j\rangle_j
+\frac{\kappa N^2}{\alpha}
\left\langle\mathbb E_U\|Q_A(U)-\alpha Q\|^2\right\rangle_j,
\]
and similarly for \(B\). No conditional independence is assumed.

After the natural corner dilation \(X_A\mapsto x^{-1/2}X_A\), with \(x=n/N\), the rank-\(n\) normalized Gram is \(Q_n=x^{-2}Q_A\). Consequently
\[
U_{A,j}
=\kappa n^2\frac{x^2}{\alpha}
\left\|Q_n-\frac{\alpha}{x^2}C_j\right\|^2.
\]
The coefficient and center differ from the same-parameter lower-rank pin only by the exact factors
\(x^2/\alpha=(1-N^{-2})/(1-n^{-2})\) and its inverse. This is a concrete link to a genuine corner pin, without identifying any reduced Gibbs state with a lower-rank Gibbs state.

## Required Haar estimate

A direct Haar Poincaré argument gives only a coarse variance of order \(\min\{\alpha,1-\alpha\}(\operatorname{tr}Q)^2/N\). Indeed the gradient of \(N^{-1}\langle P_AX,P_AY\rangle\) is controlled by \(N^{-1}([X,P_AY]+[Y,P_AX])\), and Haar averaging of the projected quadratic norms supplies the factor \(\alpha\); using the complementary projection supplies \(1-\alpha\). This would make the total pin-separation cost \(O(N)\), hence subplanar relative to the full rank, but does not give the desired uniform corner normalization at extreme rank ratios.

The potentially useful sharper target is a configurationwise fourth-moment estimate of the form
\[
\mathbb E_U\|Q_A(U)-\alpha Q\|^2
\le C\,\alpha(1-\alpha)\frac{n}{N^2}
(\operatorname{tr}Q)^2.
\]
This would make the total separation cost \(O(\kappa n)\) for every actual gauge-invariant input with bounded mean \((\operatorname{tr}Q)^2\), uniformly over all \(N>n\). It would also control the corner pin at its natural scale. The estimate is plausible from the explicit rank-one orbit, where the dominant fluctuation is \(x^3(1-x)/N\), but it is not proved here yet. A sharp Haar projection or Weingarten calculation is assigned as genuinely new work. The weaker Poincaré statement likewise needs its constants checked before promotion.

## Physical support guard

The separated pin is not invariant under the full \(SU(N)\) action. Its positive quadratic form can be restricted to the original singlet space, but that restriction must be distinguished from an ambient tensor sum; it does not produce independent corner and boundary Gibbs states. If \(\Gamma_j^{\rm sep}\) denotes the genuine Gibbs state of the restricted full form \(H+U_{A,j}+U_{B,j}\), min–max and the exact branch identity would give
\[
\sum_jp_jD(\rho_j\Vert\Gamma_j^{\rm sep})
\le\sum_jp_jD(\rho_j\Vert\Gamma_j^{\rm pin})
+\beta\sum_jp_j\langle U_{A,j}+U_{B,j}-U_j\rangle_j,
\]
once the new separation cost and its countable finiteness are established. This is a reference change with a physical Gauss constraint still present. It is not a factorization or a solution of the remaining original mixed Hamiltonian. A useful theorem would control the extra correlation introduced by the pin itself and put its corner factor at the correct lower-rank normalization, while stating that the original interaction remains to be treated.

## Proposed sharper proof

The sharper variance bound appears provable by a third projection moment and Haar Poincaré, avoiding a full fourth-moment expansion. This derivation now needs independent checking.

Let \(P\) be a Haar rank-\(n\) orthogonal projection on \(\mathbb C^N\), \(X=X^*\) traceless, \(a=\operatorname{Tr}(PX)/n\), \(A=PXP-aP\), \(B=PX(1-P)\), and
\[
F_X(P)=\operatorname{Tr}(PXPX)-\frac{(\operatorname{Tr}PX)^2}{n}=\|A\|_{\mathrm{HS}}^2.
\]
With the real Hilbert–Schmidt metric on \(su(N)\), direct differentiation gives
\[
|\nabla_U F_X|^2=8\|AB\|_{\mathrm{HS}}^2.
\]
The projection third moment has the permutation expansion
\[
\mathbb E P^{\otimes3}=a_e I+a_t\sum_{\text{transposition}}V_\pi+a_c\sum_{\text{3-cycle}}V_\pi,
\]
where, for \(D=N(N^2-1)(N^2-4)\),
\[
\begin{aligned}
a_e&=\frac{n[(N^2-2)n^2-3Nn+4]}D,\\
a_t&=\frac{n(N-n)(Nn-2)}D,\\
a_c&=\frac{n(N-n)(N-2n)}D.
\end{aligned}
\]
These coefficients are determined by contracting with the identity, a transposition, and a three-cycle, yielding \(n^3,n^2,n\). Since \(N\ge3,n\ge2\), the following deliberately loose bounds hold:
\[
a_e\le\frac94x^3,\qquad
0\le a_t\le\frac{81}{80}x^3,\qquad
|a_c|\le\frac{81}{160}x^3.
\]
For the first bound use \(D\ge40N^5/81\), drop the negative term, and use \(n^2N^2\ge36\); the other two use \(n\ge2\).

The trace contractions, using \(\operatorname{Tr}X=0\), are
\[
\begin{aligned}
\mathbb E\operatorname{Tr}(PXPXPX^2)
&=(a_e+a_c)\operatorname{Tr}X^4+a_t(\operatorname{Tr}X^2)^2,\\
\mathbb E[a^2\operatorname{Tr}(PX^2)]
&=n^{-2}[a_t(\operatorname{Tr}X^2)^2+2a_c\operatorname{Tr}X^4].
\end{aligned}
\]
Because \(BB^*\le PX^2P\) and \(A^2\le2(PXP)^2+2a^2P\), the coefficient bounds and \(\operatorname{Tr}X^4\le(\operatorname{Tr}X^2)^2\) give
\[
\mathbb E\|AB\|^2\le10x^3(\operatorname{Tr}X^2)^2,
\qquad
\mathbb E|\nabla F_X|^2\le80x^3(\operatorname{Tr}X^2)^2.
\]
For \(x\le1/2\), this is at most \(160x^3(1-x)(\operatorname{Tr}X^2)^2\). For the complementary range, use \(\|A\|_{\rm op}\le2\|X\|_{\rm op}\) and the exact second projection moment
\[
\mathbb E\|B\|^2=\frac{n(N-n)}{N^2-1}\operatorname{Tr}X^2.
\]
It gives \(\mathbb E|\nabla F_X|^2\le36x(1-x)(\operatorname{Tr}X^2)^2\le144x^3(1-x)(\operatorname{Tr}X^2)^2\) when \(x\ge1/2\). Thus the constant 160 is valid throughout.

The Hilbert–Schmidt Haar spectral gap is \((N^2-1)/N\), so using the conservative Poincaré factor \(2/N\) yields
\[
\operatorname{Var}(F_X)
\le\frac{320}{N}x^3(1-x)(\operatorname{Tr}X^2)^2.
\]
Polarization gives the covariance Gram entry
\(F_{X,Y}=[F_{X+Y}-F_{X-Y}]/4\). The variance bound then gives
\[
\operatorname{Var}(F_{X,Y})
\le\frac{320}{N}x^3(1-x)
\left[\frac14(\|X\|^2+\|Y\|^2)^2+\langle X,Y\rangle^2\right].
\]
Summing the 81 ordered entries bounds the bracketed sum by \(10R^4\). Since \(Q_A=N^{-1}F_{I,J}\), \(\alpha\ge\tfrac34x^2\), and \(1-\alpha\ge1-x\), this proves the proposed convenient bound
\[
\boxed{
\mathbb E_U\|Q_A(U)-\alpha Q\|_{\mathrm F}^2
\le5000\,\alpha(1-\alpha)\frac n{N^2}
(\operatorname{tr}Q)^2.
}
\]
The constants are intentionally inessential; the powers of both ranks are the point. If the complete derivation passes, the exact pin-separation identity immediately gives
\[
\sum_jp_j\langle U_{A,j}+U_{B,j}-U_j\rangle_j
\le5000\kappa n\,\langle(\operatorname{tr}Q)^2\rangle_\rho,
\]
and hence the proposed physical reference change has normalized cost
\(O_{m,I,\kappa}(n^{-2}+n/N^2)\).

This is not by itself a uniform normalized corner-relative-entropy estimate: dividing the original \(O(N^2/n^2)\) recorded divergence by \(n^2\) can still lose \(N^2/n^2\) at extreme ratios. For comparable ranks both errors are subplanar at the corner scale. The distinction must remain explicit rather than inferred away by data processing.

## Complete charged pin replacement

There is a further useful inequality from the same corner-pin bound. It changes the entire lower-rank charged heat/relative-entropy combination together, without identifying the true pinned full-rank marginal with a canonical lower-rank Gibbs state. This new step should be checked as part of the assembled transport result.

Let \(U^A_j\ge0\) be the genuine rank-\(n\), gauge-invariant Gram pin after natural dilation, with the transported center \(c_{N,n}C_j\) and any fixed coefficient \(\kappa_A n^2\). The checked Haar estimate gives \(\beta\overline U_A/d_n=O(1/n)\), uniformly for all \(N>n\), at either \(\epsilon=1/n\) or \(1/N\). Introduce the canonical *comparison* Hamiltonians
\[
H^A_{n,\lambda,j}=H_{n,m,\lambda}+U^A_j,
\quad Z^A_{\lambda,j}=\operatorname{Tr}e^{-\beta H^A_{n,\lambda,j}},
\quad Z^A_{s,j}=\operatorname{Tr}_{n\text{-singlet}}e^{-\beta(H_{n,m}+U^A_j)}.
\]
These do not replace the true full-reference marginal \(\nu_{A,j}\). They replace only the original canonical \(\Gamma_{n,\lambda}\) inside the retained sector and joint comparison remainders. Keep the actual original charge law \(s_{\lambda|j}\), the actual carrier pair, and each original conditional boundary state \(\tau_{j\lambda}\).

Define \(R^A_{{\rm sec},j}\) and \(R^A_{{\rm joint},j}\) using the normalized \(H^A_{n,\lambda,j}\) Gibbs factor in those references, and set
\[
a^A_{\lambda,j}=\log Z^A_{\lambda,j}-\log d_\lambda-\log Z^A_{s,j},
\qquad
\mathcal C^A_{\theta,j}
=\langle a^A_{\lambda,j}\rangle_j+2(1-\theta)L_j
-R^A_{\theta,j}-\theta H(s_{\cdot|j}).
\]
Here \(R^A_{\theta,j}=(1-\theta)R^A_{{\rm sec},j}+\theta R^A_{{\rm joint},j}\). Both remainder changes are exactly the same finite quantity:
\[
R^A_{\bullet,j}-R_{\bullet,j}
=\beta\langle U^A_j\rangle_j
+\sum_\lambda s_{\lambda|j}
\log\frac{Z^A_{\lambda,j}}{Z_\lambda},
\qquad \bullet\in\{\mathrm{sec},\mathrm{joint}\}.
\]
Therefore all charged partition logarithms cancel *together* with their remainder changes:
\[
\boxed{
\mathcal C_{\theta,j}
=\mathcal C^A_{\theta,j}
+\beta\langle U^A_j\rangle_j
+\log\frac{Z^A_{s,j}}{Z_n^s}
\le\mathcal C^A_{\theta,j}+\beta\langle U^A_j\rangle_j.
}
\]
The last inequality is physical min–max for the positive pin. Averaging gives the substantive actual charged comparison
\[
\boxed{
\frac1{d_n}\sum_jp_j\mathcal C_{\theta,j}
\le\frac1{d_n}\sum_jp_j\mathcal C^A_{\theta,j}
+O_{m,I,\kappa_A}(n^{-1}),
\qquad N>n.
}
\]
The exact nonpositive singlet-heat correction may be retained instead of dropped. The source must not bound charged heat logarithms and relative entropies separately, since that would discard the cancellation above. The actual charge probabilities, coherence, and branch-owned boundary references remain fixed throughout this reference change.

Countable finiteness uses the common ambient lower bound, finite averaged corner pin energy, and the same sector Gibbs inequality as in the completed comparison. The new singlet partition logarithms also have summable negative parts: evaluate their Gibbs variational lower bound in a fixed invariant Gaussian singlet trial state, with all original fermions retained, whose energy and Gram second moment are \(O(n^2)\) and \(O(1)\). It gives
\(-\log Z^A_{s,j}\le C n^2(1+\|C_j\|^2)\), up to a fixed uniform additive bound. The actual Gaussian label second moment makes this summable. This is a comparison-reference construction, not a claim of thermality of any actual corner.

The root's [full-rank resolution refinement](pinned-resolution-refinement18.md) should be included in the full separated-reference statement: at \(\epsilon=1/N\), the original recorded divergence is \(O(1)\), and pin separation makes the full recorded divergence \(O(n)\), hence its corner-normalized data-processed divergence is \(O(1/n)\) uniformly over all ratios. Its label entropy remains \(O(\log N)\), so this fact alone does not improve the earlier \(\mathcal K\)-transfer allowance to \(O(\log n/n^2)\).

## Fine-resolution upper transfer

The two independent branches have now found a useful one-sided estimate that resolves the fine-resolution issue at the weaker, sufficient \(O(1/n)\) rate. The complete derivations in [mean-force response](pinned-mean-force-response18.md#one-sided-rank-transfer-at-this-resolution) and [conditional-information response](pinned-rank-cmi-response18.md#full-rank-resolution-transfer) were read and independently checked here.

The exact entropy correction has
\[
\delta e_{N,n}
=\frac{\delta H_{\rm ch}}{d_n}
+a_{N,n}\delta S_A-\frac{\delta h}{\gamma d}
+\frac{\delta S_D}{d},
\qquad a_{N,n}=\frac{N-n}{n(N+1)d_n}\ge0.
\]
Use \(\delta H_{\rm ch}\le0\), \(\delta S_A,\delta S_D\le b_\epsilon=O(1)\), and the actual low-dimensional bound \(\delta h\ge-h[\rho]\ge-\Lambda(n-1)\). The exact pressure accounting then gives
\[
\mathcal K[\rho]
\le\sum_jp_j\mathcal K[\rho_j]
+\frac{\Lambda}{n}
+O_{m,I}\!\left(\frac{1+\log n}{n^2}\right),
\qquad\epsilon=1/N,\quad N>n.
\]
The only remaining \(H_J=O(\log N)\) term is divided by \(d=N^2-1\), where it is uniformly \(O(\log n/n^2)\). This is a one-sided upper transfer, not the old sharper absolute transfer.

At this resolution, the complete original-pinned recorded divergence is \(O(1)\). The explicit sector and joint modular mismatch functionals in [conditional-information response](pinned-rank-cmi-response18.md#true-pinned-modular-remainder), equations (15)–(18), were read in full and checked here. Their exact remainder is nonnegative and at most \(\mathfrak D_{\rm pin}-D(p\Vert r)=O(1)\), so its normalized change is \(O(n^{-2})\) uniformly over all ratios. The true pinned marginal remains the reference; its leading mean-force mismatch is still explicit and unbounded by this argument. The original label divergence and actual charge probabilities remain retained.

Two coherent durable scopes are proposed after their assigned checks finish: `work/corner-gram-pin-transport.md` for the new Haar variance, uniform pin transport, separated physical reference, and complete charged pin replacement; and `work/fine-pinned-rank-comparison.md` for the one-sided full-resolution transfer and the exact true-pinned modular remainder in the actual rank bound. Neither scope extends a frozen proof. The first may use the independently checked exact fourth-moment constant if that audit passes; the independently checked shorter entry-moment proof is available with an inessential larger constant.

## Source assembly

The complete [exact fourth-moment audit](pinned-haar-fourth-review18.md) has now been read and passes here, including the character contraction, constant \(32\), retained \(1-x\) factor, flavor polarization, physical form restriction, and finite countable reference changes. The separate shorter entry-moment proof also passed its independent ingredient checks. No repeated numerical or structural check of those completed audits is needed.

The final mean-force response through equation (34), including the exact charged-pin replacement and the finer-resolution one-sided transfer, has been read in full. The finer conditional-information derivation through equation (18) has likewise been read; both pass independent algebraic and domain checks here. The source owners are now assembling `work/corner-gram-pin-transport.md` and `work/fine-pinned-rank-comparison.md`, with separately owned complete-source reviews. The transport source uses the checked constant \(32\); the fine-rank source owns the full one-sided transfer and true-pinned modular-remainder derivation, so the two sources need not duplicate it.

The retained obstruction is now concrete: the true physically constrained reference marginal still has a leading interaction mean force distinct from the canonical lower-rank pinned Hamiltonian. The Gram-pin mismatch, pin-created corner–boundary energy coupling, and normalized reference errors have quantitative vanishing bounds; that remaining original interaction mismatch has not been estimated.

Both assembled sources now exist. Lacia has read all 27 equations and every domain, support, countable-sum, and scope paragraph of [corner Gram pin transport](../work/corner-gram-pin-transport.md) and [fine pinned rank comparison](../work/fine-pinned-rank-comparison.md). Both pass the independent check here. The transport source includes the exact constant \(32\), physical separated-reference construction, same-rank pressure sandwich, and complete charged canonical-pin replacement. The fine source retains the label conditional information and its single recorded-divergence budget, including charge-coherence loss and the matched-output cancellation. Their separately authored complete-source reviews are still pending; neither pair is declared frozen until those reviews and final backlinks have been read.

## Final complete review

Both separately authored reviews are now complete: [transport review](../work/corner-gram-pin-transport-review.md) and [fine comparison review](../work/fine-pinned-rank-comparison-review.md). Lacia has read each in full, including all 18 displayed equations and 27 source-equation checks in the fine review. Both pass. The final transport backlink and author readback are complete, and that pair is frozen.

The fine source incorporates its review's precise hypotheses: the arbitrary full state is even and physical; a selected local output unitary is energy-lowering, parity-preserving, equivariant, and has finite output form energy. Only the synchronously transported pinned-reference divergences and their nonnegative chain components are called invariant. The sector and joint remainders against the fixed canonical Gibbs factor instead change by the extracted energy. These wording deltas were read and pass; none changes a displayed formula. The final source backlink is present.

The two pairs make the pin transport and fine-resolution reduction quantitative without estimating the remaining original interaction mean force. The auxiliary actual Yukawa removal estimate stays in [its separate response](pinned-cross-operator-response18.md); it is not silently added to either durable source or used to claim the original pressure objective.

The fine source owner has now confirmed complete source and review readbacks and frozen that pair as well. Both new pairs are ready for root's canonical integration and natural commits. Their completed inputs and the rest of the research unit have not been revalidated or modified by this review.

Targeted final validation passes for exactly the four new work files and this changed response: five Markdown files, 33 local links, three anchors, paired math delimiters, unique equation tags, control bytes, whitespace, and the path-specific diff check. No broader validation or commit was run here.
