# Quartic response task

The [quartic corner variance theorem](../work/quartic-corner-variance.md) and its [review](../work/quartic-corner-variance-review.md) are committed. At fixed positive mass, compact positive inverse temperature, and fixed deletion, the desired original-Gibbs corner variance bound is equivalent to the response estimate

\[
\left\langle\operatorname{Tr}K_0^2\right\rangle_\rho=O(N^4),
\qquad
K_0=\frac12\sum_{I=1}^9\{X_I,\nabla_I V\}-\frac{4V}{N}I_N.
\tag{1}
\]

The [safe mixed hierarchy](quartic-corner-moment18.md) proves every fixed scalar moment at its stated rank scale, but currently bounds (1) only by order N^5. The [physical spike family](quartic-corner-spike18.md) shows why a conclusion for arbitrary singlets based on those scalar scales would be false. Investigate additional information from the actual prescribed Gibbs state, without altering the Hamiltonian, complete physical trace, regulator, or order of limits in the [problem](../input/problem.md).

Read the [entry](../ENTRY.md) and problem in full. Work only in this research unit and temporary storage. Do not read AGENTS2 or modify AGENTS.md. Existing committed proofs, status, journal, and commits remain root-owned. Search and compare prior force, single-trace moment, and kinetic-stress work before introducing a purported new identity.

## Gradient direction

Derive actual quantum thermal identities for the gauge-equivariant fields given by the potential gradient and its radial multiple. A force-square estimate of order N^3, or a radius-weighted force-square estimate of order N^4, would be useful for (1); prove the precise implication, including any use of the actual radial tail. Classical integration by parts is not a quantum Gibbs identity.

Retain the full kinetic stress, matrix Yukawa derivative, and quantum divergence correction. Use actual physical eigenvectors or another valid common-domain argument to justify the thermal passage. Compact radial cutoffs must control all derivative terms; finiteness of scalar multiplication moments alone is not a weighted kinetic estimate. Investigate the exact color/spatial contraction of the Hessian with momenta and the complete Gauss constraint. A bound on the sum of diagonal color currents does not automatically bound the remaining array of currents. State any surviving unsigned stress explicitly.

## Spectral direction

Independently examine invariant nonlinear single-flavor deformations, including the traceless odd matrix powers. Their potential derivative can have a positive divided-difference representation even when the full Hessian of the quartic potential is indefinite. Establish the exact derivative, kinetic stress, Yukawa contraction, and quantum correction before using its sign.

One sufficient probe is an eighth single-trace moment of order N^2, together with a proved Schatten bound for the response. A sharper comparison directly to a positive fifth-power potential response may avoid that moment; any such comparison needs its own finite-matrix proof and independent check. Do not assume joint convexity of the commutator potential, a classical path measure with positive fermion weight, or physical admissibility of a fixed noncentral color deformation. Coordinate with the gradient route so a shared bottleneck is identified rather than counted as two proofs.

## Deliverable

Write new `msg/quartic-response-*18.md` or `msg/quartic-spectral-response18*.md` derivations and independent reviews. Retain exact checked identities and conditional reductions if the target remains open, but distinguish those from an actual improvement of the Gibbs rank bound. Keep the current variance, moment, spike, and instrument sources frozen. Root owns canonical promotion, status integration, and natural commits.
