# Complete block fixed fermion occupation review

## Verdict

**PASS.** All thirty numbered equations and the complete prose of [the fixed fermion occupation source](complete-block-charge-fermion18.md) were read and independently checked. No correction is required. The main estimate is a complete-Fock operator inequality with its stated exact optimal scalar remainder. The fixed reference number is residual-group invariant, and the source correctly limits the resulting representation penalty to the cross fermions.

The [entry](../ENTRY.md), [problem](../input/problem.md), [charge task](complete-block-charge-task18.md), [committed axial theorem](../work/complete-block-axial-heat.md), and its [review](../work/complete-block-axial-heat-review.md) were read in full. The three required prior charge sources were also read in full and compared below. Before reading the new source, this checker independently derived the main split, its weighted coefficient, the parameter optimization, and a two-mode obstruction to nonlinear operator optimization. A second independent checker reached the same conclusions and checked the sharp scalar-block example.

The source and every frozen file remain unchanged by this review.

## Equation audit

| Equation | Result and verification |
| --- | --- |
| (1) | The linear Majorana split and the residual ground energy give the exact coefficient \(\mathcal E_F/(1-\theta)\). The replacement by \(\theta r\mathcal N_0\) is valid for the stated nonnegative \(\theta\). |
| (2)–(5) | The complete oriented cross spaces are invariant under every block adjoint. Their longitudinal signs are constant, so \(J\) is fixed, commutes with \(H\), and anticommutes with \(V\). No internal simultaneous diagonalization is used. |
| (6)–(7) | With \(\{c_i,c_j\}=2\delta_{ij}\), quantization by \(c^{\mathsf T}Mc/4\) gives vacuum energy \(-\operatorname{Tr}|M|/4\). There are exactly \(8d_F\) complex modes, and the weighted number equals \(q(M_0)+E_0\) on the full Clifford module. |
| (8)–(9) | For \(s=1-\theta\ge0\), the displayed residual is exactly \(q(sM_0+V)+sE_0\). Its infimum is \(-\delta_s\), proving optimality of that scalar at the prescribed coefficient. The endpoint \(s=0\) is included. |
| (10)–(12) | The global trace remainder applies without smallness. The physical factor \(1/4\) and trace coefficient \(1/2\) give \(1/8\); the gamma trace then gives \(2\sum_\mu\operatorname{Tr}_F(D_\mu e^{-1}D_\mu)\). The two cap estimates yield precisely \(\min\{8d_F,4N^2\}L^2/r\). |
| (13)–(14) | The choice \(\theta=1/2\) and the triangle-inequality alternative are correct. The exact endpoint remainder is finite; only its quadratic upper estimate diverges as \(s\downarrow0\). |
| (15)–(16) | The balanced scalar blocks satisfy the cap and global tracelessness. Clifford squaring gives the exact remainder. Its quadratic ratio tends to one for each prescribed positive \(s\), proving the stated uniform sharpness. |
| (17)–(19) | Extension to all real \(\theta<1\) is valid for the weighted comparison. Applying it to both signs of \(V\) gives the absolute expectation bound. Restricting to \(0\le\theta<1\) gives the stated positive-part expression. Zero cases use the stated limiting interpretation. |
| (20) | The two-mode pairing normalization gives \(a=t^2/(2r)\). Both negative determinants are correct and disprove the two proposed nonlinear operator upgrades. |
| (21)–(24) | Opposite orientation determinant characters cancel in the balanced sea. The excitation representation is eight copies of the complete complex cross representation, with the displayed full exterior character. The number is fixed and invariant; the weighted number is only a covariant family. |
| (25)–(27) | Cross-root endpoint counting gives both degree bounds, including central charge. The inherited full residual Casimir satisfies \(C_H\le2q^2+bq\). Joint finite isotypic decomposition justifies the maximum in (27), without requiring the left side to commute with the frozen group action. |
| (28) | The relative-center sector has \(8(k-1)\) complex fermions and multiplicity \(2^{8(k-1)}\). It is trivial under \(H\), belongs to the slow factor, and is counted exactly once. |
| (29) | The \(2+1\) polynomial contracts two central-neutral adjoints. It gives a nonzero residual-invariant compact core vector with slow Casimir four and degree two, while \(\mathcal N_0=0\). Thus the claimed limitation holds on the actual physical core. |
| (30) | The bosonic axial ground energy is \(E_0\). Adding it proves the frozen lower bound, but leaves no bosonic occupation penalty if the remaining positive form is dropped. The ensuing trace limitation is correct. |

## Independent operator derivation

Put \(A_F=q(M_0+V)+E_0\), \(K=q(M_0)+E_0\), and \(s=1-\theta>0\). Linearity gives

\[
A_F-\theta K=q(sM_0+V)+sE_0.
\]

The least eigenvalue on the complete Fock space is therefore

\[
-\frac14\operatorname{Tr}|sM_0+V|+sE_0=-\delta_s.
\]

Since \(\operatorname{sign}(sM_0)=J\), \(|sM_0|=sE\), and \(\operatorname{Tr}(JV)=0\), the global trace inequality gives

\[
0\le\delta_s
\le\frac1{8s}\operatorname{Tr}(VE^{-1}V)
=\frac{\mathcal E_F}{s}.
\]

Every comparison is on the full finite Clifford module. No projection onto the residual ground state appears; its ground energy is used solely to compute the optimal scalar lower bound. The argument is also valid when tensored with any spectator coefficient space.

The weighted trace is nonnegative even though \(V\) and \(E\) need not commute. It equals \(\|E^{-1/2}V\|_{\rm HS}^2/8\). Thus \(\mathcal E_F=0\) forces \(V=0\). The equality case underlying the sharpness claim is approached by the actual balanced scalar-block family, not merely by an unrelated Hermitian matrix example.

## Parameter and obstruction

For a normalized vector with \(x=\langle K\rangle\), the same split for \(V\) and \(-V\) gives

\[
|\langle q(V)\rangle|\le sx+\frac{\mathcal E_F}{s}
\qquad(s>0).
\]

Minimizing this scalar expression proves (17)–(18). At \(x=0\), taking \(s\to\infty\) gives zero perturbation expectation. At \(\mathcal E_F=0\), the perturbation itself vanishes. If \(s\) is restricted to \((0,1]\), its constrained minimum gives (19). The frequency-weighted comparison allows negative \(\theta\); the lower comparison by \(\theta r\mathcal N_0\) does not extend in that direction.

The source correctly avoids optimizing separately at every eigenvalue of \(K\). In the two-mode example, \(M_0^2=r^2I_4\), \(V^2=t^2I_4\), and \(\{\operatorname{sign}M_0,V\}=0\), so its trace normalization is indeed \(\mathcal E_F=t^2/(2r)\). The difference for the operator version of (18) is

\[
\begin{pmatrix}0&t\\t&2t\end{pmatrix},
\]

whose determinant is \(-t^2\). For the operator version of (19), the difference is

\[
\begin{pmatrix}t^2/(2r)&t\\t&2t\end{pmatrix},
\]

whose determinant is \(t^2(t/r-1)\). These are exact full-Fock compressions. They isolate the invalid operator inference without invoking a heat trace or gauge projection.

## Representation and physical core

The real spin multiplicities of \(\Gamma^1\) are eight of each sign. Therefore the fixed excitation space contains eight copies of each oriented block representation and its dual. Its infinitesimal generator trace vanishes because the orientation traces cancel. This independently checks the determinant cancellation in (21)–(22); the connected residual group consequently acts trivially on the one-dimensional reference vacuum. The full exterior character and all central weights are retained.

Each weight in degree \(q\) is a sum of \(q\) cross roots. Such a root has total coordinate absolute sum two and at most one endpoint in each block. Applying the triangle inequality gives (25), including the central-neutral specialization used by the earlier charge theorem. The same root has length \(\sqrt2\) and pairing at most \(b\) with \(2\rho_H\), giving (26). These bounds concern representation occurrence in the actual exterior space. They do not claim that every tensor-power extremizer survives Pauli exclusion.

For (29), the components of \(A\chi_S\) transform in the slow adjoint because \(\chi_S\) is invariant. The components of \(Q(z)\chi_F\) transform in the dual fast bosonic adjoint and have zero central weight. Their contraction is invariant and can be chosen nonzero on the strict cap. Both fermion vacua are invariant. A compact smooth residual-equivariant slice vector reconstructs to a compact smooth physical singlet because the actual associated-bundle chart is smooth and \(SU(N)/H\) is compact. The invariant nonvanishing density factor does not change its representation type. Thus the example is a core-level obstruction, rather than a formal tensor-product analogy.

All finite matrices in the main estimate depend smoothly on the ordered background. On the capped region, \(q(V)\) is a bounded multiplication operator: the previously checked \(\|V\|\le4\sqrt2L\) and full Majorana trace norm give \(\|q(V)\|\le16\sqrt2d_FL\). Consequently, if the pointwise statement is integrated over that region, \(K+q(V)\) is a bounded perturbation of the nonnegative multiplication form \(K\). The inequalities extend on \(D(K^{1/2})\), and covariance permits restriction to residual-equivariant vectors. This elementary multiplication-domain observation introduces no derivative connection and supplies no projected heat comparison.

## Prior result and scope

The [cluster charge theorem](../work/cluster-charge-control.md) already contains the balanced fermion sea, the combined reference occupation, and the root-counting charge penalty. It obtains an actual charged heat bound by also controlling a bosonic reference whose frequencies depend on scalar block centers. Its axial amplitude hypothesis is essential to that comparison. The present fermion estimate removes that amplitude hypothesis only from the finite fermion step; it does not replace the combined reference theorem.

The [charge amplitude theorem](../work/charge-amplitude-control.md) uses the full supercharges to control a charge-aligned multiplier, with a representation-dependent scalar error. It does not provide the missing bosonic occupation comparison. The [bounded charge-to-singlet theorem](../work/bounded-charge-singlet.md) proves the stronger kind of heat comparison on its bounded parity-symmetric domain, with its explicit amplitude cost. Those hypotheses are absent from the present axial family.

The source therefore states the strongest verified conclusion accurately: a fixed complete-fermion occupation comparison, exact scalar optimization at a prescribed retained fraction, expectation-level parameter optimization, and complete residual representation bookkeeping. The bosonic comparison and residual projection needed for a physical charged heat theorem remain open. No prior frozen result, regulator prescription, thermal limit, or original problem has been changed.
