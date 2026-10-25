# Angular shell heat transfer

An actual angular Dirichlet heat trace is bounded by the actual Cartesian heat trace in a conical shell of fixed normalized radial thickness. The cost is \(\exp(C_\beta N^2)\), and inverse temperature changes by at most a factor two. The shell retains the original BFSS Hamiltonian, ordinary physical trace and whole interacting potential. This removes the need to implement a gauge slice directly on a sphere when proving the remaining local heat bound.

The argument is a variational radial extension. It does not replace the shell Hamiltonian by frozen oscillators or prove its heat bound. The [entry](../ENTRY.md) was read in full, and the Markdown style skill was applied. The inputs are the exact polar decomposition and Yukawa norm in [single-supercharge tube localization](single-supercharge-tube-localization.md), together with the reflected identity in [angular square counting transfer](angular-square-counting-transfer.md). These inputs are used without a new independent review.

## Actual local operator

Write \(d=N^2-1\), \(n=9d\), and use the normalized radial coordinate

\[
z=\frac{|X|}{\sqrt{2N}}.
\]

After the standard radial half-density transform, the original massless physical Hamiltonian is

\[
H_N=-\frac1{4N^2}\partial_z^2+B_N(z),
\qquad
B_N(z)=K_N(z)+V_z+F_z.
\tag{1}
\]

The centrifugal term is included in \(K_N(z)\ge0\), the quartic potential satisfies \(V_z\ge0\), and

\[
\|F_y\|\le8N^2y.
\tag{2}
\]

Fix \(y\ge1\), and let \(\Omega\) be any gauge-invariant open subset of the unit sphere. Let \(B_N^{\Omega,D}(y)\) be the angular Dirichlet realization, defined by closure from smooth physical spinors compactly supported in \(\Omega\). It has compact resolvent. Its lowest eigenvalue need not be nonnegative.

Set \(h=1/8\), and define the actual Cartesian conical shell

\[
\mathcal A_{y,\Omega}
=\left\{X:\ y-h<\frac{|X|}{\sqrt{2N}}<y+h,\
\frac{X}{|X|}\in\Omega\right\}.
\tag{3}
\]

Let \(H_N^{\mathcal A,D}\) be the Dirichlet form restriction of the original \(H_N\) to this open set, on physical singlets. This is a nonnegative operator: it is a form restriction of the physical supercharge square. It has compact resolvent because the shell is bounded, the coordinate potentials are bounded there, and the principal kinetic part is elliptic. The polar transformation identifies its Dirichlet form with (1) on \((y-h,y+h)\times\Omega\).

No change to the coupling convention, energy zero, fermion space or gauge constraint is made.

## Uniform radial comparison

The exact homogeneities give, for \(z>0\),

\[
B_N(z)
=\left(\frac yz\right)^2K_N(y)
+\left(\frac zy\right)^4V_y
+\frac zy F_y.
\tag{4}
\]

Put

\[
\delta=\frac hy\le\frac18,\qquad
a_y=\max\{(1-\delta)^{-2},(1+\delta)^4\}.
\tag{5}
\]

Elementary one-variable bounds give

\[
1\le a_y\le1+6\delta<2.
\tag{6}
\]

For \(z\in(y-h,y+h)\), positivity of \(K_N(y),V_y\), followed by (2), implies

\[
\begin{aligned}
B_N(z)
&\preceq a_y[K_N(y)+V_y]+\frac zyF_y\\
&=a_yB_N(y)+\left(\frac zy-a_y\right)F_y\\
&\preceq a_yB_N(y)+56hN^2.
\end{aligned}
\tag{7}
\]

The last step uses \(|z/y-a_y|\le7\delta\). Equation (7) is a form comparison on the same angular Dirichlet domain. It does not assume that \(B_N(y)\) is positive or that its kinetic, quartic and Yukawa expectations separately stay bounded.

## Radial extension and min-max

On the radial interval choose the normalized Dirichlet function

\[
f_y(z)=h^{-1/2}
\cos\left(\frac{\pi(z-y)}{2h}\right).
\tag{8}
\]

It has \(\int|f_y|^2\,dz=1\) and \(\int|f_y'|^2\,dz=\pi^2/(4h^2)\). Multiplication by \(f_y\) defines an isometric embedding

\[
\mathcal J_y:\phi(\omega)\longmapsto f_y(z)\phi(\omega)
\tag{9}
\]

from the physical angular Hilbert space on \(\Omega\) into the shell Hilbert space. It sends the angular Dirichlet form domain into the shell Dirichlet form domain. One may first use smooth radial approximants to (8); the exact expression follows by convergence in \(H_0^1\).

Integrating (7) against \(|f_y|^2\) and retaining the radial kinetic cost proves

\[
\mathcal J_y^*H_N^{\mathcal A,D}\mathcal J_y
\preceq
a_yB_N^{\Omega,D}(y)
+56hN^2+\frac{\pi^2}{16N^2h^2}.
\tag{10}
\]

For \(h=1/8\) and \(N\ge2\), the last two terms are at most \(10N^2\). If \(\lambda_j\) are the ordered angular eigenvalues and \(\mu_j\) the ordered shell eigenvalues, min-max on the image of each angular low spectral subspace yields

\[
\boxed{\mu_j\le a_y\lambda_j+10N^2,\qquad j\ge1.}
\tag{11}
\]

The shell has additional radial states; the proof uses only the one radial trial state in (8). There is no assertion that the angular trace is a compression of the shell heat semigroup.

Exponentiating the numerical eigenvalue inequality, summing, and replacing \(\beta\) by \(\beta/a_y\), gives

\[
\boxed{
\operatorname{Tr}_{\Omega,\mathrm{phys}}
e^{-\beta B_N^{\Omega,D}(y)}
\le
\exp\left(\frac{10\beta N^2}{a_y}\right)
\operatorname{Tr}_{\mathcal A,\mathrm{phys}}
e^{-(\beta/a_y)H_N^{\mathcal A,D}}.
}
\tag{12}
\]

Since \(H_N^{\mathcal A,D}\ge0\) and \(1\le a_y<2\), a simpler uniform version is

\[
\boxed{
Z_{B_N^{\Omega,D}}(\beta,y)
\le e^{10\beta N^2}
Z_{H_N^{\mathcal A,D}}(\beta/2).
}
\tag{13}
\]

This direction of the comparison is essential. It follows from an upper bound on energies of trial shell states, rather than from dropping a positive radial kinetic operator.

## Single-square consequence

Let \(P_v^{\Omega,D}(y)=A_v(y)^2\) denote any fixed-spinor positive angular Dirichlet square on the same \(\Omega\). Multiplication by the angular radial Clifford unitary \(U_v\) preserves physical singlets and the Dirichlet form domain. The exact reflected identity therefore holds locally:

\[
P_v^{\Omega,D}
=\frac12\left(
B_N^{\Omega,D}
+U_vB_N^{\Omega,D}U_v
\right).
\tag{14}
\]

Trace convexity and unitary invariance imply

\[
Z_{P_v^{\Omega,D}}(\beta,y)
\le Z_{B_N^{\Omega,D}}(\beta,y).
\tag{15}
\]

Consequently

\[
\boxed{
Z_{P_v^{\Omega,D}}(\beta,y)
\le e^{10\beta N^2}
Z_{H_N^{\mathcal A,D}}(\beta/2).
}
\tag{16}
\]

The same inequality holds with the average of the sixteen angular squares, by the averaged reflected identity. All these statements concern ordinary traces. No rootwise or central-torus neutrality condition is added.

## Local heat target

For the actual orbit neighborhoods \(\Omega_j\) already constructed in the single-square tube reduction, it is now sufficient to prove

\[
\operatorname{Tr}_{\mathcal A_{y,\Omega_j},\mathrm{phys}}
e^{-\beta'H_N^{\mathcal A_{y,\Omega_j},D}}
\le e^{C_IN^2}(1+y)^{c_IN}
\tag{17}
\]

uniformly in the centers and their collision types, on the required compact positive interval of \(\beta'\). The interval must include the factor-two warming in (16) and the separate temperature factor from low-spectrum compression. If (17) were available, (16) and the existing rank-linear orbit count would establish the desired global angular heat bound.

Equation (17) remains unproved. Its advantage over a direct spherical chart calculation is concrete: the Hamiltonian is the original Cartesian one, so a fixed affine Coulomb slice may be used with its actual Euclidean kinetic decomposition and slice density. The radial coordinate is retained as one of the slow coordinates. The extra radial degree does not require a separate angular-coordinate metric calculation.

The shell still has interacting normal and internal variables, a common Gauss law, and all collision strata. The present transfer does not make its coefficients constant, provide bounded normal operator-norm coverage, or factor its heat trace. It isolates the Cartesian local heat problem while disposing of the spherical radius constraint at the allowed \(\exp(CN^2)\) cost.
