# Haar corner Gram variance check

The complete [pinned-rank task](pinned-rank-next-task18.md), authoritative [pinned Gibbs construction](../work/gaussian-pinned-gibbs.md), and current [rank response](pinned-rank-response18.md) were read. The parent redirected this assignment to the required sharp Haar estimate; unrelated angular exploration stopped. This independently checks the proposed block-gradient, conjugated-entry fourth moment, Poincaré, and polarization proof. Only this message file is owned.

**Verdict: pass, with a slightly better final constant.** The proposed constant 384 is valid. Balanced polarization using the triangle inequality in \(L^2\), rather than squaring and bounding the cross term separately, gives constant 192 for the full ordered Gram matrix. The resulting actual-state pin-separation cost is \(O(\kappa n)\), uniformly for every \(N>n\ge2\), and hence is \(O(1/n)\) after corner normalization. No independence of matrix entries, Gram-conditioned degrees of freedom, or corner and boundary states is assumed.

## Single matrix

Fix a traceless Hermitian \(N\)-by-\(N\) matrix \(X\), let \(T_2=\operatorname{Tr}X^2\), and set \(Y=UXU^*\) with normalized Haar \(U\in SU(N)\). The conjugation law is the same as for Haar \(U(N)\). Let \(P_n\) be the real orthogonal projection onto the embedded traceless Hermitian rank-\(n\) corner, and put

\[
S_X(U)=\|P_nY\|_{\mathrm F}^2,\qquad
\alpha=\frac{n^2-1}{N^2-1}.
\]

The established Haar first moment of this projection gives

\[
\mathbb E_U S_X=\alpha T_2.
\tag{1}
\]

Write the block decomposition and its traceless corner as

\[
Y=\begin{pmatrix}A&B\\B^*&C\end{pmatrix},
\qquad Z=A-\frac{\operatorname{tr}A}{n}I_n,
\qquad \widetilde Z=\operatorname{diag}(Z,0).
\]

Use the bi-invariant metric in which the tangent \(iH\), for Hermitian traceless \(H\), has squared norm \(\operatorname{Tr}H^2\). The variation \(\delta Y=i[H,Y]\) gives

\[
\delta S_X=2i\operatorname{Tr}[Y,\widetilde Z]H,
\qquad
\nabla S_X=2i[Y,\widetilde Z].
\]

Because \([A,Z]=0\), the diagonal blocks of this commutator vanish. Thus the exact gradient norm is

\[
\boxed{
\|\nabla S_X\|^2
=8\operatorname{tr}(Z^2BB^*)
\le8\|A\|_{\mathrm F}^2\|B\|_{\mathrm F}^2.
}
\tag{2}
\]

The last inequality uses \(\|Z\|_{\mathrm{op}}^2\le\|Z\|_{\mathrm F}^2\le\|A\|_{\mathrm F}^2\). No factor from an ordered off-diagonal block is missing: the factor 8 includes both conjugate blocks of the commutator.

## Entry fourth moment

For a diagonal entry \(Y_{ii}=u^*Xu\), the fourth moment of a uniform unit vector in \(\mathbb C^N\), or direct expansion of its uniform-simplex squared coordinates, gives

\[
\mathbb E|Y_{ii}|^4
=\frac{3T_2^2+6\operatorname{Tr}X^4}
{N(N+1)(N+2)(N+3)}
\le\frac{9T_2^2}{N^4}.
\tag{3}
\]

For an explicit normalization check, the squared coordinate vector \((|u_1|^2,\ldots,|u_N|^2)\) is uniform on the simplex and has monomial moments
\(\mathbb E\prod_i|u_i|^{2a_i}=(N-1)!\prod_i a_i!/(N-1+\sum_i a_i)!\).
Expanding \((\sum_i\lambda_i|u_i|^2)^4\), with \(\sum_i\lambda_i=0\), gives (3). The estimate uses \(\operatorname{Tr}X^4\le T_2^2\).

For an off-diagonal entry, condition on the first Haar column \(u\); the second column \(v\) is uniform on the complex unit sphere in \(u^\perp\). With \(w=(I-uu^*)Xu\),

\[
\mathbb E_v|u^*Xv|^4
=\frac{2\|w\|^4}{N(N-1)}
\le\frac{2(u^*X^2u)^2}{N(N-1)}.
\]

The second uniform-vector moment is
\(\mathbb E_u(u^*X^2u)^2=[T_2^2+\operatorname{Tr}X^4]/[N(N+1)]\).
Consequently, for \(i\ne j\),

\[
\mathbb E|Y_{ij}|^4
\le\frac{4T_2^2}{N^2(N^2-1)}
\le\frac{9T_2^2}{N^4},\qquad N\ge2.
\tag{4}
\]

The conditioning calculation may be done under Haar \(U(N)\), since its conjugation distribution agrees with the required Haar \(SU(N)\) distribution. This avoids any issue from the determinant constraint on a final column.

The single constant 9 therefore controls every entry. Cauchy–Schwarz gives, without independence,

\[
\mathbb E|Y_{ab}|^2|Y_{cd}|^2
\le\frac{9T_2^2}{N^4}.
\]

There are \(n^2\) ordered entries in \(A\) and \(n(N-n)\) in \(B\). Averaging (2) proves

\[
\mathbb E\|\nabla S_X\|^2
\le\frac{72n^3(N-n)}{N^4}T_2^2.
\tag{5}
\]

## Haar Poincaré normalization

The constant \(2/N\) is valid for the metric used in (2). One direct normalization check uses a traceless Hermitian orthonormal basis \(t^a\), with \(\operatorname{Tr}(t^at^b)=\delta_{ab}\). Completeness gives

\[
\sum_a\|[H,t^a]\|_{\mathrm F}^2=2N\operatorname{Tr}H^2.
\]

For the associated bi-invariant metric, the Ricci quadratic form is one quarter of this sum, hence \(\mathrm{Ric}=(N/2)g\). The integrated Bochner identity for a nonconstant Laplace eigenfunction then gives its eigenvalue at least \(N/2\). Expanding a smooth mean-zero function spectrally yields

\[
\operatorname{Var}_{U}(f)\le\frac2N\mathbb E_U\|\nabla f\|^2.
\tag{6}
\]

This is a deliberately nonoptimal Poincaré constant; its normalization is sufficient here. All functions in this argument are smooth on the compact connected group.

Combining (5)–(6) gives

\[
\operatorname{Var}_U(S_X)
\le\frac{144n^3(N-n)}{N^5}T_2^2
\le192\,\alpha(1-\alpha)\frac n{N^2}T_2^2.
\tag{7}
\]

For the second inequality, cancel the positive \(N-n\) and use

\[
\frac{\frac{144n^3(N-n)}{N^5}}
{192\alpha(1-\alpha)n/N^2}
=\frac34\frac{n^2}{n^2-1}
\frac{(N^2-1)^2}{N^3(N+n)}\le1.
\]

Here \(n\ge2\) gives \(n^2/(n^2-1)\le4/3\), and the remaining ratio is less than 1. This verifies every allowed rank, including \(n=2\) and \(N-n=1\).

## Balanced polarization

Define the centered symmetric bilinear form

\[
B_U(X,Y)=\langle P_n\operatorname{Ad}_UX,
P_n\operatorname{Ad}_UY\rangle-\alpha\langle X,Y\rangle,
\qquad K=192\alpha(1-\alpha)\frac n{N^2}.
\]

Equation (7) is \(\|B_U(Z,Z)\|_{L^2(U)}\le\sqrt K\|Z\|^2\). For nonzero \(X,Y\), choose \(a=\sqrt{\|Y\|/\|X\|}\). Polarization and the triangle inequality in \(L^2\) give

\[
\begin{aligned}
\|B_U(X,Y)\|_{L^2}
&\le\frac{\sqrt K}{4}
\left(\|aX+a^{-1}Y\|^2+\|aX-a^{-1}Y\|^2\right)\\
&=\sqrt K\|X\|\|Y\|.
\end{aligned}
\tag{8}
\]

If either matrix is zero the claim is immediate. Thus no extra factor 2 is necessary. The parent's factor-2 estimate, and hence its proposed constant 384, remains correct but weaker.

For nine matrices, with the full-rank normalization \(Q_{IJ}=\langle X_I,X_J\rangle/N\) and \((Q_A(U))_{IJ}=\langle P_n\operatorname{Ad}_UX_I,P_n\operatorname{Ad}_UX_J\rangle/N\), sum (8) over all ordered entries. It proves the desired configurationwise estimate

\[
\boxed{
\mathbb E_U\|Q_A(U)-\alpha Q\|_{\mathrm F}^2
\le192\,\alpha(1-\alpha)\frac n{N^2}
(\operatorname{tr}Q)^2.
}
\tag{9}
\]

The ordered Frobenius sum introduces no factor 9 or 81: exactly
\(N^{-2}\sum_{I,J}\|X_I\|^2\|X_J\|^2=(\operatorname{tr}Q)^2\).
The independent polarization subcheck also obtained constant 192.

## Actual pin separation

Let \(\sigma\) be any fully gauge-invariant input with finite \(\langle(\operatorname{tr}Q)^2\rangle_\sigma\). Its position probability measure is gauge invariant, even with all physical fermions and their correlations retained. Averaging (9) against that measure is therefore legitimate and gives

\[
\langle\|Q_A-\alpha Q\|^2\rangle_\sigma
\le192\alpha(1-\alpha)\frac n{N^2}
\langle(\operatorname{tr}Q)^2\rangle_\sigma.
\tag{10}
\]

No claim about an entrywise positive fermionic heat kernel is needed: the position measure of a positive density matrix is a positive measure. The result applies separately to actual Gaussian branches and to genuine full pinned Gibbs states whenever their displayed moment is finite. It does not assert an unproved common bound on the pinned Gibbs moments under the actual label law.

For the separated pins in the rank response, the exact deterministic square completion is

\[
\Delta U_j:=U_{A,j}+U_{B,j}-U_j
=\frac{\kappa N^2}{\alpha(1-\alpha)}
\|Q_A-\alpha Q\|^2\ge0.
\tag{11}
\]

It follows for every original actual Gaussian branch that

\[
\langle\Delta U_j\rangle_j
\le192\kappa n\langle(\operatorname{tr}Q)^2\rangle_j.
\]

Multiplication preservation of the complete instrument, with its actual label law, therefore gives the quantitative actual-state bound

\[
\boxed{
\sum_jp_j\langle\Delta U_j\rangle_j
\le192\kappa n\langle(\operatorname{tr}Q)^2\rangle_\rho
\le192\kappa C_Q n.
}
\tag{12}
\]

The final constant uses the already established fixed-mass actual fourth-radius bound. It is uniform in every \(N>n\). After division by \(n^2\), the extra allowance is at most \(192\kappa C_Q/n\), so the extreme-rank issue motivating the sharper estimate is resolved for this pin-separation step.

The same centering calculation also gives a direct bound for the corner pin alone:

\[
\sum_jp_j\langle U_{A,j}\rangle_j
\le\alpha\overline U+192\kappa(1-\alpha)n C_Q.
\tag{13}
\]

At \(\epsilon=1/n\), the pinned construction supplies \(\overline U\le225\kappa N^2/(2n^2)\). Since \(\alpha N^2\le n^2\), (13) implies

\[
\frac1{n^2}\sum_jp_j\langle U_{A,j}\rangle_j
\le\frac{225\kappa}{2n^2}
+\frac{192\kappa(1-\alpha)C_Q}{n}.
\tag{14}
\]

The natural corner dilation yields exactly the true rank-\(n\) Gram pin stated in the rank response,

\[
U_{A,j}=\kappa n^2\frac{x^2}{\alpha}
\left\|Q_n-\frac{\alpha}{x^2}C_j\right\|^2,
\qquad
\frac{x^2}{\alpha}=\frac{1-N^{-2}}{1-n^{-2}},
\qquad x=n/N.
\tag{15}
\]

The coefficient ratio lies between 1 and \(4/3\). No arbitrary change of normalization has been made.

## Reference change and boundary

Restrict the positive form \(H+U_{A,j}+U_{B,j}\) to the original physical singlet space, as explicitly required in the rank response. The resulting Gibbs reference \(\Gamma_j^{\rm sep}\) is well defined: the common invariant compact core is dense, the positive polynomial form sum is closed on its natural intersection, and \(\Delta U_j\ge0\) gives \(0<Z_j^{\rm sep}\le Z_j^{\rm pin}<\infty\) by min–max.

For the actual branch, finite separate pinned energies and finite entropy give the exact identity

\[
D(\rho_j\Vert\Gamma_j^{\rm sep})
=D(\rho_j\Vert\Gamma_j^{\rm pin})
+\beta\langle\Delta U_j\rangle_j
+\log\frac{Z_j^{\rm sep}}{Z_j^{\rm pin}}.
\]

The logarithmic term is nonpositive. Its absolute average is finite using the branch Gibbs lower bound, finite mean separated energy from (12), and the already finite mean branch entropy. Countable summation therefore proves the actual reference-change bound

\[
\boxed{
\sum_jp_jD(\rho_j\Vert\Gamma_j^{\rm sep})
\le\mathfrak D_{\rm pin}-D(p\Vert r)
+192\beta\kappa C_Q n.
}
\tag{16}
\]

The classical label divergence remains explicitly subtracted, with the original pinned law \(r\). It is not silently discarded or replaced by a new separated label law. Together with the pinned theorem this is a finite actual-model estimate, not just a relative-entropy identity.

This resolves the requested Haar estimate and the extra cost caused specifically by splitting the Gram pin. It does not factor the separated reference. The separated multiplication pin is not fully gauge invariant as an ambient operator; its physical form restriction retains the original Gauss constraint. The original interacting Hamiltonian still couples corner and boundary, and its true marginal is not identified with an isolated lower-rank Gibbs state. The remaining Hamiltonian-of-mean-force and charged comparison problem is unchanged beyond the explicit pin-separation allowance proved here.

## Assembled source check

The complete newly assembled [sharp corner Gram variance response](pinned-angular-response18.md), equations (1)–(14) and all intervening paragraphs, was subsequently read. It passes with its stated constant 384; the smaller constant 192 above is an optional improvement, not a correction needed for validity.

| Source equation | Independent check | Result |
| --- | --- | --- |
| (1)–(2) | Traceless corner, metric, commutator gradient, both off-diagonal blocks | Pass |
| (3)–(5) | Diagonal and off-diagonal entry fourth moments, block-entry counts, Cauchy–Schwarz | Pass |
| (6)–(7) | Ricci normalization and all-rank conversion | Pass |
| (8)–(9) | Balanced polarization with the source's conservative factor 2; ordered 81-entry sum and 45-coordinate Frobenius convention | Pass |
| (10)–(11) | Raw centers and exact positive pin-separation identity | Pass |
| (12)–(13) | Actual gauge-invariant branch averaging, zero cross term, multiplication preservation, and natural corner scale | Pass |
| (14) | Restricted physical form, finite branch Gibbs identity, monotonic partition function, and countable relative-entropy comparison | Pass |

The source's final warning is necessary and correct. Although the additional separation cost is \(O(n)\), the original recorded pinning divergence is only known to be \(O(N^2/n^2)\). Dividing that original term by \(n^2\) gives \(O(N^2/n^4)\), which does not vanish uniformly over extreme rank ratios. Neither the improved Haar constant nor data processing removes this distinction.

## Third projection moment check

The alternate proposed proof in the updated rank response also passes independently. This is a separate algebraic check, not an input needed by the shorter entry proof above. For its coefficients \(a_e,a_t,a_c\), the three permutation contractions are exactly

\[
\begin{aligned}
N^3a_e+3N^2a_t+2Na_c&=n^3,\\
N^2a_e+(N^3+2N)a_t+2N^2a_c&=n^2,\\
Na_e+3N^2a_t+(N^3+N)a_c&=n.
\end{aligned}
\]

Substitution of the displayed rational coefficients satisfies these identities; the system is invertible for \(N\ge3\). This proves the claimed central permutation expansion. The denominators and the specializations at projection ranks 1 and \(N\) agree.

The trace word \(\operatorname{Tr}(PXPXPX^2)\) contracts the third moment against a three-cycle. Tracelessness leaves one identity contribution \(\operatorname{Tr}X^4\), one transposition contribution \((\operatorname{Tr}X^2)^2\), and one three-cycle contribution \(\operatorname{Tr}X^4\). For the separate product \((\operatorname{Tr}PX)^2\operatorname{Tr}(PX^2)\), it instead leaves one transposition and both three-cycles. This reproduces both trace contractions in the rank response, including the \(n^{-2}\) from the centered scalar \(a\).

For \(D=N(N^2-1)(N^2-4)\), one has \(D\ge40N^5/81\) at \(N\ge3\). Dropping the indicated negative terms gives
\(a_e\le9x^3/4\), \(0\le a_t\le81x^3/80\), and \(|a_c|\le81x^3/160\), exactly as stated. The two positive-matrix comparisons in the source imply the coefficient bound

\[
2\left(\frac94+\frac{81}{160}+\frac{81}{80}\right)
+\frac12\left(\frac{81}{80}+2\frac{81}{160}\right)
=8.55<10.
\]

The complementary-rank estimate also passes: \(\|A\|_{\mathrm{op}}\le2\|X\|_{\mathrm{op}}\) and the stated second-projection moment give gradient constant \(32N^2/(N^2-1)\le36\). The two rank ranges therefore give the proposed common gradient constant 160 and Poincaré constant 320.

Finally, the unbalanced polarization expression in that proof is correct. Its ordered flavor sum is

\[
\frac92\sum_I|X_I|^4+\frac12R^4
+\sum_{I,J}\langle X_I,X_J\rangle^2\le6R^4,
\]

so the looser displayed bound \(10R^4\) is valid. The last conversion costs at most \(4/3\); hence \(320\cdot10\cdot4/3<5000\) confirms the proposed final constant and both rank powers. The shorter proof (1)–(9) above avoids these third-order contractions entirely while retaining the same uniform conclusion.
