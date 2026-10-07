# Scalar–BMN pressure bridge

This focused reassessment finds an exact comparison between the prescribed scalar regulator and the complete BMN trace. Spatial rotation averaging gives the same-temperature upper bound

\[
p_{N,m}(\beta)\le b_N(\beta,\sqrt{18}\,m).
\tag{1}
\]

Here \(b_N\) is the ordinary full-singlet pressure of the precise auxiliary BMN operator already derived in [Deformation bound](deformation-bound.md); its mass convention is defined below. A reverse estimate reduces equality after regulator removal to one explicit BMN Gibbs radius condition. Neither the full BMN pressure limit nor that condition is proved here. In particular, this comparison does not identify the selected phase in a BMN simulation with its complete trace.

The requested [entry](../ENTRY.md) and [problem](../input/problem.md) were read in full. The starting evidence was [Thermal scaling](thermal-scaling.md), [Infrared limit](infrared-limit.md), and [Source audit](source-audit.md). The [pressure reduction](pressure-limit.md), [spectral reduction](spectral-route.md), [vacuum floor](vacuum-floor.md), and existing deformation calculation were reused. No dimensional scaling, gravitational coefficient calculation, or corner-force argument is repeated.

## Operator

Set \(W=N\sum_I\operatorname{Tr}X_I^2/2\), \(H^{\mathrm S}_{N,m}=H_N+m^2W\), and

\[
p_{N,m}(\beta)=N^{-2}\log\operatorname{Tr}_{\mathrm{singlet}}e^{-\beta H^{\mathrm S}_{N,m}}.
\]

The checked auxiliary deformation has

\[
\begin{aligned}
H^{\mathrm B}_{N,\mu}
&=\frac1{16}\sum_\alpha(Q_\alpha+\mu S_\alpha)^2
=H_N+\mu^2M+\mu C,\\
M&=\frac N{72}(4r_3^2+r_6^2),\qquad
9M\le W\le36M,\\
C&=-iN\operatorname{Tr}X_1[X_2,X_3]
-\frac i8\sum_b\psi^b_\alpha(\Gamma^{123})_{\alpha\gamma}\psi^b_\gamma.
\end{aligned}
\tag{2}
\]

All statements concern the same center-of-mass-removed gauge-singlet Hilbert space as the question. The auxiliary operator is the nonnegative Friedrichs form closure of its supercharge square. Write

\[
b_N(\beta,\mu)=N^{-2}\log\operatorname{Tr}_{\mathrm{singlet}}e^{-\beta H^{\mathrm B}_{N,\mu}}.
\tag{3}
\]

An infinite right side in an upper trace comparison is allowed and gives only a trivial bound. No new positive-mass BMN trace-finiteness theorem is needed for the unconditional comparison. Finite trace, finite energy, and the radius moment are explicit hypotheses when its Gibbs state is used below.

## Rotation average

Let \(U_R\) implement \(R\in\operatorname{Spin}(9)\) on the bosonic coordinates and spinor fermions. It commutes with the gauge action and preserves \(H_N\) and \(W\). The standard Clifford covariance follows directly by exponentiating the generators \(\Gamma^{IJ}/2\); its orthogonal action on the finite CAR generators has a unitary implementation. Thus the construction acts within the prescribed singlet space.

With normalized Haar measure,

\[
\int U_RMU_R^*\,dR=\frac{W}{18},
\qquad
\int U_RCU_R^*\,dR=0.
\tag{4}
\]

For the first identity, \(r_3^2\) averages to \(r^2/3\) and \(r_6^2\) to \(2r^2/3\). For the second, both terms are components of a spatial alternating three-tensor, which has no rotation-invariant component. Equivalently, the rotation that reverses coordinates 1 and 4 changes the sign of each displayed component. Averaging all rotations therefore gives the form identity

\[
\int U_RH^{\mathrm B}_{N,\mu}U_R^*\,dR
=H_N+\frac{\mu^2}{18}W
=H^{\mathrm S}_{N,\mu/\sqrt{18}}.
\tag{5}
\]

There is a direct variational proof that avoids manipulating a trace of an unbounded operator average. The scalar Gibbs density \(\rho^{\mathrm S}_{N,m}\) is rotation-invariant. Its normalized radius is \(w^{\mathrm S}=N^{-2}\operatorname{Tr}\rho^{\mathrm S}W\). Consequently

\[
\frac1{N^2}\operatorname{Tr}\rho^{\mathrm S}H^{\mathrm B}_{N,\mu}
=E_{N,m}(1/\beta)+\left(\frac{\mu^2}{18}-m^2\right)w^{\mathrm S}.
\tag{6}
\]

The Gibbs variational principle, with this actual scalar Gibbs state as a trial state for the complete BMN trace, gives

\[
b_N(\beta,\mu)
\ge p_{N,m}(\beta)
+\beta\left(m^2-\frac{\mu^2}{18}\right)w^{\mathrm S}.
\tag{7}
\]

Choosing \(\mu=\sqrt{18}\,m\) proves (1), with no heat-time change and no vacuum subtraction. If both Gibbs states exist, their relative entropy at these matched masses is exactly

\[
N^{-2}D(\rho^{\mathrm S}_{N,\mu/\sqrt{18}}\Vert\rho^{\mathrm B}_{N,\mu})
=b_N(\beta,\mu)-p_{N,\mu/\sqrt{18}}(\beta).
\tag{8}
\]

The preceding identities are form identities. To justify their use, the supercharge triangle inequality gives, on the common core and hence on the scalar form domain,

\[
H^{\mathrm B}_{N,\mu}
\le\left(1+\frac{\mu^2}{9m^2}\right)H^{\mathrm S}_{N,m}.
\tag{9}
\]

Indeed, the square root of its expectation is at most \(\sqrt{\langle H_N\rangle}+\mu\sqrt{\langle W\rangle}/3\), and Cauchy–Schwarz proves (9). The mixed form is bounded by \(2\sqrt{\langle H_N\rangle\langle M\rangle}\). These bounds justify core approximation, rotation averaging, and the finite form expectations in (6). No separate absolute cubic moment is required.

## Reverse estimate

Suppose the full BMN Gibbs state \(\rho^{\mathrm B}\) has finite energy and finite \(W\) expectation and is admissible in the common form domain. Define

\[
e^{\mathrm B}_N=N^{-2}\operatorname{Tr}\rho^{\mathrm B}H^{\mathrm B}_{N,\mu},
\qquad
R_N=\frac{\mu^2}{N^2}\operatorname{Tr}\rho^{\mathrm B}W.
\tag{10}
\]

Applying \(Q=Q_\mu-\mu S\) to this density matrix and using Cauchy–Schwarz across its spectral decomposition gives

\[
\frac1{N^2}\operatorname{Tr}\rho^{\mathrm B}H^{\mathrm S}_{N,m}
\le e^{\mathrm B}_N
+\frac23\sqrt{e^{\mathrm B}_NR_N}
+\left(\frac19+\frac{m^2}{\mu^2}\right)R_N.
\tag{11}
\]

The Gibbs variational principle in the other direction, together with (1), now gives the explicit matched-mass pressure gap

\[
\boxed{
0\le b_N(\beta,\mu)-p_{N,\mu/\sqrt{18}}(\beta)
\le\beta\left[\frac23\sqrt{e^{\mathrm B}_NR_N}+\frac{R_N}{6}\right].
}
\tag{12}
\]

One may conservatively retain common-form admissibility as part of the Gibbs hypothesis. On the invariant smooth core, the forms \(H^{\mathrm B}_{N,\mu}+aW\) and \(H_N+W\), for fixed \(\mu,a>0\), have equivalent form norms by the two supercharge triangle inequalities. Their core closures consequently have the same domain. This supplies a concrete domain criterion and does not assume a bound on the separate BFSS kinetic and quartic terms uniform in mass.

Equation (12) is a bound on the complete ordinary traces, not an equality of Hamiltonians or individual energies. Energy need not be monotone under a positive perturbation, as the prior pressure note already demonstrates.

## Ordered consequence

Here is the precise conditional bridge. Let \(I\) be an open positive inverse-temperature interval. Assume for every \(\beta\in I\):

* At each sufficiently small fixed \(\mu>0\), the complete BMN pressures have finite full-rank limits \(b_\mu(\beta)=\lim_{N\to\infty}b_N(\beta,\mu)\).
* They have finite pointwise limits \(b_\mu(\beta)\to b_0(\beta)\) as \(\mu\downarrow0\).
* The BMN Gibbs states used in (12) are admissible, and

    \[
    \lim_{\mu\downarrow0}\limsup_{N\to\infty}R_N(\beta,\mu)=0.
    \tag{13}
    \]

No separate uniform energy hypothesis is necessary. For fixed \(h>0\) with \(\beta-h\in I\), positivity and convexity give

\[
0\le e^{\mathrm B}_N(\beta,\mu)
\le\frac{b_N(\beta-h,\mu)-b_N(\beta,\mu)}h.
\tag{14}
\]

The first two assumptions make its rank limsup bounded uniformly for sufficiently small \(\mu\). Apply (12), first taking the rank limits or envelopes at fixed \(\mu\), then letting \(\mu\downarrow0\). This proves

\[
\begin{aligned}
\lim_{m\downarrow0}\limsup_{N\to\infty}p_{N,m}(\beta)
&=b_0(\beta),\\
\lim_{m\downarrow0}\liminf_{N\to\infty}p_{N,m}(\beta)
&=b_0(\beta).
\end{aligned}
\tag{15}
\]

The finite convex function \(b_0\) is continuous on \(I\). At each point where it is differentiable, the scalar finite-rank convex secants and (15) also imply

\[
\lim_{m\downarrow0}\limsup_{N\to\infty}E_{N,m}(1/\beta)
=\lim_{m\downarrow0}\liminf_{N\to\infty}E_{N,m}(1/\beta)
=-b_0'(\beta).
\tag{16}
\]

Neither (15) nor (16) proves existence of an inner rank limit at any fixed positive scalar mass. They only show that its possible rank oscillation disappears after the outer mass limit. If the problem's inner scalar energy limits are established separately, (16) gives their required regulator removal. All-temperature differentiability or an adequate replacement is still required for the quantifier in the original problem.

For finiteness alone there is a weaker consequence: (1) and the first two BMN pressure hypotheses already bound the scalar ordered pressure from above. If fixed-mass scalar pressures exist, their monotonicity in decreasing mass then gives a finite mass-removal limit, using the established scalar lower bound. Condition (13) is needed for the displayed equality with \(b_0\), not for this upper-bound implication.

## Full-trace upper-bound test

The new upper comparison was tested against a primary spectral theorem, a perturbative spectrum calculation, and the strong-coupling BMN thermodynamic calculation. None of these inspected sources supplies the needed bound

\[
\limsup_{\mu\downarrow0}\limsup_{N\to\infty}b_N(\beta,\mu)<\infty.
\tag{17}
\]

| Primary source inspected | Relevant verified scope | Consequence for (17) |
| --- | --- | --- |
| [Boulton–García del Moral–Restuccia, 1011.4791v2](https://arxiv.org/pdf/1011.4791v2), §1.1 and §3, Theorem 3 | Proves discreteness for the complete finite-rank BMN Hamiltonian using quadratic growth outside a ball. The authors explicitly state that their bounds diverge with rank. Theorem 3's excluded radius contains \(\sqrt{N(N^2-1)}\) in its own conventions. | Finite-rank confinement does not give the required rank-uniform heat estimate. The theorem does not furnish a thermodynamic pressure limit or mass-uniform pressure bound. |
| [Dasgupta–Sheikh-Jabbari–Van Raamsdonk, hep-th/0205185](https://arxiv.org/abs/hep-th/0205185), abstract and stated perturbative regime | Computes the spectrum about each vacuum in the large-mass limit, where interactions are suppressed. | This is the opposite mass regime and provides no remainder bound usable as \(\mu\downarrow0\) at fixed 't Hooft coupling. |
| [Costa et al., 1411.5541](https://arxiv.org/html/1411.5541), introduction and §4 | Studies the trivial-vacuum black-hole branch. The discussion explicitly allows other black-hole geometries associated with other vacua to dominate. | Its branch free energy cannot serve as an upper bound on the full ordinary pressure in (17). |

There is also a direct obstruction to repairing the first source merely by making its quadratic coercivity global with an extensive additive allowance. Let \(U^{\mathrm B}=V+\mu B_0+\mu^2M\) be the bosonic BMN potential. The already checked irreducible fuzzy-sphere configuration in the deformation note has

\[
X_i=-\frac\mu3L_i,\quad X_a=0,
\qquad U^{\mathrm B}(X)=0,
\qquad W(X)=\frac{\mu^2N^2(N^2-1)}{72}.
\tag{18}
\]

For every fixed \(\mu>0\), a proposed pointwise bound

\[
U^{\mathrm B}(X)\ge c(\mu)\mu^2W(X)-C(\mu)N^2,
\qquad c(\mu)>0,
\tag{19}
\]

with constants independent of rank would require \(C(\mu)\ge c(\mu)\mu^4(N^2-1)/72\) for every \(N\), which is impossible. Thus a quadratic heat comparison about the origin cannot be repaired at extensive cost by adjusting constants. This is a precise obstruction to that pointwise comparison, not to a quantum heat bound that retains zero-point cancellation or localizes around all vacua. The latter would require a new global decomposition and entropy estimate; none is obtained by this test.

The finite search and explicit coercivity test therefore do not justify a wholesale switch to BMN thermodynamics. They preserve (1) and (12) as useful bridges, while locating the same global thermal difficulty in the full BMN ensemble. The source search was performed on 2026-10-07; no absence theorem for all literature is claimed.

## Decision

The exact missing regulator observable for this route is (13), the BMN scalar mass energy per \(N^2\). It is a first moment rather than the scalar mixed energy–radius covariance in the prior infrared criterion. The old BMN ground-state radius reduction concerned one selected zero-energy state; (12) concerns the actual complete Gibbs state and supplies a thermal trace comparison.

The two missing BMN inputs are substantial. Finite pressure removal for the scalar regulator would itself force its scalar regulator energy to vanish by monotonicity and convexity; that reasoning does not automatically apply to BMN because changing \(\mu\) also changes the sign-indefinite Myers term and fermion mass. The existing fuzzy-sphere calculation in the deformation note shows exactly why positivity and virial cancellation alone do not bound the radius. It is a scoped obstruction to that proof method, not a counterexample to (13).

The inspected primary simulation source explicitly studies the deconfined phase ([local source](../input/arxiv/2210.04881v2/source/bfss_to_bmn_sugra.tex), lines 343–365; see also the source audit). A pressure or energy formula for that phase cannot provide the complete-BMN-pressure upper bound needed in (1). Thus this theorem does not import the gravity coefficient through a phase-selection assumption. To reach the target coefficient through this bridge, the full BMN limiting pressure would still need the \((5A/9)\beta^{-9/5}\) term, with the differentiability qualifications already proved in the pressure note.

The research decision changed by this note is narrow: a global full-BMN heat bound is now a valid alternative target for proving finite scalar pressure removal, and a full-BMN Gibbs radius estimate plus the full pressure law would transfer its thermodynamics. There is no reason to repeat the dimensional analysis, first-moment virial closure, or black-D0 constant calculation. No new rank-limit theorem, regulator limit, exact coefficient, or strict negation of the prescribed proposition has been obtained.

The focused [independent review](scalar-bmn-pressure-bridge-review.md) checks the new rotation and supercharge comparisons, domains, constants, and ordered-limit scope. No external thermodynamic assertion is used in their proofs.

## Provenance

Promoted on 2026-10-07 from the preserved [working proof](../msg/coefficient-bridge19.md) and [working review](../msg/coefficient-bridge19-review.md). The proof content and mathematical displays were preserved; local links were adjusted for the canonical location.

| Source snapshot | SHA-256 |
| --- | --- |
| Working proof | `e29dde320b0ade1c605a30ecc7b77c8f661d36ad3f6fbd23ef6b1ef17e73934b` |
| Working review | `d9ce3f1cf6e36a4f5632f9323036d0fb03254d41d7d29f5c8698047645edbee6` |
| [Boulton–García del Moral–Restuccia, 1011.4791v2 PDF](https://arxiv.org/pdf/1011.4791v2), retrieved 2026-10-07 | `9d6ecfc3212a8aec32a20c3ddd56141fb1a01bae2813fe8fef1711a56124a9dd` |

The focused independent review covers the rotation and supercharge comparisons, common-form-domain qualification, relative entropy identity, constants, and conditional ordered-limit argument in equations (1)–(16). The research lead read the complete nineteen-equation proof and complete review and passed their mathematics and ordered-limit scope before promotion. The lead also checked the primary-source scope statements in the upper-bound test directly against Theorem 3 and its following discussion in 1011.4791v2, the large-mass perturbative scope stated in hep-th/0205185, and the trivial-vacuum and competing-phase qualifications in 1411.5541. This coverage does not supply any of the unproved BMN thermal hypotheses.
