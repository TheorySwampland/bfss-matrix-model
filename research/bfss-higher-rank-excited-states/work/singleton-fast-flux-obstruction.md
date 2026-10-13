# Singleton fast flux obstruction

Date: 2026-10-14. Batch 033. Status: direct pair-vacuum calculation, a frozen Schur-symbol calculation, and an exact free-flux obstruction for the algebraically continued angular coefficient. Not independently reviewed. The unit [entry](../ENTRY.md) was read in full. No absence theorem for actual positive eigenvalues is asserted.

## Result

The actual scalar-center fast vacuum has a more specific collision singularity than the abstract finite-order bounds used in [rank-five radiation structure](rank-five-radiation-structure.md). For a pair separation \(d_{ab}=c_a-c_b\), its quantum metric is

$$
\|\nabla_{\dot d_{ab}}\chi_{ab}\|^2
=2\frac{|\dot d_{ab}|^2}{|d_{ab}|^2}.
\tag{1}
$$

The derivative is orthogonal to the vacuum and belongs exactly to the neutral fast eigenspace of energy \(2|d_{ab}|\). Consequently the vacuum-derivative part of the frozen kinetic Schur symbol, with the slow kinetic energy retained in the inverse, is

$$
\boxed{
k_E^{\mathrm{der}}(c,\xi)
=-\sum_{a<b}
\frac{2|\xi_a-\xi_b|^2}
{|d_{ab}|^2\bigl(2|d_{ab}|+|\xi|^2/2-E\bigr)}.
}
\tag{2}
$$

This is an actual constituent of the leading singleton reduction, not the complete BFSS effective interaction. In particular, it is not legitimate to keep this negative term and omit the other terms that participate in supersymmetric cancellation.

Three conclusions follow.

* Replacing the complementary inverse by the pointwise fast inverse is a low-momentum expansion. Even the constituent (2) changes differential order when the slow momentum exceeds the square root of the fast gap. The full moving-slice Schur operator has additional principal metric terms and is not thereby proved to have angular order zero.
* The algebraic continuation of the explicitly occurring inverse-square angular coefficient is unbounded in the free radiation norm on every nonzero physical fixed Spin(9) type. This is a theorem for the globally defined angular multiplier. The domain-valid singleton reconstruction stops before the collision layer, so this is not automatically an unboundedness theorem for a physical constituent with a fixed regular-cone cutoff.
* Uniform elimination ends at a pair-collision layer where \(|d_{ab}|=O(1)\), or normalized angular distance \(O(r^{-1})\). An exact tail-vanishing argument must include the neighboring cluster face and its reconstruction. Neither ordinary angular analyticity on regular patches nor the polynomial smallness of a regular-cone Schur form supplies that missing endpoint statement.

These conclusions narrow the available route. They do not prove that the full actual radiation map has a kernel, and they do not disprove a Rellich theorem using the full coupled operator.

## Pair calculation

Use the trace metric on centered coordinates

$$
\sum_a c_a=0,\qquad
|\xi|^2=\sum_a|\xi_a|^2,\qquad
\sum_a\xi_a=0.
$$

The accepted [fast-analysis source](../input/openai/threshold-bound-state/sections/04-fast-analysis.tex), under “The oscillator at scalar centers” and “A compatible phase,” gives one neutral ground factor per real color root plane. Put \(\rho=|d|\) and \(n=d/\rho\). On the intrinsic transverse fiber \(n^\perp\otimes\mathbb R^2\), of real dimension sixteen, its bosonic part is

$$
\phi_\rho(Y)=\left(\frac{\rho}{\pi}\right)^4
\exp(-\rho|Y|^2/2).
\tag{3}
$$

Use the natural metric connection on the transverse bundle and a fixed ambient spatial Clifford basis. The source's equivariant fermionic ground section has zero Berry form. The positive Gaussian has zero Berry form as well.

For radial variation,

$$
\partial_\rho\phi_\rho
=\left(\frac4\rho-\frac{|Y|^2}{2}\right)\phi_\rho,
\qquad
\langle\phi_\rho,\partial_\rho\phi_\rho\rangle=0.
$$

Under the Gaussian probability density \(|\phi_\rho|^2\), the variable \(\rho|Y|^2\) has mean eight and variance eight. Therefore

$$
\|\partial_\rho\phi_\rho\|^2=\frac2{\rho^2}.
\tag{4}
$$

It is a pure two-boson excitation: the constant in its displayed polynomial removes the vacuum component.

For directional variation, let

$$
P_-(n)=\frac{1-n_i\gamma^i}{2}
$$

be the rank-eight occupied one-particle fermion projector in the color-complex polarization. For a tangent vector \(\dot n\), differentiation of the filled Slater determinant gives

$$
\|\nabla_{\dot n}\Omega(n)\|^2
=\operatorname{tr}\bigl(P_-(\dot P_-)^2\bigr)
=\frac14\operatorname{tr}(P_-)|\dot n|^2
=2|\dot n|^2.
\tag{5}
$$

The first equality is elementary: in an orthonormal occupied frame, the part of each differentiated occupied vector in the unoccupied space produces one mutually orthogonal particle-hole state; summing their squared coefficients gives the trace. The occupied-to-unoccupied transition costs two fermion excitation units, so this derivative also has fast energy \(2\rho\). It remains color neutral. The radial bosonic and directional fermionic derivatives are orthogonal. Since

$$
\frac{|\dot d|^2}{\rho^2}
=\frac{\dot\rho^2}{\rho^2}+|\dot n|^2,
$$

equations (4)–(5) prove (1), including its exact excitation energy.

For the product vacuum \(\chi(c)=\bigotimes_{a<b}\chi_{ab}(d_{ab})\), derivatives of different factors are orthogonal. Hence its quantum metric is the scalar slow-fiber endomorphism

$$
g_c(v,w)=
2\sum_{a<b}
\frac{(v_a-v_b)\cdot(w_a-w_b)}{|d_{ab}|^2}.
\tag{6}
$$

The familiar derivative Born–Huang term of the bare slow kinetic energy is one half of its metric trace. The map \(v\mapsto v_a-v_b\) has nine singular values \(\sqrt2\) on the centered trace-metric space. Thus

$$
\frac12\operatorname{tr}g_c
=18\sum_{a<b}|d_{ab}|^{-2}.
\tag{7}
$$

Equation (7) is the contribution from differentiating the product section in the normalized leading kinetic energy. It is not the complete diagonal compression of the physical Hamiltonian: the exact density, gauge-orbit terms, and virtual fast terms must also be included.

## Exact elimination and frozen symbol

For a domain-preserving isometric fast embedding \(J\), put \(P=JJ^*\) and \(Q=1-P\). In a specified exterior or Dirichlet tube where the actual complementary form operator \(L=QHQ\) has \(L-E>0\), exact form elimination gives

$$
F_E=J^*(H-E)J-B^*(L-E)^{-1}B,
\qquad B=QHJ.
\tag{8}
$$

Products in (8) are interpreted through the complementary form and its antidual. This is the same completion-of-the-square identity as [global exterior Feshbach reduction](global-exterior-feshbach.md#exact-exterior-form-and-reconstruction). The identity is exact once the domain and inverse are supplied. That cited global construction is for its stated SU(3) retained space; it is not a previously established global rank-five construction.

The principal product kinetic energy \(-\Delta_c/2+H_f(c)\) contains the off-diagonal term

$$
B_{\mathrm{der}}f
=-\sum_j(\nabla_j\chi)\partial_jf
$$

and a zeroth-order second-derivative term. Freeze the center and take a real slow covector \(\xi\). Keeping the slow principal kinetic energy in the complementary inverse gives

$$
-\left\langle
\sum_j\xi_j\nabla_j\chi,\,
\bigl(H_f(c)+|\xi|^2/2-E\bigr)^{-1}
\sum_j\xi_j\nabla_j\chi
\right\rangle.
\tag{9}
$$

The orthogonal pair decomposition and the exact energy in (1) evaluate (9) as (2). Thus its nonlocal denominator is determined, rather than inferred from a gap estimate alone.

If \(|\xi|^2+E\ll d_{\min}:=\min_{a<b}|d_{ab}|\), expansion of (2) gives

$$
k_E^{\mathrm{der}}(c,\xi)
=-\sum_{a<b}\frac{|\xi_a-\xi_b|^2}{|d_{ab}|^3}
+O\!\left(
\sum_{a<b}
\frac{|\xi_a-\xi_b|^2(|\xi|^2+E)}{|d_{ab}|^4}
\right).
\tag{10}
$$

In contrast, as \(|\xi|\to\infty\) at fixed regular \(c\),

$$
k_E^{\mathrm{der}}(c,\xi)
=-4\sum_{a<b}
\frac{|\xi_a-\xi_b|^2}{|d_{ab}|^2|\xi|^2}
+O_c(|\xi|^{-2}).
\tag{11}
$$

The derivative constituent is order two only in its low-momentum expansion and order zero at high real momentum.

For angular covectors on \(c=r\omega\), write \(\xi=\eta^\sharp/r\) and \(|d_{ab}|=r\delta_{ab}\). Equation (10) has scale

$$
r^{-5}\delta_{ab}^{-3}|\eta_a-\eta_b|^2,
\tag{12}
$$

against the free angular kinetic scale \(r^{-2}|\eta|^2\). Its relative coefficient is \(r^{-3}\delta_{ab}^{-3}=|d_{ab}|^{-3}\). The real-symbol crossover in (2) is

$$
|\eta|\asymp r^{3/2}\delta_{ab}^{1/2}.
\tag{13}
$$

This is not a uniform estimate on high-degree outgoing Hankel solutions. Their radial momentum in the forbidden region is imaginary, and the radial and angular kinetic contributions can cancel in the total characteristic equation. A real-covector symbol calculation cannot silently be substituted for that boundary-to-infinity propagation problem.

There is a second reason not to label the full effective operator by (11). Actual moving-slice coefficients also multiply slow derivatives. In the charge they include the fast-linear slow-derivative class of physical size \(r^{-3/2}t\,p_c\), as recorded in the exact slice remainder and [weighted covariant charge defect](weighted-covariant-charge-defect.md). Squaring produces principal slow metric blocks. At high slow momentum their Schur contribution can retain differential order two. The available finite-order estimates control a small relative slow form, not an angularly smoothing exact interaction. Moreover, the scalar contribution (7), the derivative contribution (9), and the interaction terms must be combined before assessing supersymmetric cancellation. The SU(3) [local Schur comparison](threshold-local-schur-comparison.md) demonstrates why separately retaining such terms can give the wrong inverse-square answer. It does not supply the full rank-five expansion or identify its first nonzero coefficient.

## Collision endpoint

The singularity in (1) is intrinsic and is not a poor phase convention. Even along a fixed pair direction,

$$
\langle\phi_\rho,\phi_\sigma\rangle
=\left(\frac{2\sqrt{\rho\sigma}}{\rho+\sigma}\right)^8.
\tag{14}
$$

As \(\rho\downarrow0\), the normalized Gaussian spreads to infinity in its sixteen fast coordinates and tends weakly to zero. It has no strong limit of norm one. Consequently the vacuum line has no norm-continuous extension as a line in that fixed fast Hilbert space through the pair collision. Its derivative norm diverges as \(\rho^{-1}\), while the complementary oscillator gap closes as \(\rho\).

The oscillator width is \(\rho^{-1/2}\); the separation defining the singleton geometry is \(\rho\). Their ratio is

$$
\rho^{-3/2}.
\tag{15}
$$

Thus the regular singleton expansion requires \(\rho\gg1\). At radius \(r\), its collision transition is \(\delta_{ab}\asymp r^{-1}\), not a fixed angular distance. Holding a regular cone \(\delta_{ab}\ge\delta_0>0\) fixed avoids this transition, but gives constants depending on \(\delta_0\). Enlarging to a region \(d_{\min}\ge r^\alpha\), \(0<\alpha<1\), keeps the fast gap growing and the low-momentum coefficient in (10) bounded by \(O(r^{-3\alpha})\), while leaving a substantial neighboring cluster region.

In the frozen two-quanta sector the slow resolvent mass is comparable to \(\sqrt{\rho}\), so its physical propagation length is \(\rho^{-1/2}\). A separation of order \(\rho\) is exponentially large in these units, with scale \(\rho^{3/2}\). This calculation explains why collision-face data can produce very small regular-cone tails without being identically zero. It is only a frozen scale calculation; proving the corresponding global Agmon bound for the exact rank-five reconstruction requires its own compatible domain and localization estimates.

The endpoint problem is therefore concrete: at the collision layer, the disappearing pair oscillator must be replaced by the nonabelian child subsystem. A scalar singleton trace is not a boundary condition for that child system.

## Relative radiation obstruction

Let \(T_0\) be the exact free singleton boundary radiation operator at fixed \(E>0\) and \(r=R\), with singular values

$$
s_\ell=\frac1{\sqrt{\pi R}|H^{(1)}_{\ell+17}(\sqrt{2E}R)|}
=\exp[-\ell\log\ell+O_{E,R}(\ell)].
\tag{16}
$$

Use the free-flux norm \(\|b\|_{\mathrm{fl}}=\|T_0b\|\). On the angular sphere define

$$
M(\omega)=\sum_{a<b}|\omega_a-\omega_b|^{-2}.
\tag{17}
$$

This is the invariant coefficient in (7), up to its radial factor, continued by its algebraic formula to the entire noncollision angular sphere. It commutes with the physical Weyl action and Spin(9). Its use here must be distinguished from a domain-valid global physical singleton reconstruction: the latter is available only away from the collision layer discussed above. The following theorem concerns this continued multiplier on the exact free Cartan angular space.

**Claim.** On every nonzero physical fixed ordinary type \(\mathcal A_\lambda\), multiplication by \(M\), initially applied to finite angular harmonic vectors, is unbounded in \(\|\cdot\|_{\mathrm{fl}}\).

Choose a unit physical homogeneous harmonic vector \(p\) of degree \(d\) and type \(\lambda\). Such a vector exists by the [previous singleton construction](rank-five-radiation-structure.md#exact-harmonic-ladder). The product \(Mp\) belongs to \(L^2(S^{35})\): a pair collision has codimension nine, and its inverse-square singularity is square integrable.

However, \(Mp\) is not smooth. To see why the seed cannot accidentally remove the singularity, choose mass-normalized pair coordinates \(x=(c_a-c_b)/\sqrt2\in\mathbb R^9\) and complementary centered coordinates \(z\in\mathbb R^{27}\). A nonzero harmonic polynomial \(p(x,z)\) cannot be divisible by \(|x|^2\). Indeed its lowest nonzero degree in \(x\) is harmonic in \(x\), because no \(\Delta_z\) term can cancel its lowest \(\Delta_x\) degree. A nonzero \(x\)-harmonic polynomial cannot be divisible by \(|x|^2\), by the elementary Fischer decomposition. Hence \(p/|x|^2\) has a finite-order nonsmooth germ at generic points of that collision. The other summands of \(M\) are smooth there and cannot remove it.

Let \(\Pi_\ell\) be full spherical harmonic projection and set

$$
b_\ell=\frac{\Pi_\ell(Mp)}{\|\Pi_\ell(Mp)\|}
\quad\text{whenever }\Pi_\ell(Mp)\ne0.
\tag{18}
$$

These are unit physical vectors of the same ordinary type. Nonsmoothness implies that \(c_\ell:=\|\Pi_\ell(Mp)\|\) is not rapidly decreasing; therefore there are an \(m<\infty\) and an unbounded subsequence on which \(c_\ell\ge\ell^{-m}\). Since \(M\) is real,

$$
\langle p,Mb_\ell\rangle
=\langle Mp,b_\ell\rangle=c_\ell.
$$

The degree-\(d\) component of \(Mb_\ell\) consequently has norm at least \(c_\ell\). It follows that

$$
\frac{\|T_0Mb_\ell\|}{\|T_0b_\ell\|}
\ge\frac{s_dc_\ell}{s_\ell}
\longrightarrow\infty
\tag{19}
$$

on that subsequence. This proves the claim with the free Cartan physical covariance conditions preserved.

For an explicit single-pair rate, put \(t=|x|^2\) on \(S^{35}\). Rotation-invariant pair functions have measure proportional to

$$
t^{7/2}(1-t)^{25/2}\,dt.
$$

The degree-\(2n\) angular functions in this scalar subspace are Jacobi polynomials \(P_n^{(a,b)}(1-2t)\), with \(a=7/2\), \(b=25/2\). Rodrigues' formula and \(n\) integrations by parts give

$$
\int_0^1t^{a-q}(1-t)^bP_n^{(a,b)}(1-2t)\,dt
=\frac{(q)_n}{n!}B(a-q+1,n+b+1).
\tag{20}
$$

Their squared norm in this measure is

$$
h_n=
\frac{\Gamma(n+a+1)\Gamma(n+b+1)}
{(2n+a+b+1)\Gamma(n+1)\Gamma(n+a+b+1)}
\sim\frac1{2n}.
$$

After normalization, the coefficient of \(t^{-q}\) is asymptotic to

$$
\frac{\sqrt2\,\Gamma(a-q+1)}{\Gamma(q)}\,n^{2q-5}.
\tag{21}
$$

Thus inverse-square separation gives \(n^{-3}\), and the inverse-cube coefficient in (10) gives \(n^{-2}\). These rates also yield the sharp local Sobolev endpoints \(s<5/2\) and \(s<3/2\), respectively. They are algebraic couplings from arbitrarily high shape degree into a fixed low degree, against the factorially small observation (16). A short Python calculation, executed through uv, of the gamma ratios checked the constants and powers; the proof is (20).

Equation (19) concerns the globally continued coefficient of a multiplier that occurs locally before cancellation. It is not the assertion

$$
\|(T_E-T_0)b\|\not\le\theta\|T_0b\|
$$

for the full actual map. Establishing or refuting that latter estimate requires the complete cancellations, propagation, and collision matching. What (19) rules out is estimating the uncut algebraically continued coefficient in the free-flux norm as an intermediate step. It does not by itself prove unboundedness for a particular regular-cone cutoff of the physical constituent. That would require a separate analysis of the chosen cutoff and its angular matrix elements.

Ordinary analyticity is not a sufficient regularity criterion for resolving this issue. Angular coefficients with a finite complex analyticity radius generally decay exponentially in \(\ell\), while (16) decays like \(\exp(-\ell\log\ell)\). Weights \(e^{a\ell}(1+\ell)^m\), with fixed finite \(a,m\), cannot absorb this gap. A successful relative-flux factorization would need an exact structural cancellation or an angular transfer estimate at the factorial scale, not only finite-order regularity of the moving vacuum.

## Tail implication and scope

There is an exact distinction between zero radiation and zero local current after elimination. If \(K_E=B^*(L-E)^{-1}B\) denotes the self-adjoint nonlocal correction in (8), then for a real smooth domain-preserving localization multiplier \(\zeta\),

$$
2i\,\operatorname{Im}\langle\zeta f,K_Ef\rangle
=\langle f,[\zeta,K_E]f\rangle.
\tag{22}
$$

Equation (22) is first an identity on a common core and otherwise is read through the associated sesquilinear form. Thus the retained current equation contains an exchange term across the localization region. Global Hermiticity cancels its total imaginary part; it does not make its localized part vanish. For a regular angular cone, the reconstruction also has lateral data at the cone boundary. If one uses a Dirichlet complementary inverse, nonzero physical complementary boundary data reappear as a source in (8); they are not removed by the algebraic elimination.

Accordingly, a putative rank-five theorem of the form “exact zero singleton radiation implies vanishing of the full regular all-singleton tail” needs two additional inputs:

* A homogeneous global reconstructed equation, including complementary and collision-face boundary data, or an estimate forcing those data to vanish.
* A Rellich estimate for that equation, or a complete relative radiation factorization that survives the factorial angular scale in (16).

The calculation here supplies neither input. It does supply actual local pair coefficients, their precise angular singularity under algebraic continuation, the distinction between the real-symbol and outgoing high-degree regimes, and a physical-type-preserving obstruction to using that continued coefficient in a termwise relative-flux estimate. The natural next target is a coupled child/singleton estimate at \(d_{\min}=O(1)\), with a covariant reconstruction across that layer. Working only farther out in a fixed regular cone cannot determine that boundary condition.
