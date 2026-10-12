# Near-threshold radiation entry

Date: 2026-10-12. Status: new uniform opening estimate and convergent entry expansion for the actual exterior BFSS reduction in [global exterior Feshbach reduction](global-exterior-feshbach.md). No numerical matrix element or nonvanishing coefficient is established. This is mathematical exploration, not an independent review.

## Result

Fix one of the finite ordinary reducing sums with third row greater than four covered by the global reduction. Let $\tau$ be its lowest admitted internal channel threshold and put

$$
E=\tau+\frac{k^2}{2},\qquad k>0.
$$

Choose a finite retained internal window and a sufficiently large, fixed Dirichlet interface radius $R$. Restrict $k$ so that $kR\le1$ and every higher retained internal energy remains separated from $E$ by a fixed positive gap. All channels with internal energy $\tau$ open together with wave number $k$; all higher retained channels remain closed. No higher channel is discarded in the formulas below.

For $1<s<5/4$, the actual free channel inverse and the flux-normalized free radiation map obey

$$
\boxed{
\|G_0^+(k)\|_{Y_s\to X_{-s}^0}
\le C_sR^{2-2s},\qquad
\|L(k)\|_{Y_s\to\mathbb C^{m_\tau}}
\le C_s k^{s-1}.
}
\tag{1}
$$

The spaces and zero-trace convention are those of [distorted exterior matching](distorted-exterior-matching.md). Constants are uniform as $k\downarrow0$, with the finite channel list and closed-channel gaps fixed. This supplies the opening uniformity not contained in an estimate whose constant is allowed to depend on a positive open wave number.

Write $V_E$ for the actual nonlocal, energy-dependent Feshbach interaction. Its established Dirichlet estimate gives

$$
\|V_EG_0^+(k)\|_{Y_s\to Y_s}
\le q_R:=C_sR^{-1/2}<1.
\tag{2}
$$

For any actual complementary-eliminated collar source $j(E)$, define

$$
T^{(N)}(k)j
=L(k)\sum_{n=0}^{N}[-V_EG_0^+(k)]^n j.
$$

Its error relative to the exact distorted radiation is

$$
\boxed{
\left\|T(k)j-T^{(N)}(k)j\right\|
\le C_s k^{s-1}
\frac{q_R^{N+1}}{1-q_R}\,\|j\|_{Y_s}.
}
\tag{3}
$$

This is an a priori error bound for entries built from the actual BFSS operator. It becomes a numerical certificate only when the stated norms and matrix elements have been bounded or evaluated. It does not itself prove that an entry is nonzero.

## Uniform free kernel

In a threshold channel of harmonic degree $\ell$, put $\alpha=\ell+4$ and $\nu=\alpha-1/2$. The radial energy operator is

$$
-\frac12\partial_r^2+\frac{\alpha(\alpha-1)}{2r^2}-\frac{k^2}{2}.
$$

Its outgoing Dirichlet Green kernel is

$$
G_{\ell,R}^+(k;r,t)
=i\pi\sqrt{rt}\left[
J_\nu(kr_<)H_\nu^{(1)}(kr_>)
-\frac{J_\nu(kR)}{H_\nu^{(1)}(kR)}
H_\nu^{(1)}(kr)H_\nu^{(1)}(kt)
\right].
\tag{4}
$$

The Wronskian of $\sqrt rJ_\nu(kr)$ and $\sqrt rH_\nu^{(1)}(kr)$ is $2i/\pi$; the derivative jump for $-\partial_r^2/2$ gives the factor in (4). The small-argument bounds $J_\nu(x)=O(x^\nu)$, $H_\nu^{(1)}(x)=O(x^{-\nu})$, and the large-argument bounds $J_\nu(x),H_\nu^{(1)}(x)=O(x^{-1/2})$ give the following uniform kernel estimates:

$$
|G_{\ell,R}^+(k;r,t)|\le C
\begin{cases}
r_<^\alpha r_>^{1-\alpha},& r,t\le k^{-1},\\
k^{\alpha-1}r_<^\alpha,&r_<\le k^{-1}\le r_>,\\
k^{-1},&r,t\ge k^{-1}.
\end{cases}
\tag{5}
$$

The boundary correction in (4) has the same bounds because $|J_\nu(kR)/H_\nu^{(1)}(kR)|\le C(kR)^{2\nu}$. For the first region, the square of the weighted Hilbert-Schmidt norm is at most

$$
C\int_R^\infty r^{2\alpha-2s}
\int_r^\infty t^{2-2\alpha-2s}\,dt\,dr
\le C_sR^{4-4s}.
$$

For the second and third regions it is at most $C_sk^{4s-4}$. For example, the second region gives

$$
Ck^{2\alpha-2}
\int_R^{1/k}r^{2\alpha-2s}\,dr
\int_{1/k}^\infty t^{-2s}\,dt
\le C_sk^{4s-4}.
$$

Since $kR\le1$ and $s>1$, these contributions are bounded by $C_sR^{4-4s}$. A kernel derivative introduces $O(r^{-1})$ in the small-argument region or $O(k)$ in the large-argument region. For $R\ge1$ and $k\le1$, the corresponding weighted derivative estimates are no larger. The mixed derivative also includes the bounded diagonal multiplication term from the Green jump. Writing a form-dual source as $g=g_0+\partial_rg_1$ therefore proves the first estimate in (1) in the stated graph spaces.

Every retained closed channel has a fixed gap $\kappa_a^2/2=e_a-E>0$. Its Dirichlet Green kernel and derivative kernels decrease exponentially in $|r-t|$, with constants uniform in the prescribed energy interval. Weighted Schur integration gives $\|G_{0,a}^{\rm c}\|_{Y_s\to X_{-s}^0}\le C_sR^{-2s}$, so the closed block satisfies the stronger estimate and does not change (1).

## Flux-normalized row

Let $h_{\ell,k}^+(r)$ be the outgoing free solution normalized by $h_{\ell,k}^+(r)\sim e^{ikr}$, and let $\phi_{\ell,k}$ be the real Dirichlet solution with $\phi_{\ell,k}(R)=0$ and $\phi_{\ell,k}'(R)=1$. For an open channel $a$, its free outgoing amplitude and flux-normalized row are

$$
a_a(g)=\frac{2}{h_{a,k}^+(R)}\langle\phi_{a,k},g_a\rangle,
\qquad
L_a(k)g=\sqrt{\frac k2}\,a_a(g).
\tag{6}
$$

Thus the row is the weighted pairing with

$$
\eta_{a,k}
=\frac{\sqrt{2k}}{\overline{h_{a,k}^+(R)}}\phi_{a,k}.
$$

Equation (5), or the same Bessel bounds applied to (6), gives

$$
|\eta_{a,k}(r)|\le C
\begin{cases}
k^{\alpha-1/2}r^\alpha,&R\le r\le k^{-1},\\
k^{-1/2},&r\ge k^{-1}.
\end{cases}
\tag{7}
$$

Its derivative has bounds $Ck^{\alpha-1/2}r^{\alpha-1}$ and $Ck^{1/2}$ in the two regions. Consequently

$$
\|\eta_{a,k}\|_{X_{-s}}^2
\le C_s\left[
k^{2\alpha-1}\int_R^{1/k}r^{2\alpha-2s}\,dr
+k^{-1}\int_{1/k}^\infty r^{-2s}\,dr
\right]
\le C_sk^{2s-2}.
\tag{8}
$$

The derivative terms satisfy a stronger bound. Since $\eta_{a,k}$ has zero trace, it pairs with $Y_s$ without an uncontrolled boundary term. Summing over the finitely many threshold channels proves the second estimate in (1).

## Actual source and mixing entry

Use the exact physical reconstruction notation

$$
\mathcal T_E=\mathcal I-\mathcal R_Eb,
\qquad
\mathcal T_E^*s=\mathcal I^*s-b^*\mathcal R_EQ_{\rm c}s.
$$

For a fixed smooth physical interface datum $\sigma$, choose a compact physical collar extension $e_\sigma$. Its outgoing Poisson solution is obtained from the physical source

$$
s_\sigma(E)=-(H_{\rm ext}-E)e_\sigma,
\qquad
j_\sigma(E)=\mathcal T_E^*s_\sigma(E).
\tag{9}
$$

The source before elimination has compact support. The actual eliminated source $j_\sigma$ generally does not, but the gapped complementary inverse gives it every prescribed finite radial source weight. For a fixed smooth datum, its $Y_s$ norm is bounded as $E\downarrow\tau$. No uniform small bound on the unrestricted collar interaction is needed. The fixed-radius dependence is retained in $\|j_\sigma\|_{Y_s}$.

Writing $u=G_E^+j$ and $h=j-V_Eu$ gives

$$
h=(I+V_EG_0^+)^{-1}j,
\qquad
T(k)j=L(k)(I+V_EG_0^+)^{-1}j.
\tag{10}
$$

Equations (1), (2), and the geometric-series remainder prove (3). In particular the direct contribution and the first interaction contribution to row $a$ are

$$
L_a(k)j_\sigma
-L_a(k)V_EG_0^+(k)j_\sigma.
\tag{11}
$$

Resolving the finite channel index makes the actual first mixing overlap explicit:

$$
-\sum_c L_a(k)(V_E)_{ac}G_{0,c}^+(k)(j_\sigma)_c.
\tag{12}
$$

For $a\ne c$, the interaction entry is the exact Feshbach form

$$
(V_E)_{ac}
=\mathcal I_a^*H_{\rm ext}\mathcal I_c
-b_a^*\mathcal R_Eb_c.
\tag{13}
$$

The retained kinetic and internal operator is channel diagonal and hence contributes no off-diagonal term in (13). The bracket is kept as the actual combined form; its cancellation must not be estimated by replacing the complementary inverse with an unspecified potential. The sum in (12) includes closed $c$, using their massive Green inverse. Also, the actual source $(j_\sigma)_a$ can already be nonzero: the first term in (11) must not be silently omitted merely because a boundary column has been named after another channel.

For a computed entry, $|T_a^{(N)}j_\sigma|$ greater than the right side of (3) would certify that the exact entry is nonzero. Neither the required overlap nor a numerical constant establishing that inequality has been evaluated here. Applying these rows to the exact finite boundary lifts in [finite core radiation matrix](finite-core-radiation-matrix.md) gives entries of its radiation matrix; estimates for any energy-dependent lift remain part of that application.

## Limit of the threshold law

The bound established here is $T(k)j=O(k^{s-1})$ for every fixed $1<s<5/4$, equivalently $O(k^{1/4-\varepsilon})$ for any fixed sufficiently small $\varepsilon>0$. It is not the stronger channelwise Wigner law $k^{\ell+7/2}$.

For a compact source in the free problem, the small-argument Bessel expansion does yield the stronger power: the flux row divided by $k^{\ell+7/2}$ tends locally to a multiple of the growing zero-energy Dirichlet harmonic $r^{\ell+4}-R^{2\ell+7}r^{-\ell-3}$. That function is not a bounded functional on $Y_s$ for the weights used above. Pairing it absolutely with a general form-dual source requires a weight greater than $\ell+9/2$. The actual positive-energy residual $j-V_EG_E^+j$ has only the presently controlled global scattering weights, and a nonzero outgoing component makes its long radial tail relevant.

Thus the uniform norm estimate and the actual $r^{-5/2}$ interaction bound do not justify interchanging the zero-energy growing-test limit with the full source pairing. A sharper threshold multipole matching estimate or an explicitly controlled tail expansion would be needed to identify a Wigner coefficient of the full BFSS radiation entry. No such coefficient, nonzero coupling, or radiation-map injectivity is inferred from (3). The completed result is the uniform opening inverse, the flux-row bound, and the convergent expansion (10) with its actual mixing term and explicit remainder.
