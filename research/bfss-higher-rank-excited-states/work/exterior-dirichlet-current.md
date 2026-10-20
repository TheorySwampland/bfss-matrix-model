# Exterior Dirichlet current

Date: 2026-10-20. Batch: 060. Status: a derived critical weighted resolvent bound for a spherical exterior product model, and a principal-symbol obstruction to the usual relative second-commutator estimate at an exact smooth cluster plateau. The unit [ENTRY](../ENTRY.md) was read in full. These deductions await independent review. No physical $H_4$ limiting absorption statement is inferred.

## Radial exterior theorem

Let $n\ge3$, $R>0$, and let $H_R=-\Delta_D$ on $\Omega_R=\{x\in\mathbb R^n:|x|>R\}$. Put

$$
r=|x|,\qquad d=r-R,\qquad
\phi_R=\frac{d^2}{2},\qquad
A_R=\frac12\bigl(p\cdot\nabla\phi_R+\nabla\phi_R\cdot p\bigr).
\tag{1}
$$

The vector field $d\,e_r$ vanishes at the inner boundary and has a complete flow in both time directions. In particular, this conjugate operator preserves the Dirichlet boundary condition.

There is a finite constant $C_n$, independent of the spectral parameter, such that

$$
\boxed{
\sup_{\lambda\in\mathbb R,\ \mu>0}
\left\|
d^{-1}(H_R-\lambda\mp i\mu)^{-1}d^{-1}
\right\|_{L^2\to L^2}
\le C_n.
}
\tag{2}
$$

The sandwich is first defined on compactly supported data away from the boundary and then extended boundedly. The weaker sandwich with $r^{-1}$ follows immediately. Spatial scaling makes the constant independent of $R$. Equation (2) is a uniform resolvent estimate; no operator-norm continuity of critical-weight boundary values at zero is asserted.

## Exact commutator and Hardy compensation

Set

$$
m=\frac{n-1}{2},\qquad
c=m(m-1)=\frac{(n-1)(n-3)}4,\qquad
L=-\Delta_{\mathbb S^{n-1}}+c\ge0.
\tag{3}
$$

The unitary map $Tu=r^m u$ takes the measure $dx$ to $dd\,d\omega$ and gives

$$
\widetilde H_R=-\partial_d^2+r^{-2}L,\qquad
\widetilde A_R=-i\left(d\partial_d+\frac12\right).
\tag{4}
$$

Its group is $U_t w(d,\omega)=e^{t/2}w(e^t d,\omega)$. Direct differentiation yields

$$
\begin{aligned}
S&=[H_R,iA_R],
&
\widetilde S&=2(-\partial_d^2)+2dr^{-3}L,\\
T_2&=[S,iA_R],
&
\widetilde T_2&=4(-\partial_d^2)
+2dr^{-3}\left(-1+\frac{3d}{r}\right)L.
\end{aligned}
\tag{5}
$$

Consequently

$$
\boxed{
S\ge\frac12d^{-2}>0,\qquad
-S\le T_2\le2S.
}
\tag{6}
$$

The first inequality is the Dirichlet half-line Hardy inequality
$\int_0^\infty|w'|^2\,dd\ge\frac14\int_0^\infty d^{-2}|w|^2\,dd$.
The second follows from $-1\le-1+3d/r\le2$ and $L\ge0$.

In the original coordinate the negative zeroth-order term is present:

$$
\begin{aligned}
\operatorname{Hess}\phi_R
&=e_r\otimes e_r+\frac dr(I-e_r\otimes e_r),\\
\Delta^2\phi_R
&=\frac{(n-1)(n-3)R}{r^3},\\
S[u]
&=2\int_{\Omega_R}\left(
|\partial_ru|^2+\frac dr\,r^{-2}|\nabla_\omega u|^2
\right)\,dx
-\frac{(n-1)(n-3)R}{2}
\int_{\Omega_R}r^{-3}|u|^2\,dx.
\end{aligned}
\tag{7}
$$

Thus the positive result includes the adverse biharmonic term. The elementary radial Hardy comparison already leaves the coefficient
$[(n-2)^2-(n-1)(n-3)]/4=1/4$.
The unitary calculation gives the stronger boundary-distance inequality (6). Angular coercivity still degenerates as $d/r\to0$; (6) does not give a uniform lower bound by the full Dirichlet gradient norm.

## Domain and endpoint source

Let $\mathcal G$ be the completion of $H_0^1(\Omega_R)$ in the norm $S[u]^{1/2}$. The radial dilation group preserves the operator domain and extends to a strongly continuous group on $\mathcal G$ and its dual.

Here is an explicit operator-domain check. In an $L$-eigenspace with eigenvalue $\ell\ge0$, integration by parts gives

$$
\|(-\partial_d^2+\ell r^{-2})w\|^2
=\|w''\|^2+\ell(\ell-6)\|r^{-2}w\|^2
+2\ell\int_0^\infty r^{-2}|w'|^2\,dd.
\tag{8}
$$

Since $\ell(\ell-6)\ge\ell^2/2-18$, the graph norm controls $-\partial_d^2$ and $r^{-2}L$ separately, with a fixed $R$-dependent lower-order constant. The exact identity

$$
U_{-t}\widetilde H_R U_t
=e^{2t}(-\partial_d^2)+(R+e^{-t}d)^{-2}L
\tag{9}
$$

then proves domain invariance and $C^1(A_R;D(H_R),L^2)$ regularity. The analogous formula for $S$ has locally bounded coefficient ratios and derivatives in its own form norm, proving $S\in C^1(A_R;\mathcal G,\mathcal G^*)$; its derivative is (5).

The $c_1=0$ case of [Richard, *Some Improvements in the Method of the Weakly Conjugate Operator*, Theorem 1](https://www.math.nagoya-u.ac.jp/~richard/papers/Improvements.pdf) therefore gives a uniform resolvent form bound on

$$
\mathcal E=(D(A_R,\mathcal G^*),\mathcal G^*)_{1/2,1}.
\tag{10}
$$

The critical spatial weight belongs to this source space because of an additional estimate, not merely because of the Hardy lower bound. Write $W=d^{-1}$. In the unitary coordinate,

$$
\begin{aligned}
\|Ww\|
&\le2\|w'\|\le\sqrt2\,\|w\|_{\mathcal G},\\
\|W\widetilde A_Rw\|
&=\left\|w'+\frac{w}{2d}\right\|
\le2\|w'\|\le\sqrt2\,\|w\|_{\mathcal G}.
\end{aligned}
\tag{11}
$$

Duality gives bounded maps $W:L^2\to\mathcal G^*$ and $A_RW:L^2\to\mathcal G^*$. On the invariant dilation core these are the distributional generator identities; closure of the generator therefore gives

$$
W:L^2\longrightarrow D(A_R,\mathcal G^*)
\longrightarrow\mathcal E.
\tag{12}
$$

Applying the uniform form bound and polarizing proves (2).

## Complete product spectator

Let $K\ge0$ be any self-adjoint operator on an independent child Hilbert space. The spectral theorem applied to $K$ and the estimate uniform in every real $\lambda$ give

$$
\sup_{\lambda\in\mathbb R,\ \mu>0}
\left\|
(d^{-1}\otimes1)
(H_R\otimes1+1\otimes K-\lambda\mp i\mu)^{-1}
(d^{-1}\otimes1)
\right\|\le C_n.
\tag{13}
$$

The same conclusion holds with $r^{-1}$. The entire child spectrum is retained, including zero modes and thresholds. This is a complete spherical exterior product model; matching it to a physical retained row remains a separate problem.

## General convex boundary

For a smooth positive convex homogeneous degree-one $q$, the natural boundary-preserving choice on $\{q>R\}$ is

$$
\phi_{q,R}=\frac12(q-R)^2,\qquad
X=(q-R)\nabla q.
\tag{14}
$$

Its flow is complete and preserves the boundary, since
$X(q-R)=(q-R)|\nabla q|^2$ and $|\nabla q|$ is bounded on the fixed angular profile. Its Hessian is positive:

$$
\operatorname{Hess}\phi_{q,R}
=dq\otimes dq+(q-R)\operatorname{Hess}q\ge0.
\tag{15}
$$

The old degree-two current does not by itself settle its positivity. Indeed, writing $v=\nabla q$, $h=\operatorname{Hess}q$, and $k=\Delta q$ gives the exact formula

$$
\Delta^2\phi_{q,R}
=2|h|^2+4v\cdot\nabla k+k^2+(q-R)\Delta^2q.
\tag{16}
$$

In particular the radial cancellation in (4) has not been established for the fixed angular profile. Equivalently, the ground-state remainder is
$\mathcal R_w[\phi_{q,R}]
=\mathcal R_w[q^2/2]-R\mathcal R_w[q]$,
whose second term is not controlled near $q=R$ by the stated Mellin positivity.

There is also an independent, concrete obstruction to the standard relative second-commutator hypothesis at a smooth exact plateau.

## Flat-collar obstruction

Suppose a collar has the radial form

$$
q(y,x)=r f(t),\qquad
r=|y|,\quad t=|x|/r,\quad \dim x\ge2,
\tag{17}
$$

where $f$ is smooth and convex, $f>0$, $f'=0$ for $t\le\eta$, and $f'>0$ immediately above $\eta>0$. This is the form of the exact smooth flat start in the [logarithmic cluster construction](logarithmic-cluster-flattening.md#flat-start), after passing from its degree-five potential to its gauge.

Take any smooth increasing scalar composition $\phi=F(q)$ with $F'(q_0)>0$ at a fixed exterior value $q_0>R$, and put $X=\nabla\phi$, $M=\operatorname{Hess}\phi$. Along a unit vector tangent to the $x$-sphere, the Hessian eigenvalue is

$$
\lambda_M=\frac{F'(q)f'(t)}{rt}.
\tag{18}
$$

The angular ratio evolves as

$$
Xt=\frac{F'(q)}r\left[(1+t^2)f'(t)-tf(t)\right].
\tag{19}
$$

Along the hypersurface $q=q_0$, this tends to a strictly negative finite number as $t\downarrow\eta$. Smooth flat onset forces $f''/f'$ to be unbounded above along a sequence approaching $\eta$: an upper bound for this logarithmic derivative would contradict $f'(\eta)=0<f'(t)$. Hence

$$
X\log\lambda_M
=Xt\,\frac{f''}{f'}+O(1)\longrightarrow-\infty
\quad\hbox{along a sequence}.
\tag{20}
$$

For the free operator $-\Delta$ and $A=(p\cdot X+X\cdot p)/2$, the first commutator has principal matrix $2M$, while its commutator with $iA$ has principal matrix
$2(2M^2-X\cdot\nabla M)$.
In the same angular direction their ratio is therefore

$$
\frac{\sigma_2([[H,iA],iA])}{\sigma_2([H,iA])}
=2\lambda_M-X\log\lambda_M\longrightarrow+\infty.
\tag{21}
$$

Localize near each regular point in this sequence and let the frequency in that angular direction tend to infinity. The principal terms dominate every zeroth-order current term. Thus no finite constant can give

$$
[[H,iA],iA]\le C[H,iA]
\tag{22}
$$

as a quadratic-form inequality on all compact tests in the collar. This remains true if positivity of the first commutator has already been proved by a singular common weight.

The obstruction applies to $F(q)=q^2/2$, to $F(q)=(q-R)^2/2$ at $q_0>R$, and to each finite-$N$ composition in the [bounded pair current](bounded-pair-cluster-current.md) wherever such a radial collar survives unchanged. Its scope is the unmodified gradient plateau current on this complete free or model slot. It does not refute the positive first-current or source estimates, or rule out a physical limiting absorption principle. In particular, adding positive complete-child currents can provide derivative control absent from $M$ in (18), changing the comparison form and invalidating this obstruction's premise. For the stated generator alone, the standard relative $C^1(A;\mathcal G,\mathcal G^*)$ condition cannot follow from the existing estimates. A different conjugate flow, an enlarged current, or a weaker regularity method would need a new argument.

In particular, a positive Mellin recombination or a scalar modification that makes $F'(R)=0$ cannot repair this relative-commutator obstruction while leaving the same angular plateau and some $F'(q_0)>0$ intact.
