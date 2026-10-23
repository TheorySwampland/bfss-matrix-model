# Induced action after a spatial component is integrated

## Result

The exact positive Gaussian integration of one spatial matrix component does not leave the same Gaussian problem for the next component. The first Green operator, determinant and endpoint mean all depend on the next component path. Their exact derivatives produce nonlocal terms. In particular, an actual BFSS commuting retained path within the captured annulus gives a strictly negative quartic coefficient in the induced bosonic action; before killing, this coefficient is extensive in the color dimension. The nonquadratic dependence persists with the genuine killed indicator in a finite native product domain.

This is an obstruction to reapplying the positive-quadratic component formula with its first determinant or mean held fixed. It does not rule out every iterative estimate or prove a spectral conclusion. The [simultaneous spatial-block comparison](core-spatial-block-chronological-heat.md) avoids this particular recursion by conditioning on an entire selected block at once and retaining its internal quartic action in the conditional weight.

These batch-83 statements are pending independent review. The [complete chronological component heat](core-component-chronological-heat.md) is accepted unchanged. No instantaneous fermion trace is substituted for its complete Fock propagator. The exact own-unit entry was reread in full, and the Markdown style skill is applied to this new note.

## First conditional action

Write $y=x_9$, $z=x_8$, and $\eta=(x_1,\ldots,x_7)$. Use the original doubled normalization and the exact first conditional color operator

$$
d=N^2-1,\qquad g_N=d/N,\qquad a_N=d/N^2,\qquad
B_z=g_N\left(\operatorname{ad}_z^2+\sum_{j=1}^7\operatorname{ad}_{\eta_j}^2\right),
\qquad A_z=-\partial_u^2+4t^2B_z,\qquad G_z=A_z^{-1}.
\tag{1}
$$

The inverse has Dirichlet boundary conditions in normalized bridge time $0<u<1$. All inner products and operator traces below include time and the complete real color space. The endpoint of the removed component is denoted by $y_0$, and $m_z$ is the full path with both endpoints $y_0$, solving $A_zm_z=0$ in the interior. Set

$$
\begin{aligned}
S_z[y_0]&=\min_{v(0)=v(1)=y_0}
\left[\frac1{4t}\int_0^1|v'|^2du+t\int_0^1\langle v,B_zv\rangle du\right],\\
\Omega_z[y_0]&=\frac12\log\det\left(I+4t^2G_0^{1/2}B_zG_0^{1/2}\right)+dS_z[y_0],
\qquad G_0=(-\partial_u^2)_{\rm Dir}^{-1}.
\end{aligned}
\tag{2}
$$

The complete first integration is

$$
\mathbb E_Y\left[e^{-td\langle Y,B_zY\rangle}\,\mathcal F(Y,z,\eta)\right]
=e^{-\Omega_z[y_0]}
\mathbb E_{z}\mathcal F(m_z+\zeta_z,z,\eta),
\qquad \operatorname{Cov}(\zeta_z)=\frac{2t}{d}G_z.
\tag{3}
$$

Here the left Gaussian is the original free bridge with endpoint $y_0$. The functional $\mathcal F$ contains the original joint killed indicator, the complete chronological Fock propagator, and every other factor. The subscript on the right expectation records its dependence on the entire retained path $z$; it is not a fixed Gaussian expectation when $z$ is subsequently integrated.

## Exact variation of the determinant and mean

Consider any twice differentiable bounded family $B_\lambda$ of positive color multiplication operators. A dot denotes its parameter derivative. For the corresponding Dirichlet inverse and mean,

$$
\boxed{
\dot G=-4t^2G\dot BG,\qquad
\dot m=-4t^2G\dot Bm,\qquad
\dot\Omega=2t^2\operatorname{Tr}(G\dot B)+td\langle m,\dot Bm\rangle.}
\tag{4}
$$

The derivative of the mean has zero endpoint values. These formulas follow by differentiating the resolvent equation, the boundary-value equation, and the variational action. A second derivative gives the exact susceptibility identity

$$
\boxed{
\begin{aligned}
\ddot\Omega={}&2t^2\operatorname{Tr}(G\ddot B)
+td\langle m,\ddot Bm\rangle\\
&-8t^4\operatorname{Tr}(G\dot BG\dot B)
-8t^3d\langle\dot Bm,G\dot Bm\rangle.
\end{aligned}}
\tag{5}
$$

Both displayed subtractions are nonnegative before their minus signs. Equivalently, with $F_\lambda(Y)=td\langle Y,B_\lambda Y\rangle$ and the tilted Gaussian of (3),

$$
\dot\Omega=\mathbb E_\lambda\dot F_\lambda,
\qquad
\ddot\Omega=\mathbb E_\lambda\ddot F_\lambda
-\operatorname{Var}_\lambda(\dot F_\lambda).
\tag{6}
$$

For a genuine next-component variation $z_\lambda=z+\lambda v$, the input derivatives are

$$
\dot B=g_N\left(\operatorname{ad}_v\operatorname{ad}_{z_\lambda}
+\operatorname{ad}_{z_\lambda}\operatorname{ad}_v\right),
\qquad
\ddot B=2g_N\operatorname{ad}_v^2.
\tag{7}
$$

Thus the original action is quadratic in $z$ before integration, while its induced action contains the exact fluctuation susceptibility in (5). Treating the first Green determinant as independent of $z$ omits this term.

## Strict quartic term on a retained BFSS path

Take a nonzero traceless Hermitian $H$ with $|H|=1$, fix $c>0$, and let $f\in C_c^\infty(0,1;\mathbb R)$ be nonzero. Choose the retained continuous paths

$$
\eta_1(u)=cH,\qquad \eta_2=\cdots=\eta_7=0,
\qquad z_\varepsilon(u)=\varepsilon f(u)H,
\qquad y_0=0.
\tag{8}
$$

Their retained endpoints are independent of $\varepsilon$, and their retained quartic action is exactly zero, since they all commute. The original captured-radius condition holds along them whenever $c>\rho_8$. Their first conditional operator is

$$
B_\varepsilon=B_c+\varepsilon^2C_f,
\qquad B_c=c^2g_N\operatorname{ad}_H^2,
\qquad C_f=g_Nf(u)^2\operatorname{ad}_H^2\ge0,
\qquad G_c=(-\partial_u^2+4t^2B_c)^{-1}.
\tag{9}
$$

Since $y_0=0$, the mean and endpoint action vanish identically. The quotient of the two Fredholm determinants equals $\det(I+4t^2\varepsilon^2G_c^{1/2}C_fG_c^{1/2})$. Expanding it gives

$$
\boxed{
\Omega_\varepsilon[0]-\Omega_0[0]
=2t^2\varepsilon^2\operatorname{Tr}(G_cC_f)
-4t^4\varepsilon^4\operatorname{Tr}(G_cC_fG_cC_f)
+O_N(\varepsilon^6).}
\tag{10}
$$

The quartic coefficient is strictly negative: $G_c^{1/2}C_fG_c^{1/2}$ is a nonzero positive trace-class operator. It is nonlocal in the next component path, since the second trace contains two independent times connected by $G_c(u,v)$.

This term is extensive on an explicit increasing-rank BFSS family. For even $N$, choose

$$
H=N^{-1/2}\operatorname{diag}(I_{N/2},-I_{N/2}),
\qquad |H|=1,\qquad \|H\|_{\rm op}=N^{-1/2}.
\tag{11}
$$

The nonzero part of $g_N\operatorname{ad}_H^2$ is $4a_NI$, with real color multiplicity $r_N=N^2/2=d/(2a_N)$. Its remaining color kernel is retained. Put $G_\omega=(-\partial_u^2+\omega^2)^{-1}_{\rm Dir}$, where $\omega^2=16a_Nt^2c^2$. Then (10) becomes

$$
\boxed{
\begin{aligned}
\Omega_\varepsilon[0]-\Omega_0[0]
={}&4t^2d\,\varepsilon^2\operatorname{Tr}_{u}(G_\omega f^2)\\
&-32t^4a_Nd\,\varepsilon^4
\operatorname{Tr}_{u}(G_\omega f^2G_\omega f^2)
+O_{t,c,f}(d\varepsilon^6).
\end{aligned}}
\tag{12}
$$

The remainder is uniform in even $N$. Indeed $3/4\le a_N<1$, $G_\omega\le G_0$, and the remainder of $\log(1+s)$ after its quadratic Taylor polynomial lies between zero and $s^3/3$ for $s\ge0$. The resulting cubic trace is bounded by a fixed multiple of $\operatorname{Tr}_uG_0^3<\infty$.

There is also a rank-independent lower bound for the magnitude of the quartic coefficient. With $G_{4tc}=(-\partial_u^2+16t^2c^2)^{-1}_{\rm Dir}$,

$$
32t^4a_N\operatorname{Tr}_u(G_\omega f^2G_\omega f^2)
\ge24t^4\operatorname{Tr}_u(G_{4tc}f^2G_{4tc}f^2)>0.
\tag{13}
$$

To justify the trace comparison, conjugate the positive resolvent order $G_\omega\ge G_{4tc}$ by multiplication with $|f|$. For positive compact $A\ge B$, $\operatorname{Tr}(A^2)\ge\operatorname{Tr}(B^2)$. This proves the stated extensive effect without selecting any color modes in the actual integration.

## Genuine finite-domain killing

The nonquadratic effect is not caused by discarding a native boundary. Suppose $\rho_8<\min(R,M_0)$ and choose $\rho_8<c<\min(R,M_0)$. For the balanced $H$ in (11), choose $r,\kappa>0$ so that

$$
c-\kappa>\rho_8,
\qquad
r^2+(c+\kappa)^2+7\kappa^2<\min(R^2,M_0^2).
\tag{14}
$$

Define a bounded open product domain by requiring $|y|<r$, $\|y\|_{\rm op}<r/\sqrt N$; requiring $|\eta_1-cH|<\kappa$, $\|\eta_1-cH\|_{\rm op}<\kappa/\sqrt N$; and requiring the analogous bounds around zero with radius $\kappa$ for each of $z,\eta_2,\ldots,\eta_7$. Every point in this product domain obeys the original radius and color cap, as well as $|\xi|>\rho_8$. Indeed the positive sum of squared matrices is bounded by the sum of their squared operator norms, and (14) controls that sum. This is an admissible domain inside the native geometric envelope, not an assertion that an arbitrary given source domain contains it or that its source has a new lower Gram bound.

For $|\varepsilon|\|f\|_\infty<\kappa$, the retained paths in (8) remain strictly inside their fixed product factors. For this native product domain, the joint killed indicator is therefore exactly the event $K_y$ that the removed-component bridge remains in its fixed $y$ factor. In particular this indicator is independent of $\varepsilon$. Define

$$
\begin{aligned}
Z_{c,D}&=\mathbb E_Y\left[K_y e^{-td\langle Y,B_cY\rangle}\right]>0,\\
d\mu_{c,D}(Y)&=Z_{c,D}^{-1}K_y e^{-td\langle Y,B_cY\rangle}\,d\mu_{\rm free}(Y),
\qquad Q_f(Y)=td\langle Y,C_fY\rangle.
\end{aligned}
\tag{15}
$$

The exact killed effective action obeys

$$
\boxed{
\begin{aligned}
\Omega_{\varepsilon,D}-\Omega_{0,D}
&=-\log\mathbb E_{\mu_{c,D}}e^{-\varepsilon^2Q_f}\\
&=\varepsilon^2\mathbb E_{\mu_{c,D}}Q_f
-\frac{\varepsilon^4}{2}\operatorname{Var}_{\mu_{c,D}}(Q_f)
+O_N(\varepsilon^6),
\qquad \operatorname{Var}_{\mu_{c,D}}(Q_f)>0.
\end{aligned}}
\tag{16}
$$

The variance is strictly positive at every finite rank. The killed tilted bridge gives positive probability to sufficiently small uniform neighborhoods of the zero path and of a smooth, sufficiently small color path supported where $f\ne0$ and not commuting with $H$. Both neighborhoods remain strictly inside the fixed $y$ domain. The continuous functional $Q_f$ has separated values on suitable such neighborhoods. If their probabilities are $p_0,p_1>0$ and their value separation is $q_*>0$, the elementary independent-copy variance identity gives $\operatorname{Var}(Q_f)\ge p_0p_1q_*^2$. No rank-uniform lower bound for these killed probabilities is asserted. Since $Q_f$ is bounded on this finite domain, the local expansion in (16) is justified directly.

The full survival cost remains explicit:

$$
\Omega_{\varepsilon,D}=\Omega_\varepsilon-\log p_\varepsilon,
\qquad
p_\varepsilon=\mathbb E_{\varepsilon}K_y\in(0,1].
\tag{17}
$$

Thus (12) proves extensivity before killing, while (16) proves strict nonquadratic dependence with genuine finite-domain killing. No extensive killed coefficient is inferred from the uncut computation. The selected retained paths are an analytic test of the conditional functional on an admissible domain; no positive probability for a single deterministic retained path, or source mass concentrated near it, is assumed.

## Direction of the failed frozen-action comparison

There is an exact sign statement behind the quartic term. For the uncut or fixed-fiber killed law, let $s=\varepsilon^2\ge0$ and let $\mu_s$ be its additional tilt by $e^{-sQ_f}$. Then

$$
\frac{d\Omega}{ds}=\mathbb E_{\mu_s}Q_f\ge0,
\qquad
\frac{d^2\Omega}{ds^2}=-\operatorname{Var}_{\mu_s}(Q_f)<0,
\qquad
\Omega(s)-\Omega(0)\le s\mathbb E_{\mu_0}Q_f.
\tag{18}
$$

The frozen initial quadratic stiffness is therefore an upper bound on the induced action, hence a lower bound on its heat weight. It cannot be inserted as a lower action bound to obtain a heat upper bound. The true positive determinant can still be bounded by a separate uniform argument; equation (18) identifies the missing correction in an attempted exact Gaussian iteration.

## The earlier mean also changes

For nonzero endpoint $y_0$, the same family (9) has the exact expansions

$$
\begin{aligned}
G_\varepsilon&=G_c-4t^2\varepsilon^2G_cC_fG_c+O(\varepsilon^4),\\
m_\varepsilon&=m_c-4t^2\varepsilon^2G_cC_fm_c+O(\varepsilon^4),\\
\Omega_\varepsilon[y_0]-\Omega_0[y_0]
&=\varepsilon^2\left[2t^2\operatorname{Tr}(G_cC_f)+td\langle m_c,C_fm_c\rangle\right]\\
&\quad-\varepsilon^4\left[4t^4\operatorname{Tr}(G_cC_fG_cC_f)
+4t^3d\langle C_fm_c,G_cC_fm_c\rangle\right]
+O_N(\varepsilon^6).
\end{aligned}
\tag{19}
$$

Each map $y_0\mapsto m_\varepsilon(u)$ remains unital, completely positive and trace preserving, as in the accepted first-component theorem. That pointwise channel property does not make $m_\varepsilon$ affine in the next component path. The order-$\varepsilon^2$ term is nonzero when $C_fm_c\ne0$ and is nonlocal in time.

Consequently the exact full-Fock background left after the first integration has the expansion

$$
2\Phi(m_\varepsilon,z_\varepsilon,\eta)
=2\Phi(m_c,0,\eta)+\varepsilon J_z(fH)
-4t^2\varepsilon^2J_y(G_cC_fm_c)+O(\varepsilon^4),
\tag{20}
$$

where $J_y(v)$ and $J_z(v)$ denote the original linear component currents evaluated on their displayed paths. The quadratic term in (20) is a full-Fock current, not a scalar potential. Holding the first mean propagator fixed would discard it. Moreover the first fluctuation covariance and the joint killed weight also change according to (19) and (17). Keeping each individual mean map completely positive does not remove any of these dependencies.

The exact expression (3), with its full chronological factor, remains valid and can be integrated further as a non-Gaussian conditional integral. What fails is its reidentification with a second copy of the same Gaussian formula using independent centered fluctuations, a fixed first Green determinant and a background linear only in the next component. A different simultaneous comparison can retain these interactions in a common weight, as in the companion spatial-block theorem.

## Scope and provenance

The new result identifies and computes an actual induced interaction, including its sign, rank scale, endpoint-mean response and finite-domain persistence. It supplies no source estimate for the illustrative product subdomain and no new spectral conclusion. The complete Fock chronology and original joint killing are retained in the exact identity; the bosonic calculation is not a replacement of that chronology by scalar instantaneous thermodynamics.

Only the own-unit entry and the stated accepted component results were used. No forum, partner material, other research unit, AGENTS2.md, numerical spectrum or unchanged certificate rerun is a premise. No old proof, metadata or commit was changed.
