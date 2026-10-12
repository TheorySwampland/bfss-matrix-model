# SU(4) classical channel envelope

Date: 2026-10-12. Status: new complete classical derivation, pending independent review. The unit [ENTRY.md](../ENTRY.md) was read in full. This note explores the two-excited-cluster route beyond the completed SU(3) classical obstruction. It gives no quantum eigenvalue or quantum threshold theorem.

## Result

Let the total spatial angular two-form have nonnegative skew singular values $\lambda_1\ge\lambda_2\ge\lambda_3\ge\lambda_4\ge0$, and use the classical BFSS normalization of [the problem](../input/69-bfss-higher-rank-excited-states.md). The infimum over every proper SU(4) breakup partition is exactly

$$
\boxed{
\tau_{4,\mathrm{cl}}(\lambda)
=F(\lambda_3,\lambda_4,0)
=\frac3{2^{2/3}}(\lambda_3\lambda_4)^{2/3}.
}
\tag{1}
$$

Here $F$ is the exact Gauss-constrained SU(2) classical energy in [su2-classical-minimum.md](su2-classical-minimum.md). The $3+1$, $2+2$, and $2+1+1$ channels each have the same infimum. Their infima allow further internal separation; an internal continuum is not discarded when a channel is named. For $\lambda_4>0$, the all-singleton channel cannot carry the prescribed angular spectrum.

There is also an exact result for two internal SU(2) blocks before adding relative orbital angular momentum. If their combined internal angular spectrum is $\eta=(a,b,c,d)$, with $a\ge b\ge c\ge d\ge0$, then

$$
\boxed{
M(\eta):=\inf(H_2^{(1)}+H_2^{(2)})
=\min\left\{
F(b,c,d),\;
\frac3{2^{2/3}}
\left[(ad)^{2/3}+(bc)^{2/3}\right]
\right\}.
}
\tag{2}
$$

The infimum fixes the combined angular two-form, imposes each block's Gauss law, and includes every orientation and momentum assignment. It is not restricted to mutually aligned rotators.

For a rectangular total spectrum $(k,k,k,k)$ and relative orbital magnitude $\ell$, equation (2) implies

$$
H_{2+2}\ge C_*(k-\ell)_+^{4/3},
\qquad
C_*:=\frac9{2^{4/3}},
\tag{3}
$$

whereas the lowest classical breakup coefficient is

$$
\tau_{4,\mathrm{cl}}(k,k,k,k)=D_*k^{4/3},
\qquad D_*:=\frac3{2^{2/3}}.
\tag{4}
$$

In particular, a channel configuration whose energy approaches the lowest threshold must obey

$$
\liminf_{k\to\infty}\frac{\ell}{k}
\ge1-\left(\frac{D_*}{C_*}\right)^{3/4}
=0.3795967605\ldots.
\tag{5}
$$

The low-relative-orbital molecular branch has a leading energy gap: if $\ell=o(k)$, its internal coefficient is at least $C_*$, almost $1.89$ times the lowest coefficient $D_*$. Under the usual conditional size and attractive-tail estimates, raising the relative orbital magnitude enough to approach the threshold instead brings back the exterior centrifugal obstruction. Neither branch yields a classical reason to expect new two-cluster binding.

## Disjoint-block reduction

For each SU(2) block separately, rotate its three color columns so that its coordinate Gram matrix is diagonal. Write the resulting spatial columns as $x_i,p_i$ and set

$$
q_i=|x_i|^2,\qquad y_i=\sqrt{q_i}|p_i|.
$$

Columns belonging to different blocks need not be orthogonal. No argument below assumes that they are. Within each block the potential is exactly the sum of its three pair products, while the angular two-form is the sum of all column bivectors. Thus for two blocks, with or without a mass-normalized relative center column,

$$
T\ge\frac12\sum_i\frac{y_i^2}{q_i},\qquad
V=\sum_{\{i,j\}\in\mathcal E}q_iq_j,\qquad
L=\sum_i x_i\wedge p_i.
\tag{6}
$$

The graph $\mathcal E$ is two disjoint triangles. A relative center contributes one isolated vertex. Its mass normalization changes neither the product $x\wedge p$ nor the form of (6). A zero coordinate column contributes no angular momentum; its momentum can be deleted. A column with $y_i=0$ can also be deleted from this lower comparison because the potential is coordinatewise nondecreasing.

The nuclear best-rank-approximation argument from [full-classical-obstruction.md](full-classical-obstruction.md#nuclear-majorization) applies without any orthogonality hypothesis on the columns. If $S=\sum_i y_i$ and $\eta=(a,b,c,d)$ is the angular spectrum, it gives

$$
y\prec\Lambda,
\qquad
\Lambda=(S-b-c-d,b,c,d,0,\ldots,0),
\qquad S-b-c-d\ge a.
\tag{7}
$$

To recall the argument, deletion of any $r$ column bivectors leaves a rank-$2r$ approximation to $L$. Its nuclear error is at least twice the sum of the remaining skew singular values and at most twice the sum of the remaining $y_i$. Deleting the largest $y_i$ yields every tail inequality required by (7).

Fix $u_i=y_i/q_i>0$ and define

$$
f(z)=\frac12\sum_i u_i z_i
+\sum_{\{i,j\}\in\mathcal E}\frac{z_i z_j}{u_i u_j}.
\tag{8}
$$

Then $H\ge f(y)$. Along a coordinate-exchange line $z+t e_i-t e_j$, all terms are affine except a possible edge $\{i,j\}$, and therefore

$$
\frac{d^2}{dt^2}f(z+t e_i-t e_j)
=
\begin{cases}
-2/(u_i u_j),&\{i,j\}\in\mathcal E,\\
0,&\{i,j\}\notin\mathcal E.
\end{cases}
\tag{9}
$$

Thus $f$ is concave along every exchange direction. Every edge of a permutahedron has one of these directions, so a minimum on the permutahedron of $\Lambda$ occurs at a vertex. This is the same face-reduction argument used in the cited SU(3) proof, now with an exact disjoint-triangle potential. Consequently

$$
H\ge\min_{z\in\operatorname{Perm}(\Lambda)}f(z).
\tag{10}
$$

Only four nonzero angular charges survive. They are assigned to the available triangle and isolated-vertex slots. On a triangle, the contribution at a vertex is bounded below by $F$ of its assigned charges, padded by zeros. The excess in the first entry of $\Lambda$ can be lowered to $a$ because $F$ is coordinatewise nondecreasing. This proves a finite partition lower bound for completely general two-block configurations.

## Internal envelope

With no relative column there are two triangles, each with capacity three. Four positive charges can be assigned only as $3+1$ or $2+2$.

For a $3+1$ assignment, the single charge has infimum zero. Among the possible triples the cheapest is $(b,c,d)$, by monotonicity. For a $2+2$ assignment, the costs are

$$
D_*\left[(ab)^{2/3}+(cd)^{2/3}\right],\quad
D_*\left[(ac)^{2/3}+(bd)^{2/3}\right],\quad
D_*\left[(ad)^{2/3}+(bc)^{2/3}\right].
\tag{11}
$$

The last is smallest. Indeed, with $A=a^{2/3}\ge B=b^{2/3}\ge C=c^{2/3}\ge D=d^{2/3}$, the differences from $AD+BC$ are $(A-C)(B-D)$ and $(A-B)(C-D)$, both nonnegative. This proves the lower bound (2). Zero charges follow by continuity.

Every displayed partition is realizable. Allocate its assigned angular charges to disjoint spatial two-planes and use the exact paired SU(2) minimizing configurations separately in the two blocks. Four planes use only eight spatial dimensions. Gauss law holds in each block. A one-charge block has energy tending to zero as its radius tends to infinity at fixed angular bivector. Thus the partition lower bound is sharp, proving (2) rather than only an estimate.

At $a=b=c=d=k$ the two alternatives are $C_*k^{4/3}$ and $2D_*k^{4/3}$. Since $C_*<2D_*$, the exact combined internal infimum is $C_*k^{4/3}$.

## Proper breakup

For $2+2$ include the isolated relative column in (6). Four positive charges are now assigned among two triangles and one isolated slot. At least one triangle receives two or more charges. Any pair chosen from the four charges has larger entry at least $\lambda_3$ and smaller entry at least $\lambda_4$, so that triangle alone costs at least $F(\lambda_3,\lambda_4,0)$. All other contributions are nonnegative. Conversely, let the relative column carry $\lambda_1$, one SU(2) block carry only $\lambda_2$, and the other carry $(\lambda_3,\lambda_4,0)$. Send the first two corresponding radii to infinity. This realizes the lower infimum; the interblock separation can grow faster than the internal radius, so the construction remains in a genuine asymptotic $2+2$ region before its further internal breakup.

For $2+1+1$, replace the graph by one triangle and two isolated relative columns. The same four-charge argument forces the triangle to receive a pair, and the same lower bound follows. Assign $(\lambda_3,\lambda_4)$ to it and $\lambda_1,\lambda_2$ to the two free columns to obtain equality in the infimum.

For $3+1$, write $L=L_3+L_{\mathrm{rel}}$. The latter is simple. Hermitian eigenvalue interlacing gives $\mu_i\ge\lambda_{i+1}$ for the first three internal skew singular values. The full SU(3) classical inequality therefore gives

$$
H_3\ge F(\mu_2,\mu_3,\mu_4)
\ge F(\lambda_3,\lambda_4,0).
\tag{12}
$$

Its sharpness is obtained by the nested SU(2)$+1$ internal configuration and the external singleton. The all-singleton partition has only three relative columns and therefore angular rank at most six. It is unavailable if $\lambda_4>0$. These are all proper partitions of four, proving (1). When $\lambda_4=0$, three free Cartan columns give the zero infimum directly.

## Molecular consequence

Suppose the total angular spectrum is $(k,k,k,k)$ and the relative simple two-form has magnitude $\ell=\|iL_{\mathrm{rel}}\|_{\mathrm{op}}$. Weyl's Hermitian eigenvalue inequality applied to $iL_{\mathrm{int}}=iL-iL_{\mathrm{rel}}$ shows that all four positive internal skew singular values are at least $(k-\ell)_+$. The right side of (2) is coordinatewise nondecreasing and homogeneous of degree $4/3$. This proves (3). Combining it with an energy upper bound $D_*k^{4/3}+o(k^{4/3})$ gives (5).

Numerically,

$$
C_*=3.5716523669\ldots,\qquad
D_*=1.8898815748\ldots,\qquad
C_*/D_*=1.8898815748\ldots.
$$

This treats the most tempting alternative to the single-excited-cluster mechanism: two excited SU(2) clusters with small relative orbital angular momentum. Small orbital momentum would avoid a centrifugal barrier, but it raises their internal leading energy far above the allowed nested breakup continuum.

For comparison with a proposed quantum exterior construction, assume that a controlled two-cluster effective Hamiltonian has source scale $a_k\asymp k^{1/3}$, attractive coefficient $C_k=O(k^{8/3})$, and validity radius $R_k=\kappa_k a_k$ with $\kappa_k\to\infty$. These are additional hypotheses, not conclusions of this note. If $\ell\ge c k$, the ratio of attractive dimensionless strength to centrifugal strength satisfies

$$
\frac{2\mu C_k/R_k^5}{(\ell+7/2)^2}
=O\left(\frac1{k\kappa_k^5}\right)\longrightarrow0.
\tag{13}
$$

The radial Hardy criterion in [excited-cluster-binding.md](excited-cluster-binding.md#exterior-binding-criterion) then excludes a negative exterior level in that favorable scalar comparison. If $\ell=o(k)$ instead, the maximal exterior lowering is only $C_k/R_k^7=O(k^{1/3}\kappa_k^{-7})$, much smaller than the $O(k^{4/3})$ classical internal gap. Thus neither end of this molecular proposal supplies a favorable large-$k$ leading coefficient.

The actual quantum SU(4) essential threshold, fermionic shifts, uniform semiclassical transfer, effective attractive sign, and channel-mixing remainder have not been proved here. Equations (1)–(5) are exact classical results. They identify a sharper target for a future finite-shape SU(4) variational search and a quantitative obstruction to the particular exterior molecular route. They do not establish a global SU(4) classical inequality, exclude quantum core binding, or settle the higher-rank positive-point-spectrum assertion.
