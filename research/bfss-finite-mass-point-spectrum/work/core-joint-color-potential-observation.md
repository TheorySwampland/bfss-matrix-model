# Joint color and potential observation on the original source

**Batch 91 continuation.** The [correlated gauge heat](core-correlated-gauge-heat.md) and [thermal character](core-thermal-gauge-character.md) give stronger interacting estimates for the genuine physical patch row at the original Yukawa time. The latter uses ordinary form restriction before treating a proper color-compressed target by a full Gaussian thermal density. The strict summed capacity remains unproved.

## Result and scope

The upper kinetic color barrier can be observed on an original physical source without first assuming that the whole source is captured by a well domain. Scalar localization in radius and quartic potential costs only $O(h^2)$ on the fixed native matrix cap. The true Dirichlet color barrier applies to each localized column, and a finite scalar cover turns these local estimates into a joint color--potential observation.

Put $d=N^2-1$, $h=d^{-1}$, $\widehat C=C_G/(Nd)$, and

$$
F(c)=\frac{81}{4}+\frac c2+\frac{c^2}{324},
\qquad
\mathcal P_{\delta,N}(y)
=\mathbf1_{\{F(\widehat C)-2|y|^2U_N(y)\ge\delta\}},
\qquad \delta>0.
\tag{1}
$$

The projection is a bounded multiplication operator: the color Casimir and the two scalar coordinate functions commute. Let $\mathcal T_N$ be an actual source into the physical Dirichlet form domain of the bounded native cap specified below, with

$$
\|\mathcal T_N\|\le M,\qquad
q_L[\mathcal T_Nv]\le e_N\|v\|^2.
\tag{2}
$$

For every fixed $\delta>0$ there are rank-independent constants $C_\delta,\eta_\delta>0$ such that, for all sufficiently large $N$,

$$
\boxed{
\mathcal T_N^*\mathcal P_{\delta,N}\mathcal T_N
\le
C_\delta\bigl(e_N+h^2M^2+e^{-\eta_\delta N}M^2\bigr)I.
}
\tag{3}
$$

In particular the forbidden joint mass is $o(h)$ when $e_N=o(h)$ and $M$ is fixed. This is a full source-covariance statement, not just a trace or a single selected column. The region in (1) is tested on the original source, whose other spatial and color components remain arbitrary.

The legitimate scalar localizations also assemble into an actual finite patch row. Physical spectral observation and constant color deletion in each patch preserve the complete original Gram matrix up to $O(e_N+h^2)+O(e^{-\eta N})$ and retain energy $e_N+O(h^2)+O(e^{-\eta N})$. A summed strict heat capacity for that row would exclude the original source without requiring one patch to capture all its columns.

The estimate does not prove capture by the scalar well, give a strict physical heat capacity, or make the discontinuous joint projection a form-preserving observation. Only scalar masks are differentiated in the proof. These batch-90 conclusions await independent review.

## Native cap and scalar derivative

Let $\Omega_N$ be a gauge-invariant native open set satisfying

$$
\begin{gathered}
|y|\le R_0,\qquad
\sum_{i=1}^9y_i^2\le\frac{M_0^2}{N}I_N,\qquad
L=-h^2\Delta_{\Omega_N}^D+2U_N+2\Phi_N\ge0,\\
U_N=\frac d{2N}\sum_{i<j}\|[y_i,y_j]\|_{\rm HS}^2,
\qquad
0\le\widehat C\le24I.
\end{gathered}
\tag{4}
$$

The constants $R_0,M_0$ are fixed independently of rank. The complete physical fermion module and its gauge condition are retained. Every invariant Dirichlet subdomain has the same nonnegative physical form by zero extension. No boundary regularity beyond this form realization is required.

The accepted quartic derivative identities in [the interaction calculation](core-casimir-potential-entropy.md#a-genuine-positive-potential-domain) give, with $Q_y=\sum_i y_i^2$ and $B_y=\sum_i\operatorname{ad}_{y_i}^2$,

$$
\nabla_iU_N=\frac dN B_yy_i,\qquad
0\le B_y\le4\|Q_y\|_{\rm op}I,\qquad
|\nabla U_N|^2\le16\frac dN\|Q_y\|_{\rm op}U_N.
\tag{5}
$$

Also $\sum_i\langle y_i,B_yy_i\rangle=2\sum_{i<j}\|[y_i,y_j]\|^2$. Thus the cap supplies the uniform bounds

$$
0\le U_N\le u_0:=2M_0^2R_0^2,\qquad
|\nabla U_N|^2\le16M_0^2u_0,\qquad
|\nabla |y|^2|\le2R_0.
\tag{6}
$$

The displayed $u_0$ is conservative. The factor $d/N$ in the quartic derivative is paid by the actual $M_0^2/N$ matrix cap. A radius cap alone would not give this same rank-independent derivative bound.

## Scalar localization of the actual column

Fix a smooth scalar mask $\chi(y)=\chi(|y|^2,U_N(y))$ equal to one on an inner rectangle in the two scalar variables and supported in a strictly larger rectangle. It may be chosen as a product of cosines of smooth cutoff angles. The associated four sine/cosine products form a real scalar partition

$$
\chi_1=\chi,\qquad
\sum_{\ell=1}^4\chi_\ell^2=1,\qquad
\sum_{\ell=1}^4|\nabla\chi_\ell|^2\le A_\chi,
\tag{7}
$$

where $A_\chi$ is independent of $N$ by (6). All masks are gauge invariant. The physical IMS identity and nonnegativity of each other localized column imply

$$
\boxed{
q_L[\chi\mathcal T_Nv]
\le\bigl(e_N+h^2A_\chi M^2\bigr)\|v\|^2.
}
\tag{8}
$$

Suppose the outer rectangle lies in $|y|^2<R^2$, $U_N<u_+$, with fixed positive support margins. Then $\chi\mathcal T_Nv$ belongs to the physical Dirichlet form domain of

$$
\Omega_N^\chi
=\Omega_N\cap\{|y|^2<R^2,\ U_N<u_+\}.
\tag{9}
$$

Approximation by original compact core vectors and then multiplication by the scalar mask proves this domain statement. The construction does not apply a charge to a color projection and does not assume that the unlocalized source obeys the two well bounds.

## Local high-color observation

Use the [physical kinetic color barrier](core-physical-color-heat.md). Its finite-rank polynomial is

$$
\begin{gathered}
F_N(c)=\gamma_N+a_Nc+b_Nc^2,\qquad
\gamma_N=\frac{(9-2/d)^2}{4},\\
a_N=\frac{N(9d-2)}{18d(N-1)},\qquad
b_N=\frac{N^2}{324(N-1)^2},\qquad
F_N\longrightarrow F
\quad\text{uniformly on }[0,24].
\end{gathered}
\tag{10}
$$

On the actual domain (9), choose fixed $0<c_2<c_3\le24$ such that

$$
F(c_2)>2R^2u_+.
\tag{11}
$$

The charge inequality and Gauss angular Hardy bound give a uniform positive physical gap on the block $\widehat C\ge c_2$ for large $N$. The weighted Sylvester estimate of that theorem consequently gives a fixed $E_\chi>0$ and constants $C_\chi,\eta_\chi>0$ with

$$
\left\|
\mathbf1_{\{\widehat C\ge c_3\}}
\mathbf1_{[0,E_\chi]}(L_{\Omega_N^\chi}^D)
\right\|
\le C_\chi e^{-\eta_\chi N}.
\tag{12}
$$

The interaction across the color boundary remains the original Yukawa field. Its finite propagation and the fixed buffer $c_3-c_2$ pay the exponentially small transmission; no small-coupling assumption is imposed.

Set $P_\chi=\mathbf1_{\{\widehat C\ge c_3\}}$ and $z=\chi\mathcal T_Nv$. Splitting $z$ by the true Dirichlet spectral projection in (12), and using the form bound for the high spectral part, gives

$$
\begin{aligned}
\|P_\chi z\|
&\le C_\chi e^{-\eta_\chi N}\|z\|
+E_\chi^{-1/2}q_L[z]^{1/2},\\
\boxed{\quad
\mathcal T_N^*\chi P_\chi\chi\mathcal T_N
\le C_\chi'
\bigl(e_N+h^2M^2+e^{-\eta_\chi N}M^2\bigr)I.
\quad}
\end{aligned}
\tag{13}
$$

The exponent is decreased once to absorb squaring. The first line is valid for form-only $z$ and needs no strong Hamiltonian estimate on it. Every constant is uniform on the original source input space.

There is a scalar endpoint version. If $F(0)>2R^2u_+$, the entire physical operator on (9) has a fixed positive gap. Then (13) holds with $P_\chi=I$, directly from (8), without a color buffer or an exponential term. This version covers the region near zero color and the coordinate origin in the finite cover below.

## Finite joint cover

Consider the compact parameter set

$$
\mathcal K_\delta
=\{(t,u,c)\in[0,R_0^2]\times[0,u_0]\times[0,24]:
F(c)-2tu\ge\delta\}.
\tag{14}
$$

It is only an index set for scalar masks and fixed color cuts, not a replacement of the physical operator. For each point with $c>0$, continuity permits a slightly smaller positive color threshold $c_2<c$, a deeper threshold $c_3\in(c_2,c)$, and slightly larger scalar upper bounds $R^2>t$, $u_+>u$, such that (11) still has a positive margin. An inner rectangle around $(t,u)$ can be chosen so that its associated scalar mask is one there. The color interval around $c$ is chosen above $c_3$.

If $c$ is too close to zero to leave that buffer, continuity of $F$ and the fixed margin $\delta$ instead give $F(0)>2R^2u_+$ after choosing a sufficiently small neighborhood. Use the scalar endpoint version of (13). At $t=0$ or $u=0$, choose strictly positive outer bounds. Thus every point of $\mathcal K_\delta$ has a neighborhood with one of the valid local observations.

A finite subcover supplies scalar masks $\chi_j$, fixed projections $P_j$ of the form used in (13) or $I$, and constants depending only on $\delta,R_0,M_0$. At every point of the actual joint spectral region in (1), at least one corresponding scalar mask is one and its fixed color projection contains that color type. Since all $P_j$, $\widehat C$ and scalar multiplication masks commute pointwise,

$$
\boxed{
\mathcal P_{\delta,N}(y)
\le\sum_{j=1}^{J_\delta}\chi_j(y)^2P_j.
}
\tag{15}
$$

This comparison is between bounded multiplication operators. The number $J_\delta$ is finite and independent of $N$. Summing (13), choosing the minimum positive exponent among the finitely many color observations, and enlarging the constant proves (3). Pure scalar observations contribute no exponential error.

Only the smooth scalar masks in (7) enter an IMS formula. The discontinuous joint spectral projector in (1) is never differentiated, inserted into a charge equation, or asserted to preserve the form domain. In particular no order-$h$ matrix-cut commutator has been hidden in (3).

## Consequence for actual joint distributions

For a normalized physical source column $\psi_N$ with $q_L[\psi_N]\to0$, define its genuine joint probability measure by

$$
\int f(t,u,c)\,d\mu_N
=\left\langle\psi_N,\,
f\bigl(|y|^2,U_N(y),\widehat C\bigr)\psi_N\right\rangle
\tag{16}
$$

for bounded continuous $f$. The commuting scalar coordinates and finite-Fock Casimir make this ordinary joint spectral calculus. Equation (3) implies that every weak limit of these measures on the displayed compact box is supported in

$$
\boxed{
2tu\ge\frac{81}{4}+\frac c2+\frac{c^2}{324}.
}
\tag{17}
$$

For example, apply (3) with a smaller positive margin to continuous functions supported in any forbidden open subset, then use compactness. This is a support restriction, stronger than the corresponding single averaged moment inequality. It does not identify the actual limiting measure.

There is also an operator-valued positive-defect consequence. Since the defect in (1) is uniformly bounded above, split its positive part at any fixed $\delta$ and use (3). If $e_N\to0$ and $M$ is fixed, this proves

$$
\boxed{
\left\|
\mathcal T_N^*
\bigl(F(\widehat C)-2|y|^2U_N\bigr)_+
\mathcal T_N
\right\|\longrightarrow0.
}
\tag{18}
$$

The proof takes $N\to\infty$ first at fixed $\delta$, then $\delta\downarrow0$. The uniform shrinking-margin refinement below supplies an explicit rate on the same bounded cap. At the special well values $t=3$, $u=4$, (17) recovers $c\le36\sqrt6-81$. Away from that well it retains the actual spatial variation of both scalar coordinates.

## Limit of the observation

The source can remain in the allowed joint region, which contains the tracial color value $c=4$ at $t=3$, $u=4$. Thus the observation does not remove the full leading Fock entropy or imply a strict heat capacity. The [surviving joint-well fiber](core-surviving-joint-well.md) is not assigned an actual source measure by this argument.

Although (3) makes the sharp forbidden projection small in norm, replacing the source by $(I-\mathcal P_{\delta,N})\mathcal T_N$ is not claimed to preserve its form energy. The following finite-row construction instead combines legitimate scalar localization with physical spectral observation and constant color deletion.

## Physical reconstruction of a finite patch row

Choose any fixed finite smooth scalar partition subordinate to rectangles in $(|y|^2,U_N)$ on the whole native cap:

$$
\sum_{j=1}^J\chi_j^2=1,\qquad
\sum_{j=1}^J|\nabla\chi_j|^2\le A,\qquad
L_j=L_{\Omega_{j,N}}^D,\qquad
\operatorname{supp}\chi_j\subset\Omega_{j,N}.
\tag{19}
$$

The masks have fixed support margins in their larger rectangles, and the last containment is in the form-localization sense of (9). The uniform derivative bound follows from (6). The original cap boundary is retained in every $\Omega_{j,N}$. The exact IMS identity gives a bound on the sum of localized energies, not a factor $J$ times the original energy:

$$
\sum_jq_{L_j}[\chi_j\mathcal T_Nv]
\le\epsilon_N\|v\|^2,\qquad
\epsilon_N=e_N+Ah^2M^2.
\tag{20}
$$

For each patch impose the high-color deletion licensed by its actual radius and potential upper bounds, if such a nontrivial deletion is available. The cut has its fixed positive buffer. A patch whose entire physical operator has a fixed gap can be discarded after a sufficiently low fixed spectral observation. A patch without a useful upper cut retains all its upper colors.

One can also impose a common sufficiently small positive low-color cut. The scalar gap on the enclosing radius cap licenses its [positive low buffer](core-fixed-window-color-deletion.md). Since there are finitely many patch thresholds, the low cut and buffer can be chosen below all nonzero upper buffers. Thus both deletions are compatible whenever an upper cut is used. Let $Q_j$ be the resulting constant retained color projection, and define

$$
\begin{gathered}
D_j=Q_jL_jQ_j,\qquad
\Pi_j=\mathbf1_{[0,E_*]}(L_j),\\
\mathcal D_N=\bigoplus_jD_j,\qquad
\mathcal O_Nv=(Q_j\Pi_j\chi_j\mathcal T_Nv)_{j=1}^J.
\end{gathered}
\tag{21}
$$

Choose the fixed $E_*>0$ below every positive block gap involved. The [fixed-window comparison](core-fixed-window-color-deletion.md) and its upper-band version give, uniformly over this finite row, norm loss and form error at most $\tau_N\le Ce^{-\eta N}$ on $\operatorname{Ran}\Pi_j$. Patches with $\Pi_j=0$ are omitted from the output Hilbert space and from $\mathcal D_N$. Their lost mass is still paid by their high spectral energy in the estimate below.

Each map $Q_j\Pi_j$ is a contraction, and the scalar partition is exact. Its full positive Gram loss is therefore the sum of the corresponding local positive losses. The spectral theorem outside each fixed window and the exponential comparison inside it prove

$$
\boxed{
\begin{aligned}
0\le\mathcal T_N^*\mathcal T_N-\mathcal O_N^*\mathcal O_N
&\le\left(\frac{\epsilon_N}{E_*}+\tau_NM^2\right)I,\\
q_{\mathcal D_N}[\mathcal O_Nv]
&\le(\epsilon_N+\tau_NM^2)\|v\|^2.
\end{aligned}
}
\tag{22}
$$

The sum of exponential errors uses $\sum_j\|\chi_j\mathcal T_Nv\|^2=\|\mathcal T_Nv\|^2$, so it also has no artificial label factor. This preserves all cross columns. For $e_N=o(h)$ the retained energy and Gram loss are $o(h)$, with the scalar localization spending only $O(h^2)$. No Gram lower bound for an individual patch is assumed.

Suppose the original input has dimension $m$ and $\mathcal T_N^*\mathcal T_N\ge aI$ for a fixed $a>0$. Put $\Delta_N=\epsilon_N/E_*+\tau_NM^2$. Normalizing $\mathcal O_N$ by its own full Gram square root and applying spectral Jensen gives, for $\Delta_N<a$,

$$
\boxed{
\sum_j\operatorname{Tr}e^{-\beta D_j}
\ge
m\exp\!\left[-\frac{\beta(\epsilon_N+\tau_NM^2)}
{a-\Delta_N}\right].
}
\tag{23}
$$

For fixed native time $\beta=t/h$, the right side is $m(1-o(1))$ when $e_N=o(h)$. Fixed positive times may also be chosen separately for the patches. Applying the same argument to the positive direct sum $\bigoplus_jt_jD_j/h$ gives

$$
\sum_j\operatorname{Tr}e^{-t_jD_j/h}
\ge m\exp\!\left[
-\frac{(\max_jt_j)(\epsilon_N+\tau_NM^2)}
{h(a-\Delta_N)}\right]
=m(1-o(1)).
\tag{24}
$$

Consequently a strict upper capacity below the original captured column count for this actual finite physical patch row would exclude the original source. In particular, the sufficient target is a sum below $256$ when $m=256$. The row covers the source on the original cap, so it does not assume that one favored well patch captures all columns. Its ordinary compressed Hamiltonians retain their genuine local Dirichlet domains and full kinetic and matrix terms.

The construction supplies the previously separate Gram and form argument for a legitimate patchwise observation. It does not prove the needed heat upper bound. Finer partitions can introduce more output patches and constants depending on their fixed margins; the uniform shrinking-mesh norm observation below does not assert a corresponding heat-row or form-energy comparison at that mesh. Full scalar-well capture, strict physical capacity and the original increasing-rank positive point-spectrum question remain unresolved.

## Uniform shrinking-margin observation

The norm observation admits a quantitative refinement. There are constants $C,c,\delta_0>0$, depending only on the fixed cap, such that for $C/N\le\delta\le\delta_0$,

$$
\boxed{
\mathcal T_N^*\mathcal P_{\delta,N}\mathcal T_N
\le C\left[
\frac{e_N}{\delta^2}
+\frac{h^2M^2}{\delta^4}
+\frac{M^2}{\delta^4}e^{-cN\delta^2}
\right]I.
}
\tag{25}
$$

This statement concerns the original multiplication observation. It does not replace the fixed finite patch heat row by a growing collection with uniformly controlled heat capacity.

To prove it, use a product partition in the two scalar coordinates with mesh $\epsilon\delta$, for a sufficiently small cap-dependent constant $\epsilon>0$. A standard partition on a bounded interval is obtained by translating one fixed smooth bump, then dividing each bump by the positive square root of their squared sum. Its derivatives are bounded by a constant times the inverse mesh, and the number of overlapping bumps is uniformly bounded. Taking products, then composing with $t=|y|^2$ and $u=U_N$, gives

$$
\sum_j\chi_j^2=1,\qquad
\sum_j|\nabla\chi_j|^2\le C\delta^{-2},\qquad
\sum_jq_{L_j}[\chi_j\mathcal T_Nv]
\le(e_N+Ch^2\delta^{-2}M^2)\|v\|^2.
\tag{26}
$$

Choose the larger localization rectangle for each bump with a fixed relative support margin. By decreasing $\epsilon$, the product $2tu$ varies by at most $\delta/8$ between its infimum $m_j$ on the bump support and the upper product $2R_j^2u_{+,j}$ on that larger rectangle. Uniform finite-rank convergence in (10) costs at most $C/N$, absorbed by increasing the lower constant in $C/N\le\delta$.

If $m_j+\delta>F(24)$, there is no forbidden color on that support. Otherwise, when $m_j+\delta/2>F(0)$, define $c_{2,j}$ and $c_{3,j}$ by $F(c_{2,j})=m_j+\delta/2$ and $F(c_{3,j})=m_j+3\delta/4$. The derivative of $F$ is bounded above and below on $[0,24]$, so the color separation is at least a fixed multiple of $\delta$. Every forbidden color on the bump support lies above $c_{3,j}$. The actual block-gap formula from [the kinetic color theorem](core-physical-color-heat.md#transfer-through-a-bounded-interaction-of-arbitrary-size), including its preceding equation (12), yields

$$
A_j\ge g_0\delta^2,\qquad
b_{3,j}-b_{2,j}\ge c_0N\delta,\qquad
b_{i,j}=\sqrt{c_{i,j}d/2}.
\tag{27}
$$

Here $g_0,c_0>0$ are uniform. For the first inequality, write the exact gap as $g_N=(F_N(c)-2R^2u_+)^2/ [R^2(\sqrt{F_N(c)}+\sqrt{2R^2u_+})^2]$. The numerator has a fixed multiple of $\delta^2$, and the denominator is bounded above on the enclosing cap, even when a rectangle approaches $t=0$. If $m_j+\delta/2\le F(0)$ instead, the same calculation gives a gap $g_0\delta^2$ for the whole localized physical operator and no color transfer is needed.

For the color case use the same integer-bin weight $W$ as in that theorem. The bounded self-adjoint interaction has diagonals $V_\ell$ with $V_\ell^*=V_{-\ell}$, $|\ell|\le2$, and uniformly bounded norms. On the common operator domain, the real part of the weighted operator obeys the sharper estimate

$$
\begin{aligned}
A_\alpha&=e^{\alpha W}Ae^{-\alpha W},\\
\operatorname{Re}(A_\alpha-A)
&=\sum_{\ell=-2}^{2}(\cosh(\ell\alpha)-1)V_\ell,\\
\|\operatorname{Re}(A_\alpha-A)\|
&\le4M_*(\cosh(2\alpha)-1)\le C_*\alpha^2
\qquad(0\le\alpha\le1).
\end{aligned}
\tag{28}
$$

The terms linear in $\alpha$ are skew-adjoint and therefore disappear from the real part. Choose $\alpha=a\delta$, with fixed $a>0$ sufficiently small, and observe the true physical spectral interval $[0,g_0\delta^2/4]$. Its weighted Sylvester integral has positive separation at least $g_0\delta^2/2$. The source lies in at most two boundary bins and has uniformly bounded norm. Removing the weight beyond the distance in (27) gives

$$
\boxed{
\|P_{c_{3,j}}^\uparrow
\mathbf1_{[0,g_0\delta^2/4]}(L_j)\|
\le C\delta^{-2}e^{-cN\delta^2}.
}
\tag{29}
$$

At each finite rank the weight is bounded. Its generator is a bounded perturbation of the original self-adjoint operator, and (28) gives the required semigroup norm bound by the norm differential inequality. A small operator-norm perturbation relative to the block gap is not assumed. In particular this argument establishes a norm observation only; it does not silently import the stronger weighted graph estimate from a fixed buffer.

For each bump, the forbidden multiplication projector is below its fixed high-color projection throughout the support; use the identity projection in the scalar-gap case and zero when no forbidden color is present. Since the scalar partition is exact, the sum of these observations dominates $\mathcal P_{\delta,N}$. Split each localized column at $g_0\delta^2/4$, apply (29) to its low part and the spectral energy bound to its high part. Squaring and summing uses (26) and $\sum_j\|\chi_j\mathcal T_Nv\|^2=\|\mathcal T_Nv\|^2$. Thus no factor equal to the number of mesh cells appears, and (25) follows after decreasing $c$ once.

For example, if $e_N=o(h)$ and $M$ is fixed, take $\delta_N=A\sqrt{\log N/N}$ with a sufficiently large fixed $A$. Then

$$
\boxed{
\begin{aligned}
\|\mathcal T_N^*\mathcal P_{\delta_N,N}\mathcal T_N\|
&=o\!\left(\frac1{N\log N}\right),\\
\left\|\mathcal T_N^*
\bigl(F(\widehat C)-2|y|^2U_N\bigr)_+
\mathcal T_N\right\|
&=O\!\left(\sqrt{\frac{\log N}{N}}\right).
\end{aligned}
}
\tag{30}
$$

The first estimate follows directly from (25) and $h\asymp N^{-2}$. For the second, the positive defect is at most $\delta_N$ off the forbidden region and is uniformly bounded on the cap. This gives a quantitative joint-support restriction while retaining the original physical source and the exact form-only premise. Neither the admissible layer nor its shrinking rate implies a strict interacting heat bound.

## Provenance

The unit entry was reread in full for batch 90. Accepted own-unit inputs are the physical native form, actual quartic derivative, scalar IMS identity, Gauss angular estimate and batch-89 fixed-window color comparison. The scalar localization, finite joint cover, original-source covariance estimate, joint-support consequence, complete patch-row Gram/form reconstruction and uniform shrinking-margin observation are derived here. The Markdown and LaTeX style skills are applied. No external source, other-unit research, forum or AGENTS2.md is used. Unchanged proofs are not broadly re-audited, and no numerical spectral certificate is introduced. New mathematical conclusions await independent review.
