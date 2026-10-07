# Balanced potential pin task

The [complete defect comparison](../work/complete-defect-rank-comparison.md) currently keeps the full potential pin global and puts only Gram and Yukawa pins in its canonical corner. The [corner variance theorem](../work/quartic-corner-variance.md) proves an actual order-N^3 Haar variance at fixed deletion. Determine whether a fixed-weight split with a label-dependent offset makes this existing variance sufficient for a complete potential-pin record and canonical corner comparison.

Read the [entry](../ENTRY.md), [problem](../input/problem.md), complete defect theorem, variance theorem, and [actual mixed moment proof](quartic-corner-moment18.md). Keep those committed sources frozen. This is a proposed mechanism, not a proved result. New derivation and review belong in `msg/`; root owns promotion and commits.

## Proposed split

Use the actual triple-label law and source notation of the complete defect theorem. In particular, the raw potential width is \(w_N=N^{5/4}\), the global center is \(v_s\), and \(v_s(\lambda)=v_s-\lambda c_Vw_N^2/(2\kappa_V)\). Write \(w(Q)=[(\operatorname{tr}Q)^2-\operatorname{tr}(Q^2)]/2\). The raw corner potential has mean

\[
\mathbb E_PV_A=a_VV+b_Vw(Q),\qquad
a_V=\alpha x\left[x-\frac{2(1-x)}{N^2-4}\right],\qquad
b_V=\frac{\alpha x(1-x)N^4}{N^2-4}.
\tag{1}
\]

Fix a scalar \(0<\vartheta<1\) independent of rank, for example one half. Set

\[
m_\xi=a_Vv_s+b_Vw(C_j),\qquad
d_\xi=m_\xi-\vartheta v_s,\qquad
E_\xi=\frac{\kappa_V}{\vartheta(1-\vartheta)w_N^2}
(V_A-\vartheta V-d_\xi)^2.
\tag{2}
\]

The proposed exact identity is

\[
\begin{aligned}
\frac{\kappa_V}{w_N^2}(V-v_s(\lambda))^2+E_\xi
={}&\frac{\kappa_V}{\vartheta w_N^2}
(V_A-\vartheta v_s(\lambda)-d_\xi)^2\\
&+\frac{\kappa_V}{(1-\vartheta)w_N^2}
(V-V_A-(1-\vartheta)v_s(\lambda)+d_\xi)^2.
\end{aligned}
\tag{3}
\]

The excess depends on the actual label but not on the source. This distinction should preserve the exact-source algebra and the direct source derivative. The complementary observable in (3) contains mixed interactions; it is not a pure boundary Hamiltonian and cannot give tensor factorization by itself.

## Actual cost and domain

On every physical branch, the Haar-centered part of \(V_A\) is orthogonal to each invariant scalar multiplier. Hence the proposed actual excess calculation uses

\[
V_A-\vartheta V-d_\xi
=V_A-\mathbb E_PV_A
+(a_V-\vartheta)(V-v_s)
+b_V\bigl[w(Q)-w(C_j)\bigr].
\tag{4}
\]

The first squared term has mean of order N^3; division by \(w_N^2\) gives order \(\sqrt N\). The centered potential pointer costs order one. The quadratic Gram-center error must be proved using the actual noisy pointer and rounding, not by assuming independence of the binned center. Root's candidate bound, with the established \(\langle R^4\rangle\le C_4N^2\), is

\[
\mathbb E\bigl|w(Q)-w(C_j)\bigr|^2
\le\frac{14400C_4}{N^2}+\frac{573840}{N^4}.
\tag{5}
\]

Check every constant and the joint-law interpretation. The underlying error obeys \(C_j-Q=(G+r)/N\), with \(G\) a standard 45-dimensional Gaussian and \(\|r\|\le\sqrt{45}/2\); the rounding variable can depend on the pointer. Since \(b_V=O_k(N)\), (5) would make its contribution harmless. The target is \(\sum p_\xi\langle E_\xi\rangle_{\sigma_\xi}=O_k(\sqrt N)\) on the actual ensemble.

The new positive forms may require the additional multiplication domain of \(V_A^2\). Full \(V^2\) does not pointwise control it: compression of commuting full matrices need not preserve commutativity. Form squares are taken before physical restriction. Specify the common domain, its dense physical core, closedness, and the admissibility of every occupied branch. The established original mixed and radial moments now provide the second raw potential-center moment and fourth Gram-center moment; use these actual results rather than importing them into older proofs that did not need them.

## Record and corner interface

Investigate whether positive ordering permits the old global-pin lattice bound after adding \(E_\xi\), despite its label dependence. Prove the chosen reference's own pin moment by strength variation in that same family. Recheck exact and tangent source domains, first-derivative dominators, and scalar shifts; do not transfer a Gibbs moment between different families without proof.

Under the natural corner dilation \(V_n=x^{-1}V_A\), the potential part of the candidate canonical corner pin is

\[
U^A_{V,\xi}(\lambda)
=\frac{\kappa_Vx^2}{\vartheta w_N^2}
\left[V_n-\frac{m_\xi+\vartheta(v_s(\lambda)-v_s)}x\right]^2.
\tag{6}
\]

Establish the actual mean of this pin, finite charged and singlet heat logarithms, and the exact coupled heat/modular cancellation before stating a rank consequence. The expected allowance is of order \(\sqrt N\), giving a summable normalized order \(N^{-3/2}\). Keep the selected full reference, actual label and charge laws, true boundary terms, and all leading interaction and overlap terms. No improved Haar variance, tensor factorization, combined leading bound, or full thermal limit is implied by the proposed split alone.
