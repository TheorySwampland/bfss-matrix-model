# Fixed-rank polynomial energy bound

Date: 2026-10-20. Batch: 062. Status: energy-dependence tracking for the actual inherited-threshold moment construction, followed by quantitative angular and total point-count consequences. The exponents are finite and deliberately unoptimized; no numerical constants or eigenvalue enclosure are supplied. The unit [ENTRY](../ENTRY.md) was read in full. The deductions await independent review.

The accepted inputs are the [inherited-threshold moment construction](fixed-rank-inherited-threshold-moment.md), its [weighted physical source](fixed-rank-weighted-current-source.md), the [hybrid source construction](fixed-rank-hybrid-current-source.md), and the [adaptive bounded current](fixed-rank-mellin-plateau-current.md). The new issue here is their dependence on the energy ceiling. No nonthreshold limiting absorption estimate, child spectral gap, or time-averaging argument is used.

## Result

Fix a finite rank \(n\ge2\), and put \(d_n=9(n^2-1)\). For every fixed \(s_*<5/2\), there are constants \(C_{n,s_*}\) and a finite exponent \(k_{n,s_*}\) such that

$$
\boxed{
H_n\psi=E\psi,\quad E\ge0,\quad 0\le s\le s_*
\quad\Longrightarrow\quad
\|\rho^s\psi\|^2
\le C_{n,s_*}(1+E)^{k_{n,s_*}}\|\psi\|^2,
\qquad \rho=\langle X\rangle.
}
\tag{1}
$$

All physical angular types, both fermion parities, zero energy, and every inherited threshold are included. There is no claim of control uniform in \(n\) or as \(s_*\uparrow5/2\).

In particular choose constants \(C_n\) and an integer \(k_n\ge4\) such that

$$
\|\rho^2\psi\|^2\le C_n(1+E)^{k_n}\|\psi\|^2.
\tag{2}
$$

The complete point multiplicity below a ceiling then obeys

$$
\boxed{
\dim\mathbf1_{[0,M]}(H_n)\mathcal H_{\mathrm p}(H_n)
\le C'_n(1+M)^{3d_nk_n/8}.
}
\tag{3}
$$

Here \(\mathcal H_{\mathrm p}\) is the closed span of the actual eigenvectors; the projection in (3) is restricted to that subspace. The full spectral projection onto \([0,M]\), including the continuum, is not finite rank.

For every ordinary Spin(9) type \(\lambda\) occurring in an eigenspace at \(E\),

$$
\boxed{
\lambda_1\le D_n+C''_n(1+E)^{3k_n/8}.
}
\tag{4}
$$

This applies also to the low-third-row sectors omitted by the sharper rank-three exterior construction. For positive energy the corresponding necessary condition holds for exact superspin, after enlarging \(D_n\) by the fixed Clifford shift.

These are polynomial upper bounds, not a positive lower count. They allow an empty, finite, or unbounded positive point spectrum. The sharper SU(3) exponent \(3/2\) on \(\lambda_3>4\) in [energy-scale angular exclusion](energy-scale-angular-exclusion.md) remains preferable on its stated region.

## Fixed parameter choice

Write

$$
L=1+M,\qquad 0\le E\le M.
\tag{5}
$$

Fix the rank and a compact interval of current degrees \(5\le p\le p_1<9\) before varying \(M\). The finite family of mass lists, partition charts, protected plateaus, refinement patches, and normal-coordinate margins is independent of \(M\). The adaptive current has a positive mass constant bounded below on this fixed degree interval.

Only finitely many derivatives, polynomial fast moments, nested collars, and padded momentum cutoffs occur in the source proof. Their orders depend on the rank and \(p_1\), not on \(M\). For a real exponent in a bounded interval, a factor \(L^\gamma\) can always be bounded by an integer power of \(L\). Thus it is sufficient to prove that every energy-dependent choice and estimate in that construction has a finite power bound.

The exterior onset can be chosen in the form

$$
R_0=A L^b
\tag{6}
$$

for fixed \(A\) and a finite integer \(b\ge1\). The purpose of allowing \(b\) to be larger than one is to pay all finite absorption conditions at once; no linear onset or optimal degree is asserted here.

## Transverse collar without an exponential energy loss

The only exponential ceiling dependence visible in the initial physical localization estimate is explicit. The proof of [transverse localization](transverse-eigenfunction-localization.md), equations (7)--(8), gives, with \(U=V_4/\rho\),

$$
\int (1+U)e^{2a_nU}|\zeta|^2
+\int \rho^{-1}e^{2a_nU}
\bigl(|\nabla\zeta|^2+V_4|\zeta|^2\bigr)
\le C_n L^{c_n}e^{C_nL}\|\zeta\|^2
\tag{7}
$$

for a finite exponent \(c_n\), uniformly over eigenvectors of energy at most \(M\). Increasing this polynomial factor is harmless. The second integral follows by returning to the same localized eigenvalue identity, whose remaining energy coefficient is at most \(L\).

On every exceptional fast or potential derivative collar used by the source construction, \(U\ge cR\) on its physical annulus. For each prescribed finite power \(j\), (7) therefore bounds the corresponding physical collar term by a constant times

$$
L^{c_n}e^{C_nL}R^j e^{-c'_nR}\|\zeta\|^2.
\tag{8}
$$

Choose \(A\) in (6) so that \(C_nL\le c'_nR/2\) for \(R\ge R_0\). The remaining factor \(R^j e^{-c'_nR/2}\) is summable over the dyadic exterior annuli, with a bound independent of \(M\). This works for every finite polynomial weight and derivative order selected before \(M\).

Equation (8) is applied before the fast projection, as in the original source proof. It does not assign exceptional-collar support to a nonlocal projected output. Regions with \(R<R_0\) are kept in the interior contribution and paid by powers of \(R_0\), rather than using the full exponential constant of (7) there.

This is why retaining the earlier bound \(C_{n,M}\lesssim e^{CM}\) as an undifferentiated global constant would lose the polynomial conclusion unnecessarily.

## Complement and source dependence

The remaining estimates have finite power dependence. Their actual mechanisms are as follows.

| Operation | Energy-dependent input | Control after (6) |
|---|---|---|
| Physical annular graph | \(q_n[\eta\zeta]=E\|\eta\zeta\|^2+\frac12\||\nabla\eta|\zeta\|^2\) | A factor \(L\), plus the collars controlled by (8) |
| Fast Hamiltonian compression | \(D_R\ge cR\), followed by \(D_R-E\) | Relative coercivity once \(R\ge C L\) |
| Minimal compressed charge | \(C_R\) with \(\|C_Rw\|\ge c\sqrt R\|w\|\), followed by \(C_R-q\), \(|q|\le\sqrt M\) | Closed-range inverse bounded to the form graph and by \(C R^{-1/2}\) to the Hilbert space |
| Cokernel trimming | A fixed number of nested cutoff commutators and the preceding inverse | A fixed product of powers of \(R\); no spectral spacing or inverse tail Gram |
| Macro momentum split | A cutoff above \(C\sqrt L\) and \(S^2\ge |p_y|^2/2\) | Uniform high-momentum inverse; the low-momentum derivative costs at most \(C\sqrt L\) |
| Charge partner | \(G=qF\), and the finite normalized-charge orbit | Factors of \(\sqrt L\); no inverse power of \(E\) |
| Complete child regularizer | \((1+K)^{-1}\) and \(S(1+K)^{-1}\), \(K\ge0\) | Fixed-weight bounds independent of a child energy ceiling |
| Coordinate and Gram comparison | Fixed narrow cones, Gaussian moments, finitely many coefficient derivatives | Fixed constants and finite powers of \(R\) |

The closed-range estimate in the third row follows directly from the triangle inequality and the complementary graph estimate: after \(R\ge C L\), subtracting \(q\) loses at most a fixed fraction of the lower bound for \(C_R\). The inverse is only taken on that closed range. No self-adjoint realization or surjectivity of the minimal compressed charge is added.

For the momentum row, take fixed smooth profiles in \(p/\sqrt L\), with a fixed separation between the low and high supports. Their finitely many derivatives and convolution moments have finite power bounds in \(L\). The separated multiplier estimate in the three padded equations is obtained by a fixed number of integrations by parts. Hence it introduces no exponential or unspecified compactness modulus.

The simultaneous active-child construction uses the same bounds for a finite orthogonal fast product. Its retained spectator remains complete. In particular there is no diagonalization into child eigenvalues and no small denominator from a child threshold.

Any local elliptic estimate needed for a finite derivative upgrade also has finite power dependence. On a ball of radius \(C R_0\), the matrix potential and each of its finitely many derivatives are bounded by powers of \(R_0\). The constant-coefficient Laplacian estimate with nested cutoffs bounds the local \(H^2\) norm by the local Hamiltonian norm plus these bounded lower-order coefficients times the Hilbert norm. Differentiating the equation a fixed number of times repeats this finite algebra. No quantitative unique-continuation estimate or analytic continuation is used. Likewise, derivatives of the finite normal Gram inverses are controlled by their uniform conic lower bounds and finitely many polynomial coefficient derivatives.

Every absorption in these steps has the form

$$
C L^\alpha R^{-\beta}\le\varepsilon,
\qquad \beta>0,
\tag{9}
$$

with fixed finite exponents, or the exponential estimate (8). A sufficiently large finite \(b\) and then \(A\) in (6) enforce all of them. The finite partition hierarchy is fixed before this choice. It does not acquire further levels as \(M\) grows.

Consequently the actual weighted source and reconstruction estimates can be written, for \(0\le a\le (p_1-5)/2\), as

$$
\mathfrak S_{n,M,a}^2
+\text{retained-row and complementary-current budgets}
\le C_{n,p_1}L^{b_{n,p_1}}M_a^2
\tag{10}
$$

after increasing one finite exponent \(b_{n,p_1}\). Here
\(M_a^2=\sum_I\|\rho^a\zeta_I\|^2\), with the singleton convention at zero. The weights and every source placement in (10) are those of the weighted source theorem. In particular only macro weights are placed on a completed nonlocal correction.

The interior cutoff terms also have finite power bounds. They involve finitely many coefficients of the current and its derivatives, evaluated at radii bounded by a fixed multiple of \(R_0\). Those coefficients have finite degree, uniformly in the outer bounded-current parameter. The local physical graph follows from the annular eigenvalue identity above; separating bosonic derivatives, if needed, costs the Yukawa bound \(C_nR_0\). Multipliers and local potential coefficients have polynomial growth. Thus these contributions are bounded by

$$
C_{n,p_1}L^\alpha R_0^\beta M_a^2
\le C_{n,p_1}L^{\alpha+b\beta}M_a^2
\tag{11}
$$

for fixed finite exponents. A current supported in a bounded macro ball but with an unrestricted child is paid by the complete product graph, not by declaring its support compact in all coordinates.

Equations (7)--(11) account for the ceiling dependence needed by the moment proof. No invocation of finite point multiplicity, a spectral averaging time, a boundary resolvent constant, or an eigenvalue separation occurs in this accounting.

## Polynomial moment bootstrap

The positive adaptive current is geometric and independent of \(M\). Its dual source estimate has a uniform positive constant for the chosen degree interval. Young's inequality with a fixed small fraction of that constant, (10), and the interior bound (11) therefore give a finite power version of the physical half-step:

$$
\boxed{
M_{a+1/2}^2
\le C_{n,p_1}L^{B_{n,p_1}}M_a^2,
\qquad p=5+2a\le p_1<9.
}
\tag{12}
$$

The bounded-current parameter is removed exactly as in the inherited-threshold moment proof. Its estimates are uniform before the limit, so no new ceiling dependence is introduced by monotone convergence.

Starting with \(M_0^2\le 2^{16}\|\psi\|^2\), apply (12) at

$$
a=0,\ \frac12,\ 1,\ \frac32.
\tag{13}
$$

The singleton zero-energy family satisfies the same bounds. This gives (2), with a finite exponent enlarged to an integer at least four. For \(2<s_*<5/2\), use the already proved exponent-two moment as input at \(a=s_*-1/2<2\), and apply one further half-step. Smaller exponents follow from \(\rho\ge1\), or from interpolation. This proves (1).

The argument establishes the existence of finite power exponents by a finite quantitative construction. It does not supply a short closed expression or numerical value for \(k_n\). Obtaining a useful numerical cutoff would require retaining the numerical geometric and source constants instead of replacing them by common finite powers.

## Ordinary angular cutoff

Let \(L=1+E\), normalize \(\psi\), and use (2). Interpolation gives

$$
\|\rho\psi\|^2\le C_nL^{k_n/2},
\qquad
\|\rho^{3/2}\psi\|^2\le C_nL^{3k_n/4}.
\tag{14}
$$

The physical IMS identity with a bounded truncation of \(\rho\), together with \(V_F\ge-C_n\rho\), gives after the closed limit

$$
\|\rho\nabla\psi\|^2
\le C_n\left[
L\|\rho\psi\|^2+\|\rho^{3/2}\psi\|^2+\|\psi\|^2
\right]
\le C_nL^{3k_n/4}.
\tag{15}
$$

The last inequality uses \(k_n\ge4\). This is an actual domain estimate; the angular derivatives below are therefore defined in \(L^2\).

The orbital rotation generators

$$
\mathcal L_{IJ}
=-i\sum_a(x_I^a\partial_{x_J^a}-x_J^a\partial_{x_I^a})
\tag{16}
$$

satisfy
\(\sum_{I<J}\|\mathcal L_{IJ}\psi\|^2
\le C\|\rho\nabla\psi\|^2\).
The total generators add fixed bounded fermionic matrices. On an ordinary type \(\lambda\), their Casimir is

$$
c_2(\lambda)=
\lambda_1(\lambda_1+7)+
\lambda_2(\lambda_2+5)+
\lambda_3(\lambda_3+3)+
\lambda_4(\lambda_4+1)
\ge\lambda_1^2.
\tag{17}
$$

The triangle inequality in the finite sum of generator norms, followed by (15), proves (4). Gauge restriction and a commuting conjugation-sign restriction do not alter this estimate.

For \(E>0\), the exact superspin decomposition has the fixed \(F_{256}\) Clifford factor. Its bounded highest-weight shifts transfer (4) to the superspin first row. This uses the actual reducing eigenspace decomposition and assigns no exact superspin to a spatially cut vector.

## Total point count

Set \(L=1+M\) and choose

$$
R=C_nL^{k_n/4}
\tag{18}
$$

with the fixed coefficient large enough that (2) implies
\(\|\mathbf1_{\{|X|>R\}}\psi\|^2\le1/64\)
for every normalized eigenvector with \(E\le M\). Let \(\chi_R=1\) on this ball, vanish outside the ball of radius \(2R\), and satisfy \(|\nabla\chi_R|\le C/R\).

The localized physical equation gives

$$
\|\nabla(\chi_R\psi)\|^2\le C_n(L+R).
\tag{19}
$$

Indeed the quartic potential is nonnegative, the Yukawa matrix is bounded below by \(-C_nR\) on this support, and the cutoff gradient contributes \(O(R^{-2})\). No separate global kinetic estimate is required here.

Let \(\Pi_P\) be the ambient Fourier projection onto \(|\xi|\le P\) in \(\mathbb R^{d_n}\), with

$$
P^2=64C_n(L+R).
\tag{20}
$$

By Plancherel and (19), the high-frequency mass of \(\chi_R\psi\) is at most \(1/64\). Thus the positive operator

$$
B=\chi_R\Pi_P\chi_R\otimes I_{F_n}
\tag{21}
$$

has expectation at least \(31/32\) on every such eigenvector. Its ambient trace is finite and equals

$$
\operatorname{Tr}B
=\frac{\dim F_n}{(2\pi)^{d_n}}
\left(\int_{\mathbb R^{d_n}}\chi_R(X)^2\,dX\right)
\operatorname{vol}\{\xi:|\xi|\le P\}
\le C_nR^{d_n}(L+R)^{d_n/2}.
\tag{22}
$$

For any finite orthonormal collection of these eigenvectors, positivity bounds the sum of their expectations by the ambient trace. It is unnecessary to assume a uniform moment estimate on arbitrary linear combinations belonging to different eigenvalues. Since \(k_n\ge4\), (18) has \(R\gtrsim L\). Equations (21)--(22) consequently give

$$
\#\{\text{vectors in the collection}\}
\le 2\operatorname{Tr}B
\le C_nL^{3d_nk_n/8}.
\tag{23}
$$

Taking the supremum over finite orthonormal collections proves (3), including multiplicities, the zero eigenspace, and all physical symmetry types. This trace argument can be made on the ambient space because a compression of a positive trace-class operator to the physical gauge-singlet space has no larger trace.

## Complete point-band projection

Let \(P_M^{\mathrm p}\) be the finite-rank projection counted in (3), and let
\(\mathcal H_s\) have norm \(\|\rho^su\|\), with the usual dual completion for negative \(s\). For each fixed \(s<5/2\), equations (1) and (3) give finite constants and an exponent \(b_{n,s}\) such that

$$
\boxed{
\|P_M^{\mathrm p}\|_{\mathcal H_{-s}\to\mathcal H_s}
\le C_{n,s}(1+M)^{b_{n,s}}.
}
\tag{24}
$$

To see this without treating a mixed-energy vector as an eigenvector, take an orthonormal eigenbasis \((\psi_j)_{j=1}^{N(M)}\) of this point band. Then

$$
\|\rho^sP_M^{\mathrm p}\|^2
\le\sum_{j=1}^{N(M)}\|\rho^s\psi_j\|^2
\le C_{n,s}N(M)(1+M)^{k_{n,s}},
\tag{25}
$$

where \(k_{n,s}\) is any exponent supplied by (1). The sandwiched extension is
\(\rho^sP_M^{\mathrm p}\rho^s
=(\rho^sP_M^{\mathrm p})(\rho^sP_M^{\mathrm p})^*\).
This proves (24), for example with
\(b_{n,s}=k_{n,s}+3d_nk_n/8\).

Thus complete positive point bands, rather than a selected finite list separated from thresholds, can be used as weighted finite-rank corrections with polynomial ceiling bounds. This supplies no rate for averaging a compact operator on the remaining continuous spectrum.

The new [threshold flow regularity](fixed-rank-threshold-flow-regularity.md) has the same polynomial consequence. For every fixed \(0<\delta<2/3\), there is a finite exponent \(b'_{n,\delta}\) such that

$$
\boxed{
\|\langle G_n\rangle^{1+\delta}P_M^{\mathrm p}\|
+\|P_M^{\mathrm p}\|_{C^{1,\delta}(G_n)}
\le C_{n,\delta}(1+M)^{b'_{n,\delta}}.
}
\tag{26}
$$

Indeed that proof uses a finite choice of moments below \(5/2\), charge partners with norm at most \(\sqrt M\), fixed charge-commutator graph bounds, weighted kinetic estimates, and one fixed fractional integral. Its spatial truncation optimization raises these quantities to fixed powers. Equation (1) therefore makes every per-eigenvector bound polynomial. Sum the squared norms over the eigenbasis as in (25), use (3), and then apply the finite-rank Hölder-commutator estimate of that note. This proves (26) without a uniform estimate on an arbitrary mixed-energy vector being assumed at the start.

## Spectral scope

The new content is polynomial ceiling dependence for the complete physical point subspace, obtained without threshold distances. It produces a finite angular search region and a polynomial upper bound on its total point multiplicity at every fixed rank.

No positive eigenstate, nonzero asymptotic counting coefficient, or upper endpoint for the positive point spectrum follows. Polynomial upper growth is compatible with the original assertion of unbounded positive point spectrum and with its negation. The full assertion remains unresolved.
