# SU(2) balanced chart

Date: 2026-10-14. Batch: 038. Status: explicit inner physical metric and a global smooth deformation with holomorphic parameter-dependent pullback coefficients. The [entry](../ENTRY.md) was read in full. This supplies the geometry for the [global SU(2) physical form](su2-global-balanced-form.md), which completes the common-domain IMS assembly. Neither note asserts a spectral exclusion theorem.

## Result

Identify an SU(2) tuple with a real $9\times3$ matrix $X$, using $\operatorname{tr}(t_at_b)=\delta_{ab}$ and $[t_a,t_b]=i\sqrt2\,\epsilon_{abc}t_c$. Let

$$
\lambda_1\ge\lambda_2\ge\lambda_3\ge0,\qquad
r=\sqrt{\lambda_1},\qquad
\delta^2=\lambda_2+\lambda_3
\tag{1}
$$

be the eigenvalues and the associated principal radius and distance to rank at most one. Fix $K>0$, and take $R_0\ge8K$ sufficiently large.

There is a globally smooth gauge- and Spin(9)-equivariant bounded map $Z_K(X)$ such that

$$
\Phi_s(X)=e^sX+(e^{-s/2}-e^s)Z_K(X)
\tag{2}
$$

has the following properties.

* On $r\ge2R_0$, $\delta\le K$, it is exactly the balanced principal-axis deformation $C\mapsto e^sC$, $Y\mapsto e^{-s/2}Y$.
* Outside $r>R_0$, $\delta<2K$, it is ordinary dilation.
* Every commuting tuple is dilated by $e^s$, and $\|\Phi_s-e^sX\|_\infty\le C|s|K$.
* For all sufficiently small real $s$, it is a global orientation-preserving smooth diffeomorphism. Its real physical pullback is unitary.
* For small complex $s$, its inverse differential, determinant half-density, and pulled-back differential coefficients are holomorphic in $s$, uniformly in $X$.

In the balanced inner tube, let $T(s)$ be the actual physical kinetic form after pullback and exact half-density flattening. Write

$$
T_C=\frac12\left(\|\partial_r\,\cdot\,\|^2
\quad +\|r^{-1}\nabla_e^{\rm hor}\,\cdot\,\|^2\right),\qquad
T_Y=\frac12\|p_Y\,\cdot\,\|^2.
\tag{3}
$$

The slow center derivative uses the canonical normal-bundle connection. Then, on the compact physical core,

$$
\boxed{
T(s)=T(0)
\quad +(e^{-2s}-1)T_C
\quad +(e^s-1)T_Y
\quad +\mathcal E_s,\qquad \mathcal E_0=0,
}
\tag{4}
$$

with

$$
\boxed{
|\mathcal E_s[u,u]|
\le C_K|s|R_0^{-2}\bigl(T_C[u]+\|u\|^2\bigr).
}
\tag{5}
$$

The unanchored remainder $T(s)-e^{-2s}T_C-e^sT_Y$ has the same bound without $|s|$. In this intrinsic SU(2) representation all differential errors are horizontal center derivatives; there is no independent fast derivative in that remainder. This is stronger than merely bounding a fast metric error by $O_K(r^{-1})$.

The correctly normalized nonnegative fast oscillator is

$$
H_f=T_Y+r^2|Y|^2+rM(e)\ge0,
\tag{6}
$$

whose bosonic frequency is $\sqrt2\,r$. Thus the inner remainder in (5) extends to the form domain of $T_C+H_f$ without separately requiring $T_Y$ to be finite.

## Principal-axis bundle

On the set with simple largest eigenvalue, let $\Pi(X)$ be the top spectral projector of $X^\top X$. Define

$$
C=X\Pi,\qquad Y=X(1-\Pi).
\tag{7}
$$

These are intrinsic. If $\Pi=aa^\top$ with $|a|=1$, write $C=re\,a^\top$. The relations

$$
Ya=0,\qquad Y^\top e=0,\qquad |Y|=\delta
\tag{8}
$$

identify the fast fiber with $e^\perp\otimes a^\perp$. A sign change $(e,a)\mapsto(-e,-a)$ leaves $C,Y$ unchanged. There is no need to choose these signs globally.

On $r>R_0/2$, $\delta<3K$, the eigenvalue gap satisfies

$$
\lambda_1-\lambda_2\ge r^2-\delta^2\ge c r^2.
\tag{9}
$$

The principal projector and the bundle are analytic there. Collisions of the two smaller eigenvalues are harmless. Gauge conjugation acts through the color group SO(3); spatial rotation acts through SO(9). The spectral-projector definition makes (7) equivariant under both.

In the inner tube the real balanced deformation keeps $\Pi$ and $e$ fixed, since its two singular-value blocks become $e^{2s}r^2$ and $e^{-s}Y^\top Y$. Their separation persists for small $s$. Gauge-section transitions depend only on $\Pi$ and spatial-frame transitions only on $e$, so they commute with the two scalar weights. Residual SO(2) equivariance and the finite normalizer identification remain present.

On overlapping oriented lifts of the principal color line, the transition may reverse both $a$ and $e$ and act by the corresponding element of the color normalizer on the fast columns and fermions. This transition also commutes with both scalar weights. The density depends only on $r$ and $Z^\top Z$, so its positive half-density is unchanged. Local gauge and spatial frames therefore define one physical pullback, including the finite sign identification.

## Actual inner metric

The exact identities used here are those of [SU(2) principal-axis geometry](su2-principal-axis-geometry.md). The physical form convention and retention of actual gauge-equivariant domains are consistent with [SU(2) Schur resolvent map](su2-schur-resolvent-map.md). No complementary inverse from that note is needed for this deformation.

Choose a local frame of $e^\perp$, and denote its two fast columns by $Z=(z_2,z_3)$. Put

$$
G=Z^\top Z,\qquad S=r^2I_2-G,\qquad
\xi=-i\nabla_e^{\rm hor},\qquad p_{\rm ang}=\xi/r.
\tag{10}
$$

Let $\mathsf S=(\mathsf S_2,\mathsf S_3)$ be the bounded Hermitian matrices imposed by gauge equivariance in the two off-axis color directions. With coefficient matrices multiplying on the left, the exact angular and longitudinal momenta are

$$
\mathcal Q=S^{-1}(Z^\top\xi-r\mathsf S),\qquad
\mathcal P=r^{-1}(\xi+Z\mathcal Q).
\tag{11}
$$

The radial and fast derivatives are orthogonal to this angular/color block. Before density flattening the physical kinetic form is

$$
\frac12\int j\left(
|\partial_r f|^2+|\nabla_Z f|^2
+|\mathcal P f|^2+|\mathcal Q f|^2
\right)d^9(re)\,dZ,
\qquad
j=\frac{\det S}{r^2}.
\tag{12}
$$

An irrelevant fixed orbit volume has been absorbed into the norm. Equations (11)–(12) are actual physical kinetic identities, not a product-metric approximation.

On $|Z|\le K$, $r\ge R_0$, expansion of $S^{-1}$ gives

$$
\begin{aligned}
\mathcal Q
&=O_K(r^{-1})p_{\rm ang}+O(r^{-1}),\\
\mathcal P
&=\bigl(1+O_K(r^{-2})\bigr)p_{\rm ang}+O_K(r^{-2}).
\end{aligned}
\tag{13}
$$

The zeroth-order terms in (13) contain the finite matrices $\mathsf S$. Consequently

$$
|\mathcal P u|^2+|\mathcal Q u|^2-|p_{\rm ang}u|^2
\tag{14}
$$

has slow principal coefficients, slow first-order coefficients, and matrix multipliers all bounded by $C_Kr^{-2}$. No derivative in $Z$ occurs independently of the horizontal angular derivative in (14). The absence of a nonscalar child is essential here: the transverse gauge block called $\mathsf D$ in the SU(3) binary metric is zero for this SU(2) principal-axis slice.

## Exact half-density

Set $\phi=j^{1/2}f$. The density is constant under horizontal angular transport and the residual color action, so it commutes with both expressions in (11). It only changes the radial and fast kinetic terms.

Let

$$
\mathfrak t=\operatorname{tr}S^{-1},\qquad
\mathfrak u=\operatorname{tr}S^{-2}.
\tag{15}
$$

The exact combined radial and fast density multiplier for the Hamiltonian kinetic normalization $1/2$ is

$$
W(r,Z)=\frac12\left(
\mathfrak t-2r^2\mathfrak u-\frac6{r^2}
\right).
\tag{16}
$$

In particular $W(r,0)=-4/r^2$, and $W=O_K(r^{-2})$ uniformly on the inner tube. The resulting exact flattened form is

$$
T(0)[\phi]
=\frac12\int\left(
|\partial_r\phi|^2+|\nabla_Z\phi|^2
+|\mathcal P\phi|^2+|\mathcal Q\phi|^2
\right)d^9(re)\,dZ
+\int W|\phi|^2.
\tag{17}
$$

The factor $1/2$ in (16) is necessary: the source geometry note writes its density correction for the unhalved gradient square. Keeping (16) prevents a normalization ambiguity in the cancelling oscillator (6).

## Inner analytic pullback

Set $\lambda=e^s$, $\mu=e^{-s/2}$ and $\kappa=\mu^2/\lambda^2=e^{-3s}$. In the flattened slice there are $9$ slow and $16$ fast variables. The real unitary pullback is therefore

$$
(D_s\phi)(c,Z)=e^{s/2}\phi(\lambda c,\mu Z).
\tag{18}
$$

In the physical density representation the multiplier is

$$
e^{s/2}
\left(\frac{j(\lambda r,\mu Z)}{j(r,Z)}\right)^{1/2},
\qquad
\frac{j(\lambda r,\mu Z)}{j(r,Z)}
=e^{2s}
\frac{\det(I_2-\kappa G/r^2)}
{\det(I_2-G/r^2)}.
\tag{19}
$$

Thus the ambient Jacobian in the balanced tube is $e^{3s}$ times the determinant ratio in (19). Keeping the orbit coordinate unchanged does not remove this orbit-volume contribution.

Horizontal transport commutes with fiber dilation. Hence

$$
D_s\partial_rD_s^{-1}=e^{-s}\partial_r,\qquad
D_s\xi D_s^{-1}=\xi,\qquad
D_sp_ZD_s^{-1}=e^{s/2}p_Z.
\tag{20}
$$

Define $S_\kappa=r^2I_2-\kappa G$. The pulled-back angular/color expressions are exactly

$$
\begin{aligned}
\mathcal Q_s
&=\lambda^{-2}S_\kappa^{-1}
(\mu Z^\top\xi-\lambda r\mathsf S),\\
\mathcal P_s
&=\lambda^{-1}r^{-1}
(\xi+\mu Z\mathcal Q_s).
\end{aligned}
\tag{21}
$$

Since $\|G/r^2\|\le K^2/R_0^2$, these coefficients are holomorphic on a fixed small complex disk by a uniformly convergent inverse series. Their deviation from the leading slow momentum, and the gauge-spin terms, retain the orders in (13). The density term becomes $W(\lambda r,\mu Z)$, also holomorphic and $O_K(r^{-2})$. Its $s$ derivative has the same bound.

For real $s$, insert (21) and (20) into (17). The leading part is $e^{-2s}T_C+e^sT_Y$. Its remainder has coefficients of size $C_Kr^{-2}$ involving only $p_{\rm ang}$ and bounded multipliers. Subtracting the remainder at $s=0$ and integrating its parameter derivative proves

$$
|\mathcal E_s[u,v]|
\le C_K|s|
\left(\int r^{-2}(|p_{\rm ang}u|^2+|u|^2)\right)^{1/2}
\left(\int r^{-2}(|p_{\rm ang}v|^2+|v|^2)\right)^{1/2}.
\tag{22}
$$

This implies (5). The real-transpose coefficient formulas are continued holomorphically; one does not insert complex conjugates of $s$ into the continued inverse matrices. Equivalently the second-order form pairs the expression at $\bar s$ in its first slot with the expression at $s$ in its second slot.

Equations (4)–(5) are core identities whose remainders extend to the closed form domain of $T_C+H_f$. The separate $T_Y$ need not be finite there, so the full leading expression is combined with its fast potential and fermion term before closure.

For example, after that combination the leading inner form at $s=i\theta$ is $e^{-2i\theta}T_C+e^{i\theta}H_f$. Multiplication by $e^{-i\theta}$ gives real coefficients $\cos(3\theta)$ and $1$. For $|\theta|<\pi/6$ inside the chart disk, increasing $R_0$ absorbs the kinetic remainder into this positive leading form, up to a bounded scalar term.

## Global cutoff map

Choose real smooth cutoff functions $\alpha,\beta$ with

$$
\begin{array}{lll}
\alpha(t)=0&\text{for }t\le1,&\alpha(t)=1\text{ for }t\ge2,\\
\beta(u)=1&\text{for }u\le1,&\beta(u)=0\text{ for }u\ge4.
\end{array}
\tag{23}
$$

On the separated region $r>R_0/2$, $\delta<3K$, define

$$
\chi(X)=\alpha(r/R_0)\beta(\delta^2/K^2),\qquad
Z_K(X)=\chi(X)Y(X).
\tag{24}
$$

Extend $Z_K$ by zero. The support of (24) is strictly inside that separated region, so the extension is globally smooth. No singular-value projector is evaluated at a collision where the cutoff can be nonzero.

Homogeneity and the uniform normalized gap in (9) give, for $1\le m\le3$,

$$
\|D^mY\|\le C_mr^{1-m},\qquad
\|D^mr\|\le C_mr^{1-m}.
\tag{25}
$$

The nearest-rank-one identity also gives $\nabla(\delta^2)=2Y$. Differentiating (24) consequently yields

$$
\boxed{
\|Z_K\|_\infty\le2K,\quad
\|DZ_K\|_\infty\le C_\chi,\quad
\|D^2Z_K\|_\infty\le C_\chi/K,\quad
\|D^3Z_K\|_\infty\le C_\chi/K^2.
}
\tag{26}
$$

The constants are independent of $X$ and of the unbounded principal radius. The factors $K^{-1}$ and $K^{-2}$ are harmless because $K$ is fixed. Both $\chi$ and the extension preserve gauge and rotation equivariance.

Write $a_s=e^{-3s/2}-1$. Equation (2) is

$$
\Phi_s=e^s(\operatorname{Id}+a_sZ_K),\qquad
D\Phi_s=e^s(1+a_sDZ_K).
\tag{27}
$$

Choose a fixed small disk with $|a_s|C_\chi<1/2$. For real $s$, the map $\operatorname{Id}+a_sZ_K$ is uniformly bi-Lipschitz. Surjectivity follows by solving $x=y-a_sZ_K(x)$ by contraction. Smoothness of the inverse and positivity of the real Jacobian then prove the global diffeomorphism statement.

In addition,

$$
\begin{aligned}
\|\Phi_s-e^sX\|_\infty&\le C|s|K,\\
\|D\Phi_s-1\|_\infty&\le C_\chi|s|,\\
\|D^2\Phi_s\|_\infty&\le C_\chi|s|/K,\\
\|D^3\Phi_s\|_\infty&\le C_\chi|s|/K^2.
\end{aligned}
\tag{28}
$$

Every nonzero commuting center expands for positive real $s$: $Y=0$ implies $Z_K=0$ and $\Phi_sX=e^sX$.

## Global pullback coefficient

For complex $s$ in the same disk, the inverse of $D\Phi_s$ is its convergent Neumann series. In dimension $27$, define

$$
\ell_s=27s+\operatorname{tr}\log(1+a_sDZ_K),\qquad
J_s=e^{\ell_s},\qquad
g_s=(D\Phi_s)^{-1}(D\Phi_s)^{-\top}.
\tag{29}
$$

These are single-valued holomorphic coefficient functions with their branches fixed at $s=0$. All transposes in (29) are ordinary transposes. Equation (26) gives

$$
\|g_s-1\|_\infty\le C_\chi|s|,\qquad
\|\nabla\ell_s\|_\infty\le C_\chi|s|/K,\qquad
\|\nabla^2\ell_s\|_\infty\le C_\chi|s|/K^2.
\tag{30}
$$

For real $s$, the ambient half-density pullback is $U_su=J_s^{1/2}u\circ\Phi_s$. The continued kinetic expression is

$$
-\frac12J_s^{-1/2}\partial_i
\left[J_sg_s^{ij}\partial_j(J_s^{-1/2}\,\cdot\,)\right].
\tag{31}
$$

Its coefficients and the derivatives required in this expression are holomorphic in $s$. Integrating the density cross term by parts gives the scalar correction

$$
V_s^{\rm den}
=\frac18(\nabla\ell_s)^\top g_s\nabla\ell_s
+\frac14\operatorname{div}(g_s\nabla\ell_s),
\qquad
\|V_s^{\rm den}\|_\infty\le C_\chi|s|/K^2.
\tag{32}
$$

Thus on the full ambient kinetic form domain,

$$
|T(s)[u]-T(0)[u]|
\le C_\chi|s|\left(T(0)[u]+K^{-2}\|u\|^2\right).
\tag{33}
$$

In particular the principal complex form has positive real part for sufficiently small $s$, after a fixed scalar shift for (32). The estimate is inherited by the physical gauge-equivariant subspace. Gauge and Spin(9) equivariance of $\Phi_s$ makes each real $U_s$ intertwine those actions exactly.

Equation (33) is used in the cutoff transition and outside the balanced tube, where the bosonic form controls the fermionic term. It does not replace the finer inner estimate (5), since the unweighted kinetic expectation can be large on a fast vacuum.

Only parameter analyticity is claimed. The spatial cutoff is smooth. There is no need to evaluate it at a complex argument, and analyticity of the inverse map $\Phi_s^{-1}$ as a function of $s$ is neither automatic nor used: (29)–(31) use the direct map and its inverse differential at the original real point. The blended family generally is not a one-parameter group in the transition region.

## Partition input

For completeness, the actual SU(2) quartic potential has the exact global identity

$$
V_4=\lambda_1\lambda_2+\lambda_1\lambda_3+\lambda_2\lambda_3.
\tag{34}
$$

Since

$$
2V_4-|X|^2\delta^2
=\lambda_2(\lambda_1-\lambda_2)
+\lambda_3(\lambda_1-\lambda_3)\ge0,
\tag{35}
$$

one has the uniform bounds

$$
\frac12|X|^2\delta^2\le V_4\le |X|^2\delta^2.
\tag{36}
$$

The lower constant is sharp at equal singular values. On $\delta\ge K$, the linear Yukawa multiplier is therefore infinitesimally bounded relative to $V_4$, modulo a fixed scalar shift. The part with bounded $r$ and $\delta\le2K$ is compact. These are the two regions where (33) applies without losing a supersymmetric cancellation.

An invariant smooth partition may be chosen with its inner piece supported strictly within $\chi=1$, its noncompact outer piece bounded away from $\delta=0$, and a third compact piece covering the radial transition. Its derivatives are bounded; near the noncompact transition their scale is fixed by $K$. The principal coefficients in (29) are uniformly bounded, so the corresponding real or complex IMS remainder is a bounded scalar form. The global full-form assembly must retain this partition and first combine the inner leading terms into $e^sH_f$.

## SU(3) recursive interface

This SU(2) result supplies an actual child deformation that differs from ordinary dilation by a bounded map. It does not by itself prove compatibility with every SU(3) binary-to-singleton overlap.

The precise additional kinetic expression in the SU(3) binary chart is

$$
\xi_\ell
=\mathsf H_{\rm ext}^{-*}
\left(\mathsf S-\mathcal A^*p_{\rm h}
-\mathsf D(B)^*p_{Y_{\rm ext}}\right),
\qquad
\mathsf D(B)w=\Pi_{e_{\rm ext}^\perp}[w,B].
\tag{37}
$$

Unlike the SU(2) expression (11), it includes the term

$$
\left\|
\mathsf H_{\rm ext}^{-*}\mathsf D(B)^*p_{Y_{\rm ext}}u
\right\|^2,
\tag{38}
$$

whose fast metric coefficient has size $|B|^2/r_{\rm ext}^2$. For an unbounded child in a fixed relative binary cone this is not $O(r_{\rm ext}^{-1})$. Estimating it separately against the scalar external oscillator can cost $|B|^2/r_{\rm ext}$ on its vacuum. Thus the compact-child proof cannot be extended just by dropping its fixed $K$ restriction.

A recursive child substitution also changes the child momentum in (37) by the inverse transpose of $D_B\Phi_s^{(2)}$, and changes $\mathsf D(B)$ to $\mathsf D(\Phi_s^{(2)}B)$. The bounded difference $\Phi_s^{(2)}B-e^sB$ helps control the latter change, but does not make the entire coefficient (38) decay. The complete external fast kinetic block and its matching quadratic potential and fermion terms must be grouped with their actual child dependence before taking a common-form closure. This identifies a required estimate, not a proof that recursive gluing is impossible.

No global SU(3) deformation is inferred from an unrelated ambient smooth construction. The result established here is the complete SU(2) chart and global parameter-dependent coordinate input.
