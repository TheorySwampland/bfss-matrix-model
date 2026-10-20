# Gaussian localization budget along the classical survivor

Date: 2026-10-20. Batch: 069. The unit [ENTRY](../ENTRY.md) was reread in full.

The [classical survivor](anisotropic-critical-return-assembly.md) is an accepted input. This note derives necessary localization bounds for a Gaussian model on its canonical section and for metaplectic propagation by its actual tangent maps. It also isolates the extra geometric condition needed to apply the stronger bound to a nonlinear classical tube.

The three restrictions have different strengths. A single critical section requires \(\hbar\lesssim\mathcal S_n^2\). The accumulated one-phase expansion restricts a Gaussian that fits both endpoint sections to \(n=O(\sqrt{\log(1/\hbar)})\), even with \(\hbar\)-dependent squeezing. Including the unstable antisymmetric normal pair reduces the necessary physical-time bound to \(O(\log(1/\hbar))\), corresponding to only \(n=O(\log\log(1/\hbar))\) resonance crossings.

These are upper bounds under explicit localization assumptions. They do not assert that the bounds are attainable, that a nonlinear quantum state follows the metaplectic model up to those times, or that the classical survivor produces a BFSS eigenstate.

## Accepted classical scale

Fix the starting index \(N\), the finite window size \(M\), and one surviving orbit. They do not vary with \(\hbar\). Write \(S_n=\mathcal S_n\). The accepted [gap asymptotic](anisotropic-lame-gap-asymptotic.md) is

$$
S_n=C_H e^{-2\pi n}[1+O(n^{-1})],\qquad C_H>0.
\tag{1}
$$

Let \(t_n\) be the time at the incoming section of gap \(n\). The scalar strip gives \(s_n\asymp S_n\), and the physical distance between adjacent sections tends to \(L_*>0\). Since \(s'= -6eu^2\le0\) on this outward corridor, each travel time is bounded above and below by constants times \(S_n^{-1}\). Summing the geometric sequence gives

$$
t_n-t_N\asymp S_n^{-1}\asymp e^{2\pi n},
\qquad
\log(t_n-t_N)=2\pi n+O(1).
\tag{2}
$$

The same section asymptotic gives \(e_n=L_*n+O(1)\). Constants in this note can depend on the fixed starting section, window, energy, confidence level, and chosen local coordinate neighborhood.

## Canonical covariance

Use the exact [canonical section](anisotropic-critical-canonical-section.md), with a local real lift of both angles. In the interlaced order

$$
z_n=(\iota,\theta,k,B),\qquad
\omega_n=S_n^2(d\iota\wedge d\theta+dk\wedge dB),
\tag{3}
$$

let \(J=\operatorname{diag}(J_2,J_2)\), where \(J_2^2=-I_2\). Its overall sign depends on the position-momentum convention and has no effect on the inequalities below.

The physical action-angle and balanced Darboux coordinates are

$$
x_n=T_nz_n,\qquad
T_n=\operatorname{diag}(S_n^2,1,S_n^2,1),
\qquad
y_n=S_nz_n.
\tag{4}
$$

Both \(x_n\) and \(y_n\) have the standard symplectic form. If \(C_n\) is the covariance in normalized \(z_n\) coordinates, their covariances are

$$
\Sigma_n=T_nC_nT_n^T,\qquad
V_n=S_n^2C_n.
\tag{5}
$$

The two matrices in (5) are related by a symplectic diagonal change. Thus the physical symplectic eigenvalues are \(S_n^2\nu_j(C_n)\), not \(\nu_j(C_n)\).

Set \(\epsilon_n=\hbar/S_n^2\). The Gaussian covariance condition is

$$
\boxed{
C_n+\frac{i\epsilon_n}{2}J\succeq0
\quad\Longleftrightarrow\quad
\nu_j(C_n)\ge\frac{\epsilon_n}{2},\quad j=1,2.
}
\tag{6}
$$

Necessity holds for any canonical quantum state with finite second moments. Sufficiency means that some Gaussian state has the specified covariance; both symplectic eigenvalues equal the lower bound exactly for a pure Gaussian. This standard covariance characterization is developed in [Simon, Mukunda, and Dutta, *Quantum-noise matrix for multimode systems*](https://doi.org/10.1103/PhysRevA.49.1567).

For real covectors \(a,b\), the two-observable compression of (6) gives

$$
(a^TC_na)(b^TC_nb)-(a^TC_nb)^2
\ge
\frac{\epsilon_n^2}{4}(a^TJb)^2.
\tag{7}
$$

Every obstruction below follows from (6) or (7). Correlation, tilt, mixing, and squeezing are therefore retained.

This is a local canonical tangent-space model. A bounded real angular interval is part of its localization assumption. It is not a global assertion of canonical commutation relations for a periodic angle operator on the entire child circle.

## One-section aperture

For a fixed confidence radius \(R>0\), define the centered covariance ellipsoid

$$
E_n(R)=\{z:z^TC_n^{-1}z\le R^2\}.
\tag{8}
$$

A four-dimensional Gaussian Wigner density assigns it the fixed mass
\(1-e^{-R^2/2}(1+R^2/2)\). The Gaussian itself has no compact support. Ellipsoid containment is a specified localization criterion.

Suppose the available normalized box, centered at the packet mean, has half-widths
\((a_\iota,a_\theta,a_k,a_B)\). Containment of (8) is equivalent to \(R\sqrt{(C_n)_{jj}}\le a_j\) for all coordinates. Applying (7) to each canonical pair gives

$$
\boxed{
\hbar\le
\frac{2S_n^2}{R^2}
\min(a_\iota a_\theta,\ a_ka_B).
}
\tag{9}
$$

For an axis-aligned box, (9) is also sufficient for the existence of a Gaussian confidence ellipsoid. For example choose the first pair diagonal with
\((C_n)_{\iota\iota}=a_\iota^2/R^2\) and
\((C_n)_{\theta\theta}=\epsilon_n^2/[4(C_n)_{\iota\iota}]\), and do the same for the second pair. The resulting covariance is pure, and (9) is precisely the remaining coordinate-width condition.

For a mean away from the box center, use its smaller distance to each pair of faces. Uniformly bounded normalized apertures give the necessary bound \(\hbar\lesssim S_n^2\). Hence a fixed positive \(\hbar\) cannot fit such a fixed-confidence Gaussian ellipsoid in every later critical section.

The physical action apertures are of order \(S_n^2\), while the angle apertures are of order one. The four-dimensional Liouville volume is consequently of order \(S_n^4\). These powers should not be interchanged.

### Capacity and volume

Williamson reduction gives, for the physical covariance ellipsoid,

$$
c(E_n(R))
=\pi R^2S_n^2\min_j\nu_j(C_n)
\ge\frac{\pi R^2\hbar}{2},
\tag{10}
$$

where \(c(B(r))=\pi r^2\). The covariance-ellipsoid form of this uncertainty statement is treated in [de Gosson and Luef, *Quantum States and Hardy's Formulation of the Uncertainty Principle*](https://arxiv.org/abs/quant-ph/0703063). Here it follows directly by transforming the ellipsoid to its Williamson axes.

Its volume satisfies

$$
\operatorname{Vol}_{\omega_n}E_n(R)
=\frac{\pi^2}{2}R^4S_n^4\sqrt{\det C_n}
\ge\frac{\pi^2R^4\hbar^2}{8}.
\tag{11}
$$

Volume alone loses information. For example, in interlaced coordinates,
\(C=\operatorname{diag}(\epsilon/4,\epsilon/4,\epsilon,\epsilon)\)
has the minimum allowed determinant \((\epsilon/2)^4\), but violates (6) in its first canonical pair. A volume calculation therefore cannot replace the symplectic uncertainty condition.

No bound on the area of an arbitrary coordinate-plane intersection of a correlated four-dimensional ellipsoid is used. Projection widths, covariance, and the full symplectic ellipsoid are the relevant objects here.

## Linear return and metaplectic propagation

Let \(L_{n,N}\) be the derivative of the actual return from section \(N\) to section \(n\), expressed in the normalized canonical coordinates (3). Exact symplecticity gives

$$
L_{n,N}^TJL_{n,N}
=\frac{S_N^2}{S_n^2}J,\qquad
\mathcal M_{n,N}=\frac{S_n}{S_N}L_{n,N}\in\operatorname{Sp}(4,\mathbb R).
\tag{12}
$$

Thus the normalized matrix \(L_{n,N}\) is generally not symplectic with respect to the unscaled \(J\). The balanced Darboux matrix \(\mathcal M_{n,N}\) is.

In the corresponding metaplectic model,

$$
C_n=L_{n,N}C_NL_{n,N}^T,\qquad
V_n=\mathcal M_{n,N}V_N\mathcal M_{n,N}^T.
\tag{13}
$$

Physical symplectic eigenvalues are preserved, while normalized ones acquire the factor \(S_N^2/S_n^2\). Exact Gaussian evolution under quadratic Hamiltonians and its symplectic formulation are discussed in [Simon, Sudarshan, and Mukunda, *Gaussian pure states in quantum mechanics and the symplectic group*](https://doi.org/10.1103/PhysRevA.37.3028). Equation (13) is exact for that linear quantum model; applying it to an actual nonlinear quantum solution requires a separate approximation theorem.

The accepted return criterion gives an expanding cone vector with per-step normalized expansion at least \(c/S_k\), and bounds every derivative entry by \(C/S_k\). The [section-linearization theorem](anisotropic-survivor-section-linearization.md) retains the exact centers and canonical endpoint changes. Its equations (16)–(17) require only an \(O(n)\) logarithmic cost for those changes, not a uniform bound for their condition numbers. They telescope in a composed derivative. Consequently, for some fixed constants \(C_M,C_1\),

$$
C_M^{-1}e^{-C_1(n-N)}
\prod_{k=N}^{n-1}\frac c{S_k}
\le\|L_{n,N}\|
\le C_Me^{C_1(n-N)}
\prod_{k=N}^{n-1}\frac C{S_k}.
\tag{14}
$$

Write \(\Lambda_{n,N}=C_M^{-1}e^{-C_1(n-N)}\prod_{k=N}^{n-1}c/S_k\). Since \(N\) is fixed, (1) implies

$$
\log\Lambda_{n,N}=\pi n^2+O(n),\qquad
\log\|L_{n,N}\|=\pi n^2+O(n).
\tag{15}
$$

The constants \(c^{\,n-N}\) and the endpoint condition costs in (14) have not been dropped; they contribute to the \(O(n)\) term. No additional quadratic logarithmic error is accumulated from the endpoint charts.

## Two-endpoint Gaussian bound

Suppose the same metaplectically transported confidence ellipsoid satisfies

$$
E_N(R)\subset B(A_N),\qquad
L_{n,N}E_N(R)\subset B(A_n),
\tag{16}
$$

where the radii are in normalized canonical coordinates relative to the packet means. For critical-section localization, \(A_N,A_n\) can be bounded independently of \(n,\hbar\).

Let \(\sigma=\|L_{n,N}\|\), and choose unit right and left singular covectors \(a,u\) with \(L_{n,N}^Tu=\sigma a\). The final constraint gives
\(R\sqrt{a^TC_Na}\le A_n/\sigma\). Put \(b=-Ja\), so that \(a^TJb=1\). The initial constraint gives
\(R\sqrt{b^TC_Nb}\le A_N\). Equation (7) now proves

$$
\boxed{
\hbar\le
\frac{2S_N^2A_NA_n}{R^2\|L_{n,N}\|}
\le\frac{2S_N^2A_NA_n}{R^2\Lambda_{n,N}}.
}
\tag{17}
$$

This theorem permits arbitrary \(\hbar\)-dependent squeezing and correlations. It needs both endpoint constraints. There is no additional factor \(S_n^2\) in its numerator: the conformal scaling (12) has already been accounted for.

For a Gaussian with bounded initial shape, assume the stronger covariance condition

$$
C_N\succeq c_0\frac{\hbar}{S_N^2}I_4,
\qquad c_0>0\ \text{independent of }\hbar.
\tag{18}
$$

The final constraint in (16) then yields

$$
\boxed{
\hbar\le
\frac{S_N^2A_n^2}
{c_0R^2\|L_{n,N}\|^2}
\lesssim\frac{S_N^2}{\Lambda_{n,N}^2}.
}
\tag{19}
$$

This includes an initially coherent Gaussian in any fixed nonsingular linear chart. A Gaussian squeezed more strongly as \(\hbar\to0\) need not satisfy (18), but still obeys (17) if its initial confidence ellipsoid remains in the fixed box.

Without an initial conjugate-width bound there is no general expansion obstruction. For the standard symplectic matrix
\(L=\operatorname{diag}(\Lambda,\Lambda^{-1},1,1)\), the pure covariance
\[
C_N=\frac{\epsilon}{2}
\operatorname{diag}(\Lambda^{-2},\Lambda^2,1,1)
\]
has final covariance \((\epsilon/2)I_4\) for every \(\Lambda\). Its initial conjugate width grows with \(\Lambda\).

## Width required for a nonlinear classical tube

A derivative at one orbit does not by itself bound the width of an entire nonlinear surviving component. Two precise alternatives make the missing geometric requirement explicit.

First, if a finite-itinerary preimage is contained in a slab of half-width \(A/\Lambda_{n,N}\) in a unit covector direction \(a\), and in a slab of half-width \(B\) in its conjugate direction \(-Ja\), then any Gaussian confidence ellipsoid contained in that preimage satisfies
\[
\hbar\le \frac{2S_N^2AB}{R^2\Lambda_{n,N}}.
\]
This follows from (7), but the slab hypothesis must concern the whole candidate ellipsoid or whole component.

There is also a local chord version adapted to the actual cone. From the real block form of (6), the Schur complement gives

$$
C_N\succeq
\frac{\epsilon_N^2}{4}J^TC_N^{-1}J.
\tag{20}
$$

For a unit vector \(u\), let \(r_E(u)\) be the radial half-length of \(E_N(R)\) in direction \(u\), and let \(h_E(Ju)\) be its support half-width in the conjugate covector direction \(Ju\). Thus

$$
r_E(u)=\frac{R}{\sqrt{u^TC_N^{-1}u}},\qquad
h_E(Ju)=R\sqrt{(Ju)^TC_N(Ju)}.
$$

Applying (20) to \(Ju\) yields the exact lower-width inequality

$$
\boxed{
r_E(u)\,h_E(Ju)\ge\frac{R^2\hbar}{2S_N^2}.
}
\tag{21}
$$

Fix the starting section \(N\). At the survivor's initial point, choose a constant canonical vector \(u\) mapping strictly inside the accepted phase cone. By continuity, one can choose a sufficiently small fixed canonical neighborhood \(U\) on which this same vector stays inside that cone, with its initial centered-phase component bounded below by a positive constant.

Assume a whole convex confidence ellipsoid \(E_N(R)\subset U\) survives every intermediate strip up to \(n\). Its \(u\)-diameter is then a surviving curve. Connectedness fixes the integer angular lift at each step because the allowed centered-phase arc has width less than \(2\pi\). Cone invariance and expansion give

$$
r_E(u)\le\frac{C\delta}{\Lambda_{n,N}},
\qquad
\hbar\le
\frac{CS_N^2\delta\,h_E(Ju)}
{R^2\Lambda_{n,N}}.
\tag{22}
$$

The second bound follows from (21). Since \(U\) is fixed, its conjugate support is bounded. The direct strip-cone argument actually supplies the unmodified product \(\prod c/S_k\); using the smaller \(\Lambda_{n,N}\) defined after (14) only weakens (22).

Thus the actual nonlinear classical tube has the same necessary Gaussian-ellipsoid budget under the stated whole-ellipsoid survival condition. This does not say that a nonlinear quantum Wigner density is the classical image of its initial confidence ellipsoid. It also does not follow from the existence of the single survivor alone: points of the whole ellipsoid must obey the finite itinerary.

## Index and time ceiling in the symmetric section

Combining the preceding inequalities with (1), (2), and (15), and keeping \(N,M,R\) fixed, gives the following necessary upper bounds as \(\hbar\to0\).

The one-section aperture bound gives

$$
n\le\frac1{4\pi}\log\frac1\hbar+O(1),
\qquad
t_n-t_N\le C\hbar^{-1/2}.
\tag{23}
$$

For arbitrary squeezing subject to both endpoint localization constraints,

$$
n\le\frac1{\sqrt\pi}\sqrt{\log\frac1\hbar}+O(1),
$$

$$
t_n-t_N
\le\exp\left[
2\sqrt{\pi\log(1/\hbar)}+O(1)
\right].
\tag{24}
$$

For bounded initial shape as in (18),

$$
n\le\frac1{\sqrt{2\pi}}\sqrt{\log\frac1\hbar}+O(1),
$$

$$
t_n-t_N
\le\exp\left[
\sqrt{2\pi\log(1/\hbar)}+O(1)
\right].
\tag{25}
$$

The complete endpoint condition includes both (23) and the relevant stronger bound. Equations (24)–(25) are asymptotic ceilings, not proven lifetimes of localized quantum packets.

## Antisymmetric normal pair

The separate [actual normal-hyperbolicity theorem](anisotropic-survivor-normal-hyperbolicity.md) supplies the transverse equation

$$
\xi''=(4w(t)^2-2u(t)^2)\xi
\tag{26}
$$

along the survivor and an exact physical-time exponent

$$
\lambda_*=
\frac{a_H}{K}
\operatorname{arcosh}\left[
\sqrt2\cosh\left(\frac{\pi\sqrt7}{4}\right)
\right]>0.
\tag{27}
$$

In a fixed canonical normalization of \((\xi,\pi_\xi)\), its actual fundamental matrix obeys

$$
C^{-1}e^{\lambda_*T}
\le\|\Phi_\perp(t_N+T,t_N)\|
\le Ce^{\lambda_*T}.
\tag{28}
$$

This block is symplectic without an \(S_n^2\) rescaling. The normal directions are tangent to the fixed-energy and intrinsic-section constraints to first order, so their linearized section hitting-time correction vanishes. These are inputs from the normal variational theorem, not conclusions of the Gaussian argument.

Suppose the initial and final normal Gaussian confidence ellipses fit in fixed canonical balls of radius \(r>0\), with the same fixed confidence parameter \(R\). Applying the singular-vector proof of (17) to this two-dimensional block gives

$$
\boxed{
\hbar e^{\lambda_*T}\le Cr^2,\qquad
T\le\lambda_*^{-1}\log\frac{Cr^2}{\hbar}.
}
\tag{29}
$$

For bounded initial normal covariance shape, the stronger result is

$$
\boxed{
\hbar e^{2\lambda_*T}\le Cr^2,\qquad
T\le(2\lambda_*)^{-1}\log\frac{Cr^2}{\hbar}.
}
\tag{30}
$$

The normal covariance may be the marginal of a correlated Gaussian in a larger phase space. Its two-observable uncertainty relation still holds, and correlations with tangential modes do not remove (29). The stronger statement (30) requires the lower covariance bound for the initial normal marginal.

For fixed \(r\), (2) then gives, in either case,

$$
\boxed{
n\le\frac1{2\pi}\log\log\frac1\hbar+O(1),
\qquad
e_n\le\frac{L_*}{2\pi}\log\log\frac1\hbar+O(1).
}
\tag{31}
$$

The distinction between arbitrary squeezing and bounded initial shape remains in the physical-time coefficient in (29)–(30); after taking another logarithm it changes only the \(O(1)\) term in (31). The normal obstruction is asymptotically stronger than the symmetric-section bounds (24)–(25).

## Interpretation

There are three separate statements:

* Equations (9)–(11) are uncertainty and capacity statements for an instantaneous local Gaussian section model.
* Equations (17), (19), and (29)–(30) are necessary bounds for the exact metaplectic evolution generated by the actual classical tangent maps. Equation (22) is instead a classical whole-ellipsoid survival obstruction.
* Approximating a nonlinear Schrödinger solution by those Gaussians requires an independent propagation estimate, including the Hamiltonian, Hilbert space, localization observable, error norm, and time-dependent remainder.

In particular, none of these bounds supplies a spectral conclusion. The fixed-energy four-dimensional classical section is not itself a construction of a BFSS quantum subspace. Gauge constraints, fermionic degrees of freedom, the other matrix modes, and normalizability are not settled by a Gaussian budget on this special classical trajectory.

There is now a separate [scalar quantum-propagation theorem](anisotropic-survivor-quantum-propagation.md) for the specified four-degree-of-freedom Hamiltonian on \(L^2(\mathbb R^4)\). Using exchange symmetry to sharpen the Duhamel estimate, it proves a nonlinear evolution versus Gaussian comparison on \(T_\hbar=c\log(1/\hbar)\) for every fixed \(c<1/(4\lambda_*)\). That is a sufficient propagation result, whereas (30) is a necessary Gaussian-width ceiling with coefficient \(1/(2\lambda_*)\). The present budget does not identify the optimal coefficient between them or extend that scalar quantization to the BFSS quantum Hamiltonian.
