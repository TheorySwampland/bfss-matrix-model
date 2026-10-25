# Batch 104

Date: 2026-10-25. The unit [entry](../ENTRY.md) was reread in full, and the preceding batch was classified as substantive progress. The original question remains whether the positive point spectrum is unbounded at every fixed rank $N\ge3$. **The assertion is unresolved.** No higher-rank positive eigenvalue or complete high-energy point exclusion is established here.

This batch controls repeated transitions in two moving force models, gives a quantitative second-order frozen spectral expansion, realizes the ground tail map by a compact physical source, and estimates new components of the actual SU(3) observation and SU(4) collision current. The model propagation results retain the complete child output; their identification with parent propagation still requires the physical reconstruction domain.

## Moving positive window

The [positive window propagation theorem](../work/binary-positive-window-propagation.md) concerns the exact full-child operator

$$
H_R=T_C+H_2+a_R(C)\mathcal M,
\qquad
a_R(C)=\chi(|C|/R)m(C)^{-5},
\qquad m(C)=\sqrt{3/2}|C|.
$$

The smooth inner cutoff defines the model globally, while $a_R=m^{-5}$ throughout $|C|\ge R$ without an outer cutoff. The complete unbounded complementary force form remains. For a fixed finite sum $P$ of entire positive child eigenspaces, the finite reference is

$$
H_{W,R}=T_C+H_2|_P+a_RP\mathcal MP.
$$

For every $Pf=f$ with finite center kinetic norm, the theorem gives

$$
\boxed{
\|e^{-itH_R}f-e^{-itH_{W,R}}f\|
\le C_W(R^{-9/2}+|t|R^{-11/2})
(\|f\|+\|p_Cf\|).
}
$$

The same estimate controls the entire output outside $P$. Thus the full error is $O_T(R^{-1/2})$ for $|t|\le TR^5$ and tends to zero for $t=o(R^{11/2})$. The reference center kinetic norm is bounded for all time by its conserved finite-window form energy; a fixed annular support is not assumed to persist.

The new [positive response domain](../work/binary-positive-response-domain.md) supplies the missing multiplier action. For each fixed point energy $e$,

$$
X_{e,\delta}=(H_2-e-i\delta)^{-1}(1-P)\mathcal MP_e,
\qquad
\|X_{e,\delta}\|\le C\delta^{-1/2},
\qquad
\|\mathcal MX_{e,\delta}\|\le C\delta^{-7/2}.
$$

The actual nonreal response has every polynomial weight and derivative for fixed $\delta>0$. Positive-energy limiting absorption supplies its norm, and the physical charge resolvent propagates weights without discarding the continuum. The force/potential relation improves the multiplier cost.

A finite-rank unitary built from this response cancels the complete first off-window source. Its remaining sizes are $R^{-5}\delta^{1/2}$, $R^{-10}\delta^{-7/2}$ and the actual center current $R^{-6}\delta^{-1/2}$, with the Laplacian and connection square also retained. Taking $\delta=R^{-1}$ gives the displayed propagation bound. Duhamel uses the exact full $H_R$ propagator on its left leg and therefore includes repeated returns.

If the window lies above $24^{4/3}$, the previously proved finite-time average replaces $P\mathcal MP$ by a strictly positive finite matrix. Its additional error $O(R^{-5}+|t|R^{-6})$ preserves the main bound. This is a positive reference for the exact moving-force model, not a parent eigenvalue or a propagated physical fast graph.

## Moving ground response

The [moving ground evolution](../work/binary-moving-ground-evolution.md) keeps a prescribed positive coupling $\lambda(t)$ in the full child Hamiltonian $H_2+\lambda(t)\mathcal M$. The [moving form construction](../work/binary-moving-force-form.md) verifies the common-form propagator and exact energy/work identity for positive $C^2$ coefficients on every finite interval, including coefficients tending to zero only at infinite time.

Set $S=(1-G)\mathcal MG$, $b=\|H_2^{-1/2}S\|$, $N=\mathcal M+67/3$, and $a=\|GNG\|$. The complete coupled estimate retains the ground phase $e^{-iG\mathcal MG\Theta(t)}$, $\Theta(t)=\int_0^t\lambda$. For a general trajectory it pays the positive logarithmic variation of $\lambda$, its total increasing variation, and $\int\lambda^2$. These terms account explicitly for returns toward smaller separation.

For the monotonically outgoing law $m(t)=m_0+vt$, $\lambda(t)=m(t)^{-5}$, the all-time bounds simplify to

$$
\sup_t\|G U_\lambda(t,0)G-e^{-iG\mathcal MG\Theta(t)}G\|
\le\frac{b^2m_0^{-9}}{2v}
+\frac{ab^2m_0^{-13}}{26v^2},
$$

$$
\sup_t\|(1-G)U_\lambda(t,0)G\|
\le b\left(\frac{m_0^{-9}}v
+\frac{a m_0^{-13}}{13v^2}\right)^{1/2}.
$$

At fixed $v$, the full comparison is $O(m_0^{-9/2})$, with all repeated transitions retained. For $v=m_0^{-q}$ it tends to zero for every $q<13/2$. Direct norm integration of the source alone would give only $q<4$. The total ground phase is $m_0^{-4}/(4v)$ and is not dropped when it is order one or larger.

The decreasing form energy also gives

$$
\int_0^\infty(-\lambda')q_N[\psi]\,dt\le a\lambda(0),
\qquad
\int_0^\infty|5m^{-6}q_{\mathcal M}[\psi]|\,dt
\le(a+67/3)m_0^{-5}/v.
$$

These are work and expectation-impulse bounds on the prescribed trajectory. The scaled form energy can grow as the coupling decreases; the frozen uniform spatial bounds cannot simply be transferred to this problem. The notes retain the exact moving-cutoff Duhamel source and its first-graph growth. They do not replace the quantum center operator by the prescribed path or supply the parent's higher weighted graph.

## Quantitative frozen spectrum

The [second-order frozen response](../work/binary-frozen-second-order-response.md) combines the actual reduced zero inverse with the previous force confinement. On the ground complement it proves

$$
\|\rho^{-s}v\|^2\le C_s q_{H_2}[v],\qquad s>1.
$$

Interpolation with the first spatial moment controlled by the shifted frozen form gives the complementary spectral bound

$$
d_\lambda:=\inf\sigma\bigl((1-G)(H_2+\lambda\mathcal M)(1-G)\bigr)
\ge c_s\lambda^{s/(s+1)}.
$$

The complete complementary Schur inverse at $|E|\le C_0\lambda$ is therefore positive. Its susceptibility converges to

$$
\mathcal X=(H_2^{-1/2}S)^*(H_2^{-1/2}S)
$$

with error $O(\lambda^\eta)$ for every $\eta<1/5$. The proof uses the actual cutoff response in the multiplier domain and a variational comparison, without assuming $H_2^{-1}S\in L^2$.

If $\mu$ is an eigenvalue of $A_0=G\mathcal MG$, and $x_{\mu,k}$ are the eigenvalues of the compression of $\mathcal X$ to that entire eigenspace, then the corresponding frozen levels obey

$$
\boxed{
e_{\mu,k}(\lambda)
=\lambda\mu-\lambda^2x_{\mu,k}
+O_\eta(\lambda^{2+\eta}),
\qquad x_{\mu,k}>0.
}
$$

Strict positivity follows because a zero susceptibility on an $A_0$ eigenvector would make that vector an $L^2$ eigenvector of the polynomial multiplier $\mathcal M$, which has none. This does not assert that $\mathcal X$ is positive definite on arbitrary mixtures of distinct $A_0$ eigenspaces.

The actual low frozen projection now satisfies

$$
\|\Pi_\lambda-G\|\le C_r\lambda^r,
\qquad
\sup_t\|(1-G)e^{-it(H_2+\lambda\mathcal M)}G\|
\le2C_r\lambda^r,
\qquad r<3/4.
$$

Strict spatial weights below one and the ordinary kinetic/potential graph also converge uniformly for all time, with the stated interpolation rates. This leakage estimate is distinct from a phase approximation for arbitrary times. The dressed response converges after one half-power of $H_2$; when the ground tail amplitude is nonzero, its unweighted norm diverges. A second-order energy expansion can thus coexist with failure of an $L^2$ first eigenvector derivative.

At $\lambda=m^{-5}$ the second-order term is $m^{-10}$, far below the available parent remainder bound. The optimized response trial reaches a child scale approaching $m^2$, outside the physical sublinear cone. No order-ten parent coefficient follows.

## Ground tail and compact core

The [ground tail core obstruction](../work/su2-ground-tail-core-obstruction.md) constructs an actual growing exterior zero solution with retained branch $r^2\Xi$, including its full complementary reconstruction. Cutting it off near a fixed inner collar gives a compact physical source $T$. Its exact radial pairing with every ground vector gives

$$
GT=-\frac{11}{2}\mathsf A^*1,
$$

where $\mathsf A$ is the coefficient of the decaying ground branch $r^{-9}\Xi$. The finite center spectator is suppressed in this scalar notation and restored by tensoring.

The prescribed growing branch extends to a global physical zero solution in the stated polynomial charge-growth class if and only if $GT=0$, equivalently if the entire scalar map $\mathsf A$ vanishes. The canonical extension otherwise solves $H\widehat\Phi=-(11/2)\mathsf A^*1$. Furthermore

$$
\ker\mathsf A=\operatorname{Ran}G\cap T^\perp
=\operatorname{Ran}G\cap\mathcal S.
$$

The scalar image has rank at most one before the center spectator is included. Nonvanishing and injectivity remain unproved, but are now tied to a compact-core incidence and to exclusion of a full physical Schwartz ground vector.

The [charge obstruction](../work/su2-ground-tail-charge-obstruction.md) identifies why the sixteen-charge algebra alone cannot supply that exclusion. The neutral frozen fast oscillator admits a common-charge exponentially decreasing cylinder mode with zero fast-vacuum projection. Its free inner trace and frozen geometry are explicit; it is not an actual physical singlet solution. A precise fixed-onset large-weight charge estimate would prove injectivity on the actual singlet domain, but that estimate remains to be established. The minimal-domain collar source is retained throughout.

## Narrow physical observation

The [transmission spectral window](../work/su3-transmission-spectral-window.md) gives a new all-source estimate at the unchanged active height. Let $A$ be the existing compact valley observation, $L=2^{4835}p$, and let $H_{B_{2L}}^D$ be the complete physical local Dirichlet Hamiltonian. Its auxiliary band is

$$
I_E=[(\sqrt E-\omega)^2,(\sqrt E+\omega)^2],
\qquad \omega=\sqrt2s/L,
\qquad s=2^{40}+8\log(2p).
$$

The energy halfwidth is at most $w_M=2^{-4833}s\sqrt M/p$, which tends to zero. With the actual local Gaussian filter and full projection onto $I_E$ in their literal source order, the resulting map $\mathcal C_E$ satisfies

$$
\|\zeta(H-z)^{-1}(A-\mathcal C_E)\|
\le\kappa_*/2048,
$$

$$
\|AB_\zeta A-\mathcal C_E^*B_\zeta\mathcal C_E\|
<\kappa_*/512.
$$

The key new scalar estimate controls the resonant filter defect on the whole normalized resolvent, followed by actual wave locality. No eigenstate assumption or inverse-height loss is used. The corresponding complete transmission source retains $b\mathcal C_E+N(z)\mathcal C_E$, since the filtered source need not remain on $b=1$.

The [Dirichlet correction tail](../work/su3-dirichlet-correction-tail.md) separately gives $8p/K$ control of the high-energy part of the actual zero-trace correction, and $16p/K$ control of its normalized boundary feedback. It keeps the full common Poisson lift. Taking $K=2^{7344}p^3$ pays explicit fractions of the original amplitude target without inverting a truncated boundary operator.

The response within $I_E$ remains unproved. The sufficient bound is $\|\mathcal C_E^*B_\zeta\mathcal C_E\|\le\kappa_*/2$. Complete physical band multiplicity and coherent transmission cancellation remain. These estimates narrow the unknown observed operator; they do not exclude a physical point state.

## Ground collision sector

The [ground mixed current](../work/su4-ground-mixed-current.md) uses the stronger proper radial ground source, rather than only the ground vector tail. For the complete $22$ current $\mathcal J=[H_2^{(1)}+H_2^{(2)}+T_9,\theta_1\theta_2]$, the entire double-ground source has outer weight

$$
\sigma_{GG}=min_i\{\alpha_i\kappa_i-1,\alpha_i\mu_i\},
\qquad \kappa_i<13/2,\quad\mu_i<9/2.
$$

It has full selected regular response when this exceeds $1/2$, possible for both $\alpha_i>3/13$. Every mixed outer derivative is included.

Transporting one actual ground factor through its cutoff gives the exact identity

$$
G_1\mathcal J a=[H_2^{(2)}+T_9,\theta_2]v_1+T_1,
\qquad v_1=G_1a,
$$

where $T_1$ has source weight $\tau_1=\min\{\alpha_1\kappa_1-1,\alpha_1\mu_1+\alpha_2-1\}$. The genuine remaining-child current stays on the same extracted field. Combining it with the preceding shrinking spectral cap controls both entire ground/low-continuous sectors.

The [unrestricted child return](../work/su4-ground-unrestricted-child-return.md) now gives operator-norm continuous full form response for any nonnegative child plus $T_9$ when the source weight satisfies $\sigma>2-t$, $1/2<t<1$. It includes all child branches and outer zero-energy fibers. Thus $T_1$ and its symmetric companion also have controlled return through the moving complementary child band when $\tau_i>2-t$.

For the concrete choice $\alpha_i=3/5$, $\mu_i=4$, $\kappa_i=6$, $t=4/5$, the double-ground exponent is $12/5$ and both transport exponents are two. With the stated low-band caps, the two ground/continuous source exponents are $13/20$. Together with the preceding double-continuous result, four of the nine exact current sectors are controlled. The ground/complement sectors retain their genuine reduced current after the controlled transport; the other complementary sectors and full $31$ equation remain. The exact cut Gram has two ground-tail powers and retains its derivatives, while direct field transport has one power.

## Remaining problem

The newly controlled moving-model dynamics should now be connected to the actual parent through propagated physical reconstruction estimates. The fixed finite-window constants do not supply energy-uniform or growing-window control. Ground tail nonvanishing still needs the actual compact incidence or a genuine uniqueness estimate. The SU(3) observation now has a narrow local spectral input, whose response remains to be bounded coherently. The SU(4) equations still contain the explicitly retained complementary reduced currents and full $31$ source.

Eleven new research notes and the report/status updates form this analytic batch. There is no new numerical calculation. New-source and changed-summary checks passed; unchanged calculations and certificates were not rerun. All delegated work finished. No independent review or partner/forum consultation was commissioned, and no other unit's research was used or staged. The deductions await independent review. The original assertion remains unresolved and the exploration goal remains active.
