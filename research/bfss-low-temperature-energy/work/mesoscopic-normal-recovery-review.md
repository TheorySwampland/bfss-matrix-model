# Mesoscopic normal recovery review

The complete [mesoscopic normal recovery theorem](mesoscopic-normal-recovery.md), equations (1)–(17), passes this independent assembly review after the guaranteed gap and radius were made explicit. It constructs a density matrix in the full rank-\(n+q\) singlet Hilbert space, with complete Hamiltonian error \(O(n^{2-1/32})\) and entropy loss \(O(n\log n)\), under its stated radial, charge, energy, and mesoscopic hypotheses. It proves no rank-sequence or thermal limit.

The complete [entry](../ENTRY.md), [problem](../input/problem.md), source, and all four complete source/review pairs were read: [cutoff](mesoscopic-screen-cutoff.md) and its [review](mesoscopic-screen-cutoff-review.md), [corner derivative](mesoscopic-corner-derivative.md) and its [review](mesoscopic-corner-derivative-review.md), [orbit kinetic estimate](mesoscopic-orbit-kinetic.md) and its [review](mesoscopic-orbit-kinetic-review.md), and [multiplication estimate](mesoscopic-screen-potential.md) and its [review](mesoscopic-screen-potential-review.md). The localization was checked against [Translated expander gap](translated-expander-gap.md), the charge pairing against [Adaptive partial screen](radial-screen-control.md), and the physical realization against [Fixed spectator tube](fixed-spectator-tube.md) and [Fixed spectator reach](fixed-spectator-reach.md). A further independent algebra check gave the same entropy, allowance, endpoint, and parameter-rate conclusions.

## Equation audit

| Source equation | Result and check |
| --- | --- |
| (1)–(2) | Pass. The hypotheses place every retained screen in occupation at most \(64q^2=O_{A_0}(n)\), while \(9q\le n\) supplies the carrier and frame rank conditions. The invariant corner need not be a singlet. |
| (3) | Pass. The displayed allowance covers the vertical cost, corner Young inequality, orbit and base density, and both normal Jacobian contributions. Its parameters remain independent of the common trial-state construction except through their explicitly chosen radius and precision. |
| (4) | Pass. Localization loses at most \(\log J\), charge pairing loses exactly the averaged \(\log d_\lambda\), and all later maps are branchwise isometries followed by mixtures. |
| (5) | Pass. Adding (13) and (14) gives precisely the original total energy plus \((k-1)\langle T_n\rangle\) and the two displayed allowances. |
| (6) | Pass. The complete corner Yukawa norm is at most \(24\sqrt K\,n^2\); subtracting that lower bound from the input energy bounds all three positive corner terms together. |
| (7) | Pass after clarification. These are chosen uniform numerical gap bounds, with \(h=c_0\Lambda^2q/n\), rather than uncontrolled actual least eigenvalues. Both actual inertia operators dominate the selected bounds. |
| (8) | Pass. Gauge-invariant multiplication cutoffs preserve the averaged multiplication and charge observables, retain both support conditions, and have rank-\(n\) IMS error \(O(n/(\Lambda^2q^2))\). |
| (9) | Pass. The normalized Schur singlet pair has the exact entire corner marginal and removes one maximally mixed charge factor. |
| (10) | Pass. Each flavor branch uses its own whole-screen Gram inverse, with one full normal cutoff and one common Gaussian precision. The occupation-band tail bound is uniform before any flavor average. |
| (11) | Pass. The original corner fermion factor is external to the screen Gram and fiber map, so the exact operator identity survives arbitrary screen charge mixing and correlations. |
| (12) | Pass. Both inequalities act on the complete physical rank-\(M\) fermion Fock space. No selected occupation, partial fermion representation, or independence assumption enters. |
| (13) | Pass. The four kinetic estimates concern the identical normalized branch state. Their leading corner coefficient is initially \(kn/M\), and the source safely enlarges it to \(k\). |
| (14) | Pass. Apply the deterministic block bounds, average localization, and only then use the original energy bound. There is no assumption that each normalized branch has energy at most \(E_0n^2\). |
| (15) | Pass. Center neutrality gives integral zero-sum highest weights, the Casimir bounds \(n\ell_\lambda\), and the mixed tensor realization has dimension at most \(n^{2\ell_\lambda}\). |
| (16)–(17) | Pass. The explicit rates follow with constants independent of all varying parameters. The kinetic coefficient error gives the largest displayed power. |

## Uniform gap and support

The localization source gives a rectangular gap on each nonzero branch and a separate spectator adjoint gap. Trace compensation changes the two scalar block centers by opposite amounts whose difference is exactly the chosen spectator translation, so it preserves the rectangular operator used by that theorem. A scalar translation also leaves the spectator adjoint gap unchanged.

The initial recovery wording stated only lower bounds for \(c,g,h\). That sufficed for inverse-gap kinetic estimates but did not explicitly supply the upper scale on the chosen radius required by the potential source. The revised equation (7) resolves this by selecting

\[
c=c_0\Lambda^2q/n,\qquad g=g_0\Lambda^2,
\qquad 0<c_0\le g_0,
\qquad h=c_0\Lambda^2q/n.
\]

Consequently

\[
a^2=\frac{c_0\kappa^2\Lambda^2q}{576n}.
\]

This is both the sufficient radius for the kinetic construction and the required upper radius scale for the multiplication comparison. Since \(\kappa<1/2\), the support lies strictly inside the improved injective cone, whose width is \(\sqrt{h_{\rm actual}}/48\). A larger actual gap does not change the state.

The spectator scalar joint commutant is needed in addition to the rectangular gap for the associated-bundle description and normal dimension. At \(q=1\), the traceless spectator algebra is zero, its gap inequality is vacuous, and its orbit and inverse-inertia terms are omitted. The translation theorem can use any fixed positive gap parameter in that vacuous inequality. The finitely many other small spectator ranks can be fixed individually, after which the minimum positive gap and maximum operator bound are fixed constants.

## Identical state and physical realization

For every localization branch, the representation pairing uses the eight actual complex cross-normal bosonic directions and the actual cross fermions. The spectator normal and relative-center Gaussian factors complete the real dimension

\[
D=16nq+8(q^2-1)+9.
\]

All these coordinates have one physical Gaussian precision. A skew normal-connection generator therefore annihilates the Gaussian, including when it mixes cross, spectator, and relative coordinates. The remaining derivative acts on the finite-degree polynomial and cutoff and is estimated in the two derivative sources.

The Gram in each flavor branch acts on the direct sum of selected screen carriers. It need not commute with the screen Casimir or total occupation. Its inverse square root still maps this finite direct sum into itself; the uncut image remains in the same full occupation band. The cutoff theorem supplies an operator lower bound on that entire band, and the corner source estimates the actual noncommuting Gram derivative. No inverse of an averaged Gram is substituted for a branch inverse.

The full physical fermion space factors into the original corner modes and the remaining modes. The fiber map is the identity on the original corner factor. Since the corner Yukawa is even in the Majoranas, its graded tensor realization is exactly \(F_n(A)\otimes I\). Thus the isometry identity proves source (11), even for correlated paired states and charge mixing by the screen Gram. The argument preserves the diagonal position/fermion marginal; it makes no claim about the full off-diagonal corner kernel after the controlled map.

Each flavor map retains \(U(n)\times U(1)\) equivariance before averaging. This is the residual condition of the fixed-spectator associated bundle, including relative phase. The exact base determinant and normal half-density then give an isometry into the full physical singlet space. The spectator orbit is part of this physical map, and its derivative is charged by the full fermion generator together with the complete drift

\[
-d_Yu[P_N[K,Y]].
\]

The flavor and translation labels index mixtures of actual physical density matrices. They are not extra physical oscillators, fermions, or singlet conditions imposed only on an averaged density.

## Kinetic allowance

With the selected gaps and radius, the full vertical bound is

\[
T_{\rm normal}\le
C_{A_0}\frac{n^2}{\kappa^2\Lambda^2}.
\]

The normalized corner derivative source gives its allowance
\(C_{A_0}(1+\eta^{-1})n^2/\Lambda^2\). Its Gram and cutoff errors have exponential factors times rank polynomials; those polynomials are uniformly absorbed because \(q\ge1\) and \(q^2\le A_0n\). The common radius cancels the apparent \(\kappa\)-dependence of the connection-horizontal cutoff term, through \(\kappa^2/a^2=576/h\).

The complete fermion and bosonic orbit estimates give \(C_{A_0}n^2/\Lambda^2\). The scalar trace satisfies

\[
\mathcal R\le\frac{2nq}{c}+\frac{q^2-1}{g}
\le C\frac{n^2}{\Lambda^2}.
\]

Substitution into the orbit source's geometric assembly gives coefficients proportional to

\[
\kappa^{-2},\qquad
p_{\kappa,\delta}(1+\eta^{-1}),\qquad
p_{\kappa,\delta},\qquad
1+\frac{1+\delta^{-1}}{(1-\kappa)^2}.
\]

Their sum is bounded by a fixed multiple of source (3). The original corner kinetic coefficient is \(p_{\kappa,\delta}(1+\eta)n/M\). The averaged IMS error is multiplied by at most \(k\), and is also absorbed because

\[
\frac{n}{\Lambda^2q^2}\le\frac{n^2}{\Lambda^2},
\qquad
1+\eta\le2+\eta^{-1}.
\]

This proves (13) with the displayed parameter dependence and without changing the state between estimates.

## Multiplication and localization

The deterministic potential source controls the complete multiplication operator on the same full normal support. Its corner quartic and mass have coefficient \(M/n\), while its corner Yukawa has coefficient one by (11). The required spectator bound includes the scaled classical tuple, translation, and every normal bottom block; it is \(b\le C\Lambda+a\le C\Lambda\).

For the rank-factor error, localization gives exactly

\[
\sum_jp_j\operatorname{Tr}\rho_j(V_n+\mathsf M_{n,m})
=\operatorname{Tr}\rho(V_n+\mathsf M_{n,m}).
\]

Only this averaged quantity is bounded using (6). Indeed,

\[
\|F_n(A)\|
\le8n\sum_I\|A_I\|_1
\le24n^{3/2}R_A
\le24\sqrt K\,n^2.
\]

Thus the rank-factor error is at most \((E_0+24\sqrt K)nq\). The mixed quartic allowance obeys \(Mna^2=O(\Lambda^2nq)\); the remaining deterministic terms are \(nq\) times powers of \(\Lambda\) of degree at most four. Since \(\Lambda\ge1\), (14) follows. This argument permits arbitrarily small localization probabilities and makes no branchwise \(E_0\) assertion.

## Entropy and domain

The localization isometry followed by dephasing its finite label gives

\[
\sum_jp_jS(\rho_j)\ge S(\rho)-H(p)
\ge S(\rho)-\log J.
\]

Every invariant branch has Schur form with charge factor \(I_{V_\lambda}/d_\lambda\). Replacing that factor by one pure normalized conjugate singlet pair preserves the entire corner marginal and removes exactly \(\log d_\lambda\). Gauge-invariant localization preserves the averaged charge probabilities:

\[
\sum_jp_jp_{\lambda|j}=p_\lambda.
\]

All subsequent maps preserve the spectrum in each branch. Entropy concavity for the flavor and translation mixtures proves (4), with no extra carrier-dimension or orbit-volume penalty.

Finite corner Hamiltonian form expectation on the radial support bounds the positive corner kinetic form by (6). The localization source supplies zero extension and Dirichlet approximation on the positive-gap regions. Charge pairing preserves the complete corner marginal and hence its kinetic expectation before the controlled normal map. The full normal cutoff has zero boundary trace, and the corner, orbit, and geometric estimates extend the smooth construction by form closure. These facts put the output in the actual Hamiltonian form domain. The positive-mass oscillator comparison and finite physical fermion dimension bound its entropy from above, so the entropy operations take place among finite-entropy states.

## Explicit rate and scope

An additional assembly check requested an explicit domain distinction in the input statement. Its \(H_{n,m}\) expectation uses the ambient corner quadratic form with the same differential expression and positive scalar regulator, since an invariant input need not be a singlet. The output uses the prescribed physical singlet restriction. The clarified statement preserves the proof and all normalizations.

The corner Hilbert space is center neutral because both coordinates and fermions carry adjoint gauge representations. The integral zero-sum weight convention therefore applies to every retained charge. At the sign cut, the Weyl-term identity gives \(n\ell_\lambda\le C_\lambda\). The mixed tensor realization gives \(d_\lambda\le n^{2\ell_\lambda}\), proving (15). The additional \(\log(256n/q)\) is \(O(\log n)\), so the total entropy loss is \(O_{A_0}(n\log n)\).

For the explicit choice in (16), write \(t=\tfrac14n^{-1/32}\). Then

\[
k=\frac{(1+t)^2}{(1-t)^2},\qquad
k-1=\frac{4t}{(1-t)^2}=O(n^{-1/32}),
\qquad
\mathcal C=O(n^{1/16}).
\]

Since \(\Lambda^2=n^{1/8}\), the normalized scalar kinetic allowance is \(O(n^{-1/16})\). Also

\[
\Lambda^4q/n\le\sqrt{A_0}\,n^{-1/4}.
\]

Combining these with (6) gives exactly the energy rate in (17). The theorem is uniform over inputs satisfying (2), with fixed \(A_0,m,K,E_0\) and fixed spectator-family constants. It does not assert that arbitrary Gibbs corners already obey the charge cutoff, extend the construction to fixed positive \(q/n\), or obtain a full rank-pressure, mass-removal, or low-temperature limit from a mesoscopic recovery step.
