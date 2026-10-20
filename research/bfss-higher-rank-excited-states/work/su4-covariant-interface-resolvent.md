# SU(4) covariant interface resolvent

Date: 2026-10-20. Batch: 063. Status: a complete selected boundary inverse for the ideal angular two-channel exterior principal, including an unweighted bound for the massive source compression through the opening threshold. A separate explicit small-potential theorem retains an arbitrary complete child product. The actual full-child interface with a forced narrow geometric transition is not identified with either solved case. The unit [entry](../ENTRY.md) was read in full.

The coupled operator to be analyzed is the one identified in [comparable interface source](su4-comparable-interface-source.md), equations (35)–(40). The present model retains its noncompact angular coupling and diagonalizes the positive source penalty exactly. It does not replace that coupling by a decaying scalar error.

## Exterior model and conclusion

Let

$$
\Omega_R=\{x\in\mathbb R^{18}:r=|x|>R\},\qquad R\ge1,
\qquad T=-\tfrac12\Delta_D,
\tag{1}
$$

with Dirichlet boundary condition and a fixed finite leaf/Clifford fiber. Let \(\theta\in C^\infty(\mathbb S^{17};\mathbb R)\) and let \(O_\theta\) be its real two-dimensional rotation. Fix a positive source amplitude \(\sqrt\gamma\). The exact rotated operator is

$$
\mathcal H_\theta
=e+O_\theta^*(T\oplus T)O_\theta
+\gamma\begin{pmatrix}0&0\\0&1\end{pmatrix}.
\tag{2}
$$

Changing the rotation convention changes the sign of the off-diagonal operator below and none of the estimates.

Write

$$
\begin{aligned}
a(\omega)&=|\nabla_{\mathbb S}\theta|^2,
\\
A&=T+\frac{a(\omega)}{2r^2},
\\
K_{\mathbb S}
&=\nabla_{\mathbb S}\theta\cdot\nabla_{\mathbb S}
+\frac12\Delta_{\mathbb S}\theta,
\qquad K_{\mathbb S}^*=-K_{\mathbb S},
\\
K&=r^{-2}K_{\mathbb S}.
\end{aligned}
\tag{3}
$$

Then, with a choice of the indicated off-diagonal sign,

$$
\boxed{
\mathcal H_\theta-e
=
\begin{pmatrix}
A&K^*\\K&A+\gamma
\end{pmatrix}.
}
\tag{4}
$$

In particular the positive Born term \(a/(2r^2)\) and the entire connection current \(K\) are part of the principal. Since \(\theta\) is angular, \(K\) has no radial derivative.

Fix \(M<\gamma\), put \(\delta=\gamma-M>0\), and define

$$
\begin{aligned}
C_0&=\frac4{\sqrt{255}},&
C_1&=\frac{32}{\sqrt{255}},\\
b&=\|\nabla_{\mathbb S}\theta\|_\infty,&
c&=\frac12\|\Delta_{\mathbb S}\theta\|_\infty,&
d_\theta&=b+\frac c8,
\\
\alpha_R&=\frac{C_1d_\theta}{R},&
\kappa_R&=\alpha_R
\left(\frac b{\sqrt{2\delta}}+\frac c{R\delta}\right).
\end{aligned}
\tag{5}
$$

Choose the exterior radius so that

$$
\boxed{\kappa_R<1.}
\tag{6}
$$

This is possible for every fixed smooth angular profile and every fixed \(\gamma>M\). No small angular-gradient assumption is needed.

For every compact real interval \(J\subset(-\infty,M]\), the incoming and outgoing resolvents of (4) exist as selected boundary maps, including at the opening \(E=e\). They obey a uniform critical weighted bound

$$
\sup_{\substack{\operatorname{Re}\zeta\in J\\
\operatorname{Im}\zeta\ne0}}
\left\|
r^{-1}(\mathcal H_\theta-e-\zeta)^{-1}r^{-1}
\right\|<\infty.
\tag{7}
$$

The same bound holds at the selected real boundaries. The critical family is strongly continuous on each closed physical side, with a common value at \(\zeta=0\). Critical operator-norm continuity at zero is not asserted.

The massive compression is stronger:

$$
\boxed{
\left\|
\bigl[(\mathcal H_\theta-e-\zeta)^{-1}\bigr]_{22}
\right\|
\le \frac1{\delta(1-\kappa_R)}.
}
\tag{8}
$$

It has selected strong boundary limits on ordinary \(L^2\) at every energy in \(J\). Its product on the right by \(r^{-s}\) is norm continuous for every \(s>0\). At \(\zeta=0\), the compression itself is norm continuous on unweighted \(L^2\).

For the source \(\sqrt\gamma\,e_2\), the inverse return associated with the positive penalty in (2) is

$$
\boxed{
\mathcal S_{\rm src}^{-1}(\zeta)
=1-\gamma
\bigl[(\mathcal H_\theta-e-\zeta)^{-1}\bigr]_{22}.
}
\tag{9}
$$

It consequently has norm at most \(1+\gamma/[\delta(1-\kappa_R)]\) on \(L^2\), the same selected topology, and an unweighted norm-continuous threshold value. Equation (9) uses the positive-reference convention of the coupled interface return. It is not an assertion that the uncompressed threshold resolvent acts on unweighted \(L^2\), or that a continuous-spectrum return is boundedly invertible on one unweighted space in both directions.

## Angular radial inverse

Introduce the positive angular operator

$$
B=\left(-\Delta_{\mathbb S^{17}}+a+64\right)^{1/2}.
\tag{10}
$$

Its eigenvalues \(\nu_j\) satisfy \(\nu_j\ge8\). The radial unitary transform by \(r^{17/2}\) turns \(2A\) in the corresponding angular eigenspace into

$$
-\partial_r^2+\frac{\nu_j^2-\tfrac14}{r^2}.
\tag{11}
$$

The critical outgoing-conjugated multiplier used in [SU(2) zero free resolvent](su2-zero-free-resolvent.md) applies to (11) without alteration of its sign argument. For a mode solution, write
\(w=e^{\sqrt{-2\zeta}\,r}r^{17/2}u\),
use the multiplier \(r\partial_r\), and put
\[
X=\|e^{-\operatorname{Re}\sqrt{-2\zeta}\,r}w'\|,\quad
Y=\|u/r\|,\quad F=\|rf\|.
\]
The resulting inequality is

$$
X^2+\left(\nu_j^2-\frac14\right)Y^2\le4FX.
\tag{12}
$$

The inner Dirichlet boundary contributes the nonnegative term
\(\frac R2e^{-2\operatorname{Re}\sqrt{-2\zeta}\,R}|w'(R)|^2\).
Thus no angular-mode-dependent loss is summed afterwards.

With \(R_A(\zeta)=(A-\zeta)^{-1}\) and
\(Q_\zeta=r^{-1}R_A(\zeta)r^{-1}\), (12) gives

$$
\boxed{
\|Q_\zeta\|\le C_0,\qquad
\|BQ_\zeta\|=\|Q_\zeta B\|\le C_1.
}
\tag{13}
$$

The second estimate follows from
\[
\sup_{\nu\ge8}\frac{2\nu}{\sqrt{\nu^2-\tfrac14}}
=\frac{32}{\sqrt{255}}.
\]
The angular operator commutes with the radial factors and with \(R_A\).

Selected limits exist first on compact radial data in finitely many angular eigenspaces, by their ordinary radial Green kernels. The uniform estimates (13) extend those limits strongly to all data. They are strongly continuous through zero, with the zero Green inverse as common incoming/outgoing limit. The same argument proves strong continuity of \(BQ_\zeta\): first use a finite angular spectral sum, where \(B\) is bounded, and then use density and the second uniform estimate in (13).

No compactness of the critical map is used. At exactly zero the weighted Green estimate also follows by conjugating with \(r^{-a_0}\) in the homogeneous Dirichlet form. The additional potential \(a/(2r^2)\) is nonnegative, so Hardy coercivity is retained whenever \(|a_0|<8\). This provides the usual zero-energy weight improvement and the common zero limit needed here.

## Massive Schur inverse

The angular first-order operator has the bounded relative coefficient

$$
\|K_{\mathbb S}B^{-1}\|\le d_\theta.
\tag{14}
$$

Indeed \(\|\nabla_{\mathbb S}B^{-1}\|\le1\) and
\(\|B^{-1}\|\le1/8\).
In particular

$$
\|K_{\mathbb S}Q_\zeta\|
+\|Q_\zeta K_{\mathbb S}^*\|
\le2C_1d_\theta,
\tag{15}
$$

where either individual norm is at most \(C_1d_\theta\).

Let

$$
R_m(\zeta)=(A+\gamma-\zeta)^{-1}.
\tag{16}
$$

For \(\operatorname{Re}\zeta\le M\),

$$
\|R_m\|\le\delta^{-1},\qquad
\|r^{-1}K_{\mathbb S}R_m\|,
\ \|R_mr^{-1}K_{\mathbb S}\|
\le \frac b{\sqrt{2\delta}}+\frac c{R\delta}.
\tag{17}
$$

For example,
\(\|r^{-1}\nabla_{\mathbb S}u\|\le\sqrt{2}\|A^{1/2}u\|\)
and
\[
\sup_{\lambda\ge0}
\frac{\sqrt\lambda}{|\lambda+\gamma-\zeta|}
\le\frac1{2\sqrt\delta}
\]
give the first-order term. The zeroth-order term uses \(r^{-1}\le R^{-1}\). The other ordering follows by adjunction and \(K_{\mathbb S}^*=-K_{\mathbb S}\).

The exact massive-slot feedback factors as

$$
\begin{aligned}
T_m(\zeta)
&=R_m K R_A K^*
\\
&=
\bigl(R_mr^{-1}K_{\mathbb S}\bigr)
Q_\zeta K_{\mathbb S}^*r^{-1}.
\end{aligned}
\tag{18}
$$

Equations (13)–(17) give

$$
\boxed{\|T_m(\zeta)\|\le\kappa_R<1.}
\tag{19}
$$

All operators in (18) are their bounded closures from a common smooth Dirichlet core. The estimate uses the angular graph bound, not merely the scalar critical bound.

Define

$$
\mathcal B_m(\zeta)
=(1-T_m(\zeta))^{-1}R_m(\zeta).
\tag{20}
$$

The uniformly convergent Neumann series gives
\[
\|\mathcal B_m\|\le[\delta(1-\kappa_R)]^{-1}.
\]
For nonreal \(\zeta\), exact block elimination identifies (20) with the lower-right block of the actual resolvent of (4). Thus its boundary construction is not a different inverse chosen by a formal equation.

The other blocks are

$$
\begin{aligned}
\mathcal R_{11}
&=R_A+R_AK^*\mathcal B_mKR_A,
\\
\mathcal R_{12}
&=-R_AK^*\mathcal B_m,
\\
\mathcal R_{21}
&=-\mathcal B_mKR_A,
\\
\mathcal R_{22}
&=\mathcal B_m.
\end{aligned}
\tag{21}
$$

The useful mixed estimate is

$$
\|KR_A r^{-1}\|,
\ \|r^{-1}R_AK^*\|
\le\alpha_R.
\tag{22}
$$

Therefore, with \(b_m=[\delta(1-\kappa_R)]^{-1}\), the individual critical block bounds are

$$
\begin{aligned}
\|r^{-1}\mathcal R_{11}r^{-1}\|
&\le C_0+\alpha_R^2b_m,
\\
\|r^{-1}\mathcal R_{12}r^{-1}\|,
\ \|r^{-1}\mathcal R_{21}r^{-1}\|
&\le \alpha_Rb_m/R,
\\
\|r^{-1}\mathcal R_{22}r^{-1}\|
&\le b_m/R^2.
\end{aligned}
\tag{23}
$$

These prove (7) and (8) throughout the entire window. The construction supplies the outgoing and incoming solutions with no selected homogeneous kernel. It does not assert uniqueness among all weighted distributional solutions without a radiation condition. In particular, ordinary standing-wave generalized eigenfunctions are not included in that uniqueness claim.

The uniform weighted bound also excludes \(L^2\) eigenvectors in the stated model window. An eigenprojection would create a resolvent pole after multiplication by the strictly positive weight \(r^{-1}\).

## Boundary topology

Every factor in (18) is strongly continuous on each selected side. The massive factors are norm continuous; \(Q_\zeta K_{\mathbb S}^*\) is strongly continuous by (13) and the finite-angular-sum argument. The reflected factors have the corresponding adjoint continuity. Uniform convergence of the Neumann series proves strong continuity of (20) and of the blocks (21). At zero the two boundary families agree.

There is a simple norm-continuity improvement for the massive source. For each \(s>0\),

$$
R_m(\zeta)r^{-s}:L^2\longrightarrow L^2
\quad\text{is compact and norm continuous}.
\tag{24}
$$

For a compact spatial cutoff this is local elliptic compactness, applied by adjunction if the cutoff is on the input. Its exterior tail has norm at most \(\delta^{-1}L^{-s}\). The massive resolvent identity gives norm continuity. A uniformly bounded strongly continuous operator family converges uniformly on a fixed compact set; consequently (20) and (24) imply

$$
\boxed{
\mathcal B_m(\zeta)r^{-s}
\quad\text{is norm continuous for every }s>0.
}
\tag{25}
$$

For the full resolvent, let \(X_a\) be the first Dirichlet form graph with weight \(r^a\), and let \(Y_a=(X_{-a})^*\). The critical Hilbert estimate (23), weighted energy testing, and duality give a uniform map \(Y_1\to X_{-1}\). One may perform the weighted energy test before rotation, where the potential is the bounded positive angular matrix \(\gamma P_\theta(\omega)\); it commutes with the scalar weight. The local form graph is unchanged by the smooth angular rotation on \(r>R\).

For each \(s>1\), this family is norm continuous \(Y_s\to X_{-s}\). Here is a proof that does not incorrectly call a local form-dual-to-form inverse compact. On a fixed bounded region the uniform critical estimate gives \(H^1\) control, hence compactness into local \(L^2\). Strong continuity and reflected adjoint strong continuity turn that local \(L^2\) convergence into operator-norm convergence. For the difference of two responses, the common source cancels from the local equation. The local elliptic estimate then upgrades the difference to local \(H^1\) convergence in operator norm. Finally, \(r^{1-s}\) bounds the exterior output tail, while the source tail is controlled by \(Y_s\hookrightarrow Y_1\), with factor \(L^{1-s}\).

Thus

$$
\boxed{
\mathcal R^\pm(\zeta):Y_s\longrightarrow X_{-s}
\quad\text{is norm continuous for }s>1,
}
\tag{26}
$$

including at the opening. This argument uses a finite local configuration and the fixed finite leaf fiber. No infinite-child local compactness is inferred from an outer cutoff alone.

The massive compression has unweighted norm continuity specifically at zero. For a source \((0,g)\), write
\(u_\zeta=\mathcal R(\zeta)(0,g)\).
The mixed estimates above give

$$
\|r^{-1}u_\zeta\|+\|u_{\zeta,2}\|\le C\|g\|.
\tag{27}
$$

Choose \(w_L=r^{-1}\chi_{\rm out}(r/L)\). The exact positive covariant form, tested with \(w_L^2u_\zeta\), gives

$$
\|w_L\nabla u_\zeta\|
\le C\bigl(\sqrt{|\operatorname{Re}\zeta|}+L^{-1}\bigr)\|g\|
\tag{28}
$$

near zero. The source term is bounded by
\(CL^{-2}\|u_{\zeta,2}\|\|g\|\), and the scalar localization error is bounded by \(CL^{-2}\|r^{-1}u_\zeta\|^2\). The angular connection adds the same \(L^{-1}\) bound. The identity is first used nonreally with bounded outer cutoffs and then passed to the admitted limits.

Since \(K=r^{-2}K_{\mathbb S}\),

$$
\|1_{\{r>2L\}}K u_{\zeta,1}\|
\le C\bigl(\sqrt{|\operatorname{Re}\zeta|}+L^{-1}\bigr)\|g\|.
\tag{29}
$$

Local elliptic compactness and reflected strong continuity give operator-norm convergence on the remaining bounded region; the difference equation gives the needed local first derivative. Thus \(K u_{\zeta,1}\to K u_{0,1}\) in operator norm as \(\zeta\to0\) on either closed physical side. The massive equation
\[
u_{\zeta,2}=R_m(\zeta)(g-Ku_{\zeta,1})
\]
proves the unweighted threshold norm continuity asserted after (8).

At exactly zero, positivity gives the independent bound

$$
\boxed{
\mathcal H_\theta-e\ge32r^{-2}I,\qquad
\|r^{-1}(\mathcal H_\theta-e)^{-1}r^{-1}\|
\le\frac1{32}.
}
\tag{30}
$$

Indeed the eighteen-dimensional Hardy constant for \(T\) is \(32\), and the rotation commutes with \(r\). The zero inverse in (30) is the form-selected Green inverse. This also makes clear why no threshold kernel is introduced by the angular connection.

## Radial current comparison

The full critical Hilbert bound has another useful explanation that does not require (6). Before rotation, (2) is
\[
T\otimes1+\gamma P_\theta(\omega).
\]
The boundary-distance radial dilation of [exterior Dirichlet current](exterior-dirichlet-current.md) commutes with every bounded angular matrix potential. Its first and second commutators are therefore exactly the free ones. The operator domain is the free Dirichlet operator domain, because the potential is bounded, and radial dilation still preserves it.

Consequently the accepted weak-current argument supplies a uniform boundary-distance-weight resolvent bound for this entire angular matrix model, with no angular smallness. The explicit Schur construction above adds the selected limits, the unweighted massive compression, and its threshold topology. It also specifies a radius at which those conclusions follow by a direct convergent inverse construction.

## Complete child extension with a small Born term

There is a second closed case that needs no free inner coordinate. Let

$$
L_0=h+T_y,\qquad h\ge0,
\qquad y\in\mathbb R^9,\qquad r_y=\langle y\rangle,
\tag{31}
$$

with the entire child Hilbert space and spectrum retained. Let \(U\) be an isometry, or a contraction of norm at most one, that commutes with outer multipliers. Let \(v\ge0\) be a bounded multiplier on its source such that

$$
v\le a_0 r_y^{-2},\qquad a_0<\sqrt3.
\tag{32}
$$

Put \(B_v=U\sqrt v\) and \(L_v=L_0+B_vB_v^*\). The complete-product critical estimate gives

$$
\|r_y^{-1}(L_0-z)^{-1}r_y^{-1}\|
\le C_9:=\frac1{\sqrt3}.
\tag{33}
$$

No child LAP or child spatial moment is needed. The exact Birman sandwich obeys

$$
\boxed{
\|B_v^*(L_0-z)^{-1}B_v\|
\le a_0C_9<1.
}
\tag{34}
$$

Indeed \(r_yB_v\) is bounded by \(\sqrt{a_0}\), using commutation with the outer weight. The positive resolvent identity therefore gives the convergent inverse

$$
(L_v-z)^{-1}
=R_0-R_0B_v(1+B_v^*R_0B_v)^{-1}B_v^*R_0
\tag{35}
$$

and the explicit global bound

$$
\boxed{
\|r_y^{-1}(L_v-z)^{-1}r_y^{-1}\|
\le\frac{C_9}{1-a_0C_9}.
}
\tag{36}
$$

The complete-product selected critical family is strongly continuous. The uniform Neumann series in (35) therefore gives selected strong limits for \(L_v\) at every energy, including child thresholds. The positive bounded perturbation commutes with \(r_y\), so weighted energy testing also lifts (36) to the complete first form graph. No internal spectral projection is introduced.

For example, a genuinely admitted profile with
\(\sup r_y^2|\nabla\theta|^2/2\le0.72\)
would meet (32) with a strict margin. This numerical observation does not construct that profile in the actual cluster geometry. A transition forced into a narrow ratio cone may require a much larger angular derivative. Nor does (36) supply local compactness in an unrestricted abstract child variable merely by cutting off \(y\).

## Scope of the actual interface

The ideal exterior angular principal (2) is now solved through the opening threshold, for arbitrary fixed angular profile after choosing \(R\) by (6). Its source compression has the stronger unweighted boundary behavior in (8)–(9). The independent complete-child theorem (31)–(36) solves a small positive Born term without replacing \(H_3\).

For the actual partial rotation, the retained low block can instead be
\[
H_3+T_y+UvU^*
\]
with a Born term supported in a forced narrow comparable cone and with the complete child retained in the deep region. It is not automatically the separated angular operator \(A\), and the smallness condition (32) is not established for that geometry. Replacing the actual low block by \(A\) throughout the deep child region would discard the exact child principal.

The remaining actual task is to connect that complete-child low block to the solved angular exterior model, retaining the original source metric and the proved \(5/2\) comparison errors. No compactness of propagation from a comparable cone through an unrestricted deep child is inferred in this note. The global \(L_{\rm int}\) boundary theorem therefore remains open, while its ideal angular massive block and the explicit small-Born-term case have actual selected inverses.
