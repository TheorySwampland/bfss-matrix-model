# Physical localization inside a scalar channel

## Result

A whole-chart Dirichlet gap gives an actual localization estimate for the original low spectral subspace when the interior is measured in the physical ambient metric. Let $\mathcal O$ be the gauge-invariant physical region over a bounded separated scalar slow chart, with every fast variable retained, and suppose its physical Dirichlet realization satisfies $H_{\mathcal O}\ge\Lambda>E$. Then

$$
\boxed{
\left\|\mathbf1_{\mathcal O_\ell}\mathbf1_{[0,E]}(H)\right\|
\le
\operatorname{sech}\!\left(\ell\sqrt{2(\Lambda-E)}\right),
\qquad
\mathcal O_\ell=\{X:\operatorname{dist}_{\mathrm{ambient}}(X,\mathcal O^c)\ge\ell\}.}
\tag{1}
$$

In particular, every normalized vector in the original low spectral subspace has probability at most $4e^{-2\ell\sqrt{2(\Lambda-E)}}$ in $\mathcal O_\ell$. There is no fast-mode projection or fast boundary in this statement.

A new slow kinetic estimate strengthens the input whole-chart gap by two powers of rank. With the notation of [Channel coercivity](channel-coercivity.md), set $m=N(N-1)$, $h=H_{N-1}$, $\beta=1+\tau^2$, and

$$
\begin{aligned}
C_\Omega&=\frac{4096\beta Nh^2}{\rho_0^2}
+\frac{4m\kappa\tau^2}{\beta}\rho_0,\\
\Lambda&=
\frac{8(N-1)^3}{\tau^2\kappa^2\rho_0^2}-C_\Omega.
\end{aligned}
\tag{2}
$$

Under that note's near-collinear cone assumptions, $H_{\mathcal O}\ge\Lambda$. For $\kappa\asymp N$, $\tau^2\asymp N^{-3}$, and $\rho_0^3$ below a sufficiently small multiple of $N^4$, the positive term gives $\Lambda\asymp N^4/\rho_0^2$. A physical collar of width comparable to $\tau\rho_0$ then yields probability $O(e^{-c\sqrt N})$.

A fixed slow interior has no uniform ambient collar over its entire unbounded fast fiber. The second result below addresses this issue directly: nested slow cutoffs, retaining all fast variables, give a low-spectral probability bound with effective collar length scale

$$
\boxed{
w_c\asymp\sqrt{\Lambda^{-1}+\rho_0^{-4}}.}
\tag{3}
$$

All cutoff moments are obtained locally; no global radius or kinetic moment is assumed. The extra $\rho_0^{-2}$ length in (3) is a sufficient cost of controlling the physical metric's fast-variable dependence, not a proved necessary scale.

## Stronger slow Dirichlet gap

Write the ordered adjacent projected gaps as

$$
\delta_a=c_{a+1,e}-c_{a,e}>0,\qquad 1\le a<N.
$$

At fixed $c_e$, the cone imposes

$$
|c_{a+1,\perp}-c_{a,\perp}|\le\tau\delta_a.
$$

The normalized pair coordinate $y_a=(c_{a+1,\perp}-c_{a,\perp})/\sqrt2$ lies in an eight-dimensional ball of radius $\tau\delta_a/\sqrt2$. Extend a slow Dirichlet section by zero. The vector-valued uncertainty inequality in this coordinate gives

$$
\|(\partial_{a+1,\perp}-\partial_{a,\perp})\varphi\|^2
\ge\frac{64}{\tau^2\delta_a^2}\|\varphi\|^2.
$$

The path-graph Laplacian has operator norm at most $4$, so summing yields

$$
K_s[\varphi]\ge
\frac8{\tau^2}\sum_{a=1}^{N-1}\delta_a^{-2}\|\varphi\|^2.
$$

The argument is applied at fixed $c_e$ and then integrated; the fast fiber is a vector-valued coefficient space throughout. Since $\sum_a\delta_a\le\kappa\rho_0$,

$$
\boxed{
K_s\ge\frac{8(N-1)^3}{\tau^2\kappa^2\rho_0^2}.}
\tag{4}
$$

Combining (4) with the already established full-fiber lower bound

$$
H_{\mathcal O}\ge K_s+aH_B-C_\Omega,\qquad a=\frac12,
\tag{5}
$$

proves (2). The stronger cone assumptions in [Channel coercivity](channel-coercivity.md), equation (23), ensure (5). Here $H_B$ is the nonnegative bosonic excitation operator, with its zero-point energy subtracted.

For comparison, using only the total perpendicular slow radius gave a kinetic coefficient $16(N-1)/(\tau^2\kappa^2)$ instead of $8(N-1)^3/(\tau^2\kappa^2)$. The pair constraints carry substantially more information than that total-radius estimate.

## Ambient collar theorem

The proof of (1) uses finite propagation for the actual local matrix Schrödinger operator. Its principal part is $-\frac12\Delta$, so

$$
u_{tt}+2(H-\Lambda)u=0
$$

has propagation speed one. The Hermitian polynomial lower-order terms do not change its domain of dependence. Work in a gauge-invariant region so that restriction and Dirichlet realization preserve the physical sector. Smooth local data prove the finite-propagation identity; bounded functional calculus extends it to $L^2$ data.

Define the entire functional calculus

$$
C_t(H)=\cos\!\left(t\sqrt{2(H-\Lambda)}\right),
$$

using the hyperbolic cosine below $\Lambda$. On $H\ge0$, this is bounded. For $\psi\in\operatorname{Ran}\mathbf1_{[0,E]}(H)$, let

$$
\phi_t=\left(C_t(H)|_{\operatorname{Ran}\mathbf1_{[0,E]}(H)}\right)^{-1}\psi.
$$

Then

$$
C_t(H)\phi_t=\psi,\qquad
\|\phi_t\|\le
\operatorname{sech}\!\left(t\sqrt{2(\Lambda-E)}\right)\|\psi\|.
$$

If $J$ is zero extension from $\mathcal O$, finite propagation gives, for $t<\ell$,

$$
\mathbf1_{\mathcal O_\ell}C_t(H)\phi_t
=
\mathbf1_{\mathcal O_\ell}J C_t(H_{\mathcal O})J^*\phi_t.
$$

Since $H_{\mathcal O}-\Lambda\ge0$, its cosine is a contraction. Taking norms and then $t\uparrow\ell$ proves (1). One may use smooth bounded approximations and the Dirichlet form realization for an unbounded fast fiber.

Thus probability at most $p$ is guaranteed by the explicit physical collar condition

$$
\ell\ge
\frac{\operatorname{arcosh}(p^{-1/2})}{\sqrt{2(\Lambda-E)}}.
\tag{6}
$$

This theorem requires a gap of the whole local Dirichlet operator. A $Q$-compressed gap, a frozen oscillator gap, or an effective nonlocal operator does not supply its hypothesis.

For a single eigenvector $H\psi=\varepsilon\psi$, an alternative proof also gives a relative-mass estimate. Set $g=\Lambda-\varepsilon>0$ and $d(X)=\operatorname{dist}(X,\mathcal O^c)$. The bounded Lipschitz profile

$$
\chi(X)=
\frac{\sinh(\sqrt{2g}\min(d(X),\ell))}
{\sinh(\sqrt{2g}\ell)}
$$

satisfies $\frac12|\nabla\chi|^2-g\chi^2\le g\,\operatorname{csch}^2(\sqrt{2g}\ell)$ in the collar. Exact IMS implies

$$
\Pr_\psi(\mathcal O_\ell)
\le
\operatorname{sech}^2(\ell\sqrt{2g})\Pr_\psi(\mathcal O).
\tag{7}
$$

Neither proof requires a Laplacian bound for the cutoff.

## The physical cutoff metric

For a real slow cutoff $\chi(c)$, put $g_a=\partial_{c_{a,\perp}}\chi$. In trace-orthonormal real root coordinates, the exact symbol metric is

$$
\boxed{
|\nabla_{\mathrm{phys}}\chi|^2
=
|\partial_c\chi|^2+
\sum_{a<b}
\frac{\bigl((g_a-g_b)\cdot z_{ab}^{S}\bigr)^2+
      \bigl((g_a-g_b)\cdot z_{ab}^{T}\bigr)^2}
{\delta_{ab}^2}.}
\tag{8}
$$

It follows from the exact missing-momentum square in the slice kinetic form. In particular,

$$
|\nabla_{\mathrm{phys}}\chi|^2
\le|\partial_c\chi|^2\left(1+\frac{4|z|^2}{\rho_0^2}\right).
\tag{9}
$$

Purely longitudinal cutoffs have their Euclidean gradient exactly. Any nonzero transverse slow derivative, however, has an unbounded physical gradient somewhere on the fast fiber.

For a geometric interpretation, let $s(c)=\operatorname{dist}_{\mathrm{slow}}(c,\Omega^c)$ and $M_\perp^2=\sum_{r\perp e}\|X_r\|_{\mathrm{op}}^2$ at a point with projected gap at least $\rho_0$. A conservative depth estimate is

$$
\operatorname{dist}_{\mathrm{ambient}}(X,\mathcal O^c)
\ge
\min\left\{\frac{\rho_0}{4},
\frac{s(c)}{8(1+M_\perp/\rho_0)}\right\}.
\tag{10}
$$

Indeed, along an ambient segment of length at most $\rho_0/4$, Weyl's bound retains projected gap at least $\rho_0/2$. In the moving eigenbasis, the infinitesimal diagonal-center variation is bounded by $(1+2M_\perp/\rho)|dX|$: the eigenbasis rotation solves $[c_e,u]=-(dX_e)_{\mathrm{off}}$, and its contribution to a transverse diagonal is $\operatorname{diag}[u,X_r]$. Along the segment $M_\perp$ increases by at most its length. Integrating this estimate gives (10), with the displayed slack in the constant.

Consequently, on a slow core with $s(c)\gtrsim\tau\rho_0$ and $|z|\le T\rho_0$, the standard scaling $|c_\perp|\lesssim\rho_0$ gives ambient depth $\gtrsim_T\tau\rho_0$. Equation (1) then bounds its original low-spectral probability by $O(e^{-c_T\sqrt N})$ under (2). The condition on $z$ identifies a deep physical subset; the chart Hamiltonian itself still has every fast variable.

The full-fiber result below removes this last restriction on the event being measured.

## Local moment without a global moment assumption

An auxiliary cutoff supplies finite local fast moments before any unbounded-gradient slow cutoff is used. Let $\rho_w>0$ be a projected-gap lower bound on a compact longitudinal shell, and choose $\eta_e(c_e)$ supported in that shell. Let $W>0$ and

$$
\eta(c,z)=\eta_e(c_e)\,
g\!\left(\frac{|c_\perp|}{\sqrt{W^2+|z|^2}}\right),
$$

where $g=1$ on $[0,1]$, $g=0$ on $[2,\infty)$, and $|g'|\le2$. Choose $\eta_e=1$ on the longitudinal projection of the slow chart and $W\ge\sup_\Omega|c_\perp|$. Then $\eta=1$ over the entire chart, for every $z$.

Set $d=N^2-1$ and

$$
\begin{aligned}
A_w&=8\sqrt{Nm/2},&
K_N&=24\sqrt{Nd},\\
E_e&=\sup_{\operatorname{supp}\eta_e}8\sum_{a<b}|\delta_{ab}|,\\
C_w&=E_e+2A_wW+\frac{(2A_w+K_N)^2}{\rho_w^2},\\
G_w&=\frac12\|\nabla\eta_e\|_\infty^2
+\frac{10}{W^2}
+\frac{2(2+4\sqrt2)^2}{\rho_w^2}.
\end{aligned}
\tag{11}
$$

Every $\psi\in\operatorname{Ran}\mathbf1_{[0,E]}(H)$ obeys

$$
\boxed{
\int\eta^2|z|^2|\psi|^2
\le M\|\psi\|^2,\qquad
M=\frac4{\rho_w^2}(E+G_w+C_w).}
\tag{12}
$$

Here $\rho_w$ concerns the support of the enlarged longitudinal cutoff, and can be smaller than the inner chart's $\rho_0$.

To prove (12), write $s=|z|$ and $t=|c_\perp|$. On the wedge support, $t\le2W+2s$, while

$$
E_0(c)\le E_e+A_wt,\qquad
V\ge\frac12\rho_w^2s^2,\qquad
F(c)\ge-E_0(c),\qquad
F(z)\ge-K_Ns.
$$

Completing the scalar square yields the local form inequality $H\ge\rho_w^2s^2/4-C_w$. Direct differentiation of the wedge cutoff in the exact metric gives $\frac12|\nabla_{\mathrm{phys}}\eta|^2\le G_w$. The potentially unbounded contribution is bounded because its slow derivative decays as $(W^2+s^2)^{-1/2}$; its radial fast derivative has $L_zp_zg=0$.

Apply IMS first with a radial fast truncation. On this wedge, those truncations have uniformly bounded physical gradients; their extra IMS errors tend to zero using only the $L^2$ tail. The coercive $s^2$ term passes to the limit by Fatou. Finally,

$$
q[\eta\psi]
=
\operatorname{Re}\langle\eta^2\psi,H\psi\rangle
+\frac12\int|\nabla\eta|^2|\psi|^2
\le(E+G_w)\|\psi\|^2,
$$

which proves (12). This also establishes form-domain membership for compactly supported slow cutoffs with full fast fibers. It is not an assumption of a global moment.

## Pair-weighted collar estimate

Let $\chi(c)$ have $|\partial_c\chi|\le L$, and let $\eta_1(c)=1$ on its derivative support, with support inside the controlled cone. Define

$$
a_\chi^2=\frac12\int|\nabla_{\mathrm{phys}}\chi|^2|\varphi|^2.
$$

The oscillator coordinate inequality on each root plane, retaining its own frequency, combines with (8) to give

$$
a_\chi^2
\le L^2\left[
\left(\frac12+\frac{32\beta\zeta(3)}{\rho_0^3}\right)
\|\eta_1\varphi\|^2
+\frac{2\beta}{\rho_0^4}H_B[\eta_1\varphi]
\right].
$$

The rank-independent constant follows from the weighted path estimate

$$
\sum_{a<b}\frac{|g_a-g_b|^2}{r_{ab}\delta_{ab}^2}
\le\frac{4\zeta(3)}{\rho_0^3}|g|^2,
$$

using $r_{ab}\ge|\delta_{ab}|\ge|a-b|\rho_0$. In particular, this avoids the large unweighted zero-point energy.

By (5),

$$
\boxed{
a_\chi^2\le L^2\left(A\|\eta_1\varphi\|^2+Bq[\eta_1\varphi]\right),}
\tag{13}
$$

where

$$
A=\frac12+\frac{32\beta\zeta(3)}{\rho_0^3}
+\frac{2\beta C_\Omega}{a\rho_0^4},
\qquad
B=\frac{2\beta}{a\rho_0^4},
\qquad a=\frac12.
\tag{14}
$$

All oscillator levels are retained. The local moment argument above justifies (13) on the localized physical spectral vectors and their extension used next.

## Full-fiber low-spectral localization

Here is an explicit slow-collar theorem whose event contains the whole fast fiber. Assume $\Lambda>0$ in (2), and define

$$
w_c^2=8(A/\Lambda+B),\qquad
w_t^2=4/\Lambda.
\tag{15}
$$

Suppose there are slow cutoffs $\chi_0,\ldots,\chi_K$ inside $\Omega$ such that

$$
0\le\chi_j\le1,\qquad
\chi_0=1\ \text{on }D,\qquad
\chi_{j+1}=1\ \text{on }\operatorname{supp}\chi_j,\qquad
|\partial_c\chi_j|\le w_c^{-1}.
\tag{16}
$$

Their supports have positive distance from the slow boundary. A Euclidean slow collar wider than $(K+1)w_c$, with arbitrarily small smoothing slack, supplies such a family. The collar in (16) is an actual distance inside the slow chart, not a bound on the chart's total radius.

For every normalized $\psi\in\operatorname{Ran}\mathbf1_{[0,E]}(H)$,

$$
\boxed{
\Pr_\psi\{c\in D\}
\le
\frac{T}{\sqrt{2\Lambda}}
\left[
\frac{1+4M/\rho_0^2}{w_c^2}+\frac1{w_t^2}
\right]
\exp\!\left(2T\sqrt{2E}\right)4^{-K},
\qquad
T=(K+2)w_t.}
\tag{17}
$$

The event in (17) places no restriction on $z$. All constants in $M$ are explicit in (11)–(12).

To prove it for a spectral vector, use the elliptic extension

$$
F(t)=\cosh(t\sqrt{2H})\psi,\qquad
\left(H-\frac12\partial_t^2\right)F=0,\qquad
\|F(t)\|\le e^{|t|\sqrt{2E}}.
$$

Each $F(t)$ remains in the same low spectral subspace, so (12) applies with its norm squared as a factor. Choose time cutoffs $\zeta_j$ equal to one on $|t|\le(j+1)w_t$, supported in $|t|\le(j+2)w_t$, and with $|\zeta_j'|\le w_t^{-1}$. Set $\theta_j(c,t)=\chi_j(c)\zeta_j(t)$ and let

$$
Q_j=q_{\mathrm{ext}}[\theta_jF],
\qquad
q_{\mathrm{ext}}=q+\frac12\|\partial_t\cdot\|^2.
$$

The extension equation and exact IMS give

$$
Q_j=\frac12\int
\left(|\nabla_{\mathrm{phys}}\theta_j|^2+|\partial_t\theta_j|^2\right)|F|^2.
$$

Apply (13), use $q_{\mathrm{ext}}\ge\Lambda\|\cdot\|^2$ on spatially localized sections, and retain the positive time derivative. Then, for $j<K$,

$$
Q_j\le
\left[
\frac{A/w_c^2+1/(2w_t^2)}{\Lambda}
+\frac{B}{w_c^2}
\right]Q_{j+1}
=\frac14Q_{j+1}.
\tag{18}
$$

The Hilbert-valued one-dimensional trace inequality gives

$$
\|\chi_0\psi\|^2
\le\frac{Q_0}{\sqrt{2\Lambda}}.
$$

Indeed, $\|f(0)\|^2\le\|f\|_{L^2}\|f'\|_{L^2}$ and
$q_{\mathrm{ext}}[f]\ge\Lambda\|f\|^2+\|f'\|^2/2$. Finally, use (9), the uniform moment (12), and the time support of $\theta_K$ to obtain

$$
Q_K\le
T e^{2T\sqrt{2E}}
\left[w_c^{-2}(1+4M/\rho_0^2)+w_t^{-2}\right].
$$

Together with (18), this proves (17). This argument does not replace the spectral IMS term by $E\|\chi\psi\|^2$, which would be invalid for a general spectral vector.

For an exact eigenvector one can omit the extension: (13) gives the direct form recurrence

$$
q[\chi_j\psi]
\le
\frac{L^2(A/\Lambda+B)}{1-\varepsilon/\Lambda}
q[\chi_{j+1}\psi].
$$

The extension supplies a uniform conclusion for the entire spectral subspace.

## A usable sufficient regime

Take $\kappa\asymp N$, $\tau^2\asymp N^{-3}$ with cone constants fixed, $E=b/(2N)$, and assume

$$
\rho_0^3\gtrsim N(\log N)^2,\qquad
\rho_0^3\le cN^4
$$

for a sufficiently small fixed $c$. Then $\Lambda\asymp N^4/\rho_0^2$, $A\asymp1$, $B\asymp\rho_0^{-4}$, and

$$
w_c\asymp
\max\left\{\frac{\rho_0}{N^2},\rho_0^{-2}\right\}.
$$

For a slow core with a genuine collar of width comparable to $\tau\rho_0$,

$$
K\asymp
\min\left\{\sqrt N,\frac{\rho_0^3}{N^{3/2}}\right\}.
\tag{19}
$$

If the longitudinal cutoff parameters, $W$, and $\rho_0$ have polynomial rank dependence, the prefactor in (17) is polynomial in $N$ and $K$. Since $E/\Lambda\to0$, the time-growth factor is negligible compared with $4^{-K}$. Therefore

$$
\boxed{
\frac{1}{\log N}
\min\left\{\sqrt N,\frac{\rho_0^3}{N^{3/2}}\right\}
\longrightarrow\infty
\quad\Longrightarrow\quad
\sup_{\substack{\psi\in\operatorname{Ran}\mathbf1_{[0,b/(2N)]}(H)\\\|\psi\|=1}}
\Pr_\psi\{c\in D\}\longrightarrow0.}
\tag{20}
$$

For example, the sufficient condition $\rho_0^3\gg N^{3/2}\log N$, within the upper gap range, gives an actual whole-fast-fiber exclusion of the smaller slow cone. At the smaller complement-gap scale $\rho_0^3\asymp N(\log N)^2$, equation (1) still suppresses deep physical cores, but the present full-fiber moment iteration does not guarantee enough slow layers.

These conclusions concern controlled narrow scalar cones. They do not show that such cones capture all exterior norm, and they do not address collision charts or the natural-radius noncommuting core. The new conclusion is physical low-spectral localization within the stated collars, with the boundary source and the full fast metric accounted for.
