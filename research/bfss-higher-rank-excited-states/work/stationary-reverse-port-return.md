# Stationary reverse port return

Date: 2026-10-16. Batch: 047. Status: an exact full-boundary return construction and a sign distinction for the proposed reverse higher-pair route. The actual exterior return is contractive, but its norm and the norm of its composition with the actual core reflection are exactly one. No nonzero entry of the original incoming coefficient on a global scattering column is established. The deductions await independent review. The unit [ENTRY](../ENTRY.md) was read in full.

## Result

Fix $h>0$, a nonthreshold energy covered by the actual exterior construction, ordinary type $\Lambda=(6,6,6,0)$ and physical conjugation sign $-1$. On one complete sufficiently distant physical interface there are actual core and exterior return operators $R_i,R_e$ and an actual incoming-channel map $T_{\mathrm{in}}$ such that a global homogeneous scattering field satisfies

$$
\boxed{
(I-R_eR_i)a_-=T_{\mathrm{in}}\alpha,
\qquad
A_{\mathrm{in}}\alpha
=\Gamma_{2,h}\mathcal C_-P_i^{\mathrm{imp}}a_-.
}
\tag{1}
$$

Here $\alpha$ is the genuine incoming amplitude at infinity, $P_i^{\mathrm{imp}}$ is an actual homogeneous interior impedance solution, and $\Gamma_{2,h}$ is the original source extractor. Formula (1) keeps the full physical trace, including every higher occupation, Clifford component and returning history. Kernel fields may be added; a distinguished global scattering column uses the same kernel normalization as the existing matching construction.

The exact return identities are

$$
\boxed{
R_i^*R_i=R_iR_i^*=I,
\qquad
I-R_e^*R_e=T_{\mathrm{out}}^*T_{\mathrm{out}},
\qquad
\|R_e\|=\|R_eR_i\|=1.
}
\tag{2}
$$

The open-channel map $T_{\mathrm{out}}$ has finite rank. Hence $R_e$ is exactly norm-preserving on the infinite-dimensional subspace $\ker T_{\mathrm{out}}$. Moving the interface outward or using a small local transfer coefficient does not yield a strict norm contraction for the complete return in (1).

There is also a local sign issue. The known backward $P004$ detector is a positive-normal column propagated by the inverse positive-normal flow. A physical wave incoming from that same binary end has negative normal momentum. Its direct reverse history reaches the opposite-sign $T111$ row at the original incoming cap. The calculated nonzero positive-branch coefficient therefore does not by itself evaluate $A_{\mathrm{in}}$ on that physical incoming port.

## Local normal sign

Let $s$ increase along the established forward contact and higher-pair corridor. In the common propagating window the principal Cauchy columns are

$$
C_{\pm,0}=\binom{v^{-1/2}}{\pm v^{1/2}},
\qquad v\ge v_0>0,
\qquad
J=\frac12\begin{pmatrix}0&I\\I&0\end{pmatrix}.
\tag{3}
$$

They satisfy $C_{+,0}^*JC_{-,0}=0$. The full columns include the actual endpoint, density, connection and fast reconstruction described in [the incoming coefficient construction](incoming-coefficient-schur-normalization.md) and [the full backward detector](stationary-full-backward-detector.md#complete-cauchy-adjoint).

For complete Cauchy propagation $F$ on its local solution class, the backward row used in batch 045 is

$$
d_-=F^{-1}C_{+,\mathrm{out}}v_h,
\qquad F^*JF=J.
\tag{4}
$$

The inverse in (4) changes the direction in which the solution is evaluated. It does not change its physical momentum from the positive root to the negative root. Its nonzero $T111$ source row is the current adjoint of the known forward $T111\to D220\to P004$ observation, with the original source Gram and the established paired correction retained.

A wave incident from the positive binary end instead has $p_s<0$. Along the direct reversed geometric history it crosses the original cap at $s=s_-$ with negative normal sign. The principal original extractor kills that sign by (3). This is a statement about the principal phase and sign, not exact annihilation of a global field by $\Gamma_{2,h}$. The original finite-order extractor, virtual endpoint rows, reflected waves and later global returns remain present. In particular, an algebraic discrepancy between finite-order sign coordinates cannot be identified with the calculated $h^{13/3}$ transfer coefficient.

Prescribing an outgoing binary amplitude is a different exact construction. The genuine global column

$$
\Psi_{\mathrm{out}}v
=\Psi_{\mathrm{sc}}S_{\mathrm{gl}}^*v
\tag{5}
$$

has outgoing amplitude $v$, since the actual global scattering matrix is unitary. Its incoming amplitude $S_{\mathrm{gl}}^*v$ and all its other local Cauchy components remain. The following return relation specifies those components without assigning them zero.

## Exact exterior return

Let $\Sigma$ be a complete compact physical interface enclosing the corridor, in the fixed invariant sector. Let $n_i$ point out of the bounded core and $n_e=-n_i$ out of the exterior. The actual exterior outgoing Poisson solution and incoming port of [the global Cauchy handoff](stationary-global-cauchy-handoff.md#actual-incoming-port) give

$$
u_e=P_e^+f+V_e\alpha,
\qquad
N_eu_e=\Lambda_e^+f+G_e\alpha,
\qquad
\operatorname{Out}(u_e)=R_\partial f+S_e\alpha.
\tag{6}
$$

Here $N_e=h^2\partial_{n_e}/2$ is the complete physical conormal, and $R_\partial$ is normalized by

$$
-\operatorname{Im}\langle f,\Lambda_e^+f\rangle
=\|R_\partial f\|^2.
\tag{7}
$$

For convenience rescale both asymptotic channel amplitudes by $\sqrt{2/h}$ so that their squared norms equal the unit current used below. Denote the resulting outgoing Dirichlet map by $O=\sqrt{2/h}\,R_\partial$ and keep $\alpha,G_e,S_e$ in that same rescaled incoming convention. The physical solution in (6) is unchanged.

In the outward-from-core convention put

$$
W=\frac{2}{ih}N_i u_e
=\frac{2i}{h}(\Lambda_e^+f+G_e\alpha).
\tag{8}
$$

Choose a positive self-adjoint elliptic impedance $Z:H^{1/2}(\Sigma)\to H^{-1/2}(\Sigma)$. Its physical equivariant extension can agree with the positive normal root on the chosen regular microlocal patch. On the complete boundary define

$$
a_\pm=\frac12\left(Z^{1/2}f\pm Z^{-1/2}W\right).
\tag{9}
$$

These are exact current coordinates on the boundary Hilbert space. They are not asserted to be actual propagating roots on every high or elliptic component. Their exact inverse and current identity are

$$
f=Z^{-1/2}(a_++a_-),
\qquad W=Z^{1/2}(a_+-a_-),
\qquad
\operatorname{Re}\langle f,W\rangle
=\|a_+\|^2-\|a_-\|^2.
\tag{10}
$$

Set

$$
D=Z^{-1/2}\frac{2i}{h}\Lambda_e^+Z^{-1/2},
\qquad
K=Z^{-1/2}\frac{2i}{h}G_e.
\tag{11}
$$

Equation (7) makes $D$ accretive:

$$
\operatorname{Re}\langle x,Dx\rangle
=\|OZ^{-1/2}x\|^2\ge0.
\tag{12}
$$

It is a bounded operator after the indicated trace normalization. Therefore $I+D$ is invertible with inverse norm at most one. Substituting (10) into (8) yields the exact Cayley relation

$$
\boxed{
a_-=R_ea_++T_{\mathrm{in}}\alpha,
\qquad
R_e=(I+D)^{-1}(I-D),
\qquad
T_{\mathrm{in}}=-(I+D)^{-1}K.
}
\tag{13}
$$

The full outgoing amplitude is consequently

$$
\begin{aligned}
\beta&=T_{\mathrm{out}}a_++S_{\mathrm{imp}}\alpha,\\
T_{\mathrm{out}}
&=2OZ^{-1/2}(I+D)^{-1},\\
S_{\mathrm{imp}}
&=S_e+OZ^{-1/2}T_{\mathrm{in}}.
\end{aligned}
\tag{14}
$$

The core, not the arbitrary impedance, selects which solutions of (13) occur globally. Changing $Z$ is an invertible full-Cauchy coordinate change; it does not alter the physical field or delete its complement.

## Unit return subspace

The Cayley identity and (12) give

$$
\begin{aligned}
I-R_e^*R_e
&=2(I+D^*)^{-1}(D+D^*)(I+D)^{-1}\\
&=T_{\mathrm{out}}^*T_{\mathrm{out}}.
\end{aligned}
\tag{15}
$$

This is the physical optical identity in the boundary current coordinates. More generally Green's identity for (6) gives

$$
\|a_+\|^2+\|\alpha\|^2
=\|a_-\|^2+\|\beta\|^2.
\tag{16}
$$

All closed and threshold responses remain in the fields and boundary rows, even though only open channels contribute the asymptotic terms.

For this ordinary sector, the admitted child sum has compact resolvent and only finitely many child levels below the fixed energy. Each such level admits only finitely many outer angular and Clifford channels. Thus $T_{\mathrm{out}}$ has finite rank at each fixed $h,E$. The full fixed-sector boundary space is infinite-dimensional because invariant shape variables remain on $\Sigma$. Hence

$$
\dim\ker T_{\mathrm{out}}=\infty,
\qquad
\|R_ex\|=\|x\|\quad(x\in\ker T_{\mathrm{out}}).
\tag{17}
$$

This proves $\|R_e\|=1$. The vectors in (17) give actual homogeneous exterior solutions with no open radiation and nonzero boundary return. They are not asserted to extend through the core. In particular they are not constructed BFSS eigenfields. Their existence prevents a strict contraction estimate for the entire exterior boundary return, including at a more distant interface.

## Actual core return

On the bounded physical core prescribe $a_-$ in (9), using the same $Z$ and outward core normal, and solve the actual homogeneous equation. This is the dissipative impedance problem already identified in [the Robin construction](incoming-coefficient-schur-normalization.md#robin-alternative), at fixed $h,E$. It is elliptic and Fredholm. If its prescribed $a_-$ is zero, the interior Green identity forces $a_+=0$ as well. Both complete Cauchy rows then vanish, so physical Cauchy uniqueness makes the field zero. The adjoint incoming impedance problem has the same uniqueness. Fredholm solvability therefore gives an actual solution map $P_i^{\mathrm{imp}}$ for every $a_-$, without excluding an interior Dirichlet eigenvalue.

Define its returned boundary coordinate by $a_+=R_i a_-$. Interior current conservation and polarization give $R_i^*R_i=I$. Solving the reversed impedance problem gives its inverse and $R_iR_i^*=I$. No uniform bound for the interior solution norm is inferred from this boundary unitarity.

Substituting $a_+=R_i a_-$ into (13) proves (1). Moreover

$$
\boxed{
I-(R_eR_i)^*(R_eR_i)
=R_i^*T_{\mathrm{out}}^*T_{\mathrm{out}}R_i,
\qquad
\|R_eR_i\|=1.
}
\tag{18}
$$

A fixed point of $R_eR_i$ with $\alpha=0$ has zero outgoing amplitude by (18). Interior and exterior values and conormals match by construction, so the established radiation-free bootstrap identifies such a fixed point with an actual global eigenfield. Conversely every such eigenfield supplies a fixed point. Unit norm alone does not prove that a fixed point exists.

Equation (18) rules out a full-space norm-contractive Neumann argument for the global returns. It does not rule out invertibility of $I-R_eR_i$ or the established high-boundary Schur elimination: unit-modulus return phases can stay away from one. This is visible in the actual principal symbols. Choose the high-frequency impedance symbol to be $z=h|\xi|_\Sigma$. The outward exterior Dirichlet-to-Neumann symbol is $h^2|\xi|_\Sigma/2$, so $D_e=i$ and $R_e=-i$ at principal order. For the core, $W_i=-ih\partial_{n_i}$ has symbol $-ih|\xi|_\Sigma$, and the map from $a_-$ to $a_+$ is $R_i=(1-i)/(1+i)=-i$. Consequently

$$
\sigma_{\mathrm{high}}(R_eR_i)=-1,
\qquad
\sigma_{\mathrm{high}}(I-R_eR_i)=2.
\tag{18a}
$$

This agrees with high-boundary ellipticity; reversing the core map would give the wrong conclusion. A controlled solve may still use the finite matching reduction, a restricted subspace, or a sharper estimate on the actual source range. None follows from the local $h^{13/3}$ coefficient.

## Outgoing normalization and remaining coefficient

For the genuine outgoing-normalized column (5), the prescribed port gives $\beta=v$ and $\alpha=S_{\mathrm{gl}}^*v$. Equation (14) fixes only

$$
T_{\mathrm{out}}a_+
=v-S_{\mathrm{imp}}S_{\mathrm{gl}}^*v.
\tag{19}
$$

It does not prescribe $a_+$ as a pure local $P004$ Cauchy column. The complete boundary component in $\ker T_{\mathrm{out}}$ is determined by the core relation in (1), not by the outgoing amplitude. It may carry higher occupations and closed or returning response. Unitarity of $S_{\mathrm{gl}}$ bounds the asymptotic amplitudes, but does not bound that unobserved component or its image under $\Gamma_{2,h}\mathcal C_-P_i^{\mathrm{imp}}$.

Thus the direct physical incoming reverse history has the sign issue in (3)–(4), while the outgoing-normalized global alternative has the actual full-return constraint (19). Neither statement proves cancellation of the desired coefficient. The remaining concrete quantity is the original extractor applied to the actual solution of (1), with its complete core and exterior return retained. No nonzero entry of that map has been evaluated here.
