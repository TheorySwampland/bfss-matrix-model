# Gibbs corner entropy gap review

This is an independent audit of the complete [Gibbs corner entropy gap](gibbs-corner-entropy-gap.md), equations (1)–(28), on 2026-10-02. The complete [entry](../ENTRY.md), prescribed [problem](../input/problem.md), current [degree weighted comparison](degree-weighted-rank-comparison.md), and [conditional rank recovery](conditional-rank-recovery.md) were read during this continuation. No physical trace, Hamiltonian coefficient, mass, temperature, or fermion content is changed.

**Verdict: all twenty-eight equations pass.** The seven-term decomposition, chain expressions, occupation reference, coherent charge cut, Casimir coefficient, optimized partition bound, and reduced pressure identity were independently derived. A separate reviewer read the first twenty-three equations in full and independently checked the charge bookkeeping, the partition estimate, all constants in the uniform-rank bound, and the five-gap estimate subsequently displayed as (25). The explicit allowance \(\varepsilon_{N,n}/d\) is uniformly small; the full slack \(R_{N,n}/d\) has no such bound in this argument.

## Equation audit

| Source equation | Check |
| --- | --- |
| (1) | The domain implies \(N\ge3\); the coverage and dimension ratios have the correct distinct definitions. |
| (2) | Enlarging \(A_Q\) makes the reference thermal state faithful and leaves the occupation bound valid. |
| (3) | The slack includes both the dimension-weighted corner entropy and the complete explicit allowance. |
| (4) | Both exact-cover gaps, the Cartan conditional mutual information, and the trace-mode mutual information are finite and nonnegative. |
| (5) | Chain rule gives the displayed sum of conditional mutual information with coverage exactly \(\gamma\). |
| (6) | The diagonal chain has coverage \(x\), and its full extended entropy is \(S(D)\) because the auxiliary factor is pure. |
| (7) | Elimination of the Cartan entropy gives all seven summands with the displayed signs and coefficients. |
| (8) | Both rational coefficient identities hold and are positive for \(N>n\). |
| (9) | These retain equality at the two stages of the entropy proof. |
| (10) | Substitution of the second identity in (9) into the first gives the displayed equality. |
| (11) | The oscillator partition factor is \((1+u_*)^{9b}\), with the full fermion dimension \(2^{8b}\). |
| (12) | Expansion of \(-\log\Omega_b\) gives the positive sign on the unused occupation allowance. |
| (13) | Charge pinching preserves both cut marginals and yields pure invariant carriers with conditional multiplicity states. |
| (14) | The carrier entropy has coefficient two; multiplicity mutual information is averaged with the actual charge probabilities. |
| (15) | The cut mutual information includes the charge coherence with a positive sign, and \(0\le C_{\rm ch}\le H(p)\). |
| (16) | Both expressions follow exactly from \(S_N=S_A+S_B-I(A:B)\); the charged entropy remains signed. |
| (17) | The exact Haar coefficient uses full singlet support and has the same normalization as the established corner Casimir identity. |
| (18) | The rational factor has maximum \(81/40\), giving \(81/20\) after multiplication by the coefficient two. |
| (19) | The prescribed adjoint Casimir is \(2n\); the linear Dynkin-label lower bound has no missing factor of two. |
| (20) | At most two Dynkin labels have each folded index, and the Euler partition bound gives \(2\pi^2/(3sn)\). |
| (21) | Optimization gives \(2\pi\sqrt{2\overline C_2/(3n)}\); the zero-Casimir case is handled separately. |
| (22) | Substitution gives exactly the constant \(27/10\) inside the square root. |
| (23) | The estimate \(d_n\ge3n^2/4\) gives \(18/5\); the bound is uniform over every larger rank. |
| (24) | The difference is exactly \(H(p)+C_{\rm ch}\), bounded by twice the label entropy. |
| (25) | Combining the three diagonal and trace terms gives the uniform bound \(2\Lambda/n\) for all five non-off-diagonal terms. |
| (26) | The sector Gibbs reference and its averaged relative entropy use the actual dilated multiplicity states; finiteness follows before summation. |
| (27) | Both the sector relative entropy and the leading overlap gap occur with negative signs, leaving exactly the stated error. |
| (28) | Nonnegativity and the uniform label, allowance, and five-gap bounds give the two different endpoint constants. |

## Finite entropy and exact cover

For any real color subspace, adjoint isotropy controls its total bosonic occupation by its color dimension. The thermal maximum-entropy estimate and the finite fermion dimension therefore control all original entropies in the source. Appending a pure mass-\(N\), frequency-one oscillator vacuum and a fermion vacuum leaves the original entropy unchanged. Orthogonal color rotation gives finite occupation for the enlarged diagonal subsystems as well. Thus every conditional entropy and mutual information in source (4)–(10) is a finite difference of finite entropies.

The proof treats physical CAR restrictions correctly. For each separate use of strong subadditivity, the three disjoint regions can be ordered so that all four relevant regions are intervals. Evenness makes odd local expectations vanish, while prefix parity factors cancel on even operators in an interval. The required physical CAR restrictions then agree with tensor restrictions in that particular ordering. Bosonic factors can be attached to the same regions. This does not identify all noncontiguous CAR restrictions in one fixed ordering.

In the off-diagonal chain, the difference between conditioning on \(D,E_{<i}\cap E_S\) and on \(D,E_{<i}\) is precisely

\[
I(i:E_{<i}\setminus E_S\mid D,E_{<i}\cap E_S).
\]

Every real off-diagonal factor lies in the same fraction \(\gamma\) of principal corners. Averaging the second chain sums consequently gives \(\gamma S(E\mid D)\) exactly, including when individual conditional entropies are negative. The diagonal chain is the same argument with coverage \(x\) and no initial conditioning. Its total entropy equals \(S(D)\), because the auxiliary identity factor was pure. This proves source (5)–(6), including their empty-region conventions.

## Seven-term equality

Write \(h=S(D_S)\), \(\tau=S(t_S)\), and \(S_D=S(D)\). Permutation invariance makes the first two independent of the chosen principal subset. Retaining equality gives

\[
S_A-h=\gamma(S_N-S_D)+J_E+J_C,
\qquad
J_D=h+\tau-J_M-xS_D.
\]

These equations imply

\[
\gamma^{-1}S_A-S_N
=\gamma^{-1}(J_E+J_C)
+x^{-1}(J_D+J_M)
+(\gamma^{-1}-x^{-1})h
-x^{-1}\tau.
\]

Using

\[
\varepsilon_{N,n}
=\Lambda\left[x^{-1}
+(\gamma^{-1}-\alpha^{-1})d_n\right]
\]

then gives source (7). The last summand appears with \(\Lambda d_n-S_A\), not its negative. All seven summands are nonnegative: the four information gaps are nonnegative, both rational coefficient differences are positive, and the remaining entropy bounds are \(h\ge0\), \(\tau\le\Lambda\), and \(S_A\le\Lambda d_n\).

The five terms other than \(\gamma^{-1}(J_E+J_C)\) are uniformly small after pressure normalization. Indeed,

\[
x^{-1}(J_D+J_M+\Lambda-\tau)
=x^{-1}(h+\Lambda-xS_D)
\le\Lambda N,
\]

while the Cartan term is at most \(\Lambda Nk/n\), and the final occupation term is at most \(\Lambda(N-1)k/n\). Consequently

\[
0\le
\frac{R_{N,n}}d-\frac{J_E+J_C}{\gamma d}
\le
\frac{\Lambda[N+(2N-1)k/n]}{N^2-1}
\le\frac{2\Lambda}{n}.
\]

The final rational inequality follows from

\[
2(N^2-1)-[nN+(2N-1)k]
=N(n+1)-n-2>0.
\]

Thus the two off-diagonal information terms retain the possible leading normalized slack. This reduction does not compare them with the carrier entropy and does not make \(R_{N,n}/d\) uniformly small.

## Occupation reference

The bosonic thermal parameter obeys \(e^{-\kappa}=u_* /(1+u_*)\). The logarithm of the full reference density is therefore \(-\kappa Q_b-\log\mathcal Z_b\), including the maximally mixed fermion factor. Since

\[
\Lambda b
=9b\kappa u_*+\log\mathcal Z_b,
\]

expanding relative entropy proves source (12). The reference is faithful because \(u_*>0\), and finite entropy and occupation make the relative entropy finite.

For the corner, isotropy gives \(\langle Q_A\rangle\le4A_Qd_n/3=9d_nu_*\). For the auxiliary trace mode, the vacuum extension gives

\[
\langle Q_{t_S}\rangle
=(1-x)\frac{\langle Q_N\rangle}{d}
\le9u_*.
\]

The unused occupation allowances in both applications are nonnegative. No change to the physical Hamiltonian or state is made by introducing this reference density.

## Coherent singlet cut

Under the embedded subgroup, each allowed carrier pair has one normalized singlet. The full \(SU(N)\)-singlet subspace is contained in this subgroup-singlet space, but a density supported there can have coherences between different corner charges. The corresponding boundary representation spaces are orthogonal, so charge pinching removes no term from either cut marginal.

Put \(\ell=\sum_\lambda p_\lambda\log d_\lambda\), \(s_A=\sum_\lambda p_\lambda S(\eta_{A,\lambda})\), and similarly for \(s_B\) and \(s_{AB}\). The exact finite entropy formulas are

\[
S_A=H(p)+\ell+s_A,\qquad
S_B=H(p)+\ell+s_B,\qquad
S_N=H(p)+s_{AB}-C_{\rm ch}.
\]

Subtracting gives

\[
I(A:B)
=H(p)+2\ell+C_{\rm ch}+s_A+s_B-s_{AB}
=\chi_A+C_{\rm ch}+I_{\rm mult}.
\]

In particular, the coherence term cannot be deleted from source (15). Charge pinching is a conditional expectation, so its entropy increase is its nonnegative relative entropy. A coherent record of the charge has marginal entropy \(H(p)\); subadditivity bounds the increase of the system entropy by this amount. Finite charge approximations and \(H(p)<\infty\) justify the countable statement. The conditional multiplicity entropies are integrable by the marginal entropy formulas, and \(s_{AB}\le s_A+s_B\), so this calculation subtracts no infinite quantities.

The pinched density need not remain supported on the full \(SU(N)\)-singlet space. The source correctly avoids applying the full-singlet Gibbs variational principle to it. Source (16) follows from the exact cut identity, with no assumption that \(S_A-\chi_A\) is nonnegative.

## Uniform charge estimate

The established full-singlet Casimir identity is

\[
\overline C_2
=\frac{2nd_nk}{Nd(N^2-4)}
\langle C_{\rm so}\rangle.
\]

The actual Gibbs bound \(\langle C_{\rm so}\rangle\le C_0N^4\) comes from the reviewed oscillator second moment, with \(C_0\) independent of the ranks. Hence

\[
\overline C_2
\le2C_0nd_n\frac{k}{N}
\frac{N^4}{(N^2-1)(N^2-4)}.
\]

For \(N\ge3\), the last factor is \([(1-N^{-2})(1-4N^{-2})]^{-1}\), which decreases with \(N\) and equals \(81/40\) at \(N=3\). This proves source (18) without any lower bound on \(n/N\).

For \(\lambda=\sum_i a_i\omega_i\), the normalization \(C_2(\lambda)=\langle\lambda,\lambda+2\varrho\rangle\) gives the adjoint value \(2n\). Also \(2\langle\omega_i,\varrho\rangle=i(n-i)\). Dropping the nonnegative norm term therefore gives source (19). At most two Dynkin coordinates have any fixed value of \(\min(i,n-i)\), so

\[
\sum_\lambda e^{-sC_2(\lambda)}
\le\prod_{j\ge1}(1-e^{-snj/2})^{-2}.
\]

This sum includes every dominant highest weight, and therefore bounds the actual charge support as well. Expanding the logarithm gives

\[
\sum_{j\ge1}-\log(1-e^{-aj})
=\sum_{\ell\ge1}\frac{1}{\ell(e^{a\ell}-1)}
\le\frac{\pi^2}{6a}.
\]

With \(a=sn/2\), the two folded sequences give \(2\pi^2/(3sn)\). Classical relative entropy to the normalized Casimir weight now gives

\[
H(p)\le s\overline C_2+\frac{2\pi^2}{3sn}.
\]

For \(\overline C_2>0\), its minimizer is \(s=\pi\sqrt{2/(3n\overline C_2)}\), yielding source (21). If the mean Casimir vanishes, only the trivial representation has positive weight, and its entropy is zero.

Substituting source (18) gives

\[
H(p),C_{\rm ch}
\le2\pi\sqrt{\frac{27}{10}C_0d_n\frac{k}{N}}.
\]

Finally \(d_n\ge3n^2/4\) gives the stronger intermediate bound

\[
\frac{H(p)}{d_n},\frac{C_{\rm ch}}{d_n}
\le\frac{2\pi}{n}
\sqrt{\frac{18}{5}C_0}\sqrt{\frac{k}{N}}.
\]

Dropping the last square root proves source (23), uniformly over all \(N>n\). At \(N=n\), full singlet support gives the trivial corner charge and zero coherence directly; no singular rank-two Haar expression is used.

The exact cut identity now gives \(I(A:B)-2\ell-I_{\rm mult}=H(p)+C_{\rm ch}\). This is nonnegative and at most \(2H(p)\), proving both the equality and the constant \(4\pi\) in source (24). The estimate removes the label and coherence terms at leading normalized order, while retaining the carrier and multiplicity information.

## Reduced pressure identity

Let \(\widehat E_A\) be the finite dilated corner energy. The finite sector Gibbs identities, summed against the actual charges, give

\[
S_A-\chi_A-\beta\widehat E_A
=\log Z^s_{n,m}+\sum_\lambda p_\lambda a_\lambda
-R_{\rm sec}.
\]

Finiteness is justified by the countable argument already checked in the degree weighted source: the common sector lower bound makes the conditional energies absolutely integrable, the marginal entropy controls the conditional entropies and carrier logarithms, and sector variationality together with the finite ambient heat trace controls both parts of the sector partition logarithms. Thus \(R_{\rm sec}\) is finite and nonnegative before using the identity.

Using \(S_N=\alpha^{-1}S_A+\varepsilon_{N,n}-R_{N,n}\), the actual Gibbs equality, and the exact energy comparison gives

\[
\Pi_N-\Pi_n
=\frac{\sum_\lambda p_\lambda a_\lambda+H(p)+2\ell-R_{\rm sec}}{d_n}
+\frac{\beta(1-x)}d\langle\mathcal D_{N,x}\rangle
+\frac{\varepsilon_{N,n}}d-\frac{R_{N,n}}d.
\]

Separating \(J/(\gamma d)\), where \(J=J_E+J_C\), gives precisely \(\mathcal K_{N,n}+e_{N,n}\) in source (27). The sector relative entropy and the leading overlap gap are both subtracted. The physical quartic and Yukawa defect retains its complete coefficient, and the charged partition function retains its representation-dimension denominator.

Write \(\delta_{N,n}=R_{N,n}/d-J/(\gamma d)\). Source (25) gives \(0\le\delta_{N,n}\le2\Lambda/n\). Since

\[
e_{N,n}
=\frac{H(p)}{d_n}
+\frac{\varepsilon_{N,n}}d
-\delta_{N,n},
\]

the bounds \(0\le H(p)/d_n\le K_{\rm label}/n\) and \(0\le\varepsilon_{N,n}/d\le\Lambda/n\) give source (28). The charge coherence has not been set to zero in this calculation: the exact overlap expression for \(R_{N,n}\) was retained, rather than replacing it by a charge-diagonal cut expression.

The stated global criterion follows from the upper bound on \(e_{N,n}\). Setting \(\mathcal K_{n,n}=e_{n,n}=0\) handles the identity case without extending the nontrivial-rank formulas. If \(\sup_{N\ge n}(\mathcal K_{N,n})_+\to0\), the upper tail of the bounded pressure sequence is at most \(\Pi_n+o(1)\). Choosing \(n\) along a subsequence attaining its lower limit proves full-sequence convergence. Conversely, convergence and the uniform bound \(|e_{N,n}|=O(1/n)\) imply the same vanishing positive-part criterion; merely writing this identity does not establish its hypothesis. The prescribed pressure \(p_N=\log Z^s_{N,m}/N^2\) differs from \(\Pi_N\) by \(O(N^{-2})\), uniformly \(O(n^{-2})\) for \(N\ge n\), so it has the same convergence conclusion.

## Scope

The explicit allowance \(\varepsilon_{N,n}/d\), the five non-off-diagonal terms identified above, and the actual charge-label and charge-coherence entropies after division by \(d_n\) are uniformly \(O_{m,I}(1/n)\). The remaining term \(2\sum_\lambda p_\lambda\log d_\lambda\) is not bounded by the label estimate. Nor does the source establish a lower bound on the overlap gaps sufficient to cancel the scaled carrier entropy. These identities retain the missing terms rather than proving their cancellation in the actual Gibbs pressure.

No pressure limit, mass-removal limit, or low-temperature coefficient follows from this audit. No existing research source was edited.
