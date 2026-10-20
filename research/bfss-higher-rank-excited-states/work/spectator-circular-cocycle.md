# Spectator circular cocycle

Date: 2026-10-20. Batch: 055. Status: an exact reflection reduction and a computer-assisted invariant growing cone for the actual circular spin-three variational equation; pending independent review. The unit [ENTRY](../ENTRY.md) was reread fully. The AI forum is closed and no partner unit is used. Inputs are the complete scalar tensor and circular zero-charge family in [spectator confined quantum route](spectator-confined-quantum-route.md). Their unchanged calculations are not rerun.

## Result

The circular $sa$ family has an actual parametric instability in the three-coordinate spin-three sector odd under reflection in the third spatial axis. Its instantaneous stiffness is uniformly positive, but its complete time-dependent flow has a forward invariant growing cone at every phase. This strengthens the earlier finite-time growth diagnostic to a rigorous dynamical statement.

Let $X=(c_-,\partial_\theta c_-)\in\mathbb R^6$, where $\theta$ is the shear angle. A real symmetric trigonometric matrix $Q(\theta,\psi)$, specified by exact rational decimal coefficients, satisfies

$$
\boxed{\quad
(\partial_\theta+\rho\partial_\psi)Q
+A^{\mathsf T}Q+QA-\frac25Q\ \ge\ \frac{49}{100}I_6,
\qquad \|Q\|<32.
\quad}
\tag{1}
$$

Here $X'=A(\theta,\psi)X$ is the actual odd-sector equation, $\psi'=\rho$, and the verified parameter interval is

$$
0.60936\le\rho\le0.60956.
\tag{2}
$$

It contains the coefficient ratio of the accepted BFSS cell. The matrix $Q$ is nonsingular and has inertia $(1+,5-)$ everywhere. For every solution with $q_s=X(s)^{\mathsf T}Q(s)X(s)>0$,

$$
\boxed{\quad
|X(t)|\ge\sqrt{q_s/32}\,
\exp\!\left[\frac{1329}{6400}(t-s)\right],\qquad t\ge s,
\quad}
\tag{3}
$$

with time in (3) measured by $\theta$. The physical-time exponent is multiplied by $\omega_s=\sqrt\kappa\,r$. The positive cone is nonempty at every base phase and is forward invariant. No invariant line bundle, complete Lyapunov spectrum, or classification of the even reflection sector is claimed.

This rules out a uniformly positive bounded Gaussian covariance transported around this compact scalar torus. It does not provide a residual lower bound for the full 45-coordinate quantum operator, nor exclude broad or non-Gaussian normal profiles.

## Exact reflection reduction

Use the mass-one harmonic-cubic basis

$$
\sqrt{\frac32}\,z(x^2-y^2),\qquad
\sqrt6\,xyz,\qquad
\frac{z(2z^2-3x^2-3y^2)}{\sqrt{10}}
\tag{4}
$$

for the reflection-odd block. The convention is that the polynomial is $C_{ijk}x_ix_jx_k$, with norm $\sum C_{ijk}^2$. Each vector in (4) has norm one. Reflection preserves the full scalar Hessian on the circular family, giving a direct $3+4$ split of the seven spin-three coordinates and their momenta. These modes remain in the physical linearized moment constraint: the base has $c=p_c=0$, so its differential vanishes on them.

Set

$$
\rho^4=\frac{12\mu^2}{25\kappa},\qquad
\gamma=\sqrt{75\kappa/16}=\frac{3\mu}{2\rho^2},
\qquad h_0=\sqrt{4\rho^2-1}.
$$

The circular base has shear radius $r$, spin-one radius $\sqrt\gamma r$, and angles $\theta'=\omega_s$, $\psi'=\rho\omega_s$. After using $\theta$ as time, the radius cancels from the variational equation. Define

$$
v(\theta)=\begin{pmatrix}
\tfrac52\cos\theta\\
5\rho\sin\theta\\
\tfrac{3\sqrt5}{2}h_0\cos\theta
\end{pmatrix},
$$

$$
K_s(\theta)=v(\theta)v(\theta)^{\mathsf T}
+15\left[(1-2\rho^2)\cos^2\theta+2\rho^2\sin^2\theta\right]e_3e_3^{\mathsf T},
$$

$$
G_a(\psi)=\begin{pmatrix}
5&0&\sqrt{15}\cos2\psi\\
0&5&\sqrt{15}\sin2\psi\\
\sqrt{15}\cos2\psi&\sqrt{15}\sin2\psi&7
\end{pmatrix}.
\tag{5}
$$

Then the **complete** odd equation is

$$
c_-''+\rho^2\left[K_s(\theta)+\frac17G_a(\psi)\right]c_-=0,
\qquad \psi=\rho\theta+\psi_0,
$$

$$
A(\theta,\psi)=\begin{pmatrix}
0&I_3\\
-\rho^2(K_s+G_a/7)&0
\end{pmatrix}.
\tag{6}
$$

Both angles have coefficient period $\pi$. No rational independence of their velocities is assumed.

For the normalization check, write the shear as

$$
S=\begin{pmatrix}d+e&f&0\\f&d-e&0\\0&0&-2d\end{pmatrix}.
$$

Its odd-block potential matrix is

$$
\frac{M_{s,-}}{36\mu}=
\begin{pmatrix}
-2e^2/3&-2ef/3&-2\sqrt{15}\,de/5\\
-2ef/3&-2f^2/3&-2\sqrt{15}\,df/5\\
-2\sqrt{15}\,de/5&-2\sqrt{15}\,df/5&-6d^2/5-4(e^2+f^2)/5
\end{pmatrix},
\qquad M_{a,-}=-\frac{4|a|^2}{175}G_a.
\tag{7}
$$

On the circular family, at $r=1$,

$$
d=\frac{h_0}{4\sqrt3\rho}\cos\theta,
\quad e=\frac1{4\rho}\cos\theta,
\quad f=\frac12\sin\theta.
$$

Using the actual negative kinetic coefficient, $c_-''=(2\mu/\kappa)(M_{s,-}+M_{a,-})c_-$, equations (7) give (5)–(6). The identities $72\mu^2/\kappa=150\rho^4$ and $8\mu\gamma/(175\kappa)=\rho^2/7$ remove all other cell constants. The new [reflection calculation](spectator-circular-reflection.py), its [output and reduction](spectator-circular-reflection.txt), and the [planar spin-one calculation](spectator-circular-planar-spin-one.py) with [output](spectator-circular-planar-spin-one.txt) preserve this algebra. Their command bodies were executed successfully before preservation; the assembled files were not rerun.

Since $1/2<\rho<1/\sqrt2$, $K_s$ is positive semidefinite. The eigenvalues of $G_a$ are exactly $2,5,10$. Thus

$$
\rho^2(K_s+G_a/7)\ge\frac{2\rho^2}{7}I_3.
\tag{8}
$$

The instability proved by (1) is therefore parametric, not a frozen sign inference. In particular, the frozen hyperbolic directions found at the biaxial crossings in batch 054 belonged to the other reflection sector; the present proof establishes a distinct dynamical mechanism.

## Rational certificate

The [certificate JSON](spectator-circular-cone-certificate.json) gives thirteen real symmetric $6\times6$ matrices, indexed by the constant and the cosine/sine modes

$$
(0,1),\ (0,2),\ (1,-1),\ (1,0),\ (1,1),\ (2,0).
$$

A cosine index $(m,n)$ means $\cos(2m\theta+2n\psi)$, and similarly for sine. Every printed decimal is treated as an exact rational number. The constant shift is exactly $1/5$.

The candidate was found by a numerical semidefinite optimization imposing the shifted Lyapunov inequality on a $12\times12$ phase grid, then changed to the basis (4) and rounded to ten decimal places. The optimizer's status and a subsequent dense sample were discovery tools. Neither is used as proof. The successful validation uses only the rational JSON, the exact expression (6), and interval arithmetic.

The already accepted coefficient enclosures

$$
\mu\in[0.456885,0.457115],\qquad
\kappa\in[0.7265196,0.7266804]
$$

come from the recorded [perpendicular coefficient certificate](perpendicular-positive-computation.txt). Exact rational cross-multiplication verifies that they imply (2). The validation splits (2) into eight equal rational bands, so it does not treat a rounded central value of $\rho$ as exact.

Let

$$
H=(\partial_\theta+\rho\partial_\psi)Q
+A^{\mathsf T}Q+QA-\frac25Q.
\tag{9}
$$

The [validator](spectator-circular-cone-validate.py) forms its finite complex Fourier coefficients by exact convolution with 80-bit Arb ball arithmetic. On each parameter band it proves the following:

* At every vertex of a $128\times128$ phase grid, interval $LDL^{\mathsf T}$ factorization proves $H-\tfrac12I$ positive definite. Every interval pivot has positive lower endpoint.
* Fourier coefficient norm sums give $\|\partial_\theta^2H\|<74$ and $\|\partial_\psi^2H\|<21$ throughout the torus and that parameter band.
* The sum of Frobenius norms of the Fourier coefficients of $Q$ is less than $32$, hence $\|Q\|<32$ globally.

The first item alone is only a finite grid check. The second turns it into a continuum certificate. If $H_{\mathrm{bil}}$ denotes bilinear interpolation of the four matrix values surrounding a phase point, the one-variable interpolation remainder, applied successively in the two coordinates, gives

$$
\|H-H_{\mathrm{bil}}\|
\le\frac{(\pi/128)^2}{8}(74+21)<\frac1{100}.
\tag{10}
$$

The interpolant is a convex combination of matrices at least $\tfrac12I$. Thus (10) proves $H\ge49I/100$ everywhere. This is a matrix operator-norm estimate; it does not identify an $LDL$ pivot with an eigenvalue. The actual recorded interpolation bounds are below $0.00706$, with global lower bounds above $0.49294$.

At $(\theta,\psi)=(0,0)$, all sine modes vanish and all cosine modes equal one, so $Q(0,0)$ is an exactly rational matrix. Rational $LDL^{\mathsf T}$ arithmetic gives pivot signs

$$
-,\ +,\ -,\ -,\ -,\ -,
\tag{11}
$$

and hence inertia $(1+,5-)$. These signs are evaluated with exact fractions; floating pivot values in the output are only a readable display.

The successful executed command was `uv run --with python-flint python /tmp/validate_c_cocycle_split.py`. The preserved validator differs only in locating the same JSON beside itself instead of using its temporary absolute path, plus its `pathlib` import. That path-adjusted copy was not rerun. Its reproduction command is

```sh
uv run --with python-flint python research/bfss-higher-rank-excited-states/work/spectator-circular-cone-validate.py
```

The [retained output](spectator-circular-cone-validation.txt) records all eight successful bands, the bounds above, the exact inertia, and the final `CERTIFIED ALL 8 RHO BANDS`. No finite-time QR computation is imported into this proof.

## Growing cone

For completeness, nonsingularity of $Q$ follows from (1), compact recurrence, and (11); no separate sampled eigenvalue argument is needed. Fix a parameter $\rho$ in (2) and follow any base orbit. Let $\Phi$ be the fundamental matrix of the shifted system $Y'=(A-\tfrac15I)Y$. Then

$$
\frac d{dt}\left[\Phi(t)^{\mathsf T}Q(\theta(t),\psi(t))\Phi(t)\right]
=\Phi(t)^{\mathsf T}H(\theta(t),\psi(t))\Phi(t)>0.
\tag{12}
$$

Consequently its positive inertia index is nondecreasing. If $Q$ were singular at some base point, (12) would move every kernel direction strictly from negative to positive through that time, giving a strict increase of this index. Choose a nearby earlier time at which the matrix is nonsingular. The linear translation flow on a compact torus is recurrent, regardless of whether $\rho$ is rational. It therefore returns arbitrarily close to that earlier phase, where continuity requires the earlier inertia, contradicting the strict increase. Congruence by $\Phi$ preserves inertia, so this proves $Q$ is nonsingular on the entire torus. Connectedness and (11) then give inertia $(1+,5-)$ everywhere.

Now use the unshifted actual solution $X'=AX$ and put $q=X^{\mathsf T}QX$. Equations (1) and (9) give

$$
q'\ge\frac25q+\frac{49}{100}|X|^2.
\tag{13}
$$

At a nonzero boundary vector of the cone $q\ge0$, the right side is strictly positive. Thus the closed positive cone maps into its interior for positive time, and $q>0$ remains positive. On that cone, $q\le32|X|^2$, so

$$
q'\ge\left(\frac25+\frac{49}{3200}\right)q.
$$

Integration and $|X|^2\ge q/32$ prove (3). The rate is uniform over every base phase and the entire coefficient interval. The prefactor is the explicitly displayed positive-cone quantity $q_s$; no uniform lower bound on it is asserted for vectors approaching the cone boundary.

The odd-coordinate momentum is $p_c=-\omega_s\partial_\theta c_-/\mu$. Thus $(c_-,\partial_\theta c_-)$ and the actual canonical variables differ by a constant invertible linear transformation on each fixed circular torus. Exponential growth and cone invariance therefore concern physical variational directions, not a change of kinetic sign or a restriction $p_c=0$.

The strict cone inclusion can motivate a later invariant-bundle construction. None is needed for the stated growth result, and no uniqueness, smoothness or dimension assertion for a transported linear subbundle is used here.

## Quantum scope

Suppose a continuous uniformly positive covariance were transported by the full scalar variational flow on this compact circular torus. Its inverse would give a positive quadratic metric $B$ with uniform constants $0<mI\le B\le MI$ and

$$
\Phi_{\mathrm{full}}(t)^{\mathsf T}B(t)\Phi_{\mathrm{full}}(t)=B(0).
$$

Restricting this conserved positive norm to initial vectors in the invariant odd sector would bound their Euclidean norm for all time, contradicting (3). Therefore no such uniformly bounded positive transported covariance exists. In particular, a Gaussian beam with a uniformly controlled positive transverse covariance around the whole torus cannot be supplied by treating its frozen transverse oscillators as confined. The unitary finite-dimensional Clifford transport cannot remove this principal scalar instability.

This is still a statement about the complete scalar **linearized** flow at one compact invariant family. It does not establish a quantum residual gap in a full neighborhood, control nonlinear spectator coupling, or exclude non-Gaussian profiles whose support or width grows. The inherited complete normal operator retains all 45 derivatives, the Clifford term, covariance, and its minimal graph domain. Its real approximate-point spectrum remains undecided here; no self-adjoint extension at normal infinity or lower-dimensional quantum restriction has been introduced.
