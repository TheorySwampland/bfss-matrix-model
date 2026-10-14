# Perpendicular widening localization

Date: 2026-10-14. Batch: 042. The unit [ENTRY](../ENTRY.md) was reread fully. This note derives the localization consequence of the new covariant estimate in [perpendicular widening multiplier](perpendicular-widening-multiplier.md). The complete 45-coordinate operator and finite Clifford fiber are retained. No scalar stationary elimination or choice of a self-adjoint extension enters.

## Operator and supported estimate

Write the complete averaged expression as

$$
K=\frac12D^{\mathsf T}GD+V_4(s,b,q)+F_1(s)+F_r(b),
\qquad
G=\operatorname{diag}\!\left(I_5,\frac12I_{30},-\mu I_7,-\frac{3\mu}{2}I_3\right),
\quad q=(c,a).
\tag{1}
$$

All test functions belong to the inherited compact smooth domain: exact $K_0=\operatorname{Spin}(3)\times\operatorname{Spin}(6)$ covariance with its fixed finite-dimensional fiber representation, the prescribed charge-conjugation sign, and the prescribed half-return relation. Here $K_0$ denotes the compact group, whereas $K$ denotes the differential expression.

Let $\mathcal C$ be the 16-dimensional tripodal critical cone in the $b$ variables. For $b$ in its relative tubular neighborhood, define

$$
\beta=\pi(b),\qquad \delta=b-\beta,\qquad r=|b|,
\qquad z=P_-(\beta)\delta,
\tag{2}
$$

where $P_-$ is the rank-three negative Hessian projection. Set

$$
d_R=\varepsilon R^\alpha,
\qquad 0<\alpha\le\frac14,
\tag{3}
$$

with fixed sufficiently small $\varepsilon>0$. Constants below may depend on $\varepsilon$, $\alpha$, a fixed spectral bound $L$, and the fiber representation, but do not depend on $R$, on the profile, or on its momenta.

The widening multiplier estimate supplies, for compact supported $v$ in

$$
R\le r\le4R,
\qquad |\delta|^2+|s|^2+|q|^2\le d_R^2,
\qquad |\lambda|\le L,
\tag{4}
$$

the energy estimate

$$
\begin{aligned}
E_R(v)={}&\|r^{-1/2}P_-D_bv\|^2
+\|r^{1/2}zv\|^2+d_R^2\|r^{-3/2}Dv\|^2,\\
E_R(v)\ge{}&c\|v\|^2,\\
E_R(v)^{1/2}\le{}&C\left(\frac{d_R}{\sqrt R}+\frac1R\right)
\|(K-\lambda)v\|.
\end{aligned}
\tag{5}
$$

The shell permits replacement of $r$ by $R$ in the weights. For large $R$, $d_R\sqrt R\ge1$, so (5) gives the useful graph estimate

$$
\boxed{\quad
\frac{\sqrt R}{d_R}\|v\|
+\frac1R\|Dv\|
+\frac1{d_R}\|P_-D_bv\|
+\frac R{d_R}\|zv\|
\le C\|(K-\lambda)v\|.
\quad}
\tag{6}
$$

In particular, the endpoint width $d_R=\varepsilon R^{1/4}$ has a residual floor proportional to $R^{1/4}/\varepsilon$. This statement already allows all normal profiles and arbitrarily large momenta. Its hypothesis is support inside the tube.

## Invariant cutoff and exact cost

Choose fixed smooth scalar cutoff functions $\chi_{\mathrm r}$ and $\chi_{\mathrm n}$ with values in $[0,1]$. Require $\chi_{\mathrm r}$ to be supported in $(1,4)$ and equal to one on $[2,3]$, and require $\chi_{\mathrm n}$ to be supported in $[0,1)$ and equal to one on $[0,1/4]$. Define

$$
t(y)=|\delta(b)|^2+|s|^2+|q|^2,
\qquad
\chi_R(y)=\chi_{\mathrm r}(r/R)\chi_{\mathrm n}(t/d_R^2).
\tag{7}
$$

This cutoff preserves the compact-group covariance and inherited discrete symmetries. The cone is invariant under the relevant orthogonal transformations of the perpendicular index, including the half-return transformation. Thus scalar multiplication by $\chi_R$ preserves the stated compact test domain.

Let $\mathcal A_R$ be the closed collar where at least one derivative of $\chi_R$ is nonzero, enlarged slightly within (4). Define the cone-normal and radial derivatives by

$$
D_\perp u=(P_{N_\beta\mathcal C}D_bu,D_su,D_qu),
\qquad
D_{\mathrm r}u=n_\beta\cdot D_bu,
\qquad n_\beta=\frac\beta{|\beta|}.
\tag{8}
$$

The nearest-point relation gives exact identities

$$
\nabla_b|\delta|^2=2\delta\in N_\beta\mathcal C,
\qquad
\nabla_b r=\frac{|\beta|}{r}n_\beta+\frac\delta r.
\tag{9}
$$

Consequently the cutoff gradient has no derivative component tangent to the compact-group orbit. On its collar,

$$
|G\nabla\chi_R\cdot Du|
\le C\left(d_R^{-1}|D_\perp u|+R^{-1}|D_{\mathrm r}u|\right),
\qquad
|\Delta_G\chi_R|\le C(d_R^{-2}+R^{-2}).
\tag{10}
$$

For the first estimate the additional radial-cutoff coefficient $d_R/R^2$ multiplying a normal derivative is bounded by $C/d_R$. The Hessian of the squared distance is uniformly bounded in the relative tubular neighborhood, which proves the second estimate. These estimates concern the actual flat ambient derivatives; no coordinate Jacobian or frame approximation is being omitted.

Scalar multiplication commutes with both $V_4$ and the complete Clifford expression. Hence the commutator is exactly

$$
[K,\chi_R]u=-iG\nabla\chi_R\cdot Du-\frac12(\Delta_G\chi_R)u.
\tag{11}
$$

Put

$$
N_R(u)=\|1_{\mathcal A_R}D_\perp u\|,
\qquad T_R(u)=\|1_{\mathcal A_R}D_{\mathrm r}u\|,
\qquad M_R(u)=\|1_{\mathcal A_R}u\|.
\tag{12}
$$

The exact localization cost is therefore

$$
\boxed{\quad
\|[K,\chi_R]u\|
\le C\left[
\frac{N_R(u)}{d_R}+\frac{T_R(u)}R
+(d_R^{-2}+R^{-2})M_R(u)
\right].
\quad}
\tag{13}
$$

In particular, the cost cannot in general be bounded by the collar's $L^2$ mass alone.

## Consequence for a global approximate eigenvector

For an arbitrary compact smooth covariant $u$, write $f=(K-\lambda)u$. Apply (6) to $v=\chi_Ru$, using

$$
(K-\lambda)(\chi_Ru)=\chi_Rf+[K,\chi_R]u.
$$

This proves the complete localized graph estimate

$$
\begin{aligned}
&\frac{\sqrt R}{d_R}\|\chi_Ru\|
+\frac1R\|D(\chi_Ru)\|
+\frac1{d_R}\|P_-D_b(\chi_Ru)\|
+\frac R{d_R}\|z\chi_Ru\|\\
&\hspace{1cm}\le C\left[
\|f\|+\frac{N_R(u)}{d_R}+\frac{T_R(u)}R
+(d_R^{-2}+R^{-2})M_R(u)
\right].
\end{aligned}
\tag{14}
$$

In particular,

$$
\begin{aligned}
\|\chi_Ru\|\le C\bigg[
&\frac{d_R}{\sqrt R}\|f\|
+\frac{N_R(u)}{\sqrt R}
+\frac{d_R T_R(u)}{R^{3/2}}\\
&+\left(\frac1{d_R\sqrt R}+\frac{d_R}{R^{5/2}}\right)M_R(u)
\bigg].
\end{aligned}
\tag{15}
$$

Suppose $\|u_j\|=1$, $\lambda_j$ stays bounded, $\|(K-\lambda_j)u_j\|\to0$, and $R_j\to\infty$. A fixed positive fraction of the norm in the inner widening tube forces

$$
\liminf_j\|\chi_{R_j}u_j\|>0
\quad\Longrightarrow\quad
N_{R_j}(u_j)+\frac{d_{R_j}}{R_j}T_{R_j}(u_j)
\ge c\sqrt{R_j}
\tag{16}
$$

for all sufficiently large $j$. The residual and the scalar collar term in (15) tend to zero at the relevant scale. If the normal collar derivative is $o(\sqrt{R_j})$, then the radial collar derivative must instead be at least of order $R_j^{3/2}/d_{R_j}$. Conversely,

$$
N_{R_j}(u_j)=o(\sqrt{R_j}),
\qquad
T_{R_j}(u_j)=o(R_j^{3/2}/d_{R_j})
\quad\Longrightarrow\quad
\|\chi_{R_j}u_j\|\to0.
\tag{17}
$$

At the maximal proven width, the two derivative thresholds are $R_j^{1/2}$ and $\varepsilon^{-1}R_j^{5/4}$, respectively.

## Scope

The new supported gap rules out real approximate eigenvectors confined to the entire exterior tube $|\delta|+|(s,c,a)|=O(\varepsilon r^{1/4})$, including varying profiles and unrestricted radial support. Equations (13)–(17) specify what is additionally needed to use that result on a localized part of an arbitrary global candidate.

The condition $\|(1-\chi_R)u\|\to0$ alone supplies no control of $N_R$ or $T_R$. Small-amplitude tails can carry large derivatives and can cancel the supported residual through (11). Thus this note neither proves a global gap for the inherited minimal operator nor constructs an approximate eigenvector. The remaining question includes such collar flux, wider tubes, and configurations where the negative-kinetic coordinates are comparable to $|b|$.

All displayed localization statements are first proved on the actual compact test domain. They pass to graph limits when the displayed collar derivatives converge. No assertion that an arbitrary scalar cutoff preserves the unrestricted minimal graph domain is needed: an approximate-point sequence for that domain can first be approximated in its graph norm by compact test vectors, after which (14) applies directly.
