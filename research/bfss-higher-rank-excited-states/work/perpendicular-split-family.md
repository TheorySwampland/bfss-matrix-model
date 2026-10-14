# Perpendicular split family

Date: 2026-10-14. Batch: 041. Status: an exact constrained family explaining the new flat perpendicular cone, and an explicit full-Clifford transport multiplier on it; pending independent review. The unit [ENTRY](../ENTRY.md) was read in full. The [critical-stratum classification](perpendicular-critical-stratum.md) and [Gram and Hessian calculation](perpendicular-gram-reduction.md) are companion derivations, not assumed quantum reductions.

## Result

The nonzero stationary zeros of the perpendicular quartic come from three equal offdiagonal color profiles in three perpendicular spatial directions. This cone has a concrete origin in the unreduced bosonic equations: a constrained two-coordinate ansatz splits exactly into **two independent quartic oscillators**. Equal-amplitude oscillators with different phases give exact periodic BFSS configurations, whose infinitesimal relative phase is the new perpendicular flat direction.

The fermionic coefficient along that direction is retained on the entire Clifford module. Its averaging integral can be evaluated as an explicit function of the adjoint action of the breathing fermion generator. On the relevant quadratic-fermion perturbation only frequencies $0,\pm2,\pm3,\pm5$ occur, and only $\pm2,\pm3$ survive the averaging. The resulting full matrix coefficient is given in (13); it is not replaced by an instantaneous fermionic eigenstate.

The scalar flat family alone does not give compact quantum approximate eigenvectors. The full Hessian has three genuine inverted perpendicular oscillators. The [flat-tube estimate](perpendicular-flat-tube.md) uses them to exclude arbitrary compact profiles in a fixed narrow configuration tube, with all 45 derivatives and this full matrix term retained.

## Exact constrained subsystem

Use the Cartesian principal generators and corresponding real offdiagonal matrices

$$
T_1=-i(E_{23}-E_{32}),\quad
T_2=-i(E_{31}-E_{13}),\quad
T_3=-i(E_{12}-E_{21}),
$$

$$
C_1=E_{23}+E_{32},\quad
C_2=E_{31}+E_{13},\quad
C_3=E_{12}+E_{21}.
\tag{1}
$$

The exact ansatz is

$$
X_i=xT_i,\qquad X_{i+3}=yC_i\quad(i=1,2,3),
\qquad X_7=X_8=X_9=0.
\tag{2}
$$

Its matrix identities are

$$
\sum_j[T_j,[T_j,T_i]]=2T_i,
\qquad \sum_j[C_j,[C_j,T_i]]=6T_i,
$$

$$
\sum_j[T_j,[T_j,C_i]]=6C_i,
\qquad \sum_j[C_j,[C_j,C_i]]=2C_i.
\tag{3}
$$

Consequently all ambient force components stay in (2), and the exact equations are

$$
\ddot x=-2x^3-6xy^2,\qquad
\ddot y=-6x^2y-2y^3.
\tag{4}
$$

Each individual $[X_I,\dot X_I]$ vanishes, so Gauss holds identically. The matrices are mutually trace-orthogonal across distinct spatial coordinates: $\operatorname{Tr}T_iC_j=0$, and $\operatorname{Tr}T_iT_j=\operatorname{Tr}C_iC_j=2\delta_{ij}$. Every spatial angular momentum therefore also vanishes identically. This is a constrained exact subsystem for arbitrary $x,y,\dot x,\dot y$.

The kinetic energy and potential are

$$
T=3(\dot x^2+\dot y^2),\qquad
V=3x^4+18x^2y^2+3y^4.
\tag{5}
$$

Put $u=x+y$ and $v=x-y$. Then

$$
T=\frac32(\dot u^2+\dot v^2),\qquad
V=\frac32(u^4+v^4),\qquad
\ddot u=-2u^3,\quad\ddot v=-2v^3.
\tag{6}
$$

Thus the splitting is exact, including kinetic normalization. The complete new matrix calculation is preserved in [perpendicular-split-orbit.py](perpendicular-split-orbit.py), with its executed output in [perpendicular-split-orbit.json](perpendicular-split-orbit.json). Its exact assertions verify the ambient force and polynomial splitting, rather than only a restriction of the potential.

## Relative phase and flat cone

Let $q''=-2q^3$, $q(0)=1$, $q'(0)=0$, and write $r=q'$. Equal-amplitude solutions of (6) are

$$
u(t)=q(t+\epsilon),\qquad v(t)=q(t-\epsilon).
$$

Therefore

$$
x(t)=q(t)-\epsilon^2q(t)^3+O(\epsilon^4),\qquad
y(t)=\epsilon r(t)+O(\epsilon^3).
\tag{7}
$$

The first relative-phase variation is exactly the perpendicular Jacobi profile $r(C_1,C_2,C_3)$. The second-order radial correction in (7) agrees with the constrained cell for the three equal profiles: their total squared norm is six and their summed square is $2I$.

Each oscillator keeps its own amplitude and action while $\epsilon$ varies, and both have the same period. This gives an exact periodic family at fixed energy and fixed component actions. Independent unequal amplitudes give the corresponding bounded two-frequency motions in the exact subsystem. These are classical statements.

For the trace-orthonormal profiles $H_i=C_i/\sqrt2$, the critical representative is

$$
b_*=(H_1,H_2,H_3,0,0,0),\qquad \|b_*\|^2=3.
\tag{8}
$$

The classification shows that scale and the compact color/spatial actions generate the entire nonzero pure-perpendicular stationary-zero set from (8). Its dimension is sixteen: one scale, three color-orbit dimensions, and twelve spatial-frame dimensions. Equation (7) explains the radial flat direction; it does not create a reducing subspace of $L^2$ on the complete normal space.

## Full fermion coefficient

Use the full fermion operator and transport normalization already fixed in [breathing fermion transport](breathing-orbit-fermion-transport.md):

$$
M=V_F(T_1,T_2,T_3,0,\ldots,0),\qquad
N=V_F(0,0,0,H_1,H_2,H_3,0,0,0),
$$

$$
U(t)=e^{-iM\Theta(t)},\qquad \Theta'=q,\qquad
q^2=\cos(2\Theta),\qquad r=-\sin(2\Theta).
$$

The unit-amplitude period is

$$
P=\frac{\sqrt\pi\,\Gamma(1/4)}{\Gamma(3/4)}.
$$

The actual coefficient at the representative (8) is

$$
F_*:=\mathcal F_r(b_*)=g(\operatorname{ad}_M)N,
\qquad
g(\omega)=\langle r(t)e^{i\omega\Theta(t)}\rangle.
\tag{9}
$$

No projection of the Clifford module occurs in (9). Its scalar multiplier has the closed expression

$$
\boxed{\displaystyle
g(\omega)=
-\frac{i\omega\pi\Gamma(3/2)}
{\sqrt2 P\,\Gamma((5+\omega)/4)\Gamma((5-\omega)/4)}.}
\tag{10}
$$

Reciprocal gamma functions define the expression through their zeros; in particular $g(0)=g(5)=g(-5)=0$.

To derive (10), the four orbit segments give

$$
g(\omega)=-\frac2P\int_{-\pi/4}^{\pi/4}
\frac{\sin(2\theta)e^{i\omega\theta}}{\sqrt{\cos(2\theta)}}\,d\theta
=-\frac{2i\omega}{P}\int_{-\pi/4}^{\pi/4}
\sqrt{\cos(2\theta)}e^{i\omega\theta}\,d\theta.
$$

The endpoint term vanishes. Substitution $s=2\theta$ and the beta-function cosine integral give (10). For example,

$$
g(2)=-\frac{2i}{3},\qquad
g(3)=-\frac{3\pi i}{2\sqrt2P},\qquad
g(4)=-\frac{4\mu i}{5}.
\tag{11}
$$

The frequency support relevant to $N$ can be stated on the complexification of the actual 128-dimensional real one-particle space. Under the principal color SU(2), the adjoint is $V_1\oplus V_2$. The spatial spinor is $(\mathbf2,\mathbf4)\oplus(\mathbf2,\overline{\mathbf4})$. The operator coupling a Pauli spinor to color spin $j$ has eigenvalues $j$ and $-(j+1)$, with the signs reversed in the other spatial chirality. Thus the breathing one-particle eigenvalues are $\pm1,\pm2,\pm3$.

A perpendicular color-spin-two matrix exchanges $V_1$ and $V_2$, while its perpendicular gamma matrix exchanges spatial chirality. Its only adjoint frequencies are consequently

$$
\omega\in\{0,\pm2,\pm3,\pm5\}.
\tag{12}
$$

This is a selection statement about the full quadratic-fermion operator, not a restriction of allowed states. Let $\Pi_\omega$ be the spectral projection of $\operatorname{ad}_M$ at frequency $\omega$ on that finite operator space. Equations (9)–(12) give the explicit full-module answer

$$
\boxed{\displaystyle
F_*=-\frac{2i}{3}(\Pi_2-\Pi_{-2})N
-\frac{3\pi i}{2\sqrt2P}(\Pi_3-\Pi_{-3})N.}
\tag{13}
$$

For $b=Rkb_*$ on the critical cone, $\mathcal F_r(b)=R\,U_F(k)F_*U_F(k)^{-1}$. The matrix therefore has order $R$, just as the nonzero transverse oscillator energies do. In the full equivariant function space its action is the inherited bundle endomorphism; a constant fiber eigenvector is not imposed.

## Structured numerical diagnostic

The preserved script also constructs the entire 128-dimensional one-particle generator using a trace-orthonormal eight-color basis and a sixteen-dimensional Clifford representation. It evaluates (13) by the breathing generator's spectral projections, retaining every one-particle direction. The standard complex Hermitian Clifford realization represents the complexification of the real module and preserves these generator spectra.

At the representative (8), floating-point diagonalization of the transported one-particle generator gives the following positive frequencies:

| Positive frequency | Numerical multiplicity |
| --- | ---: |
| $0.941802444747\ldots$ | 12 |
| $1.193867393481\ldots$ | 12 |
| $1.234097445492\ldots$ | 8 |

There are corresponding negative frequencies and 64 numerical zero directions. These are diagnostic numerical values, not interval-certified spectral equalities. The output preserves the full clusters, frequency-block norms, and numerical tolerances. The exact specification of the fermion matrix remains (13).

For any exact real skew one-particle generator with positive frequencies $\nu_j$, its Clifford quadratic has eigenvalues formed from sums $\frac12\sum_j\varepsilon_j\nu_j$, $\varepsilon_j=\pm1$, with the appropriate zero-mode multiplicity. This describes the complete Clifford module; subsequent physical covariance must still be imposed on sections. The numerical table is not used to infer an allowed cancellation of bosonic levels or to select a protected state.

## Quantum consequence and boundary

The exact split subsystem confirms that the flat quartic is not an algebraic accident. It does not remove the transverse derivatives. The companion Hessian calculation retains the coupling between occupied offdiagonal profiles and diagonal-color variations; its three resulting negative potential directions have positive kinetic coefficient. In contrast, the negative spin-one Hessian has negative kinetic coefficient and is a signed confining block. Treating those cases alike would miss the actual hyperbolic directions.

The [flat-tube residual estimate](perpendicular-flat-tube.md) includes the order-$R$ matrix (13) without diagonalizing it. Its bounded geometric multiplier produces only $O(d/R)$ Clifford terms on a tube of fixed absolute width $d$, while normal uncertainty in the three hyperbolic directions supplies a positive lower bound. It therefore excludes compact varying-profile real approximate eigenvectors inside such a tube, even with arbitrary momenta and radial extent.

Profiles that broaden away from the critical cone, large comparable negative-kinetic amplitudes, and uncontrolled localization commutators remain outside this conclusion. Neither the exact classical oscillator splitting nor the scalar critical classification settles the full minimal approximate-point spectrum or the BFSS point-spectrum assertion.
