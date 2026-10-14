# Actual local zero-charge germ and the capture gap

## Result

This forty-seventh-batch note does not establish a uniform upper bound on the first weak-frequency crossing, or a normalized compact physical trial of energy $O(n^{1/3})$ inside $r\le Cn^{5/6}$. It proves a stronger local obstruction than the earlier [free polynomial construction](radial-compatibility-curvature.md#physical-free-polynomial-family).

**Local germ theorem.** At every fixed rank $n\ge3$ and canonical coupling one, there is an unbounded sequence of integers $\ell$ for which the actual BFSS equations have a nonzero analytic solution germ $\Omega_\ell$ at the origin with all of the following properties:

* $\Omega_\ell$ is gauge invariant, even, and a Spin(9) singlet.
* Every actual supercharge annihilates it: $Q_\alpha\Omega_\ell=0$ for $\alpha=1,\ldots,16$.
* Its first nonzero homogeneous term has degree $\ell$.

These are local solutions, not global $L^2$ states and not counterexamples to any statement about the accepted normalized ground state. The construction shows that regularity, analyticity, physical symmetry and the complete local system of sixteen actual charges do not themselves bound the vanishing order. A bound for the globally selected ground state must use information that distinguishes it from these germs. In particular, the theorem does not preclude such a bound obtained from global normalizability or a boundary condition.

## Actual operator

Work on the ambient real configuration space $\mathbb R^D$, where

$$
d=n^2-1,\qquad D=9d.
\tag{1}
$$

The fermion space is finite dimensional. The canonical Hamiltonian has analytic matrix coefficients,

$$
H=-\frac12\Delta+F_1(X)+V_4(X),
\tag{2}
$$

where the Yukawa multiplication operator $F_1$ is homogeneous of degree one and the scalar bosonic potential $V_4$ is homogeneous of degree four. Write

$$
Q_\alpha=Q_\alpha^{(0)}+Q_\alpha^{(2)},
\tag{3}
$$

with constant-coefficient first-order kinetic part and degree-two multiplication part. On gauge-invariant functions the exact algebra is

$$
Q_\alpha^2=H,\qquad
\{Q_\alpha,Q_\beta\}=0\quad(\alpha\ne\beta),\qquad
[H,Q_\alpha]=0.
\tag{4}
$$

It is useful to distinguish the two ordered products

$$
\mathscr Q=Q_1\cdots Q_{16},\qquad
\mathscr Q_0=Q_1^{(0)}\cdots Q_{16}^{(0)}.
\tag{5}
$$

Neither is a projection. Equation (4) implies, for a sign depending on $\alpha$,

$$
Q_\alpha\mathscr Q
=\pm\left(\prod_{\beta\ne\alpha}Q_\beta\right)H.
\tag{6}
$$

Each individual charge preserves gauge invariance. The ordered product also preserves the Spin(9)-singlet condition on the $H$-zero solution space. Indeed, the sixteen charges anticommute there and transform by the real spinor representation $\rho$ of Spin(9); hence their top product transforms by $\det\rho(g)=1$. Their product has even parity. These facts will be applied only after imposing gauge invariance and $H\Psi=0$.

## Free harmonic preimage

The following construction makes the nonzero leading term explicit. It uses the regular orbit and horizontal null covector already constructed in [the physical free polynomial family](radial-compatibility-curvature.md#physical-free-polynomial-family); no assertion that an arbitrary group average is nonzero is needed.

Let

$$
G=\operatorname{Spin}(9)\times PSU(n).
\tag{7}
$$

Choose a real unit configuration $a$ with trivial effective $SO(9)\times PSU(n)$ stabilizer. Such a point exists for $n\ge3$: take a regular diagonal first matrix with spectrum different from its negative, a second matrix with nonzero diagonal part orthogonal to the first and all off-diagonal entries nonzero, and complete to mutually orthogonal color matrices with distinct squared norms. There are nine nonzero matrices for $n\ge4$; for $n=3$ take eight and one zero. The simple spatial Gram spectrum reduces a stabilizer to spatial signs; the first two matrices force the gauge transformation to be central and all nonzero signs positive. The remaining sign for $n=3$ is fixed by the spatial determinant.

The orbit dimension is $d+36$, so the sphere has a nonzero horizontal tangent direction because $8d-37>0$. Choose a real unit vector $\eta$ with

$$
\eta\perp a,\qquad \eta\perp T_a(Ga),\qquad
p=a+i\eta.
\tag{8}
$$

Then $p\cdot p=0$. Define the constant fermion operators $q_\alpha(p)$ by

$$
Q_\alpha^{(0)}\bigl(e^{p\cdot X}\zeta\bigr)
=e^{p\cdot X}q_\alpha(p)\zeta.
\tag{9}
$$

The sixteen $q_\alpha(p)$ are independent isotropic Clifford annihilators. Nullness gives their mutual anticommutators zero. Horizontality to spatial rotations makes their mixed radial-tangential Clifford Gram matrix vanish; the two real frames are orthonormal. Thus their Gram matrix with the adjoints is positive definite. Choose dual creation operators $c_\alpha$ satisfying

$$
\{q_\alpha(p),c_\beta\}=\delta_{\alpha\beta}.
\tag{10}
$$

For example, invert the positive mixed Gram matrix and take linear combinations of the $q_\alpha(p)^*$. Let $\psi\ne0$ be an even common vacuum and set

$$
q_\alpha(p)\psi=0\quad\text{for all }\alpha,
\qquad
\chi=c_{16}\cdots c_1\psi.
\tag{11}
$$

There are unused Clifford directions at $n\ge3$, so the common vacuum space has an even vector. The order in (11), together with (10), gives

$$
q_1(p)\cdots q_{16}(p)\chi=\psi.
\tag{12}
$$

In particular $\chi$ is nonzero and even. Gauge-center elements act trivially on the fermion module, and the central Spin(9) element acts as parity; both therefore fix $\psi$ and $\chi$.

With normalized Haar measure and the fermion action $U_g$, put

$$
\begin{aligned}
P_\ell(X)&=\frac1{\ell!}\int_G
       (p\cdot g^{-1}X)^\ell U_g\psi\,dg,\\
R_m(X)&=\frac1{m!}\int_G
       (p\cdot g^{-1}X)^m U_g\chi\,dg.
\end{aligned}
\tag{13}
$$

Both are even, gauge invariant, Spin(9)-singlet homogeneous harmonic polynomials. Harmonicity follows from $p\cdot p=0$. The free top product is invariant under $G$, by the free version of (4), so (12) and the factorial normalization give the exact identity

$$
\boxed{\qquad \mathscr Q_0 R_{\ell+16}=P_\ell.\qquad}
\tag{14}
$$

There is an unbounded sequence of $\ell$ with $P_\ell\ne0$. For completeness, the established nonvanishing argument applies to

$$
\mathcal F(X)=\int_G e^{p\cdot g^{-1}X}U_g\psi\,dg
=\sum_{\ell\ge0}P_\ell(X).
\tag{15}
$$

At $X=ta$, the real part of the phase $p\cdot g^{-1}a$ is at most one, with equality exactly at the finite stabilizer. Its first derivative vanishes by (8), and its Hessian has real part $-\|Ta\|^2$ in each Lie algebra direction $T$. It is therefore strictly negative definite on the effective group tangent space. The complex Gaussian leading coefficient is nonzero. All stabilizer contributions have the same phase and the same vector amplitude $\psi$, because the residual central elements fix this even vector. Consequently

$$
\mathcal F(ta)=c\,e^t t^{-(d+36)/2}(\psi+o(1)),
\qquad c\ne0.
\tag{16}
$$

Thus $\mathcal F$ is not a polynomial. The required sequence of nonzero $P_\ell$ follows, and (14) supplies a nonzero invariant harmonic preimage for each member of that sequence.

## Convergent actual completion

Fix one such $\ell$ and set $m=\ell+16$. It remains to complete $R_m$ to an actual analytic $H$-zero germ. This step concerns the full matrix equation (2), not a formal truncation of the charges.

Choose one Cartesian coordinate $x_D$. Prescribe analytic Cauchy data on its zero hyperplane,

$$
\Psi(X',0)=R_m(X',0),\qquad
\partial_D\Psi(X',0)=\partial_D R_m(X',0).
\tag{17}
$$

The equation $H\Psi=0$ can be solved for the highest normal derivative,

$$
\partial_D^2\Psi
=-\Delta_{X'}\Psi+2(F_1+V_4)\Psi.
\tag{18}
$$

Its leading normal coefficient is the identity. The analytic Cauchy–Kowalevski theorem therefore gives a convergent analytic matrix-valued solution near the origin. No uniform lower bound on this neighborhood is claimed.

To identify the leading term, expand $\Psi=\sum_{j\ge0}\Psi_j$ in homogeneous polynomials. Equation (18) is equivalently

$$
\Delta\Psi_j
=2F_1\Psi_{j-3}+2V_4\Psi_{j-6},
\tag{19}
$$

where negative subscripts mean zero. All homogeneous correction terms have zero Cauchy data on $x_D=0$. A harmonic polynomial with zero value and normal derivative on that hyperplane is zero, by uniqueness of its harmonic Cauchy problem. Induction in (19), and harmonicity of $R_m$, now give

$$
\Psi_j=0\quad(j<m),\qquad
\Psi_m=R_m,\qquad
\Psi_{m+1}=\Psi_{m+2}=0.
\tag{20}
$$

In fact only degrees $m+3j$ occur. In particular,

$$
\Psi=R_m+O(|X|^{m+3}).
\tag{21}
$$

The Cauchy hyperplane need not respect the physical symmetry. Restore it by averaging on a sufficiently small invariant ball contained in the neighborhood of convergence:

$$
\widetilde\Psi(X)=\int_G U_g\Psi(g^{-1}X)\,dg.
\tag{22}
$$

The group is compact and acts orthogonally, so the integral is analytic on a smaller ball. Covariance of $H$ gives $H\widetilde\Psi=0$. The solution is even: the data are even, $H$ preserves parity, and analytic Cauchy uniqueness preserves it. Finally, $R_m$ was already invariant, so averaging does not alter its leading term:

$$
\widetilde\Psi=R_m+O(|X|^{m+3}).
\tag{23}
$$

Define the actual germ by

$$
\Omega_\ell=\mathscr Q\widetilde\Psi.
\tag{24}
$$

It is analytic. Gauge invariance allows (6), which gives $Q_\alpha\Omega_\ell=0$ for every $\alpha$. The symmetry discussion after (6) proves its Spin(9)-singlet condition and even parity.

Each kinetic factor in (3) lowers homogeneous degree by one, while each potential factor raises it by two. Replacing a kinetic factor by a potential factor therefore raises the total degree by three; this degree count also includes derivatives falling on multiplication coefficients. Equations (14) and (23) consequently give

$$
\boxed{\qquad
\Omega_\ell=P_\ell+O(|X|^{\ell+3}),\qquad P_\ell\ne0.
\qquad}
\tag{25}
$$

This proves both nonvanishing and the asserted exact vanishing order. The existence theorem supplied a convergent solution before the top product was applied, so the result is an analytic germ and not merely a compatible formal series.

## Consequence for radial capture

On a sufficiently small punctured ball, let $f_\ell$ be the norm of the full angular half-density of this germ. Equation (25) gives

$$
f_\ell(r)=r^{(D-1)/2+\ell}
\left(\|P_\ell\|_{L^2(S^{D-1})}+O(r^3)\right),
\qquad
\frac{r f_\ell'(r)}{f_\ell(r)}
=\frac{D-1}{2}+\ell+O(r^3).
\tag{26}
$$

Thus arbitrarily high initial frequency is compatible with the complete actual local system, including its convergent analytic completion and the required physical symmetry. Adding more origin derivatives of these equations cannot exclude this family.

There is no conclusion about the frequency at $r=Cn^{5/6}$: the convergence neighborhood and its estimates can depend on $n$ and $\ell$. There is also no claim that any member extends to a global normalizable state. The accepted ground state's uniqueness, global $L^2$ condition, radial moment information and asymptotic selection were not imposed in this construction. They may constrain its particular leading term.

Accordingly, this result closes the proposed route of obtaining a vanishing-order bound from local charge compatibility alone. It supplies neither the missing uniform first-crossing radius in [the radial availability theorem](binary-radial-availability.md) nor the compact child datum in [the binary charge construction](binary-compact-charge-data.md). Further capture work must use quantitative global selection or an independently normalized compact trial.

The forty-eighth-batch [global selection result](binary-global-selection.md) proves an actual positive weighted gap for $rQ$, finite ground-state moments of every order $p<7$, and a logarithmic radial Poincaré inequality. These global conclusions distinguish the normalized zero state from the local germs constructed here. The rank dependence of the exterior starting radius $R_{n,c}$ remains uncontrolled, so natural-radius capture is still open.
