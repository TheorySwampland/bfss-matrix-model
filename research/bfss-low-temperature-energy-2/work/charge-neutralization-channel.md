# Charge neutralization and five-direction positivity

A general gauge-covariant channel cannot remove the slow charge at zero energy cost merely because the slow Hilbert space consists of adjoint coordinates and an adjoint Clifford module. An explicit linear Clifford potential violates the corresponding charged-to-singlet heat-trace comparison, even on the full \(SU(2)\) BFSS-sized Hilbert space. There is nevertheless a constructive BFSS-specific intermediate result: retaining at most five actual Yukawa directions gives a nonnegative twisted heat trace and hence the exact scalar charged-sector comparison. This result keeps the bosonic kinetic operator and does not freeze the distinguished matrices. The one-direction factorization provides a transparent starting point.

The full nine-direction BFSS charged trace remains uncontrolled. The result below identifies which extra Clifford structure succeeds for up to five directions and which property cannot be inferred from covariance alone.

## Trace convention

Let a compact group \(G\) act unitarily on a Hilbert space, and let \(H\) commute with that action. Write

\[
\mathcal H=\bigoplus_\lambda V_\lambda\otimes\mathcal M_\lambda,
\qquad H=\bigoplus_\lambda 1\otimes H_\lambda,
\qquad d_\lambda=\dim V_\lambda.
\]

The full isotypic heat trace and the multiplicity-space trace are

\[
Z_\lambda=\operatorname{Tr}_{V_\lambda\otimes\mathcal M_\lambda}e^{-\beta H}
=d_\lambda z_\lambda,
\qquad z_\lambda=\operatorname{Tr}_{\mathcal M_\lambda}e^{-\beta H_\lambda}.
\tag{1}
\]

Here \(Z_0=z_0\) is the singlet trace. If the twisted trace

\[
F_\beta(g)=\operatorname{Tr}(U(g)e^{-\beta H})
\tag{2}
\]

is nonnegative for every \(g\in G\), the character projector and \(|\chi_\lambda(g)|\le d_\lambda\) give

\[
\boxed{Z_\lambda\le d_\lambda^2 Z_0,
\qquad z_\lambda\le d_\lambda Z_0.}
\tag{3}
\]

For a scalar Schrödinger operator whose nonnegative heat kernel is \(k_\beta\), acted on by measure-preserving pullback,

\[
F_\beta(g)=\int k_\beta(g^{-1}x,x)\,dx\ge0.
\tag{4}
\]

Thus (3) is an exact scalar result. Positivity of the operator \(e^{-\beta H}\) in the Hilbert-space sense is insufficient for (2); the scalar argument uses positivity preservation on functions.

## One-direction BFSS theorem

Let \(G\) be a connected compact gauge group. Let the bosonic coordinate space carry a real orthogonal action of \(G\), and let \(R(g)\) be its real orthogonal action on a real color space of dimension \(d\). Take sixteen Majorana copies of that color space. Consider

\[
H^{(1)}=T+V_{\rm sc}(X)+F_1(X_1),
\tag{5}
\]

where \(T\) is a scalar gauge-invariant Laplace kinetic operator with no magnetic connection, \(V_{\rm sc}\) is a real scalar gauge-invariant potential, and \(F_1\) is the BFSS Yukawa term with only one real symmetric gamma matrix \(\Gamma^1\) retained. Assume the self-adjoint heat semigroup is trace class and that the usual matrix Feynman–Kac formula applies with an integrable scalar majorant. Smooth BFSS scalar quartic potential plus positive quadratic mass satisfies these fixed-rank requirements: the linear matrix potential is dominated by a confining scalar quadratic potential up to a constant.

The eigenvalues of \(\Gamma^1\) are \(+1\) eight times and \(-1\) eight times. Pair Majoranas within each sign eigenspace. The Clifford module becomes

\[
\mathcal F\simeq
\bigl[\Lambda(\mathbb C^d)\bigr]^{\otimes4}_{+}
\otimes
\bigl[\Lambda(\mathbb C^d)\bigr]^{\otimes4}_{-}.
\tag{6}
\]

The color action is the ordinary exterior-power action in every factor. On each positive flavor the Yukawa term is \(d\Gamma(h(X_1))\), while on each negative flavor it is \(-d\Gamma(h(X_1))\), with a convention-dependent real common coefficient absorbed into \(h\). Crucially,

\[
h(X_1)^*=h(X_1),\qquad
\overline{h(X_1)}=-h(X_1),\qquad
\operatorname{Tr}h(X_1)=0.
\tag{7}
\]

These properties follow because the adjoint color generator is purely imaginary Hermitian. Tracelessness removes the normal-ordering constant. The change of spinor basis used to diagonalize \(\Gamma^1\) commutes with the gauge action.

For a bosonic imaginary-time path, let

\[
B[X]=\mathcal T\exp\left[-\int_0^\beta h(X_1(\tau))\,d\tau\right].
\tag{8}
\]

The negative-flavor evolution is exactly \(\overline{B[X]}\); complex conjugation does not reverse time ordering. The finite-dimensional identity

\[
\operatorname{Tr}_{\Lambda(\mathbb C^d)}\Gamma(M)=\det(1+M)
\tag{9}
\]

therefore turns the fermion factor in a gauge-twisted path integral into

\[
\begin{aligned}
\mathcal W_g[X]
&=\det(1+R(g)B[X])^4
\det(1+R(g)\overline{B[X]})^4\\
&=\left|\det(1+R(g)B[X])\right|^8\ge0.
\end{aligned}
\tag{10}
\]

The same identity holds for each finite time-ordered product before taking a continuum limit. The bosonic Brownian-bridge weight, with endpoints related by \(g\), is nonnegative. Equation (10), integrated against that weight, proves

\[
\boxed{\operatorname{Tr}(U(g)e^{-\beta H^{(1)}})\ge0,
\qquad
z^{(1)}_\lambda\le d_\lambda z^{(1)}_0.}
\tag{11}
\]

An integrable scalar majorant follows, at fixed rank and positive mass, by replacing the matrix potential with \(V_{\rm sc}-\|F_1\|\). This also justifies passing from the finite time-ordered products to the trace. The [vector-bundle Feynman–Kac formula](https://arxiv.org/html/1109.0151v3#Thmtheorem2.11) supplies the standard analytic framework; the positive factorization (10) is the special algebraic ingredient here.

This theorem allows every scalar bosonic commutator term, the complete scalar mass, and the bosonic kinetic energy. In particular it applies to the full-space reference obtained by deleting \(F_2+\cdots+F_9\) from the Yukawa potential while retaining the scalar bosonic Hamiltonian. It also applies with the scalar potential used in the one-direction reference of [the current-transfer note](current-entropy-transfer.md). It proves a charged-sector trace comparison for that reference, not a replacement of its Gibbs state by frozen oscillator fibers.

The theorem extends immediately to a product of residual block groups and their real adjoint representations. All dimensions and all scalar potentials disappear from the comparison constant in (11). Neither the nine-direction BFSS Hamiltonian nor a moving block decomposition has been reduced to (5) here.

### Five-direction extension

The direct factorization in (10) has a stronger Clifford-algebra version. Retain any set \(I\subset\{1,\ldots,9\}\) of at most five Yukawa directions. On the real Majorana one-particle space write the quadratic coefficient as

\[
A(X)=\sum_{i\in I}\Gamma^i\otimes a_i(X_i),
\qquad a_i^{\mathsf T}=-a_i,
\qquad
F_I=\frac i2\psi^{\mathsf T}A\psi,
\tag{12a}
\]

with normalization absorbed in the real skew-symmetric adjoint-color matrices \(a_i\). Choose four distinct unused gamma matrices \(\Gamma^u,\Gamma^v,\Gamma^w,\Gamma^z\), and define

\[
J=\Gamma^u\Gamma^v\otimes1,
\qquad
\mathcal C=\Gamma^u\Gamma^w\Gamma^z\otimes1.
\tag{12b}
\]

The real Clifford relations give

\[
J^2=-1,\quad J^{\mathsf T}J=1,\quad[J,A]=0,
\qquad
\mathcal C^2=-1,\quad\mathcal C^{\mathsf T}\mathcal C=1,
\quad\{\mathcal C,J\}=\{\mathcal C,A\}=0.
\tag{12c}
\]

Regard the real Majorana space as a complex vector space with multiplication by \(i\) given by \(J\). Then \(A\) is complex linear and skew-Hermitian; the associated number-conserving one-particle Hamiltonian is \(h=JA\), up to a common sign determined by the annihilator convention. Its normal-ordering constant vanishes: \(h\) is Hermitian, and

\[
\operatorname{Tr}_{\mathbb C}h
=\frac12\operatorname{Tr}_{\mathbb R}(JA)=0
\tag{12d}
\]

because every adjoint-color coefficient \(a_i\) is traceless. The same trace-zero property for the infinitesimal gauge action makes its Clifford implementation the ordinary exterior-power representation, with no additional vacuum character, for the connected gauge groups under consideration.

On this complex one-particle space, \(\mathcal C\) is antiunitary, has square \(-1\), and commutes with \(h\): it changes the signs of both \(J\) and \(A\). It also commutes with the real color action \(R(g)\). Therefore every finite evolution product \(B=\prod_k e^{-\Delta\tau h(X_k)}\), and hence \(M=R(g)B\), commutes with \(\mathcal C\). Its characteristic polynomial has conjugate-paired eigenvalues, while each real eigenvalue has even algebraic multiplicity. The latter follows because the corresponding generalized eigenspace carries the antiunitary \(\mathcal C\) with square \(-1\) and consequently has even complex dimension. Thus

\[
\det(1+M)\ge0.
\tag{12e}
\]

Equation (9), followed by the same nonnegative bosonic path integration, proves

\[
\boxed{
\operatorname{Tr}\!\left(U(g)e^{-\beta[T+V_{\rm sc}+F_I]}\right)\ge0,
\qquad z^{(I)}_\lambda\le d_\lambda z^{(I)}_0,
\qquad |I|\le5.
}
\tag{12f}
\]

No commutation among the matrices \(X_i(\tau)\), or between different time slices, was used. All nine bosonic coordinate matrices and all scalar commutator terms may remain present. This is a theorem for the Hamiltonian with at most five Yukawa couplings; it is not a theorem for wavefunctions restricted to a five-coordinate submanifold. Four unused gamma matrices are the sufficient algebraic resource in this construction. No optimality claim for the number five is made.

## Covariant Clifford obstruction

The missing positivity cannot be deduced solely from the type of Hilbert space and the linearity of the fermion potential. Take \(G=SU(2)\), acting through rotations on \(x\in\mathbb R^3\), and use

\[
\mathcal F=\Lambda(\mathbb C^3\otimes\mathbb C^8).
\tag{12}
\]

This is the Clifford module of sixteen real adjoint Majorana copies, of dimension \(2^{24}\), as in the \(SU(2)\) BFSS problem. Let \(S=(S_1,S_2,S_3)\) be its Hermitian gauge generator, expressed as the usual bilinear in the Majoranas. Define

\[
H_g=h_{\rm osc}+g\,x\cdot S,
\qquad
h_{\rm osc}=-\frac12\Delta+\frac{\omega^2|x|^2}{2},
\qquad \omega>0.
\tag{13}
\]

The potential is Hermitian, gauge covariant, linear in the bosonic coordinate, and bilinear in the Clifford generators. Its quadratic scalar confinement gives compact resolvent and finite heat traces at every positive inverse temperature. It can be shifted by a scalar to be nonnegative without changing any trace ratio below.

Put \(L=-ix\times\nabla\) and \(J=L+S\). On every singlet,

\[
(x\cdot S)\psi=(x\cdot J-x\cdot L)\psi=0.
\tag{14}
\]

Consequently the entire singlet operator is independent of \(g\). The Clifford vacuum is invariant, so the singlet ground energy is

\[
E_0=\frac{3\omega}{2}.
\tag{15}
\]

The one-fermion subspace contains spin 1. Choose a unit vector \(v_m\) in one such spin-1 copy, and let \(\phi_0\) be the normalized oscillator vacuum. Set

\[
\psi_0=\phi_0\otimes v_m,
\qquad
\psi_1=\sqrt\omega\,(x\cdot S)\psi_0.
\tag{16}
\]

The identity \(\langle x_a x_b\rangle_{\phi_0}=\delta_{ab}/(2\omega)\), together with \(S^2=2\), shows that these vectors are orthonormal. Both have total spin \(j=1\), because \(x\cdot S\) commutes with \(J\). They have oscillator energies \(3\omega/2\) and \(5\omega/2\); parity makes the diagonal matrix elements of \(x\cdot S\) vanish. The two-dimensional compressed Hamiltonian is therefore

\[
\begin{pmatrix}
3\omega/2&g/\sqrt\omega\\
g/\sqrt\omega&5\omega/2
\end{pmatrix}.
\tag{17}
\]

Min–max gives

\[
E_1\le2\omega-\sqrt{\omega^2/4+g^2/\omega}
=E_0-\delta_g,
\qquad
\delta_g=\sqrt{\omega^2/4+g^2/\omega}-\omega/2>0
\tag{18}
\]

for every \(g\ne0\). Thus

\[
\liminf_{\beta\to\infty}\frac1\beta
\log\frac{Z_1(\beta)}{9Z_0(\beta)}\ge\delta_g>0.
\tag{19}
\]

The comparison (3) fails already in the fixed adjoint charge sector. At fixed positive \(\beta\), its violation can also be made arbitrarily large by increasing \(|g|\), since \(Z_0\) stays fixed and (18) tends to \(-\infty\).

### Nine-coordinate realization

The same ground-energy obstruction can be realized on exactly the bosonic and fermionic dimensions of the \(SU(2)\) BFSS Hilbert space. Add \(D-1\) adjoint oscillator coordinates, where \(D=9\), and put

\[
H_{D,g}=H_g(x_1)+\sum_{i=2}^D h_{\rm osc}(x_i).
\tag{20}
\]

The maximum internal spin in (12) is \(s_{\max}=8\), since each factor \(\Lambda(\mathbb C^3)=2V_0\oplus2V_1\). Completing a scalar square gives

\[
H_g\ge\frac12h_{\rm osc}
-\frac{g^2s_{\max}^2}{\omega^2}
\ge\frac{3\omega}{4}
-\frac{g^2s_{\max}^2}{\omega^2}.
\tag{21}
\]

Decompose the first-coordinate-plus-Clifford system by \(J_1=L_1+S\) and the spectator oscillator by its total orbital spin. A total singlet pairs equal spins. In the spin-zero block, (14) leaves the exact bottom \(3D\omega/2\). Every nonzero matching spin requires at least one spectator oscillator quantum and hence has energy at least

\[
\frac{3D\omega}{2}+\frac\omega4
-\frac{g^2s_{\max}^2}{\omega^2}.
\tag{22}
\]

Therefore, for

\[
0<|g|<\frac{\omega^{3/2}}{16},
\tag{23}
\]

the exact singlet ground energy is \(3D\omega/2\). Tensoring the two trial vectors (16) with the spectator vacuum gives a total spin-1 energy at most \(3D\omega/2-\delta_g\). Thus (19) holds on \(L^2(\mathbb R^{27})\otimes\mathbb C^{2^{24}}\), with the diagonal adjoint \(SU(2)\) action.

This is not a counterexample to BFSS. The potential \(x_1\cdot S\) uses the total gauge generator, corresponding to identical signs for all sixteen Majorana flavors. The actual \(\Gamma^1\) has eight signs of each kind, which produce the conjugate pairing in (10). The scalar oscillator potential in (20) also replaces the BFSS quartic interaction. The conclusion is restricted to a proposed theorem based on covariance, linear Clifford coupling, confinement, and Hilbert-space dimensions alone.

## Channel and diamagnetic implication

For a lowest spin-1 eigenstate in the example, every density matrix supported on the singlet subspace has energy at least \(E_0\), whereas the input has energy at most \(E_0-\delta_g\). Every channel whose output is always a singlet therefore increases the energy of this input by at least \(\delta_g\). Covariance of the channel does not prevent this cost. In the one-coordinate example the required cost is unbounded as \(|g|\to\infty\).

A modulus or multiplet-amplitude construction can reduce the kinetic quadratic form, but it removes the negative matrix-potential expectation as well. The latter loss is precisely what (18) detects. Also, a nonlinear modulus construction is not automatically a completely positive linear channel, and its collapse of orthogonal input states does not provide a thermal entropy bound.

The standard diamagnetic comparison for a matrix-valued potential \(V(X)\) uses a scalar lower bound \(v(X)\le\min\operatorname{spec}V(X)\): it dominates the vector semigroup by the scalar operator \(T+v\). It does not compare a charged sector with the singlet sector of the original vector operator. This distinction is explicit in [the semigroup domination theorem](https://arxiv.org/html/1109.0151v3#Thmtheorem2.13). In (13), that scalar comparison retains a potential of order \(-|g|s_{\max}|x|\), while the actual singlet potential from the same coupling is exactly zero.

## Full BFSS boundary

The proof of (11) uses a common complex polarization in which all four positive flavors have the same one-particle evolution and all four negative flavors have its complex conjugate. The stronger result (12f) uses four unused gamma matrices to produce a compatible complex structure and an antiunitary symmetry with square \(-1\). Restoring all nine Yukawa directions removes those unused matrices. No corresponding nonnegative factorization has been derived here.

The positive frozen commuting-root factors in [the projected-current calculation](projected-frozen-current.md) are compatible with (11) and (12f), but these results do not prove positivity for the interacting nine-direction trace. As a separate warning about pathwise positivity, the high-temperature analysis of [Batra–Lin–Tang, §2](https://arxiv.org/html/2606.18396v2#S2) finds a complex Pfaffian phase for noncommuting BFSS backgrounds. This source is evidence against simply assuming a positive fermionic weight; it is not a proof that the fully integrated twisted trace (2) takes negative values, nor is its perturbative analysis used in the counterexample or theorem above.

The constructive next target is therefore specific: prove a charged slow-trace comparison for the full Yukawa Hamiltonian, perhaps with a controlled charge-dependent free-energy cost. Equations (11) and (12f) supply exact dynamical references for such an interpolation. The counterexample shows why the remaining step needs BFSS gamma-matrix or supersymmetric information beyond gauge covariance and a generic Kato inequality.
