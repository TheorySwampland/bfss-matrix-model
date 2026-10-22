# SU(3) unfiltered normalized resolvent current

Date: 2026-10-22. Batch: 076. Status: uniform \(C^2\) bounds for the actual normalized ground-reduced resolvent under the unfiltered, child- and parent-ground-corrected geometric conjugate. The proof places the complete second current directly between resolvents. It does not infer a global spectral-cutoff theorem from a localized second current of a fully energy-filtered conjugate. The unit [entry](../ENTRY.md) was reread in full. These deductions await independent review.

## Fixed conjugate

Retain the original physical \(H=H_3=Q^2\), its full ground projection \(\Pi\), and \(P=1-\Pi\). Use the actual original-row lift from [filtered child-ground current](su3-filtered-child-ground-current.md):

$$
D=\sum_{a\ {\rm proper}}L_a^*K_{2,a}L_a,\qquad
K_2=P_2G_2P_2-G_2,\qquad
W=G_3+D,\qquad A=W^0=PWP.
\tag{1}
$$

All frame cross terms, original scalar cuts, and full child spaces in \(D\) remain. No physical energy factor is inserted into \(G_3\) or into \(D\).

The operator \(D\) is bounded and self-adjoint. The actual parent ground image \(W\Pi\) is bounded, so \(A\) is a bounded self-adjoint perturbation of the complete geometric generator \(G_3\), on \(D(G_3)\). It strongly reduces \(P\) and annihilates the whole parent ground space.

The original row maps also give

$$
D:D(Q)\longrightarrow D(Q)\quad\text{boundedly}.
\tag{2}
$$

Indeed the pre-Hardy extraction maps \(L_a\) from the physical charge graph into the complete product graph \(D(S_a)\). The child correction \(K_2\) is bounded on that product graph: its child charge image is bounded, and it commutes with the unchanged outer derivative. The original left row \(L_a^*\), including its padded scalar cuts, maps that graph back to the physical charge graph. Cutoff sources are exactly the original coercive or \(r^{-1}\) sources. The finite parent-ground correction has the same graph boundedness by the actual \(G_3\Pi\) and \(D\Pi\) placements.

For \(0<\delta\le1\), set

$$
R_\delta^\pm=\delta(H\pm i\delta)^{-1}P.
\tag{3}
$$

Then the actual conclusion is

$$
\boxed{
R_\delta^\pm\in C^2(A),\qquad
\sup_{0<\delta\le1}
\left(
\|R_\delta^\pm\|
+\|\operatorname{ad}_{iA}R_\delta^\pm\|
+\|\operatorname{ad}_{iA}^{\,2}R_\delta^\pm\|
\right)<\infty .
}
\tag{4}
$$

Here \(\operatorname{ad}_{iA}T=i[T,A]\). The \(C^2\) assertion uses bounded weak commutators and strong group derivatives. It gives a uniform norm-Lipschitz first orbit derivative, and therefore the uniform noninteger \(C^t\) bounds needed for \(1<t<2\). Norm continuity of the second orbit derivative is not asserted.

## Global first current

Let

$$
B_1=i[H,A].
\tag{5}
$$

The first-current part of the complete-row calculation is unfiltered. Its proper principal is the actual \(H_2,G_2^0\) current plus the free center current; its regular principal is free, and the full fast complement is controlled by its actual gap. All remaining terms have the original charge-endpoint or retained-extraction placement.

The largest unmatched outer order is two, with coefficient \(O(r^{-3})\). It is a form with one derivative on each leg. The unfiltered first-derivative estimate in [physical third-order form](physical-filtered-third-order-form.md), equation (14), already bounds \(\rho^{-3/2}\nabla\) by
\(\mathcal E^2=q_H+\|\rho^{-1}\cdot\|^2\).
Thus no fixed spectral factor is required for the first-current estimate. Parent Hardy and the exact parent compression give

$$
\boxed{
|B_1[u,v]|
\le C\|H^{1/2}u\|\,\|H^{1/2}v\|,
\qquad u,v\in PD(H^{1/2}).
}
\tag{6}
$$

The form is zero when either argument is in \(\ker H\). The complete geometric group preserves the physical form domain, and (2) preserves this property under the bounded correction. Applying the core form identity to bounded spectral regularizations and then removing them proves
\[
\|H^{1/2}e^{itA}u\|\le C_T\|H^{1/2}u\|,
\qquad |t|\le T.
\]
In particular \(H\in C^1(A)\) in the resolvent sense, with its actual form commutator (5).

## Direct second-current placement

Denote the second weak current by \(B_2=i[B_1,A]\), initially on the physical smooth core. Its complete coefficient expansion is the original one in [filtered child-ground current](su3-filtered-child-ground-current.md), equations (12)–(16), including the exact outer order-three kernel. Its coefficient estimates are independent of the energy factors used there. Those factors entered only through the weighted derivative bounds on its two arguments.

The direct normalized-resolvent estimate in [physical third-order form](physical-filtered-third-order-form.md), equations (14)–(18), now gives, for both signs,

$$
\begin{aligned}
\|H^{1/2}R_\delta^\pm\|
+\|\rho^{-1}R_\delta^\pm\|
&\le C\sqrt\delta,\qquad
\|HR_\delta^\pm\|\le\delta,\\
\|\rho^{-3/2}\nabla R_\delta^\pm\|
+\|\rho^{-2}\nabla^2R_\delta^\pm\|
&\le C\sqrt\delta.
\end{aligned}
\tag{7}
$$

The same estimates hold for the corresponding annular square sums. Thus the original extraction and charge-endpoint terms have size \(O(\delta)\) between two such legs. An unmatched outer order \(0,1,2\) has the coefficient and derivative placement in the cited table and has that same bound. Its order-three coefficient is \(O(r^{-9/2})\); splitting its derivatives \(1+2\) uses the two norms in (7) and leaves one inverse radius. Derivatives of its actual kernel are the lower-order terms already retained in that expansion.

The parent-ground correction contributes the exact finite form
\[
Hvv^*+vv^*H,\qquad v=PW\Phi,\quad
\Phi\mathbb C^m=\ker H.
\]
Its placement also has size \(O(\delta)\): \(v\in D(Q)\), \(\rho v\in L^2\), and
\[
\|v^*R_\delta^\pm\|
\le\|\rho v\|\,\|\rho^{-1}R_\delta^\pm\|
\le C\sqrt\delta.
\]
Every term in the actual second current therefore satisfies

$$
\boxed{
\bigl\|(R_\delta^\sigma)^*B_2R_\delta^\tau\bigr\|
\le C\delta,\qquad \sigma,\tau\in\{+,-\}.
}
\tag{8}
$$

Equation (8) is a bounded sesquilinear-form placement on the actual resolvent ranges. It is not a global assertion \(B_2:\dot D(H^{1/2})\to\dot D(H^{1/2})^*\).

## Common-core completion

The form placement (8) must still be identified with a second resolvent commutator. The following domain argument uses only the physical form invariance and (2), rather than an unproved statement that \(D\) preserves \(D(H)\).

For a nonreal unnormalized resolvent \(R(z)=(H-z)^{-1}\), the already proved first commutator gives

$$
A R(z)u
=R(z)Au-iR(z)B_1R(z)u,\qquad u\in D(A).
\tag{9}
$$

The first term belongs to \(D(H)\), and the second belongs to \(D(Q)\), because the left resolvent maps the physical form dual into the form domain. Hence \(R(z)u\in D(A)\cap D(H)\) and \(AR(z)u\in D(Q)\). These are the endpoint domains on which the weak second-current pairing is needed.

Let \(w\) be such an endpoint and use smooth physical radial cutoffs \(\eta_L\). The Hamiltonian graph approximation retains the actual kinetic estimate. On an enlarged shell \(\rho\asymp L\),

$$
\|\nabla(\zeta_Lw)\|
\le C\bigl(\|Q(\zeta_Lw)\|
+L^{1/2}\|\zeta_Lw\|\bigr).
\tag{10}
$$

Since \(w,Qw\in L^2\), this implies
\[
L^{-1}\|\nabla w\|_{\{L<\rho<2L\}}\longrightarrow0.
\]
Together with the \(O(L^{-2})w\) term, it proves
\([H,\eta_L]w\to0\) in \(L^2\).
Thus \(\eta_Lw\to w\) in the actual \(H\) graph. A crude bound using only \(\rho^{-3/2}\nabla w\) would not prove this step.

For the \(A\)-image in the physical form graph, write \(A=G_3+\mathcal K\), where \(\mathcal K\) is the bounded row and parent-ground correction. The scalar coefficient \([G_3,\eta_L]\) is uniformly bounded on the escaping shell and has first derivative \(O(L^{-1})\). The scalar charge product rule therefore gives
\[
[G_3,\eta_L]w\longrightarrow0
\quad\text{in }D(Q).
\]
By (2) and its finite parent analogue,
\([\mathcal K,\eta_L]w\to0\) in \(D(Q)\) as well. Consequently
\[
A\eta_Lw\longrightarrow Aw\quad\text{in }D(Q).
\]
On the resulting compact support, local elliptic regularity gives \(H^2_{\rm loc}\). Ordinary smooth approximation then converges in the Hamiltonian graph and in the displayed \(A\)-image form graph. Averaging over the compact gauge group preserves these convergences and all the actual operators.

The weighted first- and second-derivative estimates in (7), in their unnormalized graph version, show convergence of every annular norm used in the second-current table. Its core identity therefore passes to the resolvent endpoints in (9). This identifies (8) with the actual weak second current in the differentiated resolvent formula.

## Uniform commutator

With the convention in (5), the two bounded weak commutators are

$$
\begin{aligned}
\operatorname{ad}_{iA}R_\delta^\pm
&=-\delta^{-1}R_\delta^\pm B_1R_\delta^\pm,\\
\operatorname{ad}_{iA}^{\,2}R_\delta^\pm
&=-\delta^{-1}R_\delta^\pm B_2R_\delta^\pm\\
&\quad+2\delta^{-2}R_\delta^\pm B_1R_\delta^\pm
B_1R_\delta^\pm.
\end{aligned}
\tag{11}
$$

The first line and its differentiated identity are initially tested on \(D(A)\). Equation (9) and the preceding core completion justify every form pairing.

On \(P\mathscr H\), (6) has the representation
\[
B_1=H^{1/2}C_1H^{1/2},\qquad C_1\in\mathcal B.
\]
The endpoint norms \(\|H^{1/2}R_\delta^\pm\|=O(\sqrt\delta)\) and the middle norm \(\|HR_\delta^\pm\|\le\delta\) give

$$
\begin{aligned}
\|R_\delta^\pm B_1R_\delta^\pm\|&\le C\delta,\\
\|R_\delta^\pm B_1R_\delta^\pm B_1R_\delta^\pm\|
&\le C\delta^2.
\end{aligned}
\tag{12}
$$

The mixed-sign placement (8) also bounds \(R_\delta^\pm B_2R_\delta^\pm\), since the adjoint of one sign is the opposite sign. Equations (8), (11), and (12) prove the uniform bounds in (4).

Finally, the bounded weak-commutator criterion follows directly by integrating the group identity on \(D(A)\): a bounded weak first commutator gives the strong first derivative, and applying the same argument to that bounded commutator gives the strong second derivative. Its uniform bound makes the first derivative norm-Lipschitz. This proves the asserted uniform \(C^t\), \(1<t<2\), without requiring a global relative second-current form.

The conjugate in (1) is fixed, includes the whole child correction, and is used for every \(\delta\). The original \(H_3\) and the fixed penalty reference are unchanged. In particular the result avoids both the unbounded transition term from filtering the whole generator and the loss of child-ground cancellation that would arise from retaining only \(FDF\).
