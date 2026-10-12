# Actual transport of the selected kernel witness

The twentieth-batch [complete radial form](selected-radial-form.md) supersedes this note's restriction to the pure $K_8$ witness for exact-kernel exclusion. It gives the complete derivative Gram, Hermitian connection, normal cubic lower bound, and a finite matrix-polynomial argument for all actual selected rows. Its quantitative derivative estimate still retains a rank-dependent fermion norm; the mass-scale coercivity problem remains open.

Status: the specific pure degree-eight row witness in [the selected core bound, equations (30)--(33)](selected-core-bound.md) cannot agree with the actual BFSS commutant rows of a nonzero rotation-singlet zero state on an open configuration region. Its two-form rows force an exact radial matrix evolution, whereas its three-form rows require a fixed finite matrix spectrum to follow a scalar cubic in the radius. The first prolongation is given below with an explicit residual. This excludes that particular exact witness, not the complete joint kernel of the selected maps. No quantitative selected-energy bound at order $N^{-1}$ follows. Written 2026-10-12; this is a new derivation without a separate independent review.

## Actual commutant row

Use the real color bracket, charge normalization, and polar transform of [the selected charge cancellation](selected-charge-cancellation.md). Let

$$
d=N^2-1,\qquad D=9d,\qquad
\Phi(r,n)=r^{(D-1)/2}\Omega(rn),\qquad
C_\alpha(n)=\frac{\sqrt2}{r}c_\alpha(X),\qquad n=X/r.
\tag{1}
$$

The actual zero state obeys $Q_\alpha\Omega=0$, the Gauss constraint, and $J_{ij}\Omega=0$. The radial Clifford generators satisfy $\{C_\alpha,C_\beta\}=2\delta_{\alpha\beta}$. All identities below are local on $r>0$ and also hold distributionally on compact annuli. No division by a slice Schmidt coefficient is used.

Let $\mathbb E$ be the Clifford twirl from [the selected Clifford trial, equations (36)--(38)](selected-clifford-trial.md), and set

$$
D_{\alpha\beta}=\frac12\mathbb E\{\widetilde Q_\alpha,C_\beta\},
\qquad
D_{\alpha\alpha}=-\frac{i}{\sqrt2}\partial_r.
\tag{2}
$$

For increasing two- or three-index sets $I$, use the real antisymmetric matrices $\gamma^I$, normalized by $\operatorname{Tr}((\gamma^I)^t\gamma^J)=16\delta_{IJ}$. Define

$$
\begin{aligned}
Z_I&=C^t\gamma^I C, &
F_I&=\sum_A(\theta^A)^t\gamma^I\theta^A,\\
H_I&=i\mathbb E(F_I), &
R_{ij}&=\frac i8Z_{ij},\\
\mathcal J_{ij}&=J_{ij}-R_{ij}, &
\tau_{ijk}(X)&=\langle[X_i,X_j],X_k\rangle.
\end{aligned}
\tag{3}
$$

The operators $H_I$ are Hermitian multipliers in the Clifford commutant. They are the quadratic fermion operators with both coefficient legs perpendicular to the radial Clifford subspace. In particular, they commute with every $C_\alpha$ and $R_{ij}$. Every coefficient $C_\alpha$, $R_{ij}$, and $H_I$ depends on $n$ alone. Useful pointwise bounds are

$$
\|H_I\|\leq8d,\qquad
\|Z_I\|\leq16,\qquad
\|R_{ij}\|\leq2,\qquad
\sum_{i<j}R_{ij}^2=18I.
\tag{4}
$$

The last identity is the common Spin(9) quadratic Casimir on the radial Clifford branches $44$, $84$, and $128$.

The actual off-diagonal commutant row is

$$
\boxed{
D_{\alpha\beta}
=\frac1{\sqrt2r}\left[
\sum_{i<j}(\gamma^{ij})_{\alpha\beta}
\left(\mathcal J_{ij}-\frac9{16}H_{ij}\right)
+\sum_{i<j<k}(\gamma^{ijk})_{\alpha\beta}
\left(3\tau_{ijk}(X)+\frac3{16}H_{ijk}\right)
\right],\quad \alpha\ne\beta.
}
\tag{5}
$$

To obtain (5), start from the actual mixed anticommutator in [the selected charge cancellation, equation (14)](selected-charge-cancellation.md). For distinct labels, differentiating $r^{-1}$ gives

$$
\{\widetilde Q_\alpha,C_\beta\}
=\frac{\sqrt2}{r}\{Q_\alpha,c_\beta\}
+\frac{i}{\sqrt2r}C_\alpha C_\beta.
\tag{6}
$$

The twirl of the last term vanishes. Moreover,

$$
[J_{ij},C_\alpha]=[R_{ij},C_\alpha]
=-\frac i2(\gamma^{ij})_{\alpha\beta}C_\beta,
\qquad
\mathbb E(J_{ij})=J_{ij}-R_{ij}.
\tag{7}
$$

The quadratic radial and mixed parts of $F_I$ have zero Clifford conditional trace; its perpendicular part survives. Equations (3), (6), and (7) prove (5), including its signs. On the actual rotation-singlet state,

$$
\mathcal J_{ij}\Phi=-R_{ij}\Phi.
\tag{8}
$$

Thus every off-diagonal row in (5), when applied to this state, becomes multiplication. This substitution uses the actual singlet equation and is not an identity on arbitrary test vectors.

## Radial residual

Retain the particular algebraic witness

$$
K_8=21\Pi_{44}-11\Pi_{84},\qquad
P_+=\Pi_{44}+\Pi_{84},\qquad
K_8^\#=\frac1{21}\Pi_{44}-\frac1{11}\Pi_{84}.
\tag{9}
$$

The operator $K_8^\#$ is its inverse on $P_+$ and is zero on $128$. Let $u(r,n)$ be any locally square-integrable field in $P_+$, and measure the discrepancy from this witness by

$$
\begin{aligned}
h_{\alpha\beta}
&=D_{\alpha\beta}\Phi-K_8C_\beta C_\alpha u,\\
h_0&=h_{\alpha\alpha}
=-\frac i{\sqrt2}\Phi'-K_8u,\\
h_I&=\frac1{16}\sum_{\alpha,\beta}
(\gamma^I)_{\alpha\beta}h_{\alpha\beta},\qquad |I|=2,3.
\end{aligned}
\tag{10}
$$

There is one common diagonal $h_0$, and the off-diagonal part is antisymmetric. The gamma coefficient convention is fixed by

$$
C_\beta C_\alpha
=-\frac1{16}\sum_{|I|=2,3}(\gamma^I)_{\alpha\beta}Z_I,
\qquad \alpha\ne\beta.
\tag{11}
$$

Introduce the Hermitian angular multiplier

$$
M(n)=-2I-\frac1{16}\sum_{i<j}R_{ij}H_{ij}.
\tag{12}
$$

It commutes with $K_8$ and its branch projectors and is independent of $r$. Contracting the two-form rows in (10) against $R_{ij}$ gives the exact equation

$$
\boxed{
r\Phi'-M\Phi=e,
\qquad
e=i\sqrt2r h_0-\frac{\sqrt2r}{9}\sum_{i<j}R_{ij}h_{ij}.
}
\tag{13}
$$

For completeness, the uncontracted two-form equation is

$$
\sqrt2r h_{ij}
=\left(-R_{ij}-\frac9{16}H_{ij}\right)\Phi
-\frac12R_{ij}r\Phi'
+\frac{ir}{\sqrt2}R_{ij}h_0.
\tag{14}
$$

Here $K_8$ commutes with $R_{ij}$, $Z_{ij}=-8iR_{ij}$, and $K_8u=-i\Phi'/\sqrt2-h_0$. Summing (14) after left multiplication by $R_{ij}$ and using (4) proves (13). The operator Cauchy--Schwarz inequality gives the rank-independent residual estimate

$$
\|e\|
\leq\sqrt2r\|h_0\|
+\frac23r\left(\sum_{i<j}\|h_{ij}\|^2\right)^{1/2},
\qquad
\|M\|\leq2+3\sqrt{18}\,d.
\tag{15}
$$

All vector norms in these pointwise formulas are fermion norms. They may equally be integrated over a compact angular region and radius interval with a nonnegative scalar weight.

## First prolongation

For a three-index set $I$, put

$$
\begin{aligned}
\kappa&=21/11,&
N_I&=iK_8Z_IK_8^\#,\\
t_I(r,n)&=3\tau_I(rn)=3r^3\tau_I(n),&
A_I(n)&=\frac3{16}H_I-\frac1{16}N_IM.
\end{aligned}
\tag{16}
$$

The matrix $A_I$ need not be Hermitian. It is finite dimensional and independent of $r$. The three-form part of (10) and the diagonal equation give

$$
\boxed{
(t_I+A_I)\Phi=f_I,
\qquad
f_I=\sqrt2r h_I
+\frac{r}{8\sqrt2}K_8Z_IK_8^\#h_0
+\frac1{16}N_Ie.
}
\tag{17}
$$

Indeed, the three-form row before substitution reads

$$
\sqrt2r h_I
=\left(3\tau_I+\frac3{16}H_I\right)\Phi
+\frac{r}{8\sqrt2}K_8Z_Iu.
\tag{18}
$$

Since $u\in P_+$, (10) gives $u=K_8^\#(-i\Phi'/\sqrt2-h_0)$. Inserting this identity and then (13) in (18) yields (17). In particular,

$$
\begin{aligned}
\|N_I\|&\leq16\kappa,\\
\|f_I\|&\leq\sqrt2r\|h_I\|
+\sqrt2\kappa r\|h_0\|+\kappa\|e\|,\\
\|A_I\|&\leq\frac32d+\kappa\|M\|,\\
\|[A_I,M]\|&\leq2\left(\frac32d+\kappa\|M\|\right)\|M\|.
\end{aligned}
\tag{19}
$$

Let $\mathcal R=r\partial_r$. Applying it once to (17), using $\mathcal R t_I=3t_I$, $\mathcal R A_I=\mathcal R M=0$, and (13), proves the first prolongation

$$
\boxed{
\bigl(3t_I+[A_I,M]\bigr)\Phi
=(\mathcal R-M)f_I-(t_I+A_I)e.
}
\tag{20}
$$

This is a distributional identity; it does not presuppose an ordinary second radial derivative of the residual. For locally square-integrable $u$, the quantities $e$ and $f_I$ are locally square integrable on compact annuli whenever the first-order rows in (10) are so. Then $\mathcal R f_I$ is interpreted as a distribution of order at most one. The accepted local regularity of the actual zero state also permits the usual smooth version whenever $u$ is smooth. Neither version estimates a derivative of $h$ by its norm.

## Exact incompatibility of the pure witness

Suppose the actual row field equals this particular witness, so that $h_{\alpha\beta}=0$ on a radial product region $I\times U$, with $I\subset(0,\infty)$ an open interval. Equations (13) and (17) become

$$
r\Phi'=M(n)\Phi,
\qquad
\bigl(3r^3\tau_I(n)+A_I(n)\bigr)\Phi=0.
\tag{21}
$$

The first equation has the fixed-angle solution

$$
\Phi(r,n)=\left(\frac r{r_*}\right)^{M(n)}\Phi(r_*,n).
\tag{22}
$$

If $\tau_I(n)\ne0$ for some three-index set, the second equation in (21) is impossible for a nonzero solution on an interval. Indeed, the polynomial

$$
\det\bigl(3r^3\tau_I(n)I+A_I(n)\bigr)
\tag{23}
$$

is nonzero as a polynomial in $r^3$, with nonzero leading coefficient. It has only finitely many roots on a compact radial interval. Away from those roots the matrix is invertible, and hence $\Phi=0$. The radial evolution (22) preserves zero; the same conclusion already follows almost everywhere from the algebraic equation. This argument uses no positivity or diagonalizability of $A_I$.

For every $N\geq2$, the polynomial $\tau_{123}(X)$ is not identically zero: an embedded $\mathfrak{su}(2)$ triple gives a nonzero value. Its zero set, and therefore the common zero set of all $\tau_I$, has measure zero in configuration space and on the unit sphere. Consequently

$$
\boxed{
h_{\alpha\beta}=0\ \text{on an open configuration region}
\quad\Longrightarrow\quad
\Phi=0\ \text{there, as a local }L^2\text{ field}.
}
\tag{24}
$$

Every open region away from the origin is covered by radial product charts, so the product-region argument suffices. The accepted analytic elliptic regularity in [the ground transform](ground-transform.md) makes the actual zero spinor real analytic, so its vanishing on a nonempty open set forces global vanishing; this is the local unique-continuation step used to pass from (24) to the exclusion for a nonzero global zero state. In particular, a nonzero actual rotation-singlet zero state cannot realize the pure $K_8$ witness throughout an annulus or an open cone. A field supported only on the cubic common zero set would be zero as an ordinary configuration-space $L^2$ state; no singular state supported on that set is admitted here.

This is specifically an incompatibility of equations (9)--(10) with zero residual. It does not say that all pointwise leading-map kernel vectors have that form. The algebraic construction in the selected core bound remains valid as algebraic row data.

## Angular compatibility and quantitative limit

The removal of the radial Clifford rotation in (7) does not itself create an additional Spin(9) curvature obstruction. With the same structure constants used for $J$ and $R$,

$$
[\mathcal J_I,C_\alpha]=0,
\qquad
[\mathcal J_I,\mathcal J_J]=if_{IJ}^{\ \ K}\mathcal J_K.
\tag{25}
$$

This follows from $[J_I,R_J]=if_{IJ}^{\ \ K}R_K$ and the corresponding commutator for $R$. Thus the singlet relation $\mathcal J_I\Phi=-R_I\Phi$ has its correct angular commutator compatibility. All constructions above are gauge equivariant; the radial evolution preserves the physical Gauss subspace. The principal derivatives present in $D_{\alpha\beta}$ are the radial derivative and the orbital Spin(9) vector fields. They do not span all configuration-space angular derivatives, so no angular elliptic or subelliptic estimate is asserted.

The residual identity (20) exposes two quantitative gaps. First, a small selected leading map does not yet control the distance $h$ to the particular $K_8$ family. The full joint kernel has not been characterized or bounded. Second, even a small such $h$ does not by itself control $\mathcal R f_I$; a norm estimate from (20) would require an additional weak derivative estimate, a coercive pairing, or an integration argument with controlled error.

The explicit coefficient losses are also too large for the requested energy scale. At a fixed natural annulus $r\asymp\mathfrak s_N=\sqrt{N^2-1}\,N^{-1/6}$, equations (15) and (19) give only

$$
\frac{\|M\|}{r}=O(N^{7/6}),
\qquad
\frac{\|[A_I,M]\|}{r^2}=O(N^{7/3}).
\tag{26}
$$

These are upper bounds on coefficients, not lower bounds on actual trial energies. They neither supply an order-$N^{-1}$ estimate for the selected energy nor preclude cancellations in the actual state. The new result is the actual radial transport and its first residual prolongation, together with the exact exclusion of this one pure witness. The quantitative selected count and Physics Atlas #70 remain unresolved.
