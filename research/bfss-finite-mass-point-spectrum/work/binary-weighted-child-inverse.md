# Weighted inverse for the physical child

**Batch 79 update.** The [improved physical inverse](binary-improved-threshold-inverse.md) reconciles the stronger exterior coefficient already proved in global selection with the actual whole-kernel and domain arguments. It extends the weighted charge range to $a<5/2$, the inverse Hamiltonian power to $\nu<7/4$, and the complete compact positive-child response to every center moment below twelve. The statements below remain valid weaker estimates.

## Result

The complete compact inner-collar source in the physical child equation has more threshold regularity than positive child graph norms alone imply. Spatial localization supplies an actual reduced child inverse. The resulting positive-child response has every center moment below ten, so it cannot change the leading binary amplitude.

Fix the child rank $n$, a real unit physical charge $Q$ with $Q^2=H_n$, and

$$
\rho=\langle U\rangle,
\qquad \mathcal Z=\ker H_n,
\qquad P_0=\mathbf1_{\{0\}}(H_n),
\qquad P_+=1-P_0.
\tag{1}
$$

All kernels and positive spectral subspaces in this note are the complete physical ones. In particular $P_+$ includes any positive point spectrum as well as continuous spectrum. At each fixed rank,

$$
\boxed{
\|\rho^aQ^{-1}P_+g\|
\le C_{n,a}\|\rho^{a+1}g\|,
\qquad 0\le a<\frac32,
}
\tag{2}
$$

and

$$
\boxed{
\|H_n^{-\nu}P_+g\|
\le C_{n,\nu}\|\rho^{2\nu}g\|,
\qquad 1\le\nu<\frac54.
}
\tag{3}
$$

These are the reduced spectral inverses with their actual closed domains. The spatial weight on the right of (3) is exactly $2\nu$, with no additional small exponent. They are zero-energy statements; no limiting absorption estimate at positive energy or child spectral gap is assumed.

Let $K_C=-\Delta_C/2$ on the canonical nine-dimensional relative center, and let $g(C,U)$ be supported in fixed compact center and child regions. Then

$$
\boxed{
b=(H_n+K_C)^{-1}P_+g
\quad\Longrightarrow\quad
\int\langle C\rangle^q\|b(C)\|^2\,dC<\infty
\quad\text{for every }q<10.
}
\tag{4}
$$

The statement includes the entire source region. It applies to the actual compact center-cutoff source after the physical child-tube cutoff is inserted and the raw terms are combined. It does not apply to the noncompact moving-side source by dropping its spatial weight. The retained child-zero boundary component, the full Schur forcing, and the moving collar remain separate.

## Physical input

The accepted exterior estimate gives, for every $c<5/(2\sqrt2)$, a fixed-rank radius beyond which

$$
\|\rho Qf\|\ge c\|f\|.
\tag{5}
$$

Using $\rho$ instead of the original radius only strengthens the left side. The exact charge symbol gives

$$
C=[Q,\rho],\qquad C^*=-C,\qquad
\|C\|\le\frac1{\sqrt2}.
\tag{6}
$$

The [weighted Hardy note](point-weighted-hardy-escape.md) already proves the required distributional-kernel statement:

$$
Qw=0,\quad \rho^{-s}w\in L^2,\quad 0<s<\frac52
\quad\Longrightarrow\quad w\in\mathcal Z.
\tag{7}
$$

It also supplies $\rho^sP_0\in\mathcal B$ for every $s<5/2$. These operator moment bounds retain the whole kernel, as explained in [the full-kernel observation note](binary-full-kernel-observation.md). The present argument uses those established inputs; it does not repeat the profile or strong-channel analysis.

## A common-domain Fredholm family

Define the maximal physical graph domain

$$
\mathcal D=\{f\in L^2:\rho Qf\in L^2
\text{ distributionally}\}.
\tag{8}
$$

The operator $T_0=\rho Q$ is closed on this domain. Indeed graph convergence implies convergence of $Qf$ after multiplying by the bounded $\rho^{-1}$, so the ordinary closed charge identifies the limit. Physical compactly supported smooth vectors form a core. Local ellipticity gives local graph approximation; radial cutoffs satisfy

$$
[\rho Q,\chi_R]=\rho[Q,\chi_R],
\qquad
\|[\rho Q,\chi_R]f\|
\le C\|\mathbf1_{\{R\lesssim|U|\lesssim2R\}}f\|\longrightarrow0.
\tag{9}
$$

Gauge averaging preserves the physical approximation. Integration by parts on this core and the maximal-domain characterization give $T_0^*=Q\rho=\rho Q+C$, with the same domain $\mathcal D$.

For $0\le a<3/2$, put

$$
\begin{aligned}
T_a&=\rho^{a+1}Q\rho^{-a}=\rho Q-aC,\\
T_a^*&=\rho Q+(a+1)C,
\qquad D(T_a)=D(T_a^*)=\mathcal D.
\end{aligned}
\tag{10}
$$

Thus this is a family with a common closed graph domain and bounded differences. Choose

$$
\frac{a+1}{\sqrt2}<c<\frac5{2\sqrt2}.
\tag{11}
$$

Equations (5)–(6) give exterior lower bounds $c-a/\sqrt2$ for $T_a$ and $c-(a+1)/\sqrt2$ for its adjoint. Cutting between the fixed interior and exterior therefore yields

$$
\|f\|\le C_a\bigl(\|T_af\|+\|\zeta f\|\bigr)
\tag{12}
$$

and the same estimate with $T_a^*$, where $\zeta$ has fixed compact support. Multiplication by $\zeta$ is compact from $\mathcal D$, with its graph norm, into $L^2$: local charge ellipticity controls ordinary first derivatives, and Rellich compactness applies at fixed rank. These two estimates give closed range and finite-dimensional kernel and cokernel.

The kernel and cokernel are exactly

$$
\boxed{
\ker T_a=\rho^a\mathcal Z,
\qquad
\ker T_a^*=\rho^{-(a+1)}\mathcal Z.
}
\tag{13}
$$

For the first identity, $Q(\rho^{-a}f)=0$ and $\rho^{-a}f\in L^2$; the converse follows from the known zero-mode moments. For the second, $w=\rho^{a+1}f$ satisfies $Qw=0$ and $\rho^{-(a+1)}w\in L^2$. Since $a+1<5/2$, (7) makes $w$ an actual zero vector. This identifies the complete cokernel, rather than assuming away a weighted zero-energy solution.

## Actual inverse and its spatial weight

First suppose $g\perp\mathcal Z$ and $\rho^{a+1}g\in L^2$. Its weighted right side meets the exact Fredholm range condition:

$$
\rho^{a+1}g\perp\rho^{-(a+1)}\mathcal Z.
\tag{14}
$$

Solve $T_av=\rho^{a+1}g$ with $\|v\|\le C_a\|\rho^{a+1}g\|$, and put $u=\rho^{-a}v$. Then $Qu=g$ and $\rho^au=v$. Subtracting $P_0u$ imposes $u\perp\mathcal Z$ and costs a bounded amount in the weighted norm, because $\rho^aP_0$ is bounded. The solution is consequently the actual spectral inverse $Q^{-1}g$.

For a general input, the boundedness of $\rho^{a+1}P_0$ permits

$$
\|\rho^{a+1}P_+g\|
\le C_{n,a}\|\rho^{a+1}g\|.
\tag{15}
$$

This proves (2). No projection has been commuted through a spatial weight.

Apply (2) first with exponent $a+1$ and then with exponent $a$. For $0\le a<1/2$ this gives

$$
\boxed{
\|\rho^aH_n^{-1}P_+g\|
\le C_{n,a}\|\rho^{a+2}g\|.
}
\tag{16}
$$

The spectral composition is legitimate: the first inverse has the spatial domain needed for the second, and both outputs are orthogonal to the zero kernel. In particular $H_n^{-1}P_+g$ belongs to $D(H_n)$ and solves the ordinary physical equation. At $a=0$, (16) is the sharp weight-two estimate.

For the fractional extension, (2) at $a=0$ gives $H_n^{-1/2}P_+\rho^{-1}\in\mathcal B$. Apply three-lines interpolation to the regularized ordered family

$$
F_\epsilon(z)=(H_n+\epsilon)^{-z/2}P_+\rho^{-z},
\qquad 0\le\operatorname{Re}z\le1.
\tag{17}
$$

On the first boundary line its norm is at most one. On the second,

$$
F_\epsilon(1+it)
=(H_n+\epsilon)^{-it/2}
\bigl[(H_n+\epsilon)^{-1/2}P_+\rho^{-1}\bigr]\rho^{-it}
\tag{18}
$$

is uniformly bounded. The middle factor is bounded by the already established half inverse, since $H_n^{1/2}(H_n+\epsilon)^{-1/2}$ is a contraction on $P_+$. Spectral Fatou as $\epsilon\downarrow0$ gives

$$
\|H_n^{-\theta/2}P_+f\|
\le C_n^\theta\|\rho^\theta f\|,
\qquad 0\le\theta\le1.
\tag{19}
$$

Apply (19) with $\theta=a$ to the actual vector $H_n^{-1}P_+g$ in (16). This proves (3), with $\nu=1+a/2$. The excluded endpoint $\nu=5/4$ would require both a limiting weighted graph estimate and a fifth zero-mode position moment; neither is supplied here.

## Compact-source response

Equations (3) and (16) extend fiberwise in the center variable. In particular, child support $|U|\le L_U$ gives

$$
\|H_n^{-\nu}P_+g\|_{L^2(C,U)}
\le C_{n,\nu}(1+L_U^2)^\nu\|g\|_{L^2(C,U)}.
\tag{20}
$$

The original $g$ is localized before $P_+$ is applied; the projected source need not remain compact in $U$. Equation (15), which uses the whole zero kernel, pays that projection.

Suppose also that $g$ is supported in $|C|\le L_C$, $L_C\ge1$. Fix $1\le\nu<5/4$, put $q=4\nu+5$, and set $F=H_n^{-\nu}P_+g$. The exact spectral kernel identity used in [the threshold transfer](binary-quadratic-threshold-primitive.md) is

$$
\int_{\mathbb R^9}|C|^q
\|G_{H_n}(C)H_n^\nu v\|^2\,dC=C_q\|P_+v\|^2.
\tag{21}
$$

For observations outside $2L_C$, Minkowski and the center source volume bound its convolution by $C_qL_C^{9/2}\|F\|$. Near the source, joint spectral calculus gives instead

$$
\|(H_n+K_C)^{-1}P_+g\|
\le\|H_n^{-1}P_+g\|.
\tag{22}
$$

Together these prove

$$
\boxed{
\begin{aligned}
\|\langle C\rangle^{q/2}b\|
\le C_q\bigl(&L_C^{9/2}C_{n,\nu}\|\rho^{2\nu}g\|\\
&+L_C^{q/2}C_{n,1}\|\rho^2g\|\bigr),
\qquad 9\le q<10.
\end{aligned}
}
\tag{23}
$$

This proves (4), including all lower exponents. It does not estimate a singular high-numerator kernel by a locally integrable operator norm; the near-source bound (22) is essential. The endpoint $q=10$, and the eleventh/thirteenth moments for a generic compact source, remain unproved.

## Actual inner-collar application

Use the actual physical tube, normal graph and Schur equation of [the boundary-source note](binary-inner-boundary-source.md). Insert the physical child cutoff before extraction, together with every auxiliary fast and outer-tube cutoff required by the chosen normal form domain. Write $\chi_{\mathrm{total}}=\chi_{\mathrm{aux}}\chi_{\mathrm{side}}$ and retain all its commutators, as in [the forced boundary calculation](binary-forced-boundary-moment.md):

$$
x=\chi_{\mathrm{total}}\Psi_N,
\qquad h=J^*x,
\qquad g_\partial=[K_C,\eta]h,
\tag{24}
$$

where the center cutoff $\eta$ has a fixed compact transition collar. On that collar, $|C|$ is bounded and $\chi_{\mathrm{side}}$ forces $|U|\le C\delta_N|C|$. Thus the complete raw $g_\partial$ is compact in both variables. The actual local kinetic form and bounded fast-column derivatives there give $g_\partial\in L^2$. No second derivative of an uncontrolled source is required.

The positive-child part of this compact inner contribution therefore has the actual response

$$
\boxed{
b_\partial=(H_n+K_C)^{-1}P_+g_\partial
\in L^2(\langle C\rangle^q,dC;\mathcal H_n)
\quad\text{for every }q<10.
}
\tag{25}
$$

It retains every positive child state. In particular it has a finite ninth moment. After inserting the physical child cutoff and normalized fast embedding, projection onto the full child-kernel channel is a contraction at each center and preserves that moment. Its quadratic smoothed flux tends to zero, and its exterior projected probability is $o(R^{-9})$. This source cannot change the amplitude operator of [the full-kernel observation](binary-full-kernel-observation.md).

The compactness assertion concerns the **combined raw source** (24). Separating it into Schur terms can produce nonlocal child expressions involving the normal inverse. Those separate pieces must not be declared compact independently. The exact equations must be recombined before applying (3).

The retained source $P_0g_\partial$ is not covered by (25). It has no positive child spectral denominator and still carries genuine inner amplitude data. The terms $Vh$, the physical localization functional, and the noncompact moving-side source also remain in the full equation. Thus (25) removes the positive-child part of this compact boundary obstruction, not the entire coupled boundary problem.

## Moving collar and rank

At center radius $R$, a side source supported in child radius $O(R)$ pays $(1+R^2)^\nu$ in (20). For the actual raw charge cutoff source, whose norm is $O(R^{-1}\sqrt{m_R^\chi})$, the available child inverse estimates are only

$$
\|H_n^{-1/2}P_+e_R\|\le C_n\sqrt{m_R^\chi},
\qquad
\|H_n^{-1}P_+e_R\|\le C_nR\sqrt{m_R^\chi}.
\tag{26}
$$

These are child spectral bounds on that charge source, not an identification of it with the complete Hamiltonian forcing. They give no extra decay in $R$ that would pay the missing side-collar amplitude budget. At the matching scale $\lambda\asymp R^{-2}$, the low-energy estimate from (20) is of the same order as the source itself. The separate [physical packet calculation](binary-collar-scale-saturation.md) tests this cost on actual channel states.

All constants remain fixed-rank constants. There is no uniform bound on the weighted inverse, exterior starting radius, or amplitude-map singular values. The result does not prove amplitude nonvanishing or injectivity and does not construct or exclude positive point-spectrum atoms in the required large-rank window.

## Provenance

The unit entry was reread in full for batch 77. The forum is closed and no partner or other unit is used. The Markdown style skill remains in use. The accepted weighted distributional-kernel and uniform moment statements are inputs, not re-audited. A focused helper closed the common-domain Fredholm argument and the ordered fractional interpolation. The actual raw compact-collar support and first-derivative regularity were identified with the physical boundary-source calculation. Display delimiters, equation tags, local links, control characters, TeX row endings and whitespace were checked. Only this new note is owned here; no historical file, shared metadata or commit is changed. The new result remains pending independent review.
