# Normal-fiber comparison review

This is an independent audit of [normal-fiber supersymmetric comparison](normal-fiber-completion.md), including its input from [Gaussian fast quartic control](gaussian-fast-quartic.md). The complete [entry](../ENTRY.md) and [problem](../input/problem.md) were read. The audit checks the manuscript's actual frozen operator and complete fermion factor; it does not replace them with a vacuum restriction.

**Result:** the exact identity, all-state excitation comparison, constants, Dirichlet domain passage, and frozen heat estimates pass. No substantive correction is required in the reviewed source. The distinction between a frozen-fiber theorem and a complete BFSS heat theorem is essential and is stated correctly.

A separate fermion audit independently passed the coefficient Casimir, orthogonal normal restriction, square completion, constant 978, Cartan multiplicity, and complete root trace product after reading the full source. It found no omitted modes or normalization defect.

## Normalization and exact identity

There are sixteen orthonormal real normal coordinates per positive root. For the prescribed Hamiltonian, the frozen kinetic term is \(-\Delta_Y/(2N)\), and the scalar potential is \(N\|L_DY+Q(Y)\|^2/2\). On the root-normal space the wedge identity is \(L_D^*L_D=\Omega^2\), with frequency \(\omega_{ab}=|\Delta_{ab}|\). Thus the bosonic zero-point energy is exactly

\[
E_{\rm B}=\frac12\operatorname{Tr}\Omega
=8\sum_{a<b}\omega_{ab}.
\]

The real two-form norm and the Hermitian coordinate norm have compatible factors of two. In particular, the use of orthonormal real root coordinates, rather than raw complex entries, is necessary for this normalization.

The divergence-free statement follows root by root. The off-diagonal component \(Q_{ab}\) contains only products through a third index \(c\ne a,b\), because the normal tuple has zero diagonal. It contains no coordinate of the root pair \(ab,ba\). The constant map \(U^*\), where \(U=L_D\Omega^{-1}\), acts within each root. Spatial restriction to \(\Delta_{ab}^{\perp}\) also acts within that root. Hence every diagonal derivative in \(\operatorname{div}b\), for \(b=U^*Q\), vanishes separately.

Orthogonal projection gives

\[
\|L_DY+Q\|^2
=|\Omega Y+b|^2+\|(1-UU^*)Q\|^2.
\]

Together with the zero divergence, integration by parts therefore gives exactly

\[
H_{\rm B}-E_{\rm B}
=\frac1{2N}\sum_j
\bigl(\partial_j+N(\Omega Y+b)_j\bigr)^*
\bigl(\partial_j+N(\Omega Y+b)_j\bigr)
+\frac N2\|(1-UU^*)Q\|^2.
\]

The Cartan part of \(Q\) is retained in the last term. No cubic term has been omitted. No canonical commutation relation for these nonlinear first-order operators is used.

The equality holds first on compactly supported smooth functions. Adding a fixed scalar to either side gives identical nonnegative core form norms, so their Friedrichs closures agree. The same argument on \(C_c^\infty(\mathcal O)\) proves the Dirichlet version for an arbitrary open subdomain \(\mathcal O\). The unrestricted exact identity and the subsequent small-cone comparison have distinct scopes.

## Gaussian input

The reference Gaussian covariance is \((2N\Omega)^{-1}\) on the intrinsic normal space. Its ambient covariance is diagonal in real root color, with spatial covariance proportional to the projection onto \(\Delta_{ab}^{\perp}\). Although distinct spatial components need not be independent, each commutator has mean zero because every surviving contraction has identical color indices and is multiplied by \(f^{aac}=0\).

For a fixed spatial pair and output color, write the commutator coefficient as \(Y^TMY\), with symmetric cross-spatial blocks. The normalization \(\sum_{ab}(f^{abc})^2=2N\) gives \(\operatorname{Tr}M^2=N\). If \(C\le(2N\rho)^{-1}1\), then

\[
\mathbb E(Y^TMY)^2
=2\operatorname{Tr}(CMCM)
\le\frac1{2N\rho^2}.
\]

Summing the 36 spatial pairs and \(d=N^2-1\) output colors gives

\[
\mathbb E_\mu\|Q\|^2\le\frac{18d}{N\rho^2}.
\]

This argument uses the actual covariance and remains valid when its ambient realization is degenerate.

The clipping and transport proof was also checked. On the operator-norm cone of radius \(a\), the commutator norm is \(8a\)-Lipschitz. Spectral clipping is nonexpansive for the Hilbert–Schmidt metric and decreases each pairwise commutator norm, so it gives a global scalar extension with the same Lipschitz constant and with no larger Gaussian second moment. Clipping need not preserve the normal constraint.

The oscillator ground-state transform and the Gaussian logarithmic Sobolev and transport constants give

\[
W_2(\nu,\mu)^2
\le\frac{2}{N\rho^2}\langle N_{\rm b}\rangle.
\]

Minkowski followed by \((x+y)^2\le2x^2+2y^2\) consequently gives the required estimate

\[
\frac N2\langle\|Q\|^2\rangle
\le128\varepsilon^2\langle N_{\rm b}\rangle
+\frac{18d}{\rho^2}\|\Psi\|^2.
\]

The constants are independent of the auxiliary Hilbert-space dimension and of all frequency ratios. For vector-valued functions the scalar density is \(\|\Psi/g\|^2\); the weak derivative inequality for its square root supplies the same bound. On the bounded cone, compactly supported Dirichlet approximation extends the inequality without a boundary term.

## Excitation and fermion coefficient

Let \(K=H_{\rm B}-E_{\rm B}\), and distinguish the quadratic vector \(b\) from the ordinary excitation energy \(N_{\rm b}\). Since \(a=A-Nb\) as a vector identity,

\[
\langle N_{\rm b}\rangle
\le2\langle K\rangle+N\langle\|Q\|^2\rangle.
\]

Inserting the Gaussian estimate and dividing by two gives exactly

\[
K\ge\left(\frac12-128\varepsilon^2\right)N_{\rm b}
-\frac{18d}{\rho^2}.
\]

This is a comparison with the ordinary oscillator energy, not an inferred spectral property of the nonlinear operators.

The coefficient input \(\sum_{I,a}B_{Ia}^2\le240Nd\) has the normalization of the problem. For each spatial gamma matrix, the positive and negative eigenspaces each contain eight real adjoint fermion species. Their gauge generators act on four complex adjoint species, whose Casimir is at most \(20Nd/3\). Applying \((Q_+-Q_-)^2\le2Q_+^2+2Q_-^2\) after summation gives \(80Nd/3\) for that spatial index, and summing nine indices gives \(240Nd\).

Orthogonal restriction to the normal coefficient family cannot increase the summed square. To check this without commutativity, complete the real normal basis to an ambient orthonormal basis. Orthogonality preserves the total summed square algebraically, and the omitted square terms are positive.

For \(C_j=B_j/\omega_j\), direct expansion gives

\[
\delta N_{\rm b}+F_1
+\frac1{2N\delta}\sum_jC_j^2
=\frac1{2N}\sum_j
(\sqrt\delta\,a_j+\delta^{-1/2}C_j)^*
(\sqrt\delta\,a_j+\delta^{-1/2}C_j).
\]

The cross term is \(F_1\) because \(a_j+a_j^*=2N\omega_jY_j\); the scalar bosonic operators commute with the fermion matrices. Thus

\[
F_1\ge-\delta N_{\rm b}
-\frac{120d}{\delta\rho^2}.
\]

At \(\varepsilon=1/32\) and \(\delta=1/8\), the retained coefficient is \(1/2-1/8-1/8=1/4\), and the scalar cost is \(18+960=978\). Hence the claimed comparison is correct:

\[
H_{\rm B}+F_0+F_1
\ge\frac14N_{\rm b}+F_{\rm exc}
-\frac{978d}{\rho^2}
\ge\frac14H_{\rm fast}^{(0)}
-\frac{978d}{\rho^2}.
\]

The manuscript correctly records the additional indefinite quadratic fermion term that would arise from completing fermion squares with the nonlinear \(A_j\). Its proof avoids that invalid shortcut.

## Heat trace and domain

At fixed \(N,D,\rho\), the operator-norm cone is a bounded open subset of the finite-dimensional normal space. All polynomial matrix potentials are bounded on its closure. The Dirichlet realization therefore has the standard \(H_0^1\) form domain and compact resolvent. No regularity of the cone boundary beyond the definition of the Friedrichs Dirichlet form is needed for the compact embedding.

The all-state form inequality first compares the physical cone operator with the Dirichlet oscillator on that same cone. Extending Dirichlet functions by zero then compares its eigenvalues with the full-space oscillator eigenvalues. These two min–max steps have the stated trace direction. They do not use operator monotonicity of the exponential.

Every root contributes sixteen bosonic excitation modes and sixteen fermionic excitation modes of frequency \(\omega_{ab}\). The unexcited root fermion state is unique, while the Cartan fermions contribute \(256^{N-1}\). Accordingly,

\[
\operatorname{Tr}
e^{-(\beta/4)H_{\rm fast}^{(0)}}
=
256^{N-1}\prod_{a<b}
\left(
\frac{1+e^{-\beta\omega_{ab}/4}}
{1-e^{-\beta\omega_{ab}/4}}
\right)^{16}
=
256^{N-1}\prod_{a<b}
\coth(\beta\omega_{ab}/8)^{16}.
\]

This proves the manuscript's equation (24), including its factor of eight in the hyperbolic-cotangent argument. Dividing the logarithm by \(N^2\), using \(d/N^2\le1\) and \(16\binom N2/N^2\le8\), gives equation (25). Adding a nonnegative scalar mass term preserves the upper heat estimate by the same min–max argument.

## Scope

The result is uniform over frozen regular commuting backgrounds with a fixed lower root gap. It keeps arbitrary root directions, unequal frequencies, all normal cubic and quartic interactions, and the full fermion space.

The proof does not compare the full configuration-space kinetic metric, the normal-bundle connection, the gauge Jacobian, or collision strata. It does not supply a global singlet heat estimate, a thermal mass-removal upper bound, or any prescribed large-rank limit. These exclusions are correctly stated in the source and remain part of the conclusion of this audit.
