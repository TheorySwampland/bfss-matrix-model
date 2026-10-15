# Isotropic harmonic cubic

Date: 2026-10-16. Batch: 045. The unit [ENTRY](../ENTRY.md) was reread fully. This note proves the global classification left open by the local tetrahedral analysis in [active spin-three quartic](active-spin-three-quartic.md). The complete negative-plane polynomial from [active spin-one quartic](active-spin-one-quartic.md#spin-three-coupling) is used only for the final consequence. No old coefficient or certificate is rerun. The new algebra awaits independent review.

## Result

Let $C_{ijk}$ be a nonzero real, fully symmetric, trace-free tensor on $\mathbb R^3$, let $C_i=(C_{ijk})_{jk}$, and define

$$
Q_{ij}=\operatorname{Tr}(C_iC_j),\qquad
n=\sum_{ijk}C_{ijk}^2=\operatorname{Tr}Q.
$$

Then

$$
\boxed{\quad
Q=\frac n3I
\quad\Longleftrightarrow\quad
C=\gamma\,g\cdot C^\star
\text{ for some }g\in\operatorname{SO}(3),\ \gamma>0,
\quad}
\tag{1}
$$

where $C^\star_{ijk}=1$ when $(i,j,k)$ is a permutation of $(1,2,3)$ and is zero otherwise. Its polynomial is $6xyz$, and $\|C^\star\|^2=6$. Thus the positive amplitude in (1) is $\gamma=\sqrt{n/6}$. A proper rotation sends $C^\star$ to $-C^\star$, so positive amplitudes already include both signs.

There are no additional isotropic harmonic-cubic orbits. The nonzero zero cone is the smooth four-dimensional manifold

$$
\mathcal C_c^\times\simeq(0,\infty)\times\operatorname{SO}(3)/T,
\tag{2}
$$

where $T$ is the order-twelve proper tetrahedral stabilizer. Its unit link has dimension three. The statement concerns real tensors, as required by the configuration space here; no complex-tensor classification is asserted.

## Complementary Cartan plane

Put $q=n/3>0$ and normalize the slices by $A_i=C_i/\sqrt q$. Isotropy says that $A_1,A_2,A_3$ are an orthonormal triple in the five-dimensional Euclidean space

$$
W=\operatorname{Sym}_0(3,\mathbb R),\qquad
\langle A,B\rangle=\operatorname{Tr}(AB).
$$

Total symmetry supplies a second identity:

$$
\left(\sum_i C_i^2\right)_{jk}
=\sum_{i\ell}C_{ij\ell}C_{i\ell k}
=\sum_{i\ell}C_{ji\ell}C_{ki\ell}
=Q_{jk}.
$$

Consequently

$$
\sum_{i=1}^3A_i^2=I.
\tag{3}
$$

Extend the triple to an orthonormal basis of $W$ by two matrices $B,D$. For every orthonormal basis $E_1,\ldots,E_5$ of $W$,

$$
\sum_{A=1}^5E_A^2=\frac53I.
\tag{4}
$$

The sum is unchanged by orthogonal changes of basis in $W$. It can be evaluated using the three matrices $(e_{ij}+e_{ji})/\sqrt2$, $i<j$, and the diagonal pair $\operatorname{diag}(1,-1,0)/\sqrt2$, $\operatorname{diag}(1,1,-2)/\sqrt6$. Equations (3) and (4) give

$$
B^2+D^2=\frac23I.
\tag{5}
$$

For any trace-orthonormal pair of real traceless symmetric $3\times3$ matrices, the following identity holds:

$$
\boxed{\quad
\|[B,D]\|_F^2
=3\left\|B^2+D^2-\frac23I\right\|_F^2.
\quad}
\tag{6}
$$

To derive it, put $U=\operatorname{Tr}(B^2D^2)$ and $V=\operatorname{Tr}(BDBD)$. The traceless $3\times3$ identity $\operatorname{Tr}X^4=(\operatorname{Tr}X^2)^2/2$ gives $\operatorname{Tr}B^4=\operatorname{Tr}D^4=1/2$. Its quadratic coefficient for $X=B+tD$ gives $4U+2V=1$. Hence

$$
\|[B,D]\|_F^2=2(U-V)=6U-1,
\qquad
3\left\|B^2+D^2-\frac23I\right\|_F^2=6U-1,
$$

which proves (6). By (5), $B$ and $D$ commute. They are real symmetric matrices, so one orthogonal frame diagonalizes both. Its orientation may be chosen positive by reversing one eigenvector. Since they are linearly independent, they span the entire diagonal traceless plane in that frame.

Their orthogonal complement is therefore exactly the off-diagonal three-plane. Rotate **all three tensor indices** into this frame. The first-index rotation only mixes the slices, while the last two indices conjugate their matrices; hence every new slice remains in the off-diagonal plane. Thus

$$
C_{ijj}=0\qquad\text{for every }i,j.
\tag{7}
$$

By total symmetry, every tensor entry with a repeated index vanishes. The six remaining entries are equal, and nonzero because $C\ne0$. This proves the forward implication in (1). Conversely $C=\gamma C^\star$ has $Q=2\gamma^2I$ and $n=6\gamma^2$, and these identities are rotation covariant.

This proof also reconstructs the cubic's three unoriented orthogonal axes: take the orthogonal complement of the slice image in $W$ and simultaneously diagonalize it. The complementary Cartan plane is determined by the tensor, independently of the choice of the pair $B,D$.

## Explicit critical-axis form

An elementary normal form gives a concrete factorization as well. Let $f(x)=C_{ijk}x_ix_jx_k$. Because $f$ is a nonzero odd cubic, it has a positive maximum $\lambda$ on the unit sphere. Put that maximum at $e_3$. Sphere criticality gives $C_{133}=C_{233}=0$ and $C_{333}=\lambda>0$. Rotate the first two axes so that the tangential symmetric matrix $C_{3ab}$ is diagonal, giving $C_{123}=0$.

Trace freedom and total symmetry now give

$$
C_1=\begin{pmatrix}A&B&u\\B&-A&0\\u&0&0\end{pmatrix},\qquad
C_2=\begin{pmatrix}B&-A&0\\-A&-B&v\\0&v&0\end{pmatrix},\qquad
C_3=\operatorname{diag}(u,v,\lambda),\qquad u+v=-\lambda.
\tag{8}
$$

The relevant contractions are

$$
\begin{aligned}
Q_{11}&=2(A^2+B^2+u^2),&
Q_{22}&=2(A^2+B^2+v^2),\\
Q_{33}&=u^2+v^2+\lambda^2,&
Q_{13}&=A(u-v),\qquad Q_{23}=B(u-v),\qquad Q_{12}=0.
\end{aligned}
\tag{9}
$$

Isotropy implies $0=Q_{11}-Q_{22}=-2\lambda(u-v)$. Since $\lambda>0$, it follows that $u=v=-\lambda/2$. The remaining diagonal equality gives $A^2+B^2=\lambda^2/2$. The residual axial rotation acts on the planar harmonic cubic with angle three times the rotation angle, so it can set $B=0$, $A=\lambda/\sqrt2$.

In these coordinates,

$$
\begin{aligned}
f(x,y,z)
&=\lambda\left[z^3-\frac32z(x^2+y^2)+\frac{x^3-3xy^2}{\sqrt2}\right]\\
&=\lambda(z+\sqrt2x)
\left(z-\frac{x}{\sqrt2}+\sqrt{\frac32}y\right)
\left(z-\frac{x}{\sqrt2}-\sqrt{\frac32}y\right).
\end{aligned}
\tag{10}
$$

The three factor normals are mutually orthogonal and each has length $\sqrt3$. Dividing them by $\sqrt3$ gives a positively oriented orthonormal frame, so (10) is $3\sqrt3\lambda XYZ$ in rotated coordinates. This explicitly realizes (1), with $\gamma=\sqrt3\lambda/2$ and $n=9\lambda^2/2$.

## Orbit and quantitative separation

A rotation preserving $xyz$ must permute its three distinct zero planes. It is therefore a signed permutation matrix. Preservation of the polynomial requires the product of its three signs to be positive, and positive determinant then requires an even permutation. There are $4\cdot3=12$ such rotations. This is $T$ in (2). The rotation $(x,y,z)\mapsto(y,-x,z)$ has determinant one and changes the sign of $xyz$, proving the positive-amplitude convention in (1). Spin lifts and inherited finite characters remain part of the physical covariance; the geometric stabilizer calculation does not replace them by a scalar condition.

Let $\mathcal C_c=\mathcal C_c^\times\cup\{0\}$. The same normal form yields an explicit global estimate. For every real harmonic cubic,

$$
\boxed{\quad
\frac2{75}\|c\|^2\operatorname{dist}(c,\mathcal C_c)^2
\le\left\|Q_c-\frac{\|c\|^2}{3}I\right\|^2
\le4\|c\|^2\operatorname{dist}(c,\mathcal C_c)^2.
\quad}
\tag{11}
$$

To prove the lower bound, use (8) for an arbitrary nonzero tensor, before imposing isotropy, and put $p=A^2+B^2$, $\Delta=u-v$. Equations (8) and (9) give the exact identities

$$
\begin{aligned}
n&=4p+\frac52\lambda^2+\frac32\Delta^2,\\
\|Q_0\|^2
&=\frac23(2p-\lambda^2)^2+2(\lambda^2+p)\Delta^2.
\end{aligned}
\tag{12}
$$

Keep $\lambda$ fixed, set $\Delta$ to zero, and replace $(A,B)$ by a vector in the same direction of length $\lambda/\sqrt2$. If $p=0$, choose any direction. The resulting tensor $\widehat C$ is tetrahedral by (8)–(10), and its exact squared distance from $C$ is

$$
E^2=\|C-\widehat C\|^2
=4\left(\sqrt p-\frac\lambda{\sqrt2}\right)^2
+\frac32\Delta^2.
\tag{13}
$$

Factoring $2p-\lambda^2=2(\sqrt p-\lambda/\sqrt2)(\sqrt p+\lambda/\sqrt2)$ in (12) gives

$$
\|Q_0\|^2\ge\frac{\lambda^2}{3}E^2
\ge\frac{\lambda^2}{3}\operatorname{dist}(C,\mathcal C_c)^2.
\tag{14}
$$

The maximum of the equatorial restriction of $f$ is $\sqrt p$, so the choice of $\lambda$ as its global spherical maximum gives $p\le\lambda^2$. The spherical Hessian at that maximum has tangential eigenvalues $6u-3\lambda=-6\lambda+3\Delta$ and $6v-3\lambda=-6\lambda-3\Delta$. Their nonpositivity implies $|\Delta|\le2\lambda$. Therefore (12) gives $n\le25\lambda^2/2$. Substitution into (14) proves the lower constant $2/75$.

For the upper bound, let $\widetilde C$ be a nearest point of the closed cone. Minimization along its ray gives $\|\widetilde C\|\le\|C\|$. The Gram-map difference and the contraction of orthogonal traceless projection give

$$
\|Q_0(C)\|
=\|Q_0(C)-Q_0(\widetilde C)\|
\le(\|C\|+\|\widetilde C\|)\|C-\widetilde C\|
\le2\|C\|\operatorname{dist}(C,\mathcal C_c).
$$

Squaring proves the upper constant in (11). For the actual pure-spin-three quartic this reads

$$
\frac3{25}\|c\|^2\operatorname{dist}(c,\mathcal C_c)^2
\le\mathcal V_4(0,c,0,0)
\le18\|c\|^2\operatorname{dist}(c,\mathcal C_c)^2.
\tag{15}
$$

No local Hessian certificate is needed for these global constants.

## Negative-plane critical zero

The new [complete negative-plane polynomial](active-spin-one-quartic.md#spin-three-coupling), in the mass-one spin-one coordinate, is

$$
V_-(c,a)=\frac92\|Q_{c,0}\|^2
+W(c,a)-\frac4{75}|a|^4,
\qquad
W(c,a)=\frac4{35}\left(3a^{\mathsf T}Q_ca-2\|c\|^2|a|^2\right)
\le-\frac4{175}\|c\|^2|a|^2.
\tag{16}
$$

Here the subscript labels the negative-kinetic coordinate plane; it is not a minus sign on the potential. Its radial spin-one derivative satisfies

$$
a\cdot\nabla_aV_-=2W(c,a)-\frac{16}{75}|a|^4<0
\qquad\text{whenever }a\ne0.
\tag{17}
$$

Consequently every critical point in this plane has $a=0$. For $a=0$, stationarity in $c$ and Euler homogeneity give

$$
0=c\cdot\nabla_cV_-(c,0)
=18\|Q_{c,0}\|^2,
$$

so $Q_{c,0}=0$. Conversely every such tensor with $a=0$ is critical for (16). Combining this with (1) gives the complete nonzero critical set,

$$
\boxed{\quad
\{(c,a)\ne0:\nabla V_-(c,a)=0\}
=\mathcal C_c^\times\times\{0\}.
\quad}
\tag{18}
$$

Every point in (18) has potential zero. The classification is unchanged if the whole operator and potential are multiplied by minus one. The established parity argument for the plane $s=b=0$ also makes these points critical for the complete scalar quartic.

## Gradient separation

The critical cone in (18) is Morse–Bott for $V_-$. At a mass-one tetrahedral tensor, its tangent space has dimension four. On its orthogonal complement the accepted pure-spin-three Hessian is $24/5$ times the identity on the three spin-three shape directions. Equation (16), with $Q_c=I/3$, gives $-8/35$ times the identity on the three spin-one directions. The mixed block vanishes at $a=0$. Thus the normal Hessian has signature $(3,3)$ and is invertible everywhere on the compact unit critical link.

Let $z=(c,a)$ and let $\mathcal Z=\mathcal C_c\times\{0\}$ include the origin. There are constants $a_1,b_1>0$ such that

$$
\boxed{\quad
a_1|z|^2\operatorname{dist}(z,\mathcal Z)
\le|\nabla V_-(z)|
\le b_1|z|^2\operatorname{dist}(z,\mathcal Z)
\qquad(z\in\mathbb R^{10}).
\quad}
\tag{19}
$$

Near the unit critical link, Taylor expansion about the nearest point and the uniformly invertible normal Hessian bound the gradient above and below by the distance to the cone. Away from a fixed tube of that link, compactness of the unit sphere and the complete classification (18) give a strictly positive minimum for the gradient. Homogeneity gives the factor $|z|^2$ at every radius. Alternatively, the global upper bound follows directly by integrating the quadratic Hessian along the line to a nearest cone point, whose norm is at most $|z|$.

Equation (19) quantifies the vanishing of the gradient as a regular angular zero approaches the critical link. It is unchanged when the operator is multiplied by minus one. It does not itself supply the collar-momentum control needed to join supported quantum estimates.

This resolves the remaining coefficient classification in the negative-kinetic plane. It supplies no new quantum reduction and does not control arbitrary momentum tails or localization flux. The complete operator still contains all 45 coordinates, the full Clifford fiber, and every inherited covariance condition; its real approximate-point spectrum remains unresolved.
