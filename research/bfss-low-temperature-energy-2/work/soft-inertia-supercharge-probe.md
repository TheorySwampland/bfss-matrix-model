# Soft-inertia supercharge probe

Status: an actual-Gibbs reduction with a rank-uniform mass-integrable error. The strongly coupled part of the linear radius probe can be removed using the full interacting Ward identity. The remaining probe may also be restricted to the expanding exterior. No frozen-state comparison, replacement of the full supercharge, or smallness of projector derivatives is required for these estimates.

The residual probe is spectrally weighted toward small color inertia. The available crowding bound does not prove that its relevant subspace has small relative dimension at the cutoff scale permitted by the new estimate. This precise threshold mismatch is recorded below; regulator removal and the original thermal proposition remain unproved.

The [entry](../ENTRY.md) was read in full. The calculation uses the actual-state identities in [supercharge mass response](supercharge-mass-response.md), [exterior current](exterior-supercharge-current.md), and [eigenvalue crowding](eigenvalue-crowding.md).

## Filtered probe

Write \(H_s=H_0+sW\), \(W=N|X|^2/2\), and

\[
\mathcal I_XY=\sum_i[X_i,[X_i,Y]].
\]

For a cutoff parameter \(a>0\), define real positive color operators

\[
F_a=\mathcal I_X(\mathcal I_X+a)^{-1},
\qquad R_a=a(\mathcal I_X+a)^{-1},
\qquad F_a+R_a=1.
\tag{1}
\]

For every spinor index, set

\[
\begin{aligned}
C_\alpha^{\rm f}
&=\sqrt N\,(F_aX_i)^b\Gamma^i_{\alpha\gamma}\psi_\gamma^b,\\
C_\alpha^{\rm r}
&=\sqrt N\,(R_aX_i)^b\Gamma^i_{\alpha\gamma}\psi_\gamma^b,
\qquad C_\alpha=C_\alpha^{\rm f}+C_\alpha^{\rm r}.
\end{aligned}
\tag{2}
\]

These are gauge-invariant Hermitian odd multiplication operators, smooth at every fixed \(a>0\). Their squares are scalar functions,

\[
(C_\alpha^{\rm f})^2=W_{\rm f}
=\frac N2\sum_i\|F_aX_i\|^2,
\qquad
(C_\alpha^{\rm r})^2=W_{\rm r}
=\frac N2\sum_i\|R_aX_i\|^2.
\]

In particular, each is at most \(W\). The filters are not orthogonal projections; no anticommutation between \(C^{\rm f}\) and \(C^{\rm r}\) is assumed.

The decisive pointwise bound is

\[
\boxed{W_{\rm f}\le\frac{V}{2a}.}
\tag{3}
\]

Indeed, \(z^2/(z+a)^2\le z/(4a)\) for \(z\ge0\), while the original quartic normalization gives

\[
\sum_i\langle X_i,\mathcal I_XX_i\rangle
=\sum_{i,j}\|[X_i,X_j]/i\|_{\rm HS}^2
=\frac{4V}{N}.
\]

Applying spectral calculus in (1) proves (3) exactly.

## Full interacting current estimate

Define the currents using the original full supercharges,

\[
J_\alpha^{\rm f}=i[Q_\alpha,C_\alpha^{\rm f}],
\qquad J_\alpha^{\rm r}=i[Q_\alpha,C_\alpha^{\rm r}],
\qquad J_\alpha=J_\alpha^{\rm f}+J_\alpha^{\rm r}.
\]

Let \(j_N^{\rm f},j_N^{\rm r}\) be their ordinary Gibbs expectations, averaged over spinors and divided by \(N^2\). The mixed Ward identity gives

\[
\langle J_\alpha^{\rm f}\rangle
=\beta s(C_\alpha,C_\alpha^{\rm f})_{\beta,s}.
\tag{4}
\]

All differentiation of the configuration-dependent filter is included in the commutator on the left. No derivative term is dropped. Duhamel Cauchy–Schwarz, \(H_s\ge sW\), and (3) yield

\[
\boxed{
\frac{|j_N^{\rm f}(\beta,s)|}{s}
\le\beta\sqrt{\frac{u_N(\beta,s)v_N(\beta,s)}{2as}},
\quad
u_N=\frac{\langle H_s\rangle}{N^2},
\quad v_N=\frac{\langle V\rangle}{N^2}.
}
\tag{5}
\]

The finite-mass Gibbs justification is the same spectral mixed-Ward argument as in the exterior note: \((C^{\rm f})^2\le W\) and \(Q^2\le H_s\) ensure summability, and the fixed-parameter coefficients have polynomial growth controlled by the established Gibbs moment estimates.

The virial identity gives

\[
v_N=\frac13u_N-\frac{\langle F\rangle}{2N^2}
-\frac{2s\langle W\rangle}{3N^2}
\le\frac13u_N+4\sqrt{\frac{u_N}{s}}.
\tag{6}
\]

For \(\beta\) in a compact positive interval \(I\), use \(u_N\le C_I L(s)\), where \(L(s)=1+\log(1/s)\) for sufficiently small \(s\). Equations (5)–(6) imply

\[
\boxed{
\frac{|j_N^{\rm f}(\beta,s)|}{s}
\le C_I a^{-1/2}s^{-3/4}L(s)^{3/4}.
}
\tag{7}
\]

In particular, choose

\[
a(s)=s^\kappa,\qquad 0<\kappa<\frac12.
\tag{8}
\]

Then (7) is integrable at zero mass, uniformly in rank and \(\beta\in I\). Since \(j_N=j_N^{\rm r}+j_N^{\rm f}\), the original signed-current problem can be replaced by

\[
\frac{j_N^{\rm r}(\beta,s)-j_N^{\rm r}(\beta_*,s)}s
\tag{9}
\]

with a proved rank-uniform integrable error. The current in (9) need not be positive. Its definition retains all interactions and the full scalar-mass Hamiltonian.

## Cluster-chart version

The same estimate has a direct fast/slow interpretation on a separated spectral chart. Let \(\Pi(X_1)\) be the orthogonal color projection onto cross-block matrix components for a fixed smooth block decomposition of \(X_1\). Assume the eigenvalue gaps across distinct blocks are at least \(g>0\), and define \(C_\alpha^\Pi=\sqrt N(\Pi X_i)^a\Gamma^i_{\alpha\gamma}\psi_\gamma^a\). Then \(\Pi X_1=0\), and

\[
(C_\alpha^\Pi)^2
\le\frac{V_1}{g^2},
\qquad
V_1=\frac N2\sum_{i>1}\|[X_1,X_i]/i\|_{\rm HS}^2.
\tag{10}
\]

For a scalar smooth chart cutoff \(|\zeta|\le1\), the globally extended probe \(\zeta C^\Pi\) therefore satisfies

\[
\frac{1}{sN^2}
\left|\frac1{16}\sum_\alpha
\langle i[Q_\alpha,\zeta C_\alpha^\Pi]\rangle\right|
\le\frac\beta g\sqrt{\frac{u_Nv_N}{s}}.
\tag{11}
\]

This controls the complete actual cross-block probe current. In a chosen fast-charge decomposition it includes the frozen contribution, \([Q_{\rm remainder},C^\Pi]\), and every derivative of \(\Pi\) and \(\zeta\). The estimate does not control those terms separately, but separate control is unnecessary for removing their sum from the mass-response target. For a fixed positive gap, the right side of (11) has the same integrable small-mass power as (7). The full-inertia filter (1) supplies a global version without choosing a cluster chart.

## Exterior soft probe

Keep the scalar cutoff of the [exterior note](exterior-supercharge-current.md),

\[
\chi_s=f\!\left(\frac{W}{N^2R_s^2}\right),
\qquad R_s^2=s^{-\delta},\quad0<\delta<1.
\]

Define the target as a localized linear-probe current,

\[
k_N^{\rm r,ext}(\beta,s)
=\frac1{16N^2}\sum_\alpha
\langle i[Q_\alpha,\chi_sC_\alpha^{\rm r}]\rangle.
\tag{12}
\]

The exact probe identity

\[
C_\alpha-\chi_sC_\alpha^{\rm r}
=(1-\chi_s)C_\alpha+\chi_sC_\alpha^{\rm f}
\]

and the mixed Ward inequality give

\[
\boxed{
\frac{|j_N-k_N^{\rm r,ext}|}{s}
\le\sqrt2\,\beta R_s\sqrt{\frac{u_N}{s}}
+\beta\sqrt{\frac{u_Nv_N}{2as}}.
}
\tag{13}
\]

The first term uses \((1-\chi_s)^2W\le2N^2R_s^2\); the second uses \((\chi_sC^{\rm f})^2\le W_{\rm f}\). Both terms are uniformly mass-integrable under (8) and \(0<\delta<1\). The already proved equal-time correction \(\epsilon_N\) consequently yields

\[
\left|\frac\beta{N^2}\langle W\rangle
-\frac{k_N^{\rm r,ext}}s\right|
\le\epsilon_N
+\sqrt2\,\beta R_s\sqrt{u_N/s}
+\beta\sqrt{u_Nv_N/(2as)}.
\tag{14}
\]

This bound is uniform in rank; it has no separate \(1/(N^2s)\) boundary remainder because the entire localized commutator is retained in (12).

For clarity, the scalar cutoff contact has not disappeared. Set

\[
W_{\rm cr}=\frac12\{C_\alpha,C_\alpha^{\rm r}\}
=\frac N2\sum_i\langle X_i,R_aX_i\rangle,
\qquad 0\le W_{\rm cr}\le W.
\]

It is independent of \(\alpha\). Since \([J_\alpha^{\rm r},W]=[C_\alpha,C_\alpha^{\rm r}]\), the exact Hermitian ordering is

\[
\boxed{
i[Q_\alpha,\chi_sC_\alpha^{\rm r}]
=\frac12\{\chi_s,J_\alpha^{\rm r}\}
+\chi_s'(W)W_{\rm cr}.
}
\tag{15}
\]

The contact is nonnegative and at most \(B_f=\sup_z z|f'(z)|\). Its fast counterpart and the soft contact sum to the original contact \(\chi_s'(W)W\). Unlike the full \(J_\alpha\), a filtered current does not generally commute with \(W\); replacing the anticommutator in (15) by an unsymmetrized product would be incorrect. Equations (12)–(14) use (15) in full.

## Cutoff threshold

The general inertia-crowding estimate at cutoff \(a\), in the actual state with mass squared \(s\), gives

\[
\frac{\langle\operatorname{Tr}_{\rm ad}
\mathbf1_{[0,a]}(\mathcal I_X)\rangle}{N^2}
\le\frac{2(N-1)}{N^2}
+C_I a^{1/2}s^{-1/4}L(s)^{1/4}.
\tag{16}
\]

For \(a=s^\kappa\), this upper bound tends to zero after the rank limit only when \(\kappa>1/2\). The current error (7) is integrable under \(\kappa<1/2\). The two displayed estimates therefore do not close together at a common power cutoff.

At the critical power, write \(a=s^{1/2}L(s)^p\). The current envelope becomes \(s^{-1}L(s)^{3/4-p/2}\), integrable only for \(p>7/2\), whereas the non-Cartan term in (16) grows like \(L(s)^{p/2+1/4}\). Conversely, making that fraction bound vanish requires \(p<-1/2\), which worsens the current integral. This is a limitation of these two estimates, not a theorem that the actual residual dimension or current diverges.

Fixed or growing \(a\) is also permitted by (7), but does not make the residual a small-dimensional probe. The established target is thus the complete current of a soft-inertia-weighted linear radius probe, optionally in the expanding exterior, with all derivative and interaction terms kept. A further signed or geometric estimate for that residual remains necessary.
