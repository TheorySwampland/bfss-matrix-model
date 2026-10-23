# Survivor normal Yukawa variance

Date: 2026-10-23. Batch: 082. The [entry](../ENTRY.md) was read in full. The new [coherent excitation inequality](anisotropic-survivor-coherent-excitation.md) requires control of the actual normal Yukawa interaction before it can constrain an interacting quantum tube. This note computes that interaction on the leading physical fast vacuum. Its squared norm is exactly $192/m$, uniformly in the entire neutral fermion state. The first massive dressing has squared norm $48/m^3$.

These are local fast-fiber statements for the actual SU(3) Yukawa coefficient. They show why the tiny classical off-block coefficient $u$ cannot stand in for quantum normal fluctuations. The corresponding absolute Duhamel budget grows over the survivor's exponentially long crossing windows. The calculation does not prove actual secular growth, a long-time force, or a BFSS spectral statement.

The [full bosonic normal calculation](anisotropic-survivor-full-bosonic-normal.md), [fermion block](anisotropic-survivor-fermion-mixing.md), and [odd crossing](anisotropic-survivor-fast-polarization.md) supply the normalization and accepted geometric inputs. Their earlier calculations are not repeated. The finite color contraction is also recovered by [the exact symbolic script](survivor-normal-yukawa-variance.py), with [its output](survivor-normal-yukawa-variance.txt).

Provenance clarification, batch 083: the earlier [binary vacuum coefficient](binary-vacuum-coefficient.md) already records the scalar-point variance $192/r$, the quartic coefficient $42/r^2$, and the virtual Yukawa coefficient $-96/r^2$ at its unit semiclassical normalization. It also supplies the missing Born–Huang contribution $54/r^2$ and zero net gauge/density coefficient, giving complete static cancellation at the scalar child point. Thus the present color calculation recovers known coefficients; its use here is the neutral-state-independent contraction and the actual survivor-window source budget. With $m=r$ and unit Planck parameter the coefficients agree. The different nonunit semiclassical conventions must not be identified without rescaling. The earlier static result does not provide the noncommuting-child dynamical normal form needed at the end of this note.

## Normalized binary fast fiber

Use the trace-normalized Hermitian color basis. Let $\mathfrak n=\mathfrak{su}(2)\oplus\mathbb RE$ be the four-dimensional neutral space for the $2+1$ block, and let $\mathfrak f=\mathfrak n^\perp$ be its four-dimensional real off-block complement. Here

$$
E=\frac1{\sqrt3}\operatorname{diag}(1,1,-2),
\qquad X_5=eE,
\qquad m=\sqrt3e>0.
\tag{1}
$$

The displayed $E$ has squared trace norm two, as in the survivor convention. An orthonormal basis for $\mathfrak f$ consists of

$$
t_{j,S}=\frac{E_{j3}+E_{3j}}{\sqrt2},
\qquad
t_{j,A}=\frac{-i(E_{j3}-E_{3j})}{\sqrt2},
\qquad j=1,2.
\tag{2}
$$

Let $N,F$ denote the neutral and fast projectors on the Majorana one-particle space, including the sixteen spin components. Both have rank 64. On the fast block put

$$
Q=\Gamma_5\operatorname{ad}(E)/\sqrt3,
\qquad Q^2=F.
\tag{3}
$$

At the commuting binary reference the fast one-particle Hamiltonian is $mQ$. Its irreducible fast Fock representation contains 32 complex modes. Let $\Omega_F$ be its ground vector. Its energy is $-16m$; the complete physical fast bosonic ground energy is $16m$.

The 32 physical real fast bosonic coordinates in the leading transverse slice are

$$
Y_I=\sum_{a=1}^4y_{Ia}t^a,
\qquad I\in\{1,2,3,4,6,7,8,9\},
\qquad Y_5=0.
\tag{4}
$$

Each has the oscillator Hamiltonian $(-\partial_y^2+m^2y^2)/2$. Their normalized joint ground $\Omega_B$ has

$$
\langle y_{Ia}y_{Jb}\rangle_{\Omega_B}
=\frac{\delta_{IJ}\delta_{ab}}{2m}.
\tag{5}
$$

There is no omission of a longitudinal physical oscillator: $Y_5$ is the heavy color-gauge direction at this reference. The residual U(1) acts on the off-block modes. Both $\Omega_B$ and $\Omega_F$ have zero residual charge, with the symmetric fermion convention $N_F-16$.

## Actual linear Yukawa coefficient

The Yukawa Hamiltonian is linear in the coordinates. Its exact part linear in (4) is

$$
V_Y=\sum_{I\ne5}\sum_{a=1}^4 y_{Ia}\,\widehat M_{Ia},
\qquad
M_{Ia}=\Gamma_I\operatorname{ad}(t^a),
\qquad
\widehat M=\frac12\psi^{\mathsf T}M\psi.
\tag{6}
$$

The Majoranas obey $\{\psi_\alpha,\psi_\beta\}=\delta_{\alpha\beta}$. In an orthonormal Hermitian color basis, $M$ is purely imaginary Hermitian and antisymmetric under ordinary transpose. Equation (6) uses the same one-particle lift convention as the accepted ground energy. Reversing the common one-particle sign leaves every norm and quadratic coefficient below unchanged.

Color parity gives $NM_{Ia}N=FM_{Ia}F=0$. Write the fast and neutral Majoranas as $\chi,\eta$ and put $K_{Ia}=FM_{Ia}N$. Then

$$
\widehat M_{Ia}=\chi^{\mathsf T}K_{Ia}\eta.
\tag{7}
$$

The ground covariance in this real fast basis is

$$
C_F=\langle\Omega_F,\chi\chi^{\mathsf T}\Omega_F\rangle
=\frac12(F+Q).
\tag{8}
$$

For example, one positive-frequency pair with Hamiltonian $im\chi_1\chi_2$ has $\langle\chi_1\chi_2\rangle=i/2$, fixing the sign in (8). The opposite lift convention changes the sign of the polarized term, which will cancel.

Anticommuting the neutral Majoranas past the second fast factor in (7) gives the exact operator identity on the neutral Fock space

$$
\langle\Omega_F,\widehat M_{Ia}^{\,2}\Omega_F\rangle_F
=\eta^{\mathsf T}NM_{Ia}F C_F FM_{Ia}N\eta.
\tag{9}
$$

Thus the required variance is not inferred from an expectation in a selected neutral vacuum. It is a finite operator contraction acting on every neutral vector.

## Two color identities

The unpolarized color operator is

$$
S=\sum_{a=1}^4N\operatorname{ad}(t^a)^2N
=2P_{\mathfrak{su}(2)}+6P_E,
\qquad \operatorname{tr}_{\mathfrak n}S=12.
\tag{10}
$$

A direct derivation takes a neutral traceless block $Z=\operatorname{diag}(A,z)$, with $\operatorname{tr}A+z=0$. Summing the two Hermitian generators for each off-block pair in (2) gives

$$
\sum_a[t^a,[t^a,Z]]
=\operatorname{diag}(2A-2zI_2,6z).
\tag{11}
$$

This acts by two on traceless child blocks and by six on the center direction.

The polarized color operator vanishes on the same neutral space:

$$
\boxed{
\sum_aN\operatorname{ad}(t^a)
\frac{\operatorname{ad}(E)}{\sqrt3}
\operatorname{ad}(t^a)N=0.
}
\tag{12}
$$

For $Z\in\mathfrak n$, $[E,Z]=0$, so the middle adjoint can be commuted to $[E,t^a]$. In each pair (2), $[E,t_{j,S}]=i\sqrt3t_{j,A}$ and $[E,t_{j,A}]=-i\sqrt3t_{j,S}$. Their sum is $i\sqrt3\operatorname{ad}([t_{j,S},t_{j,A}])$. Summing both pairs gives $-3\operatorname{ad}(E)$, which vanishes on $\mathfrak n$. Dividing by $\sqrt3$ proves (12).

For $I\ne5$, $\Gamma_I\Gamma_5\Gamma_I=-\Gamma_5$. Consequently (12) cancels the entire $Q$ term in the sum of (9), before any choice of neutral state. The remaining matrix is real symmetric. Its contraction with $\eta_\alpha\eta_\beta$ equals one half its ordinary trace by the Clifford relations. Since $\Gamma_I^2=1$,

$$
\begin{aligned}
\sum_{I\ne5,a}\operatorname{Tr}_N
(NM_{Ia}FM_{Ia}N)&=8\cdot16\cdot12=1536,\\
\sum_{I\ne5,a}
\langle\Omega_F,\widehat M_{Ia}^{\,2}\Omega_F\rangle_F
&=\frac{1536}{4}I_N=384I_N.
\end{aligned}
\tag{13}
$$

The two factors of one half come from the unpolarized covariance (8) and the symmetric neutral Clifford contraction. The companion symbolic calculation computes precisely (10) and (12); it never allocates the full Fock space.

## Uniform vacuum variance and dressing

Let $\xi$ be any neutral Fock vector, possibly entangled with an additional spectator Hilbert space. Equations (5), (6) and (13) give

$$
\boxed{
\|V_Y(\Omega_B\otimes\Omega_F\otimes\xi)\|^2
=\frac{192}{m}\|\xi\|^2.
}
\tag{14}
$$

The same equality holds after taking an arbitrary neutral density matrix. All means linear in $y$ vanish. No neutral fermion polarization or residual charge choice removes this leading coupling. The sum in (6) is invariant under the residual color group, so the result is compatible with its invariant subspace. A full global gauge-singlet wavefunction is not constructed by this fiber calculation.

Let $H_{\rm fast}^{(0)}$ be the complete leading supersymmetric fast oscillator, with ground energy zero after its actual boson–fermion cancellation. Acting on the displayed ground space, $V_Y$ creates exactly one fast boson and one charged fermion excitation; the neutral Majorana carries no leading fast energy. Hence

$$
H_{\rm fast}^{(0)}V_Y\Omega=2mV_Y\Omega,
\qquad \Omega=\Omega_B\otimes\Omega_F\otimes\xi.
\tag{15}
$$

The first massive correction and the isolated quadratic Schur coefficient are therefore exact:

$$
\boxed{
\|(H_{\rm fast}^{(0)})^{-1}V_Y\Omega\|^2
=\frac{48}{m^3}\|\xi\|^2,
\qquad
-\langle\Omega,V_Y(H_{\rm fast}^{(0)})^{-1}V_Y\Omega\rangle
=-\frac{96}{m^2}\|\xi\|^2.
}
\tag{16}
$$

The inverse is taken only on the positive fast range in (15). No inverse on the neutral zero space appears. The last expression is the contribution of this Yukawa term alone; it is not an effective BFSS potential. Bosonic nonlinear terms, gauge reduction and kinetic variation can contribute at the same order and must remain in a complete Schur calculation.

The purely fast quartic term already gives a concrete same-order contribution. On the slice (4),

$$
V_{4,\rm fast}=\frac14\sum_{I,J\ne5}\|[Y_I,Y_J]\|_{\rm HS}^2.
\tag{16a}
$$

Each $\operatorname{ad}(t^a)$ interchanges $\mathfrak n$ and $\mathfrak f$, so its two diagonal square blocks have equal trace. Equation (10) therefore gives $\sum_{a,b\in\mathfrak f}\|[t^a,t^b]\|_{\rm HS}^2=12$. Distinct spatial Gaussians are independent, and the eight equal-index commutators vanish identically. Thus

$$
\boxed{
\langle\Omega_B,V_{4,\rm fast}\Omega_B\rangle
=\frac14\,(8\cdot7)\,\frac{12}{4m^2}
=\frac{42}{m^2}.
}
\tag{16b}
$$

Combining only (16) and (16b) would give $-54/m^2$. That incomplete sum is still not an effective potential: the horizontal kinetic operator, its density and slow/neutral derivatives have not been included in this calculation. At the scalar child point the earlier binary-vacuum calculation supplies their net $+54/m^2$, so the full static coefficient vanishes there. Its extension to the actual moving noncommuting child remains separate. Equation (16b) quantifies one of the terms that an analysis based only on the central fermion matrix would miss.

The dressed vector $\Omega-(2m)^{-1}V_Y\Omega$ differs from the ground product by only $O(m^{-3/2})$, but that small correction is essential to cancel the $O(m^{-1/2})$ off-diagonal Hamiltonian action. Small distance from a vacuum product does not justify dropping its interaction source.

## Relation to the actual survivor slice

Along the accepted survivor, $w$ remains bounded and $u$ is exponentially small on the late flights. In the same charged block, the reference central matrix is $mQ+wA_F$. Its positive/negative projections differ from those of $mQ$ by $O(m^{-1})$ in norm, uniformly through the child zeros. Thus replacing $\Omega_F$ in (14) by its actual reference instantaneous fast ground changes the bounded fermionic contraction by $O(m^{-1})$. With the bosonic covariance (5), the squared norm becomes

$$
\frac{192}{m}\|\xi\|^2+O(m^{-2})\|\xi\|^2,
\tag{17}
$$

uniformly in $\xi$. The full actual fast spectral cluster is related by a further rotation $I+O(|u|/m)$, using its gap of order $m$ from the neutral cluster.

The leading transverse slice also agrees to the required order with the physical heavy horizontal slice. At $u=0$, the accepted Gauss reduction imposes

$$
w(\sigma_2y_3+\sigma_3y_4)+my_5=0.
\tag{18}
$$

It gives $y_5=O(m^{-1})(y_3,y_4)$ and a center metric differing from the leading transverse metric by $O(m^{-2})$. Substitution in the actual Yukawa coefficient adds $O(m^{-1})$ to its bounded linear matrices. The physical fast covariance has the same leading $1/(2m)$ coefficient, since all its frequencies equal $m+O(m^{-1})$. These changes preserve (17). Cutting the Gaussian off at any fixed small transverse radius gives only exponentially small covariance errors. The statement is a local fast-slice asymptotic; it does not estimate the full nonlinear gauge-slice Hamiltonian on a propagated state.

## Crossing budget

The accepted odd-resonance window has

$$
m(t)\asymp n,
\qquad \Delta t_n\asymp\gamma_n^{-1},
\qquad \gamma_n\asymp e^{-\pi n}.
\tag{19}
$$

For any normalized family of the instantaneous product states just described, regardless of its neutral fermion evolution, (14)–(17) imply

$$
\boxed{
\int_{t_{n,-}}^{t_{n,+}}\|V_Y\Omega(t)\|\,dt
\asymp\frac1{\sqrt n\,\gamma_n}\longrightarrow\infty.
}
\tag{20}
$$

This differs sharply from the accepted classical central perturbation $uV$, whose integrated norm on the same window is $O(\gamma_n/\sqrt n)$. The normal Yukawa term is part of the original operator and is not multiplied by that tiny scalar $u$.

Equation (20) is an absolute source budget. It does not prove that an actual transition accumulates with that magnitude: fast oscillation and the massive dressing in (16) can cancel Hamiltonian action. It proves that the simple product approximation cannot justify a small Duhamel error by the absolute norm of the omitted normal Yukawa term. Even a residual bounded by a fixed inverse power $m^{-p}$ would require further oscillatory information to control its integral on a window of duration $\gamma_n^{-1}$.

With a bookkeeping Planck constant restored, the fast covariance is $\hbar/(2m)$ and the quadratic fermion lift is multiplied by $\hbar$. Then (14) becomes $192\hbar^3/m$, the dressing norm squared is $48\hbar/m^3$, and the isolated Schur term is $-96\hbar^2/m^2$. Dividing the source integral by $\hbar$ gives order $\sqrt\hbar/(\sqrt n\gamma_n)$, still unbounded for every fixed positive $\hbar$. The original specified BFSS operator uses $\hbar=1$.

## Consequence

The actual normal interaction already has a strictly positive, neutral-state-independent variance on the simplest fast ground fiber. Its polynomially small dressing is much larger than the exponentially small resonance width as $n\to\infty$. This comparison means that polynomial approximation errors do not resolve that width; it does not assert that the isolated scalar term in (16) changes a physical gap or force.

The new coefficient gives an explicit target for a complete bosonic/fermionic dynamical normal form. Such a construction must retain the fast virtual excitation in (15), the normal Yukawa variation, all same-order bosonic and gauge terms, and their evolution through the actual long window. The coherent excitation theorem remains a rigorous constraint on the prescribed central fermion equation, but its required small nonlinear defect cannot be supplied by treating the quantum fast vacuum as an uncoupled product. No bounded-energy interacting tube or spectral exclusion is established here. The new deductions await independent review.
