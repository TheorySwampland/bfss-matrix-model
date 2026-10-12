# SU(3) aggregate weak virial

Date: 2026-10-12. Status: new actual weak-current comparison, bounded time-average child correction, and complete Hamiltonian partition conversion. The charge-transport subexpression has an $R^{-1/2}$ linear-weight error; the full Hamiltonian neck has a bounded summable error after the inhomogeneous inner complementary reconstruction. These inputs are assembled into the all-label SU(3) first moment on compact positive intervals in [coupled escape current](su3-coupled-escape.md). No self-adjoint assembled conjugate operator or global Mourre theorem is asserted. These deductions have not been independently reviewed.

## Result

The [adapted channel obstruction](su3-adapted-channel-obstruction.md) asks for a stronger operator estimate than is needed to compare weak currents. On a fixed regular overlap, the difference between two channel generators need not be estimated in norm on the physical spectral vector. In the weak charge commutator, derivatives can instead be placed on the retained coefficient.

Two gains follow.

* The actual charge off-diagonal term is paired with $a f$ or $a f_Q$, and never with a derivative of the physical fast complement. The established $5/2$ bulk-source bound then gives an annular error of order $R^{-3/2}$ for ordinary dilation and $R^{-1/2}$ for dilation multiplied by a linear radius weight.
* The charge partition transport is a bilinear expression containing one derivative. Its comparison uses the $L^2$ difference between singly extracted $2+1$ data and the embedded common scalar coefficient. Integration by parts moves the derivative off that difference. The same $R^{-3/2}$ and $R^{-1/2}$ errors follow, including the internal child complement. Conversion to the full Hamiltonian partition current has additional terms. The final addendum proves the needed inner complementary graph estimate and controls those terms by $CR^{b-1}n_R^2$, which is still summable at linear weight $b=1$.

For compact physical energy windows the unweighted overlap-current error defines a compact form after spectral compression. The weighted calculation pays the linear neck error for an actual eigenstate. The complete positive weighted bulk and assembly are supplied in [coupled escape current](su3-coupled-escape.md).

## Local input

Fix a compact normalized regular overlap, so all three pair distances are comparable to $R$, with constants depending on the overlap. Work first with compact annular cutoffs, slightly enlarged before differentiation. All embeddings include the exact physical density and the compact fast cutoff.

Let $Q=Q^*$, $Q^2=H_3$, and let $J$ be the outer $2+1$ embedding. On this chart write

$$
Q=
\begin{pmatrix}
D&U\\
B&C
\end{pmatrix},
\qquad
D=S+\delta D,\qquad
S^2=K=H_2-\tfrac12\Delta_y.
\tag{1}
$$

For an actual eigenstate and its charge image, the [continuous source map](su3-continuous-source-map.md) gives annular control of the form

$$
\begin{aligned}
\|f_R\|_{D(K^{1/2})}&\le C n_R,\\
\|g_R\|&\le CR^{-3/2}n_R,\qquad
\|g_R\|_{D(H_3^{1/2})}\le CR^{-1}n_R,\\
\|\delta D f_R\|+\|Ug_R\|&\le CR^{-5/2}n_R,
\qquad
\sum_R n_R^2\le C_E\|\psi\|^2.
\end{aligned}
\tag{2}
$$

The sequence $n_R$ may include the retained graph norm, the weighted complementary norm, and the weighted bulk-source norm, together with a bounded number of neighboring annuli and the finite normalized-charge orbit. Their square sums are controlled separately by the source map. No pointwise domination of a source annulus by only the nearby physical mass is assumed. The same scalar-channel statements hold in the regular $1+1+1$ chart.

On compact physical energy windows, the undifferentiated spectral feedback in the adapted-channel note gives the corresponding operator-norm bounds $g_R=O_I(R^{-3/2})$ and $g_R=O_I(R^{-1})$ in the charge form norm. The extraction graph bound and the charge-block estimates then give the other local bounds in (2), with $C_I\|u\|$ in place of $n_R$ for $u\in E_I(H_3)\mathcal H$. The same is true for $Qu$, since $Q$ preserves this spectral window. Geometric summation of a strictly negative annular power suffices below; no weighted localization identity for arbitrary spectral vectors is required.

The two comparison inputs are

$$
\begin{aligned}
\|(L_{21,2}-L_{111})u\|
&\le CR^{-3/2}\|u\|+CR^{-2}q_3[u]^{1/2},\\
\|(J_{21}J_2-J_{111})f\|
&\le C\bigl(R^{-3/2}\|f\|+R^{-2}\|\nabla f\|\bigr).
\end{aligned}
\tag{3}
$$

The first is the actual-input [regular graph comparison](regular-chart-graph-comparison.md); the second is the known-section comparison in the adapted-channel note. These statements compare exact charts after the linear oblique normal transformation, its positive density, and the common Cartan Clifford identification.

## Weak block identity

Use an inner product linear in its second argument. For a symmetric local generator $\mathcal A$, define

$$
\mathfrak c_Q(\mathcal A)[u,v]
=i\langle Qu,\mathcal Av\rangle
-i\langle\mathcal Au,Qv\rangle.
\tag{4}
$$

Suppose first that $\mathcal A=JaJ^*$, with zero action on the outer complement. For $u=Jf+g$ and $v=Jh+k$, the exact block identity is

$$
\begin{aligned}
\mathfrak c_Q(\mathcal A)[u,v]
={}&\mathfrak c_S(a)[f,h]\\
&+i\langle\delta Df+Ug,ah\rangle
-i\langle af,\delta Dh+Uk\rangle .
\end{aligned}
\tag{5}
$$

The complementary charge $C$ and $Bf$ disappear because the generator has retained output. In particular, (5) contains no $a g$, $\nabla g$, or second derivative of a retained coefficient.

On the common smooth core, the Hamiltonian current is

$$
\mathfrak c_{H_3}(\mathcal A)[u,v]
=\mathfrak c_Q(\mathcal A)[Qu,v]
+\mathfrak c_Q(\mathcal A)[u,Qv].
\tag{6}
$$

The middle terms cancel by symmetry of $\mathcal A$. For $u=v=\psi$, $H_3\psi=E\psi$, the left side is zero whenever the local current is defined. Its right side uses the retained coefficients of $\psi$ and $Q\psi$, both controlled by (2).

The relevant model generator in a $2+1$ chart is $a=A_2+a_y$, where $A_2$ is the actual adapted SU(2) generator and $a_y$ is the outer dilation. On the regular annulus,

$$
\|af_R\|\le CR\|f_R\|_{D(K^{1/2})}.
\tag{7}
$$

Indeed, the $a_y$ term is controlled by the positive outer kinetic form. The $A_2$ term differentiates the internal scalar extraction, whose $H^1$ norm is bounded by the SU(2) extraction graph estimate. Its scalar radius is $O(R)$ on this localized neck. This uses no control of the full internal kinetic energy by $H_2$.

More generally let $w$ be a smooth slow radius weight with

$$
|w|\le CR^b,\qquad |\nabla w|\le CR^{b-1}
\tag{8}
$$

on the annulus, and replace $a$ by its symmetric weighted version $a_w=(wa+aw)/2$. The same proof gives $\|a_wf_R\|\le CR^{b+1}n_R$. Equations (2), (5), and (6) therefore bound each bulk comparison error by

$$
C_E R^{b-3/2}n_R(u)n_R(v).
\tag{9}
$$

The choice $b=1$ is admissible and gives $R^{-1/2}$. A derivative of $w$ has already been included in (8).

All identities can be proved with fixed annular cutoffs on the physical smooth core. Fixed-radius elliptic regularity and the smooth compact fast kernels justify approximation of an actual spectral vector and its charge image. Only the first-order norms displayed in (2) and (7) enter the resulting uniform bound. This is a use of local domain regularity at each fixed radius, not a uniform slow $H^2$ estimate.

## The child complement in the neck

Let $f_0=L_{111}u$ be the common scalar coefficient and let $f_j=L_{21,j}u$ be a singly extracted coefficient. Write $T_j=J_{2,j}$ for the internal scalar embedding, including the fixed Jacobi and Clifford identification. The actual regular decomposition and (3) imply

$$
\boxed{\ \|f_j-T_jf_0\|\le CR^{-3/2}n_R.\ }
\tag{10}
$$

To see this, use $u=J_{111}f_0+g_0$ and

$$
f_j-T_jf_0
=L_{21,j}g_0
+L_{21,j}(J_{111}-J_{21,j}T_j)f_0.
\tag{11}
$$

The extraction is a contraction, $g_0$ has the norm bound in (2), and $f_0$ has the free scalar $H^1$ bound. Formula (11) also proves

$$
\|(1-T_jT_j^*)f_j\|\le CR^{-3/2}n_R.
\tag{12}
$$

Thus the singly extracted internal complement has not been discarded. Its small $L^2$ norm, rather than a differentiated complementary reconstruction, will pay its partition current.

The individual graph norms of $f_j$, $T_jf_0$, and their difference are bounded by $Cn_R$. This follows from the outer extraction graph estimate and the SU(2) graph-bounded projection. No small graph norm for their difference is asserted.

## Partition transport

Let $\theta_j$ be a real squared partition on the common regular scalar cone,

$$
\sum_j\theta_j^2=1,\qquad
z\cdot\nabla\theta_j=0,\qquad
|\nabla^k\theta_j|\le C_kR^{-k},
\tag{13}
$$

and use compatible physical extensions. Write $M_j=[S_j,\theta_j]$. On a channel core, the exact localization identity is

$$
\begin{aligned}
\mathfrak c_{S_j}(\theta_j a_{j,w}\theta_j)[f,h]
={}&\mathfrak c_{S_j}(a_{j,w})[\theta_jf,\theta_jh]\\
&-i\langle M_jf,a_{j,w}\theta_jh\rangle
+i\langle a_{j,w}\theta_jf,M_jh\rangle .
\end{aligned}
\tag{14}
$$

Call the second line the partition transport. It contains one derivative on one input; estimating it as a product of two differentiated chart differences would be an unnecessary loss.

First consider fully scalar coefficients. Let $f_j=f_0+d_j$ and $h_j=h_0+e_j$. In the term containing $a_w\theta_je_j$, integrate $a_w$ onto $M_jf_0$. The estimates

$$
\|M_j\|\le CR^{-1},\qquad
\|a_wM_jf_0\|\le
CR^b\bigl(\|\nabla f_0\|+R^{-1}\|f_0\|\bigr)
\tag{15}
$$

give

$$
|\mathfrak T_j[f_j,h_j]-\mathfrak T_j[f_0,h_0]|
\le CR^b\bigl(\|d_j\|\|h_j\|_{H^1}
+\|e_j\|\|f_0\|_{H^1}\bigr),
\tag{16}
$$

with the analogous terms from the adjoint half of (14). There is no derivative of $d_j$ or $e_j$. The common scalar terms sum to zero: $a_w$ commutes with the degree-zero $\theta_j$, and

$$
\sum_j\theta_j[S_0,\theta_j]
=[S_0,\tfrac12\sum_j\theta_j^2]=0.
\tag{17}
$$

For singly extracted data, replace $f_0,h_0$ in this argument by $T_jf_0,T_jh_0$ and use (10). The same integration by parts is legitimate. On the internal scalar range, $A_2+a_y$ is the common total Cartan dilation; $a_y$ commutes with the internal scalar embedding. The known parameter derivatives and oscillator moments give

$$
\|a_{j,w}M_jT_jf_0\|\le CR^b\|f_0\|_{H^1}.
\tag{18}
$$

For the $A_2$ term in (18), the scalar extraction is applied to $M_jT_jf_0$ before differentiation. Its leading coefficient is the common slow Clifford symbol times $d\theta_j$, of size $R^{-1}$, with derivative of size $R^{-2}$. The $a_y$ term differentiates this known multiplier and the known section directly. Both use only one derivative of $f_0$. No estimate for $a_{j,w}(f_j-T_jf_0)$ is needed.

The physical cutoff symbol and its scalar compression differ by the bra remainder already established in the regular graph comparison. Its size is $R^{-5/2}$; after pairing with a generator of size $R^{b+1}$ it has the same admissible power $R^{b-3/2}$. Acting on the child complement, the uncompressed cutoff symbol has norm $O(R^{-1})$, and (10) pays that part exactly as in (16). This retains the physical Clifford coefficient rather than assuming that an arbitrary fast Clifford multiplier preserves the vacuum.

Combining (10), (14)--(18) therefore proves the actual neck estimate

$$
\boxed{\
|\mathfrak T_{\mathrm{neck},R}[u,v]|
\le C R^{b-3/2}n_R(u)n_R(v).
\ }
\tag{19}
$$

It includes the covariance, density, and coordinate remainders of the chart comparison. Constants are uniform on the fixed overlap, but not as its minimum normalized root distance tends to zero.

## Consequence and boundary

For $b=0$, the exterior error in (19) tends to zero in operator norm after compression to a compact physical energy window. The same is true for the bulk error (9). The bounded-radius part is compact: the localized spectral projection has the physical local elliptic regularity, and Rellich compactness supplies the compact factor in these first-order bilinear expressions. Thus the comparison error associated with this regular overlap is a compact spectrally compressed weak form. This conclusion does not require norm smallness of $(A_{21}-A_{111})E_I(H_3)$.

For $b=1$ and an eigenstate, (2), (9), and (19) give

$$
\sum_{R\ge R_0}
\bigl(|\mathfrak E_{\mathrm{bulk},R}|
+|\mathfrak T_{\mathrm{neck},R}|\bigr)
\le C_E R_0^{-1/2}\|\psi\|^2.
\tag{20}
$$

The weight is the common total slow radius on the neck, comparable to the actual physical radius. Smooth bounded truncations with (8) have the same constants. Equation (20) controls the displayed charge-level errors. It is not by itself the full Hamiltonian partition estimate: the conversion below adds a bounded, summable $Cn_R^2$ error at linear weight, without the $R_0^{-1/2}$ factor.

Two further steps are logically distinct; the first is completed in the linked coupled-escape synthesis.

* A first-moment proof needs a uniform positive lower bound for the assembled weighted bulk current on the bounded-energy continuous child. A decoupled product LAP is a resolvent estimate and does not state this weighted virial inequality. The compact remainder in the SU(2) Mourre estimate, tensored with the outer identity, is not compact in the full product space; multiplying it by an unbounded outer radius also requires a separate estimate. The already controlled bounded point-child and high-energy bands may be used, but their elimination and the continuous-child positivity must appear in the actual inequality.
* A full Mourre theorem additionally needs a self-adjoint realization of the assembled generator, its resolvent commutator regularity, and the global model comparison. A sum of the channel generators on overlapping ranges is not automatically self-adjoint. Equations (5), (6), and (19) prove a controlled weak overlap current; they do not provide those operator assertions.

The useful new conclusion is therefore narrower than a global propagation theorem and stronger than local scalar-source matching: the actual first-order partition current, including the singly extracted child complement, has the linear-weight summability needed at the regular neck.

## Filtered internal correction

The proper-child positivity problem has the following additional concrete input. Write $H=H_2$, let $A=A_2$ be the actual SU(2) adapted generator, and put $b=\langle B\rangle$. Fix a real $\eta\in C_c^\infty(\mathbb R)$, equal to one on $[0,\Lambda_0]$, with spectral support in $[0,\Lambda_1]$ on the nonnegative spectrum, where $\Lambda_1>\Lambda_0$. The filter can be fixed before choosing the accuracy below.

There is a bounded self-adjoint correction $C_{\eta,\varepsilon}$ such that, as a spectrally filtered commutator,

$$
\begin{aligned}
A_{\mathrm{eff}}&=\eta(H)A\eta(H)+C_{\eta,\varepsilon},\\
B_{\mathrm{eff}}&=i[H,A_{\mathrm{eff}}]\in\mathcal B(\mathcal H_2),\\
\Pi_{\mathrm o}B_{\mathrm{eff}}\Pi_{\mathrm o}
&\ge 2H\Pi_{\mathrm o}-\varepsilon\Pi_{\mathrm o},
\qquad
\Pi_{\mathrm o}=\mathbf1_{[0,\Lambda_0]}(H)P_{\mathrm c}.
\end{aligned}
\tag{21}
$$

In particular the weaker lower bound $H-\varepsilon$ requested for the bounded continuous band holds. This statement includes zero internal energy; it does not claim strict positivity there. The construction and estimates below are for a symmetric filtered current. They do not separately assert a self-adjoint realization of $A_{\mathrm{eff}}$ or of the full SU(3) assembled generator.

### Global comparison through zero

The SU(2) compact resolvent-commutator comparison is not restricted to a positive-energy filter. It gives

$$
B_0:=\eta(H)i[H,A]\eta(H)
=2H\eta(H)^2+K_\eta,\qquad K_\eta\in\mathcal K,
\tag{22}
$$

with $B_0$ bounded and self-adjoint. To verify the zero endpoint directly, set $R=(H+1)^{-1}$, $R_0=(K_0+1)^{-1}$, where $K_0$ is the free scalar SU(2) channel. The established comparison is

$$
i[R,A]\equiv I\,i[R_0,a]\,I^*\pmod{\mathcal K}.
$$

Sandwich it with $g(H)=(H+1)\eta(H)$. Functional-calculus intertwining applies because $g$ is continuous and vanishes at infinity; it makes no requirement that $\eta$ vanish near zero. Since

$$
B_0=-g(H)i[R,A]g(H),\qquad
i[R_0,a]=-2K_0R_0^2,
$$

the result is $B_0\equiv I\,2K_0\eta(K_0)^2I^*\equiv2H\eta(H)^2$, proving (22).

### Bounded correction

For $T>0$, define

$$
\begin{aligned}
C_T&=\frac1T\int_0^T(T-s)e^{isH}B_0e^{-isH}\,ds,\\
B_T&=\frac1T\int_0^Te^{isH}B_0e^{-isH}\,ds.
\end{aligned}
\tag{23}
$$

Both integrals are norm integrals. All operators in their integrands have spectral support in $[0,\Lambda_1]$ on both sides. Integration by parts therefore gives the bounded-operator identity

$$
i[H,C_T]=B_T-B_0,\qquad
\|C_T\|\le\tfrac T2\|B_0\|,\qquad
\|B_T\|\le\|B_0\|.
\tag{24}
$$

This constructs the correction without presuming domain invariance under a time evolution of the unbounded filtered generator.

For every compact $K$,

$$
\left\|
\frac1T\int_0^Te^{isH}P_{\mathrm c}KP_{\mathrm c}e^{-isH}\,ds
\right\|\longrightarrow0.
\tag{25}
$$

A direct proof suffices. Approximate the compact operator by finite sums of rank-one operators with vectors in $P_{\mathrm c}\mathcal H_2$. For a rank-one operator, the squared Hilbert--Schmidt norm of its average is the integral of

$$
\left|\frac1T\int_0^Te^{is(\lambda-\mu)}\,ds\right|^2
$$

against the product of the two scalar spectral measures. Both measures are nonatomic. Their product assigns zero mass to the diagonal $\lambda=\mu$, so dominated convergence proves Hilbert--Schmidt, hence operator-norm, convergence. Compact approximation proves (25). This argument allows singular continuous spectrum as well; no zero-uniform LAP is being inserted.

Apply (25) to $K_\eta$ and choose $T=T(\eta,\varepsilon)$ so that the norm in (25) is at most $\varepsilon$. Equations (22)--(24) give (21) with $C_{\eta,\varepsilon}=C_T$ and $B_{\mathrm{eff}}=B_T$. The construction removes the compact remainder on the continuous subspace in norm, rather than discarding it after tensoring with the outer identity.

For every physical charge $Q_\alpha$ with $Q_\alpha^2=H$,

$$
\|[Q_\alpha,C_T]\|
\le2\sqrt{\Lambda_1}\|C_T\|.
\tag{26}
$$

Indeed, $C_T=E_{[0,\Lambda_1]}(H)C_TE_{[0,\Lambda_1]}(H)$ and $Q_\alpha$ commutes with this energy projection. No spatial localization of $C_T$ is claimed.

### Position and tube estimate

The actual SU(2) extraction bounds imply the global estimate

$$
\boxed{\
\|Au\|\le C_A\bigl(\|bQ_\alpha u\|+\|u\|\bigr).
\ }
\tag{27}
$$

For completeness, let $L$ be the scalar extraction and $F_\alpha=S_\alpha L-LQ_\alpha$. The annular charge-block bounds, summed with bounded overlap, give

$$
\|rF_\alpha u\|\le C\|u\|_{D(Q_\alpha)}.
\tag{28}
$$

This uses the actual annular estimates; the unweighted tail estimate $\|\mathbf1_{r>R}F_\alpha\|\le CR^{-1}$ alone would not justify (28). Weighted free ellipticity gives

$$
\|aLu\|\le C\bigl(\|rS_\alpha Lu\|+\|Lu\|\bigr).
$$

Now $rLQ_\alpha$ is bounded by $bQ_\alpha$ on the fast-kernel support, and (28) controls the defect. Since $b\ge1$, the remaining unweighted charge norm is absorbed into $\|bQ_\alpha u\|$. Bounded weight truncation and closedness supply the domain statement in (27). The finitely many physical charges have one common constant.

Every Schwartz function $g$ of $Q_\alpha$ has a bounded commutator with $b$:

$$
\|[b,g(Q_\alpha)]\|
\le C\int_{\mathbb R}|t|\,|\widehat g(t)|\,dt.
\tag{29}
$$

This follows from the bounded multiplication operator $[Q_\alpha,b]$, the Fourier formula, and bounded truncations of $b$. In particular it applies to $\eta(H)$, $Q_\alpha\eta(H)$, and $H\eta(H)$.

Put $m_\eta=\|\eta\|_\infty$ and

$$
D_\eta=
\|[b,Q_\alpha\eta(H)]\|
+m_\eta\|[b,Q_\alpha]\|.
$$

Using

$$
[b,\eta(H)]Q_\alpha
=[b,Q_\alpha\eta(H)]-\eta(H)[b,Q_\alpha]
$$

in (27) proves

$$
\boxed{\
\|A_{\mathrm{eff}}f\|
\le C_A m_\eta^2\|bQ_\alpha f\|
+\left(C_A m_\eta D_\eta+C_A m_\eta^2+\|C_T\|\right)\|f\|.
\ }
\tag{30}
$$

If $f(B,y)$ has physical support $b\le\delta r$, where $r=\langle y\rangle$, the locality of $Q_\alpha$ in $B$ gives the desired proper-tube estimate

$$
\boxed{\
\|A_{\mathrm{eff}}f\|
\le C_A m_\eta^2\delta\|rQ_\alpha f\|
+C_{\eta,T}\|f\|.
\ }
\tag{31}
$$

The coefficient $C_A m_\eta^2$ is independent of $\delta$, $T$, and $\varepsilon$. With a fixed filter $0\le\eta\le1$, all deterioration as $\varepsilon\downarrow0$ is confined to the additive constant, through $T$. Equation (31) is integrated in $y$ after applying the internal estimate at each fixed $y$.

There is also the useful charge-commutator bound

$$
\|[Q_\alpha,A_{\mathrm{eff}}]f\|
\le C_\eta^{(1)}\|bf\|+C_{\eta,T}^{(0)}\|f\|,
\qquad
C_\eta^{(1)}
\le C_A\left(\|Q_\alpha\eta(H)\|^2
+m_\eta\|H\eta(H)\|\right).
\tag{32}
$$

To obtain it, estimate $Q_\alpha\eta A\eta f$ and $\eta A\eta Q_\alpha f$ separately with (27). Their weighted inputs are $bQ_\alpha\eta f$ and $bH\eta f$, respectively. Commute $b$ through these Schwartz spectral functions using (29), and add (26). Thus $C_\eta^{(1)}$ is independent of $T$ and $\delta$. On physically supported tube inputs its growing term is at most $C_\eta^{(1)}\delta\|rf\|$. Equations (30)--(32) extend from the core by the displayed weighted bounds.

### Application boundary

The support hypothesis in (31) belongs to the physical input $f$, before applying the internal spectral filter or $P_{\mathrm c}$. Neither $\eta(H)f$ nor $\Pi_{\mathrm o}f$ is claimed to retain that support. The bounded correction is internal and commutes with the outer scalar weight $r(y)$, so its contribution multiplied by $r$ has an order-one cutoff cost when the cutoff derivative is $O(r^{-1})$.

For the unweighted product bulk, (21) supplies precisely the missing bounded-band continuous positivity. For outer weights, bounded point-child and high-energy contributions can be treated using their already proved weighted norms and the boundedness of $B_T$. The [weighted orbit calculation](su3-weighted-orbit-energy.md) now writes the weighted base-generator identity and controls its product-rule terms; (21) by itself is an unweighted inequality. The estimates (31)--(32) make the dependence on the tube width available for that next step, without assuming that a nonlocal spectral projection preserves a conic support.

## Hamiltonian partition conversion

There is an additional term when (14) is converted to a model Hamiltonian current. If $h=Sf-F$, then replacing $\theta h$ by $S(\theta f)$ also introduces $[S,\theta]f$. Thus the charge transport in (14) alone is not the full Hamiltonian product rule. On the regular neck this omission can be repaired using an inhomogeneous version of the actual SU(2) complementary reconstruction.

### Inhomogeneous inner complement

Let $f,h$ be the singly extracted outer coefficients of $\psi,Q\psi$, localized to a slightly enlarged regular neck. Their exact charge equations have the form

$$
Sf-h=F,\qquad Sh-Ef=G,\qquad
\|F_R\|+\|G_R\|\le CR^{-1}n_R.
\tag{33}
$$

The full cutoff sources, rather than only their bulk part, are allowed in this bound. Equation (33) follows from the actual outer source identity; every added neck or annular derivative has size $R^{-1}$. In particular it does not assume that the singly extracted coefficient is an eigenvector of the product Hamiltonian.

For a complementary test $z$, the exact weak equation is

$$
q_K(f,z)-E\langle f,z\rangle
=\langle F,Sz\rangle+\langle G,z\rangle .
\tag{34}
$$

Let $P_2=T T^*$ be the internal scalar projection and write $f=T f_s+g_2$. Since $P_2$ is independent of $y$, the internal complementary form gap remains valid for $K=H_2-\Delta_y/2$:

$$
L_{\perp,R}-E\ge cR.
$$

Put $z=(L_{\perp,R}-E)^{-1/2}v$ in (34). Its form norm is bounded by $C\|v\|$ and its ordinary norm by $CR^{-1/2}\|v\|$. Thus the inhomogeneous complementary source has norm at most $CR^{-1}n_R$ in this normalized form dual.

The [actual SU(2) Schur formula](su2-positive-eigenfunction-decay.md), equations (19)--(21), applies verbatim with the spectator free coordinate $y$. Its off-diagonal charge block has size $R^{-3/2}\|f_s\|_{H^1}+R^{-1}\|f_s\|$, while the two normalized complementary adjoints have norms $O(R^{-3/2})$ and $O(1)$. Combining its homogeneous minimizer with the source just estimated gives

$$
\boxed{\
\|g_{2,R}\|\le CR^{-3/2}n_R,\qquad
\|g_{2,R}\|_{D(K^{1/2})}\le CR^{-1}n_R.
\ }
\tag{35}
$$

This is stronger than the merely bounded inner graph norm following (12). It comes from the approximate product equation, not by differentiating the geometric chart comparison.

On the enlarged neck, $|B|\le CR$ and the internal Yukawa norm is at most $CR$. Hence (35) also gives the physical derivative estimate

$$
\|\nabla_{B,y}g_{2,R}\|^2
\le Cq_K[g_{2,R}]+CR\|g_{2,R}\|^2
\le CR^{-2}n_R^2.
\tag{36}
$$

All constants are uniform for $E$ below the fixed ceiling, after increasing the inner radius. The construction uses the actual localized form domains and the same bounded-overlap families as (2).

### Scalar first derivative

The improved inner graph bound makes the fully scalar nested charge source a bulk $O(R^{-5/2})n_R$ term plus the explicit cutoff symbol. Indeed,

$$
\|U_2g_{2,R}\|
\le C\left(R^{-3/2}q_K[g_{2,R}]^{1/2}
+R^{-1}\|g_{2,R}\|\right)
\le CR^{-5/2}n_R.
\tag{37}
$$

Use a common enlarged physical cutoff before comparing nested and regular extraction. Its principal scalar cutoff symbol is the same in both charts; the difference of the physical symbols is the known $R^{-5/2}$ bra remainder. For $d=f_{s,j}-f_0$ and $d_Q=h_{s,j}-h_0$, the extracted charge equations therefore imply

$$
S_0d=d_Q+O(R^{-5/2})n_R.
\tag{38}
$$

If an auxiliary cutoff is retained explicitly, its additional term is $[S_0,\chi]\widetilde d=O(R^{-1})\,O(R^{-3/2})n_R$, with the same rate. The actual graph comparison applies to both $\psi$ and $Q\psi$, so $\|d\|+\|d_Q\|\le CR^{-3/2}n_R$. Free scalar ellipticity now yields

$$
\boxed{\ \|f_{s,j}-f_0\|_{H^1}\le CR^{-3/2}n_R.\ }
\tag{39}
$$

This first-derivative comparison holds on the eigenstate charge orbit. It assumes no scalar $H^2$ estimate and no parameter differentiation of the unknown physical complement.

### Full product current

For a real model cutoff $\theta$, the full Hamiltonian partition term is, up to the immaterial choice of overall commutator sign,

$$
2\operatorname{Re}i
\langle a_w\theta f,[K,\theta]f\rangle,
\qquad
[K,\theta]=-\nabla\theta\cdot\nabla-\tfrac12\Delta\theta .
\tag{40}
$$

The derivatives in (40) are the physical internal and outer derivatives. Use an intrinsic slow extension of the common scalar cutoff in the regular neck. Multiplication then intertwines the internal scalar embedding on its compact fast support. Other compatible physical extensions have the previously retained bra errors.

The known scalar section, density, and normal-coordinate differential give

$$
\|([K,\theta]T-T[K_0,\theta])f_s\|
\le C\left(R^{-2}\|f_s\|+R^{-5/2}\|\nabla f_s\|\right),
\tag{41}
$$

where $K_0=-\Delta_{x,y}/2$. This estimate uses only one derivative of $f_s$: a slow derivative of the section costs $R^{-1}$ and multiplies $d\theta=O(R^{-1})$; the normal component of the cutoff gradient is $O(|Y|/R^2)$ and a fast derivative of the section costs $R^{1/2}$. Their product is $O(R^{-2})$ in fast norm. Density and coefficient derivatives have the same homogeneous bound. The remaining slow first-order coefficient has fast-bra size $O(R^{-5/2})$.

Equations (35)--(36) imply

$$
\|[K,\theta]g_2\|\le CR^{-2}n_R,\qquad
\|a_w\theta g_2\|\le CR^b n_R.
\tag{42}
$$

For the second estimate, the internal adapted generator annihilates the child complement, and the outer dilation is controlled by $\|\nabla_y g_2\|\le CR^{-1}n_R$. The common radial weight and slow cutoff commute with the internal projection on this chart. The retained bounds are

$$
\|a_w\theta T f_s\|\le CR^{b+1}n_R,\qquad
\|[K,\theta]T f_s\|\le CR^{-1}n_R.
$$

Expanding (40) with $f=T f_s+g_2$, every term containing $g_2$, and the embedding remainder (41), is consequently bounded by

$$
CR^{b-1}n_R^2.
\tag{43}
$$

The scalar chart differences in (39) contribute the smaller $CR^{b-3/2}n_R^2$. The common scalar term is not identically zero. Instead,

$$
\sum_j\theta_j[K_0,\theta_j]
=\tfrac12\sum_j|\nabla\theta_j|^2.
\tag{44}
$$

As $a_w$ commutes with the degree-zero cutoffs, the aggregate common scalar transport is the commutator of $a_w$ with the multiplier in (44). This is an IMS term of size $CR^{b-2}n_R^2$. Thus the complete Hamiltonian partition conversion satisfies

$$
\boxed{\
|\mathfrak T^{H}_{\mathrm{neck},R}|
\le CR^{b-1}n_R^2,\qquad
\sum_R|\mathfrak T^{H}_{\mathrm{neck},R}|
\le C_E\|\psi\|^2\quad(b=1).
\ }
\tag{45}
$$

This is the full linear neck estimate needed in the weak eigenstate argument. It corrects the possible inference that the charge cancellation alone proves (45), and it replaces the stronger $R^{-1/2}$ tail rate by a bounded summable error for the additional conversion terms. The global positivity and weighted product-rule terms are supplied in [coupled escape current](su3-coupled-escape.md), which combines this full Hamiltonian estimate with the corrected child current to prove the all-label first moment on compact positive intervals. No zero-uniform claim is made.
