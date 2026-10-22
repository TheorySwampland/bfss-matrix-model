# Binary contact point divisibility

Date: 2026-10-22. Batch: 075. Status: the complete actual compact contact source has an exact point-coupling factor equal to the difference between physical spectral energy and source energy. Its on-shell point Gram is identically zero, while its off-shell family tests precisely the cutoff local-field family. The corresponding finite physical matching Gram and a quantitative narrow source-energy comparison are derived below. No cyclicity of the actual local-field family is asserted. The deduction awaits independent review.

The unit [ENTRY](../ENTRY.md) was read in full. The inputs are the actual [contact source family](stationary-contact-source-family.md), its [local Schur correction](local-stationary-schur-correction.md), and the complete source and pole matching identity in [global transmission](stationary-contact-global-transmission.md). The atom normalization comes from the [forced feedback model](binary-forced-feedback-model.md) and [feedback spectral criterion](binary-feedback-spectral-criterion.md). No earlier certificate was rerun.

## Actual column

Fix \(h\) and the actual physical sector. Write \(H=H_h\) in the common scaled physical energy variable. All dilations and positive-flux normalizations are those of the contact construction. Let \(\epsilon\) be the source-energy parameter, distinct from a physical point eigenvalue \(\lambda\) and from the complex resolvent argument \(z\).

For any specified finite collection of the admitted contact shape profiles and polarization columns, retain its exactly corrected local family
\(U_h(\epsilon):\mathscr A\to\mathscr H_{\rm loc}\).
It solves \((H-\epsilon)U_h(\epsilon)=0\) on the actual contact neighborhood. Its complete incoming pair includes the already recorded local correction. It is not identified with either the original squeezed contact packet or the regular binary detector preparation.

Choose the actual invariant compact cutoff of the global-transmission construction. Its support stays in the exact local neighborhood. Define

$$
V_h(\epsilon)=\chi_hU_h(\epsilon),\qquad
Q_h(\epsilon)=(H-\epsilon)V_h(\epsilon)
=[H,\chi_h]U_h(\epsilon).
\tag{1}
$$

Each output of \(V_h(\epsilon)\) lies in the full physical operator domain. The source \(Q_h\) includes both carrier caps, the lateral and fast collars, all microlocal partition remainders, both physical Cauchy rows, and every complementary component. Source coefficient norms are the actual common finite-family norms. No individual cap is substituted for their sum.

The argument below also applies if the actual cutoff depends on \(\epsilon\), by retaining that dependence in \(V_h(\epsilon)\). No derivative of a cutoff or of a chosen local correction is discarded.

## Point factor

Let \(P_\lambda=\mathbf1_{\{\lambda\}}(H)\), with \(\lambda>0\). Self-adjointness and the operator-domain statement in (1) give, without a limiting absorption estimate,

$$
\boxed{
P_\lambda Q_h(\epsilon)
 =(\lambda-\epsilon)P_\lambda V_h(\epsilon).
}
\tag{2}
$$

For an eigenvector \(\psi\), the equivalent adjoint formula is
\(Q_h(\epsilon)^*\psi=(\lambda-\epsilon)V_h(\epsilon)^*\psi\).
In particular,

$$
P_\lambda Q_h(\lambda)=0,\qquad
Q_h(\lambda)^*P_\lambda Q_h(\lambda)=0.
\tag{3}
$$

Thus complete on-shell contact source columns cannot give a positive point-observation Gram, regardless of the size of their local selected passage coefficient. This is exact for the actual source, not a possible cancellation in an unrelated model.

For two independently retained source energies,

$$
\boxed{
Q_h(\epsilon)^*P_\lambda Q_h(\epsilon')
 =(\lambda-\epsilon)(\lambda-\epsilon')
 V_h(\epsilon)^*P_\lambda V_h(\epsilon').
}
\tag{4}
$$

Equation (4) retains every cross term between columns and every cap in each source. It is a point Gram, so no continuous spectral density is being evaluated at \(\lambda\).

The same argument applies to admitted shape or polarization parameters \(\theta\). Every derivative purely in \(\theta\), when it exists in the stated physical graph, still has zero point coupling at \(\epsilon=\lambda\). If the actual chosen family is \(k\) times differentiable in source energy, differentiation of (2) gives

$$
P_\lambda\partial_\epsilon^kQ_h(\epsilon)\big|_{\epsilon=\lambda}
 =-kP_\lambda\partial_\epsilon^{k-1}V_h(\epsilon)
 \big|_{\epsilon=\lambda},\qquad k\ge1.
\tag{5}
$$

For \(k=1\), the derivative tests the actual cutoff local field. Formula (5) is not a claim of uniform differentiated bounds for a nonunique local correction. The point-factor and Gram identities (2)--(4) require no parameter differentiability at all.

## Entire source family

Let \(\nu\) be a finite source-parameter measure, and suppose the actual columns are square integrable in that measure. The point observation operator on \(\operatorname{Ran}P_\lambda\) is

$$
\mathfrak G_{\lambda,Q}
 =\int P_\lambda Q_h(\epsilon)Q_h(\epsilon)^*P_\lambda\,d\nu(\epsilon)
 =\int(\lambda-\epsilon)^2
 P_\lambda V_h(\epsilon)V_h(\epsilon)^*P_\lambda\,d\nu(\epsilon).
\tag{6}
$$

Consequently

$$
\ker\mathfrak G_{\lambda,Q}
 =\{\psi\in\operatorname{Ran}P_\lambda:
 V_h(\epsilon)^*\psi=0
 \text{ for }\nu\text{-almost every }\epsilon\ne\lambda\}.
\tag{7}
$$

The nonnegative integral proves both directions. If the measure has no atom at \(\lambda\), the source family and cutoff-field family have the same point-observation kernel. If the actual field family is continuous and the support of \(\nu\) accumulates at \(\lambda\), the limiting field at \(\lambda\) is also tested. These statements distinguish an entire source family from its on-shell diagonal. The zero in (3) alone proves neither cyclicity nor invisibility of the entire family.

For finite energies \(\epsilon_j\), define \(\mathcal V=(V_h(\epsilon_1),\ldots,V_h(\epsilon_N))\) on the direct sum of the actual coefficient spaces and
\(D_\lambda=\operatorname{diag}((\lambda-\epsilon_j)I)\).
Then

$$
P_\lambda\mathcal Q=P_\lambda\mathcal V D_\lambda,\qquad
\mathcal Q^*P_\lambda\mathcal Q
 =D_\lambda\mathcal V^*P_\lambda\mathcal V D_\lambda.
\tag{8}
$$

If every selected \(\epsilon_j\ne\lambda\), multiplication by \(D_\lambda\) preserves the range of the projected column family. It can nevertheless make its smallest nonzero singular value small. The selection of finitely many columns from an already spanning continuous family is possible because the physical eigenspace is finite dimensional in the matching chart. The existence of that span has not been established for these actual prepared columns.

## Frozen physical matching

The identity can be assembled using the actual finite matching problem at \(\lambda\), without differentiating its singular inverse. Keep the complete kernel
\(\mathcal K_\lambda=\ker M(\lambda)\), including pole coordinates, and the physical eigenfield reconstruction
\(\Psi_\lambda:\mathcal K_\lambda\to\operatorname{Ran}P_\lambda\).
Its physical mass Gram is

$$
G_\lambda=\Psi_\lambda^*\Psi_\lambda>0.
\tag{9}
$$

Place the entire compact contact source strictly inside the physical core, as in the global-transmission construction. Its exact compatibility map is

$$
\mathcal D_\lambda
 =P_{\mathcal K_\lambda}\mathcal E_\lambda\mathcal U_{i,\lambda}^*,
\qquad
\mathcal D_\lambda q=\Psi_\lambda^*q.
\tag{10}
$$

Here \(\mathcal E_\lambda\) includes the inhomogeneous high-boundary elimination, and \(\mathcal U_{i,\lambda}\) includes every interior pole column. The second identity is the physical Green pairing of that construction. All maps in (10) are frozen at the physical spectral energy \(\lambda\). In particular, no derivative of \(M(\epsilon)^\dagger\) is involved.

The actual source compatibility columns are therefore

$$
\boxed{
\mathcal D_\lambda Q_h(\epsilon)
 =(\lambda-\epsilon)\Psi_\lambda^*V_h(\epsilon).
}
\tag{11}
$$

If an energy derivative is available, its on-shell compatibility column is
\(-\Psi_\lambda^*V_h(\lambda)\).
For an actual finite cutoff-field column map \(\mathcal V\), the exact physical observability test is

$$
\Psi_\lambda^*\mathcal V\mathcal V^*\Psi_\lambda
 \ \ge\ \beta^2G_\lambda.
\tag{12}
$$

Indeed (12) says precisely
\(\|\mathcal V^*\psi\|^2\ge\beta^2\|\psi\|^2\)
for every physical eigenvector \(\psi=\Psi_\lambda x\).
The mass Gram on the right cannot be replaced by the identity in arbitrary matching coordinates. For the complete source columns, insert \(D_\lambda^2\) between \(\mathcal V\) and \(\mathcal V^*\). This gives an explicit finite matrix to evaluate, but local passage positivity supplies no lower bound for it.

## Actual feedback atom

For a fixed physical vector \(q\), let
\(f_q(z)=\mathcal M(z)^{-1}d_q(z)=B_-(H-z)^{-1}q\)
be the unchanged closed-feedback model. Set
\(B_\lambda=B_-|_{\operatorname{Ran}P_\lambda}\).
The prior full-port result makes \(B_\lambda\) injective and gives
\(\Sigma(\{\lambda\})=2hB_\lambda B_\lambda^*\).
Its atomic coefficient is defined even for an embedded eigenvalue:

$$
\mathfrak r_\lambda(q)
 :=\lim_{\eta\downarrow0}i\eta f_q(\lambda+i\eta)
 =-B_\lambda P_\lambda q.
\tag{13}
$$

The spectral theorem gives convergence first in the operator graph of \(H\), so applying its bounded graph trace is legitimate. No meromorphic continuation across the continuous spectrum is needed. Applied to (1),

$$
\boxed{
\mathfrak r_\lambda(Q_h(\epsilon))
 =(\epsilon-\lambda)B_\lambda P_\lambda V_h(\epsilon).
}
\tag{14}
$$

For any finite physical column map \(S\), the exact point Gram is

$$
S^*P_\lambda S
 =2h\,\mathfrak r_\lambda(S)^*
 \Sigma(\{\lambda\})^\dagger\mathfrak r_\lambda(S).
\tag{15}
$$

Thus the complete model sees exactly the Gram in (4), with its on-shell zero. Injectivity of \(B_\lambda\) does not remove that zero or make the prepared cutoff-field Gram positive. The real-axis inverse-square model condition from 074 is not needed for (13)--(15).

## Narrow source-energy interval

There is a quantitative consequence when the actual family has controlled variation. Let \(\mu\) be a probability measure on \([-1,1]\), put \(m_j=\int|x|^j\,d\mu(x)\), and assume \(m_2>0\). Set
\(A(\epsilon)=P_\lambda V_h(\epsilon)\).
For \(|\epsilon-\lambda|\le\delta\), suppose only that

$$
\|A(\epsilon)\|\le M_h,\qquad
\|A(\epsilon)-A(\lambda)\|
 \le L_h|\epsilon-\lambda|.
\tag{16}
$$

These are hypotheses on the actual chosen local-field family; no uniform power of \(h\) for \(L_h\) is imported from the undifferentiated correction theorem.
The point frame for the unchanged sources across that interval is

$$
\mathfrak G_{\lambda,\delta}
 =\int P_\lambda Q_h(\lambda+\delta x)
 Q_h(\lambda+\delta x)^*P_\lambda\,d\mu(x).
\tag{17}
$$

Equations (2) and (16) imply

$$
\boxed{
\left\|\delta^{-2}\mathfrak G_{\lambda,\delta}
       -m_2A(\lambda)A(\lambda)^*\right\|
 \le2M_hL_h\delta\,m_3,\qquad
\|\mathfrak G_{\lambda,\delta}\|
 \le\delta^2m_2M_h^2.
}
\tag{18}
$$

To prove the first estimate, divide (17) by \(\delta^2\), obtaining
\(\int x^2A(\lambda+\delta x)A(\lambda+\delta x)^*d\mu\).
The difference of the two outer products has norm at most
\(2M_hL_h\delta|x|\).
No energy density of the physical spectral measure enters this calculation.

If, in addition, the actual cutoff fields satisfy
\(A(\lambda)A(\lambda)^*\ge\gamma_hP_\lambda\), then

$$
\mathfrak G_{\lambda,\delta}
 \ge\delta^2
 \bigl(m_2\gamma_h-2M_hL_h\delta m_3\bigr)P_\lambda.
\tag{19}
$$

This gives the exact quadratic source-energy loss and the stability budget for a proposed point frame. The unproved quantity is \(\gamma_h\), the smallest eigenvalue of the actual cutoff-field point Gram, together with any desired uniform source-parameter variation bound. A source-independent Hardy estimate or a nonzero local radiation column does not estimate either quantity.

## Scope

The complete compact contact source has identically zero coupling to a physical point kernel on shell. Off shell, its coupling is exactly the physical cutoff-field coupling multiplied by the energy difference, and its full mixed Gram is (4). The finite matching identity (11) and the atom identity (15) compute that same object in the two existing physical representations.

These results preserve all positive atoms and all cancelling source terms. They neither modify the original contact preparation nor transfer the binary detector's small point-overlap estimate to it. They leave a specific actual matrix problem: evaluate the cutoff local-field overlap with the full physical matching kernel, in its physical mass metric. No such lower bound or point-spectrum cyclicity is proved here.
