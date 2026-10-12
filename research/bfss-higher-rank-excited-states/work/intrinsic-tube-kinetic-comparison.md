# Intrinsic tube kinetic comparison

This is a forward derivation of the physical kinetic comparison needed for the SU(3) $2+1$ complement estimate. It uses the intrinsic slice in [positive-energy-projection.md](positive-energy-projection.md) and the gauge-equivariant differential identity in the accepted [fast analysis](../input/openai/threshold-bound-state/sections/04-fast-analysis.tex). All coordinates and momenta below are physical, before oscillator rescaling. No occupation or Schur estimate is asserted here.

## Coordinate

Use the trace metric, write $b=c_{\mathrm{block}}+B$, and let $c\in\mathbb R^9$ be the difference between the rank-two and singleton centers. Set $r=|c|\asymp R$, $e=c/r$. The fast coordinate is $Y\in e^\perp\otimes\mathfrak n$, where $\dim_{\mathbb R}\mathfrak n=4$. A local orthonormal frame $L(c)$ gives $Y=L(c)u$. The only moving-frame dependence is on the center $c$, not the internal block $B$.

On a fixed finite cover of the center sphere, all derivatives of $L$ have their homogeneous bounds. Suppose $|B|\le\delta_0R$, with $\delta_0$ sufficiently small and fixed, and $|Y|\le L=o(R)$. Bounds are uniform on a center annulus and on this entire internal range.

In the ambient orthogonal decomposition into slow, transverse-fast, and longitudinal-fast components, the differential of the orbit–slice map is

$$
M=
\begin{pmatrix}
I&0&\mathcal A\\
C_t&I&D\\
C_\ell&0&K
\end{pmatrix},
\qquad
\mathcal A w=[w,Y],\quad
Kw=[w,b_e],\quad
Dw=\Pi_{e^\perp}[w,b].
\tag{1}
$$

Here $C_t v=L^*(dL[v])u$ and

$$
C_\ell v=-\sum_iY_i\,de_i[v]
=-r^{-1}\sum_iY_i\,dc_i[v].
\tag{2}
$$

Consequently,

$$
\|\mathcal A\|\le C|Y|,\qquad
\|C_t\|+\|C_\ell\|\le C|Y|/R,\qquad
\|K^{-1}\|\le C/R,\qquad
\|D\|\le C|B|.
\tag{3}
$$

Both $C_t$ and $C_\ell$ vanish on internal variations $v=\delta B$. The bound on $D$ is the crucial distinction: $D/R$ can be of size $\delta_0$, even at $Y=0$. It is generally incorrect to call every slow/fast metric correction $O(Y/R)$.

## Exact momentum

Let $f$ be the slice restriction of a smooth compactly supported gauge-equivariant physical state, with density $j$. Let $\xi_s,\xi_t,\xi_\ell$ denote the corresponding orthogonal components of the ambient momentum acting on the state. The transpose of (1) gives the exact first-order identities

$$
p_bf=\xi_s+C_t^*\xi_t+C_\ell^*\xi_\ell,
\qquad p_uf=\xi_t,
\qquad
Sf=\mathcal A^*\xi_s+D^*\xi_t+K^*\xi_\ell.
\tag{4}
$$

The last identity is gauge equivariance. In the convention of the accepted source,

$$
S(w)=-\frac i2\theta^t\operatorname{ad}(w)\theta,
\qquad \|S(w)\|\le C|w|.
\tag{5}
$$

Put

$$
H=K-C_\ell\mathcal A,
\qquad \widetilde D=D-C_t\mathcal A.
$$

Then $H^{-1}=O(R^{-1})$ and the exact solution is

$$
\begin{aligned}
\xi_t&=p_uf,\\
\xi_\ell&=H^{-*}\bigl(Sf-\mathcal A^*p_bf-\widetilde D^*p_uf\bigr),\\
\xi_s&=p_bf-C_t^*p_uf-C_\ell^*\xi_\ell.
\end{aligned}
\tag{6}
$$

In particular the longitudinal term contains a coefficient $O(B/R)$ multiplying $p_u$. Its spin multiplier has size $O(R^{-1})$, and the induced slow spin multiplier has size $O(|Y|R^{-2})$. Splitting those multipliers from the derivative terms by Young's inequality would incur at worst $C/(\tau R^2)$, with the usual accompanying factor $1-\tau$ on principal squares. Such a split is unnecessary for the lower estimate below.

The physical kinetic energy is exactly

$$
q_{\mathrm{kin}}(f)
=\frac12\int j\left(|\xi_s|^2+|\xi_t|^2+|\xi_\ell|^2\right)\,db\,du,
\tag{7}
$$

up to the fixed orbit-volume normalization absorbed into $f$.

## Lower comparison

The first two identities in (4) alone imply

$$
|\xi_s|^2+|\xi_\ell|^2
\ge
\frac{|p_bf-C_t^*p_uf|^2}{1+\|C_\ell\|^2}.
\tag{8}
$$

This keeps the entire longitudinal square available for Cauchy–Schwarz, including its gauge spin contribution. Therefore no negative fermion multiplier is introduced. In particular the potentially non-small coefficient $D/R$ drops out of the lower bound entirely.

Choose $0<\varepsilon\le1/2$ with

$$
C L^2/R^2\le\varepsilon/2.
\tag{9}
$$

Applying $|a-b|^2\ge(1-\varepsilon/2)|a|^2-(2/\varepsilon)|b|^2$ in (8) gives

$$
q_{\mathrm{kin}}(f)
\ge
(1-\varepsilon)T_{b,j}(f)
+\left(1-\frac{C L^2}{\varepsilon R^2}\right)T_{u,j}(f),
\tag{10}
$$

where $T_{a,j}(f)=\frac12\int j|p_af|^2$. Constants in (9) and (10) may be enlarged independently. For a useful positive fast coefficient choose $CL^2/(\varepsilon R^2)<1$.

There is a stronger version. Since $C_t$ and $C_\ell$ annihilate internal $B$ directions, (4) gives $p_Bf=\xi_{s,B}$ exactly. Applying (8) only to center directions yields

$$
q_{\mathrm{kin}}(f)
\ge
T_{B,j}(f)+(1-\varepsilon)T_{c,j}(f)
+\left(1-\frac{C L^2}{\varepsilon R^2}\right)T_{u,j}(f).
\tag{11}
$$

The center kinetic norm here has the trace-metric normalization; for $b_{\mathrm{center}}=\operatorname{diag}(c/3,c/3,-2c/3)$ its metric is $(2/3)|dc|^2$.

The internal differential expression can thus be recombined with its internal potential and Yukawa term without a kinetic coefficient loss. This does not, by itself, prove positivity of a physical SU(2) Hamiltonian on the full slice state: before scalar extraction the fast modes can carry SU(2) gauge charge, so the slow factor alone need not satisfy the SU(2) Gauss law.

## Density

The determinant of (1) is exact:

$$
j=|\det_{\mathfrak n}(K-C_\ell\mathcal A)|.
\tag{12}
$$

For an explicit matrix formula write

$$
b_i=\operatorname{diag}(a_iI_2+B_i,-2a_i),\qquad c_i=3a_i,
\qquad
Y_i=\begin{pmatrix}0&y_i\\y_i^\dagger&0\end{pmatrix}.
$$

An anti-Hermitian gauge generator is represented by
$w=\left(\begin{smallmatrix}0&\zeta\\-\zeta^\dagger&0\end{smallmatrix}\right)$.
Then

$$
K\zeta=-(rI_2+B_e)\zeta,
\qquad
(C_\ell\mathcal A)\zeta
=-\frac3r\sum_i y_i\operatorname{Re}(y_i^\dagger\zeta),
$$

so, up to the same fixed orbit-volume constant,

$$
j=\det_{\mathbb R}\left[
rI_2+B_e-\frac3r\sum_i y_i\operatorname{Re}(y_i^\dagger\,\cdot)
\right].
\tag{13}
$$

The real $4\times4$ matrix inside the determinant is positive for $\delta_0$ and $|Y|/R$ small. At $Y=0$, if $B_e$ has eigenvalues $\pm\beta_e$, then $j=(r^2-\beta_e^2)^2$.

Homogeneity and evenness in $Y$ give, with $\ell=\log j$,

$$
\begin{aligned}
|\partial_b\ell|&\le C/R,
&|\partial_u\ell|&\le C|Y|/R^2,\\
|\partial_b^2\ell|&\le C/R^2,
&|\partial_b\partial_u\ell|&\le C|Y|/R^3,
&|\partial_u^2\ell|&\le C/R^2.
\end{aligned}
\tag{14}
$$

The sharper internal bound is
$|\partial_B\ell|\le C(|B|/R^2+|Y|^2/R^3)$, although it is not needed here. Growing absolute internal size $|B|\le\delta_0R$ therefore causes no density loss larger than $O(R^{-2})$.

Set $\psi=j^{1/2}f$, including the fixed orbit-volume normalization. For either constant-coefficient coordinate block $a=b,u,B,c$, integration by parts gives exactly

$$
T_{a,j}(f)
=T_a(\psi)+\int
\left(\frac18|\partial_a\ell|^2+
\frac14\Delta_a\ell\right)|\psi|^2\,db\,du.
\tag{15}
$$

The trace-metric inverse is understood in the center derivatives. Each scalar multiplier in (15) is $O(R^{-2})$. Apply (15) separately to the already established lower bound (10) or (11); their coefficients are fixed numbers in $[0,1]$. One obtains

$$
\boxed{
q_{\mathrm{kin}}(\psi)
\ge
T_B(\psi)+(1-\varepsilon)T_c(\psi)
+\left(1-\frac{CL^2}{\varepsilon R^2}\right)T_u(\psi)
-\frac C{R^2}\|\psi\|^2.
}
\tag{16}
$$

Replacing $T_B+(1-\varepsilon)T_c$ by $(1-\varepsilon)T_b$ gives the requested weaker comparison. The density error does not need an additional $\varepsilon^{-1}$ factor. Equations (10)–(16) extend from compactly supported smooth equivariant functions to the relevant local form domain by approximation.

## Frame and scale

The raw $p_b$ in these formulas means differentiation in a chosen local transverse frame. The implementation used here is a fixed finite angular cover and a physical IMS partition. No global tensor-product trivialization or identification with a canonical horizontal kinetic operator is required.

For explicit patching choose a finite smooth partition $\sum_\alpha\vartheta_\alpha(e)^2=1$ subordinate to transverse frame charts. The physical derivative of the intrinsic $e(X)$ is $O(R^{-1})$ on the tube: this follows either by differentiating the nondegenerate maximizing-projector equation or directly by inverting (1). Hence kinetic IMS gives

$$
q_{\mathrm{kin}}(\psi)
=\sum_\alpha q_{\mathrm{kin}}(\vartheta_\alpha\psi)
-O(R^{-2})\|\psi\|^2.
\tag{17}
$$

Apply (16) separately to each $\vartheta_\alpha\psi$ and sum. The internal and fast energies glue exactly because the partition and transition frames depend only on $c$. Internal multiplication terms and intrinsic scalar fast operators glue for the same reason. The center contribution can be retained explicitly as the nonnegative sum $\sum_\alpha T_{c,\alpha}(\vartheta_\alpha\psi)$ or discarded when only the complementary lower gap is needed. No equality between this sum and an independently defined global horizontal kinetic operator is asserted or needed. Thus the global lower estimate follows directly from (17), with another $CR^{-2}$ scalar cost.

Individual $\vartheta_\alpha\psi$ are not angular-isotypic even when $\psi$ is. One must sum the local frame estimates and remove this artificial partition from the internal and fast terms before using an angular spectral restriction. The globally equivariant scalar ground section, covariant fast line, and invariant radial cutoff are defined independently of the frame partition. Thus the relevant angular or complement condition is imposed on the original global state after the frame sum. No claim that a noninvariant local frame cutoff preserves the chosen angular sector is needed.

For a physical tube radius $L=R^a$ with any $a<1$, choose $\varepsilon=R^{-b}$ with $0<b<2-2a$. Then the slow coefficient tends to one and the fast coefficient loss is $O(R^{2a+b-2})=o(1)$, while the zeroth-order density error is $O(R^{-2})$. In particular every proposed $a<2/3$ is admissible for this kinetic lemma; for that range the uniform choice $b=1/3$ gives a loss $O(R^{2a-5/3})=o(1)$. Any more restrictive cutoff exponent must come from another part of the complement argument, not this metric estimate.

## Fixed-radius domain preservation

The following applies to a compactly truncated smooth even covariant fast line; the statement is at each fixed $R$, so its constants need not be uniform in $R$. Work in a proper compact center annulus and intrinsic tube, and let $\chi_{\mathrm{cov}}(b,Y)$ be its normalized section in physical coordinates. It may depend on both $B$ and $c$. Choose a smooth invariant radial cutoff $\rho_b(Y)$ supported strictly inside the collar $|Y|<\delta r$, equal to one on a neighborhood of the fast origin. Define

$$
u(b,Y)=\frac{\rho_b(Y)\chi_{\mathrm{cov}}(b,Y)}{\|\rho_b(\cdot)\chi_{\mathrm{cov}}(b,\cdot)\|_f},
\qquad
(P\psi)(b,Y)=u(b,Y)\int u(b,Z)^*\psi(b,Z)\,dZ.
\tag{18}
$$

The denominator is positive and smooth on the fixed compact annulus; positivity follows from the nonzero Gaussian ground profile and is retained for its smooth covariant deformation on the prescribed small tube. All first derivatives of the cutoff section, including its $B$ derivatives, are bounded at fixed $R$. A cutoff of the form $\rho(Y/L(b))$ is permitted whenever its support remains strictly inside the collar. The scalar construction $\chi_{\mathrm{cov}}(b,Y)=\chi_0(c,Y)$ is a special case. The same argument applies without normalization to $\rho P_{\mathrm{cov}}\rho$ or $\rho P_0\rho$.

On this fixed compact set, the physical charge has smooth bounded coefficients and smooth bounded potential, and its local first-order elliptic estimate controls the ordinary $H^1$ norm by its graph norm after localization. This is the local ellipticity and smoothing step already used in the proof of the accepted fast-projection lemma. The smooth positive slice density and smooth slice diffeomorphism transfer this fixed-$R$ statement to slice coordinates.

The fiber kernel in (18) and its first parameter derivatives are smooth and compactly supported in both fast variables. Differentiating under the integral therefore shows

$$
\|P\psi\|_{H^1}\le C_R\|\psi\|_{H^1}.
\tag{19}
$$

Here the slow derivative contains $P\partial_b\psi$ plus bounded fiber maps involving $\partial_bu$; the latter include both internal and center derivatives. Fast derivatives differentiate the output $u$. The operator retains the input slow support and gives compact output fast support. Its covariance preserves $K_0$ equivariance, and the reconstructed physical field is smooth across the associated orbit bundle. If the covariant line and cutoffs intertwine Spin(9), it also preserves the global angular sector. No scalar-center restriction on the line is used in this domain argument.

Take a smooth compactly supported equivariant core approximation to a localized charge-domain vector, using a slightly larger fixed compact subchart. Local ellipticity makes that approximation converge in $H^1$. Equation (19) makes its images converge in $H^1$, hence in the physical charge graph norm. Those images are again smooth compactly supported equivariant physical fields. Thus the normalized cutoff projection $P$ onto the even covariant line, and $1-P$, preserve the localized minimal charge domain. Multiplication by any smooth compact cutoff does as well.

This argument proves fixed-$R$ domain membership, not a uniform graph-norm estimate in $R$. An untruncated Gaussian projection has noncompact fast output and requires a separate extension beyond the intrinsic tube; that different domain claim is not used here.
