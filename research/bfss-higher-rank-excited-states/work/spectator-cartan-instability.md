# Spectator Cartan instability

Date: 2026-10-20. Batch: 058. Status: an exact scalar reduction and a new computer-assisted uniform exponential dichotomy in eighteen physical transverse pairs of the commuting-shear circle; new results await independent review. The unit [ENTRY](../ENTRY.md) was read fully. Inputs are the accepted [complete transverse tensor](spectator-confined-quantum-route.md#complete-transverse-coefficient), [zero-charge classification](spectator-confined-family-classification.md), and coefficient intervals already recorded in [the perpendicular certificate](perpendicular-positive-computation.txt). No previous coefficient computation, cone validation, or dynamical diagnostic was rerun.

## Result

Every commuting Cartan shear circle with its equal-energy fixed-line spin-one oscillator has eighteen independent hyperbolic transverse pairs: the three off-diagonal perpendicular matrices in each of six spatial copies. The assertion is uniform over both scalar phases, every spin-one axis, and every positive amplitude.

For each such pair, in the shear angle \(\theta=\sqrt\kappa\,rt\), there are invariant real stable and unstable lines and a constant \(C\), uniform in the phases and the accepted coefficient ranges, such that

$$
\begin{aligned}
\|\Phi_\vartheta(\tau)v_s\|&\leq
C e^{-3\tau/256}\|v_s\|,
&&\tau\geq0,\quad v_s\in E^s(\vartheta),\\
\|\Phi_\vartheta(-\tau)v_u\|&\leq
C e^{-3\tau/256}\|v_u\|,
&&\tau\geq0,\quad v_u\in E^u(\vartheta).
\end{aligned}
\tag{1}
$$

The physical-time rate is multiplied by \(\sqrt\kappa\,r\). The proof uses a new \(2\times2\) trigonometric quadratic form \(Q\), whose coefficients are exact rational decimals, satisfying

$$
\boxed{\quad
(\partial_\theta+\nu\partial_\psi)Q+A^{\mathsf T}Q+QA
\geq\frac34I_2,\qquad
\|Q\|<32,\qquad
\det Q<0
\quad}
\tag{2}
$$

on the whole two-angle torus and throughout the accepted parameter rectangle. Finite grid observations alone are not used as proof: interval arithmetic, a global interpolation bound, and an explicit elliptic-function Fourier tail establish (2) between grid points and for the exact coefficient.

Consequently the entire Cartan-circle family fails the necessary bounded-positive-covariance condition for a transported Gaussian in the complete normal problem. This conclusion does not depend on any stability assumption for the remaining spin-three or diagonal perpendicular blocks. It is not yet a quantum residual estimate or an exclusion of broad non-Gaussian approximate states.

## Physical scalar equation

Choose the trace-orthonormal commuting matrices

$$
E_0=\frac{\operatorname{diag}(1,1,-2)}{\sqrt6},\qquad
E_{2c}=\frac{\operatorname{diag}(1,-1,0)}{\sqrt2}.
$$

For \(r>0\), a unit physical axis \(e\), and arbitrary initial phases, the exact base family is

$$
S(t)=\frac r{\sqrt2}
\bigl(E_0\cos\theta+E_{2c}\sin\theta\bigr),
\qquad
\theta=\sqrt\kappa\,rt+\theta_0,
$$

$$
a(t)=B\,\operatorname{cn}(\omega\theta+\phi\mid\tfrac12)e,
\qquad
B^2=\sqrt3\,\gamma r^2,\qquad
\gamma=\sqrt{\frac{75\kappa}{16}},
\qquad
\omega=3^{1/4}\rho,\qquad
\rho=\left(\frac{12\mu^2}{25\kappa}\right)^{1/4}.
\tag{3}
$$

Both positive factor energies equal \(3\kappa r^4/4\). The physical shear charge vanishes because the whole shear plane commutes; the spin-one charge vanishes because its motion is radial. The true momenta remain \(p_s=\dot s\), \(p_a=-2\dot a/(3\mu)\). The spin-one axis \(e\) is unrestricted relative to the Cartan eigenframe.

For each spatial copy, write \(O_{ij}=(e_{ij}+e_{ji})/\sqrt2\) for an off-diagonal perpendicular matrix, and let \(k\) be the omitted index. The accepted complete quadratic tensor gives the invariant scalar coefficient

$$
M_{b,ij}(t)=
\frac\kappa2r^2+\frac{4-3\kappa}{2}S_{kk}(t)^2
-\frac{8\mu}{25}|a(t)|^2.
\tag{4}
$$

The contraction producing (4) is exact: \(\operatorname{tr}(SO_{ij})=0\), while
\(\operatorname{tr}(S^2O_{ij}^2)=(S_{ii}^2+S_{jj}^2)/2\).
Diagonal and off-diagonal perpendicular matrices do not mix when \(S\) is diagonal. Distinct off-diagonal matrices are mutually orthogonal for the quadratic tensor as well.

Since \(S_{kk}=r\cos(\theta+\delta_k)/\sqrt3\) for fixed phases \(\delta_k\), the equation \(d^2b/dt^2=-M_bb\) becomes, after shifting the shear phase,

$$
y''+
\left[
a_0+a_1\cos2\theta
-\omega^2\operatorname{cn}^2(\omega\theta+\phi\mid\tfrac12)
\right]y=0,
\tag{5}
$$

$$
a_0=\frac14+\frac1{3\kappa},\qquad
a_1=-\frac14+\frac1{3\kappa},\qquad
\omega^2=\frac{6\mu}{5\sqrt\kappa}.
\tag{6}
$$

Primes in (5) mean \(\partial_\theta\). The coefficient is independent of \(e\). Thus a phase-uniform result for (5) applies to every one of the three \(O_{ij}\) directions, in all six spatial copies.

The base has \(b=p_b=0\). The linearized physical moment constraint vanishes on these variations, as in the accepted full transverse calculation; none of these eighteen pairs is a removed charge direction. In actual canonical variables \(p_b=2\dot b\), so \((y,y')\) differs from \((b,p_b)\) only by an invertible constant rescaling at each fixed \(r>0\).

## Exact phase model

Let

$$
\alpha=\operatorname{AGM}(1,1/\sqrt2),\qquad
\mathfrak q=e^{-\pi},\qquad
\psi=\alpha(\omega\theta+\phi),\qquad
\nu=\alpha\omega.
$$

The arithmetic-geometric mean identity gives
\(\alpha=\pi/(2K(1/2))\), where \(K\) is written with elliptic parameter \(1/2\). See [DLMF §19.8(i)](https://dlmf.nist.gov/19.8.i). The standard square Fourier series, specialized to the self-complementary modulus, is

$$
\operatorname{cn}^2(\psi/\alpha\mid\tfrac12)
=\mu+\sum_{n\geq1}c_n\cos2n\psi,
\qquad
c_n=16\alpha^2\frac{n\mathfrak q^n}{1-\mathfrak q^{2n}}>0.
\tag{7}
$$

Here \(\mu\) is the already accepted quartic-oscillator average. Formula (7) follows from [DLMF 22.11.13](https://dlmf.nist.gov/22.11.E13), with the modulus \(1/\sqrt2\) and nome \(e^{-\pi}\).

For \(X=(y,y')\), define

$$
A(\theta,\psi)=
\begin{pmatrix}0&1\\-V(\theta,\psi)&0\end{pmatrix},
\qquad
V=a_0+a_1\cos2\theta
-\omega^2\left(\mu+\sum_{n\geq1}c_n\cos2n\psi\right).
\tag{8}
$$

The base velocity is \((1,\nu)\), and each angle has period \(\pi\). No rational independence of these velocities is assumed.

The positive-series tail obeys

$$
T_N:=\sum_{n>N}c_n
\leq
\frac{16\alpha^2\mathfrak q^{N+1}
\bigl((N+1)-N\mathfrak q\bigr)}
{(1-\mathfrak q)^2(1-\mathfrak q^{2N+2})}.
\tag{9}
$$

Indeed the denominators in the tail are at least \(1-\mathfrak q^{2N+2}\), and the remaining sum of \(n\mathfrak q^n\) is elementary. If \(A_N\) truncates (8) at \(N\), then

$$
\|A-A_N\|\leq\omega^2T_N.
\tag{10}
$$

The validator uses \(N=8\).

## Rational quadratic form

The [certificate JSON](spectator-cartan-cone-certificate.json) specifies \(b_0\) and twenty-two triples \((a_{mn},b_{mn},d_{mn})\), with mode set

$$
\mathcal M=
\{(0,n):1\leq n\leq4\}
\cup\{(m,n):m=1,2,\ -4\leq n\leq4\}.
$$

Every displayed decimal is treated as an exact rational number. Set

$$
\begin{aligned}
Q_{11}&=\sum_{\mathcal M}a_{mn}\sin(2m\theta+2n\psi),\\
Q_{12}=Q_{21}&=b_0+
\sum_{\mathcal M}b_{mn}\cos(2m\theta+2n\psi),\\
Q_{22}&=\sum_{\mathcal M}d_{mn}\sin(2m\theta+2n\psi).
\end{aligned}
\tag{11}
$$

The sine/cosine pattern respects the time-reversal symmetry of (5). A finite semidefinite optimization on a \(24\times24\) phase grid found these coefficients; they were rounded to ten decimal places. The [candidate script](spectator-cartan-cone-candidate.py) and its [raw output](spectator-cartan-cone-candidate.txt) preserve that discovery computation. Its optimizer status and subsequent numerical phase sample are not premises of the proof.

The [validator](spectator-cartan-cone-validate.py) instead reads the rational JSON, the exact expressions (6)–(11), and the accepted independent interval bounds

$$
\mu\in[0.456885,0.457115],\qquad
\kappa\in[0.7265196,0.7266804].
\tag{12}
$$

It uses 100-bit Arb ball arithmetic. Ten arithmetic-geometric mean iterations enclose \(\alpha\) between the geometric and arithmetic iterates. No elliptic-function numerical integration is needed for the proof.

Put \(D=\partial_\theta+\nu\partial_\psi\) and

$$
H_8=DQ+A_8^{\mathsf T}Q+QA_8.
$$

The completed validation establishes all of the following on the entire parameter rectangle (12):

* At every vertex of a \(128\times128\) phase grid, interval \(LDL^{\mathsf T}\) factorization gives \(H_8-\tfrac9{10}I_2>0\). The two smallest interval pivot lower bounds exceed \(0.09539\) and \(0.09617\), respectively.
* Global Fourier triangle bounds give \(\|Q\|<32\), \(\|\partial_\theta^2H_8\|<171\), and \(\|\partial_\psi^2H_8\|<950\).
* Direct interval evaluation of \(Q\) over every closed phase cell gives \(\det Q<0\). The largest determinant upper bound is below \(-28.32\); this is a whole-cell enclosure, not a vertex sample.
* Formula (9) gives \(T_8<5.706\times10^{-11}\), and \(2\|Q\|\omega^2T_8<2\times10^{-9}\).

For transparency, the Fourier norm bound used for \(Q\) is the sum of the Frobenius norms of its separate sine-diagonal and cosine-off-diagonal coefficient matrices; its recorded value is below \(26.256\). The derivative bounds use the same weighted sums. For \(j=\theta,\psi\), the product rule gives

$$
\begin{aligned}
\|\partial_j^2H_8\|
\leq{}&
\|D\partial_j^2Q\|
+2\|\partial_j^2A_8\|\|Q\|\\
&+4\|\partial_jA_8\|\|\partial_jQ\|
+2\|A_8\|\|\partial_j^2Q\|.
\end{aligned}
\tag{13}
$$

Every term is an explicit finite Fourier coefficient norm bound, evaluated with interval parameters.

Let \(H_{\rm bil}\) be the bilinear interpolant of the four vertex matrices in a phase cell. The successive one-variable interpolation estimates give

$$
\|H_8-H_{\rm bil}\|
\leq
\frac{(\pi/128)^2}{8}(171+950)
<0.085.
\tag{14}
$$

The interpolant is a convex combination of matrices at least \(0.9I_2\). Equations (10) and (14) therefore imply

$$
\begin{aligned}
DQ+A^{\mathsf T}Q+QA
&\geq
\left(0.9-0.085-2\times10^{-9}\right)I_2\\
&\geq\frac34I_2.
\end{aligned}
\tag{15}
$$

The actual interval interpolation loss is below \(0.08434\), and the resulting continuous lower bound exceeds \(0.8156\). The weaker rational constant in (15) is used in the theorem.

The [raw validation output](spectator-cartan-cone-validation.txt) records every global bound, all completed grid rows, the pivot and determinant bounds, and the terminal certification. The successful executed command was `uv run --with python-flint python /tmp/spectator-cartan-cone-validate.py`. The archived source and JSON are unchanged copies, with their relative adjacency retained. The reproduction command is

```sh
uv run --with python-flint python research/bfss-higher-rank-excited-states/work/spectator-cartan-cone-validate.py
```

The candidate discovery command was `uv run --with scipy --with cvxpy python /tmp/cartan_scalar_cone_candidate.py`; its archived script preserves the successful source, including its temporary output destination. Neither archived script was rerun after copying.

## Dichotomy

Here is the direct implication from (2), including why a growing cone suffices for an actual invariant pair in this scalar system. Let \(q_X=X^{\mathsf T}QX\) along a solution. Then

$$
q_X'\geq\frac34|X|^2.
\tag{16}
$$

The positive cone is forward invariant, the negative cone is backward invariant, and \(\det Q<0\) makes each a proper nonempty projective interval. On the positive cone,

$$
q_X'\geq\frac{3}{128}q_X.
\tag{17}
$$

Thus every initially strict positive-cone solution satisfies

$$
|X(\tau)|\geq
\sqrt{\frac{q_X(0)}{32}}\,
e^{3\tau/256}.
\tag{18}
$$

Uniform strictness also holds for the boundary. The actual stiffness in (8) satisfies \(|V|<1\) throughout (12), because

$$
\frac12-\omega^2\leq V\leq\frac2{3\kappa}<1,
\qquad \omega^2<0.65.
$$

Consequently \(\|A\|\leq1\) and
\(|\Phi(t)X_0|\geq e^{-t}|X_0|\) for \(0\leq t\leq1\). If \(q_{X_0}\geq0\), integration of (16) gives

$$
q_X(1)\geq\frac34e^{-2}|X_0|^2.
\tag{19}
$$

Combining (17) and (19) produces a uniform positive-cone expansion bound with exponent \(3/256\), including boundary vectors. The negative cone has the identical expansion estimate in reverse time.

The two-dimensional flow preserves area because \(\operatorname{tr}A=0\). Hence the projective diameters of forward images of a positive cone shrink exponentially: the determinant of any two initial vectors is preserved, while both image norms grow uniformly by the preceding bound. The nested images from successively earlier times have a unique projective intersection. This defines \(E^u(\vartheta)\). Reversing time with the negative cone defines \(E^s(\vartheta)\). Estimate (19) places both limiting lines uniformly inside their respective cones, so they are uniformly separated. Their invariance and (1) follow. Compactness makes the constants uniform; the same construction works for rational and irrational \(\nu\).

The coefficients are smooth and the base is a rigid translation. The stable and unstable projectors are smooth in both phases: one may differentiate the convergent projective graph construction, using exponential contraction and the bounded derivatives of the translation. The lines themselves need not admit a chosen global orientation.

All eighteen independent scalar blocks inherit this conclusion. Their direct sum is an invariant symplectic subspace with eighteen stable and eighteen unstable real directions. Physical rotations only conjugate the equations, while permutations of a Cartan eigenframe permute the three off-diagonal directions. The combined subspace therefore persists throughout the physical Cartan-circle family without selecting a preferred eigenframe.

## Mechanism and limit

The growth is a parametric effect. In (7), the first Fourier coefficient is about \(0.497\), and the normalized spin-one coefficient phase has speed \(\nu\simeq0.6795\). If one rotates the oscillator frame at that speed, the constant resonant part is

$$
B_{\rm res}
=\frac{\Delta}{2\nu}
\begin{pmatrix}0&1\\-1&0\end{pmatrix}
+\frac d{4\nu}
\begin{pmatrix}0&1\\1&0\end{pmatrix},
\qquad
\Delta=a_0-\omega^2\mu-\nu^2,\quad d=\omega^2c_1.
\tag{20}
$$

Its eigenvalues are approximately \(\pm0.112\), explaining the scale of the previously recorded \(0.115\)-level finite-time rates. This rotating-frame observation is an interpretation; the discarded oscillatory terms are controlled by (15), not by an averaging assertion.

A positive transported covariance, uniformly bounded above and below over the compact base, would define a conserved norm equivalent to the Euclidean norm on every physical variational subspace. Equation (1) rules this out. The remaining twelve diagonal perpendicular coordinates, all seven spin-three coordinates, the occupied-factor variations, and the Clifford transport remain part of the full normal problem; none has been deleted or inferred stable from an individual elliptic pair. Their inclusion cannot restore such a norm on the eighteen hyperbolic pairs.

The next quantum step would require a positive commutator or equivalent full normal-form argument around this compact family, including nonlinear coupling, finite-dimensional Clifford transport, inherited equivariance, and the minimal domain. No such residual bound is claimed here. Eccentric Cartan shear motion and the other general fixed-line polarizations also remain outside this circle-specific dichotomy theorem.
