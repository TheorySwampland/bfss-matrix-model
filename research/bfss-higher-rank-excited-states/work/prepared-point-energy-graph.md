# Prepared point energy graph

Date: 2026-10-16. Batch: 051. Status: a source-specific physical energy and charge graph bound for the point component of the same fifth-order binary preparation, with derivatives along genuine captured seed families. The matched joint-parameter coboundary has an exact point-free resolvent identity and a quadratic source-pair derivative budget. The energy window is fixed in normalized physical energy. No sharp-energy trace or unfiltered small energy graph is asserted. These deductions await independent review.

The unit [entry](../ENTRY.md) was read in full. Inputs are the actual [fifth-order binary comparison](binary-fifth-order-comparison.md), its [terminal channel completion](binary-terminal-channel-completion.md), and the form-domain identities in [actual comparison pole cancellation](actual-comparison-pole-cancellation.md). That last note already proves the bare $O(h^5)$ prepared point norm and the affine response of a form-domain coboundary. The additional conclusions below are the same-source physical spectral graph, controlled seed-family derivatives, and the quadratic response bounds for the actual matched error.

## Fixed captured operator

Let

$$
H=\mathbb H_h,\qquad Q_\alpha^2=H,\qquad
K=K_h=A_h+|p_y|^2/2,
\tag{1}
$$

with the physical normalized Hamiltonian and charges. Retain the exact isometric binary wave operator $W=W_h$, its intertwining $HW=WK$, and its absolutely continuous range.

Parameterize the existing captured class by its fixed seed space $\mathscr G_h$ and captured map $C_h$. Keep every physical reconstruction, capture window and source history fixed. The initial physical preparation and the original complete outgoing coefficient are the linear maps

$$
E_h=J_0(0)C_h,
\qquad
A_h^{\mathrm{out}}g
=C_hg+\sum_{j=1}^4a_{j,h}(C_hg).
\tag{2}
$$

The notation $A_h^{\mathrm{out}}$ is unrelated to the child Hamiltonian $A_h$ in (1). The accepted uniform operator statement gives

$$
\boxed{
\Delta_h=E_h-WA_h^{\mathrm{out}},\qquad
\|\Delta_h\|_{\mathscr G_h\to\mathscr H}\le Ch^5.
}
\tag{3}
$$

All columns in (2) are in their actual operator domains. The coefficient $A_h^{\mathrm{out}}g$ is the original sum of all four retained histories; it is not replaced by $W^*E_hg$ or by a newly chosen asymptotic coefficient. The terminal completion gives a representation of (3) by its actual physical defect with an integrable first time moment, but no derivative of $W$ is used below.

Let $P_{\mathrm p}=P_{\mathrm{pp}}(H)$. Since $P_{\mathrm p}W=0$, equation (3) gives the exact identity

$$
P_{\mathrm p}E_h=P_{\mathrm p}\Delta_h.
\tag{4}
$$

It concerns the full point spectrum, including zero, with no multiplicity or eigenvalue-spacing factor.

## Physical spectral graph

Fix a bounded Borel set $B\subset[0,\Lambda_B]$ in normalized physical energy, with $\Lambda_B$ independent of $h$, and put

$$
P_B=\mathbf1_B(H),\qquad P_{\mathrm p,B}=P_{\mathrm p}P_B.
\tag{5}
$$

The set $B$ is fixed while taking the derivatives below. For every fixed $s\ge0$, spectral calculus and (4) imply

$$
\boxed{
\begin{aligned}
\|(1+H)^sP_{\mathrm p,B}E_h\|
&\le (1+\Lambda_B)^sCh^5,\\
\|Q_\alpha P_{\mathrm p,B}E_h\|
&\le\sqrt{\Lambda_B}\,Ch^5.
\end{aligned}
}
\tag{6}
$$

The charge commutes with the spectral projections of its square; hence the second line is the actual BFSS charge graph estimate. It does not use an ordinary kinetic-energy bound or a weighted norm of $P_{\mathrm p,B}$. The same constants work for the finite family of physical charges. The construction retains every point eigenspace in the window.

Equation (6) also holds with $P_{\mathrm p,B}E_h$ replaced by $P_B\Delta_h$. Thus the actual error has an $O(h^5)$ physical energy graph after restriction to a fixed bounded physical energy window, even though its unfiltered energy graph has not been shown small. If a window with ceiling $\Lambda_B(h)$ is used instead, the displayed factors $(1+\Lambda_B(h))^s$ and $\sqrt{\Lambda_B(h)}$ must be retained.

The statement is source-specific. It estimates the point projector applied to $E_h$ by using the actual absolutely continuous comparison. It gives no improved operator norm for a spatially weighted point projector on arbitrary vectors.

## Genuine seed derivative

Let $\theta$ be a real preparation parameter and suppose

$$
g_h\in C^r(\Theta;\mathscr G_h),\qquad
\sup_{\theta\in\Theta}\|\partial_\theta^jg_h(\theta)\|
\le C_jh^{-j},\qquad 0\le j\le r.
\tag{7}
$$

Define the actual family by

$$
e_h(\theta)=E_hg_h(\theta),\qquad
a_h(\theta)=A_h^{\mathrm{out}}g_h(\theta),\qquad
\delta_h(\theta)=e_h(\theta)-Wa_h(\theta).
\tag{8}
$$

The operators and physical Hamiltonian are held fixed. Their linearity and (3) prove

$$
\boxed{
\|\partial_\theta^j\delta_h(\theta)\|\le C_jh^{5-j},
\qquad
\|(1+H)^sP_{\mathrm p,B}\partial_\theta^je_h(\theta)\|
\le C_{j,s,B}h^{5-j}.
}
\tag{9}
$$

The physical charge version is

$$
\boxed{
\|P_{\mathrm p,B}\partial_\theta^je_h\|
+\|Q_\alpha P_{\mathrm p,B}\partial_\theta^je_h\|
\le C_{j,B}h^{5-j}.
}
\tag{10}
$$

In particular the same prepared point component has order $h^5$ and its first preparation derivative has order $h^4$, both in this bounded-energy charge graph. Differentiating the fixed point projector requires no eigenvector derivative. The full unweighted point component obeys the first estimate in (9) without $P_B$ or $(1+H)^s$.

There are concrete nonconstant families satisfying (7). In any of the compact outer seed components, let $b(y)$ be a fixed smooth bounded real multiplier, equal to a prescribed linear outer phase on that seed support. Then

$$
g_h(\theta)=e^{i\theta b(y)/h}g_h(0)
\tag{11}
$$

has $\|\partial_\theta^jg_h\|\le\|b\|_\infty^jh^{-j}\|g_h(0)\|$. The fixed compact prefilters and exact child and outer filters in $C_h$ are applied afterward, as in the accepted captured class. Thus all differentiated coefficients are captured inputs for the same construction. No new energy-dependent reconstruction or varying physical Hamiltonian is introduced.

For an interval on which the norms of $e_h$ and $a_h$ have a fixed positive lower bound, separate normalization preserves (9)–(10). Derivatives of the normalizing factors cost at most $h^{-j}$, while the point component and its derivatives already have the small factors in (9). At $\theta=0$, the original normalized preparation and original normalized outgoing coefficient can therefore be retained. The earlier regular-detector matching gives a zero-order point estimate for that detector; differentiated regular-detector matching is a separate input and is not inferred here.

The parameter $\theta$ differentiates an actual family of captured packets. Even when the phase changes the packet's energy distribution, it is not evaluation or differentiation of a spectral disintegration at one physical energy. Equation (9) is consequently not the missing stationary residual jet.

## Matched joint-parameter source

For $z\notin\mathbb R$, keep the actual pair in (8) and form its joint-parameter source

$$
\begin{aligned}
s_e(z,\theta)&=(H-z)e_h(\theta),\\
s_a(z,\theta)&=(K-z)a_h(\theta),\\
q_h(z,\theta)&=s_e(z,\theta)-Ws_a(z,\theta)
=(H-z)\delta_h(\theta).
\end{aligned}
\tag{12}
$$

These are genuine global domain-valued coboundaries. In particular, (12) retains the same preparation and all outgoing coefficient histories. With $G(z)=(H-z)^{-1}$ and $G_{\mathrm c}(z)=G(z)P_{\mathrm c}(H)$, the exact identities are

$$
\boxed{
G(z)q_h(z,\theta)=\delta_h(\theta),\qquad
G_{\mathrm c}(z)q_h(z,\theta)=P_{\mathrm c}\delta_h(\theta),
\qquad
G(z)P_{\mathrm p}q_h(z,\theta)=P_{\mathrm p}e_h(\theta).
}
\tag{13}
$$

Thus

$$
\boxed{
\|\partial_\theta^j[G_{\mathrm c}(z)q_h(z,\theta)]\|
\le C_jh^{5-j},\qquad
\partial_z[G_{\mathrm c}(z)q_h(z,\theta)]=0.
}
\tag{14}
$$

These estimates are uniform in the nonreal parameter and involve no point-band or continuous-resolvent norm. After applying $P_B$, they also hold in every fixed energy graph in (6). The band-restricted matched source itself satisfies

$$
\|P_B\partial_\theta^jq_h(z,\theta)\|
\le C_j(\Lambda_B+|z|)h^{5-j}.
\tag{15}
$$

No analogous small unfiltered norm of $H\delta_h$ is required for (13)–(14), and none is asserted. The bounds concern the exactly correlated source and inverse, not an estimate of the inverse on arbitrary physical sources.

Joint dependence on $z$ is essential. If the source is frozen at $z_0$, the exact formula becomes

$$
G_{\mathrm c}(z)q_h(z_0,\theta)
=P_{\mathrm c}\delta_h(\theta)
 +(z-z_0)G_{\mathrm c}(z)\delta_h(\theta).
\tag{16}
$$

The derivative at $z=z_0$ now contains $G_{\mathrm c}(z_0)\delta_h$, for which (3) alone gives no uniform boundary estimate. Equation (14) therefore cannot be used as a fixed-source limiting absorption or sharp-energy derivative theorem.

## Quadratic source-pair budget

The same cancellation has a useful quadratic form. All formulas also hold for finitely many source columns, with the corresponding Gram matrices. For the actual point component of the prepared source, define

$$
\Sigma_{\mathrm p,e}(z,\theta)
=s_e(\bar z,\theta)^*G(z)P_{\mathrm p}s_e(z,\theta).
\tag{17}
$$

The form identity gives

$$
\begin{aligned}
\Sigma_{\mathrm p,e}(z,\theta)
&=q_H[P_{\mathrm p}e_h(\theta)]
-z\,e_h(\theta)^*P_{\mathrm p}e_h(\theta),\\
\partial_z\Sigma_{\mathrm p,e}
&=-e_h^*P_{\mathrm p}e_h.
\end{aligned}
\tag{18}
$$

The energy-independent first term is well-defined at each fixed $h$ by the actual domain statement. It need not be small without an additional unfiltered graph estimate. The derivative, however, is quadratic in the already controlled prepared point component. From (9),

$$
\boxed{
\|\partial_\theta^j\partial_z\Sigma_{\mathrm p,e}(z,\theta)\|
\le C_jh^{10-j},\qquad
\partial_z^2\Sigma_{\mathrm p,e}=0.
}
\tag{19}
$$

No bounded-energy restriction is needed for (19). For example, the point contribution to a joint-parameter vertical difference is exactly

$$
\Sigma_{\mathrm p,e}(z+i\gamma,\theta)
-\Sigma_{\mathrm p,e}(z,\theta)
=-i\gamma\,e_h(\theta)^*P_{\mathrm p}e_h(\theta),
\tag{20}
$$

with norm at most $C|\gamma|h^{10}$. On the fixed band $B$, (6) additionally gives the full bound

$$
\|\partial_\theta^j\Sigma_{\mathrm p,B,e}(z,\theta)\|
\le C_{j,B}(\Lambda_B+|z|)h^{10-j}.
\tag{21}
$$

For the matched error source in (12), the continuous source-pair response is likewise

$$
\begin{aligned}
\Sigma_{\mathrm c,\Delta}(z,\theta)
&=q_h(\bar z,\theta)^*G_{\mathrm c}(z)q_h(z,\theta)\\
&=q_H[P_{\mathrm c}\delta_h(\theta)]
-z\,\delta_h(\theta)^*P_{\mathrm c}\delta_h(\theta),\\
\|\partial_\theta^j\partial_z\Sigma_{\mathrm c,\Delta}\|
&\le C_jh^{10-j}.
\end{aligned}
\tag{22}
$$

The full-space and point-space matched responses obey the same derivative bound. A finite-band restriction also makes their undifferentiated response $O(h^{10-j})$ on bounded $z$ sets. The small quantity here is the response built from the matched error source. The difference of the two individual prepared responses has the different derivative $-(e_h^*e_h-a_h^*a_h)$, generally only $O(h^5)$ as already recorded in the pole-cancellation note; for separately normalized single columns that particular derivative is zero. These two quadratic expressions should not be interchanged.

## Remaining distinction

The point component of this actual preparation now has a source-specific $h^5$ bound in every fixed bounded physical energy graph, an $h^4$ first derivative along the explicit captured families, and a quadratic $h^{10}$ joint-parameter response derivative. These conclusions bypass weighted point-projection constants and preserve the original outgoing coefficient.

They do not identify the packet parameter with physical spectral energy. The terminal first time moment gives a scalar modulation derivative, while the sharp-energy comparison requires differentiation of the actual spectral source and its channel identification. The exact mixed energy graph described in [stationary comparison energy derivative](stationary-comparison-energy-derivative.md) remains a distinct issue. Likewise, an unfiltered $O(h^5)$ physical charge graph would require more than the Hilbert estimate (3); the accepted construction explicitly does not insert an $H\dot Y$ bound for differentiated Sylvester outputs. No such bound or stationary residual realization is supplied here.
