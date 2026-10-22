# Actual source reduction to small relative commutators

The complete exterior current can be reduced, with a mass-integrable error, to configurations whose commutators are small relative to their squared radius. This is an actual-Gibbs statement and needs neither an operator-norm cutoff nor a decomposition into separated clusters. It supplies a normalized Hilbert–Schmidt input for geometric approximation, but it does not supply the thin separated block geometry required by the present reset comparison.

The [entry](../ENTRY.md) was reread in full. The argument uses the existing [full source Ward estimate](spectral-center-probe.md#source-estimate), [exterior reduction](exterior-supercharge-current.md), and [actual radius moment](radius-packing-control.md). The forum is closed and no partner unit is used.

## Complete bad-region current

At a matrix configuration put

\[
w(X)=\frac{W(X)}{N^2}=\frac1{2N}\sum_I\operatorname{Tr}X_I^2,
\qquad
v(X)=\frac{V(X)}{N^2}
=\frac1{2N}\sum_{I<J}\|[X_I,X_J]\|_{\rm HS}^2.
\tag{1}
\]

For \(0<s\le1\), write \(\ell(s)=\log(e/s)\). The established estimates, uniformly for \(\beta\) in a compact positive interval, are

\[
\langle w\rangle\le C\ell(s)/s,
\qquad \langle v\rangle\le C s^{-1/2}\ell(s)^{1/2},
\qquad \langle w^2\rangle\le C\ell(s)/s^3.
\tag{2}
\]

Fix \(0<\delta<1\), and let \(\eta(s)>0\). Choose a smooth real gauge-invariant scalar \(0\le\chi\le1\) supported in

\[
w\ge s^{-\delta},\qquad v\ge\eta(s)w^2.
\tag{3}
\]

Slightly nested thresholds allow an ordinary smooth partition between this region and its complement. Define the entire localized source current

\[
j_\chi=\frac1{16N^2}\sum_{\alpha=1}^{16}
\left\langle i[Q_\alpha,\chi C_\alpha]\right\rangle.
\tag{4}
\]

The original supercharge is used, including every derivative of \(\chi\). The exact Ward identity and Duhamel Cauchy–Schwarz imply

\[
\frac{|j_\chi|}{s}
\le\beta\sqrt{\langle w\rangle\langle\chi^2w\rangle}.
\tag{5}
\]

On the support (3),

\[
\chi^2 w\le\frac{v}{\eta w}\le\frac{s^\delta}{\eta}v.
\tag{6}
\]

Equations (2), (5), and (6) prove

\[
\boxed{
\langle\chi^2w\rangle
\le C\eta(s)^{-1}s^{\delta-1/2}\ell(s)^{1/2},\qquad
\frac{|j_\chi|}{s}
\le C\eta(s)^{-1/2}s^{\delta/2-3/4}\ell(s)^{3/4}.}
\tag{7}
\]

These are bounds for the actual Gibbs position observable and the complete current, with constants uniform in rank. They do not divide by the probability of the exterior event.

For \(\eta(s)=s^\kappa\), the current envelope is mass integrable whenever

\[
\boxed{0<\kappa<\delta+\tfrac12.}
\tag{8}
\]

If \(\delta>1/2\) and \(0<\kappa<\delta-1/2\), the discarded radius-source weight itself tends to zero. For example, \(\delta=3/4\), \(\kappa=1/8\) gives a current envelope \(C s^{-7/16}\ell(s)^{3/4}\) and a radius-weight bound \(C s^{1/8}\ell(s)^{1/2}\).

The already established interior source estimate is integrable for \(\delta<1\). Combining it with (7) therefore reduces the remaining exterior source to the region

\[
w\gtrsim s^{-\delta},\qquad v/w^2\lesssim s^\kappa,
\]

with a smooth overlap. No IMS estimate is required for this source reduction: the full Ward identity has already kept the cutoff derivatives.

## Normalized matrix input

On that region define

\[
A_I=\frac{X_I}{\sqrt{2w}},\qquad
\tau_N(B)=\frac1N\operatorname{Tr}B.
\]

Then

\[
\boxed{
\sum_I\tau_N(A_I^2)=1,
\qquad
\sum_{I<J}\tau_N\bigl([A_I,A_J]^\dagger[A_I,A_J]\bigr)
=\frac{v}{2w^2}\lesssim\frac12s^\kappa.}
\tag{9}
\]

This is a dimension-free normalized Hilbert–Schmidt statement. It is not an operator-norm bound on the \(A_I\). A small color-rank subspace may still carry a finite fraction of the normalized squared radius, so spectral outliers cannot be erased merely because their rank fraction is small.

The previously referenced unit already proves the required [unbounded Hilbert–Schmidt commuting-approximation theorem](../../bfss-low-temperature-energy/work/valley-commuting-approximation.md#theorem), without an operator-norm hypothesis or discarded spectral tail. That note was accessed read-only; its unchanged proof was not re-audited. With its ordered commutator parameter \(\varepsilon=\sqrt v/w\), it supplies commuting trace-preserving approximants \(C_I\) with

\[
\left(\sum_I\|A_I-C_I\|_{2,N}^2\right)^{1/2}
\le64\left(\frac{v}{w^2}\right)^{1/26244}.
\tag{9a}
\]

In particular (9) is compatible with a full-radius commuting approximation; the lack of an operator-norm cutoff is not an unresolved geometric approximation problem. The theorem itself does not provide separated clusters, smooth projection derivatives, or a Hamiltonian comparison on the resulting neighborhood. The actual configuration measure has also not been replaced by a measure supported on exactly commuting matrices. Transferring the approximating field through the complete Ward current and then controlling that commuting-field current are separate analytic statements.

## Width budget from the existing moments

The current moment estimates alone do not supply the transverse width needed by the local comparison. Even an optimistic normalized Hilbert–Schmidt width \(a_{\rm HS}\), obtained by block compression and removal of centers, only satisfies the pointwise estimate

\[
a_{\rm HS}^2\le2w.
\]

For a smooth source cutoff supported where \(a_{\rm HS}>a\), the consequence of (2) is at best

\[
\langle\chi^2w\rangle
\le\min\left\{\langle w\rangle,\frac{2\langle w^2\rangle}{a^2}\right\}.
\tag{10}
\]

Thus, if \(a=s^{-\gamma}\), the full Ward bound gives only

\[
\boxed{
\frac{|j_\chi|}{s}
\le C\ell(s)\min\{s^{-1},s^{\gamma-2}\}.}
\tag{11}
\]

The second envelope would be integrable only for \(\gamma>1\); the first is not integrable. This is a limitation of these available moment estimates, not a lower bound on the actual bad-region current. Operator-norm width is stronger still and is not bounded by (10) uniformly in rank.

By contrast, the present local interaction error requires \(a^2/R\to0\). The smooth spectral-center source construction uses a longitudinal bandwidth \(L=s^{-\zeta}\), with \(\zeta<1/2\), and buffered separation \(R=s^{-\alpha}\) with \(\alpha<\zeta\). Taking \(a=s^{-\gamma}\) would require \(2\gamma<\alpha<1/2\). The moment-only sufficient condition \(\gamma>1\) in (11) is therefore incompatible with this scheme.

Using the actual longitudinal gaps removes the longitudinal internal amplitude from the interaction comparison. The matching moving-vacuum calculation can also retain a weighted internal longitudinal potential rather than bounding it by a bandwidth. That resolves the original longitudinal-width obstruction; it does not provide transverse-width control. Equation (11) isolates the remaining gap in the proposed global use of those charts.

## Scope of the geometric obstruction

The companion [commuting-cloud calculation](commuting-cloud-cover.md) shows that exact commutativity itself does not guarantee coverage by well-separated blocks of small transverse diameter. A dense nine-dimensional diagonal cloud can satisfy \(v=0\) and the radius moment envelopes while every such retained thin-block family captures a vanishing fraction of its radius source. The statement concerns the specified geometric cover, not the actual BFSS Gibbs distribution and not every possible source decomposition.

Likewise, replacing operator-norm internal control by a normalized Hilbert–Schmidt moment requires a new interaction estimate. The [low-rank commuting-dilation example](hilbert-schmidt-interaction-obstruction.md) hides large internal compressed commutators behind off-block cancellation. It does not disprove (7) or (9), but it obstructs retaining the entire internal Hamiltonian using only the proposed Hilbert–Schmidt error. That note also proves a positive fermionic estimate using a weighted Hilbert–Schmidt radius; the obstruction concerns the complete bosonic fiber comparison, with its stated frozen-fiber scope.

The positive global result here is (7)–(9): a complete-current reduction in the actual Gibbs state to normalized tuples with small relative commutators. Obtaining separated physical reset charts, controlling spectral tails of the original source, or using a different source-dependent decomposition remains necessary. No conclusion about the original BFSS thermal proposition is inferred from geometric examples alone.
