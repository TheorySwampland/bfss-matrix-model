# Low-rank curvature frequency

At a zero of the traceless BFSS commutator potential shifted by a low-rank Gram source, the ordinary frozen bosonic and fermionic frequencies match up to a number of modes proportional to the source's incident color dimension. The proof uses exact curvature identities and positive spectral counts; it does not remove gauge coordinates. The frozen vacuum energy is nonnegative because the complete quadratic Hamiltonian is an average of linearized supercharge squares. Any scalar color part of the raw source contributes a further nonnegative constant.

These statements give a finite-domain harmonic heat bound whose exceptional-frequency cost is proportional to that incident dimension. They do not compare the interacting shifted heat trace with the unshifted heat trace on a global centered domain. The [entry](../ENTRY.md) was read in full, and the Markdown style skill was applied. The conventions agree with [Hamiltonian normalization](normalization.md), [balanced supercharge split](balanced-supercharge-split.md), and the [shifted core calculation](shifted-core-curvature-heat.md). These new deductions have not undergone independent review.

## Frozen setting

Let the core have rank \(n\ge2\), put

\[
\mathfrak g=\mathfrak{su}(n),\qquad d_0=n^2-1,
\qquad V=\mathfrak g^9,
\]

and use the real Hermitian convention

\[
[X,Y]_R=-i[X,Y],\qquad \langle X,Y\rangle=\operatorname{Tr}(XY).
\tag{1}
\]

The kinetic coefficient remains \(1/(2N)\), where \(N\) is the original coupling parameter; it need not equal the core rank \(n\).

Fix a tuple \(B\in V\) and a constant Hermitian antisymmetric two-form \(K\). Write \(K^0_{IJ}=K_{IJ}-\operatorname{Tr}(K_{IJ})1_n/n\), and suppose

\[
C_{IJ}:=[B_I,B_J]_R=-K^0_{IJ},\qquad I<J.
\tag{2}
\]

Thus \(B\) is a zero of the traceless shifted bosonic potential. The two-form norm sums over unordered spatial pairs. The raw shifted potential additionally contains the constant

\[
c_K=\frac{N}{2n}\sum_{I<J}\bigl(\operatorname{Tr}K_{IJ}\bigr)^2\ge0.
\]

The rank assumption below concerns the raw source \(K\). Its traceless part need not have low matrix rank, but \(\operatorname{ad}_R(K^0)=\operatorname{ad}_R(K)\), which is all that the curvature argument uses.

Assume that all \(K_{IJ}\) have a common support \(S\subset\mathbb C^n\), of dimension \(s\):

\[
K_{IJ}=P K_{IJ}P,
\qquad P=P_S.
\tag{3}
\]

For a Gram source

\[
K_{IJ}=-i(A_IA_J^\dagger-A_JA_I^\dagger),
\qquad A_I:\mathbb C^q\longrightarrow\mathbb C^n,
\tag{4}
\]

one can take \(S=\sum_I\operatorname{ran}A_I\), so \(s\le9q\). No assertion that \(B\) preserves \(S\) is made.

## Incident color space

Let \(Q=1-P\), and suppose first that \(s\ge1\). Define

\[
W_S=\{X\in\mathfrak g:QXQ=0\},
\qquad
r_S=\dim_{\mathbb R}W_S=2ns-s^2-1\le2ns.
\tag{5}
\]

The orthogonal complement is

\[
W_S^\perp=
\left\{
\begin{pmatrix}\alpha 1_S&0\\0&T\end{pmatrix}:
T=T^\dagger,\ s\alpha+\operatorname{Tr}T=0
\right\},
\tag{6}
\]

of dimension \((n-s)^2\). When \(0<s<n\), it contains both \(\mathfrak{su}(S^\perp)\) and one balanced scalar diagonal direction. That extra direction is included in the rank accounting.

Every \(\operatorname{ad}_R(K_{IJ})\) annihilates (6) and has range in \(W_S\). Hence the entire collection of curvature operators shares the same inactive input space. If \(K=0\), set \(r_S=0\) directly; there is no need to choose a nonzero support.

## Bosonic identity

Set

\[
A_I=\operatorname{ad}_R(B_I),
\qquad A_I^*=-A_I,
\qquad [A_I,A_J]=\operatorname{ad}_R(C_{IJ}).
\tag{7}
\]

The orbit map, inertia, and linearized commutator are

\[
\begin{aligned}
(\mathcal G_B\xi)_I&=A_I\xi=i[\xi,B_I],\\
\mathcal I_B&=\mathcal G_B^*\mathcal G_B=-\sum_I A_I^2,\\
(\mathcal L_BY)_{IJ}&=A_IY_J-A_JY_I,\qquad I<J.
\end{aligned}
\tag{8}
\]

The sign of \(\mathcal G_B\) agrees with the real Hermitian gauge convention in the slice calculations. Extend a two-form \(Z\) antisymmetrically to ordered indices. Then

\[
(\mathcal L_B^*Z)_J=-\sum_I A_I Z_{IJ}.
\]

Consequently

\[
\begin{aligned}
(\mathcal L_B^*\mathcal L_BY)_J
&=\mathcal I_BY_J+\sum_I A_IA_JY_I,\\
(\mathcal G_B\mathcal G_B^*Y)_J
&=-\sum_I A_JA_IY_I.
\end{aligned}
\]

Subtracting the two orders gives the exact identity

\[
\boxed{
\mathcal L_B^*\mathcal L_B+
\mathcal G_B\mathcal G_B^*
=1_9\otimes\mathcal I_B+\mathcal R_B,
\qquad
(\mathcal R_BY)_J
=\sum_I\operatorname{ad}_R(C_{IJ})Y_I.}
\tag{9}
\]

The two minus signs, from exchanging the spatial indices and from taking the adjoint of a compact adjoint action, make \(\mathcal R_B\) self-adjoint. At (2), its range lies in \(W_S^9\), so

\[
\operatorname{rank}\mathcal R_B\le9r_S.
\tag{10}
\]

Differentiating the commutator under an orbit displacement also gives

\[
\boxed{
(\mathcal L_B\mathcal G_B\xi)_{IJ}
=\operatorname{ad}_R(C_{IJ})\xi,
\qquad
\operatorname{rank}(\mathcal L_B\mathcal G_B)\le r_S.}
\tag{11}
\]

The rank in (11) is bounded by the active input dimension \(r_S\), not by the dimension of the two-form output space. No preservation of \(W_S\) by \(B_I\) is needed.

## Fermionic identity

Let \(\Gamma^I\) be the real symmetric sixteen-dimensional gamma matrices, and put \(\Gamma^{IJ}=[\Gamma^I,\Gamma^J]/2\). On \(\mathbb C^{16}\otimes\mathfrak g_{\mathbb C}\), define

\[
\mathscr D_B=-i\sum_I\Gamma^I\otimes A_I.
\tag{12}
\]

This is a Hermitian, purely imaginary matrix. Its eigenvalues occur in opposite pairs, including multiplicities. If the Majoranas are collected into \(\Psi\), with \(\{\Psi_a,\Psi_b\}=\delta_{ab}\), then the original core Yukawa operator is

\[
F_{\rm core}(B)=\frac12\Psi^{\mathsf T}\mathscr D_B\Psi.
\tag{13}
\]

Indeed, in a trace-orthonormal color basis, \((A_I)_{bc}=-f_{abc}B_I^a\). Formula (13) is therefore \(\frac i2f_{abc}B_I^a\Gamma^I_{\alpha\beta}\psi_\alpha^b\psi_\beta^c\), with the original normalization.

The Clifford relation gives

\[
\boxed{
\mathscr D_B^2
=1_{16}\otimes\mathcal I_B
-\sum_{I<J}\Gamma^{IJ}\otimes
\operatorname{ad}_R(C_{IJ}).}
\tag{14}
\]

There is no extra factor two in the unordered-pair sum. At \(C=-K^0\), the adjoint action equals \(-\operatorname{ad}_R K\), so the second term changes sign and has range in \(\mathbb C^{16}\otimes(W_S)_{\mathbb C}\). Thus

\[
\operatorname{rank}\bigl(
\mathscr D_B^2-1_{16}\otimes\mathcal I_B\bigr)
\le16r_S.
\tag{15}
\]

Complexification of the real color space does not double these ranks: its complex dimension is \(d_0\), equal to the real dimension before complexification.

## Positive spectral count

For a finite-dimensional positive operator \(A\), define

\[
\mathcal N_A(t)=\#\{\lambda(A)>t\},\qquad t>0.
\tag{16}
\]

These are high-tail counts. Including zero eigenvalues in a below-threshold count would introduce different ambient-dimension offsets.

Consider the rectangular map

\[
\mathcal T:Y\longmapsto
(\mathcal L_BY,\mathcal G_B^*Y).
\tag{17}
\]

Equation (9) shows that

\[
\mathcal T^*\mathcal T
=1_9\otimes\mathcal I_B+\mathcal R_B.
\]

On the other hand,

\[
\mathcal T\mathcal T^*
=\begin{pmatrix}
\mathcal L_B\mathcal L_B^*&\mathcal L_B\mathcal G_B\\
\mathcal G_B^*\mathcal L_B^*&\mathcal I_B
\end{pmatrix}.
\tag{18}
\]

Its difference from \(\operatorname{diag}(\mathcal L_B\mathcal L_B^*,\mathcal I_B)\) has rank at most \(2r_S\). The positive spectra of \(\mathcal T^*\mathcal T\) and \(\mathcal T\mathcal T^*\) coincide. A self-adjoint perturbation of rank \(r\) changes any high-tail count by at most \(r\): intersect the spectral subspace above the threshold with the perturbation's kernel, losing at most \(r\) dimensions, and apply the variational principle in each direction. Equations (10), (11), and (18) therefore prove

\[
\boxed{
\left|\mathcal N_{\mathcal L_B^*\mathcal L_B}(t)
-8\mathcal N_{\mathcal I_B}(t)\right|
\le11r_S,
\qquad t>0.}
\tag{19}
\]

Equation (15) similarly gives

\[
\boxed{
\left|\mathcal N_{\mathscr D_B^2}(t)
-16\mathcal N_{\mathcal I_B}(t)\right|
\le16r_S.}
\tag{20}
\]

The bosonic frequencies are the square roots of the eigenvalues of \(\mathcal L_B^*\mathcal L_B\). The fermionic positive frequencies are the positive eigenvalues of \(\mathscr D_B\), so their count above \(\omega>0\) is \(\frac12\mathcal N_{\mathscr D_B^2}(\omega^2)\). Consequently

\[
\boxed{
\left|
\#\{\omega_{\rm bos}>\omega\}
-\#\{\omega_{\rm fer}>\omega\}
\right|\le19r_S,
\qquad \omega>0.}
\tag{21}
\]

These bounds retain every bosonic coordinate and the complete ordinary fermion module. No gauge momentum, charged state, or zero mode has been deleted.

## Frozen vacuum floor

Let \(Y\) denote the full fluctuation tuple around \(B\). Since the constant potential part of the traceless shifted supercharge vanishes at (2), its linearization is

\[
Q_{N,\alpha}^{\rm lin}
=\frac1{\sqrt N}p_I^a\Gamma^I_{\alpha\beta}\psi_\beta^a
+\sqrt N\sum_{I<J}
(\mathcal L_BY)_{IJ}^a
\Gamma^{IJ}_{\alpha\beta}\psi_\beta^a.
\tag{22}
\]

The exact spinor-averaged square is

\[
\boxed{
H_{\rm lin}
=\frac1{16}\sum_\alpha(Q_{N,\alpha}^{\rm lin})^2
=-\frac1{2N}\Delta_Y
+\frac N2\|\mathcal L_BY\|^2
+F_{\rm core}(B)\succeq0.}
\tag{23}
\]

The equality is an ordinary-space form identity on compactly supported smooth functions. The averaged first-order gauge terms vanish by the gamma traces; no Gauss constraint is imposed.

The bosonic oscillator frequencies in (23) are independent of the kinetic parameter \(N\), because the kinetic mass and quadratic stiffness have reciprocal factors. Free zero modes have infimum zero. The complete frozen vacuum floor is therefore

\[
\boxed{
E_{\rm vac}(B)
=\frac12\operatorname{Tr}_V
\sqrt{\mathcal L_B^*\mathcal L_B}
-\frac14\operatorname{Tr}_{\mathbb C^{16}\otimes\mathfrak g_{\mathbb C}}
|\mathscr D_B|
\ge0.}
\tag{24}
\]

The inequality follows from (23); conversely, oscillator ground states in the positive modes, increasingly broad packets in the zero modes, and a fermionic ground vector approach the displayed infimum. Thus no estimate proportional to \(r_S\) times the largest frequency is needed merely to dispose of the vacuum term.

## Finite-domain harmonic heat

A bounded-domain consequence treats the soft coordinates as one Euclidean ball, preserving their volume normalization. Let \(H_{\rm lin}^{\ell}\) be the ordinary Dirichlet realization of (23) on the fluctuation ball \(\{|Y|<\ell\}\). Put

\[
\nu=\beta^{-1},\qquad A=\frac{N\ell^2}{\beta},
\qquad
\Phi_A(k)=\frac k2\log_+\frac Ak\quad(k>0),
\qquad \Phi_A(0)=0,
\]

where \(\log_+x=\max\{0,\log x\}\). Let \(k\) be the actual number of bosonic frequencies at most \(\nu\), and define the reference soft dimension \(k_0\) by

\[
\boxed{
\begin{aligned}
k&=9d_0-\mathcal N_{\mathcal L_B^*\mathcal L_B}(\nu^2),\\
k_0&=d_0+8\#\{a:\sqrt{\mu_a(\mathcal I_B)}\le\nu\},\\
|k-k_0|&\le11r_S,\qquad d_0\le k_0\le9d_0.
\end{aligned}}
\tag{25}
\]

The actual \(k\) need not be at least \(d_0\): curvature can lift some orbit directions. The lower bound on the reference \(k_0\), which follows directly from its definition, is what will be used.

Diagonalize the bosonic quadratic form orthogonally. The full fluctuation ball is contained in the product of its \(k\)-dimensional soft ball of radius \(\ell\) and the unrestricted hard-coordinate space. Dirichlet domain monotonicity therefore bounds its bosonic heat by this product-domain heat. For each soft frequency \(\beta\omega\le1\), the full-line Mehler kernel has the diagonal bound

\[
e^{\beta\omega/2}K_{\beta,\omega}(x,x)
\le C\sqrt{N/\beta}.
\]

The zero-frequency limit is the free heat kernel. The Dirichlet soft-ball kernel is no larger than the full-space kernel. Multiplying these estimates and integrating over the soft ball gives

\[
\boxed{
\log Z_{\rm soft}
+\frac\beta2\sum_{\rm soft}\omega
\le Ck+\Phi_A(k).}
\tag{26}
\]

Here the ball volume bound \(\operatorname{vol}B_k(\ell)\le(C\ell/\sqrt k)^k\) supplies the denominator \(k\). For \(k=0\), the soft factor is one. Replacing the soft ball by a product of intervals would discard this denominator and introduce an unnecessary rank logarithm.

For \(k_0>0\), the elementary stability estimate

\[
\boxed{
|\Phi_A(k)-\Phi_A(k_0)|
\le C|k-k_0|\left[1+\log_+\frac A{k_0}\right]}
\tag{27}
\]

holds for every \(k\ge0\). If \(k\ge k_0/2\), integrate the derivative on the interval between the two arguments, using \(|\Phi_A'(x)|\le\frac12[1+\log_+(A/x)]\) away from its harmless corner. If \(k<k_0/2\), use \(|k-k_0|>k_0/2\) and \(x\log(1/x)\le1/e\) for \(0<x\le1\). This proves (27) also when one argument crosses the point where the positive logarithm vanishes.

Write

\[
b_\beta(\omega)=-\log(1-e^{-\beta\omega}),
\qquad f_\beta^{\rm exc}(\omega)=\log(1+e^{-\beta\omega}).
\]

The hard bosonic function \(\mathbf1_{\{\omega>\nu\}}b_\beta(\omega)\) has total variation \(2b_\beta(\nu)=2\log(1-e^{-1})^{-1}\), independent of \(\beta\). The strict inequality at \(\nu\) agrees with the high-tail convention in (16). Integrating (19) against that bounded-variation function, and (20) against the decreasing fermionic excitation function, gives

\[
\boxed{
\begin{aligned}
\sum_{\omega_{\rm bos}>\nu}b_\beta(\omega_{\rm bos})
&\le8\sum_{\sqrt{\mu_a}>\nu}b_\beta(\sqrt{\mu_a})+Cr_S,\\
\frac12\operatorname{Tr}f_\beta^{\rm exc}(|\mathscr D_B|)
&\le8\sum_{a=1}^{d_0}f_\beta^{\rm exc}(\sqrt{\mu_a})
+8r_S\log2.
\end{aligned}}
\tag{28}
\]

All inertia eigenvalues \(\mu_a\), including zeros, occur in the second line. The factor one half on the left counts Majorana zero modes correctly, as well as the paired positive and negative frequencies. The equal total dimensions \(16d_0\) on the fermionic side leave no extra zero-mode offset there.

The oscillator zero-point factors from the soft and hard modes combine with the exact fermionic factor to give \(e^{-\beta E_{\rm vac}}\le1\). Combine (25)–(28), use \(k\le9d_0\) and \(k_0\ge d_0\), and obtain

\[
\boxed{
\begin{aligned}
\log\operatorname{Tr}e^{-\beta H_{\rm lin}^{\ell}}
\le{}&Cd_0+\Phi_A(k_0)\\
&+8\sum_{\sqrt{\mu_a}>\beta^{-1}}
\log\frac1{1-e^{-\beta\sqrt{\mu_a}}}\\
&+8\sum_{a=1}^{d_0}
\log(1+e^{-\beta\sqrt{\mu_a}})\\
&+Cr_S\left[1+\log_+\frac{N\ell^2}{\beta d_0}\right].
\end{aligned}}
\tag{29}
\]

For a raw source with a nonzero central part, add \(c_K\) to the frozen Hamiltonian; its heat is smaller by \(e^{-\beta c_K}\), so (29) remains valid.

This is a finite ordinary heat bound for the frozen quadratic operator on an actual bounded fluctuation domain. The baseline \(d_0\) orbit-coordinate contribution is retained inside \(k_0\); it has not been discarded as gauge volume. If \(N\) is comparable to \(n\) and \(\ell^2\) is comparable to \(nR^2\), the exceptional term is
\(O(nq[1+\log_+(R^2/\beta)])\), with no extra \(\log n\) from a coordinate-box estimate. The inertia sum and the reference soft dimension still need their own geometric bounds. Nothing in (29) compares the interacting shifted and unshifted centered-domain heat traces.

## Two-matrix improvement

If only \(B_1,B_2\) are nonzero, the positive bosonic spectrum is exactly eight copies of the positive spectrum of \(\mathcal I_B\), without a rank error. Indeed, the seven spatial components \(Y_3,\ldots,Y_9\) each contribute \(\mathcal I_B\). The remaining map on \((Y_1,Y_2)\) is

\[
(Y_1,Y_2)\longmapsto A_1Y_2-A_2Y_1.
\]

Its product with its adjoint is \(-A_1^2-A_2^2=\mathcal I_B\), proving the eighth positive-spectrum copy. If \(h=\dim\ker\mathcal I_B\), then \(\ker\mathcal L_B\) has dimension \(d_0+8h\).

Put

\[
\mathcal A_\pm=\mathcal I_B\pm i\operatorname{ad}_R(C_{12}).
\tag{30}
\]

These are positive operators. With the self-adjoint color maps \(D_i=-iA_i\), they are the two products of \(D_1+iD_2\) and its adjoint, and hence are isospectral. Equation (14) splits \(\mathscr D_B^2\) into eight copies of each \(\mathcal A_+\) and \(\mathcal A_-\).

The scalar function

\[
f_\beta(t)=\log\left(2\cosh\frac{\beta\sqrt t}{2}\right)
\]

is concave on \([0,\infty)\). Its second derivative has the sign of \(z\operatorname{sech}^2z-\tanh z\le0\). Trace concavity and \((\mathcal A_++\mathcal A_-)/2=\mathcal I_B\) therefore give the full fermionic heat bound

\[
\boxed{
\log\operatorname{Tr}_{\rm F}e^{-\beta F_{\rm core}(B)}
=4\operatorname{Tr}f_\beta(\mathcal A_+)
+4\operatorname{Tr}f_\beta(\mathcal A_-)
\le8\operatorname{Tr}f_\beta(\mathcal I_B).}
\tag{31}
\]

Scalar concavity suffices here: diagonalize the mean operator, apply scalar Jensen to each spectral measure of \(\mathcal A_\pm\), and then apply scalar concavity to each pair of diagonal entries. No operator-concavity claim about \(f_\beta\) is required.

After tracing the positive-frequency bosonic oscillators and all fermions, (31) yields

\[
\boxed{
Z_{\rm normal}^{\rm frozen}(\beta,B)
\le2^{8h}
\det_{(\ker\mathcal I_B)^\perp}
\left[\coth\left(\frac{\beta\sqrt{\mathcal I_B}}2\right)\right]^8.}
\tag{32}
\]

The \(d_0+8h\) zero-frequency bosonic coordinates have not been traced in (32); their free heat or finite-domain factor must still be supplied. The factor \(2^{8h}\) retains the corresponding color-centralizer fermions. Additional fermion zero modes are already included in the left side and controlled by (31).

For example, in \(\mathfrak{su}(2)\), take \(B_1=a\sigma_1/\sqrt2\), \(B_2=a\sigma_2/\sqrt2\). The inertia eigenvalues are \(2a^2,2a^2,4a^2\); the bosonic positive spectrum consists of eight copies of their square roots, plus three free coordinates. The Yukawa one-particle spectrum has \(+2a,-2a\) each with multiplicity sixteen and zero with multiplicity sixteen. Thus

\[
E_{\rm vac}=8(\sqrt2-1)a>0.
\tag{33}
\]

The rank-one Gram cancellation well from the shifted core example therefore has a positive harmonic floor. Its local potential advantage does not by itself furnish a counterexample to a global centered-domain heat comparison.

## Large-core rank-one example

Low source rank does not mean that the noncommuting well lives in a small invariant core block. Let \(S_n\) be the nilpotent shift with ones immediately above the diagonal, and set

\[
B_1=\frac a{\sqrt2}(S_n+S_n^\dagger),
\qquad
B_2=-\frac{ia}{\sqrt2}(S_n-S_n^\dagger).
\tag{34}
\]

Then

\[
[B_1,B_2]_R=a^2(P_1-P_n),
\qquad K_{12}=-a^2(P_1-P_n),
\tag{35}
\]

so the source has rank two independently of \(n\). The pair \(B_1,B_2\) generates the full matrix algebra because it generates \(S_n,S_n^\dagger\). It is the compression of the real and imaginary parts of an \((n+1)\)-dimensional cyclic shift unitary, and hence is an actual one-buffer Gram example. Explicitly the buffer columns can be chosen as

\[
A_1=\frac a{\sqrt2}(e_1+e_n),
\qquad
A_2=\frac{ia}{\sqrt2}(e_1-e_n).
\tag{36}
\]

The complete \((n+1)\)-dimensional pair commutes, while its core satisfies (35). Here one may take \(s=2\), so \(r_S=4n-5\). The frequency defect bound is therefore linear in \(n\), despite the irreducibility of the core pair.

The general matching (19)–(21), positivity (24), and finite-domain harmonic estimate (29) isolate a concrete low-rank mechanism. Transferring that mechanism to the coupled nonlinear heat trace, or proving a uniform comparison between shifted and unshifted centered-domain traces, remains open.
