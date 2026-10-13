# Frozen child distortion

Date: 2026-10-14. Batch: 034. Status: a new obstruction to a specified cluster deformation, pending independent review. The [entry](../ENTRY.md) was read in full. This is a statement about a proposed distorted operator, not an absence theorem for BFSS eigenvalues.

Batch 035 continuation: [softened balanced dilation](softened-balanced-dilation.md) expands every commuting internal separation and therefore does not satisfy the frozen-child hypothesis below. Its real geometry and leading oscillator form are established; the full distorted Hamiltonian remains open.

## Result

Changing the balanced singleton distortion near a collision is necessary by the [commuting-curve obstruction](balanced-dilation-collision.md). One seemingly natural repair is insufficient: deform the separation between clusters, contract the cross-block fast coordinate, and leave the child Hamiltonian unchanged throughout a binary cone. If that undeformed child region contains every compact child configuration at all sufficiently large outer radii, every real child spectral energy remains in the Fredholm essential spectrum of any closed realization of the resulting distorted differential expression.

For the unrestricted physical SU(3) problem, the child is SU(2), whose spectrum contains $[0,\infty)$. Thus this repair cannot clear any positive real energy interval. It must also deform child escape, or perform an equivalent nonlocal spectral deformation. Leaving only a fixed bounded child core unchanged does not have the obstruction proved here.

The qualifier “unrestricted” matters. This note does not put every child spectral value into every fixed parent ordinary type. In particular, the high third-row sectors used in the stationary matching route need a separate representation calculation before this obstruction can be applied to them.

## Precise local prescription

Use a physical $2+1$ slice with internal SU(2) coordinate $B$, mass-normalized relative center $y\in\mathbb R^9$, and cross-block transverse coordinate $Y$. Fix a small real angle $\theta$, and put $\lambda=e^{i\theta}$. On an open binary region suppose the deformation is exactly

\[
B\mapsto B,\qquad y\mapsto\lambda y,\qquad
Y\mapsto\lambda^{-1/2}Y.
\tag{1}
\]

Include the exact slice differential and its half-density. The prescription is made in the physical slice and reconstructed by gauge equivariance. It is not a uniform ambient dilation.

The required region has the following exhaustion property. For every compact set $K$ of child configurations, and every compact set of directions in one outer angular patch, there is an $R_K$ such that (1) holds on

\[
B\in K,\quad |y-Re|\le R^{1/2},\quad
|Y|\le R^{-1/2}\log R,
\qquad R\ge R_K.
\tag{2}
\]

It also holds on a slightly larger collar of these sets. A fixed relative cone $|B|<\epsilon|y|$ with the child undeformed has this property. The statement allows other prescriptions elsewhere, so it does not require a global extension of (1) through a collision.

Let $H_\theta$ be any closed realization containing smooth physical sections compactly supported in these local sets, and agreeing there with the complexified differential expression. Existence, sectoriality, and analytic dependence of this global realization are not assumed proved. The conclusion below is conditional on its existence and local agreement.

## Compact-child channel lemma

Write $A=H_2$ for the exact physical child Hamiltonian. For every fixed $f$ in its smooth compact physical core, every $k\in\mathbb R^9$, and $\alpha=1/2$, there are smooth physical sections $J_{\theta,R}(f\otimes g_R)$ such that

\[
g_R(y)=R^{-9\alpha/2}
\chi\bigl((y-Re)/R^\alpha\bigr)e^{ik\cdot y},
\qquad \|\chi\|=1,
\tag{3}
\]

and

\[
\begin{aligned}
\|J_{\theta,R}(f\otimes g_R)\|&\longrightarrow\|f\|,\\
\bigl\|H_\theta J_{\theta,R}(f\otimes g_R)
-J_{\theta,R}\bigl((A+\lambda^{-2}|k|^2/2)f\otimes g_R\bigr)\bigr\|
&\longrightarrow0.
\end{aligned}
\tag{4}
\]

Constants in (4) may depend on every compact support and graph seminorm of $f$. Uniformity over child Weyl sequences is neither asserted nor needed.

Here is a finite construction of this lemma. Normalize fast coordinates by $t=|y|^{1/2}Y$. At fixed bounded $B$, the exact slice formulas have an expansion on finite Hermite sections

\[
H_\theta
=\lambda |y|H_f(e)+A+\lambda^{-2}T_y
+W_{\theta,0}(B,e,t,\partial_t)
+\mathcal R_{\theta,R},
\tag{5}
\]

where $H_f(e)$ is the nonnegative scalar-block oscillator with a neutral ground line $P$, and its first complementary eigenvalue is bounded below uniformly on the chosen angular patch. The order-one expression $W_{\theta,0}$ is the term linear in $B$ in the cross-block quadratic bosonic potential and cross-block Yukawa multiplier. Its oscillator matrix elements are polynomial in $B$ on a fixed compact set. Terms involving an internal fermion and one cross-block displacement are $O(R^{-1/2})$. The quartic fast term, gauge correction, slow connection, and half-density terms have the same or smaller size on each fixed finite Hermite input. Consequently

\[
\|\mathcal R_{\theta,R}u\|\le C_u R^{-1/2}
\tag{6}
\]

on those inputs with fixed compact child support and bounded slow derivatives. These are local differential-expression estimates; no complex continuation of $f(B)$ is used.

The dangerous order-one diagonal vanishes:

\[
PW_{\theta,0}P=0.
\tag{7}
\]

Indeed, at scalar blocks the fast covariance and occupied fermion covariance are identities in the two-dimensional child color factor. Every coefficient linear in the internal color matrix therefore contracts to $\operatorname{Tr}B_i=0$. Terms that change the cross-block fermion number have zero vacuum expectation as well. The complex factors in (1) multiply these zero contractions and do not change the conclusion. The exact charge-level slice and density cancellations are consistent with the stronger real covariant estimates in [covariant channel diagonal form](covariant-channel-diagonal-form.md); here only the scalar-block trace cancellation is required.

Put $Q=1-P$ and correct the scalar vacuum embedding by

\[
J_{\theta,R}f
=\left[P-
\frac{1}{\lambda|y|}
(QH_fQ)^{-1}QW_{\theta,0}P\right]f,
\tag{8}
\]

with the ground-line isometry implicit. The inverse acts only on finitely many excited oscillator levels generated by $W_{\theta,0}P$. The correction is $O_f(R^{-1})$. Multiplication of (8) by the first term of (5) cancels $QW_{\theta,0}P$ exactly. Equation (7) removes its retained component. Applying $A$, $T_y$ and $W_{\theta,0}$ to the correction costs $O_f(R^{-1})$ and finitely many compact child seminorms. The remaining term is $O_f(R^{-1/2})$ by (6). Outer derivatives of the section are $O(R^{-1})$ in each fixed oscillator graph norm. Finally

\[
\|(T_y-|k|^2/2)g_R\|
\le C_k(R^{-\alpha}+R^{-2\alpha}).
\tag{9}
\]

A cutoff at $|t|\sim\log R$ has error smaller than every inverse power of $R$, even after the finite polynomial coefficients and derivatives are applied. Thus (8) can be reconstructed as a compactly supported physical section in (2), and proves (4). The small complex angle guarantees bounded Gaussian and finite Hermite norms; the leading balanced Gaussian itself is unchanged by (1). Local gauge and finite Weyl copies can be chosen disjoint and normalized. No fixed Spin(9) projection is claimed in this step.

## Escaping singular sequence

Fix $a\in\sigma(A)$. Since $A$ is self-adjoint and its physical smooth compact core is an operator core, choose unit core vectors $f_n$ with

\[
\|(A-a)f_n\|\longrightarrow0.
\tag{10}
\]

For each fixed $n$, first apply (4) to $f_n$. Then choose $R_n$ so large that its error is below $1/n$, its norm differs from one by less than $1/n$, and its support lies beyond all preceding outer supports. The exhaustion assumption allows this diagonal choice even when the child supports and seminorms grow very rapidly with $n$. In particular, no unjustified exchange of the child and outer limits occurs.

After normalization, the resulting sections $u_n$ satisfy

\[
u_n\rightharpoonup0,\qquad
\|(H_\theta-z)u_n\|\longrightarrow0,
\qquad z=a+e^{-2i\theta}|k|^2/2.
\tag{11}
\]

Their gauge lifts also escape in the ambient invariant radius, so weak convergence is unaffected by using the physical Hilbert space rather than one slice.

Equation (11) excludes Fredholmness of $H_\theta-z$. To see this without a self-adjoint Weyl criterion, if it were Fredholm, its kernel would be finite-dimensional and its range closed. On the Hilbert-orthogonal complement of its kernel, the closed-range estimate would give

\[
\|v\|\le C\|(H_\theta-z)v\|.
\tag{12}
\]

The projection of $u_n$ onto that finite kernel tends to zero by weak convergence. Subtracting it contradicts (12). Therefore

\[
\sigma(A)+e^{-2i\theta}[0,\infty)
\subset\sigma_{\mathrm{ess,F}}(H_\theta).
\tag{13}
\]

For the unrestricted SU(2) child, the continuum construction gives $\sigma(A)=[0,\infty)$; its established origin is de Wit, Lüscher and Nicolai, [The supermembrane is unstable](https://doi.org/10.1016/0550-3213(89)90214-9). Equation (13) therefore contains the whole closed wedge between the positive real axis and its rotation through $-2\theta$. In particular, $k=0$ leaves every real $a\ge0$ in the Fredholm essential spectrum.

## Consequence

The two geometric repairs have different defects. Expanding all commuting center coordinates while contracting all fast normal directions fails the $C^1$ collision test. Freezing a child throughout a relative cone avoids that particular contradiction but leaves its entire spectral continuum on the real axis. A viable deformation must act recursively on internal escape even when its scale is arbitrarily small relative to the outer separation.

An absolute child cutoff can avoid the exhaustion assumption: leave $B$ unchanged only inside a fixed bounded set, and deform its own valleys outside that set. The present argument does not exclude this recursive construction. Its remaining obligations include compatible overlap maps, control of the exact mixed gauge derivatives, a closed analytic realization, and a spectral statement in the desired ordinary sectors. Even successful spectral rotation would isolate possible embedded eigenvalues rather than exclude them.
