# Quartic corner variance review

This independent check establishes the finite-rank Haar Poincaré constant, the exact projector gradient of the complete corner potential, and its mean normalization. It also records a direct check of the first-order deleted-projector expansion. The [entry](../ENTRY.md), [problem](../input/problem.md), [task](../msg/quartic-corner-variance-task18.md), and [corner coupling flow](corner-coupling-flow.md) were read. No assertion here converts an invariant-state estimate into an original-Gibbs estimate.

This canonical review preserves every mathematical block from the frozen [Poincaré calculation and full review](../msg/quartic-corner-poincare-check18.md). The original [source derivation](../msg/quartic-corner-variance-derivation18.md) is retained as provenance. The canonical pair receives a separate [complete preservation and link check](../msg/quartic-corner-canonical-check18.md).

## Metric and gap

Fix \(N>n\ge2\), put \(k=N-n\), and let \(P=UP_0U^*\) be Haar distributed on the rank-\(n\) complex Grassmannian. On the anti-Hermitian Lie algebra use

\[
\langle K,L\rangle=-\operatorname{Tr}(KL).
\tag{1}
\]

The quotient metric uses the off-diagonal tangent generator. Thus, in the decomposition \(\mathbb C^N=P\mathbb C^N\oplus(1-P)\mathbb C^N\), the generator

\[
K_Z=\begin{pmatrix}0&-Z^*\\Z&0\end{pmatrix},
\qquad \|K_Z\|^2=2\|Z\|_{\rm HS}^2,
\tag{2}
\]

has tangent vector \(\dot P=[K_Z,P]\). In this metric the Grassmannian spectral gap is exactly \(2N\), and therefore

\[
\operatorname{Var}_P f\le\frac1{2N}\mathbb E_P\|\nabla f\|^2.
\tag{3}
\]

Here is a normalization proof. Pull a Grassmannian function back to \(SU(N)\). Its lift is invariant under the center, so every nontrivial irreducible component has a dominant highest weight in the root lattice. Represent that weight by integers \(\lambda_1\ge\cdots\ge\lambda_N\) with \(\sum_i\lambda_i=0\). For the trace metric (1) its Casimir is

\[
c(\lambda)=\sum_{i=1}^N\lambda_i^2+
\sum_{i=1}^N(N+1-2i)\lambda_i
=\sum_i\lambda_i^2+2\sum_{j=1}^{N-1}s_j,
\qquad s_j=\sum_{i\le j}\lambda_i.
\tag{4}
\]

The first expression follows by evaluating the diagonal squares and the upper–lower generator pairs on a highest-weight vector: each pair \(i<j\) contributes \(\lambda_i-\lambda_j\). Every \(s_j\) is a positive integer for a nonzero dominant root-lattice weight. Indeed, ordered entries with zero total sum have nonnegative prefix sums; a zero proper prefix would force both pieces, and hence all entries, to vanish. Also \(\sum_i\lambda_i^2\ge2\). Thus \(c(\lambda)\ge2+2(N-1)=2N\). Peter–Weyl decomposition gives (3). The quotient gradient agrees with the group gradient because the derivatives in the stabilizer direction vanish.

The adjoint weight \(\lambda=(1,0,\ldots,0,-1)\) attains \(2N\); the nonconstant Grassmannian function \(f_H(P)=\operatorname{Tr}(HP)\), for traceless Hermitian \(H\ne0\), is in this representation. Its eigenvalue can also be checked directly from

\[
\sum_{a=1}^{N^2-1}[t^a,[t^a,H]]=2NH,
\qquad \operatorname{Tr}(t^at^b)=\delta_{ab}.
\tag{5}
\]

This proves both the lower bound and sharpness, including the factor of two in (3).

## Projector derivative

Write the fixed Hermitian matrices in blocks,

\[
X_I=\begin{pmatrix}A_I&B_I\\B_I^*&D_I\end{pmatrix},
\qquad
f(P)=\frac N4\sum_{I,J}\|[A_I,A_J]\|_{\rm HS}^2.
\tag{6}
\]

Subtracting the scalar trace from \(A_I\) leaves \(f\) and the force below unchanged. Define

\[
F_I(P)=N\sum_J[A_J,[A_J,A_I]],
\qquad
L(P)=\sum_I F_I(P)B_I.
\tag{7}
\]

Under \(P(t)=e^{tK_Z}Pe^{-tK_Z}\), transport the corner back to the fixed space using \(e^{-tK_Z}X_Ie^{tK_Z}\). Its corner derivative is

\[
\dot A_I=B_IZ+Z^*B_I^*,
\qquad
df[K_Z]=\sum_I\operatorname{Tr}(F_I\dot A_I)
=2\operatorname{Re}\operatorname{Tr}(LZ).
\tag{8}
\]

The sign in (7) follows by differentiating the ordered commutator sum in (6); it agrees with the positive quartic gradient. Combining (2) and (8) gives the exact identities and bound

\[
\boxed{\quad
\|\nabla f(P)\|^2=2\|L(P)\|_{\rm HS}^2,
\qquad
\operatorname{Var}_P f\le\frac1N\mathbb E_P
\left\|\sum_I F_I(P)B_I\right\|_{\rm HS}^2.
\quad}
\tag{9}
\]

No extra vertical derivative contributes. Explicitly, gauge invariance gives \(\sum_I[A_I,F_I]=0\), also obtained by pairing the \(I,J\) terms and applying Jacobi. Consequently the full group derivative matrix \(\sum_I[F_I\oplus0,X_I]\) has blocks \(\left(\begin{smallmatrix}0&L\\-L^*&0\end{smallmatrix}\right)\), whose squared Hilbert–Schmidt norm is precisely \(2\|L\|^2\).

For a coarse pointwise consequence put \(R^2=\sum_I\operatorname{Tr}X_I^2\), \(r_A^2=\sum_I\operatorname{Tr}A_I^2\), and \(b(P)=\sum_I\|B_I\|_{\rm HS}^2\). The spectral-diameter bound \(\operatorname{diam}(A)^2\le2\|A\|_{\rm HS}^2\) and Cauchy–Schwarz imply

\[
\sum_I\|F_I\|_{\rm HS}^2\le8Nr_A^2f(P),
\qquad
\operatorname{Var}_P f\le8\mathbb E_P[r_A^2f(P)b(P)].
\tag{10}
\]

For traceless ambient \(X_I\), the second projector moment gives

\[
\mathbb E_Pb(P)=\frac{nk}{N^2-1}R^2.
\tag{11}
\]

Using \(r_A^2\le R^2\) and \(f(P)\le NR^4/2\) gives

\[
\operatorname{Var}_P f\le\frac{4Nnk}{N^2-1}R^8.
\tag{12}
\]

This coarse derivative estimate does not establish the desired original-Gibbs \(O_k(N^2)\) variance scale. It loses the cancellation available from the first-order expansion below.

## Mean normalization

Let \(x=n/N\) and \(\alpha=(n^2-1)/(N^2-1)\). The canonical dilation \(A\mapsto x^{-1/2}A\) sends the rank-\(n\) potential to \(x^{-1}f(P)\), because its coefficient is \(n/4\). The exact dilated identity from [corner coupling flow](corner-coupling-flow.md) therefore gives

\[
\boxed{\quad
\mathbb E_Pf(P)=\alpha x\bigl[xV_N+(1-x)W_N\bigr],
\qquad
W_N=\frac{N^2G_N-4V_N}{2(N^2-4)}.
\quad}
\tag{13}
\]

Here \(N\ge3\), including when \(n=2\), so the displayed ambient definition of \(W_N\) is legitimate. In particular the center retains the Gram contribution; it is not a scalar multiple of \(V_N\).

## Deleted-projector expansion

Set \(Q=1-P\), and use the full ambient force \(F_I=\nabla_I V_N=N\sum_J[X_J,[X_J,X_I]]\). Direct expansion of the four projector factors in

\[
f(P)=\frac N2\sum_{I,J}\operatorname{Tr}
\left(PX_IPX_IPX_JPX_J-PX_IPX_JPX_IPX_J\right)
\tag{14}
\]

gives

\[
f(P)=V_N-\operatorname{Tr}(QK)+E_Q,
\qquad
K=\frac12\sum_I\{X_I,F_I\},
\qquad
\operatorname{Tr}K=4V_N.
\tag{15}
\]

The last equality is Euler's identity. The coefficient of the first-order term can be checked without Euler: summing the four possible insertion positions and using the ordered \(I,J\) sum gives

\[
K=N\sum_{I,J}\left(X_IX_J^2X_I+X_I^2X_J^2-2X_IX_JX_IX_J\right),
\tag{16}
\]

which agrees with (15). The complete sum (16) is Hermitian even though its individual summands need not be.

All terms in \(E_Q\) have \(s=2,3,4\) insertions of \(Q\). For each fixed \(s\), split a trace cyclically at those insertions into \(s\) words \(W_1,\ldots,W_s\), each of positive length, with total length four. If a word has length at least two, Schatten Hölder gives \(\|W_j\|_1\le\prod_{X\text{ in }W_j}\|X\|_{\rm HS}\). Write \(Q=\sum_{a=1}^k u_au_a^*\). Each trace expands into \(k^s\) products of entries \(\langle u_a,W_ju_b\rangle\).

For a general matrix \(W\), its singular-value decomposition and scalar Hölder give, for every positive integer \(p\),

\[
\|\langle u_a,Wu_b\rangle\|_{L^p}
\le\left(\frac{p!}{N(N+1)\cdots(N+p-1)}\right)^{1/p}\|W\|_1
\le\frac{(p!)^{1/p}}N\|W\|_1.
\tag{17}
\]

This uses only the uniform-vector moment \(\mathbb E|\langle u,v\rangle|^{2p}=p!\|v\|^{2p}/[N(N+1)\cdots(N+p-1)]\); no independence between \(u_a\) and \(u_b\) is used.

For a length-one block \(X\), ambient tracelessness improves the norm in (17) to Hilbert–Schmidt norm. For even \(p\le8\), the uniform-vector permutation formula for \(\mathbb E(u^*Xu)^p\) has zero singleton-cycle terms and at most \(p!\) remaining terms, each bounded by \(\|X\|_{\rm HS}^p/[N(N+1)\cdots(N+p-1)]\). Hence diagonal entries have \(L^p\) norm at most \((p!)^{1/p}\|X\|_{\rm HS}/N\). For \(a\ne b\), polarization into the four unit vectors \((u_a\pm u_b)/\sqrt2\) and \((u_a\pm i u_b)/\sqrt2\), each marginally uniform, gives

\[
\|\langle u_a,Xu_b\rangle\|_{L^p}
\le\frac{2(p!)^{1/p}}N\|X\|_{\rm HS}.
\tag{18}
\]

Apply Hölder with \(p=2s\) to each product of \(s\) entries. Both kinds of block are bounded using the common constant in (18). Therefore every \(s\)-insertion trace obeys

\[
\|\operatorname{Tr}(QW_1\cdots QW_s)\|_{L^2}
\le \frac{k^s}{N^s}\,2^s\sqrt{(2s)!}
\prod_{\ell=1}^4\|X_{i_\ell}\|_{\rm HS}.
\tag{19}
\]

There are \(\binom4s\) insertion choices in each of the two words in (14). Their common prefactor \(N/2\), the triangle inequality, and \(k/N\le1\) yield the explicit rank-uniform bound

\[
\boxed{\quad
\|E_Q\|_{L^2}\le C_*\frac{k^2R^4}{N},
\qquad
C_*:=\sum_{s=2}^4\binom4s2^s\sqrt{(2s)!}<4200.
\quad}
\tag{20}
\]

Finally the exact second projector moment gives

\[
\operatorname{Var}_Q\operatorname{Tr}(QK)
=\frac{kn}{N(N^2-1)}
\left(\operatorname{Tr}K^2-\frac{16V_N^2}{N}\right).
\tag{21}
\]

Centering is an \(L^2\) contraction. The reverse triangle inequality in the centered \(L^2\) space, (15), and (20) prove

\[
\boxed{\quad
\left|
\sqrt{\operatorname{Var}_Pf(P)}-
\sqrt{\frac{kn}{N(N^2-1)}
\left(\operatorname{Tr}K^2-\frac{16V_N^2}{N}\right)}
\right|
\le C_*\frac{k^2R^4}{N}.
\quad}
\tag{22}
\]

Equations (15)–(22) independently confirm the proposed structural expansion and its uniform remainder. They preserve spikes and nearly commuting configurations. The unresolved thermal issue is the original-Gibbs size of the traceless response matrix \(K-(4V_N/N)I\); no bound on that correlation is supplied merely by its trace.

## Full derivation review

Lacia subsequently read [Quartic corner variance derivation](quartic-corner-variance.md) in full and independently checked every displayed equation (1)–(28), including its later response-probe addition. **PASS** for its stated finite-rank expansion, original-Gibbs \(O_k(N^3)\) bound, radial moment extension, and exact reduction of the target to the additional response correlation. The source does not claim to prove that correlation or potential-pin transport.

| Source equation | Independent check |
| --- | --- |
| (1)–(2) | Ambient \(N/4\) coefficient, ordered sum, traceless compression, and dilation factor are correct. Source (2) agrees with (13) here, including the Gram term and \(n=2\) case. |
| (3)–(4) | Differentiation gives the positive force \(N\sum_J[X_J,[X_J,X_I]]\). Euler gives \(\operatorname{Tr}K=4V\); subtracting \(4V/N\) gives the square subtraction \(16V^2/N\). |
| (5)–(7) | The four-projector expansion, negative sign of its one-\(Q\) term, and Hermitian summed coefficient agree with the independent calculation (14)–(16) here. |
| (8)–(14) | Both matrix-entry moment estimates are valid without independence. Each intervening word has positive length. The degree-four word has at most four blocks, so \(p=2s\le8\) suffices. Since \((p!)^{1/p}\) increases with \(p\), \(c=2(8!)^{1/8}\) dominates all constants. The two trace words cancel the factor \(1/2\), giving exactly \(C=6c^2+4c^3+c^4\). |
| (15)–(18) | Projector covariance has coefficient \(kn/[N(N^2-1)]\). Conditional centering is an orthogonal projection in joint \(L^2\), so the pointwise and joint reverse triangle inequalities and the factor (2) in the squared upper bound are correct. Invariance of the configuration law is unnecessary. |
| (19)–(20) | The previously checked physical and retained-quartic form bounds are used on the prescribed physical space. Integrating the spectral tail at \(\beta/2\) gives every fixed spectral moment \(O(N^{2j})\), with the enlarged temperature band explicitly retained. |
| (21)–(24) | The radial cutoff and its limit are legitimate in the physical form domain, as detailed below. The induction yields \(\langle R^{2j}\rangle=O(N^j)\), and applying the retained-quartic bound to \(R^j\psi\) proves the mixed-moment inequality. |
| (25)–(26) | \(\|\{X,F\}/2\|_{\rm HS}\le\|X\|_{\rm op}\|F\|_{\rm HS}\), Cauchy–Schwarz, and the checked force estimate give \(\operatorname{Tr}K_0^2\le16NR^4V\). The eigenstate estimate at \(j=2\) gives \(\langle R^4V\rangle=O(N^4)\), hence \(O(N^5)\) for the response square and \(O_k(N^3)\) for the variance. |
| (27) | With \(\langle R^8\rangle=O(N^4)\), the joint \(L^2\) remainder is \(O_k(N)\). Since \(a_{N,k}\asymp_k N^{-2}\), one square root is \(O_k(N)\) exactly when the other is. This proves the claimed equivalence for each fixed positive deletion \(k\). |
| (28) | For traceless Hermitian \(A\), force tracelessness eliminates the scalar correction in \(Y_AV\), leaving \(\operatorname{Tr}(AK)=\operatorname{Tr}(AK_0)\). Parseval in the real Hilbert space of traceless Hermitian matrices gives the asserted sum of squares. Fixed-\(A\) deformation is generally not gauge equivariant and hence does not preserve the singlet space. |

For completeness, the radial-domain argument in source (21)–(24) was checked independently as follows. At fixed rank and mass, the retained-quartic lower bound makes the \(H\)-form norm, after a fixed scalar shift, control the separate kinetic, quartic, and radial form norms. The reverse comparison follows from the pointwise Yukawa bound. Thus bounded scalar multipliers with bounded gradient preserve the form domain; invariant radial multipliers preserve singlet support. The scalar IMS identity follows by testing the eigenvector equation with \(f_L^2\psi\), or by smooth bounded radial approximation in these separate form norms. All matrix-valued potential terms commute with the scalar multiplier.

For \(f_L=\min(R^j,L)\), fixed \(L\) gives a globally bounded gradient. If \(L\ge M\), then \(g_{L,M}=f_L-f_M\) is supported where \(R^j>M\), and

\[
|g_{L,M}|^2\le R^{2j}\mathbf1_{\{R^j>M\}},
\qquad
|\nabla g_{L,M}|^2\le j^2R^{2j-2}\mathbf1_{\{R^j>M\}}.
\tag{23}
\]

The induction hypotheses \(\mu_j,\mu_{j-1}<\infty\) therefore make both the \(L^2\) norm and IMS energy of \(g_{L,M}\psi\) tend to zero. Nonnegativity of \(H\) makes this precisely Cauchy convergence in its form norm. Closedness identifies the limit as \(R^j\psi\in\mathcal Q(H)\). Dominated convergence in the IMS identity gives

\[
q_H[R^j\psi]=E\mu_j+\frac{j^2}{2N}\mu_{j-1}.
\tag{24}
\]

The mass lower bound applied only at this point proves the recurrence for \(\mu_{j+1}\). Its induction bound \(\mu_j\le C_{j,m}(E+1)^j/N^j\) is valid because the second recurrence term has scale \(N^{-2}N^{-(j-1)}=N^{-(j+1)}\). Gibbs averaging uses the spectral moments and Tonelli. This proves every finite radial moment with the stated rank scale without squaring a form inequality.

Likewise, applying the retained-quartic lower bound to the already established form vector \(R^j\psi\) yields source (24) without a domain guess. At \(j=2\), its first term is bounded by \(C(E+C_N)(E+1)^2/N^2\), whose Gibbs mean is \(O(N^4)\), since \(C_N=O(N^2)\), \(\langle(H+1)^3\rangle=O(N^6)\), and \(\langle(H+1)^2\rangle=O(N^4)\). The IMS remainder is smaller. This confirms the exact source of the \(O(N^5)\) response estimate.

The comparison in source (27) is an equivalence of uniform rank-scale bounds at fixed \(k,m\), on the indicated compact inverse-temperature interval. It does not equate the two variances, identify a configuration law with the thermal law, or discard the conditionally centered remainder. No correction to the reviewed source was required.

The warning after source (28) is also correct. Under gauge conjugation the field transforms with \(A\mapsto gAg^*\); fixing a noncentral \(A\) destroys equivariance. Group averaging an ambient density matrix restores commutation with the gauge action but does not make its support singlet. Consequently ordinary stationarity of the physical Gibbs state supplies no unproved identity for this deformation. The proposed invariant summed probe would require the additional domain and intermediate-sector control explicitly stated by the source.
