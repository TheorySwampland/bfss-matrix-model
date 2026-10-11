# Transverse scale near the principal sphere

Status: exact finite-dimensional Hessian calculation and a diagnostic of a frozen harmonic approximation. It does not construct a BFSS eigenstate. Written 2026-10-12.

## Background and normalization

Use the canonical coupling and trace convention of #70. Let \(J_a\), \(a=1,2,3\), generate the spin \((N-1)/2\) irreducible representation, so

\[
 [J_a,J_b]=i\epsilon_{abc}J_c,\qquad
 \kappa_N=\frac{N(N^2-1)}6,\qquad
 \operatorname{Tr}(J_aJ_b)=\frac{\kappa_N}{2}\delta_{ab}.
\]

The collective dilation in [channel-scaling.md](channel-scaling.md) identifies the fixed-radius configuration

\[
 X_a=\sqrt2\,s\,\kappa_N^{-1/3}J_a\quad(a=1,2,3),
 \qquad X_I=0\quad(I=4,\ldots,9),
\]

where \(s\ne0\) is independent of rank. Its full coordinate radius is

\[
 r_{\rm bg}^2=\sum_a\operatorname{Tr}X_a^2
 =3s^2\kappa_N^{1/3}=O(N).
\]

This is the same fixed physical matrix size that occurs in spherical membrane regularization: \(X_a\) is proportional to \(J_a/N\). Kabat–Taylor, [hep-th/9711078v3, §2.1](https://arxiv.org/html/hep-th/9711078v3#S2.SS1), gives the spherical map and its classical scope. Our normalization and the fluctuation estimates below follow directly from the canonical operator. The static sphere is not asserted to be a stationary solution of undeformed BFSS.

## Exact transverse Hessian

Choose one additional spatial matrix \(Y=X_4\), and keep the other additional matrices zero while taking the Hessian. With

\[
 V_B=-\frac14\sum_{I,J}\operatorname{Tr}[X_I,X_J]^2,
\]

the term quadratic in \(Y\) is exactly

\[
 V_B^{(2)}(Y)=\frac12\sum_{a=1}^3\|[X_a,Y]\|_{\rm HS}^2.
\]

The complexification of traceless Hermitian matrices decomposes under the principal SU(2) as

\[
 \mathfrak{su}(N)_{\mathbb C}=\bigoplus_{\ell=1}^{N-1}V_\ell,
 \qquad \dim V_\ell=2\ell+1,
 \qquad \sum_a[J_a,[J_a,Y]]=\ell(\ell+1)Y\quad(Y\in V_\ell).
\]

Indeed, the full matrix representation is \(V_j\otimes V_j^*=\bigoplus_{\ell=0}^{2j}V_\ell\), and the scalar summand is removed. For every real orthonormal coordinate in the spin-\(\ell\) component, the frozen quadratic Hamiltonian is

\[
 -\frac12\partial_y^2+\frac12\omega_{\ell,N}^2y^2,
 \qquad
 \omega_{\ell,N}=\sqrt2\,|s|\,\kappa_N^{-1/3}\sqrt{\ell(\ell+1)}.
\]

The \(\ell=1\) color component belongs to the retained collective SU(2); \(\ell\ge2\) is omitted by that truncation. The formula holds independently in all six spatial directions normal to the background three-plane. Infinitesimal gauge variations of this background have no component in those six directions, so these modes are not removed as pure gauge at the linearized level.

For every fixed omitted \(\ell\),

\[
 2N\omega_{\ell,N}\longrightarrow
 2\sqrt2\,6^{1/3}|s|\sqrt{\ell(\ell+1)}.
\]

Thus even the lowest omitted modes have finite, nonzero excitation costs on the mass-squared scale. They are not infinitely heavy relative to the proposed collective eigenvalue. Modes with \(\ell\) comparable to \(N\) do have a diverging mass-squared cost individually, but their multiplicity also grows. This calculation identifies the failure of a rank-driven adiabatic separation; it does not rule out another approximation with an independent parameter.

## Width of the frozen oscillator product

As a diagnostic, put just these six transverse sets of \(\ell\ge2\) modes into the ground state of the frozen quadratic bosonic Hamiltonian. The resulting expectation is exactly

\[
 \langle r_\perp^2\rangle_{\rm harm}
 =3\sum_{\ell=2}^{N-1}\frac{2\ell+1}{\omega_{\ell,N}}
 =\frac{3\kappa_N^{1/3}}{\sqrt2|s|}
   \sum_{\ell=2}^{N-1}\frac{2\ell+1}{\sqrt{\ell(\ell+1)}}.
\]

Since the summand is \(2+O(\ell^{-2})\),

\[
 \langle r_\perp^2\rangle_{\rm harm}
 =\frac{6}{\sqrt2\,6^{1/3}|s|}N^2+O(N).
\]

Already a fixed omitted angular mode has width of order \(\sqrt N\), comparable to a collective coordinate. After summing the modes, the ratio \(\langle r_\perp^2\rangle_{\rm harm}/r_{\rm bg}^2\) grows proportionally to \(N\) for fixed \(s\). The frozen Gaussian product is therefore not a small displacement from the collective submanifold in the Hilbert–Schmidt metric.

This is not a lower bound for exact BFSS states. Quartic terms among the omitted matrices, the fermionic Hamiltonian, changing gauge geometry, and collective motion were omitted in this harmonic diagnostic. Supersymmetric cancellation of an oscillator zero-point energy would not cancel its coordinate variance, but a fully interacting transverse state need not have this Gaussian variance. A useful approximation must control these effects rather than infer validity from the small classical commutator alone.

## Relation to the exact-state radius constraint

The conditional virial bound in [virial-radius.md](virial-radius.md) gives \(\langle r^2\rangle\gtrsim N^{5/3}\) for finite-moment exact eigenstates with \(\varepsilon=O(N^{-1})\). It rules out an exact branch confined to a tube whose total second moment remains \(O(N)\). The formal collective wavefunction has precisely that smaller scale. The frozen oscillator product instead has an even larger second moment, of order \(N^2\), so its variance is not in conflict with that bound; its unresolved issue is validity of the harmonic approximation and exact spectral binding.

The three scales must therefore remain distinct: the formal collective radius, the conditional exact-state lower bound, and the variance of an uncontrolled frozen product. None supplies a finite-rank eigenvector.
