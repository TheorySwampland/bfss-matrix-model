# SU(3) numerical regular charge graph

Date: 2026-10-23. Batch: 079. This note evaluates the actual individual-charge lift, its adjoint on the full physical form domain, the sharp retained compression, and the actual fast-complement gap in a regular three-root chart. All six Gauss directions, the triangle term, the normal connection, and the exact physical density are included. The new deductions await independent review.

The research [entry](../ENTRY.md) was read fully. The exact charge and density convention is [fixed-rank retained supercharge](fixed-rank-retained-supercharge.md), equations (3)--(16). The intrinsic regular geometry is [numerical regular normal foot](su3-numerical-regular-normal-foot.md). The scalar root phase and its exact frozen kernel are the commuting specialization of [fixed-partition fast vacuum](fixed-partition-fast-vacuum.md). These are inputs; no preceding calculation is rerun or changed.

## Domain and result

Write a labeled diagonal commuting tuple as \(A=(A_i)\), with joint eigenvalues \(a^1,a^2,a^3\in\mathbb R^9\), and put
\[
r=|A|,\qquad
\lambda_{\alpha\beta}=|a^\alpha-a^\beta|,\qquad
m=\delta r,\qquad 0<\delta\le1.
\]
Work in the true-normal chart
\[
R<r<5R,\qquad
\min_{\alpha<\beta}\lambda_{\alpha\beta}\ge\delta r,\qquad
Y\in N_A,\quad s=|Y|<1.
\tag{1}
\]
There are eighteen Cartan coordinates, forty-eight real normal coordinates, and ninety-six fast Majorana operators. The slow Clifford factor is retained completely. Local formulas use rootwise orthonormal normal frames and the actual Weyl and torus identifications.

Use an invariant radial fast cutoff \(\kappa(s)\), equal to one for \(s\le1/2\), zero for \(s\ge3/4\), with \(0\le\kappa\le1\) and \(|\kappa'|\le20\). This includes the fixed cut used in the preceding numerical constructions. Let
\[
\chi(A,Y)=\frac{\kappa(s)g_A(Y)\Omega_A}{\|\kappa g_A\|},
\qquad Jf=\chi f,\qquad P=JJ^*,\qquad Q=1-P,
\tag{2}
\]
where \(g_A\) is the product of the three positive root Gaussians, with frequency \(\lambda_{\alpha\beta}\) on each sixteen-dimensional root fiber. The fermion section \(\Omega_A\) has the prescribed scalar Spin(9) phase. Exact half-density flattening and physical gauge reconstruction are understood in \(J\).

For a fixed supercharge index, write
\[
S_o^2=H_3,\qquad S_f^2=T_{18}=-\tfrac12\Delta_A,\qquad
\|u\|_{\mathcal V_o}^2=\|u\|^2+\|S_ou\|^2,\qquad
\|f\|_{\mathcal V_f}^2=\|f\|^2+\|S_ff\|^2.
\tag{3}
\]
The local identities start on compact physical cores in (1), with the fast cut strictly inside the fast boundary. They extend to the corresponding full form closures. There is no fast-complement restriction on the adjoint estimate below and no spectral or occupation restriction on either domain.

One common constant is
\[
\boxed{C_\delta=2^{40}\delta^{-12}.}
\tag{4}
\]
For \(R\ge2C_\delta\), define
\[
\mathcal A=S_oJ-JS_f,\qquad
\mathcal R=\mathcal A^*=J^*S_o-S_fJ^*,\qquad
\Delta=J^*S_oJ-S_f.
\]
Then
\[
\boxed{\begin{aligned}
\|\mathcal Af\|&\le C_\delta R^{-1}\|f\|_{\mathcal V_f},\\
\|\mathcal Ru\|&\le C_\delta\bigl(R^{-3/2}\|S_ou\|+R^{-1}\|u\|\bigr),\\
\|\Delta f\|&\le C_\delta R^{-5/2}\|f\|_{\mathcal V_f},\\
\|J\|_{\mathcal V_f\to\mathcal V_o},\
\|J^*\|_{\mathcal V_o\to\mathcal V_f}&\le2.
\end{aligned}}
\tag{5}
\]
In particular, the squares of the two graph norms are at most four.

The actual complementary form obeys
\[
\boxed{\displaystyle
q_{H_3}[w]\ge\frac14t_{\mathcal M}[w]+\frac12q_f[w]
+\frac{\delta}{4}\int r|w|^2
\ge\frac{\delta R}{4}\|w\|^2,\qquad Pw=0.}
\tag{6}
\]
Here \(t_{\mathcal M}\) retains the eighteen Cartan and six orbit covectors, and \(q_f\) is the nonnegative uncut root oscillator form. Equation (6) already holds at \(R\ge512\delta^{-2}\).

## Exact coefficient inventory

Use the body splitting into Cartan and off-diagonal colors. Let \(L,S,V\), \(\mathcal A_0,\mathcal A_\ell,\mathsf D_Y,C_\ell,C_t\) have the exact meanings in the retained-supercharge input:
\[
S=L^*L,\quad V=LS^{-1/2},\quad
p_h=p_A-C_t^*p_y,\quad
\mathsf H=S^{1/2}+\mathcal A_\ell-C_\ell\mathcal A_0.
\]
The exact ambient covectors and density are
\[
\xi_\ell=\mathsf H^{-*}(\eta-\mathcal A_0^*p_h-\mathsf D_Y^*p_y),
\quad
\xi_s=p_h-C_\ell^*\xi_\ell,\quad
\xi_t=p_y,\quad j=|\det_{\mathbb R}\mathsf H|.
\tag{7}
\]
The determinant has six real orbit factors. In particular \(\mathsf D_Y\) is present; it is not a binary-chart zero.

Write the individual-charge Clifford contractions as \(c_s,c_\ell,c_t\), with the true-normal frame included in \(c_t\), and put \(b_\ell=c_\ell-c_sC_\ell^*\). Its kinetic part is exactly
\[
c_sp_h+b_\ell\mathsf H^{-*}
(\eta-\mathcal A_0^*p_h-\mathsf D_Y^*p_y)+c_tp_y.
\tag{8}
\]
Density flattening adds the same inverse-differential coefficients applied to \((i/2)d\log j\). The physical Gauss substitution, with the orbit orientation fixed in the input, is
\[
\eta(w)=+\frac i2\theta^t\operatorname{ad}(w)\theta.
\tag{9}
\]
The full Clifford module is used in (9). For each unit real orbit generator,
\[
\|\eta(w)\|\le16\sqrt3<28.
\tag{10}
\]
One way to retain this bound is the Majorana estimate \(\frac14\operatorname{Tr}|B|\), with the SU(3) adjoint Casimir \(6\) and sixteen spinor copies. Below the six summands are estimated separately; no common-spinor vector contraction is assumed.

On \(s\le3/4\), \(m\ge16\), the elementary commutator and normal-projector bounds give
\[
\begin{gathered}
\|\mathcal A_0\|,\|\mathsf D_Y\|,\|\mathcal A_\ell\|\le\sqrt2s,\qquad
\|C_\ell\|\le\sqrt2s/m,\qquad \|\mathsf H^{-1}\|\le2/m,\\
\|\nabla_h\mathcal A_0\|,\|\nabla_h\mathcal A_\ell\|\le48s/m,\qquad
\|\nabla_h\mathsf D_Y\|\le64s/m,\qquad
\|\nabla_hC_\ell\|\le64s/m^2,\\
\|\nabla_h\mathsf H\|\le8,\qquad
\|D_y\mathsf H\|\le2,\qquad
\|\nabla_h\mathsf H^{-1}\|\le32/m^2,\qquad
\|D_y\mathsf H^{-1}\|\le8/m^2.
\end{gathered}
\tag{11}
\]
Here \(\nabla_h=\partial_A-\Gamma_Ay\cdot\partial_y\) is the actual normal-horizontal derivative. For example, in root frames \(S^{1/2}\) has blocks \(\lambda_{\alpha\beta}I_2\), so \(\|DS^{1/2}\|\le2\), \(\|DS^{-1/2}\|\le2/m^2\), and \(\|DV\|\le2/m\). Differentiating \(P_N=I-LS^{-1}L^*\) and the orthonormal root frames permits \(\|DE\|\le16/m\). Substitution in the definitions of the four linear normal maps gives the first-derivative bounds in (11); the last two follow from differentiating the inverse. Thus these numbers require only first finite-matrix derivatives.

The only additional slow symbol in the lift is
\[
B=-b_\ell\mathsf H^{-*}\mathcal A_0^*,\qquad
a_j=(Be_j)\chi,\quad 1\le j\le18.
\tag{12}
\]
The Clifford norm of a real covector is its length divided by \(\sqrt2\). Equations (11) therefore give
\[
\boxed{\displaystyle
\|B\|\le4s/m,\qquad
\|\nabla_hB\|\le256s/m^2,\qquad
\|D_yB\|\le4/m.}
\tag{13}
\]
All other terms in (8) act on the known section and belong to a multiplier. In particular the triangle contribution there is
\[
-b_\ell\mathsf H^{-*}\mathsf D_Y^*p_y\chi,
\qquad
\|b_\ell\mathsf H^{-*}\mathsf D_Y^*p_y\chi\|
\le8m^{-1}\|s p_y\chi\|.
\tag{14}
\]

The exact determinant in (7), its six-dimensional logarithmic trace, and (11) yield
\[
|\nabla_h\log j|\le96/m,\qquad
|\nabla_y\log j|\le24/m,\qquad \eta\log j=0.
\]
Applying the complete inverse in (7), including its triangle term, gives, at the onset used in (4)--(5),
\[
|\nabla_X\log j|\le128/m.
\tag{15}
\]
The half-density charge multiplier is consequently bounded by \(64/m\). The six-direction Gauss contribution in (8) is bounded by \(512/m\), using (10) term by term.

## Section bound and first divergence

The root frequencies satisfy
\[
m\le\lambda_{\alpha\beta}\le\sqrt2r,\qquad
\sum_{\alpha<\beta}\lambda_{\alpha\beta}^2=3r^2.
\]
For the uncut Gaussian,
\[
\mathbb E(s^{2k})
\le\frac{48\cdot50\cdots(48+2k-2)}{(2m)^k}.
\tag{16}
\]
Its tail outside \(s\le1/2\) is at most \(2^{24}e^{-m/8}\), by the exponential moment at \(m s^2/2\). Thus the cut normalization exceeds \(3/4\) when \(m\ge256\). Equation (16) gives the convenient cut bounds
\[
\|s^k\chi\|\le8^k m^{-k/2}\quad(1\le k\le4).
\tag{17}
\]
The rootwise normal connection is skew within each frequency block. It annihilates the positive Gaussian and the radial cutoff. In particular it is explicitly present in \(p_h\), but
\[
\Gamma_jy\cdot p_y\chi=0
\tag{18}
\]
in these rootwise frames.

For a unit slow direction, differentiating the Gaussian gives a constant bounded by \(18/m\) plus a quadratic polynomial bounded by \(s^2\). Differentiating the cut normalization and the fermion phase retains the following bounds:
\[
\|\nabla_h\chi\|\le256/m,\qquad
\|s\nabla_h\chi\|\le2048m^{-3/2},\qquad
\|s^2\nabla_h\chi\|\le2^{14}m^{-2}.
\tag{19}
\]
To quantify the phase term, each root has thirty-two real Majoranas. A spatial rotation with angular velocity \(|dn|\) has vacuum-generator norm at most \(4|dn|\). Since \(|d\widehat\lambda|\le\sqrt2/m\), the three prescribed scalar sections have total derivative norm below \(18/m\). This differentiates the actual phase and uses no replacement section.

The uncut identity \(p_yg_A=i\Omega Yg_A\), with \(\|\Omega\|\le2r\), gives
\[
\|p_y\chi\|\le16\sqrt r,\qquad
\|s p_y\chi\|\le256\delta^{-1},\qquad
\|s^2p_y\chi\|\le2048\delta^{-1}m^{-1/2}.
\tag{20}
\]
Cut derivatives in these statements are supported in \(s>1/2\). Their norms are bounded by a fixed multiple of \(2^{12}e^{-m/16}\). At \(m\ge2^{20}\), the frozen-charge cutoff error and the cutoff-tail errors in the first coefficient derivatives needed here are bounded by \(m^{-4}\). For an elementary polynomial comparison, \(\log m\le m/128\) for \(m\ge1024\); it absorbs the fixed constants and every power up to those displayed above. The common onset (4)--(5) is much larger.

The exact uncut frozen charge annihilates \(g_A\Omega_A\), root by root. Applying the actual charge to \(Jf\), subtracting \(JS_ff\), and using (12) gives
\[
\mathcal Af=\sum_{j=1}^{18}a_jp_{A_j}f+a_0f.
\tag{21}
\]
Equations (13), (17), and (19) imply
\[
\left(\sum_j\|a_j\|_{\rm fast}^2\right)^{1/2}
\le2^8m^{-3/2},\qquad
\left\|\sum_jp_{h,j}a_j\right\|_{\rm fast}
\le2^{19}m^{-5/2}.
\tag{22}
\]
For the second estimate, each directional derivative is bounded by
\[
(256\cdot8+4\cdot2048)m^{-5/2}=10240m^{-5/2};
\]
there are eighteen divergence summands.

The multiplier inventory is numerical:

| Term in \(a_0\) | Fiber bound |
|---|---:|
| Ordinary slow section derivative | \(2^{13}/m\) |
| Additional slow symbol acting on the section | \(2^{18}m^{-5/2}\) |
| Rootwise normal rotation | Zero by (18) |
| Complete physical Gauss contribution | \(512/m\) |
| Exact half-density contribution | \(64/m\) |
| Triangle term (14) | \(2048\delta^{-1}/m\) |
| Quadratic fast bracket | \(512/m\) |
| Frozen-charge cutoff error | \(m^{-4}\) |

For the quadratic row, the actual charge coefficient has norm at most \(8s^2\): apply Cauchy--Schwarz to its thirty-six spatial two-form components and use \(\|[Y,Y]\|\le s^2\). All mixed slow and fast fermion factors are retained. The table proves
\[
\boxed{\|a_0\|_{\rm fast}\le2^{20}\delta^{-2}r^{-1}.}
\tag{23}
\]
Since \(\|\nabla_Af\|=\sqrt2\|S_ff\|\), (21)--(23) give
\[
\|\mathcal Af\|\le2^{21}\delta^{-2}R^{-1}\|f\|_{\mathcal V_f}.
\tag{24}
\]

## Adjoint on arbitrary physical form inputs

On the compact core, fast integration by parts gives the exact adjoint
\[
\boxed{\displaystyle
\mathcal Ru
=\sum_j a_j^*p_{h,j}u+
\left(a_0-\sum_jp_{h,j}a_j\right)^*u.}
\tag{25}
\]
Indeed \(p_A=p_h+\Gamma_jy\cdot p_y\), and the latter normal rotation is symmetric because \(\operatorname{tr}\Gamma_j=0\). Its action is moved onto the coefficient bra. Thus (22) is precisely the first divergence required in (25); no unbounded normal-frame generator is left acting on the input.

Only now is an input kinetic estimate used. If \(\Psi\) is the unflattened physical vector corresponding to \(u\), the forward differential gives
\[
\|p_hu\|\le2\|\nabla_X\Psi\|+64m_{\min}^{-1}\|u\|,
\qquad m_{\min}\ge\delta R.
\tag{26}
\]
This follows from \(p_h=\xi_s+C_\ell^*\xi_\ell\), before flattening, and from the actual logarithmic density derivative afterwards. On (1), \(|X|\le6R\), and the actual full-fermion estimate \(\|V_F(X)\|\le28|X|\) gives
\[
\|\nabla_X\Psi\|^2\le2\|S_ou\|^2+336R\|u\|^2.
\]
Consequently
\[
\|p_hu\|\le64\bigl(\|S_ou\|+\sqrt R\,\|u\|\bigr).
\tag{27}
\]
This \(\sqrt R\) term is multiplied by the \(R^{-3/2}\) coefficient in (22), not used as an unweighted extraction estimate.

Substituting (22)--(23) and (27) in (25) proves the explicit full-input bound
\[
\boxed{\displaystyle
\|\mathcal Ru\|
\le2^{14}\delta^{-2}R^{-3/2}\|S_ou\|
+2^{22}\delta^{-3}R^{-1}\|u\|.}
\tag{28}
\]
In particular \(\|\mathcal R\|_{\mathcal V_o\to L^2}\le2^{23}\delta^{-3}/R\).

The compact fast support, the core identity (25), and closedness of the physical and free charges extend these estimates to the full indicated form domains. Since \(J\) is an exact \(L^2\) isometry and \(J^*\) an \(L^2\) contraction,
\[
\|Jf\|_{\mathcal V_o}\le(1+C_\delta/R)\|f\|_{\mathcal V_f},
\qquad
\|J^*u\|_{\mathcal V_f}\le(1+C_\delta/R)\|u\|_{\mathcal V_o}.
\tag{29}
\]
For \(R\ge2C_\delta\), this proves the graph assertion in (5). Physical slow cutoffs, if subsequently inserted, contribute their own charge commutators; they are not silently included in (29).

## Sharp retained compression

The accepted exact commuting calculation cancels the complete homogeneous leading retained coefficient: the scalar orbit contraction cancels the leading slow density term, the imaginary orbit contraction vanishes, the actual scalar Berry coefficient is zero, the normal rotation expectation is zero, and the quadratic fast bracket has zero expectation. For the present scalar root product, the last property remains exact after the radial cutoff, because each root covariance is scalar in its real color components.

The fast Clifford part of \(B\) in (12) has zero compression by parity. Its slow part is bounded by \(8s^2/m^2\). Thus
\[
\|J^*a\,\nabla_A f\|\le2^{12}m^{-3}\|\nabla_Af\|.
\tag{30}
\]
For the multiplier, the required numerical remainders follow from
\[
\|\mathsf H^{-1}-S^{-1/2}\|\le6s/m^2,
\qquad
\|\nabla_h\log(j/j_0)\|\le2^{11}s/m^2,
\quad j_0=\prod_{\alpha<\beta}\lambda_{\alpha\beta}^2.
\tag{31}
\]
For example, put \(K=S^{-1/2}(\mathcal A_\ell-C_\ell\mathcal A_0)\). Then \(\|K\|\le3s/m\), \(\|\nabla_hK\|\le128s/m^2\); the six-dimensional logarithmic trace gives the second bound in (31). Normal density derivatives have the bound in (15). Their direct fast-Clifford terms vanish under compression; their slow rows acquire the additional factors from \(C_\ell\), \(\mathcal A_0\), or \(C_t\).

The complete remaining inventory can be bounded as follows:

| Retained remainder | Fiber bound |
|---|---:|
| Slow-symbol correction differentiating the section | \(2^{22}m^{-4}\) |
| Orbit term after its leading cancellation | \(2^{14}m^{-5/2}\) |
| Density after its leading cancellation, including normal derivatives | \(2^{20}m^{-5/2}\) |
| Slow-Clifford triangle row | \(2^{15}\delta^{-1}m^{-5/2}\) |
| Quadratic fast bracket and leading normal rotation | Zero |
| Frozen-charge cutoff error | \(m^{-4}\) |

For the triangle row, \(\|C_\ell^*\mathsf H^{-*}\mathsf D_Y^*\|\le8s^2/m^2\), so (20) gives the displayed bound. Its fast-Clifford row is odd and has zero compression. Terms containing the connection inside another correction are included by using \(p_h\) throughout. There is no slow derivative of an unknown multiplier in this calculation.

Equations (30)--(31) and the table give
\[
\boxed{\displaystyle
\|\Delta f\|\le2^{26}\delta^{-4}R^{-5/2}\|f\|_{\mathcal V_f}.}
\tag{32}
\]
The factor \(R^{-3}\|\nabla_Af\|\) from (30) is smaller than the stated graph bound. The actual leading cancellation is essential for (32); the uncompressed multiplier bound (23) alone would give only \(R^{-1}\).

## Actual Hamiltonian complement gap

Let \(\mathcal M\) denote the regular commuting manifold, of dimension twenty-four. Its intrinsic normal differential is
\[
dF(v,z)=(I-S_Y)v+z,
\]
where \(S_Y\) is the shape operator. The triangle \(\mathsf D_Y\) in (7) is included in this intrinsic normal connection. The exact density, relative to \(d^{18}A\,d\mu_{SU(3)/T^2}\,d^{48}Y\), is equivalently
\[
j=j_0\det(I-S_Y)=|\det\mathsf H|.
\tag{33}
\]
Changing between these two normal connections is triangular with unit fiber determinant.

The regular-foot theorem gives \(\|\mathrm{II}\|\le2/m\) and \(\|\nabla\mathrm{II}\|\le20/m^2\). For \(m\ge128\), \(|Y|<1\), therefore,
\[
\|(I-S_Y)^{-1}\|\le64/63,\qquad
|d_{\mathcal M}\log j|\le13/m.
\]
For the latter bound, \(|d_{\mathcal M}\log j_0|\le6\sqrt2/m\) and
\[
|d_{\mathcal M}\log\det(I-S_Y)|<488/m^2.
\]

Integrate the fast half-density cross term exactly, retaining the whole Euclidean fast kinetic form \(T_Y\). Since \(S_Y\) is linear in \(Y\),
\[
\Delta_Y\log j
=-\sum_{\mu=1}^{48}\operatorname{tr}
\bigl((I-S_Y)^{-1}S_{n_\mu}(I-S_Y)^{-1}S_{n_\mu}\bigr).
\]
The intrinsic curvature bound implies
\[
\sum_\mu\|S_{n_\mu}\|_{\mathrm{HS}}^2
=\sum_{a,b=1}^{24}|\mathrm{II}(e_a,e_b)|^2
\le2304/m^2.
\]
The negative fast density multiplier is consequently below \(595/m^2\). Horizontal Cauchy retains at least one quarter of the complete tangent kinetic form, with loss below \(22/m^2\). Thus
\[
\boxed{\displaystyle
T_{\rm actual}^{\rm half}[w]
\ge T_Y[w]+\frac14t_{\mathcal M}[w]
-1024\int m^{-2}|w|^2.}
\tag{34}
\]
The form \(t_{\mathcal M}\) includes the full six orbit covectors with their normal connection and fermion-frame action. No bounded spin matrix is substituted for them in (34).

Let \(V_2=\frac12\|J_AY\|^2\). True normality and the commutator bound give
\[
\|J_AY\|\ge m|Y|,\qquad \|[Y,Y]\|\le|Y|^2.
\]
The full physical potential, including its triangle cubic, therefore satisfies
\[
V(A+Y)
=V_2+\langle J_AY,[Y,Y]\rangle+\tfrac12\|[Y,Y]\|^2
\ge(1-2/m)V_2.
\tag{35}
\]
The frozen fermion term obeys
\[
\|V_F(A)\|\le8\sum_{\alpha<\beta}\lambda_{\alpha\beta}\le24r,
\qquad \|V_F(Y)\|\le16\sqrt3|Y|<32.
\]
Since \(H_f=T_Y+V_2+V_F(A)\) is the exact nonnegative root oscillator, (34)--(35) prove the unprojected actual comparison
\[
q_{H_3}[w]\ge\frac14t_{\mathcal M}[w]
+\int(1-2/m)h_f[w]
-\int\left(48/\delta+32+1024/m^2\right)|w|^2.
\tag{36}
\]

The uncut oscillator has a unique fast vacuum and gap at least \(m\). The cut and uncut vacuum angle is bounded by the Gaussian tail from (16). Thus for \(m\ge256\),
\[
Pw=0\quad\Longrightarrow\quad
q_f[w]\ge\frac{255}{256}\int m|w|^2.
\tag{37}
\]
There is no cutoff-derivative loss in this angle estimate.

For \(r\ge512\delta^{-2}\), the scalar loss in (36) is at most \(81/\delta\). Reserve half of \(q_f\); then
\[
\left(\frac12-\frac2m\right)\frac{255}{256}
\ge\frac{127\cdot255}{256^2},
\qquad
\frac{81}{\delta}\le\frac{81}{512}\delta r.
\]
The remaining coefficient exceeds \(\delta r/4\). This proves the actual gap (6), with the full tangent form still present.

As a useful consequence on this complement,
\[
T_{\rm actual}+V_{\rm actual}
\le(1+100/\delta)q_{H_3},\qquad
\|\nabla_X\Psi\|^2\le(2+200/\delta)q_{H_3}.
\tag{38}
\]
Indeed \(\|V_F(A+Y)\|\le24r+32<25r\), and (6) controls \(\int r|w|^2\). All these form estimates extend from the compact core by closure and survive the physical gauge restriction.

## Complementary charge and minimal inverse

Set
\[
B_c=QS_oJ,\qquad U_c=J^*S_oQ,\qquad C=QS_oQ.
\]
The lift gives \(\|B_cf\|\le C_\delta R^{-1}\|f\|_{\mathcal V_f}\). For \(Pw=0\), equations (6) and (28) give the more precise leakage estimate
\[
\boxed{\displaystyle
\|U_cw\|\le2^{25}\delta^{-4}R^{-3/2}\|S_ow\|
\le C_\delta R^{-3/2}\|S_ow\|.}
\tag{39}
\]
Here \(U_cw=\mathcal Rw\); no estimate of \(J^*w\) is needed.

Let \(C\) have its minimal physical graph closure and let \(D=C-q\), with \(|q|\le\sqrt M\). If
\[
\boxed{R\ge\max\{2C_\delta,\ 64M/\delta\},}
\tag{40}
\]
orthogonality of the retained and complementary output rows gives
\[
\begin{aligned}
\|Dw\|
&\ge\left(\sqrt{1-C_\delta^2R^{-3}}
-2\sqrt{M/(\delta R)}\right)\|S_ow\|\\
&\ge\tfrac12\|S_ow\|,
\qquad
\|Dw\|\ge\frac{\sqrt{\delta R}}4\|w\|,
\qquad
\|w\|_{\mathcal V_o}\le3\|Dw\|.
\end{aligned}
\tag{41}
\]
The charge and physical graph closures agree by these bounds. No self-adjoint boundary realization or surjectivity is asserted.

If \(\Pi_q\) projects onto \(\ker D^*\), the inverse on the closed range, extended by zero on that cokernel, satisfies
\[
DG=1-\Pi_q,\qquad
\|G\|\le4(\delta R)^{-1/2},\qquad
\|G\|_{L^2\to\mathcal V_o}\le3.
\tag{42}
\]
The maximal-domain cokernel remains explicitly present.

The single constant (4) dominates (24), (28), (32), and (39); its onset also dominates every finite-matrix, Gaussian-tail, and actual-gap onset used above. The result concerns this specified regular chart and its original physical form domains. Global partition differentiation, overlap comparison, support trimming of a correction, and assembly of the current remain separate operations.
