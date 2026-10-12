# Ordered line connection

## Result

The [ordered fast-line theorem](block-fast-line.md) admits explicit polynomial bounds for fast moments, its first two parameter derivatives, and the connection needed to remove its normalized section from a projected state. The bounds apply to a single ordered partition with one common slicing axis, including a proper first-root cut. They do not construct compatible projections for the terminal leaves of a tree whose vertices use different axes.

Use the notation of that theorem, with slicing axis $e=9$ and charge spinor $\gamma^8v=v$. Define

$$
\begin{aligned}
n&=8\dim_{\mathbb R}\mathfrak n,
&d_0&=9\dim_{\mathbb R}\mathfrak k_0,\\
B&\ge\left(\sum_i\|b_i\|_{\rm HS}^2\right)^{1/2},
&\rho&=1+B/s,\\
\mathcal O_s&=1+s|t|^2+s^{-1}|p|^2,
&P(b)&=P_v(b).
\end{aligned}
\tag{1}
$$

Here $s>0$ is a lower bound for every ordered cross-block spectral gap in direction $9$. When differentiating, keep $s$ fixed on a neighborhood; the estimates do not differentiate a minimum eigenvalue gap. The constants below are absolute, apart from dependence on a displayed fixed moment order. In particular, they do not grow exponentially with the fermion dimension. The phase space has dimension $2n$, while $n\le8N^2$ and $d_0\le9N^2$.

For $j=0,1,2$, every fixed nonnegative integer $m$, and constant block-diagonal parameter directions $h_1,\ldots,h_j$,

$$
\boxed{
\left\|\mathcal O_s^{m/2}
\partial_{h_1}\cdots\partial_{h_j}P(b)\right\|
\le C_m n^{(m+j)/2}\rho^{m+3j}
\prod_{a=1}^j\frac{|h_a|_{\rm HS}}s.
}
\tag{2}
$$

The adjoint estimate puts the moment operator on the right. In particular,

$$
\boxed{
\|\partial_hP\|\le\frac{C\sqrt n\rho^3}{s}|h|,
\qquad
\|\partial_h\partial_kP\|
\le\frac{Cn\rho^6}{s^2}|h||k|.
}
\tag{3}
$$

Let $D^s_w$ be any canonical slow charge with unit spinor $w$, acting on the block-diagonal variables and their fermions. Its potential commutes with the even fast projection. The derivative part obeys the operator bound

$$
\boxed{
\|[D^s_w,P]\|
\le\frac{C\sqrt{d_0n}\rho^3}{s}.
}
\tag{4}
$$

This bound concerns the actual slow charge in a fixed exact slice. It is invariant under changes of block gauge frame. A relative moving frame that exchanges the slow and fast color subspaces requires the additional geometric terms in the full slice charge; (4) does not silently absorb those terms.

There is also a globally defined, smooth, even, neutral, block-gauge-equivariant normalized section $\chi(b)$ on the entire ordered cone. It is defined without a chosen external reference scale. Its Berry one-form and curvature, with the conventions

$$
A(h)=-i\langle\chi,\partial_h\chi\rangle,
\qquad F=dA,
\tag{5}
$$

satisfy

$$
\boxed{
\begin{aligned}
|A(h)|&\le\frac{Cn\rho^7}{s}|h|,\\
|\partial_kA(h)|&\le
\frac{Cn^{3/2}\rho^{10}}{s^2}|h||k|,\\
|F(h,k)|&\le\frac{Cn\rho^6}{s^2}|h||k|,\\
|\partial_lF(h,k)|&\le
\frac{Cn^{3/2}\rho^9}{s^3}|h||k||l|.
\end{aligned}
}
\tag{6}
$$

The first inequality bounds the norm of the real covector $A$, so summing its components does not add $\sqrt{d_0}$. Conservative section bounds are

$$
\boxed{
\|\partial_h\chi\|\le\frac{Cn\rho^7}{s}|h|,
\qquad
\|\partial_h\partial_k\chi\|
\le\frac{Cn^2\rho^{14}}{s^2}|h||k|.
}
\tag{7}
$$

Fast moments can be added to (7), multiplying the right side by $C_m n^{m/2}\rho^m$. Local normalized-overlap sections satisfy the sharper bounds in (2) with $P$ replaced by the section. The larger powers in (7) pay only for one globally equivariant phase.

## Linear coefficient

Use the fixed canonical scaling $Z=(p/\sqrt s,\sqrt s\,t)$. The exact charge is

$$
E(b)=\sqrt s\,\theta\mathbin{\cdot}L(b)Z.
\tag{8}
$$

The [exact missing momentum](block-fast-line.md) is $\pi_9=-K_9^{-1}\sum_{r\ne9}K_rp_r$. Its coefficient, together with the linear potential coefficient, gives

$$
\begin{aligned}
\|L\|+\|L^{-1}\|&\le C\rho,\\
\|\partial_hL\|&\le C\rho |h|/s,\\
\|\partial_h\partial_kL\|&\le C\rho |h||k|/s^2.
\end{aligned}
\tag{9}
$$

For the inverse bound use the proved singular-value estimate $\|L^{-1}\|^2\le3+4(\|K_8\|/s)^2$. For the other estimates, $\|K_i\|\le2B$, $\|\partial_hK_i\|\le2|h_i|$, and $\|K_9^{-1}\|\le s^{-1}$. Differentiate $K_9^{-1}K_r$ using $\partial K_9^{-1}=-K_9^{-1}(\partial K_9)K_9^{-1}$. A second derivative contains at most three inverse factors and one undifferentiated $K_r$. Only the fixed nine spatial indices are summed, so these are operator-norm estimates independent of color dimension.

## Gaussian moment

Put $G=L^tL$ and choose $m_0,M_0>0$ with $m_0I\le G\le M_0I$. By (9), one can take $m_0=c\rho^{-2}$ and $M_0=C\rho^2$. The bosonic factor of the vacuum is the ground state of the positive quadratic oscillator $Z^tGZ/2$. Its symmetrized covariance is

$$
\Sigma=\frac12G^{-1/2}
\left|G^{1/2}JG^{1/2}\right|G^{-1/2},
\tag{10}
$$

where $J$ is the canonical real skew matrix. Let $H=G^{1/2}JG^{1/2}$. Then

$$
m_0G\le |H|^2
=G^{1/2}JGJ^tG^{1/2}\le M_0G.
\tag{11}
$$

Operator monotonicity of the positive square root and conjugation by $G^{-1/2}$ give

$$
\frac12\sqrt{m_0/M_0}\,I
\le\Sigma\le
\frac12\sqrt{M_0/m_0}\,I
\le C\rho^2I.
\tag{12}
$$

A frozen symplectic normal form $Z=SZ_0$ may therefore be chosen with $SS^t=2\Sigma$ and $\|S\|\le C\rho$. In that normal form let $\mathcal N$ be the sum of all bosonic and fermionic occupation numbers. If $f$ is supported in $\mathcal N\le q$, then, for fixed $m$,

$$
\|\mathcal O_s^{m/2}f\|
\le C_m(n+q+m)^{m/2}\rho^m\|f\|.
\tag{13}
$$

One can prove (13) first for ordered products of the coordinates $Z_0$: every coordinate changes bosonic occupation by one, and $\sum_aZ_{0,a}^2=2\mathcal N_{\rm bos}+n$. Repeated application gives the bound for integer moments, and interpolation gives the half powers used here. Only a normal form frozen at the evaluation point is used. Crossing oscillator frequencies cause no differentiability problem.

For example,

$$
\sum_a\|t_a\chi\|^2\le Cn\rho^2/s,
\qquad
\sum_a\|p_a\chi\|^2\le Cns\rho^2,
\qquad
\||t|^2\chi\|\le Cn\rho^2/s.
\tag{14}
$$

## Projection derivative

Let $R=E^{-1}(1-P)$. The frozen gap gives

$$
\|R\|\le C\rho/\sqrt s.
\tag{15}
$$

For a real matrix $M$, the square of $\theta\mathbin{\cdot}MZ_0$ is a positive scalar quadratic term plus a constant fermion bilinear. The norm of the latter is bounded by $Cn\|M\|^2$, using the trace norm of $MJM^t$. Thus (9) and $\|S\|\le C\rho$ imply

$$
\begin{aligned}
\|\partial_hE\,\mathbf1_{\{\mathcal N\le q\}}\|
&\le C_q\sqrt s\sqrt{n+q}\rho^2|h|/s,\\
\|\partial_h\partial_kE\,\mathbf1_{\{\mathcal N\le q\}}\|
&\le C_q\sqrt s\sqrt{n+q}\rho^2|h||k|/s^2.
\end{aligned}
\tag{16}
$$

At the evaluation point choose a local normalized section with $\langle\chi,\partial_h\chi\rangle=0$. Differentiating $E\chi=0$ gives

$$
(1-P)\partial_h\chi=-R(\partial_hE)\chi.
\tag{17}
$$

In the frozen normal form, $E$ and $R$ preserve $\mathcal N$, while a differentiated charge changes it by at most two. Consequently the vector in (17) has occupation at most two. Its norm is at most $C\sqrt n\rho^3|h|/s$.

Differentiate again. The perpendicular second derivative is obtained by applying $-R$ to

$$
(\partial_h\partial_kE)\chi
+(\partial_hE)\partial_k\chi
+(\partial_kE)\partial_h\chi.
\tag{18}
$$

Its occupation is at most four, and (15)--(16) bound it by $Cn\rho^6|h||k|/s^2$. A local normalized-overlap phase makes the remaining ground component real and fixes it by normalization; its magnitude is bounded by the product of the first derivative bounds. Differentiating $P=|\chi\rangle\langle\chi|$ now proves (3). The ranges of $P$, $\partial P$, and $\partial^2P$ lie in frozen occupation at most zero, two, and four, respectively. Combining this fact with (13) proves (2).

## Slow commutator

Choose an orthonormal real basis of slow directions and write $c_\mu=c_w(e_\mu)$, so $\{c_\mu,c_\nu\}=\delta_{\mu\nu}$. The even projection commutes with every slow Clifford coefficient and potential multiplier. Thus

$$
[D^s_w,P]=-i\sum_{\mu=1}^{d_0}c_\mu\partial_\mu P.
\tag{19}
$$

Put $u_\mu=(1-P)\partial_\mu\chi$. Independently of the phase,

$$
\partial_\mu P
=|u_\mu\rangle\langle\chi|
+|\chi\rangle\langle u_\mu|.
\tag{20}
$$

The Clifford sum in (19) is off diagonal between the fast line and its orthogonal complement. Its column is $W=\sum_\mu c_\mu\otimes u_\mu$. The positive Gram matrix of the $u_\mu$ gives

$$
\|W\|^2\le\sum_\mu\|u_\mu\|^2.
\tag{21}
$$

For example, decompose that Gram matrix into positive rank-one matrices and use $\|\sum_\mu z_\mu c_\mu\|\le|z|$ for complex $z$. The opposite off-diagonal block is $W^*$, so the full norm is $\|W\|$. Equations (3) and (21) prove (4). The same argument controls the normal derivative term $(1-P)D^s_w(\chi\eta)$ and its adjoint contraction against an arbitrary fast vector. Fast moments can be added using (2).

## Equivariant phase

Let $\mathsf Cb=c(b)$ retain only the scalar center of each block in direction $9$, and set all other components to zero. This is an orthogonal linear projection in the slow trace metric. Define

$$
\gamma_b(t)=\mathsf Cb+t(I-\mathsf C)b,
\qquad 0\le t\le1.
\tag{22}
$$

Every ordered gap along this path is at least the gap at $b$: the difference of the two block means is at least their separating spectral gap, and the cross-block Hermitian difference along (22) is their convex combination. Also

$$
\|\gamma_b(t)\|\le B,
\qquad
\|\dot\gamma_b(t)\|\le B,
\qquad
\|D_b\gamma_b(t)[h]\|\le|h|.
\tag{23}
$$

At $c(b)$ take the positive real product Gaussian and its fixed fermion vacuum. Its Berry one-form vanishes: the spin direction and ordering are fixed, while changing the positive oscillator frequencies changes only a real normalized Gaussian. Transport this section along (22) by the unitary projection transport generated by $[\dot P,P]$. This defines the global $\chi(b)$ in the result. The path, initial section, and transport are block-gauge equivariant, and the section stays even and neutral.

The curvature is determined by $P$, independently of phase. Equations (3) and the standard differentiated rank-one identity give

$$
|F(h,k)|\le C\|\partial_hP\|\|\partial_kP\|,
\qquad
|\partial_lF(h,k)|
\le C\left(
\|\partial_lP\|\|\partial_hP\|\|\partial_kP\|
+\sum_{\rm cyclic}
\|\partial_l\partial_hP\|\|\partial_kP\|\right).
\tag{24}
$$

These prove the curvature bounds in (6). With $F=dA$, the homotopy formula for the transported phase is

$$
A_b(h)=\int_0^1
F_{\gamma_b(t)}
\bigl(\dot\gamma_b(t),D_b\gamma_b(t)[h]\bigr)\,dt.
\tag{25}
$$

The pullback of $A$ at the initial scalar center is zero. Applying (23)--(24) to (25) gives $|A(h)|\le CnB\rho^6|h|/s^2\le Cn\rho^7|h|/s$. Differentiating (25) once adds a curvature derivative contracted with $\dot\gamma$ and a curvature term contracted with $(I-\mathsf C)k$. This proves the remaining connection bound in (6).

No fixed scalar reference or external length was introduced. The construction is defined on the whole ordered cone. Its estimates are pointwise homogeneous: at a given $b$ one may insert any valid local $s$ and $B\ge|b|$, while the section itself does not depend on either choice. Under $b\mapsto\lambda b$, the construction respects the fast dilation $f(t)\mapsto\lambda^{n/4}f(\sqrt\lambda\,t)$.

Finally,

$$
\partial_h\chi=(\partial_hP)\chi+iA(h)\chi.
\tag{26}
$$

Differentiating (26) once, and applying (3) and (6), proves (7). The first and second section derivatives remain in frozen occupation at most two and four, respectively, since phase changes add only the ground and preceding derivative components. Equation (13) supplies their claimed fast moments.

## Gauge covariant form

For a change of block frame $g$, let $U_f(g)$ act on the fast bosons and fermions. Equivariance gives

$$
P(gbg^{-1})=U_f(g)P(b)U_f(g)^{-1},
\qquad
\chi(gbg^{-1})=U_f(g)\chi(b).
\tag{27}
$$

For a block-diagonal Lie algebra element $a$, its infinitesimal form is

$$
dP_b([a,b])=[dU_f(a),P(b)].
\tag{28}
$$

Thus in a varying block gauge frame the covariant differential is exactly $\nabla P=dP_b(\nabla b)$, with the same bounds as (2)--(4). The fast moment operator is invariant under these frame changes. Although $dU_f(a)$ includes an unbounded orbital generator, its commutator in (28) is the bounded finite-rank derivative already estimated. A second covariant derivative is $d^2P(\nabla b,\nabla b)+dP(\nabla^2b)$, with the corresponding two bounds from (3).

This statement concerns gauge changes inside the ordered block group. The connection that moves the ordered color subspaces inside the ambient color space is part of the relative slice geometry and must still be accounted for in the actual charge comparison.

## Coefficient estimate

The estimates give a useful consequence without assuming that an input vector already lies on the fast line. On a slow domain, define the contraction

$$
\eta(b)=\langle\chi(b),u(b,\cdot)\rangle_f.
\tag{29}
$$

For any slow charge, differentiation of this contraction produces the normal term estimated by (21) and the scalar Berry term. The normal term acts only on $(1-P)u$. The Berry term is Clifford multiplication by the real covector $A$, whose norm is $|A|/\sqrt2$. Consequently, with

$$
L_P(b)=\frac{C\sqrt{d_0n}\rho^3}{s},
\qquad
L_A(b)=\frac{Cn\rho^7}{s},
\qquad
\Lambda=L_P+L_A,
\tag{30}
$$

one has

$$
\begin{aligned}
\|D^s_w\eta\|
&\le\|\langle\chi,D^s_wu\rangle_f\|
+\|L_P(1-P)u\|+\|L_A\eta\|\\
&\le\|D^s_wu\|+\|\Lambda u\|.
\end{aligned}
\tag{31}
$$

The same constant works for all sixteen slow charges. Applying the Hilbert direct-sum triangle inequality to their averaged form gives

$$
\boxed{
q_s(\eta)^{1/2}
\le q_s(u)^{1/2}
+\|L_P(1-P)u\|+\|L_A\eta\|.
}
\tag{32}
$$

Initially (31)--(32) hold for smooth compactly supported vectors. Local approximation and closure extend them whenever the right side is finite. A physical slice vector has the ordinary block-gauge equivariance, and (27) makes $\eta$ an ordinary physical slow coefficient without an additional scalar character. The estimate itself remains valid on kinematic vectors.

For a first-root scale $s\ge c\tau r/N^{3/2}$ and $B\le r$, with $0<\tau\le1$, the bounds $n\le8N^2$ and $d_0\le9N^2$ give

$$
\|[D^s_w,P]\|\le C\tau^{-4}N^8/r,
\qquad
\boxed{\ \Lambda\le C\tau^{-8}N^{14}/r.\ }
\tag{33}
$$

For vectors supported beyond $r\ge R$, the connection contribution to the square-root form comparison is therefore at most $C\tau^{-8}N^{14}R^{-1}\|u\|$. If the original slow energy is $O(N^{-1})$, the sufficient condition $R\gg\tau^{-8}N^{29/2}$ makes its induced energy error $o(N^{-1})$. These deliberately coarse polynomial losses leave room for improvement. They remove the derivative and phase obstruction; concentration of the actual vector onto $P$, and the actual moving-slice remainder, remain separate inputs to physical block extraction.
