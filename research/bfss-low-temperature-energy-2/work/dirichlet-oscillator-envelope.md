# Dirichlet oscillator envelope

A full-space exponential oscillator-number envelope cannot dominate a heat operator on a bounded Dirichlet tube after zero extension. This fails already for one scalar oscillator, independently of gauge charge or a moving connection. The obstruction is analytic regularity at the boundary. A finite-wall Golden–Thompson construction instead keeps the frozen oscillator on its full fiber and places the wall in the slow operator; its remaining weighted heat hypothesis must be uniform in that wall.

The [entry](../ENTRY.md) was read in full, and the Markdown style skill was applied. The existing [quadratic heat envelope](normal-quadratic-heat-envelope.md) is a full-fiber theorem and is not contradicted. This note identifies a domain premise needed when using that theorem in an actual chart. The following deductions have not undergone independent review.

## Boundary obstruction

Let

\[
\mathcal N_0=\frac12(-\Delta+|x|^2-d)
\quad\text{on }L^2(\mathbb R^d),
\qquad d\ge1.
\tag{1}
\]

Let \(\Omega\subset\mathbb R^d\) be a bounded nonempty open set, and let \(H_\Omega\) be any self-adjoint, lower-bounded operator on \(L^2(\Omega)\) possessing a nonzero normalized eigenfunction \(\psi\) with finite eigenvalue \(\lambda\). In particular this includes the Dirichlet oscillator. Let \(J:L^2(\Omega)\to L^2(\mathbb R^d)\) be zero extension, and set

\[
T_\beta=J e^{-\beta H_\Omega}J^*,\qquad\beta>0.
\tag{2}
\]

For every \(t>0\) and every finite \(C\), the operator inequality

\[
\boxed{T_\beta\preceq C e^{-t\mathcal N_0}}
\tag{3}
\]

is false. It is unnecessary to assume smoothness of the boundary or of the eigenfunction for this conclusion.

Indeed, the spectral theorem gives

\[
T_\beta\succeq e^{-\beta\lambda}|J\psi\rangle\langle J\psi|.
\tag{4}
\]

A rank-one inequality \(|v\rangle\langle v|\preceq A e^{-t\mathcal N_0}\) forces

\[
\boxed{\|e^{t\mathcal N_0/2}v\|^2\le A.}
\tag{5}
\]

For an elementary proof, expand \(v=\sum_kv_kh_k\) in the Hermite basis, whose occupation is denoted \(|k|\). Test the rank-one inequality against the finite sum
\(f_M=\sum_{|k|\le M}e^{t|k|}v_kh_k\). It yields

\[
\left(\sum_{|k|\le M}e^{t|k|}|v_k|^2\right)^2
\le A\sum_{|k|\le M}e^{t|k|}|v_k|^2.
\]

Letting \(M\to\infty\) proves (5). Equivalently, \(v=e^{-t\mathcal N_0/2}g\) for some \(g\in L^2\).

Every such \(v\) has a real analytic representative on all of \(\mathbb R^d\). For completeness, the kernel at any \(u>0\) is

\[
K_u(x,y)=\frac{e^{ud/2}}{(2\pi\sinh u)^{d/2}}
\exp\!\left[-\frac{\cosh u(|x|^2+|y|^2)-2x\cdot y}{2\sinh u}\right].
\tag{6}
\]

After replacing \(x\) by a complex variable, this kernel and its derivatives have locally uniform square-integrable Gaussian majorants in \(y\). Thus \(\int K_u(x,y)g(y)\,dy\) is entire in \(x\), by Cauchy–Schwarz and differentiation under the integral. Apply this with \(u=t/2\).

If (3) held, equations (4)–(5) would make \(J\psi\) analytic. It vanishes almost everywhere on the nonempty open exterior of the bounded set \(\Omega\), so its analytic representative vanishes there and hence everywhere. This contradicts \(\|\psi\|=1\), proving the obstruction.

The same proof applies to a fixed finite-dimensional spin factor and an envelope \(C e^{-t\mathcal N_0}\otimes I\): each spin component would be analytic. Frequencies, positive oscillator masses and additive scalar energy shifts only change (6) by dilation or a constant. The obstruction therefore applies to the exponential-number envelopes used for the physical frozen normal Hamiltonian.

This does not exclude an ordinary Dirichlet heat-trace bound by a full-space heat trace. It excludes a specific operator-order envelope after zero extension. Nor does scalar heat-kernel domination supply (3): the positive-number exponential appearing in the rank-one test is an unbounded smoothing inverse.

## Compressed envelope

Even replacing (3) by an envelope compressed to the tube is not generally valid. Consider one dimension and \(\Omega=(-L,L)\). Let \(\lambda_L\) be the ground eigenvalue of the Dirichlet restriction of \(\mathcal N_0\), and choose \(L\) such that \(\lambda_L\notin\mathbb Z_{\ge0}\). Such choices exist: the simple Dirichlet ground energy varies continuously and strictly decreases from infinity to zero as \(L\) increases.

Suppose its normalized ground function obeyed the necessary rank-one inequality

\[
|\psi_L\rangle\langle\psi_L|
\preceq A J^*e^{-t\mathcal N_0}J.
\]

Then the functional sending \(e^{-t\mathcal N_0/2}Jf\) to \(\langle\psi_L,f\rangle\) would be bounded. Extending it to the full Hilbert space and applying the Riesz representation theorem gives some \(g\in L^2(\mathbb R)\) with

\[
\psi_L=J^*e^{-t\mathcal N_0/2}g.
\]

The entire function \(v=e^{-t\mathcal N_0/2}g\) therefore agrees with \(\psi_L\) on the interval. The analytic function \((\mathcal N_0-\lambda_L)v\) vanishes there, so it vanishes on all of \(\mathbb R\). Since \(v\in L^2(\mathbb R)\), the oscillator eigenvalue equation forces \(\lambda_L\) to be a nonnegative integer, a contradiction. Thus the compressed Gaussian envelope fails for these intervals as well. This uses analytic continuation, not zero extension of the eigenfunction.

## Wall placement

Here is a precise conditional way to use a full-fiber envelope while retaining a final Dirichlet tube. Work on a full Hilbert space of slow variables and normal fibers. Let \(P_K\) be the joint residual invariant projection. Assume that

\[
B=\int^{\oplus} B(b)\,db,\qquad
B(b)\succeq0,\qquad
 e^{-\beta B}\preceq I_{\rm slow}\otimes D_\beta,
\tag{7}
\]

where \(D_\beta\succeq0\) is a fixed trace-class operator on the full normal fiber. All operators in the comparison must commute with the same residual action. A coefficient shift can ensure \(B\succeq0\), as in the [normal slow heat transfer](normal-slow-heat-transfer.md).

Let \(A\) be the complete remaining slow operator, which may include normal derivatives and the full Gauss charge. For a gauge-invariant tube \(\Omega\), put

\[
A_M=A+M1_{\Omega^c},\qquad M\ge0.
\tag{8}
\]

Assume the relevant lower-bounded closed form sums and the Golden–Thompson trace inequality are defined, and suppose the actual connected weighted estimate

\[
\boxed{
\operatorname{Tr}\!\left(P_K e^{-\beta A_M}
 (I\otimes D_\beta)\right)\le L_\beta
\quad\text{uniformly in }M
}
\tag{9}
\]

has been established. The trace in (9) means the positive sandwich trace; it is not an assumed product of separately neutral traces. Then

\[
\begin{aligned}
\operatorname{Tr}_{K}e^{-\beta(A_M+B)}
&\le\operatorname{Tr}\!\left(P_K e^{-\beta A_M}e^{-\beta B}\right)\\
&\le\operatorname{Tr}\!\left(P_K e^{-\beta A_M}(I\otimes D_\beta)\right)
\le L_\beta.
\end{aligned}
\tag{10}
\]

The second inequality uses positive sandwich traces and the actual operator order in (7). It does not use exponential operator monotonicity.

Monotone convergence of the closed forms \(A_M+B\) gives the operator whose form domain is restricted to functions vanishing outside \(\Omega\). When the kinetic form contains the ordinary normal gradient, this is the usual Dirichlet restriction on the corresponding regular tube. Strong semigroup convergence and lower semicontinuity of the positive trace yield

\[
\boxed{\operatorname{Tr}_{K}e^{-\beta(A+B)_{\Omega,D}}\le L_\beta.}
\tag{11}
\]

One may justify the trace passage directly by summing diagonal matrix elements over any finite orthonormal set and then taking its supremum. No trace-norm convergence or operator monotonicity of the exponentials is required.

An additive local scalar debt \(E\) in a physical lower form comparison multiplies the right side by \(e^{\beta E}\), by spectral min–max. The fixed full-space envelope survives throughout (8)–(11), because the wall is placed in \(A_M\), not in \(B\).

## Remaining hypothesis

Equation (9) is a genuine additional condition. Positivity of the wall does not by itself show that its weighted trace is bounded by the expression with \(M=0\), since the exponential is not operator monotone and the weight need not commute with \(A\). A proof must establish (9) uniformly in the wall, or use another domain-compatible heat comparison.

For the BFSS chart the complete modified slow operator and its inherited fermion coupling remain in \(A_M\). The [actual moving density bound](exact-moving-density-bound.md) supplies a lower form with both kinetic coefficients unchanged; it does not prove (9). This note therefore prevents an invalid boundary extension of the frozen envelope while giving a domain-compatible formulation of the remaining connected heat target.
