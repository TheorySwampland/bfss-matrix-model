# Weighted quartic core operator

Date: 2026-10-14. Batch: 037. Status: a full periodic-cell prescription for the order-four normal operator, a new mixed charge correction, and a finite-profile quantum transfer; pending independent review. The unit [ENTRY](../ENTRY.md) was read in full. The unchanged cubic and FIO constructions in [averaged cubic core](averaged-cubic-core.md) and [squeezed quantum core](squeezed-quantum-core.md) are inputs, not subjects of a new review.

## Result

In a canonical cubic gauge, the next operator on the complete 45-dimensional physical normal slice is

$$
\mathcal K_4=
\frac12|D_s|^2-\frac\mu2|D_c|^2
-\frac{3\mu}{4}|D_a|^2+\frac14|D_b|^2
+\mathcal V_4(s,c,a,b)
+\mathcal F_1(s)+\mathcal F_r(b),
\qquad D=-i\partial.
\tag{1}
$$

The scalar potential $\mathcal V_4$ is specified for **every** normal profile by the periodic Green formula (15) below. It includes the response of the removed gauge and rotation directions. Their contribution is nonpositive and can be nonzero even when the averaged bare quadratic charge vanishes. One explicit new mixed contribution is $-32\mu u^2v^2/3$ in the unnormalized shear–active-spin-one example (17). The matrices in (1) act on the complete fermion module; no instantaneous fermion eigenspace is substituted.

The inherited local domain is the compactly supported smooth equivariant domain (21), and hence its minimal graph closure. A self-adjoint completion at large normal coordinate is not determined by the local normal form. For each fixed test profile $\phi$ in this domain there is an actual physical compactly supported transfer with

$$
(P_h-1-h^{4/3}\lambda)u_{h,\phi}
=h^{4/3}\mathcal T_h[(\mathcal K_4-\lambda)\phi]
+O_\phi(h^{5/3}),
\qquad \|u_{h,\phi}\|\longrightarrow\|\phi\|.
\tag{2}
$$

Here $h$ runs through the applicable half-return sequence from the preceding construction, and $\mathcal T_h$ is its leading norm-preserving transfer. Thus an $o(1)$ original-energy residual would follow from a real approximate eigenvalue of the **minimal equivariant closure**, using a sufficiently slow diagonal. This note does not establish such an approximate eigenvalue. The negative quartic, indefinite kinetic form, and domain issue remain present.

## Symmetry and scalar term

Write $K=\operatorname{Spin}(3)_{\mathrm{diag}}\times\operatorname{Spin}(6)$, use the connected stabilizer covariance already imposed in the preceding construction, and let $C$ be canonical conjugation. The normal configuration representation, with its $C$ signs, is

$$
E=V_2^+\oplus V_3^-\oplus V_1^-
\oplus(V_2\otimes\mathbb R^6)^-.
\tag{3}
$$

The tangent to the broken group orbit, and therefore its dual momentum representation, is

$$
\mathfrak m=V_1^+\oplus V_2^-
\oplus(V_1\otimes\mathbb R^6)^+.
\tag{4}
$$

The first summand is the complement to the diagonal active rotation in gauge Spin(3) times active Spin(3); the second is the five broken gauge generators; the third is the eighteen mixed spatial rotations. There is no $K\times C$ invariant pairing between (3) and (4): the two common Spin(3) representations have opposite $C$ signs. There is also no trivial $K$ representation in (3).

Consequently the possible weight-four scalar terms $Q\eta$, $Q\tau$, and $hQ$ vanish in an equivariant chart. In particular, restricting the scalar subprincipal correction of the graph FIO does not create another linear scalar potential. A Weyl-to-differential ordering correction of a scalar $Q^2P$ term is likewise an invariant linear scalar, and vanishes. Matrix-valued linear terms are allowed and are retained in (1).

The accepted full cubic homological cancellation permits a canonical gauge with no averaged $Q^2P$ term. A different time-independent cubic generating function gives a multiplication gauge $e^{ig_3(y)}$ after $Q=h^{1/3}y$. This unitary preserves the compact smooth domain and conjugates (1); it does not change the minimal-domain criterion below. We use the periodic-cell gauge, whose quadratic averaged slow one-form vanishes by the parity argument following (15). No positivity is assumed.

## Periodic cell

Let

$$
X_{0,i}(t)=Aq(At)T_i\quad(i\leq3),\qquad X_{0,a}=0,
\qquad (T_i)_{jk}=-i\epsilon_{ijk},
$$

$$
q''=-2q^3,\quad r=q',\quad r^2=1-q^4,
\quad \mu=\langle q^2\rangle,
\quad P_A=P/A.
\tag{5}
$$

The brackets denote normalized integration over the full period $P_A$. The configuration inner product is $\sum_I\operatorname{Tr}(X_IY_I)$. A normal profile $Y=(s,c,a,b)$ determines the periodic Jacobi field

$$
Z_Y(t)=s+q(At)c+q(At)r(At)a+r(At)b.
\tag{6}
$$

The four summands occupy their respective, trace-orthogonal ambient color/spatial subspaces. The coordinates in (1) are mass-one coordinates for this inner product.

On periodic ambient configuration loops define

$$
\mathcal J_A=-\partial_t^2-D^2V(X_0(t)).
\tag{7}
$$

This is an ordinary self-adjoint differential operator on a **compact time circle**, with periodic boundary condition. Its Green inverse $\mathcal J_A^\dagger$ means zero on the kernel and the inverse on its orthogonal complement. It is not an extension of an inverted-quartic operator on the noncompact normal coordinate.

The constant color/spatial decomposition reduces (7) to scalar blocks

$$
-\partial_t^2-\lambda A^2q(At)^2,
\qquad \lambda\in\{0,2,6,12\}.
\tag{8}
$$

Their periodic kernels are generated, respectively, by $1,q,r,qr$. The complete kernel consists of the 45 normal Jacobi fields, the 26 group tangents, and the time tangent. The nonzero Floquet drift coefficients in the accepted calculation exclude a second independent periodic solution in each scalar block. Thus (7)–(8), the orthogonal projection, and a finite interval boundary-value problem specify $\mathcal J_A^\dagger$ without a spectral choice at infinity.

Set

$$
\mathcal C_Y=\frac12D^3V(X_0)[Z_Y,Z_Y].
\tag{9}
$$

This is the quadratic coefficient in the expansion of the potential gradient. For the BFSS potential its components can be computed directly as

$$
(\mathcal C_Y)_I=\sum_J\bigl(
[Z_J,[Z_J,X_{0,I}]]
+[Z_J,[X_{0,J},Z_I]]
+[X_{0,J},[Z_J,Z_I]]\bigr).
\tag{10}
$$

It is orthogonal to the full periodic kernel. Orthogonality to a physical normal Jacobi field follows by differentiating the vanishing averaged cubic tensor. For a group tangent, differentiate invariance of the loop action under the group while varying along $Z_Y$; the extra second-variation term vanishes because $Z_Y$ is Jacobi. Time translation gives the same argument for the time tangent. This proves the solvability required in (9), including the removed directions.

Merely setting the second-order loop correction to $\mathcal J_A^\dagger\mathcal C_Y$ is not sufficient: that periodic loop can have nonzero quadratic broken-group momentum. The following cell imposes its vanishing.

## Charge correction

Choose any basis $\xi_\alpha$ of the 26-dimensional broken Lie algebra $\mathfrak m$. Each acts as a real skew-adjoint operator on configurations. Let $\mathbf T=(T_1,T_2,T_3,0,\ldots,0)$ and set

$$
t_\alpha=\xi_\alpha\mathbf T,
\qquad G_{\alpha\beta}=(t_\alpha,t_\beta),
\qquad \mathcal B_A\Omega=-2\Omega X_0'.
$$

$$
j_\alpha(Y)=\langle(Z_Y',\xi_\alpha Z_Y)\rangle,
\qquad
d_\alpha(Y)=j_\alpha(Y)
-2\langle(\xi_\alpha X_0',\mathcal J_A^\dagger\mathcal C_Y)\rangle.
\tag{11}
$$

$G$ is positive definite. The stabilizer needs no such drift variable: its quadratic momentum on $Z_Y$ vanishes pointwise because it preserves each of the four orthogonal blocks in (6), in each of which position and velocity are proportional. Its quantum constraint is retained as covariance, not divided out here.

For a second-order periodic shape correction $W$ and a second-order constant group drift $\Omega$, expand a relative loop

$$
X(t)=\exp(\epsilon^2t\Omega)
[X_0(t)+\epsilon Z_Y(t)+\epsilon^2W(t)].
$$

The quartic coefficient of its averaged Lagrangian is

$$
L_4(W,\Omega)=
\frac12\langle W,\mathcal J_AW\rangle
-\langle\mathcal C_Y,W\rangle
-\langle V(Z_Y)\rangle
+\Omega\cdot j(Y)
+\langle W,\mathcal B_A\Omega\rangle
+\frac{A^2\mu}{2}\Omega^TG\Omega.
\tag{12}
$$

For example, the cross term in $\Omega$ follows by integrating
$\langle(W',\Omega X_0)+(X_0',\Omega W)\rangle
=-2\langle W,\Omega X_0'\rangle$.
Stationarity in $W$ is the second-order Euler equation in the rotating frame. Stationarity in $\Omega$ sets the averaged quadratic charge to zero; the Euler equation makes that charge constant in time, hence zero pointwise through this order.

The resulting symmetric block system is

$$
\begin{pmatrix}
\mathcal J_A&\mathcal B_A\\
\mathcal B_A^*&A^2\mu G
\end{pmatrix}
\binom W\Omega
=\binom{\mathcal C_Y}{-j(Y)}.
\tag{13}
$$

It is invertible after removing the periodic Jacobi kernel. In fact every broken tangent is a $\lambda=2$ mode. With the accepted unit-amplitude frame

$$
g=-r-qW_0,\qquad W_0'=q^2-\mu,\qquad
\kappa=-\mu,
$$

one has $\mathcal J_Ag(At)=2A^2\kappa r(At)$ and
$\langle rg\rangle=-(1+\mu^2)/2$. Consequently

$$
A^2\mu G-\mathcal B_A^*\mathcal J_A^\dagger\mathcal B_A
=-\frac{A^2}{\mu}G.
\tag{14}
$$

For the moment identity, integrate $(q^2W_0)'$ and use $\langle q^4\rangle=1/3$ and $\langle r^2\rangle=2/3$. The negative sign in (14) is the actual parabolic group Floquet sign, not a chosen variational convention.

The fixed-action quartic energy is minus the stationary value of (12). Eliminating both cell variables gives the promised complete formula:

$$
\boxed{\displaystyle
\mathcal V_4(Y)=
\langle V(Z_Y)\rangle
+\frac12\langle\mathcal C_Y,
\mathcal J_A^\dagger\mathcal C_Y\rangle
-\frac{\mu}{2A^2}\,d(Y)^TG^{-1}d(Y).
}
\tag{15}
$$

The quadratic averaged loop Lagrangian is zero on every Jacobi field (6), for every breathing frequency. Its quadratic contribution to the fast action therefore vanishes after solving the cell. The Legendre transform from frequency to fixed fast action adds no square of a quadratic action shift to (15). This is the general version of the cancellation displayed explicitly for the perpendicular family in [mixed polarization](nonlinear-mixed-polarization.md).

Adding a periodic Jacobi field to $W$ leaves (12) and (15) unchanged: both $\mathcal C_Y$ and $\mathcal B_A\Omega$ are orthogonal to that kernel. All terms in (15) are independent of $A$ after rescaling time: $\mathcal C_Y$ scales as $A$, $\mathcal J_A^\dagger$ as $A^{-2}$, and $d$ as $A$. The formula is a finite prescription for the full quartic tensor, not a replacement by its perpendicular restriction.

There is no hidden quadratic slow one-form in this cell gauge. At the chosen turning point, the time parities of $(s,qc,qr a,rb)$ are $(+,+,-,-)$. The quadratic one-form has components obtained by averaging $(Z_Y',\partial_YW)+(W',\partial_YZ_Y)$. The physical part of $W$ has the parity of its two source profiles, since $q$ and $\mathcal J_A$ are even in time. A nonzero average therefore requires a cubic tensor with the product of its three profile parities negative. Among the possible physical tensors $SSS,SCC,SAA,SCA,SBB$, only $SCA$ has that property, and the accepted exact contraction makes that tensor identically zero. The radial and group parts of $W$, including the drift correction, are orthogonal to the physical normal profiles and contribute nothing to this one-form. This directly identifies the momentum convention used in (1).

When $Y=b$ is purely perpendicular, the accepted constrained cell has $d=0$. Equation (15) then gives exactly

$$
\mathcal V_4(0,0,0,b)
=\eta\operatorname{Tr}C_0^2
-\frac{\mathcal B^2}{21}+\frac27\mathcal C,
\tag{16}
$$

with the notation of [mixed polarization](nonlinear-mixed-polarization.md#full-perpendicular-configuration-quartic). In particular the commuting two-polarization value is $-16b^4/21$. This negative term is retained in (1).

A separate new calculation shows that the last term of (15) is needed. Use the unnormalized profiles

$$
S=\operatorname{diag}(1,-1,0),\quad
s_i=S_{ij}T_j,\quad
a_{i,jk}=\delta_{ij}\delta_{k3}
+\delta_{ik}\delta_{j3}-\frac23\delta_{jk}\delta_{i3},
\quad Z=u s+vqr a.
$$

For the broken gauge generator $\xi_*=E_{12}+E_{21}$, acting by $i[\xi_*,X]$, the exact contraction gives

$$
G_{**}=12,\qquad
(\mathcal C_Y)_{uv}=-4uvq^2r\,t_*,\qquad
\mathcal J^\dagger(\mathcal C_Y)_{uv}=-uvr\,t_*.
$$

The bare average $j$ is zero, but $d_*=16uv$ and all other components in an orthogonal broken-generator basis vanish. The resulting charge term is

$$
-\frac\mu2 d^TG^{-1}d
=-\frac{32\mu}{3}u^2v^2.
\tag{17}
$$

This is the charge contribution to that mixed coefficient, not a claim that the other two contributions in (15) vanish. With trace-normalized amplitudes $U=2u$ and $V=\sqrt{20/3}\,v$, it is $-2\mu U^2V^2/5$. The complete short matrix calculation is in [quartic charge cell](quartic-charge-cell.md).

## Fermion transport

Let $M=V_F(\mathbf T)$ and use the actual orbit transport

$$
U(t)=\exp[-iM\Theta(At)],\qquad \Theta'=q.
$$

For a unit profile $z$ in a given block set

$$
\mathcal F_f(z)=\frac1{P_A}\int_0^{P_A}
f(At)U(t)^*V_F(z)U(t)\,dt.
\tag{18}
$$

These are Hermitian matrices on the full Clifford module. The exact identities
$q^2=\cos(2\Theta)$ and $r=-\sin(2\Theta)$ imply
$\mathcal F_q=\mathcal F_{qr}=0$: both integrals are closed-excursion integrals in $\Theta$. They require no commutativity of $M$ and $V_F(z)$. The remaining terms are

$$
\mathcal F_1(s)=\langle\cos(\Theta\operatorname{ad}_M)\rangle V_F(s),
$$

$$
\mathcal F_r(b)=-i\langle
\sin(2\Theta)\sin(\Theta\operatorname{ad}_M)
\rangle V_F(b).
\tag{19}
$$

The dependence on $s,b$ is linear. Their restriction is the action on the equivariant function space below, rather than a compression to a preferred finite-dimensional fermion seed. Transverse derivatives can move that seed. Quadratic changes in physical position affect $hV_F$ only at weight five and do not alter (18)–(19).

## Inherited local domain

Fix the ordinary Spin(9) type $\lambda_0=(6,6,6,0)$ and total canonical-conjugation sign minus as before. A normal coefficient is a function
$\phi:E\longrightarrow\operatorname{Hom}(V_{\lambda_0},\mathscr F)$ satisfying

$$
\phi(ky)=U_{\mathscr F}(k)\phi(y)D_{\lambda_0}(k)^{-1},
\qquad
U_{\mathscr F}(C)\phi(C_Ey)=-\phi(y).
\tag{20}
$$

Gauge factors act trivially on the source representation. Use the Euclidean normal measure and the Hilbert–Schmidt fiber inner product; the fixed group integration changes this only by the constant already given by Schur orthogonality in the preceding construction.

Let $\mathscr B$ combine the inherited half-return action on $E$, the fermion action of the normalizer $n$, and the inverse action on $V_{\lambda_0}$. It is the same involution as in the preceding construction, now also acting on the normal argument. For $\chi=\pm1$, set

$$
\mathcal D_{0,\chi}=
\{\phi\in C_c^\infty(E;\operatorname{Hom}(V_{\lambda_0},\mathscr F)):
\text{(20) holds},\ \mathscr B\phi=\chi\phi\}.
\tag{21}
$$

Let $\mathcal H_\chi$ be its $L^2$ closure. The previously constructed radial profile and nonzero half-return seed show that these spaces are nonzero. Formula (1) preserves (20), commutes with $\mathscr B$, and is symmetric on (21). Its minimal closed realization is

$$
K_{\min,\chi}
=\overline{\mathcal K_4|_{\mathcal D_{0,\chi}}}^{\,\mathrm{graph}}.
\tag{22}
$$

This is the realization directly inherited from compactly supported physical test states in the local construction. It does not assert that (22) is self-adjoint, or specify a boundary condition at $|y|=\infty$. The ambient BFSS domain and exterior matching may contain information needed for a larger limiting realization; the local finite-order expansion does not supply that information.

The classical two-polarization subsystem does not define a quantum reducing subspace of $L^2(E)$. Restricting a wavefunction to its lower-dimensional configuration plane would not produce such a subspace. Likewise, freezing the fermion seed generally fails because of (19). Neither shortcut is used here.

## Finite-profile transfer

Put $\epsilon=h^{1/3}$ and use the accepted FIO and exact cubic multiplication phase. On any fixed profile in (21), weighted Taylor expansion through degree four gives, after the scalar and fermion orbit transport,

$$
P_h-1=hD_t+h^{4/3}K_4(t)+O_\phi(h^{5/3}).
\tag{23}
$$

The remainder includes all terms of weight at least five. The existing $O(h^2)$ compact graph-FIO operator-norm error is smaller. The scalar exclusions above remove $Q\eta$, $Q\tau$, and scalar $hQ$. The full cubic homological gauge removes the averaged $Q^2P$ coefficient. Computing the scalar quartic by stationary periodic loops, with the zero-charge Routh cell (12), identifies its coefficient with (15). Ordering contributes no additional invariant linear scalar. Thus the average of $K_4(t)$ in this gauge is precisely (1), including (18).

For a fixed $\phi\in\mathcal D_{0,\chi}$, solve the finite-period equation

$$
D_tw(t)=-(K_4(t)-\mathcal K_4)\phi.
\tag{24}
$$

The zero-average primitive is smooth and compactly supported in the normal variable because $K_4(t)$ is a polynomial differential operator of order at most two. Equation (24) can be solved with the inherited half-return condition: the component in the fast kernel has zero average, and the complementary half-return component fixes the integration constant. Equivalently one projects onto the fast kernel before inverting $D_t$. Full-period averaging and the half-return involution give the same compression to $\mathcal H_\chi$.

Replace the leading coefficient by $\phi+\epsilon w(t)$. Then $hD_t(\epsilon w)$ cancels the oscillatory order-four term. The remaining order-four coefficient is $(\mathcal K_4-\lambda)\phi$, while acting on the correction and the weighted remainder costs $O_\phi(h^{5/3})$. Apply the existing physical compact cutoff and normalization. The fixed-profile microlocal cutoff error remains $O_\phi(h^\infty)$. This proves (2) on the same half-return sequence, with constants allowed to depend on finitely many seminorms of $\phi$.

This step is finite-period averaging and a fixed-profile weighted estimate. It supplies no uniform estimate for arbitrary profiles whose support, derivative, or momentum scale diverges. Such uniformity is unnecessary for the sufficiently slow diagonal below, but its absence must be respected.

## Spectral consequence and remaining gap

At a fixed real normal-energy center $\lambda$, the exact useful criterion for this route is

$$
\lambda\in\sigma_{\mathrm{ap}}(K_{\min,\chi})\cap\mathbb R.
\tag{25}
$$

Because (21) is a graph core for (22) by definition, (25) is equivalent to normalized $\phi_j\in\mathcal D_{0,\chi}$ with
$\|(\mathcal K_4-\lambda)\phi_j\|\to0$.
Applying (2) and choosing $h_j$ sufficiently slowly along the fast sequence gives

$$
\|(P_{h_j}-1-h_j^{4/3}\lambda)u_j\|=o(h_j^{4/3}).
\tag{26}
$$

One must simultaneously arrange shrinking physical normal support and momentum tails, for example $h_j^{1/3}R_j\to0$ when $R_j$ bounds the support of $\phi_j$, and make each fixed-profile remainder constant negligible. The [minimal-domain note](quartic-minimal-domain.md#slow-diagonal) states this diagonal precisely.

Returning to the original BFSS scaling, the energy center in (26) is

$$
E_j+\lambda,\qquad E_j=h_j^{-4/3},
$$

and its absolute residual is $o(1)$. For one fixed profile, improvement instead requires an actual effective eigenvector in the inherited graph domain, with a justified compact approximation if it is not compactly supported. Merely minimizing the variance of a fixed compact trial function still leaves a fixed nonzero leading residual in general.

Neither an eigenfunction of a formally chosen self-adjoint extension nor a negative quartic direction proves (25). The [minimal-domain note](quartic-minimal-domain.md) gives a direct counterexample: for $-\partial_x^2-x^4$ on $C_c^\infty(\mathbb R)$, at every real $\lambda$ there is a positive residual lower bound, even though self-adjoint extensions have eigenvalues. The 45-mode operator is not identified with that scalar model; its own essential self-adjointness, deficiency, and real approximate-point spectrum remain undetermined.

Thus the present gain is the complete order-four operator prescription, the explicit missing charge correction, and a precise transfer criterion. No $o(1)$ BFSS residual or positive BFSS eigenvalue is established without resolving (25) or providing another controlled construction. Even (26), if obtained, would remain a quasimode statement and would not by itself settle exact point spectrum.

## Batch 038 continuation

Batch 038 evaluates the [pure spin-three quartic and full flat-ray Hessian](active-spin-three-quartic.md). The [full-operator support bound](characteristic-normal-profile.md) excludes zero residual in every fixed effective ball, while the [flat-channel calculation](flat-core-channel-obstruction.md) excludes a fixed transverse profile around the new classical zero cone. Varying profiles with expanding support remain the relevant unresolved possibility.
