# Quantitative nested-current control on the native source

## Result

The nested-current algebra yields an actual first-order estimate on the original Dirichlet domain, with no higher-energy premise and no rank loss. For an isotropic positive reference $b>0$, the full matrix counterterm satisfies $\langle T_b\rangle\le913(R_s+s^2K_y)$, where $R_s$ is the shifted-square energy and $K_y$ is the original component kinetic form. The estimate remains uniform when a fraction of that kinetic energy is reserved.

The same algebra gives the stronger multiplication inequality $\sum_a(\sqrt b\,y_a+M_a)^2\ge T_b/325$. This is relative current uncertainty on the complete Fock module. It does not assert an additive gap in the square or select an instantaneous fermion level. Combined with the original kinetic energy, it gives a stated zero-point and kinetic tradeoff while preserving the full induced current matrix.

On the actual small-form source, the kinetic cost is explicitly controlled by the original form and fermion norm. That available estimate remains of order one, so it does not by itself close the scalar well. A precise sufficient condition for converting the bound into relative shifted-square coercivity is given below. No new source projection is used, and its original Gram and covariance remain unchanged.

These batch-86 results are pending independent review. The [exact operator square](core-component-operator-square.md) is accepted unchanged. The complementary [component singlet depletion](core-component-singlet-depletion.md) addresses actual source mass in the annihilator sector; it is separate from the kinetic-relative condition here.

## Current and contracted curvature

Keep the original complete Fock module and current normalization:

$$
h=d^{-1},\qquad d=N^2-1,\qquad \delta=(Nd)^{-1/2},
\qquad M_a=\frac{J_a}{2\sqrt b},\qquad
T_b=\sum_aM_a^2,\qquad b>0.
\tag{1}
$$

For $0\le s\le1$, set

$$
\begin{gathered}
A_a=s h\partial_{y_a}+\sqrt b\,y_a+M_a,
\qquad F_{ab}=[A_a,A_b]=[M_a,M_b]
=\frac{i\delta^2}{b}f_{ab}^{\ \ c}K_c,\\
\boxed{\sum_a[A_a,F_{ab}]=\frac{2h}{b}M_b.}
\end{gathered}
\tag{2}
$$

The contracted identity follows from the accepted algebra $[J_a,J_b]=4i\delta^2f_{ab}^{\ c}K_c$ and $[K_a,J_b]=if_{ab}^{\ c}J_c$. In particular $\sum_a[J_a,[J_a,J_b]]=8hJ_b$. The $h$ in (2) comes from the native current normalization and is independent of $s$.

Although each $F_{ab}$ is anti-Hermitian, the block matrix $F=(F_{ab})$ on complexified color space tensored with Fock space is self-adjoint, since also $F_{ba}=-F_{ab}$. Define

$$
c_N=\frac bh\|F\|_{\rm op},\qquad
F=-\frac{\delta^2}{b}\sum_cD_c\otimes K_c,
\qquad (D_c)_{ab}=-if_{ab}^{\ \ c}.
\tag{3}
$$

It is the norm of this entire color block, rather than the sum of individual current norms, that controls the following argument.

## A rank-independent curvature block

The full color module is $\Lambda(\mathbb C^8\otimes\mathfrak{sl}_N)$. Every dominant highest weight $\lambda$ occurring in it is dominated by $16\rho$, so $-8(N-1)\le\lambda_i\le8(N-1)$ in trace-zero coordinates. The elementary fundamental tensor decomposition adds a box in an allowed row $i$, giving $\nu=\lambda+e_i-N^{-1}\mathbf1$. The Casimir coupling eigenvalues are therefore

$$
\frac{c(\nu)-c(\lambda)-c(\omega_1)}2
=\lambda_i+1-i,
\qquad
\text{dual fundamental: }-\lambda_i+i-N.
\tag{4}
$$

Both have absolute value at most $9(N-1)$. The adjoint module embeds in fundamental times dual fundamental, and its generator is the sum of their generators. The triangle inequality consequently gives

$$
\boxed{
\left\|\sum_cD_c\otimes K_c\right\|\le18(N-1),
\qquad c_N\le\frac{18(N-1)}N<18.}
\tag{5}
$$

This bound holds on every irreducible summand and hence the entire Fock module. The representation calculation is a norm estimate, not a restriction of the physical fermion space.

## First-order estimate on the actual domain

Let $u$ lie initially in the original compact Dirichlet core, with all retained and auxiliary variables integrated as well if present. Write

$$
\mathfrak t=\langle u,T_bu\rangle,
\qquad \mathfrak r=\sum_a\|A_au\|^2,
\qquad \mathfrak k=s^2h^2\|\nabla_yu\|^2,
\qquad \mathfrak f=\sum_{a,b}\|F_{ab}u\|^2.
\tag{6}
$$

Antisymmetry in $a,b$ and one integration by parts give

$$
\begin{aligned}
\mathfrak f
&=2\operatorname{Re}\sum_{a,b}
\langle A_a^*F_{ab}u,A_bu\rangle\\
&=2\operatorname{Re}\sum_{a,b}
\langle F_{ab}A_a^*u,A_bu\rangle
+\frac{4h}{b}\operatorname{Re}\sum_b\langle M_bu,A_bu\rangle.
\end{aligned}
\tag{7}
$$

Since $A_a^*=A_a-2sh\partial_{y_a}$, the norm of its column applied to $u$ is at most $\sqrt{\mathfrak r}+2\sqrt{\mathfrak k}$. Thus

$$
\mathfrak f\le\frac{2c_Nh}{b}
\left(\sqrt{\mathfrak r}+2\sqrt{\mathfrak k}\right)\sqrt{\mathfrak r}
+\frac{4h}{b}\sqrt{\mathfrak t\mathfrak r}.
\tag{8}
$$

For the second integration, introduce the matrix columns

$$
V_a=\sum_bF_{ab}M_b,\qquad
U_a=\sum_bM_bF_{ab}=V_a-\frac{2h}{b}M_a,
\qquad
\|Vu\|\le\frac{c_Nh}{b}\sqrt{\mathfrak t},\quad
\|Uu\|\le\frac{(c_N+2)h}{b}\sqrt{\mathfrak t}.
\tag{9}
$$

Pair (2) with $M_bu$, sum, and integrate once by parts. The exact real identity is

$$
\mathfrak t=\frac{b}{2h}
\left[\mathfrak f+
\operatorname{Re}\sum_a
\left(\langle A_a^*u,U_au\rangle+
\langle A_au,V_au\rangle\right)\right].
\tag{10}
$$

Combining (8)–(10) proves the quantitative interpolation

$$
\boxed{
\mathfrak t\le
c_N\mathfrak r+2c_N\sqrt{\mathfrak r\mathfrak k}
+(c_N+3)\sqrt{\mathfrak t\mathfrak r}
+(c_N+2)\sqrt{\mathfrak t\mathfrak k}.}
\tag{11}
$$

There is no second derivative of the final vector on the right. The first two terms are at most $2c_N(\mathfrak r+\mathfrak k)$. Apply Cauchy–Schwarz and Young to the other two terms, then use (5), to obtain

$$
\boxed{
\langle u,T_bu\rangle
\le(2c_N^2+14c_N+13)(\mathfrak r+\mathfrak k)
\le913\left[R_s[u]+s^2K_y[u]\right],
\quad K_y[u]=h^2\|\nabla_yu\|^2.}
\tag{12}
$$

All integrations are on the actual compact core, so no native boundary was enlarged. Every term in the final inequality is continuous in the first-order Dirichlet form norm on a bounded native domain, and (12) extends by closure. The estimate is uniform in rank and in $s$, including $s=0$. No higher-energy bound for the source is being inferred from its form energy.

## Pointwise relative current uncertainty

There is a shorter consequence with a better constant when no derivative is retained. For a normalized Fock vector $v$, put $m_a=\langle v,M_av\rangle$ and $\mathcal V=\sum_a\|(M_a-m_a)v\|^2$. Taking the expectation of (2), whose scalar derivative and coordinate terms commute with $F$, gives

$$
\frac{2h}{b}m_b
=2\operatorname{Re}\sum_a
\langle(M_a-m_a)v,F_{ab}v\rangle,
\qquad |m|\le c_N\sqrt{\mathcal V}.
\tag{13}
$$

For the last bound, contract against any real unit vector in index $b$ and use the block norm in (3). Consequently $\langle T_b\rangle=\mathcal V+|m|^2\le(1+c_N^2)\mathcal V$. For every real shift $q$, the sum $\sum_a\|(M_a+q_a)v\|^2$ equals $\mathcal V+|m+q|^2$. This proves the full-Fock multiplication inequality

$$
\boxed{
\sum_a(\sqrt b\,y_a+M_a)^2
\ge\frac{1}{1+c_N^2}T_b
\ge\frac1{325}T_b.}
\tag{14}
$$

It is an actual relative improvement of the operator square, without a kinetic or source premise. The simultaneous half-color singlet sector has $T_b=0$, so (14) is consistent with the exact annihilator kernel. By itself it supplies no oscillator zero-point contribution; that requires retaining the kinetic form.

## Native kinetic and zero-point tradeoff

The isotropic $b$ is only a reference. Every soft mode of the actual $B_\xi$ remains in the following exact component identity:

$$
H_y:=-h^2\Delta_y+y^TB_\xi y+J\cdot y
=(1-s^2)K_y+R_s+s\sqrt b-T_b
+y^T(B_\xi-bI)y.
\tag{15}
$$

The scalar zero-point coefficient is $sh\operatorname{Tr}(\sqrt bI)=s\sqrt b$. In a full native form, all retained kinetic terms, $2U_8$, $2\Phi(0,\xi)$ and auxiliary terms are added unchanged. Use a fraction $0\le\theta\le1$ of (12) in (15). If $(1+\theta)s^2\le1$, this yields the honest form comparison

$$
\boxed{
H_y\ge[1-(1+\theta)s^2]K_y
+(1-\theta)R_s+s\sqrt b
-\left(1-\frac\theta{913}\right)T_b
+y^T(B_\xi-bI)y.}
\tag{16}
$$

For instance $\theta=1$, $s=1/\sqrt2$ retains the scalar term $\sqrt{b/2}$ and reduces the matrix counterterm coefficient to $912/913$. The negative part of $B_\xi-bI$ has not been omitted. On a bounded fiber it may be bounded by its actual radius at an additional displayed cost, or retained as in (16). This quantitative improvement is small and is not claimed to make the total native form positive at the needed rate. The current matrix has never been replaced by a scalar variance bound.

## Actual source consequence and sufficient condition

Let the established bounded-domain source satisfy

$$
\|X\|\le1,\qquad G_X=X^*X\ge aI,
\qquad q_D[Xf]\le e_N\|f\|^2,
\qquad e_N=O(hN^{-4/3}),\qquad |x|\le R_{\rm nat}.
\tag{17}
$$

All source quantities below are positive forms on its original source space. The original bosonic potential is nonnegative, and the accepted complete fermion bound is $\|\Phi(x)\|\le4\sqrt2|x|$. Therefore its actual component kinetic form obeys

$$
\boxed{
K_{y,X}:=X^*K_yX
\le e_NI+8\sqrt2R_{\rm nat}G_X
\le\left(\frac{e_N}{a}+8\sqrt2R_{\rm nat}\right)G_X.}
\tag{18}
$$

No small individual kinetic energy follows merely from the small full form. Apply (12) to $Xf$ and write $T_X=X^*T_bX$, $R_{s,X}=X^*R_sX$. This gives the proved source statement

$$
\boxed{
T_X\le913R_{s,X}
+913s^2\left[e_NI+8\sqrt2R_{\rm nat}G_X\right].}
\tag{19}
$$

Neither $X$ nor any observation of it has been changed. In particular its original Gram and complete covariance are retained. Equation (19) is the actual source consequence available from the stated energy data, with its remaining order-one kinetic allowance explicit.

A useful sufficient condition for stronger relative control is now precise. If an additional source estimate gives $K_{y,X}\le\eta T_X$ with $s^2\eta<1/913$, then

$$
\boxed{
R_{s,X}\ge\left(\frac1{913}-s^2\eta\right)T_X.}
\tag{20}
$$

For example, a proved lower bound $T_X\ge\tau G_X$ would permit $\eta=(e_N/a+8\sqrt2R_{\rm nat})/\tau$ by (18); the corresponding condition is $\tau>913s^2(e_N/a+8\sqrt2R_{\rm nat})$. Neither such a lower counterterm bound nor a sharper kinetic-relative estimate is supplied by the current calculation. The companion depletion of the annihilator sector is actual source information, but it does not by itself turn the order-one allowance in (18) into a small kinetic cost.

## Scope and provenance

The nested-current interface has now been converted into a rank-independent first-order inequality and a stronger pointwise relative current bound. The explicit comparison retains the actual boundary, soft color modes, full Fock counterterm, original source covariance and retained-coordinate kinetic terms. It does not rely on a hypothetical higher-energy gap. The remaining limitation is quantitative: the available native source bound leaves the kinetic allowance in (19), and the zero-point tradeoff in (16) has not overcome the complete scalar-well obstruction.

The own-unit entry was reread in full. A focused helper derived the two integrations and the multiplication estimate; the complete derivation was read, and the finite-weight block norm was developed in the same calculation. No other research unit, forum, partner material, AGENTS2.md, numerical spectrum or unchanged certificate rerun was used. No old file, metadata or commit was changed.
