# Global collective-inertia Hardy bound

The inverse trace of the actual collective color inertia is bounded by the original kinetic form on the complete configuration space. No inertia gap, block decomposition, norm cap, gauge restriction, or Gibbs assumption is imposed. In the trace-orthonormal convention of the [problem](../input/problem.md), the result is

\[
T_N\ge(11-6\sqrt2)\operatorname{Tr}_{\rm ad}\mathcal I_X^{-1},
\qquad
\mathcal I_X=\sum_{I=1}^9\operatorname{ad}_{X_I}^2.
\tag{1}
\]

The inverse is on the traceless color space and is defined almost everywhere. Its value on the singular algebraic set is immaterial. The estimate includes arbitrary finite coefficient spaces, in particular all original fermions and any fixed external representation. It is different from the existing [flavor-Gram Hardy bound](../work/matrix-gram-hardy.md), which concerns the nine-by-nine Gram matrix of the spatial matrices.

Lacia read the complete [entry](../ENTRY.md), the problem, and the current heat-comparison sources before this calculation. The commutator identity below was independently derived in the concurrent low-inertia calculation and checked here. The ordered full-spectrum summation is this calculation's additional step. The concurrent author independently checked that summation and supplied the Bessel estimate for the full logarithmic gradient. This records shared development; a subsequent full-source review is distinct from those checks.

## Regularized determinant

Let \(d=N^2-1\), let \(t^a\) be the prescribed real trace-orthonormal Hermitian basis of the traceless matrices, and put

\[
A_I=\operatorname{ad}_{X_I},\qquad E_a=\operatorname{ad}_{t^a},\qquad
\mathcal I=\sum_I A_I^2,\qquad
R_\epsilon=(\mathcal I+\epsilon I_d)^{-1},\qquad
F_\epsilon=\log\det(\mathcal I+\epsilon I_d),\quad \epsilon>0.
\tag{2}
\]

Operators and their Hilbert--Schmidt traces in this proof act on the complex traceless color space. For Hermitian inputs, \(A_I\) and \(E_a\) are self-adjoint; their matrices in the real Hermitian basis are purely imaginary. Their squares and \(\mathcal I\) are real symmetric. The Lie-algebra normalization gives

\[
\sum_aE_a^2=2NI_d,
\qquad
\operatorname{Tr}_{\rm ad}(E_aE_b)=2N\delta_{ab}.
\tag{3}
\]

Every coordinate derivative refers to all original \(9d\) real coordinates \(x_I^a\). Thus

\[
\partial_{Ia}\mathcal I=\{E_a,A_I\},\qquad
\Delta\mathcal I=36NI_d,
\qquad
\Delta F_\epsilon
=36N\operatorname{Tr}R_\epsilon-\mathcal B_\epsilon,
\tag{4}
\]

where

\[
\mathcal B_\epsilon
=\sum_{I,a}\operatorname{Tr}
\bigl(R_\epsilon\partial_{Ia}\mathcal I\,
R_\epsilon\partial_{Ia}\mathcal I\bigr)\ge0.
\tag{5}
\]

These are smooth identities on the entire configuration space, including reducible tuples.

## Eigenvector commutator identity

At a fixed tuple choose a real Hermitian orthonormal eigenbasis \(t_j\) of \(\mathcal I\), ordered by
\(0\le\lambda_1\le\cdots\le\lambda_d\). Degenerate eigenspaces permit any such basis; no eigenvector is differentiated. For one unit eigenvector \(t=t_j\), write

\[
A_t=\operatorname{ad}_t,\qquad C_I=[A_I,A_t].
\]

Here \(C_I^*=-C_I\). The adjoint representation and \(\mathcal I t=\lambda t\) imply

\[
\sum_I[A_I,[A_I,A_t]]=\lambda A_t,
\qquad
\sum_I\|C_I\|_{\rm HS}^2=2N\lambda,
\qquad
\operatorname{Tr}A_t^2=2N.
\tag{6}
\]

Applying the double commutator to \(A_t^2\) and using the product rule gives the exact identity

\[
\boxed{
\sum_I A_I A_t^2 A_I
=\frac12\{\mathcal I,A_t^2\}-\lambda A_t^2
+\sum_I C_I^*C_I.
}
\tag{7}
\]

For completeness, the product rule is
\(\sum_I[A_I,[A_I,A_t^2]]=2\lambda A_t^2+2\sum_I C_I^2\).
Expanding its left side and using \(C_I^2=-C_I^*C_I\) proves (7), including the sign of its last term.

The coordinate derivative applied to \(t\) is also exact. Antisymmetry of the matrix commutator gives

\[
(\partial_{Ia}\mathcal I)t
=-D_{I,t}t^a,
\qquad
D_{I,t}=A_I A_t+C_I=2A_I A_t-A_t A_I.
\tag{8}
\]

In particular, this derivative does not require a derivative of the chosen eigenvector.

## Ordered contraction

Let \(r_j=(\lambda_j+\epsilon)^{-1}\), and let \(P_{\ge j}\) project onto the chosen eigenvectors with index at least \(j\), including any selected part of a degenerate eigenspace. Set

\[
R_j=P_{\ge j}R_\epsilon,
\qquad
0\le R_j\mathcal I\le I_d,
\qquad
\|R_j\|\le(\lambda_j+\epsilon)^{-1}.
\tag{9}
\]

The two nonnegative quantities entering the derivative (8) obey

\[
\begin{aligned}
\mathcal E_j
&:=\sum_I\|R_j^{1/2}C_I\|_{\rm HS}^2
\le\frac{2N\lambda_j}{\lambda_j+\epsilon}\le2N,\\
\mathcal T_j
&:=\sum_I\|R_j^{1/2}A_I A_{t_j}\|_{\rm HS}^2\\
&=\operatorname{Tr}(R_j\mathcal I A_{t_j}^2)
-\lambda_j\operatorname{Tr}(R_jA_{t_j}^2)
+\operatorname{Tr}\left(R_j\sum_I C_I^*C_I\right)
\le2N+\mathcal E_j\le4N.
\end{aligned}
\tag{10}
\]

The equality is (7) after taking the trace. Both \(R_j\) and \(\mathcal I\) commute. The last summand equals \(\mathcal E_j\) because \(C_I^*C_I=C_IC_I^*\). The second summand is nonpositive, and the first is at most \(\operatorname{Tr}A_{t_j}^2=2N\). No commutativity between \(A_{t_j}\) and the inertia is assumed.

The triangle inequality in the direct sum of Hilbert--Schmidt spaces now gives

\[
\mathcal S_j:=\sum_I\|R_j^{1/2}D_{I,t_j}\|_{\rm HS}^2
\le(\sqrt{\mathcal T_j}+\sqrt{\mathcal E_j})^2
\le(6+4\sqrt2)N.
\tag{11}
\]

Write
\(b_{jk}=\sum_{I,a}|\langle t_k,(\partial_{Ia}\mathcal I)t_j\rangle|^2\).
The derivative matrices are self-adjoint, hence \(b_{jk}=b_{kj}\). By (8), \(\mathcal S_j=\sum_{k\ge j}r_kb_{jk}\). Ordering the pair before applying (11) is the essential full-spectrum step:

\[
\begin{aligned}
\mathcal B_\epsilon
&=\sum_{j,k}r_jr_kb_{jk}
\le2\sum_j r_j\sum_{k\ge j}r_kb_{jk}\\
&\le(12+8\sqrt2)N\operatorname{Tr}R_\epsilon.
\end{aligned}
\tag{12}
\]

The inequality only counts the diagonal terms twice. Degenerate eigenvalues cause no change. Substitution in (4) proves the global differential bound

\[
\boxed{
\Delta F_\epsilon
\ge c_*N\operatorname{Tr}R_\epsilon,
\qquad c_*=24-8\sqrt2>0.
}
\tag{13}
\]

## Logarithmic gradient

The logarithmic derivative is
\(\partial_{Ia}F_\epsilon=\operatorname{Tr}[E_a(A_I R_\epsilon+R_\epsilon A_I)]\).
By (3), the operators \(E_a/\sqrt{2N}\) form an orthonormal family in the Hilbert--Schmidt operator space. Bessel's inequality, followed by the two-term squared-norm inequality, therefore gives

\[
\begin{aligned}
|\nabla F_\epsilon|^2
&\le2N\sum_I\|A_I R_\epsilon+R_\epsilon A_I\|_{\rm HS}^2\\
&\le8N\operatorname{Tr}(\mathcal I R_\epsilon^2)
\le8N\operatorname{Tr}R_\epsilon.
\end{aligned}
\tag{14}
\]

The middle trace identity uses only \(\sum_I A_I^2=\mathcal I\) and cyclicity of finite-dimensional traces. In particular, this step avoids a factor \(d\) from summing eigenvalue-gradient bounds separately.

## Complete form bound

Take \(a=c_*/16=(3-\sqrt2)/2\), and set \(\phi_\epsilon=e^{-aF_\epsilon}>0\). Equations (13)--(14) imply

\[
-\frac{\Delta\phi_\epsilon}{\phi_\epsilon}
=a\Delta F_\epsilon-a^2|\nabla F_\epsilon|^2
\ge\frac{c_*^2}{32}N\operatorname{Tr}R_\epsilon
=(22-12\sqrt2)N\operatorname{Tr}R_\epsilon.
\tag{15}
\]

For a compactly supported smooth function \(f\) with values in any finite Hilbert space, the componentwise scalar ground-state identity gives

\[
\begin{aligned}
\int|\nabla f|^2
&=\int\phi_\epsilon^2|\nabla(f/\phi_\epsilon)|^2
+\int\left(-\frac{\Delta\phi_\epsilon}{\phi_\epsilon}\right)|f|^2\\
&\ge(22-12\sqrt2)N
\int\operatorname{Tr}R_\epsilon\,|f|^2.
\end{aligned}
\tag{16}
\]

All integrations are over the original full Euclidean configuration space. The regularizer removes every singular-set boundary from this identity. The determinant of \(\mathcal I_X\) is a nonzero polynomial: a diagonal matrix with distinct eigenvalues together with a Hermitian matrix connecting every pair of coordinate directions has only scalar common commutant. Their inertia is positive on traceless matrices. Consequently its zero set has Lebesgue measure zero. Monotone convergence as \(\epsilon\downarrow0\), followed by the usual compact-core approximation and lower semicontinuity of the positive multiplication form, proves

\[
\boxed{
-\Delta_X\ge(22-12\sqrt2)N\operatorname{Tr}_{\rm ad}\mathcal I_X^{-1}
}
\tag{17}
\]

on the complete ambient kinetic form domain. Dividing by the original \(2N\) proves (1). Summing nonnegative quadratic forms over a density matrix gives the corresponding mixed-state inequality whenever its kinetic expectation is finite. Restriction to singlets, or to a fixed external-representation physical subspace, introduces no new condition.

## Integrated consequence and limit

For the actual original fixed-mass singlet Gibbs state, the already proved kinetic bound gives

\[
\left\langle\operatorname{Tr}_{\rm ad}\mathcal I_X^{-1}\right\rangle
\le\frac{\langle T_N\rangle}{11-6\sqrt2}
=O_{m,I}(N^2).
\tag{18}
\]

This is an actual-state integrated estimate. The form theorem also applies individually to charged or conditioned finite-kinetic states, without claiming that their kinetic means have the same bound. The simple spectral consequence
\(\operatorname{Tr}\mathbf1_{(0,u]}(\mathcal I_X)\le u\operatorname{Tr}\mathcal I_X^{-1}\)
therefore yields

\[
\frac1{N^2-1}
\left\langle\operatorname{Tr}\mathbf1_{[0,u]}(\mathcal I_X)\right\rangle
\le C_{m,I}u,
\qquad u>0.
\tag{19}
\]

The zero-eigenvalue event has probability zero under every position density under consideration. Unlike the earlier qualitative bulk-inertia result, (19) supplies an explicit linear modulus in the spectral threshold at fixed positive mass. It does not control the smallest eigenvalue or place every weak generator in one common small color subspace.

The ambient form statement also applies directly to the actual charged corner states in the [complete defect comparison](../work/complete-defect-rank-comparison.md), using precisely its notation (1)--(2), occupation and kinetic-work identity (14), actual charge law (15), and dilated multiplicity states (17). Let \(2\le n<N\), put \(d_r=r^2-1\), and let \(\sigma_\xi\) be any of that construction's occupied physical branches. Write \((\sigma_\xi)_A\) for its ordinary partial trace to the original traceless \(n\)-corner coordinates and complete corner fermion factor. Its standard rank-\(n\) kinetic operator has coefficient \(1/(2n)\). Physical color isotropy and the ambient bound (1) give

\[
\begin{aligned}
\left\langle\operatorname{Tr}_{\rm ad,n}\mathcal I_A^{-1}\right\rangle_{(\sigma_\xi)_A}
&\le\frac{\langle T_n(A)\rangle_{(\sigma_\xi)_A}}{11-6\sqrt2},\\
\langle T_n(A)\rangle_{(\sigma_\xi)_A}
&=\frac Nn\frac{d_n}{d_N}\langle T_N\rangle_{\sigma_\xi}.
\end{aligned}
\tag{20}
\]

Indeed, for each spatial direction the gauge-invariant kinetic two-tensor on the real adjoint color representation is a scalar multiple of its identity. Restricting its quadratic form to the embedded \(d_n\)-dimensional corner multiplies it by \(d_n/d_N\), and the change from \(1/(2N)\) to \(1/(2n)\) contributes \(N/n\). This uses physical invariance of each branch, not independence of its coordinates.

The complete instrument preserves integrable scalar multiplication means and spectral functions of the original Yukawa multiplier \(F\). In particular it preserves the original quartic-potential, mass, and Yukawa means, so its work \(W\) is exactly its increase in kinetic mean. Averaging (20) under its actual branch law therefore gives

\[
\boxed{
\sum_\xi p_\xi
\left\langle\operatorname{Tr}_{\rm ad,n}\mathcal I_A^{-1}\right\rangle_{(\sigma_\xi)_A}
\le\frac1{11-6\sqrt2}\frac Nn\frac{d_n}{d_N}
\bigl(\langle T_N\rangle_\rho+W\bigr).
}
\tag{21}
\]

For the fixed-deletion ensemble in that source, the right side is \(O_{m,I,k}(N^2)\), since \(W=O_k(\sqrt N)\). The statewise equality in (20) is valid for each physical branch with its own kinetic mean. Only the average in (21) receives the stated actual-Gibbs rank bound; no common bound on the individual normalized branches is asserted.

To match the source's charged multiplicity states exactly, set \(x=n/N\), \(\alpha=d_n/d_N\), and apply its natural corner dilation \(Y=A/\sqrt x\), with the corresponding momentum transformation. Thus \(\mathcal I_Y=x^{-1}\mathcal I_A\), \(\mathcal I_Y^{-1}=x\mathcal I_A^{-1}\), and \(T_n(Y)\) pulls back to the original mass-\(N\) corner kinetic form. These are the same kinetic and mass normalizations recorded in [the actual-ensemble derivation, (11)](full-defect-ensemble18.md). Let \(\mu_\xi=U_x\sigma_\xi U_x^*\). Its corner density has decomposition
\(\mu_{A,\xi}=\bigoplus_\ell s_{\xi\ell}(I_{V_\ell}/d_\ell)\otimes\sigma_{\xi\ell}\)
with the actual law and states of the complete defect source's (15), (17). The inverse-trace observable and the spectral-count observable are invariant, hence act as the identity on each carrier and as operators \(\mathcal R_{n,\ell}\), \(\mathcal C_{n,\ell}(u)\) on its multiplicity space. Equation (21) and the pointwise counting bound then become

\[
\boxed{\begin{aligned}
\sum_{\xi,\ell}p_\xi s_{\xi\ell}
\operatorname{Tr}(\sigma_{\xi\ell}\mathcal R_{n,\ell})
&\le\frac{\alpha}{11-6\sqrt2}
\bigl(\langle T_N\rangle_\rho+W\bigr),\\
\frac1{d_n}\sum_{\xi,\ell}p_\xi s_{\xi\ell}
\operatorname{Tr}(\sigma_{\xi\ell}\mathcal C_{n,\ell}(u))
&\le\frac{u}{(11-6\sqrt2)d_N}
\bigl(\langle T_N\rangle_\rho+W\bigr)
=O_{m,I,k}(u).
\end{aligned}}
\tag{22}
\]

The dilation commutes with the corner gauge action and preserves this branch's charge law, as in that source. All summands are nonnegative, so their countable disintegration follows by Tonelli from the finite kinetic mean. The normalized carrier identity contributes trace one; no factor \(d_\ell\) is inserted. This is an estimate under the actual joint branch/charge law, without a charged partition-function estimate or a uniform bound on each conditional charge branch.

The estimate does not by itself provide a subextensive full charge-frame cost. Replacing a factor \(\lambda_1^{-1}\) by the whole inverse trace in the existing word-frame derivative bound gives a fixed multiple of kinetic energy, with additional logarithmic factors, rather than a coefficient tending to zero. A low-dimensional spectral logarithm has a different gradient scale and can give a stronger localized Hardy estimate; the concurrent low-inertia derivation treats that distinct step. No full multiplicity heat comparison, combined rank defect estimate, prescribed limit, or low-temperature coefficient is inferred from (1).
