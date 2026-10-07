# Conditional color Green kernel

Lacia read the complete [entry](../ENTRY.md) and [problem](../input/problem.md). This note uses the actual conditional bosonic action and exact one-matrix Yukawa norm from [the earlier conditional calculation](single-trace-excess-response18.md), without changing the ordinary full-singlet ensemble.

The conditional Green kernel is completely positive on the full matrix algebra, including arbitrary gauge holonomy. Its integrated trace-norm bound has no additional rank loss. For a centered rank-one source, the induced fermionic perturbation has the sharp bound \(8(N-1)/(Nm^2)\). These are conditional, pathwise statements; neither a positive mixture for the fermionic weight nor a normalized Gibbs inequality follows.

## Twisted conditional operator

Fix \(\beta,m>0\), \(g\in SU(N)\), and continuous bounded Hermitian paths \(X_1,\ldots,X_8\). Use a gauge in which the connection vanishes on \([0,\beta]\) and fields obey \(f(\beta)=gf(0)g^*\). For continuous bundle sections the frozen paths satisfy the same endpoint convention. No time derivatives of the \(X_i\) are needed. The operator domain for the time Laplacian also imposes \(f'(\beta)=gf'(0)g^*\). With \(\operatorname{ad}_X(A)=[X,A]\), define

\[
\begin{gathered}
\mathcal L_0=-\partial_\tau^2+\mathcal V(\tau),
\qquad
\mathcal V(\tau)=\sum_{i=1}^8\operatorname{ad}_{X_i(\tau)}^2,
\qquad
\mathcal L=m^2+\mathcal L_0,\\
C=\frac1N\mathcal L^{-1},
\qquad
\langle f,\mathcal L f\rangle
=\int_0^\beta
\left(\|f'\|_{\rm HS}^2+m^2\|f\|_{\rm HS}^2
+\sum_i\|[X_i,f]\|_{\rm HS}^2\right)d\tau.
\end{gathered}
\tag{1}
\]

Initially allow all complex color matrices, with Hermitian matrices as the real physical slice. This is a mathematical extension by a decoupled scalar trace direction. The traceless subspace is invariant, and the restriction of \(C\) is exactly the original physical conditional covariance. No scalar oscillator is added to the physical trace.

## Complete positivity with holonomy

Let \(p_s(t)=(4\pi s)^{-1/2}e^{-t^2/(4s)}\). The heat kernel of the free twisted time Laplacian is the map

\[
\mathsf K_s^{\,g}(\tau,\sigma)(A)
=\sum_{k\in\mathbb Z}p_s(\tau-\sigma-k\beta)\,g^kA g^{-k}.
\tag{2}
\]

Every coefficient is positive and each conjugation is completely positive. This convention gives the required \(g\)-twist upon replacing \(\tau\) by \(\tau+\beta\). Its trace kernel and its action on the identity are the scalar periodic heat kernel \(p_s^{\rm per}(t)=\sum_kp_s(t-k\beta)\).

The local multiplication semigroup is completely positive, unital, and trace preserving. For one Hermitian \(X\), this follows directly from the Gaussian average

\[
e^{-s\operatorname{ad}_X^2}(A)
=\frac1{\sqrt{4\pi s}}\int_{\mathbb R}
e^{-u^2/(4s)}e^{iuX}Ae^{-iuX}\,du,
\qquad
-\operatorname{ad}_X^2(A)=2XAX-X^2A-AX^2.
\tag{3}
\]

The finite-dimensional Trotter product gives the same properties for \(e^{-s\mathcal V(\tau)}\). The Trotter product of these multiplication maps and (2) then gives the heat semigroup of \(\mathcal L_0\). Products and positive kernel integration preserve complete positivity. Positivity for mollified delta sources, followed by the usual one-dimensional kernel regularity, passes the property to the kernel; the same argument after tensoring with any finite matrix identity proves complete positivity. Bounded continuous \(\mathcal V\) suffices.

Denote this heat kernel by \(\mathsf K_s(\tau,\sigma)\). The double commutators have zero trace and annihilate the identity. Consequently the trace and scalar-identity equations reduce exactly to the untwisted scalar heat equation:

\[
\operatorname{Tr}\mathsf K_s(\tau,\sigma)(A)
=p_s^{\rm per}(\tau-\sigma)\operatorname{Tr}A,
\qquad
\mathsf K_s(\tau,\sigma)(I_N)
=p_s^{\rm per}(\tau-\sigma)I_N.
\tag{4}
\]

Here a kernel at a fixed pair of times has this scalar normalization; it is not itself a trace-preserving channel of normalization one. The integrated heat operator preserves the total trace.

Resolvent integration now gives a completely positive Green kernel and its exact normalization:

\[
\begin{aligned}
C(\tau,\sigma)
&=\frac1N\int_0^\infty e^{-m^2s}\mathsf K_s(\tau,\sigma)\,ds,\\
c_{m,\beta}(t)
&=\int_0^\infty e^{-m^2s}p_s^{\rm per}(t)\,ds
=\sum_{k\in\mathbb Z}\frac{e^{-m|t-k\beta|}}{2m},
&\int_0^\beta c_{m,\beta}(\tau)\,d\tau&=\frac1{m^2},\\
\operatorname{Tr}C(\tau,\sigma)(A)
&=\frac{c_{m,\beta}(\tau-\sigma)}N\operatorname{Tr}A,
&C(\tau,\sigma)(I_N)&=\frac{c_{m,\beta}(\tau-\sigma)}N I_N.
\end{aligned}
\tag{5}
\]

In particular, the trace of the response to a traceless source is zero at every time. This verifies explicitly that the scalar extension in (1) does not alter the physical response.

## Source and Yukawa bound

For a Hermitian source \(v=v_+-v_-\), positivity gives \(C(v_\pm)\ge0\). Applying the triangle inequality and (5) to its Jordan decomposition proves the pointwise and integrated bounds

\[
\boxed{
\|C(\tau,0)v\|_1
\le\frac{c_{m,\beta}(\tau)}N\|v\|_1,
\qquad
\int_0^\beta\|C(\tau,0)v\|_1\,d\tau
\le\frac{\|v\|_1}{Nm^2}.
}
\tag{6}
\]

These are valid for every Hermitian \(v\), including the required traceless sources. Complete positivity was proved on the full matrix algebra precisely so that this decomposition is legitimate; the cone of positive traceless matrices alone would give no such argument.

For the actual one-matrix Yukawa operator, with all physical fermions retained, the inherited exact norm and the triangle inequality for eigenvalue differences give

\[
\begin{aligned}
\|F_9(A)\|
&=8\sum_{i<j}|\lambda_i(A)-\lambda_j(A)|
\le8(N-1)\|A\|_1,\\
\int_0^\beta\|F_9(C(\tau,0)v)\|\,d\tau
&\le\frac{8(N-1)}{Nm^2}\|v\|_1
\le\frac8{m^2}\|v\|_1.
\end{aligned}
\tag{7}
\]

The formula extends to arbitrary Hermitian \(A\) because scalar matrices have zero commutator and therefore zero \(F_9\).

There is a sharper bound for the physical rank-one direction. Let \(P\) be a rank-one orthogonal projector and \(v=P-I_N/N\). Although \(\|v\|_1=2(1-1/N)\), its scalar part can be removed before estimating the Yukawa norm:

\[
\begin{gathered}
F_9(C(\tau,0)v)=F_9(C(\tau,0)P),
\qquad
C(\tau,0)P\ge0,\qquad
\operatorname{Tr}C(\tau,0)P=\frac{c_{m,\beta}(\tau)}N,\\
\boxed{
\int_0^\beta\|F_9(C(\tau,0)v)\|\,d\tau
\le\frac{8(N-1)}{Nm^2}\le\frac8{m^2}.
}
\end{gathered}
\tag{8}
\]

For a positive matrix, the sum of absolute eigenvalue differences is at most \((N-1)\) times its trace. This proves (8). Its first constant is sharp: when every frozen \(X_i\) vanishes and \(g=I_N\), the kernel is \(C(\tau,0)(A)=c_{m,\beta}(\tau)A/N\), and a rank-one \(P\) attains equality.

## Conditional Cameron–Martin identity

Let \(\mu_{X,g}\) be the centered bosonic conditional Gaussian measure of \(Y=X_9\), with the traceless covariance \(C\). For traceless Hermitian \(v\), put \(h_v(\tau)=C(\tau,0)v\) and \(q_v=\operatorname{Tr}[v\,C(0,0)v]\). For real \(s\) and every integrable functional for which the shifted expression is integrable, Gaussian translation gives

\[
\begin{aligned}
\mathbb E_{\mu_{X,g}}
\left[e^{s\operatorname{Tr}(vY(0))}\,\mathcal W(Y)\right]
&=e^{s^2q_v/2}\,
\mathbb E_{\mu_{X,g}}\left[\mathcal W(Y+s h_v)\right],\\
\mathcal W_F(Y)
&=\operatorname{Tr}_{\mathcal F}
\left[\rho_F(g)\,
\mathcal T\exp\!\left(-\int_0^\beta
\left[\sum_{i=1}^8F_i(X_i(\tau))+F_9(Y(\tau))\right]d\tau\right)\right],\\
\int_0^\beta\|sF_9(h_v(\tau))\|\,d\tau
&\le\frac{8|s|(N-1)}{Nm^2}
\qquad\text{if }v=P-I_N/N.
\end{aligned}
\tag{9}
\]

The [earlier equal-time estimate, equation (2)](single-trace-excess-response18.md#bosonic-conditional-calculation), also gives \(0\le q_v\le c_{m,\beta}(0)\operatorname{Tr}(v^2)/N\), where \(c_{m,\beta}(0)=\coth(\beta m/2)/(2m)\). Equivalently, the normalized kernel in (5) is unital, trace preserving, and completely positive, hence Hilbert–Schmidt contractive; the lower bound is covariance positivity. For \(v=P-I_N/N\), \(\operatorname{Tr}(v^2)=1-1/N\). Thus both the Gaussian scalar factor and the transported fermionic source retain their stated rank scaling.

The identity applies to the actual finite-rank fermionic functional \(\mathcal W_F\): its modulus grows at most exponentially in a constant times the path norm of \(Y\), and the positive-mass Gaussian has the needed integrability. The variance \(q_v\) is finite because the one-dimensional Green kernel is continuous.

The last line of (9) is a uniform pathwise operator-norm bound on the induced source inside the conditional fermionic evolution. It is not a comparison of normalized Gibbs traces. The holonomy-inserted, time-ordered fermionic trace need not be positive, so conditioning the bosonic paths does not yield a positive mixture to which a scalar ratio bound can be applied. Moreover, \(h_v\) depends on the complete frozen paths and their holonomy through the inverse \(\mathcal L^{-1}\); it is not supplied as a bounded time-local perturbation of the BFSS Hamiltonian. No such operator representation or normalized quantum conditional comparison has been established. The Green and current bounds therefore preserve the useful rank scaling without resolving the earlier fermionic normalization obstruction.
