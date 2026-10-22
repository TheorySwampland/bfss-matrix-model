# Inertia density and kinetic control

The determinant density appearing in the [Gibbs inertia transport](gibbs-inertia-transport.md) has a useful deterministic gradient estimate. Its half-density transformation changes the kinetic form by an amount controlled by the original kinetic energy and the inertia-resolvent trace. Both expectations have mass-integrable planar envelopes in the actual BFSS Gibbs state. This controls the cost of the density transformation, but not the momentum-weighted transport Jacobian or the derivative of its geometric potential that remains in the radius identity.

All objects below use the original full-singlet Hamiltonian, positive scalar mass, and energy zero. The result does not establish a planar limit or regulator removal.

## Determinant gradient

Put \(d=N^2-1\), \(s=m^2>0\), and, on the real space of traceless Hermitian colors, define

\[
C_XY=i[X,Y],\qquad C_X^*=-C_X,\qquad
\mathcal I_X=\sum_{I=1}^9 C_{X_I}^*C_{X_I},
\]
\[
B_s=(\mathcal I_X+s)^{-1},\qquad
J_s=\det(\mathcal I_X+s)^{1/2},\qquad
q_s=\log J_s.
\tag{1}
\]

The determinant is on the \(d\)-dimensional real color space. At positive \(s\) all these functions are smooth, including at configurations with a nontrivial commutant. The regularized density \(J_s\) is an auxiliary geometric object; it is not asserted to be the exact gauge-orbit volume at nonzero mass.

For a variation \(Y=(Y_1,\ldots,Y_9)\), differentiation gives

\[
Dq_s[Y]
=\frac12\operatorname{Tr}_{\rm ad}(B_sD\mathcal I_X[Y])
=\sum_I\operatorname{Tr}_{\rm ad}
\bigl[(C_{X_I}B_s)^*C_{Y_I}\bigr].
\tag{2}
\]

The equality uses that the two terms in the derivative of \(C_X^*C_X\) have equal real trace. The physical normalization \(\operatorname{Tr}(t^at^b)=\delta_{ab}\) gives

\[
\|C_Y\|_{\rm HS}^2=2N\|Y\|_{\rm HS}^2,
\qquad
\sum_I\|C_{X_I}B_s\|_{\rm HS}^2
=\operatorname{Tr}_{\rm ad}(\mathcal I_XB_s^2).
\]

Cauchy–Schwarz in (2), followed by a supremum over unit variations, proves

\[
\boxed{
|\nabla q_s|^2
\le2N\operatorname{Tr}_{\rm ad}(\mathcal I_XB_s^2)
=2N\left[\operatorname{Tr}_{\rm ad}B_s
-s\operatorname{Tr}_{\rm ad}B_s^2\right]
\le2N\operatorname{Tr}_{\rm ad}B_s.
}
\tag{3}
\]

This bound is uniform over the complete nine-matrix configuration space. It controls the gradient of a scalar determinant, not the entire Jacobian of \(v_I=B_sX_I\). The latter still has the unequal-axis obstruction in the [interacting response note](interacting-mass-response.md#jacobian-obstruction-on-a-physical-tangent).

The constant in the first inequality of (3) is attained at \(N=2\) when \(X_1=a\sigma_3/\sqrt2\) and all other matrices vanish. In that case \(\mathcal I_X\) has eigenvalues \(0,2a^2,2a^2\), and both sides equal \(16a^2/(2a^2+s)^2\). The weaker final inequality discards a positive regularizing term.

For comparison, a second differentiation gives the one-sided scalar bound

\[
\begin{aligned}
\Delta q_s
&=18N\operatorname{Tr}_{\rm ad}B_s
-\frac12\sum_A
\operatorname{Tr}_{\rm ad}
(B_s\partial_A\mathcal I_XB_s\partial_A\mathcal I_X)\\
&\le18N\operatorname{Tr}_{\rm ad}B_s.
\end{aligned}
\tag{4}
\]

Here \(A\) ranges over all \(9d\) real coordinates and \(\Delta\mathcal I_X=36N\,1\). Each subtracted trace is nonnegative after conjugation by \(B_s^{1/2}\). A lower bound on \(\Delta q_s\) of the same pointwise size is not used or proved.

## Half-density kinetic form

The map

\[
\phi=J_s^{1/2}\psi=e^{q_s/2}\psi
\tag{5}
\]

is unitary from \(L^2(dX)\) to \(L^2(J_s^{-1}dX)\), including the original fermion coefficient space. Gauge invariance of \(J_s\) makes it preserve the singlet condition. Define

\[
\mathcal K_s[\phi]
=\frac1{2N}\int J_s^{-1}|\nabla\phi|^2\,dX,
\qquad
T[\psi]=\frac1{2N}\int|\nabla\psi|^2\,dX.
\tag{6}
\]

These are forms with their natural closed domains. For a compact smooth \(\psi\),

\[
\mathcal K_s[J_s^{1/2}\psi]
=\frac1{2N}\int
\left|\nabla\psi+\frac12\psi\nabla q_s\right|^2\,dX.
\tag{7}
\]

Using \(|a+b|^2\le(1+\varepsilon)|a|^2+(1+\varepsilon^{-1})|b|^2\) and (3) gives, for every \(\varepsilon>0\),

\[
\boxed{
\mathcal K_s[J_s^{1/2}\psi]
\le(1+\varepsilon)T[\psi]
\frac{1+\varepsilon^{-1}}4
\int(\operatorname{Tr}_{\rm ad}B_s)|\psi|^2\,dX.
}
\tag{8}
\]

Applying the same inequality to
\(\nabla\psi=J_s^{-1/2}\nabla\phi-\psi\nabla q_s/2\) proves the reverse comparison

\[
\boxed{
T[\psi]
\le(1+\varepsilon)\mathcal K_s[J_s^{1/2}\psi]
\frac{1+\varepsilon^{-1}}4
\int(\operatorname{Tr}_{\rm ad}B_s)|\psi|^2\,dX.
}
\tag{9}
\]

At fixed \(s>0\), \(\operatorname{Tr}B_s\le d/s\), so approximation extends (8)–(9) to the entire original kinetic form domain and identifies its transformed weighted domain. No singular gauge slice is removed. The same inequalities hold for mixed states by summing nonnegative quadratic forms.

The transported Hamiltonian retains the geometric multiplication term

\[
U_s^{\rm geom}
=\frac1{4N}\Delta q_s-\frac1{8N}|\nabla q_s|^2.
\tag{10}
\]

On the compact core, integration by parts in (7) gives

\[
T[\psi]-\mathcal K_s[J_s^{1/2}\psi]
=\int U_s^{\rm geom}|\psi|^2\,dX.
\tag{11}
\]

Equations (8)–(9) therefore give the two-sided **form** bound

\[
\left|\int U_s^{\rm geom}|\psi|^2\,dX\right|
\le\varepsilon T[\psi]
\frac{1+\varepsilon^{-1}}4
\int(\operatorname{Tr}_{\rm ad}B_s)|\psi|^2\,dX.
\tag{12}
\]

The absolute value in (12) is outside the integral. This does not assert the same estimate for \(\int|U_s^{\rm geom}||\psi|^2\), nor for \(v\cdot\nabla U_s^{\rm geom}\). Those distinctions matter in the transformed hypervirial identity. Finite-rank Gibbs absolute integrability of the displayed geometric terms follows separately from the weighted eigenfunction estimates in [Gibbs inertia transport](gibbs-inertia-transport.md).

## Actual thermal envelope

Let \(\rho_{N,s,\beta}\) be the original full-singlet Gibbs state, and let \(\widetilde\rho_{N,s,\beta}\) be its unitary image under (5). Set

\[
\tau_N=\frac{\langle T\rangle_\rho}{N^2},\qquad
b_N=\frac{\langle\operatorname{Tr}_{\rm ad}B_s\rangle_\rho}{N^2},
\qquad L(s)=1+\log(1/s).
\]

On every compact positive inverse-temperature interval \(I\), the actual-Gibbs estimates in [eigenvalue crowding](eigenvalue-crowding.md) give, for sufficiently small \(s\),

\[
\tau_N\le C_I s^{-1/2}L(s)^{1/2},\qquad
b_N\le\frac{N-1}{N^2s}+C_I s^{-3/4}L(s)^{1/4}.
\tag{13}
\]

Using \(\varepsilon=1\) in (8) and (12) proves

\[
\frac{\langle\mathcal K_s\rangle_{\widetilde\rho}}{N^2}
\le2\tau_N+\frac12b_N,
\qquad
\frac{|\langle U_s^{\rm geom}\rangle_\rho|}{N^2}
\le\tau_N+\frac12b_N.
\tag{14}
\]

Both right sides have an integrable planar envelope at zero mass. Precisely, integrate over \([\delta,S]\) with fixed positive endpoints, take the rank limsup, and then send \(\delta\downarrow0\). The Cartan term contributes \((N-1)N^{-2}\log(S/\delta)\) and disappears in that order; the remaining integral is at most

\[
C_I S^{1/4}L(S)^{1/4}
\tag{15}
\]

for small \(S\). The statement does not interchange rank and the lower mass endpoint, and assumes no existence of a planar expectation.

One can also choose \(\varepsilon=s^\eta\), \(0<\eta<1/4\), in (12). The relative kinetic coefficient then tends to zero, while the rank-first scalar error still has an integrable envelope proportional to \(s^{-3/4-\eta}L(s)^{1/4}\). This gives a quantitatively small kinetic comparison without losing the ordered mass-integrability of the remainder.

Finally,

\[
\partial_s q_s=\frac12\operatorname{Tr}_{\rm ad}B_s.
\tag{16}
\]

Thus the expectation of the explicit mass derivative of the determinant density has the same ordered integrability. This is a derivative of a configuration function at fixed \(X\), not the derivative of its Gibbs expectation: the latter also contains the response of \(\rho_{N,s,\beta}\).

## Scope

The determinant transport absorbs a scalar geometric contribution at a controlled cost. Entropy is unchanged by the unitary map, and the transformed Hamiltonian includes (10), so this calculation introduces no energy subtraction or new ensemble. Dropping (10) would define a different Hamiltonian; the one-sided actual-state bounds here do not justify doing so in a thermal trace.

The radius-response problem still contains the full momentum stress \(P^{\mathsf T}\operatorname{Sym}(Dv)P\), the derivative \(v\cdot\nabla U_s^{\rm geom}\), and the Yukawa current. The scalar gradient estimate (3) and the form estimate (12) do not control their joint expectation. The [supercharge response route](supercharge-mass-response.md) supplies a complementary current formulation rather than an automatic consequence of these determinant bounds.
