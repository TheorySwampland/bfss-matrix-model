# Core continuation mass obstruction

Date: 2026-10-14. Batch: 041. Status: an explicit positive spectral model has arbitrarily small one-core coupling mass, an exact scalar conservative crossing, regular absolutely continuous background on a fixed real interval, and meromorphic outgoing continuation through a fixed complex neighborhood, but no zero of the continued scalar Feshbach function anywhere in that neighborhood. Its background pole carrier cancels exactly. Thus these inputs alone do not imply a nearby resonance or the contour bound needed to produce one. This is an analytic counterexample, not a statement that the actual BFSS continuation has no resonances. The deduction awaits independent review.

The unit [ENTRY.md](../ENTRY.md) was read in full. The comparison targets are the actual mass and crossing in [core scalar conservative crossing](core-scalar-conservative-crossing.md) and the positive self-energy representation in [core Fano reduction](core-fano-reduction.md). The construction below is self-contained.

## Positive model

Fix $\lambda>0$ and $0<L<\lambda$. Set $a=\lambda-L$ and $b=\lambda+L$. For $\epsilon>0$, let

$$
\rho_\epsilon(t)
=Z_\epsilon^{-1}\exp\!\left[-\frac{(t-\lambda)^2}{2\epsilon^2}\right]
\mathbf1_{[a,b]}(t),
\qquad
Z_\epsilon=\int_a^b\exp\!\left[-\frac{(t-\lambda)^2}{2\epsilon^2}\right]dt.
\tag{1}
$$

Use the self-adjoint multiplication operator $H\psi(t)=t\psi(t)$ on $L^2(\rho_\epsilon(t)dt)$, and the normalized core vector $u(t)=1$. By symmetry its core Rayleigh value is exactly $\lambda$. In the orthogonal splitting $\mathbb Cu\oplus u^\perp$,

$$
H=
\begin{pmatrix}
\lambda&v^*\\
v&A
\end{pmatrix},
\qquad
aI\preceq A\preceq bI,
\qquad
\|v\|^2=\int_a^b(t-\lambda)^2\rho_\epsilon(t)dt.
\tag{2}
$$

Let $d\mu_\epsilon(t)=\langle v,d\mathbf1_t(A)v\rangle$ and $d\Omega_\epsilon=d\mu_\epsilon/(t+1)$. The exact scalar functions are

$$
\begin{aligned}
\Sigma_\epsilon(z)
&=v^*(A-z)^{-1}v
=\int\frac{t+1}{t-z}\,d\Omega_\epsilon(t),\\
F_\epsilon(z)&=\lambda-z-\Sigma_\epsilon(z),\\
g_\epsilon(z)
&=\langle u,(H-z)^{-1}u\rangle
=\int_a^b\frac{\rho_\epsilon(t)}{t-z}\,dt
=F_\epsilon(z)^{-1}.
\end{aligned}
\tag{3}
$$

The measure $\Omega_\epsilon$ is positive and supported in $[a,b]\subset(0,\infty)$. Its mass satisfies

$$
\begin{aligned}
m_\epsilon:=\Omega_\epsilon([0,\infty))
&\le\frac{\operatorname{Var}(\rho_\epsilon)}{1+a}
=O(\epsilon^2),\\
m_\epsilon
&=\Sigma_\epsilon(-1)
=\lambda+1-
\left[\int_a^b\frac{\rho_\epsilon(t)}{t+1}\,dt\right]^{-1}\\
&=\frac{\epsilon^2}{\lambda+1}+O(\epsilon^4).
\end{aligned}
\tag{4}
$$

The last expansion follows by Taylor expansion of $(t+1)^{-1}$ around $\lambda$, using symmetry and the Gaussian moments; truncation at the fixed endpoints changes these moments by exponentially small terms. Also, for every $s\ge0$,

$$
0\le\Sigma_\epsilon(-s)
=\lambda+s-g_\epsilon(-s)^{-1}
\le\lambda-a<\lambda,
\tag{5}
$$

because $g_\epsilon(-s)\le(a+s)^{-1}$. Thus the full positivity and negative-energy moment constraints are satisfied.

## Regular real crossing

For $e\in(a,b)$,

$$
g_\epsilon(e+i0)
=\operatorname{PV}\!\int_a^b\frac{\rho_\epsilon(t)}{t-e}\,dt
+i\pi\rho_\epsilon(e).
\tag{6}
$$

Its imaginary part is strictly positive. Therefore the scalar background boundary is regular throughout $(a,b)$, with positive density

$$
\frac{d\mu_\epsilon}{de}(e)
=\frac{\rho_\epsilon(e)}{|g_\epsilon(e+i0)|^2},
\qquad
\frac{d\Omega_\epsilon}{de}(e)
=\frac{\rho_\epsilon(e)}{(e+1)|g_\epsilon(e+i0)|^2}.
\tag{7}
$$

There are no real atomic poles in this interval. At its endpoints $g_\epsilon$ has a logarithmic divergence and $1/g_\epsilon$ tends to zero, which gives no endpoint atom either. Outside $[a,b]$, $g_\epsilon$ has a fixed nonzero sign and the background has no spectrum.

The vector $v$ is cyclic for $A$: the span of $u,v,Av,A^2v,\ldots$ contains every $H$-polynomial of $u$, by the block formula (2), and polynomials are dense in $L^2(\rho_\epsilon(t)dt)$ on the compact interval. Hence the scalar measure $\mu_\epsilon$ characterizes the entire constrained background $A$. Formula (7) and the endpoint analysis therefore exclude hidden singular spectrum in uncoupled background directions.

At the core Rayleigh value, symmetry makes the principal value in (6) zero. Hence

$$
\boxed{
F_\epsilon(\lambda+i0)
=-\frac{i}{\pi\rho_\epsilon(\lambda)},
\qquad
\operatorname{Re}F_\epsilon(\lambda+i0)=0,
\qquad
\gamma_\epsilon(\lambda)
=\frac{Z_\epsilon}{\pi}
\sim\sqrt{\frac2\pi}\,\epsilon.
}
\tag{8}
$$

This is an exact conservative crossing with positive radiation value of order $\sqrt{m_\epsilon}$. It is not a real eigenvalue.

## Outgoing continuation

Fix any $r<L$ and let $D_r=\{z:|z-\lambda|<r\}$. In this section $\rho_\epsilon(z)=Z_\epsilon^{-1}\exp[-(z-\lambda)^2/(2\epsilon^2)]$ denotes the entire extension of the density inside its support. The upper physical function $g_\epsilon$ has a holomorphic continuation to the whole fixed disk $D_r$. One direct formula is

$$
g_\epsilon^{\mathrm{out}}(z)
=\rho_\epsilon(z)
\bigl[\operatorname{Log}(b-z)-\operatorname{Log}(a-z)\bigr]
+\int_a^b\frac{\rho_\epsilon(t)-\rho_\epsilon(z)}{t-z}\,dt.
\tag{9}
$$

The integrand has a removable singularity. Both logarithms have holomorphic branches on $D_r$, chosen by continuation from the upper physical half-plane. Thus (9) is holomorphic there. In the lower half of the disk this continuation is

$$
g_\epsilon^{\mathrm{out}}(z)
=g_\epsilon^{\mathrm{phys}}(z)+2\pi i\rho_\epsilon(z).
\tag{10}
$$

The lower physical resolvent and the outgoing continuation are different sheets. Continuing (3) gives

$$
\boxed{
F_\epsilon^{\mathrm{out}}(z)
=\frac1{g_\epsilon^{\mathrm{out}}(z)},
\qquad
\Sigma_\epsilon^{\mathrm{out}}(z)
=\lambda-z-\frac1{g_\epsilon^{\mathrm{out}}(z)}.
}
\tag{11}
$$

Both functions are meromorphic on $D_r$. Since $g_\epsilon^{\mathrm{out}}$ is holomorphic and finite at every point of this disk, $F_\epsilon^{\mathrm{out}}$ has **no zero anywhere in $D_r$**. Its possible poles are the zeros of $g_\epsilon^{\mathrm{out}}$, which are poles of the continued background self-energy.

Keeping these background poles does not create a missing resonance. The exact identity is

$$
g_\epsilon^{\mathrm{out}}(z)F_\epsilon^{\mathrm{out}}(z)\equiv1.
\tag{12}
$$

More explicitly, on a smaller disk whose boundary avoids zeros of $g_\epsilon^{\mathrm{out}}$, factor $g_\epsilon^{\mathrm{out}}=p_\epsilon q_\epsilon$, where $p_\epsilon$ carries all its finitely many zeros and $q_\epsilon$ is holomorphic and nonvanishing. Clearing the scalar background poles gives $p_\epsilon F_\epsilon^{\mathrm{out}}=1/q_\epsilon$, again nonvanishing. The obstruction therefore persists when the background carrier is retained correctly.

## Failure of a mass contour bound

There is an exact comparison at every lower vertical point $z=\lambda-iy$ with $0<y<r$. Define

$$
Q_\epsilon(y)
=\int_a^b\frac{y\rho_\epsilon(t)}{(t-\lambda)^2+y^2}\,dt,
\qquad
B_\epsilon(y)
=2\pi\rho_\epsilon(\lambda)e^{y^2/(2\epsilon^2)}-Q_\epsilon(y).
\tag{13}
$$

Symmetry and (10) give $g_\epsilon^{\mathrm{out}}(\lambda-iy)=iB_\epsilon(y)$. Since $\rho_\epsilon(t)\le\rho_\epsilon(\lambda)$,

$$
0<Q_\epsilon(y)\le\pi\rho_\epsilon(\lambda),
\qquad B_\epsilon(y)>0.
\tag{14}
$$

Consequently

$$
\boxed{
F_\epsilon^{\mathrm{out}}(\lambda-iy)
=-\frac{i}{B_\epsilon(y)},
\qquad
\Sigma_\epsilon^{\mathrm{out}}(\lambda-iy)
=i\left(y+\frac1{B_\epsilon(y)}\right),
\qquad
|\Sigma_\epsilon^{\mathrm{out}}(\lambda-iy)|>y.
}
\tag{15}
$$

Thus the strict Rouché comparison $|\Sigma_\epsilon^{\mathrm{out}}|<|\lambda-z|$ fails at the bottom of every centered circle contained in $D_r$, including circles of radius $C\sqrt{m_\epsilon}$ for any fixed $C>0$ and sufficiently small $\epsilon$. This failure is not caused by a pole at the chosen comparison point: (14) excludes one there.

For a fixed $y>0$, the continuation term grows exponentially, and

$$
F_\epsilon^{\mathrm{out}}(\lambda-iy)
\sim-\frac{iZ_\epsilon}{2\pi}e^{-y^2/(2\epsilon^2)},
\qquad
\Sigma_\epsilon^{\mathrm{out}}(\lambda-iy)\longrightarrow iy,
\tag{16}
$$

although $m_\epsilon\to0$. Bounds obtained from the positive measure on the physical sheet therefore do not control the same quantity after outgoing continuation.

## Consequence for the actual task

Taking $\epsilon=h^{4/3}$ reproduces the actual mass scale $m_\epsilon=O(h^{8/3})$ and a conservative crossing with radiation value $O(h^{4/3})$, but this model still has no second-sheet scalar zero in a fixed neighborhood. It follows that small positive form-coupling mass, real-axis LAP coverage, a conservative crossing, and qualitative meromorphic continuation cannot by themselves force a resonance at distance $O(\sqrt m)$, or in any fixed smaller neighborhood. Pure-point models with nearby real eigenvalues do not establish such a resonance implication either: their roots belong to the physical spectral problem and do not test the outgoing sheet used here.

An actual BFSS conclusion must therefore use additional quantitative information about its deformed source, continued background, or pole carrier. The counterexample identifies a failed implication; it does not decide whether the actual BFSS deformation supplies that information.
