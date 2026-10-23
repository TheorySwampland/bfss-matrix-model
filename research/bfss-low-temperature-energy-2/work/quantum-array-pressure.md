# Quantum array pressure

Ordinary exchangeability of matrix entries does not retain the interaction data needed for the BFSS pressure. There are two sequences of genuine physical singlet states with uniformly bounded energy per \(N^2\), identical limiting position laws on every fixed set of matrix entries, and quartic energy densities differing by exactly 2. Their difference lies in a cycle correlation of order \(N^{-1}\), which the ordinary entry limit discards. This is a topology obstruction, not a BFSS Gibbs counterexample. In particular, equality of their complete local quantum density matrices is not asserted.

A focused check of quantum graph and CAR de Finetti results found no theorem applicable to the required full-singlet pressure. The quantitative failures below identify missing hypotheses rather than establish that no suitable theorem can exist. The [entry](../ENTRY.md), [input authority](../input/README.md), and [question](../input/21-bfss-low-temperature-energy.md) were read. The Markdown style skill was applied. The arguments are new deductions without independent review.

## Exact scaling

Put \(Q_I=\sqrt N X_I\), with conjugate momenta \(\Pi_I=P_I/\sqrt N\). The actual Hamiltonian becomes

\[
H_{N,m}=\frac12\sum_I\operatorname{Tr}\Pi_I^2
+\frac{m^2}{2}\sum_I\operatorname{Tr}Q_I^2
+\frac1{4N}\sum_{I,J}\|[Q_I,Q_J]\|_{\rm HS}^2
-\frac1{2\sqrt N}\sum_{I,\alpha,\beta}
\operatorname{Tr}\bigl(\psi_\alpha\Gamma^I_{\alpha\beta}[Q_I,\psi_\beta]\bigr).
\tag{1}
\]

There are order \(N^2\) oscillator and fermion modes. Generic quartic cycle monomials have order \(N^4\) color assignments and coefficient \(N^{-1}\); Yukawa triangles have order \(N^3\) assignments and coefficient \(N^{-1/2}\). These are not bounded graph densities with extensive normalization. Cancellations and correlations at a rank-dependent scale are essential.

## Physical position-law obstruction

Take \(N=4r\). Let \(Z=\operatorname{diag}(1,-1)\) and \(X=\left(\begin{smallmatrix}0&1\\1&0\end{smallmatrix}\right)\). Form block diagonal matrices by repeating the following \(4\times4\) blocks \(r\) times:

\[
A=Z\otimes1_2,\qquad
B^{\rm c}=1_2\otimes Z,\qquad
B^{\rm a}=X\otimes1_2.
\tag{2}
\]

Both pairs are traceless and satisfy

\[
\operatorname{tr}_N A_N^2
=\operatorname{tr}_N(B_N^\nu)^2=1,
\qquad \operatorname{tr}_N(A_NB_N^\nu)=0,
\qquad \nu\in\{\mathrm c,\mathrm a\}.
\tag{3}
\]

The first pair commutes; the second anticommutes. Thus

\[
\operatorname{tr}_N[A_N,B_N^{\rm c}]^*[A_N,B_N^{\rm c}]=0,
\qquad
\operatorname{tr}_N[A_N,B_N^{\rm a}]^*[A_N,B_N^{\rm a}]=4.
\tag{4}
\]

Here \(\operatorname{tr}_N=N^{-1}\operatorname{Tr}\). With one common Haar unitary \(U_N\), define a traceless nine-tuple

\[
R_1^\nu=\sqrt N U_NA_NU_N^*,\qquad
R_2^\nu=\sqrt N U_NB_N^\nu U_N^*,\qquad
R_I^\nu=0\quad(I\ge3).
\tag{5}
\]

For every fixed \(p\), the upper-left \(p\times p\) blocks of \(R_1^\nu,R_2^\nu\) converge jointly to the same pair of independent standard GUE blocks. This assertion concerns unscaled fixed entries of the \(Q\) variables in (1).

Here is a direct proof. Let \(G\) be a \(p\times N\) matrix of independent standard complex Gaussian entries and \(S=GG^*/N\). The first \(p\) Haar rows have the law \(S^{-1/2}G/\sqrt N\), so their compressed matrices in (5) are

\[
S^{-1/2}\frac{GA_NG^*}{\sqrt N}S^{-1/2},\qquad
S^{-1/2}\frac{GB_N^\nu G^*}{\sqrt N}S^{-1/2}.
\tag{6}
\]

The middle matrices are normalized sums of independent, identically distributed contributions from the \(4\)-column blocks. The summands are centered. Their real joint covariance depends only on the three normalized quadratic moments in (3), and Gaussian contraction gives the GUE covariance. The ordinary multivariate central limit theorem and \(S\to1_p\) prove the assertion. The same representation gives bounded moments of every fixed order, using Gaussian moments and the bounded inverse-Wishart moments for fixed \(p\) and sufficiently large \(N\). Thus the example is not driven by a failure of fixed-entry moment bounds.

To obtain actual quantum singlets, fix \(\sigma>0\). Let \(Z_I^{\rm noise}\) be nine independent centered Gaussian traceless Hermitian matrices, with covariance \(\sigma^2\) in every real orthonormal adjoint coordinate, independent of \(U_N\). Let \(f_N^\nu\) be the smooth positive density of

\[
Q_I=R_I^\nu+Z_I^{\rm noise}.
\tag{7}
\]

This density is invariant under simultaneous \(SU(N)\) conjugation. The wavefunction

\[
\Psi_N^\nu(Q)=\sqrt{f_N^\nu(Q)}\otimes|0_F\rangle
\tag{8}
\]

is therefore an exact normalized physical singlet, where \(|0_F\rangle\) is the invariant vacuum after pairing the sixteen real adjoint fermions into eight complex species. This is a singlet vector, not a twirled charged density. The Gaussian convolution gives Gaussian tails at each finite rank and finite Hamiltonian form energy.

The limiting finite-entry position laws of (8) remain identical: the first two matrices have GUE variance \(1+\sigma^2\), and the remaining seven have variance \(\sigma^2\). The matrices in this finite-entry limit are independent.

The kinetic estimate is uniform. With \(D_N=9(N^2-1)\), the Gaussian score identity and conditional Jensen inequality give

\[
\nabla\log f_N^\nu(q)
=-\sigma^{-2}\mathbb E[Z^{\rm noise}\mid Q=q],
\qquad
\int f_N^\nu|\nabla\log f_N^\nu|^2
\le\frac{D_N}{\sigma^2}.
\]

Consequently

\[
\langle T\rangle_{\Psi_N^\nu}
=\frac18\int f_N^\nu|\nabla\log f_N^\nu|^2
\le\frac{9(N^2-1)}{8\sigma^2}.
\tag{9}
\]

The Yukawa expectation is zero in \(|0_F\rangle\): its two-fermion contraction is diagonal in adjoint color, and the antisymmetric color commutator kills it. The mass expectations of the two sequences agree exactly and equal

\[
\langle M\rangle=m^2N^2+\frac92m^2\sigma^2(N^2-1).
\tag{10}
\]

Write \(V_N=(4N)^{-1}\sum_{I,J}\|[Q_I,Q_J]\|_{\rm HS}^2\). Gaussian contraction, with the adjoint Casimir \(2N\), gives

\[
\begin{aligned}
\langle V_N\rangle_{\Psi_N^{\rm c}}
&=16\sigma^2N^2+36\sigma^4(N^2-1),\\
\langle V_N\rangle_{\Psi_N^{\rm a}}
&=16\sigma^2N^2+36\sigma^4(N^2-1)+2N^2.
\end{aligned}
\tag{11}
\]

For completeness, for \(I\ne J\) all cross terms in the square have zero noise mean. The terms \(\|[R_I,Z_J]\|^2\) and \(\|[Z_I,R_J]\|^2\), summed over ordered pairs and divided by \(4N\), give \(8\sigma^2\sum_I\|R_I\|^2=16\sigma^2N^2\). The pure noise term is \(72(2N(N^2-1)\sigma^4)/(4N)\). Equation (4) supplies the remaining \(2N^2\). Equations (9)–(11) prove a uniform upper bound on the complete energy density at every fixed \(m,\sigma>0\).

The information lost by the entry limit can be located exactly. For four distinct colors define

\[
D_{1234}
=(Q_1)_{12}(Q_1)_{23}(Q_2)_{34}(Q_2)_{41}
-(Q_1)_{12}(Q_2)_{23}(Q_1)_{34}(Q_2)_{41}.
\tag{12}
\]

The \(1,2\) quartic contribution divided by \(N^2\) equals \(N^{-3}\sum_{i,j,k,l}\mathbb E D_{ijkl}\). The terms with at most three distinct indices have the same limiting contribution for the two sequences, because their fixed-entry moments converge to the same limits. Color permutation invariance makes every four-distinct-index expectation equal. Hence (11) implies

\[
\boxed{\quad
N\left(\mathbb E_{\rm a}D_{1234}-\mathbb E_{\rm c}D_{1234}\right)
\longrightarrow2.
\quad}
\tag{13}
\]

The ordinary entry limit sees only that both expectations tend to zero. A variational argument using only that limit cannot recover (11). A stronger state space retaining cyclic moments, together with its quantum entropy and recovery sequences, would be needed. The example alone says nothing about those stronger constructions or about actual Gibbs-state convergence.

## Applicable theorem check

[Searle–Tindall, equation (1) and Theorems 1–2](https://arxiv.org/pdf/2303.00731) treats fixed-dimensional spins on vertices, two-site couplings \(A_{vw}/L\), and dense graphon limits with \(0\le A_{vw}\le1\). The BFSS color edges are its quantum sites only after replacing \(L\) by order \(N^2\); its trace cycles are then hyperedges, with a different normalization. Neither CAR nor physical singlet support is covered by that result.

The more general [Bergamaschi, Theorem 4.1, equation (19)](https://arxiv.org/pdf/2210.08680) gives, for a bounded \(k\)-local ordinary qudit Hamiltonian on \(n\) sites, a separable-state energy error bounded by a constant times

\[
\frac{\ell}{n}\lvert J\rvert_1
+\frac{n^{k/2}}{\sqrt\ell}\|J\|_F,
\qquad 1\le\ell<n,
\tag{14}
\]

where \(J_e=\|H_e\|\). At fixed nontrivial oscillator cutoff, the natural quartic monomial decomposition has \(n\asymp N^2\), \(k=4\), \(|J|_1\asymp N^3\), and \(\|J\|_F\asymp N\). Its guarantee is therefore of size

\[
C\left(\ell N+\frac{N^5}{\sqrt\ell}\right),
\tag{15}
\]

whose displayed scale is at least order \(N^4\) for allowable \(\ell\). This bound is not an \(o(N^2)\) approximation. A formal \(k=3\) substitution for Yukawa gives \(C(\ell N^{1/2}+N^4/\sqrt\ell)\), likewise unusable. These are failures of the cited bound to supply the required accuracy; they are not lower bounds on the actual best approximation error. Grouping terms or a specialized cancellation theorem could improve them, but no such estimate has been established here.

For the Yukawa term there is a separate domain issue: odd operators on different CAR sites anticommute. An even fermion bilinear is local in the graded CAR sense, but its ordinary Jordan–Wigner representation generally has a parity string through other sites. Thus the displayed ordinary tensor theorem cannot be applied just by counting three CAR factors.

[Crismale–Fidaleo, Theorems 5.3 and 6.1](https://arxiv.org/pdf/1203.4530) supplies a CAR de Finetti theorem under all finite permutations of individual mode indices. BFSS color permutations induce only \((a,b)\mapsto(\pi(a),\pi(b))\), preserving edge incidence. They do not provide the stronger mode permutation symmetry. The theorem therefore supplies no missing CAR reduction here.

## Gauge cutoff and penalty

A fixed tensor product occupation cutoff is not an invariant physical truncation. In an embedded adjoint \(SU(2)\), a rotation mixing two boson creation operators sends

\[
|1,1\rangle\longmapsto
\frac{|2,0\rangle-|0,2\rangle}{\sqrt2}
\tag{16}
\]

at an appropriate angle. More generally the rotated \(|K,K\rangle\) has a nonzero \(|2K,0\rangle\) component. Hence \(P_K=\bigotimes_a\mathbf1_{n_a\le K}\) does not commute with the group. The compressed operators \(P_KU(g)P_K\) are not a unitary representation. A total-occupation cutoff preserves gauge symmetry, as used by the existing [finite-compression route](../../bfss-low-temperature-energy/work/planar-variational-route.md), but is not a tensor product of uniformly bounded local spaces.

There is also a distinction between an invariant density and a physical density:

\[
U(g)\rho U(g)^*=\rho
\quad\not\Longrightarrow\quad
P_0\rho P_0=\rho.
\tag{17}
\]

In the decomposition \(\mathcal H_N=\bigoplus_\lambda V_\lambda\otimes A_{\lambda,N}\), an invariant density may occupy every charge. Twirling is consequently not a singlet recovery map. The established [reference entropy estimate](../../bfss-low-temperature-energy/work/cutoff-rank-comparison.md#projection-cost) already shows an extensive singlet projection cost in an actual BFSS reference space.

An exact penalty avoids sign problems but retains a uniform-limit problem. Let \(C_N\) be the positive gauge Casimir, normalized so that the adjoint has eigenvalue 1, and write \(c_{\lambda,N}\) for its eigenvalues. Since \(C_N\) commutes with the Hamiltonian,

\[
Z_N^{\rm pen}(\beta,m;\kappa)
=Z_N^s(\beta,m)
+\sum_{\lambda\ne0}(\dim V_\lambda)
e^{-\kappa c_{\lambda,N}}z_{\lambda,N}(\beta,m).
\tag{18}
\]

This formula uses the penalty \(\kappa C_N\) in the Gibbs exponent. At each finite rank, monotone convergence gives \(Z_N^{\rm pen}\downarrow Z_N^s\) as \(\kappa\uparrow\infty\). To deduce a physical pressure limit from penalized limits, a sufficient additional hypothesis is

\[
\lim_{\kappa\to\infty}\limsup_{N\to\infty}
\frac1{N^2}\log\left[
1+\sum_{\lambda\ne0}(\dim V_\lambda)
e^{-\kappa c_{\lambda,N}}
\frac{z_{\lambda,N}}{Z_N^s}
\right]=0.
\tag{19}
\]

Indeed, if the penalized pressure has a full-sequence limit for every fixed \(\kappa\), (19) squeezes the upper and lower envelopes of the physical pressure together. The Casimir spectral gap by itself does not prove (19): at fixed \(\kappa\), an adjoint penalty is order one, while a hypothetical charged multiplicity excess could be order \(N^2\). The [adjacent-rank charged comparison](adjacent-rank-charge.md) gives useful information about this excess but does not already supply the all-rank uniform removal needed here. Neither the penalized interacting pressure limit nor (19) is proved in this note.

## Remaining comparison

The concrete replacement for an entry-array theorem must retain the cyclic correlations visible in (13), the kinetic and CAR observables, and entropy on exact singlet support. A noncommutative moment compactness argument would still require a recovery construction at every sufficiently large rank, with the correct \(N^2\) entropy and interaction values. Existing fixed-degree invariant-word convergence and rank restriction do not provide that recovery at extensive occupation; the known [Gram comparison obstruction](../../bfss-low-temperature-energy/work/cutoff-rank-comparison.md#trace-gram-comparison) applies there.

Thus this route currently supplies a precise obstruction and a penalty criterion, rather than a positive-mass BFSS pressure theorem. Even a successful pressure theorem would still need inverse-temperature derivative control for the stipulated energy limit, followed by the separate mass-removal and low-temperature arguments.
