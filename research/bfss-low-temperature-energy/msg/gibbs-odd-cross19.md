# Physical odd cross bound

The actual full-singlet Gibbs expectation of the odd force cross term satisfies the required lower bound

\[
\boxed{\langle\mathcal C_G\rangle\ge-\varepsilon\langle|G|^2\rangle-C_{\varepsilon,m,I}N^3,\qquad\varepsilon>0.}
\tag{1}
\]

Here \(G=\nabla V\), the positive mass is fixed, and inverse temperature lies in a fixed compact interval \(I\Subset(0,\infty)\). This is a thermal expectation statement, not a pointwise multiplication bound. It closes the cross-term hypothesis of the [physical odd force probe](gibbs-odd19.md), leaving that source's sixth transfer moment as an unresolved sufficient estimate. No force power gain or rank limit follows without that additional estimate.

The complete [entry](../ENTRY.md) and [problem](../input/problem.md) were read. The [canonical force reduction](../work/quartic-response-force.md) supplies the established actual Gibbs bounds \(\langle R^2\rangle=O(N)\), \(\langle V\rangle=O(N^2)\), all fixed radial moments, and the full-fermion force-current estimate. An independent delegated checker read the complete final source and passed every displayed identity, bound, and proof paragraph, including the gamma decomposition, all CAR lift signs, the kinetic Gauss term, the single-species Casimir, and the cutoff passage. The sixth-moment implication uses the separately checked physical odd force probe. The Yukawa double-commutator mechanism was proposed by the coordinating agent during this calculation.

## Convention

Set \(d=N^2-1\), \(R^2=\sum_I\operatorname{Tr}X_I^2\), and use

\[
[t^a,t^b]=if^{abc}t^c,\qquad
(D_I)_{ab}=f^{acb}x_I^c,\qquad
\mathsf S=\sum_JD_J^2,\qquad
q(A)=-\frac i2\psi^{\mathsf T}A\psi.
\tag{2}
\]

The matrices \(D_I\) are real skew and satisfy \([D_X,D_Y]=D_{x\times y}\). Spin and color tensor factors in \(q\) are understood. For real skew one-particle matrices,

\[
[q(A),q(B)]=-i q([A,B]),\qquad
\|i\psi^{\mathsf T}A\psi\|=\frac12\|A\|_1.
\tag{3}
\]

The Yukawa multiplier is \(F=q(\sum_I\Gamma^I\otimes D_I)\). The gamma convention is \(\Gamma^{IJ}=\tfrac12[\Gamma^I,\Gamma^J]\); \(\Gamma^{IJK}\) is fully antisymmetrized with weight one. Every spatial index sum below is ordered unless explicitly restricted.

For the physical odd operators of the force probe, the spin-summed anticommutator has the exact multiplication expression

\[
\mathcal C_G
=i\psi_\beta^a\psi_\gamma^b
(\Gamma^I\Gamma^{JK})_{\beta\gamma}
f^{bcd}x_J^c\,\partial_{x_K^d}G_I^a.
\tag{4}
\]

The first-order principal part cancels because \(\operatorname{tr}(\Gamma^I\Gamma^{JK})=0\). Its normalization check is \(\mathcal C_X=-16F\).

## Gamma decomposition

The force and its Hessian blocks are

\[
G_I=-N\sum_JD_J^2x_I,\qquad
H_{IK}=N(2D_KD_I-D_ID_K-\delta_{IK}\mathsf S).
\tag{5}
\]

Thus the raw one-particle matrix in (4) is \(-\sum_{IJK}\Gamma^I\Gamma^{JK}\otimes H_{IK}D_J\). Taking its skew part and using
\(\Gamma^I\Gamma^{JK}=\Gamma^{IJK}+\delta_{IJ}\Gamma^K-\delta_{IK}\Gamma^J\), its gamma-one color coefficient is

\[
M_L=N\left(\sum_JD_JD_LD_J-\frac92\{\mathsf S,D_L\}\right)
=\frac12D_{G_L}-4N\{\mathsf S,D_L\}.
\tag{6}
\]

The second equality uses \(D_{G_L}=-N\sum_J[D_J,[D_J,D_L]]\). The gamma-three color coefficient is symmetric; therefore it combines with the skew gamma-three matrix to produce a skew full coefficient. The exact decomposition is

\[
\begin{aligned}
\mathcal C_G&=-F(G)+\mathcal J_G+\mathcal T_G,\\
\mathcal J_G&=-4iN\psi^{\mathsf T}\sum_L\Gamma^L\otimes\{\mathsf S,D_L\}\psi,\\
\mathcal T_G&=-3iN\psi^{\mathsf T}\sum_{IJK}\Gamma^{IJK}\otimes D_ID_JD_K\psi\\
&=-\frac{3iN}{2}\psi^{\mathsf T}\sum_{IJK}\Gamma^{IJK}\otimes D_I[D_J,D_K]\psi.
\end{aligned}
\tag{7}
\]

No Jacobi cancellation removes the last term in general.

## Controlled gamma-three term

The adjoint normalization gives

\[
\|D_X\|_{\mathrm{HS}}^2=2N|X|^2,\qquad
\sum_{J,K}|x_J\times x_K|^2=\frac{4V}{N}.
\tag{8}
\]

Use (3), \(\|AB\|_1\le\|A\|_{\mathrm{HS}}\|B\|_{\mathrm{HS}}\), and \(\|\Gamma^{IJK}\|_1=16\) for distinct indices. This gives

\[
\|\mathcal T_G\|
\le24N^2\sum_{I,J,K\ \mathrm{distinct}}|x_I|\,|x_J\times x_K|
\le672\sqrt2\,N^{3/2}R\sqrt V.
\tag{9}
\]

For the last Cauchy–Schwarz bound, each \(|x_I|^2\) occurs \(56\) times and each ordered \(|x_J\times x_K|^2\) occurs seven times. In particular,

\[
|\langle\mathcal T_G\rangle|
\le672\sqrt2\,N^{3/2}\sqrt{\langle R^2\rangle\langle V\rangle}
=O_{m,I}(N^3).
\tag{10}
\]

## Physical Yukawa multiplier

Introduce the 81 Hermitian gauge-invariant linear multipliers

\[
Y_{IJ}=q(B_{IJ}),\qquad B_{IJ}=\Gamma^I\otimes D_J,\qquad
A=\sum_L\Gamma^L\otimes D_L.
\tag{11}
\]

They preserve the full physical singlet space. The gamma identity \(\sum_I\Gamma^I\Gamma^L\Gamma^I=-7\Gamma^L\) gives

\[
\begin{aligned}
\sum_{I,J}[B_{IJ},[B_{IJ},A]]
&=9\{\mathsf S,A\}+14\sum_L\Gamma^L\otimes\sum_JD_JD_LD_J\\
&=16\{\mathsf S,A\}+\frac7N\sum_L\Gamma^L\otimes D_{G_L}.
\end{aligned}
\tag{12}
\]

Applying (3) twice preserves the sign in the ordering \([Y,[F,Y]]\). Equations (6)–(7) therefore become

\[
\boxed{
\mathcal C_G
=\frac N2\sum_{I,J}[Y_{IJ},[F,Y_{IJ}]]
-\frac92F(G)+\mathcal T_G.}
\tag{13}
\]

This rewrites the otherwise uncontrolled gamma-one cubic current as a physical thermal double commutator, plus the already absorbable force current.

## Kinetic cost

Write \(D_a=D_{t^a}\), and set

\[
y_{Ia}=q(\Gamma^I\otimes D_a),\qquad
Q_F^a=-\frac i2f^{abc}\sum_\beta\psi_\beta^b\psi_\beta^c,
\qquad C_F=\sum_a(Q_F^a)^2.
\tag{14}
\]

Thus \(Y_{IJ}=x_J^ay_{Ia}\), while the bosonic charge is \(Q_B^a=\sum_Jf^{abc}x_J^bp_J^c\). The current commutator is
\([y_{Ib},y_{Ia}]=if^{bac}Q_F^c\). Directly expanding the kinetic double commutator yields

\[
\begin{aligned}
\sum_{I,J}[Y_{IJ},[T,Y_{IJ}]]
&=\frac9N\left(\sum_{I,a}y_{Ia}^2+Q_B\cdot Q_F\right)\\
&=\frac9N\left(\sum_{I,a}y_{Ia}^2-C_F\right)
\quad\text{on physical vectors}.
\end{aligned}
\tag{15}
\]

The last equality uses the complete Gauss constraint \((Q_B+Q_F)u=0\), not separate vanishing of either charge.

For a fixed Majorana species define \(q_\beta^a=-(i/2)f^{abc}\psi_\beta^b\psi_\beta^c\). Its exact Casimir is

\[
\sum_a(q_\beta^a)^2
=\frac18\sum_{a,b,c}(f^{abc})^2\mathbf1
=\frac{Nd}{4}\mathbf1.
\tag{16}
\]

The possible Clifford grade-four component vanishes by Jacobi. Orthogonally diagonalizing \(\Gamma^I\) writes \(y_{Ia}=-\sum_{\beta=1}^{16}\sigma_\beta q_\beta^a\), with \(\sigma_\beta\in\{\pm1\}\). Operator Cauchy–Schwarz proves

\[
\sum_a y_{Ia}^2\le64Nd\mathbf1,\qquad
\sum_{I,a}y_{Ia}^2\le576Nd\mathbf1,
\qquad
\boxed{\sum_{I,J}[Y_{IJ},[T,Y_{IJ}]]\le5184d\mathbf1}
\tag{17}
\]

on the physical core. The constants are sufficient and are not optimized.

## Thermal sign and cutoff

For a bounded Hermitian physical multiplier \(Z\) preserving the form domain, the ordinary physical Gibbs spectral sum gives

\[
\langle[Z,[H,Z]]\rangle
=\sum_{r,s}(p_r-p_s)(E_s-E_r)|Z_{rs}|^2\ge0.
\tag{18}
\]

No supertrace or charged intermediate state enters. To apply this to (11), choose real \(h\in C_c^\infty([0,\infty))\), with \(0\le h\le1\) and \(h=1\) near zero, and set \(h_L(R)=h(R/L)\). Since every \(Y_{IJ}\) is homogeneous of degree one,

\[
\begin{aligned}
\sum_{I,J}[h_LY_{IJ},[T,h_LY_{IJ}]]
={}&\frac{9h_L^2}{N}\left(\sum_{I,a}y_{Ia}^2+Q_B\cdot Q_F\right)\\
&+\frac1N\left((h_L')^2+\frac{2h_Lh_L'}R\right)\sum_{I,J}Y_{IJ}^2.
\end{aligned}
\tag{19}
\]

There is no Laplacian commutator term: its radial contraction is proportional to \([Y_{IJ},Y_{IJ}]\). Also \(\sum_{I,J}Y_{IJ}^2\le576NdR^2\mathbf1\). The derivative term in (19) is bounded by a fixed-rank constant on the cutoff annulus and tends to zero in the actual Gibbs expectation. The established radial moments dominate all cubic multiplication terms when the cutoff is removed. Scalar \(V+M\) commutes with these multipliers.

Consequently (17)–(19) prove the actual-state estimate

\[
\sum_{I,J}\langle[Y_{IJ},[F,Y_{IJ}]]\rangle
\ge-5184d.
\tag{20}
\]

Finally the complete-fermion bound \(\|F(G)\|\le\sqrt{32Nd}|G|\) gives, for every \(\varepsilon>0\),

\[
\frac92|\langle F(G)\rangle|
\le\varepsilon\langle|G|^2\rangle+\frac{162Nd}{\varepsilon}.
\tag{21}
\]

Combining (9), (13), (20), and (21) supplies an explicit version of (1):

\[
\boxed{
\langle\mathcal C_G\rangle
\ge-\varepsilon\langle|G|^2\rangle
-\left(2592+\frac{162}{\varepsilon}\right)Nd
-672\sqrt2\,N^{3/2}\sqrt{\langle R^2\rangle\langle V\rangle}.}
\tag{22}
\]

Both remainders have the required order \(N^3\) under the established fixed-mass moment bounds.

## Pointwise diagnostic

The thermal sign in (18) is essential. If only \(X_1\) is nonzero, then \(G=0\), \(\mathcal T_G=0\), and

\[
\mathcal C_G=-8iN\psi^{\mathsf T}(\Gamma^1\otimes D_1^3)\psi,
\qquad
\|\mathcal C_G\|=128N\sum_{a<b}|\lambda_a-\lambda_b|^3,
\tag{23}
\]

where \(\lambda_a\) are the eigenvalues of \(X_1\). Scaling a nonzero traceless \(X_1\) rules out a uniform pointwise force-only absorption bound. This does not contradict (22).

For comparison, a direct absolute bound on the residual in (7) does involve the unresolved single-trace fourth moment. Let \(Q=\sum_I X_I^2\) and \(Q_4=\operatorname{Tr}Q^2\). Adjoint trace expansion gives

\[
\operatorname{Tr}_{\mathrm{ad}}\mathsf S^2
=2NQ_4+2R^4+4\sum_{I,J}(\operatorname{Tr}X_IX_J)^2
\le8NQ_4.
\tag{24}
\]

The identity mode contributes zero. Thus (3) and Schatten Cauchy–Schwarz imply

\[
\|\mathcal J_G\|\le768N^2R\sqrt{Q_4}.
\tag{25}
\]

An order-\(N\) actual moment for \(Q_4\) would make this absolute estimate order \(N^3\); the existing radial moments give only order \(N^{7/2}\). The physical double-commutator argument proves the weaker lower bound actually needed without assuming that unresolved fourth-moment estimate.

## Remaining estimate

Write \(\mathfrak m_6\) for the sixth transfer moment of the physical supercharge measure in the [odd force probe](gibbs-odd19.md). That source's positive identity, together with (22), now gives

\[
\boxed{\mathfrak m_6=O_{m,I}(N^2)\quad\Longrightarrow\quad
\langle|G|^2\rangle=O_{m,I}(N^3).}
\tag{26}
\]

The hypothesis in (26) remains unproved. The cross current no longer supplies an additional independent hypothesis for this route. All constants may depend on the fixed mass and compact inverse-temperature interval; no uniform conclusion as the mass vanishes is asserted.
