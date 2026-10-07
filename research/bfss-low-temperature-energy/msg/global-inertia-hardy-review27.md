# Global inertia Hardy review

The complete [source](global-inertia-hardy27.md), including every proof paragraph and all twenty-five numbered displays, passes review. The final statement is

\[
\int_{\{\lambda_3>g\}}\frac{\|f\|^2}{\lambda_1}
\le \frac{32}{81N}T[f]+\frac{5000}{g}\|f\|^2,
\qquad f\in H_0^1(\{\lambda_3>g\}),\quad N\ge2.
\]

Lacia reread the complete [entry](../ENTRY.md) and [problem](../input/problem.md). This is the sole full-source review by the existing focused collaborator, who previously checked the developing commutator contraction and low-spectrum constants. That prior participation is shared development; this review is a separate complete derivation audit, not a claim of blind discovery. The final introduction recording this provenance was also reread before the source hash was taken.

## Identity and contraction

Displays (1)–(3) use the original trace-orthonormal coordinates, Euclidean measure, and kinetic coefficient \(1/(2N)\). The two statements for \(N/\lambda_1\) and \(1/\lambda_1\) have consistent factors of \(N\). The domain is the Dirichlet domain of the actual third-eigenvalue region, with arbitrary finite coefficient space.

For (4)–(8), \(\operatorname{ad}_X\) is self-adjoint on the complex Hilbert–Schmidt space when \(X\) is Hermitian. The commutator \(C_I\) is anti-self-adjoint and normal, so \(C_IC_I^*=C_I^*C_I\). The adjoint trace normalization is \(2N\), including for the anti-Hermitian matrix \([X_I,t]\). Expanding the double commutator of \(A_t^2\) verifies the positive sign of the last term in (7). Direct differentiation gives exactly the signed map in (8). Summing its real Hermitian coordinate basis is the complex Hilbert–Schmidt trace; there is no real-versus-complex dimension factor.

For (9)–(11), the resolvent is taken only on the strong spectral range. The inequalities for \(R_{\rm s}\) and \(R_{\rm s}\mathcal I_X\), followed by (7), give the two terms in (10) without assuming that \(A_t\) commutes with the inertia. Their squared-norm bound is
\(4N(h+2\lambda)/(h-\lambda)\le24N/5\) when \(\lambda\le h/16\). No radius estimate enters.

## Logarithm and assembly

Displays (12)–(17) retain a separated cluster even at the allowed endpoint equalities. The regularized trace logarithm is smooth at internal crossings and zero eigenvalues. The coordinate derivative row has norm at most \(\sqrt2(\sqrt{\lambda_a}+\sqrt{\lambda_b})\), yielding (14), and the full coordinate Laplacian is \(36NI\). The Hessian formula (16) has the correct signs and factor two in both pair sums. Its internal divided difference removes the low-cluster denominator. The strong sum costs at most \(48N/5\) per reciprocal weight, the diagonal term costs \(8\), and the single internal pair costs another \(8\). Thus both bounds in (17) hold, including at \(N=2,k=2\).

The exponent in (18) gives the lower bound \(81N^2W_{k,\delta}/16\). The componentwise ground-state identity in (19), followed by monotone convergence, proves (20) for compactly supported \(H^1\) products without deleting the singular set.

The partition in (21) covers the complete region. Its two low supports use respectively \((k,h)=(2,g)\) and \((1,g/32)\); the third has \(\lambda_1\ge g/1024\). Closed supports meeting the thresholds remain in an open separated-cluster neighborhood. Local Lipschitz regularity suffices for IMS, and the angular cancellation and two transition bounds in (22) give \(67584/g\). In (23), the scalar remainder is bounded by \(5000N/g\), since
\(1024+16\cdot67584/(81N^2)\le1024+270336/81<5000\). This checks both the final constant and the intermediate second-eigenvalue band.

## Domain and scope

The compact-core closure uses the original kinetic norm and the lower semicontinuity of a nonnegative multiplication form. Gauge averaging is compatible with compact support in the invariant open set. The source Hamiltonian Dirichlet domain lies in this kinetic domain under its cited confinement estimate.

The new cutoff estimate (24) is correct: on its transition band, \(|\nabla\kappa_\epsilon|^2\le8\lambda_1/\epsilon^4\le128/\lambda_1\). The proved inverse-inertia integrability makes its derivative term tend to zero. The other kinetic term converges by domination. For compact core vectors, all original multiplication coefficients are bounded on their support, so the same approximation works for quartic, mass, and signed Yukawa forms. Smoothing within the positive-inertia support and then taking a diagonal approximation proves the asserted source-form density. This adds no physical boundary at zero inertia. The determinant is indeed nonzero on an irreducible spin tuple, so its algebraic zero set is null.

The physical kinetic factor in (25) is correct. Its \(O(\log N/N)\) kinetic coefficient remains conditional on the separate frame-row estimate. The source proves neither that frame estimate nor an additional singular logarithmic factor, a heat comparison, control of \(\lambda_3\le g\), or gluing across \(\lambda_3=g\). The prescribed rank, mass, and temperature limits remain open.

No mathematical correction remains. The final reviewed source SHA-256 is `92a3265a74e65448b92fab26bd46cc55c3c8f82011ee293a8f82444dfaeb04fd`.
