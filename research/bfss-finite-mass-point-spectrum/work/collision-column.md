# Dilation column at a scalar-chart collision

## Result

For $SU(2)$, the vacuum column $J_0$ and its fast-dilation column $B=(3/2)QA_zJ_0$ have a sharp kinetic-form weight $\delta^{-4}$ as the projected scalar gap $\delta$ tends to zero while the transverse center difference stays nonzero. Thus a flat-measure amplitude $a(\delta,v)=\delta^\alpha f(v)$ belongs to the local physical form domain after either column precisely when $\alpha>3/2$. The borderline $\alpha=3/2$ has logarithmically divergent kinetic energy.

This is a column-domain statement, not a proof that the bounded operator $L=J_0B^*+BJ_0^*$ fails to preserve the full physical form domain at a collision. In fact, the proposed counterexample from a smooth compactly supported ambient physical section does not work: its two column coefficients vanish as $O(\delta^2)$, so its image under $L$ has finite local form energy. The slice density and the broad-Gaussian normalization both matter.

The calculation uses the exact scalar kinetic form in [channel-coercivity.md](channel-coercivity.md) and the corrected generator in [schur-dilation.md](schur-dilation.md). It concerns the collision end of a fixed $e$-chamber; no positive lower bound on $\delta$ is imposed. It does not settle unweighted form boundedness of $L$ there or its behavior at infinity.

## Coordinate

Take a trace-orthonormal Cartan generator $h=\operatorname{diag}(1,-1)/\sqrt2$. Write the pair difference as

$$
\lambda=(\delta,v),\qquad \delta>0,\qquad v\in\mathbb R^8,
\qquad r=(\delta^2+|v|^2)^{1/2}.
$$

The Cartan coordinate is $t=\lambda/\sqrt2$, rather than $\lambda$. The fast coordinate has two real-color components $z_a\in\mathbb R^8$, $a=1,2$. Up to a constant orbit-volume factor, the physical slice density is $j=\delta^2$, and the flat-measure pullback of a physical section is $u=\delta\Psi|_{\mathrm{slice}}$.

On a slow set with $0<s_0\le |v|\le s_1<\infty$, the bosonic precision and normalized Gaussian are

$$
M=rI-\frac{vv^t}{r},\qquad
g_{\delta,v}(z)=\pi^{-4}\delta r^3
\exp\!\left[-\frac12\sum_{a=1}^2z_a^tMz_a\right].
\tag{1}
$$

The normalization follows from $\det M=\delta^2r^6$ on one real-color copy. The broad direction parallel to $v$ has precision $\delta^2/r$, while the seven perpendicular directions have precision $r$.

Let $\xi(\delta,v)$ be a smooth normalized neutral fermionic vacuum on a local slow patch. Then $J_0a=g\xi a$. The bosonic dilation is $A_z=-i(z\cdot\partial_z+8)$, and $\langle g,A_zg\rangle=0$. Consequently $B a=(3/2)(A_zg)\xi a$. Both columns are residual-torus neutral; the slow Cartan Clifford module is torus trivial. Neutrality therefore does not remove the vectors used below.

## Missing momentum

The factor between $t$ and $\lambda$ is essential. Up to an orthogonal rotation of the two color components and the usual factor $-i$, the orbital part of the missing physical momentum is

$$
\mathcal D_a
=\frac1\delta\left(2z_a\cdot\partial_v-v\cdot\partial_{z_a}\right).
\tag{2}
$$

The coefficient of $z_a\cdot\partial_v$ is two. Using equal coefficients would retain the singular exponent but give incorrect physical numerical constants. The gauge-spin multiplier is of order $\delta^{-1}$ and is added to (2) in the exact kinetic square.

At a point rotate $v=s e_1$, and write $z_a=(x_a,y_a)$ with $y_a\in\mathbb R^7$. Put

$$
w_a=\frac{\delta x_a}{\sqrt r},\qquad
\eta_a=\sqrt r\,y_a,\qquad
U=\sum_aw_a^2,\qquad V=\sum_a|\eta_a|^2,\qquad Q=U+V.
$$

Under $|g|^2dz$, these sixteen coordinates are independent centered Gaussians of variance $1/2$. Define

$$
\begin{aligned}
F_a&=w_a\left(3+\frac{U-V}{2}\right)
       +\sum_bw_b\,\eta_a\cdot\eta_b,\\
H_a&=(Q-10)F_a+6w_a,\\
C&=\frac{s}{\delta^2r^{3/2}},\qquad E=\frac{s}{\sqrt r}.
\end{aligned}
$$

Direct differentiation of (1) gives

$$
\mathcal D_ag=(2CF_a+Ew_a)g,
\qquad
A_zg=i(Q-8)g,
\tag{3}
$$

and

$$
\mathcal D_a(A_zg)
=i\left[2CH_a+E(Q-10)w_a\right]g.
\tag{4}
$$

Thus the first-order column has size $\delta^{-2}$, and its kinetic square has size $\delta^{-4}$. Neither the broad coordinate $x_a=O(\delta^{-1})$ nor differentiating its width creates a worse power. In particular, the radial derivative of the broad precision is $\partial_s(\delta^2/r)=-\delta^2s/r^3$; treating it as a coefficient of order one would give a false stronger singularity.

The degree-three Hermite component of $F$ and the degree-five component of $H$ are nonzero. For example, their highest polynomial parts contain $w_aU/2$ and $Qw_aU/2$, respectively. This fact, rather than a particular Gaussian-moment constant, gives the sharp lower bound used below.

## Fermion and amplitude

The fermionic vacuum depends smoothly on $\widehat\lambda=\lambda/r$. On the stated patch, $\partial_{v_1}\xi=O(\delta)$ at $v=s e_1$, and the other $v$ derivatives are bounded. Hence the terms in (2) that differentiate $\xi$ have first-order norm at most $C\delta^{-1}$ on $g\xi$ and $(A_zg)\xi$. The gauge-spin multiplier has the same bound. They cannot cancel the leading $\delta^{-2}$ bosonic column.

There is also a stronger polynomial-degree reason that allows an arbitrary differentiable amplitude. When the missing momentum differentiates $a$, the resulting Gaussian polynomial has degree at most one for $J_0a$ and at most three for $B a$. When it differentiates the fermion, the respective maximum degrees are again one and three; the spin multiplier has degrees zero and two. The degree-three component in (3) and degree-five component in (4) therefore survive in the exact physical kinetic form. On a smaller fixed slow patch and $0<\delta<\delta_0$, this gives

$$
K[J_0a]\ge c\int\delta^{-4}|a|^2\,d\delta\,dv,
\qquad
K[B a]\ge c\int\delta^{-4}|a|^2\,d\delta\,dv.
\tag{5}
$$

The constants absorb the fixed trace-coordinate Jacobian and the factor $3/2$ in $B$.

The fermionic multiplier linear in $z$ has zero diagonal expectation on each of these columns: their bosonic factors are even. Its center part is bounded on the patch, and the potential is nonnegative. Thus (5) also detects divergence of the Hamiltonian form, not merely of an auxiliary kinetic expression.

## Weighted estimate

Let $\partial_s=\widehat v\cdot\nabla_v$ and $\nabla_{\mathrm{tan}}=(I-\widehat v\widehat v^t)\nabla_v$. Define the weighted amplitude norm

$$
\mathcal W[a]=
\int\left[
|\partial_\delta a|^2
+\delta^{-4}\bigl(|a|^2+|\partial_s a|^2\bigr)
+\delta^{-2}|\nabla_{\mathrm{tan}}a|^2
\right]d\delta\,dv.
\tag{6}
$$

For smooth amplitudes supported in the fixed $v$ patch and below $\delta_0\le1$,

$$
q[J_0a]+q[B a]\le C\mathcal W[a].
\tag{7}
$$

To see the different derivative weights, the component of $z$ parallel to $v$ has Gaussian norm $O(\delta^{-1})$, while its perpendicular component has bounded norm. Multiplication by $z/\delta$ in (2) therefore costs $\delta^{-2}\partial_s a$ or $\delta^{-1}\nabla_{\mathrm{tan}}a$. The undifferentiated column is controlled by (3)–(4). Euclidean slow derivatives cost at most $\delta^{-1}a$, and fast Euclidean derivatives have bounded moments. For $SU(2)$ there is no off-diagonal cubic potential. In its quartic potential the two broad factors share the same spatial direction, so their mutual bracket vanishes; each remaining term has at most one broad factor in the bracket. The quartic expectation is consequently $O(\delta^{-2})$, also absorbed by (6). All these estimates hold for the fixed polynomial degree of $A_zg$ as well as for $g$.

Equations (5)–(7) imply the precise power test. For nonzero smooth $f$ compactly supported in the patch and $a=\delta^\alpha f(v)$ near zero, the section is in $L^2$ when $\alpha>-1/2$, and

$$
J_0a\in D(q)\quad\Longleftrightarrow\quad
B a\in D(q)\quad\Longleftrightarrow\quad
\alpha>\frac32.
\tag{8}
$$

Here membership is local at this collision end, with a smooth upper cutoff in $\delta$. Sufficiency follows from (6) and collision cutoffs; their extra derivative cost tends to zero. Necessity follows from $\int_0^{\delta_0}\delta^{2\alpha-4}d\delta$. If the amplitude is instead written before density conjugation as $a_{\mathrm{phys}}=a/\delta$, its corresponding power must exceed $1/2$.

For a general neutral input $u$, write $a=J_0^*u$ and $b=B^*u$. Since $Lu=J_0b+B a$, (7) gives the collision-uniform sufficient estimate

$$
q[Lu]\le C\bigl(\mathcal W[a]+\mathcal W[b]\bigr).
\tag{9}
$$

This is a weighted coefficient estimate down to $\delta=0$. It does not bound the right side by the unweighted physical form norm of $u$.

## Smooth physical input

Let $\Psi$ be a smooth equivariant ambient section with compact support, and restrict attention to the above $v$ patch. Its actual flat slice section is $u=\delta\Psi|_{\mathrm{slice}}$. On the compact fast support of this input, (1) has the form $g=\delta G(\delta,v,z)$ with $G$ smooth down to $\delta=0$, and $A_zg=\delta\widetilde G$ has the same property. The fermionic vacuum is smooth there because $r\ge s_0$.

It follows directly, by integrating over that fixed compact fast support, that

$$
a=J_0^*u=\delta^2A(\delta,v),\qquad
b=B^*u=\delta^2\widetilde A(\delta,v),
\tag{10}
$$

with smooth coefficients. In particular $a,b=O(\delta^2)$, their $\delta$ derivatives are $O(\delta)$, and their $v$ derivatives are $O(\delta^2)$. Equation (6) is finite for both. Thus $Lu$ belongs to the local physical form domain despite its broad Gaussian tail. The same conclusion holds after localizing the output in the chosen $v$ patch.

No additional fermionic singlet assumption is used in (10): the input is an actual equivariant physical section, and the neutral vacuum projection respects the residual torus. If an overlap vanishes because of its spin content, the coefficient vanishes faster or identically, which only improves the estimate.

The collision derivative therefore exposes a genuine $\delta^{-4}$ weighted domain condition, but it does not by itself prove that $L$ sends some physical form-domain vector outside that domain. Such a failure would require a physical input whose projected coefficients violate the condition despite its own finite exact kinetic energy. No such input is constructed here.
