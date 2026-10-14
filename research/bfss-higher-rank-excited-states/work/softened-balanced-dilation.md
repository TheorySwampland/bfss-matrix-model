# Softened balanced dilation

Date: 2026-10-14. Batch: 035. Status: a new global real deformation field and its exact normal derivative at the commuting locus, with a sectorial leading oscillator model. The actual globally distorted BFSS Hamiltonian is not constructed. The deduction awaits independent review. The [entry](../ENTRY.md) was read in full.

The batch-036 [uniform geometry](uniform-balanced-geometry.md) replaces this specific unbounded-derivative field by an equivariant $C^{1,1}$ family, holomorphic in its parameter, with uniformly bounded Jacobian and a softened balanced normal differential. An exact gauge identity also controls the full quartic potential and yields a common closed bosonic form. The full supersymmetric domain and cluster cancellation remain separate.

## Result

There is a simple smooth deformation that avoids both the [fixed-weight collision obstruction](balanced-dilation-collision.md) and the [frozen-child obstruction](frozen-child-distortion.md) at the level of its real geometry. It expands every commuting separation, including internal child separations, but changes its fast normal rate continuously from ordinary expansion near a collision to balanced contraction at large pair separation.

Let $V=V_4$ be the actual bosonic BFSS potential on the Euclidean ambient space of traceless Hermitian nine-tuples. Put $L_X=D^2V(X)$, a real symmetric Hessian, and fix an absolute length scale $\mu>0$. Define

\[
S_X=\mu^4(\mu^4I+L_X^2)^{-1},
\qquad
\boxed{Z(X)=\frac12(I+S_X)X.}
\tag{1}
\]

This field is globally real analytic, gauge and Spin(9) equivariant, and complete. Its real flow $\Phi_s$ consists of global equivariant diffeomorphisms. At a commuting tuple $c$,

\[
\Phi_s(c)=e^s c.
\tag{2}
\]

On the transverse physical root plane with separation $d=|c_a-c_b|$, its normal differential is multiplication by

\[
\boxed{
g_s(d)=e^s
\left(\frac{\mu^4+d^4}{\mu^4+e^{4s}d^4}\right)^{3/8}.
}
\tag{3}
\]

For fixed $s$, this tends to $e^{-s/2}$ as $d\to\infty$, with relative error $O_s(\mu^4d^{-4})$. At $d=0$ it equals $e^s$. Unlike the fixed prescription, it is smooth at a collision. Unlike a frozen child, it continues to expand a large internal commuting separation however small its ratio to the outer separation may be.

The softened normal map also gives a uniformly sectorial leading root-oscillator form for $|\theta|<\pi/6$, after an additive constant of order $\mu$ at fixed rank. This model result preserves the fast supersymmetric cancellation to the precision needed for a common nonnegative form domain. It does not include the nonlinear coordinate metric, gauge derivative, or collision chart interaction of the actual transformed operator.

There is a concrete reason not to infer those missing bounds: $DZ$ is unbounded on an explicit actual two-coordinate BFSS subspace. Thus (1) does not automatically supply the uniformly controlled differential geometry usually required in a global distortion argument.

## Complete real flow

The Hessian is a polynomial matrix of degree two. Its real eigenvalues make $\mu^4I+L_X^2$ positive definite everywhere. Hence its inverse and (1) are real analytic. Invariance of $V$ under the orthogonal gauge and spatial actions makes $L_X$ equivariant, and therefore makes $Z$ equivariant as well.

Since $0<S_X\le I$,

\[
|Z(X)|\le|X|,
\qquad
\frac12|X|^2\le\langle X,Z(X)\rangle\le|X|^2.
\tag{4}
\]

Local smooth existence together with the linear growth bound gives a complete flow in both time directions. Uniqueness supplies its inverse $\Phi_{-s}$. Along a nonzero trajectory, $d\log|\Phi_s(X)|/ds$ lies between $1/2$ and $1$. In particular, the maps are proper and neither escape to infinity nor reach the origin at finite real time. Their exact Jacobian half-density therefore defines a real unitary coordinate pullback on the ambient $L^2$ space, preserving the physical gauge-singlet space and the rotation action.

This is a real-flow statement. Real analyticity of a field at every point does not by itself give a uniform complex-time strip at all spatial infinity, or a common operator domain for its complexified Hamiltonian.

## Commuting derivative

Euler's identity for the homogeneous quartic potential gives

\[
L_XX=3\nabla V(X).
\tag{5}
\]

Thus another exact expression for the same field is

\[
Z(X)=X-\frac32 L_X(\mu^4I+L_X^2)^{-1}\nabla V(X).
\tag{6}
\]

At a commuting tuple, $\nabla V(c)=0$ and $L_cc=0$. Equations (1) and (6) imply $Z(c)=c$, giving (2). Differentiating (6) at such a tuple removes all derivatives of the prefactor because the gradient vanishes:

\[
DZ(c)=I-\frac32L_c^2(\mu^4I+L_c^2)^{-1}.
\tag{7}
\]

The commuting tangent directions and gauge-orbit directions are in the kernel of $L_c$ and have rate one. To identify the physical normal rate, expand the actual potential to second order about diagonal centers. On each real root color plane the quadratic potential is

\[
\frac12\bigl(|c_a-c_b|^2|Y_{ab}|^2
-|(c_a-c_b)\cdot Y_{ab}|^2\bigr).
\tag{8}
\]

The component parallel to the separation is gauge tangent. On its orthogonal spatial complement the Hessian eigenvalue is $d^2$. Consequently (7) has normal rate

\[
\beta(d)=1-\frac32\frac{d^4}{\mu^4+d^4}
=-\frac12+\frac32\frac{\mu^4}{\mu^4+d^4}.
\tag{9}
\]

This makes the necessary collision transition explicit: $\beta(d)\to1$ as $d\downarrow0$. There is no discontinuous assignment of a former normal direction when it becomes a commuting tangent at the collision.

Along the commuting flow $e^sc$, the Hessian is $e^{2s}L_c$, and its eigenspaces remain fixed. Solving the scalar variational equation with coefficient $\beta(e^sd)$ gives (3). For example,

\[
\frac{d}{ds}\log g_s(d)
=1-\frac32\frac{e^{4s}d^4}{\mu^4+e^{4s}d^4}.
\tag{10}
\]

The formula concerns the full differential of the ambient flow on these eigenvectors; no choice of a singular singleton frame is needed to obtain it. It is valid at all commuting strata, where zero root gaps simply give the zero-Hessian rate one.

## Complex normal oscillator

For $s=i\theta$ with $|\theta|<\pi/4$, the denominator in (3) never vanishes for real $d\ge0$, and choose the fractional power continuously from $s=0$. Put

\[
b_\theta(d)=e^{i\theta}g_{i\theta}(d)^2
=e^{3i\theta}
\left(\frac{\mu^4+d^4}{\mu^4+e^{4i\theta}d^4}\right)^{3/4}.
\tag{11}
\]

In a fixed physical normal root fiber write its oscillator as

\[
H_f(d)=T_f+V_f(d)+F_f(d)\ge0,
\qquad V_f(d)=\frac12d^2|Y|^2,
\qquad \|F_f(d)\|\le C_fd.
\tag{12}
\]

The root has sixteen real transverse oscillator coordinates, with bosonic ground energy $8d$ and a neutral fermionic ground energy $-8d$. Apply the differential (3) to the quadratic kinetic energy and (2) to its center coefficient. The resulting normal expression is

\[
H_{f,\theta}(d)
=g_{i\theta}^{-2}T_f+e^{2i\theta}g_{i\theta}^2V_f+e^{i\theta}F_f
=e^{i\theta}\bigl(b_\theta^{-1}T_f+b_\theta V_f+F_f\bigr).
\tag{13}
\]

The product of the two bosonic coefficients inside the parentheses is one. Its Gaussian ground exponent is $b_\theta(d)d|Y|^2/2$, with its analytically normalized prefactor. The bosonic ground energy therefore remains $8d$ inside those parentheses and cancels the same fermionic ground energy exactly. For $|\theta|<\pi/6$ this Gaussian is square integrable uniformly in its normalized complex width.

Indeed, write $b_\theta=\rho e^{i\varphi}$. For $0\le\theta<\pi/4$, the denominator argument in (11) lies between zero and $4\theta$, so

\[
0\le\varphi\le3\theta,
\qquad
1\le\rho\le(\cos2\theta)^{-3/4}.
\tag{14}
\]

The negative-angle assertions follow by conjugation. Thus $\operatorname{Re}b_\theta>0$ when $|\theta|<\pi/6$. For $d\to\infty$,

\[
b_\theta(d)=1+O_\theta(\mu^4d^{-4}).
\tag{15}
\]

In particular, uniformly over all root separations,

\[
d\bigl(|b_\theta-1|+|b_\theta^{-1}-1|\bigr)
\le C_\theta\mu.
\tag{16}
\]

This follows by setting $r=d/\mu$: the left-hand side divided by $\mu$ is a continuous bounded function of $r\ge0$, vanishes at $r=0$, and is $O(r^{-3})$ at infinity. No uniform lower root gap is used.

## Sectorial leading form

For a single root let $m(d)=\rho^{-1}\cos\varphi$ and

\[
m_0=\cos(3\theta)(\cos2\theta)^{3/4}>0.
\tag{17}
\]

Equations (13) and (14) give, as diagonal forms,

\[
\begin{aligned}
\operatorname{Re}\bigl(e^{-i\theta}q_{f,\theta}[u]\bigr)
&=\rho^{-1}\cos\varphi\,t_f[u]
+\rho\cos\varphi\,v_f[u]+f_f[u]\\
&\ge m(d)q_f[u]+(1-m(d))f_f[u]\\
&\ge m_0q_f[u]-C_\theta\mu\|u\|^2.
\end{aligned}
\tag{18}
\]

For the last line, use $q_f\ge0$, $f_f\ge-C_fd\|u\|^2$, and the bounded function $d(1-m(d))$, which follows from (15). Similarly, subtracting the original $H_f$ inside the parentheses of (13), using (16), and using $t_f+v_f=q_f-f_f$ gives

\[
|q_{f,\theta}[u]|
\le C_\theta q_f[u]+C_\theta\mu\|u\|^2.
\tag{19}
\]

Polarization supplies the corresponding bounded sesquilinear form estimate. These bounds handle the cancelling fermion energy as well as arbitrary oscillator occupation; they are not estimates only on the vacuum.

For finitely many root fibers add the freely scaled slow kinetic energy,

\[
H_{\mathrm{lead},\theta}
=e^{-2i\theta}T_c+\sum_{a<b}H_{f,\theta}(d_{ab}).
\tag{20}
\]

On its natural common form domain $D(T_c^{1/2})\cap D((\sum H_f)^{1/2})$, rotation by $e^{-i\theta}$ gives

\[
\operatorname{Re}\bigl(e^{-i\theta}q_{\mathrm{lead},\theta}[u]\bigr)
\ge c_\theta q_{\mathrm{lead},0}[u]
-C_{N,\theta}\mu\|u\|^2.
\tag{21}
\]

Here $c_\theta>0$ for $|\theta|<\pi/6$, since the slow coefficient contributes $\cos3\theta$. The corresponding absolute form bound follows from (19). After a fixed additive shift these estimates give a closed sectorial form with equivalent form norm. The coefficients extend holomorphically near the indicated parameters with locally uniform form bounds. The construction therefore supplies the leading oscillator form family on a common domain.

One can interpret (20) in any fixed regular angular trivialization, or as the abstract product root-oscillator model. Uniform constants as $d\downarrow0$ do not assert that the singleton normal bundle itself extends through a physical collision. Nor does (20) include derivatives of the nonlinear coordinate map, gauge-slice terms, or the actual cubic and quartic fast remainder. Those issues are separate from the exact geometric statement (1)–(10).

## Unbounded derivative in the actual model

The field has bounded radial growth but need not have a uniformly bounded Jacobian. This is visible inside BFSS, not merely in an unrelated quartic potential. Embed a normalized SU(2) color block and set $X_1=xt_1$, $X_2=yt_2$, with every other component zero and $[t_1,t_2]=i\sqrt2t_3$. This two-coordinate subspace is invariant under the potential gradient, and its orthogonal tangent block is invariant under the symmetric Hessian. On it

\[
V=x^2y^2,
\qquad
L=\begin{pmatrix}2y^2&4xy\\4xy&2x^2\end{pmatrix}.
\tag{22}
\]

Hence (1) restricted to this subspace can be computed with that $2\times2$ matrix. At fixed nonzero $y$,

\[
\lim_{x\to\infty}\frac{Z_x(x,y)}x
=\frac12\left(1+\frac{\mu^4}{\mu^4+36y^4}\right),
\tag{23}
\]

\[
\lim_{x\to\infty}\frac{\partial_y Z_x(x,y)}x
=-\frac{72\mu^4y^3}{(\mu^4+36y^4)^2}\ne0.
\tag{24}
\]

The example also embeds in every higher rank. Thus bounded derivative, uniformly controlled coordinate metric, or global sectoriality of the exact distorted kinetic expression cannot be inferred from (4). This does not prove that the full complex deformation is impossible; it identifies an additional estimate or alteration needed away from the thin low-energy valley.

New symbolic calculations with `uv run --with sympy` verified (10), (23), and (24) directly from the displayed matrices and logarithmic flow. No prior certificate was rerun. The flow, form bounds, and limitations above are analytic deductions, not conclusions from that finite check.

## Remaining step

The new field solves a concrete geometric problem: it is smooth through collisions, expands nested commuting separations without a relative-scale freeze, and becomes balanced to order $d^{-4}$ at every large root gap. Its softened leading oscillator has a common sectorial form domain and exact complex Gaussian cancellation.

The remaining step is an actual distortion theorem for BFSS, including uniform complex-time existence where needed, the full transformed metric, the mixed gauge derivative, physical collision charts, and the actual remainder on a closed domain. The explicit unbounded Jacobian prevents treating these obligations as routine. Even such a theorem would only expose possible real eigenvalues of the distorted operator; it would not settle their existence or absence.
