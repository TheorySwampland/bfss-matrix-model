# A clipped quadratic dual with actual chronological heat loss

A bounded smooth scalar dual converts the genuine balance-penalized operator into a quadratic-fermion upper heat comparison. It preserves a positive frozen balance gain and enough spatial variation of the modified fermion field to retain an extensive chronological entropy loss. Both gains occur in one estimate on the original native Dirichlet domain and with the original kinetic operator.

The construction does not establish a negative rate for the complete heat trace. The remaining scalar trace can grow exponentially. The global instability of constant nonzero dual fields in [the linear-dual analysis](core-linear-dual-instability.md) also prevents interpreting this comparator as a globally positive Hamiltonian. The present result is a bounded-domain trace estimate with every scalar debit retained.

This batch-82 derivation uses the exact affine form comparison in [the noise representation](core-balance-noise-representation.md), the actual mean and Euler identity in [the two-temperature cover](core-balance-temperature-cover.md), and the complete covariance estimates in [the polar-flow calculation](core-thermal-polar-flow.md). The stopped martingale argument is the one in [the thermal entropy estimate](core-thermal-entropy-anti-concentration.md), with its coefficients re-established below for the nonlinear modified field. New conclusions await independent review.

## Native domain and comparison

Keep the complete Fock module, all original Cartesian coordinates and the actual fields

$$
d=N^2-1,\quad h=d^{-1},\quad \beta=\tau d,\quad \tau>0,
\qquad
\mathscr H_{\kappa,D}=-h^2\Delta_D+2U+2\Phi+\kappa B^2,
\qquad B=\Phi+2U,\quad \kappa>0.
\tag{1}
$$

Let the bounded open domain and its existing native buffer obey

$$
D\subset\{y:r_0\le|y|\le R,\ \operatorname{cap}(y)\le M_0/\sqrt N\},
\qquad
0<r_0\le R,\quad M_0>0,\qquad
|\nabla U|\le L_U.
\tag{2}
$$

Here $\operatorname{cap}(y)$ is the actual homogeneous color cap used in the cited heat estimates. The fixed force bound $L_U$ is the same native buffered bound used in the two-temperature cover; it is independent of rank. The symbol $\tau$ denotes native time throughout this note, rather than that color-cap function.

For any bounded real scalar field $v(y)$, completing the square gives a form inequality on the unchanged native Dirichlet domain:

$$
\begin{aligned}
\kappa B^2&\ge vB-\frac{v^2}{4\kappa},\\
\mathscr H_{\kappa,D}&\ge\mathscr H_{v,D}:=
-h^2\Delta_D+V_v+\Psi_v,\\
V_v&=2(1+v)U-\frac{v^2}{4\kappa},
\qquad \Psi_v=(2+v)\Phi.
\end{aligned}
\tag{3}
$$

All potentials are bounded at each rank on $D$. The two Dirichlet operators are semibounded with compact resolvent and trace-class heat. Eigenvalue monotonicity, rather than exponential operator monotonicity, proves

$$
\operatorname{Tr}e^{-\beta\mathscr H_{\kappa,D}}
\le\operatorname{Tr}e^{-\beta\mathscr H_{v,D}}.
\tag{4}
$$

The chosen field below is gauge invariant. The form comparison therefore also preserves a physical invariant subspace, when present; the full ambient trace continues to upper-bound its heat trace. No energy or nonnegativity assumption on $\mathscr H_v$ is imposed on the source.

## Smooth clipping and frozen gain

Let $\lambda_j(y)\ge0$, $j=1,\ldots,8d$, be all positive-frequency slots, including zeros. Use the exact thermal mean and complete second moment

$$
m(y)=m_\tau(y)=2U(y)-G_\tau(y),\qquad
G_\tau(y)=\frac1{2d}\sum_j\lambda_j\tanh(\tau\lambda_j),
\qquad \frac1d\sum_j\lambda_j^2=16|y|^2.
\tag{5}
$$

Define the frozen free-energy difference for an ordinary real parameter $a$ by

$$
f_y(a)=2aU-\frac{a^2}{4\kappa}
-\frac1\beta\log\frac{
\operatorname{Tr}_{\mathcal F}e^{-\beta(2+a)\Phi}}
{\operatorname{Tr}_{\mathcal F}e^{-2\beta\Phi}},
\qquad
C=\frac1{2\kappa}+4\tau R^2.
\tag{6}
$$

The exact finite-Fock product trace gives $f_y(0)=0$, $f_y'(0)=m(y)$ and

$$
f_y''(a)=-\frac1{2\kappa}
-\beta\operatorname{Var}_{\beta(2+a)}(\Phi)\ge-C,
\qquad
f_y(a)\ge m(y)a-\frac C2a^2.
\tag{7}
$$

Indeed each tilted binary variance is at most $1/4$, including negative real tilts, so $\operatorname{Var}(\Phi)\le4R^2/d$. No Gaussian assertion about the penalty is used.

Choose the smooth clipped field

$$
\boxed{\qquad v(y)=\frac12\tanh\frac{2m(y)}C.\qquad}
\qquad |v|\le\frac12,\quad \operatorname{sgn}v=\operatorname{sgn}m,
\quad C|v|\le|m|.
\tag{8}
$$

For $u\ge0$, $\tanh u\ge u/(1+u)$; for example this is equivalent to $e^{2u}\ge1+2u$. Combining it with (7) proves

$$
\boxed{\quad
f_y(v(y))\ge\frac12|m(y)|\,|v(y)|
\ge\frac{m(y)^2}{2(C+2|m(y)|)}.
\quad}
\tag{9}
$$

In particular, if the actual domain satisfies $|m(y)|\ge A>0$, then

$$
\beta f_y(v(y))\ge d c_{\rm dual},
\qquad
c_{\rm dual}=\frac{\tau A^2}{2(C+2A)}>0.
\tag{10}
$$

The function $x^2/(C+2x)$ is increasing for $x\ge0$. Thus (10) holds uniformly on the whole mismatch domain, not only on the source support.

## A nondegenerate modified coordinate field

Linearity of the original Yukawa field gives an exact expression for the modified field:

$$
F(y)=\alpha(y)y,\qquad \alpha(y)=1+\frac{v(y)}2,
\qquad \frac34\le\alpha\le\frac54,
\qquad \Psi_v(y)=2\Phi(F(y)).
\tag{11}
$$

This is a formula for a potential on the original coordinates. No coordinate change in the kinetic energy or Brownian law is being performed.

The radial derivative $\mathcal D=y\cdot\nabla$ has a useful sign. Write $w_\tau=d\operatorname{Var}_\tau(E)$ for the variance quantity called $v_\tau$ in the two-temperature cover. Its exact Euler identity and $2\tau w_\tau\le G_\tau$ give

$$
\mathcal Dm=4m+3G_\tau-2\tau w_\tau\ge4m.
\tag{12}
$$

With $u=2m/C$, differentiating (8) yields

$$
\mathcal Dv=\frac1C\operatorname{sech}^2u\,\mathcal Dm
\ge2u\operatorname{sech}^2u\ge-1,
\qquad
\boxed{\alpha+\mathcal D\alpha=\frac{2+v+\mathcal Dv}{2}\ge\frac14.}
\tag{13}
$$

The last scalar estimate uses $|u|\operatorname{sech}^2u\le1/2$, which follows from $\cosh^2u\ge1+u^2\ge2|u|$. In particular each ray is mapped monotonically outward and $DF$ is everywhere invertible. This nondegeneracy includes the clipped negative-mismatch region.

The accepted trace regularity of $G_\tau$ gives a local bound

$$
|\nabla m|\le L_m:=2L_U+8\sqrt2,
\qquad
|\nabla v|\le\frac{L_m}C.
\tag{14}
$$

Since $DF=\alpha I+y\otimes\nabla\alpha$, the rank-one inverse formula and (13) imply, on the actual cap,

$$
\begin{aligned}
\|DF\|&\le M_1:=\frac54+\frac{RL_m}{2C},\\
\|(DF)^{-1}\|&\le J:=\frac43\left(1+\frac{2RL_m}C\right),
\qquad c_1:=J^{-1}>0,\\
|F(y)|&\ge r_1:=\frac34r_0,
\qquad \operatorname{cap}(F(y))\le\frac{M_1^{\rm cap}}{\sqrt N},
\qquad M_1^{\rm cap}:=\frac54M_0.
\end{aligned}
\tag{15}
$$

The symbols $M_1$ and $M_1^{\rm cap}$ denote different constants: the first bounds the derivative, and the second is the color cap of the modified field.

## A rank-uniform second derivative bound

The Itô correction requires the vector Laplacian of $F$, rather than an uncontrolled sum of separate coordinate estimates. The native potential identity is $\Delta U=16d|y|^2$, as recorded in [the Hamiltonian-defect calculation](core-diffuse-hamiltonian-defect.md). For the thermal scalar function, let $\widehat A_y$ be the linear Hermitian matrix with eigenvalues $\pm\lambda_j(y)$. Its normalization gives

$$
G_\tau(y)=\frac1{4d}\operatorname{Tr}g_\tau(\widehat A_y),
\quad g_\tau(a)=a\tanh(\tau a),\quad
|g_\tau''(a)|\le4\tau,
\qquad
\sum_b\widehat A_{e_b}^2=18dI.
\tag{16}
$$

The divided-difference trace Hessian is bounded by $4\tau\|Z\|_{\rm HS}^2$ in absolute value. Since the one-particle dimension is $16d$, summing the Hessian in (16) gives

$$
|\Delta G_\tau|\le288\tau d,
\qquad
|\Delta m|\le d A_m,
\qquad A_m:=32R^2+288\tau.
\tag{17}
$$

The scalar function $v(m)=\tfrac12\tanh(2m/C)$ has $|v'(m)|\le C^{-1}$ and $|v''(m)|\le4C^{-2}$. Therefore

$$
|\Delta v|\le\frac{dA_m}C+\frac{4L_m^2}{C^2},
\qquad
\boxed{\ |\Delta F|\le dM_2,\quad
M_2:=\frac{RA_m}{2C}+\frac{2RL_m^2}{C^2}+\frac{L_m}C.\ }
\tag{18}
$$

Here $\Delta F=(y/2)\Delta v+\nabla v$ and $d\ge1$. These are estimates on the original ambient derivatives before any boundary stopping. All constants remain bounded uniformly for $\kappa\ge\kappa_0>0$, because $C\ge4\tau R^2$; no upper bound on $\kappa$ is needed for the heat estimate itself.

## Actual covariance after composition

Write $G_0(z)$ for the one-particle thermal generator of $2\beta\Phi(z)$, $f(a)=(1+e^a)^{-1}$, and

$$
G_v(y)=G_0(F(y)),\qquad C_v(y)=f(G_v(y)),
\qquad
L:=12\tau M_1^{\rm cap}=15\tau M_0,
\qquad \|G_v(y)\|\le L.
\tag{19}
$$

Apply the complete adjoint–Clifford covariance gradient estimate at $z=F(y)$. Composition with $DF$, whose least singular value is at least $c_1$, gives

$$
\boxed{\quad
\sum_b\|\partial_b C_v(y)\|_{\rm HS}^2
\ge\frac{c_1^2d^2r_1^2}{81(M_1^{\rm cap})^4}
\tanh^2(6\tau M_1^{\rm cap}),
\qquad
\|DC_v\|_{\mathbb R^{9d}\to\rm HS}
\le2\sqrt2\tau M_1\sqrt d.
\quad}
\tag{20}
$$

All soft modes remain. The first bound is a chain rule for the actual matrix covariance, not an inference that the nonlinear field remains a linear Clifford pencil.

For completeness, the same composition has a controlled Laplacian. At a fixed $y$, put $Z_b=DG_0[DF(y)e_b]$. The positive matrix inequality $DF(DF)^T\le M_1^2I$ and the original Casimir sum imply

$$
\sum_bZ_b^2\le72\tau^2dM_1^2I.
\tag{21}
$$

To justify this noncommutative inequality, write the positive difference $M_1^2I-DF(DF)^T$ as a sum of real rank-one matrices. Its contraction with the Hermitian matrices $DG_0[e_b]$ is a sum of Hermitian squares. The Fourier divided-difference estimate in the polar-flow calculation therefore applies without an extra direction count. With $c_2=7\zeta(3)/(2\pi^3)$, the chain rule gives

$$
\boxed{\quad
\|\Delta C_v\|_{\rm HS}
\le d^{3/2}\left(288c_2\tau^2M_1^2+2\sqrt2\tau M_2\right).
\quad}
\tag{22}
$$

The first term comes from $\sum_bD^2f_{G_v}(Z_b,Z_b)$ using (21). The second is $Df_{G_v}(DG_0[\Delta F])$, bounded by the original Jacobian norm $2\sqrt2\tau\sqrt d$ times (18).

## Entropy on the original bridge

For each endpoint $x\in D$, use the original free Cartesian Brownian bridge

$$
Y_\theta=x+\sqrt{2\tau/d}\,B_\theta,
\qquad
dY_\theta=-\frac{Y_\theta-x}{1-\theta}\,d\theta
+\sqrt{2\tau/d}\,dW_\theta,
\qquad 0\le\theta<1.
\tag{23}
$$

The chronological fermion field is now $\Psi_v(Y_\theta)=2\Phi(F(Y_\theta))$. Let $\widehat C_\theta^v$ be its exact Gaussian polar memory covariance and $\mathcal E_v[Y]$ its full-Fock chronological entropy. The exact memory theorem applies to this continuous Hermitian quadratic field and gives

$$
\mathcal E_v[Y]\ge\int_0^1
\|C_v(Y_\theta)-\widehat C_\theta^v\|_{\rm HS}^2\,d\theta,
\qquad
\|\partial_\theta\widehat C_\theta^v\|_{\rm HS}
\le16L\sqrt d
\quad (1/4\le\theta\le3/4).
\tag{24}
$$

Stop the bridge and both covariance processes at their first exit from $D$, starting the stop at time zero, and freeze them afterwards. Before stopping on $[1/4,3/4]$, their difference has the decomposition $de=b\,d\theta+dM$. Equations (20), (22), the bridge drift bound $8R$, and (24) prove

$$
\begin{gathered}
\|b\|_{\rm HS}\le B_*\sqrt d,
\qquad \operatorname{tr}a\ge q_*d,
\qquad \|a\|\le16\tau^3M_1^2,\\
q_*:=\frac{2\tau c_1^2r_1^2}{81(M_1^{\rm cap})^4}
\tanh^2(6\tau M_1^{\rm cap})>0,\\
B_*:=16\sqrt2\tau RM_1+288c_2\tau^3M_1^2
+2\sqrt2\tau^2M_2+16L.
\end{gathered}
\tag{25}
$$

Here $a$ is the covariance operator of the matrix martingale on the real Hilbert–Schmidt space. The trace floor scales like $d$, whereas its operator norm has no factor $d$.

Use the deterministic tent weight supported on $[1/4,3/4]$, of height one at $1/2$, with $\int w=1/4$, $\int w^2=1/6$ and $\|w'\|_\infty=4$. Itô integration by parts applied to $w\|e\|^2$ gives a scalar martingale $\mathcal M=2\int w\langle e,dM\rangle$. On the event that the path stays in $D$ and $\int\|e\|^2\le\epsilon d$,

$$
\mathcal M\le-d\left(\frac{q_*}4-4\epsilon
-\frac{2B_*}{\sqrt6}\sqrt\epsilon\right),
\qquad
\langle\mathcal M\rangle\le64\tau^3M_1^2\epsilon d.
\tag{26}
$$

For $0<\epsilon\le\min\{q_*/64,3q_*^2/(512B_*^2)\}$ the first bound is at most $-q_*d/8$. The exponential martingale inequality and (24) consequently prove the uniform unconditional bridge estimate

$$
\boxed{\quad
\mathbb P_x\{Y\subset D,\ \mathcal E_v[Y]\le\epsilon d\}
\le\exp\left[-\frac{q_*^2}{8192\tau^3M_1^2\epsilon}d\right].
\quad}
\tag{27}
$$

The estimate is under the original bridge law. It is inserted into the scalar action below using an absolute bad-event bound; no typicality under a conditioned or weighted path law is assumed.

## Genuine heat consequence

Define the complete scalar comparisons

$$
\begin{aligned}
\mathfrak F_v(y)&=\log\operatorname{Tr}_{\mathcal F}e^{-\beta\Psi_v(y)},
\qquad
\mathscr L_{v,D}=-h^2\Delta_D+V_v-\beta^{-1}\mathfrak F_v,\\
\mathscr L_{0,D}&=-h^2\Delta_D+2U
-\beta^{-1}\log\operatorname{Tr}_{\mathcal F}e^{-2\beta\Phi(y)},
\qquad
\mathscr L_{v,D}=\mathscr L_{0,D}+f_y(v(y)).
\end{aligned}
\tag{28}
$$

The exact chronological entropy identity bounds the fermion factor on each original path by $\exp[\int_0^1\mathfrak F_v(Y_\theta)\,d\theta-\mathcal E_v[Y]]$. Together with its actual scalar action $e^{-\beta\int_0^1 V_v(Y_\theta)d\theta}$, the contribution of paths with $\mathcal E_v>\epsilon d$ is at most $e^{-\epsilon d}\operatorname{Tr}e^{-\beta\mathscr L_{v,D}}$.

For the complementary event retain all absolute costs. Since $v\ge-1/2$, $U\ge0$, and the accepted full-Fock bound is $\|\Phi(y)\|\le4\sqrt2R$,

$$
V_v\ge-\frac1{16\kappa},\qquad
\|\Psi_v\|\le10\sqrt2R,\qquad
\mathfrak F_v\le8d\log2+10\sqrt2\beta R,
\qquad
|D|(4\pi\beta h^2)^{-9d/2}
\le\left(\frac{eR^2}{18\tau}\right)^{9d/2}.
\tag{29}
$$

Consequently, with

$$
K_*:=8\log2+\tau\left(10\sqrt2R+\frac1{16\kappa}\right)
+\frac92\log\frac{eR^2}{18\tau},
\tag{30}
$$

the genuine heat comparison is

$$
\boxed{\quad
\operatorname{Tr}e^{-\beta\mathscr H_{\kappa,D}}
\le\operatorname{Tr}e^{-\beta\mathscr H_{v,D}}
\le e^{-\epsilon d}\operatorname{Tr}e^{-\beta\mathscr L_{v,D}}
+\exp\left[d\left(K_*-\frac{q_*^2}{8192\tau^3M_1^2\epsilon}\right)\right].
\quad}
\tag{31}
$$

Every term refers to the same native domain, kinetic normalization and complete Fock module. A concrete positive choice is

$$
\boxed{\quad
\epsilon_*:=\min\left\{
\frac{q_*}{64},\quad\frac{3q_*^2}{512B_*^2},\quad
\frac{q_*^2}{8192\tau^3M_1^2(\max\{K_*,0\}+1)}
\right\}>0.
\quad}
\tag{32}
$$

Finally, on a mismatch domain $|m_\tau|\ge A$, (10), (28) and scalar heat monotonicity give

$$
\boxed{\quad
\operatorname{Tr}e^{-\tau d\mathscr H_{\kappa,D}}
\le e^{-d(\epsilon_*+c_{\rm dual})}
\operatorname{Tr}e^{-\tau d\mathscr L_{0,D}}+e^{-d},
\qquad c_{\rm dual}=\frac{\tau A^2}{2(C+2A)}.
\quad}
\tag{33}
$$

This is a joint chronological-and-balance gain for the genuine penalized heat. It is obtained by an actual quadratic comparator, not by applying Gaussian memory calculus directly to the non-Gaussian penalized propagator or by taking absolute values of its auxiliary noise.

## Two-temperature source interface and remaining rate

The two buffered domains in the accepted cover satisfy $|m_{\tau_i}|>\Delta/8$. Apply (33) separately at $\tau=\tau_i$, $A=\Delta/8$, with the field $v_i$ defined by (8) on that domain. The original source construction and its two different heat times then retain their complete energy, covariance and depletion accounting. The source energy is measured in $\mathscr H_\kappa$ as before; (4) is only a heat comparison and introduces no new claim about the source energy of $\mathscr H_v$.

For fixed native times and cap data, all constants in (33) have rank-uniform positive lower or upper bounds, as appropriate, for $\kappa\ge\kappa_0>0$. In particular the estimate is compatible with the growing-penalty range $\kappa_N=o(d)$ from the actual source bound. At that scale [the auxiliary-noise limitation](core-joint-noise-memory-limit.md) prevents obtaining a new fixed extensive rate merely by taking Gaussian-noise trace norms, whereas the quadratic comparison above does preserve the frozen balance gain.

The [bounded-variable-dual scalar-well consequence](core-linear-dual-instability.md#bounded-variable-dual-on-the-scalar-well), equations (21)–(23), proves a quantitative limitation of this certificate. The same actual Fock level $0\le B\le\Lambda/d$ leaves a scalar trial of energy at most $-5/4+o(1)$ for every bounded variable dual, uniformly in time and penalty. After the finite two-temperature IMS partition, at least one branch retains that bound. Meanwhile (25) and (32) give $\epsilon_*/\tau\le c_1^2r_1^2/[2592(M_1^{\rm cap})^4]\le1/(20000r_0^2)$. On that well, where $r_0^2$ is close to three, the first term in (31) therefore still grows with a positive extensive exponent. The frozen balance gain is already included in $\mathscr L_v$; its further upper comparison (33) cannot remove this obstruction. Thus the explicit combined certificate does not close all branches of this finite cover on the well.

This limitation does not upper-bound the true chronological entropy or lower-bound the true matrix heat, and no actual source capture in the well is asserted. The clipped variable field remains a valid bounded-domain comparator with the explicit scalar debit in (29). The increasing-rank finite-mass point-spectrum question remains unresolved. A sharper estimate of the retained matrix heat, or source-specific avoidance or depletion of the growing scalar region, remains necessary.

The own-unit entry was reread in full. The work uses accepted own-unit identities at their stated scope and derives the nonlinear-field coefficient and heat estimates displayed here. No other unit, forum, `AGENTS2.md`, numerical certificate, broad old-proof review, shared metadata edit or commit is part of this note.
