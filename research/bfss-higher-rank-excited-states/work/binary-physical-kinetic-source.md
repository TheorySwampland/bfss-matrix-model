# Binary physical kinetic source

Date: 2026-10-23. Batch: 086. The [entry](../ENTRY.md) was read in full. This note turns the exact binary metric into an operator-source estimate on fixed polynomial-Gaussian normal columns. It uses the accepted associated-bundle differential in [multi-child ungauged normal form](multi-child-ungauged-normal-form.md), (14)–(18), and its explicit binary specialization in [binary normal geometry](su3-explicit-binary-normal-geometry.md), (15)–(23). No earlier certificate or numerical calculation is rerun.

The full coarse orbital covector is retained. In particular the estimate does not replace it by a bounded fermionic spin. The statement applies on a fixed angular patch, and hence on a finite subordinate local cover, inside

$$
R\le r\le2R,\qquad |B|\le K,\qquad |z|<1,
\qquad Y=T_bz\in N_b,
\tag{1}
$$

for fixed $K$ and sufficiently large $R$. Normal and slow cutoffs can be inserted; their derivatives are part of the source.

## Exact inverse metric

Write $D_b$ for independent child momenta and canonical horizontal center momenta, $p_z=-i\partial_z$, and $k=S^{-1/2}\eta$, with the complete coarse covector $\eta$. All adjoints below use base Lebesgue measure, normal fiber measure and invariant flag measure. Set

$$
h=D_b-C_t^*p_z,\qquad
M=\mathsf H^{-*}S^{1/2},\qquad
N=\mathsf H^{-*}\mathcal A_0^*,\qquad
\mathsf H=S^{1/2}-C_\ell\mathcal A_0.
\tag{2}
$$

The actual ambient covectors are exactly

$$
\xi_t=p_z,\qquad
\xi_\ell=Mk-Nh,\qquad
\xi_s=h-C_\ell^*\xi_\ell.
\tag{3}
$$

The binary color parity is essential here: the general-chart blocks $\mathsf D_Y$ and $\mathcal A_\ell$ vanish exactly. The remaining coefficients obey

$$
C_t,C_\ell,N=O_K(|z|/R),\qquad
M-I=O_K(|z|^2/R^2).
\tag{4}
$$

Their $j$th fast derivatives lower the displayed power of $|z|$ by $j$ until it reaches zero. A slow derivative gains $R^{-1}$. A scaled coarse derivative $k$ gains $R^{-1}$, with the ordinary smooth frame terms included. These follow directly from the linearity of $\mathcal A_0,C_\ell,C_t$ in $z$, the inverse formula in (2), and the homogeneous base derivatives of $T_b$ and $S^{\pm1/2}$. Only a fixed finite number of derivatives is used.

Let $\mathcal D=(D_b,p_z,k)$ and define $G$ by $|\xi_s|^2+|\xi_t|^2+|\xi_\ell|^2=\mathcal D^*G\mathcal D$ at the principal-symbol level. Expanding (3), rather than using a uniform scalar metric bound, gives

$$
\begin{array}{c|c}
\text{block of }G-I&\text{coefficient size}\\ \hline
bz,\ zb& O_K(|z|/R)\\
bo,\ ob& O_K(|z|/R)\\
bb,\ zz,\ oo,\ zo,\ oz& O_K(|z|^2/R^2).
\end{array}
\tag{5}
$$

Here $o$ labels the scaled orbital slot. For example the $bz$ block begins with $-C_t^*$, whereas the $zo$ block needs both one $C_t$ and one of $C_\ell,N$. There is no linear fast–fast metric error.

## Density and divergence

The exact density is $j=|\det\mathsf H|$. Factor it as

$$
\log j=\log\det S^{1/2}
+\log\det(I-S^{-1/2}C_\ell\mathcal A_0).
\tag{6}
$$

The second term is $O_K(|z|^2/R^2)$. Its fast derivatives through order two are respectively $O_K(|z|/R^2)$ and $O_K(R^{-2})$; slow derivatives gain $R^{-1}$. The first term has first and second slow derivatives $O_K(R^{-1})$ and $O_K(R^{-2})$, and no fast derivative. The invariant density is annihilated by the full coarse orbital derivative.

Consequently half-density flattening gives the exact local kinetic operator

$$
T_{\mathrm{flat}}=\frac12\mathcal D^*G\mathcal D+V_j,
\qquad
V_j=\frac14\operatorname{div}_{\nu}(G\,d\log j)
+\frac18|d\log j|_G^2,
\qquad \|V_j\|_{L^\infty}\le C_KR^{-2}.
\tag{7}
$$

For instance the largest mixed density contribution differentiates $G_{zb}d_b\log j=O_K(|z|/R^2)$ once in $z$, giving $O_K(R^{-2})$. This accounts for the possible fast derivative instead of estimating it by a slow derivative. Formal adjoints of the smooth horizontal and orbital frames supply only their usual bounded connection/divergence coefficients, of size $O(R^{-1})$ in the scaled frame. Thus (7) retains their lower-order terms.

With

$$
T_{\mathrm{ref}}=\frac12(D_b^*D_b+p_z^*p_z+k^*k),
\tag{8}
$$

the difference is exactly $\frac12\mathcal D^*(G-I)\mathcal D+V_j$. This is an operator identity on the smooth local core, not a form comparison alone.

## Polynomial-Gaussian column

Let $W(b,z)$ be a fixed finite collection of polynomial-Gaussian columns with covariance comparable to $R I$. Assume their normal moments and derivatives satisfy

$$
\|z^\alpha\partial_z^\beta\nabla_b^\gamma W\|
\le C_{\alpha\beta\gamma}R^{(|\beta|-|\alpha|)/2-|\gamma|},
\qquad |\alpha|+|\beta|\le4,\quad |\gamma|\le2.
\tag{9}
$$

The same finite bounds are assumed after ordinary coarse representation derivatives of $W$; each scaled coarse derivative contributes an additional $R^{-1}$. These are bounds on the columns and their finite-dimensional Clifford action, not on the unrestricted orbital derivatives of a coefficient. The quadratic band and its explicit first Yukawa graph correction in [nonlinear affine band](survivor-nonlinear-affine-band.md), (16), have this finite polynomial-Gaussian form. For the open bounded-child base in (1), the quadratic fiber must retain the child component parallel to the center as well. Its frequencies obey $\Omega=mI+O_K(1)$, rather than requiring the special transverse estimate $mI+O_K(m^{-1})$.

Indeed the quadratic coefficient is homogeneous of degree two in the complete base, has a positive spectral gap of order $R^2$, and its square root has derivatives $\partial_b^j\Omega=O_K(R^{1-j})$ for $j\le2$. The separated fermionic positive/negative projections are homogeneous of degree zero with derivatives $O_K(R^{-j})$. Differentiating the normalized Gaussian and the local fast Clifford ground therefore gives (9). Applying the linear Yukawa polynomial and the factor $1/(2m)$ preserves the estimates, as does its near-identity finite Gram normalization. This uses a full open base and does not treat the submanifold $B\cdot e=0$ as an open slow coordinate chart.

Let $f$ be an arbitrary smooth compactly supported coefficient, with every neutral component and all its orbital dependence retained. Write $\nabla_s$ for the complete reference slow derivative on the coefficient bundle, comprising the child/center derivative and the scaled coarse derivative. Define

$$
\|f\|_{\mathcal G_R^2}
=\|f\|+\sum_a\|\nabla_{s,a}f\|
+\sum_{a,b}\|\nabla_{s,a}\nabla_{s,b}f\|.
\tag{10}
$$

Leibniz differentiation of $Wf$ uses (9) for the column and leaves all coefficient derivatives in (10). In a local trivialization, coarse Clifford/connection action on $W$ is a bounded column action; it need not preserve the retained fiber. Its component outside that fiber is included in the estimate.

Equations (5)–(9) now yield the actual Hilbert-space source bound

$$
\boxed{
\|(T_{\mathrm{flat}}-T_{\mathrm{ref}})Wf\|
\le C_KR^{-1}\|f\|_{\mathcal G_R^2}.
}
\tag{11}
$$

The powers can be seen term by term. The $bz$ block contains $R^{-1}z\partial_z\nabla_b$ and its fast divergence, each costing $O(R^{-1})$ on one slow derivative. The $bo$ block has coefficient norm $O(R^{-3/2})$ on a Gaussian column and multiplies two slow/orbital derivatives. A quadratic $zz$ block has size $R^{-2}z^2\partial_z^2=O(R^{-2})$, including its first and second fast divergences. The $bb$ and $oo$ blocks have moment size $O(R^{-3})$ on two slow derivatives. The $zo$ block is at most $O(R^{-5/2})$ on one slow derivative. All remaining coefficient derivatives and $V_j$ are bounded by the right side of (11).

No bound on $\eta f$ or $\eta^2f$ is imposed independently of (10). In particular a family with growing orbital momentum pays for that growth in the graph norm. The result is covariant under a change of the finite smooth local frame.

## Cutoff and scope

A fixed radial fast cutoff supported in $|z|<1$ and equal to one on $|z|\le1/2$ changes (9)–(11) only by polynomial factors times $e^{-cR}$ for these columns. Its derivative source is included using the actual commutator

$$
[T_{\mathrm{flat}},\chi]
=-\langle d\chi,G\,d\rangle
-\frac12\operatorname{div}_\nu(G\,d\chi),
\tag{12}
$$

written on half-densities; equivalently it follows directly from (7). A base or angular cutoff contributes its first and second derivatives inside (10), with no assumption that the coefficient is an eigenvector.

Equation (11) quantifies the actual kinetic part of the physical reconstruction source, including density, gauge connection and the full orbit. The potential comparison, slow differentiation of the chosen spectral reconstruction, its time derivative and any propagated localization cost still need their own estimates. In particular an exact nonlinear affine spectral projector is not a finite polynomial-Gaussian column merely because it is close in unweighted operator norm; replacing the explicit graph column by that projector requires corresponding weighted derivative bounds. No such replacement or exponentially long propagation claim is made here. The new deduction awaits independent review.
