# Pinned modular check

The full [entry](../ENTRY.md), [problem](../input/problem.md), [task](pinned-rank-next-task18.md), and [pinned Gibbs source](../work/gaussian-pinned-gibbs.md) were read. The parent owns the new [pin separation proof](pinned-rank-response18.md#proposed-sharper-proof); this message records the additional actual pinned-reference moment estimate and its two-reference consequences. All Gibbs and form-domain claims below passed an independent check.

## Input and rank factor

Use the frozen notation \(H=H_{N,m}\), \(\rho=e^{-\beta H}/Z\), \(d=N^2-1\), \(\alpha=(n^2-1)/d\), \(Q_{IJ}=N^{-1}\operatorname{Tr}(X_IX_J)\), and the actual Gaussian branches \(p_j,\rho_j\). The actual unprojected centers are \(C_j=\epsilon j\), the original pins are \(U_j=\kappa N^2\|Q-C_j\|_F^2\), and the original pinned Gibbs states are \(\Gamma_j=e^{-\beta(H+U_j)}/Z_j\). Retain the original pinned label law \(r_j=Z_j/\mathcal Z_{\rm pin}\), where \(\mathcal Z_{\rm pin}=\sum_jZ_j\).

The parent defines the Cartesian corner and boundary Gram matrices \(Q_A+Q_B=Q\), with full-rank normalization \(1/N\), and the local positive pins
\[
U_{A,j}=\frac{\kappa N^2}{\alpha}\|Q_A-\alpha C_j\|_F^2,
\qquad
U_{B,j}=\frac{\kappa N^2}{1-\alpha}\|Q_B-(1-\alpha)C_j\|_F^2.
\]
Their exact increment is independent of \(j\):
\[
\Delta U:=U_{A,j}+U_{B,j}-U_j
=\frac{\kappa N^2}{\alpha(1-\alpha)}
\|Q_A-\alpha Q\|_F^2\ge0.
\tag{1}
\]

It is convenient to state the remaining argument for any proved configurationwise Haar bound
\[
\langle\Delta U\rangle_\omega
\le\kappa L_{N,n}\langle(\operatorname{tr}Q)^2\rangle_\omega
\tag{2}
\]
on invariant states \(\omega\). The independently checked conservative choice is \(L_{N,n}=8N\). The parent's proposed sharper proof would give \(L_{N,n}=5000n\); substituting this value below requires that separate proof to pass its own review. All following deductions are linear in \(L_{N,n}\).

For clarity, the conservative choice comes from
\[
\mathbb E_g\|Q_A(g)-\alpha Q\|_F^2
\le\frac{4\min(\alpha,1-\alpha)}N(\operatorname{tr}Q)^2
\le\frac{8\alpha(1-\alpha)}N(\operatorname{tr}Q)^2.
\tag{3}
\]
The independently checked metric is \(\operatorname{Tr}(t^at^b)=\delta_{ab}\). The gradient of \(f_{X,Y}(g)=\langle gXg^*,P_AgYg^*\rangle\) has Haar squared norm at most \(8\min(\alpha,1-\alpha)\|X\|^2\|Y\|^2\). Its center-invariant Haar spectral gap is \(2N\). To check that gap directly, every nontrivial root-lattice highest weight has integer ordered coordinates \(\ell_i\) with zero sum, proper partial sums \(S_k\ge1\), and Casimir
\[
C(\ell)=\sum_i\ell_i^2+2\sum_{k=1}^{N-1}S_k\ge2N.
\]
Entrywise Poincaré and the ordered flavor sum prove (3). This short record fixes the independently checked fallback coefficient; the stronger separation calculation belongs to the parent.

## True pinned-reference moment

The new useful estimate concerns the genuine full physical \(\Gamma_j\), averaged against the actual center law \(p_j\). It does not replace \(p_j\) by \(r_j\). Since \(H\ge0\) on the original singlet Hilbert space, \(H+U_j\ge0\). Finite heat trace at \(\beta/2\) supplies finite pinned Gibbs energy and entropy. Its energy bounds the separate nonnegative \(H\) and \(U_j\) expectations, so the exact relative entropy to the original Gibbs state is finite:
\[
D(\Gamma_j\Vert\rho)
=\log Z-\log Z_j-\beta\langle U_j\rangle_{\Gamma_j}.
\]
Thus
\[
\beta\langle U_j\rangle_{\Gamma_j}
\le\log Z-\log Z_j.
\tag{4}
\]

Branch Gibbs variation gives
\[
\log Z-\log Z_j
\le D(\rho_j\Vert\rho)+\beta\langle U_j\rangle_{\rho_j}.
\]
Use the exact Gaussian identity
\[
\sum_jp_jD(\rho_j\Vert\rho)
=\beta e_\epsilon-\delta S_N
\]
and the established \(\delta S_N\ge-H_J\). With \(\overline U=\sum_jp_j\langle U_j\rangle_{\rho_j}\), this proves
\[
\boxed{
\sum_jp_j\langle U_j\rangle_{\Gamma_j}
\le A_\epsilon:=\overline U+e_\epsilon+\frac{H_J}{\beta}.
}
\tag{5}
\]

All countable sums are finite: source variation bounds \(\sum_jp_j|\log Z_j|\), and the original branch energies, branch entropies, label entropy, and pin energy are summable. In particular there is no hidden subtraction of infinite weighted free energies.

Let \(c_2=\sum_jp_j\|C_j\|_F^2\). The frozen bin estimate and actual fourth moment imply
\[
c_2\le2C_Q+225\epsilon^2.
\]
Since \(Q\) is a positive semidefinite \(9\times9\) matrix,
\[
(\operatorname{tr}Q)^2
\le9\|Q\|_F^2
\le18\|Q-C_j\|_F^2+18\|C_j\|_F^2.
\]
Therefore
\[
\boxed{
\sum_jp_j\langle(\operatorname{tr}Q)^2\rangle_{\Gamma_j}
\le18c_2+\frac{18A_\epsilon}{\kappa N^2}.
}
\tag{6}
\]

At \(\epsilon=1/n\), the frozen estimates give \(A_\epsilon=O_{m,I,\kappa}(N^2/n^2+1+\log n)\) and \(c_2=O_{m,I}(1)\). Thus the true pinned family has a uniformly bounded averaged normalized fourth radial moment under the actual branch law. This is obtained from Gibbs variation and the positive pin itself; it is not inferred solely from small input relative entropy.

## Physical separated reference

For each \(j\), define the genuine full-rank Gibbs state of the closed physical form
\[
H_j^{\rm sep}
=\left.(H+U_{A,j}+U_{B,j})\right|_{\rm phys}^{\rm form},
\qquad
Z_j^{\rm sep}=\operatorname{Tr}_{\rm phys}e^{-\beta H_j^{\rm sep}},
\qquad
\Gamma_j^{\rm sep}=e^{-\beta H_j^{\rm sep}}/Z_j^{\rm sep}.
\tag{7}
\]

The superscript is essential. The individual Cartesian pins need not preserve the full \(SU(N)\)-singlet subspace. The nonnegative form sum is restricted to that subspace; no ambient tensor factorization is asserted. For a singlet wavefunction, including its fermionic fiber, the pointwise squared norm is gauge invariant. Tonelli therefore proves, even for infinite integrals,
\[
\langle\Delta U\rangle_\psi
=\langle\mathcal A_N(\Delta U)\rangle_\psi,
\]
where \(\mathcal A_N\) is simultaneous gauge averaging. This identifies the form and its domain exactly with the invariant positive form \(H+U_j+\mathcal A_N(\Delta U)\). It is closed and densely defined by the nonnegative form-sum construction; invariant smooth compactly supported vectors lie in its domain. Equation (2) bounds the averaged added quartic by a multiple of \(R^4\), which the positive Gram pin controls. Min–max gives
\[
0<Z_j^{\rm sep}\le Z_j,
\qquad
0<\mathcal Z_{\rm sep}:=\sum_jZ_j^{\rm sep}\le\mathcal Z_{\rm pin}<\infty.
\tag{8}
\]

Every \(\Gamma_j\) has finite \(\Delta U\) expectation by (2) and (6), individually before averaging. Its exact Gibbs comparison gives
\[
D(\Gamma_j\Vert\Gamma_j^{\rm sep})
=\beta\langle\Delta U\rangle_{\Gamma_j}
+\log Z_j^{\rm sep}-\log Z_j
\le\beta\langle\Delta U\rangle_{\Gamma_j}.
\tag{9}
\]
In particular
\[
-\beta\langle\Delta U\rangle_{\Gamma_j}
\le\log Z_j^{\rm sep}-\log Z_j\le0,
\]
so those weighted partition-log differences are absolutely summable.

Combining (2), (6), and (9) proves the new two-reference bound
\[
\boxed{
\sum_jp_jD(\Gamma_j\Vert\Gamma_j^{\rm sep})
\le18\beta\kappa L_{N,n}c_2
+\frac{18\beta L_{N,n}A_\epsilon}{N^2}.
}
\tag{10}
\]
At \(\epsilon=1/n\), this is \(O_{m,I,\kappa}(L_{N,n})\). The independently checked fallback is \(O(N)\); a separately verified \(L_{N,n}=5000n\) immediately makes it \(O(n)\), without changing the proof or the actual center law.

For completeness the actual branch comparison retains both normalized label laws. Put \(s_j=Z_j^{\rm sep}/\mathcal Z_{\rm sep}\) and
\[
\mathfrak D_{\rm sep}
:=D\!\left(\bigoplus_jp_j\rho_j\middle\Vert
\bigoplus_js_j\Gamma_j^{\rm sep}\right).
\]
The instrument preserves multiplication moments in mean, so (2) gives
\[
\overline\Delta:=\sum_jp_j\langle\Delta U\rangle_{\rho_j}
=\langle\Delta U\rangle_\rho
\le9\kappa L_{N,n}C_Q.
\]
Every branch has finite separated energy. The Gibbs variational lower bound for \(\log Z_j^{\rm sep}\), together with (8), makes its weighted absolute logarithm sum finite. Subtracting the now finite recorded Gibbs identities yields
\[
\begin{aligned}
\mathfrak D_{\rm sep}
&=D(p\Vert s)+\sum_jp_jD(\rho_j\Vert\Gamma_j^{\rm sep})\\
&=\mathfrak D_{\rm pin}
+\beta\overline\Delta
+\log\frac{\mathcal Z_{\rm sep}}{\mathcal Z_{\rm pin}}\\
&\le\mathfrak D_{\rm pin}+9\beta\kappa L_{N,n}C_Q.
\end{aligned}
\tag{11}
\]
Hence
\[
\frac{\mathfrak D_{\rm sep}}{N^2}
\le C_{m,I,\kappa}\left(n^{-2}+\frac{L_{N,n}}{N^2}\right).
\tag{12}
\]

## Actual marginal and charge

For any fixed channel \(\Lambda\), including the natural corner dilation with an actual retained boundary subsystem, set
\[
\mu_j=\Lambda(\rho_j),\qquad
\nu_j=\Lambda(\Gamma_j),\qquad
\widetilde\nu_j=\Lambda(\Gamma_j^{\rm sep}).
\]
These are the true images of the complete full-rank Gibbs states. Data processing gives
\[
D(p\Vert s)+\sum_jp_jD(\mu_j\Vert\widetilde\nu_j)
\le\mathfrak D_{\rm sep},
\qquad
\sum_jp_jD(\nu_j\Vert\widetilde\nu_j)
\le18\beta\kappa L_{N,n}c_2+
\frac{18\beta L_{N,n}A_\epsilon}{N^2}.
\tag{13}
\]
The original bound with \(r_j\) and true pinned image \(\nu_j\) remains separately valid.

For a further channel to the complete dilated corner, write the two invariant states as
\[
\mu_{A,j}
=\bigoplus_\lambda r_{\lambda|j}
\frac{1_{V_\lambda}}{d_\lambda}\otimes\mu_{j\lambda},
\qquad
\widetilde\nu_{A,j}
=\bigoplus_\lambda q^{\rm sep}_{\lambda|j}
\frac{1_{V_\lambda}}{d_\lambda}\otimes\widetilde\nu_{j\lambda}.
\]
Then (13) retains exactly
\[
D(p\Vert s)
+\sum_jp_jD(r_{\cdot|j}\Vert q^{\rm sep}_{\cdot|j})
+\sum_{j,\lambda}p_jr_{\lambda|j}
D(\mu_{j\lambda}\Vert\widetilde\nu_{j\lambda})
\le\mathfrak D_{\rm sep}.
\tag{14}
\]
All positive actual branch probabilities and all their countable actual charge labels are included. The sums are nonnegative and bounded by (11). Equation (13) itself keeps the complete retained joint state, including charge coherence; (14) is only its further corner channel. No conditional boundary state is replaced by a canonical or unconditioned one.

## Correlation check

The parent's [candidate correlation comparison](pinned-rank-cmi-response18.md#weighted-correlation-replacement), equations (1)–(7), passes the independent algebraic check. In its notation,
\[
I(A:B\mid J)=\mathfrak C_{\rm pin}
+\mathfrak d-\mathfrak d_A-\mathfrak d_B,
\qquad
-\min(\mathfrak d_A,\mathfrak d_B)
\le I-\mathfrak C_{\rm pin}\le\mathfrak d.
\]
Finiteness of the three divergences and actual marginal entropies makes each logarithmic cross-entropy finite before subtraction. Charge bookkeeping retains exactly the original \(r_{\lambda|j}\), charge coherence, and multiplicity correlation.

The all-rank normalization uses the specific hypothesis \(\theta\le\alpha=d_n/d\), equivalently \(\phi\le\gamma\) when \(\theta=\alpha\phi/\gamma\). Subject to that overlap-coefficient hypothesis,
\[
\frac{\theta}{d_n}|I-\mathfrak C_{\rm pin}|
\le\frac{\mathfrak D_{\rm pin}-D(p\Vert r)}d.
\]
The sign in its equation (7) is correct: the lower bound on \(I\) supplies the positive allowance \(\theta\min(\mathfrak d_A,\mathfrak d_B)/d_n\). One can also check the substitution directly in frozen (44), setting the work \(G_j=0\):
\[
2(1-\theta)L_A-R_\theta-\theta H_{\rm ch}
=2L_A-R_{\rm sec}-\theta I.
\]
Here the equation is for the corresponding averaged terms. This preserves the charge and carrier factors without replacing any full pinned marginal by a lower-rank Gibbs state.

## Remaining boundary

The actual pinned moment (5) and reference comparison (10) reduce the part of the mean-force problem caused by the direct quadratic \(Q_A:Q_B\) pin coupling. They keep the original BFSS quartic and Yukawa terms and the complete physical form compression. Neither establishes a small operator difference between \(-\beta^{-1}\log\nu_j\) and the physical \(H_{n,m}\) plus the actual conditional boundary logarithm. No relative-entropy triangle inequality is being used. The full charged heat/carrier/output-entropy/overlap expression remains unestimated.

The child gram_projection_variance independently checked (3), its \(2N\) group normalization, all constants in (4)–(10), the nonnegative full-singlet form increment, and absolute summability of the partition-log differences. The parent owns review of the sharper \(L_{N,n}\) and its integration. Constants may depend on fixed positive \(m\), \(I\), and \(\kappa\); no estimate uniform as \(m\downarrow0\) is asserted.

## Fine-resolution audit

The new equations (8)–(18) of [Pinned rank conditional information](pinned-rank-cmi-response18.md#full-rank-resolution-transfer) pass this independent check. This audit uses the original full pinned reference at \(\epsilon=1/N\), and does not depend on the pin-separation theorem.

### One-sided transfer

The frozen exact source identity is
\[
\mathcal K[\sigma]+e_{N,n}[\sigma]
=\Pi_N-\Pi_n-\frac{D(\sigma\Vert\rho)}d.
\]
Apply it first to \(\rho\), then to each actual physical branch, and average. With \(\delta e_{N,n}=\sum_jp_je_{N,n}[\rho_j]-e_{N,n}[\rho]\), this yields exactly
\[
\mathcal K[\rho]
=\sum_jp_j\mathcal K[\rho_j]
+\delta e_{N,n}+\frac{\mathfrak D_0}d.
\]
Both signs in proposed (8) are therefore correct. All branch quantities are finite and summable at every fixed positive resolution by the frozen construction.

The algebraic coefficient in proposed (9) is
\[
\frac1{\gamma d}-\frac1{d_n}
=\frac{N}{n(n-1)(N+1)}-\frac1{(n-1)(n+1)}
=\frac{N-n}{n\,d_n(N+1)}=:a_{N,n}\ge0.
\]
The crucial one-sided inputs are independently valid:
\[
\delta H_{\rm ch}=-I(J:\lambda)\le0,\qquad
\delta S_A,\delta S_D\le b_\epsilon,\qquad
-\delta h=h-\sum_jp_jh_j\le h\le\Lambda(n-1).
\]
The first is the exact actual charge-preservation identity. The second is the actual-Gibbs forgotten-entropy estimate; the third uses only nonnegative von Neumann entropy and the original Cartan occupation bound. It requires neither an upper bound on every conditional Cartan entropy nor a uniform branch occupation estimate. Because \(a_{N,n}\ge0\), substitution preserves the desired upper direction:
\[
\delta e_{N,n}
\le\frac{\Lambda(n-1)}{\gamma d}
+b_\epsilon\left(a_{N,n}+\frac1d\right)
=\frac{\Lambda N}{n(N+1)}
+b_\epsilon\left(a_{N,n}+\frac1d\right).
\]
Thus proposed (10)–(11) pass.

At \(\epsilon=1/N\), the original formula gives
\[
e_\epsilon=\frac{5\langle R^2\rangle_\rho}{2N}
\le\frac52C_R,\qquad b_\epsilon\le\beta e_\epsilon,
\qquad H_J\le45\log N+C_{m,I}.
\]
For every \(N>n\ge2\),
\[
a_{N,n}\le\frac1{n d_n},\qquad d\ge n(n+2),\qquad
\frac{\log N}{N^2-1}\le\frac{\log n}{n^2-1}.
\]
The last function is decreasing for real argument \(>1\): its derivative has the sign of \(1-x^{-2}-2\log x<0\). Hence proposed (12) is uniform even when \(N/n\) is unbounded:
\[
\varepsilon_{\rm fine}
\le\frac{\Lambda}{n}
+C_{m,I}\frac{1+\log n}{n^2}.
\]
No absolute transfer bound has been improved. The direction works precisely because the charge-entropy contribution is favorable and the negative Cartan-entropy change can be bounded by the original Cartan entropy.

### Finite modular expansion

At this same resolution, inserting \(\epsilon=1/N\) in the original recorded-pin bound gives exactly proposed (13):
\[
\mathfrak d
=\mathfrak D_{\rm pin}-D(p\Vert r)
\le45\log\!\left(1+\sqrt{\frac{\pi}{\beta\kappa}}\right)
+\frac52\beta C_R+\frac{225}{2}\beta\kappa.
\]
No additional \(H_J\) belongs in this bound. The bin entropy cancellation in the frozen Gibbs comparison remains valid at this resolution.

For explicit finiteness, put
\[
X_N=\sum_jp_j\operatorname{Tr}\mu_j[-\log\nu_j],
\quad
X_A=\sum_jp_j\operatorname{Tr}\mu_{A,j}[-\log\nu_{A,j}],
\quad
X_B=\sum_jp_j\operatorname{Tr}\mu_{B,j}[-\log\nu_{B,j}].
\]
The logarithms are restricted to the respective supports; finite divergence supplies the support inclusions. Finite actual average entropies and data processing give
\[
X_N=\sum_jp_jS(\mu_j)+\mathfrak d<\infty,\quad
X_A=\sum_jp_jS(\mu_{A,j})+\mathfrak d_A<\infty,\quad
X_B=\sum_jp_jS(\mu_{B,j})+\mathfrak d_B<\infty.
\]
All three are expectations of nonnegative operators.

Using precisely the actual \(s_{j\lambda}\) and pinned \(q_{j\lambda}\) of proposed (14), the direct-sum cross entropy is
\[
X_A
=\sum_{j,\lambda}p_js_{j\lambda}
\left[-\log q_{j\lambda}+\log d_\lambda
+\operatorname{Tr}\sigma_{j\lambda}[-\log\zeta_{j\lambda}]\right].
\]
Every term in the brackets is nonnegative. Tonelli therefore proves separately that the actual average charge cross entropy and the multiplicity cross entropy against \(\zeta_{j\lambda}\) are finite. The actual multiplicity entropy sum is finite from the analogous decomposition of \(S(\mu_{A,j})\). The physical \(\Gamma_\lambda\) cross entropy and the signed energy and \(\log Z_\lambda\) sums are already finite, with finite branch averages, in the frozen source. These facts justify both mismatch functionals in proposed (15) as separate finite scalar expectations, before subtraction. They do not require an operator realization of a difference of unbounded logarithms.

Now define the actual charge divergence
\[
D_{\rm ch}^{\rm pin}:=\sum_jp_jD(s_{j\cdot}\Vert q_{j\cdot}).
\]
The finite corner direct-sum identity gives
\[
\mathfrak d_A
=D_{\rm ch}^{\rm pin}
+\sum_{j,\lambda}p_js_{j\lambda}
D(\sigma_{j\lambda}\Vert\zeta_{j\lambda}).
\]
Consequently
\[
\sum_jp_jR_{{\rm sec},j}-\mathfrak M_{\rm sec}
=\mathfrak d_A-D_{\rm ch}^{\rm pin}
=\sum_{j,\lambda}p_js_{j\lambda}
D(\sigma_{j\lambda}\Vert\zeta_{j\lambda})
\in[0,\mathfrak d].
\]
For the full joint quantity, the exact source formula
\[
R_{{\rm joint},j}
=\beta E_{A,j}+S(\mu_{B,j})-S(\mu_j)-L_j
+\sum_\lambda s_{j\lambda}\log Z_\lambda
\]
and the now finite cross entropies give
\[
\sum_jp_jR_{{\rm joint},j}-\mathfrak M_{\rm joint}
=\mathfrak d-\mathfrak d_B\in[0,\mathfrak d].
\]
Thus both equalities in proposed (16), their signs, and the convex combination in proposed (17) pass for every fixed \(0\le\theta\le1\). The earlier condition \(\theta\le\alpha\) is not needed for this new residual estimate, because \(\mathfrak d=O(1)\) itself. After division by \(d_n=n^2-1\), the allowance is uniformly \(O_{m,I,\kappa}(n^{-2})\).

One may optionally retain the stronger explicit upper allowance
\[
\sum_jp_jR_{\theta,j}-\mathfrak M_\theta
\le\mathfrak d-(1-\theta)D_{\rm ch}^{\rm pin}
-\theta\mathfrak d_B,
\]
which follows from \(\mathfrak d_A\le\mathfrak d\). Its right side is nonnegative by data processing. The stated bound in proposed (17) is already sufficient and preserves \(D(p\Vert r)\).

### Complete comparison and output

Apply the original overlap inequality separately to the physical Gaussian branches, average, and then use the proved one-sided transfer. Before the modular substitution its negative remainder is \(-\sum_jp_jR_{\theta,j}/d_n\). Proposed (17) shows
\[
-\frac{\sum_jp_jR_{\theta,j}}{d_n}
=-\frac{\mathfrak M_\theta}{d_n}
-\frac{\sum_jp_jR_{\theta,j}-\mathfrak M_\theta}{d_n}
\le-\frac{\mathfrak M_\theta}{d_n}.
\]
This proves proposed (18) with the displayed \(\varepsilon_{\rm fine}\), and with no additional positive \(C_{\rm pin}/d_n\) needed in the upper bound. The omitted term is favorable and can be retained exactly.

For the optional optimizing local equivariant unitary, applying the same fixed unitary to each actual branch and its true pinned reference preserves all global, corner, and boundary divergences. It also preserves the actual charge law, conditional boundary state, and entropy terms. The physical rank-\(n\) corner energy changes by \(-\alpha G_j\). Hence both modular mismatches change by \(-\beta\alpha G_j\), and the same residual identities hold for their output versions. In the complete comparison,
\[
\frac{\beta\alpha\sum_jp_jG_j}{d_n}
-\frac{\beta\sum_jp_jG_j}{d}=0,
\]
so pairing \(\mathfrak M_\theta^{\rm out}\) with \(\sum_jp_j(k_j-G_j)\) spends the work exactly once. No full-rank Gibbs variation is applied to the generally charged local output.

The new inequalities control an \(O(1/n)\) one-sided conditioning transfer and an \(O(1/n^2)\) modular residual. They assign no smallness or sign to \(\mathfrak M_\theta\), and do not resolve the complete original pressure comparison or any mass-removal limit.

A further independent child check of proposed (8)–(12) confirmed the pressure signs, exact rank coefficient, one-sided entropy inequalities, and uniform extreme-ratio bound. No corrections were required.
