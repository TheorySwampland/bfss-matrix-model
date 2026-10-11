# SU(2) semiclassical trial and sharp SU(3) threshold

Date: 2026-10-12. Status: a new explicit research derivation, not independently reviewed. The trial has an exact physical Spin(9) type; no asymptotic angular projection or assumption about quantization and reduction is used. Combined with the companion lower bound, it determines the leading ordinary SU(3) exterior threshold. It does not construct an SU(3) eigenstate.

## Result

Let $\mu^{(k)}=(m_1^{(k)},m_2^{(k)},m_3^{(k)},0)$, where

$$
m_1^{(k)}\geq m_2^{(k)}\geq m_3^{(k)}\geq0,
\qquad
m_1^{(k)}\equiv m_2^{(k)}\equiv m_3^{(k)}\pmod2,
\qquad
\frac{\mu^{(k)}}k\longrightarrow(u_1,u_2,u_3,0).
\tag{1}
$$

The three entries $m_i^{(k)}$ are integers. Every dominant nonnegative triple $u$ can be approached by such a sequence, for example by rounding each $ku_i$ down to an even integer. Define

$$
F(u_1,u_2,u_3)
=\inf_{q_i>0}
\left[\frac12\sum_{i=1}^3\frac{u_i^2}{q_i}
+\sum_{i<j}q_iq_j\right].
\tag{2}
$$

This agrees with the boundary convention and exact classical minimum in [su2-classical-minimum.md](su2-classical-minimum.md). Then

$$
\boxed{
\limsup_{k\to\infty}\frac{e_2(\mu^{(k)})}{k^{4/3}}
\leq F(u_1,u_2,u_3),
\qquad
e_2(\mu)=\inf\sigma(h_{2,\mu}).
}
\tag{3}
$$

The proof below includes repeated weights and $u_3=0$. When $u_2>0$, the [companion lower bound](su2-semiclassical-lower.md) applies and gives equality in the limit. For these sequences the supplied SU(2) confinement proposition also ensures that $e_2(\mu^{(k)})$ is a positive eigenvalue for all sufficiently large $k$.

For every sequence of ordinary SU(3) weights $\lambda^{(k)}/k\to\Lambda$ with $\Lambda_3>0$, the channel construction at the end of this note yields the sharp actual exterior asymptotic

$$
\boxed{
\lim_{k\to\infty}
\frac{\inf\sigma_{\rm ess}(h_{3,\lambda^{(k)}})}{k^{4/3}}
=F(\Lambda_2,\Lambda_3,\Lambda_4).
}
\tag{4}
$$

Equation (4) concerns ordinary Spin(9) sectors. It makes no claim that the same upper construction respects an additionally prescribed superspin or color-conjugation sign.

## Exact physical polynomial

Write the three real color vectors as the columns of $Y\in\mathbb R^{9\times3}$. Fix

$$
w_i=e_{2i-1}+i e_{2i},\qquad
z_i^a=w_i\cdot Y^a,\qquad 1\leq i,a\leq3.
$$

Set

$$
\Delta_1=\sum_a(z_1^a)^2,
\qquad
\Delta_2=
\left(\sum_a(z_1^a)^2\right)
\left(\sum_a(z_2^a)^2\right)
-\left(\sum_a z_1^az_2^a\right)^2,
\qquad
D=\det(z_i^a).
\tag{5}
$$

For $m=(m_1,m_2,m_3)$ satisfying (1), put

$$
P_m
=\Delta_1^{(m_1-m_2)/2}
\Delta_2^{(m_2-m_3)/2}
D^{m_3}.
\tag{6}
$$

Each factor is invariant under the SO(3) adjoint color action of SU(2). The factors are highest vectors of weights $(2,0,0,0)$, $(2,2,0,0)$, and $(1,1,1,0)$, respectively. Therefore $P_m$ is a highest vector of exact weight $(m_1,m_2,m_3,0)$. Its homogeneous degree is $m_1+m_2+m_3$.

Use the fixed nonzero fermionic Spin(9)×SU(2) singlet $s$ recorded in [sector-extension.md](sector-extension.md), normalized to one. Its primary construction is [Hoppe–Lundholm–Trzetrzelewski, arXiv:0809.5270v2, §2, equation (4)](https://arxiv.org/html/0809.5270v2#S2). Multiplication of $P_m s$ by any smooth compactly supported scalar function of the eigenvalues of $Y^tY$ preserves gauge invariance and this exact rotation type.

There is no stabilizer parity issue hidden in a projection: the exponents in (6) are nonnegative integers, the determinant is invariant under the physical SO(3) color group, and the resulting formula is a globally defined polynomial. No gauge or rotation averaging is needed.

Moreover,

$$
\Delta_{\mathbb R^{27}}P_m=0.
\tag{7}
$$

Indeed, $P_m$ is holomorphic in the nine complex coordinates $z_i^a$, and every coefficient of a second holomorphic derivative in the real Laplacian is $w_i\cdot w_j=0$.

## Pointwise shape bound

Let $q_1\geq q_2\geq q_3\geq0$ be the eigenvalues of $Y^tY$. Then

$$
|P_m(Y)|\leq\prod_{i=1}^3q_i^{m_i/2}.
\tag{8}
$$

Here is an elementary proof with the normalization factors retained. Put $S=YY^t$, and let $W_r$ have columns $w_1,\ldots,w_r$, for $1\leq r\leq3$. Thus $W_r^tW_r=0$ and $\|W_r\|^2=2$. The complex symmetric matrix

$$
C_r=W_r^tSW_r
$$

has determinant $\Delta_1$, $\Delta_2$, or $D^2$ when $r=1,2,3$, respectively.

For $1\leq j\leq r$, remove the top $j-1$ spectral terms of $S$, leaving a real symmetric matrix $S_j$ with spectrum in $[0,q_j]$. The removed contribution to $C_r$ has rank at most $j-1$, while

$$
\|W_r^tS_jW_r\|
=\left\|W_r^t\left(S_j-\frac{q_j}{2}I\right)W_r\right\|
\leq 2\frac{q_j}{2}=q_j.
$$

The best-rank-approximation inequality for singular values therefore gives $\sigma_j(C_r)\leq q_j$. Taking the product gives

$$
|\Delta_1|\leq q_1,
\qquad
|\Delta_2|\leq q_1q_2,
\qquad
|D|^2\leq q_1q_2q_3.
$$

Substitution into (6) proves (8). Equality is attained at the paired real frame

$$
Y_*^i=\sqrt{q_i}\,e_{2i-1},\qquad i=1,2,3.
\tag{9}
$$

In particular, the bound is the exact maximum on each prescribed shape. The proof of the energy estimate will not need a classification of all maximizers or a nondegenerate angular Hessian.

## Invariant localization

Fix any strict positive target $q^*=(q_1^*,q_2^*,q_3^*)$ with $q_1^*>q_2^*>q_3^*>0$. Let $\chi$ be a real smooth function of the ordered eigenvalues, with $0\leq\chi\leq1$, compact support in the strict positive region, and equal to one on a neighborhood of $q^*$. Choose any fixed $0<\rho<1$ and define

$$
A_k(Y)
=\chi(q(Y))
\exp\left[
-\frac12\sum_i\frac{m_i^{(k)}q_i(Y)}{q_i^*}
-\frac12 k^\rho\sum_i(q_i(Y)-q_i^*)^2
\right].
\tag{10}
$$

This is a smooth compactly supported invariant function on $\mathbb R^{27}$, extended by zero outside the regular shape region. The extension is smooth because the support stays away from a zero eigenvalue or a repeated eigenvalue. Its spatial support is compact because $|Y|^2=\sum q_i$.

Put $f_k=A_kP_{m^{(k)}}$ and $Z_k=\|f_k\|^2$. These vectors are nonzero by (9). Define

$$
H_k^*=\sum_i m_i^{(k)}(\log q_i^*-1).
$$

The elementary inequality $\log t-t+1\leq0$ and (8) imply the global envelope

$$
|f_k(Y)|^2
\leq
e^{H_k^*}
\exp\left[-k^\rho|q(Y)-q^*|^2\right].
\tag{11}
$$

At the canonical point (9), equality holds and $\chi=1$. All three polynomial factors in (5) are nonzero there. In a fixed neighborhood of that point their logarithms are smooth, and the coefficients multiplying them are $O(k)$. On a ball of radius $1/k$, both their logarithmic variation and the linear shape exponential in (10) are bounded uniformly in $k$. The extra quadratic exponent varies by $O(k^{\rho-2})$. Therefore there is a constant $c>0$, independent of $k$, such that

$$
Z_k\geq c k^{-27}e^{H_k^*}.
\tag{12}
$$

For every fixed $\epsilon>0$, the compact support, (11), and (12) give

$$
\frac{\int_{|q-q^*|\geq\epsilon}|f_k(Y)|^2\,dY}{Z_k}
\leq C k^{27}e^{-\epsilon^2 k^\rho}
\longrightarrow0.
\tag{13}
$$

Thus the normalized states concentrate in shape at $q^*$. Every bounded continuous function of shape has expectation converging to its value at $q^*$. This proof works even if one or more $m_i^{(k)}/k$ vanish. The sublinear exponent $k^\rho$ is included precisely to handle that boundary without an angular stationary-phase argument.

## Exact kinetic identity

For every real $A\in C_c^\infty(\mathbb R^{27})$ and every complex harmonic polynomial $P$,

$$
\boxed{\int|\nabla(AP)|^2
=\int|P|^2|\nabla A|^2.}
\tag{14}
$$

To see this, integrate the divergence of $A^2\operatorname{Re}(\overline P\nabla P)$. Its integral is zero; harmonicity gives

$$
\int\left[A^2|\nabla P|^2
+2A\nabla A\cdot\operatorname{Re}(\overline P\nabla P)\right]=0.
$$

These are exactly the two terms in $|\nabla(AP)|^2$ other than $|P|^2|\nabla A|^2$.

For a regular shape, differentiating an eigenvalue of $Y^tY$ gives

$$
\nabla q_i\cdot\nabla q_j=4q_i\delta_{ij}.
\tag{15}
$$

For example, if $v_i$ is a normalized color eigenvector, then $\nabla_Yq_i=2Yv_iv_i^t$, from which (15) follows directly.

Let $A_{0,k}$ denote the exponential factor of (10), without $\chi$. Equations (10) and (15) give

$$
\frac1{k^2}|\nabla\log A_{0,k}|^2
=\sum_i q_i
\left[
\frac{m_i^{(k)}/k}{q_i^*}
+2k^{\rho-1}(q_i-q_i^*)
\right]^2.
\tag{16}
$$

On the fixed compact support, the right side converges uniformly to $\sum_i q_i u_i^2/(q_i^*)^2$. The derivative of $\chi$ is supported a positive distance from $q^*$. Equations (11)–(12), now applied to $|P_mA_{0,k}|^2$ on that derivative support, show that both cutoff terms in

$$
|\nabla A_k|^2
=A_{0,k}^2
\left[
\chi^2|\nabla\log A_{0,k}|^2
+2\chi\nabla\chi\cdot\nabla\log A_{0,k}
+|\nabla\chi|^2
\right]
$$

are exponentially small relative to $Z_k$, after multiplication by any fixed power of $k$. Applying (14), (13), and (16) therefore yields

$$
\lim_{k\to\infty}
\frac1{2k^2}\frac{\|\nabla f_k\|^2}{Z_k}
=\frac12\sum_i\frac{u_i^2}{q_i^*}.
\tag{17}
$$

All angular kinetic energy is included in (14). In particular, no norm of a projected coherent state or omitted angular derivative is being estimated indirectly.

## Energy and boundary

For the specified SU(2) normalization, the quartic potential is exactly

$$
V_4(Y)=\sum_{a<b}|Y^a\wedge Y^b|^2
=\sum_{i<j}q_iq_j.
$$

Shape concentration gives

$$
\lim_k\frac{\int V_4(Y)|f_k(Y)|^2\,dY}{Z_k}
=\sum_{i<j}q_i^*q_j^*.
\tag{18}
$$

The fermionic multiplication term has zero expectation on $f_ks$ pointwise. Its coefficient of $Y_I^a$ transforms in the adjoint representation of SU(2), while $s$ is a gauge singlet; an invariant adjoint expectation must vanish. One could instead bound this contribution by its finite-matrix norm, which is subleading on the fixed scaled support, but the exact cancellation is available here.

Normalize $\phi_k(Y)=Z_k^{-1/2}f_k(Y)s$ and return to physical coordinates by

$$
\Psi_k(X)=k^{-9/2}\phi_k(k^{-1/3}X).
\tag{19}
$$

The factor $k^{-9/2}$ is the unitary dilation factor in dimension 27. Each $\Psi_k$ lies in the smooth physical core and has exact type $\mu^{(k)}$. The kinetic term scales by $k^{-2/3}$ and the quartic term by $k^{4/3}$. Thus (17)–(19) prove

$$
\lim_k\frac{q_2(\Psi_k)}{k^{4/3}}
=\frac12\sum_i\frac{u_i^2}{q_i^*}
+\sum_{i<j}q_i^*q_j^*.
\tag{20}
$$

The variational principle bounds $e_2(\mu^{(k)})$ by this trial energy. Take the infimum over strict positive ordered $q^*$ to get (3). Sorting the $q_i$ decreasingly minimizes the kinetic term for decreasing $u_i$, while leaving the potential unchanged; strict ordered shapes are dense in the positive ordered region. Boundary minimizers with $q_i=0$ are obtained by positive approximation when the corresponding $u_i=0$. Hence the infimum is exactly (2), including repeated and zero limiting weights. No uniform error rate in these boundary approximations is asserted.

## Optimal ordinary channel

The earlier [channel criterion](sector-extension.md) says that an internal type $\mu$ is allowed for an ordinary SU(3) type $\lambda$ if

$$
\operatorname{Hom}_{\operatorname{Spin}(8)}
\left(V_\lambda|_{\operatorname{Spin}(8)},
(V_\mu\otimes F_{16})|_{\operatorname{Spin}(8)}\right)\ne0.
\tag{21}
$$

It is possible to choose the internal type within a bounded distance of the three dropped target rows, while satisfying the parity condition in (1).

If $\lambda$ is integral, set

$$
b=\lambda_3,\qquad
a=\min\{n\in\mathbb Z:n\geq\lambda_2,\ n\equiv b\pmod2\},
\qquad
c=\min\{n\in\mathbb Z:n\geq\lambda_4,\ n\equiv b\pmod2\}.
\tag{22}
$$

Then $a\geq b\geq c\geq0$. The physical polynomial (6) realizes $\mu=(a,b,c,0)$, and both $\mu$ and $\lambda$ restrict to the Spin(8) type

$$
\nu=(\lambda_2,\lambda_3,\lambda_4,0).
$$

Indeed, $a\geq\lambda_2\geq b=\lambda_3\geq c\geq\lambda_4\geq0$. The scalar in $F_{16}|_{\operatorname{Spin}(8)}$ therefore makes (21) nonzero. The entries of $(a,b,c)$ differ from $(\lambda_2,\lambda_3,\lambda_4)$ by at most one.

If $\lambda$ is half-integral, use (22) with $(\lambda_2,\lambda_3,\lambda_4)$ replaced by $(\lambda_2-1/2,\lambda_3-1/2,\lambda_4-1/2)$. The internal restriction contains

$$
\eta=(\lambda_2-\tfrac12,\lambda_3-\tfrac12,
\lambda_4-\tfrac12,0).
$$

Its Cartan product with the $8_s$ in the relative Clifford module contains $(\lambda_2,\lambda_3,\lambda_4,1/2)$, which interlaces $\lambda$. Again (21) holds, with a uniformly bounded difference from the dropped target rows.

Consequently, for any $\lambda^{(k)}/k\to\Lambda$ with $\Lambda_3>0$, these exact physical internal types satisfy

$$
\frac{\mu^{(k)}}k\longrightarrow(\Lambda_2,\Lambda_3,\Lambda_4,0),
\qquad
\tau_{\lambda^{(k)}}^{2+1}\leq e_2(\mu^{(k)}).
$$

Equation (3) proves the matching channel upper bound. The [companion semiclassical lower bound](su2-semiclassical-lower.md) proves the reverse limit inequality, and the [actual exterior equality](su3-exterior-threshold.md) identifies this channel threshold with $\inf\sigma_{\rm ess}(h_{3,\lambda^{(k)}})$ because $\lambda_3^{(k)}>4$ eventually. This proves (4).

For the rectangular family $\lambda^{(k)}=(k,k,k,k)$, (4) gives $9\,2^{-4/3}$ as the leading coefficient. For $\lambda^{(k)}=(k,k,k,0)$, it gives $3\,2^{-2/3}$. The first target row does not enter this threshold coefficient because free relative orbital motion can carry it.

This sharp threshold converts a classical trial coefficient into a meaningful leading comparison. A coefficient strictly above it cannot establish binding through that trial, while equality leaves every subleading effect undecided. No strict SU(3) subthreshold margin, embedded-eigenvalue construction, or higher-rank absence theorem follows from the present calculation.
