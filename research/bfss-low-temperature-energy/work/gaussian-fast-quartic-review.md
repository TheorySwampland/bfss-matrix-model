# Gaussian fast quartic review

The complete [Gaussian fast quartic control](gaussian-fast-quartic.md), [entry](../ENTRY.md), and [problem](../input/problem.md) were read. This is an independent audit by `/root/relative_heat_control/relative_window`. The frozen-fiber theorem passes with the stated numerical constants, domain, and rank dependence. No mathematical correction to the source note is required.

The audited assertion is

\[
\frac N2\int q(Y)^2\|\psi(Y)\|^2\,dY
\le128\epsilon^2\langle\psi,\mathcal K_\Omega\psi\rangle
+\frac{18(N^2-1)}{r^2}\|\psi\|^2,
\]

for vector-valued Dirichlet states in the normal-space cone \(\max_I\|Y_I\|_{\rm op}<\epsilon r\). The proof does not require bounded frequency ratios, a restriction on the fermion state, or any auxiliary-space dimension factor.

## Gaussian moment

The normal constraint removes the root-parallel spatial coordinate independently for the real and imaginary color coordinate of each positive root. Consequently the ambient covariance has the stated rootwise blocks

\[
\frac{1}{2N\omega_{ab}}
\bigl(1-\widehat\Delta_{ab}\widehat\Delta_{ab}^{\mathsf T}\bigr),
\]

with no covariance between distinct real root colors. Its operator bound is \(C\le c1\), \(c=(2Nr)^{-1}\). The potentially problematic nonzero spatial correlations therefore do not create a nonzero mean commutator: every contraction uses the same color twice, and \(f^{aac}=0\).

In the prescribed normalization \(\operatorname{Tr}(t^at^b)=\delta_{ab}\), the structure constants obey \(\sum_{a,b}f^{abc}f^{abd}=2N\delta_{cd}\). For each fixed \(I<J,c\), the symmetric quadratic-form matrix \(M_{IJ,c}\) has two cross-spatial blocks with the factor \(1/2\), so

\[
\operatorname{Tr}M_{IJ,c}^2
=\frac12\sum_{a,b}(f^{abc})^2=N.
\]

The mean-zero Gaussian quadratic variance is exactly \(2\operatorname{Tr}(CMCM)\). Since

\[
\operatorname{Tr}(CMCM)
=\|C^{1/2}MC^{1/2}\|_{\rm HS}^2
\le c^2\|M\|_{\rm HS}^2,
\]

the 36 spatial pairs and \(d=N^2-1\) color components give \(\mathbb E_\mu q^2\le72Nd c^2=18d/(Nr^2)\). The covariance may have a kernel in the ambient realization; the matrix inequality and Wick formula remain valid.

## Clipping and transport

The Lipschitz constant is correct. The elementary bound \(\|[A,B]\|_{\rm HS}\le2\|A\|_{\rm op}\|B\|_{\rm HS}\), followed by \(\|u+v\|^2\le2\|u\|^2+2\|v\|^2\), gives \(8a^2\) times the sum of the two squared variations for each spatial pair. Each of nine variations occurs in eight pairs. Thus the commutator tuple has derivative norm at most \(8a\), and so does its norm \(q\).

Spectral clipping is the orthogonal projection in the real Hilbert space of Hermitian matrices onto its closed operator-norm ball. It is therefore nonexpansive in Hilbert–Schmidt norm. The separate commutator contraction also holds: in an eigenbasis of Hermitian \(A\),

\[
\|[f_a(A),B]\|_{\rm HS}^2
=\sum_{i,j}|f_a(\lambda_i)-f_a(\lambda_j)|^2|B_{ij}|^2
\le\|[A,B]\|_{\rm HS}^2.
\]

Applying this argument to each of the two matrices proves \(\widetilde q\le q\). Clipping need not preserve tracelessness, zero diagonal, or the normal constraint. It defines a scalar Lipschitz function on the ambient space; only the restriction of this scalar function to the normal space is transported. Both probability measures and their transport coupling remain on the same normal space.

The cited primary paper was checked directly. [Ledoux, Nourdin, and Peccati, equation (1.1) on PDF page 2 and the Talagrand inequality on PDF page 4](https://arxiv.org/pdf/1403.5855) use \(D\le I/2\) and \(W_2^2\le2D\) for covariance-one Gaussian measure. A linear covariance transformation gives

\[
D(\nu\Vert\mu)\le2c\int|\nabla h|^2\,d\mu,
\qquad W_2(\nu,\mu)^2\le2cD(\nu\Vert\mu),
\]

where \(d\nu=h^2d\mu\) and \(\int h^2d\mu=1\). These inequalities are applied intrinsically on the nondegenerate normal space. For \(h=\|\psi/g\|\), the weak derivative bound for the norm and the exact oscillator ground-state transform give

\[
D(\nu\Vert\mu)\le\frac{2}{r}\langle\mathcal K_\Omega\rangle_\psi,
\qquad
W_2(\nu,\mu)^2\le\frac{2}{Nr^2}\langle\mathcal K_\Omega\rangle_\psi.
\]

Summing the auxiliary components before taking the scalar norm introduces no multiplicity factor. Zeros of this scalar norm are handled by the standard Sobolev approximation stated in the source note.

## Constant and domain

For a normalized state, Minkowski's inequality for an optimal transport coupling gives

\[
\sqrt{\langle q^2\rangle_\psi}
\le\sqrt{\frac{18d}{Nr^2}}
+8\sqrt2\,\epsilon
\sqrt{\frac{\langle\mathcal K_\Omega\rangle_\psi}{N}}.
\]

Squaring with the factor-two bound and multiplying by \(N/2\) gives exactly the constants 18 and 128. There is no missing factor from real versus complex root coordinates, from the Gaussian covariance, or from the probability normalization.

At fixed rank the cone is bounded in the underlying finite-dimensional normal space. Its Dirichlet domain is, by definition, the closure of compactly supported smooth states in the Dirichlet form norm. Zero extension is admissible. On this bounded cone the oscillator potential and quartic multiplication are bounded, so approximation gives convergence of the relevant forms and extends the inequality to the whole domain. Homogeneity removes normalization. Summing the vector estimate over a spectral decomposition proves the stated extension to positive mixed densities supported in the same Dirichlet subspace and having finite excitation energy.

## Scope

The conclusion is a genuine arbitrary-state, rank-uniform quartic estimate for the actual BFSS commutator polynomial in a frozen regular Cartan normal fiber. It supplies an \(O(d/r^2)\) scalar error while retaining a small numerical multiple of fast oscillator excitation. It establishes neither a comparison for the full pulled-back kinetic metric nor a global thermal trace bound. Normal-bundle connection, Jacobian, singular commuting strata, and global localization remain separate requirements, exactly as the source note states.
