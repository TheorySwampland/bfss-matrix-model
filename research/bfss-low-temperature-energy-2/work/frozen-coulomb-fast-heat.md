# Frozen Coulomb fast heat

A fixed orthogonal gauge slice removes the separating-axis hypothesis from the frozen charged fast heat estimate. At arbitrary separated vector centers, its exact frozen principal momentum map differs from the scalar-center horizontal momentum by a dimension-independent relative internal-block error. The resulting linear Dirac coefficient matrix is uniformly close to the scalar-center matrix, so the spinor-averaged determinant argument gives a common charged fast heat bound proportional to the rank defect.

This is a frozen local result. The exact slice density, its derivatives, the fermionic part of Gauss' law, and the normal-coordinate dependence of the principal momentum map remain terms in the actual local operator. No bound for their full heat contribution is supplied here. The [entry](../ENTRY.md) was read in full, and the Markdown style skill was applied. The deduction has not undergone independent review.

## Fixed normal slice

Let \(c=(c_1,\ldots,c_9)\) be scalar on blocks of sizes \(n_1,\ldots,n_k\), with distinct vector centers. Write

\[
\mathfrak g=\mathfrak k\oplus\mathfrak n,
\qquad
\mathfrak k=
\left(\bigoplus_i\mathfrak u(n_i)\right)\cap\mathfrak{su}(N),
\qquad
\Delta=\dim\mathfrak n=N^2-\sum_i n_i^2.
\tag{1}
\]

Use the real Hermitian Lie bracket \([X,Y]_R=-i[X,Y]\) and the trace metric. For a tuple \(x\), define the infinitesimal orbit map

\[
\mathcal G_xw=([w,x_I]_R)_{I=1}^9,
\qquad w\in\mathfrak n.
\tag{2}
\]

At \(c\), its image is in \(\mathfrak n^9\). The fixed normal space is

\[
\mathcal H_c=\ker\mathcal G_c^*\subset\mathfrak n^9,
\qquad \dim\mathcal H_c=8\Delta.
\tag{3}
\]

On the real color space joining blocks \(i,j\), put \(\lambda_{ij}=c_i-c_j\) and \(r_{ij}=|\lambda_{ij}|>0\). There,

\[
\mathcal G_c^*\mathcal G_c=r_{ij}^2I,
\qquad
\mathcal H_c=\{z:\lambda_{ij}\cdot z=0\}.
\tag{4}
\]

Consider the affine slice

\[
x=b+z,
\qquad b=c+B\in\mathfrak k^9,
\qquad z\in\mathcal H_c.
\tag{5}
\]

The internal matrices \(B_I\) are block diagonal and need not commute. Assume on each pair that

\[
\|L_{B_{I,i}}-R_{B_{I,j}}\|\le\varepsilon r_{ij},
\qquad 1\le I\le9.
\tag{6}
\]

The induced pair orbit map obeys

\[
\|\mathcal G_B\|\le3\varepsilon r_{ij},
\qquad
\|\mathcal G_b^*\mathcal G_c-r_{ij}^2I\|
\le3\varepsilon r_{ij}^2.
\tag{7}
\]

Thus \(3\varepsilon<1\) makes the differential of the orbit-plus-slice map invertible at \((b,0)\). The inverse function theorem supplies an actual local gauge slice at every such point. The neighborhood size is not asserted to be uniform in rank or across all separated configurations. No spatial axis or lower bound for a projected center separation is used in (3)–(7).

## Exact frozen principal momentum

Let \(p\in\mathcal H_c\) denote the canonical normal momentum in the orthonormal coordinates of the fixed slice. At \(z=0\), its ambient off-block momentum has the decomposition

\[
p_{\rm amb}=p+\mathcal G_c\xi.
\tag{8}
\]

The off-block Gauss equation is

\[
\mathcal G_b^*p_{\rm amb}=-G_F^{\mathfrak n}.
\tag{9}
\]

Since the orbit tangent at a block-diagonal \(b\) has no block-diagonal component, there is no slow derivative in (9) at \(z=0\). Solving (8)–(9) gives

\[
p_{\rm amb}
=T_bp-\mathcal G_c(\mathcal G_b^*\mathcal G_c)^{-1}
G_F^{\mathfrak n},
\qquad
\boxed{
T_b=I_{\mathcal H_c}
-\mathcal G_c(\mathcal G_b^*\mathcal G_c)^{-1}
\mathcal G_b^*\big|_{\mathcal H_c}.
}
\tag{10}
\]

The second term outside \(T_bp\) is a fermion multiplication term. It is retained in the exact operator, but it is not part of its principal fast momentum coefficient. Since \(\mathcal G_c^*p=0\), the final factor in \(T_b-I\) is \(\mathcal G_B^*p\). Equations (7) and (10) imply, pair by pair,

\[
\boxed{
\|T_b-I_{\mathcal H_c}\|
\le\frac{3\varepsilon}{1-3\varepsilon}.
}
\tag{11}
\]

This estimate is uniform in both block dimensions and all ratios between different pair separations. It also exhibits the retained normal kinetic metric: the frozen scalar kinetic form is \(p^{\mathsf T}T_b^*T_bp/(2N)\), not the form obtained by dropping the eliminated momentum.

## Frozen linear supercharge

Fix a real unit spinor \(v\). Keep the exact normal derivative coefficient at \(z=0\), and the part of the quadratic supercharge multiplier linear in \(z\). Define

\[
E_v^{\mathrm C}(b)
=\frac1{\sqrt N}\,\psi_f(\Gamma v)\cdot T_bp_z
+\sqrt N\,L_v^{(1)}(b;z),
\tag{12}
\]

where \(L_v^{(1)}\) in (12) denotes the bilinear bracket coefficient before its displayed \(\sqrt N\) factor. Equivalently, it is the coefficient obtained from the original supercharge by replacing \([x_I,x_J]_R\) with \([b_I,z_J]_R+[z_I,b_J]_R\). The sign convention is the same as the original charge and does not affect the coefficient-norm estimate below.

This definition includes the whole frozen physical normal metric. It excludes, and does not set to zero, the fermion multiplier explicitly displayed in (10), the slice-density terms, all slow derivatives, all normal-coordinate dependence of the kinetic coefficients, and the quadratic normal multiplier.

For one pair make the canonical rescaling

\[
Q=\sqrt{Nr_{ij}}\,z,
\qquad P=p_z/\sqrt{Nr_{ij}},
\qquad \Xi=(P,Q).
\tag{13}
\]

There are \(D_{ij}=16n_in_j\) real normal coordinates and \(2D_{ij}\) real fast Majoranas. Thus

\[
E_{v,ij}^{\mathrm C}(b)
=\sqrt{r_{ij}}\,\theta_{ij}^{\mathsf T}
C_{v,ij}^{\mathrm C}(b)\Xi_{ij},
\qquad C_{v,ij}^{\mathrm C}(b)\in\mathbb R^{2D_{ij}\times2D_{ij}}.
\tag{14}
\]

The matrix is real and linear in \(v\). At \(b=c\), it is exactly the usual perpendicular-slice scalar-center coefficient. The kinetic change is bounded by (11). The linear potential changes by a fixed finite sum of the nine coefficient errors in (6), with fixed gamma-matrix norm. Consequently, for \(\varepsilon\le1/6\),

\[
\boxed{
\sup_{|v|=1}
\|C_{v,ij}^{\mathrm C}(b)-C_{v,ij}^{\mathrm C}(c)\|
\le C\varepsilon.
}
\tag{15}
\]

The numerical constant is independent of rank, pair, center direction, and relative sizes of different center gaps. In particular there is no separating-axis factor \(\sigma^{-2}\).

## Full charged heat

For each pair choose a unit spatial vector \(n\perp\lambda_{ij}\), and choose a real unit spinor \(v_{ij}\) in the \(+1\) eigenspace of \(\Gamma(n)\). Then

\[
v_{ij}^{\mathsf T}\Gamma^Iv_{ij}=n^I.
\tag{16}
\]

Indeed, \(\Gamma(n)\) anticommutes with \(\Gamma(u)\) for every \(u\perp n\), so all transverse expectations vanish, while the expectation in the \(n\) direction equals one. The magnetic central charge coefficient for this pair is therefore zero. In the coordinates (13),

\[
C_{v_{ij},ij}^{\mathrm C}(c)^{\mathsf T}
C_{v_{ij},ij}^{\mathrm C}(c)=I.
\tag{17}
\]

For a fixed sufficiently small universal \(\varepsilon\), (15) and (17) give

\[
\sup_{|v|=1}\|C_{v,ij}^{\mathrm C}(b)\|\le2,
\qquad
s_{\min}(C_{v_{ij},ij}^{\mathrm C}(b))\ge\frac12.
\tag{18}
\]

The homogeneous determinant lemma and exact frequency matching in [spinor-averaged charged heat](spinor-averaged-charged-heat.md) now apply with constants independent of the center geometry. Since \(\sum_{i<j}D_{ij}=8\Delta\), they prove

\[
\boxed{
\int_{S^{15}}
\log\operatorname{Tr}_{\rm full}
e^{-\beta_0 E_v^{\mathrm C}(b)^2}\,dv
\le C_{b_0}\Delta,
\qquad
\beta_0\min_{i<j}r_{ij}\ge b_0>0.
}
\tag{19}
\]

In particular, one common spinor \(v_*\) satisfies

\[
\boxed{
\operatorname{Tr}_{\rm full}
e^{-\beta E_{v_*}^{\mathrm C}(b)^2}
\le e^{C_{b_0}\Delta},
\qquad \beta\ge\beta_0.
}
\tag{20}
\]

The trace includes every charged normal oscillator state. Different pair summands anticommute because their normal coordinates and fast Majoranas are disjoint; their internal block coefficients are frozen numerical matrices. Hence their full traces multiply before the spinor average is taken. Separate rootwise or central-torus neutrality is unnecessary.

## What the coordinate change retains

Unlike a spectral slice of one matrix, the fixed Coulomb slice generally has a density depending on the normal coordinates. Up to the fixed normalization of the off-block orbit measure, the Jacobian at \(x=b+z\) is

\[
j_c(b,z)
=\frac{\left|\det_{\mathfrak n}
\bigl(\mathcal G_c^*\mathcal G_{b+z}\bigr)\right|}
{\det_{\mathfrak n}(\mathcal G_c^*\mathcal G_c)^{1/2}}.
\tag{21}
\]

This follows by decomposing ambient tangent vectors orthogonally into the fixed slice and \(\operatorname{ran}\mathcal G_c\): the gauge differential's normal block is \((\mathcal G_c^*\mathcal G_c)^{-1/2}\mathcal G_c^*\mathcal G_{b+z}\). The remaining coordinate columns have identity diagonal blocks. Formula (21) is local, where that gauge differential is invertible.

Half-density conjugation therefore contributes derivatives of \(\log j_c\), including normal derivatives. No analogue of the spectral-slice harmonic cancellation is asserted for (21). Away from \(z=0\), Gauss' law also contains normal-coordinate times normal and slow momentum terms. The omitted fermionic term in (10), after Clifford contraction, is another actual coefficient of the local charge.

These terms identify the remaining transfer problem. Equations (19)–(20) remove the cone requirement from the frozen charged oscillator estimate; they do not remove the moving slice, density, interaction, or common physical gauge constraints from the desired local Dirichlet heat bound.
