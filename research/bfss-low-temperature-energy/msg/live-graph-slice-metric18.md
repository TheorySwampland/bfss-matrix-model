# Local graph slice metric

This note addresses the differential and measure part of [the physical slice task](live-graph-slice-task18.md), after reading the complete entry and problem. The graph is a fixed support projection, and its slow space is not assumed to be a Lie algebra. The calculation keeps every slow coordinate. It gives an exact differential and Jacobian at $K=0$, uniform metric estimates without an upper fast-gap bound, and a second-order horizontal metric estimate. A finite $K$ neighborhood, a physical singlet isometry, and a heat comparison require additional work.

## Convention

Let $\mathfrak f$ be the real space of traceless Hermitian fast color matrices, of dimension $f=2M$, where $M$ is the number of unordered fast roots. Let $\mathfrak s$ be its orthogonal slow complement, including the full traceless diagonal space. Write $B=D+A$, where $D$ is the actual diagonal tuple and $A$ is slow off diagonal. Assume

$$
\omega_{ij}=|d_i-d_j|\ge r>0\quad\text{on fast roots},\qquad
\sum_{I,j}|(A_I)_{ij}|^2\le\sigma^2\quad\text{for every }i,
\qquad \rho(Y)\le\tau.
\tag{1}
$$

Here $\Delta$ is the maximum slow degree, $Y$ is Hermitian and fast, and $d_{ij}\cdot Y_{ij}=0$. The tuple norm and Gram norm are

$$
\|X\|_{\mathrm{phys}}^2=\sum_I\operatorname{Tr}X_I^2,
\qquad
\rho(X)=\left\|\sum_I X_I^2\right\|_{\mathrm{op}}^{1/2}.
$$

The physical norm equals the Euclidean norm in an orthonormal real root and Cartan basis. Color sums over entries below are ordered. The row caps imply

$$
\rho(A)\le\sqrt\Delta\,\sigma,\qquad
\|A\|_{\mathrm{phys}}^2\le N\sigma^2,
\qquad
\sum_{I,j}|(Y_I)_{ij}|^2\le\tau^2,
\qquad \|Y\|_{\mathrm{phys}}^2\le N\tau^2.
\tag{2}
$$

Let $\mathcal L_D$ be the fast longitudinal tuple space and $\mathcal F_D^\perp$ the fast transverse tuple space. The diagonal orbit derivative is

$$
\mathscr H_D k=i[k,D],\qquad
(\mathscr H_D k)_{ij}=-i\,d_{ij}k_{ij}.
$$

Define the positive root-frequency operator $\Omega_D$ on $\mathfrak f$ by multiplication by $\omega_{ij}$, put $q=\Omega_Dk$, and set

$$
R_D=\mathscr H_D\Omega_D^{-1}:\mathfrak f\longrightarrow\mathcal L_D.
$$

Then $R_D$ is a real isometry. The weighted fast-angle norm is exactly $\|q\|=\|\mathscr H_Dk\|_{\mathrm{phys}}$. This choice removes any dependence on the largest fast gap.

## Moving normal differential

For a tangent variation of the diagonal vectors write $h_i=\delta d_i$, with $\sum_i h_i=0$. Differentiating the normal constraint gives

$$
d_{ij}\cdot\delta Y_{ij}=-(h_i-h_j)\cdot Y_{ij}.
$$

Thus every tangent vector of the normal bundle is uniquely represented by a slow variation $H_B=h+H_A$ and a transverse vertical component $z=P_D^\perp\delta Y$, with

$$
\boxed{
\delta Y=z+n_Yh,
\qquad
(n_Yh)_{ij}=-\frac{d_{ij}}{\omega_{ij}^2}
\bigl((h_i-h_j)\cdot Y_{ij}\bigr).
}
\tag{3}
$$

The map $n_Y$ is real linear on the actual traceless diagonal space and has longitudinal output. Its Hermitian orientation follows from $d_{ji}=-d_{ij}$ and $Y_{ji}=\overline{Y_{ij}}$.

The operator and Hilbert–Schmidt estimates are

$$
\boxed{
\|n_Y\|\le\eta:=\frac{2\tau}{r},\qquad
\|n_Y\|_{\mathrm{HS},\mathbb R}^2
=2\sum_{ij\,\mathrm{fast,\ ordered}}
\frac{|Y_{ij}|^2}{\omega_{ij}^2}
\le\frac{2N\tau^2}{r^2}.
}
\tag{4}
$$

For the first inequality, sum $|h_i-h_j|^2|Y_{ij}|^2/r^2$ and use $|h_i-h_j|^2\le2(|h_i|^2+|h_j|^2)$ and the row Gram cap. For the exact trace, an orthonormal traceless diagonal basis has difference covariance $2I_9$ at each root. The map $v\mapsto u_{ij}(v\cdot Y_{ij})/\omega_{ij}$ has real Hilbert–Schmidt square $|Y_{ij}|^2/\omega_{ij}^2$, which gives the stated factor two. Both real colors of each fast root are already accounted for by the ordered output sum.

## Exact slice differential

Consider

$$
\Phi(K,B,Y)=e^{iK}(B+Y)e^{-iK},\qquad K\in\mathfrak f.
$$

At $K=0$, its exact tangent differential is

$$
\boxed{
d\Phi_0(k,H_B,z)
=R_Dq+H_B+z+i[k,A+Y]+n_Yh.
}
\tag{5}
$$

Set

$$
\mathcal V=(\mathfrak s\otimes\mathbb R^9)\oplus\mathcal F_D^\perp,
\qquad
\mathsf Cq=i[\Omega_D^{-1}q,A+Y],
\qquad
\mathsf N(H_B,z)=R_D^*n_Yh.
$$

The leading map $(q,v)\mapsto R_Dq+v$ identifies the normalized domain orthogonally with the ambient matrix space. In these coordinates split $\mathsf C$ into its longitudinal and remaining outputs, $\mathsf C_L=R_D^*P_L\mathsf C$ and $\mathsf C_V=P_V\mathsf C$. Equation (5) is the exact block matrix

$$
\boxed{
J_0=
\begin{pmatrix}
I+\mathsf C_L&\mathsf N\\
\mathsf C_V&I
\end{pmatrix}.
}
\tag{6}
$$

The tuple commutator inequality $\|i[k,Z]\|_{\mathrm{phys}}\le2\rho(Z)\|k\|_{\mathrm{HS}}$ gives

$$
\|\mathsf C\|\le\alpha:=\frac{2(\sqrt\Delta\,\sigma+\tau)}r,
\qquad \|\mathsf N\|\le\eta.
\tag{7}
$$

Consequently $\|J_0-I\|\le\epsilon:=\sqrt{\alpha^2+\eta^2}$. For $\epsilon<1$, the full pullback metric satisfies

$$
\boxed{
(1-\epsilon)^2I\le J_0^*J_0\le(1+\epsilon)^2I.
}
\tag{8}
$$

These are uniform pointwise estimates in the weighted fast-angle metric, with all slow and normal coordinates unchanged. An unweighted fast-angle metric would necessarily retain the factors $\omega_{ij}$.

## Adjoint identity

There is an exact relation between the moving-normal map and the diagonal output of the orbit perturbation:

$$
\boxed{
P_{\mathrm{diag}}\mathsf C_V=\mathsf N^*,\qquad
\mathsf N\mathsf C_V=\mathsf N\mathsf N^*.
}
\tag{9}
$$

The adjoint is in the physical real metrics, and $\mathsf N$ is zero on the off-diagonal slow and transverse parts of $\mathcal V$. To check the sign and normalization, for $q=\Omega_Dk$ calculate directly

$$
\langle R_Dq,n_Yh\rangle_{\mathrm{phys}}
=\operatorname{Re}\left[-i\sum_{ij\,\mathrm{fast}}\overline{k_{ij}}
(h_i-h_j)\cdot Y_{ij}\right]
=\langle h,P_{\mathrm{diag}}i[k,Y]\rangle_{\mathrm{phys}}.
$$

The diagonal of $[k,A]$ is zero because their fast and slow edge supports are disjoint. This proves (9). In particular, the quadratic correction in the determinant below is positive before its displayed minus sign.

Also,

$$
\boxed{\operatorname{Tr}_{\mathbb R}\mathsf C_L=0.}
\tag{10}
$$

Indeed, $A+Y$ has zero color diagonal. Its commutator sends an input fast root to other roots or to diagonal output, and has no block back to that same unordered root, including its conjugate color. Projection onto the longitudinal direction does not change this support statement.

## Jacobian and measure

Use the bundle product density

$$
dK\,dB\,dY_D^\perp,
$$

where $dK,dB$ are physical Euclidean densities and $dY_D^\perp$ is fiber Lebesgue density in any local orthonormal normal frame. This density is independent of the choice of orthonormal frame. Replacing the raw frame differential of $Y$ by $z=P_D^\perp\delta Y$ adds a connection term to the base columns, a triangular transformation of determinant one.

Schur complementation in (6), followed by (9), gives the exact $K=0$ density relative to this product measure:

$$
\boxed{
\operatorname{Jac}\Phi_0
=\left(\prod_{e\,\mathrm{fast,\ unordered}}\omega_e^2\right)
\det_{\mathfrak f}\left(I+\mathsf C_L-\mathsf N\mathsf N^*\right).
}
\tag{11}
$$

The density uses the absolute determinant; the final determinant in (11) is positive under the smallness condition below. The leading product has power two because each fast root has two physical real angle coordinates.

Let

$$
\mathsf Q=\mathsf C_L-\mathsf N\mathsf N^*,\qquad
\zeta=\alpha+\eta^2<1,\qquad
s_N=\|\mathsf N\|_{\mathrm{HS}}^2.
$$

Then $\|\mathsf Q\|\le\zeta$, $\operatorname{Tr}\mathsf Q=-s_N$, and the convergent matrix logarithm gives

$$
\boxed{
\left|\log\det(I+\mathsf Q)+s_N\right|
\le\frac{\|\mathsf Q\|_{\mathrm{HS}}^2}{2(1-\zeta)}.
}
\tag{12}
$$

This follows from $|\operatorname{Tr}\mathsf Q^m|\le\|\mathsf Q\|^{m-2}\|\mathsf Q\|_{\mathrm{HS}}^2$ for $m\ge2$. In particular, there is no first-order logarithmic Jacobian term. A direct dimension bound is

$$
\left|\log\frac{\operatorname{Jac}\Phi_0}{\prod_e\omega_e^2}\right|
\le f\left[\eta^2+\frac{\zeta^2}{2(1-\zeta)}\right].
\tag{13}
$$

A sharper bound uses the full-color adjoint Hilbert–Schmidt identity. For the map $k\mapsto i[k,A+Y]$ its squared norm is $2N\|A+Y\|_{\mathrm{phys}}^2$. Restricting the input and dividing by $\Omega_D$ gives

$$
\|\mathsf C_L\|_{\mathrm{HS}}^2
\le\frac{2N}{r^2}\left(\|A\|_{\mathrm{phys}}^2+\|Y\|_{\mathrm{phys}}^2\right)
\le\frac{2N^2(\sigma^2+\tau^2)}{r^2}.
$$

Since $\|\mathsf Q\|_{\mathrm{HS}}^2\le2\|\mathsf C_L\|_{\mathrm{HS}}^2+2\eta^2s_N$, equations (4) and (12) imply

$$
\boxed{
\left|\log\frac{\operatorname{Jac}\Phi_0}{\prod_e\omega_e^2}\right|
\le\frac{2N\tau^2}{r^2}
+\frac{1}{1-\zeta}
\left[\frac{2N^2(\sigma^2+\tau^2)}{r^2}
+\frac{8N\tau^4}{r^4}\right].
}
\tag{14}
$$

The normalized logarithmic correction is $O(r^{-2})$ for fixed degree and amplitudes. No upper fast-gap bound or graph subgroup measure was used.

The bundle product density must be distinguished from the induced Euclidean surface density on the embedded slice $\{B+Y:d_{ij}\cdot Y_{ij}=0\}$. Its tangent is $v\mapsto(\mathsf Nv,v)$, so

$$
d\operatorname{vol}_{\mathrm{slice}}
=\sqrt{\det(I+\mathsf N^*\mathsf N)}\,dB\,dY_D^\perp.
\tag{15}
$$

Relative to $dK\,d\operatorname{vol}_{\mathrm{slice}}$, divide (11) by the square root in (15). Its logarithm is between zero and $s_N/2$, so this distinction is explicitly controlled by (4). Neither density is being identified with a quotient measure on a graph gauge group.

As a sign check, take $N=2$, $D=(r/2,-r/2)e_9$, $A=0$, and $Y_1=\tau(E_{12}+E_{21})$. Then $\mathsf C_L=0$, $\mathsf N$ has one singular value $2\tau/r$, and

$$
\operatorname{Jac}\Phi_0=r^2\left(1-\frac{4\tau^2}{r^2}\right).
$$

This verifies both the minus sign in (11) and the sharp constant in the moving-normal operator bound. The moving-normal correction cannot simply be omitted.

## Horizontal principal metric

The actual fast orbit tangent at $K=0$ is the range of the first column of (6). Suppose $\alpha<1$, and put

$$
F=\mathsf C_V(I+\mathsf C_L)^{-1},\qquad
\|F\|\le f_*:=\frac{\alpha}{1-\alpha}.
$$

This tangent is the graph $\{(\ell,F\ell):\ell\in\mathfrak f\}$ in the normalized longitudinal/rest splitting. Orthogonally projecting the remaining tangent $(\mathsf Nv,v)$ off that graph gives the exact configuration metric

$$
\boxed{
S=(I-F\mathsf N)^*(I+FF^*)^{-1}(I-F\mathsf N).
}
\tag{16}
$$

This is also the Schur complement of the orbit block in $J_0^*J_0$. It is a tangent-space statement, independent of whether a fast gauge quotient exists globally.

If the additional smallness condition $f_*\eta<1$ holds, then

$$
\boxed{
\frac{(1-f_*\eta)^2}{1+f_*^2}I
\le S\le(1+f_*\eta)^2I,
\qquad
\frac{1}{(1+f_*\eta)^2}I
\le S^{-1}\le\frac{1+f_*^2}{(1-f_*\eta)^2}I.
}
\tag{17}
$$

The condition $f_*\eta<1$ is needed before squaring the lower norm estimate. These deviations are second order in $\alpha,\eta$. In particular, the lower covector coefficient loses only $O(\alpha\eta)$ in this bound. Treating the whole unreduced metric by (8) would incur a larger first-order loss.

## Fast kinetic block

There is a structural way to retain the fast kinetic coefficient. At any point where $\Phi$ supplies local coordinates, including at finite $K$, a purely vertical normal variation is $d\Phi(0,0,z)=\operatorname{Ad}_{e^{iK}}z$. Thus its metric is exactly Euclidean. With base coordinates $b=(K,B)$ and vertical normal coordinates $y$, the full pullback metric satisfies

$$
G_{yy}=I.
\tag{18}
$$

The pointwise inverse-metric quadratic form therefore has the exact completion

$$
\boxed{
\langle p,G^{-1}p\rangle
=|p_y|^2+
\left\langle p_b-G_{by}p_y,
(G_{bb}-G_{by}G_{yb})^{-1}(p_b-G_{by}p_y)\right\rangle.
}
\tag{19}
$$

The second term is positive. In a quadratic-form expression, the same identity applies to coordinate derivatives with the exact Jacobian density. It exhibits a positive base differential square together with the original vertical principal kinetic form; it does not replace the density by flat measure.

After the tangent fast-orbit projection, $\mathsf N$ is zero on the vertical normal space. Hence equation (16) gives

$$
S_{yy}=P_y(I+FF^*)^{-1}P_y\le I.
\tag{20}
$$

Completing the remaining slow-base covector square then leaves vertical coefficient $S_{yy}^{-1}\ge I$. This is again a principal-metric fact. Fermionic gauge covariance supplies additional connections, and passing from the Jacobian-weighted fiber measure to the frozen flat fiber measure requires its own estimate. A uniform metric comparison alone must not be charged against an unbounded sum of fast frequencies.

## Intrinsic kinetic floor

There is a stronger kinetic floor that avoids reducing the fast coefficient. For any fixed $K$, the intrinsic slice tangent maps are

$$
L_h h=\operatorname{Ad}_{e^{iK}}(h+n_Yh),\qquad
L_z z=\operatorname{Ad}_{e^{iK}}z,
$$

where $h$ now denotes the full slow variation, with $n_Y$ acting only on its diagonal part. Their ranges are orthogonal, $L_h^*L_h=I+n_Y^*n_Y$, and $L_z^*L_z=I$. Projecting any ambient covector $\xi$ onto these two ranges gives the exact lower bound

$$
\boxed{
\|\xi\|^2\ge\|p_z\|^2+
\langle p_h,(I+n_Y^*n_Y)^{-1}p_h\rangle
\ge\|p_z\|^2+
\frac{\|p_h\|^2}{1+4\tau^2/r^2},
\qquad
p_h=L_h^*\xi,\quad p_z=L_z^*\xi.
}
\tag{21}
$$

This holds independently of the angle component of the covector, and at finite $K$ by the unitary adjoint action. For functions, $p_h$ is the intrinsic normal-horizontal covariant derivative specified by $P_D^\perp\delta Y=0$, rather than the derivative of a raw moving-frame coordinate with that coordinate held fixed. The inequality applies componentwise to fermion-valued functions as well. It keeps the fast coefficient exactly one and loses only $O(\tau^2/r^2)$ in the slow coefficient. It remains an estimate with the actual transported density; it does not flatten the measure or eliminate the full Gauss and Clifford connections.

## Scope and check

An independent checker verified the differential, both operator bounds, the exact adjoint identity, the sign and factor in the determinant, the logarithmic Jacobian estimates, and the horizontal metric formula. The $N=2$ example independently fixes the sign of the quadratic measure correction. The condition $f_*\eta<1$ is explicitly included in the horizontal lower bound.

The determinant is nonzero at $K=0$ under $\zeta<1$, so the ordinary inverse-function theorem yields a local coordinate neighborhood at each such point. This note does not supply a uniform finite $K$ neighborhood or a global injectivity claim. Its measure estimates are pointwise at $K=0$. Equation (18) is an exact vertical differential identity wherever the finite-$K$ map is a coordinate map, not a substitute for such a neighborhood theorem.

The partial angle parameter is a linear fast color space, not a gauge subgroup. All slow coordinates remain present, and the remaining Gauss generators are not replaced by a separate slow graph algebra. A physical use must transport the full gauge and Clifford action, prove an appropriate invariant domain, and control the nonconstant measure and the base differential connection. These tasks remain distinct from the metric and determinant estimates proved here.
