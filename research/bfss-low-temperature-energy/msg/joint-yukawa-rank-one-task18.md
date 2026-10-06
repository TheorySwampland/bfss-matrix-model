# Rank-one Yukawa covariance task

The [entry](../ENTRY.md) and [problem](../input/problem.md) remain the objective. Work only in uniquely owned new messages under this unit; do not modify frozen proofs, status, journal, or commits. Read the completed [twirl](joint-yukawa-twirl18.md) and [separation check](joint-yukawa-separation-check18.md). Their general low-rank bound gives only an adjacent cost of order \(N\); the scalar Clifford part and the actual-channel change already cost order one. The unproved component is the original-Gibbs expectation of an explicit grade-four operator. Seek a sharper contracted bound, rather than repeating the pointwise fermion norm bound.

## Adjacent projector structure

For \(n=N-1\), write the fundamental corner projector as \(P=I-p\), with \(p=|v\rangle\langle v|\) of rank one. With trace-orthonormal generators and \([t^a,t^b]=if^{abc}t^c\), define

\[
A_a=\langle v,t^av\rangle,\qquad
K_{ab}=\tfrac12\langle v,\{t^a,t^b\}v\rangle-A_aA_b.
\]

The root's preliminary tensor expansion suggests the exact identity

\[
(f-T_P)_{abc}
=K_{ae}f^{ebc}+K_{be}f^{aec}+K_{ce}f^{abe},
\qquad
K=\tfrac12P_{\rm off},
\]

where \(P_{\rm off}Z=pZ+Zp-2pZp\) projects onto the real off-diagonal tangent space of the split \(\mathbb C^{N-1}\oplus\mathbb C\). This tangent space has real dimension \(2(N-1)\). At the coordinate projector, any nonzero deleted structure constant has exactly two such off-diagonal legs; this is an alternative check. The tensors with three projected rank-one factors vanish under the alternating trace, and the antisymmetric imaginary part of the single-factor term cancels by Jacobi. Verify signs and indices independently before using the identity.

This represents the deleted structure tensor through a second-order function of a random pure projector. Its covariance requires the fourth pure-projector moment, potentially simpler than the general sixth corner-projector moment. The Haar average must be performed before taking a Fock operator norm if it is to improve the existing deletion-rank estimate.

## Target

Compute or bound the actual invariant variance \(\mathcal V_A=\mathbb E(F_A-aF)^2\), retaining its favorable \(-(1-a)^2F^2\) term, through the reduced tensor. Determine whether it yields a new useful bound in terms of existing moments, the full fermion color Casimir, a bosonic single-trace moment, or an explicitly simpler invariant. An all-state estimate \(\mathcal V_A\le C R^2\), or a comparable physical-form estimate with an order-one adjacent cost, would be significant, but it is a target and is not assumed.

If such an estimate is false, give an explicit rank-scaling example or an exact invariant obstruction. A nongibbs example can rule out only the proposed all-state estimate. It does not settle the original Gibbs moment or the full thermal problem. Seek a concrete new covariance identity or quantitative estimate, with an independent check, rather than only a reformulation of the unknown grade-four expectation.
