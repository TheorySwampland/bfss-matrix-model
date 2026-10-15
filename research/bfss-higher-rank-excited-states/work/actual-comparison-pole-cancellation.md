# Actual comparison pole cancellation

Date: 2026-10-16. Batch: 048. Status: actual BFSS weighted charge identities justify cancellation of the point poles for a domain-compatible stationary comparison residual. The fifth-order captured preparation also has an unconditional $O(h^5)$ point component. A sharp-energy residual with the required differentiated bounds has not been constructed here. The unit [entry](../ENTRY.md) was read in full; no independent review is claimed.

## Actual input and distinction

Use the physical scaled Hamiltonian $\mathbb H_h$ and its normalized charge $\mathbb Q_h$, with $\mathbb Q_h^2=\mathbb H_h$. The unscaled convention is the case $h=1$. The accepted [binary fifth-order comparison](binary-fifth-order-comparison.md) supplies actual domain-valued reconstructions and

$$
v_h(t)=\sum_{i=0}^4J_i(t)u_i(t),\qquad
\|(\mathbb H_h-ih\partial_t)v_h(t)\|
\le Ch^6(1+t)^{-3/2},
\tag{1}
$$

together with an actual isometric intertwining wave operator $W_h$ whose range is absolutely continuous. Its prepared comparison obeys

$$
\|J_0(0)f_h-W_ha_{\rm out,h}\|\le Ch^5.
\tag{2}
$$

Separate normalization preserves this estimate, as does the matched regular detector in that note.

A different object is needed for a stationary derivative argument: a sharp-energy comparison field $P_h(e)$ and its complete distributional residual

$$
r_h(e)=(\mathbb H_h-e)P_h(e).
\tag{3}
$$

Here $P_h$ denotes a comparison field or a finite source column, not a spectral projection. The present calculation applies if this field and residual have the weighted properties stated below. Equation (1) alone does not supply (3) with differentiated energy bounds: multiplying its absolute time majorant by $t$ is not integrable. The companion [terminal channel completion](binary-terminal-channel-completion.md) improves the terminal reconstruction using $W_h$, preserves the same initial field and $a_{\rm out,h}$, and proves an integrable first time moment for that improved physical defect. Its time-modulation derivative still does not identify the sharp-energy residual (3). The properly supported local nonreal parametrix called $P_5(z)$ in the fifth-order comparison note is also not already a global sharp-energy scattering field.

## BFSS weighted pairing

Let $\rho$ be the physical ambient radius, and define the weighted charge graph by

$$
\mathcal D_{h,q}
=\{u:\rho^qu,\rho^q\mathbb Q_hu\in L^2\},
\qquad
\mathcal Y_{h,q}=(\mathcal D_{h,-q})^*.
\tag{4}
$$

Equivalent definitions using $\rho^qu\in D(\mathbb Q_h)$ follow from the scalar charge commutator. The all-label [SU(3) polynomial decay theorem](su3-all-label-polynomial-decay.md) gives

$$
\rho^q\phi\in L^2\qquad(q<5/2)
\tag{5}
$$

for every actual positive-energy eigenvector, including energies at positive child thresholds. It does not assert Schwartz regularity at those thresholds. For a bounded truncation $w$ of $\rho^q$, the exact physical eigenfunction localization identity is

$$
q_{\mathbb H_h}[w\phi]
=\lambda\|w\phi\|^2+\frac{h^2}{2}\||\nabla w|\phi\|^2.
\tag{6}
$$

Consequently (5), closedness of the charge, and the charge product rule give $\phi\in\mathcal D_{h,q}$. This is the actual BFSS charge graph; an unrestricted kinetic graph estimate is not substituted for it.

Choose, for example, $2<q<5/2$. Suppose on a real energy interval that

$$
P_h,P_h'\in\mathcal D_{h,-q},\qquad
r_h,r_h'\in\mathcal Y_{h,q},
\tag{7}
$$

continuously, with (3) and its derivative holding distributionally. This range is compatible with a flux-normalized radial channel and its first energy derivative: the latter has one additional radial factor, so the ordinary outgoing radial behavior requires only $q>3/2$ at a fixed nonzero channel momentum. No uniform sharp-channel construction is inferred from that observation.

Let $\chi_L=\chi(\rho/L)$ be an invariant compact cutoff. The physical first-order charge satisfies

$$
\|[\mathbb Q_h,\chi_L](X)\|\le Ch/L.
$$

For an eigenvector $\phi$ at $\lambda$, subtracting the two charge-form pairings produces an annular error bounded by

$$
\frac{Ch}{L}\left[
\|\rho^q\phi\|_{\mathcal A_L}
\|\rho^{-q}\mathbb Q_hP_h\|_{\mathcal A_L}
+\|\rho^q\mathbb Q_h\phi\|_{\mathcal A_L}
\|\rho^{-q}P_h\|_{\mathcal A_L}
\right],
\tag{8}
$$

where $\mathcal A_L$ is a fixed enlarged annulus. It tends to zero. The weak eigen-equation can be tested against $\chi_LP_h$, and passage to the limit gives

$$
\boxed{
\langle\phi,r_h(e)\rangle
=(\lambda-e)\langle\phi,P_h(e)\rangle.
}
\tag{9}
$$

Let $\Pi_\lambda$ be the true orthogonal physical eigenprojection. The same identity for an orthonormal basis of its finite-dimensional range is

$$
\boxed{
\Pi_\lambda r_h(e)=(\lambda-e)a_\lambda(e),
\qquad a_\lambda(e)=\Pi_\lambda P_h(e).
}
\tag{10}
$$

The extension of $\Pi_\lambda$ to $P_h\in\mathcal D_{h,-q}$ is defined by these weighted pairings. Differentiation under (7) yields

$$
\boxed{
\Pi_\lambda r_h'(e)
=(\lambda-e)a_\lambda'(e)-a_\lambda(e).
}
\tag{11}
$$

Fixed compact-energy point subspaces have finite weighted norms by the all-label theorem. Their growth in a moving semiclassical energy window is not estimated by that theorem; finiteness alone must not be assigned an $h$ power. Identities (10)–(11), however, do not need a quantitative estimate of those weighted eigenfunction norms.

## Pole subtraction and the limit convention

Locally at an isolated physical eigenvalue write the exact physical resolvent as

$$
G(z)=\frac{\Pi_\lambda}{\lambda-z}+G_{\rm red}(z),
\qquad \Pi_\lambda G_{\rm red}(z)=0.
\tag{12}
$$

In a setting where the stationary correction formula is established, for real $e\ne\lambda$ its point component is

$$
-\frac{\Pi_\lambda r_h(e)}{\lambda-e}=-a_\lambda(e).
\tag{13}
$$

The two individually singular differentiated terms cancel exactly:

$$
-\frac{\Pi_\lambda r_h(e)}{(\lambda-e)^2}
-\frac{\Pi_\lambda r_h'(e)}{\lambda-e}
=-a_\lambda'(e).
\tag{14}
$$

Thus the point-orthogonal real-energy correction, including at $e=\lambda$, is represented by the continuous removable expression

$$
\boxed{
\Psi_h(e)-P_h(e)
=-G_{\rm red}^+(e)r_h(e)-a_\lambda(e).
}
\tag{15}
$$

Here $\Psi_h$ is selected to have zero component in $\operatorname{Ran}\Pi_\lambda$. Formula (15) records that normalization explicitly; existence of the required scattering field and reduced-resolvent derivative remain separate inputs.

Freezing the source at real energy before taking a vertical boundary limit is different. Its point component is

$$
-\Pi_\lambda G(e+i\eta)r_h(e)
=-\frac{\lambda-e}{\lambda-e-i\eta}a_\lambda(e).
\tag{16}
$$

At $e=\lambda$ this is zero for every $\eta>0$, whereas the removable value in (13) is $-a_\lambda(\lambda)$. Differentiating (16) produces

$$
-\frac{i\eta}{(\lambda-e-i\eta)^2}a_\lambda(e)
-\frac{\lambda-e}{\lambda-e-i\eta}a_\lambda'(e),
\tag{17}
$$

whose first term can be of size $\eta^{-1}\|a_\lambda(\lambda)\|$. This boundary layer is not removed by the formal cancellation at real $e\ne\lambda$.

There are two valid ways to preserve the cancellation. One is the explicit reduced-resolvent and point term in (15). The other, when actually available, is a jointly energy-dependent source satisfying $\Pi_\lambda r_h(z)=(\lambda-z)a_\lambda(z)$ at the same complex parameter as the inverse. Then its point correction is exactly $-a_\lambda(z)$. No holomorphic weighted incoming field is assumed here merely to obtain that second option.

For ordinary Hilbert-space residual derivatives there is also a useful coefficient identity requiring no weighted projection constant. At the atom,

$$
a_\lambda(\lambda)=-\Pi_\lambda r_h'(\lambda),\qquad
a_\lambda'(\lambda)=-\frac12\Pi_\lambda r_h''(\lambda),
\tag{18}
$$

provided $r_h$ has the indicated derivatives and $a_\lambda$ is differentiable. Away from the atom,

$$
a_\lambda(e)
=-\int_0^1\Pi_\lambda r_h'(\lambda+t(e-\lambda))\,dt.
\tag{19}
$$

The [stationary residual point-window estimate](stationary-residual-point-window.md) combines these identities over all point energies using orthogonal spectral projections, without an eigenvalue-spacing or multiplicity factor. It also keeps the far-window term. These formulas do not establish the missing residual derivatives.

## Actual complementary source compatibility

The cancellation survives the actual complementary elimination, rather than depending on a scalar replacement. Write the fixed physical retained/complementary block form as

$$
\mathbb H_h-e=
\begin{pmatrix} A-e&b^*\\ b&D-e\end{pmatrix},
\qquad P_h=\binom{p_h}{q_h},\qquad
r_h=\binom{r_P}{r_Q},
\tag{20}
$$

with the actual buffered complementary inverse $R_Q(e)=(D-e)^{-1}$. Under the common weighted form-domain conditions,

$$
\begin{aligned}
r_P&=(A-e)p_h+b^*q_h,\\
r_Q&=bp_h+(D-e)q_h,\\
t_h(e):=r_P-b^*R_Q(e)r_Q
&=\bigl[A-e-b^*R_Q(e)b\bigr]p_h
=F_ep_h.
\end{aligned}
\tag{21}
$$

The complementary component cancels exactly. In particular

$$
t_h'=F_e'p_h+F_ep_h',\qquad
F_e'=-I-b^*R_Q'(e)b.
\tag{22}
$$

The $R_Q'$ contribution is mandatory. These are the same source and derivative factors retained in [growing compact source budget](growing-compact-source-budget.md). Under the energy-independent actual normal-form congruence $B$, set $v_h=B^{-1}p_h$. Then

$$
B^*t_h=F_e^{\rm nf}v_h,
\qquad
(B^*t_h)'=(F_e^{\rm nf})'v_h+F_e^{\rm nf}v_h'.
\tag{23}
$$

Subsequent smooth elimination must retain its exact left source factor and its derivative. None of these changes identifies $\Pi_\lambda$ with a child-energy projector: the physical residue includes the complete reconstruction and physical Gram matrix.

The residual in (3) must be the full weak residual. A continuous piecewise comparison with a conormal jump contributes an interface distribution. That source belongs in (20)–(23) and in the Green pairing (9). A trace jump must first be repaired to obtain the assumed physical form domain. Omitting the interface source changes (10) by its eigenprojection and can restore a pole. The actual time-dependent reconstructions in (1) already lie in the physical operator domain; a proposed sharp-energy construction must separately preserve this property and the interface sources.

## Two unconditional source consequences

First, apply the full physical point projection to (2). Since $\operatorname{Ran}W_h$ is absolutely continuous,

$$
\boxed{
\|P_{\rm pp}(\mathbb H_h)J_0(0)f_h\|\le Ch^5.
}
\tag{24}
$$

The normalized reconstructed state and its matched normalized detector satisfy the same estimate, so their point-spectral probability is $O(h^{10})$. This uses the actual fifth-order comparison and makes no eigenvalue-spacing, eigenfunction-moment, or matching-inverse assumption. It is a prepared-state estimate. Differentiating it with respect to sharp energy is not justified by (2).

Second, let $e$ be a genuine global physical form-domain column and use the coboundary source $s(z)=(\mathbb H_h-z)e$ at the same complex energy as the resolvent. The form inverse identity gives exactly

$$
\boxed{
s(\bar z)^*G(z)s(z)=q_{\mathbb H_h}[e]-z e^*e,
\qquad
\partial_z\bigl[s(\bar z)^*G(z)s(z)\bigr]=-e^*e.
}
\tag{25}
$$

For several columns, $q[e]$ denotes their sesquilinear form matrix. Its vertical height difference is exactly $-i\eta e^*e$. The actual captured columns $J_0(0)f_h$ are in the required domain. The analogous comparison identity holds for $s_K(z)=(K_h-z)a_{\rm out,h}$. Their source-coupled response difference has derivative

$$
-\left[(J_0(0)f_h)^*J_0(0)f_h
-a_{\rm out,h}^*a_{\rm out,h}\right],
\tag{26}
$$

which is $O(h^5)$ for the bounded prepared columns in (2), since $W_h$ is isometric. For separately normalized single columns it is exactly zero. This is a concrete cancellation for the actual physical and comparison source pair, not a bound on arbitrary source responses.

A matching lift with nonzero boundary trace for the decoupled Dirichlet reference is not a global form-domain vector of that reference. Formula (25) cannot be applied to its volume forcing while dropping the interface distribution. Likewise (25) is not the stationary scattering correction for a non-$L^2$ incoming field; the prescribed incoming behavior is precisely why that field is not reproduced by the outgoing inverse.

## Remaining sharp-energy estimate

With the point normalization in (15), a valid source-specific derivative estimate has the structure

$$
\|\partial_e(\Psi_h-P_h)\|
\le \|G_{\rm red}^{+\prime}r_h\|
+\|G_{\rm red}^+r_h'\|+\|a_\lambda'\|.
\tag{27}
$$

Thus weighted residual orders $r_h=O(h^6)$ and $r_h'=O(h^5)$, together with reduced source-resolved inverse orders $G_{\rm red}=O(h^{-1})$ and $G_{\rm red}'=O(h^{-2})$, give the desired $O(h^4)$ continuous contribution. The point derivative can instead be controlled from higher Hilbert residual derivatives using (18)–(19) and the [orthogonal point-window argument](stationary-residual-point-window.md): a window and exterior margin of order $h$, with $\|r_h^{(j)}\|\le Ch^{6-j}$ for $0\le j\le3$, gives point orders $O(h^5)$ and $O(h^4)$. Neither those sharp-energy residual bounds nor a source-specific reduced full matching bound follows merely from (1), the exterior free derivative estimate, or finite multiplicity.

The new result here is the domain-valid physical pole cancellation, its exact compatibility with the actual Schur sources, and the two unconditional prepared-source consequences (24)–(26). It removes a particular pole obstruction once the stationary source exists. The companion [terminal channel completion](binary-terminal-channel-completion.md) now supplies an integrable first time moment for the same preparation and outgoing coefficient by changing only the terminal reconstruction. Its time-modulation derivative does not yet provide the required sharp-energy residual jet or the stationary comparison in (27).
