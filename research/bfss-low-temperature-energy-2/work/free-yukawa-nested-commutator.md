# Free Yukawa nested commutator

Status: exact operator identities and flavor averages for the nested Majorana operator that enters the fourth Yukawa coefficient. Its expectation in the actual maximally mixed fermion gauge-singlet state is exactly \(5952N^2(N^2-1)/5\). The derivation uses the color Jacobi identity and retains the full quartic operator. This controls this particular contribution at the required rank scale; the effective-fermion variance and the full interacting expansion remainder are separate questions.

## Definition

Put \(d=N^2-1\), \(m=16\), and normalize the real structure constants and Majorana operators by

\[
\sum_{b,c}f^{abc}f^{a'bc}=2N\delta_{aa'},
\qquad
\{\psi_\alpha^b,\psi_\beta^c\}
=\delta_{\alpha\beta}\delta_{bc}.
\]

The real antisymmetric adjoint matrices are

\[
(T_a)_{bc}=f^{abc},
\qquad
[T_a,T_b]=-f^{abc}T_c,
\qquad
\sum_aT_a^2=-2N\mathbf1.
\tag{1}
\]

For a real antisymmetric matrix \(A\) on the combined flavor and color space, define

\[
J(A)=\frac i2\psi^{\mathsf T}A\psi.
\]

Then \(J(A)\) is Hermitian and

\[
[J(A),J(B)]=iJ([A,B]).
\tag{2}
\]

Use the nine real symmetric BFSS matrices

\[
\{\Gamma^I,\Gamma^J\}=2\delta_{IJ}\mathbf1,
\qquad
\operatorname{tr}\Gamma^I=0,
\qquad
\operatorname{tr}(\Gamma^I\Gamma^J)=16\delta_{IJ}.
\]

With \(i=(I,a)\) a combined index, set

\[
A_i=\Gamma^I\otimes T_a,
\qquad
B_i=J(A_i),
\qquad
S=\sum_iB_i^2.
\tag{3}
\]

The operators under consideration are

\[
\begin{aligned}
T&=-\sum_{i,j}[B_i,B_j]^2
=\sum_{i,j}J([A_i,A_j])^2\ge0,\\
K&=2S^2-\sum_{i,j}
\left(B_iB_j^2B_i+B_iB_jB_iB_j\right).
\end{aligned}
\tag{4}
\]

The repeated sums in (4) are ordered sums. Define the total fermion gauge charge and its Casimir by

\[
Q^a=J(\mathbf1_m\otimes T_a),
\qquad
C_{\mathrm F}=\sum_a(Q^a)^2.
\tag{5}
\]

Let \(\mathcal P_{\mathrm{fl}}\) denote Haar averaging by flavor \(SO(16)\) conjugation on the Clifford algebra. The sign ambiguity in the spin implementation cancels in conjugation. The main identities are

\[
\boxed{
\begin{aligned}
K&=100NS-\frac32T,\\
\mathcal P_{\mathrm{fl}}(T)
&=\frac{8832}{5}N^2d\,\mathbf1
+\frac{42}{5}N C_{\mathrm F},\\
\mathcal P_{\mathrm{fl}}(K)
&=\frac{5952}{5}N^2d\,\mathbf1
-\frac{363}{5}N C_{\mathrm F}.
\end{aligned}
}
\tag{6}
\]

These are full fermion-space identities; the gauge-singlet restriction will only be taken at the end.

## Color contraction

For any color matrix \(M\), put

\[
\Phi(M)=\sum_aT_aMT_a.
\tag{7}
\]

Let \(P_{\mathrm{ad}}\) be the orthogonal projection from \(\mathfrak{so}(d)\) onto the span of the \(T_a\), with the Hilbert–Schmidt inner product. For antisymmetric \(M\), the Jacobi identity gives

\[
\begin{aligned}
\Phi(M)_{bc}
&=\frac12\sum_{a,d,e}
\left(f^{abd}f^{aec}-f^{abe}f^{adc}\right)M_{de}\\
&=-\frac12\sum_{a,d,e}f^{abc}f^{ade}M_{de}\\
&=-N(P_{\mathrm{ad}}M)_{bc}.
\end{aligned}
\tag{8}
\]

The last equality uses \(\operatorname{tr}(T_a^{\mathsf T}T_b)=2N\delta_{ab}\). In particular,

\[
\sum_aT_aT_bT_a=-NT_b.
\tag{9}
\]

No decomposition of \(\Lambda^2\operatorname{ad}\) into irreducible representations is required.

Set

\[
H_{ab}=\{T_a,T_b\}=T_aT_b+T_bT_a.
\tag{10}
\]

These are real symmetric color matrices. On \(\Lambda^2\mathbb R^d\), the operator \(\Lambda^2H_{ab}\) corresponds to \(M\mapsto H_{ab}MH_{ab}\) on antisymmetric matrices. Expanding the four terms gives

\[
\sum_{a,b}H_{ab}MH_{ab}
=4\Phi^2(M)+2N\Phi(M).
\tag{11}
\]

For completeness, write

\[
\mathcal A(M)=\sum_{a,b}T_aT_bMT_aT_b,
\qquad
\mathcal B(M)=\sum_{a,b}T_aT_bMT_bT_a=\Phi^2(M).
\]

Then the left side of (11) is \(2\mathcal A+2\mathcal B\). Moreover,

\[
\begin{aligned}
\mathcal A(M)-\mathcal B(M)
&=\sum_{a,b}T_aT_bM[T_a,T_b]\\
&=N\sum_cT_cMT_c=N\Phi(M),
\end{aligned}
\]

where \(\sum_{a,b}f^{abc}T_aT_b=-NT_c\) follows from (1). Combining (8) and (11) proves the crucial finite-dimensional identity

\[
\boxed{\quad
\sum_{a,b}\Lambda^2H_{ab}=2N^2P_{\mathrm{ad}}.
\quad}
\tag{12}
\]

The projection in (12) is the same projection under the usual identification of antisymmetric matrices with two-forms. Their inner products differ by the common factor two, which does not change the projection.

Two additional color traces are

\[
\boxed{
\sum_{a,b}\operatorname{tr}H_{ab}^2=12N^2d,
\qquad
\sum_{a,b}(\operatorname{tr}H_{ab})^2=16N^2d.
}
\tag{13}
\]

Indeed, (9) yields

\[
\sum_{a,b}\operatorname{tr}(T_aT_bT_aT_b)=2N^2d,
\qquad
\sum_{a,b}\operatorname{tr}(T_a^2T_b^2)=4N^2d.
\]

Expansion of \(H_{ab}^2\) gives twice the sum of these two quantities. The second assertion of (13) follows from \(\operatorname{tr}H_{ab}=-4N\delta_{ab}\).

## Double commutator

The Clifford relations and (9) give

\[
\sum_iA_i^2=-18N\mathbf1,
\qquad
\sum_iA_iA_jA_i=7NA_j.
\]

Here \(\sum_I\Gamma^I\Gamma^J\Gamma^I=-7\Gamma^J\). Thus

\[
\sum_i[A_i,[A_i,A_j]]=-50NA_j,
\qquad
\sum_i[B_i,[B_i,B_j]]=50NB_j.
\tag{14}
\]

Applying the commutator product rule to \(S\) now gives

\[
\begin{aligned}
\sum_i[B_i,[B_i,S]]
&=\sum_{i,j}\left(
\{[B_i,[B_i,B_j]],B_j\}
+2[B_i,B_j]^2\right)\\
&=100NS-2T.
\end{aligned}
\tag{15}
\]

Direct expansion of (4) also gives

\[
K=\sum_i[B_i,[B_i,S]]+\frac12T.
\tag{16}
\]

Equations (15) and (16) prove the first line of (6). In particular, the fourth-order expression in (4) reduces exactly to a sum of quadratic Majorana-bilinear squares; taking an operator norm of the original products would lose this cancellation.

## Flavor contraction

The following identity is useful for any real symmetric color matrix \(H\). Let \(E_\mu\) be a Hilbert–Schmidt orthonormal basis of \(\mathfrak{so}(m)\), and define

\[
L_{bc}=i\sum_{\alpha=1}^m\psi_\alpha^b\psi_\alpha^c,
\qquad b<c.
\tag{17}
\]

Regard \(L\) as an operator-valued vector in the standard orthonormal basis of \(\Lambda^2\mathbb R^d\). Then

\[
\boxed{
\sum_\mu J(E_\mu\otimes H)^2
=\frac{m(m-2)}{16}\operatorname{tr}H^2\,\mathbf1
+\frac m{16}(\operatorname{tr}H)^2\,\mathbf1
-\frac12L^{\mathsf T}(\Lambda^2H)L.
}
\tag{18}
\]

To prove this, orthogonally diagonalize \(H\), with eigenvalues \(h_b\), and use

\[
E_{\alpha\beta}
=\frac{e_{\alpha\beta}-e_{\beta\alpha}}{\sqrt2},
\qquad \alpha<\beta.
\]

In this basis,

\[
J(E_{\alpha\beta}\otimes H)
=\frac i{\sqrt2}\sum_bh_b\psi_\alpha^b\psi_\beta^b.
\]

The terms with equal color index in its square sum to \(m(m-1)\sum_bh_b^2/16\). For distinct color indices, use the exact identity

\[
L_{bc}^2=\frac m4
-2\sum_{\alpha<\beta}
\psi_\alpha^b\psi_\alpha^c
\psi_\beta^b\psi_\beta^c.
\tag{19}
\]

The remaining contribution is therefore

\[
\sum_{b<c}h_bh_c
\left(\frac m8-\frac12L_{bc}^2\right).
\]

Combining its scalar part with the equal-color term proves (18) for diagonal \(H\). Color orthogonal covariance proves the general case. This argument takes place directly in the Clifford algebra and does not factor the Hilbert space into real-flavor spin modules.

The gauge charge in these coordinates is

\[
Q^a=\sum_{b<c}f^{abc}L_{bc}.
\]

Since \(\sum_{b<c}f^{abc}f^{a'bc}=N\delta_{aa'}\), the relation to the color projection is

\[
C_{\mathrm F}=N L^{\mathsf T}P_{\mathrm{ad}}L.
\tag{20}
\]

Using (12), (13), and \(m=16\) in (18), and then summing over \(a,b\), gives

\[
\sum_{a,b,\mu}J(E_\mu\otimes H_{ab})^2
=184N^2d\,\mathbf1-NC_{\mathrm F}.
\tag{21}
\]

## Exact average

Split the ordered sum defining \(T\) into equal and distinct spatial indices. For equal indices,

\[
[A_{Ia},A_{Ib}]=\mathbf1_m\otimes[T_a,T_b],
\]

so (1) gives, without any flavor average,

\[
T_{=}=9\sum_{a,b}J(\mathbf1_m\otimes[T_a,T_b])^2
=18NC_{\mathrm F}.
\tag{22}
\]

For \(I\ne J\), let \(\Gamma^{IJ}=\Gamma^I\Gamma^J\). Then

\[
[A_{Ia},A_{Jb}]=\Gamma^{IJ}\otimes H_{ab}.
\tag{23}
\]

Each \(\Gamma^{IJ}\) is real antisymmetric and has squared Hilbert–Schmidt norm \(16\). The representation \(\mathfrak{so}(16)\) under flavor conjugation is irreducible, of dimension \(120\). Haar averaging a rank-one tensor in this representation gives its squared norm divided by \(120\) times the identity. There are \(9\cdot8=72\) ordered pairs \(I\ne J\), hence

\[
\mathcal P_{\mathrm{fl}}(T_{\ne})
=\frac{72\cdot16}{120}
\sum_{a,b,\mu}J(E_\mu\otimes H_{ab})^2.
\tag{24}
\]

Combining (21), (22), and (24) yields

\[
\begin{aligned}
\mathcal P_{\mathrm{fl}}(T)
&=18NC_{\mathrm F}
+\frac{48}{5}\left(184N^2d\,\mathbf1-NC_{\mathrm F}\right)\\
&=\frac{8832}{5}N^2d\,\mathbf1
+\frac{42}{5}NC_{\mathrm F}.
\end{aligned}
\tag{25}
\]

The [free fermion Casimir identity](free-fermion-casimir.md#flavor-covariance) supplies

\[
\mathcal P_{\mathrm{fl}}(S)
=\frac{192}{5}Nd\,\mathbf1-\frac35C_{\mathrm F}.
\tag{26}
\]

That note proves the expectation identity for every flavor-invariant density. This implies the operator identity (26): the difference of its two sides is flavor invariant, and all its normalized spectral projections are allowed test densities. Applying the flavor average to the first line of (6), and using (25)–(26), proves the final line of (6).

## Singlet consequence

Let \(P_s\) be the fermion gauge-singlet projector and \(\rho_s=P_s/\operatorname{Tr}P_s\). This actual singlet density is flavor invariant and \(C_{\mathrm F}P_s=0\). Therefore

\[
\boxed{
\langle T\rangle_s=\frac{8832}{5}N^2(N^2-1),
\qquad
\langle K\rangle_s=\frac{5952}{5}N^2(N^2-1).
}
\tag{27}
\]

In particular, the factor \(N^{-2}\langle K\rangle_s\) that occurs after the two pairs of Yukawa vertices is exactly extensive in \(d\). The same conclusion holds for any flavor-invariant density supported on fermion gauge singlets, without maximal mixing.

There is also an exact finite-occupation statement. For the free physical density \(\rho_q\) of [free fermion Casimir](free-fermion-casimir.md#free-physical-ensemble), put \(C(q)=\langle C_{\mathrm F}\rangle_{\rho_q}\). Flavor invariance gives

\[
\begin{aligned}
\langle T\rangle_{\rho_q}
&=\frac{8832}{5}N^2d+\frac{42}{5}NC(q),\\
\langle K\rangle_{\rho_q}
&=\frac{5952}{5}N^2d-\frac{363}{5}NC(q).
\end{aligned}
\tag{28}
\]

The previously proved \(0\le C(q)\le18Nd\,q/(1-q)^2\) thus implies

\[
\begin{aligned}
0&\le\langle T\rangle_{\rho_q}-\frac{8832}{5}N^2d
\le\frac{756}{5}N^2d\frac q{(1-q)^2},\\
0&\le\frac{5952}{5}N^2d-\langle K\rangle_{\rho_q}
\le\frac{6534}{5}N^2d\frac q{(1-q)^2}.
\end{aligned}
\tag{29}
\]

For any flavor-invariant density at all, the elementary bound \(C_{\mathrm F}\le64Nd\,\mathbf1\) gives \(|\langle K\rangle|\le3456N^2d\). The Casimir bound follows by writing \(Q^a\) as the sum of its sixteen real-flavor charges, applying the vector Cauchy–Schwarz inequality, and using their exact individual squared Casimir \(Nd/4\).

As a normalization check, the unrestricted maximally mixed fermion density has \(\langle C_{\mathrm F}\rangle=4Nd\). Equations (25) and (6) then give \(\langle T\rangle=1800N^2d\) and \(\langle K\rangle=900N^2d\). The former also follows directly from \(\langle J(A)^2\rangle=-\operatorname{tr}A^2/8\) and the matrix double-commutator closure in (14).

## Scope

The identities concern the Majorana operator \(K\) itself. The finite-occupation formulas (28)–(29) apply to its unweighted expectation; they do not replace the mixed boson–fermion insertions in a general thermal Dyson coefficient. The full fourth coefficient must retain those correlations.

The subsequent [thermal nested bound](free-yukawa-thermal-nested-bound.md) retains them and proves that the full boson–fermion nested expectation is \(5952N^2d/5+O(qN^2d)\), uniformly in rank for \(0\le q\le1/4\). Its separate connected-contraction argument uses the exact free holonomy law and is not an inference from the unweighted formula (28) alone.

The zero-occupation coefficient also contains the connected variance of the effective fermion operator. The present cancellation controls the nested term but does not bound that variance, higher connected coefficients, or an expansion remainder uniformly in rank. The interacting Gibbs density has only the physical \(\operatorname{Spin}(9)\) flavor symmetry, so the \(SO(16)\) expectation formulas cannot be applied to that density without a separate argument.
