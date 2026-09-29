# Pressure outside every spatial cylinder

The actual singlet Dirichlet heat trace has strictly positive ordered planar pressure on configurations with large transverse covariance in every spatial direction. The trial states can satisfy the stronger condition that every eigenvalue of the nine-dimensional spatial covariance exceeds any prescribed fixed threshold. Thus rotating the bounded transverse cylinder does not make its complement have nonpositive pressure. This is a lower trace bound on that complement, not a global upper trace bound or a comparison with the full Gibbs probability of the complement.

The complete [entry](../ENTRY.md), [problem](../input/problem.md), and [bounded transverse heat control](bridge-trace-control.md) fix the task and conventions. The construction uses the actual [fixed-orbit normal tube](fixed-orbit-tube.md), the complete [normal cloud energy](normal-cloud-energy.md), and the [normal cloud geometry](normal-cloud-geometry.md). The additional ingredient proved below extends the angular estimate to arbitrary internal fermion singlets; the pure-Gaussian fermion hypothesis of the geometry source is not imposed on those internal states. The full theorem and all nineteen equations passed the [independent review](global-transverse-control-review.md).

## Statement

For a traceless Hermitian nine-tuple \(X\), define its normalized spatial covariance and ordered eigenvalues by

\[
G(X)_{IJ}=\frac1N\operatorname{Tr}(X_IX_J),
\qquad
\lambda_1(X)\ge\cdots\ge\lambda_9(X)\ge0.
\tag{1}
\]

For \(1\le k\le8\), put

\[
b_k(X)=\left(\sum_{j=k+1}^9\lambda_j(X)\right)^{1/2}.
\tag{2}
\]

This is the smallest joint normalized Hilbert–Schmidt radius transverse to any \(k\)-dimensional spatial subspace. In particular, \(b_1^2=\operatorname{Tr}G-\lambda_1\), and \(b_8=\sqrt{\lambda_9}\). The functions are gauge invariant and invariant under spatial orthogonal transformations.

Fix \(L>0\), and let

\[
\mathcal E_{N,L}^{(8)}=\{X:b_8(X)>L\},
\qquad
Z_{N,m,L}^{(8)}(\beta)
=\operatorname{Tr}_{\rm singlet}
e^{-\beta H^D_{\mathcal E_{N,L}^{(8)},N,m}}.
\tag{3}
\]

The Dirichlet realization is the restriction of the original physical form, with the complete Yukawa operator and gauge constraint. At each \(m>0\), it is nonnegative and has compact resolvent by form-domain inclusion in the prescribed regulated operator. Write

\[
s_F=\lim_{n\to\infty}\frac{\log M_n}{n^2}>0,
\qquad
M_n=\dim\mathcal F_n^{SU(n)}.
\tag{4}
\]

Existence and positivity of this reference entropy are established in the [reference entropy limit](cutoff-rank-comparison.md#reference-entropy), and its use for product block labels is recorded in [multi-block entropy](multi-block-entropy.md#exact-fermion-entropy-corollary).

For every fixed \(\beta,L>0\),

\[
\boxed{
\liminf_{m\downarrow0}\liminf_{N\to\infty}
\frac1{N^2}\log Z_{N,m,L}^{(8)}(\beta)
\ge
\sup_{M\in\mathbb Z,\,M\ge2}
\left[\frac{s_F}{M^9}-\frac{27\beta}{4M^{12}}\right]
>0.
}
\tag{5}
\]

The same lower bound holds for the larger domain \(\{b_k>L\}\) for every \(1\le k\le8\), in particular for the complement \(\{b_1>L\}\) of all optimized fixed-radius longitudinal cylinders. Indeed, \(b_k\ge\sqrt{9-k}\,b_8\ge b_8\), and Dirichlet domain inclusion increases the heat trace. Strict positivity in (5) follows by taking any fixed integer \(M\ge2\) with \(s_FM^3>27\beta/4\).

## Fermion angular compression

Fix a block decomposition with stabilizer \(\mathcal K=S(\prod_iU(n_i))\), and arbitrary distinct full spatial centers \(q_i\in\mathbb R^9\). Split the real color space into its block-diagonal part \(I\), including relative scalar colors, and its cross-block part \(C\). Use the corresponding graded tensor factorization of the Majorana Fock space. Let \(\chi_C\) be the product of the full-direction cross ground seas of \(\Gamma\cdot(q_i-q_j)\). It is an even pure Gaussian vector and is fixed by \(\mathcal K\), as proved in the stabilizer calculation of [normal cloud energy](normal-cloud-energy.md#fermion-sea-and-stabilizer). The spin projector may depend on the block pair.

Let \(t\) be a Hilbert–Schmidt unit real cross color generator. With Majoranas \(c=\sqrt2\psi\), write

\[
Q_F(t)=\frac{i}{4}c^{\mathsf T}Rc,
\qquad
R=1_{16}\otimes\operatorname{ad}_t,
\qquad
\|R\|_{\rm HS}^2=32N.
\tag{6}
\]

An immaterial common sign depends on the anti-Hermitian color convention. A commutator with a cross color sends every block-diagonal color into the cross space, so \(R_{II}=0\). Therefore

\[
Q_F(t)=Q_{IC}+Q_{CC},
\qquad
Q_{IC}=\frac{i}{2}c_I^{\mathsf T}A c_C,
\quad A=R_{IC},
\qquad
Q_{CC}=\frac{i}{4}c_C^{\mathsf T}R_{CC}c_C.
\tag{7}
\]

We bound the partial expectation of \(Q_F(t)^2\) in \(\chi_C\) as an operator on the entire internal Fock space. Set \(K_{\alpha\gamma}=\langle\chi_C,c_{C,\alpha}c_{C,\gamma}\chi_C\rangle\). The canonical anticommutation relations imply \(0\le K\le2\,1\). Moving the two cross Majoranas past the intervening internal Majorana gives

\[
\langle Q_{IC}^2\rangle_C
=\frac14\sum_{a,b}(AKA^{\mathsf T})_{ab}c_{I,a}c_{I,b}
\le\|A\|_{\rm HS}^2\,1
\le32N\,1.
\tag{8}
\]

For the operator inequality, factor the positive matrix \(AKA^{\mathsf T}=\sum_\ell v_\ell v_\ell^*\). If \(d_\ell=\sum_a(v_\ell)_a c_{I,a}\), then \(d_\ell d_\ell^*\le2\|v_\ell\|^2\,1\) by its anticommutator with \(d_\ell^*\). Hence the expression in (8) is at most \(\tfrac12\operatorname{Tr}(AKA^{\mathsf T})\le\|A\|_{\rm HS}^2\). This argument requires no Gaussian assumption on an internal vector or density matrix.

The cross sea is even, so its odd moments vanish. The partial expectation of the mixed terms \(Q_{IC}Q_{CC}+Q_{CC}Q_{IC}\) is consequently zero. Also \(\langle Q_{CC}(t)\rangle_C=0\): this expectation is a stabilizer-invariant linear functional of \(t\), and the real cross color representation has no stabilizer-fixed vector. The usual pure-Gaussian Wick variance bound, applied only to the cross sea, gives

\[
\langle Q_{CC}^2\rangle_C
\le\frac14\|R_{CC}\|_{\rm HS}^2\le8N.
\]

Combining these facts proves the uniform compression estimate

\[
\boxed{
\langle\chi_C,Q_F(t)^2\chi_C\rangle_C
\le40N\,1_{\mathcal F_I}.
}
\tag{9}
\]

The conservative constant is sufficient. In particular, the estimate holds for every superposition of internal singlet labels, not only for a selected orthonormal basis or for empty internal vacua.

## Physical trial space

Fix an integer \(M\ge2\), put \(K=M^9\), and label blocks by \(i\in\{1,\ldots,M\}^9\). At every sufficiently large rank choose integers \(n_i\ge2\) differing by at most one and summing to \(N\). Write \(f_{i,N}=n_i/N\), and define centers of spacing \(R>0\) by

\[
q_{i,N}=R(i-\bar i_N),
\qquad
\bar i_N=\sum_i f_{i,N}i,
\qquad
C_{N,I}=\bigoplus_i q_{i,N}^I1_{n_i}.
\tag{10}
\]

Then \(\sum_i n_iq_{i,N}=0\), \(f_{i,N}\to K^{-1}\), and the smallest full joint gap is \(\rho=R\), independently of \(N\). Take \(w=2K^{-1/3}=2M^{-3}\). On the Euclidean normal fiber of the fixed orbit through \(C_N\), use the real Gaussian \(\phi_W\) of [normal cloud energy](normal-cloud-energy.md#fixed-orbit-and-gaussian): all block-diagonal coordinates have frequency \(w\), and all sixteen real normal coordinates for a cross color pair \(ij\) have frequency \(r_{ij}=|q_i-q_j|\).

Choose an even stabilizer-invariant cutoff \(\eta(Y)\), equal to one when \(a(Y)=\max_I\|Y_I\|_{\rm op}\le R/128\), zero when \(a(Y)\ge R/64\), with gradient at most \(256/R\). Suppose \(R\ge w\) and \(wR^2\ge2^{20}\). The normal Gaussian tail estimate then makes every cutoff error \(o(N^2)\) at fixed \(M,R,w\).

For each vector

\[
v\in\mathcal V_N:=\bigotimes_i\mathcal F_{n_i}^{SU(n_i)},
\qquad
\dim\mathcal V_N=\mathscr M_N=\prod_iM_{n_i},
\]

tensor \(v\) with the empty relative-center fermion vacuum and with \(\chi_C\); denote the resulting fermion vector by \(\chi_v\). It is stabilizer fixed. The block central phases act trivially on internal adjoint colors, and the cross-sea determinant characters cancel separately for each pair. The full internal label space is therefore allowed by the residual gauge constraint.

Let \(\mathcal I_{C_N}\) be the exact [fixed-orbit singlet isometry](fixed-orbit-tube.md#singlet-isometry), and define

\[
U_Nv
=\mathcal I_{C_N}
\left(\frac{\eta\phi_W}{\|\eta\phi_W\|}\chi_v\right).
\tag{11}
\]

The chart is globally injective on \(a(Y)<R/32\), and the cutoff support lies strictly inside it. Thus \(U_N\) is an actual linear isometry into the original singlet form domain. It preserves all inner products and the full multiplicity \(\mathscr M_N\). Its vectors have compact support; smooth invariant approximation gives vectors in the physical compact form core with the same support margin and limiting form values.

## Complete energy bound

Set

\[
\mathsf A_N=\max_i\sum_{j\ne i}\frac{f_{j,N}}{r_{ij}},
\qquad
\mathsf B_N=\max_i\sum_{j\ne i}\frac{f_{j,N}}{r_{ij}^2},
\qquad
f_{*,N}=\max_i f_{i,N}.
\]

They satisfy \(\mathsf A_N\le R^{-1}\) and \(\mathsf B_N\le R^{-2}\). The exact flat normal-fiber energy from [normal cloud energy, equation (18)](normal-cloud-energy.md#mass-and-finite-rank-energy), denoted \(\mathcal E_{{\rm vert},N,m}\), is unchanged for every unit \(v\in\mathcal V_N\). The cross oscillator zero point is canceled by the complete fixed-direction fermion sea. All remaining Yukawa terms are linear in the centered normal bosons, so their compression vanishes as an operator on the label space. The boson kinetic, quartic, and regulator terms do not act on those labels. This includes the mixed quartic and all three-block cross paths already retained in that source. The even cutoff preserves vanishing of the Yukawa term linear in \(Y\).

The geometric estimates of [normal cloud geometry](normal-cloud-geometry.md) also apply, with its pure-Gaussian fermion step replaced by (9). There are two real cross generators per color pair, and therefore

\[
\frac1{2N}\sum_{t\ {\rm cross}}r_t^{-2}
\|Q_F(t)\chi_v\|^2
\le20N^2\mathsf B_N\|v\|^2.
\tag{12}
\]

The bosonic angular expectation is at most \(N^2(\mathsf A_N^2+2f_{*,N}\mathsf A_N/w)\). Its interference with the fermionic angular derivative vanishes since a real Gaussian has zero mean derivative along a real skew generator. This remains true for the real compact cutoff, by integration by parts on the normal fiber. The full horizontal metric and its Jacobian drift multiply the bare angular bound by at most three. The remaining upper scalar costs are at most \((32/49+1/64)N^2\mathsf B_N<N^2\mathsf B_N\). Consequently the complete physical form obeys

\[
\boxed{
q_{N,m}[U_Nv]
\le
\left\{\mathcal E_{{\rm vert},N,m}
+N^2\left(3\mathsf A_N^2+
\frac{6f_{*,N}\mathsf A_N}{w}+61\mathsf B_N\right)
+o(N^2)\right\}\|v\|^2.
}
\tag{13}
\]

All cutoff errors are uniform in unit label vectors. For the angular part this follows from the operator bound (9); for the multiplication terms, the complete fermion operator norm is polynomial in \(N\) and the boson norm. The normal Gaussian has the exponentially small cutoff tail proved in the cited source. Cauchy–Schwarz with its polynomial moments therefore gives the uniform \(o(N^2)\) error, independently of the exponentially large label dimension. The estimates are uniform for \(m\) in a fixed bounded interval.

For explicit parameter control, put \(Q_{2,N}=\sum_i f_{i,N}|q_{i,N}|^2\). The flat energy formula and \(r_{ij}\ge R\) imply

\[
\begin{aligned}
\limsup_{N\to\infty}\sup_{\|v\|=1}
\frac{q_{N,m}[U_Nv]}{N^2}
\le{}&\frac{27}{4K^{4/3}}
+\frac{11K^{-2/3}}{R}+\frac{569}{8R^2}\\
&+\frac{m^2}{2}Q_2
+\frac98m^2K^{-2/3}+\frac{2m^2}{R},
\qquad
Q_2=\frac34R^2(M^2-1).
\end{aligned}
\tag{14}
\]

Indeed, the flat mixed term contributes at most \(8K^{-2/3}/R\), the geometric mixed term at most \(3K^{-2/3}/R\), and the remaining inverse-square coefficients sum to \(57/8+3+61=569/8\). No part of the physical angular kinetic or Yukawa operator has been discarded from this trial-energy upper bound.

## Support outside every spatial cylinder

Regard \(X\) as the linear map \(T_X:\mathbb R^9\to\operatorname{Herm}_0(N)\), given by \(T_Xu=N^{-1/2}\sum_Iu_IX_I\). Its smallest singular value is \(b_8(X)\). Singular-value perturbation gives

\[
|b_8(X)-b_8(X')|
\le\|T_X-T_{X'}\|_{\rm op}
\le\left(\frac1N\sum_I\|X_I-X'_I\|_{\rm HS}^2\right)^{1/2}.
\tag{15}
\]

The centered equal-weight grid has isotropic spatial covariance. For the rounded ranks in (10),

\[
G(C_N)\longrightarrow
R^2\frac{M^2-1}{12}\,1_9,
\qquad
b_8(C_N)\longrightarrow
R\sigma_M,
\quad \sigma_M=\sqrt{\frac{M^2-1}{12}}\ge\frac12.
\tag{16}
\]

Every point on the support of (11) is gauge conjugate to \(C_N+Y\) with \(a(Y)\le R/64\). Its normalized joint Hilbert–Schmidt displacement is at most \(3R/64\). By gauge invariance and (15), its smallest singular value is therefore at least

\[
b_8(X)\ge b_8(C_N)-\frac{3R}{64}
=R\left(\sigma_M-\frac3{64}-o_N(1)\right).
\tag{17}
\]

Choose \(R\) so that \(R(\sigma_M-3/64)>L\), with a strict margin. For all sufficiently large \(N\), the entire physical trial space then has compact support strictly inside \(\mathcal E_{N,L}^{(8)}\). This is a support statement about actual singlet wavefunctions, including their internal and cross fluctuations, rather than a statement only about the commuting centers. The smooth approximations used for the form core preserve the strict margin.

## Ordered heat consequence

Fix \(M,\beta,L\) and \(\varepsilon>0\). First choose a finite \(R\) large enough for the cutoff condition, the support margin in (17), and for the two inverse-gap terms in (14) to be smaller than \(\varepsilon/3\). Then choose \(m_0>0\) so that the three regulator terms in (14) are smaller than \(\varepsilon/3\) for every \(0<m\le m_0\). At sufficiently large rank, the remaining cutoff and rounding errors are also smaller than \(\varepsilon/3\). The actual Dirichlet form thus has an isometric \(\mathscr M_N\)-dimensional subspace with

\[
0\le q_{N,m}[U_Nv]
\le N^2\left(\frac{27}{4M^{12}}+\varepsilon\right)\|v\|^2,
\qquad 0<m\le m_0.
\tag{18}
\]

Dirichlet min–max, or the maximally mixed trial state on this subspace, gives

\[
Z_{N,m,L}^{(8)}(\beta)
\ge\mathscr M_N
\exp\left[-\beta N^2\left(\frac{27}{4M^{12}}+\varepsilon\right)\right],
\qquad
\lim_{N\to\infty}\frac{\log\mathscr M_N}{N^2}
=\frac{s_F}{M^9}.
\tag{19}
\]

Take the full-sequence rank lower limit at each fixed positive \(m\le m_0\), then the mass lower limit. Finally let \(\varepsilon\downarrow0\) and optimize the finite integer \(M\). This proves (5). The integer \(M\), center spacing \(R\), and Gaussian frequency are fixed before the rank limit. No simultaneous growth of the block count and rank, or exchange of the rank and regulator limits, is used.

## Scope

The bounded transverse trace theorem applies inside a fixed-radius spatial cylinder. Equation (5) establishes a complementary positive-pressure family outside every rotated cylinder of that fixed radius, even if as many as eight longitudinal spatial directions are allowed. The remaining region cannot be assigned nonpositive planar Dirichlet pressure solely from its large spatial covariance.

The result does not compare this exterior pressure with the full pressure, prove a positive full-Gibbs probability there, or exclude a future uniform upper bound on its trace. It also does not establish the full rank or mass limits, a thermodynamic energy law, or the prescribed low-temperature coefficient.
