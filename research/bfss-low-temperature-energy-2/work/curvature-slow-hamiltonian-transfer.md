# Curvature slow Hamiltonian transfer

On a chart with a quantified relative internal matrix width, the leading normal-curvature loss can be converted from a slow-potential coefficient to a coefficient of the complete slow Hamiltonian. The additional scalar cost is proportional to the rank defect and an inverse square gap. This conversion retains the slow kinetic and Yukawa terms explicitly; it does not infer a temperature comparison from a potential loss alone.

The result is a form comparison for the leading curvature subsystem at fixed reference centers. It does not include all background-dependent normal quadratic terms or establish coverage by such charts. The [entry](../ENTRY.md) was read in full, and the Markdown style skill was applied. The signed curvature inequality and child coefficients are those of [centered normal curvature](centered-normal-curvature.md). The new conversion below has not undergone independent review.

## Fixed chart and complete child Hamiltonian

Use ambient coupling rank \(N\), a retained block of rank \(n\le N\), and children of sizes \(n_w\), with

\[
\Delta=n^2-\sum_w n_w^2,\qquad
q=n-\max_w n_w.
\tag{1}
\]

The reference child centers \(c_w\in\mathbb R^9\) are fixed numerical vectors. Let \(r_{wu}=|c_w-c_u|\ge g>0\). The varying internal child matrices are \(B_I^w\), and define

\[
A_w=\max_{1\le I\le9}\|B_I^w\|_{\mathrm{op}}.
\]

Scalar components of \(B_I^w\) do not contribute to its internal commutator or Yukawa term. The tracefree child variables have the complete inherited Hamiltonian

\[
H_w=T_w+V_w+F_w+sW_w,\qquad s\ge0,
\tag{2}
\]

with \(T_w,V_w,W_w\ge0\), the original sixteen-real-fermion rank-\(n_w\) module, and the unchanged ambient coefficients \(1/N,N\) in its kinetic and quartic terms. The mass term may be omitted by taking \(s=0\). An ordinary internal Dirichlet restriction is allowed. The unrestricted spinor average proves \(H_w\ge0\), and any common gauge constraint may be retained.

Suppose throughout the chart that

\[
\boxed{A_w+A_u\le\nu r_{wu}\qquad(w\ne u)}
\tag{3}
\]

for a fixed \(\nu>0\). Only the weaker individual bounds \(A_w\le\nu r_{wu}\) are needed in the conversion below; the sum form (3) is convenient for the curvature stability premise.

## Internal Yukawa norm

On the complete rank-\(r\) fermion module, Clifford diagonalization of one spatial Yukawa term and the trace norm of the color adjoint action give

\[
\begin{aligned}
\|F(B)\|
&\le4\sum_{I=1}^9\operatorname{Tr}_{\mathrm{ad}}
|\operatorname{ad}(B_I)|\\
&\le8r\sum_{I=1}^9\operatorname{Tr}|B_I|
\le72r^2\max_I\|B_I\|_{\mathrm{op}}.
\end{aligned}
\tag{4}
\]

For the middle inequality, diagonalize \(B_I\) with eigenvalues \(b_j\) and use
\(\sum_{j,k}|b_j-b_k|\le2r\sum_j|b_j|\).
The finite fermion trace is not being replaced by a bosonic quantity: (4) is an operator norm bound for the entire Yukawa matrix. It is valid before any singlet projection.

Consequently, for \(0\le a_w<1\), the exact algebraic decomposition is

\[
\begin{aligned}
H_w-a_wV_w
&=(1-a_w)H_w+a_w(T_w+F_w+sW_w)\\
&\succeq(1-a_w)H_w-72a_wn_w^2A_w.
\end{aligned}
\tag{5}
\]

At this point the last term is still a multiplication bound depending on the internal coordinates. It becomes a scalar chart cost only after using (3). Equation (5) is the extra step absent from a potential-only temperature argument.

## Leading normal curvature

Let \(K_f\ge0\) be the scalar-center bosonic fast excitation operator, \(K_F\ge0\) its balanced fermion excitation operator, and

\[
H_{\mathrm{osc}}=K_f+K_F.
\]

For the leading multiplier
\(C_B=N\sum_{I<J}\langle[B_I,B_J]_R,[Y_I,Y_J]_{R,\mathrm{diag}}\rangle\),
the signed theorem gives, for a fixed \(\varepsilon>0\) and \(0<\eta<1\),

\[
\pm C_B\succeq-\varepsilon K_f-\sum_w a_wV_w,
\qquad
a_w=\frac2{N\varepsilon d_\eta}
\sum_{u\ne w}\frac{n_u}{r_{wu}^3},
\qquad
d_\eta=(1+\sqrt{1-\eta})^2.
\tag{6}
\]

It requires the pair curvature matrices to satisfy
\(\|M_{wu}\|\le\eta\varepsilon r_{wu}^2\).
Under (3), a sufficient condition is

\[
16\nu^2\le\eta\varepsilon.
\tag{7}
\]

All reference gaps and therefore all coefficients \(a_w\) are constant in the chart coordinates. Equation (6) may be integrated over the internal \(B\) variables, since it is a fiberwise form bound in the normal coordinates. No differentiation of an \(a_w(B)\) is being omitted.

Assume \(\varepsilon<1\) and \(\max_w a_w<1\). Combine (5) and (6), and use \(K_f\le H_{\mathrm{osc}}\). This yields

\[
\sum_wH_w+H_{\mathrm{osc}}\pm C_B
\succeq
\sum_w(1-a_w)H_w
+(1-\varepsilon)H_{\mathrm{osc}}
-72\sum_w a_wn_w^2A_w.
\tag{8}
\]

The comparison retains the full child kinetic, quartic, Yukawa and optional mass terms with the same child coefficient.

## Rank-defect scalar cost

The chart width (3) and the exact coefficients (6) imply

\[
\begin{aligned}
72\sum_w a_wn_w^2A_w
&=\frac{144}{N\varepsilon d_\eta}
\sum_{w\ne u}\frac{n_w^2n_uA_w}{r_{wu}^3}\\
&\le\frac{144\nu}{N\varepsilon d_\eta}
\sum_{w\ne u}\frac{n_w^2n_u}{r_{wu}^2}\\
&\le\frac{144\nu n\Delta}{N\varepsilon d_\eta g^2}.
\end{aligned}
\tag{9}
\]

For the last step,
\[
\sum_w n_w^2(n-n_w)
\le n\sum_w n_w(n-n_w)=n\Delta.
\]

Thus the complete statement is

\[
\boxed{
\begin{aligned}
\sum_wH_w+H_{\mathrm{osc}}\pm C_B
\succeq{}&
\sum_w(1-a_w)H_w
+(1-\varepsilon)H_{\mathrm{osc}}\\
&-\frac{144\nu n\Delta}{N\varepsilon d_\eta g^2}.
\end{aligned}
}
\tag{10}
\]

It is a uniform form inequality on the stated relative-width chart. Any additional slow center kinetic term or independent nonnegative auxiliary Hamiltonian can be added to both sides without weakening it. The finite fast fermion space and the full child fermion spaces remain present, with the common residual gauge constraint available throughout.

This statement compares the leading curvature subsystem. It does not assert that the entire original chart Hamiltonian equals the left side: in particular the action of \(B\) on the fast fermions and the other changes of its fast quadratic potential have not been removed.

## Conditional inherited budget

At a genuine cluster-tree node \(v\), suppose

\[
\varepsilon_v=c\frac{q_v}{n_v},\qquad
g_v^2\ge\kappa\frac N{q_v},\qquad
0<c<1,
\tag{11}
\]

and (3), (7) hold there with \(\nu=\nu_v\). The scalar debt in (10) obeys

\[
\boxed{
D_v\le
\frac{144\nu_v}{c\,d_\eta\,\kappa}
\left(\frac{n_v}{N}\right)^2\Delta_v.
}
\tag{12}
\]

For uniformly bounded \(\nu_v\), this sums to \(CN^2/\kappa\), using
\(\sum_v\Delta_v\le N^2\). Every earlier inverse-temperature coefficient is at most one and can only reduce the inherited additive energy cost.

The child-specific coefficients retain the path bound already proved for (6):

\[
\boxed{
\sum_{v\to w\text{ on one path}}a_{v\to w}
\le\frac2{c\,d_\eta\,\kappa^{3/2}}.
}
\tag{13}
\]

Choose \(\kappa\) so the right side is smaller than one. The extra child-Hamiltonian temperature factors in (10) then have product at least one minus that right side. Equation (10), rather than the potential-only estimate, now justifies using these as coefficients of the complete slow Hamiltonians for this subsystem.

The fast factor \(1-\varepsilon_v\) has its separate usual split budget. If another comparison also changes child Hamiltonians, its coefficients and scalar costs must still be accumulated; (13) does not erase them.

## Boundary

The unbounded-valley objection to a potential-only loss remains valid without (3). Here the relative internal width is used expressly to bound the accompanying \(a_wF_w\), and pair weights make that scalar bound proportional to \(\Delta\). No unrestricted comparison \(H-aV\ge(1-a)H-C\) is claimed with a radius-independent \(C\).

The present result controls the leading centered normal curvature and converts its slow potential loss consistently on a specified chart. The remaining internal-background normal terms, the dependence of the matched fast metric on \(B\), ancestor fast-fermion couplings, actual chart coverage, and representation-uniform heat induction are separate. They are still needed for the global angular heat bound and the original ordered thermal limit.
