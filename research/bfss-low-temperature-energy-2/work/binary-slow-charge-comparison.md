# Binary slow charge comparison

For a binary block split, the actual modified slow momentum compares with the complete naturally covariant slow Hamiltonian after retaining one explicit potential anticommutator. The comparison warms the complete slow operator, rather than only its kinetic term, and its scalar cost has the rank-defect scale \(n\Delta/(Ng^2)\). The remaining anticommutator can instead be bounded by a selectable fraction of the original slow quartic potential plus another scalar cost.

This result uses the actual binary-slice charge and its corrected Clifford primitive. It leaves the natural orthogonal normal connection in the slow Hamiltonian; its weighted heat estimate is not replaced by a generic domination claim. It also concerns the original inherited fermion charge. An arbitrary additional auxiliary gauge generator requires a further estimate.

The [entry](../ENTRY.md), [input authority](../input/README.md), and [question](../input/21-bfss-low-temperature-energy.md) were read in full. The Markdown style skill was applied. Inputs are the actual momentum in [moving normal slice density](moving-normal-slice-density.md), the [actual charge Clifford primitive](actual-charge-clifford-primitive.md), its [binary derivative bound](binary-charge-derivative.md), and [covariant slow supercharge](covariant-slow-supercharge.md). This is a new deduction without independent review.

## Actual binary momentum

Split local rank \(n\le N\) into two blocks of ranks \(n_1,n_2\), and put \(\Delta=2n_1n_2\). Let \(G=G_b\), \(M=G^*G\succeq g^2I\), and \(H=G_Y\), with

\[
\max_I\|Y_I\|_{\rm op}<K,
\qquad
\kappa=6K/g,
\qquad
1-\kappa-\kappa^2>0.
\tag{1}
\]

For two blocks, \([\mathfrak m,\mathfrak m]\subset\mathfrak k\). Hence \(H\) takes values in the slow color space, its normal projection vanishes, and the nonlinear normal vector field \(\mathsf K C^*p_Y\) in the actual modified momentum is zero. The remaining momentum is exactly

\[
\widehat p_\mu=p^\nabla_\mu+\mathcal C_\mu,
\qquad
\mathcal C_\mu=\sum_{a\in\mathfrak m}\mathsf A_{\mu a}G_F^a,
\qquad
\mathsf A=2H(M+H^*H)^{-1}.
\tag{2}
\]

Here \(p^\nabla=-iD_b\) is the natural orthogonal normal-bundle momentum. Its horizontal fields have zero divergence in the reference bundle measure. Thus the binary momentum (2) is already symmetric on the compact chart core, and its ordered-to-symmetric divergence correction vanishes. The scalar orbit density has its separate previously proved cost.

Let

\[
H_0^\nabla=\frac1{2N}\sum_\mu(p^\nabla_\mu)^2+V_s+F_s,
\qquad
H_{\rm ch}=\frac1{2N}\sum_\mu\widehat p_\mu^2+V_s+F_s.
\tag{3}
\]

The full original internal Yukawa term \(F_s\) occurs on both sides. No slow or fast singlet projection is introduced.

## Primitive and derivative budget

Let \(S_\alpha^\sharp\) be the corrected cubic primitive, characterized by

\[
\frac1{16}\sum_\alpha
\{t_{\alpha\mu},S_\alpha^\sharp\}
=\frac1{\sqrt N}\mathcal C_\mu.
\tag{4}
\]

Write

\[
\begin{aligned}
F^\sharp&=\overline{\{L_\alpha,S_\alpha^\sharp\}},\\
R_0^\sharp&=-\frac{i}{32\sqrt N}
\sum_{\alpha,\mu}[t_{\alpha\mu},D_\mu S_\alpha^\sharp],\\
W_{\mathcal C}&=\frac1{2N}\sum_\mu\mathcal C_\mu^2.
\end{aligned}
\tag{5}
\]

The proven coefficient, cubic, current-row, and derivative estimates give constants depending only on an upper bound for \(\kappa\) such that

\[
\boxed{
\begin{aligned}
\overline{(S_\alpha^\sharp)^2}&\preceq s^2 I,
& s^2&=C_\kappa\frac{n\Delta\kappa^2}{Ng^2},\\
\|R_0^\sharp\|&\le r_0,
& r_0&=C\kappa\sqrt{1+\kappa^2}\frac{n\Delta}{Ng^2},\\
0\preceq W_{\mathcal C}&\preceq w_0I,
& w_0&=C_\kappa\frac{n\Delta\kappa^2}{Ng^2}.
\end{aligned}
}
\tag{6}
\]

The derivative in (5) is the actual natural horizontal derivative, including its motion of \(Y\). The bound is not obtained by freezing \(Y\) while differentiating \(b\). The current and cubic estimates act on the full original rank-\(n\) fermion module.

Let \(\overline{\mathcal C}_{\rm curv}\) denote the natural slow-Clifford curvature contraction. Its positive reference-number majorant is

\[
-\mathcal W\preceq\overline{\mathcal C}_{\rm curv}\preceq\mathcal W,
\qquad
\mathcal W=\frac{18n}{Ng^2}N_{0,\rm b},
\tag{7}
\]

where the two block ranks sum to \(n\). A larger uniform constant would also suffice. The exact averaged-square identities combine into

\[
\boxed{
\begin{aligned}
H_{\rm ch}+F^\sharp
={}&\overline{(Q^\nabla_{s,\alpha}+S_\alpha^\sharp)^2}
-\overline{\mathcal C}_{\rm curv}-R_0^\sharp
-\overline{(S_\alpha^\sharp)^2}+W_{\mathcal C},\\
\overline{(Q^\nabla_{s,\alpha})^2}
={}&H_0^\nabla+\overline{\mathcal C}_{\rm curv}.
\end{aligned}
}
\tag{8}
\]

Every first-order charge coefficient is reproduced exactly by (4); no additional Clifford defect remains in (8).

## Complete slow comparison

For \(0<\eta<1\), apply the lower and upper vector-square inequalities to \(Q^\nabla_{s,\alpha}+S_\alpha^\sharp\), then average. Equations (6)–(8) give

\[
\boxed{
\begin{aligned}
H_{\rm ch}+F^\sharp
&\succeq(1-\eta)H_0^\nabla
-\eta\mathcal W-r_0-\eta^{-1}s^2,\\
H_{\rm ch}+F^\sharp
&\preceq(1+\eta)H_0^\nabla
+\eta\mathcal W+r_0+\eta^{-1}s^2+w_0.
\end{aligned}
}
\tag{9}
\]

These are local quadratic-form inequalities. They compare the full kinetic, quartic, and Yukawa terms together. The curvature cost has coefficient \(\eta\); it does not arise from squaring the unbounded bosonic rotation connection.

The original bracket term satisfies \(\overline{L_\alpha^2}=V_s\). Hence a second Cauchy–Schwarz inequality gives, for every \(\delta>0\),

\[
\boxed{
-\delta V_s-\delta^{-1}s^2I
\preceq F^\sharp
\preceq\delta V_s+\delta^{-1}s^2I.
}
\tag{10}
\]

Removing \(F^\sharp\) from (9) therefore proves

\[
\boxed{
\begin{aligned}
H_{\rm ch}
&\succeq(1-\eta)H_0^\nabla-\delta V_s-\eta\mathcal W
-E_{\eta,\delta},\\
H_{\rm ch}
&\preceq(1+\eta)H_0^\nabla+\delta V_s+\eta\mathcal W
+E_{\eta,\delta}+w_0,\\
E_{\eta,\delta}
&=r_0+(\eta^{-1}+\delta^{-1})s^2\\
&\le C_\kappa\frac{n\Delta}{Ng^2}
\left[\kappa+\kappa^2(\eta^{-1}+\delta^{-1})\right].
\end{aligned}
}
\tag{11}
\]

The explicit \(\delta V_s\) is a slow potential debt. Its conversion into an admissible complete slow comparison requires the same kind of radius or compatible supercharge estimate as the physical normal vacuum debt. Equation (11) does not call that potential subtraction a temperature change.

An unchanged positive scalar mass regulator may be added to both Hamiltonians. Inequalities (9) and (11) remain valid with the mass included in \(H_0^\nabla\): the unused fraction in the lower bound is nonnegative, and the upper bound only becomes weaker. No regulator removal is made in this note.

## Fast-energy meaning and boundary

For the fixed reference bosonic energy \(R_{0,\rm b}=gN_{0,\rm b}\), equation (7) gives

\[
\eta\mathcal W
\preceq\frac{18\eta n}{Ng^3}R_{0,\rm b}.
\tag{12}
\]

On a small relative internal tube, the actual positive normal bosonic excitation \(K_{\rm b}(b)\) may instead be used:

\[
\eta\mathcal W
\preceq C\eta\frac n{Ng^3}K_{\rm b}(b)
+C\eta\varepsilon^2\frac{n\Delta}{Ng^2}I.
\tag{13}
\]

This is a statewise form inequality, supplied by the comparison of reference and instantaneous annihilators. The scalar physical vacuum energy and higher normal interactions remain separate.

The result reduces the original binary fermionic charge to a controlled cubic and scalar derivative cost, while retaining a natural number-preserving normal connection. It does not prove a weighted heat estimate for that remaining connection or replace a full-fiber heat envelope by an unproved Dirichlet envelope. All displayed comparisons hold on compact chart cores and pass to compatible Dirichlet form closures; they are not operator inequalities between compressed heat semigroups.

Finally, the original physical Gauss equation may also contain an earlier auxiliary representation. Its generator must then be added to the charge in (2). The finite-fermion current and cubic norms in (6) do not bound an arbitrary such generator. Thus (9)–(13) are a comparison for the actual original fermion module, not yet a representation-uniform closure of a recursive auxiliary induction.
