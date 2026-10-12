# An exact truncated radial spinor energy

Status: an exact identity for the actual BFSS zero state expresses the radial spinor energy in [the radial Clifford trial](radial-clifford-trial.md) as a truncated Yukawa expectation and an explicit scalar cutoff cost. A coefficient estimate bounds that energy at the scale $N^{1/3}$ on a natural-radius annulus when the cutoff cost is at the target scale. Reaching $N^{-1}$ requires additional cancellation in the stated Yukawa expectation. A separate uncertainty inequality gives a necessary radial width of order at least $\sqrt N$ for that trial criterion. Neither the cancellation nor a conflicting concentration estimate is proved. Written 2026-10-12. This records a new derivation and has not received a separate independent review.

## Result

Let $\Omega=\Omega_N$ be the accepted normalized physical zero state, let $d=N^2-1$ and $D=9d$, and let $\chi\in C_c^\infty((0,\infty);\mathbb R)$ be an annular radial cutoff with $m=\|\chi\Omega\|^2>0$. Retain the notation

$$
\mathscr T=\partial_r+\frac{D-1}{2r},
\qquad
s=\sqrt2\left\|\chi\mathscr T\Omega+\frac{\chi'}2\Omega\right\|,
\qquad
b=\|\chi'\Omega\|,
\qquad
c=\|\chi\Omega/r\|.
\tag{1}
$$

There is a specific self-adjoint fermion multiplier $F_{\mathrm{rad}}(X)$, defined in (8) below, for which

$$
\boxed{
s^2
=\frac12\left\|(\chi'-\chi/r)\Omega\right\|^2
-\frac38\langle\chi\Omega,F_{\mathrm{rad}}\chi\Omega\rangle.
}
\tag{2}
$$

This is an identity for the full half-density spinor derivative, including radial variation of its angular and fermionic profile. It does not replace that derivative by the scalar radial probability derivative. Every term is truncated, and no untruncated moment is required.

Suppose $\operatorname{supp}\chi\subset[r_-,R]$ with $r_->0$, and put

$$
\beta=\frac b{\sqrt m},\qquad
\zeta=\frac c{\sqrt m},\qquad
\kappa_N=4\sqrt{2N(N^2-1)}.
$$

An unconditional quantitative consequence is

$$
\boxed{
\frac{s^2}{m}
\leq\frac12(\beta+\zeta)^2
+\frac{3\sqrt2}{r_-}
\sqrt{\frac{\beta^2}{2}+\kappa_N R}.
}
\tag{3}
$$

For $r_-=a\mathfrak s_N$, $R=C\mathfrak s_N$, where $0<a<C$ are fixed and

$$
\mathfrak s_N=\sqrt{N^2-1}\,N^{-1/6},
$$

one has $\zeta^2=O(N^{-5/3})$. Even if $\beta^2=O(N^{-1})$, the second term in (3) is $O(N^{1/3})$. Thus the direct coefficient estimate loses a factor $N^{4/3}$ at the energy level relative to the desired $O(N^{-1})$ bound. This is a limitation of that estimate, not a lower bound on the actual radial energy.

There is also a necessary condition on the normalized cutoff radial measure. Let $\sigma_\chi^2(r)$ be the variance of $r$ in $\chi^2\|\Omega\|^2\,dX/m$. Then

$$
\boxed{
\sqrt2\frac s{\sqrt m}+\frac b{\sqrt m}
\geq\frac1{\sigma_\chi(r)},
\qquad
\frac{s^2+b^2}{m}\geq\frac1{3\sigma_\chi^2(r)}.
}
\tag{4}
$$

Consequently, the radial Clifford trial premise $(s^2+b^2)/m\leq C_1/N$ requires $\sigma_\chi^2(r)\geq N/(3C_1)$. No lower bound on $m$ is needed in this implication. This necessary width condition is not sufficient, since the full spinor profile can vary rapidly while its scalar radial measure remains broad.

## Coefficient convention

Use the normalization of [the accepted threshold manuscript, section 2](../input/openai/threshold-bound-state/sections/02-algebra.tex), with input authority as fixed in [the input register](../input/README.md). Color space is the real Euclidean space $\mathfrak k$ of traceless Hermitian matrices, with $\langle X,Y\rangle=\operatorname{Tr}(XY)$ and real bracket $[X,Y]=(XY-YX)/i$. A color index $A$ refers to an orthonormal basis. The real symmetric $16$-by-$16$ gamma matrices obey the Euclidean Clifford relations, and

$$
\{\theta_\alpha^A,\theta_\beta^B\}
=\delta^{AB}\delta_{\alpha\beta}I.
$$

Write $\theta(z)=\sum_{A,\rho}\theta_\rho^A z_\rho^A$ for a real vector $z$ in the fermion coefficient space $\mathcal E=\mathfrak k\otimes\mathbb R^{16}$. The physical Hamiltonian and charge have the forms

$$
\begin{aligned}
H&=-\frac12\Delta+V+F,\\
V(X)&=\frac12\sum_{i<j}\|[X_i,X_j]\|^2,\\
Q_\alpha&=K_\alpha+B_\alpha,\\
K_\alpha&=-i\sum_{i,A}\theta^A(\gamma^i e_\alpha)\partial_{X_i^A},\\
B_\alpha&=\theta(b_\alpha),
\qquad
b_\alpha^A=-\sum_{i<j}[X_i,X_j]^A\gamma^{ij}e_\alpha,\\
c_\alpha(X)&=\sum_{i,A}X_i^A\theta^A(\gamma^i e_\alpha).
\end{aligned}
\tag{5}
$$

Here $K_\alpha$ is a first-order charge, distinct from the scalar kinetic energy $-\Delta/2$. To specify the Yukawa sign, let $M_X$ be the real skew matrix on $\mathcal E$ given by

$$
(M_Xz)^A
=\sum_{j,B}(\operatorname{ad}X_j)_{AB}\gamma^jz^B,
\qquad
F(X)=-\frac i2\theta^t M_X\theta.
\tag{6}
$$

The adjoint matrix is defined by $(\operatorname{ad}X_j)Y=[X_j,Y]$. This fixes all signs in (2).

For $r>0$, introduce the orthonormal coefficient vectors

$$
e_\alpha(X)^A=\frac1r\sum_iX_i^A\gamma^i e_\alpha,
\qquad
P_X=\sum_{\alpha=1}^{16}|e_\alpha(X)\rangle\langle e_\alpha(X)|.
\tag{7}
$$

The $e_\alpha$ on the right of the first formula is the fixed standard spinor basis; $e_\alpha(X)$ is its image in $\mathcal E$. Their orthonormality follows by cancellation of the spatially antisymmetric gamma term against the symmetric Gram matrix of $X$. Thus $P_X$ is an orthogonal projection of rank $16$. Define

$$
\boxed{
F_{\mathrm{rad}}(X)
=-\frac i4\theta^t(P_XM_X+M_XP_X)\theta.
}
\tag{8}
$$

The coefficient matrix in (8) is skew, so this multiplier is self-adjoint. It is the symmetrized projection of one fermion coefficient leg of the Yukawa matrix. In particular, it includes mixing between the range of $P_X$ and its orthogonal complement; it is not the operator obtained by replacing $M_X$ with $P_XM_XP_X$. It is smooth on $r>0$, homogeneous of degree one, and physical under gauge transformations. No choice of a fast normal-mode frame is involved.

## Local domain and response identity

The accepted charge-domain theorem gives $Q_\alpha\Omega=0$ distributionally, local $H^1$ regularity, and the common physical form identity $q_H[\psi]=\|Q_\alpha\psi\|^2$. Local elliptic regularity gives smoothness of $\Omega$. Every annular multiplier used below is smooth with bounded derivatives on its compact support. Its product with $\Omega$ is therefore in $H^1_c$ and in the physical form domain. Ambient mollification inside a compact set, followed by gauge averaging, gives physical smooth approximants in each charge graph norm. This also identifies the form with the ordinary kinetic plus potential expression on these compact products.

The following distributional identity is the key local response formula:

$$
\boxed{
H(c_\alpha\Omega)=3iB_\alpha\Omega.
}
\tag{9}
$$

It does not assume that either uncut vector in (9) is square integrable globally. To derive it, the CAR imply

$$
[\theta^tM_X\theta,\theta(z)]=2\theta(M_Xz),
\qquad
M_Xe_\alpha(X)=-\frac2r b_\alpha(X).
\tag{10}
$$

The second identity follows by pairing $(i,j)$ and $(j,i)$ in $\sum_{i,j}\gamma^j\gamma^i[X_j,X_i]$. Equations (6) and (10) give

$$
[F,c_\alpha]=2iB_\alpha.
$$

The scalar quartic potential commutes with $c_\alpha$, while its linearity in $X$ gives

$$
[-\tfrac12\Delta,c_\alpha]=-iK_\alpha.
$$

Hence

$$
[H,c_\alpha]=-iQ_\alpha+3iB_\alpha.
\tag{11}
$$

Acting on the actual common zero state proves (9).

The same-charge radial identity already used in the Clifford trial is

$$
Q_\alpha\left(\chi\frac{\sqrt2c_\alpha}{r}\Omega\right)
=-i\sqrt2\left(\chi\mathscr T\Omega+\frac{\chi'}2\Omega\right).
\tag{12}
$$

It follows from $\{Q_\alpha,c_\alpha\}=-i(r\partial_r+D/2)$ and the scalar multiplier product rule. Thus $s^2$ is the actual energy of each of the sixteen normalized-symbol trial vectors in (12).

For a smooth scalar compactly supported multiplier $f$ and a locally smooth physical spinor $\psi$, integration by parts gives the local scalar IMS identity

$$
q_H[f\psi]
=\operatorname{Re}\langle f^2\psi,H\psi\rangle
+\frac12\int|\nabla f|^2\|\psi\|^2\,dX.
\tag{13}
$$

All pairings in (13) are compactly supported; no global domain for $\psi$ is required. Apply it to $\psi=c_\alpha\Omega$ and $f=\sqrt2\chi/r$. Since $c_\alpha^2=r^2I/2$, equations (9), (12), and (13) give, separately for every $\alpha$,

$$
\boxed{
s^2
=\frac12\|(\chi'-\chi/r)\Omega\|^2
+6\int\frac{\chi^2}{r^2}
\langle\Omega,ic_\alpha B_\alpha\Omega\rangle\,dX.
}
\tag{14}
$$

The last integrand is real. Indeed $\{c_\alpha,B_\alpha\}=0$: its scalar Clifford contraction is a sum of $\tau_{ijk}e_\alpha^t\gamma^{ijk}e_\alpha$, with $\tau_{ijk}=\langle[X_i,X_j],X_k\rangle$ alternating and $\gamma^{ijk}$ skew. Thus $ic_\alpha B_\alpha$ is self-adjoint.

Finally, the definitions in (7), equation (10), and skewness of $M_X$ imply the pointwise identity

$$
\frac i{r^2}\sum_{\alpha=1}^{16}c_\alpha B_\alpha
=\frac i4\theta^t(P_XM_X+M_XP_X)\theta
=-F_{\mathrm{rad}}.
\tag{15}
$$

For example, substitute $c_\alpha=r\theta(e_\alpha(X))$ and $b_\alpha=-(r/2)M_Xe_\alpha(X)$. The coefficient matrix of $\sum_\alpha\theta(e_\alpha)\theta(M_Xe_\alpha)$ is $-P_XM_X$, whose skew part is $-(P_XM_X+M_XP_X)/2$; its trace is zero. Averaging (14) over the sixteen charge labels proves (2).

## Quantitative coefficient bound

The bracket-square calculation in the accepted charge algebra gives $B_\alpha^2=V I$ for a real unit charge. Its possible four-form remainder vanishes by the invariant color inner product and the Jacobi identity. Together with $c_\alpha^2=r^2I/2$ and $\{c_\alpha,B_\alpha\}=0$, this yields the exact pointwise identity

$$
(ic_\alpha B_\alpha)^2=\frac{r^2V}{2}I.
\tag{16}
$$

In particular, (15) gives

$$
\boxed{
\|F_{\mathrm{rad}}(X)\|\leq\frac{8\sqrt2}{r}\sqrt{V(X)}.
}
\tag{17}
$$

This estimate has no explicit factor $d$: the projected fermion space has fixed dimension $16$. It nevertheless need not be small on a natural-radius ground-state annulus.

Set $V_\chi=\int\chi^2V\|\Omega\|^2\,dX$. Cauchy--Schwarz and $r\geq r_-$ on the cutoff support give

$$
\left|\langle\chi\Omega,F_{\mathrm{rad}}\chi\Omega\rangle\right|
\leq\frac{8\sqrt2}{r_-}\sqrt{mV_\chi}.
\tag{18}
$$

The actual ground-state scalar cutoff identity is $q_H[\chi\Omega]=b^2/2$. Using the nonnegative scalar kinetic energy and [the established fermion bound](core-separation.md), $F(X)\geq-\kappa_Nr$, gives

$$
\boxed{
V_\chi\leq\frac{b^2}{2}+\kappa_NR m,
\qquad \kappa_N=4\sqrt{2N(N^2-1)}.
}
\tag{19}
$$

Combining (2), (18), (19), and $\|(\chi'-\chi/r)\Omega\|\leq b+c$ proves (3). This argument only uses compact products of the zero state and actual coefficient bounds; a local Caccioppoli estimate is not being asserted to reach the mass scale.

## Natural-scale cancellation

For a sequence of fixed-shape annular locations $r_-=a\mathfrak s_N$, $R=C\mathfrak s_N$, the direct potential term in (3) has the explicit leading coefficient scale

$$
\frac{3\sqrt2}{a\mathfrak s_N}\sqrt{\kappa_N C\mathfrak s_N}
=\frac{6\,2^{3/4}\sqrt C}{a}N^{1/3}.
\tag{20}
$$

Under the desired cutoff condition $\beta^2=O(N^{-1})$, the scalar term in (2), divided by $m$, is already $O(N^{-1})$. Therefore (2) gives an exact replacement for the remaining derivative condition:

$$
\boxed{
\frac{s^2}{m}=O(N^{-1})
\quad\Longleftrightarrow\quad
\frac{\langle\chi\Omega,F_{\mathrm{rad}}\chi\Omega\rangle}{m}
\geq-O(N^{-1}).
}
\tag{21}
$$

The inequality on the right means a lower bound by $-C_2/N$ with a rank-independent constant. The other direction of the expectation is automatically controlled: positivity of $s^2$ in (2) gives

$$
\frac{\langle\chi\Omega,F_{\mathrm{rad}}\chi\Omega\rangle}{m}
\leq\frac{4}{3}(\beta+\zeta)^2=O(N^{-1}).
\tag{22}
$$

Thus (21) is equivalently a bound on the absolute value of this signed truncated expectation. The available operator-norm comparison (18)--(20) only bounds it at $O(N^{1/3})$. Reducing that comparison to $O(N^{-1})$ requires a cancellation or structural estimate beyond a bound on the scalar quartic energy.

For a fixed charge and at a point where $V>0$, (16) makes $ic_\alpha B_\alpha/(r\sqrt{V/2})$ a self-adjoint involution. Hence its contribution in (14) is a signed fermionic polarization weighted by $\sqrt V/r$. The identity retains that sign; replacing it by its norm gives (3). At commuting configurations $V=0$ and $F_{\mathrm{rad}}=0$. No positive pointwise lower bound of this observable follows from the radius alone.

This is a useful reformulation of the unknown actual-ground estimate. It is not a proof that the needed cancellation occurs or that it fails. In particular, an upper bound of order $N^{1/3}$ cannot be read as an obstruction of that order.

## Truncated uncertainty and bounded response

Write the polar half-density spinor as

$$
\Phi(r,\omega)=r^{(D-1)/2}\Omega(r\omega),
\qquad
u_\chi(r,\omega)=\frac{\chi(r)\Phi(r,\omega)}{\sqrt m}.
$$

The function $u_\chi$ is a normalized compactly supported vector in the radial half-line with values in the angular fermion Hilbert space. Let $\bar r_\chi$ be its radial mean. Integration by parts gives

$$
1=-2\operatorname{Re}\langle(r-\bar r_\chi)u_\chi,\partial_r u_\chi\rangle,
\qquad
\frac1{2\sigma_\chi(r)}\leq\|\partial_r u_\chi\|.
\tag{23}
$$

The definition of $s$ retains only half of the derivative of the cutoff, so

$$
\|\partial_r u_\chi\|
\leq\frac{s}{\sqrt{2m}}+\frac{b}{2\sqrt m}.
\tag{24}
$$

Equations (23)--(24), and then Cauchy--Schwarz in the two numbers $s,b$, prove (4). Equivalently,

$$
\frac{s^2}{m}
\geq\frac12\left(\frac1{\sigma_\chi(r)}-\beta\right)_+^2.
\tag{25}
$$

This is a necessary condition for these particular radial Clifford trials. A different trial construction need not obey their sufficient energy criterion.

There is an additional exact ground-response interpretation using a bounded scalar multiplier. Put

$$
f_\chi(r)=\int_0^r\chi(t)\,dt,
\qquad
Z_\chi=(f_\chi-\langle f_\chi\rangle_\Omega)\Omega.
\tag{26}
$$

The primitive is bounded and constant outside a compact radial interval. Its charge commutator is compactly supported, so $Z_\chi$ belongs to the form domain. Its distributional Hamiltonian image is the compactly supported $L^2$ vector

$$
HZ_\chi
=-\left(\chi\mathscr T\Omega+\frac{\chi'}2\Omega\right).
\tag{27}
$$

The form identity tested first on the physical compact core and then extended by form continuity shows $Z_\chi\in D(H)$ with this image. This uses no global derivative or moment of $\Omega$. The exact first two spectral moments are therefore

$$
\|Z_\chi\|^2=\operatorname{Var}_\Omega(f_\chi),
\qquad
q_H[Z_\chi]=\frac m2,
\qquad
\|HZ_\chi\|^2=\frac{s^2}{2}.
\tag{28}
$$

Cauchy--Schwarz between $Z_\chi$ and $HZ_\chi$ gives

$$
\boxed{
s^2\operatorname{Var}_\Omega(f_\chi)\geq\frac{m^2}{2}.
}
\tag{29}
$$

If $\chi\geq0$ and $L_\chi=\int_0^\infty\chi(t)\,dt$, the range of $f_\chi$ has length $L_\chi$, so $\operatorname{Var}_\Omega(f_\chi)\leq L_\chi^2/4$ and

$$
\frac{s^2}{m}\geq\frac{2m}{L_\chi^2}.
\tag{30}
$$

At an annular width comparable to $\mathfrak s_N$, this lower bound is only of inverse-radius-square size, with the additional factor $m$ when $\chi$ is bounded. It is compatible with $O(N^{-1})$. It does not supply the stronger rank-dependent obstruction that would be needed to rule out the radial trial criterion.

## Scope

The exact local commutator (11) and scalar localization yield an actual derivative-free formula for the previously unknown radial spinor norm. The quantitative upper estimate (3) and width constraint (4) retain all cutoff costs and require no global moment hypothesis. They expose two concrete requirements for the radial Clifford route: a sufficiently broad normalized cutoff radial measure, and suppression of the negative expectation of the explicitly defined symmetrized radial Yukawa component.

Neither requirement follows here from uniqueness, Spin(9) symmetry, or the zero-charge equation alone. The scalar radial measure also does not control all radial variation of the spinor profile. The $N^{1/3}$ comparison is an upper estimate and the width inequality is a necessary condition; neither establishes a conflicting property of the actual zero state at the natural radius. The $O(N^{-1})$ Dirichlet trial conclusion and Physics Atlas #70 therefore remain unresolved.
