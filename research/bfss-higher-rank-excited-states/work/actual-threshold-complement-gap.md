# Actual threshold-relative complementary gap

Date: 2026-10-12. Status: forward derivation of an actual physical Dirichlet form estimate, using the accepted slice geometry and the established ordinary occupation bound. No independent review has been performed. This note works only in the ordinary Spin(9) sector and does not assert preservation of an exact superspin sector.

## Result

Let $\lambda=(k,k,k,k)$, $k\in\mathbb N$, $k\ge5$, and let $\tau=\tau_k^J$ be the actual ordinary $2+1$ channel threshold from [threshold-relative occupation](threshold-relative-occupation.md). On a sufficiently small fixed intrinsic SU(3) $2+1$ tube, use a Dirichlet annulus in the **slow center radius** $r\asymp R$. The internal and fast tube boundaries are also defined over this slow base. Physical ambient radius is comparable with $R$ on this set. Let $J$ be the exact isometry through the normalized compactly cut covariant fast section of [covariant channel diagonal form](covariant-channel-diagonal-form.md), and put $P=JJ^*$, $Q=1-P$.

There are fixed constants $c,K,R_0>0$, independent of $k,R$, such that

$$
\boxed{
q_3[u]\ge(\tau+cR)\|u\|^2,
\qquad u\in Q\mathcal D_{\lambda,R},
}
\tag{1}
$$

provided

$$
R\ge R_0,
\qquad R\ge Kk^{1/3},
\qquad R^5\ge K(\tau+R)^2.
\tag{2}
$$

Here $\mathcal D_{\lambda,R}$ is the actual physical Dirichlet charge form domain in the invariant tube and ordinary isotypic sector. The projection preserves this domain. Thus (1) is a bound on the associated closed form compression $QH Q$, rather than a bound on a principal operator substituted for that compression.

Since $\tau\asymp k^{4/3}$, every joint regime $R/k^{8/15}\to\infty$ satisfies (2); in particular $R\ge k^{3/5}$ does so for all sufficiently large $k$. No logarithm is needed in (2). All constants depend only on the fixed tube, annular comparability constants, and finite rank, apart from the explicit $k,\tau$ in (2).

The proof uses a scalar oscillator for comparison and the closeness of the covariant line to its scalar vacuum. It does not assume that the full-background averaged oscillator has an exact common kernel.

## Input and coordinate

The source authority is [input README](../input/README.md). The accepted [fast analysis](../input/openai/threshold-bound-state/sections/04-fast-analysis.tex) supplies the scalar fast oscillator, the smooth one-charge line, and arbitrarily prescribed finite oscillator moments. The intrinsic slice and exact density are given in [positive-energy projection](positive-energy-projection.md). The covariant projection and its uniform moment bounds are given in [covariant fast moment](covariant-fast-moment.md).

Write the physical slice as

$$
X=b+Y,\qquad b=B+c,\qquad c_i=a_iZ,
\qquad Z=\operatorname{diag}(1,1,-2)/\sqrt6,
$$

where $B_i\in\mathfrak{su}(2)$ and $Y_i\in\mathfrak n$. The intrinsic condition is $\sum_i a_iY_i=0$. Set $r=|a|$, $e=a/r$, and choose a local orthonormal transverse frame. Its fast coordinates have 32 real components. The fixed tube has

$$
r\asymp R,\qquad |B|\le\delta r,\qquad |Y|\le\delta r.
\tag{3}
$$

Every coefficient below is uniform once $\delta$ is below one fixed geometric bound. The measure is flattened with the **exact** positive slice density. The residual $K_0$ equivariance and central U(1) neutrality are retained.

Let $T_B,T_a,T_f$ denote the flat scalar kinetic forms, each with its physical factor $1/2$. Let $V_B=\frac12\sum_{i<j}|[B_i,B_j]|^2$, and let $F_B$ denote the internal Yukawa matrix. Then

$$
q_2=T_B+V_B+F_B\ge0
\tag{4}
$$

is the actual ungauged internal SU(2) form, including arbitrary internal color. Its nonnegativity follows from the averaged internal charge identity; it is not being inferred from internal Gauss law.

For oscillator comparisons the Dirichlet fast-fiber state is extended by zero to the entire transverse plane. This is an $H^1$ extension, and the auxiliary oscillator projections need not preserve the physical tube domain: they are used only for (5)–(7). The actual retained projection remains the compactly supported $P$ defined below.

The scalar fast frequency is $\omega(r)=\sqrt{3/2}\,r$. With $P_0$ its neutral scalar vacuum projection on that full plane and $N=N_b+N_f$ counted from that vacuum,

$$
H_f^0=T_f+V_0+F_0=\omega(r)N,
\qquad T_f+V_0=\omega(r)(N_b+16),
\qquad N\ge2(1-P_0).
\tag{5}
$$

The last assertion uses residual U(1) neutrality, which makes the total occupation even. In particular, uniformly for $r\asymp R$,

$$
T_f+V_0\le C R(N+1),\qquad \omega(r)\ge\omega_0R>0.
\tag{6}
$$

The established ordinary occupation inequality, including the lossless scalar vacuum, is

$$
\boxed{q_2[v]\ge\tau\|v\|^2-d_k\langle N\rangle_v,\qquad d_k=18C_*k^{1/3}.}
\tag{7}
$$

It is valid for every ordinary-$\lambda$ vector in the unprojected form domain, with all internal colors. Scalar occupation projections commute with the internal form. It is therefore legitimate to use (7) after a gauge- and rotation-invariant fast spatial localization.

## Exact kinetic comparison

The companion [intrinsic tube kinetic comparison](intrinsic-tube-kinetic-comparison.md) derives the following estimate directly from the orbit–slice differential. On $|Y|\le2L$, for $0<\varepsilon<1/2$, define

$$
\eta=C\frac{L^2}{\varepsilon R^2}.
$$

If $\eta<1/2$, the actual ambient kinetic form obeys

$$
T_X[v]\ge T_B[v]+(1-\varepsilon)T_a[v]
+(1-\eta)T_f[v]-CR^{-2}\|v\|^2.
\tag{8}
$$

For the mechanism, write ambient gradient components as $(\xi_s,\xi_t,\xi_\ell)$. Restriction to the slice gives

$$
\nabla_B f=\xi_{s,B},\qquad
\nabla_a f=\xi_{s,a}+C_t^*\xi_t+C_\ell^*\xi_\ell,
\qquad \nabla_Yf=\xi_t,
$$

with $|C_t|+|C_\ell|\le C|Y|/R$. Cauchy completion allocates an $\varepsilon$ fraction of the center derivative and $C L^2/(\varepsilon R^2)$ of the fast derivative. The longitudinal gradient, including its gauge-spin expression, stays inside the positive ambient square. It is not replaced by its fast principal part. Dependence of the transverse frame on the center only explains the exact coefficient of $T_B$.

The exact density $j$ satisfies $|\partial_b\log j|\le C/R$, $|\partial_Y\log j|\le C|Y|/R^2$, and the necessary second derivative bounds are $C/R^2$. For a constant coefficient scalar derivative group, flattening gives the exact identity

$$
\int j|\partial(j^{-1/2}v)|^2
=\int\left(|\partial v|^2+
\left[\tfrac14|\partial\log j|^2+\tfrac12\partial^2\log j\right]|v|^2\right).
\tag{9}
$$

This contributes only $CR^{-2}$ in (8), not $\varepsilon^{-1}$ times the internal energy. A finite center-frame partition adds another $CR^{-2}$ IMS cost. The frame estimates are summed before applying (7); no angular label is assigned to a noninvariant frame-cut piece.

## Exact potential comparison

The symmetric-pair relation $[\mathfrak n,\mathfrak n]\subset\mathfrak k_0$ gives the exact orthogonal decomposition

$$
V_4(X)=\frac12\sum_{i<j}|[B_i,B_j]+[Y_i,Y_j]|^2
+\frac12\sum_{i<j}|[b_i,Y_j]+[Y_i,b_j]|^2.
\tag{10}
$$

There is no omitted mixed-color cubic term. Young's inequality applied to the first square gives

$$
\frac12\sum|[B_i,B_j]+[Y_i,Y_j]|^2
\ge(1-\varepsilon)V_B-C\varepsilon^{-1}|Y|^4.
\tag{11}
$$

Because $e\cdot Y=0$, the scalar part of the second square is exactly $V_0$. The $B$ contribution has norm at most $C\delta R|Y|$, whereas the scalar contribution has norm at least $cR|Y|$. Consequently

$$
\frac12\sum|[b_i,Y_j]+[Y_i,b_j]|^2\ge(1-C\delta)V_0.
$$

On $|Y|\le2L$, the negative term in (11) is bounded by $C L^2/(\varepsilon R^2)$ times $V_0$. Therefore

$$
V_4\ge(1-\varepsilon)V_B+(1-C\delta-C\eta)V_0.
\tag{12}
$$

The Yukawa matrix is linear in $X$. Since $\operatorname{ad}(b)$ preserves the slow and fast color spaces, its decomposition is

$$
V_F(X)=F_B+F_0+F_{B,f}+F_Y,
\qquad \|F_{B,f}\|\le C\delta R,
\quad \|F_Y\|\le C|Y|.
\tag{13}
$$

Also $\|F_B\|\le C\delta R$. No operator norm bound on an internal derivative is used.

Combining (8), (12), and (13), and using

$$
T_B+(1-\varepsilon)V_B+F_B
\ge(1-\varepsilon)q_2-C\varepsilon\delta R,
$$

yields the full physical form comparison

$$
\begin{aligned}
q_3[v]\ge{}&(1-\varepsilon)q_2[v]+(1-\varepsilon)T_a[v]
+\omega_0R\langle N\rangle_v\\
&-C(\delta+\eta)R\bigl(\langle N\rangle_v+\|v\|^2\bigr)
-C\bigl(\varepsilon\delta R+L+R^{-2}\bigr)\|v\|^2.
\end{aligned}
\tag{14}
$$

In passing to (14), the losses from $T_f,V_0$ were bounded using (6). Thus their zero-point contribution costs $C(\delta+\eta)R$, which will be absorbed by the complementary fast gap. Crucially there is no $\delta\tau$ error: the only relative loss of the exact internal form is $\varepsilon$.

## Projection and localization

Choose the compact fast section cutoff as in the diagonal-form note, supported strictly inside the fixed fast tube and equal to one on a smaller tube. Normalize it fiberwise and denote its projection by $P$. The ordinary scalar and covariant lines satisfy

$$
\|P_0-P\|\le C\delta+C_mR^{-m}
\tag{15}
$$

for any one fixed prescribed $m$. The first term is the smooth perturbation from scalar blocks; the second comes from the compact fast cutoff at $|t|\asymp R^{3/2}$ and the accepted finite oscillator moments. Only this remote fixed-tube cutoff uses covariant-section tails.

Let $u\in\ker P$. Choose real invariant fast cutoffs $\theta_0^2+\theta_1^2=1$, with $\theta_0=1$ for $|Y|\le L$, $\theta_0=0$ for $|Y|\ge2L$, and $|\nabla_X\theta_j|\le C/L$. Put $u_j=\theta_j u$. Then

$$
q_3[u]\ge q_3[u_0]+q_3[u_1]-CL^{-2}\|u\|^2.
\tag{16}
$$

The cutoffs are Spin(9)- and gauge-invariant, so both $u_j$ retain the ordinary label and central neutrality. In general $u_0$ is not orthogonal to $P$, and that fact is handled explicitly as follows.

The scalar vacuum has the explicit Gaussian bosonic factor of frequency $\omega(r)\asymp R$. Thus

$$
\|(1-\theta_0)P_0\|\le C\exp(-cRL^2)
\tag{17}
$$

when $RL^2$ exceeds a fixed constant. From $Pu=0$, (15), and (17),

$$
\|P_0u_0\|
\le\left(C\delta+C_mR^{-m}+C e^{-cRL^2}\right)\|u\|.
\tag{18}
$$

Consequently, with $\rho=C\delta+C_mR^{-m}+C e^{-cRL^2}$,

$$
\langle N\rangle_{u_0}\ge2\|u_0\|^2-2\rho^2\|u\|^2.
\tag{19}
$$

No Gaussian bound for the covariant section at $|t|\asymp\sqrt{\log R}$ is assumed or required.

## Choice of scale and gap

Fix a small constant $a>0$ and a large constant $M$, and set

$$
\varepsilon=\frac{aR}{\tau+R},\qquad
L=\frac{M\sqrt{\tau+R}}R.
\tag{20}
$$

Then

$$
\varepsilon\tau\le aR,\qquad
\eta\le\frac{CM^2}{a}\frac{(\tau+R)^2}{R^5},\qquad
L^{-2}\le\frac R{M^2},\qquad
RL^2\ge M^2.
\tag{21}
$$

First choose $\delta$ and $a$ sufficiently small. Choose $M$ sufficiently large so that the scalar Gaussian tail in (18) and the IMS loss $CR/M^2$ are small fixed fractions of the available scalar fast gap. Then choose $K,R_0$ sufficiently large in (2). This makes $\eta$, $L/R$, $R^{-3}$, and the remote cutoff error small and ensures $d_k/R$ is small. This order of constants is noncircular: the lower scalar fast gap $\omega_0$ is uniform on all these smaller tubes.

Insert (7) into (14). For example, all constants can be arranged so that the coefficient of $R\langle N\rangle$ is at least $\omega_0/2$, while all local negative scalar terms, including $\varepsilon\tau$, sum to at most $\omega_0 R/8$. Using (19), and decreasing the final fixed gap constant as needed, gives

$$
q_3[u_0]\ge(\tau+c_0R)\|u_0\|^2-C R\rho^2\|u\|^2
\tag{22}
$$

for one $c_0>0$ independent of $k,R$.

For the outer part, the exact intrinsic condition $Y_e=0$ and the block gap of $b_e$ imply

$$
\Pi_{\mathfrak n}[X_e,X_s]=[b_e,Y_s],\qquad
V_4(X)\ge c_1R^2|Y|^2.
\tag{23}
$$

The full Yukawa norm is at most $CR$ on the fixed tube, and the ambient kinetic form is nonnegative. Since $u_1$ is supported where $|Y|\ge L$,

$$
q_3[u_1]\ge\bigl(c_1M^2(\tau+R)-CR\bigr)\|u_1\|^2
\ge(\tau+c_0R)\|u_1\|^2
\tag{24}
$$

after increasing $M$. The remaining terms $CR\rho^2$ and $CL^{-2}$ in (16), (22) are smaller than a fixed fraction of $c_0R$. Equations (16), (22), and (24) prove (1).

## Domain and support

For this statement the slow base is a bounded invariant annular domain, for example $a_0R<r<a_1R$ together with $|B|<\delta r$, with any desired smooth boundary replacement. Its fast fiber is $|Y|<\delta r$. The chart reconstruction and the exact positive density identify the corresponding physical equivariant space with a bundle over that base. The cutoff in $J$ vanishes in a collar of the fast boundary.

At each fixed $R$, all coordinate coefficients and charge potentials are smooth and bounded on the compact chart closure. The physical charge principal symbol is elliptic; its minimal graph closure is the equivariant $H^1_0$ space, with equivalent norms. The cut rank-one projection has a smooth fast kernel with bounded first base derivatives at that fixed $R$. Differentiation under its fiber integral shows that it maps $H^1$ to $H^1$. It preserves zero trace at every slow boundary, and its output vanishes near the fast boundary. It therefore maps the minimal charge domain to itself. No uniform-in-$R$ constant is needed for this domain assertion.

Smooth compactly supported slow-base approximation and fast fiber smoothing give the same conclusion directly from the minimal core: projection of a core vector is smooth, compactly supported in the slow base, and compactly supported in the fast fiber. Thus its physical reconstruction belongs to the minimal core. The graph bound at fixed $R$ passes this fact to the closure.

The retained projection is exactly gauge- and Spin(9)-equivariant. It therefore also preserves the ordinary isotypic domain. The complement is a closed subspace of the charge form domain; (1), first proved on the projected smooth core and then extended by closure, defines the claimed closed form compression. This proof does not require a single charge to preserve the ordinary isotypic sector.

A projection through a fast line generally does not preserve an annulus defined by sharp bounds on the total ambient radius $|X|$. The statement deliberately uses slow-center annuli, on which the projection does preserve support. Global annular localization must use these compatible base cutoffs in the $2+1$ region, or insert a larger compatible tube and account for its overlap. Physical radius remains uniformly comparable with the center radius throughout.

## Scope

The result closes the actual localized complementary gap needed by the threshold Schur argument in the ordinary rectangular sector. It uses the full physical Hamiltonian form, exact density, both internal and fast potential terms, and actual compactly cut projection. It does not alone prove a global exterior estimate or settle the existence of subthreshold eigenvalues. Those require combining this local gap with the separately derived retained form, rectangular charge-map Schur identity, and invariant localization through the singleton region and matching core.
