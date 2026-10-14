# Quartic escape multiplier obstruction

Date: 2026-10-14. Batch: 039. Status: a global principal-symbol obstruction for the actual quartic core; new argument awaits independent review. The unit [ENTRY](../ENTRY.md) was reread in full. The coefficients in the accepted [perpendicular quartic](nonlinear-mixed-polarization.md#full-perpendicular-configuration-quartic) and [weighted operator](weighted-quartic-core-operator.md) are inputs, not recomputed here.

## Result

For the actual 45-mode normal Hamiltonian, a smooth equivariant first-order multiplier cannot simultaneously have a nonnegative kinetic commutator and a strictly positive scalar escape term everywhere away from the origin. The obstruction occurs on a **positive one-polarization perpendicular ray**, where the full quartic gradient is radial. It persists for bounded multiplier vector fields.

More precisely, let

$$
E=V_2\oplus V_3\oplus V_1\oplus(V_2\otimes\mathbb R^6),
\qquad K=\operatorname{Spin}(3)_{\rm diag}\times\operatorname{Spin}(6),
$$

$$
G=\operatorname{diag}\left(I_s,-\mu I_c,-\frac{3\mu}{2}I_a,
\frac12I_b\right),\qquad
k(y,\xi)=\frac12\xi^TG\xi+\mathcal V_4(y).
\tag{1}
$$

Let $v:E\to E$ be real, smooth, and $K$-equivariant. For

$$
a_v(y,\xi)=v(y)\cdot\xi,
\qquad A_v=\frac12(v\cdot D+D\cdot v),
$$

define the symmetric kinetic commutator tensor by

$$
(S_v)_{ij}=
\frac12\sum_\ell\left(G_{i\ell}\partial_\ell v_j
+G_{j\ell}\partial_\ell v_i\right).
\tag{2}
$$

Assume $S_v(y)\geq0$ for every $y$. Then, for every unit one-polarization profile $b_0$ and every $r>0$,

$$
\boxed{\{k,a_v\}(rb_0,0)
=-v(rb_0)\cdot\nabla\mathcal V_4(rb_0)\leq0.}
\tag{3}
$$

If $b_0^TS_v(rb_0)b_0$ is positive at any point of this ray, the left side is strictly negative for all sufficiently large $r$, with magnitude bounded below by a positive constant times $r^3$.

Conversely, requiring the scalar term in (3) to be nonnegative along the entire ray forces

$$
v(rb_0)\cdot b_0=0,\qquad
S_v(rb_0)b_0=0\qquad(r\geq0).
\tag{4}
$$

Thus allowing a nonnegative, rather than strictly positive, scalar term loses all radial principal control on this ray. These are statements about the complete scalar Poisson symbol; they do not assert a residual lower bound for the quantum operator.

## Actual positive ray

Fix a unit $u\in\mathbb R^6$ and a real symmetric traceless color matrix $B_0$ with $\operatorname{Tr}B_0^2=1$. Set $b_0=B_0\otimes u$, embedded in $E$ with $s=c=a=0$.

The accepted one-polarization formula, valid for **every** such color matrix, is

$$
\mathcal V_4(0,0,0,B\otimes u)
=\beta\bigl(\operatorname{Tr}B^2\bigr)^2,
\qquad
\beta=\frac{\kappa-4/7}{4}>0.
\tag{5}
$$

Here $\kappa=1/4+(3/2)\langle Q^2\rangle$, with $Q'=q$ and $\langle Q\rangle=0$, is the constant already established in the perpendicular calculation. The positivity in (5) is an accepted coefficient, not a new numerical test.

It matters that the **full** gradient, rather than only the derivative within a restricted plane, satisfies

$$
\nabla\mathcal V_4(rb_0)=4\beta r^3b_0.
\tag{6}
$$

To prove (6), first use the central element $-I\in\operatorname{SO}(6)$. It reverses all $b$ variables and fixes $s,c,a$. Since $\mathcal V_4$ is homogeneous quartic and $K$-invariant, a term linear in any of $s,c,a$ and cubic in $b$ vanishes. Hence the gradient in those three blocks is zero at a pure-$b$ point.

Next, the subgroup $\operatorname{SO}(5)$ fixing $u$ fixes $B_0\otimes u$. The gradient in $V_2\otimes u^\perp$ must therefore be fixed by this subgroup, but that representation has no fixed vector. The remaining gradient belongs to $V_2\otimes u$ and is determined by differentiating (5) for arbitrary $B$. This gives (6), including all normal directions. No reduction of the quantum Hilbert space to a profile plane is involved.

## Monotonicity proof

There is no trivial $K$-summand in $E$, so equivariance forces $v(0)=0$. Define

$$
w(r)=v(rb_0)\cdot b_0.
$$

Since $Gb_0=b_0/2$, equation (2) gives

$$
b_0^TS_v(rb_0)b_0=\frac12w'(r).
\tag{7}
$$

Consequently $w(0)=0$, $w'(r)\geq0$, and $w(r)\geq0$ for $r\geq0$. Equations (6)–(7) yield

$$
\{k,a_v\}(rb_0,0)=-4\beta r^3w(r)\leq0,
\tag{8}
$$

which proves (3).

If the radial quadratic form in (7) is positive somewhere, continuity makes its integral positive. There are then $R,c>0$ such that $w(r)\geq c$ for all $r\geq R$, and

$$
\{k,a_v\}(rb_0,0)\leq-4\beta c r^3.
\tag{9}
$$

If $b_0^TS_v(rb_0)b_0\geq\sigma>0$ eventually, then $w(r)\geq2\sigma r+O(1)$ and the upper bound strengthens to $-8\beta\sigma r^4+O(r^3)$.

If instead the scalar term is required to be nonnegative for all $r>0$, equation (8) forces $w\equiv0$. Equation (7) then vanishes. For a positive semidefinite matrix, a vector with zero quadratic form lies in its kernel; hence $S_v(rb_0)b_0=0$. At the same points the Poisson symbol also vanishes for every purely radial momentum $\xi=\tau b_0$. This proves (4).

A bounded $v$ only makes $w$ a bounded nondecreasing function. Either it vanishes identically and loses the radial control, or it is eventually bounded below by a positive constant and still obeys (9). Saturating an outward multiplier does not reverse the scalar sign.

## Linear comparison

For the natural linear choice $v(y)=Gy$, one has $S_v=G^2>0$. On a pure perpendicular profile, homogeneity gives

$$
(Gb)\cdot\nabla\mathcal V_4(b)=2\mathcal V_4(b).
$$

Thus this multiplier has negative scalar commutator on the positive one-polarization ray, but positive scalar commutator on the accepted negative commuting two-polarization direction. Its scalar sign already changes inside the perpendicular sector.

On the pure spin-three block, the [new invariant formula](active-spin-three-quartic.md) instead gives

$$
(Gc)\cdot\nabla\mathcal V_4(c)=-4\mu\mathcal V_4(c)\leq0.
$$

The obstruction in (3) shows why smoothing or bounding the linear multiplier cannot correct the positive perpendicular ray while preserving a globally nonnegative kinetic tensor. It applies to a much larger class than linear vector fields.

## Quantum scope

On compactly supported smooth sections, the actual matrix operator is

$$
\mathcal K_4=\frac12D^TGD+\mathcal V_4(y)+\mathcal F(y),
\qquad \mathcal F(y)=\mathcal F_1(s)+\mathcal F_r(b).
$$

For the scalar multiplier above, the exact differential commutator is

$$
i[\mathcal K_4,A_v]
=\sum_{ij}D_i(S_v)_{ij}D_j
-v\cdot\nabla\mathcal V_4
-v\cdot\nabla\mathcal F
-\frac14\Delta_G\operatorname{div}v,
\qquad \Delta_G=\sum_{ij}G_{ij}\partial_i\partial_j.
\tag{10}
$$

The last scalar term contains third derivatives of $v$. It appears when the nonnegative kinetic form is written in divergence form; the Weyl symbol of the commutator with the scalar Hamiltonian is exactly the Poisson symbol used above. Arbitrary smoothness alone does not control this ordering term, so (3) cannot be promoted to an unconditional quantum commutator or residual theorem.

There is a direct controlled-growth statement. Suppose the radial control is nonzero somewhere, so that $w(r)\geq c>0$ eventually, and assume along the ray that

$$
\|v(rb_0)\|+
|\Delta_G\operatorname{div}v(rb_0)|
=o\bigl(r^3w(r)\bigr).
\tag{11}
$$

Because $\mathcal F$ is linear on a finite-dimensional Clifford fiber, $\|v\cdot\nabla\mathcal F\|\leq C\|v\|$. Under (11), the order-zero matrix part of (10) is therefore strictly negative for all sufficiently large $r$. This covers vector fields with the usual order-one derivative bounds $\|\partial^\alpha v(y)\|=O(\langle y\rangle^{1-|\alpha|})$, $|\alpha|\leq3$, and bounded vector fields with bounded third derivatives. The retained fermion term cannot repair the ray sign under these explicit bounds.

This conclusion excludes a global pointwise escape certificate of the stated first-order type. It leaves open an energy-localized commutator, a phase-space multiplier with more general momentum dependence, and direct constructions of compact equivariant approximate eigenvectors. The full normal modes, equivariant fiber, and inherited minimal domain remain part of those questions.
