# Quartic tilt insertion

This note proves a color-contracted fermion insertion bound with the rank scaling needed for the quartic potential of the full Yukawa tilt. It also gives two precise obstructions to obtaining the missing normalized estimate from generic analyticity arguments. These results passed an [independent review](quartic-tilt-review.md). The insertion bound alone does not control the normalized Duhamel integrals, so this note does not claim to have proved the quartic-energy estimate.

The [entry](../ENTRY.md), [complete problem](../input/problem.md), [correlated control](correlated-control.md), and [Gram entropy](gram-entropy.md) were read. Write \(d=N^2-1\), \(F(x)=\sum_{I,a}x_I^aB_{Ia}\), and \([t^a,t^b]=if^{abc}t^c\), with \(\operatorname{Tr}(t^at^b)=\delta_{ab}\). All fermion operators act on the full finite-dimensional BFSS fermion space; no change of gauge projection is made.

## Fundamental insertion

Define an operator on \(\mathbb C^N\otimes\mathcal F\) by

\[
D_I=\sum_a t^a\otimes B_{Ia}.
\]

Let \(\mathsf T\) denote transpose on the \(N\)-dimensional color factor only. Then

\[
\boxed{\qquad
\|D_I\|\le10(N-1),\qquad
\|D_I^{\mathsf T}\|\le10(N-1).
\qquad}
\tag{1}
\]

Here the second inequality is proved from the antifundamental representation; no boundedness claim for a general partial transpose is used.

To prove (1), recall the representation \(\mathcal R_k=\bigwedge(\mathbb C^k\otimes\mathfrak{sl}_N\mathbb C)\). Every weight \(\mu\) of this representation, expressed as a zero-sum vector in \(\mathbb R^N\), obeys

\[
-k(N-1)\le\mu_i\le k(N-1).
\tag{2}
\]

Indeed, each of the \(N-1\) roots involving a fixed index contributes a net occupation between \(-k\) and \(k\). This applies to every irreducible highest weight \(\lambda\) occurring in \(\mathcal R_k\).

Let \(Q^a\) be the generators of this representation. On an irreducible summand \(V_\lambda\), the interaction \(\sum_a t^a\otimes Q^a\) equals half the difference between the tensor-product Casimir and the Casimirs of its two factors. The fundamental tensor-product rule gives possible highest weights \(\lambda+\nu_i\), where \(\nu_i=\epsilon_i-N^{-1}(1,\ldots,1)\), whenever the result is dominant. With \(C_2(\lambda)=(\lambda,\lambda+2\rho)\), \(\rho_i=(N+1-2i)/2\), and \(C_2(\mathrm{fund})=d/N\), the corresponding interaction eigenvalue is

\[
\frac12\bigl[C_2(\lambda+\nu_i)-C_2(\lambda)-d/N\bigr]
=\lambda_i+1-i.
\]

Equation (2) therefore proves

\[
\left\|\sum_a t^a\otimes Q^a\right\|
\le(k+1)(N-1).
\tag{3}
\]

For the antifundamental factor the interaction eigenvalues are \(-\lambda_i+i-N\), with the same bound. Because its generators are \(-(t^a)^{\mathsf T}\), this also proves (3) with \(t^a\) replaced by \((t^a)^{\mathsf T}\).

For each fixed \(I\), the Clifford decomposition used in [Gram entropy](gram-entropy.md#color-casimir-bound) writes \(B_{Ia}=\pm(Q_+^a-Q_-^a)\), where each of the two commuting sectors carries \(\mathcal R_4\). Applying (3) to each sector and using the triangle inequality gives (1).

## Bilinear insertion

For an arbitrary bounded fermion operator \(M\), not necessarily self-adjoint, define

\[
C_c(M)=\sum_{a,b}f^{abc}B_{Ia}M B_{Jb}.
\]

Then

\[
\boxed{\qquad
\left\|\sum_c C_c(M)^*C_c(M)\right\|
\le4N[10(N-1)]^4\,\|M\|^2.
\qquad}
\tag{4}
\]

The proof keeps the color contraction before taking operator norms. Set

\[
\begin{aligned}
R&=\sum_c t^c\otimes C_c(M),\\
U&=D_I(1\otimes M)D_J,\\
W&=D_I^{\mathsf T}(1\otimes M)D_J^{\mathsf T}.
\end{aligned}
\]

The structure-constant identity gives exactly

\[
iR=U-W^{\mathsf T}.
\tag{5}
\]

Orthonormality of the color basis implies

\[
\operatorname{Tr}_{\mathbb C^N}R^*R
=\sum_c C_c(M)^*C_c(M).
\]

For any operator-valued color matrix \(W\),

\[
\operatorname{Tr}_{\mathbb C^N}(W^{\mathsf T})^*W^{\mathsf T}
=\operatorname{Tr}_{\mathbb C^N}W^*W.
\tag{6}
\]

This follows by writing either side as \(\sum_{i,j}W_{ij}^*W_{ij}\); it is an equality of fermion operators. Using \((U-V)^*(U-V)\preceq2U^*U+2V^*V\), positivity of partial trace, (1), and (6), one obtains

\[
\sum_c C_c(M)^*C_c(M)
\preceq4N[10(N-1)]^4\|M\|^2\,I_{\mathcal F},
\]

which proves (4).

In the Gaussian coordinates \(g_{Ia}=\sqrt{2N\omega}\,x_I^a\), put \(A_{Ia}=B_{Ia}/\sqrt{2N\omega}\). Equation (4) gives the useful form

\[
\left\|\sum_c
\left(\sum_{a,b}f^{abc}A_{Ia}M A_{Jb}\right)^*
\left(\sum_{a,b}f^{abc}A_{Ia}M A_{Jb}\right)
\right\|^{1/2}
\le\frac{100N^{3/2}}\omega\,\|M\|.
\tag{7}
\]

No singlet assumption on the input fermion vector is needed for (1)–(7).

## Normalization issue

The root investigation gives the exact Wick-ordering identity

\[
:V_B:
=V_B-\frac{4N}{\omega}r^2+\frac{9d}{\omega^2}.
\]

For the singlet mixture with \(L_N(\tau)=\log(Z_\tau/M_N)\), this yields

\[
\langle V_B\rangle_{\rho_\tau}
=\frac{9d}{\omega^2}
+\frac{2\tau}{\omega^2}L_N'(\tau)
+\langle:V_B:\rangle_{\rho_\tau}.
\tag{8}
\]

The first correction in (8) is already \(O(d\tau^2)\), by the established normalization bound. Integrating the last term by parts produces four spatial derivatives of \(e^{-\tau F}\), with two structure-constant contractions. Its overall coefficient scales as \(N(2N\omega)^{-4}\tau^4=O(\tau^4/N^3)\). Thus the \(O(N^5)\) squared insertion bound (4) has precisely the scaling needed for an \(O(N^2\tau^4)\) correction if one can control the remaining normalized exponential factors.

The qualification is essential. A Duhamel expansion places exponentials of \(F\) between the fermion insertions. Substituting \(M=e^{-s\tau F}\) into (4) costs its operator norm; that does not bound the result by the projected normalization \(Z_\tau\). The initial projection \(P_s\) commutes neither with \(F(x)\) nor with the inserted factors at a fixed \(x\). Consequently, cyclic full-trace bounds cannot be applied to this projected trace. Equation (4) resolves the color scaling of a bounded interleaving operator, while the relative normalization estimate remains open.

## Analytic-source obstruction

There are two rigorous limits on generic analytic arguments for this last step. These observations were checked in parallel by the cluster-expansion subagent.

First, a positive quartic source has no neighborhood of convergence. Define

\[
\mathcal Z_N(\tau,s)
=\mathbb E_\omega\left[
\operatorname{Tr}(P_s e^{-\tau F(x)})e^{sV_B(x)}\right].
\]

Gauge covariance of \(B_{Ia}\) gives \(P_sB_{Ia}P_s=0\). Scalar spectral Jensen, applied to each normalized singlet vector, therefore implies

\[
\operatorname{Tr}(P_s e^{-\tau F(x)})\ge M_N
\quad\text{for every }x\text{ and real }\tau.
\]

There is an open cone of noncommuting matrix configurations on which the homogeneous quartic \(V_B(x)\) is at least a positive multiple of \(|x|^4\). On this cone the factor \(e^{sV_B}\) defeats the Gaussian \(e^{-N\omega|x|^2}\) for every real \(s>0\). Hence

\[
\boxed{\quad \mathcal Z_N(\tau,s)=+\infty
\quad\text{for every real }\tau\text{ and }s>0.\quad}
\tag{9}
\]

The same conclusion applies to the pure vacuum tilt, whose pointwise weight is at least one. Thus an uncut, jointly analytic quartic-source partition function cannot justify a Cauchy estimate at \(s=0\). This does not rule out analyticity in \(\tau\) of one quartic insertion.

Second, the existing Gaussian operator bounds alone cannot supply a rank-independent zero-free disk for the tilt normalization. Here is an exact abstract counterexample. On \(\mathbb C^4\), let

\[
F(g)=\sqrt d\,g\,(\sigma_x\oplus0_2),
\qquad
P=\operatorname{diag}(1,0,1,0),
\qquad g\sim\mathcal N(0,1).
\]

Then \(PFP=0\), the Gaussian variance parameter is \(\|d(\sigma_x\oplus0_2)^2\|=d\), and all hypotheses of the Gaussian operator and Fock-number bounds hold. Nevertheless the entire normalization is

\[
\frac{\mathbb E\operatorname{Tr}(P e^{zF})}{\operatorname{Tr}P}
=\frac{1+e^{dz^2/2}}2.
\tag{10}
\]

Its nearest zeros obey \(z^2=\pm2\pi i/d\), so their modulus is \(\sqrt{2\pi/d}=O(N^{-1})\). Thus evenness, positivity on the real axis, vanishing initial compression, and the rank-scaled operator Gaussian bound do not imply a fixed analytic disk for the logarithm. This is not a counterexample to the BFSS quartic estimate; it proves that an additional property of the Clifford/color representation is necessary for that proposed analytic route.

The same example can be realized with a pure Gaussian fermion vacuum and a quadratic fermion operator. For four complex modes, let

\[
Q_1=c_1^*c_2^*+c_2c_1,\qquad
Q_2=c_3^*c_4^*+c_4c_3,\qquad
B=\frac{\sqrt d}{2}(Q_1+Q_2).
\]

The even operators \(Q_1,Q_2\) commute, \(\langle B\rangle_0=0\), and \(\|B^2\|=d\). Each pair vacuum has overlap \(\cosh(\sqrt d\,zg/2)\), so

\[
\mathbb E_g\langle0|e^{-zgB}|0\rangle
=\mathbb E_g\cosh^2\!\left(\frac{\sqrt d\,zg}{2}\right)
=\frac{1+e^{dz^2/2}}2.
\tag{11}
\]

Thus pure quasi-free structure by itself does not remove the shrinking analytic radius either. Actual adjoint-color information, beyond the existing covariance norm bound, is needed.

## Assessment

The result of this note is the exact color insertion estimate (4), together with its scaled version (7). It removes a spurious power of rank before normalization. Neither the pointwise spatial-Hessian assertion already disproved in [correlated control](correlated-control.md#spatial-hessian-obstruction), nor a generic analytic logarithm justified only by the existing Gaussian bounds, supplies the desired normalized expectation.

Subsequent work resolves that expectation by a different route. [Quartic transport](quartic-transport-bound.md) proves normalized spectral tails, while [normalized quartic control](normalized-quartic-control.md) combines a singlet Ward identity with degree-two Clifford conjugation and a Gaussian Poisson identity. It proves \(|\langle V_B\rangle-9d/\omega^2|\le2\cdot10^{11}d\tau^2/\omega^3\) for \(|\tau|\le\sqrt\omega/144\), with a sharper pure-vacuum constant. The fundamental and antifundamental bounds (1) are used directly in its color-row estimate. The source and zero-free counterexamples above remain valid limitations of the particular analytic shortcuts, not obstructions to this newer real-parameter proof.
