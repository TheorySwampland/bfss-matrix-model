# Normal screen moment

Flavor averaging controls the derivative and the quartic cost of the normal frame without averaging the corner color state. The loss is a fixed power of \(n/q\), rather than an extra power of rank at fixed \(q/n\). A separate static construction supplies an adaptive normal Gaussian and its oscillator and quartic estimates. This note uses the exact frame of [normal-screen-frame.md](normal-screen-frame.md) and the finite-degree carrier of [radial-screen-control.md](radial-screen-control.md). It does not bound the derivative of that adaptive Gaussian, impose a normal-tube cutoff, or control the full tube Jacobian.

The complete entry and the fixed spectator tube source were read. The independent audit of the frame is [normal-screen-frame-review.md](normal-screen-frame-review.md). The complete equations (1)–(33) below pass the independent [normal-screen-review.md](normal-screen-review.md).

## Flavor average

Let \(\mathcal H=\mathbb C^n\otimes\mathbb C^r\), \(r\ge2\), and let \(\mathcal T_r\) average a bosonic density matrix over the second-quantized action of \(U(r)\) on the flavor factor. Work on the degree-\(\ell\) sector with fixed color Schur representation \(\alpha\). Write

\[
c_\alpha=\sum_i\alpha_i(\alpha_i+n+1-2i),\qquad
\sum_u d\Gamma(t_u)^2=c_\alpha 1,
\tag{1}
\]

where \(\{t_u\}_{u=1}^{n^2}\) is a real trace-orthonormal Hermitian basis of \(M_n\). In particular \(\sum_ut_u^2=n1\). The state can be arbitrarily entangled with an external system, including the corner color state. Every inequality below is an operator inequality after flavor averaging on this fixed Schur sector, so it applies to such correlations.

Let \(K_j=K_j^*\) be any finite family of operators on \(\mathcal H\). Define their mean color matrices

\[
A_j=\frac1r\operatorname{Tr}_{\mathrm F}K_j.
\]

Assume

\[
\sum_jK_j^2\le a1,\qquad
\left\|\sum_jx_jA_j\right\|_{\mathrm{HS}}^2
\le b\sum_jx_j^2
\quad\text{for every real family }(x_j).
\tag{2}
\]

Then

\[
\boxed{\quad
\mathcal T_r^*\!\left(\sum_jd\Gamma(K_j)^2\right)
\le b c_\alpha+a\ell+
\frac{ra(c_\alpha+n\ell)+a\ell}{r^2-1}.
\quad}
\tag{3}
\]

Here and below a scalar on the right denotes that scalar times the identity on the indicated Schur sector. No color twirl occurs in (3).

To prove it, use a trace-orthonormal Hermitian flavor basis \(f_0=1/\sqrt r,f_1,\ldots,f_{r^2-1}\), with \(f_v\) traceless for \(v>0\), and write

\[
K_j=A_j\otimes1+K_j^0,\qquad
K_j^0=\sum_{v>0}C_{jv}\otimes f_v.
\tag{4}
\]

The mean and traceless parts have zero mixed term after averaging. Assumption (2) implies
\(\sum_jd\Gamma(A_j)^2\le bc_\alpha\). Moreover

\[
\sum_{j,v>0}C_{jv}^2
=\operatorname{Tr}_{\mathrm F}\sum_jK_j^2
-r\sum_jA_j^2
\le ra1.
\tag{5}
\]

Thus the one-particle contribution of the traceless part is at most \(a\ell\). On two distinct particles the exact Haar identity is

\[
\int(g^*f_vg)\otimes(g^*f_wg)\,dg
=\frac{\delta_{vw}}{r^2-1}
\left(S_{\mathrm F}-\frac1r1\right).
\tag{6}
\]

On bosonic tensors \(S_{\mathrm F}=S_{\mathrm C}\) for that pair. Put

\[
B=\sum_{j,v>0}C_{jv}\otimes C_{jv},\qquad
\Psi(X)=\sum_{j,v>0}C_{jv}XC_{jv}.
\tag{7}
\]

The self-adjoint completely positive map \(\Psi\) has both its Schatten-one and Schatten-infinity norms at most \(ra\), by (5), and hence its Hilbert–Schmidt operator norm is at most \(ra\). In the Hermitian color basis its real symmetric coefficient matrix is
\(\Psi_{uv}=\operatorname{Tr}(t_u\Psi(t_v))\). Direct contraction gives

\[
BS_{\mathrm C}=\sum_{u,v}\Psi_{uv}\,t_u\otimes t_v.
\tag{8}
\]

Let \(\mathcal P(D)=\sum_{p\ne s}D^{(p,s)}\) denote the ordered distinct-particle lift. With \(T_u=d\Gamma(t_u)\), equation (8) gives

\[
\mathcal P(BS_{\mathrm C})
=\sum_{u,v}\Psi_{uv}T_uT_v-d\Gamma(D),\qquad
D=\sum_{u,v}\Psi_{uv}t_ut_v.
\tag{9}
\]

Since \(-ra1\le(\Psi_{uv})\le ra1\), real orthogonal diagonalization of this coefficient matrix gives

\[
\mathcal P(BS_{\mathrm C})\le ra(c_\alpha+n\ell).
\tag{10}
\]

Indeed the quadratic term is at most \(rac_\alpha\), and \(D\ge-ra\sum_ut_u^2=-nra1\). It is essential here to bound the coefficient matrix of \(BS_{\mathrm C}\), rather than the direct coefficient Gram of \(B\).

For the remaining pair term,

\[
-\frac1r\mathcal P(B)
=-\frac1r\sum_{j,v}d\Gamma(C_{jv})^2
+\frac1r d\Gamma\!\left(\sum_{j,v}C_{jv}^2\right)
\le a\ell.
\tag{11}
\]

Equations (6), (10), and (11), together with the one-particle and mean terms, prove (3).

## Connection derivative

Let \(V=\mathcal V(A)\) be the normal-frame isometry in the frame source, with input \(\mathbb C^n\otimes\mathbb C^r\), \(r=8q\), and target \(\mathbb C^n\otimes\mathbb C^s\), \(s=9q\). Use one common coordinate right rotation \(g\in U(8q)\) of the eight input spatial/added-color columns. It acts on the positive annihilators by \(g\), and on the negative ones by \(\overline g\). Each orientation marginal therefore has the Haar flavor average required above. For the negative orientation use the conjugate frame. All bounds are unchanged.

Let \(D_j\) range over a trace-orthonormal basis of the corner variations, with \(L^*L\ge c1\). Define the Hermitian connection matrices

\[
K_j=iV^*D_jV.
\tag{12}
\]

The summed frame estimate gives

\[
\sum_jK_j^2
\le\sum_j(D_jV)^*D_jV
\le a1,\qquad a=C_0\frac nc,\quad C_0=1296\pi^2.
\tag{13}
\]

The mean-color Gram bound is stronger than what (13) alone implies. For a real corner variation \(H=\sum_jx_jH_j\), the directional Hilbert–Schmidt bound (3) of the frame source gives

\[
\left\|\sum_jx_jK_j\right\|_{\mathrm{HS}}
\le\|DV[H]\|_{\mathrm{HS}}
\le12\pi\sqrt{\frac qc}\,\|H\|_{\mathrm{HS}}.
\tag{14}
\]

Partial trace has Hilbert–Schmidt norm \(\sqrt r\). Therefore the mean matrices in (2) satisfy

\[
\left\|\sum_jx_jA_j\right\|_{\mathrm{HS}}^2
\le144\pi^2\frac{q}{rc}\sum_jx_j^2.
\qquad
b=144\pi^2\frac{q}{rc}.
\tag{15}
\]

This derives the required coefficient bound from the directional Hilbert–Schmidt estimate, without counting the number of corner directions or assuming a generic consequence of the row/column estimate.

On degree \(\ell\), differentiate the tensor isometry \(\Gamma_{\rm s}(V)\). The diagonal terms in its squared derivative are bounded by \(a\ell\). Its distinct-particle terms are those of \(\sum_jd\Gamma(K_j)^2\), minus the positive one-particle term \(d\Gamma(\sum_jK_j^2)\). Consequently (3) implies, after flavor averaging,

\[
\boxed{\quad
\sum_j\|D_j\Gamma_{\rm s}(V)\psi\|^2
\le b c_\alpha+2a\ell+
\frac{ra(c_\alpha+n\ell)+a\ell}{r^2-1},
\quad}
\tag{16}
\]

where the left side is averaged over the input flavor rotations. The statement also holds for mixed states and external correlations.

If \(\alpha\) has at most \(r\) rows and \(r\le n/4\), then

\[
c_\alpha\ge(n+1-2r)\ell\ge\frac n2\ell.
\tag{17}
\]

Combining (13)–(17) and \(r=8q\) gives

\[
\sum_j\mathbb E_{\mathrm{flavor}}
\|D_j\Gamma_{\rm s}(V)\psi\|^2
\le C\frac{n}{rc}\,c_\alpha.
\tag{18}
\]

For the joint positive and negative bosonic carrier, apply the squared triangle inequality to its two tensor factors. The common coordinate flavor average preserves all corner correlations, and independence of the two marginal averages is unnecessary for this inequality. The carrier in the partial-screen source obeys
\(c_\alpha+c_\beta\le C_\lambda\), so

\[
\sum_j\mathbb E_{\mathrm{flavor}}
\|D_j(\Gamma_{\rm s}(V_+)\otimes
\Gamma_{\rm s}(\overline V_-))\psi\|^2
\le C\frac{n}{qc}\,C_\lambda.
\tag{19}
\]

With kinetic coefficient \(1/(2M)\), \(M\ge n\), this costs at most \(CC_\lambda/(qc)\). For a varying input section the usual squared triangle inequality gives its original derivative energy with coefficient \(1+\eta\), and the bound (19) with coefficient \(1+\eta^{-1}\). The construction acts identically on the complete physical cross-fermion space. It therefore does not introduce a fermionic derivative cost.

These assertions concern the finite-degree, fixed Gaussian-scale carrier. An anisotropic adaptive Gaussian changes its occupation and Schur decomposition. Equations (18)–(19) cannot be applied to that changed state merely by substituting the old \(C_\lambda\).

## Arbitrary isometry and quartic

There is also a useful quartic consequence of (3). Let \(V:\mathbb C^n\otimes\mathbb C^r\to\mathbb C^n\otimes\mathbb C^s\) be any isometry and set
\(K_u=V^*(t_u\otimes1_s)V\). Then

\[
\sum_uK_u^2\le n1,\qquad
\left\|\sum_ux_u\frac{\operatorname{Tr}_{\mathrm F}K_u}{r}
\right\|_{\mathrm{HS}}^2
\le\frac sr\sum_ux_u^2.
\tag{20}
\]

The first inequality uses \(VV^*\le1\) and \(\sum_ut_u^2=n1\). For the second, the successive Hilbert–Schmidt norms of tensoring by \(1_s\), compression by \(V\), and normalized partial trace are \(\sqrt s\), at most one, and \(1/\sqrt r\).

Let \(\mathcal C_n^{\rm out}\) be the output color Casimir. Its one-particle term is \(n\ell\); its distinct-particle term is the lift of \(\sum_uK_u\otimes K_u\). Applying (3) and discarding the subtracted positive input one-particle term yields

\[
\mathbb E_{\mathrm{flavor}}
\langle\mathcal C_n^{\rm out}\rangle
\le\frac sr c_\alpha+2n\ell+
\frac{rn(c_\alpha+n\ell)+n\ell}{r^2-1}.
\tag{21}
\]

Thus if \(s/r\) is bounded, \(r\le n/4\), and (17) holds, the result is at most \(C(n/r)c_\alpha\). This applies to arbitrary one-body isometries and arbitrary conditional color states.

For completeness, a direct oscillator inequality removes the need to preserve either old annihilation identity. Let \(a_{if},b_{if}\) be independent standard bosonic annihilators, \(1\le i\le n,1\le f\le s\), and put

\[
Z_{if}=\frac{a_{if}+b_{if}^\dagger}{\sqrt{2M}},\qquad
Q=Q_a+Q_b.
\tag{22}
\]

Write \(\mathcal C_n^a,\mathcal C_n^b\) for their color Casimirs. For every finite-occupation vector, with no hypothesis on its joint \(a,b\) correlations,

\[
4M^2\langle\operatorname{Tr}(ZZ^*)^2\rangle
\le C\left[
ns(n+s)+(n+s)\langle Q\rangle+
\langle\mathcal C_n^a+\mathcal C_n^b\rangle
\right].
\tag{23}
\]

Indeed, the entries of \(2MZZ^*\) are the sum of \(s1\), the two color generator matrices, and \(P+P^*\), with \(P_{ij}=\sum_fa_{if}b_{jf}\). The squared Hilbert–Schmidt triangle inequality reduces their squared norm to the five individual contributions. Normal ordering gives

\[
\sum_{i,j}\|P_{ij}^\dagger\psi\|^2
=\sum_{i,j}\|P_{ij}\psi\|^2+
n\langle Q\rangle+n^2s.
\tag{24}
\]

The annihilation term is bounded by half the sum of the two flavor Casimirs. This is the operator Cauchy inequality for the two commuting Hermitian flavor-generator families, with transposition on one family. Bosonic color-flavor duality here is the elementary exact normal-order identity

\[
\mathcal C_s^a=\mathcal C_n^a+(s-n)Q_a,\qquad
\mathcal C_s^b=\mathcal C_n^b+(s-n)Q_b.
\tag{25}
\]

Equations (24)–(25) prove (23), for example with an absolute constant from the five-term squared triangle inequality. The estimate extends by closure whenever its right side is finite.

Apply (21) separately to the positive and negative bosons of the finite-degree carrier, with \(r=8q,s=9q\), after the common coordinate flavor average. Its total degree is unchanged, and \(c_\alpha+c_\beta\le C_\lambda\). The original two partitions have at most \(4q\) rows, so (17) holds in the following rank range. Equations (21)–(23) then give

\[
M\mathbb E_{\mathrm{flavor}}
\langle\operatorname{Tr}(ZZ^*)^2\rangle
\le C\left(qn+\ell+\frac{C_\lambda}{q}\right),
\qquad n\le M\le2n,\quad 8q\le n/4.
\tag{26}
\]

Only absolute geometric factors have been absorbed into \(C\). A fixed Gaussian frequency bounded away from zero changes this constant by its inverse square. No identity asserting that the original flavor or color contractions still annihilate the transported carrier is used.

Here the ambient Fock realization of \(\Gamma(V)\) includes complementary modes in their vacuum. The same bound for the actual normal coordinate \(VY\), without that complementary vacuum, follows from (27)–(28) below with \(T=V\).

## Contraction and static squeeze

The bound (26) remains valid for any contraction \(T:\mathbb C^n\otimes\mathbb C^r\to\mathbb C^n\otimes\mathbb C^s\) applied to the input coordinate \(Y=(a+b^\dagger)/\sqrt{2M}\), in place of the isometry \(V\). This extension keeps the vacuum term of order \(qn\).

Here is a proof that does not add any mode to the actual trial state. In an auxiliary space used only to prove the inequality, introduce two independent vacuum families \(c,d\), and form canonical output annihilators

\[
\widehat a=Ta+(1-TT^*)^{1/2}c,\qquad
\widehat b=\overline T b+
(1-\overline T T^{\mathsf T})^{1/2}d.
\tag{27}
\]

The row map defining each family is a coisometry, so it can be completed to a passive unitary transformation of the enlarged mode space. On the state with the added families in their vacuum, the output occupation expectation is at most the input degree. Its color Casimir has one-particle term at most \(n\ell\), and distinct-particle term given by
\(K_u=T^*(t_u\otimes1_s)T\). The proof of (20) is valid for contractions too. Thus (21) bounds this canonical output Casimir, and (23) bounds its coordinate quartic.

The canonical output coordinate is
\(\widehat Z=TY+Y_{\rm vac}\), where \(Y_{\rm vac}\) is an independent centered Gaussian coordinate. The input coordinates commute and have their usual positive position probability measure. Convexity of the Schatten-four norm to the fourth power and conditional Jensen therefore give

\[
\mathbb E\|TY\|_4^4\le
\mathbb E\|\widehat Z\|_4^4.
\tag{28}
\]

This proves the asserted contraction extension. A map of operator norm at most \(\kappa\) multiplies the bound by \(\kappa^4\), by rescaling it to a contraction. The auxiliary vacuum in this argument is only a comparison device; the left side is the actual squeezed coordinate in the original normal fiber.

There is also a pointwise Gaussian-polar estimate, useful independently of occupation sectors:

\[
\int_{U(r)}\|T(Yg)\|_4^4\,dg
\le4\frac{n+s}{r}\,\|T\|_{\rm op}^4\|Y\|_4^4
\tag{29}
\]

for any complex-linear \(T:M_{n,r}\to M_{n,s}\) and fixed \(Y\). To prove it, let \(G=gP\) be the polar decomposition of a square complex Ginibre matrix with entry variance \(1/r\). Its polar unitary is Haar and independent of \(P\), and \(\mathbb EP=\alpha1\), where \(\alpha\ge1/\sqrt2\). Indeed, for the averaged empirical singular-value variable \(S\), \(\mathbb ES^2=1\), \(\mathbb ES^4=2\), and interpolation gives \(\mathbb ES\ge(\mathbb ES^2)^{3/2}/(\mathbb ES^4)^{1/2}\).

Jensen first bounds the left side by \(\alpha^{-4}\mathbb E\|T(YG)\|_4^4\). The Gaussian covariance is
\(C=T[(YY^*\otimes1_r)/r]T^*\), up to the harmless ordering convention for vectorization, and
\(\operatorname{Tr}C^2\le\|T\|_{\rm op}^4\operatorname{Tr}(YY^*)^2/r\).
Complex Gaussian Wick contraction gives
\(\mathbb E\|T(YG)\|_4^4
=\|\operatorname{Tr}_{\mathrm F}C\|_{\rm HS}^2+
\|\operatorname{Tr}_{\mathrm C}C\|_{\rm HS}^2
\le(n+s)\operatorname{Tr}C^2\).
This proves (29). Applying (29) alone to the complete vacuum-plus-excitation quartic would multiply the vacuum term by \(n/q\); the sharper contraction argument (27)–(28) avoids that loss.

Now assume the corner radial core
\(\sum_I\operatorname{Tr}A_I^2\le K_0n\), and fix positive constants \(\omega_0,c_1\), independent of ranks. On the nine-direction ambient cross space put

\[
W_A^2=1_9\otimes
\left(\omega_0^2 1_n+c_1\sum_IA_I^2\right)
\otimes1_q,\qquad
F_A=V_A^*W_A^2V_A.
\tag{30}
\]

Thus \(F_A\ge\omega_0^2 1\). Use the exact coordinate dilation by \(F_A^{1/4}\) on the eight-direction input space, followed by the isometry \(V_A\). The resulting coordinate is
\(Z=T_AY\), \(T_A=V_AF_A^{-1/4}\). Its support is the normal fiber, and its Gram matrix is exactly one, because the coordinate dilation includes its ordinary positive determinant normalization. The common coordinate flavor average is made before this dilation.

The complex oscillator with quadratic matrix \(F_A\), in the convention of (22), has vacuum energy \(\operatorname{Tr}\sqrt{F_A}\) and excitation one-body matrix \(\sqrt{F_A}\) on the positive sector, with its conjugate on the negative sector. The compression and radial core give

\[
\operatorname{Tr}F_A
\le9q\left(\omega_0^2n+
c_1\sum_I\operatorname{Tr}A_I^2\right)
\le C_{\omega_0,c_1,K_0}nq,\qquad
\operatorname{Tr}\sqrt{F_A}\le C_{\omega_0,c_1,K_0}nq.
\tag{31}
\]

For a fixed color Schur sector, let \(R_\alpha\) be its color one-particle matrix. The Casimir identity (1) implies
\(\operatorname{Tr}R_\alpha^2
=\sum_u\langle d\Gamma(t_u)\rangle^2\le c_\alpha\), including for a mixed conditional color state. After the common flavor average, the positive one-particle matrix is \(R_\alpha\otimes1_r/r\); the negative matrix has the corresponding conjugate form. Hilbert–Schmidt Cauchy and (31) therefore prove

\[
\mathbb E_{\mathrm{flavor}}
\langle H_{F_A}\rangle
\le C_{\omega_0,c_1,K_0}
\left(qn+\sqrt{nC_\lambda}\right).
\tag{32}
\]

Finally \(\|T_A\|_{\rm op}\le\omega_0^{-1/2}\), so the contraction extension of (26) proves

\[
M\mathbb E_{\mathrm{flavor}}
\langle\operatorname{Tr}(ZZ^*)^2\rangle
\le C_{\omega_0}
\left(qn+\ell+\frac{C_\lambda}{q}\right).
\tag{33}
\]

Equations (32)–(33) are static fiber estimates. They control the complete chosen normal oscillator and the cross self-quartic on the radial core without assuming a corner Schatten-four moment. They do not control derivatives of \(F_A^{1/4}\), nor the frame derivative after this squeeze. In particular the fixed-degree estimate (19) is not a derivative estimate for the squeezed state.

## Scope

The flavor rotations commute with retained color and total particle number. Their averaging preserves the exact pointwise screen Gram matrix and cannot decrease the entropy of a density matrix; it may be implemented as a mixture of exact isometries. Neither a color average nor independence from the corner state is needed.

The proven gains are the fixed-degree connection bound (19), the robust quartic bound (26), and the static adaptive bounds (32)–(33). They are compatible with the actual eight complex normal directions and with the complete physical cross-fermion space. The remaining adaptive derivative issue is separate: the dilation can populate additional Schur sectors, so the original fixed-degree bound cannot simply be reapplied. No tube-support, full-Hamiltonian, or rank-convergence claim is made here.
