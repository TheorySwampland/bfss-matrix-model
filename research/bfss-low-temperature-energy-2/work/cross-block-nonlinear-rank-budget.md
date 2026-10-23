# Cross-block nonlinear rank budget

A bounded operator-norm tube gives a rank-defect bound for the entire nonlinear transverse supercharge remainder. For a block split of rank defect \(\Delta=N^2-\sum_i n_i^2\), the bound is \(L_\alpha(Y)^2=V(Y)\le144\Delta K^4\), where \(K=\max_I\|Y_I\|_{\mathrm{op}}\) and every diagonal block of \(Y_I\) vanishes. It remains valid for an arbitrarily unbalanced split. The resulting ordinary heat comparison preserves the positive square of the remaining supercharge.

The [entry](../ENTRY.md) was read in full. The potential, Yukawa, and Majorana conventions are those in [Yukawa curvature and cubic current](yukawa-curvature-current.md); the single-index identity \(L_\alpha^2=V\) and angular form convention are recorded in [global angular-square pressure](global-angular-square-pressure.md). This note gives a local bounded-perturbation estimate, not a global normal-coordinate construction or a completed heat induction. The deduction has not undergone independent review.

## Rank defect

Fix orthogonal projections \(P_1,\ldots,P_k\) with ranks \(n_1,\ldots,n_k\), summing to \(N\). Assume

\[
P_iY_IP_i=0\quad\text{for every }i,I,
\qquad Y_I=Y_I^*,\qquad
\max_{1\le I\le9}\|Y_I\|_{\mathrm{op}}\le K.
\tag{1}
\]

Set

\[
n_*:=\max_i n_i,\qquad q:=N-n_*,\qquad
\Delta:=N^2-\sum_i n_i^2.
\tag{2}
\]

Relative to a largest block and its complement, each transverse matrix has the form

\[
Y_I=\begin{pmatrix}0&A_I\\A_I^*&B_I\end{pmatrix}.
\]

Its image in the largest block lies in \(\operatorname{ran}A_I\), of dimension at most \(q\), and its image in the complement has dimension at most \(q\). Also \(\sum_i n_i^2\le n_*\sum_i n_i=n_*N\). Consequently

\[
\boxed{
\operatorname{rank}Y_I\le2q,\qquad
\|Y_I\|_{\mathrm{HS}}^2\le2qK^2,\qquad
\operatorname{Tr}|Y_I|\le2qK,\qquad
Nq\le\Delta.
}
\tag{3}
\]

No lower bound on a block size or a separation enters this argument. The single-block case has \(q=\Delta=0\) and \(Y=0\).

## Quartic and Yukawa bound

The original normalization is

\[
V(Y)=\frac N2\sum_{I<J}\|[Y_I,Y_J]\|_{\mathrm{HS}}^2.
\]

For every pair, (3) gives

\[
\|[Y_I,Y_J]\|_{\mathrm{HS}}
\le2K\|Y_J\|_{\mathrm{HS}}
\le2\sqrt{2q}\,K^2.
\]

There are 36 pairs. Hence

\[
\boxed{
V(Y)\le144NqK^4\le144\Delta K^4,
\qquad
\|L_\alpha(Y)\|^2\le144\Delta K^4.
}
\tag{4}
\]

The second inequality holds for every original spinor index, since the odd self-adjoint Majorana multiplication operator satisfies \(L_\alpha(Y)^2=V(Y)1\). This controls its full operator norm, including arbitrary states of all slow and fast fermions.

For completeness, the entire Yukawa multiplication operator has a related rank-defect bound. On the complexified color space,

\[
\operatorname{Tr}_{\mathrm{ad}}|\operatorname{ad}_{Y_I}|
=\sum_{a,b}|\lambda_a(Y_I)-\lambda_b(Y_I)|
\le2N\operatorname{Tr}|Y_I|
\le4NqK.
\tag{5}
\]

The scalar color mode has zero adjoint eigenvalue, so including it in the displayed sum does not change the trace. With

\[
\mathsf D_Y=\sum_I\Gamma^I\otimes\operatorname{ad}_{Y_I},
\qquad F(Y)=-\frac12\psi^{\mathsf T}\mathsf D_Y\psi,
\]

the finite Clifford diagonalization gives \(\|F(Y)\|=\tfrac14\operatorname{Tr}|\mathsf D_Y|\). Each \(\Gamma^I\) has trace norm 16. The triangle inequality and (5) yield

\[
\boxed{
\|F(Y)\|
\le4\sum_I\operatorname{Tr}_{\mathrm{ad}}|\operatorname{ad}_{Y_I}|
\le144NqK\le144\Delta K.
}
\tag{6}
\]

In particular, this estimate retains every quadratic fermion term; it is not a restriction to the fast fermion Fock space.

## Single-square comparison

On a fixed chart or measurable tube satisfying (1), decompose the actual angular supercharge as

\[
A=A_0+R,\qquad R=L_\alpha(Y).
\tag{7}
\]

Here \(A_0\) retains the exact angular kinetic expression and all constant and linear terms in the transverse coordinates. If \(X=X_{\mathrm{block}}+Y\), this is the exact polarization of the quadratic multiplication term:

\[
L_\alpha(X)
=L_\alpha(X_{\mathrm{block}})
+L_\alpha^{(1)}(X_{\mathrm{block}};Y)
+L_\alpha(Y).
\tag{8}
\]

There is no replacement of the chart metric, derivative coefficients, angular measure, or physical gauge condition in (7). Any later geometric approximation belongs to a separate estimate.

Use the quadratic forms \(a[\Psi]=\|A\Psi\|^2\) and \(a_0[\Psi]=\|A_0\Psi\|^2\), initially on the same physical compactly supported chart core and then with their Friedrichs closures. The bounded self-adjoint multiplication remainder in (4) makes their form domains identical. For \(0<\varepsilon<1\), the elementary vector inequality gives

\[
\begin{aligned}
\|A\Psi\|^2
&\ge(1-\varepsilon)\|A_0\Psi\|^2
-(\varepsilon^{-1}-1)\|R\Psi\|^2\\
&\ge(1-\varepsilon)\|A_0\Psi\|^2
-144\varepsilon^{-1}\Delta K^4\|\Psi\|^2.
\end{aligned}
\tag{9}
\]

Thus the associated positive realizations satisfy

\[
\boxed{
\mathcal A\succeq(1-\varepsilon)\mathcal A_0
-144\varepsilon^{-1}\Delta K^4.
}
\tag{10}
\]

Whenever the local realizations have compact resolvent, min-max proves the ordinary physical heat bound

\[
\boxed{
\operatorname{Tr}_{\mathrm{phys}}e^{-\beta\mathcal A}
\le
e^{144\beta\varepsilon^{-1}\Delta K^4}
\operatorname{Tr}_{\mathrm{phys}}
e^{-\beta(1-\varepsilon)\mathcal A_0}.
}
\tag{11}
\]

No scalar potential lower bound, transverse vacuum subtraction, or supertrace is used. At fixed \(K\) and \(\varepsilon\), the exponential cost is proportional to the rank defect. The positive square \(\mathcal A_0\) is retained, so reducing its coefficient does not manufacture a transverse zero-point energy.

The projections in (1) may vary with position if (7) remains an exact decomposition on a common form core. Equations (3)–(6) are pointwise and need no derivatives of the projections. Derivatives produced by a coordinate change or a localization partition are still present in \(A_0\); this observation supplies no bound for them.

## Recursive use and its limit

For a split tree, the algebraic defects telescope:

\[
\sum_v\left(n_v^2-\sum_{i\prec v}n_i^2\right)
\le N^2.
\tag{12}
\]

Thus bounded additive errors proportional to these defects have the correct total size. Repeating (11) with a fixed \(\varepsilon\) also changes inverse temperatures along every branch, however. Equation (12) alone does not control that repeated loss, so (11) is not by itself a recursive heat theorem.

The local dependence is explicit enough to test varying choices: a tube with \(K_v\le Cg_v^{-1/2}\) costs at most \(C\Delta_v/(\varepsilon_v g_v^2)\) in (10). At the original ambient coupling, a subproblem of rank \(n\) has the corresponding quartic estimate \(V_N(Y)\le144(N/n)\Delta_vK_v^4\), since \(nq\le\Delta_v\). These factors must be retained when assessing an inherited block Hamiltonian.

The missing global input is a controlled cover or localization into these operator-norm tubes together with an ordinary heat bound for \(\mathcal A_0\). The residual gauge constraint is shared by slow and fast coordinates. Consequently, neither (10) nor (11) authorizes replacing the slow sector by a separately singlet block trace. Those geometric and representation estimates remain necessary even though the nonlinear multiplication error now has the correct rank budget.
