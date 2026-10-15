# Target height positive spectral alternative

Date: 2026-10-16. Batch: 052. Status: the actual height-independent compact source has a quantitative two-height spectral alternative at the threshold-mesh height. A resolvent combination annihilates a physical pole exactly at the chosen energy. Either that combination still reaches the fixed outgoing section, with a positive diagonal spectral certificate, or the actual constructed witness has spectral mass in a shrinking window around that energy. Both alternatives have positive finite compact-volume certificates. The first alternative does not exclude distinct nearby physical poles, and the second does not determine whether its mass is atomic or continuous.

The unit [ENTRY](../ENTRY.md) was reread in full. The physical input is the actual [target-height compact core response](target-height-compact-core-response.md), including its height-independent source, centered graph estimate, complete-frame construction, signed current, and error. The compact certificate uses the same supported-form and finite-wave argument as [compact source spectral window certificate](compact-source-spectral-window-certificate.md). The discussion of a real boundary density uses the actual [physical source derivative](positive-threshold-full-response-c1.md). No new source filter or replacement profile is introduced.

## Actual source identity

Put

$$
E=h^{-4/3},\qquad T_h=H-E,\qquad
R_j=(T_h-x-ij\eta)^{-1},\qquad j=1,2,
\tag{1}
$$

where $H$ is the original nonnegative physical BFSS Hamiltonian and $x$ ranges over a fixed compact interval. Normalize one of the actual selected source columns and divide its associated witness, current, and error by the same normalization. The accepted construction then gives

$$
\begin{gathered}
(T_h-x)U_h=J_{\delta,h}+g_h+e_h,\qquad
\|g_h\|=1,\qquad \|T_hg_h\|\le C,\\
\|U_h\|\le C_U,\qquad
\|J_{\delta,h}\|\le C_Jh^{-1/6},\qquad
\|e_h\|\le C_eh^{3/8},\\
\operatorname{Im}\langle J_{\delta,h},U_h\rangle\le-b<0.
\end{gathered}
\tag{2}
$$

The same $g_h,U_h,J_{\delta,h},e_h$ are used at both heights. They depend on the real offset $x$, but not on $\eta$. The probe $D_{\delta,h}$ contains the outgoing current up to arbitrary-power errors and has uniformly bounded norm. It is the actual physical phase-space probe, not a configuration annulus. All vectors in (2) are physical domain vectors and have compact configuration support after the stated cutoffs.

The construction supplies (2), with uniform constants, after every actual finite occupation and carrier selection and in both balanced parity blocks. The analysis below applies to either parity without discarding its partner. The whole frame is retained when its background is considered.

## Positive pole-annihilating combination

Define bounded functions of the actual self-adjoint operator by

$$
\mathcal K_\eta=2R_2-R_1
=(T_h-x)R_1R_2,\qquad
\mathcal V_\eta=2\eta^2R_1R_2.
\tag{3}
$$

The first combination vanishes on $\ker(T_h-x)$ exactly, including every multiplicity of a genuine physical pole there. Its imaginary part is positive:

$$
\boxed{
\operatorname{Im}\mathcal K_\eta
=3\eta\mathcal K_\eta^*\mathcal K_\eta\ge0,
\qquad
(T_h-x)\mathcal K_\eta
=I+3i\eta\mathcal K_\eta+\mathcal V_\eta.
}
\tag{4}
$$

Here the imaginary part is the operator imaginary part. For $d\in\mathbb R$, the scalar functions in (4) are

$$
\begin{gathered}
\Phi_\eta(d)
=\frac{3\eta d^2}{(d^2+\eta^2)(d^2+4\eta^2)},\\
\Psi_\eta(d)
=\frac{4\eta^4}{(d^2+\eta^2)(d^2+4\eta^2)}.
\end{gathered}
\tag{5}
$$

Thus $\Phi_\eta\ge0$, $\Phi_\eta(0)=0$, and $\mathcal V_\eta^*\mathcal V_\eta=\Psi_\eta(T_h-x)$, with $0\le\Psi_\eta\le1$ and $\Psi_\eta(0)=1$. The central atom is removed by the first filter and retained with its full mass by the second.

Apply $\mathcal K_\eta$ to (2). Taking the current pairing and using (4) gives

$$
\begin{aligned}
\operatorname{Im}\langle J_{\delta,h},\mathcal K_\eta g_h\rangle
\le{}&-b+\|J_{\delta,h}\|\,\|\mathcal V_\eta U_h\|\\
&+\frac{(3\eta\|U_h\|+\|e_h\|)^2}{12\eta}.
\end{aligned}
\tag{6}
$$

For completeness, the remaining terms before optimization are bounded by
$-3\eta t^2+(3\eta\|U_h\|+\|e_h\|)t$, where $t=\|\mathcal K_\eta J_{\delta,h}\|$. Normality identifies the norms of $\mathcal K_\eta J_{\delta,h}$ and $\mathcal K_\eta^*J_{\delta,h}$. Optimizing this real quadratic proves (6). This step uses the actual source error, not a presumed bound on a boundary resolvent.

At $\eta=h^{2/3}$, the last term in (6) is $O(h^{1/12})+O(h^{3/8})+O(h^{2/3})$. It therefore tends to zero. The same reasoning works at every fixed $\eta=h^\beta$ with $0<\beta<3/4$.

## Quantitative alternative

For the rest of the note fix $\eta=h^{2/3}$. If

$$
\|\mathcal V_\eta U_h\|
\le \frac{b}{4C_J}h^{1/6},
\tag{7}
$$

then (6) is at most $-b/2$ for sufficiently small $h$. The physical current extraction and (2) consequently give

$$
\boxed{
\|D_{\delta,h}\mathcal K_\eta g_h\|\ge c h^{1/6},\qquad
\langle g_h,\Phi_\eta(T_h-x)g_h\rangle
=3\eta\|\mathcal K_\eta g_h\|^2\ge c h.
}
\tag{8}
$$

The arbitrary-power current-extraction errors remain negligible after multiplication by $\|\mathcal K_\eta\|=O(\eta^{-1})$. In (8) the physical pole exactly at $H=E+x$ has been annihilated before the detector is applied.

If (7) fails, the other positive filter obeys

$$
\boxed{
\langle U_h,\Psi_\eta(T_h-x)U_h\rangle
\ge c h^{1/3}.
}
\tag{9}
$$

This implies a genuine shrinking-window assertion. Choose a sufficiently large fixed $A$, depending only on the constants in (2), and put

$$
\Delta_h=A\eta h^{-1/12}=Ah^{7/12}.
\tag{10}
$$

Outside $|d|\le\Delta_h$ one has $\Psi_\eta(d)\le4A^{-4}h^{1/3}$. Subtract this tail from (9) and use $\|U_h\|\le C_U$. Increasing $A$ once gives

$$
\boxed{
\bigl\|\mathbf1_{[E+x-\Delta_h,E+x+\Delta_h]}(H)U_h\bigr\|^2
\ge c h^{1/3}.
}
\tag{11}
$$

Thus at least one of (8) and (9), and hence of (8) and (11), holds for every sufficiently small allowed $h$. Both may hold. The result is source-specific: the sign $b$, the residual $h^{3/8}$, and the current size $h^{-1/6}$ are the evaluated physical data of this particular constructed family.

The units in (10)--(11) are original physical energy. Explicitly,

$$
\begin{array}{c|c|c}
&\text{physical energy}&\text{energy for }P_h=H/E\\ \hline
\text{height}&h^{2/3}=E^{-1/2}&h^2=E^{-3/2}\\
\text{window half-width}&Ah^{7/12}=AE^{-7/16}&Ah^{23/12}=AE^{-23/16}
\end{array}
\tag{12}
$$

The window is wider than the admitted threshold-mesh scale by the factor $Ah^{-1/12}=AE^{1/16}$, while still shrinking in original physical energy. No upper bound on the number of all physical thresholds in that window is inferred from a mesh inclusion.

## Complete frame background

Let $\mathcal J_h$ be the actual full balanced frame, with both parity blocks and all carriers. Put $Q_h=I-\mathcal J_h\mathcal J_h^*$,
$B_h=Q_hT_hQ_h$, $\mathbf F_h=Q_hT_h\mathcal J_h$, and

$$
\mathcal G_j=\mathcal J_h^*R_j\mathcal J_h,
\qquad \|\mathcal G_j\|\le(j\eta)^{-1}.
\tag{13}
$$

At each height the exact full-matrix identity is

$$
(B_h-x-ij\eta)^{-1}\mathbf F_h\mathcal G_j
=\mathcal J_h\mathcal G_j-R_j\mathcal J_h.
\tag{14}
$$

Twice (14) for $j=2$ minus (14) for $j=1$ yields

$$
\begin{aligned}
&2D_{\delta,h}(B_h-x-2i\eta)^{-1}\mathbf F_h\mathcal G_2
-D_{\delta,h}(B_h-x-i\eta)^{-1}\mathbf F_h\mathcal G_1\\
&\qquad=-D_{\delta,h}\mathcal K_\eta\mathcal J_h+O(h^M)
\end{aligned}
\tag{15}
$$

for every fixed $M$, because the entire frame remains microlocally in the shrinking core. If the first branch (8) occurs in either parity, (13)--(15) imply

$$
\boxed{
\max_{j=1,2}
\|D_{\delta,h}(B_h-x-ij\eta)^{-1}\mathbf F_h\|
\ge c\eta h^{1/6}=ch^{5/6}.
}
\tag{16}
$$

All source dressing, indirect feeds, and true point poles in the physical response remain in (14)--(16). The combination in (15) annihilates a central physical pole through the full physical resolvent identity. It is not the undressed expression $2(B_h-x-2i\eta)^{-1}-(B_h-x-i\eta)^{-1}$, and it does not identify physical poles with artificial constrained-background poles.

The alternative applies separately to both parity families supplied by (2), with common constants after taking a finite minimum. It does not select a lone magnetic component as the background space. The corresponding positive matrices $\mathcal J_h^*\Phi_\eta(T_h-x)\mathcal J_h$ retain every frame column.

## Positive compact certificate

All sources and witnesses above, after the unitary physical scaling, are supported in a ball of radius $r_*=CE^{1/4}$. Fix a larger radius $R$. In the already selected exact physical sector, restrict the closed form of $H$ to its domain elements supported in that ball, and let $H_R$ be the associated operator on the closure of that domain. It is nonnegative and has compact resolvent. This uses the support-intersection construction; no assertion that radial multiplication commutes with the nonlocal superspin projection is required.

For any one of the actual compact vectors $a=g_h,U_h$, finite propagation and uniqueness give equality of its full and supported wave evolutions for

$$
|t|<t_R=\sqrt2(R-r_*).
\tag{17}
$$

The source stays in the same exact sector under the full wave group. The supported-form wave has the same physical equation before the wave reaches the boundary. This is the same finite-wave argument used for the earlier positive compact certificate.

For $z=E+x+ij\eta$, the wave representation
$(H-z)^{-1}=i z^{-1/2}\int_0^\infty e^{it\sqrt z}\cos(t\sqrt H)\,dt$
therefore gives

$$
\left|\langle a,(H-z)^{-1}a\rangle
-\langle a,(H_R-z)^{-1}a\rangle\right|
\le\frac{C\|a\|^2}{j\eta}
\exp\!\left[-c\frac{j\eta(R-r_*)}{\sqrt E}\right].
\tag{18}
$$

Only the tail $|t|\ge t_R$ is estimated. The same bound holds for the corresponding finite source matrices. The full physical operator is used before the finite-volume comparison, so the estimate does not omit any open channel or eigenprojection.

The positive filters have the exact scalar-response expressions

$$
\begin{aligned}
\langle a,\Phi_\eta(H-E-x)a\rangle
&=2\operatorname{Im}\langle a,(H-E-x-2i\eta)^{-1}a\rangle
-\operatorname{Im}\langle a,(H-E-x-i\eta)^{-1}a\rangle,\\
\langle a,\Psi_\eta(H-E-x)a\rangle
&=\frac43\eta\operatorname{Im}\langle a,(H-E-x-i\eta)^{-1}a\rangle
-\frac23\eta\operatorname{Im}\langle a,(H-E-x-2i\eta)^{-1}a\rangle.
\end{aligned}
\tag{19}
$$

Although the formulas use differences, both are integrals of the nonnegative weights (5). Thus the corresponding supported sums

$$
\begin{aligned}
\mathsf A_R(a)&=\sum_n\Phi_\eta(\lambda_{n,R}-E-x)
|\langle v_{n,R},a\rangle|^2,\\
\mathsf C_R(a)&=\sum_n\Psi_\eta(\lambda_{n,R}-E-x)
|\langle v_{n,R},a\rangle|^2
\end{aligned}
\tag{20}
$$

are positive. Here $H_Rv_{n,R}=\lambda_{n,R}v_{n,R}$. Equations (18)--(19) bound their full-space errors respectively by

$$
C\eta^{-1}e^{-c\eta(R-r_*)/\sqrt E},
\qquad Ce^{-c\eta(R-r_*)/\sqrt E}.
\tag{21}
$$

Choose

$$
R-r_*=A_R\frac{\sqrt E}{\eta}|\log h|
=A_RE|\log h|.
\tag{22}
$$

A sufficiently large fixed $A_R$ makes the first error $o(h)$ and the second $o(h^{1/3})$.

Both positive sums can be made finite with controlled discarded weight. For the first sum, the actual centered source graph gives $\|(H_R-E-x)g_h\|\le C$: on this compact interior source $H_Rg_h=Hg_h$. With $W_h=h^{-1/8}$,

$$
\sum_{|\lambda_{n,R}-E-x|>W_h}
\Phi_\eta(\lambda_{n,R}-E-x)|\langle v_{n,R},g_h\rangle|^2
\le C\frac\eta{W_h^4}=O(h^{7/6})=o(h).
\tag{23}
$$

For the second sum, retain $|\lambda_{n,R}-E-x|\le\Delta_h$. Its discarded weight is at most $4A^{-4}C_U^2h^{1/3}$. Taking $A$ as in (10) makes this smaller than half the second-branch lower bound. Consequently (8)--(9) give the explicit finite positive certificate

$$
\boxed{
\begin{gathered}
\sum_{|\lambda_{n,R}-E-x|\le h^{-1/8}}
\Phi_\eta(\lambda_{n,R}-E-x)|\langle v_{n,R},g_h\rangle|^2
\ge c h,\\
\text{or}\qquad
\sum_{|\lambda_{n,R}-E-x|\le Ah^{7/12}}
\Psi_\eta(\lambda_{n,R}-E-x)|\langle v_{n,R},U_h\rangle|^2
\ge c h^{1/3}.
\end{gathered}
}
\tag{24}
$$

The constants may be decreased after the certified errors are subtracted. This is an evaluated lower alternative for actual positive spectral sums; individual compact eigenvalues have not been computed. The finite-volume eigenvalues themselves are not being identified with physical point spectrum.

## Pole and density distinction

For the first filter, a true physical atom at $e_j=E+x+d_j$ contributes exactly

$$
\Phi_\eta(d_j)\,\|\mathbf1_{\{e_j\}}(H)g_h\|^2.
\tag{25}
$$

This contribution is zero at $d_j=0$ and positive at every nonzero $d_j$. Thus (8) excludes explanation by the central atom alone. It excludes neither all nearby atoms nor more distant atoms within the finite certified window. The second alternative retains the central atom and all other spectral mass in its window. Both alternatives are compatible with a point-spectrum contribution; neither is a radiation-width theorem.

For a fixed $h$, the actual local pole-subtracted source theorem gives, at a fixed physical energy $e=E+x$,

$$
\operatorname{Im}\langle g_h,(H-e-i\eta)^{-1}g_h\rangle
=\frac{a_h(e)}\eta+\pi\rho_h(e)+O(M_h\eta),
\tag{26}
$$

where $a_h(e)$ is the genuine central atom weight and $\rho_h(e)$ is the continuous source density. If the local physical-side derivative bound is $M_h$, the first combination in (19) cancels $a_h(e)$ exactly and differs from $\pi\rho_h(e)$ by at most $5M_h\eta$. This is a valid fixed-source test because the source is independent of height.

No suitable uniform high-energy bound for $M_h$ is supplied here. In particular the lower bound $ch$ in (8), at $\eta=h^{2/3}$, would require an error $o(h)$ to force a positive density by (26); a bounded but nonvanishing $M_h$ would not suffice. Distinct nearby physical poles also have to remain in the local pole accounting, rather than being silently included in a regular error bound. The signed finite-height current and the original radial bump's nonzero fourth jet do not provide either missing input.

The new result is the actual alternative (8)--(11), its whole-frame form (15)--(16), and its finite positive certificate (24). The original fixed radial bump's boundary pairing and the existence or absence of its true atom remain separate unresolved questions.
