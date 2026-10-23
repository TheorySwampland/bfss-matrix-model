# Complete component-current Wick influence

## Result

The exact Gaussian integration of one BFSS spatial matrix component retains every chronological fermion insertion and every crossing Wick pairing. The actual component currents have the sharp rank-independent variance $320/3$. An ancillary-index contraction proof controls all pairings without a color or Fock dimension multiplier.

The result also handles the genuine killed-domain indicator. It remains inside the conditional Gaussian average; operator Cauchy–Schwarz and a doubled chronological contour give a bound involving its actual conditional survival probability. The deterministic mean-path propagator remains a full-Fock chronological operator. No instantaneous scalar free energy replaces it.

For the positive bosonic conditional Gaussian, the fluctuation debit is of order $t^3d$, at every fixed native time. The complementary [native chronological component heat](core-component-chronological-heat.md) supplies the actual Gaussian mean, its color cap, the interaction-picture amplification and the complete endpoint/domain trace. It also compares this debit with the actual bosonic determinant gain at small native time on the captured source. An explicit fourth-order calculation below shows a chronological correction omitted by replacing the Wick series with an ordinary current-covariance exponential.

This is a batch-82 internal derivation, pending independent review. The exact own-unit entry was read in full. The accepted quadratic-Majorana convention is the one in [the thermal path calculation](core-thermal-path-entropy.md). No physical fermion sector, ordinary child or source covariance is discarded.

## Complete component current and its exact variance

The accepted color representation and Casimir normalization are those of [the fermion representation](core-casimir-spectral-transfer.md), equation (20), and [the full cut bound](core-band-kinetic-capacity.md), equations (D2)–(D4). The argument below applies the same exterior-weight calculation to the two actual half-spinor factors.

Use $Q(G)=\frac14\sum_{p,q}c_pG_{pq}c_q$, with $\{c_p,c_q\}=2\delta_{pq}$, and $\delta=(Nd)^{-1/2}$, $d=N^2-1$. For trace-orthonormal traceless Hermitian $t_a$, put $D_a=\operatorname{ad}_{t_a}$ and

$$
J_a=Q(2\delta\gamma_9\otimes D_a),\qquad
K_a^\pm=Q(P_\pm\otimes D_a),\qquad
P_\pm=(I\pm\gamma_9)/2.
\tag{1}
$$

The two eight-dimensional real spinor eigenspaces produce two commuting even color actions on the complete factorization $\mathcal F=\mathcal F_+\otimes\mathcal F_-$. Pairing their eight real adjoint fermions into four complex families gives

$$
\mathcal F_\pm\simeq\Lambda(\mathbb C^4\otimes\mathfrak{sl}_N(\mathbb C)),
\qquad
J_a=2\delta(K_a^+-K_a^-),\qquad K_a=K_a^++K_a^-.
\tag{2}
$$

This is a proof polarization, not a selection of physical spinor or fermion states. Every actual Fock state remains. The trace correction to each spin lift vanishes because every color generator is traceless.

Write $[t_a,t_b]=if_{ab}^{\ \ c}t_c$. The exact CAR commutator $[Q(G),Q(H)]=Q([G,H])$ gives

$$
[K_a,K_b]=if_{ab}^{\ \ c}K_c,
\qquad [K_a,J_b]=if_{ab}^{\ \ c}J_c,
\qquad [J_a,J_b]=4i\delta^2f_{ab}^{\ \ c}K_c.
\tag{3}
$$

With roots of squared length two and $\rho_i=(N+1-2i)/2$, every dominant weight of $\mathcal F_\pm$ is dominated by $8\rho$: at most four copies of each positive root can occur. The wedge of all positive-root vectors in all four copies realizes the highest weight $8\rho$. Thus the exact largest half-factor Casimir is

$$
C_\pm:=\sum_a(K_a^\pm)^2\le c(8\rho)I
=\frac{20}{3}Nd\,I,
\qquad \|\rho\|^2=\frac{Nd}{12}.
\tag{4}
$$

For the upper bound, if $\lambda\le8\rho$ is dominant, then $8\rho-\lambda$ is a nonnegative sum of simple roots and $c(8\rho)-c(\lambda)=\langle8\rho-\lambda,10\rho+\lambda\rangle\ge0$.

Consequently the full component-current variance satisfies

$$
\boxed{
V_J:=\sum_aJ_a^2
=4\delta^2\bigl[2(C_++C_-)-C_{\rm tot}\bigr]
\le\frac{320}{3}I,
\qquad C_{\rm tot}=\sum_aK_a^2\ge0.
}
\tag{5}
$$

This coefficient is attained. The representation $V_{8\rho}$ is self-dual, so $V_{8\rho}\otimes V_{8\rho}$ contains a diagonal color singlet. On that singlet $C_{\rm tot}=0$ and both half Casimirs equal their maxima. Therefore $\|V_J\|=320/3$ at every $N\ge2$. In particular, imposing a fermion color singlet alone would not make these component fluctuations vanish; the actual physical Gauss condition is not used to delete $J$.

## Crossing Wick contractions without a dimension factor

Let $J_1,\ldots,J_q$ be bounded self-adjoint matrices and $v=\|\sum_aJ_a^2\|$. For any word of $2m$ current insertions, any pairing of its positions, any deterministic operators between them, and a scalar Kronecker contraction of the paired indices,

$$
\left\|\sum_{\text{paired indices}}
T_0J_{a_1}T_1\cdots J_{a_{2m}}T_{2m}\right\|
\le v^m\prod_{j=0}^{2m}\|T_j\|.
\tag{6}
$$

There is no noncrossing restriction. To prove this, read the word from right to left. At the first occurrence of a pair index, open an ancillary copy of $\ell^2(\{1,\ldots,q\})$ with the column map

$$
\mathcal V f=\sum_aJ_af\otimes e_a,
\qquad \|\mathcal V\|=\sqrt v.
\tag{7}
$$

At the second occurrence, close that same ancillary index using $\mathcal V^*$, acting on the physical factor and that ancillary factor. Permute ancillary factors unitarily when needed. Every inserted deterministic operator acts only on the physical factor. This constructs exactly the paired word; its $2m$ opening/closing maps each cost $\sqrt v$. If a pair has a color covariance matrix $C_{ab}$ instead of $\delta_{ab}$, insert $C$ or its transpose on that ancillary wire. The additional cost is at most $\|C\|$. This also handles all crossing pairings.

## Conditional positive quadratic covariance

Let the removed component, after retaining its exact nonnegative bosonic quadratic action, have centered covariance

$$
C_B(u,v)=\frac{2t}{d}\,G_B(u,v),
\qquad
G_B=(-\partial_u^2+4t^2B_u)_{\rm Dir}^{-1},
\qquad B_u\ge0.
\tag{8}
$$

Then the pointwise matrix kernel obeys

$$
\boxed{\|G_B(u,v)\|\le G_0(u,v)=\min(u,v)-uv.}
\tag{9}
$$

One direct proof uses the Trotter kernels of the one-dimensional color Schrödinger operator in (8). Every matrix potential factor $e^{-s4t^2B_u}$ is a contraction, while every Dirichlet free kernel is nonnegative. The norm of the full matrix heat kernel is therefore bounded by the free scalar Dirichlet heat kernel. Integrating its nonnegative heat-time parameter from zero to infinity proves (9). Bounded continuous $B_u$ is enough; bounded measurable paths follow by approximation. Thus the covariance bound does not require that $B_u$ commute at different times or have a positive spectral gap.

In particular, with $k_t(u,v)=(2t/d)G_0(u,v)$,

$$
\|C_B(u,v)\|\le k_t(u,v),
\qquad
\int_0^1\!\int_0^1k_t(u,v)\,du\,dv=\frac{t}{6d}.
\tag{10}
$$


## Exact ordered influence and convergence

For a deterministic Hermitian full-Fock background $V_0(u)$ and the same centered Gaussian field, let

$$
U_0'(u)=-\beta V_0(u)U_0(u),\qquad U_0(0)=I,
\qquad A_a(u)=U_0(u)^{-1}J_aU_0(u),
\qquad
\mathcal U_\zeta=U_0(1)W_\zeta,
\quad
W_\zeta=\mathcal T\exp\left[-\beta\int_0^1A_a(u)\zeta_a(u)\,du\right].
\tag{11}
$$

Repeated color indices in the last integral are summed. Write $\Delta_{2m}=\{1>u_1>\cdots>u_{2m}>0\}$ and let $\mathfrak P_{2m}$ be all pairings. The exact uncut influence is

$$
\boxed{
\begin{aligned}
\mathbb EW_\zeta
={}&I+\sum_{m\ge1}\beta^{2m}\int_{\Delta_{2m}}
\sum_{\pi\in\mathfrak P_{2m}}
\sum_{a_1,\ldots,a_{2m}}
\prod_{\{r,s\}\in\pi}C_{B,a_ra_s}(u_r,u_s)\\
&\hspace{38mm}\times A_{a_1}(u_1)\cdots A_{a_{2m}}(u_{2m})
\,du_1\cdots du_{2m}.
\end{aligned}
}
\tag{12}
$$

Every individual current stays in its global chronological position. Formula (12) is not the ordinary exponential of a bilocal quadratic-current operator: bilocal vertices cannot be ordered independently of their individual ends. Odd Gaussian moments vanish only for this uncut expectation. A killed indicator is handled separately below and is not inserted into the Wick pairing rule.

At fixed rank and finite time, the Dyson series may be integrated term by term. The currents and deterministic propagators are bounded. The Gaussian field has trace-class covariance and finite exponential moments of a sufficiently small multiple of its squared $L^2$ norm. Young's inequality therefore gives $\mathbb E\exp(c\int|\zeta(u)|du)<\infty$ for every finite $c$, dominating the absolute Dyson series. Finite Gaussian-mode approximation then proves (12) and its limit. The pairing estimates below additionally give absolute operator-norm convergence with the stated rank dependence.

## All-time chronological norm envelope

Let $V_0(u)$ be the deterministic Hermitian full-Fock background, including the exact Gaussian mean path. Keep its chronological propagators in the Dyson expansion, and define

$$
\mathcal U_\zeta
=\mathcal T\exp\left[-\beta\int_0^1
\left(V_0(u)+\sum_aJ_a\zeta_a(u)\right)du\right],
\qquad\beta=td.
\tag{13}
$$

For the uncut centered Gaussian field with covariance (8), the exact averaged Dyson series contains only even terms. Apply (6) to each Wick pairing, with the pair-wire costs in (10). The product of all deterministic interval-propagator norms is at most $\exp(\beta\int_0^1\|V_0(u)\|du)$, independently of the insertion count. The sum over all pairings is symmetric in the $2m$ times, so its ordered-simplex integral is $1/(2m)!$ times its cube integral. Consequently

$$
\begin{aligned}
\|\mathbb E\mathcal U_\zeta\|
&\le e^{\beta\int\|V_0\|}
\sum_{m\ge0}\frac{1}{m!}
\left(\frac{v\beta^2}{2}\int\!\!\int k_t\right)^m\\
&\le\boxed{
\exp\left[\beta\int_0^1\|V_0(u)\|du+
\frac{80}{9}t^3d\right].}
\end{aligned}
\tag{14}
$$

The same proof after removing the zero-insertion term gives

$$
\|\mathbb E\mathcal U_\zeta-\mathcal U_0\|
\le e^{\beta\int\|V_0\|}
\left(e^{(80/9)t^3d}-1\right).
\tag{15}
$$

The bounds hold for every $t>0$. Unlike the scalar negative-quadratic tilt, the conditioned bosonic Gaussian is positive at every time; there is no inverted-oscillator time threshold. The exact averaged Dyson series retains every full-Fock background propagator and every crossing contraction. The last norm estimate is only an envelope, not an asserted negative-pressure or relative trace bound.

An actual killed-domain indicator changes the Gaussian moments. Equations (14)–(15) apply to the uncut Gaussian average itself, not to a signed chronological trace after silently deleting that indicator. The indicator must remain inside the conditional expectation, or an explicitly bounded exit remainder must be supplied. Gaussian averaging does not turn the matrix chronological exponential into the ordinary exponential of a quadratic current covariance.


## Killed average and the doubled contour

There is a useful abstract version for an interaction-picture current family $A_a(u)$, which need not be self-adjoint. Suppose both row and column bounds hold:

$$
\left\|\sum_a A_a(u)^*A_a(u)\right\|\le\rho^2,
\qquad
\left\|\sum_a A_a(u)A_a(u)^*\right\|\le\rho^2.
\tag{16}
$$

The ancillary proof applies unchanged, with openings and closings using the respective column and row maps. For $W=\mathcal T\exp[-\beta\int A_a(u)\zeta_a(u)du]$, put $\kappa_\rho=\rho^2t^3d/12$. Then $\|\mathbb EW\|\le e^{\kappa_\rho}$. The product $W^*W$ is the same ordered series on a contour consisting of two copies of the interval, with currents $A_a^*$ on one copy and $A_a$ on the other. Its covariance double integral is four times that of one interval, so

$$
\|\mathbb E(W^*W)\|\le e^{4\kappa_\rho}.
\tag{17}
$$

Let $0\le K(\zeta)\le1$ be any actual killed-path weight and $p=\mathbb EK$. For each vector $f$, vector-valued Cauchy–Schwarz gives $\|\mathbb E(KWf)\|^2\le p\,\mathbb E(K\|Wf\|^2)\le p\langle f,\mathbb E(W^*W)f\rangle$. Hence

$$
\boxed{
\|\mathbb E(KW)\|\le e^{2\kappa_\rho}\sqrt p.}
\tag{18}
$$

No independence between $K$ and the field is used. If the actual fermion propagator is $T=U_0W$ with deterministic $U_0$, then $\|\mathbb E(KT)\|_1\le\|U_0\|_1e^{2\kappa_\rho}\sqrt p$. This is a legitimate norm upper bound for the killed average, rather than deletion of a cutoff from a signed chronological trace. A separately proved interaction-picture bound $\rho^2\le(320/3)C(L)^2$ gives $\kappa_\rho\le(80/9)C(L)^2t^3d$. The estimate makes no claim that this positive fluctuation debit is below the actual bosonic determinant gain.

## Actual interaction-picture constant

For the genuine mean path in the companion native theorem, both interaction-picture row and column variances obey (16) with

$$
\boxed{
\rho^2\le\frac{320}{3}C(L)^2,
\qquad C(L)=1+9Le^{4L},
\qquad L=12\sqrt2\,tM_0,
\qquad
\kappa_\rho\le\frac{80}{9}C(L)^2t^3d.
}
\tag{19}
$$

Here $M_0/\sqrt N$ is the original actual color cap. The companion proof uses the positive bosonic mean channel, followed by a Fourier representation of the complex-orthogonal one-particle similarity as a signed integral of real-orthogonal similarities. Their full-Fock implementations are unitary, so the estimate applies to the combined current row and column rather than to each current separately. No Fock-space norm of the nonunitary similarity is substituted for $C(L)$.

Consequently the actual killed conditional trace satisfies

$$
\boxed{
\left|\operatorname{Tr}_{\mathcal F}\mathbb E(K\mathcal U_\zeta)\right|
\le\|U_0(1)\|_1\sqrt{\mathbb EK}
\exp\left[\frac{160}{9}C(L)^2t^3d\right].
}
\tag{20}
$$

This retains the exact chronological trace norm of the deterministic mean-path evolution and the exact killed probability. That trace norm may itself carry the previously proved thermal-memory loss. Equation (20) does not assume that it equals its trace or an instantaneous Fock trace.

## An explicit chronological coefficient

The ordinary-exponential substitution already fails in a concrete limiting component calculation. Set the retained path and endpoint to zero, so $B=0$, $V_0=0$, and let $\zeta$ be the free component bridge with covariance $(2t/d)G_0$. Introduce an amplitude parameter $\lambda$ and write $\tau$ for normalized full-Fock trace. The second-order term agrees with

$$
\tau\exp\left(\lambda^2\frac{t^3d}{12}V_J\right),
\qquad V_J=\sum_aJ_a^2.
\tag{21}
$$

At fourth order, the adjacent and nested pairings have trace $\tau(V_J^2)$, but the crossing pairing has a deficit. For self-adjoint currents,

$$
\sum_{a,b}\tau(J_aJ_bJ_aJ_b)
=\tau(V_J^2)-\frac12\sum_{a,b}
\tau\bigl([J_a,J_b]^*[J_a,J_b]\bigr),
\qquad
\boxed{\sum_{a,b}\tau\bigl([J_a,J_b]^*[J_a,J_b]\bigr)=\frac{128}{d}.}
\tag{22}
$$

For the last identity use (3), $\sum_{a,b}f_{ab}^{\ c}f_{ab}^{\ e}=2N\delta_{ce}$, and the uniform Clifford identity $\tau(Q(G)Q(H))=\operatorname{Tr}(GH)/8$. Since $\operatorname{Tr}(I_{16}\otimes D_cD_e)=32N\delta_{ce}$, one obtains $\tau(K_cK_e)=4N\delta_{ce}$ and then (22).

The positive crossing time integral is elementary:

$$
\begin{aligned}
\int_{\Delta_4}G_0(u_1,u_3)G_0(u_2,u_4)\,du
&=\int_{\Delta_4}u_3u_4(1-u_1)(1-u_2)\,du
=\frac1{4480},\\
\beta^4\int_{\Delta_4}C_B(u_1,u_3)C_B(u_2,u_4)\,du
&=\frac{t^6d^2}{1120}.
\end{aligned}
\tag{23}
$$

The scalar covariance is understood in the last line. The sum of all three pairing integrals equals the fourth-order coefficient of the ordinary exponential in (21). Equations (22)–(23) therefore give the exact finite-rank expansion

$$
\boxed{
\tau\mathbb E\mathcal T
\exp\left[-\lambda\beta\int_0^1J_a\zeta_a(u)\,du\right]
-\tau\exp\left(\lambda^2\frac{t^3d}{12}V_J\right)
=-\frac{2}{35}\lambda^4t^6d+O_{N,t}(\lambda^6).
}
\tag{24}
$$

This is a Taylor coefficient of the actual full-Fock current algebra and the free conditional bridge. It is not a rank-uniform finite-amplitude gain, a positive-probability capture assertion for the retained path, or a physical spectral conclusion. It demonstrates explicitly why the chronological pairing data can contain an extensive loss that an ordinary covariance exponential omits.

## Scope and provenance

The theorem retains the complete Gaussian chronological influence, supplies a sharp actual current variance, and makes its domain indicator legal through a doubled-contour estimate. Its norm envelope has a positive fluctuation cost and does not prove a small total heat trace. The native source and all endpoint and auxiliary factors are retained in the complementary component-heat theorem; no extra source capture is asserted here.

The Casimir and ancillary-contraction derivations were developed with a focused helper and read in full. The new ordered series, interaction-picture interface, killed-average treatment and explicit crossing coefficient are analytic. No numerical spectrum, external premise, unchanged certificate rerun, other research unit, forum or AGENTS2.md was used. No metadata file or old proof was changed. The original increasing-rank finite-mass point-spectrum question remains unresolved, and all new conclusions await independent review.
