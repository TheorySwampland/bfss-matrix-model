# Bosonic filling bound for point-state cancellation

The ordinary bosonic part of the canonical nine-matrix Hamiltonian has an explicit lower bound of order $N^{7/3}$. Its derivation keeps the eigenvalue kinetic energy of one matrix after eliminating transverse oscillators, then uses the antisymmetric eigenvalue representation of an auxiliary scalar single-matrix ground state. It is a finite-rank form bound on the whole ambient space; no planar limit or singlet assumption on the original BFSS state is imposed.

Combined with the established finite-moment Ward identities, the bound upgrades the necessary point-state leakage from order $N^2$ to order $N^{7/3}$ and the small same-energy compression fraction from $O(N^{-3})$ to $O(N^{-10/3})$ in a finite mass window. The ordinary bosonic energy is not the full supersymmetric energy. Large kinetic and potential energies can still cancel against the Yukawa term, so this does not decide the existence question.

This is a seventy-third-batch derivation, pending independent review. The oscillator allocation refines [the preceding point-state bound](stopped-point-mass-reduction.md). Transverse zero-point reduction is a standard method; [Han–Hartnoll–Kruthoff, page 4](https://scoap3-prod-backend.s3.cern.ch/media/files/55789/10.1103/PhysRevLett.125.041601.pdf) describes its use for a two-matrix lower bound. The finite-rank coefficient, center-of-mass correction and elementary eigenvalue count used here are derived below.

## Symmetric oscillator allocation

Use the canonical definitions

$$
K_I=-\tfrac12\Delta_{X_I},\qquad
V_{IJ}=\tfrac12\|[X_I,X_J]\|_{\rm HS}^2,\qquad
H_B=\sum_IK_I+\sum_{I<J}V_{IJ}.
\tag{1}
$$

For each of the nine spatial labels set

$$
\mathscr H_I=\tfrac12K_I+\tfrac1{16}\sum_{J\ne I}K_J
+\tfrac12\sum_{J\ne I}V_{IJ}.
\tag{2}
$$

Here $V_{JI}=V_{IJ}$. Each kinetic term has total coefficient $1/2+8/16=1$, and each unordered potential pair has total coefficient one. Thus $H_B=\sum_I\mathscr H_I$ as nonnegative forms.

For fixed $X_I$, let $\lambda_1,\ldots,\lambda_N$ be its eigenvalues and write

$$
S(X_I)=\sum_{p<q}|\lambda_p-\lambda_q|.
\tag{3}
$$

In each of the other eight matrices, the two trace-orthonormal real off-diagonal coordinates for a color pair contribute

$$
-\frac1{32}(\partial_y^2+\partial_z^2)
+\frac{(\lambda_p-\lambda_q)^2}{4}(y^2+z^2).
\tag{4}
$$

Their oscillator lower bound is $|\lambda_p-\lambda_q|/(4\sqrt2)$. Summing over the eight transverse matrices and all pairs gives

$$
\mathscr H_I\ge\tfrac12K_I+\sqrt2S(X_I).
\tag{5}
$$

The transverse diagonal coordinates are nonnegative and may be dropped. Repeated eigenvalues give zero oscillator frequency and remain allowed. The diagonalization is used only in the transverse fiber estimate, with $X_I$ held fixed; the retained $K_I$ is never conjugated by a moving frame. Fubini and form closure justify (5) without a derivative of a diagonalizing matrix.

Let

$$
e_N=\inf\sigma\left(-\tfrac12\Delta_X+S(X)\right),
\qquad X\in\operatorname{Herm}_0(N).
\tag{6}
$$

Homogeneity of S gives the exact scalar scaling
$\inf\sigma(aK+bS)=a^{1/3}b^{2/3}e_N$ for $a,b>0$. At $a=1/2$, $b=\sqrt2$, the prefactor is one. Every right side of (5) is therefore bounded below by $e_N$ on its matrix coordinate, tensored with the full other-coordinate and fermion space. Summing the nine inequalities proves

$$
\boxed{H_B\ge9e_N I.}
\tag{7}
$$

No original state is projected into nine independent singlet sectors in this step. Each scalar spectral bottom is a lower bound on an unrestricted auxiliary coordinate operator.

## Auxiliary eigenvalue ground state

The elementary traceless inequality from the preceding note gives
$S(X)\ge\sqrt{N(N-1)}\|X\|_{\rm HS}$, so the scalar operator in (6) has compact resolvent. Its real scalar Schrödinger semigroup is positivity improving on the connected Euclidean configuration space. Consequently its ground state is simple and can be chosen strictly positive. Conjugation by $SU(N)$ preserves both the operator and positivity, so that ground state is conjugation invariant.

This symmetry argument concerns only the auxiliary scalar bottom in (6). It is not an assumption about a component of the original supersymmetric eigenstate.

On the trace-zero eigenvalue hyperplane

$$
\mathfrak h_N=\{\lambda\in\mathbb R^N:\ \sum_i\lambda_i=0\},
\qquad \Delta(\lambda)=\prod_{i<j}(\lambda_i-\lambda_j),
\tag{8}
$$

the invariant scalar measure is a constant times $\Delta^2d\lambda$. Multiplication by $\Delta$ maps symmetric eigenvalue functions to antisymmetric functions. The Vandermonde is harmonic: its Laplacian is alternating and has degree two below $\deg\Delta$, whereas every nonzero alternating polynomial is divisible by $\Delta$. It is also independent of the center-of-mass coordinate. The radial Laplacian identity therefore has no zeroth-order remainder:

$$
\Delta\left[-\frac1{2\Delta^2}
\operatorname{div}_{\mathfrak h_N}(\Delta^2\nabla_{\mathfrak h_N}f)\right]
=-\tfrac12\Delta_{\mathfrak h_N}(\Delta f).
\tag{9}
$$

The transformed functions vanish at collision walls. On a Weyl chamber this is the usual Dirichlet form, and antisymmetric reflection gives the form on the full hyperplane. The identity follows first away from the walls; closure of the invariant matrix form gives the same kinetic integral and its zero trace at the walls. Equivalently, one can approximate antisymmetric Dirichlet form functions by functions supported away from those walls. Thus the auxiliary bottom is

$$
e_N=\inf_{\substack{u\in H^1(\mathfrak h_N)\ {\rm antisymmetric}\\\|u\|=1}}
\left\{\frac12\|\nabla_{\mathfrak h_N}u\|^2
+\int S(\lambda)|u(\lambda)|^2d\lambda\right\},
\tag{10}
$$

with the finite potential form condition understood. This exact eigenvalue exclusion effect is lost if S is replaced only by its radial norm lower bound.

## Removing the trace constraint for a lower comparison

For $z\in\mathfrak h_N$, convexity of the absolute value gives

$$
2S(z)=\sum_{i,j}|z_i-z_j|
\ge N\sum_i|z_i|.
\tag{11}
$$

Put $\kappa=N/2$ and consider the full-line N-fermion operator

$$
\mathscr F_{N,\kappa}=\sum_{i=1}^N
\left(-\tfrac12\partial_{\lambda_i}^2+\kappa|\lambda_i|\right)
\quad\hbox{on antisymmetric }L^2(\mathbb R^N).
\tag{12}
$$

Let its bottom be $E_F(N,\kappa)$. Write $c=N^{-1}\sum_i\lambda_i$ and $z_i=\lambda_i-c$. The kinetic energy separates into the hyperplane kinetic energy and $-\partial_c^2/(2N)$, while

$$
\kappa\sum_i|\lambda_i|
\le\kappa\sum_i|z_i|+\kappa N|c|
\le S(z)+\kappa N|c|.
\tag{13}
$$

For any normalized antisymmetric relative trial u and any normalized center function g, the product $u(z)g(c)$ is an admissible full-line antisymmetric trial. Applying (13), then taking the infimum over relative trials, gives

$$
E_F(N,N/2)\le e_N+
\frac1{2N}\|g'\|^2+\frac{N^2}{2}\langle|c|\rangle_g.
\tag{14}
$$

The constant Jacobian of $(z,c)\mapsto\lambda$ is absorbed into the product normalization. No center degree of freedom has been added to the canonical BFSS operator; (14) is an auxiliary variational comparison.

Choose $g_\sigma(c)=(\pi\sigma^2)^{-1/4}e^{-c^2/(2\sigma^2)}$. Its correction in (14) is
$1/(4N\sigma^2)+N^2\sigma/(2\sqrt\pi)$, minimized within this Gaussian family at $\sigma=\pi^{1/6}/N$. Consequently

$$
\boxed{e_N\ge E_F(N,N/2)-\frac{3N}{4\pi^{1/3}}.}
\tag{15}
$$

The subtraction is only of order N. It explicitly pays for using independent single-particle levels despite the original trace-zero constraint.

## Elementary filling estimate

Let $a_0\le a_1\le\cdots$ be the eigenvalues of
$k_\kappa=-\tfrac12\partial_x^2+\kappa|x|$ on $\mathbb R$. The exclusion principle gives
$E_F(N,\kappa)=\sum_{j=0}^{N-1}a_j$.

For $E>0$, split the line at $\pm E/\kappa$ and impose Neumann boundaries. The two exterior half-lines have potential at least E, so they contribute no eigenvalue below E. On the middle interval, dropping its nonnegative potential leaves Neumann eigenvalues $\pi^2j^2/(8(E/\kappa)^2)$, $j\ge0$. Hence the strict counting function satisfies

$$
n_\kappa(E)\le1+\frac{2\sqrt2}{\pi\kappa}E^{3/2}.
\tag{16}
$$

Apply this at $E\downarrow a_j$ from above to obtain
$a_j\ge(\pi\kappa j/(2\sqrt2))^{2/3}$. Summing and comparing the increasing function $x^{2/3}$ with its integral gives the finite-N bound

$$
\boxed{
E_F(N,\kappa)\ge\frac35
\left(\frac{\pi\kappa}{2\sqrt2}\right)^{2/3}(N-1)^{5/3}.
}
\tag{17}
$$

This uses neither asymptotic Airy zeros nor a semiclassical limit. Combining (7), (15), and (17) yields

$$
\boxed{
H_B\ge\mathfrak B_N I,
\qquad
\mathfrak B_N=
\frac{27\pi^{2/3}}{5\,2^{5/3}}
N^{2/3}(N-1)^{5/3}
-\frac{27}{4\pi^{1/3}}N.
}
\tag{18}
$$

The displayed bound need not be positive at the smallest ranks; the preceding positive bosonic bound can be used there. Its large-rank consequence is uniform and explicit:

$$
\liminf_{N\to\infty}N^{-7/3}\inf\sigma(H_B)
\ge c_B:=\frac{27\pi^{2/3}}{5\,2^{5/3}}>0.
\tag{19}
$$

Because the full fermion module is a spectator for $H_B$, (18) holds before and after physical gauge restriction, with every rotation type and parity retained.

## Actual point-state consequence

For a normalized finite-half-moment point vector at energy $E>0$, the established Ward identities give

$$
K_\psi=\ell_\psi+4E/9,\qquad
V_\psi=\ell_\psi+E/9,\qquad
Y_\psi=4E/9-2\ell_\psi.
\tag{20}
$$

Their ordinary sum is $K_\psi+V_\psi=2\ell_\psi+5E/9$. Therefore

$$
\boxed{
\ell_\psi\ge\frac{\mathfrak B_N}{2}-\frac{5E}{18},\qquad
K_\psi\ge\frac{\mathfrak B_N}{2}+\frac E6,\qquad
V_\psi\ge\frac{\mathfrak B_N}{2}-\frac E6.
}
\tag{21}
$$

The same bound holds as a matrix inequality for the leakage Gram of any finite-moment point multiplet. If $E_N=O(N^{-1})$, then

$$
\boxed{
\liminf\frac{\ell_N}{N^{7/3}}\ge\frac{c_B}{2},\qquad
\frac{\|P_{E_N}M_\alpha\psi_N\|^2}{\|M_\alpha\psi_N\|^2}
=\frac{E_N}{9V_{\psi_N}}=O(N^{-10/3}).
}
\tag{22}
$$

For $2NE_N\to\mu^2>0$, the corresponding scaled upper limit is at most $\mu^2/(9c_B)$. The ratios of the separated energy terms obey

$$
K_{\psi_N}/V_{\psi_N}=1+O(N^{-10/3}),\qquad
Y_{\psi_N}/V_{\psi_N}=-2+O(N^{-10/3}).
\tag{23}
$$

These concern actual finite-moment eigenvectors, not variational trial states. Primitive descent supplies such vectors on its terminal branches, but still does not identify their ordinary energies with those of a parent eigenvector. No lower bound on the full supersymmetric Hamiltonian follows from (18), and no ordinary-energy upper bound has been proved here. The possible cancellation in (23) remains the obstacle.

## Source and scope

The exact unit entry was reread in full. The previous batch is substantive progress; the forum is closed and there is no partner unit. A planned small-ball argument was discarded as a new result after locating the stronger existing [full-window radial estimate](low-window-radial-bound.md) and [balanced barrier](core-balanced-barrier.md). Neither is reproved here.

The present argument derives its finite-N auxiliary reduction and eigenvalue count explicitly. The single-matrix radial Jacobian and harmonic Vandermonde are the same identities already used in [the relative binary gate](binary-relative-gate.md). The primary two-matrix paper cited above supplied methodological context, not a numerical or planar spectral premise. Hynek's [optimized Fock-space paper, Theorem 2](https://arxiv.org/pdf/1512.02969) was also inspected as an alternative asymptotic route; its large-rank normal-ordering estimate is not used. No exploratory numerical value is a proof premise, and the original positive point-spectrum accumulation question remains open.
