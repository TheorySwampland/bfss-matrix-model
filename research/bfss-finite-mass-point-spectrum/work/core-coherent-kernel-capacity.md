# Actual source exclusion across two quadratic scales

The actual scalar force factor in the accepted ordinary-return source has sufficiently small normal support to transport an independent critical-scale tube observation through that source. A weighted spectral-projection estimate is the essential new point: it controls the motion of the critical off-diagonal radius without a bound on the operator radius of the remaining large block. On an explicitly buffered slow critical tube, the depleted actual source covariance is exactly zero. Its cross-kernel with every other splitting therefore vanishes there as well, before the actual slow filters.

This is a source-support statement for the existing ordinary-return row at its established small exponent. It does not construct an ordinary return at the critical scale. Every ordinary child, center, and slow fermion factor is retained. True vacuum normalization and the order of the actual filters are unchanged.

The second part records an evaluated frozen nested-cut kernel. It explains why a generic cross-splitting norm deficit does not follow from different splittings alone, and gives the precise normalized-cut and source quantities that could produce one. Its extension to the actual two-chart kernel remains open.

This is a batch-70 forward derivation, pending independent review. The inputs used below are the stated interfaces of [the actual quadratic source](core-quadratic-block.md), [the wide original occupation estimate](core-quadratic-wide-normal-capture.md), and [the actual depleted covariance construction](core-coherent-source-capacity.md). No unchanged proof is independently audited here.

## Actual source and independent observation

Use

$$
h=(N^2-1)^{-1},\qquad s=\sqrt{(N^2-1)/N},
\qquad \mathfrak m=hN^{-4/3}.
\tag{1}
$$

Let \(a_s\) be the already justified scale of the ordinary-return source. Its actual initial scalar row contains the force factor \(B_t\) of the quadratic-source construction. On a fixed annulus, its sharpened support bound is

$$
|Z|_{\rm HS}\le r_f,\qquad
r_f=C a_s^{-8}s^{-3/2},
\qquad a_s\gg h^{1/32}.
\tag{2}
$$

Here \(Z\) denotes the physical off-block tuple, before any coordinate rescaling. Constants absorb the fixed annulus and the use of normalized angular variables in the original source statement. The force factor has strict support (2); its exponentially small *capture error* is a different statement. The argument below uses only this strict support.

In an actual outer chart, write the physical tuple, up to a common color conjugation, as

$$
y_i=b_i+Z_i,\qquad
b_i=\begin{pmatrix}A_i&0\\0&B_i\end{pmatrix},\qquad
Z_i=\begin{pmatrix}0&Z_i^{AB}\\(Z_i^{AB})^*&0\end{pmatrix},
\qquad \sum_i\{b_i,Z_i\}=0.
\tag{3}
$$

The last relation is the exact quadratic slice equation. Both full diagonal blocks, including their scalar centers, occur in \(b\). Set

$$
x_b=|b|_{\rm HS},\quad r=|Z|_{\rm HS},\quad
Q_b=x_b^{-2}\sum_i b_i^2,\quad
Q_y=|y|_{\rm HS}^{-2}\sum_i y_i^2.
\tag{4}
$$

All these objects are defined on the actual chart. No commuting approximation is used. In particular,

$$
|y|^2=x_b^2+r^2,\qquad
E:=Q_y-Q_b
=\frac{\sum_iZ_i^2-r^2Q_b}{x_b^2+r^2},
\qquad
\|E\|_{\rm HS}\le\frac{2r^2}{x_b^2+r^2}.
\tag{5}
$$

The norm bound follows from positivity:
\(\|\sum_iZ_i^2\|_{\rm HS}\le\operatorname{Tr}\sum_iZ_i^2=r^2\) and \(\|Q_b\|_{\rm HS}\le\operatorname{Tr}Q_b=1\). The same bound holds in operator norm.

Independently choose the critical observation parameters

$$
a_c\asymp N^{-1/3},\qquad
I_c=[t_0,t_1],\quad t_0\asymp t_1-t_0\asymp a_c^2,
\qquad \delta_c=c_\delta a_c^4,\qquad
R=\frac{a_c}{\log N}.
\tag{6}
$$

Take the original wide observation with \(k_0,k_1\asymp a_c^{-2}\), \(k_0\le k_1<N\), normalized threshold measure \(d\mu=dt/|I_c|\), and the actual profiles \(\vartheta,\xi,\eta,\chi\):

$$
\begin{aligned}
P_t(y)&=\mathbf1_{(t,\infty)}(Q_y),&
d_t(y)&=\operatorname{dist}(t,\operatorname{spec}Q_y),\\
k_t(y)&=\operatorname{rank}P_t(y),&
r_t(y)&=\left|\bigl(P_t(y)y_i(1-P_t(y))
 +(1-P_t(y))y_iP_t(y)\bigr)_i\right|_{\rm HS},\\
A_R(y)&=\int_{I_c}\vartheta(|y|)^2\xi(t)^2
\mathbf1_{\{k_0\le k_t(y)\le k_1\}}
\eta(d_t(y)/\delta_c)^2\chi(r_t(y)/R)^2\,d\mu(t).
\end{aligned}
\tag{7}
$$

The profiles equal one for \(d_t\ge2\delta_c\) and \(r_t\le R/2\), respectively. The annular plateau and the threshold plateau are kept explicitly.

For a fixed \(v>0\), define the original scalar projection

$$
\mathcal B=\mathbf1_{\{A_R\ge v\}}.
\tag{8}
$$

The wide occupation theorem, on the original low spectral space \(\Pi_E=\mathbf1_{[0,E\mathfrak m]}(H_{\rm in})\), gives

$$
\Pi_E\mathcal B\Pi_E\le\epsilon_{N,v}\Pi_E,\qquad
\epsilon_{N,v}\le\frac{C_E}{v}
\left((\log N)^{-2}+N^{-1/3}\right).
\tag{9}
$$

Indeed, its exact bound is
\[
\frac{C_E}{v}\left[
\frac{R^2}{h^2d_0^2}
+\frac1{d_0}\left(\frac1{t_0|I_c|}+1+\frac{R^2}{\delta_c}\right)
\right],\qquad d_0=16k_0(N-k_1).
\]
Here \(d_0\asymp N^{5/3}\), which proves (9). This observation is on the original physical space and does not change the scale at which the ordinary return was proved.

## Weighted projection motion

Let \(Q,Q'\ge0\) be finite Hermitian matrices, \(E=Q'-Q\), and suppose

$$
\operatorname{dist}(t,\operatorname{spec}Q)\ge d,\qquad
\operatorname{dist}(t,\operatorname{spec}Q')\ge d,\qquad t>0.
\tag{10}
$$

Put \(P=\mathbf1_{(t,\infty)}(Q)\), \(P'=\mathbf1_{(t,\infty)}(Q')\), and \(D=P-P'\). Then

$$
\boxed{\quad
\|DQ^{1/2}\|_{\rm HS}^2
\le\left(\frac{t}{4d^2}+\frac1{2d}\right)\|E\|_{\rm HS}^2.
\quad}
\tag{11}
$$

To prove this, use eigenvectors \(e_\lambda\) of \(Q\) and \(f_\nu\) of \(Q'\). When \(\lambda,\nu\) lie on opposite sides of \(t\),

$$
\langle e_\lambda,E f_\nu\rangle
=(\nu-\lambda)\langle e_\lambda,f_\nu\rangle.
\tag{12}
$$

Also \(D^2=P(1-P')P+(1-P)P'(1-P)\). Therefore

$$
\|DQ^{1/2}\|_{\rm HS}^2
=\sum_{\lambda,\nu\ {\rm opposite}}
\frac{\lambda}{(\lambda-\nu)^2}
|\langle e_\lambda,E f_\nu\rangle|^2.
\tag{13}
$$

For \(\lambda<t<\nu\), the coefficient is at most \(t/(4d^2)\). For \(\nu<t<\lambda\), positivity gives \(0\le\nu<t\), hence
\(\lambda=(\lambda-\nu)+\nu\le|\lambda-\nu|+t\); the coefficient is at most \(1/(2d)+t/(4d^2)\). Summing proves (11), with no dimension or rank factor and no upper bound on \(\|Q\|_{\rm op}\) beyond positivity.

For a Hermitian tuple \(b\), write
\(\mathcal O_P b=(Pb_i(1-P)+(1-P)b_iP)_i\).
With \(S=2P-I\), \(S'=2P'-I\), one has

$$
\mathcal O_Pb-\mathcal O_{P'}b
=(-Db_iS-S'b_iD)_i.
\tag{14}
$$

Both \(S,S'\) are unitary. Since \(\sum_i b_i^2=x_b^2Q_b\), (11) gives

$$
\boxed{\quad
|\mathcal O_Pb-\mathcal O_{P'}b|_{\rm HS}
\le2x_b
\left(\frac{t}{4d^2}+\frac1{2d}\right)^{1/2}
\|E\|_{\rm HS}.
\quad}
\tag{15}
$$

Take \(P=P_t(b)\), \(P'=P_t(y)\), and \(E\) from (5). The map \(\mathcal O_{P'}\) is an orthogonal projection in the tuple Hilbert–Schmidt norm. Thus

$$
\boxed{\quad
|r_t(y)-r_t(b)|
\le r+
2x_b\left(\frac{t}{4d^2}+\frac1{2d}\right)^{1/2}
\frac{2r^2}{x_b^2+r^2}.
\quad}
\tag{16}
$$

On the fixed annulus, for \(t\in I_c\), \(d=\delta_c\), and \(r\le r_f\), this is bounded by

$$
e_f=C\left[
r_f+r_f^2\left(\frac{a_c}{\delta_c}+\delta_c^{-1/2}\right)
\right].
\tag{17}
$$

A bound using \(\|P-P'\|_{\rm HS}\) alone would multiply the spectral motion by the largest remaining block radius. Equations (11)–(16) use the actual quadratic weight \(\sum_i b_i^2\) instead. Consequently (17) applies even when that block radius is much larger than \(a_c\).

## Exact slow source exclusion

Choose a fixed compact subannulus inside the plateau \(\{\vartheta=1\}\). For each actual outer chart define \(\mathcal D_\alpha\) to consist of its slow tuples \(b\) in this subannulus for which the set

$$
J_b=\left\{t\in I_c:
\xi(t)=1,\quad
k_0\le k_t(b)\le k_1,\quad
d_t(b)\ge3\delta_c,\quad
r_t(b)\le R/4
\right\}
\tag{18}
$$

has \(\mu(J_b)\ge v\). These conditions use the full \(N\)-color normalized \(Q_b\), with both ordinary blocks and all centers. They are not a condition on a separately normalized traceless child.

Suppose

$$
C r_f^2\le\delta_c,\qquad e_f\le R/4,
\tag{19}
$$

and \(r_f\) is small enough to preserve the fixed annular plateau margin. For every actual source-supported \(y=b+Z\) with \(b\in\mathcal D_\alpha\), and every \(t\in J_b\), (5) gives

$$
d_t(y)\ge2\delta_c,\qquad k_t(y)=k_t(b),\qquad
r_t(y)\le R/2,\qquad \vartheta(|y|)=1.
\tag{20}
$$

Rank preservation follows by spectral continuity along \(Q_b+\tau E\), whose spectrum never reaches \(t\). The radius bound is (16). The annular assertion follows from \(|y|^2=x_b^2+r^2\). Each threshold in \(J_b\) therefore contributes one to (7), and

$$
\boxed{\quad
b\in\mathcal D_\alpha,\quad r_\alpha(y)\ne0
\quad\Longrightarrow\quad
A_R(y)\ge v,\qquad \mathcal B(y)=1.
\quad}
\tag{21}
$$

Here \(r_\alpha\) is the actual scalar source factor of that chart, including its force factor. The statement applies on its support; it imposes no additional cutoff on the vacuum.

The required inequalities are compatible with the established ordinary-return scale. Indeed, from (2) and (6),

$$
\frac{r_f^2}{\delta_c}
\le C a_s^{-16}N^{-1/6},
\qquad
\frac{e_f}{R}
\le C\log N\left(
a_s^{-8}N^{-5/12}
+a_s^{-16}N^{-1/6}
+a_s^{-16}N^{-1/2}
\right).
\tag{22}
$$

For \(a_s=h^{\gamma_s}\), all these quantities vanish whenever

$$
0<\gamma_s<\frac1{192}.
\tag{23}
$$

The already established exponent \(\gamma_s<2^{-26}\) lies in this range and also satisfies the force-source condition in (2). Fixed \(a_s>0\) is included as well. No uniform ordinary-return constant at \(a_c=N^{-1/3}\) is invoked.

For interpretation, the high block of the outer source remains high at every critical threshold, because its own quadratic lower edge is of order \(a_s^2\gg a_c^2\). Its rank is \(O(a_s^{-2})=o(a_c^{-2})\), so the critical rank band in (18) primarily probes the remaining ordinary block. This interpretation is not needed in the proof of (21), which uses the full \(Q_b\) directly.

The excluded slow region is not empty by definition. If the full slow tuple is commuting, every \(\mathcal O_{P_t(b)}b\) vanishes. Whenever the prescribed critical rank band persists on a plateau threshold set of measure greater than \(v\), removing the \(3\delta_c\) eigenvalue collars leaves a qualifying set provided its remaining measure is at least \(v\). Positivity and \(\operatorname{Tr}Q_b=1\) bound the removed normalized measure by \(C\delta_c/a_c^4=Cc_\delta\). This example still requires the stated rank and annular conditions; it does not establish that all relevant slow configurations lie in \(\mathcal D_\alpha\).

## Actual normalized covariance

Write the actual chart row as

$$
T_\alpha=L_\alpha S_\alpha,\qquad
S_\alpha=J_\alpha^*U_\alpha M_{r_\alpha}.
\tag{24}
$$

Here \(U_\alpha\) is the exact coarea and graph unitary, \(J_\alpha\) is the normalized actual cutoff-vacuum embedding, and \(L_\alpha\) contains all post-extraction operations in their actual order. In particular \(L_\alpha\) includes the native slow charge filter and any subsequent scalar and Casimir restrictions. Every full ordinary slow fermion space remains present. For row norm estimates, \(\alpha\) indexes the normalized original source row. An additional Casimir resolution of identity is retained as a norm-preserving post-analysis map with its own auxiliary label; it does not duplicate the prefilter source row under unweighted auxiliary integration.

Define the reference depleted row and its covariance by

$$
K_\alpha=S_\alpha(1-\mathcal B)^{1/2},\qquad
C_{\rm out,\alpha\alpha'}=
L_\alpha K_\alpha K_{\alpha'}^*L_{\alpha'}^*.
\tag{25}
$$

This is the reference covariance \(T(1-\mathcal B)T^*\), not the unknown original low-space covariance \(T\Pi_E T^*\).

For the diagonal kernel, exact cancellation of the common graph and coarea factors gives

$$
K_\alpha K_\alpha^*=M_{q_{\rm out,\alpha}}\otimes I_{\rm slow\,spin},
\qquad
q_{\rm out,\alpha}(b)=
\int|r_\alpha(\Psi_\alpha(b,z))|^2
[1-\mathcal B(\Psi_\alpha(b,z))]\,d\nu_{\alpha,b}^{\rm cut}(z),
\tag{26}
$$

where \(d\nu_{\alpha,b}^{\rm cut}\) is the probability measure of the actual normalized cutoff vacuum. If its Gaussian representation is used, it is

$$
d\nu_{\alpha,b}^{\rm cut}
=Z_{\alpha,b}^{-1}\phi_{\alpha,b}^2\,d\gamma_{\alpha,b},
\qquad Z_{\alpha,b}=\int\phi_{\alpha,b}^2\,d\gamma_{\alpha,b}.
\tag{27}
$$

No lower bound on \(Z_{\alpha,b}\) is needed here. The integrand of (26) is zero pointwise on \(\mathcal D_\alpha\) by (21), even if the cutoff vacuum itself has a broader support than the force factor. Hence

$$
\boxed{\quad
\mathbf1_{\mathcal D_\alpha}q_{\rm out,\alpha}=0,\qquad
M_{\mathcal D_\alpha}K_\alpha=0.
\quad}
\tag{28}
$$

The second assertion follows either from (21) before integration or from
\((M_{\mathcal D_\alpha}K_\alpha)(M_{\mathcal D_\alpha}K_\alpha)^*
=M_{\mathcal D_\alpha}M_{q_{\rm out,\alpha}}M_{\mathcal D_\alpha}=0\).
It contains no slow-spin dimension factor.

For the soft observation \(A_R\) in place of \(\mathcal B\), the same argument only gives
\[
\mathbf1_{\mathcal D_\alpha}q_{\rm soft,\alpha}
\le(1-v)\mathbf1_{\mathcal D_\alpha}q_{\rm src,\alpha},
\qquad
q_{\rm src,\alpha}=\int|r_\alpha|^2\,d\nu_{\alpha,b}^{\rm cut}.
\]
The exact zero in (28) uses the hard level-set projection (8), whose original Gram cost is already paid in (9).

## Cross-splitting consequence and rank use

Put \(P_\alpha=M_{\mathcal D_\alpha^c}\). Equation (28) gives, for every pair of actual splittings, charts, and selected labels,

$$
\boxed{\quad
C_{\rm out,\alpha\alpha'}
=L_\alpha P_\alpha
K_\alpha K_{\alpha'}^*
P_{\alpha'}L_{\alpha'}^*.
\quad}
\tag{29}
$$

Thus the entire actual prefilter cross-kernel has support in the two slow complements. This conclusion does not identify the two slow spaces, compare their Gaussians, or invoke a three-flag chart. It is the positive-kernel consequence of the actual diagonal zero.

For vectors \(f_\alpha,f_{\alpha'}\), its remaining pair kernel still satisfies the exact covariance Cauchy–Schwarz estimate

$$
|\langle f_\alpha,K_\alpha K_{\alpha'}^*f_{\alpha'}\rangle|^2
\le
\langle f_\alpha,M_{q_{\rm out,\alpha}}f_\alpha\rangle
\langle f_{\alpha'},M_{q_{\rm out,\alpha'}}f_{\alpha'}\rangle.
\tag{30}
$$

One may insert \(L_\alpha^*e^{-\beta H_\alpha/2}\) and its counterpart in this formula. Their order is retained. Equation (30) is a valid pair bound, but by itself does not evaluate the integrated interacting capacity.

For completeness, the accepted rank interface applies directly. Suppose \(V\subset\operatorname{Ran}\Pi_E\), \(T\) is the full actual ambient contraction, and \(X=T|_V\) obeys

$$
X^*X\ge g_0I_V,\qquad X^*H_{\rm tar}X\le E_0\mathfrak m I_V,
\qquad 0<g_0\le1.
\tag{31}
$$

All ordinary children remain in \(H_{\rm tar}\). Scalar spectral Jensen gives
\(\|e^{-\beta H_{\rm tar}/2}Xu\|^2
\ge r_\beta\|u\|^2\), where

$$
r_\beta=g_0e^{-\beta E_0\mathfrak m/g_0}.
\tag{32}
$$

Because \(\mathcal B\) is a projection and (9) holds,
\(\|(I-\sqrt{1-\mathcal B})u\|=\|\mathcal B u\|
\le\sqrt{\epsilon_{N,v}}\|u\|\) on \(V\). Consequently the full reference operator
\(e^{-\beta H_{\rm tar}/2}T\sqrt{1-\mathcal B}\) has, on the original \(V\), minimum norm at least \(\sqrt{r_\beta}-\sqrt{\epsilon_{N,v}}\). Min–max and the equality of the nonzero spectra of \(K^*K\) and \(KK^*\) prove

$$
\boxed{\quad
\dim V\le
N_{[\widetilde r_\beta,\infty)}
\left(e^{-\beta H_{\rm tar}/2}C_{\rm out}
e^{-\beta H_{\rm tar}/2}\right)
\le\widetilde r_\beta^{-p}
\operatorname{Tr}
\left(e^{-\beta H_{\rm tar}/2}C_{\rm out}
e^{-\beta H_{\rm tar}/2}\right)^p,
\quad}
\tag{33}
$$

Here \(\epsilon_{N,v}<r_\beta\), \(\widetilde r_\beta=(\sqrt{r_\beta}-\sqrt{\epsilon_{N,v}})^2\), and \(p>0\); the trace bound is used only when finite. This is a comparison of the original rank with the reference covariance. It does not apply a new physical form localization to \(X\), and requires no energy estimate for \(\mathcal B u\).

At \(\beta\asymp\mathfrak m^{-1}\), \(r_\beta\) is fixed under the established constants and \(\epsilon_{N,v}=O_v((\log N)^{-2})\); the threshold loss is \(O_v((\log N)^{-1})\). Equations (28)–(29) specify an actual source restriction in the operator appearing in (33).

The prefilter position matters. The charge filter \(F_\alpha=f(S_\alpha^{\rm slow}/\sigma)\) is a function of a slow Dirac operator, not a spatial multiplication operator or a pure color-conjugation generator. It need not preserve \(\mathcal D_\alpha^c\), even though that region is gauge invariant. Thus (29) alone does not assert that the final output is spatially supported in \(\mathcal D_\alpha^c\), and it does not replace the native heat by a Dirichlet heat on that complement. The actual global realization of the charge does, however, give the following controlled enlargement of support.

## Actual filter propagation

The accepted charge in [the pair-metric interface](core-quadratic-pair-metric.md), in its “Actual finite pair” and “Common physical window” passages, is the global self-adjoint ordinary physical canonical slow charge. It acts on the full canonical Cartesian product, with inherited \(h\), all ordinary children and centers, and the residual Gauss constraint. The later scalar cutoff restores compact interior support. This global charge is not an arbitrary Dirac extension of the eventual native Dirichlet Hamiltonian.

For fixed selected-spinor label, a bounded residual-gauge-invariant Lipschitz function \(\varphi\) preserves the graph domain. The canonical principal symbol gives

$$
[S_\alpha^{\rm slow},M_\varphi]
=-ih\,c_\alpha(d\varphi),\qquad
\|c_\alpha(d\varphi)\|\le v_0\operatorname{Lip}(\varphi).
\tag{33a}
$$

The polynomial multiplication potential commutes with \(\varphi\). The constant \(v_0\) is uniform in the rank and selected unit spinor in the actual canonical metric. The identity follows first on the invariant smooth core and extends by graph closure.

For the unitary wave group, conjugation by \(e^{a\varphi}\), followed by the energy inequality, therefore yields

$$
\|e^{a\varphi}e^{itS_\alpha^{\rm slow}}u\|
\le e^{v_0h\,a|t|\operatorname{Lip}(\varphi)}
\|e^{a\varphi}u\|,\qquad a>0.
\tag{33b}
$$

Use bounded truncations of the invariant distance to the initial support and then let \(a\) tend to infinity. This proves propagation speed at most \(v_0h\). The argument takes place in the physical invariant subspace because the distance multiplier is invariant; it does not discard the Gauss constraint.

The actual smooth filter has \(f\in C_c^\infty(\mathbb R)\), \(0\le f\le1\), and \(\sigma\asymp\sqrt h\). With the Fourier convention \(f(x)=(2\pi)^{-1}\int\widehat f(t)e^{itx}dt\), define

$$
\begin{aligned}
F_{\alpha,\ell}
&=\frac1{2\pi}
\int_{|t|\le\ell\sigma/(v_0h)}
\widehat f(t)e^{itS_\alpha^{\rm slow}/\sigma}\,dt,\\
\|F_\alpha-F_{\alpha,\ell}\|
&\le\epsilon_\ell:=
\frac1{2\pi}\int_{|t|>\ell\sigma/(v_0h)}
|\widehat f(t)|\,dt
\le C_M\left(\frac{h}{\sigma\ell}\right)^M.
\end{aligned}
\tag{33c}
$$

The last estimate is useful when \(\ell\sigma/h\ge1\), and holds for every fixed \(M\). If \(u\) is supported in a set \(D\), then \(F_{\alpha,\ell}u\) is supported in the closed \(\ell\)-neighborhood \(D_\ell\). Also \(\|F_{\alpha,\ell}\|\le1+\epsilon_\ell\). No small derivative of \(\mathbf1_D\) is used.

In the present row, \(L_\alpha=D_\alpha^{\rm post}F_\alpha\), where the post-filter scalar cutoffs and spin Casimir operators preserve spatial support and are contractions; a normalized Casimir observation is treated as its full contraction row. Replace only this filter by \(F_{\alpha,\ell}\), giving \(T_\ell\) and
\[
C_{{\rm out},\ell}=T_\ell(1-\mathcal B)T_\ell^*.
\]
The whole prefilter analysis row in (24) is a contraction: every \(J_\alpha^*U_\alpha\) is a contraction and the normalized original scalar source row obeys \(\int M_{|r_\alpha|^2}d\alpha\le I\). Thus the uniform label estimate in (33c) gives

$$
\|T-T_\ell\|\le\epsilon_\ell,\qquad
\|C_{\rm out}-C_{{\rm out},\ell}\|
\le(2+\epsilon_\ell)\epsilon_\ell=:\Delta_\ell.
\tag{33d}
$$

The second bound uses \(\|T\|\le1\), \(\|T_\ell\|\le1+\epsilon_\ell\), and \(\|\sqrt{1-\mathcal B}\|\le1\). All continuous labels are kept in the row norm; no label count or spin dimension multiplies the error.

Let
\[
\mathcal D_\alpha^{-\ell}
=\{b:\operatorname{dist}(b,\mathcal D_\alpha^c)>\ell\}.
\]
By (28) and finite propagation, every \(\alpha\)-component of \(T_\ell\sqrt{1-\mathcal B}\) vanishes on this eroded region. Thus the support restriction holds after the approximated actual filter:

$$
M_{\mathcal D_\alpha^{-\ell}}
C_{{\rm out},\ell,\alpha\alpha'}=0
\quad\text{for every }\alpha'.
\tag{33e}
$$

For any \(\beta>0\), heat sandwiching does not increase (33d). Hence (33) implies

$$
\dim V\le
N_{[\widetilde r_\beta-\Delta_\ell,\infty)}
\left(e^{-\beta H_{\rm tar}/2}
C_{{\rm out},\ell}e^{-\beta H_{\rm tar}/2}\right),
\qquad \Delta_\ell<\widetilde r_\beta.
\tag{33f}
$$

The error is paid in the spectral threshold before taking a trace or estimating an entropy. It is not multiplied by an ambient state count. Since \(h/\sigma\asymp N^{-1}\), one can take \(N^{-1}\ll\ell\ll1\) and make this norm error smaller than any prescribed inverse power allowed by that choice. The eroded region may be substantially smaller than \(\mathcal D_\alpha\): the small critical gap collar by itself supplies no lower bound on its thickness.

There is also a direct fixed-label interface for a genuine spatial tube source. If an actual diagonal density obeys \(0\le q_\alpha\le b_\alpha\mathbf1_D\), then the corresponding approximated diagonal covariance satisfies

$$
\begin{aligned}
C_{\ell,\alpha\alpha}
&=D_\alpha^{\rm post}F_{\alpha,\ell}
M_{q_\alpha}F_{\alpha,\ell}^*(D_\alpha^{\rm post})^*
\le b_\alpha(1+\epsilon_\ell)^2M_{D_\ell},\\
\operatorname{Tr}
\left(e^{-\beta H_\alpha/2}C_{\ell,\alpha\alpha}
e^{-\beta H_\alpha/2}\right)
&\le b_\alpha(1+\epsilon_\ell)^2
\operatorname{Tr}\left(M_{D_\ell}e^{-\beta H_\alpha}\right).
\end{aligned}
\tag{33g}
$$

These are traces for the actual native \(H_\alpha\), without adding a boundary at \(D_\ell\). If this fixed-label estimate is integrated, the actual \(b_\alpha\,d\alpha\) and every native child are retained, and finiteness must be proved. An identity operator on a continuous label space is not assigned a finite trace. In the present source theorem, \(D=\mathcal D_\alpha^c\); no covering of that complement by a controlled family of single gauge-orbit tubes has been established.

## Frozen nested-cut kernel

The following calculation was derived in the batch-70 helper and read in full before inclusion. It is exact at its frozen commuting scope. Let two actual nested spectral cuts determine a flag \(A,B,C\). Write \(X=AB\), \(Y=AC\), \(Z=BC\) for the three pair sectors and retain all three ordinary internal children, centers, and common fermion factors in \(\mathcal H_0\). At a commuting scalar-block background with pair distances \(\omega_X,\omega_Y,\omega_Z>0\), the real transverse dimensions are \(d_X=16q_Aq_B\), \(d_Y=16q_Aq_C\), \(d_Z=16q_Bq_C\), and

$$
\Omega_V(v)=
\left(\frac{\omega_V}{\pi\varepsilon}\right)^{d_V/4}
e^{-\omega_V|v|^2/(2\varepsilon)},\qquad
\varepsilon=h/s,\qquad d\gamma_V=|\Omega_V|^2\,dv.
\tag{34}
$$

The matching normalized Slater factor is included in each pair vacuum. The two uncut embeddings keep different ordinary pair variables:

$$
J_Lu=\Omega_X\otimes\Omega_Y\otimes u_Z,\qquad
J_Rv=v_X\otimes\Omega_Y\otimes\Omega_Z,
\qquad
J_L^*J_R=I_{\mathcal H_0}\otimes
|\Omega_Z\rangle\langle\Omega_X|.
\tag{35}
$$

Their true cross-map has norm one. It is a partial contraction from the ordinary \(X\) space to the ordinary \(Z\) space, not a scalar overlap between vacua on a common artificially identified slow space.

Let \(0\le\phi_L(x,y),\phi_R(y,z)\le1\) be the actual pulled-back frozen joint normal cutoffs, and retain

$$
Z_L=\mathbb E_{\gamma_X\gamma_Y}\phi_L^2,\qquad
Z_R=\mathbb E_{\gamma_Y\gamma_Z}\phi_R^2.
\tag{36}
$$

For the original source amplitudes \(r_L,r_R\) and a source observation \(0\le A\le1\), the exact exchanged scalar kernel is

$$
K_A(z,x)=
\frac{\Omega_Z(z)\overline{\Omega_X(x)}}{\sqrt{Z_LZ_R}}
\int\phi_L(x,y)\phi_R(y,z)
r_L(x,y,z)\overline{r_R(x,y,z)}[1-A(x,y,z)]
\,d\gamma_Y(y).
\tag{37}
$$

The exchanged fermion factor is the \(X\)-vacuum bra and \(Z\)-vacuum ket. The complete \(\mathcal H_0\) remains.

Put \(a_L(x)=\mathbb E_Y\phi_L(x,Y)^2\), \(a_R(z)=\mathbb E_Y\phi_R(Y,z)^2\), \(d\mu_L=a_Ld\gamma_X/Z_L\), and \(d\mu_R=a_Rd\gamma_Z/Z_R\). In these tilted probability spaces the exchanged kernel is

$$
\kappa_A(z,x)=
\int
\frac{\phi_L(x,y)}{\sqrt{a_L(x)}}
\frac{\phi_R(y,z)}{\sqrt{a_R(z)}}
r_L\overline{r_R}(1-A)\,d\gamma_Y(y),
\qquad
\|K_A\|_{\rm HS,exchange}^2
=\mathbb E_{\mu_L\mu_R}|\kappa_A|^2.
\tag{38}
$$

When \(|r_Lr_R|\le1\), conditional Cauchy–Schwarz bounds this by one. A scalar envelope \(b_{LR}\) contributes its square to that bound; actual threshold fiber densities must not be silently bounded by one.

For sharp joint balls \(\phi_L=\mathbf1_{\{U+V\le L\}}\), \(\phi_R=\mathbf1_{\{V+W\le R_0\}}\), where \(U=|X|^2,V=|Y|^2,W=|Z|^2\), let \(F_Y\) be the gamma distribution function of \(V\), with shape \(d_Y/2\) and scale \(\varepsilon/\omega_Y\). With unit source,

$$
\boxed{\quad
\|K_0\|_{\rm HS,exchange}^2
=\mathbb E_{\mu_L\mu_R}
\exp\!\left[
-\left|\log F_Y(L-U)-\log F_Y(R_0-W)\right|
\right].
\quad}
\tag{39}
$$

This follows because the shared-mode integral is
\(\min\{F_Y(L-U),F_Y(R_0-W)\}\). Positive pair dimensions and finite positive radii give a strict deficit, but no uniform deficit. As both cutoff probabilities tend to one, the norm tends to one as in (35). General physical pullbacks may be ellipsoidal; (37)–(38) remain exact, while (39) is restricted to radial cutoffs in the displayed coordinate, including compatible collinear centers.

The frozen supersymmetric pair Hamiltonian annihilates \(\Omega_V\):

$$
H_V=-\frac{h^2}{2}\Delta
+\frac{s^2\omega_V^2}{2}|v|^2-\frac{hs\omega_Vd_V}{2}.
\tag{40}
$$

After division by the Gaussian, its heat is the Ornstein–Uhlenbeck semigroup. If the Gaussian-divided kernel of (37) has Hermite coefficients \(c_{pq}\), then

$$
\begin{aligned}
\|e^{-\beta H_Z/2}K_Ae^{-\beta H_X/2}\|_{\rm HS,exchange}^2
&=\sum_{p,q}|c_{pq}|^2
e^{-\beta hs(\omega_X|p|+\omega_Z|q|)},\\
c_{00}
&=\frac{\mathbb E_{X,Y,Z}
[\phi_L\phi_Rr_L\overline{r_R}(1-A)]}{\sqrt{Z_LZ_R}}.
\end{aligned}
\tag{41}
$$

In particular, with \(\omega_*=\min(\omega_X,\omega_Z)\),

$$
\|e^{-\beta H_Z/2}K_Ae^{-\beta H_X/2}\|
\le |c_{00}|+
e^{-\beta hs\omega_*/2}
\sqrt{\|K_A\|_{\rm HS,exchange}^2-|c_{00}|^2}.
\tag{42}
$$

The constant term remains one for the uncut unit-source kernel. Thus exchange heat alone does not suppress the compatible Gaussian direction. If a common spectator Hamiltonian is present, its heat remains as \(e^{-\beta H_0}\) on the full ordinary \(\mathcal H_0\).

The actual cross-row would keep its two filters outside the kernel in their own spaces. The source gain in (21)–(29), by contrast, has already been proved for the true rows and needs no transfer of (37).

## Remaining capacity question

Two separate one-cut charts do not yet give the actual cross-kernel (37) plus a small error. In the exact common flag, the three normal constraints are

$$
\begin{aligned}
\sum_i(A_ix_i+x_iB_i+y_iz_i^*)&=0,\\
\sum_i(A_iy_i+y_iC_i+x_iz_i)&=0,\\
\sum_i(B_iz_i+z_iC_i+x_i^*y_i)&=0.
\end{aligned}
\tag{43}
$$

Their joint coarea, graph Spin factors, normalized vacua and source pullbacks must be compared together before the frozen model can be used for the physical two-chart kernel. Coordinate existence alone does not perform this comparison.

The new actual conclusion is (28)–(29): the original critical tube observation removes, at vanishing original Gram cost, every buffered slow critical tube in the existing ordinary-return source, including all its cross-splitting covariance with other rows. The radius transfer is dimension-free and does not require the remaining block to have critical operator radius.

What remains is a bound on the surviving actual interacting heat capacity in (33), with its filters and cross-coherence. The complement of (18) includes the critical rank fallback, inadequate threshold measure, gap collars, larger critical off-diagonal radius, and annular boundary region. Neither the wide occupation theorem nor the frozen exchange computation bounds all of this complement. In particular, no final BFSS point-spectrum accumulation conclusion is asserted.

## Seventy-first-batch continuation

The seventy-first batch compares the actual conditional outer normal Gaussian with a color-cell reference while keeping the identical cutoff and every ordinary variable. A separate genuine macro native heat frame retains all cross covariances with an explicit threshold debit. Full interacting ordinary capacity and macro fallback remain. See [coherent complement capacity](core-coherent-complement-capacity.md).
