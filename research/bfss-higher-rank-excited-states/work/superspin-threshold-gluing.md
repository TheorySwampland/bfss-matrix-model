# Superspin threshold gluing

Date: 2026-10-12. Status: a new complete deduction from the established ordinary near-rectangle local estimates and the finite Clifford averaging identity, pending independent review. The deduction first excludes actual eigenvectors and then uses the established essential threshold to obtain the full spectral statement. It does not assume that a local fast projection or a spatial cutoff preserves exact superspin.

## Result

Fix $D<\infty$, let $\kappa$ be a dominant Spin(9) weight satisfying $|\kappa_i-k|\le D$, and prescribe either color-conjugation sign $\chi$. Let $H^{W,+}_{\kappa,\chi}$ be the actual positive-energy SU(3) superspin restriction and let $\tau=\tau^W_{\kappa,\chi}$ be its own exact $2+1$ threshold. For all sufficiently large $k$, uniformly in this family and on either weight lattice,

$$
\boxed{
\inf\sigma(H^{W,+}_{\kappa,\chi})=\tau,
\qquad
\sigma(H^{W,+}_{\kappa,\chi})\cap(-\infty,\tau)=\varnothing,
\qquad
\ker(H^{W,+}_{\kappa,\chi}-\tau)=\{0\}.
}
\tag{1}
$$

The exact superspin essential spectrum remains $[\tau,\infty)$. The argument makes no assertion about eigenvalues above $\tau$ or about sectors outside a fixed bounded displacement from a rectangle. In particular it does not decide the original all-rank assertion.

The local analytical inputs are those already proved in [ordinary near-rectangular exclusion](near-rectangular-exclusion.md), [covariant diagonal comparison](covariant-channel-diagonal-form.md), and the [restricted-input charge Schur identity](supersymmetric-schur-identity.md#restricted-input-and-unrestricted-output). The label transfer is the new [uniform Clifford transfer](uniform-clifford-transfer.md). The new gluing ingredient is that the exact-label loss costs only the difference between two actual thresholds, multiplied by the square of the normalized-charge defect.

## Threshold bookkeeping

Let $F=44\oplus84\oplus128$ be the active 256-dimensional Clifford module, and let $\mathcal B_\kappa$ be the finite set of ordinary constituents of $F\otimes V_\kappa$. Every constituent is within distance two in each orthogonal coordinate of $\kappa$. Put

$$
\underline\tau=\min_{\lambda\in\mathcal B_\kappa}\tau^J_{\lambda,\chi},
\qquad
B=\max_{\lambda\in\mathcal B_\kappa}\tau^J_{\lambda,\chi},
\qquad
\Delta=\tau-\underline\tau.
\tag{2}
$$

The [exact ordinary/superspin relation](ordinary-superspin-threshold-relation.md), [near-rectangle threshold remainder](near-rectangular-threshold.md), and ordinary exclusion give

$$
\underline\tau\le B\le\tau,
\qquad
\tau,\underline\tau,B=C_*k^{4/3}+O_D(k^{1/3}),
\qquad
0\le\Delta\le C_Dk^{1/3},
\tag{3}
$$

and there is no exact-superspin eigenvector at an energy $E\le B$. Thus an eigenvector not already excluded would satisfy

$$
H\psi=E\psi,
\qquad
B<E\le\tau,
\qquad
E\asymp k^{4/3},
\qquad
\delta:=\Delta/E=O_D(k^{-1}).
\tag{4}
$$

All subsequent reasoning is a contradiction under (4). A zero value of $\Delta$ needs no new argument, since then $B=\tau$.

## Finite charge orbit

On the full $E$ eigenspace set $c_\alpha=Q_\alpha/\sqrt E$. These are the normalized Clifford generators. For a Clifford word $c_I$, define $\zeta_I=c_I\psi$. Every $\zeta_I$ has energy $E$, the same exact superspin and conjugation sign, and ordinary support in $\mathcal B_\kappa$.

Use the redundant, normalized finite orbit average

$$
\mathbb E_I a_I=2^{-16}\sum_{I\subset\{1,\ldots,16\}}a_I.
\tag{5}
$$

No choice of a basis of the orbit, inverse Gram matrix, rotation orbit, or dimension-dependent norm equivalence is used. Every $c_I$ is unitary, so $\mathbb E_I\|\zeta_I\|^2=\|\psi\|^2$.

For an ordinary-rotation and conjugation covariant localized extraction $L_R$, write

$$
f_{R,I}=L_R\zeta_I,
\qquad
F_{\alpha,R}=S_\alpha L_R-L_RQ_\alpha,
\tag{6}
$$

where $S_\alpha^2=K=H_2+T_y$ are the exact channel charges. The channel has no $L^2$ zero mode because its center kinetic energy is free. Its normalized charges $s_\alpha=S_\alpha K^{-1/2}$ therefore form a Clifford representation on the entire channel Hilbert space.

The finite Clifford conditional average is

$$
\mathcal A(L_R)=2^{-16}\sum_I s_I L_R c_I^*.
\tag{7}
$$

It exactly intertwines the Clifford action. Covariance of Clifford conjugation under ordinary rotations makes it an ordinary intertwiner as well. It consequently intertwines superspin and conjugation. If $\Pi$ is the exact target $(\kappa,\chi)$ projector, then $\Pi\mathcal A(L_R)\zeta_I=\mathcal A(L_R)\zeta_I$.

The normalized-charge Sylvester identity and the finite Clifford Poincare inequality, proved in [uniform Clifford transfer](uniform-clifford-transfer.md), give

$$
\boxed{
\mathbb E_I\|(1-\Pi)f_{R,I}\|^2
\le\mathbb E_I\|(L_R-\mathcal A(L_R))\zeta_I\|^2
\le\frac1E\sum_{\alpha=1}^{16}
\mathbb E_I\|F_{\alpha,R}\zeta_I\|^2.
}
\tag{8}
$$

For completeness, on operator-valued orbit vectors the maps $T_\alpha X=s_\alpha Xc_\alpha$ are commuting orthogonal involutions for the seminorm in (5), and $\mathcal A=\prod_\alpha(1+T_\alpha)/2$. Thus

$$
\|X-\mathcal A X\|_{\rm orb}^2
\le\frac14\sum_\alpha\|(T_\alpha-1)X\|_{\rm orb}^2.
$$

Writing $Y_\alpha=s_\alpha L_R-L_Rc_\alpha$, the Sylvester formula gives $\|Y_\alpha\|_{\rm orb}\le2E^{-1/2}\|F_{\alpha,R}\|_{\rm orb}$, proving (8). The average commutes with ordinary covariance because it is the orthogonal projection onto Clifford intertwiners, equivalently the trace-preserving conditional average over the full finite Clifford matrix algebra. The constants are independent of $\kappa$.

## Internal threshold and local angular barrier

The internal Hamiltonian $H_2$ strongly commutes with every channel charge $S_\alpha$ and with ordinary rotations. It therefore commutes with the normalized charges, the superspin action, and $\Pi$. This uses the exact internal/free-center charge algebra; it is not a locality claim for $\Pi$.

On the original slow ordinary support $\mathcal B_\kappa$, the exact ordinary channel threshold gives $H_2\ge\underline\tau$. On the exact target superspin/sign sector, one also has $H_2\ge\tau$. This second statement uses the admissible internal support in the [exact superspin channel decomposition](superspin-exterior-threshold.md), not merely the inequality $K\ge\tau$. Its Clifford recoupling is fiberwise in internal energy and center momentum and commutes with $H_2$. The resulting exact sector has internal ordinary support precisely in the allowed set $\mathcal S_{\kappa,\chi}$ from [the threshold relation](ordinary-superspin-threshold-relation.md#missing-actual-energy-condition); every such internal type obeys $H_2|_\mu\ge e_2(\mu)\ge\tau$. Therefore the inequality is for $H_2$ itself before adding center kinetic energy. Since $\Pi$ also preserves ordinary support, with $e=(1-\Pi)f$ one obtains the exact orthogonal-form inequality

$$
\langle f,H_2f\rangle
\ge\tau\|f\|^2-\Delta\|e\|^2.
\tag{9}
$$

The covariant, unprojected coefficient $f$ remains supported in its original slow-center annulus $r\asymp R$ and ordinary support $\mathcal B_\kappa$. The ordinary angular bound therefore gives

$$
\langle f,T_yf\rangle\ge b_Dk^2R^{-2}\|f\|^2.
\tag{10}
$$

Equations (9) and (10) are applied separately. No spatial support statement is made about $\Pi f$ or $e$. Combining them and averaging (8), with

$$
t_R=\mathbb E_Iq_s[f_{R,I}],
\qquad
n_R=\mathbb E_I\|f_{R,I}\|^2,
\qquad
b_R=b_Dk^2R^{-2},
$$

gives

$$
t_R-En_R
\ge b_Rn_R-\delta\sum_\alpha\mathbb E_I\|F_{\alpha,R}\zeta_I\|^2.
\tag{11}
$$

This is where the exact threshold enters. The loss coefficient is $\Delta/E$, rather than $\tau/E$, and no linear term involving $\sqrt E$ is present.

## Actual complement and charge defect

Use the intrinsic product tubes, enlarged compatible slow-center Dirichlet annuli, and compactly cut covariant embedding $J_R$ of the ordinary theorem. Write $P_R=J_RJ_R^*$ and let $\eta_R$ be the invariant spatial localization multiplier. Thus

$$
u_{R,I}=\eta_R\zeta_I=J_Rf_{R,I}+g_{R,I},
\qquad
P_Rg_{R,I}=0,
\qquad
L_R=J_R^*\eta_R.
\tag{12}
$$

All these vectors retain the original ordinary support $\mathcal B_\kappa$ and sign. The ordinary complementary gap, summed over this ordinary reducing support, gives

$$
L_0\ge\underline\tau+c_0R.
$$

Choose $R\ge a k^{3/5}$, where $a>0$ is any fixed lower comparability constant. Its established scale conditions hold, and $\Delta=o(R)$. Thus, after decreasing a fixed constant,

$$
L_0-E\ge cR,
\qquad
h=1+\frac E{cR}.
\tag{13}
$$

Fix one physical charge for the exact restricted-input Schur identity; its output is unrestricted. Let $g_*(f)$ be its complementary minimizing vector and put

$$
z_{R,I}=g_{R,I}-g_*(f_{R,I}),
\qquad
M_R=\mathbb E_I\|(L_0-E)^{1/2}z_{R,I}\|^2,
\qquad
D_R=\mathbb E_I\bigl(q_H[u_{R,I}]-E\|u_{R,I}\|^2\bigr).
$$

The established Schur estimate and exact square completion imply

$$
D_R\ge(1-a_R)t_R-En_R-c_R^0n_R+M_R,
\qquad
a_R=C_0hR^{-3},
\qquad
c_R^0=C_0hR^{-2}.
\tag{14}
$$

Increase $C_0\ge1$ once if necessary. The same actual charge bounds give

$$
\begin{aligned}
\mathbb E_I\|g_*(f_{R,I})\|^2
&\le Ch(R^{-4}t_R+R^{-3}n_R),\\
\mathbb E_I\ell_0[g_*(f_{R,I})]
&\le Ch^2(R^{-3}t_R+R^{-2}n_R).
\end{aligned}
\tag{15}
$$

The second estimate follows directly from the exact minimizer $g_*=-R_E^{1/2}(T_EAf+V_EBf)$: $\ell_0[R_E^{1/2}v]\le h\|v\|^2$, while $\|T_EAf+V_EBf\|^2\le Ch(R^{-3}q_s[f]+R^{-2}\|f\|^2)$. It needs no additional slow graph estimate.

The charge defect in (6) decomposes exactly into retained, complementary, and localization terms:

$$
F_{\alpha,R}\zeta_I
=(S_\alpha-J_R^*Q_\alpha J_R)f_{R,I}
-J_R^*Q_\alpha g_{R,I}+j_{\alpha,R,I},
\qquad
j_{\alpha,R,I}=J_R^*[Q_\alpha,\eta_R]\zeta_I.
\tag{16}
$$

The retained estimate and the raw complementary estimate already used in the ordinary Schur proof imply, uniformly in $\alpha$,

$$
\|F_{\alpha,R}\zeta_I\|^2
\le C\left[
R^{-6}q_s[f_{R,I}]+R^{-5}\|f_{R,I}\|^2
+R^{-3}\ell_0[g_{R,I}]+R^{-2}\|g_{R,I}\|^2
+\|j_{\alpha,R,I}\|^2
\right].
\tag{17}
$$

Every charge has the same physical Hamiltonian form, so the complementary form $\ell_0$ in (17) is the one used in (13)--(15). The domain statements of the accepted projection construction and Schur identity apply before any superspin projection.

Using $g=z+g_*$, (13), and (15), one has

$$
\begin{aligned}
\mathbb E_I\|g_{R,I}\|^2
&\le C[R^{-1}M_R+hR^{-4}t_R+hR^{-3}n_R],\\
\mathbb E_I\ell_0[g_{R,I}]
&\le C[hM_R+h^2R^{-3}t_R+h^2R^{-2}n_R].
\end{aligned}
\tag{18}
$$

Here $\ell_0[z]\le h\|(L_0-E)^{1/2}z\|^2$. Therefore, defining $J_R^{\rm loc}=\sum_\alpha\mathbb E_I\|j_{\alpha,R,I}\|^2$, equations (17)--(18) give

$$
\boxed{
\delta\sum_\alpha\mathbb E_I\|F_{\alpha,R}\zeta_I\|^2
\le\beta_Rt_R+c_R^1n_R+d_RM_R+C\delta J_R^{\rm loc},
}
\tag{19}
$$

where constants can be chosen so that

$$
\beta_R=C\delta h^2R^{-6},
\qquad
c_R^1=C\delta h^2R^{-5},
\qquad
d_R=C\delta hR^{-3}.
\tag{20}
$$

The reduction to the complementary minimizing vector is necessary: a defect estimate on the unrestricted $g$ alone would leave an uncontrolled complementary energy.

## Uniform absorption

Set $\varepsilon_R=a_R+\beta_R$ and $\theta_R=1-2\varepsilon_R$. At $R\ge a k^{3/5}$, uniformly on all larger annuli,

$$
\varepsilon_R,d_R=o(1),
\qquad
\frac{\varepsilon_RE+c_R^0+c_R^1}{b_R}=o(1).
\tag{21}
$$

For example, the largest ratio from $a_RE$ is bounded by

$$
\frac{a_RE}{b_R}
\le C\left(\frac{E}{k^2R}+\frac{E^2}{k^2R^2}\right)
=O_D(k^{-8/15})
$$

at the joining scale, and decreases for larger $R$. The new transfer ratios are bounded by

$$
\frac{\beta_RE}{b_R}
\le C\frac{\Delta h^2}{k^2R^4},
\qquad
\frac{c_R^1}{b_R}
\le C\frac{\delta h^2}{k^2R^3},
$$

which are smaller. Also $a_R=O_D(k^{-16/15})$ at that scale. These are upper bounds uniform in the whole allowed energy interval (4).

Let $A_R=t_R-En_R$. Combining (11) with (19) gives

$$
A_R\ge b_Rn_R-\beta_Rt_R-c_R^1n_R-d_RM_R-C\delta J_R^{\rm loc}.
\tag{22}
$$

The term $-\beta_Rt_R$ cannot be bounded using a lower bound for $t_R$. Instead retain a small positive fraction of $t_R$ in (14):

$$
D_R\ge\theta_RA_R+(1-a_R-\theta_R)t_R
-(1-\theta_R)En_R-c_R^0n_R+M_R.
$$

Substitute (22). Its resulting $t_R$ coefficient is

$$
1-a_R-\theta_R-\theta_R\beta_R
=\varepsilon_R+2\varepsilon_R\beta_R\ge\varepsilon_R.
$$

Its $n_R$ coefficient is $\theta_Rb_R-\theta_Rc_R^1-2\varepsilon_RE-c_R^0$, and its $M_R$ coefficient is $1-\theta_Rd_R$. By (21), for all sufficiently large $k$ this proves

$$
\boxed{
\widetilde D_R:=D_R+C\delta J_R^{\rm loc}
\ge\varepsilon_Rt_R+c_1b_Rn_R+c_1M_R.
}
\tag{23}
$$

This controls arbitrarily high slow energy without a spectral cutoff. It is also enough to recover the norm of the full localized physical vector. Let

$$
\omega_k(R)=\min\{R,b_R\}.
$$

Since $\varepsilon_R\ge a_R\ge hR^{-3}$ after an immaterial fixed rescaling, (18) and (23) give

$$
\begin{aligned}
\omega_k(R)\mathbb E_I\|g_{R,I}\|^2
&\le C\left[\frac{\omega_k(R)}R M_R
+\frac{\omega_k(R)}R hR^{-3}t_R
+\omega_k(R)hR^{-3}n_R\right]\\
&\le C\widetilde D_R.
\end{aligned}
$$

In the last term use $\omega_k(R)\le b_R$ and $hR^{-3}=o(1)$. Also $\omega_k(R)n_R\le b_Rn_R\le C\widetilde D_R$. Orthogonality in (12) therefore proves the actual averaged local norm inequality

$$
\boxed{
D_R\ge c_2\omega_k(R)\mathbb E_I\|u_{R,I}\|^2
-C\delta J_R^{\rm loc},
\qquad R\ge a k^{3/5}.
}
\tag{24}
$$

Equation (24) concerns an eigencharge orbit. It is not claimed as an arbitrary-vector local form inequality in the nonlocal exact superspin sector.

## Global contradiction

Take the same invariant squared partition as in ordinary near-rectangular gluing, with joining radius $R_k=k^{3/5}$. Every partition multiplier preserves the ordinary support $\mathcal B_\kappa$ and conjugation sign. Apply it separately to every $\zeta_I$ and average.

On the core, the angular matching bound and the upper threshold remainder imply

$$
q_H[v]-E\|v\|^2\ge c_Dk^{2/3}\|v\|^2
$$

for the core cutoff, since its support lies inside $c_Dk^{2/3}$ for large $k$. On regular three-singleton annuli, the existing ordinary number bound gives an excess at least $c_DkR$. On noncommuting annuli it gives an excess at least $c_DR^4$. The difference between an ordinary constituent threshold and $E\le\tau$ is only $O_D(k^{1/3})$ and is absorbed in each of these estimates.

The $2+1$ terms satisfy (24). The local source in (16) is a genuine commutator of a first-order physical charge with a scalar cutoff. Since extraction is contractive,

$$
J_R^{\rm loc}\le C\mathbb E_I
\int |\nabla\eta_R|^2|\zeta_I|^2.
\tag{25}
$$

Thus the additional error in (24) is at most $C\delta$ times the usual local IMS density. It contains no nonlocal target-position weight. The finite-chart formulation can be summed in its covariant direct sum before (8); no noncovariant chart is projected to superspin separately.

The IMS identity for each exact eigenvector gives

$$
\sum_a\mathbb E_I\left(q_H[\eta_a\zeta_I]
-E\|\eta_a\zeta_I\|^2\right)
=\frac12\mathbb E_I\int\sum_a|\nabla\eta_a|^2|\zeta_I|^2.
\tag{26}
$$

All exterior cutoff costs are bounded by a fixed constant times $R^{-2}$, with bounded overlap, and the core transition cost is $O(R_k^{-2})$. But

$$
\frac{\omega_k(R)}{R^{-2}}
\asymp_D\min\{R^3,k^2\}\longrightarrow\infty
$$

uniformly for $R\ge aR_k$. Consequently the positive local margins absorb both the right side of (26) and the additional term from (24)--(25). The remaining inequality is the integral of a strictly positive physical weight against $\mathbb E_I|\zeta_I|^2$, bounded above by zero. Since $\psi\ne0$ and the orbit consists of unitary images, this is impossible.

The localization and square-completion steps first hold on the accepted local charge form domains. An actual eigenvector lies in the global charge domain; bounded-gradient localizations remain there. The retained forms are finite by (14), and (17) gives finite charge defects. A finite truncation of the bounded-overlap partition followed by form closure proves (26) and its limiting inequality. No prior first spatial moment, Schwartz estimate, threshold regularity theorem, or compact spatial support of a normalized-charge projection is needed.

This excludes every eigenvector satisfying (4), including $E=\tau$. The earlier ordinary transfer already excludes $E\le B$. The established exact superspin essential spectrum is $[\tau,\infty)$, and the positive restriction has lower bound $B>0$ from that transfer. Every spectral point below $\tau$ would therefore be a discrete eigenvalue. Its exclusion proves the absence of all subthreshold spectrum, and the essential threshold itself gives the equality of the bottom in (1).

## Scope

The argument closes the previously unresolved $O_D(k^{1/3})$ strip between the largest constituent ordinary threshold and the exact superspin threshold. It does not identify those thresholds with each other. Their possible difference is retained throughout as $\Delta$, and it is paid by a quadratic normalized-charge defect.

The spatial fast projection and localization remain ordinary covariant objects. Exact superspin is recovered only through the finite Clifford average on a complete eigencharge orbit. The internal threshold is then applied after an orthogonal exact-label projection, while the centrifugal barrier is applied before that projection. These distinct uses are what avoid both a false superspin commutation assertion and a false postprojection radius-support assertion.
