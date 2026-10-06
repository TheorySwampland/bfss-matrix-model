# Pinned Yukawa and Haar check

The complete [entry](../ENTRY.md), [problem](../input/problem.md), [new pinning assignment](pinned-rank-next-task18.md), and completed [pinned Gibbs comparison](../work/gaussian-pinned-gibbs.md) were read. The completed conditioning, physical form, and Gram moment proofs are inputs. The initial Yukawa fluctuation search was paused when the parent prioritized the [required Haar estimate](pinned-rank-response18.md#required-haar-estimate).

Both requested Haar ingredients pass with their stated constants. They also give a direct proof of the sharper target with constant \(4608\), hence with the proposed constant \(5000\), without a third projection moment. The subsequently supplied [complete angular proof](pinned-angular-response18.md) uses a more efficient block estimate and balanced polarization; its improved constant \(384\) also passes the check below. These consequences use the same actual embedded \(su(n)\) corner and preserve the extreme-rank dependence. Only this message file is edited by this check.

## Haar ingredient

Let \(N\ge2\), normalize Haar measure to mass one, and use the bi-invariant metric on \(SU(N)\) for which the tangent vectors \(it^a\) are orthonormal whenever \(t^a\) are traceless Hermitian and \(\operatorname{Tr}(t^at^b)=\delta_{ab}\). For a real smooth function \(f\), write

\[
D_af(U)=\left.\frac{d}{ds}\right|_{s=0}f(e^{ist^a}U),
\qquad
|\nabla f(U)|^2=\sum_{a=1}^{N^2-1}|D_af(U)|^2.
\tag{1}
\]

The completeness identity in this normalization is

\[
\sum_at^aAt^a=\operatorname{Tr}(A)I-\frac AN,
\qquad
\sum_a(t^a)^2=\frac{N^2-1}{N}I.
\tag{2}
\]

For traceless Hermitian \(Y\), expansion using (2) gives
\(\sum_a\|[t^a,Y]\|_{\mathrm{HS}}^2=2N\operatorname{Tr}Y^2\).
The Ricci tensor of the bi-invariant metric is one quarter of that adjoint squared norm, so

\[
\operatorname{Ric}=\frac N2\,g.
\tag{3}
\]

There is no extra factor of two from using Hermitian generators: the actual tangent vectors are \(it^a\), and their real metric is \(-\operatorname{Tr}[(it^a)(it^b)]=\delta_{ab}\).

For clarity, the spectral-gap bound needed here follows directly from the integrated Bochner identity. Put \(D=N^2-1\). For a nonconstant Laplace eigenfunction with \(-\Delta f=\lambda f\), the inequality \(|\operatorname{Hess}f|^2\ge(\Delta f)^2/D\), together with (3), yields

\[
\left(1-\frac1D\right)\lambda^2\int f^2
\ge\frac N2\,\lambda\int f^2,
\qquad
\lambda\ge\frac{ND}{2(D-1)}.
\tag{4}
\]

Spectral expansion on the compact connected group therefore gives

\[
\boxed{
\operatorname{Var}_{U}(f)
\le\frac{2(D-1)}{ND}\,\mathbb E_U|\nabla f|^2
\le\frac2N\,\mathbb E_U|\nabla f|^2.
}
\tag{5}
\]

The proposed \(2/N\) constant is valid. The estimate extends by density to the real Sobolev form domain. For complex \(f\), apply it to its real and imaginary parts and add, using variance \(\mathbb E|f-\mathbb Ef|^2\); there is no additional constant. All functions of matrix entries below are smooth on the compact group, so every derivative and Haar integral is finite.

## Entry fourth moment

Fix a traceless Hermitian \(X\), and put \(T_2=\operatorname{Tr}X^2\), \(T_4=\operatorname{Tr}X^4\), and \(Y=UXU^*\). The \(SU(N)\) and \(U(N)\) laws of \(Y\) agree: scalar phases have no effect on conjugation. Thus uniform complex-sphere calculations for rows of a Haar unitary apply, including at \(N=2\), where conditioning directly on an \(SU(2)\) row would otherwise obscure a harmless phase constraint.

For a uniform unit vector \(u\in\mathbb C^N\), the squared moduli in an eigenbasis of \(X\) have Dirichlet parameters all equal to one. Their degree-four moment is

\[
\mathbb E\prod_{\ell=1}^N|u_\ell|^{2k_\ell}
=\frac{(N-1)!\prod_\ell k_\ell!}{(N+3)!},
\qquad
\sum_\ell k_\ell=4.
\tag{6}
\]

Expanding \((u^*Xu)^4\), or using the complete homogeneous symmetric polynomial of degree four, then gives the exact diagonal identity

\[
\boxed{
\mathbb E|Y_{ii}|^4
=\frac{3T_2^2+6T_4}{N(N+1)(N+2)(N+3)}
\le\frac{9T_2^2}{N^4}.
}
\tag{7}
\]

The equality uses \(\operatorname{Tr}X=0\). Without that assumption the trace-cube and trace-fourth cross terms cannot be omitted, and the asserted uniform \(N^{-4}T_2^2\) bound would generally fail.

For an off-diagonal entry, take two uniformly distributed orthonormal vectors \(u,v\). Conditional on \(u\), \(v\) is uniform on the unit sphere in the complex \((N-1)\)-dimensional space \(u^\perp\). For \(z=(I-uu^*)Xu\),

\[
\begin{aligned}
\mathbb E_v|u^*Xv|^4
&=\frac{2\|z\|^4}{N(N-1)},\\
\|z\|^2
&=u^*X^2u-(u^*Xu)^2
\le u^*X^2u.
\end{aligned}
\tag{8}
\]

The degree-two complex-sphere identity gives
\(\mathbb E(u^*X^2u)^2=(T_2^2+T_4)/[N(N+1)]\).
Thus the requested off-diagonal bound is correct:

\[
\boxed{
\mathbb E|Y_{ij}|^4
\le\frac{2(T_2^2+T_4)}{N^2(N^2-1)}
\le\frac{4T_2^2}{N^2(N^2-1)}
\le\frac{9T_2^2}{N^4},
\qquad i\ne j.
}
\tag{9}
\]

For the last inequality, \(4N^2/(N^2-1)\le16/3<9\) when \(N\ge2\). The argument uses the \(U(N)\) conjugation law already justified, so the conditional-vector step is valid in every stated rank. No independence among different entries is claimed or needed.

## Direct sharper variance

The two ingredients prove the sharper rank dependence directly. Fix the standard rank-\(n\) coordinate projection \(P\), \(1\le n<N\), put \(x=n/N\), and decompose the same Haar-conjugated matrix as

\[
Y=
\begin{pmatrix}C&B\\B^*&D_0\end{pmatrix},
\qquad
a=\frac{\operatorname{Tr}C}{n},
\qquad
A=C-aI_n,
\qquad
F_X(U)=\operatorname{Tr}A^2.
\tag{10}
\]

By Jensen's inequality for the convex fourth power,
\(\mathbb E|a|^4\le n^{-1}\sum_{i\le n}\mathbb E|Y_{ii}|^4\le9T_2^2/N^4\).
Minkowski's inequality in \(L^4(dU)\) then gives, uniformly over all internal and off-diagonal-block entries,

\[
\|A_{ik}\|_{L^4}
\le\frac{2\,9^{1/4}\sqrt{T_2}}N,
\qquad
\|B_{k\mu}\|_{L^4}
\le\frac{9^{1/4}\sqrt{T_2}}N.
\tag{11}
\]

For \(i\ne k\), the first bound simply uses \(A_{ik}=Y_{ik}\) and is deliberately loose. Hölder's inequality therefore implies

\[
\mathbb E|A_{ik}B_{k\mu}|^2
\le\frac{36T_2^2}{N^4}.
\tag{12}
\]

No entry independence enters this estimate. Applying Cauchy–Schwarz only to the \(n\)-term matrix-product sum, and then summing its \(n(N-n)\) entries, proves

\[
\begin{aligned}
\mathbb E\|AB\|_{\mathrm{HS}}^2
&\le n\sum_{i,k\le n,\ \mu>n}
\mathbb E|A_{ik}B_{k\mu}|^2\\
&\le36\,\frac{n^3(N-n)}{N^4}\,T_2^2
=36x^3(1-x)T_2^2.
\end{aligned}
\tag{13}
\]

To check the gradient normalization rather than assume it, extend \(A\) by zero outside its \(n\)-dimensional block. Since its block trace is zero, differentiation of \(F_X\) under \(\dot Y=i[t^a,Y]\) gives \(D_aF_X=2i\operatorname{Tr}([Y,A]t^a)\). The matrix \(i[Y,A]\) is traceless Hermitian, and its only nonzero blocks are \(-iAB\) and \(iB^*A\). Parseval in the basis \(t^a\) gives

\[
|\nabla F_X|^2
=4\|i[Y,A]\|_{\mathrm{HS}}^2
=8\|AB\|_{\mathrm{HS}}^2.
\tag{14}
\]

Consequently (5) and (13) give the configurationwise bound

\[
\boxed{
\operatorname{Var}_U(F_X)
\le\frac{576}{N}\,x^3(1-x)
\bigl(\operatorname{Tr}X^2\bigr)^2.
}
\tag{15}
\]

This has the desired factor \(x^3(1-x)\) for every rank ratio, and avoids a separate treatment of \(x\le1/2\), a projection third moment, or a Weingarten expansion.

## Full Gram consequence

For traceless Hermitian \(X,Y\), let \(F_{X,Y}\) be the Hilbert–Schmidt inner product of their traceless \(n\)-corner projections. Polarization gives \(F_{X,Y}=(F_{X+Y}-F_{X-Y})/4\). The inequality \(\operatorname{Var}(a-b)\le2\operatorname{Var}(a)+2\operatorname{Var}(b)\) and (15) yield

\[
\operatorname{Var}_U(F_{X,Y})
\le\frac{576}{N}x^3(1-x)
\left[
\frac14(\|X\|^2+\|Y\|^2)^2
+\langle X,Y\rangle^2
\right].
\tag{16}
\]

For the nine physical matrices, write \(a_I=\|X_I\|^2\), \(R^2=\sum_Ia_I\), and \(\mathsf R_{IJ}=\langle X_I,X_J\rangle\). The bracket sum over all 81 ordered pairs is bounded by \(6R^4\), not merely \(10R^4\):

\[
\begin{aligned}
\sum_{I,J}\left[
\frac14(a_I+a_J)^2+\mathsf R_{IJ}^2
\right]
&=\frac92\sum_Ia_I^2+\frac12R^4+\operatorname{tr}(\mathsf R^2)\\
&\le6R^4.
\end{aligned}
\tag{17}
\]

Here \(R^4=(R^2)^2\) denotes the squared scalar radius, and \(\operatorname{tr}(\mathsf R^2)\) is the squared Frobenius norm of the positive semidefinite nine-by-nine Gram matrix. The last inequality uses both \(\sum_Ia_I^2\le R^4\) and \(\operatorname{tr}(\mathsf R^2)\le R^4\).

The established first Haar moment gives \(\mathbb E_UQ_A(U)=\alpha Q\), with \(Q_A=N^{-1}(F_{X_I,X_J})_{I,J}\), \(Q=N^{-1}\mathsf R\), and \(\alpha=(n^2-1)/(N^2-1)\). Thus (16)–(17) give

\[
\mathbb E_U\|Q_A(U)-\alpha Q\|_{\mathrm F}^2
\le\frac{3456}{N}\,x^3(1-x)(\operatorname{tr}Q)^2.
\tag{18}
\]

For the actual range \(N>n\ge2\),
\(\alpha\ge\frac34x^2\) and \(1-\alpha\ge1-x\).
Therefore the required target follows with the explicit constant \(4608\):

\[
\boxed{
\mathbb E_U\|Q_A(U)-\alpha Q\|_{\mathrm F}^2
\le4608\,\alpha(1-\alpha)\frac n{N^2}
(\operatorname{tr}Q)^2
\le5000\,\alpha(1-\alpha)\frac n{N^2}
(\operatorname{tr}Q)^2.
}
\tag{19}
\]

This proves the exact configurationwise estimate requested in the parent's current response. It is valid for every fixed nine-tuple of traceless Hermitian matrices; there is no probabilistic assumption on those matrices.

## Actual pin separation

The parent's exact multiplication identity for \(U_{A,j}+U_{B,j}-U_j\), combined with (19), gives for every fully gauge-invariant physical state with finite fourth radial moment

\[
\left\langle U_{A,j}+U_{B,j}-U_j\right\rangle
\le4608\,\kappa n\,
\left\langle(\operatorname{tr}Q)^2\right\rangle.
\tag{20}
\]

The result is independent of the center \(C_j\). Gauge invariance justifies inserting the Haar average before applying (19); positivity permits Tonelli, so a matrix-valued fermionic density introduces no scalar-kernel assumption. In the actual Gaussian branch ensemble, multiplication preservation supplies the countable average exactly:

\[
\boxed{
\sum_jp_j
\left\langle U_{A,j}+U_{B,j}-U_j\right\rangle_j
\le4608\,\kappa n\,
\left\langle(\operatorname{tr}Q)^2\right\rangle_\rho.
}
\tag{21}
\]

All branch and countable expectations are finite under the frozen actual fourth-moment bound. This closes the requested variance ingredient and the associated positive pin-separation cost. It does not factor the physical singlet constraint, replace a true pinned marginal by an independent lower-rank Gibbs state, or control the remaining original interaction. In particular the full recorded divergence divided by the corner dimension still needs the extreme-rank qualification stated in the parent's response.

## Complete angular source check

Equations (3)–(6) of [the complete angular response](pinned-angular-response18.md) pass without correction. Its entry formulas are exactly (7)–(9) above. Its Haar Poincaré normalization follows from (2)–(5); the exact spectral gap is unnecessary. The passage from \(SU(N)\) conjugation to \(U(N)\) conjugation supplies the required conditional complex-sphere law, including the smallest allowed rank.

The stronger block bound in its equation (2) is also valid. In its notation \(A\) is the uncentered corner and \(Z=A-(\operatorname{Tr}A)I_n/n\). Then \(Z^2,BB^*\ge0\), and

\[
\operatorname{Tr}(Z^2BB^*)
\le\operatorname{Tr}(Z^2)\operatorname{Tr}(BB^*)
\le\|A\|_{\mathrm F}^2\|B\|_{\mathrm F}^2.
\tag{22}
\]

Applying the uniform entry bound to the squared Frobenius norms gives exactly the two fourth-moment bounds in its equation (5). Cauchy–Schwarz therefore yields
\(\mathbb E|\nabla S_X|^2\le72\,n^3(N-n)T_2^2/N^4\), and (5) gives scalar variance at most \(144\,n^3(N-n)T_2^2/N^5\). The conversion to \(192\,\alpha(1-\alpha)nT_2^2/N^2\) uses only \(n\ge2\) and the verified rank inequalities below (18).

For completeness, its balanced polarization has the stated factor. For unit vectors \(u,v\) in the real Hilbert space of traceless Hermitian matrices,

\[
\|u+v\|^4+\|u-v\|^4
=8(1+\langle u,v\rangle^2)\le16.
\tag{23}
\]

The variance bound for a difference contributes \(2/16\), so this factor multiplies the scalar constant \(192\) by at most \(2\). Summation over ordered flavor pairs gives \(\sum_{I,J}\|X_I\|^2\|X_J\|^2=R^4\) exactly. Thus its final constant \(384\) and the complete rank factor in equations (8)–(9) are correct.

The application to actual pins has one necessary form-domain interpretation, which the angular source states correctly. The separated multiplier \(U_{A,j}+U_{B,j}\) does not preserve the physical singlet subspace as an ambient operator. The physical reference is instead the closed form

\[
q_j^{\rm sep}[\psi]
=q_H[\psi]
+\int (U_{A,j}+U_{B,j})\,|\psi(X)|_{\rm fermion}^2\,dX,
\qquad \psi\in\mathcal H_{\rm phys}.
\tag{24}
\]

The intersection of the base closed form domain and the positive multiplication-form domain is complete in the sum graph norm. Invariant compactly supported smooth vectors lie in this intersection and are dense in the physical Hilbert space. Thus (24) defines a densely defined closed positive form. The pointwise inequality \(U_{A,j}+U_{B,j}\ge U_j\) implies form ordering over the physical space, including the required form-domain inclusion. Min–max then gives \(0<Z_j^{\rm sep}\le Z_j^{\rm pin}<\infty\).

Every original Gaussian branch has finite separate pin expectation by the actual fourth radial moment and its finite center. Equation (13) of the angular response gives the finite countable average, while the branch entropy is already finite. Consequently
\(-\beta\langle H_j^{\rm sep}\rangle_j\le\log Z_j^{\rm sep}\le\log Z_N^s\)
makes the partition logarithms absolutely summable under the actual \(p_j\). Subtracting finite Gibbs identities proves its equation (14) with no infinite subtraction.

Keeping the original recorded law \(r_j\) preserves the classical label divergence exactly. If the separated partition sums are normalized instead, their total is finite and positive, and the exact recorded-divergence change is

\[
D(\Omega\Vert\Xi_{\rm sep})-D(\Omega\Vert\Xi_{\rm pin})
=\beta\sum_jp_j\langle U_{A,j}+U_{B,j}-U_j\rangle_j
+\log\frac{\sum_jZ_j^{\rm sep}}{\sum_jZ_j^{\rm pin}}
\le\beta\sum_jp_j\langle U_{A,j}+U_{B,j}-U_j\rangle_j.
\tag{25}
\]

All terms are finite by the preceding bounds. This confirms the angular source's pin-reference application and its normalization. The physical restriction is essential and does not become a tensor factorization.

The final check result is therefore a pass for the requested ingredients and the supplied \(384\)-constant consequence, including the stated physical form interpretation. The earlier independent \(4608\)-constant argument in this message is compatible but quantitatively weaker. No claim about the remaining Yukawa or mean-force contribution is inferred from the Haar estimate.
