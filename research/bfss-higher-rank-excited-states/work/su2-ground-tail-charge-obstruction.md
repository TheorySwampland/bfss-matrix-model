# SU(2) ground tail charge obstruction

Date: 2026-10-25. Batch: 104. The [entry](../ENTRY.md) was read fully, together with the second next step in [status](../STATUS.md). The actual first-order charge equation does not currently prove injectivity of the ground tail map. Its minimal exterior compression retains a compact collar source, while the neutral frozen oscillator admits common-charge evanescent modes with zero fast-vacuum projection. A precise fixed-onset charge estimate would exclude a rapidly decreasing actual ground vector, but that estimate is not established here.

The accepted inputs are the [ground tail and zero response](su2-ground-force-valley-response.md), the [actual exterior construction](su2-zero-resolvent.md), the [retained charge and domain estimate](fixed-rank-retained-supercharge.md), and the supplied [neutral fast oscillator calculation](../input/openai/threshold-bound-state/sections/04-fast-analysis.tex), equation fast:neutral-square. No preceding amplitude, compression or resolvent calculation is repeated. The new deductions await independent review.

## Actual charge equation

Write \(H=H_2\), \(G=\mathbf1_{\{0\}}(H)\), and \(\rho=\langle B\rangle\) in the physical Cartesian space. The sixteen closed physical charges obey \(Q_\alpha^2=H\). Hence an actual ground vector satisfies

\[
\psi\in\bigcap_{\alpha=1}^{16}D(Q_\alpha),\qquad
Q_\alpha\psi=0.
\tag{CO1}
\]

Choose the single proper exterior and normalized compact fast embedding \(J\) of the accepted construction. Put \(P=JJ^*\), \(P^\perp=1-P\), and choose a smooth proper exterior cutoff \(\chi\), zero near its auxiliary boundary and one outside a larger fixed compact set. The projection preserves the minimal charge domain. Therefore

\[
\chi\psi=Jf+g,\qquad P^\perp g=g,
\qquad t_\alpha=[Q_\alpha,\chi]\psi
\tag{CO2}
\]

are actual minimal-domain fields with compact physical \(L^2\) source \(t_\alpha\). Define the charge blocks on these domains by

\[
A_\alpha=J^*Q_\alpha J,\quad
U_\alpha=J^*Q_\alpha P^\perp,\quad
B_\alpha=P^\perp Q_\alpha J,\quad
C_\alpha=P^\perp Q_\alpha P^\perp.
\tag{CO3}
\]

The exact equations are

\[
\boxed{
A_\alpha f+U_\alpha g=J^*t_\alpha,\qquad
B_\alpha f+C_\alpha g=P^\perp t_\alpha,
\quad \alpha=1,\ldots,16.
}
\tag{CO4}
\]

Here \(C_\alpha\) is a closed minimal compression; it is not declared self-adjoint or invertible on unrestricted exterior traces. The complementary Hamiltonian form is
\(\ell_Q[g]=\|U_\alpha g\|^2+\|C_\alpha g\|^2\).
The accepted extraction estimate makes the first term a small fraction of \(\ell_Q\) on a sufficiently large fixed exterior. Together with the full fast gap this gives

\[
\|C_\alpha g\|^2
\ge \tfrac12\ell_Q[g]
\ge c\|\rho^{1/2}g\|^2
\quad\text{on the minimal complementary domain}.
\tag{CO5}
\]

Thus \(C_\alpha\) has a bounded left inverse on its closed range. Equation (CO4) can be written using its Moore–Penrose left inverse as

\[
g=C_\alpha^\dagger
\bigl(P^\perp t_\alpha-B_\alpha f\bigr),\qquad
P^\perp t_\alpha-B_\alpha f\perp\ker C_\alpha^*.
\tag{CO6}
\]

The same \(g\) must satisfy all sixteen equations. Those compatibility requirements remain part of the actual system. Neither (CO5) nor (CO6) removes \(t_\alpha\). In particular, vanishing of the scalar tail amplitude does not justify replacing (CO6) by \(g=-C_\alpha^{-1}B_\alpha f\) with no collar contribution.

The unrestricted exterior equation has a different domain. A decaying solution with nonzero inner trace need not lie in the minimal domain used in (CO5). This is the relevant distinction when attempting to infer uniqueness from the complementary gap.

## Weighted charge identity

The accepted amplitude theorem gives

\[
\mathsf A\psi=0
\quad\Longrightarrow\quad
\rho^p\psi\in L^2
\quad\text{for every finite }p.
\tag{CO7}
\]

For such a vector, bounded truncation and the maximal physical charge domain justify every fixed polynomial scalar multiplier \(w\). The physical charge symbol satisfies
\(c_\alpha(dw)^*c_\alpha(dw)=|dw|^2I/2\).
Consequently

\[
\boxed{
Q_\alpha(w\psi)=-i\,c_\alpha(dw)\psi,\qquad
q_H[w\psi]
=\frac1{16}\sum_{\alpha=1}^{16}\|Q_\alpha(w\psi)\|^2
=\frac12\||dw|\psi\|^2.
}
\tag{CO8}
\]

Summing all charge norms gives this same identity. The overdetermined equation might contain additional information through other contractions, but a gain from the number of charges is not present in (CO8).

For \(w=\rho^p\), its right side has size at most
\((p^2/2)\|\rho^{p-1}\psi\|^2\).
Even if a fixed exterior Hardy lower bound with coefficient \(c_H\) were inserted, the coefficient available for this test would be \(c_H-p^2/2\), together with the cutoff collar terms. It is not positive for arbitrarily large \(p\). The free singlet Hardy coefficient \(121/8\) is not being asserted as the exact full physical coefficient here.

On the complementary component, direct absorption of the polynomial-weight commutator into the fast gap compares \(p^2/r^2\) with \(cr\). This particular argument requires

\[
r^3\gg p^2,\qquad\text{hence an onset }R(p)\gtrsim p^{2/3}.
\tag{CO9}
\]

An exterior onset that moves with the weight cannot be kept fixed while sending \(p\) to infinity to eliminate a given tail. This explains the limit of the existing weighted gap argument; it is not a lower bound for every possible charge estimate.

## Neutral frozen common kernel

Fix one scalar separation and its direction \(e\), and use the exact neutral uncut fast oscillator at that fixed point. Denote its sixteen fast charges by \(E_\alpha\) and its Hamiltonian by \(H_{\mathrm f}\). The supplied formula fast:neutral-square states that \(E_v^2=H_{\mathrm f}\) for every unit real spinor \(v\). Polarization gives

\[
\{E_\alpha,E_\beta\}
=2\delta_{\alpha\beta}H_{\mathrm f}
\quad\text{on the residual-torus-neutral fast space}.
\tag{CO10}
\]

Each positive eigenspace \(\mathscr F_E=\ker(H_{\mathrm f}-E)\), \(E>0\), is finite-dimensional, preserved by every \(E_\alpha\), and orthogonal to the fast vacuum. On \(\mathscr F_E\) set

\[
b_\alpha=\frac{E_\alpha}{\sqrt{2E}},\qquad
a_\alpha=(\gamma\cdot e\,\theta_{\mathrm s})_\alpha.
\tag{CO11}
\]

The \(a_\alpha\) act on the complete sixteen-generator slow Clifford module. In the actual graded tensor product, slow Clifford operators anticommute with the odd fast charges. Thus

\[
\{a_\alpha,a_\beta\}
=\{b_\alpha,b_\beta\}
=\delta_{\alpha\beta}I,\qquad
\{a_\alpha,b_\beta\}=0.
\tag{CO12}
\]

It follows that

\[
d_\alpha=\frac{b_\alpha+i a_\alpha}{\sqrt2}
\quad\text{satisfy}\quad
\{d_\alpha,d_\beta\}=0,\qquad
\{d_\alpha,d_\beta^*\}=\delta_{\alpha\beta}I.
\tag{CO13}
\]

This is a finite-dimensional representation of sixteen canonical annihilation operators. In each irreducible Clifford block their common kernel is the nonzero Fock vacuum line; direct sums preserve its existence. Choose a nonzero \(\Omega_E\) in that common kernel.

Introduce an independent cylinder coordinate \(x>0\) with measure \(dx\), keeping the fast coefficients and \(e\) fixed. Its charges are
\(\mathcal Q_\alpha=E_\alpha-i a_\alpha\partial_x\).
Then the exact cylinder field

\[
\boxed{
u_E(x)=e^{-\sqrt{2E}\,x}\Omega_E,\qquad
\mathcal Q_\alpha u_E=0\quad(\alpha=1,\ldots,16)
}
\tag{CO14}
\]

is square-integrable, decreases faster than every inverse power of \(x\), and has identically zero fast-vacuum projection. It has free nonzero inner boundary trace. Residual torus neutrality is retained because \(\mathscr F_E\) was neutral and the slow module is fixed by that torus.

Equation (CO14) is a result for the frozen cylinder. It is not an actual ground vector, an actual exterior solution, or a field with the prescribed minimal boundary condition. The physical radial density, changing oscillator eigenspace, angular derivative, Gauss reconstruction, compact fast cutoff and lower-order geometric coefficients have not been included in that cylinder equation.

In particular, no Spin(9)-singlet transport, physical Weyl equivariance, or required even parity of a transported \(\Omega_E\) is asserted. The cylinder field cannot be used to disprove a Carleman estimate restricted to actual physical singlets. It does show that residual neutrality, the positive fast gap and the sixteen-charge algebra alone do not exclude a common-charge stable mode.

At the level of a varying leading normal operator, \(E(r)=\varepsilon r\) would select the formal action

\[
\exp\!\left[-\int^r\sqrt{2E(s)}\,ds\right]
=\exp\!\left[-\frac23\sqrt{2\varepsilon}\,r^{3/2}\right].
\tag{CO15}
\]

No solution of the actual transport problem is deduced from this expression.

## Sufficient fixed-onset estimate

The following is a concrete additional estimate that would prove injectivity. Let \(\mathcal C_{\mathrm s}\) be the actual compact smooth physical Spin(9)-singlet core, with the physical gauge condition and required parity imposed. The charge outputs in the estimate remain in their complete physical output spaces; they are not projected back to singlets.

Suppose there were one \(R_0\), a sequence \(\tau_k\to\infty\), and constants \(C_k\) satisfying \(\log C_k=o(\tau_k)\), such that

\[
\boxed{
\|\rho^{\tau_k-1}v\|
\le C_k
\left(
\frac1{16}\sum_{\alpha=1}^{16}
\|\rho^{\tau_k}Q_\alpha v\|^2
\right)^{1/2},
\quad
v\in\mathcal C_{\mathrm s},\qquad
\operatorname{supp}v\subset\{\rho>R_0\}.
}
\tag{CO16}
\]

This is a fixed-onset, large-weight charge estimate. Neither the estimate nor its constants are supplied by the accepted Schur map or complementary gap.

To prove its stated implication, assume \(\mathsf A\psi=0\). Choose a fixed proper invariant cutoff \(\chi_0\), zero near \(\rho\le R_0\), whose derivative is supported in a compact collar ending at radius \(R_2\), and equal to one thereafter. Apply (CO16) first to a compact outer truncation of \(\chi_0\psi\). For each fixed \(k\), (CO7), (CO8) and local regularity allow removal of that outer truncation in both weighted norms. Since \(Q_\alpha\psi=0\),

\[
\|\rho^{\tau_k-1}\chi_0\psi\|
\le C_k R_2^{\tau_k}C_{\chi_0,\psi}.
\tag{CO17}
\]

For every fixed \(R_3>R_2\) and all sufficiently large \(k\), this implies

\[
\|\mathbf1_{\{\rho\ge R_3\}}\psi\|
\le R_3 C_{\chi_0,\psi}C_k
\left(\frac{R_2}{R_3}\right)^{\tau_k}
\longrightarrow0.
\tag{CO18}
\]

Thus \(\psi\) vanishes on an open exterior set. Unique continuation for the actual Cartesian elliptic equation \(H\psi=0\), whose matrix coefficients are polynomial, then gives \(\psi=0\). This proves that (CO16) would make \(\mathsf A\) injective. At-most-exponential growth of \(C_k\) would also suffice after choosing \(R_3/R_2\) larger than its exponential growth factor.

The fixed \(R_0\) is essential. Replacing it by \(R(\tau_k)\to\infty\), as in the direct absorption in (CO9), does not prove (CO18) on any one fixed tail. The frozen construction identifies the stable-mode obstruction that an actual singlet estimate would have to overcome through the full geometry, symmetry and boundary matching. It supplies no contradiction to (CO16) on that actual domain.

## Remaining point

The first-order system gives the exact compatibility equations (CO4)–(CO6), the weighted identity (CO8), and the neutral frozen common kernel (CO14). It does not currently remove a rapidly decreasing physical ground vector. Establishing an estimate such as (CO16), or a weaker actual core/exterior transversality statement that excludes its stable boundary data, remains necessary for this route. Nonvanishing or injectivity of the actual amplitude map is therefore still open.
