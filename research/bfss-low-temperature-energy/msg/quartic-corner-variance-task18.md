# Quartic corner variance task

The [potential instrument](../work/quartic-potential-instrument.md) is committed. Investigate the next genuine missing interface: a useful Haar variance bound for the complete corner commutator potential, sufficient to transport or separate its new pin. The [complete defect task](full-defect-source-task18.md) currently keeps that potential pin global and canonically transports only Gram and Yukawa pins. This assignment must not silently change that completed scope.

Read the [entry](../ENTRY.md), [problem](../input/problem.md), and the exact coefficients in [corner coupling flow](../work/corner-coupling-flow.md). Work only in this unit and temporary storage; do not read AGENTS2 or modify AGENTS.md. Existing sources, status, journal and commits remain root-owned.

## Observable and target

Fix deletion k=N-n with n>=2. Let P be the rank-n corner projector, let X_A be the traceless compression inside that corner, and define the ambient-normalized potential by

\[
V_A(X)=\frac N4\sum_{I,J}\|[X_{A,I},X_{A,J}]\|_{\rm HS}^2.
\tag{1}
\]

Put x=n/N and alpha=(n^2-1)/(N^2-1). The exact Haar mean following from the canonical dilation is

\[
\mathbb E_U V_A^U(X)=\alpha x[xV_N(X)+(1-x)W_N(X)].
\tag{2}
\]

Check the normalization independently before use. This is not a scalar multiple of V alone. Both the Gram observable and V are measured in the new actual instrument, so any candidate center must retain the known Gram contribution and its pointer error.

Determine the strongest actual original-Gibbs estimate for the centered Haar variance

\[
\mathcal V_V(X)=\mathbb E_U\left[V_A^U(X)-\mathbb E_{U'}V_A^{U'}(X)\right]^2.
\tag{3}
\]

An O_k(N^2) Gibbs mean would be sufficient for an O_k(sqrt(N)) separation allowance with the existing potential width N^(5/4) and an adjacent-rank splitting weight of order 1/N. This is a target, not an assumed estimate. First derive a correct finite-rank formula or structural bound and test its worst cases. Preserve all low-rank spike and nearly commuting configurations; an invariant-state result or a pointwise obstruction must be distinguished from an actual-Gibbs result.

## Moment probe

The existing force argument may supply further original-Gibbs moments cheaply. For example, a safely truncated square root of V suggests an eigenstate estimate through the scalar IMS identity and

\[
|\nabla\sqrt V|^2\le4NR^2
\quad\hbox{almost everywhere where }V>0.
\tag{4}
\]

Re-derive every domain step: level sets of V do not bound R, so the truncated multiplier does not have a globally bounded gradient. Combined radial cutoffs or another valid form argument are required. A bound of order N^4 for the original Gibbs mean of V^2 may follow from the spectral second moment and the retained-quartic floor, but it does not by itself prove the desired Haar variance. If higher radial moments are used, prove their rank scales rather than assuming an operator-square inequality.

Test whether a bound using only such spectral and radial moments can possibly close. Large diagonal spikes with weak noncommuting perturbations are relevant stress tests: do not replace the derivative response by its trace or infer thermal weight from a configuration-space example. If the desired gain requires a new Gibbs correlation, isolate that correlation precisely and attempt a model-specific estimate.

## Deliverable

Use your existing independent force reviewer and additional help only if useful. Write new msg/quartic-corner-*18.md derivation/review files, retaining checked partial results if the target remains open. Report any actual pin transport only after proving its complete domain, actual-law mean, and label-center accounting. Do not claim a new potential-pin factorization from a scalar variance bound. Root owns promotion and integration.
