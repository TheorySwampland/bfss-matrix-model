# Zero-kernel pole in evanescent boundary matching

The subsequent [visible pole observation](binary-visible-pole-observation.md) bounds the amplitude-visible pole contribution by $O(R^{-1})$, leaving only the invisible-zero poles capable of cancelling the leading $\sqrt R$ interior cost. The same separation holds for an explicitly constructed ungated analytic boundary datum; the invisible-pole cancellation remains unresolved.

## Result

The positive interior boundary cost of the rank-two evanescent datum can be cancelled only by the Dirichlet eigenmodes converging to the actual global zero kernel. The complete complementary spectrum contributes a lower-order amount. This follows from an actual inward Hamiltonian collar construction whose open-channel component is retained explicitly.

Let $f_R$ be the boundary datum in [exact physical boundary matching](binary-exact-boundary-matching.md), normalized to have unit $L^2(\Sigma_R)$ norm, where $\Sigma_R=\{|X|=R\}$. Keep

$$
\lambda=2\sqrt2,\qquad
k=\sqrt{2\lambda},\qquad
\mathcal Z=\ker H_2,\qquad m=\dim\mathcal Z .
\tag{1}
$$

There is a smooth physical interior lift $E_R$ with trace $f_R$ such that, for the original Hamiltonian and charge form,

$$
\boxed{
q[E_R]=(k+o(1))\sqrt R,\qquad
\|E_R\|^2=O(R^{-1/2}),\qquad
\|g_R\|^2=O(R^{-3}),
\quad g_R:=H_2E_R.
}
\tag{2}
$$

The lift is supported in an interior collar of fixed physical width. Its first bounded open-fast component, before the inner cutoff, is

$$
\boxed{
R^{-3/2}\frac{3}{4\sqrt\lambda}\,\chi_e\otimes y_e .
}
\tag{3}
$$

Here $\chi_e$ and $y_e$ have the normalization of [the first common-charge transport](binary-evanescent-common-charge.md). Formula (3) is an inward collar component, not an algebraic exterior amplitude.

Let $H_R^D$ be the complete physical Dirichlet Hamiltonian on $\{|X|<R\}$, and let $P_R$ project onto its first $m$ eigenmodes. For all sufficiently large $R$, these are exactly the modes below a fixed sufficiently small multiple of $R^{-2}$. The exact interior boundary form is

$$
\boxed{
\mathcal B_{\mathrm{int},R}[f_R]
=\mathcal C_R
-\langle P_Rg_R,(H_R^D)^{-1}P_Rg_R\rangle,
\qquad
\mathcal C_R=(k+o(1))\sqrt R,
}
\tag{4}
$$

where $\mathcal C_R$ is defined exactly in (28). The entire complementary resolvent subtraction is $O(R^{-1})$. The rank-$m$ pole is therefore the only term capable of cancelling the order-$\sqrt R$ cost. It represents the whole true zero kernel, with no uniqueness assumption.

The intrinsic normal-derivative residues of these same Dirichlet eigenmodes determine the pole to error $O(R^{-4})$, smaller than the $R^{-5/2}$ matching scale. The pole cancellation itself remains unproved. The literal normal-gated datum also has strictly positive interior and exterior common-charge defects at each finite radius, by the Cauchy uniqueness argument below. Neither statement excludes an exact evanescent solution with the noncompact boundary tails required by ellipticity.

## Accepted physical input

Use the complete charge column $\mathscr D=(Q_\alpha/4)_{\alpha=1}^{16}$ and $q[u]=\|\mathscr D u\|^2$. The preceding [boundary construction](binary-exact-boundary-matching.md) proves the exact Poisson maps, their physical domains, and

$$
\begin{aligned}
\mathcal M_R[f]
&=\mathcal B_{\mathrm{int},R}[f]
+\mathcal B_{\mathrm{ext},R}[f],\\
\mathcal M_R[f]
&\ge c_nR^{-5/2}
\operatorname{dist}\!
\left(f,\operatorname{tr}_{\Sigma_R}\ker H_n\right)^2,\\
\mathcal B_{\mathrm{ext},R}[f_R]
&\le C_MR^{-M}\qquad(M<\infty).
\end{aligned}
\tag{5}
$$

The last line follows from the completed evanescent section after a fixed invariant normal cutoff. Every statement about $f_R$ below uses this actual normalized datum.

At fixed rank, the [improved physical threshold estimate](binary-improved-threshold-inverse.md) supplies a constant $a_n>0$ and whole-kernel moments

$$
\begin{aligned}
q[v]&\ge a_n\|\langle r\rangle^{-1}(1-P_0)v\|^2,
\qquad P_0=\mathbf1_{\{0\}}(H_n),\\
\|\mathbf1_{\{r>L\}}P_0\|
&\le C_{n,p}L^{-p/2},
\qquad 0<p<7 .
\end{aligned}
\tag{6}
$$

Only this accepted moment range is used here. The exterior estimate also gives $\dim\ker H_n<\infty$. No additional assertion about its dimension, angular type or amplitude is assumed.

## Inward leading cost

Start in the canonical center coordinate $s=|C|$ and its actual density and fast-scaling representation. Put

$$
t=\sqrt R(R-s),\qquad
\varepsilon=R^{-3/2},\qquad
L_0=-\frac12\partial_t^2+\widehat H_{\mathrm f}.
\tag{7}
$$

The common leading exterior vector $v_0(e)$ satisfies $\widehat H_{\mathrm f}v_0=\lambda v_0$ and $(\widehat E_\alpha+ikc_\alpha)v_0=0$. An inward-decaying profile has the opposite radial derivative:

$$
Q_\alpha(e^{-kt}v_0)
=\sqrt R\,e^{-kt}
(\widehat E_\alpha-ikc_\alpha)v_0+\text{lower terms}
=-2ik\sqrt R\,e^{-kt}c_\alpha v_0+\text{lower terms}.
\tag{8}
$$

Since $c_\alpha^2=1/2$, the leading charge density is $2k^2R e^{-2kt}$. Its physical inward integral is

$$
\int_0^\infty 2k^2R e^{-2k\sqrt R\,d}\,dd
=k\sqrt R,\qquad d=R-s.
\tag{9}
$$

At the same time, $L_0(e^{-kt}v_0)=0$. The leading Hamiltonian source therefore vanishes even though the complete charge cost in (9) is positive. This distinction is essential for the interior Poisson problem.

## Half-line source correction

Use the existing first complete coefficient $v_1$, without computing a new common-charge recursion. The actual Hamiltonian applied to $e^{-kt}(v_0+\varepsilon v_1)$ has the form

$$
H_2\bigl[e^{-kt}(v_0+\varepsilon v_1)\bigr]
=R^{-1/2}F(t,e,x)+O(R^{-2}).
\tag{10}
$$

The remainder is controlled in fixed oscillator and angular graph norms on exponentially decaying $t$ profiles. The finite oscillator section $F$ is a polynomial in $t$ times $e^{-kt}$. It includes the radial measure, fast dilation, moving frequency, quadratic-fast coupling, density and reconstructed physical coordinate terms. Equation (10) follows from the actual analytic coefficient class already used in [formal completion](binary-evanescent-formal-completion.md); it is not a replacement of the Hamiltonian by its fast restriction.

Solve

$$
L_0w=-F,\qquad w(0)=0,
\qquad w(t)\ \text{bounded as }t\to\infty.
\tag{11}
$$

For a positive fast eigenvalue $\mu$, the Dirichlet Green kernel is

$$
G_\mu(t,u)
=\frac{
e^{-\sqrt{2\mu}|t-u|}
-e^{-\sqrt{2\mu}(t+u)}
}{\sqrt{2\mu}},
\qquad
w_\mu(t)=-\int_0^\infty G_\mu(t,u)F_\mu(u)\,du .
\tag{12}
$$

These components decay exponentially, with an allowed polynomial factor at a resonance. On the open fast level the bounded zero-boundary inverse instead gives

$$
\boxed{
w_0(t)=-2\int_0^\infty\min(t,u)F_0(u)\,du,
\qquad
w_0(\infty)=-2\int_0^\infty uF_0(u)\,du .
}
\tag{13}
$$

The nonzero constant in (13) must remain in the lift. Deleting it changes the prescribed boundary datum or reintroduces the leading source.

For the actual first transport, set

$$
A_0=P_{\mathrm f0}\mathcal Av_0
=\frac{\sqrt2}{16}\chi_e\otimes y_e .
\tag{14}
$$

The accepted identities are $P_{\mathrm f0}Y_1v_0=-8kA_0$ and $P_{\mathrm f0}v_1=-7kA_0/\lambda$. Reversing the radial derivative changes the dilation contribution from $+k\mathcal A$ to $-k\mathcal A$. All scalar radial terms and the moving-frequency multiple of $v_0$ have zero open projection. Consequently

$$
\begin{aligned}
F_0(t)
&=e^{-kt}P_{\mathrm f0}
\left[-\lambda v_1+(-k\mathcal A+Y_1)v_0\right]
=-2k e^{-kt}A_0,\\
w_0(t)&=\frac4k(1-e^{-kt})A_0,
\qquad w_0(\infty)=\frac4kA_0 .
\end{aligned}
\tag{15}
$$

This calculation retains the radial fast-scaling column responsible for the coefficient seven in the original evanescent branch.

## Ambient sphere correction

The physical matching boundary is $r=|X|=R$, rather than $s=R$. In the rank-two orthogonal coordinate, $r^2=s^2+|z|^2$ and $x=\sqrt{\sqrt2R}\,z$ at the reference radius. Thus the actual boundary lies at

$$
t_b(x)
=a\varepsilon |x|^2+O(\varepsilon^3|x|^4),
\qquad a=\frac1{2\sqrt2}.
\tag{16}
$$

Restrict the center-coordinate construction to this curved domain; no new differential operator is silently substituted. At $t=t_b$, the exterior decaying phase contributes $+ka\varepsilon|x|^2v_0$ to its boundary jet. The inward profile contributes $-ka\varepsilon|x|^2v_0$. Since $w(0)=0$, its correction changes the trace only at order $\varepsilon^2$ there. The first discrepancy is repaired by adding the bounded homogeneous half-line continuation of

$$
\delta v_1=2ka|x|^2v_0,\qquad
h_\delta(t)=e^{-t\sqrt{2\widehat H_{\mathrm f}}}\delta v_1 .
\tag{17}
$$

The zero fast eigenspace is included in the spectral exponential, so its component is constant. At the only bosonic level that can project onto the fast ground, $P_{\mathrm f0}|x|^2v_0=2A_0$. Hence

$$
\boxed{
w_0(\infty)+P_{\mathrm f0}\delta v_1
=\left(\frac4k+4ka\right)A_0
=\frac{12}{k}A_0
=\frac3{4\sqrt\lambda}\chi_e\otimes y_e .
}
\tag{18}
$$

The coarea, radial density, orbit density and fast-scale ratios differ from their reference values by $O(\varepsilon^2|x|^2)$, so they introduce no additional order-$\varepsilon$ term in (18). Unit boundary normalization can add a scalar multiple of $v_0$ at this order; its open projection is zero.

The actual boundary profile has a remainder $O(\varepsilon^2)$ in every fixed oscillator and angular seminorm. Lift its remaining trace mismatch exactly by a cheap ambient normal collar extension with scale $R^{-1/2}$. Its squared Hamiltonian residual is $O(R^{-9/2})$. The original fixed normal gate introduces only smaller-than-polynomial errors in these estimates. This completes the exact trace condition, rather than prescribing only a finite boundary jet.

## Actual collar estimate

Multiply the corrected profile by a fixed smooth inward cutoff $\zeta(d)$, equal to one near $d=0$ and zero for $d\ge1$. This yields the actual physical $E_R$ with trace $f_R$. The positive fast part and the difference $w_0(t)-w_0(\infty)$ are exponentially decaying in $t$. Their remaining Hamiltonian source is $O(R^{-2})$ on a layer of width $R^{-1/2}$, hence has squared norm $O(R^{-9/2})$.

The constant open part has size $\varepsilon$ across the width-one collar. Its cutoff and the full physical coefficient variation contribute squared source norm $O(\varepsilon^2)=O(R^{-3})$. All angular, density, gauge and normal terms remain in $g_R=H_2E_R$. The exact product rule and (8)–(9) then give (2).

The source order has a concrete origin. On the fixed inner cutoff transition, every positive fast part is exponentially small, while the moving fast-ground projection of the remaining source is

$$
P_{\mathrm f0}g_R
=-\frac12 R^{-3/2}\zeta''(d)
\frac3{4\sqrt\lambda}\chi_e\otimes y_e
+o(R^{-3/2})
\quad\text{in the fixed-width }L^2\text{ norm}.
\tag{19}
$$

The mixed Yukawa term at this order is normal to the fast ground; radial measure, fast connection and angular terms are lower order on this transition. Therefore this particular fixed-width construction also has $\|g_R\|^2\ge c_\zeta R^{-3}$ for large $R$. A further continuation of the open component could change that source cost. The estimate here keeps its actual contribution.

## Dirichlet cluster of the whole zero kernel

The following spectral fact holds at every fixed rank $n$, independently of the evanescent construction. Let $m_n=\dim\ker H_n$, and order the positive eigenvalues of the physical ball Dirichlet operator as $\lambda_j(R)$. Its strict positivity and compact resolvent were established in the preceding boundary note.

For a zero-Dirichlet vector extended by zero to the global space and orthogonal to $\ker H_n$, (6) implies

$$
q[v]\ge\frac{a_n}{1+R^2}\|v\|^2.
\tag{20}
$$

Every subspace of dimension $m_n+1$ contains such a vector. Min–max consequently gives

$$
\boxed{
\lambda_{m_n+1}(R)\ge\frac{a_n}{1+R^2}.
}
\tag{21}
$$

For the other direction, multiply the entire zero kernel by a radial cutoff equal to one on $r<R/2$ and zero near $r=R$. Its Gram matrix tends to the identity uniformly on this finite-dimensional space. The scalar charge commutator and the uniform moment in (6) give

$$
\boxed{
\lambda_{m_n}(R)\le C_{n,p}R^{-p-2},
\qquad 0<p<7,
}
\tag{22}
$$

when $m_n>0$. Thus, for large $R$, the spectral projection

$$
P_R=\mathbf1_{\left(0,\,a_n/[2(1+R^2)]\right)}(H_R^D)
\tag{23}
$$

has exactly rank $m_n$. Below, regard it as a projection on the global space by extension by zero.

For a unit vector $v$ in this cluster, let $w=(1-P_0)v$. Inside the ball, (6) bounds $\|w\|^2$ by $C_nR^2q[v]$. Outside it, $w=-P_0v$, whose norm is bounded by the zero-mode tail in (6). Using (22) and then equal rank yields

$$
\boxed{
\|(1-P_0)P_R\|\le C_{n,p}R^{-p/2},
\qquad
\|P_R-P_0\|\le C_{n,p}R^{-p/2},
\quad0<p<7 .
}
\tag{24}
$$

In particular, these poles are approximations of genuine global zero vectors. No additional low continuum cluster can enter the interval (23). If the global zero kernel is empty, (21) applies to the first Dirichlet eigenvalue and the projection is empty.

## Exact finite pole formula

Return to rank two and the lift $E_R$. Its exact interior Poisson solution is $\mathcal P_{\mathrm{int},R}f_R=E_R-(H_R^D)^{-1}g_R$. Orthogonality in the charge form gives

$$
\boxed{
\mathcal B_{\mathrm{int},R}[f_R]
=q[E_R]-\langle g_R,(H_R^D)^{-1}g_R\rangle .
}
\tag{25}
$$

This uses the complete physical Dirichlet inverse. Its source contains the open component in (18)–(19); no fast or normal spectral projection is substituted for the inverse.

Equation (21) and the actual source estimate give

$$
0\le
\langle(1-P_R)g_R,(H_R^D)^{-1}(1-P_R)g_R\rangle
\le\frac{1+R^2}{a_2}\|g_R\|^2
=O(R^{-1}).
\tag{26}
$$

For large $R$, the canonical partial isometry $U_R=P_RP_0(P_0P_RP_0)^{-1/2}$ identifies $\mathcal Z$ with the Dirichlet cluster. Define its positive finite matrix and actual source vector by

$$
\mathsf L_R=U_R^*H_R^D U_R,
\qquad
b_R=U_R^*g_R .
\tag{27}
$$

With

$$
\begin{aligned}
\mathcal C_R
&:=q[E_R]
-\langle(1-P_R)g_R,(H_R^D)^{-1}(1-P_R)g_R\rangle,\\
\mathcal C_R&=(k+o(1))\sqrt R,
\end{aligned}
\tag{28}
$$

the exact formula is

$$
\boxed{
\mathcal B_{\mathrm{int},R}[f_R]
=\mathcal C_R-b_R^*\mathsf L_R^{-1}b_R .
}
\tag{29}
$$

When $m=0$, the second term is absent and this proves an order-$\sqrt R$ lower bound on the interior cost. When $m>0$, a small boundary cost requires the displayed finite pole to cancel that order-$\sqrt R$ quantity. All modes outside the whole zero-kernel cluster are already paid by (26).

The source and $\mathcal C_R$ depend on the chosen lift, while their difference in (29) does not. The exact definition (28), rather than only its leading asymptotic, is retained at the much smaller matching scale.

## Intrinsic normal-trace residue

For $m>0$, choose an orthonormal Dirichlet eigenbasis $\phi_j^R$ of the cluster, and define its intrinsic boundary coupling

$$
n_j(R)=\langle\partial_\nu\phi_j^R,f_R\rangle_{\Sigma_R},
\qquad j=1,\ldots,m,
\tag{30}
$$

where $\nu$ points out of the ball. Green's identity for the original kinetic coefficient $-1/2$ gives

$$
\langle\phi_j^R,g_R\rangle
=\lambda_j(R)\langle\phi_j^R,E_R\rangle
+\frac12 n_j(R).
\tag{31}
$$

Put $\mathcal P_R=\sum_{j\le m}|\langle\phi_j^R,g_R\rangle|^2/\lambda_j(R)$ and $\mathcal J_R=\tfrac14\sum_{j\le m}|n_j(R)|^2/\lambda_j(R)$. The weighted triangle inequality yields

$$
\left|\sqrt{\mathcal P_R}-\sqrt{\mathcal J_R}\right|
\le\sqrt{\lambda_m(R)}\,\|E_R\|.
\tag{32}
$$

Choose the available sixth moment in (22). Then $\lambda_m(R)=O(R^{-8})$ and the right side of (32) is $O(R^{-17/4})$. Positivity in (25) implies $\mathcal P_R\le q[E_R]=O(R^{1/2})$. Hence

$$
\boxed{
|\mathcal P_R-\mathcal J_R|=O(R^{-4}),
\qquad
\mathcal B_{\mathrm{int},R}[f_R]
=\mathcal C_R-\frac14
\sum_{j=1}^{m}\frac{|n_j(R)|^2}{\lambda_j(R)}
+O(R^{-4}).
}
\tag{33}
$$

This replacement is accurate below the boundary matching scale. Using merely the coarse threshold $R^{-2}$ for the eigenvalues would not justify the same precision.

When $m=0$, both pole sums are empty and no eigenvalue-index estimate is needed.

For example, if the actual total matching cost obeyed $\mathcal M_R[f_R]\le\delta_RR^{-5/2}$, then positivity and the flat exterior estimate in (5) would force

$$
\boxed{
\left|
\mathcal C_R-\frac14
\sum_{j=1}^{m}\frac{|n_j(R)|^2}{\lambda_j(R)}
\right|
\le\delta_RR^{-5/2}+O(R^{-4}).
}
\tag{34}
$$

Thus a cost $o(R^{-5/2})$ requires cancellation of an order-$\sqrt R$ quantity to relative accuracy $o(R^{-3})$, by the normal residues of the genuine zero-kernel poles. This is a specified finite physical quantity; its cancellation is not obtained from the completed formal branch.

## Direct boundary charge defect

There is also a local quantitative necessary condition for common-charge solvability, applicable to either exact Poisson continuation. Let

$$
(\mathsf A_\nu z)_\alpha=-\frac{i}{4}a_\alpha(\nu)z,
\qquad
\mathsf A_\nu^*\mathsf A_\nu=\frac12I,
\qquad
\mathsf P_\nu=2\mathsf A_\nu\mathsf A_\nu^* .
\tag{35}
$$

With the raw tangential charges from the previous note, define

$$
\mathsf C_Rf
=(1-\mathsf P_\nu)
\left(\frac14Q_{\alpha,\tan}f\right)_{\alpha=1}^{16}.
\tag{36}
$$

The unknown normal derivative lies in the range of $\mathsf A_\nu$, so for $u=\mathcal P_Df$, $\mathsf C_Rf=(1-\mathsf P_\nu)\operatorname{tr}(\mathscr D u)$. Each $Q_\alpha u$ is $H_n$-harmonic in the region and belongs to $L^2$. Its generalized Dirichlet trace satisfies a fixed-width collar estimate

$$
\|\operatorname{tr}(Q_\alpha u)\|_{H^{-1/2}(\Sigma_R)}
\le C_nR^4\|Q_\alpha u\|_{L^2(D)}.
\tag{37}
$$

To prove it, test against an $H^2$ collar extension with zero Dirichlet trace and prescribed normal derivative in $H^{1/2}$. Green's identity moves $H_n$ onto this compact extension. Its norm costs at most $C_nR^4$, because the quartic bosonic potential and linear Yukawa potential have this bound on the collar; the fixed-width geometric extension constant is uniform for large $R$. This argument keeps the whole matrix potential.

Summing the rows and using the bounded smooth projection in (35) gives

$$
\boxed{
\mathcal B_{D,R}[f]
\ge c_nR^{-8}
\|\mathsf C_Rf\|_{H^{-1/2}(\Sigma_R;\mathcal F_n^{\oplus16})}^2,
\qquad D=\mathrm{int},\mathrm{ext}.
}
\tag{38}
$$

This provides a computable boundary lower bound without constructing the Poisson continuation. Vanishing of $\mathsf C_Rf$ alone is not asserted sufficient; the nonlocal defect and matching condition remain.

## Literal cutoff obstruction

For the particular datum $f_R$, both common-charge boundary costs are strictly positive:

$$
\boxed{
\mathcal B_{\mathrm{int},R}[f_R]>0,
\qquad
\mathcal B_{\mathrm{ext},R}[f_R]>0
\quad\text{at every sufficiently large finite }R .
}
\tag{39}
$$

Indeed $f_R$ is nonzero but vanishes on an open patch of the full ambient sphere, because of its fixed normal cutoff. If either cost were zero, its Poisson continuation would be killed by every charge. On that patch its trace and all tangential derivatives vanish. The normal symbol of any one charge is invertible, so its normal derivative also vanishes there. Extension by zero across that patch is then a weak solution of the original elliptic Hamiltonian. Local unique continuation forces the continuation to vanish, contradicting its nonzero trace.

This proves actual nonvanishing of the projection defect for the explicitly gated datum, rather than inferring it from a residual estimate. It does not give a radius-uniform quantitative lower bound in (39), or assert that the local expression (36) is nonzero. Boundary tails invisible to every formal power can remove the compact-support premise. Consequently (39) excludes the literal cutoff datum as exact Cauchy data, but does not exclude an exact evanescent solution with such tails.

## Remaining matching quantity

The inward problem now has a positive leading cost, an explicit nonzero open-channel component, and an exact finite pole capable of cancelling that cost. The full complementary Dirichlet spectrum contributes only $O(R^{-1})$, while its low cluster is quantitatively identified with the whole physical zero kernel. The normal residues in (33)–(34) give the intrinsic cancellation quantity at the required precision.

What remains is to control this finite pole against $\mathcal C_R$, or to propagate the retained inward open component through the core in a way that decides its coupling to the zero-kernel pole. The actual matrix and residues have not been evaluated. A correction through those poles can change the exterior open-channel asymptotic; no exponential asymptotic is assigned to it merely from an unweighted inverse estimate. Amplitude injectivity and the original finite-mass point-spectrum problem remain unresolved.

## Provenance

The own-unit entry was reread in full for batch 83. A focused helper developed the half-line Hamiltonian correction, its retained open tail, the ambient boundary conversion and the Dirichlet cluster argument. The route lead assembled the exact finite pole formula, sharpened the intrinsic-residue replacement to below the matching scale using the accepted sixth moment, and incorporated the direct tangential defect bound and literal cutoff obstruction. The preceding boundary theorem and formal coefficient construction were accepted unchanged. Only this unit and temporary resources were used; no forum, partner, other unit or AGENTS2.md was consulted. The Markdown style skill is applied. This is new forward exploration pending independent review; no old note, shared metadata or commit is changed by this route.
