# Offblock Yukawa square

The sum of squared Yukawa coefficients on an arbitrary offblock normal subspace is bounded by the number of offblock color directions times the rank, uniformly over every partition. This improves the full-color Casimir bound when one block contains most colors. Completing bosonic annihilation squares then controls the entire linear offblock Yukawa interaction with no oscillator-vacuum remainder.

The [entry](../ENTRY.md), [input authority](../input/README.md), and [question](../input/21-bfss-low-temperature-energy.md) were read in full. The Markdown style skill was applied. This is a new algebraic deduction without independent review. It applies before imposing Gauss' law and retains the complete sixteen-real-fermion adjoint module. The final oscillator statement is a fixed-fiber comparison; moving-coordinate kinetic terms remain separate.

## Statement

Let \(n\ge2\), and split the color space into blocks of positive sizes \(n_1,\ldots,n_k\), with \(\sum_i n_i=n\). In the prescribed trace-orthonormal Hermitian convention, put

\[
\mathfrak{su}(n)=\mathfrak h_{\mathrm{ss}}\oplus\mathfrak z\oplus\mathfrak m,
\qquad
\mathfrak h_{\mathrm{ss}}=\bigoplus_i\mathfrak{su}(n_i),
\qquad
\Delta=\dim_{\mathbb R}\mathfrak m=n^2-\sum_i n_i^2.
\tag{1}
\]

Here \(\mathfrak z\) consists of the traceless block-scalar matrices, and \(\mathfrak m\) consists of the offblock Hermitian matrices. Write \([t^a,t^b]=if^{abc}t^c\), and let \(\{\psi_\alpha^a,\psi_\beta^b\}=\delta_{\alpha\beta}\delta_{ab}\). Define self-adjoint coefficients

\[
B_{Ia}=\frac i2\sum_{b,c,\alpha,\beta}
f^{abc}\Gamma^I_{\alpha\beta}\psi_\alpha^b\psi_\beta^c,
\qquad
B(e)=\sum_{I,a}e_{Ia}B_{Ia}.
\tag{2}
\]

The overall sign of every coefficient is immaterial to the bound. If \(P\) is any real orthogonal projection whose range lies in \(\mathbb R^9\otimes\mathfrak m\), and \(e_\mu\) is an orthonormal basis of its range, then

\[
\boxed{
S_P:=\sum_\mu B(e_\mu)^2
\preceq8064\,n\Delta\,1.
}
\tag{3}
\]

In particular, (3) covers the \(8\Delta\)-dimensional fast normal space at a regular scalar-center block configuration. No lower bound on the individual block sizes is required. A sharper partition-dependent bound appears in (15).

## One real spin flavor

For one set of adjoint Majoranas \(\chi^a\), put

\[
q_a=-\frac i2f^{abc}\chi^b\chi^c.
\tag{4}
\]

These are the spin lifts of the adjoint gauge generators, with the sign chosen so their commutator has the same convention as that of the Hermitian matrices. The opposite common sign gives identical square bounds. The standard scalar Casimir identity in this normalization is

\[
\sum_{a\in\mathfrak{su}(r)}q_a^2
=\frac{r(r^2-1)}4\,1
\tag{5}
\]

on the spin module of the real adjoint representation. We also need the representation behind this identity, rather than only its scalar value. If \(\rho_r\) is the Weyl half-sum of positive roots, that spin module is a sum of copies of \(V_{\rho_r}\).

For completeness, this follows directly from its torus character. The positive adjoint roots supply the factors

\[
\prod_{\alpha>0}(e^{\alpha/2}+e^{-\alpha/2})
=e^{\rho_r}\prod_{\alpha>0}(1+e^{-\alpha})
=\chi_{\rho_r}.
\tag{6}
\]

The last equality is the Weyl character formula at highest weight \(\rho_r\), obtained by dividing the Weyl denominator at twice the torus argument by the ordinary denominator. The \(r-1\) zero weights supply only a constant multiplicity. If a Clifford parity decomposition is used, its gauge constituents still have this same highest weight. This proves the stated representation fact and also gives (5), since \(C(\rho_r)=3\lVert\rho_r\rVert^2=r(r^2-1)/4\) in the trace convention.

The only tensor-product estimate needed below is

\[
\boxed{
\left\lVert\sum_a q_a\otimes t_a\right\rVert
\le\frac32(r-1)
}
\tag{7}
\]

on \(V_{\rho_r}\otimes\mathbb C^r\), and likewise for the antifundamental. Here \(\operatorname{Tr}(t_at_b)=\delta_{ab}\). The bound is exact for the fundamental when \(r\ge2\).

To derive it, write the weight coordinates as \((\rho_r)_j=(r+1-2j)/2\). Tensoring with the fundamental gives the \(r\) highest weights
\(\rho_r+\mu_j\), where \(\mu_j=e_j-r^{-1}(1,\ldots,1)\); all are dominant. This is the one-box tensor rule, also obtained by multiplying the Weyl alternant by \(\sum_j e^{\mu_j}\). Since \(C(\lambda)=\lVert\lambda\rVert^2+2\langle\rho_r,\lambda\rangle\) and \(C(\mathrm{fund})=r-r^{-1}\), the coupling eigenvalues are

\[
\frac12\bigl[C(\rho_r+\mu_j)-C(\rho_r)-C(\mathrm{fund})\bigr]
=\frac{r+3-4j}{2},
\qquad1\le j\le r.
\tag{8}
\]

Their largest absolute value is \(3(r-1)/2\). Duality preserves \(V_{\rho_r}\), and conjugates the fundamental to the antifundamental, giving the same bound there. Blocks of size one have no semisimple generators and contribute zero.

## Partial Casimir

Split the Majoranas according to (1). For a generator in the \(i\)-th semisimple block, its action decomposes as

\[
q_a=q_a^{\mathrm{int}}+q_a^{\mathrm{cross}}.
\tag{9}
\]

The two terms act on disjoint Clifford factors and commute. The internal term uses only the \(\mathfrak{su}(n_i)\) Majoranas; the central block-scalar Majoranas are inert under this semisimple block. Thus \(q^{\mathrm{int}}\) is a sum of copies of \(V_{\rho_{n_i}}\), and its scalar Casimir is (5).

Choose a complex polarization of the offblock real space,

\[
W=\bigoplus_{i<j}\operatorname{Hom}(\mathbb C^{n_j},\mathbb C^{n_i}),
\qquad
\dim_{\mathbb C}W=\Delta/2.
\tag{10}
\]

Its spin module is \(\Lambda W\) with the usual half-determinant character. That character is trivial on \(\mathfrak h_{\mathrm{ss}}\), so \(q^{\mathrm{cross}}\) is ordinary exterior second quantization on each semisimple block. The factors involving block \(i\) consist of \(n-n_i\) fundamental or antifundamental copies, with one-particle dimension \(n_i(n-n_i)\). Every other offblock factor is trivial for that block.

On its \(p\)-particle sector, \(\sum_a q_a^{\mathrm{int}}q_a^{\mathrm{cross}}\) is the sum of \(p\) one-particle coupling operators from (7), restricted to the exterior subspace. The triangle inequality on the unsymmetrized tensor space, followed by restriction, therefore gives

\[
\left\lVert\sum_{a\in\mathfrak{su}(n_i)}
q_a^{\mathrm{int}}q_a^{\mathrm{cross}}\right\rVert
\le\frac32(n_i-1)n_i(n-n_i).
\tag{11}
\]

This is an operator norm statement on the complete joint module. It does not assume a product density matrix or factorization of any fermion expectation. Possible Clifford parity factors do not alter the even generator actions used in (9)–(11).

Subtract the block-diagonal generator squares from the full scalar Casimir. Discard only the nonnegative \(\mathfrak z\) Casimir and the nonnegative squares of \(q^{\mathrm{cross}}\). Equations (5), (9), and (11) give

\[
\begin{aligned}
\sum_{a\in\mathfrak m}q_a^2
&\preceq D(n_1,\ldots,n_k)\,1,\\
D(n_1,\ldots,n_k)
&:=\frac{n^3-\sum_i n_i^3}{4}
+3\sum_i n_i(n_i-1)(n-n_i).
\end{aligned}
\tag{12}
\]

Both terms have the desired rank-defect scale:

\[
\begin{aligned}
n^3-\sum_i n_i^3
&=\sum_i n_i(n-n_i)(n+n_i)\le2n\Delta,\\
\sum_i n_i(n_i-1)(n-n_i)&\le n\Delta.
\end{aligned}
\tag{13}
\]

Consequently \(D\le(7/2)n\Delta\). The result is also consistent with the full scalar upper bound \(n(n^2-1)/4\); either may be used. For a single block, \(\Delta=D=0\), as required.

## Sixteen fermions and nine directions

For each fixed spatial axis \(I\), orthogonally diagonalize the real symmetric matrix \(\Gamma^I\), whose eigenvalues are \(\pm1\). The corresponding orthogonal transformation of the sixteen Majorana flavors gives

\[
B_{Ia}=-\sum_{\alpha=1}^{16}\varepsilon_\alpha q_{\alpha a},
\qquad \varepsilon_\alpha\in\{-1,1\}.
\tag{14}
\]

The vector Cauchy–Schwarz inequality gives \(B_{Ia}^2\preceq16\sum_\alpha q_{\alpha a}^2\) as quadratic forms. Summing over offblock color indices and using (12) for each flavor proves

\[
\boxed{
S_P\preceq\sum_{I=1}^9\sum_{a\in\mathfrak m}B_{Ia}^2
\preceq2304\,D(n_1,\ldots,n_k)\,1
\preceq8064\,n\Delta\,1.
}
\tag{15}
\]

The first inequality follows by extending \(e_\mu\) to an orthonormal basis of \(\mathbb R^9\otimes\mathfrak m\). The omitted contribution is a sum of self-adjoint squares. Thus no commutativity of different coefficients, nor alignment of the normal projection with the nine individual axes, is assumed.

## Oscillator completion

Let the ambient Hamiltonian rank be \(N\ge n\). On a fixed orthonormal fast coordinate fiber with positive frequencies \(\omega_\mu\ge g>0\), set

\[
K_b=\sum_\mu\left[
\frac{p_\mu^2}{2N}+
\frac{N\omega_\mu^2y_\mu^2}{2}
-\frac{\omega_\mu}{2}\right]
=\sum_\mu\omega_\mu a_\mu^\dagger a_\mu,
\qquad
F_Y=\sum_\mu y_\mu B(e_\mu).
\tag{16}
\]

The coefficients act only on the fermions and commute with every fast bosonic creation and annihilation operator. For any \(\eta>0\), the exact square completion is

\[
\begin{aligned}
\eta K_b+F_Y
={}&\sum_\mu\eta\omega_\mu
\left(a_\mu^\dagger+
\frac{B(e_\mu)}{\eta\sqrt{2N}\,\omega_\mu^{3/2}}\right)
\left(a_\mu+
\frac{B(e_\mu)}{\eta\sqrt{2N}\,\omega_\mu^{3/2}}\right)\\
&-\sum_\mu\frac{B(e_\mu)^2}{2N\eta\omega_\mu^2}.
\end{aligned}
\tag{17}
\]

Each first-line summand is positive. Different fermion coefficients need not commute because no cross-mode square is formed. Equations (15)–(17) imply the fixed-fiber form bound

\[
\boxed{
F_Y\succeq-\eta K_b
-\frac{1152\,D(n_1,\ldots,n_k)}{N\eta g^2}
\succeq-\eta K_b
-\frac{4032\,n\Delta}{N\eta g^2}.
}
\tag{18}
\]

The same conclusion holds for a real positive oscillator-frequency matrix after orthogonal diagonalization, provided its smallest frequency is at least \(g\). The comparison holds on the full fermion module and hence on any physical restriction where the displayed bosonic and fermionic forms are defined. It introduces no scalar \(g^{-1/2}\) vacuum allowance.

## Scope

The rank defect in (18) is \(n\Delta/N\), including the inherited ambient kinetic normalization. This supplies the missing algebraic input for a recursive offblock oscillator budget even when the smaller side of a split has only one color. It does not assert that an interacting local chart has already been reduced to (16). Its complete metric, moving frame, Gauss constraint, nonlinear interaction, localization support, and inherited frequency losses must still be retained in that comparison.

The proof also does not estimate the actual Gibbs probability of a normal tube or establish a full-sequence rank pressure limit. Those dynamical and geometric steps remain separate from the complete offblock Yukawa square bound proved here.
