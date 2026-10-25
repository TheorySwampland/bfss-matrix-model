# Zero-tail Cauchy observation and the normal gap

**Batch 91 continuation.** The [critical tail observation](binary-critical-tail-observation.md) now bounds the original tail-normalized boundary datum by $CR^{-1/4}$ and transfers the complete Cauchy error without bounding the whole boundary-to-tail operator. The resulting residue keeps the actual pole-energy ratio. Strict suppression and matching remain unresolved.

## Result

The complete common-charge system turns the true zero-mode source into a known boundary observable, with a relative error that survives normalization by the exact boundary Gram. A second estimate replaces the preceding weak spatial tail Gram by one that also measures the actual positive-fast normal tail. Both statements retain the original physical operator, ambient sphere, entire zero kernel and complete inward source.

Let $\mathcal Z=\ker H_2$, let $P_0$ be its orthogonal projection, and let $\mathsf T_R:\mathcal Z\longrightarrow L^2(\Sigma_R)$ be the actual trace map on $\Sigma_R=\{r=R\}$. Set

$$
\mathsf W_R=\mathsf T_R^*\mathsf T_R>0,
\qquad
\mathsf V_R=\mathsf T_R\mathsf W_R^{-1/2},
\qquad
\mathsf a_R=P_0g_R,
\qquad g_R=H_2E_R.
\tag{1}
$$

The actual inward lift has trace $f_R$, with $\|f_R\|=1$, and $k=2\cdot2^{1/4}$ as in [the boundary-pole construction](binary-evanescent-boundary-pole.md). Then

$$
\boxed{
\left\|\mathsf W_R^{-1/2}\mathsf a_R
+k\sqrt R\,\mathsf V_R^*f_R\right\|
\le CR^{-1},
}
\tag{2}
$$

and hence

$$
\boxed{
\mathsf a_R^*\mathsf W_R^{-1}\mathsf a_R
=k^2R\,\|\mathsf V_R^*f_R\|^2+O(R^{-1/2}).
}
\tag{3}
$$

The squared norm on the right is the actual projection of $f_R$ onto the trace range of the whole zero kernel. The estimate has no loss from an exponentially small eigenvalue of $\mathsf W_R$. It does not assert that this projection vanishes.

For the actual invisible Dirichlet frame $\Phi_R$, energy matrix $\mathsf L_R$ and overlap $\mathsf M_R=P_0\Phi_R$ from [the relative-flux note](binary-invisible-relative-flux.md), a positive tail Gram $\mathsf G_R$ is defined below. It satisfies

$$
\boxed{
\mathsf L_R\succeq C^{-1}\mathsf M_R^*\mathsf G_R\mathsf M_R,
\qquad
\|\mathsf L_R^{-1/2}\Phi_R^*g_R\|
\le C\|\mathsf G_R^{-1/2}\mathsf a_R\|+O(R^{-1/2}).
}
\tag{4}
$$

In addition to the original inverse-square weighted full tail, $\mathsf G_R$ contains the actual normal tail with weight proportional to radius. For that component it improves the weight by three powers. Neither a comparison of $\mathsf W_R$ with $\mathsf G_R$ nor the required vanishing observation is proved here. The original amplitude and finite-mass questions remain unresolved. This batch-90 derivation awaits independent review.

## Exact common-charge boundary identity

Use an inner product conjugate-linear in its first argument. In the ambient dimension $D=27$, write the original charge near the sphere as

$$
Q_\alpha=-i a_\alpha(\nu)\partial_\nu+T_{\alpha,R},
\qquad a_\alpha(\nu)^2=\tfrac12 I.
\tag{5}
$$

Here $T_{\alpha,R}$ includes the full tangential differential operator and the original quadratic charge multiplier. No intrinsic half-density or free oscillator replaces the physical boundary measure in (5).

For a global common zero vector $\Omega$ and a smooth physical test $v$ on the ball, first-order Green's identity gives

$$
\langle\Omega,Q_\alpha v\rangle_{B_R}
-\langle Q_\alpha\Omega,v\rangle_{B_R}
=-i\langle\mathsf T_R\Omega,
a_\alpha(\nu)\operatorname{tr}v\rangle_{\Sigma_R}.
\tag{6}
$$

Take $v=Q_\alpha E_R$, sum all sixteen rows, and use the exact physical identity $H_2=\tfrac1{16}\sum_\alpha Q_\alpha^2$. This proves

$$
\boxed{
\mathsf a_R=\mathsf T_R^*b_R,
\qquad
b_R=-\frac{i}{16}\sum_{\alpha=1}^{16}
a_\alpha(\nu)\operatorname{tr}(Q_\alpha E_R).
}
\tag{7}
$$

The unknown zero mode enters only through its boundary trace. Its normal derivative has disappeared. The boundary term is essential: $E_R$ has nonzero trace, so global self-adjointness cannot be used to declare $P_0g_R=0$.

For an equivalent tangential expression define

$$
B_{\alpha,R}=-2i a_\alpha(\nu)T_{\alpha,R},
\qquad
\overline B_R=\frac1{16}\sum_\alpha B_{\alpha,R}.
\tag{8}
$$

These operators are symmetric on the smooth physical boundary core. To account for curvature explicitly, put $\kappa=(D-1)/R$. Tangential integration and the original constant Cartesian symbol give

$$
T_{\alpha,R}^*=T_{\alpha,R}+i\kappa a_\alpha(\nu),
\qquad
\{T_{\alpha,R},a_\alpha(\nu)\}
=-\frac{i\kappa}{2}I,
\qquad
B_{\alpha,R}^*=B_{\alpha,R}.
\tag{9}
$$

For the second identity, the principal tangential derivative contributes $-i(D-1)/(2R)$. The original quadratic charge multiplier anticommutes with its radial symbol: the three-gamma diagonal vanishes, and the remaining contractions vanish by the antisymmetry of the color structure constants. In the adjoint of $B_{\alpha,R}$, the two curvature terms cancel. Thus no omitted mean-curvature scalar is hidden in the last identity.

Equations (5) and (7) now give the exact alternative

$$
\boxed{
b_R=\tfrac12\bigl(\overline B_Rf_R-\partial_\nu E_R\bigr).
}
\tag{10}
$$

For the actual zero trace, $\partial_\nu\Omega=B_{\alpha,R}\mathsf T_R\Omega$ for every row. Moving this tangential operator in the boundary inner product recovers the second-order Cauchy formula in the preceding note, including its sign.

## The actual inward boundary current

The accepted inward construction has the leading common charge column

$$
\operatorname{tr}(Q_\alpha E_R)
=-2ik\sqrt R\,c_\alpha f_R+O_{L^2}(R^{-1}),
\qquad
a_\alpha(\nu)=c_\alpha+O(R^{-3/2}x),
\qquad c_\alpha^2=\tfrac12 I.
\tag{11}
$$

Here $x$ is the normalized fast variable; its fixed Gaussian-polynomial norms on the constructed trace are bounded. The complete first transport, fast-scaling derivative, density, ambient-sphere correction, open component and exact trace repair are included in the remainder. For the ungated analytic datum, its established flat graph change is included as well. Equation (11) is an estimate for the original normalized boundary family, not a claim about an arbitrary unknown zero-mode trace.

Substitution into (7) yields

$$
\boxed{
b_R=-k\sqrt R\,f_R+\epsilon_R,
\qquad \|\epsilon_R\|\le CR^{-1}.
}
\tag{12}
$$

The leading sign is negative. The fast part of a decaying outward common-charge branch already contributes $-ik\sqrt R\,c_\alpha$; the inward radial derivative contributes the same sign. Their sum gives the factor two in (11). The common-charge equation therefore does not cancel the leading inward source observation.

The trace Gram is positive definite by the accepted injectivity of the zero-mode trace in [exact boundary matching](binary-exact-boundary-matching.md). Consequently $\mathsf V_R$ in (1) is an isometry. Multiply (7), (12) by $\mathsf W_R^{-1/2}$:

$$
\mathsf W_R^{-1/2}\mathsf a_R
=-k\sqrt R\,\mathsf V_R^*f_R+\mathsf V_R^*\epsilon_R,
\qquad \|\mathsf V_R^*\epsilon_R\|\le CR^{-1}.
\tag{13}
$$

This proves (2). Since $\|\mathsf V_R^*f_R\|\le1$, the cross term in its squared norm is $O(R^{-1/2})$, proving (3). The isometry is what pays the inverse boundary Gram. An ordinary absolute estimate on $\mathsf T_R$ or $\mathsf W_R^{-1}$ is neither used nor sufficient for this step.

## Normal gap as a relative tail observation

Use the exact intrinsic Gaussian column $J=J_\delta$, projection $P=JJ^*$ and complement $\mathsf Q=1-P$ from [exponential transfer](binary-invisible-exponential-transfer.md). Its adapted invariant radius is denoted $\varrho=\rho_\delta$ here to distinguish it from $\rho=\langle r\rangle$. On the entire support of the Gaussian column, $\varrho$ equals the slow radius. Globally,

$$
c_\delta r\le\varrho\le r,
\qquad |\nabla\varrho|\le1,
\qquad [m(\varrho),P]=0
\tag{14}
$$

for every bounded scalar $m$. The projection includes its original invariant macroscopic fast gate and the complete physical fermion module. Its exact radius commutation, rather than a commutation with the native sphere, is used below.

The accepted normal form, equation (22) of that note, gives fixed $\gamma_0>0$, $C_0$ and $R_0$ such that

$$
q_2[v]\ge
\gamma_0\|\sqrt{\varrho}\,\mathsf Qv\|^2
-C_0\|\varrho^{-1}Pv\|^2,
\qquad \operatorname{supp}v\subset\{\varrho>R_0\}.
\tag{15}
$$

Fix one smooth cutoff $\chi(\varrho)$ that is zero below $R_0$ and one above $2R_0$. Let $w$ be any physical charge-form vector orthogonal to the whole zero kernel. Reduced Hardy with exponent one gives $\|\rho^{-1}w\|\le Cq_2[w]^{1/2}$. The exact scalar charge commutator then implies

$$
q_2[\chi w]\le Cq_2[w],
\qquad
\|\varrho^{-1}P\chi w\|\le Cq_2[w]^{1/2}.
\tag{16}
$$

The cutoff derivative is supported in a fixed compact annulus, where the weighted Hardy norm controls its contribution. In the second inequality use the exact commutation in (14) and comparability of $\varrho$ with $r$. Applying (15) proves the reduced normal energy bound

$$
\boxed{
\|\mathbf1_{\{\varrho>2R_0\}}
\sqrt{\varrho}\,\mathsf Qw\|
\le Cq_2[w]^{1/2}.
}
\tag{17}
$$

No strong Hamiltonian domain is required. In particular the vector $w=\mathsf X_Rc$, where

$$
\mathsf X_R=(1-P_0)\Phi_R\mathsf L_R^{-1/2},
\qquad q_2[\mathsf X_Rc]=\|c\|^2,
\tag{18}
$$

is admissible. Its zero-extended Dirichlet frame is in the global first-charge domain; the boundary distribution in its second derivative is not used.

For $R>2R_0$, the set $\{\varrho>R\}$ lies outside the original physical ball because $\varrho\le r$. Moreover $\mathsf Q$ commutes with its indicator. The zero extension therefore gives the exact identity

$$
\mathbf1_{\{\varrho>R\}}\mathsf Q\mathsf X_R
=-\mathbf1_{\{\varrho>R\}}
\mathsf Q\mathsf M_R\mathsf L_R^{-1/2}.
\tag{19}
$$

This step would be invalid if the nonlocal Gaussian projection were simply commuted through the native sphere. The adapted exterior set avoids that replacement.

## Stronger true-tail Gram

Define two positive forms on the finite-dimensional whole kernel by

$$
\begin{aligned}
\langle\Omega,\mathsf F_R\Omega\rangle
&=\|\mathbf1_{\{\varrho>R\}}
\sqrt{\varrho}\,\mathsf Q\Omega\|^2,\\
\mathsf T_1(R)
&=\left.P_0\mathbf1_{\{r>R\}}\rho^{-2}P_0\right|_{\mathcal Z},
\qquad
\mathsf G_R=\mathsf F_R+\mathsf T_1(R)>0.
\end{aligned}
\tag{20}
$$

Existing whole-kernel moments make $\mathsf F_R$ finite. The second summand is positive definite by unique continuation and makes no claim about injectivity of a normal-tail observation alone. Both terms are actual spatial observations of global zero modes.

Equations (17)–(19) give $\mathsf L_R^{-1/2}\mathsf M_R^*\mathsf F_R\mathsf M_R\mathsf L_R^{-1/2}\preceq CI$. The exponent-one relative Hardy estimate of the preceding note gives the same inequality with $\mathsf T_1(R)$. Adding them proves

$$
\boxed{
\mathsf L_R^{-1/2}\mathsf M_R^*\mathsf G_R
\mathsf M_R\mathsf L_R^{-1/2}\preceq CI,
\qquad
\mathsf L_R\succeq C^{-1}\mathsf M_R^*\mathsf G_R\mathsf M_R.
}
\tag{21}
$$

The normal contribution now carries weight $\varrho$ rather than an inverse-square spatial weight. On a fixed-radius normal component this is a gain of three powers of radius. No comparison of the full open tail with the normal tail, or of different exterior radii, is assumed.

The exact source decomposition from the relative-flux note is

$$
\mathsf L_R^{-1/2}\Phi_R^*g_R
=\mathsf L_R^{-1/2}\mathsf M_R^*\mathsf a_R+d_R,
\qquad \|d_R\|=O(R^{-1/2}).
\tag{22}
$$

The first inequality in (21) bounds $\mathsf L_R^{-1/2}\mathsf M_R^*\mathsf G_R^{1/2}$. Factoring the zero-source vector through $\mathsf G_R^{1/2}$ proves (4). Thus the sufficient observation is now

$$
\boxed{
\|\mathsf G_R^{-1/2}\mathsf a_R\|^2=o(\sqrt R).
}
\tag{23}
$$

This would make the invisible source residue $o(\sqrt R)$ and leave the positive leading inward cost. Equation (23) remains unproved. The improvement is a stronger actual denominator, with the full source left unchanged.

## Exact remaining boundary-to-tail comparison

The boundary observation and spatial tail denominator fit together without commuting any matrix factors. Define

$$
\mathsf C_R=\mathsf G_R^{-1/2}\mathsf W_R^{1/2}.
\tag{24}
$$

Equation (13) gives

$$
\boxed{
\mathsf G_R^{-1/2}\mathsf a_R
=\mathsf C_R\left[-k\sqrt R\,\mathsf V_R^*f_R+e_R\right],
\qquad \|e_R\|\le CR^{-1}.
}
\tag{25}
$$

This is the precise remaining observation. The source has a known direction and controlled relative boundary error; the actual transfer from boundary trace to exterior normal energy is still present in $\mathsf C_R$.

For example, the two genuine estimates $\|\mathsf C_R\mathsf V_R^*f_R\|=o(R^{-1/4})$ and $\|\mathsf C_R\|=o(R^{5/4})$ would imply (23). A stronger sufficient comparison would be $\mathsf W_R\preceq CR^{-1/2}\mathsf G_R$, together with $\|\mathsf V_R^*f_R\|\to0$. Neither statement is established. In particular, high fast excitation can change the relation between a boundary trace and its future spatial tail; it is not replaced by a scalar exponential model.

The boundary approximation error in (13) has already been paid in its own exact Gram. It cannot be carried through $\mathsf C_R$ without controlling that operator. This keeps the remaining condition-number issue at the actual boundary-to-tail interface rather than concealing it in an absolute exponential remainder.

## Single invisible line and matching precision

If the authorized threshold theorem is adopted as in the preceding note, a nonempty invisible kernel is the unique global zero line. Let $\Omega$ have norm one, put $\tau_R=\|\mathsf T_R\Omega\|>0$, and define

$$
\eta_R=\left\langle\frac{\mathsf T_R\Omega}{\tau_R},f_R\right\rangle,
\qquad
\gamma_R=-\frac{\langle\Omega,g_R\rangle}{k\sqrt R\,\tau_R}.
\tag{26}
$$

The boundary theorem gives $|\gamma_R-\eta_R|\le CR^{-3/2}$ without a small-tail divisor. If $m_R=\langle\Omega,\phi_R\rangle\ge0$ and $\lambda_R$ is the actual invisible pole, set $\beta_R=\lambda_R/(k\sqrt R\,\tau_R^2)$. Then the leading zero-source residue is exactly

$$
\boxed{
\frac{m_R^2|\langle\Omega,g_R\rangle|^2}
{\lambda_R\sqrt R}
=k\,\frac{m_R^2|\gamma_R|^2}{\beta_R}.
}
\tag{27}
$$

Consequently leading cancellation requires $m_R^2|\gamma_R|^2/\beta_R\to1$. Even $\eta_R\to0$ would not alone exclude it, because $\beta_R$ could also tend to zero. The theorem fixes the true boundary direction; it does not provide a nonzero lower bound on that independent energy-to-trace ratio.

The raw residue throughout is $\|\mathsf L_R^{-1/2}\Phi_R^*g_R\|^2$. Its exact relation to intrinsic normal flux retains $\mathsf L_R^{1/2}\Phi_R^*E_R$, as recorded in the preceding note. That lift term is superpolynomially small, whereas replacement of the raw source residue by its true-zero-source part still costs $O(R^{-1/4})$. Neither is silently substituted for an error at the requested $R^{-5/2}$ matching scale. No amplitude nonvanishing or rank-uniform spectral conclusion is claimed.

## Provenance

The own-unit entry was reread in full for batch 90. A focused helper derived the exact sixteen-row boundary identity, the ambient surface-adjoint cancellation and the conditioned boundary-Gram estimate. The route lead combined them with the actual normal form, exact commuting radius and previous inverse-energy defect column to obtain the stronger tail Gram and the ordered remaining comparison. Only the affected interface was examined; unchanged proofs were not broadly audited. The complete inward source, open component, ambient-sphere correction and raw/intrinsic lift term are retained. Only this unit and temporary resources were used; no other unit, forum or AGENTS2.md was consulted. The Markdown style skill is applied. Only this new note is written by this route, and shared metadata and publication remain with the root.
