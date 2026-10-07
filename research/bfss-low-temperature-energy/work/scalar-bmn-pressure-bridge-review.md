# Scalar–BMN pressure bridge review

The proposed bridge passes the independent algebraic and limit audit, subject to the domain qualification below. The Spin(9) average strengthens the upper comparison and removes the temperature rescaling. This is a conditional transfer theorem; it supplies neither the BMN radius hypothesis nor a scalar pressure limit at fixed positive mass.

## Comparison

Write \(p_{N,m}=N^{-2}\log\operatorname{Tr}e^{-\beta H_S(m)}\), \(b_{N,\mu}=N^{-2}\log\operatorname{Tr}e^{-\beta H_B(\mu)}\), and \(H_S(m)=H_0+m^2W\). The identities and normalization are those of [the deformation bound](deformation-bound.md).

All traces are ordinary traces on the complete singlet Hilbert space. The quantities \(e_{X,N}\) and \(w_{X,N}\) are the corresponding Gibbs expectations of \(H_X/N^2\) and \(W/N^2\).

The supercharge triangle inequality and \(M\le W/9\) give, as closed quadratic forms,

\[
H_B(\mu)\le\left(1+\frac{\mu^2}{9m^2}\right)H_S(m).
\]

Consequently \(p_{N,m}(\beta)\le b_{N,\mu}(\beta/(1+\mu^2/(9m^2)))\). No operator monotonicity of the exponential is needed. If BMN compactness is unavailable, use the scalar eigenbasis and spectral Jensen inequality to compare the traces, allowing the BMN trace to equal \(+\infty\).

There is a stronger comparison. Spin(9) averaging gives

\[
\int M_R\,dR=\frac{W}{18},
\qquad
\int(B_0+S_0)_R\,dR=0.
\]

The scalar Gibbs state is Spin(9)-invariant. Its mixed expectation is therefore zero, and Gibbs variation yields

\[
b_{N,\mu}(\beta)
\ge p_{N,m}(\beta)
+\beta\left(m^2-\frac{\mu^2}{18}\right)w_{S,N}(\beta,m).
\]

In particular,

\[
p_{N,m}(\beta)\le b_{N,\sqrt{18}m}(\beta).
\]

For a BMN Gibbs state with finite energy and finite \(W\) moment, Cauchy–Schwarz applied to \(Q=Q_\mu-\mu S\) gives

\[
p_{N,m}(\beta)\ge b_{N,\mu}(\beta)
-\beta\left[
\frac{2\mu}{3}\sqrt{e_{B,N}(\beta,\mu)w_{B,N}(\beta,\mu)}
+\left(\frac{\mu^2}{9}+m^2\right)w_{B,N}(\beta,\mu)
\right].
\]

All constants and signs in these inequalities are correct.

## Domain

Use the nonnegative closures of the joint supercharge forms on invariant compact smooth vectors. The radial cutoff and local smoothing argument in [the operator review](operator-review.md#domain-check) applies to \(Q_\mu\) with the same cutoff commutator as for \(Q\). It establishes a common core after adding the \(W\) form. The two supercharge triangle bounds then identify

\[
D(q_B)\cap D(W^{1/2})=D(q_0)\cap D(W^{1/2}).
\]

Thus finite BMN energy and finite \(W\) expectation place the trial state in the scalar form domain. Finite heat trace at a smaller inverse temperature guarantees the finite BMN energy and entropy required by Gibbs variation. If only the \(W\) moment is assumed finite while \(e_B=+\infty\), the displayed lower estimate is merely the trivial extended inequality.

For the rotation argument, interpret the mixed term as the polarized supercharge form, with bound \(2\sqrt{q_0q_M}\). The scalar Gibbs state has finite \(H_0\) and \(W\) expectations, so this mixed form is integrable. Core averaging extends to it without requiring a separate absolute cubic or third-radius moment. State the averaged Hamiltonian identity on the scalar form domain, rather than asserting an unproved equality between unrestricted operator domains.

## Limit

Suppose \(I\subset(0,\infty)\) is open, \(b_{N,\mu}(\beta)\to b_\mu(\beta)\in\mathbb R\) for every fixed sufficiently small positive \(\mu\) and every \(\beta\in I\), and \(b_\mu(\beta)\to b_0(\beta)\in\mathbb R\) pointwise as \(\mu\downarrow0\). The extra uniform BMN energy hypothesis is redundant: for \(\beta-h\in I\),

\[
0\le e_{B,N}(\beta,\mu)
\le\frac{b_{N,\mu}(\beta-h)-b_{N,\mu}(\beta)}h.
\]

First taking the rank upper limit and then taking \(\mu\downarrow0\) gives a finite upper bound from the corresponding two values of \(b_0\).

If, at each \(\beta\in I\),

\[
R_\mu(\beta):=\limsup_{N\to\infty}\mu^2w_{B,N}(\beta,\mu)
\longrightarrow0,
\]

then the upper comparison with \(\mu=\sqrt{18}m\), and the lower comparison with \(m=c\mu\) for any fixed \(c>0\), give

\[
\lim_{m\downarrow0}\limsup_{N\to\infty}p_{N,m}(\beta)
=\lim_{m\downarrow0}\liminf_{N\to\infty}p_{N,m}(\beta)
=b_0(\beta).
\]

The outer pressure limits exist because both rank envelopes are monotone in the scalar mass. The lower error is bounded by \(\beta[(2/3)\sqrt{E_\mu R_\mu}+(1/9+c^2)R_\mu]\), where \(E_\mu=\limsup_Ne_{B,N}\), and vanishes under the stated assumptions. No uniformity in \(\beta\) is necessary; the radius condition must hold on the interval if the subsequent energy conclusion is claimed throughout that interval.

At a differentiability point of the finite convex function \(b_0\), scalar convex secants imply

\[
\limsup_{m\downarrow0}\limsup_{N\to\infty}e_{S,N}(\beta,m)
=\liminf_{m\downarrow0}\liminf_{N\to\infty}e_{S,N}(\beta,m)
=-b_0'(\beta).
\]

Apply the pressure result at \(\beta-h,\beta,\beta+h\), then let \(h\downarrow0\). This does not establish any inner fixed-mass scalar rank limit.

## Final draft

The [final bridge draft](scalar-bmn-pressure-bridge.md) passes the additional check. Its equation (8) is the exact relative entropy identity: the scalar Gibbs entropy and its trial BMN form energy are finite, and the latter equals the scalar energy at \(\mu=\sqrt{18}m\). Thus finiteness of the BMN partition function suffices for that identity; finite energy or radius in the BMN Gibbs state itself is unnecessary there. Equation (12) uses the correct coefficient \(1/9+1/18=1/6\). Its equation (16) may use actual outer limits because the upper and lower nested secant bounds both converge to \(-b_0'(\beta)\), even though scalar energy is not monotone in the mass. The draft explicitly retains common-form admissibility in the reverse estimate, so no extra domain conclusion is silently assumed.

## Provenance

Promoted on 2026-10-07 from the preserved [working review](../msg/coefficient-bridge19-review.md), SHA-256 `d9ce3f1cf6e36a4f5632f9323036d0fb03254d41d7d29f5c8698047645edbee6`. Its checked [working proof](../msg/coefficient-bridge19.md) has SHA-256 `e29dde320b0ade1c605a30ecc7b77c8f661d36ad3f6fbd23ef6b1ef17e73934b`. Local links and the title were adjusted; all review arguments and mathematical displays were preserved.

The independent review covers equations (1)–(16) of the [canonical proof](scalar-bmn-pressure-bridge.md), including the final relative entropy and matched-mass pressure-gap checks. The research lead subsequently read the complete nineteen-equation proof and complete review, passed the mathematics and ordered-limit scope, and separately verified the three primary-source scope statements in the full-trace upper-bound test. The proof's provenance records the retrieved spectral-paper PDF hash. These checks preserve the distinction between unconditional comparisons, conditional thermal transfer, and the unproved target limits.
