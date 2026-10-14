# Actual frequency block frame

## Result

The high-frequency observation in [Core frequency tail](core-frequency-tail.md) admits a continuous scalar frame of actual binary channels. Every active channel has a genuine component spectral gap, a small color block, and its full physical charge. The integrated scalar localization cost has no factor from the number of thresholds or color ranks. Two further estimates improve the slow derivative remainder and the normal derivative of the selected fast line; a third bounds the cubic spin term on that line. None of these statements identifies a small transverse distance with fast-line capture.

Use the accepted normalization

$$
d=N^2-1,\qquad h=d^{-1},\qquad s=\sqrt{d/N},\qquad
x=|y|,\quad\omega=y/x,\quad V=s^2v(\omega),
\quad\mu=\left\|\sum_i\operatorname{ad}_{\omega_i}\otimes\gamma^i\right\|.
\tag{1}
$$

Let $L$ be the actual global physical Hamiltonian or its native full Dirichlet realization, let $\Pi_\varepsilon=\mathbf1_{[0,\varepsilon]}(L)$, and assume $\varepsilon\le C_0h^{5/3}$. Fix a smooth real annular cutoff $\chi$, supported strictly inside the domain in the Dirichlet case. Put $H_a=\alpha(\mu/a)$ with the high-pass function of the preceding note, and take $2/s\le a\le6$.

There is a direct-integral scalar observation

$$
\mathcal Z_a u=(Z_{ct}u)_{c,t},\qquad
Z_{ct}=B_{ct}f_{ct}H_a\chi,
\tag{2}
$$

where $c$ runs over eighteen signed spatial axes and $t$ over an interval of length comparable to $a$. Each nonzero output has a binary spectral projection with

$$
1\le k\le\min(N-1,Ca^{-2}),\qquad
g\ge c_\chi a^3,
\tag{3}
$$

where $g$ is the component gap in Cartesian $y$ coordinates. Its angular off-block norm is at most $C\sqrt T/(sa^3)$ for a fixed sufficiently large $T$. For a unit vector $u\in\operatorname{Ran}\Pi_\varepsilon$,

$$
\boxed{
\begin{aligned}
0\le\|H_a\chi u\|^2-\|\mathcal Z_a u\|^2
&\le Ce^{-c\sqrt{Nd}},\\
\sum_c\int q_L[Z_{ct}u]\,dt
&\le\varepsilon\|\mathcal Z_a\Pi_\varepsilon\|^2
+Ch^2(1+a^{-6})+Ce^{-c\sqrt{Nd}}.
\end{aligned}}
\tag{4}
$$

The operator norm in the spectral term is that of the entire direct-integral map. The estimate does not replace a whole spectral packet by an eigenvector. At a fixed positive mass cutoff $\varepsilon\asymp h^{5/3}$, the extra form cost is $o(\varepsilon)$ when $a\gg h^{1/18}$. In this range the displayed tube also shrinks.

The construction is gauge invariant. A fixed-axis output mixes rotation types; all such types and both fermion parities are retained. The original Gauss law is carried into the exact slice below. These are forty-seventh-batch derivations, using the accepted compact potential observation, binary slice, fast-line theorem, and connection formula as inputs.

## Continuous threshold frame

For a signed axis $c=(e,\sigma)$ set $X_c=\sigma\omega_e$. The elementary comparison $\mu\le18\max_i\|\omega_i\|_{\rm op}$ implies that on $\mu\ge a$ some $X_c$ has $\lambda_{\max}(X_c)\ge a/18$. Choose a smooth cutoff $\zeta$ equal to zero below $1/36$ and one above $1/18$, and put

$$
\gamma_c=\zeta(\lambda_{\max}(X_c)/a),\qquad
I_a=[a/144,a/72],\qquad \delta_a=c_*a^3.
\tag{5}
$$

Choose $\xi_a(t)$ supported in $I_a$, bounded by one and equal to one on a fixed rescaled subinterval $J_a$ of length $c_Ja$. Let $\eta(r)=0$ for $r\le1$, $\eta(r)=1$ for $r\ge2$, and define

$$
q_{ct}=\eta\left(\frac{\operatorname{dist}(t,\operatorname{spec}X_c)}{\delta_a}\right),
\quad F_{ct}=\gamma_cq_{ct}\xi_a(t),
\quad S=\sum_c\int F_{ct}^2\,dt.
\tag{6}
$$

The constant $c_*$ is absolute and sufficiently small. In particular take $\delta_a\le a/576$ throughout $a\le6$. Every eigenvalue whose $2\delta_a$ neighborhood meets $I_a$ is at least $a/288$. Hilbert–Schmidt normalization bounds their number by $288^2a^{-2}$. Deleting all these neighborhoods removes length at most $4\cdot288^2c_*a$ from $J_a$. Taking $c_*\le c_J/(8\cdot288^2)$ gives

$$
\int q_{ct}^2\xi_a^2\,dt\ge c_Ja/2,
\qquad s_0a\le S\le C_0a\quad\text{on }\mu\ge a.
\tag{7}
$$

The lower bound uses a signed axis with $\gamma_c=1$; the upper bound holds everywhere. Choose a fixed smooth regularization $\widehat S=a\Theta(S/a)$ such that $\widehat S\ge S$, $\widehat S\ge s_0a/4$, and $\widehat S=S$ for $S\ge s_0a/2$. Then

$$
f_{ct}=F_{ct}/\sqrt{\widehat S},\qquad
\sum_c\int f_{ct}^2\,dt\le1,
\qquad
\sum_c\int f_{ct}^2\,dt=1\quad\text{on }\mu\ge a.
\tag{8}
$$

These scalar functions are globally Lipschitz on the observed annulus. The spectral distance and maximum eigenvalue are each Lipschitz in the operator norm, so

$$
D_F:=\sum_c\int|\nabla_yF_{ct}|^2\,dt
\le Cax^{-2}(a^{-2}+\delta_a^{-2}),
\qquad |\nabla_yS|^2\le4SD_F.
\tag{9}
$$

On the region of true normalization, the exact identity is

$$
\sum_c\int|\nabla_yf_{ct}|^2\,dt
=\frac{D_F}{S}-\frac{|\nabla_yS|^2}{4S^2}
\le Cx^{-2}a^{-6}.
\tag{10}
$$

The same upper bound holds with the regularized denominator, by (9), $S\le C_0a$, and the bounded derivative of $\Theta$. This integrated estimate is the entire scalar frame cost; no individual frame norm is summed afterward.

For every active $(c,t)$ the projection

$$
P_{ct}=\mathbf1_{[t,\infty)}(X_c),\qquad Q_{ct}=1-P_{ct},
\tag{11}
$$

is smooth on its gap patch. Indeed $\operatorname{dist}(t,\operatorname{spec}X_c)>\delta_a$, so its two spectra are separated by more than $2\delta_a$. Since $\gamma_c\ne0$ implies $\lambda_{\max}(X_c)>a/36>t$, its rank is positive. Since $t>0$ and $X_c$ is traceless, the complementary rank is positive. Finally $kt^2\le1$ gives $k\le144^2a^{-2}$. The thresholds may be further decomposed by their locally constant rank without changing (8) or (10).

## Actual transverse observation

On one active gap patch define the angular off-block norm

$$
D_{ct}^2=\sum_i\|\omega_i-P_{ct}\omega_iP_{ct}-Q_{ct}\omega_iQ_{ct}\|_{\rm HS}^2.
\tag{12}
$$

In an eigenbasis of $X_c$, every off-block matrix entry has eigenvalue difference at least $2\delta_a$. Thus the full commutator potential gives

$$
D_{ct}^2\le C\delta_a^{-2}v(\omega)
=\frac{CV}{s^2\delta_a^2}.
\tag{13}
$$

For a matrix variation $H$, the spectral projector derivative satisfies $\|DP_{ct}[H]\|_{\rm HS}\le C\delta_a^{-1}\|H\|_{\rm HS}$. Differentiating (12) in a unit Cartesian direction and using $\sum_i\|\omega_i\|_{\rm op}^2\le1$ therefore gives the scalar Lipschitz estimate

$$
|\nabla_yD_{ct}|\le Cx^{-1}(1+\delta_a^{-1}).
\tag{14}
$$

This is the norm of the derivative of one scalar function; it has no factor from summing the matrix derivative over all color directions.

Let $T>T_0$ exceed the accepted compact potential threshold, set $\tau_a=C_*\sqrt T/(s\delta_a)$ with $C_*$ sufficiently large, and take $B_{ct}=\beta(D_{ct}/\tau_a)$, with $\beta=1$ below one and zero above two. Either $1-B_{ct}\ne0$ or $\nabla B_{ct}\ne0$ forces $V>T_0$ by (13), while

$$
|\nabla_yB_{ct}|\le Cs/(x\sqrt T).
\tag{15}
$$

The products $B_{ct}f_{ct}$ extend by zero through the region where the spectral gap may close, because $f_{ct}=0$ in a whole $\delta_a$ spectral neighborhood. No projector outside its gap patch is needed. The accepted actual bound $\|\chi_0\mathbf1_{\{V>T_0\}}\Pi_\varepsilon\|\le Ce^{-c\sqrt{Nd}}$, together with (8), gives

$$
\begin{aligned}
\sum_c\int\|(1-B_{ct})f_{ct}H_a\chi u\|^2\,dt
&\le Ce^{-c\sqrt{Nd}},\\
\sum_c\int\|[Q_\alpha,B_{ct}]f_{ct}H_a\chi u\|^2\,dt
&\le Ch^2s^2e^{-c\sqrt{Nd}}.
\end{aligned}
\tag{16}
$$

Here $Q_\alpha$ is any of the actual physical charges. The polynomial factor is absorbed into the exponential. Applying scalar IMS to each $Z_{ct}$ and integrating proves (4), since (10) bounds the frame derivative, the high-pass derivative costs $Ch^2a^{-2}$, and (16) bounds the transverse derivative. The exact spectral term is

$$
\operatorname{Re}\langle\mathcal Z_a u,\mathcal Z_a Lu\rangle
\le\varepsilon\|\mathcal Z_a\Pi_\varepsilon\|^2,
\tag{17}
$$

because both $u$ and $Lu$ belong to the same spectral packet. All output components are actual images of that one input.

## Force width on the same frame

The simultaneous [gap-force observation](core-gap-force-observation.md) sharpens the transverse radius of these actual channels. Its fixed Cartesian threshold argument also applies to the threshold $t|y|$ used here: the gap function $\operatorname{dist}(t|y|,\operatorname{spec}(\sigma y_e))$ has Lipschitz constant at most $1+|t|$, and the additional derivative $-t\,d|y|\,I$ has no cross-block matrix entry. The projector derivative and force identity are therefore unchanged, with uniform constants for the bounded thresholds in (5).

Choose $g_0=x_-\delta_a/2$. Every active frame channel has distance at least $2g_0$ from its Cartesian threshold. If $g_0\ge Cs^{-1/2}$, the gap-force theorem gives, uniformly in $c,t$,

$$
\left\|\mathbf1_{\{|y|\le x_+\}}
\mathbf1_{\{\operatorname{dist}(t|y|,\operatorname{spec}(\sigma y_e))\ge2g_0\}}
\mathbf1_{\{xD_{ct}\ge r_a^{\rm force}\}}\Pi_\varepsilon\right\|
\le Ce^{-cN/g_0},\qquad
r_a^{\rm force}=K g_0^{-2}s^{-3/2}.
\tag{17a}
$$

Take $\widetilde B_{ct}=\beta(xD_{ct}/r_a^{\rm force})$. On the gap patch its scalar derivative is at most $Cg_0s^{3/2}$. Since $f_{ct}^2\le C/a$ and the threshold interval has length $Ca$, integrating the squared bounds in (17a) retains a constant independent of the number of channels. The alternative observation $\widetilde Z_{ct}=\widetilde B_{ct}f_{ct}H_a\chi$ consequently has the same estimate (4), replacing its exponential error by $Ce^{-cN/g_0}$ and its Cartesian tube radius by $2r_a^{\rm force}$. The first-derivative cutoff cost is bounded by a polynomial times this exponential and is absorbed into it.

For $g_0\asymp a^3$, this gives radius $Cs^{-3/2}a^{-6}$. The condition $a\gg h^{1/24}$ makes $sg_0^2\to\infty$ and hence

$$
\frac{r_a^{\rm force}}{g_0}\le C(sg_0^2)^{-3/2}\longrightarrow0.
\tag{17b}
$$

It also implies the earlier scalar mass-energy localization condition. At fixed positive $a$, the resulting squared width has the same rank order as the total fast Gaussian width in (40). This strengthens the actual spatial observation without selecting a fast occupation.

## Projector derivative and exact physical slice

The scalar estimate (14) does not bound the complete moving matrix connection. Its dimension dependence can be displayed exactly. Let $P$ select a spectral cluster of a Hermitian matrix $X$, with cross gap at least $g$, and let $(T_A)$ be a traceless Hermitian Hilbert–Schmidt orthonormal basis. In an eigenbasis,

$$
DP[T_A]_{bc}=\frac{(T_A)_{bc}}{\lambda_b-\lambda_c}
\quad(b\in P,c\in Q),
\tag{18}
$$

with the Hermitian opposite entry and zero same-cluster entries. Completeness of the basis gives

$$
\boxed{
\begin{aligned}
\sum_A(DP[T_A])^2
&=\operatorname{diag}_b\!\left(\sum_{c\text{ in the opposite cluster}}|\lambda_b-\lambda_c|^{-2}\right)\\
&\le g^{-2}\big[(N-k)P+kQ\big],\\
\sum_A\|DP[T_A]\|_{\rm HS}^2&\le2k(N-k)g^{-2}.
\end{aligned}}
\tag{19}
$$

For $X=\sigma y_e/x$, the radial derivative term vanishes because $DP[X]=0$. Hence $\partial_{y_j^A}P=(\sigma/x)\delta_{je}DP[T_A]$ exactly. The full Cartesian column in (19) acquires precisely $x^{-2}$. The transport generator $[DP,P]$ has the same squared norm column. A small rank does not remove the $\sqrt N/g$ operator column on the small block.

For each active channel use the accepted binary slice, with a fixed color decomposition after gauge pullback,

$$
\mathfrak{su}(N)=\mathfrak k_0\oplus\mathfrak n,
\quad \mathfrak k_0=\mathfrak s(\mathfrak u(k)\oplus\mathfrak u(N-k)),
\quad m=\dim_{\mathbb R}\mathfrak n=2k(N-k).
\tag{20}
$$

Write $y=b+t$, $t_e=0$, $K_i=\operatorname{ad}(b_i)|_{\mathfrak n}$, $w_A=-K_e^{-1}n_A$, and $j=|\det_{\mathfrak n}K_e|$. The component gap is at least $g=2x_-\delta_a$ on the fixed annulus. Pullback followed by multiplication by $j^{1/2}$ is the exact slice unitary. Physical vectors become $K_0$-equivariant vectors in all slow, fast and fermion variables. This is the residual form of the original Gauss law, not separate singlet conditions imposed on the two blocks.

The accepted [exact sliced charge](block-line-projection.md#charge-remainder), rescaled to the present $h,s$, is

$$
UQ_vU^{-1}=E_v^{h,s}(b)+D_v^{\mathrm{slow},h,s}+R_{\rm curv}+R_{\rm der}+h\mathcal C_v,
\tag{21}
$$

where

$$
\begin{aligned}
R_{\rm curv}&=-s\sum_{i<j}\theta_s(\gamma^{ij}v)\cdot[t_i,t_j],\\
R_{\rm der}&=-h\sum_{A,r\ne e}\lambda_A\langle[w_A,t_r],p_{b_r}\rangle,
\qquad\lambda_A=\theta_f^A(\gamma^ev),\\
\mathcal C_v&=\tfrac12\sum_A\{\lambda_A,G(w_A)\}.
\end{aligned}
\tag{22}
$$

The density correction has already canceled the linear Clifford contraction in $\mathcal C_v$. The binary identity $[\mathfrak n,\mathfrak n]\subset\mathfrak k_0$ eliminates the possible $t p_t$ remainder. The fast charge retains the exact missing momentum

$$
\pi_e=-K_e^{-1}\sum_{r\ne e}K_rp_{t_r}.
\tag{23}
$$

No inverse is commuted past $K_r$. The full slow charge includes both internal blocks and their relative center. Formula (21), including its cubic spin term, is how the matrix connection in (19) enters the physical problem; it cannot be dropped after scalar localization.

## Commuting derivative remainder

There is a sharper integrated estimate for $R_{\rm der}$ than the earlier separate-direction bound. Put

$$
T_A=\sum_{r\ne e}\langle[w_A,t_r],p_{b_r}\rangle.
\tag{24}
$$

Its scalar coefficients depend only on $b_e$ and $t$, so all $T_A$ commute on compactly supported slice test vectors. They are symmetric there, commute with the constant $\lambda_A$, and $\{\lambda_A,\lambda_B\}=\delta_{AB}$. Consequently

$$
R_{\rm der}^2=\frac{h^2}{2}\sum_AT_A^2.
\tag{25}
$$

At fixed $b_e,t$, Fourier transformation in $b_{r\ne e}$ identifies the scalar column with $K_e^{-1}\sum_{r\ne e}[t_r,\xi_r]$, up to a harmless transpose and sign. The Hilbert–Schmidt commutator inequality gives

$$
\left\|K_e^{-1}\sum_{r\ne e}[t_r,\xi_r]\right\|_{\rm HS}
\le Cg^{-1}|t||\xi|.
\tag{26}
$$

Therefore

$$
\boxed{\ \|R_{\rm der}u\|^2
\le C\int\frac{|t|^2}{g^2}|h\nabla_{b_{\ne e}}u|^2.\ }
\tag{27}
$$

Zero extension from a compactly supported channel and form closure justify the statement on localized physical vectors. There is no factor $N$ in (27). No assertion that the weighted gradient on its right is small has been inserted.

## Casimir sum for the normal fast connection

Choose a spatial axis $d\perp e$ and a unit spinor with $\gamma^dv=v$. The accepted [fast-line theorem](block-fast-line.md) supplies an even neutral rank-one projection $P_v(b)$ with

$$
(E_v^{h,s})^2\ge\Delta_f(1-P_v),\qquad
\Delta_f\ge\frac{hs\,g}{3+4\|K_d\|^2/g^2}
\ge c hs\,g\rho^{-2},\qquad \rho=1+B/g,
\tag{28}
$$

where $B\ge|b|$ is bounded on the observed annulus. This is one selected charge's line, not a common kernel asserted for sixteen fast charges on noncommuting backgrounds.

Keep the lower bound $g$ fixed while differentiating, and put $z=\sqrt{s/h}\,t$, $Z=(p_z/\sqrt g,\sqrt g\,z)$. Then

$$
E_v^{h,s}=\sqrt{hsg}\,\theta_f\cdot L(b)Z,
\tag{29}
$$

with coefficient blocks, up to fixed spatial and spin factors, $I$, $K_e^{-1}K_r$, and $K_i/g$. For an orthonormal slow color basis $q_a$, let $H_a=\operatorname{ad}(q_a)|_{\mathfrak n}$. The adjoint Casimir $2N$ gives

$$
\sum_a\|H_a\|_{\rm HS}^2\le2Nm.
\tag{30}
$$

The differentiated blocks are $H_i/g$, $K_e^{-1}H_r$, and $-K_e^{-1}H_eK_e^{-1}K_r$. Summing their Hilbert–Schmidt norms, rather than multiplying a directional bound by the number of slow directions, yields

$$
\sum_{\text{slow }\mu}\|\partial_\mu L\|_{\rm HS}^2
\le CNm\rho^2/g^2.
\tag{31}
$$

Let $\varphi_b$ be a normalized fast vacuum. Its bosonic complex covariance has operator norm at most $C\rho^2$, and its fermionic covariance has bounded operator norm, by the accepted [Gaussian covariance calculation](block-line-connection.md#gaussian-moment). The tensor product of these covariance bounds gives

$$
\|(\partial_\mu E_v^{h,s})\varphi_b\|^2
\le Chsg\rho^2\|\partial_\mu L\|_{\rm HS}^2.
\tag{32}
$$

The reduced inverse has norm at most $C\rho/\sqrt{hsg}$. Differentiating $E_v^{h,s}\varphi_b=0$ and using (31)–(32) therefore proves

$$
\boxed{\ \sum_\mu\|(1-P_v)\partial_\mu\varphi_b\|^2
\le CNm\rho^6/g^2.\ }
\tag{33}
$$

For completeness, the slow Clifford Gram argument bounds $\|\sum_\mu c_\mu\otimes u_\mu\|^2$ by $\sum_\mu\|u_\mu\|^2$, where $u_\mu=(1-P_v)\partial_\mu\varphi_b$ and $\{c_\mu,c_\nu\}=\delta_{\mu\nu}$. Both off-diagonal blocks of the projection commutator are thereby controlled. Since the slow potential commutes with the even fast projection,

$$
\boxed{\ \|[D_w^{\mathrm{slow},h,s},P_v]\|
\le Ch\sqrt{Nm}\,\rho^3/g.\ }
\tag{34}
$$

This estimate controls the normal derivative and its adjoint row, independently of the phase of $\varphi_b$. It uses neither a fast occupation cutoff nor a derivative of a minimum spectral gap. The separate Berry one-form of a chosen global section remains in its projected slow derivative.

## Cubic spin row on the Gaussian line

The unrestricted estimate remains $\|h\mathcal C_v\|\le Ch\sqrt{mN(N^2-1)}/g$. A sharper row and column estimate is available on $P_v$, including a potentially nonzero fast-vacuum mean.

Set $W=-K_e^{-1}$, $\xi=\gamma^ev$, $H_a=\operatorname{ad}(q_a)|_{\mathfrak n}$, and $T_a=H_aW$. In the convention $\operatorname{ad}(w)_{IJ}=\langle e_I,[w,e_J]\rangle$, expansion of the anticommutator in (22) gives

$$
\begin{aligned}
\mathcal C_v&=\sum_{a,\sigma}\theta_{s,a\sigma}B_{a\sigma},\\
B_{a\sigma}&=\frac i2\sum_{A,B,\tau}(T_a)_{BA}\xi_\tau
[\theta_{f,A\tau},\theta_{f,B\sigma}].
\end{aligned}
\tag{35}
$$

An opposite convention for the adjoint matrix changes an overall sign only. The commutator in (35) has no scalar Clifford contraction. This fact does not force its Gaussian expectation to vanish.

Let $J_\xi z=z\otimes\xi$ and $J_\sigma z=z\otimes e_\sigma$. Writing $S_{a\sigma}=J_\xi T_a^tJ_\sigma^t$ and $M_{a\sigma}=(S_{a\sigma}-S_{a\sigma}^t)/2$ gives $B_{a\sigma}=i\theta_f^tM_{a\sigma}\theta_f$. For $p=1,2$,

$$
\|M_{a\sigma}\|_p\le\|H_aW\|_p
\le g^{-1}\|H_a\|_p,
\qquad
\sum_{a,\sigma}\|M_{a\sigma}\|_{\rm HS}^2\le CNm/g^2.
\tag{36}
$$

Only the operator norm of $W$ is used; it is not commuted through $H_a$. In the real off-block representation, a block-diagonal $q=q_k\oplus q_{N-k}$ acts by left minus right multiplication on a rectangular matrix. Thus

$$
\|\operatorname{ad}(q)|_{\mathfrak n}\|_1
\le C\big[(N-k)\|q_k\|_1+k\|q_{N-k}\|_1\big]
\le C\sqrt{Nm}\,\|q\|_{\rm HS}.
\tag{37}
$$

Let $\beta_{a\sigma}=\langle\varphi_b,B_{a\sigma}\varphi_b\rangle$. Trace duality against the bounded fermion covariance, applied to arbitrary real tuples of slow directions in the fixed sixteen spin components, proves $|\beta|\le C\sqrt{Nm}/g$. Wick's identity gives

$$
\sum_{a,\sigma}\|(B_{a\sigma}-\beta_{a\sigma})\varphi_b\|^2
\le C\sum_{a,\sigma}\|M_{a\sigma}\|_{\rm HS}^2
\le CNm/g^2.
\tag{38}
$$

The slow Clifford Gram estimate controls the fluctuation column, while the ordinary Clifford norm controls the real mean covector. Since $\mathcal C_v$ is Hermitian,

$$
\boxed{\ \|h\mathcal C_vP_v\|=\|P_vh\mathcal C_v\|
\le Ch\sqrt{Nm}/g.\ }
\tag{39}
$$

No unrestricted estimate of the same order on $1-P_v$ follows from the Gaussian Wick calculation.

## Dimension and remaining quantum input

There are $n_f=8m$ fast bosonic coordinates. The accepted covariance estimate, after the $h,s$ dilation, gives

$$
\||t|P_v\|^2\le Cn_f\frac{h\rho^2}{sg},
\qquad
\Pr_{\varphi_b}\left\{|t|^2>C\frac{h\rho^2}{sg}(n_f+u)\right\}\le e^{-u},\qquad u\ge0.
\tag{40}
$$

The Gaussian tail follows by diagonalizing the position covariance and applying its exponential moment bound; the factor $n_f$ is retained. In particular a width estimate using one oscillator's variance would lose the rank dependence. The crude quadratic-curvature line estimate is also explicit:

$$
\|R_{\rm curv}P_v\|\le Cs\||t|^2P_v\|
\le Cn_fh\rho^2/g.
\tag{41}
$$

Since $N\asymp h^{-1/2}$, $s\asymp h^{-1/4}$, $k\le Ca^{-2}$ and $g\ge ca^3$, the compact-annulus bounds imply the following sufficient scales.

| Quantity | Bound |
| --- | --- |
| Frozen fast square gap | $\Delta_f\ge c h^{3/4}a^9$ |
| Normal connection in (34) | $C h^{1/2}a^{-13}$ |
| Cubic spin row and column in (39) | $C h^{1/2}a^{-4}$ |
| Quadratic curvature column in (41) | $C h^{1/2}a^{-11}$ |
| Accepted global Berry term $h\lvert A\rvert$ | $C h^{1/2}a^{-26}$ |
| Total Gaussian mean radius squared | $C h^{3/4}a^{-11}$ |

For example the normal connection is small relative to $\sqrt{\Delta_f}$ under the sufficient condition $a\gg h^{1/140}$. The spin row has the sufficient condition $a\gg h^{1/68}$, and the accepted global Berry estimate has $a\gg h^{1/244}$. These compare individual terms with the fast gap; they are not an estimate of the complete actual projected equation.

The ratio of the Gaussian mean squared radius in (40) to the observed radius squared $1/(s^2g^2)$ is at most $Cmhs/g\le Ch^{1/4}a^{-5}$. Hence $a\gg h^{1/20}$ places the full Gaussian well inside that observed tube, with its full dimension counted. Conversely, such an inclusion does not show that an arbitrary actual vector in the tube is close to the Gaussian.

At fixed positive $a$, the available improved squared connection and line-spin bounds are $O(h)$ and therefore do not give an upper bound at the smaller mass energy $h^{5/3}$. The exact equation (21) still contains the actual canonical slow charge, the weighted slow gradient in (27), and the unrestricted complement action of $\mathcal C_v$. Small scalar width alone controls none of their cancellations. The scalar frame solves the passage from a union of nearby block configurations to actual gapped physical channels, and (27), (34), (39) improve specific charge terms. A full fast-line capture estimate, its coupled slow energy, and a conclusion about the original positive point spectrum remain open.

The forty-eighth-batch [actual capture across a fixed gap](core-gap-capture.md) subsequently closes fast-line capture for every fixed $a>0$ in the stronger force-width frame. It retains the complete cubic spin operator, derivative and curvature remainders, and original Gauss law. Its first quantum estimate bounds the full fast and canonical slow forms by $O(hs)$; smooth fast filtering and Gaussian localization then give squared capture loss $O_a(s^{-1/2})$ and ordinary physical slow energy $O_a(h\sqrt s)=o(hs)$. These are fixed-$a$ asymptotic estimates, with constants depending on the rank and gap bounds. The slow energy remains above the original mass energy, and no internal point-spectrum atom or solution of the original spectral question follows from that transfer.
