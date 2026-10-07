# Singlet rank continuity review

This canonical note preserves the mathematics of the [frozen source](../msg/singlet-recovery-audit19.md); promotion changes its title, links, and provenance only.

The degree-zero specialization of [Growing rank recovery](growing-rank-recovery.md) passes complete source-level review. It gives the physical singlet recovery estimate (12) in [Rank amplification criterion](singlet-rank-continuity.md), uniformly for every integer pair \(1\le9q\le n\). The complete assembled argument in that note, including all twenty principal numbered equations, the expanded equations (12a)–(12j), both scalar convergence criteria, radial Gibbs localization (13)–(16), and the final quantitative Gibbs refinement (17)–(20), also passes. No mathematical correction is required.

This review establishes a recovery estimate and one-sided relative-rank continuity. It does not establish a global physical amplification, convergence of the rank pressure, a mass-removal limit, or a low-temperature coefficient.

## Review provenance

The primary independent reviewer read the complete growing-rank source, its complete review, and the four complete estimate sources: [full normal cutoff](mesoscopic-screen-cutoff.md), [corner derivative](mesoscopic-corner-derivative.md), [orbit kinetic estimate](mesoscopic-orbit-kinetic.md), and [multiplication estimate](mesoscopic-screen-potential.md). Every occurrence of the carrier degree, \(q^2/n\), Gaussian frequency, normal connection, and physical kinetic factor was traced through the construction. The complete assembled working note was then read independently of its author. The oscillator convention, positivity, thermal moment bounds, and pressure normalization were checked against [Uniform compression](planar-variational-route.md) and the existing [Gibbs mesoscopic recovery](gibbs-mesoscopic-recovery.md).

A separately delegated reviewer, `fermion_vacuum_audit`, independently checked the species-paired exterior polarization, the complete complementary fermion space, residual equivariance, and the physical singlet orbit lift. Its source checks include [Normal screen frame](normal-screen-frame.md), equations (5) and (19)–(20); [Mesoscopic orbit kinetic estimate](mesoscopic-orbit-kinetic.md), equations (6), (8), and (22); and [Fixed spectator tube](fixed-spectator-tube.md), equations (18) and (22)–(24). That review passes, with the qualifications recorded below.

A second separately delegated reviewer, `radial_entropy_audit`, read the assembled note and independently checked equations (13)–(16), including the local oscillator convention, finite entropy of both branches, the sign when the pressure is negative, and the final order of limits. That review also passes. The two delegated reviews agree with the primary review and require no substantive correction.

## Recovery statement

Fix \(m,K,E_0>0\). Let \(\rho\) be a density matrix supported in the actual rank-\(n\) physical singlet Hilbert space, with radial support \(R_A^2\le Kn\) and finite Hamiltonian form expectation at most \(E_0n^2\). For every \(1\le9q\le n\), there is a density matrix \(\Sigma\) in the actual rank-\(n+q\) physical singlet form domain such that

\[
\begin{aligned}
S(\Sigma)&\ge S(\rho)-\log(256n/q),\\
\operatorname{Tr}\Sigma H_{n+q,m}
&\le\operatorname{Tr}\rho H_{n,m}
+C_{m,K,E_0}n^2(q/n)^{1/7}.
\end{aligned}
\]

The constant is independent of \(n,q\) and the source state. Finite input energy at positive mass gives finite entropy through the established oscillator comparison. The original corner fermion factor is retained throughout.

This is a specialization of the proof and common trial state. It is not obtained merely by replacing \(R\) in the already stated charged theorem. Actual singlet support is essential: an invariant density matrix can contain nontrivial charge sectors and cannot in general use the trivial carrier.

## Source equation check

Set \(M=n+q\), \(E=\mathbb C\), and \(C_E=L_*=L=0\). Use the common full-normal bosonic Gaussian and the physical complementary fermion exterior vacuum. Retain the growing-source gap and radius choices

\[
c=c_0\Lambda^2q/n,\qquad g=g_0\Lambda^2,\qquad h=c,\qquad a=\kappa\sqrt h/24.
\]

The fixed spectator family, its uniform positive gap, and the finite exceptional-rank choices are unchanged.

| Source equation | Independent check |
| --- | --- |
| Full cutoff (20)–(24) | With \(L_*=0\), the common frequency is \(\omega=32(2\log9+4)/a^2\). The full normal dimension satisfies \(D/2=8nq+4q^2+1/2\le Cnq\) throughout \(9q\le n\). The same tail \(\varepsilon=e^{-2n}\) and Gram lower bound hold. The normalized vertical allowance is therefore \(Cnq/a^2\), with no factor \(1+q^2/n\). |
| Corner derivative (5)–(7) | The uncut Gaussian is annihilated by every metric-compatible normal-coordinate rotation, and the fermion coefficient frame is unchanged with \(A\). Thus \(B_j=0\) exactly; both the leading charge term and the worst-degree term \(B_*\) vanish. |
| Corner derivative (9)–(15) | The cutoff and scalar Gram derivatives remain. Their physical allowance is bounded by \(C(1+\eta^{-1})\Lambda^{-2}[n e^{-4n}+q^{-1}e^{-2n}]\), hence by \(C(1+\eta^{-1})n^2/\Lambda^2\). No flavor average is needed for the trivial carrier, although keeping the redundant average is harmless. |
| Orbit kinetic (8), (18)–(20) | The bosonic angular term \(L(L+M-1)/(Mh)\) vanishes. Retaining the complete fermion and cutoff allowances gives \(C[Mq/c+Mq/g+1/(Mh)]\le Cn^2/\Lambda^2\). No occupation or independence hypothesis enters the full fermion bound. |
| Growing recovery (16)–(17), orbit kinetic (23)–(26) | The inverse-inertia trace, both Jacobian allowances, base determinant, and localization cost have no dependence on \(L_*\) or a bound on \(q^2/n\). Their stated Young and geometric factors remain in place. |
| Multiplication (3)–(5), (13)–(17) | These deterministic support and exact-marginal bounds require only \(q\le n\). They preserve the original corner Yukawa expectation exactly and control every added fermion mode. They give \(C_{m,K,E_0}\Lambda^4nq\) without any frequency or occupation factor. |
| Growing recovery (19) and its domain paragraph | The source charge has dimension one, so there is no charge-pairing entropy loss. Branch isometries and localization give only \(\log(256n/q)\). The same weak-derivative bounds, zero-trace normal cutoff, geometric half-densities, and form closure put the state in the physical target form domain. |

In particular, \(L=0\) describes the uncut bosonic state. It does not permit omission of the cutoff derivative or the full fermionic orbit derivative. Cross-orbit generators can rotate occupied original corner fermions into complementary modes even when those modes begin in their vacuum.

## Vacuum equivariance

The exact gauge representation is the species-paired exterior realization

\[
\mathcal F_M=\Lambda(\mathbb C^8\otimes\mathfrak{sl}_M(\mathbb C)).
\]

At the block representative, the residual group acts through \(\operatorname{diag}(V,zI_q)\), with the determinant-one condition understood. As a residual module,

\[
\mathfrak{sl}_M
=\mathfrak{sl}_n\oplus
\bigl(\mathfrak{sl}_q\oplus\mathbb CT\oplus W\oplus W^*\bigr),
\qquad W=M_{n,q}(\mathbb C).
\]

The complete complementary exterior vacuum is fixed. Explicitly,

\[
\det W=(\det V)^qz^{-nq},\qquad
\det W^*=(\det V)^{-q}z^{nq}.
\]

The complementary determinant character is therefore one, and its infinitesimal trace is zero. There is no residual normal-ordering scalar or global spin phase. The exact exterior realization agrees with the physical gauge representation; it is not a choice of a Yukawa ground state.

A physical source singlet obeys the required equivariance under \(SU(n)\), and hence under \(U(n)\), whose center acts trivially on the corner adjoint variables. The isotropic normal Gaussian, gauge-invariant cutoff, and scalar Gram normalization preserve this equivariance. The orbit lift in the orbit source, equation (22), including both \(J^{-1/2}\) and \(f^{-1/2}\), is therefore a well-defined isometry into the full target singlet Hilbert space.

The spectator \(\mathfrak{su}(q)\) fermion generator actually vanishes on this vacuum extension, but retaining its existing upper bound is valid and avoids any reliance on that improvement. The cross-orbit fermion derivative generally does not vanish.

## Energy assembly

With the notation of growing-source (3),

\[
p=\frac{1+\delta}{(1-\kappa)^2},\qquad
k=p(1+\eta),\qquad
\mathcal C=\kappa^{-2}+p(2+\eta^{-1})+1+\frac{1+\delta^{-1}}{(1-\kappa)^2},
\]

the preceding estimates give the complete unoptimized comparison

\[
\operatorname{Tr}\Sigma H_{M,m}
\le\operatorname{Tr}\rho H_{n,m}
+(k-1)\operatorname{Tr}\rho T_n
+C\mathcal C\frac{n^2}{\Lambda^2}
+C_{m,K,E_0}\Lambda^4nq.
\]

This is the growing-source assembly with the actual degree-zero trial state. Its input bound

\[
\operatorname{Tr}\rho T_n\le(E_0+24\sqrt K)n^2
\]

remains available. Put \(z=q/n\), \(\kappa=\delta=\eta=z^{1/7}/4\), and \(\Lambda^2=z^{-3/7}\). Since \(0<z\le1/9\), all parameter restrictions hold. Directly,

\[
k-1\le Cz^{1/7},\qquad
\mathcal C/\Lambda^2\le Cz^{1/7},\qquad
\Lambda^4q/n=z^{1/7}.
\]

This proves the displayed optimized recovery with one common state and constants uniform over the whole stated rank range.

The subsequently saved expansion (12a)–(12j) was read in full after its addition to the working note. Each displayed equation and each intervening construction, averaging, and domain paragraph passes:

| Expanded equation | Check |
| --- | --- |
| (12a)–(12b) | The gap and radius choices are conservative, the localization preserves singlet support and radial support, and its kinetic allowance has the correct physical factor. The entropy bound uses only the finite localization label. |
| (12c) | The exact full-normal cutoff inequality has the correct \(1/(2M)\) kinetic normalization. The scalar Gram lower bound and all substitutions hold uniformly for \(9q\le n\). |
| (12d) | Explicitly, \(B_0/(2M)=O(n/\Lambda^2)\) because \(c=c_0\Lambda^2q/n\), and \(B_h/(2M)=O(1/(\Lambda^2q))\) because \(a^2=\kappa^2c/24^2\). The exponential factors and Young multiplier are correctly retained. |
| (12e)–(12f) | The \(L=0\) angular substitution, full fermion coefficients, cutoff coefficient \(9\), and both inertia traces are correct. All spectator-algebra terms are omitted at \(q=1\). |
| (12g) | In the geometric formula, the vertical allowance is outside \(p\); the corner, orbit, and base determinant allowances are inside \(p\); and the horizontal Jacobian has its own \((1+\delta^{-1})(1-\kappa)^{-2}\) factor. These are all bounded by the displayed \(C\mathcal C\). The original kinetic coefficient is \(k(n/M)\le k\), and \(k\le9\) absorbs localization uniformly. |
| (12h)–(12i) | The multiplication comparison is averaged before using the original input energy. Thus it does not require an energy bound on each normalized localization branch. In particular, the coefficient-loss term is \((q/n)\operatorname{Tr}\rho(V_n+\mathsf M_{n,m})\le(E_0+24\sqrt K)nq\). All remaining displayed terms match the deterministic source bound. |
| (12j) | Adding the complete kinetic and multiplication bounds gives the stated energy estimate. Isometries, entropy concavity, and the localization entropy inequality give its entropy estimate. The subsequent form-domain closure and parameter substitution are valid. |

The expanded argument contains no unaccounted factor of \(p\), no branchwise reuse of the original energy bound, and no hidden assumption that \(q^2/n\) remains bounded.

## Radial Gibbs check

Equations (13)–(16) of the assembled note pass, including their signs and all powers of rank. Here \(K\) denotes a radial support parameter; it need not be identified with the oscillator occupation cutoff called \(K\) earlier in that note.

Write \(D=9(n^2-1)\) and use the existing convention

\[
Q_n=T_n+\frac n2R^2-\frac D2\ge0.
\]

For the stated radial cutoff pair, the exact multiplication IMS remainder is

\[
w(X)=\frac{2R^2}{K^2n^3}
\left|\theta'\!\left(\frac{R^2}{Kn}\right)\right|^2
\le\frac{4\|\theta'\|_\infty^2}{Kn^2}.
\]

Thus (13) is correct. Gauge-invariant radial multiplication preserves physical singlet support. If \(r=\operatorname{Tr}(g\rho g)\), the first radius moment gives \(r\le C/K\). For sufficiently large fixed \(K\), \(r\le1/2\). Positivity of the physical Hamiltonian and its IMS identity give

\[
(1-r)\operatorname{Tr}\sigma H
\le\operatorname{Tr}\rho H+\|w\|_\infty,
\]

so the localized input energy is at most \(2Bn^2+O((Kn^2)^{-1})\), and its radial support is \(R^2\le2Kn\). This is a valid input to recovery with radial parameter \(2K\) and a rank-uniform energy constant.

The note's elementary estimate for \(gTg\) correctly proves its oscillator moment claim despite the noncommutation of \(g\) and \(Q_n\). A shorter exact verification is

\[
fQ_nf+gQ_ng=Q_n+w.
\]

Since \(Q_n\ge0\), this gives

\[
r\operatorname{Tr}\tau Q_n
\le\operatorname{Tr}\rho Q_n+\|w\|_\infty\le Cn^2.
\]

It also gives a finite oscillator expectation for \(\sigma\). Both branches therefore have finite entropy. When \(r=0\), omit \(\tau\) and use the continuous limit in expressions involving \(r\).

For \(0<r\le1/2\), comparison with the unrestricted oscillator Gibbs state gives the explicit inequality

\[
S(\tau)
\le r\operatorname{Tr}\tau Q_n
+8(n^2-1)\log2-D\log(1-e^{-r}).
\]

Multiplying by \(r\) gives (14): the first term becomes \(r^2\operatorname{Tr}\tau Q_n\le Cn^2r\), while the logarithmic term is \(O(n^2r\log(1/r))\). The unrestricted fermion degeneracy is included.

For the free-energy step, define \(F_\beta(\omega)=S(\omega)-\beta\operatorname{Tr}\omega H\). The flag isometry and flag dephasing give the claimed entropy inequality, and the Hamiltonian IMS identity has the same positive remainder. Combining them and dropping only the nonnegative exterior energy gives

\[
n^2p_n
\le(1-r)F_\beta(\sigma)+h_2(r)+rS(\tau)+\beta\|w\|_\infty.
\]

Consequently,

\[
\frac{F_\beta(\sigma)}{n^2}-p_n
\ge
\frac{rp_n-n^{-2}[h_2(r)+rS(\tau)+\beta\|w\|_\infty]}{1-r}.
\]

Using the uniform lower pressure bound, \(r\le C/K\), and \(r\le1/2\) proves (15), with \(\widetilde d_K=C_{m,I}(1+\log K)/K\). This argument remains valid when \(p_n<0\). Retaining \(1-r\) until this step is necessary.

Applying the verified recovery and the physical variational principle gives, with \(M=n+q\) and \(z=q/n\),

\[
p_M
\ge\frac{n^2}{M^2}\bigl[p_n-\widetilde d_K-C_{m,I,K}z^{1/7}\bigr]
-\frac{\log(256n/q)}{M^2}.
\]

The uniform pressure bound controls the normalization correction by \(Cz\), proving (16). For every fixed \(K\), taking the rank limsup, then letting the permitted relative increment tend to zero, leaves only \(\widetilde d_K\). Sending \(K\to\infty\) proves one-sided relative-rank continuity. No recovery constant uniform in large \(K\) is needed. The same statement implies the fixed-additive comparison (2).

## Scalar and cutoff check

All scalar claims in equations (1)–(10) pass. In the cofinal criterion, the order is to fix the source rank \(n\), send the multiplier to infinity, and only then choose large source ranks. More explicitly, equations (2)–(4) give

\[
\liminf_Np_N
\ge\limsup_np_n^{(K)}-\delta_K
\ge\limsup_np_n-d_K-\delta_K.
\]

The final \(K\to\infty\) limit proves convergence under that criterion's amplification hypothesis. The target continuum pressure dominates each target compression, even when its cutoff depends on the target rank; only one source compression error is paid.

For the two-multiplier criterion, every intermediate rank is at least \(2^jn\), so the accumulated error is bounded by the displayed \(E(n)\). Positive powers of two multiplicatively independent integers suffice for the eventual multiplicative density argument; no negative exponent is used. Choosing the semigroup rank just below the target puts the one-sided continuity comparison in the correct direction. Taking the target liminf for fixed source rank gives (10), followed by a source limsup subsequence. The stated power and logarithmic error examples and both nonconvergence examples are correct.

The cutoff warning is also correct. Applying the scalar theorem at a fixed invariant cutoff and passing to the continuum afterward pays the uniform compression error once. Converting every compressed amplification separately into a continuum estimate pays a fixed error at every step and does not justify infinite iteration. For a drifting cutoff, the relevant summability condition is along the actual rank-cutoff orbit; separate summability at each fixed cutoff is insufficient.

## Review conclusion

The complete assembled specialization and radial argument are now independently verified. The source records the completed audit. The only suggested exposition additions are the harmless \(r=0\) convention and the exact oscillator IMS identity, which also makes branch entropy finiteness explicit. Neither is a substantive correction to the proof. A global physical amplification satisfying one of the scalar criteria remains a separate missing hypothesis.

## Uniform Gibbs refinement

The subsequently proposed refinement for the actual radial Gibbs branch passes independent review. Its recovery constant can be chosen independently of the finite radial cutoff \(K\). This conclusion uses separate Gibbs moments before localization, rather than the worst-case hard-support substitution in the general source-state theorem. The primary reviewer checked the complete [pressure bound](pressure-limit.md), the Gibbs moment section of [Interacting rank control](interacting-rank-control.md), the complete [translated gap source](translated-expander-gap.md), and the complete [reach source](fixed-spectator-reach.md), in addition to the potential and geometric sources already reviewed above. The separate `radial_entropy_audit` reviewer independently confirmed the uniform moment and scalar limiting arguments and obtained an additional independent geometry and domain check, which also passes.

Fix \(m>0\) and a compact positive inverse-temperature interval \(I\). Write \(\rho_n\) for the actual physical Gibbs state and \(\mathsf M_{n,m}\) for its scalar mass potential. The established first oscillator moment gives

\[
\langle T_n\rangle_{\rho_n}\le C_{m,I}n^2,
\qquad
\langle R^2\rangle_{\rho_n}\le C_{m,I}n,
\]

because \(Q_n+D/2=T_n+nR^2/2\). The full fermion norm bound and Cauchy–Schwarz give

\[
\langle|F_n|\rangle_{\rho_n}
\le\sqrt{32n(n^2-1)}\,\langle R\rangle_{\rho_n}
\le C_{m,I}n^2.
\]

Together with the Gibbs energy bound and positivity of \(T_n\), this proves

\[
\langle V_n+\mathsf M_{n,m}\rangle_{\rho_n}
\le\langle H_{n,m}\rangle_{\rho_n}
+\langle|F_n|\rangle_{\rho_n}
\le C_{m,I}n^2.
\]

Let \(\sigma_K=f_K\rho_nf_K/(1-r_K)\) be the same finite-cutoff branch as above. Choose \(K\ge K_0(m,I)\), so that \(r_K\le1/2\). Positivity in the exact kinetic IMS identity yields

\[
(1-r_K)\langle T_n\rangle_{\sigma_K}
\le\langle T_n\rangle_{\rho_n}+\|w_K\|_\infty.
\]

The positive multiplication operators \(V_n+\mathsf M_{n,m}\) and \(R^2\) commute with \(f_K\), and \(f_K^2\le1\). Their unnormalized localized expectations therefore cannot exceed their original expectations. Consequently,

\[
\boxed{\quad
\langle T_n\rangle_{\sigma_K}\le C_{m,I}n^2,\qquad
\langle V_n+\mathsf M_{n,m}\rangle_{\sigma_K}\le C_{m,I}n^2,\qquad
\langle R^2\rangle_{\sigma_K}\le C_{m,I}n.
\quad}
\]

These constants are uniform for every finite \(K\ge K_0\), every relevant rank, and \(\beta\in I\). They also give \(\langle R\rangle_{\sigma_K}\le C_{m,I}\sqrt n\). No bound on each separately normalized translation-localization branch is claimed or needed.

Indeed, before imposing \(R_A^2\le Kn\), the proofs of potential-source (3)–(5) already give the following complete expectation allowance. Put \(M=n+q\) and let

\[
P_m(a,b)=72b^4+2592a^2b^2+162a^4
+9m^2(a^2+b^2)+144(a+b).
\]

After averaging the translation-localization branches, the exact corner multiplication marginal gives

\[
\begin{aligned}
\langle\mathcal U_M\rangle_{\Sigma_K}
-\langle\mathcal U_n\rangle_{\sigma_K}
\le{}&\frac qn\langle V_n+\mathsf M_{n,m}\rangle_{\sigma_K}
+144Ma^2\langle R^2\rangle_{\sigma_K}\\
&+MqP_m(a,b)+8q\sqrt n\,\langle R\rangle_{\sigma_K}\\
\le{}&C_{m,I}\Lambda^4nq.
\end{aligned}
\]

The last step uses \(a^2\le C\kappa^2\Lambda^2q/n\), \(a,b\le C\Lambda\), \(M\le(10/9)n\), and \(\Lambda\ge1\). In particular the mixed-radius term is at most \(C_{m,I}\Lambda^2nq\), and the corner-dependent fermion remainder is at most \(C_{m,I}nq\). The original corner Yukawa expectation is preserved exactly. The hard radial bound is used for finite-cutoff construction and closure, but never substituted into this numerical estimate.

Translation localization preserves the average of every required multiplication moment exactly. Its kinetic error is the already included \(Cn/(\Lambda^2q^2)\), independently of \(K\). The translated-gap theorem explicitly requires no radial bound on the competing corner tuple, and the reach estimate likewise holds without such a bound. The normal cutoff, connection, orbit, inertia, and half-density estimates depend only on the chosen gaps and normal radius. Their uniform allowances therefore introduce no new \(K\)-dependence. The coefficient loss \((k-1)\langle T_n\rangle_{\sigma_K}\) is controlled by the uniform kinetic moment just proved.

The additional geometry check traced this independence through translated-gap (4)–(5), (14)–(18), and (20); reach (1)–(4) and (15); fixed-spectator tube (18)–(25); [spectator volume control](spectator-volume-control.md), equations (4), (6), (11), and (21)–(23); and [horizontal Jacobian control](spectator-horizontal-jacobian.md), equations (1) and (17)–(18). None requires an upper bound on the corner tuple for its quantitative allowance.

The primary reviewer additionally read the complete fixed-spectator tube source directly. Its assumptions (1)–(3) require only the spectator adjoint gap, the trace constraint, and the cross gap. Even its older chord bound (4)–(6) depends only on those gaps and the spectator norm, not on either corner norm; the symbol \(K(c,g,B_*)\) there is a chord constant, not the present radial cutoff. Its associated-bundle and injectivity argument (18)–(21) includes every competing corner tuple. The improved reach source (2)–(4) removes even the spectator norm from the radius bound: it guarantees the cone \(a(Y)<\sqrt{\min(c(D),g)}/48\). Our choice \(a=\kappa\sqrt h/24\), with \(\kappa<1/2\) and conservative \(h\le\min(c(D),g)\), lies strictly inside that cone and gives \(\|S_Y\|\le\kappa\) by reach (15). Translated-gap (4)–(5) holds for every corner tuple, while (14)–(18) constructs the required localization without any radius bound. These are direct scope and constant checks; independence of \(K\) is not inferred merely from the notation of the assembled recovery estimate.

For every finite \(K\), retain the established radial support and perform the same finite-rank form-domain construction. Optimizing the same parameters consequently gives an actual physical trial state \(\Sigma_K\) satisfying

\[
S(\Sigma_K)\ge S(\sigma_K)-\log(256n/q),\qquad
\langle H_{M,m}\rangle_{\Sigma_K}
\le\langle H_{n,m}\rangle_{\sigma_K}
+C_{m,I}n^2(q/n)^{1/7},
\]

with \(C_{m,I}\) independent of \(K\). No extension of the recovery map to infinite radial support is asserted.

Combining this with the already audited radial free-energy estimate gives, for every finite \(K\ge K_0\),

\[
p_M\ge\frac{n^2}{M^2}
\left[p_n-\widetilde d_K-C_{m,I}(q/n)^{1/7}\right]
-\frac{\log(256n/q)}{M^2}.
\]

All terms other than \(\widetilde d_K\) are independent of \(K\). At fixed \(n,q,m,\beta\), letting \(K\to\infty\) in this family of scalar variational inequalities proves

\[
\boxed{\quad
p_{n+q}\ge\left(\frac n{n+q}\right)^2
\left[p_n-C_{m,I}(q/n)^{1/7}\right]
-\frac{\log(256n/q)}{(n+q)^2},
\qquad1\le9q\le n.
\quad}
\]

No convergence, compactness, or common domain statement for the trial states \(\Sigma_K\) is required for this numerical passage. The uniform pressure bound and \(q/n\le1\) absorb the normalization correction into the same power, yielding the explicit forward drop estimate

\[
\boxed{\quad
(p_n-p_{n+q})_+
\le C_{m,I}(q/n)^{1/7}
+\frac{\log(256n/q)}{(n+q)^2}.
\quad}
\]

This is a verified strengthening of the earlier order-of-limits continuity argument. It supplies a quantitative local forward comparison, while leaving the global physical amplification and the full rank limit unresolved. Its constant remains dependent on the fixed positive mass and the compact temperature interval.

The final saved source section, “Actual Gibbs modulus,” was read in full after its addition. Its equations (17)–(20) and all proof paragraphs pass: (17) derives the separate moments correctly; (18) is the exact retained multiplication allowance with averaging performed first; (19) retains the finite-\(K\) physical-domain construction while using a uniform numerical constant; and (20) takes \(K\to\infty\) only in scalar inequalities, with the exact entropy denominator \((n+q)^2\). The second line of (20) correctly uses the upper pressure bound to absorb the rank-normalization term. This closes the requested refinement audit.

## Promotion manifest

All twenty principal source equations (1)–(20), ten expanded equations (12a)–(12j), and every proof paragraph. The original assembly was (1)–(16); the final focused review includes the subsequent refinement (17)–(20), including geometric uniformity and the scalar cutoff limit. The author, independent reviewer, and root read the respective complete source and review. Promotion preserves every display and inline mathematical expression.

| Frozen input | SHA-256 |
| --- | --- |
| [rank-amplification-criterion19.md](../msg/rank-amplification-criterion19.md) | `7c6a1abc652b7888e219c607ebe017eb74b0728c2d4a12eca133c8c8a1be47ef` |
| [singlet-recovery-audit19.md](../msg/singlet-recovery-audit19.md) | `5954f24fed0ed16bc64fa8dd82be6f6218e301cda666f638bc24e4cac566928f` |

Only canonical title, relative links, and provenance changed. Frozen message sources remain available. No status, journal, or commit was changed by this promotion.
