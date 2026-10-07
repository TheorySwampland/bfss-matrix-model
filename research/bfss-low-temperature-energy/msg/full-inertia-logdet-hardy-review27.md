# Full inertia determinant Hardy review

The complete [source](full-inertia-logdet-hardy27.md), including every paragraph and all twenty-two numbered displays, passes review after one prose precision correction. Its ambient form theorem is

\[
T_N\ge(11-6\sqrt2)\operatorname{Tr}_{\rm ad}\mathcal I_X^{-1}
\]

on the full original kinetic form domain, with arbitrary finite coefficient space. The actual joint branch/charge consequence (22), including the source's natural corner dilation, also passes.

Lacia reread the complete [entry](../ENTRY.md) and [problem](../input/problem.md), the complete reviewed source, and the relevant premises and interfaces in the [complete defect comparison](../work/complete-defect-rank-comparison.md), especially (1)–(2), (14)–(15), and (17). The kinetic normalization and charge decomposition were also checked against the [actual ensemble derivation](full-defect-ensemble18.md), including its (1), (4), and (11) and the following multiplicity decomposition. This is the sole full-source review by the existing focused collaborator. The source accurately records the shared derivation of the commutator identity, ordered summation, and Bessel estimate; those development checks are distinguished from this complete audit.

## Differential estimate

Displays (1)–(5) use the original kinetic coefficient \(1/(2N)\) and the correct adjoint Casimir \(2N\). The real Hermitian coordinate basis is also a complex orthonormal basis after complexification, so the operator Hilbert–Schmidt trace does not add a dimension factor. The regularized inertia is positive everywhere. Differentiating its logarithmic determinant gives exactly the nonnegative subtraction \(\mathcal B_\epsilon\) in (4)–(5), and \(\Delta\mathcal I=36NI\).

For (6)–(8), the eigenvector is fixed only at the point of calculation. The adjoint representation preserves brackets and gives \(\sum_I[A_I,[A_I,A_t]]=\lambda A_t\). Applying its product rule to \(A_t^2\) verifies (7), including the sign of \(\sum C_I^*C_I\). The derivative map is \(-D_{I,t}\), with \(D_{I,t}=2A_IA_t-A_tA_I\). No derivative of an eigenbasis occurs.

The partial projection in (9) may select part of a repeated eigenspace: it still commutes with the inertia. Hence \(R_j\mathcal I\le I\) and \(\|R_j\|\le r_j\) remain valid. In (10), cyclicity and (7) give the stated formula for \(\mathcal T_j\); normality of the anti-self-adjoint \(C_I\) identifies its last term with \(\mathcal E_j\). The estimates \(\mathcal E_j\le2N\), \(\mathcal T_j\le4N\) yield \(\mathcal S_j\le(6+4\sqrt2)N\) by the direct-sum triangle inequality.

The ordered summation in (12) is valid even at degeneracies. The self-adjoint coordinate derivatives give \(b_{jk}=b_{kj}\), while (8) gives \(\mathcal S_j=\sum_{k\ge j}r_kb_{jk}\). Twice the upper triangle counts every off-diagonal term exactly and the nonnegative diagonal twice. Thus \(\mathcal B_\epsilon\le(12+8\sqrt2)N\operatorname{Tr}R_\epsilon\), and (13) follows with \(c_*=24-8\sqrt2\).

For (14), the family \(E_a/\sqrt{2N}\) is orthonormal in operator Hilbert–Schmidt space. Applying Bessel to \(A_IR_\epsilon+R_\epsilon A_I\), and then the two-term squared-norm bound, gives \(8N\operatorname{Tr}(\mathcal I R_\epsilon^2)\). Only trace cyclicity is used; individual \(A_I\) need not commute with the resolvent. The final bound by \(8N\operatorname{Tr}R_\epsilon\) is spectral. No factor \(d=N^2-1\) is lost.

## Form domain

The exponent \(a=c_*/16\) in (15) maximizes the stated quadratic lower bound and gives \(c_*^2/32=22-12\sqrt2\). The regularized positive function is smooth on the whole configuration space, so the componentwise ground-state identity (16) has no singular-set boundary. A distinct diagonal matrix and a Hermitian matrix connecting every coordinate pair have only scalar common commutant; consequently the inertia determinant is a nonzero polynomial on the traceless configuration space. Monotone convergence followed by compact-core approximation gives (17) on all of \(H^1\). Dividing by \(2N\) gives precisely the coefficient \(11-6\sqrt2\) in (1).

The extension to finite-kinetic density matrices follows by summing nonnegative quadratic forms. Gauge restrictions and finite external representation factors introduce no new hypothesis. The proof retains the full fermion fiber and original measure.

## Actual branch and charge consequence

Displays (18)–(19) correctly use the established actual fixed-mass Gibbs kinetic estimate. The spectral counting inequality is pointwise off the null singular set, and normal position densities assign that set zero probability. The result is a linear bound on the expected fraction of small inertia eigenvalues. It supplies neither a useful rank-independent smallest-eigenvalue lower bound nor a common subspace containing all weak color directions.

Every occupied branch of the cited complete instrument is physical and has finite kinetic mean. For each spatial direction, the real symmetric kinetic covariance is invariant under the irreducible adjoint representation of \(SU(N)\), hence scalar. Its restriction to the embedded corner contributes \(d_n/d_N\), and replacing \(1/(2N)\) by \(1/(2n)\) contributes \(N/n\). This verifies both lines of (20) without any coordinate independence assumption. The original quartic, mass, and Yukawa means are preserved by the instrument, so its work is exactly the increase in kinetic mean. Averaging gives (21), with its own branch law and the cited \(O_k(\sqrt N)\) work allowance.

For (22), the source uses \(Y=A/\sqrt x\), where \(x=n/N\). Thus \(\mathcal I_Y^{-1}=x\mathcal I_A^{-1}\), and \(P_Y=\sqrt xP_A\) makes \(T_n(Y)\) equal to the original mass-\(N\) corner kinetic form after pullback. Multiplying (21) by \(x\) leaves exactly \(\alpha=d_n/d_N\). This verifies the first line of (22). The invariant observable acts as identity on each carrier; tracing \(I_{V_\ell}/d_\ell\) gives one, with no extra carrier dimension. Tonelli applies to the nonnegative inverse-trace and counting terms. Finally \(\alpha/d_n=1/d_N\) gives the second line with the precise actual probabilities \(p_\xi s_{\xi\ell}\). The dilation preserves each branch's existing charge law, and no property of a different conditional ensemble is imported.

## Correction and scope

The review requested one prose correction before (21): the earlier phrase claiming preservation of all original multiplication expectations was too broad. The frozen source now states the proved class, integrable scalar multiplication means and spectral functions of the original Yukawa multiplier, and explicitly names the quartic, mass, and Yukawa means needed for the kinetic-work identity. The corrected paragraph was reread; no displayed formula changed.

The source carefully limits its rank bound to the actual average. Each normalized branch or charged state only inherits the form bound with its own kinetic expectation. The last paragraph correctly distinguishes this ambient estimate from the stronger localized low-spectrum kinetic scaling. No uniform conditional-sector kinetic mean, charged heat ratio, vanishing full frame cost, leading rank-defect estimate, or prescribed BFSS limit is established here.

No mathematical correction remains. The final reviewed source SHA-256 is `31e5fe753419b67a262d12775e5642f0742e0e1ca379e1a3c55d6ab50ddc1e58`.
