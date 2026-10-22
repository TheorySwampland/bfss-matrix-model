# Binary feedback spectral criterion

Date: 2026-10-22. Batch: 074. Status: the actual physical observation space of the forced feedback model is reducing and contains every physical point eigenspace. The model difference quotient has an exact full-source inverse-square spectral norm. The unchanged completed source has a better, source-conditioned nonreal estimate, but its real-axis model difference quotient requires a spectral condition not implied by the known source norm or position moment. Positive point atoms are retained. The deduction awaits independent review.

The unit [ENTRY](../ENTRY.md) was reread in full. The model realization is the new [forced feedback model](binary-forced-feedback-model.md); its input is the actual [passive feedback source](binary-passive-feedback-source.md). The source estimate uses the existing [original error accuracy](binary-original-error-accuracy.md), without rebuilding or rerunning its finite construction. No source, history, threshold or physical matching coordinate is replaced.

## Physical observation space

Write \(H=H_{\rm phys}\ge0\) for the complete self-adjoint physical Hamiltonian and
\(B_-=a_-\) for the original incoming-core impedance trace on its operator domain. This trace is bounded from the actual local operator graph to the port space. Keep the complete Schur loop \(\mathcal R\), its mismatch \(\mathcal M=I-\mathcal R\), and the Cayley function \(\mathcal F\). The forced model proves, for every fixed physical \(q\),

$$
f_q(z)=\mathcal M(z)^{-1}d_q(z)
=B_-(H-z)^{-1}q
=-\frac{i}{h}\mathcal U(\bar z)^*q,
\qquad z\in\mathbb C_+.
\tag{1}
$$

Here the fixed-jump lift \(\mathcal U\) includes the complete core and exterior. The identity uses the full glued forced solution, including its direct particular field. In the analytic model space with kernel
\(K_{\mathcal F}(z,w)=(\mathcal F(z)-\mathcal F(w)^*)/(z-\bar w)\),

$$
\|f_q\|_{\mathcal H(\mathcal F)}
=\frac{\|P_{\rm obs}q\|}{\sqrt{2h}},
\qquad
\mathscr H_{\rm obs}
=\overline{\operatorname{span}}
\{\mathcal U(\bar z)a:z\in\mathbb C_+,\ a\in\mathcal B\}.
\tag{2}
$$

The orthogonal complement of this physical feature space is

$$
\mathscr N
=\{q:B_-(H-z)^{-1}q=0\text{ for every }z\in\mathbb C_+\}.
\tag{3}
$$

It is reducing for \(H\). Indeed \(B_-(H-z)^{-1}q\) is analytic in the operator-graph topology on \(\mathbb C\setminus[0,\infty)\). This domain is connected: the upper and lower half-planes communicate through the negative real axis, which is in the resolvent set because the physical Hamiltonian is nonnegative. Thus a vector in (3) has zero observation throughout that domain. The physical resolvent identity then gives

$$
B_-(H-z)^{-1}(H-w)^{-1}q
=\frac{f_q(z)-f_q(w)}{z-w}=0.
\tag{4}
$$

This holds for both \(w\) and \(\bar w\). Hence \(\mathscr N\) is invariant under a resolvent and its adjoint, so \(\mathscr N\) and \(\mathscr H_{\rm obs}\) reduce \(H\). This step uses the actual semibounded spectrum; one-sided analytic vanishing for a generic two-sided spectrum would not suffice.

## Every physical point eigenspace is visible

Let \(P_E=P_H(\{E\})\). Since the observation space is reducing, any point component of \(\mathscr N\) would contain a physical eigenvector \(\psi\) satisfying

$$
f_\psi(z)=\frac{B_-\psi}{E-z}=0.
\tag{5}
$$

For the real homogeneous equation in the core, its complete Green current gives
\(\|a_+\psi\|=\|a_-\psi\|\). Thus \(B_-\psi=0\) implies \(a_+\psi=0\) as well. Both physical Dirichlet and conormal traces vanish. The actual elliptic Cauchy uniqueness used in [finite core radiation](finite-core-radiation-matrix.md) then gives \(\psi=0\). Therefore

$$
\boxed{\operatorname{Ran}P_E\subset\mathscr H_{\rm obs}
\quad\text{for every physical eigenvalue }E.}
\tag{6}
$$

This is visibility by the complete physical port model. It is not visibility by a single original source vector, nor a claim that the observation space equals the entire absolutely continuous space.

For a finite-multiplicity positive eigenvalue, let \(B_E=B_-|_{\operatorname{Ran}P_E}\). It is injective by the same argument. If \(\Sigma\) denotes the Herglotz measure of \(\mathcal F\), the physical normalization in the forced model gives

$$
\boxed{
\Sigma(\{E\})=2h\,B_EB_E^*,\qquad
\operatorname{rank}\Sigma(\{E\})=\operatorname{rank}P_E.
}
\tag{7}
$$

To check the coefficient, fix \(z_0\in\mathbb C_+\) and \(U_0=\mathcal U(z_0)\). The fixed-jump formula gives
\[
B_EP_E=-\frac{i}{h}(E-\bar z_0)U_0^*P_E,
\]
while the actual Herglotz atom is
\((2/h)|E-z_0|^2U_0^*P_EU_0\).
These are exactly (7).

The source-conditioned residue is equally explicit:

$$
\operatorname{Res}_{z=E}f_q(z)=-B_EP_Eq,
\qquad
\left\langle
B_EP_Eq,\ \Sigma(\{E\})^\dagger B_EP_Eq
\right\rangle
=\frac{\|P_Eq\|^2}{2h}.
\tag{8}
$$

The inverse in (8) is the Moore–Penrose inverse on the finite range of the positive atom. It is a normalization identity, not an estimate requiring a lower singular-value bound for \(B_E\). A source orthogonal to this eigenspace has zero residue even though the positive matrix atom has full eigenspace rank.

## Exact correlated difference quotient

For \(w\in\mathbb C\setminus[0,\infty)\), define the model difference quotient on \(z\in\mathbb C_+\) by

$$
(\mathcal Q_w f_q)(z)
=\frac{f_q(z)-f_q(w)}{z-w}.
\tag{9}
$$

At \(z=w\) it has its removable analytic value. Equation (4), now for an arbitrary source, proves

$$
\boxed{\mathcal Q_w f_q=f_{(H-w)^{-1}q}.}
\tag{10}
$$

This is a source-conditioned estimate across the complete feedback. The source coefficient of the quotient is the full physical resolvent of the same \(q\), not an independently chosen boundary drive.

Because \(P_{\rm obs}\) reduces \(H\), equations (2) and (10) give the exact norm

$$
\boxed{
\|\mathcal Q_w f_q\|_{\mathcal H(\mathcal F)}^2
=\frac1{2h}
\int_{\mathbb R}\frac{d\mu_q^{\rm obs}(\lambda)}{|\lambda-w|^2},
\qquad
d\mu_q^{\rm obs}(\lambda)
=\langle P_{\rm obs}q,P_H(d\lambda)P_{\rm obs}q\rangle.
}
\tag{11}
$$

The last notation means the scalar spectral measure of \(P_{\rm obs}q\). In particular, if \(w=E+i\eta\),

$$
\|\mathcal Q_{E+i\eta}f_q\|_{\mathcal H(\mathcal F)}^2
=\frac{\operatorname{Im}
\langle P_{\rm obs}q,(H-E-i\eta)^{-1}P_{\rm obs}q\rangle}
{2h\eta}.
\tag{12}
$$

Inner products in (12) use the convention conjugate-linear in the first entry, so the displayed resolvent has nonnegative imaginary quadratic form. Formula (11) is independent of that convention.

This identifies the relevant extra quantity exactly. It is an inverse-square spectral moment of the full source in the physical observation space. It is not the already known integrated open-radiation norm.

## Real-axis criterion

For a real \(E\), monotone convergence in (11) proves

$$
\boxed{
\sup_{0<\eta<1}
\|\mathcal Q_{E+i\eta}f_q\|_{\mathcal H(\mathcal F)}<\infty
\quad\Longleftrightarrow\quad
\int_{\mathbb R}\frac{d\mu_q^{\rm obs}(\lambda)}
{|\lambda-E|^2}<\infty.
}
\tag{13}
$$

Under this condition, \((H-E-i\eta)^{-1}P_{\rm obs}q\) converges strongly to the inverse on that vector. Its model image converges as well. Evaluating at one fixed nonreal \(z\) in (9) then gives a boundary value \(f_q(E)\), and the limit model vector is the actual quotient
\((f_q(z)-f_q(E))/(z-E)\).

Every point atom contributes

$$
\frac{\|P_{\lambda_0}q\|^2}
{2h((\lambda_0-E)^2+\eta^2)}
\tag{14}
$$

to the squared norm in (11). By (6), none of these atom terms is hidden in the unobserved subspace. At \(\lambda_0=E\), boundedness in (13) requires \(P_Eq=0\).

The continuous source measure matters independently. If \(\mu_q^{\rm obs}\) has a positive continuous density at \(E\), the integral in (13) diverges even without a point atom. Thus a bounded model difference quotient is a stronger requirement than existence of a finite radiating boundary coefficient. Model-space membership alone does not justify imposing it as a harmless real-axis estimate.

There is also an operator-level reason. At a regular real energy, the complete radiating transfer \(\mathcal L\) satisfies
\(\operatorname{Im}\mathcal F(E)=\mathcal L(E)^*\mathcal L(E)\). Hence

$$
K_{\mathcal F}(E+i\eta,E+i\eta)
=\frac{\operatorname{Im}\mathcal F(E+i\eta)}{\eta}.
\tag{15}
$$

If \(\mathcal L(E)\) is nonzero, the norm of the evaluation functional in the model grows at least as \(c_E\eta^{-1/2}\) along the corresponding port direction. The physical model therefore has no bounded real-point evaluation controlled by its norm alone at such an open-radiation energy. This is a conclusion from the actual optical density, not a counterexample made from an unrelated Schur function.

## Additional bound for the unchanged source

The original completed source has a concrete improvement over the norm-only estimate in (11). Choose a fixed smooth \(\vartheta\), equal to one on an inner observation interval, with support inside the physical-filter bridge plateau. The actual source decomposition is

$$
\vartheta(H)e_{0,h}
=W_h b_h+\vartheta(H)R_{8,h},
\qquad
\|b_h\|_2+\|h\partial_\lambda b_h\|_2\le Ch^5,
\qquad
\|R_{8,h}\|\le Ch^8.
\tag{16}
$$

Here fixed cutoffs have been absorbed into \(b_h\); the whole original coefficient and all its histories are retained. The complementary source
\((1-\vartheta(H))e_{0,h}\)
has norm \(Ch^5\) and is at a fixed spectral distance \(d>0\) from the inner observation interval.

The actual retained graph gives \(\|b_h\|_\infty\le Ch^{9/2}\). Exact wave-operator intertwining consequently yields

$$
\begin{aligned}
\|(H-E-i\eta)^{-1}W_hb_h\|^2
&=\int\frac{\|b_h(\lambda)\|^2}
{(\lambda-E)^2+\eta^2}\,d\lambda\\
&\le C h^9\eta^{-1}.
\end{aligned}
\tag{17}
$$

The entire physical remainder is bounded by \(Ch^8\eta^{-1}\), and the far source by \(Ch^5d^{-1}\). Combining these estimates with the exact physical model norm gives

$$
\boxed{
\|\mathcal Q_{E+i\eta}f_{e_{0,h}}\|_{\mathcal H(\mathcal F)}
\le C\left(
h^4\eta^{-1/2}
+h^{15/2}\eta^{-1}
+h^{9/2}d^{-1}
\right).
}
\tag{18}
$$

Unlike the norm-only bound \(Ch^{9/2}\eta^{-1}\), the actual retained contribution in (18) has only a half-power height loss. The physical remainder remains a full resolvent term. The two height-dependent terms become comparable at \(\eta\asymp h^7\); no estimate below that height is inferred by deleting the remainder.

The source decomposition also improves the explicit atomic budget on the fixed inner window. The wave-operator range is absolutely continuous, so

$$
P_Ee_{0,h}=P_ER_{8,h},
\qquad
\|P_Ee_{0,h}\|\le Ch^8,
\qquad
\|P_Ed_{0,h}\|\le Ch^8
\tag{19}
$$

there, with the original fixed normalization and filters equal to one. More strongly, the total point mass of \(e_{0,h}\) in that window is at most \(Ch^{16}\), by projection of the same remainder. Equation (8) therefore bounds its total atomic model norm squared by \(Ch^{15}\). It does not prove that any of these overlaps vanishes.

The last bound concerns the original comparison preparation \(d_{0,h}\) and its completed error. It does not remove a point component of the unchanged contact source \(s_h\): its finite-time complementary field remains part of the actual source and has not been identified with this remainder.

## Scope

The model identification now gives an exact source-conditioned criterion beyond a new name for the optical \(L^2\) bound: closed-feedback model difference quotients are precisely full physical resolvent vectors, with norm (11), and their real-axis boundedness is equivalent to (13). All physical point eigenspaces appear in the complete model, with the exact positive atom and source residue (7)–(8). The original coherent source has the additional nonreal estimate (18) and the small but nonzero-eligible atomic budget (19).

The corresponding open-cascade source drive has a different resolvent and a different absorbed-residence time moment. Neither that moment nor the full inverse-square spectral condition is supplied merely by model-space membership. No prescribed-center bound, exhaustive observation by the original source family, or positive BFSS eigenvalue follows.
