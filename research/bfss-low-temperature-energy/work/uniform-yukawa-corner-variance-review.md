# Uniform Yukawa corner variance review

The complete [canonical source](uniform-yukawa-corner-variance.md), including all thirty-four equations and every supporting paragraph, was read afresh and independently checked. The theorem passes. For every \(N>n\ge2\), with \(a=n(n^2-1)/[N(N^2-1)]\) and \(C_*=213888\), the established conclusions are

\[
0\le\mathcal V_{N,n}(X)
\le\frac{16C_*}{9}Na(1-a)R^2I,
\qquad
0\le\mathcal B_F(N,n)
\le\frac{16C_*\kappa_F}{9N}\langle R^2\rangle_\rho.
\tag{1}
\]

The first inequality is an ambient pointwise operator bound. The second concerns the complete actual joint Gram–Yukawa ensemble and uses its preserved radius mean. It is uniformly bounded in both ranks at the established fixed-mass Gibbs scale \(\langle R^2\rangle_\rho=O(N)\). The scalar Gram separation, remaining canonical corner transport, and full low-temperature problem are outside this theorem.

The prescribed [entry](../ENTRY.md) and [problem](../input/problem.md), completed [twirl](../msg/joint-yukawa-twirl18.md), and [separation check](../msg/joint-yukawa-separation-check18.md) fix the conventions and actual-ensemble identity. The [independent covariance calculation](../msg/joint-yukawa-rank-one-covariance-check18.md), [weighted fermion proof](../msg/weighted-fermion-car-bound18.md), and [flag calculation](../msg/joint-yukawa-flag-root18.md) supply separately checked supporting derivations. This review checks the canonical source itself rather than relying only on its agreement with the earlier assembly.

## Covariance check

Source equations (1)–(4) have the prescribed normalization \(\operatorname{Tr}(t^at^b)=\delta_{ab}\), \(\{\psi_\alpha^a,\psi_\beta^b\}=\delta_{ab}\delta_{\alpha\beta}\), and undilated Yukawa coefficient \(i/2\). There is no extra factor of rank in the raw Yukawa polynomial. For adjacent deletion, the corner twirl coefficient is exactly \(a=(N-2)/(N+1)\).

For a pure projector \(p\), trace pairing identifies the real symmetric color matrix \(K\) with

\[
KZ=\frac12(pZ+Zp)-pZp=\frac12P_{\mathrm{off}}Z.
\tag{2}
\]

In the block decomposition into the complete corner, its commuting diagonal line, and the off-diagonal space, every nonzero deleted structure constant has exactly two off-diagonal legs. A surviving structure constant has three corner legs. Applying \(K\) to the three tensor legs therefore gives the deleted tensor with coefficient one, proving \(f-T_{I-p}=LK\) with the source's index ordering and signs. Its mean is \(\mathbb EK=I_d/(N+1)\), hence \(\mathbb ELK=3f/(N+1)\).

Source equations (5)–(8) were checked against the pure-projector moment \(\mathbb Ep^{\otimes r}=\sum_{\pi\in S_r}V_\pi/[N(N+1)\cdots(N+r-1)]\). In particular,

\[
\mathbb EA_aA_b=\frac{\delta_{ab}}{N(N+1)},
\qquad
\mathbb EA_aA_bA_c=\frac{d_{abc}}{N(N+1)(N+2)}.
\tag{3}
\]

The degree-one projection of \(A_aA_b\) is \(d_{abe}A_e/(N+2)\). Subtracting it and the scalar mean gives the source's \(H\), which is orthogonal to both lower degrees. The fourth moment then gives \(\mathbb E(H\otimes H)=4P_2/D_4\), with exactly the four terms of the displayed projector in source equation (7). Generator completeness verifies its idempotence, rank \(N^2(N-1)(N+3)/4\), and orthogonality to the scalar and symmetric adjoint components.

Using \(d_{abq}d_{abr}=2(N^2-4)\delta_{qr}/N\), the complete centered covariance is

\[
\operatorname{Cov}(K)
=\frac{N-2}{2(N+1)(N+2)}P_1
+\frac4{N(N+1)(N+2)(N+3)}P_2,
\qquad
(P_1)_{ab,ce}=\frac{N\,d_{abq}d_{ceq}}{2(N^2-4)}.
\tag{4}
\]

Both components are positive and orthogonal. In particular the degree-one coefficient of \(K-\mathbb EK\) is \(N/[2(N+2)]\), which is essential for the adjoint response coefficient.

Source equation (9) correctly contracts all three legs: the boson leg gives \(D_{SX_I}\), and the two fermion legs give \(\widehat SM+M\widehat S\). Consequently source equation (10) has exactly the coefficient \(N/[4(N+1)(N+2)^2]\) in front of \(\sum_qB_q^2\) and \(4/D_4\) in front of the harmonic response sum. This calculation uses the centered covariance. It therefore retains the subtraction \(9F^2/(N+1)^2\), and does not replace a centered variance by an uncentered square estimate.

## Harmonic check

Source equations (11)–(15) use the independently established [current bound](../msg/pinned-yukawa-current18.md), \(\sum_{I,a}(J_I^a)^2\le240N(N^2-1)I\), and \(\|M\|_{\mathrm{op}}^2\le18R^2\). For the boson response, the coefficients before symmetric projection are \(\sum_Ix_I^bJ_I^a\). Vector Cauchy–Schwarz and the contractivity of an orthogonal coefficient projection prove

\[
\sum_\mu\mathcal R_b(S_\mu)^2
\le R^2\sum_{I,a}(J_I^a)^2.
\tag{5}
\]

For the fermion response, \(\|I_{16}\otimes S\|_{\mathrm{HS}}=4\|S\|_{\mathrm{HS}}\), so its coefficient map has Hilbert–Schmidt operator norm at most \(8\|M\|_{\mathrm{op}}\). A normalized elementary skew matrix on \(m_F=16(N^2-1)\) Majoranas has Clifford lift square \(I/8\). There are \(m_F(m_F-1)/2\) such matrices. Hence

\[
\sum_\nu\mathcal L(E_\nu)^2=\frac{m_F(m_F-1)}{16}I,
\qquad
\sum_\mu\mathcal R_f(S_\mu)^2
\le4m_F(m_F-1)\|M\|_{\mathrm{op}}^2I.
\tag{6}
\]

The second inequality applies the positive Gram-matrix bound to the complete response map before taking individual Clifford norms. It remains valid for operator coefficients because a positive coefficient matrix factors into a sum of squares. Combining (5)–(6) with \((A+B)^2\le2A^2+2B^2\) reproduces the source's

\[
C_{2,N}
=\frac{1920N(N^2-1)+576m_F(m_F-1)}{N(N+1)(N+2)(N+3)}
<149376.
\tag{7}
\]

No thermal, gauge, or occupation restriction enters this bound.

## Weighted current check

Source equations (16)–(23) concern full complex matrix fermions. Unitary covariance allows diagonal \(X\). Direct CAR expansion independently gives

\[
\sum_{j,k}c_{ij}^{\dagger}c_{ik}c_{lk}^{\dagger}c_{lj}
=(N\delta_{il}+1)n_i-E_{il}E_{li}.
\tag{8}
\]

Multiplying by \(x_ix_l\) proves source equation (18), including its trace term and negative sign. If all \(x_i\ge0\), every term \(x_ix_lE_{il}E_{li}\) is positive and the remaining two terms are each bounded by \(N^2\operatorname{Tr}X^2I\). Splitting a general Hermitian \(X\) into its positive and negative spectral parts and using the operator square inequality gives the right-current constant \(4N^2\).

For the left current, the trace-normalized \(U(k)\) Casimir in source equation (20) is correct: the diagonal contribution is \(\sum_j\nu_j^2\), while each raising–lowering pair contributes \(\nu_i-\nu_j\). The row occupation rectangle gives \(0\le\lambda_i\le N\), and branching to \(U(N-1)\) gives \(\mu_i\le\lambda_i\) and last-row occupation \(r=|\lambda|-|\mu|\). The sum \(S_N\) contains two copies of \(r^2\); the Casimir difference contains one. Thus the extra \(+r^2\) in source equation (21) has the correct sign.

Expanding the difference gives exactly the source's expression

\[
\sum_{i<N}(\lambda_i-\mu_i)(\lambda_i+\mu_i+N-2i)
+\sum_{i<N}\lambda_i+\lambda_N^2-(N-1)\lambda_N.
\tag{9}
\]

The first factor sum is at most \(3N(r-\lambda_N)\), and the remaining terms are at most \(N^2\), proving the stated \(4N^2\) Casimir-difference bound. This yields \(S_i\le5N^2I\). Hermitian-basis completeness and \((x_i+x_j)^2\le2x_i^2+2x_j^2\) then give the left-current constant \(10N^2\) in source equation (23).

The [weighted-current companion](../msg/weighted-fermion-car-bound18.md) independently proves the stronger \(S_i\le(3N^2-N)I\) without branching. Its creation matrix \(C_{ja}=c_{ja}^{\dagger}\) has \(CC^{\dagger}=[E_{jk}]\). The commuting generators \(G_{ab}=I\otimes E_{ab}-e_{ba}\otimes I\), followed by a maximal-weight vector inside an eigenspace of \(CC^{\dagger}\), give \(\|C\|^2\le n+m-1\). At the first nonzero row component \(r\), the eigenvector equation is \(\lambda\psi_r=(E_{rr}+n-r)\psi_r\), fixing the sign and bound. Applying this estimate to particles and holes gives \(S_i\le m(n+2m-1)I\), and hence the stated stronger matrix-case constant. This separate proof supports the canonical source's weaker constant and was also checked completely.

For \(q\) signed species, operator Cauchy–Schwarz contributes a factor \(q\), and summing the one-species bound contributes another \(q\). Thus the \(q^2\) factor in source equation (17) is correct. The unitary transpose map interchanges left and right multiplication, so the same bounds cover the two transposed actions used later. An absolute operator bound on each row–column cross contraction is neither asserted nor needed.

## Fermion compression check

Source equation (24) follows by multiplying left and right actions, using \(D_X=i\operatorname{ad}_X\) and \(d_Z=P_0(L_Z+R_Z)P_0\):

\[
D_{d_ZX}+\{d_Z,D_X\}
=2iP_0[\operatorname{ad}_{XZ+ZX}+L_XR_Z-L_ZR_X]P_0.
\tag{10}
\]

For one spatial direction, the real gamma matrix has eight eigenvalues of each sign. Pairing inside each sign sector gives four complex species per sign, hence eight in total. If \(c=(\chi_1+i\chi_2)/\sqrt2\) and \(B\) is real skew, direct CAR expansion gives

\[
ic^{\dagger}Bc
=\frac i2(\chi_1^{\mathsf T}B\chi_1+
\chi_2^{\mathsf T}B\chi_2).
\tag{11}
\]

The cross terms cancel, and there is no scalar normal-ordering correction. Thus the coefficient multiplying the Hermitian bracket in (10) after complex second quantization is minus two, exactly as stated in the source.

The complexified adjoint color space is the traceless complex matrix space. Adjoining an empty trace mode embeds its whole Fock space into the full matrix Fock space. For this isometry \(J\), compression gives \(J^*\mathrm d\Gamma(H)J=\mathrm d\Gamma(P_0HP_0)\), and

\[
J^*T^2J-(J^*TJ)^2
=J^*T(I-JJ^*)TJ\ge0
\tag{12}
\]

for every Hermitian \(T\). This proves the required direction of square compression. The procedure retains every adjoint mode and imposes no fermionic gauge-singlet constraint. It also applies to the signed sum over species.

Each of the four actions in the bracket in (10) is Hermitian. The coefficient two contributes a square factor four, and the four-term operator square inequality contributes another factor four. Taking \(q=8\) therefore gives

\[
16\cdot8^2(10+10+4+4)=28672,
\qquad
9\cdot28672=258048,
\qquad
258048/4=64512.
\tag{13}
\]

These are exactly the constants in source equations (25)–(27). Extending the traceless basis to the full Hermitian basis adds positive squares. Choosing a separate gamma diagonalization for each spatial direction is legitimate because each estimate holds on the same entire fermion factor; the nine-term square inequality then combines them. The adjoint covariance coefficient yields \(C_{1,N}<64512\), and together with (7) gives \(C_*=149376+64512=213888\). Source equations (24)–(28) pass.

## Flag check

Source equations (30)–(34) extend the bound to every \(N>n\ge2\). Along the revealed nested flag the filtration increases while rank decreases. With \(b_r=r(r^2-1)\), the adjacent coefficient is exactly \(b_{r-1}/b_r\). Hence \(M_r=(b_n/b_r)F_r\), in decreasing rank, is a self-adjoint matrix-valued martingale. Distinct increments have both ordered cross expectations zero, by conditioning the later mean-zero increment on the earlier flag. Commutation of different Yukawa operators is not assumed.

The conditional adjacent bound acts on all \(16(r^2-1)\) corner Majoranas and the identity on the omitted fermion factor. This even-dimensional corner CAR space permits the usual tensor-factor realization of the even quadratic operators. The projected bosonic argument and trace-normalized color basis are exactly those of the rank-\(r\) theorem; no rank dilation or new coupling factor appears. The endpoint corner is Haar, and the marginal radius twirl gives \(\mathbb ER_r^2=(r^2-1)R^2/(N^2-1)\). These facts prove the exact martingale variance sum and its bound in source equation (31).

The coefficient in source equation (32) was simplified independently:

\[
\frac{(b_n/b_{r-1})^2d_r/d_N}
{Na(b_n/b_{r-1}-b_n/b_r)}
=\frac{d_rb_r}{b_{r-1}(b_r-b_{r-1})}
=\frac{(r+1)^2}{3r(r-2)}
\le\frac{16}{9}.
\tag{14}
\]

Here \(b_r-b_{r-1}=3r(r-1)\), and the last inequality is equivalent to \((r-3)(13r+1)\ge0\). It holds at every step, including equality at \(r=3\). The positive differences telescope to \(1-a\), which gives exactly the factor \(Na(1-a)\) in source equation (33). The rank restriction \(n\ge2\) ensures that no zero \(b_1\) enters the argument.

## Actual ensemble and domain

At each fixed bosonic configuration all operators in the covariance and martingale calculations are finite matrices on the full fermion factor. Thus their conditional expectations and products have no unbounded-generator domain issue. The proved positive operator bound is dominated by a constant times \(R^2I\), so it integrates as a finite quadratic-form bound in every relevant state with finite radius moment.

The exact separation identity, already proved for the complete physical joint ensemble, is \(\mathcal B_F=\kappa_F\langle\mathcal V_{N,n}\rangle_{\bar\rho}/[N^2a(1-a)]\). Radius preservation then proves source equation (34) directly. Neither equality of input and output variances nor a fermion-only Gauss constraint is used. For adjacent ranks, source equation (29) is also correct: its last coefficient inequality reduces to \((N-3)(13N+1)\ge0\).

At fixed positive regulator mass and on a compact positive inverse-temperature band, the established input radius estimate is \(\langle R^2\rangle_\rho=O(N)\), uniformly in rank. It gives the claimed actual \(O(1)\) separation allowance uniformly over all \(N>n\ge2\), and division by \(n^2-1\) gives \(O(n^{-2})\). The earlier finite-channel variance comparison remains valid but is not needed for this upper estimate. In the adjacent grade-four decomposition, subtracting the nonnegative scalar radius term from the bounded total variance also gives the stated one-sided \(O(N)\) original-Gibbs grade-four expectation.

## Final scope

All thirty-four source equations, their supporting arguments, and the leading full-rank statement pass. The proof establishes the uniform Yukawa variance and actual separation estimate; it leaves the separate scalar Gram pin, mixed reference heat logarithm, identification of the true separated-reference marginal, and complete canonical rank comparison to their own arguments. It does not assert existence of the full thermal limits or the low-temperature coefficient.

The prior covariance calculation includes independent numerical tensor checks for \(N=2,3,4,5\), and the weighted-current companion records full-Fock CAR checks for \(N=2,3\). These corroborate conventions; the all-rank result rests on the complete analytical derivations reviewed above. The canonical source was not modified during this review. Only this new review file was created.
