# Adaptive quadratic generator

This note bounds a complex-linear coordinate dilation on the original, fixed Schur carrier. In particular, the estimate includes the pair creation and annihilation terms of a nonunitary dilation. It does not apply a fixed-degree estimate to a squeezed state. The input flavor estimate is [normal-screen.md](normal-screen.md), whose full source and the unit entry were read. All equations (1)–(26), including the weaker mean-color hypothesis following (6), pass the independent [adaptive-quadratic-generator-review.md](adaptive-quadratic-generator-review.md).

## Statement

Let \(\mathcal H=\mathbb C^n\otimes\mathbb C^r\), with \(2\le r\le n\). There are two independent boson families \(a_\mu,b_\mu\), indexed by \(\mathcal H\). The common coordinate flavor action is
\[
\Gamma_{\mathrm s}(1_n\otimes g)_a
\otimes\Gamma_{\mathrm s}(1_n\otimes\overline g)_b,
\qquad g\in U(r).
\tag{1}
\]
Let \(\mathcal T_r\) average a density matrix under (1). Its input can be arbitrarily entangled with an external system. Assume that its two bosonic factors lie in the fixed color Schur sectors \(\alpha,\beta\), and put
\[
\ell=|\alpha|+|\beta|,\qquad
C=c_\alpha+c_\beta,\qquad
c_\alpha=\sum_i\alpha_i(\alpha_i+n+1-2i).
\tag{2}
\]
No average over color is used.

Let \(J_j\) be complex matrices on \(\mathcal H\), indexed by real derivative directions. Suppose
\[
\sum_jJ_j^*J_j\le a1,\qquad
\sum_jJ_jJ_j^*\le a1,\qquad
\left\|\sum_jx_jJ_j\right\|_{\mathrm{HS}}^2
\le d\sum_jx_j^2
\quad(x_j\in\mathbb R).
\tag{3}
\]
Set
\[
S_j=\frac{J_j+J_j^*}{2},\qquad
K_j=\frac{J_j-J_j^*}{2},\qquad
b=\frac dr,\qquad
D=\sum_j\operatorname{Tr}S_j^2.
\tag{4}
\]
The anti-self-adjoint coordinate generator is defined on the oscillator core by
\[
\mathsf D(J)=\operatorname{Re}\operatorname{Tr}J
+\sum_\mu\left[
(Jz)_\mu\partial_{z_\mu}
+(\overline J\overline z)_\mu\partial_{\overline z_\mu}
\right].
\tag{5}
\]
Then, on the original sector (2), the following is a quadratic-form inequality after the flavor average:
\[
\boxed{\;
\mathcal T_r^*\left(\sum_j\mathsf D(J_j)^*\mathsf D(J_j)\right)
\le
D+4a\ell+4\left(b+\frac ar\right)(C+n\ell).
\;}
\tag{6}
\]
In particular \(D\le nra\). This last estimate is optional: keeping the actual value of \(D\) preserves any better vacuum derivative bound. The constants in (6) do not depend on rank, the partitions, or external correlations.

The directional Hilbert–Schmidt hypothesis in (3) is only a sufficient way to obtain \(b\). More generally, keep the two row/column bounds in (3) and choose any \(b\ge0\) such that each of the two mean-color families \(A_j^S=r^{-1}\operatorname{Tr}_{\mathrm F}S_j\) and \(A_j^K=r^{-1}\operatorname{Tr}_{\mathrm F}(iK_j)\) satisfies \(\|\sum_jx_jA_j^S\|_{\mathrm{HS}}^2\le b\sum_jx_j^2\), respectively \(\|\sum_jx_jA_j^K\|_{\mathrm{HS}}^2\le b\sum_jx_j^2\), for every real family \((x_j)\). Then (6) and its specialization (25) hold with that \(b\), without any directional bound on the full matrices \(J_j\). In particular both mean-color families vanishing permits \(b=0\), regardless of the full directional Hilbert–Schmidt norm.

## Coordinate generator

Use the oscillator normalization
\[
z=\frac{a+b^\dagger}{\sqrt{2M}},\qquad
\partial_z=\sqrt{\frac M2}(b-a^\dagger),\qquad
\partial_{\overline z}=\sqrt{\frac M2}(a-b^\dagger).
\tag{7}
\]
For a matrix \(H\) define the bilinear annihilator
\[
\mathsf P(H)=a^{\mathsf T}Hb.
\]
Normal ordering (5) gives the exact identity
\[
\mathsf D(J)
=-d\Gamma_a(K)+d\Gamma_b(K^{\mathsf T})
+\mathsf P(S^{\mathsf T})-\mathsf P(S^{\mathsf T})^*.
\tag{8}
\]
The scalar from normal ordering is
\(-(\operatorname{Tr}J+\operatorname{Tr}\overline J)/2\), which cancels the scalar in (5). Thus (8) is independent of the reference frequency \(M\).

The number-preserving term in (8), the pair annihilator, and the pair creator take a vector of degrees \((|\alpha|,|\beta|)\) to three mutually orthogonal bidegrees. Consequently their squared norms add exactly. The two number-preserving terms can be bounded by the squared triangle inequality. These assertions also apply to the mixed states and external correlations specified above.

For clarity about a varying finite dilation, define
\[
(U_B\phi)(z)=|\det_{\mathbb C}B|\,\phi(Bz)
\]
for an invertible complex matrix \(B\). This is unitary on the flat real-coordinate \(L^2\) space. If \(B=B(x)\) is differentiable, then
\[
U_B^*\partial_jU_B
=\mathsf D\big((\partial_jB)B^{-1}\big).
\tag{9}
\]
The order in this formula follows by substituting \(z\mapsto B^{-1}z\) after differentiating \(U_B\). For a varying input section \(\psi(x)\), the ordinary product rule gives \(\partial_j(U_B\psi)=U_B(\partial_j\psi+\mathsf D(J_j)\psi)\). Therefore (6), together with the squared triangle inequality, bounds the derivative of the squeezed section using only the original Schur sectors. This statement requires the coefficient bounds (3) for its actual logarithmic derivatives \(J_j\).

## Pair annihilation

We first prove a separate estimate. Let \(H_j=H_j^*\) on \(\mathcal H\), with
\[
\sum_jH_j^2\le a1,\qquad
A_j=\frac1r\operatorname{Tr}_{\mathrm F}H_j,\qquad
\left\|\sum_jx_jA_j\right\|_{\mathrm{HS}}^2
\le b\sum_jx_j^2.
\tag{10}
\]
Then
\[
\boxed{\;
\mathcal T_r^*\left(\sum_j\mathsf P(H_j)^*\mathsf P(H_j)\right)
\le\frac12\left(b+\frac{ra}{r^2-1}\right)C.
\;}
\tag{11}
\]
The same statement applies to the transposes \(H_j^{\mathsf T}\), since transposition preserves both bounds in (10).

Choose a trace-orthonormal Hermitian flavor basis \(f_0=1/\sqrt r,f_v\), with \(f_v\) traceless for \(v>0\), and write
\[
H_j=A_j\otimes1+\sum_{v>0}C_{jv}\otimes f_v,\qquad C_{jv}=C_{jv}^*.
\tag{12}
\]
The mean and traceless parts have zero mixed term after averaging. Moreover
\[
\sum_{j,v>0}C_{jv}^2
=\operatorname{Tr}_{\mathrm F}\sum_jH_j^2-r\sum_jA_j^2
\le ra1.
\tag{13}
\]

For the mean part, the real coefficient Gram bound in (10) implies
\[
\sum_j\mathsf P(A_j\otimes1)^*\mathsf P(A_j\otimes1)
\le b\sum_u\mathsf P(t_u\otimes1)^*\mathsf P(t_u\otimes1),
\tag{14}
\]
where \(t_u\) is any trace-orthonormal Hermitian color basis. Its rightmost sum equals
\(\sum_{f,h}E^a_{fh}E^b_{fh}\), where \(E^a_{fh}=\sum_i a_{if}^\dagger a_{ih}\) and similarly for \(b\). Equivalently it is the cross contraction of two commuting Hermitian flavor-generator families, with transposition on one family. The operator Cauchy inequality and the elementary color-flavor Casimir identity give
\[
\sum_u\mathsf P(t_u\otimes1)^*\mathsf P(t_u\otimes1)
\le\frac12(\mathcal C_r^a+\mathcal C_r^b)
=\frac12\left[C+(r-n)\ell\right]
\le\frac C2.
\tag{15}
\]
The last inequality uses \(r\le n\).

For the traceless part, common flavor rotation acts on the coefficient as
\((1\otimes g)^{\mathsf T}H_j(1\otimes\overline g)\). Since \(\overline g\) is Haar as well, the usual conjugation identity applies. In components its covariance is
\[
\int\overline{(g^*f_vg)_{fg}}\,
(g^*f_wg)_{ht}\,dg
=\frac{\delta_{vw}}{r^2-1}
\left(\delta_{gt}\delta_{fh}-\frac1r\delta_{gf}\delta_{ht}\right).
\tag{16}
\]
Write \(\xi=(j,v)\), \(C_\xi=C_{jv}\), and introduce the color generators
\(E^a_{ik}=\sum_fa_{if}^\dagger a_{kf}\), \(E^b_{jl}=\sum_gb_{jg}^\dagger b_{lg}\). Direct substitution of (16) yields
\[
\mathcal T_r^*\left(
\sum_j\mathsf P(H_j-A_j\otimes1)^*
\mathsf P(H_j-A_j\otimes1)\right)
=\frac1{r^2-1}
\left[
\mathcal A-\frac1r\sum_\xi
\mathsf P(C_\xi\otimes1)^*\mathsf P(C_\xi\otimes1)
\right],
\tag{17}
\]
where
\[
\mathcal A=
\sum_{\xi,i,j,k,l}
\overline{(C_\xi)_{ij}}(C_\xi)_{kl}
E^a_{ik}E^b_{jl}.
\tag{18}
\]
The subtracted term in (17) is positive.

To bound \(\mathcal A\), put \(\Psi(X)=\sum_\xi C_\xi XC_\xi\). Equation (13) implies that both its Schatten-one and Schatten-infinity operator norms are at most \(ra\); interpolation gives \(\|\Psi\|_{\mathrm{HS}\to\mathrm{HS}}\le ra\). In the Hermitian color basis the real coefficient matrix
\[
F_{uv}=\operatorname{Tr}\left(t_u^{\mathsf T}\Psi(t_v)\right)
\]
is the matrix of \(\Psi\) followed by transposition, up to the choice of row-versus-column convention. Thus \(\|F\|_{\mathrm{op}}\le ra\). Direct contraction in (18) gives
\[
\mathcal A=\sum_{u,v}F_{uv}\,d\Gamma_a(t_u)d\Gamma_b(t_v)
\le\frac{ra}{2}\left(\mathcal C_n^a+\mathcal C_n^b\right)
=\frac{ra}{2}C.
\tag{19}
\]
For the inequality, apply Cauchy to the two vectors of operators acting on the same state; the two generator families commute. Equations (14)–(19) prove (11). This proof makes no assumption on joint positive/negative correlations.

## Pair creation

For an arbitrary matrix \(H\), normal ordering gives
\[
[\mathsf P(H),\mathsf P(H)^*]
=\operatorname{Tr}(HH^*)
+d\Gamma_a((HH^*)^{\mathsf T})
+d\Gamma_b(H^*H).
\tag{20}
\]
For a Hermitian family as in (10), the sum of its last two terms is bounded by \(a\ell\). The creation and annihilation outputs are orthogonal on a fixed bidegree. Equations (11) and (20) therefore imply
\[
\mathcal T_r^*\left(
\sum_j(\mathsf P(H_j)-\mathsf P(H_j)^*)^*
(\mathsf P(H_j)-\mathsf P(H_j)^*)\right)
\le
\sum_j\operatorname{Tr}H_j^2+a\ell
+\left(b+\frac{ra}{r^2-1}\right)C.
\tag{21}
\]
This retains the exact vacuum term. In particular it does not estimate pair creation by the square of the total occupation.

## Combination

For the matrices in (4),
\[
\sum_j(S_j^2+(iK_j)^2)
=\frac12\sum_j(J_jJ_j^*+J_j^*J_j)
\le a1.
\tag{22}
\]
Both Hermitian families thus satisfy the square bound in (10). Hermitian and anti-Hermitian projection are contractions for the real Hilbert–Schmidt norm. Normalized partial trace has norm \(r^{-1/2}\). Consequently the directional bound in (3) proves (10) for each family with \(b=d/r\).

For the weaker formulation following (6), the mean-color Gram bounds are assumed directly. The remaining proof uses only those bounds and the square bounds from (22).

Apply the flavor estimate (3) in [normal-screen.md](normal-screen.md) to each number-preserving term in (8), and use the squared triangle inequality between those two terms. This gives
\[
2bC+2a\ell+
\frac{2ra(C+n\ell)+2a\ell}{r^2-1}.
\tag{23}
\]
Applying (21) to the pair term and adding the orthogonal contributions gives the stronger intermediate bound
\[
D+3a\ell+3bC+
\frac{3raC+2ran\ell+2a\ell}{r^2-1}.
\tag{24}
\]
For \(r\ge2\), \(r/(r^2-1)\le4/(3r)\) and \(1/(r^2-1)\le1/3\). Formula (24) is bounded by the right side of (6).

If both partitions have at most \(r\) rows and \(r\le n/4\), their Casimir formulas give \(C\ge n\ell/2\). Equation (6) then has the useful specialization
\[
\mathcal T_r^*\left(\sum_j\mathsf D(J_j)^*\mathsf D(J_j)\right)
\le D+14\left(b+\frac ar\right)C.
\tag{25}
\]
Indeed \(4a\ell\le8aC/n\le2aC/r\), while \(C+n\ell\le3C\).

For a positive dilation \(B=\Omega^{1/2}\), its exact vacuum term also has an intrinsic expression. The identity \(d\Omega=B\,dB+(dB)B\) gives \(2S=B^{-1}(d\Omega)B^{-1}\), so
\[
D=\frac14\sum_j
\operatorname{Tr}\left(
\Omega^{-1}(\partial_j\Omega)\,
\Omega^{-1}(\partial_j\Omega)\right).
\tag{26}
\]
This agrees with the squared derivative of the normalized complex Gaussian vacuum; it does not require commutation of \(\Omega\) and its derivatives.

All calculations begin on the finite-occupation oscillator core. Their right sides are scalar on the fixed sectors, so they extend to their Hilbert-space closures, with arbitrary external tensor factors. They apply pointwise to an \(x\)-dependent family satisfying (3); integrating them requires the ordinary measurability and finite-form hypotheses. The result supplies the algebraic Fock-space part of an adaptive derivative estimate. It does not prove the row/column or directional bounds for a particular compressed normal Gaussian, and it gives no tube-support or full physical Hamiltonian estimate on its own.
