# Recurrent torus instability

Date: 2026-10-16. Batch: 050. Status: an analytic hyperbolic pair in each of five physical transverse copies of the exact zero-charge recurrent torus; pending independent review. The unit [ENTRY](../ENTRY.md) was reread fully. The [torus and charge-reduced Hill equation](zero-charge-recurrent-torus.md#charge-reduced-hill-equation) and the existing [coefficient interval bounds](perpendicular-positive-channel.md#actual-periodic-return) are accepted inputs. No previous coefficient certificate or Floquet integration is rerun.

## Result

The even unused-spatial block of the complete scalar variational equation has a simple positive real reciprocal Floquet pair after imposing the linearized physical moment constraint. Each of the five unused spatial copies supplies this pair. In particular, the recurrent torus is transversely hyperbolic in at least five physical directions despite its elliptic radial linearization.

The positive exponent has the form $\eta\sigma$, where $\sigma=|B|$ and $\eta>0$. The proof gives a uniform positive lower bound over a closed rational coefficient box containing the actual constants, without assigning it a numerical value. It does not certify the other multiplier pairs in the preceding diagnostic, and it constructs no quantum approximate eigenvector or mass estimate.

The mechanism is a self-adjoint Fourier estimate followed by a real symplectic determinant sign. It does not assume that either coordinate of the coupled Hill equation is an invariant scalar mode.

## Twisted Hill operator

Use the notation of the [exact torus](zero-charge-recurrent-torus.md):

$$
k=\frac{12\mu^2}{25},\qquad
\beta=\frac{\kappa-4/7}{4},\qquad
\nu=\sqrt{1+\beta/k}-1,\qquad
\tau=\frac{3\kappa}{2}+\frac27.
$$

Write $\theta=\omega t$, $a=\omega^2/\sigma^2=2k\nu(1+\nu)$, and rename the second reduced coordinate $\ell$. The exact charge-reduced equation is

$$
a\frac{d^2}{d\theta^2}\binom g\ell
=D(\theta)\binom g\ell,
\qquad
D(\theta)=
\begin{pmatrix}
\delta&\gamma\sin\theta\\
\gamma\sin\theta&C-d\sin^2\theta
\end{pmatrix},
\tag{1}
$$

where

$$
\begin{aligned}
C&=2\beta+\frac4{21}+2k\nu,\\
\delta&=\frac4{21}-4k\nu^2-\frac{\tau\nu}{6},\\
r:=\gamma^2&=\frac{\tau^2\nu(1-\nu/4)}9,\qquad
d=\frac{2\tau}{3}(1-\nu/4).
\end{aligned}
\tag{2}
$$

Here $\gamma>0$. Set $R=\operatorname{diag}(-1,1)$. Then

$$
D(\theta+\pi)=R D(\theta)R.
$$

On $[0,\pi]$ consider the self-adjoint operator

$$
\mathscr L=-a\partial_\theta^2+D(\theta),
\qquad
u(\pi)=Ru(0),\quad u'(\pi)=Ru'(0).
\tag{3}
$$

Thus $g$ is antiperiodic and $\ell$ is periodic. The domain is the corresponding $H^2$ domain; the quadratic form has the analogous $H^1$ value condition. This is a regular operator on a compact interval, unrelated to a choice of extension at spatial infinity for the full normal operator.

Let $\Phi(\pi)$ be the fundamental matrix of (1), using state $(u,a u')$, and put

$$
N=\operatorname{diag}(R,R)\Phi(\pi).
\tag{4}
$$

This is the real symplectic monodromy with the physical frame identification after a half turn. The full $2\pi$ monodromy of (1) is $N^2$.

## Rational coefficient box

The accepted bounds

$$
\frac4{3\beta}\in(34.35,34.45),\qquad
\frac{2k}{\beta}\in(5.16,5.18)
$$

imply

$$
\beta\in(.0387,.0389),\qquad
k\in(.0998,.1008),\qquad
\nu\in(.177,.179).
$$

Using $\tau=6\beta+8/7$ in (2) then gives the following broad box:

$$
\boxed{\quad
\begin{aligned}
.0415&<a<.0426,& .136&<\delta<.138,\\
.035&<r<.037,& .303&<C<.305,& .875&<d<.878.
\end{aligned}
\quad}
\tag{5}
$$

Every finite decimal in this note denotes an exact rational number. The subsequent inequalities hold on the closure of (5). These substitutions use existing coefficient enclosures; there is no new integration of the defining constants.

## Exact Fourier Schur complement

The first diagonal block of (3),

$$
A=-a\partial_\theta^2+\delta
$$

on antiperiodic functions, is strictly positive. Completing its form square gives

$$
\langle u,\mathscr Lu\rangle
=\left\|A^{1/2}\left(g+A^{-1}\gamma\sin\theta\,\ell\right)\right\|^2
+\langle\ell,S\ell\rangle,
$$

$$
S=-a\partial_\theta^2+C-d\sin^2\theta
-r\sin\theta\,A^{-1}\sin\theta.
\tag{6}
$$

Consequently $\mathscr L$ and $S$ have the same negative index and the same kernel dimension. This is an exact form identity.

Put

$$
H_j=\delta+aj^2,\qquad v=C-\frac d2.
$$

The periodic sine and cosine spaces are invariant under $S$. In their orthonormal Fourier bases, the entries for $n\ge1$ are the same Jacobi entries

$$
\begin{aligned}
A_n&=4an^2+v-\frac r4
\left(H_{2n-1}^{-1}+H_{2n+1}^{-1}\right),\\
B_n&=\frac d4+\frac r{4H_{2n+1}}.
\end{aligned}
\tag{7}
$$

Here the sine basis is $\sqrt{2/\pi}\sin(2n\theta)$, $n\ge1$, and the nonconstant cosine basis is $\sqrt{2/\pi}\cos(2n\theta)$. The cosine sector also has the normalized constant vector, with

$$
A_0=v-\frac r{2H_1},\qquad
B_0=\frac1{\sqrt2}\left(\frac d2+\frac r{2H_1}\right).
\tag{8}
$$

For example, multiplication by $\sin\theta$ sends $\cos(2n\theta)$ into the difference of the two adjacent odd sine modes. This explains both the two inverse denominators in $A_n$ and the positive correction to $B_n$. Equations (7)–(8) retain the complete nonlocal Schur term.

Direct rational substitution from (5) gives

$$
\begin{gathered}
-.241<A_0<-.229,\qquad -.041<A_1<-.027,\\
A_2>.501,\qquad B_1<.238,\qquad B_2<.228,
\qquad B_0^2>.142.
\end{gathered}
\tag{9}
$$

No numerical ODE information enters these inequalities.

## Fourier tail and negative index

In either parity sector let $T_3$ denote the restriction to Fourier indices $n\ge3$. Such a function has frequencies at least six, while multiplication by $\sin\theta$ produces antiperiodic frequencies at least five. Therefore (6) gives

$$
T_3\ge m_3 I,\qquad
m_3=36a+C-d-\frac r{H_5}>.887.
\tag{10}
$$

This bound controls the whole infinite tail. Since the Jacobi matrix couples index two to this tail only through $B_2$, its index-two Schur pivot is greater than

$$
.501-\frac{.228^2}{.887}>.442.
\tag{11}
$$

It follows that the common tail $T_2$ on indices $n\ge2$ is strictly positive and

$$
\langle e_2,T_2^{-1}e_2\rangle<\frac1{.442}.
\tag{12}
$$

In the sine sector, eliminating $T_2$ leaves

$$
A_1-B_1^2\langle e_2,T_2^{-1}e_2\rangle<0.
$$

Thus that sector has exactly one negative eigenvalue and no kernel.

In the cosine sector first eliminate $A_0<0$. This contributes exactly one negative direction and changes the index-one diagonal to $A_1-B_0^2/A_0$. After eliminating the same positive tail $T_2$, its final pivot obeys

$$
A_1-\frac{B_0^2}{A_0}
-B_1^2\langle e_2,T_2^{-1}e_2\rangle
>-.041+\frac{.142}{.241}-\frac{.238^2}{.442}
>.420>0.
\tag{13}
$$

The remaining cosine block is therefore positive. This sector also has exactly one negative eigenvalue and no kernel. All eliminations are bounded congruences of the relevant closed forms; the positive tail bound justifies them without a finite Fourier truncation.

Combining the two sectors with (6) proves

$$
\boxed{\qquad
\operatorname{ind}_-\mathscr L=2,
\qquad \ker\mathscr L=0.
\qquad}
\tag{14}
$$

## Determinant sign and real multiplier

For completeness, the sign step can be proved directly. Introduce the spectral family

$$
a u''=(D-\lambda I)u,
\qquad N_\lambda=\operatorname{diag}(R,R)\Phi_\lambda(\pi).
$$

Then $\det(N_\lambda-I)=0$ precisely at an eigenvalue of (3). Use

$$
J=\begin{pmatrix}0&-I\\ I&0\end{pmatrix}
$$

for states $(u,a u')$. At a crossing $\lambda_0$, if $v,w\in\ker(N_{\lambda_0}-I)$ and $u_v,u_w$ are the corresponding solutions, the Lagrange identity gives

$$
v^{\mathsf T}J N'_{\lambda_0}w
=\int_0^\pi u_v(\theta)^{\mathsf T}u_w(\theta)\,d\theta.
\tag{15}
$$

The right side is positive definite on the crossing space. Since $N$ is symplectic, the rows $v^{\mathsf T}J$ span the left kernel of $N-I$. Thus the derivative from its kernel to its cokernel is nonsingular. The determinant has a zero of exactly the eigenvalue multiplicity and changes sign by $(-1)$ to that multiplicity.

For sufficiently negative $\lambda$, the operator is positive. Its potential can then be deformed to a positive constant scalar matrix through positive operators without crossing zero. In that constant case the antiperiodic coordinate contributes a pair $-e^{\pm s\pi}$ to $N$, and the periodic coordinate contributes $e^{\pm s\pi}$. Hence $\det(N-I)<0$. Crossing the negative eigenvalues of $\mathscr L$ gives

$$
\operatorname{sgn}\det(N-I)
=-(-1)^{\operatorname{ind}_-\mathscr L}=-1.
\tag{16}
$$

A real symplectic matrix has reciprocal and conjugate multiplier symmetries. A unit-circle conjugate pair, a negative real reciprocal pair, and a complex quadruplet each contribute a positive factor to $\det(N-I)$. A positive real reciprocal pair off the unit circle contributes a negative factor. Equation (16) therefore forces

$$
\rho>1,\qquad \rho^{-1}<1
\tag{17}
$$

as multipliers of $N$. In this four-dimensional system there is exactly one such pair, and it is algebraically simple. Two positive real reciprocal pairs, or a repeated such pair, would give a positive determinant. The full $2\pi$ monodromy has the pair $\rho^2,\rho^{-2}$.

The inequalities (9)–(13) remain strict on the compact closure of (5). The unique expanding positive root consequently varies smoothly there and stays uniformly above one. In physical time its exponent is

$$
\eta\sigma,
\qquad
\eta=\frac{\sqrt a}{\pi}\log\rho>0,
\qquad \inf_{\text{box }(5)}\eta>0.
\tag{18}
$$

The compactness statement supplies a positive constant, not the numerical rates recorded in the earlier diagnostic.

## Lift to the physical transverse block

The reduced equation came from a genuine unused spatial column of the full 45-mode scalar dynamics. Recall its moving frame

$$
\widehat b=E\cos\theta+F\sin\theta,\qquad
\widehat t=-E\sin\theta+F\cos\theta,\qquad
n=\sqrt{1-\alpha^2}E_{2c}-\alpha E_0,
$$

and write $Z=f\widehat b+g\widehat t+\ell n$. The zero spatial moment condition is $\dot f=2\omega g$. The positive multiplier in (17) means that over $T=\pi/\omega$ the reduced components satisfy

$$
(g,\dot g)(T)=-\rho(g,\dot g)(0),\qquad
(\ell,\dot\ell)(T)=\rho(\ell,\dot\ell)(0).
$$

Choose

$$
f(0)=-\frac{2\omega}{1+\rho}\int_0^Tg(t)\,dt,
\qquad \dot f=2\omega g.
\tag{19}
$$

Then $f(T)=-\rho f(0)$, so the actual column $Z$, its velocity, and its momentum have physical multiplier $\rho$. The same construction applies to $\rho^{-1}$. This explicitly lifts the reduced pair rather than treating the quotient equation as an independent model.

The color moment has zero first variation in an unused spatial copy by spatial orthogonality. Equation (19) enforces the remaining spatial moment condition. Equivalently, the conserved Wronskian with the antiperiodic spatial-orbit solution $B(t)$ must vanish for any multiplier different from $-1$. The neutral orbit direction itself has multiplier $-1$, so the pair (17) survives the physical linearized symmetry reduction.

There are five identical unused spatial copies, giving at least five such physical hyperbolic pairs. At the scalar level their common coefficient is independent of the active-spin-one phase, so the proof also applies when the full recurrent motion is quasiperiodic. The other transverse blocks remain present and unclassified by this argument.

## Quantum limit

This proves a dynamical hypothesis needed for a transverse uncertainty or propagation estimate near the recurrent torus. It does not supply that quantum estimate. A full argument must still retain all 45 derivatives, the inherited equivariant fiber and finite identifications, the Clifford transport, and the actual minimal domain. In particular a classical invariant subsystem is not a quantum reducing subspace, and an expanding classical solution is not by itself a lower bound for the residual of a normalized quantum state.

The result certified here is the real physical Floquet pair and its uniform positive rate. The remaining multiplier catalog and any global approximate-spectrum conclusion require separate work.
