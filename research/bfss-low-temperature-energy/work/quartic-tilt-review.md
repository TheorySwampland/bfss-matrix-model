# Quartic tilt review

The claims in [quartic tilt insertion](quartic-tilt-bound.md) pass independent review. The fundamental and antifundamental constants, the insertion estimate for arbitrary bounded interleaving operators, the partial-color-transpose identity, the Wick subtraction, and both analytic obstructions are correct. The result remains an insertion theorem: it does not establish the missing normalized quartic expectation for the full Yukawa tilt.

The current [entry](../ENTRY.md) and [complete problem](../input/problem.md) were read. Independent representation and CAR subchecks agreed with the derivations below. Write \(d=N^2-1\), \(F(x)=\sum_{I,a}x_I^aB_{Ia}\), and \(\sigma^2=(2N\omega)^{-1}\) for the Gaussian coordinate variance.

## Casimir normalization

Every weight \(\mu\) of \(\mathcal R_k=\Lambda(\mathbb C^k\otimes\mathfrak{sl}_N)\) has coordinates

\[
\mu_i=\sum_{j\ne i}(n_{ij}-n_{ji}),
\qquad 0\le n_{ij}\le k.
\]

The zero weights make no contribution. Therefore \(|\mu_i|\le k(N-1)\), including for the highest weight \(\lambda\) of any irreducible summand.

With \(\operatorname{Tr}(t^at^b)=\delta_{ab}\), the Casimir is \(C_2(\lambda)=(\lambda,\lambda+2\rho)\), roots have squared length two, and \(C_2(\mathrm{fund})=d/N\). Set \(\nu_i=e_i-N^{-1}\sum_je_j\). The fundamental and antifundamental are minuscule; their tensor products with \(V_\lambda\) have highest weights \(\lambda+\nu_i\) and \(\lambda-\nu_i\), respectively, retaining precisely the dominant choices. This rule is Corollary 30.7 and Example 30.8 in Etingof's [Fundamental and minuscule weights](https://ocw.mit.edu/courses/18-755-lie-groups-and-lie-algebras-ii-spring-2024/mit18_755_s24_lec04.pdf). It also follows directly by multiplying the Weyl alternant by \(\sum_i e^{\pm\nu_i}\): a non-dominant choice makes two coordinates of \(\lambda+\rho\pm\nu_i\) coincide and its alternant vanish.

The tensor-product Casimir has cross term \(2\sum_at^a\otimes Q^a\). Since \(\rho_i=(N+1-2i)/2\), the interaction eigenvalues are exactly

\[
\begin{aligned}
\frac12\left[C_2(\lambda+\nu_i)-C_2(\lambda)-\frac dN\right]
&=\lambda_i+1-i,\\
\frac12\left[C_2(\lambda-\nu_i)-C_2(\lambda)-\frac dN\right]
&=-\lambda_i+i-N.
\end{aligned}
\tag{1}
\]

Their absolute values are at most \((k+1)(N-1)\). The antifundamental generators are \(-(t^a)^{\mathsf T}\); the minus sign changes eigenvalues but not the norm. Consequently,

\[
\left\|\sum_at^a\otimes Q^a\right\|,
\quad
\left\|\sum_a(t^a)^{\mathsf T}\otimes Q^a\right\|
\le(k+1)(N-1).
\tag{2}
\]

No small-rank exception occurs. At \(N=2\), a spin-\(j\) summand has \(\lambda=(j,-j)\); the fundamental interaction eigenvalues are \(j\) and \(-j-1\), as expected with the stated generator normalization. For \(k\ge1\), the bound (2) is sharp on \(\mathcal R_k\): the weight \(2k\rho\) is a highest weight, obtained by filling every positive-root mode in every species, and the fundamental choice \(i=N\) attains \(-(k+1)(N-1)\).

The problem's Yukawa coefficient is

\[
B_{Ia}=\frac i2f^{abc}\Gamma^I_{\alpha\beta}
\psi_\alpha^b\psi_\beta^c.
\]

Diagonalizing \(\Gamma^I\) leaves eight real flavors in each sign sector. The gauge generator of a real-flavor sector is \(Q^a=-(i/2)f^{abc}\sum_r\psi_r^b\psi_r^c\). Pairing two real flavors into \(c=(\psi_1+i\psi_2)/\sqrt2\) gives

\[
Q^a=-if^{abc}c_b^{\dagger}c_c,
\]

without a normal-order constant or an additional factor. Each sign sector therefore carries \(\mathcal R_4\), and \(B_{Ia}=-(Q_+^a-Q_-^a)\). Equation (2) and the triangle inequality prove

\[
\boxed{\|D_I\|,\ \|D_I^{\mathsf T}\|\le10(N-1),
\qquad D_I=\sum_at^a\otimes B_{Ia}.}
\tag{3}
\]

This use of the antifundamental representation is necessary; partial transpose does not preserve the general operator norm.

## Bounded insertion

For an arbitrary bounded fermion operator \(M\), write

\[
C_c(M)=\sum_{a,b}f^{abc}B_{Ia}MB_{Jb},\qquad
R=\sum_ct^c\otimes C_c(M).
\]

Define \(U=D_I(1\otimes M)D_J\) and \(W=D_I^{\mathsf T}(1\otimes M)D_J^{\mathsf T}\). Direct expansion, without any rule asserting that partial transpose reverses a full operator product, gives

\[
\begin{aligned}
U&=\sum_{a,b}t^at^b\otimes B_{Ia}MB_{Jb},\\
W^{\mathsf T}&=\sum_{a,b}t^bt^a\otimes B_{Ia}MB_{Jb}.
\end{aligned}
\]

Thus \(U-W^{\mathsf T}=iR\), with the fermion-factor order unchanged. Orthonormality of the color generators gives

\[
\operatorname{Tr}_{\mathbb C^N}R^{\dagger}R
=\sum_cC_c(M)^{\dagger}C_c(M).
\tag{4}
\]

For any operator-valued color matrix \(W=(W_{ij})\), both relevant partial traces equal the same fermion operator:

\[
\operatorname{Tr}_{\mathbb C^N}(W^{\mathsf T})^{\dagger}W^{\mathsf T}
=\sum_{i,j}W_{ij}^{\dagger}W_{ij}
=\operatorname{Tr}_{\mathbb C^N}W^{\dagger}W.
\tag{5}
\]

This identity requires no commutativity of the blocks. Put \(h=10(N-1)\). The positive-operator inequality \((U-V)^{\dagger}(U-V)\preceq2U^{\dagger}U+2V^{\dagger}V\), followed by positive partial trace and (5), yields

\[
\begin{aligned}
\sum_cC_c(M)^{\dagger}C_c(M)
&\preceq2\operatorname{Tr}_{\mathbb C^N}U^{\dagger}U
+2\operatorname{Tr}_{\mathbb C^N}W^{\dagger}W\\
&\preceq4Nh^4\|M\|^2\,1.
\end{aligned}
\tag{6}
\]

The bound therefore applies to every bounded \(M\), including non-self-adjoint \(M\), on the full fermion space. No singlet property or relation between the spatial labels \(I,J\) is used.

For \(A_{Ia}=B_{Ia}/\sqrt{2N\omega}\), the exact constant obtained from (6) is

\[
\left\|\sum_c
\left(\sum_{a,b}f^{abc}A_{Ia}MA_{Jb}\right)^{\dagger}
\left(\sum_{a,b}f^{abc}A_{Ia}MA_{Jb}\right)
\right\|^{1/2}
\le\frac{100(N-1)^2}{\sqrt N\,\omega}\|M\|
\le\frac{100N^{3/2}}\omega\|M\|.
\tag{7}
\]

This confirms both the coefficient and the claimed power of rank. A purely typographical identity factor after equation (6) was corrected in the source note; there is no associated mathematical defect.

## Wick subtraction

For the centered Gaussian with coordinate variance \(\sigma^2\), Wick ordering a polynomial is the finite operator \(e^{-\sigma^2\Delta/2}\). Each unordered spatial pair contributes

\[
V_{IJ}=\frac N2\|[X_I,X_J]\|_{\rm HS}^2.
\]

Differentiating twice in the coordinates of \(X_I\), and using \(f^{abc}f^{ab'c}=2N\delta_{bb'}\), gives \(\Delta_{X_I}V_{IJ}=2N^2\operatorname{Tr}X_J^2\). Each matrix appears in eight pairs, hence

\[
\Delta V_B=16N^2r^2,
\qquad
\Delta^2V_B=16N^2\cdot2(9d)=288N^2d.
\tag{8}
\]

All higher Laplacians vanish. Inserting \(\sigma^2=(2N\omega)^{-1}\) gives exactly

\[
\boxed{:V_B:
=V_B-\frac{4N}{\omega}r^2+\frac{9d}{\omega^2}.}
\tag{9}
\]

The same constants follow by subtracting the two single contractions and adding the double contraction in each monomial \(x_I^ax_J^bx_I^{a'}x_J^{b'}\), then summing the 72 ordered unequal pairs. In particular the double contraction recovers the unperturbed expectation \(9d/\omega^2\).

The established radius identity \(\langle r^2\rangle=(9d+\tau L_N'(\tau))/(2N\omega)\) therefore yields

\[
\boxed{
\langle V_B\rangle_{\rho_\tau}
=\frac{9d}{\omega^2}
+\frac{2\tau}{\omega^2}L_N'(\tau)
+\langle:V_B:\rangle_{\rho_\tau}.}
\tag{10}
\]

For \(\tau\ge0\), the middle correction is at most \(480\tau^2d/\omega^3\), by the [Gram estimate](gram-entropy.md#normalized-moment). Evenness gives the corresponding statement for negative \(\tau\). Thus it is \(O(d\tau^2)\) when \(\omega\) is fixed.

Four Gaussian integrations by parts on the Wick-ordered remainder supply \(\sigma^8=(2N\omega)^{-4}\), in addition to the original quartic coefficient proportional to \(N\) and four powers of \(\tau\). The resulting factor \(O(\tau^4/N^3)\) is compatible with the \(O(N^5)\) squared insertion bound, giving the advertised possible \(O(N^2\tau^4)\) scale. This scaling check is conditional on a further relative bound for the intervening exponentials.

## Analytic obstruction

For every real \(\tau\), gauge covariance gives \(P_sB_{Ia}P_s=0\). For a unit vector \(\chi\) in the singlet range, scalar Jensen applied to its spectral measure gives

\[
\langle\chi,e^{-\tau F(x)}\chi\rangle
\ge e^{-\tau\langle\chi,F(x)\chi\rangle}=1.
\]

Summation over a singlet orthonormal basis proves the pointwise weight bound by \(M_N\). For \(N\ge2\), choose two noncommuting traceless matrices and set the other spatial matrices to zero. Continuity gives an open angular cone around this configuration on which \(V_B(x)\ge c|x|^4\). Its angular measure is positive. Therefore for every \(s>0\), the source integral contains a divergent radial integral bounded below by a positive multiple of

\[
\int_R^\infty r^{9d-1}e^{sc r^4-N\omega r^2}\,dr.
\]

The positive quartic-source partition function is infinite for all real \(\tau\) and \(s>0\). The same argument applies to a pure singlet vacuum. This excludes an uncut two-sided analytic source neighborhood at \(s=0\); it does not exclude analyticity in \(\tau\) of a single quartic insertion.

The abstract four-dimensional example also checks exactly. With \(F(g)=\sqrt d\,g(\sigma_x\oplus0_2)\) and \(P=\operatorname{diag}(1,0,1,0)\),

\[
PFP=0,\qquad
\left\|d(\sigma_x\oplus0_2)^2\right\|=d,
\qquad
\frac{\mathbb E\operatorname{Tr}(Pe^{zF})}{\operatorname{Tr}P}
=\frac{1+e^{dz^2/2}}2.
\tag{11}
\]

Its zeros satisfy \(z^2=2\pi i(2\ell+1)/d\). There are four nearest zeros, all at radius \(\sqrt{2\pi/d}\), which shrinks as \(N^{-1}\) for \(d=N^2-1\). The scalar normalization logarithm therefore has no rank-independent zero-free disk under these assumptions. This should not be confused with a statement about the compressed Gram matrix: in this example that matrix is \(\operatorname{diag}(e^{dz^2/2},1)\), which is invertible everywhere.

For the pure Gaussian realization, each operator \(Q_1=c_1^{\dagger}c_2^{\dagger}+c_2c_1\) and \(Q_2=c_3^{\dagger}c_4^{\dagger}+c_4c_3\) acts as \(\sigma_x\) on its pair's vacuum/full subspace and vanishes on its odd subspace. They commute because they are even operators on disjoint modes. Thus, for \(B=\sqrt d(Q_1+Q_2)/2\),

\[
\langle B\rangle_0=0,\qquad \|B^2\|=d,
\qquad
\langle0|e^{-zgB}|0\rangle
=\cosh^2\left(\frac{\sqrt d\,zg}{2}\right).
\]

Gaussian averaging again gives (11). The initial vacuum is a pure quasi-free state and \(B\) is quadratic, so these properties do not by themselves cure the shrinking scalar analytic radius. This example is not a BFSS counterexample; it establishes only the insufficiency of the listed abstract assumptions.

## Remaining normalization

The Duhamel derivatives place exponentials between the color-contracted fermion factors. Applying (6) with \(M=e^{-s\tau F(x)}\) introduces \(\|e^{-s\tau F(x)}\|\), which has no established relative bound by the projected normalization. At fixed \(x\), \(P_s\) need not commute with either \(F(x)\) or the insertions. The insertion theorem does not supply that missing comparison.

The review confirms the insertion theorem and both limitations of generic analytic routes. That theorem alone did not resolve the normalized full-tilt quartic expectation. The subsequent [transport and Ward proof](normalized-quartic-control.md), independently checked in [quartic transport review](quartic-transport-review.md), resolves it on a rank-independent real tilt interval using the reviewed fundamental representation bound.
