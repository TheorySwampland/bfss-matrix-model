# Sharp corner Gram variance

The complete entry, problem, [pinned-rank task](pinned-rank-next-task18.md), and completed [pinned Gibbs source](../work/gaussian-pinned-gibbs.md) were read. The parent then prioritized the proposed SU(\(N\)) corner-variance estimate in [the current rank response](pinned-rank-response18.md). This message addresses that concrete target. The frozen proof sources are inputs, and no canonical file or commit is edited.

The sharper rank powers are correct. The parent's third-projection-moment proof passes the algebraic check below. There is also a simpler proof using only fourth moments of single entries of a Haar-conjugated traceless matrix; it proves the configurationwise estimate with the numerical constant \(384\). This constant is inessential, but the factor \(\alpha(1-\alpha)n/N^2\) is retained uniformly over all \(N>n\ge2\). Both independent checks are now complete and pass.

## Scalar corner norm

Let \(X=X^*\) be traceless, \(U\) Haar in \(SU(N)\), and \(Y=UXU^*\). In the fixed \(n\)-by-\(n\) corner write

\[
Y=
\begin{pmatrix}A&B\\B^*&C\end{pmatrix},
\qquad
Z=A-\frac{\operatorname{Tr}A}{n}I_n,
\qquad
S_X(U)=\operatorname{Tr}Z^2.
\tag{1}
\]

Use the real Hilbert–Schmidt metric on the Lie algebra, so tangent generators are \(it^a\), with \(\operatorname{Tr}(t^at^b)=\delta_{ab}\). Along \(Y(s)=e^{isH}Ye^{-isH}\), differentiation gives \(2i\operatorname{Tr}([Y,Z\oplus0]H)\). Since \([A,Z]=0\), the internal corner block of this commutator vanishes. Consequently

\[
|\nabla S_X|^2
=4\|[Y,Z\oplus0]\|_{\mathrm{HS}}^2
=8\operatorname{Tr}(Z^2BB^*)
\le8\|A\|_{\mathrm F}^2\|B\|_{\mathrm F}^2.
\tag{2}
\]

The last inequality uses \(\operatorname{Tr}Z^2\le\operatorname{Tr}A^2\) and the trace bound for two positive matrices. It retains the off-corner block; replacing it by the full matrix norm would lose the needed deleted-rank factor.

## Entry fourth moment

Put \(\tau=\operatorname{Tr}X^2\). The conjugation orbit has the same law under \(U(N)\) and \(SU(N)\). For a uniform complex unit vector \(u\), the fourth tensor moment is the sum over permutations divided by \(N(N+1)(N+2)(N+3)\). Since \(\operatorname{Tr}X=0\), only cycle types \(2+2\) and \(4\) survive, giving

\[
\mathbb E|Y_{ii}|^4
=\frac{3\tau^2+6\operatorname{Tr}X^4}
{N(N+1)(N+2)(N+3)}
\le\frac{9\tau^2}{N^4}.
\tag{3}
\]

For \(i\ne j\), condition on the corresponding unit vector \(u\). The other column \(v\) is uniform in the complex \((N-1)\)-dimensional orthogonal complement. Therefore

\[
\begin{aligned}
\mathbb E|Y_{ij}|^4
&=\frac{2}{N(N-1)}
\mathbb E\|(I-uu^*)Xu\|^4\\
&\le\frac{2}{N(N-1)}
\mathbb E(u^*X^2u)^2\\
&=\frac{2[\tau^2+\operatorname{Tr}X^4]}
{N^2(N-1)(N+1)}
\le\frac{4\tau^2}{N^2(N^2-1)}
\le\frac{9\tau^2}{N^4}.
\end{aligned}
\tag{4}
\]

The displayed equality in the first line is the conditional complex-sphere fourth moment. The final bound holds already at \(N\ge2\). In particular it applies to every entry of both blocks in (1).

For any block with \(L\) entries, \((\sum_{\ell=1}^L|Y_\ell|^2)^2\le L\sum_{\ell=1}^L|Y_\ell|^4\). There are \(n^2\) entries in \(A\) and \(n(N-n)\) in \(B\). Equations (2)–(4) and Cauchy–Schwarz give

\[
\begin{aligned}
\mathbb E\|A\|_{\mathrm F}^4&\le9\frac{n^4}{N^4}\tau^2,\\
\mathbb E\|B\|_{\mathrm F}^4&\le9\frac{n^2(N-n)^2}{N^4}\tau^2,\\
\mathbb E|\nabla S_X|^2
&\le72\frac{n^3(N-n)}{N^4}\tau^2.
\end{aligned}
\tag{5}
\]

This direct entry estimate handles both small and large corner fractions without splitting the rank range.

## Haar variance

For the stated metric, the Killing form is \(-2N\) times the metric and the Ricci tensor of the compact group is \(N/2\) times the metric. The integrated Bochner identity and \(|\operatorname{Hess}f|^2\ge(\Delta f)^2/(N^2-1)\) show that the first nonzero Laplace eigenvalue is at least \(N/2\). Thus the conservative Poincaré inequality needed here is

\[
\operatorname{Var}_{U}(f)
\le\frac2N\,\mathbb E_U|\nabla f|^2.
\tag{6}
\]

This bound does not require the exact first eigenvalue. Every function used here is smooth on the compact group, so there is no domain or integrability issue in applying it. Applying (6) to (5), and using \(\alpha=(n^2-1)/(N^2-1)\), yields

\[
\begin{aligned}
\operatorname{Var}S_X
&\le144\frac{n^3(N-n)}{N^5}(\operatorname{Tr}X^2)^2\\
&\le192\,\alpha(1-\alpha)\frac n{N^2}
(\operatorname{Tr}X^2)^2.
\end{aligned}
\tag{7}
\]

The last conversion follows from

\[
\alpha(1-\alpha)\frac n{N^2}
=\frac{n(n^2-1)(N-n)(N+n)}
{N^2(N^2-1)^2}
\ge\frac34\frac{n^3(N-n)}{N^5},
\]

because \(n\ge2\). The mean is the established exact Haar value \(\mathbb ES_X=\alpha\operatorname{Tr}X^2\).

## Full Gram matrix

Let \(B_{X,Y}(U)=\langle P_nUXU^*,P_nUYU^*\rangle\), where \(P_n\) denotes projection onto the complete traceless corner. If either argument vanishes there is nothing to prove. Otherwise set \(u=X/\|X\|\), \(v=Y/\|Y\|\), and use balanced polarization:

\[
B_{X,Y}
=\frac{\|X\|\|Y\|}{4}
\bigl[S_{u+v}-S_{u-v}\bigr].
\]

The variance of a difference is at most twice the sum of its variances. Also \(\|u+v\|^4+\|u-v\|^4=8[1+\langle u,v\rangle^2]\le16\). Hence (7) proves

\[
\operatorname{Var}B_{X,Y}
\le384\,\alpha(1-\alpha)\frac n{N^2}
\|X\|^2\|Y\|^2.
\tag{8}
\]

For the nine-flavor tuple define \(Q_{IJ}=\langle X_I,X_J\rangle/N\) and \((Q_A(U))_{IJ}=B_{X_I,X_J}(U)/N\). Summing (8) over all 81 ordered entries gives the desired configurationwise inequality:

\[
\boxed{
\mathbb E_U\|Q_A(U)-\alpha Q\|_{\mathrm F}^2
\le384\,\alpha(1-\alpha)\frac n{N^2}
(\operatorname{tr}Q)^2.
}
\tag{9}
\]

No distributional assumption on the matrices, Gaussian approximation, or fixed rank ratio is used in (9). Its Frobenius norm is the usual one on \(\operatorname{Sym}_9\); summing ordered entries is the same norm as using a Frobenius orthonormal set of 45 real coordinates.

## Actual pin cost

Use exactly the raw Gaussian center \(C_j\) and the positive pins in the parent's response:

\[
\begin{aligned}
U_j&=\kappa N^2\|Q-C_j\|^2,\\
U_{A,j}&=\frac{\kappa N^2}{\alpha}\|Q_A-\alpha C_j\|^2,\qquad
U_{B,j}=\frac{\kappa N^2}{1-\alpha}
\|Q_B-(1-\alpha)C_j\|^2.
\end{aligned}
\tag{10}
\]

The elementary squared-norm identity is pointwise:

\[
U_{A,j}+U_{B,j}-U_j
=\frac{\kappa N^2}{\alpha(1-\alpha)}
\|Q_A-\alpha Q\|^2.
\tag{11}
\]

Each original Gaussian branch is fully gauge invariant. Average (11) over its Haar orbit before the state trace, apply (9), and then sum the actual bin law. Multiplication expectations are preserved by the Gaussian instrument, so

\[
\boxed{
\sum_jp_j\langle U_{A,j}+U_{B,j}-U_j\rangle_j
\le384\,\kappa n\,
\langle(\operatorname{tr}Q)^2\rangle_\rho.
}
\tag{12}
\]

The actual fixed-mass fourth-radius bound makes this \(O_{m,I,\kappa}(n)\), uniformly for every \(N>n\). All integrands are nonnegative, so Tonelli's theorem justifies the countable and Haar integrations. The original finite center and moment bounds ensure each occupied branch's pin energies are finite.

The cross term with \(Q-C_j\) has zero Haar mean. Thus the individual branch pins also obey, after summing,

\[
\begin{aligned}
\sum_jp_j\langle U_{A,j}\rangle_j
&\le\alpha\overline U
+384\,\kappa n(1-\alpha)
\langle(\operatorname{tr}Q)^2\rangle_\rho,\\
\sum_jp_j\langle U_{B,j}\rangle_j
&\le(1-\alpha)\overline U
+384\,\kappa n\alpha
\langle(\operatorname{tr}Q)^2\rangle_\rho.
\end{aligned}
\tag{13}
\]

At resolution \(\epsilon=1/n\), the first line divided by \(n^2\) is \(O_{m,I,\kappa}(n^{-1}+n^{-2})\), uniformly for all \(N>n\), since \(\alpha N^2/n^2\le1\). This bounds the actual corner pin energy at its own scale, independently of any assertion of corner thermality.

The separated sum can be added as a positive form restricted to the original full-singlet Hilbert space. It is not an ambient tensor-factorized Hamiltonian. If \(\Gamma_j^{\mathrm{sep}}\) is that physical Gibbs state, positivity in (11) and min–max imply \(Z_j^{\mathrm{sep}}\le Z_j^{\mathrm{pin}}\). The finite branch Gibbs identities then give

\[
\sum_jp_jD(\rho_j\Vert\Gamma_j^{\mathrm{sep}})
\le\sum_jp_jD(\rho_j\Vert\Gamma_j^{\mathrm{pin}})
+384\,\beta\kappa n\,
\langle(\operatorname{tr}Q)^2\rangle_\rho.
\tag{14}
\]

One may keep the same recorded law \(r_j\) as in the pinned construction, so its classical label divergence is retained unchanged. Alternatively, normalize the separated partition sums: their sum is positive and no greater than the already finite pinned sum, and the exact recorded comparison acquires the additional nonpositive logarithm of their ratio. In either case the extra recorded divergence is bounded by the rightmost term in (14).

This is a quantitative pin-reference change. Its full-rank normalized cost is \(O_{m,I,\kappa}(n^{-2}+n/N^2)\). The original recorded \(O(N^2/n^2)\) divergence does not become small after division by \(n^2\) for arbitrary extreme ratios. No factorization, lower-rank Gibbs identification, or control of the original mixed kinetic/quartic/Yukawa Hamiltonian is inferred.

## Parent proof check

The proposed third-projection-moment proof also passes direct independent checking. Its coefficients specialize correctly at projection ranks \(1\) and \(N\), and contracting the invariant permutation expansion with the identity, a transposition, and a three-cycle gives \(n^3,n^2,n\). Its two trace contractions retain respectively \((a_e+a_c)\operatorname{Tr}X^4+a_t(\operatorname{Tr}X^2)^2\) and \(n^{-2}[a_t(\operatorname{Tr}X^2)^2+2a_c\operatorname{Tr}X^4]\). The tracelessness hypothesis removes precisely the other permutation cycles.

The displayed coefficient estimates follow from \(D\ge40N^5/81\), \(N^2n^2\ge36\), and \(n\ge2\). Their absolute-value combination is at most \(8.55x^3(\operatorname{Tr}X^2)^2\), which is below the proposed constant 10. The large-corner gradient bound uses \(N^2/(N^2-1)\le9/8\), giving the proposed constant 36 and then 144. The combined constant 160 and subsequent Poincaré constant 320 are therefore valid.

The parent's unbalanced polarization produces exactly \((\|X\|^2+\|Y\|^2)^2/4+\langle X,Y\rangle^2\). Its ordered flavor sum is in fact at most \(6R^4\), so the displayed looser bound \(10R^4\) is valid. The final conversion costs at most \(4/3\), and \(320\cdot10\cdot4/3<5000\). Thus the proposed constant 5000 and, more importantly, both rank powers pass. Equations (1)–(9) give an independent shorter route to the same target with a smaller numerical constant.

## Review state

The complete [Haar corner variance audit](pinned-angular-quartic-check18.md) checks all equations (1)–(14), their state/domain application, and the parent's third-moment alternative. The separate [metric and entry-moment audit](pinned-yukawa-check18.md) independently verifies the Poincaré normalization, both entry moments, the full block argument, and the restricted physical reference change. This branch read both complete audits and independently checked their displayed conclusions. Both pass.

The first audit also proves the optional improvement from \(384\) to \(192\): apply the triangle inequality in centered \(L^2(dU)\) before squaring the balanced polarization. For unit \(u,v\), its right side contains \(\|u+v\|^2+\|u-v\|^2=4\), so the scalar variance constant is preserved. This sharpening was independently read and checked here. The conservative equations above remain valid as written; either constant has the same required rank dependence.

All 14 equation tags, mathematical delimiter pairs, local links, control characters, and whitespace were checked. Exact rational substitutions verified the parent's three projection-moment contractions and the rank-factor conversion for \(3\le N\le50\); these supplement the symbolic proof and independent checks. No frozen proof or canonical file has been extended, and no commit was made.
