# Spectator free-c normal dichotomy

Date: 2026-10-20. Batch: 064. Status: a Gaussian asymptotic splitting of the complete scalar variational equation and a strict dichotomy in its rotation-reduced hyperbolic sector; these new deductions await independent review. The unit [ENTRY](../ENTRY.md) was read fully. Accepted inputs are the [complete quartic kinetic term](weighted-quartic-core-operator.md), [tetrahedral Hessian](active-spin-three-quartic.md), [exact free-c family and shear–spin-three tensor](spectator-tetrahedral-feedback.md), and the [separate scalar parities and vanishing shear–spin-one coefficient](spectator-hyperbolic-nonlinear-extension.md#exact-fixed-factor). No earlier certificate is rerun.

## Result

Consider the exact scalar trajectory

$$
c_0(t)=vt\,e,\qquad a_0=b_0=0,\qquad s_0(t)\in\mathcal D,
\qquad H_s=\frac{v^2}{2\mu}>0,
\tag{1}
$$

where \(e\) is the trace-unit tetrahedral cubic and \(\mathcal D\) is its diagonal Cartan shear plane. The shear solves

$$
\ddot s_0=-\kappa |s_0|^2s_0,\qquad
H_s=\frac12|\dot s_0|^2+\frac\kappa4|s_0|^4.
$$

A periodic diagonal shear, including the Cartan circle, is allowed. The theorem only needs the resulting bounded shear and its bounded derivatives. The full scalar trajectory has \(H=J=0\).

Put

$$
\lambda_c=|v|\sqrt{\frac{24\mu}{5}},\qquad
\lambda_s=|v|\sqrt{12\mu},\qquad
\omega_a=|v|\sqrt{\frac{12\mu}{35}}.
\tag{2}
$$

The complete \(90\)-dimensional first-order variational equation, including all \(45\) normal momenta, has six stable and six unstable **Gaussian** branches. More precisely, for each

$$
\lambda\in\{-\lambda_s,-\lambda_c,\lambda_c,\lambda_s\}
$$

there is an invariant real three-dimensional bundle \(E_\lambda(t)\), for all sufficiently large \(t>0\). In the scaled phase norm

$$
\|(\delta q,\delta p)\|_t
=\left(|\delta q|^2+\left|G\delta p/t\right|^2\right)^{1/2},
\qquad
G=\operatorname{diag}\left(I_s,-\mu I_c,-\frac{3\mu}{2}I_a,\frac12I_b\right),
\tag{3}
$$

each nonzero solution in this bundle satisfies

$$
\log\|(\delta q(t),\delta p(t))\|_t
=\frac{\lambda t^2}{2}+O(t).
\tag{4}
$$

The remaining invariant bundle has dimension \(78\) and has zero exponential rate on the scale \(t^2\). This latter statement permits slower growth; it does not assert boundedness of that bundle.

All six stable and six unstable fast directions survive the linearized zero-charge constraint and quotient by physical rotations. Specifically, the sum of the three nontrivial half-turn character sectors, reduced at \(\delta J=0\) by their three infinitesimal rotation directions, is a \(12\)-dimensional variational system with a strict exponential dichotomy in

$$
\tau=\frac{t^2}{2}.
\tag{5}
$$

Its stable and unstable dimensions are both six. For any \(0<\epsilon<\lambda_c\), its forward stable and backward unstable evolution have bounds

$$
\max\left\{
\|\Phi(\tau,\sigma)|_{E^-_\sigma}\|,
\|\Phi(\sigma,\tau)|_{E^+_\tau}\|
\right\}
\le C_\epsilon e^{-(\lambda_c-\epsilon)(\tau-\sigma)},
\qquad \tau\ge \sigma\ge \tau_\epsilon.
\tag{6}
$$

The same sectors satisfy \(\delta H=0\) identically. Thus the instability is present in physical linearized zero-energy, zero-charge perturbations, beyond the exact lower-dimensional escape family. This is a variational conclusion, without a nonlinear normal-return theorem or quantum spectral conclusion.

Time reversal gives the identical statement at the other escape end, \(t\to-\infty\), with forward and backward stability interchanged.

## Full coefficient

Write \(q=(s,c,a,b)\). The scalar Hamiltonian has kinetic energy \(\frac12p^{\mathsf T}Gp\), so

$$
\delta\dot q=G\delta p,\qquad
\delta\ddot q=-G\,D^2V_4(q_0(t))\,\delta q.
\tag{7}
$$

Quartic homogeneity, \(c_0=vt\,e\), and boundedness of \(s_0\) give the exact form

$$
\delta\ddot q
=\bigl[t^2A_2+tA_1(t)+A_0(t)\bigr]\delta q,
\qquad
\sup_t\bigl(\|A_1(t)\|+\|A_0(t)\|\bigr)<\infty.
\tag{8}
$$

The accepted pure-cone Hessian determines \(A_2\) completely:

| Coordinate subspace | Dimension | \(A_2\) |
| --- | ---: | ---: |
| Tetrahedral shape in \(c\) | 3 | \(\lambda_c^2I\) |
| Off-diagonal shear | 3 | \(\lambda_s^2I\) |
| Active spin one \(a\) | 3 | \(-\omega_a^2I\) |
| Radial and rotational tangent in \(c\) | 4 | \(0\) |
| Diagonal shear | 2 | \(0\) |
| All perpendicular coordinates \(b\) | 30 | \(0\) |

In particular, the kinetic signs enter before counting the inverted directions. The \(tA_1(t)\) term retains the actual \(cs\) Hessian cross-block. It is not dropped or treated as identically zero.

For \(t>0\), set

$$
w=\frac{\delta\dot q}{t}=\frac{G\delta p}{t},
\qquad X=(\delta q,w),\qquad \tau=\frac{t^2}{2}.
$$

Equation (8) becomes

$$
\frac{dX}{d\tau}
=\left[
\underbrace{\begin{pmatrix}0&I\\A_2&0\end{pmatrix}}_{\mathcal A_\infty}
+
\underbrace{\begin{pmatrix}
0&0\\
t^{-1}A_1(t)+t^{-2}A_0(t)&-t^{-2}I
\end{pmatrix}}_{\mathcal R(\tau)}
\right]X,
\qquad
\|\mathcal R(\tau)\|=O(\tau^{-1/2}).
\tag{9}
$$

The limiting characteristic polynomial is exactly

$$
\boxed{
\det(\rho I-\mathcal A_\infty)
=\rho^{72}
(\rho^2-\lambda_c^2)^3
(\rho^2-\lambda_s^2)^3
(\rho^2+\omega_a^2)^3.
}
\tag{10}
$$

The zero eigenvalue has \(36\) Jordan blocks of size two. The imaginary eigenvalues are semisimple. Thus (10) counts the complete principal system; it is not a claim that the full nonautonomous system has constant coefficients.

## Asymptotic gap argument

Here is the finite-dimensional fact used for (9). Suppose

$$
X'=(A+R(\tau))X,\qquad \|R(\tau)\|\le C(1+\tau)^{-1/2},
$$

and the spectrum of \(A\) is separated into groups with distinct real parts. An invariant splitting exists on a sufficiently late half-line, with projectors converging to those of \(A\) at rate \(O(\tau^{-1/2})\). If a group is the semisimple real eigenvalue \(\lambda\), the equation on that bundle is conjugate by a uniformly bounded change of coordinates to

$$
Y'=(\lambda I+B_\lambda(\tau))Y,\qquad
\|B_\lambda(\tau)\|\le C_\lambda(1+\tau)^{-1/2}.
\tag{11}
$$

For completeness, this follows by the invariant-graph equations between separated spectral groups. Their linear Sylvester Green kernels have bounds

$$
C(1+|r|)^m e^{-g|r|}
$$

for some spectral gap \(g>0\); the polynomial allows nontrivial Jordan blocks in a different group. Extend the perturbation boundedly to the left of the late endpoint and solve the graph equations by contraction in a small uniform ball. The quadratic graph terms are smaller than the linear term after moving the endpoint sufficiently far right. Convolution of the displayed kernel with \((1+\tau)^{-1/2}\), with an exponentially decaying endpoint term, is \(O((1+\tau)^{-1/2})\). This gives the stated graph rate. Applying the construction successively between the finitely many real-part groups yields (11).

Upper and lower Gronwall bounds in (11) give

$$
C_0^{-1}e^{\lambda(\tau-\sigma)-C_1(\sqrt\tau-\sqrt\sigma)}
\le
\frac{\|X(\tau)\|}{\|X(\sigma)\|}
\le
C_0e^{\lambda(\tau-\sigma)+C_1(\sqrt\tau-\sqrt\sigma)}
\tag{12}
$$

for solutions in that real-eigenvalue bundle. The inverse equation supplies the lower bound. This proves (4), including the momentum scaling in (3).

For the group of real part zero, every \(\epsilon>0\) gives a two-sided propagator bound \(C_\epsilon e^{\epsilon|\tau-\sigma|}\) sufficiently far right. To see this, choose a constant equivalent norm in which the logarithmic norm of each zero-eigenvalue Jordan block is smaller than \(\epsilon/3\); the imaginary semisimple block can be made skew-adjoint. The remaining perturbation is eventually smaller than \(\epsilon/3\), and the same argument applies in reverse time. Consequently every nonzero solution in the center group has \(\log\|X(t)\|=o(t^2)\).

In the present problem, \(\lambda_s>\lambda_c>0\). Applying the argument to the five real-part groups gives the \(3+3+78+3+3\) splitting. No claim of uniqueness is needed for the individual complementary bundles on a half-line.

The limiting vectors and momenta in a fast bundle obey

$$
w=\lambda\,\delta q+O(t^{-1})|\delta q|,
\qquad
\operatorname{dist}(\delta q,F_\lambda)
=O(t^{-1})|\delta q|,
\tag{13}
$$

where \(F_{\pm\lambda_c}\) is the three-dimensional cubic shape space and \(F_{\pm\lambda_s}\) is the three-dimensional off-diagonal shear space. In particular,

$$
\begin{aligned}
\delta p_c&=-\frac{\lambda t}{\mu}\,\delta c+O(|\delta q|),
&&\lambda=\pm\lambda_c,\\
\delta p_s&=\lambda t\,\delta s+O(|\delta q|),
&&\lambda=\pm\lambda_s.
\end{aligned}
\tag{14}
$$

The coordinates outside the principal configuration subspace are retained, with the \(O(t^{-1})\) relative size in (13). Thus a statement only about configuration growth has not been substituted for phase-space instability.

## Physical constraint

The reference trajectory is fixed by the three physical half-turns in the tetrahedral frame. Their group is \(D_2\). It decomposes the twelve-dimensional \(s\oplus c\) configuration space into

$$
\underbrace{\mathcal D_s\oplus\mathbb Re}_{\text{trivial character, dimension }3}
\ \oplus\
\bigoplus_{i=1}^3
\underbrace{\operatorname{span}(H_i,N_i,R_i)}_{\text{nontrivial character, dimension }3}.
\tag{15}
$$

Here \(H_i\) is a mass-unit shear with only its \(jk\) entries nonzero; \(N_i\) is the mass-unit zonal harmonic cubic proportional to

$$
x_i(5x_i^2-3|x|^2),
$$

and \(R_i\) is the mass-unit infinitesimal rotation of \(e\) about the \(i\)-th axis. With an oriented unit rotation generator \(\xi_i\), choose

$$
\xi_i e=2R_i.
$$

The shape and rotation cubics are orthogonal; the rotation cubic is proportional to \(x_i(x_j^2-x_k^2)\). The full Hessian commutes with \(D_2\), so the three nontrivial character sectors are exact invariant variational subspaces. The separate \(a\) and \(b\) parities prevent their coupling to these sectors at \(a=b=0\).

Fix one such sector and use coordinates

$$
\delta s=uH_i,\qquad
\delta c=zN_i+\rho R_i,
\qquad
\xi_i s_0(t)=\sigma(t)H_i.
$$

Both \(\sigma\) and its derivatives are bounded. The infinitesimal physical rotation gives the exact Jacobi field

$$
(\delta q,\delta\dot q)
=(\sigma,0,2vt;\dot\sigma,0,2v).
\tag{16}
$$

Its conserved linearized charge is

$$
\boxed{
\delta J_i
=\sigma\dot u-\dot\sigma u
-\frac{2vt}{\mu}\dot\rho
+\frac{2v}{\mu}\rho.
}
\tag{17}
$$

This uses the actual cubic momentum \(p_c=-\dot c/\mu\). The other two physical rotation charges vanish on this character sector. The energy variation also vanishes: the base shear position and velocity are diagonal, while the base cubic position and momentum are radial.

With \(w=\delta\dot q/t\), define quotient coordinates

$$
U=u-\frac{\sigma}{2vt}\rho,\qquad
Z=z,\qquad
W=w_u-\frac{\dot\sigma}{2vt^2}\rho,\qquad
W_Z=w_z.
\tag{18}
$$

On \(\ker\delta J_i\), the kernel of this map is exactly the rotation line (16). Indeed, the representative \(\rho=0\) is unique modulo that line and has

$$
w_\rho
=\frac{\mu\sigma}{2vt}\,W
-\frac{\mu\dot\sigma}{2vt^2}\,U.
\tag{19}
$$

Consequently (18) identifies the four-dimensional physical quotient without discarding the rotation momentum arbitrarily.

The quotient equation in \(\tau\) has the form

$$
\frac d{d\tau}
\begin{pmatrix}U\\Z\\W\\W_Z\end{pmatrix}
=
\left[
\begin{pmatrix}
0&0&1&0\\
0&0&0&1\\
\lambda_s^2&0&0&0\\
0&\lambda_c^2&0&0
\end{pmatrix}
+O(t^{-1})
\right]
\begin{pmatrix}U\\Z\\W\\W_Z\end{pmatrix}.
\tag{20}
$$

This follows directly by differentiating (18), using (9), then using the representative (19). The coordinate corrections in (18) are \(O(t^{-1})\); their \(\tau\)-derivatives are \(O(t^{-2})\). Substitution of (19) introduces no nonvanishing limiting term. The actual \(cs\) cross-block remains among the \(O(t^{-1})\) terms.

The limiting matrix in (20) is hyperbolic with four simple real eigenvalues \(\pm\lambda_s,\pm\lambda_c\). The preceding gap argument now gives a strict dichotomy and one branch of each rate in each character sector. Their direct sum proves (6).

The lifts to full constrained variations can also be written explicitly. Equation (17), expressed in the quotient variables, is

$$
\frac d{dt}\left(\frac{\rho}{t}\right)
=\frac{\mu\sigma}{2vt}\,W
-\frac{\mu\dot\sigma}{2vt^2}\,U.
\tag{21}
$$

For a stable quotient solution, integrating the right side from \(+\infty\) selects the unique lift that decays instead of retaining a physical rotation. Its rotational coordinate is \(O(t^{-1})\) relative to the fast solution. For an unstable quotient solution, any lift at one finite time has the same leading Gaussian growth; two lifts differ only by a constant multiple of (16), which grows at most linearly. Equations (18)–(21) therefore provide full \((\delta q,\delta p)\) solutions in \(\delta H=\delta J=0\), not only formal reduced eigenvectors.

## Spin-one oscillation

The \(a\) block is exactly decoupled at the reference trajectory. The accepted vanishing \(s^2a^2\) tensor and the tetrahedral \(c^2a^2\) Hessian give three identical equations

$$
\ddot a+\omega_a^2t^2a=0,\qquad
p_a=-\frac{2}{3\mu}\dot a.
\tag{22}
$$

Set \(a=t^{-1/2}u(\tau)\), with \(\tau=t^2/2\). Then

$$
u''+\left(\omega_a^2+\frac{3}{16\tau^2}\right)u=0.
\tag{23}
$$

The perturbation of the constant oscillator is integrable. Its Volterra equation from \(+\infty\), or one integration by parts in that equation, gives a complex basis

$$
\begin{aligned}
a_\pm(t)
&=t^{-1/2}e^{\pm i\omega_at^2/2}
\bigl(1+O(t^{-2})\bigr),\\
p_{a,\pm}(t)
&=\mp\frac{2i\omega_a}{3\mu}\,
t^{1/2}e^{\pm i\omega_at^2/2}
\bigl(1+O(t^{-2})\bigr).
\end{aligned}
\tag{24}
$$

Real and imaginary parts give real bases. Thus the coordinate amplitude decays as \(t^{-1/2}\), but the canonical momentum amplitude grows as \(t^{1/2}\); calling the full canonical block bounded would be incorrect.

## Scope

The principal count (10), the Gaussian branches (4), and the physical quotient dichotomy (6) retain all scalar normal kinetic terms and the cross-block induced by the occupied shear. The exact perpendicular Hessian contributed by \(c^2b^2\) vanishes on the cone, so all \(30\) perpendicular coordinates remain in the Gaussian-center count; their finer dynamics depend on the occupied shear. For the Cartan shear circle, the companion [perpendicular transport theorem](spectator-tetrahedral-perpendicular-transport.md) gives the finer decomposition into \(24\) elliptic and \(6\) parabolic coordinate pairs.

These results establish a normal variational instability of the free tetrahedral escape family on the scalar characteristic set. They do not assert that every nonlinear perturbation escapes, that a full open neighborhood returns, or that the scalar invariant family determines a quantum reducing subspace. In particular, no full-fiber approximate eigenvector, quantum residual lower bound, or self-adjoint realization at infinity is constructed here.
