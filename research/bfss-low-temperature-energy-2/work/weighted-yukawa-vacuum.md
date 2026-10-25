# Weighted Yukawa vacuum

The frozen scalar-center fermion vacuum controls the weighted Yukawa coefficient square through a sum of inverse root lengths, with no minimum-gap denominator. The estimate is an operator bound on the retained diagonal fermions. It also holds under conditional expectation in any even, torus-invariant quasifree fast fermion state, including the ordinary frozen Fermi Gibbs state at every positive temperature.

The [entry](../ENTRY.md), [input authority](../input/README.md), and [question](../input/21-bfss-low-temperature-energy.md) were read in full. The Markdown style skill was applied. The scalar-center polarization is the one in [single-spinor normal mass](single-spinor-normal-mass.md). These are new deductions without independent review. No claim is made that the actual interacting Gibbs state has the frozen fast covariance.

## Statement

Let \(c_1,\ldots,c_N\in\mathbb R^9\) be distinct commuting singleton centers, with

\[
r_{ab}=|c_a-c_b|>0,
\qquad
\mathfrak{su}(N)=\mathfrak t\oplus\mathfrak m,
\tag{1}
\]

where \(\mathfrak t\) is the real Cartan space and \(\mathfrak m\) is the off-diagonal real color space. The complete sixteen-real-fermion Clifford module splits into diagonal fermions and fast root fermions. For each unordered root, the latter have sixteen complex modes. The frozen ground fills the eight negative eigenstates of
\(\Gamma\cdot(c_a-c_b)/r_{ab}\).
Let \(P_0\) be its rank-one fast projection tensored with the identity on every diagonal fermion.

Use the actual Yukawa coefficient convention

\[
B(e)=\frac i2\sum_{I,a,b,c,\alpha,\beta}
e_{Ia}f^{abc}\Gamma^I_{\alpha\beta}\psi_\alpha^b\psi_\beta^c,
\qquad e\in\mathbb R^9\otimes\mathfrak m.
\tag{2}
\]

For every such real coefficient vector,

\[
\boxed{
P_0B(e)P_0=0,
\qquad
P_0B(e)^2P_0\preceq8N\lVert e\rVert^2P_0.
}
\tag{3}
\]

More generally, let \(W\) be any positive real operator on the off-diagonal configuration space, and use an orthonormal spectral decomposition \(W=\sum_\mu w_\mu|e_\mu\rangle\langle e_\mu|\). Define the positive square sum

\[
S_W=\sum_\mu w_\mu B(e_\mu)^2.
\]

Then

\[
\boxed{P_0S_WP_0\preceq8N\operatorname{Tr}(W)P_0.}
\tag{4}
\]

At scalar centers, take the spatial projection onto \((c_a-c_b)^\perp\) on each of the two real color directions of every root, and weight that normal space by \(r_{ab}^{-2}\). Its real dimension is sixteen per unordered root. Consequently,

\[
\boxed{
P_0\left(\sum_{\mu\ \mathrm{normal}}
\frac{B(e_\mu)^2}{r_\mu^2}\right)P_0
\preceq128N\sum_{a<b}r_{ab}^{-2}\,P_0.
}
\tag{5}
\]

The bounds allow all root directions to vary independently. There is no separating-axis cone assumption.

## Conditional CAR calculation

The following finite-dimensional calculation supplies the complete diagonal/fast bookkeeping. Let \(s_i\) and \(f_j\) be mutually anticommuting slow and fast Majoranas, each normalized by \(\{\chi_i,\chi_j\}=\delta_{ij}\). Let the fast state \(\omega_f\) be even and quasifree, and put

\[
C_{ij}=\omega_f(f_if_j),
\qquad 0\preceq C\preceq1,
\qquad C+C^{\mathsf T}=1.
\tag{6}
\]

The associated conditional expectation \(\mathbb E_f\) onto the slow Clifford algebra is well defined because the fast state is even. An arbitrary slow density matrix may be used afterward; it need not be quasifree.

Consider a real skew matrix with no slow-slow block,

\[
A=\begin{pmatrix}0&M\\-M^{\mathsf T}&A_f\end{pmatrix},
\qquad
Q=\frac i2(s,f)^{\mathsf T}A(s,f)
=i\sum_{i,j}M_{ij}s_if_j+\frac i2 f^{\mathsf T}A_ff.
\tag{7}
\]

Write the two terms as \(Q_{sf}\) and \(Q_{ff}\). Assume \(\omega_f(Q_{ff})=0\). Odd fast moments vanish, so the mixed product between these two terms has zero conditional expectation. Wick's rule gives the exact formula

\[
\boxed{
\mathbb E_f(Q^2)
=\frac12\operatorname{Tr}(A_f^*CA_fC^{\mathsf T})\,1
+\sum_{i,j}(MCM^{\mathsf T})_{ij}s_is_j.
}
\tag{8}
\]

In particular every two-fast triangle contraction and every slow-fast contribution is retained. To check the first term, subtract the squared mean from the four-fast Wick expansion:

\[
\begin{aligned}
\omega_f(Q_{ff}^2)-\omega_f(Q_{ff})^2
&=\frac12\sum_{i,j,k,l}(A_f)_{ij}(A_f)_{kl}C_{ik}C_{jl}\\
&=\frac12\operatorname{Tr}(A_f^*CA_fC^{\mathsf T}).
\end{aligned}
\tag{9}
\]

The trace is nonnegative because \(C\) and \(C^{\mathsf T}\) are positive. Since \(C^{\mathsf T}\preceq1\),

\[
\operatorname{Tr}(A_f^*CA_fC^{\mathsf T})
\le\operatorname{Tr}(CA_fA_f^*)
=\frac12\lVert A_f\rVert_{\mathrm{HS}}^2.
\tag{10}
\]

For the equality, \(A_fA_f^*\) is real symmetric, while \(C-1/2\) is imaginary and skew under transposition by (6). Their trace pairing is zero. Thus the first term in (8) is at most \(\lVert A_f\rVert_{\mathrm{HS}}^2/4\).

For the second term, use any normalized slow density and let \(D_{ij}=\langle s_is_j\rangle\). The same CAR argument gives \(0\preceq D^{\mathsf T}\preceq1\). Its expectation is

\[
\begin{aligned}
\sum_{i,j}(MCM^{\mathsf T})_{ij}D_{ij}
&=\operatorname{Tr}(D^{\mathsf T}MCM^{\mathsf T})\\
&\le\operatorname{Tr}(MCM^{\mathsf T})
=\frac12\lVert M\rVert_{\mathrm{HS}}^2.
\end{aligned}
\tag{11}
\]

Again the last equality uses that \(M^{\mathsf T}M\) is real symmetric. Because this holds for every slow density, it is an operator upper bound on the retained slow module, not only an estimate in a chosen diagonal state. Combining (8)–(11),

\[
\boxed{
\mathbb E_f(Q^2)
\preceq\frac14\left(\lVert A_f\rVert_{\mathrm{HS}}^2
+2\lVert M\rVert_{\mathrm{HS}}^2\right)1
=\frac14\lVert A\rVert_{\mathrm{HS}}^2\,1.
}
\tag{12}
\]

No slow-fast product assumption is imposed on an eventual vector in the diagonal module. The frozen fast state enters through the explicitly defined conditional expectation. For a pure fast vacuum, this is exactly the compression by \(P_0\).

## Actual Yukawa coefficient

For (2), index the real one-particle space by \((\alpha,b)\), and set

\[
(A_e)_{\alpha b,\beta c}
=\sum_{I,a}e_{Ia}f^{abc}\Gamma^I_{\alpha\beta}.
\tag{13}
\]

This matrix is real and skew, and \(B(e)=(i/2)\psi^{\mathsf T}A_e\psi\). The adjoint identity \(\sum_{b,c}f^{abc}f^{dbc}=2N\delta_{ad}\) and \(\operatorname{Tr}(\Gamma^I\Gamma^J)=16\delta_{IJ}\) give

\[
\boxed{\lVert A_e\rVert_{\mathrm{HS}}^2=32N\lVert e\rVert^2.}
\tag{14}
\]

The Cartan-Cartan block vanishes, because two diagonal color matrices commute. Thus (13) has exactly the form (7).

The fast vacuum is even and invariant under the residual diagonal gauge torus. Equivalently, its covariance preserves the individual root planes and its occupation matrix in each complex root is the corresponding rank-eight projector. The conditional mean of \(Q_{sf}\) vanishes by fast parity. The remaining mean of \(Q_{ff}\) is a scalar linear functional of the off-diagonal coefficient vector \(e\), invariant under this torus. There is no invariant real vector in the off-diagonal adjoint space, so that scalar is zero. This is also the direct color statement that contracting two fermions inside one root plane leaves only a Cartan color, never an off-diagonal color.

The hypotheses of (12) therefore hold. Substitution of (14) proves (3), and summing the positive spectral weights proves (4)–(5).

For a single normalized real root generator and a single unit spatial direction, the separate matrix blocks have

\[
\lVert (A_e)_{sf}\rVert_{\mathrm{HS}}^2=32,
\qquad
\lVert (A_e)_{ff}\rVert_{\mathrm{HS}}^2=32(N-2).
\tag{15}
\]

Indeed, the squared norm of the adjoint map from the Cartan to that root plane is two; multiplying by the spin trace gives the first identity. The second follows by subtracting both transpose off-diagonal blocks from (14). Equation (15) locates the two contributions: the diagonal-fast term has rank-independent size, while the pure-fast triangle term grows only linearly with the number of possible third colors. It does not sum absolute values over those third colors before taking the square.

## Frozen finite-temperature consequence

The same proof applies to any even torus-invariant quasifree fast state. In particular, for the frozen excitation Hamiltonian

\[
K_F=\sum_{a<b}\sum_{\ell=1}^{16}r_{ab}\,d_{ab,\ell}^\dagger d_{ab,\ell},
\tag{16}
\]

the ordinary normalized Gibbs state \(\omega_{f,\beta}\) is even, quasifree and torus invariant. Its occupation matrix is a real function of the corresponding \(\Gamma\cdot(c_a-c_b)\); no lower bound on \(\beta r_{ab}\) is required. Hence, as an operator on the full diagonal fermion module,

\[
\boxed{
\mathbb E_{f,\beta}(S_W)\preceq8N\operatorname{Tr}(W)\,1,
\qquad \beta>0.
}
\tag{17}
\]

This statement includes thermal root excitations. It is a comparison in the specified frozen Fermi ensemble, not a bound on arbitrary states with the same value of \(\langle K_F\rangle\).

If the centers have inverse-square row profile

\[
\max_a\frac1N\sum_{b\ne a}r_{ab}^{-2}\le A_2D^{-2},
\tag{18}
\]

then \(\sum_{a<b}r_{ab}^{-2}\le A_2N^2/(2D^2)\). Equations (5), (17) give

\[
\boxed{
\mathbb E_f(S_W)\preceq64A_2N^3D^{-2}\,1
}
\tag{19}
\]

for the normal inverse-square weight, both in the fast vacuum and at any frozen positive temperature. Dividing by the ambient rank coefficient \(N\) has the desired \(O(N^2D^{-2})\) scale. The [dense nine-dimensional cloud](dense-cloud-variance-profile.md) satisfies (18) even though its minimum root length tends to zero with rank.

## Scope

Equations (3)–(19) control a compressed square, rather than the full operator \(S_W\) on all fast states. The conditional expectation removes fast coherences according to a specified quasifree state. It cannot be substituted for the actual interacting fermion density without a separate comparison retaining its excitation energy or relative entropy.

In particular, an annihilation-square lower bound containing \(S_W\) does not become an unrestricted Hamiltonian lower bound merely by replacing \(S_W\) with (19). The proven contribution is a vacuum and frozen-thermal baseline whose geometry depends on the inverse-root profile. Controlling the nonquasifree excited part, the bosonic interaction, and the moving-chart terms remains necessary for the actual local heat theorem and the prescribed ordered thermal limits.
