# Refined transport of the actual stopped source

## Result

The complete actual forest diagonal is a five-halves source. The new local estimate is linear in the curvature of the retained matrices,

$$
\|W_\alpha(b)\|\le P_N\frac{\delta_b}{B^3},
\qquad
\delta_b^2=\sum_{i<j}\|[b_i,b_j]\|_{\mathrm{HS}}^2.
\tag{1}
$$

It retains the original center-transport phase and the original positive-overlap common section. An ordered finite-matrix commutator expansion proves (1); it does not approximate the retained tuple by a commuting tuple. The weighted canonical form then supplies the curvature factor on the actual prefix coefficients. The original suffix reconstruction defect completes the full forest estimate.

There is also a stronger orbital comparison. On a matching retained product, freeze only the argument of the actual input, while leaving the entire amplitude at its original output point. The resulting error has five-halves weight before stopped spectral filtering. The actual full charge graph controls its derivative, including every original free-center derivative. Consequently the free-center double-divergence obstruction in [Stopped common refinement](stopped-common-refinement.md) is removed on these blocks.

A single auxiliary output refinement, independent of the input tree label, further resolves the geometric mismatch of retained dimensions. Every final auxiliary leaf has sufficiently small radius relative to the original ancestor. It therefore refines every original input terminal flag occurring on the joint kernel. An exact partial slice inside the input blocks retains the missing variables as integration variables. Two Cauchy--Schwarz estimates in the joint physical kernel, followed by an exact cancellation of the relative half-density, prove the five-halves orbital estimate for the full label sum. Thus both the diagonal and all-coordinate orbital contributions are now actual global sources. The leading scalar/phase partial integral remains; no full positive-band or point-spectrum conclusion is asserted.

This is a fiftieth-batch forward derivation. The entry was reread in full. The accepted forty-ninth-batch refinement and spectral-module argument are used without an independent audit. Constants denoted by $P_N$ are fixed polynomials in the accepted rank and collar budgets, and may also depend on the fixed energy and proof-neck parameters where stated. No exponent is optimized.

## Actual graph and weighted form

Use the original canonical charge on a stopped product, including its original free centers. For a Hilbert-valued coefficient $\xi$ put

$$
\mathfrak q_T[\xi]=\frac1{16}\sum_{\alpha=1}^{16}\|T_\alpha\xi\|^2,
\qquad
\Omega=(R_0^2+|x|^2)^{1/2},\qquad R_0\ge1.
\tag{2}
$$

The canonical Hamiltonian form has the BFSS decomposition

$$
H_T=-c_0\Delta_x+V_4+V_F,
\qquad V_4\ge0,
\qquad \|V_F(x)\|\le P_N\Omega.
\tag{3}
$$

The coordinates $x$ in (2)--(3) include all retained internal coordinates and all free centers. The quartic term is a fixed positive normalization of the squared retained curvature. Set $w=\Omega^{-1/2}$. The charge product rule and $|dw|\le C\Omega^{-3/2}$ give

$$
\mathfrak q_T[w\xi]
\le 2R_0^{-1}\mathfrak q_T[\xi]
+P_NR_0^{-3}\|\xi\|^2.
\tag{4}
$$

Apply (3) to $w\xi$. The negative part of the fermion term costs at most $P_N\|\xi\|^2$, and the difference between $\nabla(w\xi)$ and $w\nabla\xi$ costs at most $P_NR_0^{-3}\|\xi\|^2$. Thus

$$
\boxed{
\|\Omega^{-1/2}\nabla_x\xi\|^2
+\|\Omega^{-1/2}\delta_x\xi\|^2
\le P_N\left[
R_0^{-1}\mathfrak q_T[\xi]
+(1+R_0^{-3})\|\xi\|^2
\right].
}
\tag{5}
$$

Here $\delta_x$ is the aggregate curvature of the retained internal factors. A compact core approximation followed by form closedness proves (4)--(5) on the ordinary canonical charge graph. No $H_T\xi$ or derivative of a forcing term is assumed.

The actual coefficients used below have this graph. Initially they satisfy the accepted forced equation

$$
T_\alpha\chi=q\chi\Gamma_\alpha+g_\alpha,
\qquad \|\Omega g\|_{\mathrm{rms}}<\infty.
\tag{6}
$$

For an unchanged auxiliary step $G_j$, use the convention

$$
E_{j,\alpha}=(T_{j+1,\alpha}+B_{j,\alpha}^{\rm loc})G_j-G_jT_{j,\alpha}.
\tag{7}
$$

Writing $\xi_{j+1}=G_j\xi_j$, its exact canonical forcing is

$$
g_{j+1,\alpha}
=G_jg_{j,\alpha}+E_{j,\alpha}\xi_j
-B_{j,\alpha}^{\rm loc}\xi_{j+1}.
\tag{8}
$$

On the macroscopic active supports, the forced-child estimate and the critical local correction give the recurrence from [Stopped common refinement](stopped-common-refinement.md):

$$
\mathcal G_{j+1}
\le(1+A_NL^{-3/2})\mathcal G_j
+\left[B_N+A_NL^{-3/2}(1+|q|)\right]\mathcal M,
\qquad \mathcal G_j=\|\Omega_jg_j\|_{\mathrm{rms}}.
\tag{9}
$$

Choose the proof neck so that $NA_NL^{-3/2}\le1$. There are at most $N-1$ splits. Both the ordinary graph and the first-power source remain bounded with polynomial constants. Every original free-center charge is included throughout this recurrence. This is the input to (5), rather than a claim that a bounded stopped spectral band alone controls free-center derivatives.

## Orbital comparison using the input derivative

First take a matching-leaf block in the precise sense of [Stopped common refinement, equation (38)](stopped-common-refinement.md#orbital-transport-on-a-matching-leaf). Its actual kernel is

$$
(K_\alpha\xi)(x)
=\int a_\alpha(x,t)\xi(\Phi_t(x))\,dt,
\qquad \Phi_t(x)=x+\Delta(x,t),
\tag{10}
$$

with

$$
|\Delta(x,t)|\le P_N|t|^2/\Omega,
\qquad
\|D_x\Delta(x,t)\|\le P_N|t|^2/\Omega^2.
\tag{11}
$$

The amplitude includes the original critical Clifford one-form, every scalar profile, collar, common-band cutoff, fast gate, nested Gaussian, finite fermion implementation and half-density. Define a different leading multiplier from the density-transport multiplier used there:

$$
(L^0_\alpha\xi)(x)
=\left[\int a_\alpha(x,t)\,dt\right]\xi(x).
\tag{12}
$$

No amplitude is evaluated at a shifted point in (12). The fundamental theorem of calculus, initially on a smooth core, gives

$$
(K_\alpha-L^0_\alpha)\xi(x)
=\int_0^1\!\int
a_\alpha(x,t)\Delta(x,t)\cdot
\nabla_x\xi(x+s\Delta(x,t))\,dt\,ds.
\tag{13}
$$

All derivatives fall on the input. In particular (13) uses no second derivative of an original spectral-gap cutoff or derivative of the original one-form $\beta$.

For clarity, the operator bound can be obtained by transposing the already established density-current argument. Put $\Phi_{s,t}=I+s\Delta_t$ and define the reverse current on output tests by

$$
J^{\rm rev}_\alpha\eta
=\int_0^1\!\int
(\Phi_{s,t})_*
\left[\Delta(x,t)a_\alpha(x,t)^*\eta(x)\,dx\right]dt\,ds.
\tag{14}
$$

The pushforward acts on vector densities. Pairing with a test input gives exactly

$$
K_\alpha^*-(L^0_\alpha)^*
=-\operatorname{div}_xJ^{\rm rev}_\alpha.
\tag{15}
$$

The same original Gaussian row and column estimates used for the forty-ninth-batch current apply with fixed weights distributed between the two comparable endpoints. The critical coefficient contributes $\Omega^{-1}$, (11) contributes $|t|^2/\Omega$, and the Gaussian second moment contributes $P_N/\Omega$. The homotopy Jacobians are uniformly bounded. Consequently

$$
\|\Omega_{\rm in}^{1/2}J^{\rm rev}_\alpha
\Omega_{\rm out}^{5/2}\|\le P_N.
\tag{16}
$$

Equivalently, the weighted kernel in (13), acting on $\Omega^{-1/2}\nabla\xi$, is bounded by the normalized Gaussian envelope times $P_N\Omega|t|^2$. Its row and pulled-back column bounds follow from the second and fourth Gaussian moments. Duality in (15), followed by (5), proves

$$
\boxed{
\|\Omega_{\rm out}^{5/2}(K_\alpha-L^0_\alpha)\xi\|
\le P_N\|\Omega_{\rm in}^{-1/2}\nabla_x\xi\|
\le P_N\bigl(\mathfrak q_T[\xi]^{1/2}+\|\xi\|\bigr).
}
\tag{17}
$$

The estimate extends by the graph approximation in (5). It includes original free-center directions. The resulting charge source is already Hilbert-valued with five-halves weight, so squaring the charge equation introduces no new divergence here. Original outer analysis or synthesis maps preserve this source class. On the output band $P_I(H_s)$, its five-halves norm supplies the bounded stopped-charge numerator $F$, and its weaker three-halves norm supplies $G$, as in [Stopped band propagation](stopped-band-propagation.md).

The leading $L^0$ need not be self-adjoint even when the original pair of kernel blocks is self-adjoint. Equation (17) is a replacement of the source on the actual graph coefficient; it does not define a new self-adjoint comparison Hamiltonian.

## A universal auxiliary output refinement

The geometric construction now removes the matching-dimension premise at the level of the actual kernel representation. It differs from the target-gap construction of the forty-ninth batch in one respect: the auxiliary activity decision is independent of every input tree label.

The original primary aperture is still $\delta=(8\sqrt N)^{-1}$. At every original exterior split, its child radius is at least its adaptive radius. Together with the original root partition, this gives a common macroscopic lower bound for every selected original edge gap. After allowing the original fast-radius buffer, one may take

$$
\gamma_{\rm orig}
=\frac{\delta}{32\sqrt{1+\delta^2}\,N^{3/2}},
\qquad g_{\rm edge}\ge\gamma_{\rm orig}\Omega.
\tag{18}
$$

Choose $0<\varepsilon_N\le\gamma_{\rm orig}/32$. On each original stopped child of rank at least two, form a new proof-only scalar activity pair

$$
\widetilde\rho_0\left(\frac r{\varepsilon_N\Omega}\right),
\qquad
\widetilde\rho_1\left(\frac r{\varepsilon_N\Omega}\right),
\qquad \widetilde\rho_0^2+\widetilde\rho_1^2=1,
\tag{19}
$$

where the stop function is supported at $r\le2\varepsilon_N\Omega$ and the active function at $r\ge\varepsilon_N\Omega$. Their derivatives have the $P_N/\Omega$ budget. On an active child use the complete fixed-radius local frame already defined in [Common frame connection](common-frame-connection.md). Its fixed radius remains $R_0$.

Take the proof neck so large that $\varepsilon_N L\gg R_0$. The original fixed-radius core is then identically zero on the active support. The unchanged complete root partition, with root label $\ell$, selects

$$
g_\ell\ge\frac r{16m^{3/2}},
\qquad
B_\ell,\ \operatorname{gap}_{{\rm fast},\ell}
\ge a_{N,\varepsilon}\Omega,
\qquad a_{N,\varepsilon}^{-1}\le P_{N,\varepsilon}.
\tag{20}
$$

Thus every actual auxiliary extraction retains the original angular collar, common-band cutoff, fixed fast gate and phase. Only the scalar activity column (19) is new. The original adaptive forest and its aperture are unchanged.

The local scalar algebra includes the stop row. With $a_\ell$ denoting the original complete exterior scalar column, write

$$
A=(\widetilde\rho_0,\widetilde\rho_1a_\ell)_\ell,
\qquad P=\operatorname{diag}(I,\Gamma_\ell),
\qquad F=PA,
\qquad A^*A=I.
\tag{21}
$$

Let $L_\alpha=T_{{\rm cop},\alpha}A-AT_\alpha$ and $C_{A,\alpha}=L_\alpha A^*+AL_\alpha^*$. The real scalar isometry gives $A^*L_\alpha=L_\alpha^*A=0$ and $C_{A,\alpha}A=L_\alpha$. If

$$
R_\alpha=(T_{{\rm out},\alpha}+W_\alpha)P-PT_{{\rm cop},\alpha},
\qquad
\mathcal T_\alpha=T_{{\rm out},\alpha}+W_\alpha-PC_{A,\alpha}P^*,
\tag{22}
$$

then the exact local identity is

$$
\boxed{
\mathcal T_\alpha F-FT_\alpha
=R_\alpha A+PC_{A,\alpha}d,
\qquad d=(I-P^*P)A.
}
\tag{23}
$$

The stop components of $R$ and $d$ vanish. Although the scalar connection can map a split discard into the stop row, its critical bound multiplies the split discard's three-halves weight and gives a five-halves source. No fast gap is requested on the stop row.

The bounded right spectral-module proof from [Stopped common refinement](stopped-common-refinement.md#bounded-right-spectral-module) tests only the split rows. Their gap is (20), so the spectral term is bounded by $C_{N,\varepsilon}bL^{-1}X_T^2$. Enlarging $L$ absorbs it. Equations (8)--(9) and the module recurrence therefore apply to (21) with polynomial constants. In particular the full auxiliary map $F_c$ has the same three-halves reconstruction defect, output-band adjoint bound and actual forced-input bound as before. All operations are fiberwise in the original free centers.

For example, with the original proof neck $\kappa_c$, put

$$
D_c=\kappa_c(I-F_c^*F_c)\kappa_c,
\qquad
M_c=\kappa_cF_c^*F_c\kappa_c.
\tag{24}
$$

Then $D_c+M_c=\kappa_c^2$, and

$$
\|\Omega_c^{3/2}D_cP_I(H_{s,c})\|\le P_{N,\varepsilon,a,b},
\qquad
\|\zeta_c^{3/2}P_I(H_{s,c})D_c\|\le P_{N,\varepsilon,a,b}.
\tag{25}
$$

Consequently the output discard applied to the original critical source has five-halves band weight. The bounded-radius remainder of the neck has the same bound. This uses the exact output-band ordering in the forty-ninth batch and does not commute a stopped projection through a cross-cut kernel.

Process nontrivial children in a fixed order, stopping each core branch and splitting each active branch. The total number of original plus auxiliary splits is at most $N-1$; the total number of stop decisions is at most $N$. Every original fast gate removes norm at most $2$. Hence every final auxiliary leaf $a$ satisfies

$$
r_a\le3\varepsilon_N\Omega_{\rm fin},
\qquad
|X-b_A|\le2N,
\tag{26}
$$

where $b_A$ is the final embedded block-diagonal ancestor and the second inequality is after the actual color identifications. The factor three allows the radius loss after a leaf has stopped. Rank-one leaves satisfy the first inequality trivially.

## Refinement of every original input flag

Fix an original input terminal tree $D$ only for this geometric argument. Consider its actual joint kernel with an output branch $A$ of the same universal $F_c$. Every original $D$ edge has the gap (18), and its original fast tuple has norm at most $2$.

Continue the unchanged nested spectral-cut recipe of $D$ along $X+s(b_A-X)$. The continuation has a polynomial bound without multiplying a fixed rank constant at every depth. Indeed, in a parallel block frame the derivative of a selected diagonal compression is

$$
\dot b=\operatorname{diag}(\dot X)
+\operatorname{diag}[Z,t],
\qquad |Z|\le |\dot X|/g.
\tag{27}
$$

The term $\operatorname{diag}[Z,b]$ vanishes exactly. Thus the norm distortion is at most $1+2|t|/g$. A bootstrap using (26), the original bound $|t|\le2$, and the gap lower bound gives a product of at most $N$ factors $1+P_N/L$. On a sufficiently large polynomial neck, all compressed tuples change by at most $P_N$, and every selected $D$ gap remains at least

$$
g_D(b_A)\ge\tfrac12\gamma_{\rm orig}\Omega_{\rm fin}.
\tag{28}
$$

The same bootstrap keeps every intermediate fast tuple within a polynomial bounded tube; it is not an assertion that the original gate remains equal to one along the proof path. The original kernel itself is unchanged.

Because $b_A$ is block diagonal in the complete $A$ leaf decomposition, its first selected $D$ spectral projector commutes with every $A$ leaf. Inductively the same is true for every compressed $D$ projector. Suppose an $A$ leaf contains parts of two different $D$ terminal leaves. At their nearest common $D$ ancestor, the separating axis has two unit-vector expectations differing by at least (28). Both vectors lie in this $A$ leaf. The elementary two-point variance inequality then gives

$$
r_a\ge\frac{\gamma_{\rm orig}}{2\sqrt2}\Omega_{\rm fin},
\tag{29}
$$

contradicting (26) and the choice of $\varepsilon_N$. Therefore the actual final $A$ flag refines the entire transported original $D$ terminal flag.

This conclusion holds for every original input $D$ occurring on the joint kernel, using the same $F_c$. Its construction never uses $D$ as an output label. It does not assert that $A$ refines every possible auxiliary output flag, whose new edge scale can be smaller than (18).

## Exact integral between unequal products

Let $A$ be the resulting fine output flag and $D$ an original coarse input flag. Inside each physical $D$ block make an exact partial gauge-slice transformation to the subblocks induced by $A$. Retain all its additional fast coordinates $\tau$ and all their fermions. With the exact Haar disintegration and half-density, write

$$
\mathcal U_{D\to A}\xi_D=\Xi_{AD}(x,\tau).
\tag{30}
$$

This is the ordinary unitary coordinate representation on the relevant buffered gapped patch, not a Gaussian extraction. It does not evaluate an arbitrary $L^2$ vector at $\tau=0$. The induced cuts inherit the actual $A$ ancestor intervals, so their Sylvester inverses have polynomial macroscopic bounds. The original extraction collars are not relaxed or replaced.

Let $s$ denote the original $D$ interblock fast coordinates. The complete input slice, consisting of (30) followed by the original $D$ synthesis, now has the same full fine leaf decomposition as the output slice. Use the actual input fast coordinates $(\tau,s)$ to parameterize the output fast integral. The coordinate transformation in the retained variables has no linear fast term: its gauge generator is off diagonal in the common fine flag, and $\operatorname{diag}[Z,b_A]=0$. The exact slice equations and their macroscopic inverse give

$$
\begin{aligned}
(K_{AD,\alpha}\xi_D)(x)
&=\int a_{AD,\alpha}(x,\tau,s)
\Xi_{AD}(x+\Delta_{AD}(x,\tau,s),\tau)\,d\tau\,ds,\\
|\Delta_{AD}|&\le P_N\frac{|\tau|^2+|s|^2}{\Omega},
\qquad
\|D_x\Delta_{AD}\|
\le P_N\frac{|\tau|^2+|s|^2}{\Omega^2}.
\end{aligned}
\tag{31}
$$

The fast reparameterization is performed at fixed output $x$ before writing (31), so the input variable $\tau$ in the integrand is the actual input coordinate. Its linear mixing with $s$ is included in the exact amplitude and Jacobian. The bound concerns the retained-coordinate displacement after that reparameterization. All original scalar and spin amplitudes remain in $a_{AD,\alpha}$.

The relative slice has a weighted first-derivative bound on this actual gapped patch:

$$
\|\Omega^{-1/2}\nabla_x\mathcal U_{D\to A}\kappa\xi_D\|
\le P_N\bigl(\mathfrak q_{T_D}[\xi_D]^{1/2}+\|\xi_D\|\bigr).
\tag{32}
$$

To see this, differentiate the exact coordinate map before integrating any variable. The retained derivative is a polynomially bounded combination of physical derivatives, while the logarithmic half-density derivative and the finite fermion-frame derivative are $O(P_N/\Omega)$. The gapped slice metric and its inverse are polynomially bounded. The derivative of the buffer has the same first-power bound. Equation (5) in the original physical $D$ variables then proves (32). Gauge-direction derivatives are the prescribed finite fermionic action on physical sections. All newly separated fermions remain present in (30), so no projected operator domain is used.

Define the leading partial integral by

$$
(L^0_{AD,\alpha}\xi_D)(x)
=\int a_{AD,\alpha}(x,\tau,s)
\Xi_{AD}(x,\tau)\,d\tau\,ds.
\tag{33}
$$

The same argument as (13)--(17), now with $\tau$ retained as an integration variable, gives on each actual block

$$
\boxed{
\|\Omega_A^{5/2}(K_{AD,\alpha}-L^0_{AD,\alpha})\xi_D\|
\le P_N\bigl(\mathfrak q_{T_D}[\xi_D]^{1/2}+\|\xi_D\|\bigr).
}
\tag{34}
$$

The output fine Gaussian supplies the second moment of $\tau$ as well as that of $s$; no Gaussian premise on $\xi_D$ is imposed. Equations (30)--(34) are therefore an actual unequal-product comparison. They do not replace the leading partial integral by a scalar multiplier.

## Scalar label control

The universal auxiliary map avoids copying the output for each input label. There is also a useful summed bound on the original scalar columns under branch-dependent small shifts.

At each original node, first use the exact forty-seventh-batch factorization $a_{c\nu}=r_cn_{c\nu}$. The unit decoration column $n_c$ is contracted exactly; its geometry is independent of $\nu$. The remaining structural column has at most $M\le1+9(m-1)$ components, is real and nonnegative, and satisfies $\sum_cr_c^2=1$ and $\operatorname{Lip}(r_c)\le\Lambda=P_N/\Omega$. Even if a perturbed argument depends on a full future suffix $\lambda$, if $|x_{c,\lambda}-x|\le d$, then

$$
\begin{aligned}
\sum_c\sup_\lambda r_c(x_{c,\lambda})^2
&\le\sum_c(r_c(x)+\Lambda d)^2\\
&\le1+2\sqrt M\,\Lambda d+M\Lambda^2d^2.
\end{aligned}
\tag{35}
$$

Backward induction through at most $N$ nodes gives a product of these near-one bounds, rather than a count of terminal trees. For the homotopy displacement in (31), $d\le P_N(|\tau|^2+|s|^2)/\Omega$, and the original fixed gates bound the fast tuple. The product is uniformly bounded on a polynomial exterior neck.

Equation (35) is one ingredient of the global vector-valued analogue of (34), proved below by keeping the physical input derivative inside the joint kernel:

$$
\left\|\Omega_A^{5/2}
\sum_D(K_{AD,\alpha}-L^0_{AD,\alpha})\xi_D
\right\|_{\ell^2(A)}
\le P_N\left[\sum_D
\bigl(\mathfrak q_{T_D}[\xi_D]+\|\xi_D\|^2\bigr)
\right]^{1/2}.
\tag{36}
$$

The relative unitary in (30) depends on $A$ as well as $D$. Summing its separate graph bounds would repeat the input norm for each output chart. The proof of (36) therefore keeps the physical input gradient inside the joint original Gaussian analysis/synthesis kernel, together with the remaining $\tau$ integration and both half-densities.

## A linear-curvature diagonal estimate

The local diagonal estimate (1) is independent of the orbital summation (36). Recall the original selected reference Gaussian line $J_*(b)$ and its diagonal $W^*_\alpha$. The actual common section uses the original positive-overlap phase. The accepted [Common fast band, equation (43)](common-fast-band.md) already gives

$$
\|W_\alpha-W^*_\alpha\|
\le P_N\frac{\delta_b}{B^3}.
\tag{37}
$$

Thus only the reference diagonal needs a new estimate. The argument below applies to its static compression and to its original Berry phase.

On one oriented complex cross-color space write $K_i=-i\Delta_i$ and normalize

$$
X_i=\Delta_i/B,
\qquad a=g/B,
\qquad \|X_i\|\le2,\quad X_e\ge aI,
\qquad
\epsilon=\max_{i,j}\|[X_i,X_j]\|
\le C\delta_b/B^2.
\tag{38}
$$

The cross-color dimension is at most $N^2$. There are exactly nine background variables; the symbol spin and position-momentum matrix sizes are fixed.

### Ordered functional calculus

For a matrix-valued scalar symbol $f$ whose Fourier transform is a finite measure $\mu_f$, set

$$
\mathcal Q(f)
=\int e^{it_1X_1}\cdots e^{it_9X_9}\,d\mu_f(t),
\qquad
M_j(f)=\int(1+|t|)^j\,d|\mu_f|(t).
\tag{39}
$$

Fixed symbol matrices act on the fixed spin or oscillator index and commute with the color exponentials. Duhamel's formula for swapping two exponentials gives

$$
\|\mathcal Q(f)\mathcal Q(h)-\mathcal Q(fh)\|
\le C\epsilon M_1(f)M_1(h),
\qquad
\|\mathcal Q(f)^*-\mathcal Q(f^*)\|
\le C\epsilon M_2(f).
\tag{40}
$$

Indeed each swap costs at most $|t_i s_j|\|[X_i,X_j]\|$; there are a fixed number of swaps. Reversing the order proves the adjoint estimate. The same bound applies to transposes after passing to the real color representation.

All symbols needed below are extended from $|x_i|\le2$, $x_e\ge a$ by bounded smooth coordinate functions which agree with the coordinates on the relevant spectra, with the $e$ extension everywhere at least $a/2$. Each extension is a constant plus a compactly supported smooth function. Inclusion-exclusion over the fixed set of variables expresses its composed symbols as a finite sum of functions which are Schwartz in their active variables and constant in the other variables. Their Fourier transforms are therefore finite measures: Schwartz densities in active coordinates and Dirac masses in the others. For every fixed required order,

$$
M_j(f)\le C_j a^{-m_j}
\tag{41}
$$

with an absolute exponent $m_j$. In particular a constant symbol is represented by a Dirac mass, not by an ordinary integrable Fourier density.

The calculus (40) is stable under the required inverses and positive square roots. For example, compare an actual inverse with the quantization of its scalar inverse by multiplying the two and using (40). For inverse square roots use

$$
A^{-1/2}=\frac2\pi\int_0^\infty(A+s^2)^{-1}\,ds.
\tag{42}
$$

The actual and scalar-symbol gaps are bounded below by fixed powers of $a$, by the accepted frozen symbol bounds. The resolvent comparison is $O(\epsilon)$ with an integrable bound in $s$, losing only a fixed power of $a^{-1}$. Fixed-order Fréchet derivatives are obtained by inserting the differentiated matrix between resolvents. These expressions have the same background error bound. No smallness of $\epsilon$ relative to $a$ is required once the actual and scalar gaps are available.

### Frozen covariance and static compression

Use the exact reference charge symbol $L$ of [Block line connection](block-line-connection.md). In normalized variables set

$$
G=L^{\mathsf t}L,
\qquad
\Sigma=\frac12G^{-1/2}
\left|G^{1/2}JG^{1/2}\right|G^{-1/2},
\qquad
C=(LJL^{\mathsf t})\left|LJL^{\mathsf t}\right|^{-1}.
\tag{43}
$$

Here $J$ is the fixed symplectic matrix. The harmless overall sign convention for the fermion covariance $C$ does not affect its estimates. The accepted bounds for $L$ and $L^{-1}$ give the spectral gaps needed in (42). Thus the boson covariance $\Sigma$, fermion covariance $C$, and every fixed-order differentiated background coefficient equal the ordered quantization of their scalar-root symbols, up to $Ca^{-M}\epsilon$.

The two static diagonal compressions in [Block line row](block-line-row.md) have zero scalar-root symbol. The quadratic-fast boson term reads the color-antisymmetric part of its position covariance. For one scalar root the position covariance is symmetric in its spatial indices and proportional to the color identity, so that part vanishes. The inverse-gap fermionic Gauss term reads the color-antisymmetric part of $K_e^{-1}C_{\nu\mu}$. On a scalar root,

$$
C_{\nu\mu}
=J_{\rm col}\left(\frac{\gamma\cdot x}{|x|}\right)_{\nu\mu},
\qquad K_e=x_eJ_{\rm col},
\tag{44}
$$

so their product is a real multiple of the color identity, and that antisymmetric part also vanishes.

Subtract these zero symbols using (40)--(43), then restore scale. Both static terms have charge scale $B^{-1}$, while $\epsilon\le C\delta_b/B^2$. Color traces and the finitely many slow Clifford coefficients cost only polynomial rank factors. Thus

$$
\left\|J_*^*(\mathcal B_{2,\alpha}+\mathcal C_{3,\alpha})J_*\right\|
\le CN^4a^{-M}\frac{\delta_b}{B^3}.
\tag{45}
$$

### The original phase

The phase in (45) has not been adjusted. For its Berry contribution use the original block-center homotopy $\gamma_b(t)$ from [Block line connection](block-line-connection.md). Its reference section obeys the accepted curvature formula

$$
A_b(h)=\int_0^1
F_{\gamma_b(t)}
\left(\dot\gamma_b(t),D_b\gamma_b(t)h\right)dt.
\tag{46}
$$

The Gaussian curvature has a finite-matrix trace formula. If its normalized position wavefunction is $c_Q\exp[-u^{\mathsf t}(Q+iP)u/2]$, then, up to the fixed real curvature convention,

$$
F_{\rm bos}(k,h)
=\frac14\operatorname{Tr}
\left(Q^{-1}Q_kQ^{-1}P_h-Q^{-1}Q_hQ^{-1}P_k\right).
\tag{47}
$$

The matrices $Q,P$ follow from blocks of $\Sigma$ by multiplication and inversion. The fermion contribution has the Wick trace expression

$$
F_{\rm fer}(k,h)=c_{\rm fer}\operatorname{Tr}C[C_k,C_h],
\tag{48}
$$

where the fixed constant encodes the real/complex and curvature conventions.

Along the specified center homotopy, the $k=\dot\gamma$ insertion is a linear combination of background matrices and block-scalar centers. There is exactly one arbitrary $h$ insertion in each term of (47)--(48), including their resolvent expressions. Cycle that insertion to the front of the trace before applying (40) to the remaining background factors. Every ordering error then contains a commutator of two background matrices. No estimate for $[X_i,h_j]$ is introduced.

The resulting scalar-root coefficient vanishes for every $h$. The scalar boson Gaussian is real and positive, so its Berry curvature is zero. The scalar occupied fermion projection is

$$
q(x)=\tfrac12\left(1\pm\frac{\gamma\cdot x}{|x|}\right),
\qquad \operatorname{Tr}q[dq,dq]=0,
\tag{49}
$$

because the relevant three-gamma trace vanishes. After taking the Hermitian coefficient appropriate to the real trace pairing, each coefficient of $h_i$ therefore has zero scalar symbol. The remaining background error is $Ca^{-M}\epsilon$ times the size of that insertion. The homotopy stays gapped, its velocity is bounded by $P_NB$, and its scaled curvature is controlled by the original $\delta_b/B^2$. Restoring the degree minus two of the Berry curvature and integrating (46) gives

$$
|A_b(h)|\le CN^4a^{-M}\frac{\delta_b}{B^3}|h|.
\tag{50}
$$

This estimates the original center-transport phase itself. Equations (45), (50), and then the original positive-overlap comparison (37), prove (1) on every actual common-band collar, where $a^{-1}$ has its accepted polynomial bound. No analogous curvature estimate for $dW_\alpha$ is claimed.

## Assembly of the full diagonal source

Group the original forest vertices by operation level $k$, taking the Hilbert direct sum across all labels at that level. Write $\eta_k$ for the actual prefix coefficient, $H_k$ for its actual suffix, and $W_{k,\alpha}$ for the local diagonal acting at that level. The final coefficient is $\eta=H_k\eta_k$ and

$$
d_k=(I-H_k^*H_k)\eta_k.
\tag{51}
$$

The complete diagonal part of the original retained correction has the exact source decomposition

$$
\boxed{
B_{{\rm diag},\alpha}\eta
=\sum_kH_kW_{k,\alpha}\eta_k
-\sum_kH_kW_{k,\alpha}d_k.
}
\tag{52}
$$

The accepted collective prefix graph bound and (5) give

$$
\begin{aligned}
\mathcal V_k
&:=\sum_{v\ {\rm at\ level}\ k}
\|\Omega_v^{-1/2}\delta_v\eta_v\|^2\\
&\le P_N\left[
R_0^{-1}\mathfrak q_{T^{(k)}}[\eta_k]
+(1+R_0^{-3})\|\eta_k\|^2
\right]
\le P_N\mathcal E^2,
\end{aligned}
\tag{53}
$$

where $\mathcal E$ is the already bounded actual collective graph/source budget. The curvature at an active vertex is bounded by the curvature of its canonical retained factors at that level; the fixed normalizations only change $P_N$.

On every original active collar, $B_v\ge c\delta\Omega_v$. The new local bound (1) therefore implies

$$
\|\Omega_k^{5/2}W_{k,\alpha}\eta_k\|_{\mathrm{rms}}
\le P_N\mathcal V_k^{1/2}.
\tag{54}
$$

For the second sum in (52), use the original critical diagonal bound and the actual forced-suffix reconstruction estimate:

$$
\|\Omega_k^{5/2}W_{k,\alpha}d_k\|_{\mathrm{rms}}
\le P_N\|\Omega_k^{3/2}d_k\|
\le P_N\mathcal E.
\tag{55}
$$

Positive fixed weights pass through $H_k$ with the accepted polynomial budget. Summing at most $N-1$ operation levels, rather than summing individual chart bounds, proves

$$
\boxed{
\left(\sum_\alpha
\|\Omega_{\rm fin}^{5/2}B_{{\rm diag},\alpha}\eta\|^2
\right)^{1/2}
\le P_N\mathcal E.
}
\tag{56}
$$

This is a statement about the original full diagonal acting on the actual analyzed coefficient. It uses neither an extra curvature moment for arbitrary product vectors nor a count of decorated forest labels. The continuous stopped spectrum and every internal threshold are retained. Applying the bounded stopped charge after its spectral filter now places this entire contribution in both required numerator classes $F_{5/2}$ and $G_{3/2}$.

## Global orbital source

Here is the joint-kernel proof of (36). Fix the finite original first-cut pair $c,d$ throughout. The original one-form $\beta_{cd}$ has the pointwise critical bound $P_N/\Omega$. It need not contain a factor $r_d$: no division by a scalar cutoff is used. The labels $D$ below are the structural suffix labels after this fixed $d$; their scalar column is an isometry. There are only polynomially many first-cut pairs, which may be summed at the end.

Let $\chi_A(X)$ be the scalar column for the original $c$ suffix followed by its single universal auxiliary map, and let $\chi_D(X)$ be the original $d$ suffix column. Contract the unit decoration column exactly as above. Collars, common-band cutoffs, proof necks and fast gates remain in the actual kernel; for upper bounds their absolute values are at most one. On the same unshifted physical configuration,

$$
\sum_A\chi_A(X)^2\le1,\qquad
\sum_D\chi_D(X)^2\le1.
\tag{57}
$$

The factors omitted from these scalar columns are never differentiated. Write $g_A$ and $g_D$ for the positive magnitudes of the normalized nested Gaussian vectors. In a physical input chart put

$$
d\mu(X)=J_D(y,s)\,dy\,ds,\qquad
\rho_D(X)=\frac{g_D(y,s)^2}{J_D(y,s)}.
\tag{58}
$$

Haar variables are integrated with their original normalized measures; equivariant fermion actions preserve the pointwise norm. The original nested Gaussian fiber bounds give $\int g_D(y,s)^2\,ds\le1$, with the retained support and original bounded factors included if necessary. The analogous fourth-moment estimate for the output Gaussian is
$\int\Omega_A^2|t_A|^4g_A(x,t_A)^2\,dt_A\le P_N$.

First write the derivative in (13) or (31) in physical $D$ coordinates, before summing any label. Its first-order part is a polynomially bounded matrix times the physical input derivative, and its half-density and fermionic connection part is $O(P_N/\Omega)$ times the input. Define a vector-valued nonnegative majorant

$$
G_D(y)
=\left(
\Omega_D^{-1/2}\nabla_y\xi_D(y),\
\Omega_D^{-3/2}\xi_D(y)
\right).
\tag{59}
$$

Its squared norm, summed in $D$, is bounded by the right side of (36), by (5). The definition includes the original free-center derivatives.

There is one relative density factor to retain. Write the exact partial slice (30) as $dy=j_{AD}(z,\tau)\,dz\,d\tau$. In the full input fast parametrization of (31), set
$z_1=x+\Delta(x,\tau,s)$ and $z_\theta=x+\theta\Delta(x,\tau,s)$.
The original kernel multiplies $\Xi(z_1,\tau)$ by $j_{AD}(z_1,\tau)^{-1/2}$ when it is returned to the physical input representation. The derivative at $z_\theta$ therefore has the factor

$$
R_{AD,\theta}^2
=\frac{j_{AD}(z_\theta,\tau)}{j_{AD}(z_1,\tau)}.
\tag{60}
$$

Its finite spin factor is unitary. Let $T_{AD,\theta}$ be the exact physical change from $(z_1,\tau,s)$ to $(z_\theta,\tau,s)$; all input fast coordinates are fixed. Invertibility follows from (31) on the buffered neck. The full fast reparameterization $t_A\longleftrightarrow(\tau,s)$ is inverted before this definition; no invertibility of a partial $\tau$ subblock is assumed.

The critical coefficient, the displacement, and the input weight in (59) give the factor $P_N\Omega_A|t_A|^2$ in the output Gaussian integral. Apply Cauchy--Schwarz first in $t_A$, using its fourth moment, and then in $D$, using the second identity of (57) at the same physical $X$. After integrating $x_A$ and using the exact output half-density, one obtains the positive bound

$$
\begin{aligned}
&\left\|\Omega_A^{5/2}
\sum_D(K_{AD,\alpha}-L^0_{AD,\alpha})\xi_D
\right\|_{\ell^2(A)}^2\\
&\qquad\le
P_N\int_0^1\sum_{A,D}\int
\chi_A(X)^2\,\rho_D(X)\,R_{AD,\theta}(X)^2
\left|G_D\!\left(p_DT_{AD,\theta}X\right)\right|^2
d\mu(X)\,d\theta.
\end{aligned}
\tag{61}
$$

Here $p_D$ is the original retained-coordinate map. This is a bound in the joint original physical kernel. No separate norm of $\mathcal U_{D\to A}\xi_D$ has been summed in $A$.

The relative density in (60) cancels exactly under the change of variables $X'=T_{AD,\theta}X$. Put $y_1=y(z_1,\tau)$, $y_\theta=y(z_\theta,\tau)$ and

$$
k_\theta
=\frac{\det(I+\theta D_x\Delta)}{\det(I+D_x\Delta)}.
$$

Since $s,\tau$ are fixed, direct substitution in (58) gives

$$
\boxed{
\rho_D(X)R_{AD,\theta}^2\,d\mu(X)
=
\frac{g_D(y_1,s)^2}{g_D(y_\theta,s)^2}\,
k_\theta^{-1}\,
\rho_D(X')\,d\mu(X').
}
\tag{62}
$$

Indeed the left side is
$g_D(y_1,s)^2j_{AD}(z_\theta,\tau)\,dz_1\,d\tau\,ds$,
whereas $dz_\theta=k_\theta\,dz_1$. Thus neither a repeated partial-slice norm nor an uncontrolled relative Jacobian remains.

Equation (31) gives $k_\theta=1+O(P_N|t_A|^2/\Omega^2)$. This uses the block triangular Jacobian in the complete input coordinates. The norm of the full differential of $T-I$ can instead be $O(P_N|t_A|/\Omega)$ because the displacement has fast derivatives; no stronger full-differential estimate is used.

Only the original normalized Gaussian magnitude appears in the ratio in (62). Its background changes by $O(P_N|t_A|^2/\Omega)$ while its original fast coordinates $s$ stay fixed. The accepted Gaussian parameter bounds, or directly its determinant normalization and positive quadratic exponent, give a logarithmic ratio at most
$P_N|t_A|^2\Omega^{-2}(1+\Omega|s|^2)$.
On the original fixed gates this is $P_N/\Omega$. The tiny displacement stays inside the existing buffered simple-line chart, so the normalized section is defined throughout this comparison. Consequently the ratio and $k_\theta^{-1}$ are bounded by $1+P_N/\Omega$. Original gates and cutoffs were kept outside this Gaussian ratio; no relative bound across a zero of a cutoff is asserted.

For each fixed $D$, use (35) on the branch-dependent inverse changes of variables. They move the original physical argument by at most $P_N/\Omega$ on the retained fixed gates. Put $\mathcal S_{AD}$ for the actual joint kernel support; inverses are needed only on its image. The backward scalar-column recursion gives

$$
\sum_A
\mathbf1_{T_{AD,\theta}(\mathcal S_{AD})}(X')
\chi_A(T_{AD,\theta}^{-1}X')^2\le C_N,
\tag{63}
$$

with a polynomial bound and no terminal-label count. Substituting (62)--(63) in (61), and then integrating the original $D$ Gaussian fibers, yields

$$
\begin{aligned}
\left\|\Omega_A^{5/2}
\sum_D(K_{AD,\alpha}-L^0_{AD,\alpha})\xi_D
\right\|_{\ell^2(A)}^2
&\le P_N\sum_D\int
\rho_D(X')|G_D(p_DX')|^2\,d\mu(X')\\
&\le P_N\sum_D\|G_D\|^2.
\end{aligned}
\tag{64}
$$

This proves (36), first on finite smooth label sums and then by graph closure. The proof uses the full original Gaussian analysis/synthesis structure and actual relative half-density. It also applies to the zeroth-order derivative terms in (59). The finite first-cut pairs and at most $N-1$ original operation levels add only polynomial factors.

The actual outer map is the single $\kappa_cF_c^*$, so its positive weighted synthesis bound preserves (64). The output discard and proof-neck remainder have already been handled by (25). Thus the original complete cross-cut source differs from the retained zero-argument partial integral by a strong five-halves orbital source on the actual coefficient, even when the original retained products have different dimensions. This includes all original free-center directions before spectral filtering, and gives both required stopped-band numerator weights.

## Remaining source

The diagonal obstruction is closed by (56). The all-coordinate orbital obstruction is closed globally by (64), with (17) as its matching-product special case. The universal auxiliary construction supplies the needed original admissible cover without changing the primary forest or duplicating its output by the input label.

The leading partial integral (33), summed over the original labels, remains. It retains the exact scalar connection, original Gaussian phase and gate amplitude, and must still be reduced or canceled on the actual coefficients. The linear-curvature diagonal theorem does not identify this partial integral, and neither does the orbital argument. In particular it is not replaced by a scalar multiplier merely because its retained-coordinate displacement has been removed.

The next useful step is to analyze this zero-argument partial integral while retaining its original scalar transition and the actual compatibility of the input coefficients. No complete threshold-uniform positive-band moment or answer to the original spectral-existence question is claimed in this note.

## Source use

The proof uses this unit's accepted [stopped refinement](stopped-common-refinement.md), [stopped source transport](stopped-resonant-transport.md), [first-cut reduction](stopped-first-cut-source.md), [cross-cut kernel](stopped-cross-cut-kernel.md), [common frame](common-frame-connection.md), [common fast band](common-fast-band.md), [block fast line](block-fast-line.md), [block line connection](block-line-connection.md), [block line row](block-line-row.md), and [block Schur estimate](block-schur.md). The new arguments are the input-derivative orbital comparison, the universal small-leaf auxiliary activity construction, the unequal-product partial-slice representation, its joint positive-kernel summation with exact relative-density cancellation, and the ordered finite-matrix proof of the linear-curvature diagonal bound. No external literature, webpage or forum was consulted, and no numerical or symbolic research calculation was run in this batch. Only this new note was written.

## Fifty-first-batch continuation

The [actual partial-connection theorem](stopped-partial-connection.md) proves a five-halves contraction over the compatible finite first-cut column within one fixed output family. It also gives one common all-sixteen-charge refined-output coefficient correction, retaining the complete connection. Separate ordered-curvature Gaussian/phase comparison and copied-tree full-fast capture control the relative fast Clifford part. The original source selects one component in each different output family, so stopped-filter-compatible gluing remains. The bare collar exposed by unweighting the cut still has only a one-power source bound; its kernel support cancellation is not moved through the stopped filter.
