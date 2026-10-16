# Conditional center heat and the actual source capacity

The actual operator density bound gives a complete capacity estimate that keeps the fractional source weight. Operator monotonicity of the logarithm and a finite-rank entropy inequality put this weight into a positive scalar potential. One ordinary relative center can then remain as a complete Dirichlet operator inside Golden--Thompson. Its weighted conditional heat trace replaces the free center factor, and an explicit half-space reflection bound gives a strict improvement without an assumed thin-region occupation.

There is also a concrete limit to what the source geometry supplies. In the proved slowly shrinking parameter range, a true rank-one split admits a bulk set of asymptotically full Gaussian reference measure with a fixed-width center annulus. This set passes the positive-potential and purity restrictions and the established scalar curvature collar. Its conditional center bottom is only $O(h^2)=o(m)$. A native isometric embedding makes precise why a positive mass-scale occupation cannot be inferred from these support and covariance premises alone.

These are batch-67 derivations, pending independent review. Every ordinary child remains present. No claim about a BFSS positive point-spectrum atom follows from the native comparisons below.

## Actual row and one retained center

Use the ordinary parent normalization

$$
h=(N^2-1)^{-1},\qquad m=hN^{-4/3}.
\tag{1}
$$

The [actual localization row](core-low-capacity-localization.md) has the form
$X_\ell=G_{U,\ell}R_\ell Y_\ell$ on its genuine source domain $D_\ell$. Its available original-space estimates are

$$
\begin{aligned}
X^*X&\ge a_*I_{\mathscr V},&
\int q_{D_\ell}[X_\ell u]\,d\mu(\ell)&\le E_Xm\|u\|^2,\\
X_\ell\Pi X_\ell^*&\le b_\ell W_\ell^2R_\ell,&
\mathcal B_N&=\int b_\ell\,d\mu(\ell)<\infty .
\end{aligned}
\tag{2}
$$

Here $\Pi$ is any finite-dimensional projection on the original space,
$a_*=\eta-\delta-O(m)$ is the proved Gram constant, and $W_\ell$ includes the actual scalar cutoff $G_U$. The constant fermion projection $R$ selects the established high-Casimir subspace. Neither native proof projector occurs in $X$. All previously restored radii, shifted matrix masks and purity restrictions are contained in $D$.

Separate one genuine trace-metric normalized relative center $z\in\mathbb R^9$, and write all remaining coordinates as $w=(B,P,z')$. The ordinary Hamiltonian on the full physical Clifford space is

$$
H_D=T_w+T_z+U(w)+\Phi(w),\qquad
T_z=-\frac{h^2}{2}\Delta_z .
\tag{3}
$$

The retained center is absent from both potentials. Every noncentral child coordinate and every other center remains in $w$; their complete fermion modules remain in $\Phi$ and the physical trace. In particular the selected center's $256$ Clifford states are still included. Only its scalar coordinate heat trace is separated.

Let $\Omega_w$ and $\Omega_z$ be fixed bounded enclosing domains, with $\Omega_w$ invariant under the residual Gauss action and $D\subset\Omega_w\times\Omega_z$. For almost every $w$, put

$$
S_w=\{z:(w,z)\in D\},\qquad
\Theta_\beta(w)=
\operatorname{Tr}_{L^2(S_w)}
e^{-\beta T_{z,S_w}^{D}} .
\tag{4}
$$

An empty fiber has $\Theta_\beta=0$. The native convention is closure of the supported compact form core. No product structure of $D$ is assumed.

## The actual density weight

Assume $0\le W\le1$, absorbing a known larger supremum into $b$ when necessary. The following inequality is valid without any commutation premise. If $H\ge0$ is the actual native operator and $0\le\rho\le bW^2$ is finite rank with finite form energy, then

$$
\boxed{
\operatorname{Tr}[(s-H)\rho]
\le
\frac{b e^{\beta s-1}}{\beta}
\operatorname{Tr}\exp[-\beta H+\log W^2],
\qquad \beta>0 .}
\tag{4a}
$$

The exponential denotes the heat operator of the closed form
$H-\beta^{-1}\log W^2$. Zeros of $W$ are handled by increasing nonnegative potentials, not by a commutation assertion.

Here is a complete proof. Put $\sigma=\rho/b$. Operator monotonicity of $\log$, applied first after a positive regularization, gives

$$
D_W(\sigma):=
\operatorname{Tr}\sigma(\log\sigma-\log W^2)\le0.
\tag{4b}
$$

The monotonicity follows directly from the resolvent integral for $\log$ and inverse order of positive resolvents. If $\sigma$ has eigenvalues $r_j>0$ and normalized eigenvectors $e_j$, scalar maximization
$r(a-\log r)\le e^{a-1}$ and scalar spectral Jensen give, for a self-adjoint $B$,

$$
\begin{aligned}
\operatorname{Tr}(\sigma B)-\operatorname{Tr}(\sigma\log\sigma)
&=\sum_jr_j(\langle e_j,Be_j\rangle-\log r_j)\\
&\le\sum_je^{\langle e_j,Be_j\rangle-1}
\le\operatorname{Tr}e^{B-I}.
\end{aligned}
\tag{4c}
$$

Use $B=\beta(s-H)+\log W^2$ and (4b). Since
$\operatorname{Tr}[\sigma\beta(s-H)]
\le\operatorname{Tr}[\sigma\beta(s-H)]-D_W(\sigma)$,
equation (4c) proves (4a). For full domain rigor, use
$\log[(W^2+\varepsilon I)/(1+\varepsilon)]$ in this argument. This regularized multiplier remains between $W^2$ and $I$, so the logarithm is bounded for fixed $\varepsilon$, the density inequality still gives (4b), and the corresponding nonnegative potentials increase as $\varepsilon\downarrow0$. Monotone form convergence gives (4a); all traces are bounded by the original bounded-domain heat trace.

Thus the true source weight becomes the scalar potential

$$
V_{\beta,W}(w,z)=-\frac1\beta\log W(w,z)^2\ge0,\qquad
H_{D,R}^{\,W,\beta}=H_{D,R}+V_{\beta,W}.
\tag{4d}
$$

This is a variational device for the capacity bound, not an additional operation on $X$. The original map and its Gram are unchanged. It also improves the earlier weighted-heat envelope:
ordinary Golden--Thompson gives
$\operatorname{Tr}e^{-\beta H+\log W^2}
\le\operatorname{Tr}(W e^{-\beta H}W)$.
This last inequality is applied to the modified Hamiltonian in (4d); no arbitrary weighted Golden--Thompson theorem is needed.

For the retained center define the exact weighted fiber trace

$$
\Theta_{\beta,W}(w)=
\operatorname{Tr}_{L^2(S_w)}
\exp[-\beta T_{z,S_w}^{D}+\log W(w,\cdot)^2].
\tag{4e}
$$

It satisfies $0\le\Theta_{\beta,W}\le\Theta_\beta$.
The matrix potential is independent of $z$, so it still factors from this scalar center operator. The source cutoff may depend on both $w$ and $z$ and need not factor.

## A genuine conditional heat comparison

Let $A_{\beta,R}(w)$ be the diagonal matrix kernel of the physical $R$-valued heat operator for $T_w$ on $\Omega_w$. It obeys

$$
0\le A_{\beta,R}(w)\le k_\beta^w(R\otimes I),\qquad
\int\operatorname{Tr}A_{\beta,R}(w)\,dw=Z_{G,w,R}(\beta).
\tag{5}
$$

For anisotropic retained kinetic coefficients, $k_\beta^w$ is the product of their actual free diagonal prefactors. Constant Casimir and Gauss projections commute with this scalar kinetic operator. Positivity of its diagonal follows from the positive heat operator. The norm upper bound follows from the scalar Dirichlet kernel bound inside the normalized Haar average of the unitary fermion representation; no comparison of two physical matrix kernels is presumed.

On the $R$-valued native form space, write $\Phi_R=R\Phi_bR+\Phi_{\rm p}$. The exact conditional comparison is

$$
\boxed{
\operatorname{Tr}_{\rm phys,R}e^{-\beta H_{D,R}^{\,W,\beta}}
\le
\int \Theta_{\beta,W}(w)e^{-\beta U(w)}
\operatorname{Tr}\!\left[
A_{\beta,R}(w)e^{-\beta\Phi_R(w)}
\right]\,dw .}
\tag{6}
$$

Here $H_{D,R}$ is the restriction of the original full form to the constant $R$ subspace; it is not a Hamiltonian obtained by assuming $[R,\Phi_b]=0$.

One proof uses a nonnegative scalar wall outside the true domain. On a regular bounded interior approximation $D_j$, take the form sum
$T_w+[T_z+\Lambda\mathbf1_{D_j^c}+V_{\beta,W}+U+\Phi_R]$, initially with a bounded regularization of $V_{\beta,W}$.
The second term is decomposable in $w$. Ordinary, unweighted Golden--Thompson on the physical $R$-valued space gives the right side of (6), with the center wall heat in place of $\Theta_{\beta,W}$. The matrix potential is independent of $z$, so its exponential factors from the scalar center operator. Monotone form convergence as $\Lambda\to\infty$ gives the Dirichlet center heat on $(D_j)_w$.

For a general open source domain, first use a bounded regularization of $V_{\beta,W}$ and a gauge-invariant smooth interior exhaustion $D_j\uparrow D$. Its native Dirichlet forms and each center-slice Dirichlet form converge under domain exhaustion. Pass to $D$, then increase the regularized nonnegative source potential to $V_{\beta,W}$. Monotone form convergence and the nonnegative heat-integral limits prove (6). This step avoids identifying the wall $\Lambda\mathbf1_{D^c}$ with an arbitrary Dirichlet domain when its complement contains a zero-measure crack. No derivative of a fiber eigenfunction or of its eigenvalue is taken.

The selected center kinetic energy appears only in the second Golden--Thompson term. It is not also retained in $T_w$. Thus (6) is a new legitimate trace comparison, rather than a weighted Golden--Thompson assertion about an arbitrary source multiplier.

## Physical Hölder and Casimir allocation

Define the actual source-weighted kinetic quantity

$$
\widetilde Z_{G,c,R}^{\,W}(\beta)
=\int\Theta_{\beta,W}(w)\operatorname{Tr}A_{\beta,R}(w)\,dw .
\tag{7}
$$

It is not identified with the native full-domain kinetic trace.
For $q\ge1$, apply finite-dimensional trace Hölder pointwise in (6), followed by scalar Hölder in the measure $\Theta_{\beta,W}(w)\,dw$. Using (5) gives

$$
\operatorname{Tr}e^{-\beta H_{D,R}^{\,W,\beta}}
\le
\widetilde Z_{G,c,R}^{\,W}(\beta)^{1-1/q}
\left[
k_\beta^w\int\Theta_{\beta,W}(w)e^{-q\beta U(w)}
\operatorname{Tr}e^{-q\beta\Phi_R(w)}\,dw
\right]^{1/q}.
\tag{8}
$$

The conditional center heat and its source potential remain at the original $\beta$, including when $q>1$.
Replacing it by time $q\beta$ would be a different, unproved step.

The same-batch angular input can spend part of the live-bulk kinetic form:

$$
T_b\ge\kappa T_b+g_b+f_b(\mathcal C_F),\qquad
0<\kappa<1,\quad f_b\ge0 .
\tag{9}
$$

Use the actual coefficients from [orbit and Casimir heat](core-orbit-casimir-heat.md), with its source-to-ordinary factor $1/2$. Write $A_{\beta,\kappa,R}$, $k_{\beta,\kappa}^w$ and
$\widetilde Z_{G,c,\kappa,R}^{\,W}$ for the corresponding quantities with the bulk kinetic coefficient replaced by $\kappa h^2/2$. For $p>1$, $p'=p/(p-1)$, set

$$
\mathcal C_R(t)=\operatorname{Tr}_{R\mathcal F_b}
e^{-t f_b(\mathcal C_F)},\qquad
\mathcal Y_R(B,t)=
\operatorname{Tr}_{\mathcal F_b}(R e^{-t\Phi_b(B)}).
\tag{10}
$$

Finite-dimensional Golden--Thompson, then Schatten Hölder, gives

$$
\begin{aligned}
\operatorname{Tr}e^{-\beta H_{D,R}^{\,W,\beta}}
&\le e^{-\beta g_b}
\widetilde Z_{G,c,\kappa,R}^{\,W}(\beta)^{1-1/q}
\mathcal C_R(pq\beta)^{1/(pq)}\\
&\quad\times
\left[
k_{\beta,\kappa}^w
\int\Theta_{\beta,W}(w)e^{-q\beta U(w)}
\mathcal Y_R(B,p'q\beta)^{1/p'}
\operatorname{Tr}_{\mathcal F_a}
e^{-q\beta\Phi_{\rm p}(P)}
\,dw
\right]^{1/q}.
\end{aligned}
\tag{11}
$$

The finite-dimensional compression step is
$\operatorname{Tr}_{R\mathcal F_b}e^{-tR\Phi_bR}
\le\operatorname{Tr}_{\mathcal F_b}(R e^{-t\Phi_b})$,
proved by scalar Jensen in an eigenbasis of $R\Phi_bR$. The auxiliary matrix acts on a separate Clifford factor. The selected center Clifford multiplicity occurs once in $\mathcal F_a$, while $\Theta_{\beta,W}$ is scalar.

Every noncommuting operation remains in this order. In particular no Casimir weight is commuted through the Yukawa exponential. The positive-potential floor in $G_U$ and the complete Clifford interaction estimates can be inserted in (11) at their established phase-integral interfaces.

For a common conservative kinetic enclosure,

$$
\widetilde Z_{G,c,\kappa,R}^{\,W}(\beta)
\le
Z_{G,w,\kappa,R}(\beta)
\operatorname{Tr}e^{-\beta T_{z,\Omega_z}^{D}} .
\tag{12}
$$

This follows from $\Theta_{\beta,W}\le\Theta_\beta$, $S_w\subset\Omega_z$ and scalar domain monotonicity. Hence any legitimate live-bulk physical kinetic bound can still be used after a product enclosure of the retained ordinary children and centers. The existing auxiliary and label estimates remain subleading in the proved native power range. The conditional improvement below is compared with this same enclosing kinetic bound; it is not claimed to dominate every independently optimized native kinetic estimate.

The new [Casimir frame and coupled Gauss heat estimate](core-casimir-band-heat.md) supplies two compatible same-batch inputs. First, with
$A_n=\mathcal C_F/n^3$, a real $g\in C_c^\infty((-1,1))$ with $\int g^2=1$, and $w_n=n^{-\alpha}$, $0<\alpha<1/3$, its actual constant-fiber frame satisfies

$$
\begin{aligned}
F_{s,w_n}&=w_n^{-1/2}g((A_n-s)/w_n),&
\int F_{s,w_n}^2\,ds&=I,\\
\left|\int q[F_{s,w_n}v]\,ds-q[v]\right|
&\le Cn^{-4}w_n^{-2}\|v\|^2
=o(m)\|v\|^2 .
\end{aligned}
\tag{12a}
$$

The source proves this using the actual second Casimir commutator and finite Yukawa bandwidth. It holds on the same native domain and transfers under the established parent-to-own normalization. Composing the actual row in (2) with this frame keeps the original Gram exactly and changes its total energy by $o(m)$. Its density is bounded by
$b_\ell\|g\|_\infty^2w_n^{-1}W_\ell^2P_{s,w_n}R_\ell$.
The extra integrated label budget is polynomial. Thus the full fractional source estimate (4a)--(14) applies on each genuine band.

In particular one may replace the Schatten split in (11) by the source's joint band trace. Put $P=R P_{s,w_n}$ and
$c_s^-=n^3\max\{0,s-w_n\}$. The exact positive-potential and center-weighted version is

$$
\begin{aligned}
\operatorname{Tr}e^{-\beta H_{D,P}^{\,W,\beta}}
&\le e^{-\beta[g_b+f_b(c_s^-)]}
\widetilde Z_{G,c,\kappa,P}^{\,W}(\beta)^{1-1/q}\\
&\quad\times
\left[
k_{\beta,\kappa}^w
\int\Theta_{\beta,W}(w)e^{-q\beta U(w)}
\operatorname{Tr}_{\mathcal F_b}(P e^{-q\beta\Phi_b(B)})
\operatorname{Tr}_{\mathcal F_a}e^{-q\beta\Phi_{\rm p}(P_{\rm child})}
\,dw
\right]^{1/q}.
\end{aligned}
\tag{12b}
$$

The symbol $P_{\rm child}$ here denotes the peeled coordinate tuple, distinct from the band projection $P$. Equation (12b) follows from the same proof as (8), after using the actual scalar Casimir floor on the band and the unweighted finite compression inequality. It retains the joint band--Yukawa trace without an additional fermionic Hölder parameter. No new estimate for that joint trace is asserted.

Second, the companion gives a sharper legitimate full physical kinetic bound. In its own-rank source normalization, with $\beta_{\rm src}=t d_n$, it is

$$
\begin{aligned}
\log Z_{G,b}(t d_n)
&\le d_n S_{G,\rm joint}(t,\ell;R_{\rm own})+O(n\log n),\\
S_{G,\rm joint}
&=\frac{R_{\rm own}^2\ell^2}{4t}-\frac92\ell
+21\log2-\frac92\log9\\
&\quad-8\log(1-e^{-\ell})-\log(1+e^{-\ell}).
\end{aligned}
\tag{12c}
$$

This can be minimized with the previous proved physical kinetic bound. For the bulk factor of (12), use
$\beta_{\rm src}=\kappa\beta c_N/(2c_n)$ and
$R_{\rm own}=(a_N/a_n)R_b$ under the exact ordinary dilation.
Here $c_r=((r^2-1)r^{1/3})^{-1}$ and
$a_r=\sqrt{r^2-1}\,r^{-1/6}$.
All retained auxiliary kinetic factors remain, with their established subleading budget. The new character result replaces a kinetic upper bound; it is not an entropy term subtracted from an unchanged physical trace.

## Original-space consequence

For $s>0$, the positive-part variational inequality and (2) give

$$
(sa_*-E_Xm)\operatorname{rank}\Pi
\le
\int b_\ell
\operatorname{Tr}\!\left[
W_\ell(s-H_{D_\ell,R_\ell})_+W_\ell
\right]\,d\mu(\ell).
\tag{13}
$$

No density is assumed to commute with $H$, $R$ or the source weight.
More strongly, apply (4a) directly to each actual density
$\rho_\ell=X_\ell\Pi X_\ell^*$ and sum its left side using (2). This proves

$$
\boxed{
\operatorname{rank}\Pi
\le
\frac{e^{\beta s-1}}
{\beta(sa_*-E_Xm)}
\int b_\ell\operatorname{Tr}
e^{-\beta H_{D_\ell,R_\ell}^{\,W_\ell,\beta}}\,d\mu(\ell),
\quad sa_*>E_Xm .}
\tag{14}
$$

Insert (6), (8), or (11), with the actual weighted conditional center heat in each label. This is a bound on the original space, with the original Gram denominator and fractional source profile. All ordinary children and all labels remain present. No observed row has been replaced by a native spectral projection.

## An explicit weighted fiber factor

The exact fiber $S_w$ always retains the complete shifted mask. A computable enclosure is available whenever one of its actual constraints has the form

$$
\sum_{i=1}^9(B_i-\alpha z_iI)^2\preceq uI,\qquad
\alpha>0,
\tag{14a}
$$

where $u$ is independent of the selected center, although it may depend on all spectator coordinates and labels. The tuple $B_i$ may already include shifts from other centers. Put $Q=\sum_iB_i^2$ and define

$$
\begin{aligned}
\mu(B)&=\min_{c\in\mathbb R^9}
\lambda_{\max}\sum_i(B_i-c_iI)^2\\
&=\max_{\omega\ge0,\ \operatorname{Tr}\omega=1}
\left\{\operatorname{Tr}(\omega Q)
-\sum_i[\operatorname{Tr}(\omega B_i)]^2\right\}.
\end{aligned}
\tag{14b}
$$

Here is the exact variance argument. The function
$f(c)=|c|^2+\lambda_{\max}(Q-2c\cdot B)$ is coercive and strongly convex, so it has a unique minimizer $c_*$. Its subgradient condition supplies a density $\omega_*$ in the top eigenspace at $c_*$ with
$\operatorname{Tr}(\omega_*B_i)=c_{*,i}$.
Taking its expectation gives
$\operatorname{Tr}(\omega_*Q)-|c_*|^2=\mu$.
Conversely every density expectation is below $f(c)$ and minimizing the corresponding scalar quadratic gives the other inequality in (14b). The same maximizing density proves

$$
f(c)\ge\mu(B)+|c-c_*|^2,\qquad
S_w\subset B_L(c_*/\alpha),\qquad
L^2=\frac{u-\mu(B)}{\alpha^2}.
\tag{14c}
$$

If $u\le\mu$, the fiber is empty or has zero measure. These quantities are continuous in the tuple and invariant under its gauge action. This optimized variance can be stronger than the earlier centered balanced witness, and retains the actual matrix cross term.

For any genuine enclosing ball $S_w\subset B_L(c)$, not necessarily the one in (14c), integration by parts and Cauchy--Schwarz give

$$
9\|f\|^2
\le2L\|f\|\|\nabla_z f\|,\qquad
T_{z,S_w}\ge g(w)I,\qquad
g(w)=\frac{81h^2}{8L^2}.
\tag{14d}
$$

The center source potential in (4e) is nonnegative. More precisely, ordinary Golden--Thompson on this modified scalar center operator proves

$$
\Theta_{\beta,W}(w)
\le
\operatorname{Tr}\bigl(e^{-\beta T_{z,S_w}}W(w,\cdot)^2\bigr)
=\int_{S_w}W(w,z)^2k_{S_w}(\beta;z,z)\,dz .
\tag{14e}
$$

Thus the fractional source weight survives. This is where the entropy step matters: (14e) concerns a genuine added logarithmic potential, rather than an asserted rule for the original weighted heat trace.

The ball is contained in its tangent halfspace in the direction $z-c$. Scalar Dirichlet heat domination and the halfspace reflection formula give

$$
\begin{aligned}
k_{S_w}(\beta;z,z)
&\le(2\pi\beta h^2)^{-9/2}
\left[1-\exp\!\left(
-\frac{2(L-|z-c|)^2}{\beta h^2}\right)\right],\\
\Theta_{\beta,W}(w)
&\le(2\pi\beta h^2)^{-9/2}
\int_{S_w}W(w,z)^2
\left[1-e^{-2(L-|z-c|)^2/(\beta h^2)}\right]\,dz .
\end{aligned}
\tag{14f}
$$

At $z=c$ any tangent direction is valid. The reflected point is at distance twice the distance to the halfspace boundary; this proves the coefficient two. Kernel domination follows first on regular domains from the scalar heat maximum principle, then on the prescribed native domain by inner exhaustion. Every nonzero weighted fiber has a strict improvement over the free diagonal times $\int W^2$.

There is an independent explicit gap factor. For $0<\theta\le1$, use
$T_z\ge(1-\theta)g+\theta T_z$ inside the scalar form, then apply ordinary Golden--Thompson as in (14e):

$$
\Theta_{\beta,W}(w)
\le e^{-(1-\theta)\beta g(w)}
(2\pi\theta\beta h^2)^{-9/2}
\int_{S_w}W(w,z)^2\,dz .
\tag{14g}
$$

This $\theta$ is only a parameter in a scalar fiber-trace inequality. It may be optimized separately at each $w$, without reallocating any global kinetic energy. Define

$$
\mathfrak r_p(b)=
\begin{cases}
1,&0\le b\le p,\\
(b/p)^p e^{p-b},&b>p.
\end{cases}
\qquad
\mathfrak r_p(b)=\inf_{0<\theta\le1}
\theta^{-p}e^{-(1-\theta)b}.
\tag{14h}
$$

Combining the two proved estimates gives the completely explicit weighted capacity factor

$$
\boxed{
\Theta_{\beta,W}(w)
\le
(2\pi\beta h^2)^{-9/2}
\left(\int_{S_w}W(w,z)^2\,dz\right)
\min\left\{
\mathfrak r_{9/2}\!\left(\frac{81\beta h^2}{8L^2}\right),
\ 1-e^{-2L^2/(\beta h^2)}
\right\}.}
\tag{14i}
$$

The factor is strictly less than one for every finite nonzero $L$. The stronger integral profile in (14f) can be used instead. Inserting either one in (6), (11), and then (14) is a strict improvement of the complete original-space bound with the same enclosing kinetic estimate. There is no required lower bound on state occupation of the region where this factor is small.

The actual source may have a right side $(t-c\delta_a)x_b^2$ with $x_b^2$ depending on this same $z$. Equations (14a)--(14c) then require a proved center-independent cap, for example
$u=(t-c\delta_a)R_*^2$ from the restored joint radius.
This is a support relaxation. One must not treat the variable right side as constant: moving its $|z|^2$ term to the left can change the sign of the quadratic coefficient. The exact weighted trace (4e) and the reflection estimate using the actual joint-radius ball require no such relaxation.

The stronger gap factor becomes nontrivial when

$$
u-\mu(B)<\frac94\beta h^2\alpha^2.
\tag{14j}
$$

For the actual relative center $\alpha^2=k/(nN)$ and fixed peeled rank, this margin is of order $kN^{-8/3}$ at $\beta\asymp m^{-1}$, but of order $kN^{-4}$ at the bulk heat time $\beta\asymp N^2$. The present source threshold interval of width $O(a^2)$ does not by itself force either scale. A strict finite capacity improvement therefore does not yet imply an extensive negative exponent.

The helper also gives a closed threshold integral for an actually established Lebesgue cap measure. With $p=9/2$, $c_9=81/8$, fixed $0<\theta<1$, and
$z_*=\tau(1-\theta)c_9\beta h^2\alpha^2$,

$$
\int_\mu^\infty e^{-\tau u}
\operatorname{Tr}e^{-\beta T_{z,S_B(u)}}\,du
\le
\frac{e^{-\tau\mu}}
{\tau(2\theta\beta h^2\alpha^2\tau)^{9/2}}\,
\mathcal G_{9/2}(z_*),
\tag{14k}
$$

where, with $s_*=2\sqrt z$,

$$
\mathcal G_{9/2}(z)=
\frac{e^{-s_*}}{945}
\left(s_*^5+15s_*^4+105s_*^3
+420s_*^2+945s_*+945\right).
\tag{14l}
$$

Indeed the ball enclosure and (14g) reduce the integral to
$\int_0^\infty\delta^{9/2}e^{-\tau\delta-\kappa/\delta}\,d\delta$;
its ratio to the value at $\kappa=0$ is (14l), obtained from the half-integer modified-Bessel integral or by the corresponding finite integration recurrence. A finite cap interval or a fractional $W\le1$ only decreases the left side. This explicit extra factor is available only when the actual threshold measure or a domination of it has been proved. The old prefilter normalization identity is not silently transferred through a nonlocal output filter.

## A thick source in Gaussian bulk measure

The preceding improvement does not by itself imply a positive mass-scale conditional gap. The following construction proves a sharper geometric obstruction than a single coefficient example.

Take a rank-one peel, so $N=n+1$. Let $T_a$ be a trace-orthonormal real basis of traceless Hermitian $n\times n$ matrices and put

$$
B_i=\sum_{a=1}^{d_n}X_{ia}T_a,\qquad
d_n=n^2-1,\qquad
X_{ia}\sim N(0,\sigma_n^2),\qquad
\sigma_n^2=\frac1{2\chi d_n},
\tag{15}
$$

independently, where $\chi>0$ is fixed. This is the exact nine-matrix Gaussian reference measure
$(\chi d_n/\pi)^{9d_n/2}e^{-\chi d_n x^2}\,dB$.
Define the actual invariants

$$
x^2=\sum_i\operatorname{Tr}B_i^2,\quad
Q=\sum_iB_i^2,\quad
U_n=\frac{d_n}{2n}\sum_{i<j}\|[B_i,B_j]\|_{\rm HS}^2,\quad
Z_n=\frac{n\operatorname{Tr}Q^2}{x^4}-1 .
\tag{16}
$$

Then

$$
x^2\longrightarrow\frac9{2\chi},\qquad
U_n\longrightarrow\frac9{\chi^2},\qquad
n\operatorname{Tr}Q^2\longrightarrow\frac{90}{4\chi^2},
\qquad Z_n\longrightarrow\frac19
\tag{17}
$$

in probability. The proof and useful quantitative bounds follow directly.
The trace-basis completeness identities are

$$
\sum_aT_a^2=\frac{d_n}{n}I,\qquad
\sum_aT_aXT_a=\operatorname{Tr}(X)I-\frac1nX,\qquad
\sum_a[T_a,[T_a,X]]=2nX
\tag{18}
$$

for traceless $X$ in the last identity. Wick contraction therefore gives

$$
\begin{aligned}
\mathbb E x^2&=9d_n\sigma_n^2,&
\operatorname{Var}(x^2)&=18d_n\sigma_n^4,\\
\mathbb E U_n&=36d_n^2\sigma_n^4,&
\mathbb E(n\operatorname{Tr}Q^2)
&=(90d_n^2-9d_n)\sigma_n^4 .
\end{aligned}
\tag{19}
$$

For example
$\mathbb E\operatorname{Tr}B_i^4=(2d_n^2-d_n)\sigma_n^4/n$
and, for $i\ne j$,
$\mathbb E\operatorname{Tr}B_i^2B_j^2=d_n^2\sigma_n^4/n$.
Also
$\mathbb E\|[B_i,B_j]\|_{\rm HS}^2=2nd_n\sigma_n^4$.
Thus every constant in (19) uses the traceless matrix covariance.

The Gaussian Poincare estimate
$\operatorname{Var}F\le\sigma_n^2\mathbb E|\nabla F|^2$
follows by expanding in tensor Hermite polynomials, since each nonconstant degree is at least one. The actual potential derivative bound and Gaussian homogeneity give

$$
|\nabla U_n|^2
\le16\frac{d_n}{n}x^2U_n,\qquad
\mathbb E(x^2U_n)=\sigma_n^2(9d_n+4)\mathbb E U_n,
\qquad
\operatorname{Var}U_n=O(n^{-1}).
\tag{20}
$$

For $F=n\operatorname{Tr}Q^2$,

$$
|\nabla F|^2\le16n^2\operatorname{Tr}Q^3,\qquad
\operatorname{Tr}Q^3\le9^2\sum_i\operatorname{Tr}B_i^6,
\qquad
\mathbb E\operatorname{Tr}B_i^6=O(n^{-2}).
\tag{21}
$$

To justify the last estimate, realize $B_i$ as a full Hermitian Gaussian matrix minus its trace part. In the full matrix sixth moment, each of the fifteen Wick pairings has at most four free color indices, giving $O(n^4\sigma_n^6)=O(n^{-2})$. The trace subtraction satisfies the same bound by the Schatten-six triangle inequality and the scalar Gaussian sixth moment. Equations (20)--(21) imply
$\operatorname{Var}(n\operatorname{Tr}Q^2)=O(n^{-2})$, proving (17).

Fix small positive tolerances around the three limits in (17), and call their strict intersection $E_n$. It is an open gauge- and Spin(9)-invariant set and

$$
\mu_{\chi,n}(E_n)\ge1-C/n,\qquad
\|Q\|_{\rm op}\le
\sqrt{\operatorname{Tr}Q^2}\le Cn^{-1/2},
\qquad
\max_{i<j}\|[B_i,B_j]\|_{\rm op}\le Cn^{-1/2}
\quad\text{on }E_n .
\tag{22}
$$

The last bound also follows directly from the bounded $U_n$ in this set.
For $N=n+1$ the exact parent-to-own dilation tends to the identity, so the following strict buffers are unchanged for large $n$ whether these matrices are expressed in parent or own coordinates. Choose $\chi$ and the fixed enclosing radii so that
$9/\chi^2$ lies strictly above the actual upper transition $u_1$ of $G_U$,
and the limiting radius lies inside the actual annular buffer. Choose the purity transition strictly below $1/9$, as in its established source interface. For sufficiently small tolerances, $G_U=1$ and the scalar purity cutoff is one throughout $E_n$.
These are explicit compatibility conditions on fixed radii and buffers, not a claim for every possible enclosing radius.

## The exact rank-one shifted mask

In trace-metric coordinates the ordinary diagonal child tuple is

$$
A_i=\sqrt{\frac nN}\,z_i,\qquad
B_i^{\rm full}=B_i-\frac{z_i}{\sqrt{nN}}I_n,\qquad
|A|^2+|B^{\rm full}|^2=x^2+|z|^2 .
\tag{23}
$$

Write $\alpha=1/\sqrt{nN}$ and $\beta_c=\sqrt{n/N}$.
The exact quadratic matrices are

$$
S_A=\beta_c^2|z|^2,\qquad
S_B=Q-2\alpha\sum_i z_iB_i+\alpha^2|z|^2I_n .
\tag{24}
$$

Take a fixed center annulus
$\mathcal A=\{r_c<|z|<R_c\}$ with $0<r_c<R_c$ and
$x^2+R_c^2<R_*^2$ on $E_n$. The actual buffered threshold range has
$c_-a^2\le t\le c_+a^2$ and buffer $\delta_a\le Ca^4$.
If

$$
a\longrightarrow0,\qquad
n^{-1/2}=o(a^2),
\tag{25}
$$

then every $B\in E_n$, every $z\in\mathcal A$, and every such threshold obeys, for large $n$,

$$
\begin{aligned}
S_A&>(t+\delta_a)(x^2+|z|^2),\\
S_B&\prec(t-\delta_a)(x^2+|z|^2)I_n .
\end{aligned}
\tag{26}
$$

Indeed the first left side is bounded below by a fixed positive multiple of $r_c^2$, whereas its right side is $O(a^2)$. For the second line retain the cross term and use the exact column inequality

$$
\|S_B\|_{\rm op}^{1/2}
\le \|Q\|_{\rm op}^{1/2}+\alpha|z|
\le Cn^{-1/4}+O(n^{-1}),
\tag{27}
$$

while the right side of (26) is bounded below by $c a^2$.
Thus the cross term has been controlled, not deleted or replaced by a trace constraint.
The centered and absolute postfilter operator-radius caps also hold deeply inside their buffers.

The established scalar good-label collar uses
$\kappa_{\rm curv}=\max_{i<j}\max\{\|[A_i,A_j]\|_{\rm op},
\|[B_i,B_j]\|_{\rm op}\}$ and has sufficient buffer
$\kappa_{\rm curv}\le c a^{128}$.
The peeled rank-one commutators vanish, and (22) gives the remaining bound. Therefore the already proved native range

$$
a=h^\gamma,\qquad 0<\gamma<2^{-26}
\tag{28}
$$

satisfies both (25) and this curvature collar. In fact the latter only requires $\gamma<1/512$ in the present fixed-gap construction. The center shifts in (23) do not change either internal commutator.

Consequently the geometric source enclosure $D_{\rm geom}$ defined by these genuine scalar restrictions contains $E_n\times\mathcal A$. Its Gaussian bulk fraction tends to one. In particular these hard restrictions alone do not yield an $\exp(-c n^2)$ loss relative to this Gaussian reference measure. An actual fractional weight or an additional proved support restriction can still remove this set. The statement does not assert occupation by the output of a nonlocal canonical spectral filter, and it is not a statement about the full interacting Gibbs measure.

## A native embedding and the remaining occupation condition

For a rank-one peel there is no peeled noncentral Hamiltonian. Let
$V_{\rm cond}(B)$ denote the true scalar center Dirichlet bottom on the fiber of $D_{\rm geom}$. By the product inclusion just proved, a fixed normalized $\varphi\in C_c^\infty(\mathcal A)$ gives

$$
V_{\rm cond}(B)\le
\frac{h^2}{2}\|\nabla\varphi\|^2
=C_\varphi h^2=o(m)
\qquad(B\in E_n).
\tag{29}
$$

This holds on the whole positive-Gaussian-measure family, not only at one matrix tuple.

There is also an exact native reduction. Let $\mathscr V_n$ be any spectral subspace of the physical $R$-restricted bulk form on $E_n$, and define

$$
J:\mathscr V_n\otimes\mathbb C^{256}\longrightarrow
L^2(D_{\rm geom};\mathcal F),\qquad
J(\psi\otimes\xi)(B,z)=\psi(B)\varphi(z)\otimes\xi .
\tag{30}
$$

Then $J$ is an isometry into the ordinary supported form class on $D_{\rm geom}$, preserves all residual Gauss constraints, and

$$
q_{D_{\rm geom}}[J(\psi\otimes\xi)]
=q_{b,E_n,R}[\psi]\|\xi\|^2
+C_\varphi h^2\|\psi\|^2\|\xi\|^2 .
\tag{31}
$$

In particular native min--max gives

$$
\operatorname{rank}\mathbf1_{[0,E]}(H_{D_{\rm geom},R})
\ge256\,
\operatorname{rank}\mathbf1_{[0,E-C_\varphi h^2]}
(H_{b,E_n,R}),
\tag{32}
$$

with a zero right side when its cutoff is negative.
No existence of a low-energy bulk vector is assumed or deduced.
If such a bulk subspace is supplied, (30) gives a row with original Gram one, the source density cap
$J\Pi J^*\le\mathbf1_{E_n\times\mathcal A}(R\otimes I)$, and only an $o(m)$ center energy addition.
It is a row in the established local-interface class, with the displayed support multiplier. It is not asserted to have the particular fractional weight of an actual canonical image, or to be the image of that map.

Thus an automatic positive lower bound for
$X^*\mathbf1_{\{V_{\rm cond}\ge vm\}}X$
cannot follow from these geometric support and general covariance premises without additional information about the live-bulk low-energy space or the actual canonical image. In particular (22) is not a lower bound for the actual $W^2$-weighted phase integral. The exact weighted conditional heat estimate (6) is designed to retain precisely such additional source information. Its contribution must be assessed at the chosen heat time, rather than replacing the original Gram by a presumed thin-region capture.

## Scope

The new complete counting mechanism is the density-to-logarithmic-potential inequality (4a), its exact weighted conditional center trace, and the explicit reflection and gap factors in the original-space bound (14). It keeps the fractional source weight with no commutation assumption. The same-batch actual Casimir frame and physical kinetic estimate can be used without changing the source geometry or resetting the original Gram.

The Gaussian construction and native embedding identify a surviving thick source with all ordinary factors retained. They do not construct a BFSS low-energy state or answer the exact-point existence question.

The missing dynamical input is a quantitative restriction on the actual image inside the thick region, or a sufficiently strong estimate of its genuine live-bulk spectrum. The positive-potential, high-Casimir and purity interfaces alone do not supply it. A strict weighted heat improvement has been proved; a negative complete interacting exponent and positive mass-scale thin-region occupation have not.

The exact own-unit entry was read in full for this batch. The existing helper's complete new center-heat, optimized-variance, reflection and threshold derivation was read and integrated. No new helper was added. The same-batch Casimir-frame and coupled-kinetic note was read in full and used at its stated new interfaces. The ordinary row, normalization, scalar source and curvature-collar interfaces were used without rechecking unchanged proofs. The Gaussian calculation and entropy proof above are new analytic derivations. No external research source, numerical research experiment, other-unit or partner-local material, old-file edit, index operation, git operation or forum action was used in this subtask.

## Sixty-eighth-batch continuation

The [sixty-eighth-batch actual source theorem](core-actual-source-entropy.md) adds full and conditional-stage covariance logarithms, paid actual profile amplification and coherent all-time/conditional heat capacity. It also inserts the genuine inverse-mass quantum-band approximation while retaining the original Gram. The actual profile plateau and useful coherent spectral bound remain explicit gaps.
