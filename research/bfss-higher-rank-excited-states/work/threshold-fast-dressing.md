# Threshold fast dressing

Date: 2026-10-12. Status: new finite-order physical construction using the accepted frozen-charge reduced inverse and the previously derived covariant diagonal cancellation. Not independently reviewed. It removes the large fast component of the actual threshold comparison source. The resulting Hamiltonian source has an ordinary absolutely convergent ambient pairing with the eigenfunction, rather than only the cutoff pairing of [threshold Green source](threshold-green-source.md). A compactly supported source or an exact exterior distorted solution is not constructed here.

## Result

Use the threshold and filtration-stage hypotheses of [threshold Green source](threshold-green-source.md): $E>0$, $\kappa_3>6$, the earlier admitted multipoles vanish, and $Q\psi=\lambda\psi$ for one fixed physical charge, with $\lambda=s\sqrt E$. Let $h$ be its degree-$\ell$ polynomial comparison satisfying

$$
Sh=\lambda h,\qquad Kh=Eh,\qquad K=H_2-\Delta_y/2,
\tag{1}
$$

and let $\Phi_0=L^*h$ be its actual covariant physical lift. All internal coefficients of $h$ are Schwartz by [positive SU(2) eigenfunction decay](su2-positive-eigenfunction-decay.md).

There is an explicit sum of four complementary fast corrections,

$$
\Phi_4=\Phi_0+\eta_1+\eta_2+\eta_3+\eta_4,
\tag{2}
$$

independent of the eigenfunction $\psi$, with the annular bounds

$$
\boxed{
\begin{aligned}
\|\mathbf1_R\eta_j\|&\le C_hR^{\ell+7/2-j/2},\qquad 1\le j\le4,\\
\|\mathbf1_RP_f(Q-\lambda)\Phi_4\|&\le C_hR^{\ell+2},\\
\|\mathbf1_R(1-P_f)(Q-\lambda)\Phi_4\|&\le C_hR^{\ell+3/2},\\
\|\mathbf1_R(H_3-E)\Phi_4\|&\le C_hR^{\ell+2}.
\end{aligned}
}
\tag{3}
$$

Here $R<|y|<2R$, the exact slice measure is included, and $P_f$ is the covariant fast line; cutoff errors can be chosen smaller than any fixed required power. All displayed bounds hold with the finite internal, fast-oscillator, and parameter derivatives needed in the construction. In particular, the final estimate is a norm of the **whole actual Hamiltonian source**, not merely its retained component or its pairing with an eigenfunction.

For $a=\ell+5/2-\varepsilon$, $0<\varepsilon<1/2$, the filtration gives $\rho^a\psi\in L^2$. Therefore

$$
\int\left|\left\langle (H_3-E)\Phi_4(X),\psi(X)\right\rangle_{\mathscr F}\right|\,dX<\infty.
\tag{4}
$$

The coefficient formula becomes the ordinary ambient integral

$$
\boxed{
c_h(\psi)=-\frac2{2\ell+7}
\int\left\langle(H_3-E)\Phi_4(X),\psi(X)\right\rangle_{\mathscr F}\,dX.
}
\tag{5}
$$

The tail beyond radius $R$ is bounded by $C_{h,a}R^{-1/2+\varepsilon}\|\rho^a\psi\|$. This convergence no longer depends on integrating entire fast fibers first. The construction does not set the integral to zero.

## Finite symbol class

The proof uses only a finite collection of seminorms at any one step. In the unitary fast dilation and local smooth bundle frames, write $v\in\mathcal A^m$ if its internal Schwartz and fast oscillator seminorms, with the required finite derivatives, obey

$$
\left\|\langle B\rangle^M\partial_B^\gamma
\partial_r^j\nabla_\omega^\beta\mathcal D_r^{-1}v(B,r\omega,\cdot)
\right\|_{L^2_B\mathcal W_f^q}
\le C r^{m-j}.
\tag{6}
$$

The normalized fast dilation is removed before differentiating in (6); its connection is restored in the physical charge. The finitely many needed indices $M,\gamma,j,\beta,q$ can be enlarged at the beginning. No uniform assertion over all orders on one fixed tube is used. The notation $\mathcal A^m$ below abbreviates this finite hierarchy, allowing a fixed finite loss of seminorms under a differential operator.

The center dimension is nine, so

$$
v\in\mathcal A^m\quad\Longrightarrow\quad
\|\mathbf1_Rv\|\le C R^{m+9/2}.
\tag{7}
$$

The physical internal and fast cutoffs lie in $|B|\lesssim r$, $|Y|\lesssim r$. Their discarded parts, evaluated on (6), have any prescribed inverse power: the internal tail uses the arbitrarily large but finite $M$, and the fast boundary has $|t|\asymp r^{3/2}$. This observation permits all intermediate fast inversions to be performed on the full neutral fast fiber, followed by actual compact fast cutoffs. The resulting cutoff terms are retained in the error estimates.

## Compressed frozen inverse

Let $P=P_{\mathrm{cov}}$ be the uncut covariant fast projection and $P_\alpha$ the exact kernel projection of the fixed frozen charge $E_\alpha$. Put $Q_f=1-P$, reserving $Q$ for the physical charge. In unitary fast coordinates define

$$
C_f(r,B,\omega)=r^{1/2}Q_fE_\alpha(B/r,\omega)Q_f
\quad\text{on }\operatorname{Ran}Q_f.
\tag{8}
$$

The accepted [neutral fast-line lemma](../input/openai/threshold-bound-state/sections/04-fast-analysis.tex), `lem:fast-line`, gives a self-adjoint frozen charge, a uniform gap off $P_\alpha$, and its reduced inverse with finite oscillator and parameter bounds. The [covariant line comparison](covariant-fast-moment.md) gives

$$
\|P-P_\alpha\|_{L^2_f\to\mathcal W_f^q}
\le C_q\kappa(B/r),
\qquad
\kappa(B/r)\le C|B|^2/r^2.
\tag{9}
$$

This supplies an inverse of the **compressed** frozen charge in (8), even though $P$ is not its kernel projection. Indeed, for $z\perp P$, the frozen gap implies $\|E_\alpha z\|\ge c\|z\|$ on a sufficiently small tube. Moreover

$$
\|PE_\alpha z\|
=\|PE_\alpha(1-P_\alpha)z\|
\le C\kappa(B/r)\|z\|,
\tag{10}
$$

because $E_\alpha P$ is a bounded smooth rank-one operator with that bound. Subtraction gives $\|Q_fE_\alpha Q_fz\|\ge c'\|z\|$ after shrinking the fixed tube.

The compression is self-adjoint on its split frozen domain. The projection preserves that domain, its off-diagonal frozen blocks are bounded finite-rank operators, and subtracting those blocks from the self-adjoint $E_\alpha$ gives the self-adjoint block-diagonal operator. Its complementary block is the operator just estimated. Thus

$$
G_f=C_f^{-1}
\quad\text{exists},\qquad
\|G_f\|\le Cr^{-1/2}.
\tag{11}
$$

The oscillator and parameter bounds follow either by the same small smoothing perturbation of the accepted reduced inverse or by its resolvent identity on the finitely many oscillator spaces. The finite-rank changes are smoothing in all the prescribed orders. In particular,

$$
\boxed{G_f:\mathcal A^m\cap\operatorname{Ran}Q_f
\longrightarrow\mathcal A^{m-1/2}\cap\operatorname{Ran}Q_f.}
\tag{12}
$$

This is a pointwise fast inverse with no artificial annular boundary condition. It is not a resolvent of the full slow-fast Hamiltonian, and no internal spectral inverse is used.

## Actual operator order

Put $D=Q-\lambda$. The exact intrinsic charge formula has the frozen term $r^{1/2}E_\alpha$, the complete physical slow charge, and the remainder classes recorded in [weighted covariant charge defect](weighted-covariant-charge-defect.md). On the class (6), the slow internal derivative and internal quadratic multiplier preserve the center order $m$. The center derivative lowers it by one. The quadratic-fast and connection terms have coefficient $r^{-1}$, and the longitudinal slow derivative has coefficient $r^{-3/2}$. The smaller moving-slice classes improve these powers. Consequently

$$
Q_fDQ_f-C_f:\mathcal A^m\longrightarrow\mathcal A^m.
\tag{13}
$$

There is also the off-diagonal estimate

$$
PDQ_f:\mathcal A^m\longrightarrow J\mathcal A^{m-1}.
\tag{14}
$$

For the frozen term this follows from $r^{1/2}E_\alpha P=O(r^{-3/2}\mathcal C(B))$, by (9). The slow multiplication terms commute with $P$ and have no off-diagonal contribution. Slow differentiation leaves only a derivative of the smooth fast section, of order $r^{-1}$. The remaining fast bra terms have that order or a smaller one. Transferring fast derivatives to the section gives (14) in every required finite seminorm. This is the actual physical coupling, including the moving slice and density; it is not inferred from a gap alone.

For a retained Schwartz coefficient $z\in\mathcal A^m$, the full charge obeys

$$
QJz\in\mathcal A^m,
\tag{15}
$$

because the apparently larger frozen action on $Jz$ is the smaller commutator-sized term just discussed. On a general complementary section, $Q$ maps $\mathcal A^m$ into $\mathcal A^{m+1/2}$ because of its frozen term.

Finally, the actual [covariant retained cancellation](covariant-channel-diagonal-form.md) and (1) imply

$$
PD\Phi_0\in J\mathcal A^{\ell-5/2},
\qquad
Q_fD\Phi_0\in\mathcal A^{\ell-1}.
\tag{16}
$$

These bounds hold with the derivatives in (6). For the leading retained coefficient, the commuting-locus cancellation implies that its normalized coefficient and its first derivative vanish at the scalar point. Taylor's integral formula therefore writes its physical contribution as $r^{-3}$ times functions with polynomial internal bounds. Differentiation in $B$ preserves this estimate with the corresponding polynomial seminorm; center differentiation costs $r^{-1}$. The remaining retained classes start at $r^{-5/2}$ and have the same finite parameter regularity. Thus promoting the annular norm estimate to the finite symbol estimates in (16) does not assume that an arbitrary norm inequality can be differentiated.

## Four correction steps

Before the final harmless cutoffs, define recursively

$$
\eta_{n+1}=-G_fQ_fD\Phi_n,
\qquad
\Phi_{n+1}=\Phi_n+\eta_{n+1},
\qquad 0\le n\le3.
\tag{17}
$$

Every $\eta_{n+1}$ is fast-complementary. Equation (8) gives the exact cancellation

$$
Q_fD\Phi_{n+1}
=(Q_fDQ_f-C_f)\eta_{n+1}.
\tag{18}
$$

Starting with (16), equations (12)--(14) give by induction

$$
\begin{aligned}
Q_fD\Phi_n&\in\mathcal A^{\ell-1-n/2},\\
\eta_j&\in\mathcal A^{\ell-1-j/2},\\
PD\Phi_n&\in J\mathcal A^{\ell-5/2}.
\end{aligned}
\tag{19}
$$

The retained change at the first step is $PD\eta_1\in J\mathcal A^{\ell-5/2}$; every later retained change is smaller. Hence four steps give

$$
PD\Phi_4\in J\mathcal A^{\ell-5/2},
\qquad Q_fD\Phi_4\in\mathcal A^{\ell-3}.
\tag{20}
$$

Apply $Q+\lambda$. Its action on the retained term preserves the order by (15). Its action on the complementary term raises the order by at most $1/2$. Since $Q^2=H_3$ on physical smooth fields,

$$
\boxed{(H_3-E)\Phi_4=(Q+\lambda)D\Phi_4
\in\mathcal A^{\ell-5/2}.}
\tag{21}
$$

Equations (7), (19), and (20)--(21) prove (3).

To obtain actual globally defined physical sections, multiply the construction by the fixed inner/internal tube cutoffs and a compact fast cutoff, reconstruct with the exact positive slice density, and extend by zero through collars where the cutoffs vanish. If desired, subtract the small cut fast-line component from each correction to make it exactly complementary to the cut projection. The difference between these fields and (17), including their two required physical derivatives, has any prescribed finite decay by (6)--(7). Choosing those finite orders first preserves every power in (19)--(21). In particular (21) is a bound on the actual differential source of the final cut field, with its cutoff derivatives included.

## Absolute Green pairing

The leading correction has order $\ell-3/2$, so

$$
\|\mathbf1_R(\Phi_4-\Phi_0)\|\le C_hR^{\ell+3}.
\tag{22}
$$

For the legitimate compact cutoff test, the first-order Green identity gives

$$
\langle\chi_R(Q-\lambda)(\Phi_4-\Phi_0),\psi\rangle
=-\langle[Q,\chi_R](\Phi_4-\Phi_0),\psi\rangle.
\tag{23}
$$

The right side is $O(R^{\ell+2-a})=O(R^{-1/2+\varepsilon})$ and tends to zero. Thus the first-order coefficient functional of [threshold Green source](threshold-green-source.md) is unchanged. Applying the same compact-domain factorization to $\Phi_4$, now with the stronger source estimates (20), gives its Hamiltonian coefficient formula.

For absolute convergence, (21) and Cauchy--Schwarz on an actual ambient annulus give

$$
\int_{\Omega_R}
\left|\langle(H_3-E)\Phi_4,\psi\rangle_{\mathscr F}\right|\,dX
\le C_hR^{\ell+2-a}\|\mathbf1_{\Omega_R}\rho^a\psi\|.
\tag{24}
$$

The source is supported in a fixed tube with $\rho\asymp r$. Summing dyadic annuli proves (4), (5), and the stated tail estimate. This argument makes no retained/complementary cancellation inside the absolute value.

## Dynamical content and remaining equation

The source improvement is an actual fast-interaction construction. The uncorrected charge source has a complementary part of order $r^{\ell-1}$, and application of another charge would produce an apparent Hamiltonian source of order $r^{\ell-1/2}$. The frozen reduced inverse removes these successive terms, while the covariant retained cancellation keeps the retained source at order $r^{\ell-5/2}$. In this comparison family, the large virtual fast terms therefore do not force an inverse-square modification of the leading polynomial threshold behavior. The separate [local Schur comparison](threshold-local-schur-comparison.md) gives a two-sided form version of this cancellation for supported slow inputs.

Further iterations of (17) only improve the complementary source. They do not remove the retained term in (20). To continue toward an exact exterior solution one must solve a slow threshold equation for that retained term and then control the resulting global correction. At the first possible scalar step, a source of order $r^{\ell-5/2}$ suggests a correction of order $r^{\ell-1/2}$. For harmonic degree $j$, its indicial denominator is

$$
j(j+7)-(\ell-1/2)(\ell+13/2)
=(j-\ell+1/2)(j+\ell+13/2),
\tag{25}
$$

which is nonzero for every integer $j\ge0$. Thus the first free threshold radial inversion has no logarithmic resonance. At later integer exponents, resonances can occur and must be retained rather than silently discarded.

This observation alone is not a construction of the physical slow inverse. The complete source after a fixed-charge correction need not preserve the original ordinary internal high-type projection. One cannot therefore apply a compact-resolvent inverse on $\mu_2>2$ without establishing the support of the corrected source. Nor can one invoke the full SU(2) inverse at its positive embedded eigenvalue. Restoring ordinary covariance at the Hamiltonian level and controlling the retained inverse, including lower open channels, remain separate tasks. No compact source, global homogeneous comparison section, injectivity statement, or sign of the Green functional follows from the finite dressing proved here.
