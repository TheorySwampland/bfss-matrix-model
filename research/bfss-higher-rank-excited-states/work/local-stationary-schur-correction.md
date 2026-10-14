# Local stationary Schur correction

Date: 2026-10-14. Batch: 042. Status: an exact local correction of a physical stationary residual, with quantitative bulk and Cauchy estimates. The derivation awaits independent review. The unit [ENTRY](../ENTRY.md) was read in full. The construction uses the actual high-fast Dirichlet inverse and a local differential right inverse obtained by duality. It does not construct a global outgoing field or keep a prescribed incoming Cauchy pair exactly unchanged.

## Result

Fix $E>0$, a compact regular BFSS tube, and a sufficiently large fixed occupation cutoff $M$. Retain the entire neutral finite band, including every decoration and Cartan Clifford factor. Let $B$ be a slow coordinate neighborhood of the regular contact, and choose fixed nested interior neighborhoods. The normal momentum of the contact carrier is bounded away from zero on the selected Cauchy patch.

There is a bounded linear local correction operator $\mathcal R_{E,h}$ with the following property. If a physical source $f_h$ has norm at most $\epsilon_h$ in the actual tubular $L^2$ space, then

$$
(\mathbb H_h-E)\mathcal R_{E,h}f_h=f_h
\quad\text{on a fixed smaller physical neighborhood},
\tag{1}
$$

and, writing $u_h=\mathcal R_{E,h}f_h=Iu_{P,h}+u_{Q,h}$ in the exact finite-band decomposition,

$$
\boxed{
\|u_{P,h}\|_{H_h^1}\le C h^{-1}\epsilon_h,
\qquad
\|u_{Q,h}\|_{\mathcal V_D}\le C\epsilon_h,
\qquad
\|u_h\|_{H_h^2(\mathrm{int})}\le Ch^{-1}\epsilon_h.
}
\tag{2}
$$

Here $H_h^2$ in the last norm is the actual scaled Cartesian graph, and $\mathcal V_D$ is the complete complementary form graph. Constants are uniform for sufficiently small $h$, at the fixed energy, cutoff, coordinate neighborhoods and energy margin.

The complete physical Cauchy pair on an interior physical section, without a momentum or occupation localization, satisfies

$$
\boxed{
\|\gamma u_h\|+\|\gamma h\partial_\nu u_h\|
\le Ch^{-3/2}\epsilon_h.
}
\tag{5}
$$

This is the trace estimate used for the passage application. It holds uniformly on Cartesian sections $s=\pm\rho(h)$ in a fixed interior interval, and on the assembled normal spheres $|q|=\rho(h)$ when $h/\rho(h)\to0$. The spherical case uses an annulus of width $h$, as shown below; neither case introduces an additional $\rho^{-1}$ loss. In particular, an $O(h^3)$ physical residual has an exact local correction of size $O(h^2)$ in physical norm and $O(h^{3/2})$ in the complete Cauchy norm. The latter is smaller than both the $h^{4/3}$ signal and the $h^{11/8}$ passage remainder.

The following sharper trace estimates are auxiliary and are not required for that application.

On an interior slow section the complete high-fast value and conormal trace satisfy

$$
\boxed{
\|\gamma u_{Q,h}\|+\|\gamma\Pi_\nu u_{Q,h}\|
\le Ch^{-1/2}\epsilon_h.
}
\tag{3}
$$

On the selected nonglancing retained Cauchy patch, with its actual conormal and flux normalization,

$$
\boxed{
\|\mathcal C_\Gamma^{\mathrm{ng}}u_{P,h}\|
\le Ch^{-1}\epsilon_h.
}
\tag{4}
$$

For an $O(h^3)$ residual, (3) gives a high-fast Cauchy correction $O(h^{5/2})$, and (4) gives a selected nonglancing Cauchy correction $O(h^2)$. Formula (4) does not assert an $O(h^2)$ trace on an unrelated glancing retained branch.

The residual and the correction may be cut off outside the smaller neighborhood. Equation (1) is an exact local distributional equation there, not a global outgoing assertion and not merely an equality modulo $O(h^\infty)$. For a smooth residual, ordinary local elliptic regularity makes the corrected field smooth for each fixed $h$.

## Exact complementary inverse

Use the actual form decomposition of [second-order band dressing](second-order-band-dressing.md#result):

$$
H_h=
\begin{pmatrix}A&C^*\\ C&D\end{pmatrix},
\qquad I=J_{h,M},\quad P=II^*,\quad Q=1-P.
\tag{6}
$$

Increase $M$ once so that $D\ge d>E$ at a fixed positive margin. Put

$$
\mathcal V_A=D((A+1)^{1/2})\simeq H_{h,0}^1(B;\mathcal E_M),
\qquad
\mathcal V_D=D(D^{1/2}).
$$

The actual mixed estimate is

$$
\|C\|_{\mathcal V_A\to\mathcal V_D^*}\le Ch.
\tag{7}
$$

No bounded unfiltered mixed operator on $L^2$ is assumed. The high-fast inverse exists on the form spaces and obeys

$$
R_D(E)=(D-E)^{-1}:\mathcal V_D^*\longrightarrow\mathcal V_D,
\qquad
\|D^{1/2}R_D(E)D^{1/2}\|
\le(1-E/d)^{-1}.
\tag{8}
$$

Consequently the exact Schur term

$$
K_E=C^*R_D(E)C:\mathcal V_A\longrightarrow\mathcal V_A^*
\quad\text{satisfies}\quad \|K_E\|\le Ch^2.
\tag{9}
$$

The retained Schur equation is $A-E-K_E$. Its coefficient $K_E$ is nonlocal in the slow variables. The proof below uses (9) on the complete retained Sobolev space, so it does not need to declare a microlocal source class invariant under this exact operator.

## Common escape

The exact retained compression $A$ is a uniformly elliptic finite matrix differential operator with smooth bounded semiclassical coefficients at fixed $M$. In a smooth occupation frame its principal symbol is

$$
p_j(b,\xi)=\tfrac12|\xi|_b^2+\lambda_j(b),
\qquad
\lambda_j(b)=\sum_{a<b}n_{ab,j}|b^a-b^b|\ge0.
\tag{10}
$$

Every retained decoration with the same occupation has the same scalar principal value. The exact finite-band construction and the coefficient bounds are those of [regular occupation chart gluing](regular-occupation-chart-gluing.md) and [the subprincipal form](regular-band-subprincipal.md). Terms involving the complete band connection remain in the operator; they are not changes to (10).

Let $b_0$ be the central regular configuration. Choose local normal coordinates $y$ centered at $b_0$, and let $v_0$ be the radial tangent direction of the commuting cone at $b_0$. Positivity and degree-one homogeneity imply, after shrinking the coordinate neighborhood,

$$
v_0\cdot\nabla\lambda_j\ge c\lambda_j,
\qquad
|\nabla\lambda_j|\le C\lambda_j.
\tag{11}
$$

These inequalities hold simultaneously for the finite occupation list. The ground value is identically zero. In particular, a nonzero occupation does not introduce an exceptional zero-gradient branch at a retained crossing.

Choose a small fixed $\varepsilon_0>0$, then a neighborhood radius $\delta\ll\varepsilon_0$. The scalar escape function

$$
g(y,\eta)=(y-\varepsilon_0v_0)\cdot\eta
\tag{12}
$$

satisfies

$$
H_{p_j}g\ge c\bigl(|\eta|^2+\varepsilon_0\lambda_j\bigr)
\ge c_E>0
\tag{13}
$$

on every characteristic component $p_j=E$ over the smaller neighborhood. To verify the kinetic part, use $g^{ab}(0)=\delta^{ab}$ in the normal coordinate and bound the metric-derivative term by $C(\delta+\varepsilon_0)|\eta|^2$. The potential contribution is
$\varepsilon_0v_0\cdot\nabla\lambda_j-y\cdot\nabla\lambda_j$, positive by (11) after choosing $\delta$ sufficiently small. On the ground branch, $|\eta|^2$ itself is bounded below at $E>0$.

Thus (13) covers all retained characteristic branches, including coincidences of different occupation energies and thresholds for a particular choice of normal direction. It uses neither a retained spectral gap nor an inverse transition matrix.

Let $G_h$ be a scalar, compact-momentum quantization of (12), equal to it near all characteristic momenta at the fixed energy. The scalar choice makes its principal matrix commutator zero. For sufficiently large fixed $L$, the principal symbol of

$$
\frac{i}{h}[A,G_h]
+L(A-E)^*\langle hD\rangle^{-2}(A-E)
\tag{14}
$$

dominates $c\langle\eta\rangle^2$ on interior-supported tests: (13) controls the characteristic set, while the second term controls its complement and large momentum. Semiclassical Gårding and the bounded map $G_h:H_h^1\to H_h^1$ give

$$
\begin{aligned}
c\|v\|_{H_h^1}^2
&\le\frac Ch\|(A-E)v\|_{H_h^{-1}}\|v\|_{H_h^1}
+C\|(A-E)v\|_{H_h^{-1}}^2
+Ch\|v\|_{H_h^1}^2,
\end{aligned}
$$

for $v\in C_c^\infty(U)$ in a sufficiently small fixed interior neighborhood $U$. Absorbing the last term proves

$$
\boxed{
\|v\|_{H_h^1(\mathbb R^m)}
\le Ch^{-1}\|(A-E)v\|_{H_h^{-1}(\mathbb R^m)}.
}
\tag{15}
$$

The coordinate extension outside the chart only defines the ambient norms. All test sections in (15) are compactly supported where the operator is the actual retained compression. Matrix crossings cause no extra denominator in this estimate.

## Local differential inverse

Hilbert-space duality turns (15) into a linear right inverse

$$
R_0:H_h^{-1}(U)\longrightarrow H_h^1(\mathbb R^m),
\qquad
(A-E)R_0f=f\ \text{on }U,
\qquad
\|R_0\|\le Ch^{-1}.
\tag{16}
$$

Explicitly, on the range of $v\mapsto(A-E)v$, define the functional
$(A-E)v\mapsto\langle f,v\rangle$. Inequality (15) bounds it by $Ch^{-1}\|f\|_{H_h^{-1}(U)}$. Extend it continuously to the closure of the range, then by zero on its orthogonal complement, and use $(H_h^{-1})^*=H_h^1$ for the Riesz representation. This fixed orthogonal-extension choice gives a bounded linear operator. Formal self-adjointness of $A$ proves the local right-inverse identity.

Choose $\zeta\in C_c^\infty(B)$ equal to one on a neighborhood of $\overline U$, and let $r_U$ denote restriction of a retained form-dual source. Define

$$
S=\zeta R_0r_U:\mathcal V_A^*\longrightarrow\mathcal V_A.
\tag{17}
$$

Its output lies in the actual Dirichlet form domain, and

$$
r_U(A-E)S=r_U,
\qquad \|S\|\le Ch^{-1}.
\tag{18}
$$

This cutoff is essential to the domain statement. No claim that a bare local parametrix preserves the actual Dirichlet domain is used.

## Convergent Schur correction

For $f=f_P\oplus f_Q$, set

$$
g_f=f_P-C^*R_D(E)f_Q,
\qquad
u_P=(1-SK_E)^{-1}Sg_f,
\qquad
u_Q=R_D(E)(f_Q-Cu_P).
\tag{19}
$$

The inverse in (19) is the concrete norm-convergent series

$$
(1-SK_E)^{-1}=\sum_{n\ge0}(SK_E)^n
\quad\text{on }\mathcal V_A,
\qquad \|SK_E\|\le Ch<1.
\tag{20}
$$

It is not a formal symbol series. In particular, every iterate lies in the same actual form domain, and the exact nonlocal Schur coefficient is retained at every step.

Equation (18) gives $(A-E-K_E)u_P=g_f$ on $U$. The complementary equation in (19) holds on the entire actual Dirichlet tube. Hence substitution in (6) proves (1) in the form sense on the part of that tube lying over $U$. The quantitative bounds are

$$
\begin{aligned}
\|u_P\|_{\mathcal V_A}
&\le C\bigl(h^{-1}\|f_P\|_{\mathcal V_A^*}
+\|f_Q\|_{\mathcal V_D^*}\bigr),\\
\|u_Q\|_{\mathcal V_D}
&\le C\bigl(\|f_P\|_{\mathcal V_A^*}
+\|f_Q\|_{\mathcal V_D^*}\bigr).
\end{aligned}
\tag{21}
$$

A physical $L^2$ source embeds continuously in both form duals. This proves the first two estimates of (2). If the residual is initially specified only on a local neighborhood, multiply it by a fixed cutoff equal to one on a slightly smaller neighborhood before applying (19). The equality remains exact where that cutoff is one.

The construction is local in the actual physical tube. It does not impose the exterior radiation condition.

For the present fixed ordinary-type application, perform the construction in the body chart $X=Re$, $Y=Ce+q$, $q\perp e$, with $R$ bounded away from zero and $q$ a regular Cartesian coordinate through the collinear contact. Keep the full finite coefficient space for the fixed ordinary type and all complementary fast coefficients, with their exact $K=\operatorname{Spin}(8)$ equivariance and prescribed physical sign. The ordinary-type angular action and its connection are retained. At fixed type they give smooth coefficients in this Cartesian body chart; the principal kinetic metric remains positive. The radial direction in (11) lies in the shape coordinates, and the escape function and nested cutoffs can be chosen invariant under $K$ and the compatible finite normalizer at the contact. The estimate (15) therefore holds on the closed equivariant test space. Choose invariant Hilbert inner products in the duality construction: the orthogonal range extension then preserves that space. The actual complementary inverse, $C$, $C^*$, and the Neumann series preserve it as well. Applying the established isometric ordinary-type lift recovers the physical field with its full type and sign. Weyl saturation uses the disjoint labeled charts exactly as in [the signed crossing packet](half-integral-crossing-packet.md#discrete-extension).

This argument proves the fixed-type assertion in the regular body chart. It does not assert that arbitrary local inverses on unrelated chart patches can be averaged into a global right inverse.

## Cartesian graph

The full scaled Cartesian expression from [interior propagation](regular-tube-interior-propagation.md#result) is

$$
\mathbb H_h=-\frac{h^2}{2}\Delta_x+h^{-2}V_4(x)+V_F(x),
\qquad V_4\ge0.
\tag{22}
$$

On a fixed compact physical patch, $V_F$ and $\Delta V_4$ are bounded independently of $h$. For an interior-supported smooth $w$, integration by parts gives

$$
\left\|\left(-\frac{h^2}{2}\Delta+h^{-2}V_4\right)w\right\|^2
\ge\frac{h^4}{4}\|\Delta w\|^2
-\frac12\int(\Delta V_4)|w|^2.
\tag{23}
$$

The discarded cross term is $\int V_4|\nabla w|^2\ge0$. Use a fixed physical cutoff supported where the local equation (1) holds. The commutator with that cutoff is bounded by $Ch\|u\|_{H_h^1}$, and the actual form controls the ambient kinetic graph, as in [the form refinement](regular-tube-interior-propagation.md#form-graph-refinement). Equations (21)--(23) yield

$$
\|u\|_{H_h^2(U_1)}
\le C\bigl(\|f\|_{L^2}+\|u\|_{H_h^1(U_2)}\bigr)
\le Ch^{-1}\epsilon_h
\tag{24}
$$

on fixed nested physical neighborhoods $U_1\Subset U_2$. This argument treats the singular coefficient $h^{-2}V_4$ through its positivity; it does not estimate its multiplication norm by a uniform constant.

Choose the physical fast cutoff equal to one on $|ht|\le2\varepsilon/3$, covering the entire exact finite-band embedding support, and supported inside $|ht|<\varepsilon$. Thus $I^*\chi u=I^*u$ exactly. The exact finite-band extraction and its fixed slow derivatives have bounded fast graphs: the first two slow derivatives of its cutoff Hermite kernel have uniform semiclassical norms, while the physical change $x=b+ht$ has bounded slow Jacobians on this tube. Consequently (24) also gives the local retained $H_h^2$ estimate. The standard scaled trace inequality then proves the complete Cauchy bound (5). Smooth coordinate, density and conormal identifications preserve it on fixed interior sections. The trace includes every fast component on the interior physical section; a trace extending to the outer artificial fast boundary is not asserted here.

For moving Cartesian sections $s=\pm\rho(h)$, translate the same fixed-size normal interval inside $U_1$. Its constants are uniform as $\rho(h)\to0$. For the assembled spheres $r=|q|=\rho(h)$, instead use the annulus $|r-\rho(h)|<h/2$. The radial measure $r^{m_q-1}dr\,d\omega$ differs from its value at $\rho(h)$ by a bounded factor $1+O(h/\rho(h))$. The one-dimensional trace inequality on this annulus gives

$$
\|w|_{r=\rho}\|_{L^2(S_\rho)}
\le Ch^{-1/2}\bigl(\|w\|_{L^2(\mathrm{ann})}
+\|h\partial_r w\|_{L^2(\mathrm{ann})}\bigr).
$$

Apply the same inequality to the semiclassical radial conormal. Differentiating its unit normal or half-density adds coefficients bounded by $h/\rho\le1$; the other terms are controlled by the Cartesian $H_h^2$ norm. The other slow coordinates and all fast variables are passive Hilbert-valued factors in this argument. Hence (24) yields (5), with the same $h^{-3/2}$ loss and constants uniform for $h/\rho\to0$.

## Complementary derivative

The exact complementary inverse has enough slow regularity for the sharper estimate (3). Here the full high-fast space remains present.

In an orthonormal normal frame, write the vertical and horizontal form derivatives as

$$
L_v=\partial_t-\tfrac12\partial_t\ell_h,
\qquad
L_j=h\nabla_j^{\mathcal F}-\tfrac h2\nabla_j^H\ell_h,
\qquad
\mathcal A_h=(I-hS_t)^{-2}.
\tag{25}
$$

These are the actual coefficients of [the tubular form](regular-occupation-chart-gluing.md#exact-tubular-form). Let $T_X$ be the semiclassical derivative along an interior-supported slow vector field, with its half-density correction. The derivative commutator with the full form satisfies

$$
[T_X,H_h]:\mathcal V\longrightarrow\mathcal V^*=O(h).
\tag{26}
$$

To verify the estimate uniformly on the untruncated complement, use the actual tube bound $|ht|<\varepsilon$. Curvature terms in $[h\nabla_X,h\nabla_j]$ have the form $h^2(t\partial_t+\text{Clifford matrix})$, and

$$
h^2\|t\partial_t v\|\le\varepsilon h\|\partial_t v\|.
$$

Metric commutators have a factor $h$ with bounded coefficients. Slow derivatives of the cubic and quartic terms obey pointwise bounds $Ch(1+|t|^2)$, because $h|t|\le\varepsilon$ reduces their higher powers to the fast quadratic weight. The actual coercive graph controls $\partial_t$, $t$, the horizontal derivatives, and the fixed Clifford term. This proves (26) directly as a form estimate. The same argument gives every fixed iterated slow commutator with its corresponding power of $h$.

To preserve the exact projection, put $B_X=[T_X,Q]$, $L_X=[Q,B_X]$, and $\widetilde T_X=T_X+L_X$. Then $[\widetilde T_X,Q]=0$, and its restriction to $Q$ is $QT_XQ$. The derivatives of the fixed cutoff Hermite projection have uniformly bounded fast Schwartz graphs, so $L_X=O(h)$ on the actual form graph. Consequently

$$
[T_X^Q,D]:\mathcal V_D\longrightarrow\mathcal V_D^*=O(h).
\tag{27}
$$

The mixed operator has an exact finite-source differential realization

$$
C=\sum_{|\alpha|\le2}c_{\alpha,h}(b,t)(hD_b)^\alpha,
\tag{28}
$$

whose coefficient vectors and fixed slow derivatives have fast graph norm $O(h)$. The identity horizontal metric contribution is killed by $Q$; the remaining metric coefficient is $O(h|t|)$ on a fixed occupied input. Frame differentiation and the cubic and fast-linear Yukawa terms also carry $h$. The actual fast cutoff changes these bounds only by arbitrary fixed powers of $h$. This is the coefficient-level version of the finite-source estimate in [the local virtual coefficient](local-virtual-band-coefficient.md#interior-calculus). In particular,

$$
\begin{aligned}
\|Cw\|_{L^2}&\le Ch\|w\|_{H_h^2},\\
T_X^Q C-CT_X^P&=O(h^2):H_h^1\longrightarrow\mathcal V_D^*,\\
C^*&:H_h^1(\mathrm{slow};\mathcal V_D)\longrightarrow L^2
\quad\text{has norm }O(h).
\end{aligned}
\tag{29}
$$

By (24), the local complementary source $g_Q=f_Q-Cu_P$ has $L^2$ norm $O(\epsilon_h)$. The source is only required to have this property locally; its global form-dual norm and $\|u_Q\|_{\mathcal V_D}$ are already controlled by (21). Interior difference quotients, (27), and coercivity of $D-E$ now give

$$
\|u_Q\|_{\mathcal V_D}
+\|p_s^Q u_Q\|_{\mathcal V_D,\mathrm{int}}
\le C\epsilon_h.
\tag{30}
$$

No derivative of an $L^2$ source is assumed: $p_s^Qg_Q$ belongs to $\mathcal V_D^*$ with norm at most $C\|g_Q\|_{L^2}$. Fixed nested cutoffs justify the difference quotients without differentiating a Dirichlet trace.

The actual slow conormal contains the horizontal kinetic coefficients and their connection terms. Equations (25), (27), and (30) control both $\Pi_\nu u_Q$ and $h\partial_s(\Pi_\nu u_Q)$ in bulk $L^2$ by $C\epsilon_h$. The scaled one-dimensional trace inequality therefore proves (3). The small projection-connection terms are included in this assertion, rather than identifying the conormal with a bare $hD_s$.

The same calculation gives the new exact interior mapping bound

$$
\boxed{K_E:H_h^2\longrightarrow L^2\quad\text{has norm }O(h^2).}
\tag{31}
$$

Indeed, for $q=R_D(E)Cw$, (27)--(29) give $\|q\|_{H_h^1(\mathrm{slow};\mathcal V_D)}\le Ch\|w\|_{H_h^2}$, after which the last line of (29) applies. The bulk inverse construction did not require this stronger bound.

## Exact locality

For completeness, the exact Schur term is also pseudolocal with respect to fixed separated slow supports. If $\theta$ is a smooth slow multiplier, the actual differential form gives

$$
\operatorname{ad}_\theta D=O(h),\qquad
\operatorname{ad}_\theta^2D=O(h^2),\qquad
\operatorname{ad}_\theta^kD=0\quad(k\ge3)
$$

in the corresponding complementary form graphs. The mixed coefficient satisfies
$\operatorname{ad}_\theta C=O(h^2)$ and $\operatorname{ad}_\theta^2C=O(h^3)$, with subsequent commutators zero. Commuting the exact inverse in (8) gives, for every fixed $N$,

$$
\|\operatorname{ad}_\theta^N R_D(E)\|_{\mathcal V_D^*\to\mathcal V_D}
\le C_Nh^N,
\qquad
\|\operatorname{ad}_\theta^N K_E\|_{\mathcal V_A\to\mathcal V_A^*}
\le C_Nh^{N+2}.
\tag{32}
$$

Choosing $\theta$ to be one on one support and zero on the other proves $O(h^\infty)$ coupling between fixed separated slow supports. This explains the nested-cutoff versions of the preceding graph bounds. It is an estimate on the exact inverse and exact Schur form, not just on their finite symbol expansion.

## Nonglancing trace

The sharper retained estimate (4) uses the local differential equation after the correction has been constructed. Equations (29)--(30) give

$$
(A-E)u_P=f_P-C^*u_Q=O_{L^2}(\epsilon_h)
\tag{33}
$$

on a smaller neighborhood, while $\|u_P\|_{H_h^2}\le Ch^{-1}\epsilon_h$.

Choose fixed phase cutoffs around a contact Cauchy patch with $|p_s|\ge\nu_0>0$. Retain the full characteristic occupation cluster there. Every other retained occupation is either included when characteristic or treated by its elliptic microlocal estimate on this particular phase patch; no inverse across a retained contact crossing is used. Tangential and occupation cutoffs produce additional sources bounded by $Ch\|u_P\|_{H_h^2}=O(\epsilon_h)$.

In the normal half-density convention, keep the exact normal quadratic form

$$
\tfrac12p_sa_hp_s+\tfrac12(p_sb_h+b_hp_s)+c_h-E
$$

and the conormal $W=a_hp_sv+b_hv$. Its first-order Cauchy system has the principal roots $\pm r_j$, with $r_j\ge\nu_0$ on the characteristic patch. Separation of the two signs, followed by flux normalization, gives a uniformly bounded energy estimate for this finite matrix tangential PDE. Coincident positive roots remain inside their complete block. Equivalently, for the localized Cauchy vector $Y=(v,W)$,

$$
\|Y(s_0)\|
\le C\left(\|Y\|_{L_s^2L_y^2}
+h^{-1}\|F_{\mathrm{loc}}\|_{L_s^1L_y^2}\right).
\tag{34}
$$

One obtains (34) by choosing one section with trace bounded by the bulk average and propagating its energy across a fixed interval. The principal positive and negative blocks have definite flux metrics; their internal crossings require no diagonalization into eigenlines. The localization sources in (33) have the required $O(\epsilon_h)$ bound. The bulk Cauchy vector is bounded by $Ch^{-1}\epsilon_h$. Formula (34) proves (4), uniformly also for sections moving inside the fixed interior interval.

This argument does not need the exact Schur coefficient to preserve a phase cutoff under iteration. The Neumann series has already converged on the full retained form space. Microlocalization is used only afterward to estimate the selected trace of its actual local differential solution.

## Preparation limitation

Let $\mathcal P_h^{(2)}(E)$ be a specified physical Poisson jet, including the original endpoint inverse-gap unitary, the full conormal transformation, energy filters, density convention and second-order reconstruction. Assume its actual residual has operator norm $O(h^3)$ from the stated source family to local physical $L^2$. Apply the preceding linear correction to that actual residual. Then

$$
\mathcal P_h^{\mathrm{loc}}(E)
=\mathcal P_h^{(2)}(E)
-\mathcal R_{E,h}(\mathbb H_h-E)\mathcal P_h^{(2)}(E)
\tag{35}
$$

is an exact local stationary solution family. It differs from the jet by $O(h^2)$ in physical norm and $O(h^{3/2})$ in the complete Cauchy norm. This assertion uses only the main bulk inverse and Cartesian trace argument. All complementary components remain included. The auxiliary nonglancing argument improves the selected Cauchy correction to $O(h^2)$.

The local inverse from duality is not a one-way inverse. In general (35) changes the incoming Cauchy coefficient by $O(h^2)$ and may add an opposite-sign coefficient of that size on the selected patch. Its positive flux Gram can be normalized by an $I+O(h^2)$ operator when the original jet has a uniformly positive flux Gram. That normalization does not establish equality with the originally prescribed complete incoming Cauchy pair. Exact one-way normalization or an exterior outgoing condition remains a separate problem.

For a contact coefficient of size $h^{4/3}$ with passage remainder $O(h^{11/8})$, the complete $O(h^{3/2})$ Cauchy correction is smaller than both. This precision observation applies only once the stated physical residual bound has been proved for the particular Poisson jet. It does not replace that passage calculation, construct the global radiation map, or decide the point-spectrum question.
