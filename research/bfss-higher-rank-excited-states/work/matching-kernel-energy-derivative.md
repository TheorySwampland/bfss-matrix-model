# Matching kernel energy derivative

Date: 2026-10-12. Status: a new exact norm identity on the genuine radiation-free matching kernel, with a threshold-safe non-tangential formulation. It uses the completed [finite core radiation matrix](finite-core-radiation-matrix.md) and [global exterior Feshbach reduction](global-exterior-feshbach.md), without strengthening their real-energy regularity claims. The deduction awaits independent review. No injectivity on the Hermitian matching kernel, absence of eigenvalues, or monotonicity on radiating data is asserted.

## Result

Fix $E_0>0$, one of the permitted finite ordinary reducing sums, and the exact finite reduction at that energy. Put

$$
K_0=\ker M(E_0)=\ker A(E_0)\cap\ker T(E_0),
\qquad x\longmapsto\psi_x\in\ker(H_3-E_0).
\tag{1}
$$

The reconstruction is injective. Its physical Gram form

$$
G(x,y)=\langle\psi_x,\psi_y\rangle
\tag{2}
$$

is therefore strictly positive on $K_0$. With inner products conjugate-linear in the first argument and outward conormal $\partial_\nu/2$, the energy derivative has the sign

$$
\boxed{\quad
\langle x,M'(E_0)y\rangle=-G(x,y),\qquad x,y\in K_0.
\quad}
\tag{3}
$$

Here an ordinary derivative means a fixed finite matching chart that is $C^1$ near $E_0$. The matrices supplied separately at each energy, whose auxiliary dimensions may change, cannot be differentiated before such a chart is fixed. At a threshold, the unconditional statement is the non-tangential upper-half-plane derivative of the fixed-coordinate matching form constructed below:

$$
\boxed{\quad
\lim_{\substack{z\to E_0,\ \operatorname{Im}z>0\\
|z-E_0|\le C\operatorname{Im}z}}
\frac{\langle x,M(z)y\rangle}{z-E_0}
=-\langle\psi_x,\psi_y\rangle.
\quad}
\tag{4}
$$

Equation (4) needs no assertion that the whole outgoing matrix is $C^1$ along the real axis through a channel threshold.

## Fixed interior pole chart

Freeze the interface, the angular sum, the boundary spectral cutoff, and

$$
Z=\ker(H_{{\rm int},D}-E_0),\qquad P_Z:\mathscr H_{\rm int}\to Z.
\tag{5}
$$

Choose collar extensions $e_b$ with $P_Ze_b=0$. Subtracting a vector in $Z$ achieves this without changing the trace. In a neighborhood with no other interior Dirichlet eigenvalue, set

$$
\begin{aligned}
R_D^\perp(z)&=((H_{{\rm int},D}-z)|_{Z^\perp})^{-1},\\
u_b^{\rm reg}(z)&=e_b-R_D^\perp(z)(1-P_Z)(H_3-z)e_b,\\
Cb&=P_Z(H_3-z)e_b=P_ZH_3e_b.
\end{aligned}
\tag{6}
$$

Thus $C$ is independent of $z$, $P_Zu_b^{\rm reg}(z)=0$, and $(H_3-z)u_b^{\rm reg}(z)=Cb$. Green's identity identifies $C^*a$ with the outward conormal of $a\in Z$. The regular interior solution plus pole coordinate is $u_b^{\rm reg}(z)+a$, so the correct nearby augmented matching operator is

$$
\widehat M(z)=
\begin{pmatrix}
\Lambda_{\rm int}^{\rm reg}(z)+\Lambda_{\rm ext}(z)&C^*\\
C&(E_0-z)I_Z
\end{pmatrix}.
\tag{7}
$$

Its lower-right block vanishes at $E_0$ only. Keeping that block identically zero while varying energy would omit the norm of the interior pole component. If $Z=0$, all its blocks disappear.

For real $E$ and fixed $(b,a)$, the interior energy form is exactly

$$
q_{{\rm int},E}[u_b^{\rm reg}(E)+a]
=\left\langle(b,a),
\begin{pmatrix}\Lambda_{\rm int}^{\rm reg}(E)&C^*\\ C&(E_0-E)I_Z\end{pmatrix}
(b,a)\right\rangle.
\tag{8}
$$

The energy derivative of $u_b^{\rm reg}$ has zero trace and lies in $Z^\perp$. Its form pairing with the residual, which lies in $Z$, vanishes. Consequently

$$
\partial_E q_{{\rm int},E}[u_b^{\rm reg}(E)+a]
=-\|u_b^{\rm reg}(E)+a\|^2
=-\|u_b^{\rm reg}(E)\|^2-\|a\|^2.
\tag{9}
$$

This supplies the pole contribution with the correct sign.

## Fixed coordinate form

There is a useful construction of the complex-energy matrix that does not require differentiating real outgoing boundary maps. Let $P_L$ be the finite boundary projection fixed in the finite-core reduction, and define the finite coordinate map on the full physical form domain by

$$
J u=(P_L\operatorname{tr}_\Sigma u,\ P_Zu_{\rm int})\in\mathscr V.
\tag{10}
$$

The trace is bounded in the physical form graph norm by local ellipticity near the compact interface. The map is onto: collar extensions realize the low trace, and vectors in $Z$ independently realize the second coordinate. Write

$$
\mathscr H_0=\{u:P_Zu_{\rm int}=0\},\qquad
\mathscr D_0=\{u\in D(q_H):Ju=0\}.
\tag{11}
$$

The restricted closed form on $\mathscr D_0$ is densely defined in $\mathscr H_0$ and defines a self-adjoint operator $H_0$. This operator imposes zero low boundary trace, retains the matching of the high boundary conormal, and excludes the frozen interior pole coordinate. Let $P_0$ be the orthogonal projection onto $\mathscr H_0$.

For $\operatorname{Im}z>0$ and $x\in\mathscr V$, the form resolvent of $H_0$ produces the unique vector $\Psi_zx$ satisfying

$$
J\Psi_zx=x,\qquad
q_H(v,\Psi_zx)-z\langle v,\Psi_zx\rangle=0
\quad(v\in\mathscr D_0).
\tag{12}
$$

For any extension $e_x$ with $Je_x=x$, define

$$
\langle x,M(z)y\rangle
=q_H(e_x,\Psi_zy)-z\langle e_x,\Psi_zy\rangle.
\tag{13}
$$

Equation (12) makes this independent of $e_x$. Splitting (12) into the two domains gives the regular interior equation in (6), the exterior Dirichlet Poisson equation, and the high conormal matching equation. Thus (13) is exactly the finite Schur reduction of (7) whenever that boundary expression is used; it is not a different finite approximation. The coordinate $a$ in (7) is precisely $P_Zu_{\rm int}$.

Taking $e_x=\Psi_zx$ gives the complex-energy sign check

$$
-\operatorname{Im}\langle x,M(z)x\rangle
=(\operatorname{Im}z)\|\Psi_zx\|^2.
\tag{14}
$$

Its real outgoing counterpart is the radiation identity. Equation (14) concerns the upper half-plane, where the reconstructed solution is square-integrable.

The reference operator $H_0$ has no eigenvector at $E_0$. Indeed, such a vector would have zero low boundary trace and zero interior pole coordinate. Its square-integrable exterior part is the unique outgoing exterior solution for its trace, and its interior part is (6). Its high trace would therefore solve the coercive homogeneous high-boundary equation $D_{E_0}b=0$. That trace vanishes, and then both reconstructed parts vanish. This uses the already established high-block coercivity and exterior uniqueness only.

## Exact kernel identity

For $y\in K_0$, the eigenfunction $\psi_y$ has $J\psi_y=y$. Subtract its equation from (12). The difference lies in $\mathscr D_0$ and obeys the reference resolvent equation, giving

$$
\boxed{\quad
\Psi_zy=\psi_y+(z-E_0)(H_0-z)^{-1}P_0\psi_y.
\quad}
\tag{15}
$$

For $x\in K_0$, choose $e_x=\psi_x$ in (13). Self-adjointness of the full Hamiltonian and $(H_3-E_0)\psi_x=0$ give

$$
\langle x,M(z)y\rangle
=-(z-E_0)\langle\psi_x,\Psi_zy\rangle.
\tag{16}
$$

Combining (15) and (16) yields an exact polarized identity:

$$
\boxed{\begin{aligned}
\langle x,M(z)y\rangle
={}&-(z-E_0)\langle\psi_x,\psi_y\rangle\\
&-(z-E_0)^2
\langle P_0\psi_x,(H_0-z)^{-1}P_0\psi_y\rangle,
\qquad x,y\in K_0.
\end{aligned}}
\tag{17}
$$

For a self-adjoint operator, the spectral multiplier $(z-E_0)/(\lambda-z)$ is uniformly bounded under the non-tangential condition in (4). It tends to zero for every $\lambda\ne E_0$. Since $H_0$ has no spectral atom at $E_0$, dominated convergence proves

$$
(z-E_0)(H_0-z)^{-1}\longrightarrow0
\quad\text{strongly, non-tangentially}.
\tag{18}
$$

This proves (4), including at a channel threshold. In particular the norm in the derivative is the full physical norm, including every eliminated channel and the interior pole component.

## Energy-dependent high lift

Suppose a fixed real-energy chart is $C^1$. Let $\mathcal L(E)$ be its exact high-boundary lift. The high row equation gives the polarized identity

$$
M(E)=\mathcal L(E)^*\widehat M(E)\mathcal L(E).
\tag{19}
$$

For $x\in K_0$, $z_x=\mathcal L(E_0)x$ belongs to $\ker\widehat M(E_0)$. The optical decomposition $\widehat M=\widehat A-i\widehat T^*\widehat T$ also gives $\widehat M(E_0)^*z_x=0$. Differentiating (19) therefore cancels both lift-derivative terms on the kernel:

$$
\langle x,M'(E_0)y\rangle
=\langle z_x,\widehat M'(E_0)z_y\rangle.
\tag{20}
$$

No self-adjointness of the high-boundary inverse is needed. The physical Green identity, or (17) in a compatible differentiable chart, supplies (3). The interior and exterior contributions are respectively $-\langle\psi_{x,\rm int},\psi_{y,\rm int}\rangle$ and $-\langle\psi_{x,\rm ext},\psi_{y,\rm ext}\rangle$.

This is consistent with the exterior Feshbach identity $\partial_E\mathfrak f_E[f]=-\|\mathcal T_Ef\|^2$ for a fixed retained input. Replacing that derivative by $-\|f\|^2$ would lose the complementary norm. For arbitrary physical nonzero-trace exterior data the full physical Poisson solution, including its complementary boundary response, supplies the norm directly.

## Spectral consequence and limit

If the fixed real-energy family $M(E)$ is $C^1$, (3) makes any genuine zero locally isolated. To see this, let $P$ project onto $K_0$ and $Q=1-P$ in the finite coordinate space. The optical identity gives

$$
\ker M(E_0)=\ker M(E_0)^*=K_0.
\tag{21}
$$

Thus $QM(E_0)Q$ is invertible on $Q\mathscr V$, and both off-diagonal blocks vanish at $E_0$. The remaining Schur matrix is

$$
N(E)=PM(E)P-PM(E)Q[QM(E)Q]^{-1}QM(E)P
=-(E-E_0)G+o(|E-E_0|).
\tag{22}
$$

Since $G>0$, $N(E)$ is invertible for all sufficiently close real $E\ne E_0$. This gives local isolation and a first-order matrix crossing on the genuine kernel. If $d=\dim K_0$, then

$$
\det M(E)
=\det[QM(E_0)Q](-1)^d\det G\,(E-E_0)^d
+o(|E-E_0|^d).
\tag{23}
$$

The threshold-safe limit (4) alone does not imply the real-axis expansion (22): non-tangential convergence does not control tangential boundary limits of the reference resolvent. The preceding exterior notes establish the matching operator at each fixed threshold, and do not establish a uniform $C^1$ real-energy chart through it. Equation (22) is therefore conditional on that additional regularity, including when it is invoked away from thresholds without a separate differentiability argument.

Neither identity proves that a zero exists or that the radiation map is injective on $\ker A(E_0)$. There is no derivative sign on arbitrary radiating data. For example, the free open half-line exterior has $\Lambda^+(E)=-ik/2$ and $\partial_E\Lambda^+(E)=-i/(2k)$, with $k=\sqrt{2(E-e)}$; its outgoing solution has infinite physical norm. The finite physical Gram in (3) belongs specifically to actual square-integrable matched states. It supplies their natural metric and transverse energy normalization, while leaving the original existence or absence question open.
