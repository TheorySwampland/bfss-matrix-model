# SU(3) fixed-tail superspin exclusion

Date: 2026-10-12. Status: new actual signed superspin-sector deduction, pending independent review. The unit [ENTRY.md](../ENTRY.md) was reread in full for this continuation. This note combines the signed superspin threshold calculation, a selected ordinary constituent, exact Clifford averaging, and the actual exterior charge Schur estimate. It proves absence of eigenvectors through the superspin sector's own threshold. It does not assert that spatial cutoffs preserve exact superspin.

## Result

Fix a dominant tail $(m,r)$ on either Spin(9) weight lattice, with $m>6$ and $0\le r\le m$. Write

$$
\kappa=(n,b,m,r),\qquad n\ge b,\qquad \chi\in\{+1,-1\},
\qquad \tau=\tau^W_{\kappa,\chi},
\qquad R=b^{2/3}.
\tag{1}
$$

Here $\tau$ is the own exact essential threshold of the actual positive-energy physical superspin restriction $H^{W,+}_{3,\kappa,\chi}$. There is $b_0=b_0(m,r)$ such that, for every $n\ge b\ge b_0$ and both canonical conjugation signs,

$$
\boxed{
\inf\sigma(H^{W,+}_{3,\kappa,\chi})=\tau,
\qquad
\sigma(H^{W,+}_{3,\kappa,\chi})\cap(-\infty,\tau)=\varnothing,
\qquad
\ker(H^{W,+}_{3,\kappa,\chi}-\tau)=\{0\}.
}
\tag{2}
$$

The established exact superspin essential spectrum is $[\tau,\infty)$. No conclusion about embedded eigenvalues above $\tau$ is made. Uniformity in $n$ includes arbitrarily large $n/b$.

The argument uses the [integral ordinary theorem](su3-fixed-tail-global-exclusion.md), its [half-integral extension](su3-half-integral-fixed-tail.md), the [own signed superspin threshold](su3-fixed-tail-superspin-threshold.md), the [selected core transfer](superspin-selected-core-transfer.md), the [actual outer Schur estimate](su3-fixed-tail-outer-schur.md), and the [pair-collision collar](pair-collision-collar.md). The exact-label exterior restoration is a fixed-tail version of [superspin threshold gluing](superspin-threshold-gluing.md). In the present scaling the relative gap between different thresholds need only be bounded; it need not tend to zero.

## Threshold and selected constituent

The signed threshold coefficient is

$$
p_0=\left\lceil\frac{m+r-2}{2}\right\rceil,
\qquad
p_{\kappa,\chi}=
\begin{cases}
p_0+1,&\kappa\text{ integral},\ r=0,\ m\text{ even},\ \chi=-(-1)^{n+b},\\
p_0,&\text{otherwise}.
\end{cases}
\tag{3}
$$

The actual threshold theorem gives, uniformly in $n\ge b$,

$$
\tau=3p_{\kappa,\chi}^{2/3}R+o(R).
\tag{4}
$$

In the exceptional integral case there are two possible coefficients as the sign and parity vary; every subsequent constant is uniform over this finite choice.

For $b\ge m+4$, choose

$$
\lambda_*=(n,b,m+2,r)\subset44\otimes V_\kappa.
\tag{5}
$$

Its multiplicity in the active Clifford product $F\otimes V_\kappa$, $F=44\oplus84\oplus128$, is one. The ordinary coefficient for the tail $(m+2,r)$ is exactly (3): its deficit is $(m+2)+r-4=m+r-2$, and its exceptional sign has the same parity. The integral ordinary theorem and the half-integral extension therefore imply

$$
\tau_*:=\tau^J_{\lambda_*,\chi}
=3p_{\kappa,\chi}^{2/3}R+o(R),
\qquad \tau-\tau_*=o(R).
\tag{6}
$$

This is a leading comparison between two actual thresholds. They are not identified exactly.

Let $\mathcal B_\kappa$ be all ordinary constituents of $F\otimes V_\kappa$. Their rows differ by at most two from those of $\kappa$, so all have third row strictly greater than four. Define

$$
\underline\tau=\min_{\lambda\in\mathcal B_\kappa}\tau^J_{\lambda,\chi},
\qquad B=\max_{\lambda\in\mathcal B_\kappa}\tau^J_{\lambda,\chi},
\qquad \Delta=\tau-\underline\tau.
\tag{7}
$$

The exact ordinary/superspin threshold relation gives $\underline\tau\le B\le\tau$. The fixed-tail ordinary results apply to every constituent, including constituents on the opposite weight lattice. There are only finitely many shifted tails, and their second rows are $b+O(1)$. Hence

$$
cR\le\underline\tau\le B\le\tau\le CR,
\qquad 0\le\Delta\le CR.
\tag{8}
$$

Complete Clifford-multiplet transfer gives $H^{W,+}_{3,\kappa,\chi}\ge B$. It also excludes eigenvalues at or below $B$, since every nonzero superspin eigenmultiplet has a nonzero component in each admitted ordinary constituent and those constituents have no eigenvalue at or below their own thresholds. Equivalently, the positive spectral projection below an ordinary constituent's lower bound would, after tensoring with $F$, contradict that ordinary bound. The selected constituent alone already gives a lower bound $\tau_*\asymp R$.

It remains to rule out an eigenvector

$$
H\psi=E\psi,\qquad B<E\le\tau.
\tag{9}
$$

Thus $E\asymp R$ and $\delta_E:=\Delta/E=O(1)$. If the interval in (9) is empty, the result is already proved.

## Exact core contribution

On the energy-$E$ eigenspace use normalized charges $c_\alpha=Q_\alpha/\sqrt E$, with $Q_\alpha^2=H$, and set $\zeta_I=c_I\psi$ for the $2^{16}$ Clifford words. Write $\mathbb E_I=2^{-16}\sum_I$. Every $\zeta_I$ has the same energy, superspin and sign, and ordinary support $\mathcal B_\kappa$. The words are unitary, so $\mathbb E_I\|\zeta_I\|^2=\|\psi\|^2$.

For the ordinary projection $\Gamma=P^J_{\lambda_*}$, the [selected core transfer](superspin-selected-core-transfer.md) proves exactly

$$
2^{-16}\sum_Ic_I^*\Gamma c_I
=a_\kappa I,
\qquad
a_\kappa=\frac{\dim V_{\lambda_*}}{256\dim V_\kappa}
\ge\frac1{1024}.
\tag{10}
$$

Fix any sufficiently large exterior joining constant $A$. For the selected ordinary type, its global weighted theorem gives, on $\rho=|X|\le2AR$,

$$
q_H[v]\ge(\tau_*+d_AR)\|v\|^2.
\tag{11}
$$

By (6), this exceeds $E$ by $g=d_AR/2$ for sufficiently large $b$. For any real invariant scalar cutoff $\eta$ supported in this core, put

$$
D_\eta=\mathbb E_I\bigl(q_H[\eta\zeta_I]-E\|\eta\zeta_I\|^2\bigr),
\qquad M_\eta=\mathbb E_I\|\eta\zeta_I\|^2.
$$

Exact Clifford averaging of the cutoff and (10) transfer (11) to the complete eigencharge orbit. The cutoff commutator budget is

$$
\mathcal I_\eta=\sum_{\alpha=1}^{16}\mathbb E_I
\|[Q_\alpha,\eta]\zeta_I\|^2=16D_\eta.
$$

The equality is the scalar eigenfunction localization identity for each charge. The transfer estimate consequently closes on itself and yields

$$
\boxed{
D_\eta\ge\frac{a_0g}{2+64g/E}M_\eta
\ge c_AR M_\eta,\qquad a_0=1/1024.
}
\tag{12}
$$

This avoids a finite-band realization of the exact superspin projection. In particular it does not assume that a Cartan oscillator projection commutes with normalized charges. The unselected ordinary components cause no negative core term: each is itself an energy-$E$ eigenvector, and its localized energy defect is the nonnegative scalar cutoff cost.

## Retained exterior form

Use the intrinsic $2+1$ tubes with compatible slow-center annuli $|y|\asymp L$, full internal range $|B_{\mathrm{int}}|<\varepsilon|y|$, and fixed small shape parameter $\varepsilon$. The exterior has $L\ge AR$. All localizations are invariant under ordinary rotations and canonical conjugation. Their cost is $CL^{-2}$ with bounded overlap.

Let $J_L$ be the actual compactly cut covariant fast embedding, including the exact half-density, and let $q_s=q_2+T_y$ be its full physical slow form. A slow coefficient $f$ obtained by extraction retains ordinary support $\mathcal B_\kappa$. Extend it by zero to the complete slow configuration domain before angular decompositions.

There is an angular surplus that retains almost all of $q_2$. In the decomposition into internal type $\mu$ and outer harmonic degree $\ell$, the exact harmonic rule gives

$$
\mu_1\ge b-4,\qquad
\mu_2\ge b-\ell-4.
\tag{13}
$$

For $\ell\le b/2$, the ratio-independent coarse SU(2) bound therefore gives $q_2\ge\underline\tau+G_b$, where $G_b=g_0b^{4/3}=g_0R^2$. This holds for all remaining internal rows and all internal energies. For $\ell>b/2$, the outer kinetic form on the annulus gives $T_y\ge c_0b^2/L^2$. Choose a fixed small $\beta>0$ and put

$$
\mathfrak b_L=\beta\frac{b^2}{L^2},\qquad
\theta_L=\frac{\mathfrak b_L}{G_b}.
$$

Since $q_2\ge\underline\tau$ on the original slow ordinary support, the two commuting decompositions give the actual coefficient inequality

$$
q_s[f]\ge(1-\theta_L)q_2[f]
+(\theta_L\underline\tau+\mathfrak b_L)\|f\|^2.
\tag{14}
$$

Its proof is the retained-form version of the [pair-collision collar](pair-collision-collar.md#retained-angular-surplus), with a further fixed two-row shift for $\mathcal B_\kappa$. It does not project to a bounded internal energy interval.

Let $\Pi$ be the exact channel superspin/sign projector for $(\kappa,\chi)$. The channel internal Hamiltonian $H_2$ strongly commutes with every channel charge and with ordinary rotations, hence with $\Pi$. The exact channel recoupling is fiberwise in internal energy and outer momentum. Its allowed internal support gives $H_2\ge\tau$ on $\Pi$, while $H_2\ge\underline\tau$ on the original ordinary support. Since $\Pi$ preserves that support,

$$
q_2[f]\ge\tau\|f\|^2-\Delta\|(1-\Pi)f\|^2.
\tag{15}
$$

Apply (15) to the retained internal form in (14). The error from reducing its coefficient is small because

$$
\frac{\theta_L\Delta}{\mathfrak b_L}
=\frac{\Delta}{G_b}=O(R^{-1}).
$$

Consequently, for all sufficiently large $b$ and every $L\ge AR$,

$$
q_s[f]\ge
\left(\tau+\frac{\mathfrak b_L}{2}\right)\|f\|^2
-\Delta\|(1-\Pi)f\|^2.
\tag{16}
$$

The angular estimate is applied to $f$ before projection, and the internal threshold is applied after an orthogonal exact-label split. No spatial support assertion about $\Pi f$ is used.

## Exact-label restoration

For an invariant local cutoff $\eta_L$, define

$$
u_{L,I}=\eta_L\zeta_I=J_Lf_{L,I}+g_{L,I},\qquad
J_L^*g_{L,I}=0,\qquad
f_{L,I}=J_L^*\eta_L\zeta_I.
\tag{17}
$$

Write $S_\alpha$ for the exact slow channel charge and

$$
F_{\alpha,L}=S_\alpha J_L^*\eta_L-J_L^*\eta_LQ_\alpha.
$$

The [uniform Clifford transfer](uniform-clifford-transfer.md) gives the dimension-independent estimate

$$
\mathbb E_I\|(1-\Pi)f_{L,I}\|^2
\le\frac1E\sum_\alpha\mathbb E_I
\|F_{\alpha,L}\zeta_I\|^2.
\tag{18}
$$

Set $t_L=\mathbb E_Iq_s[f_{L,I}]$, $n_L=\mathbb E_I\|f_{L,I}\|^2$. Combining (16), (18), and $E\le\tau$ yields

$$
t_L-En_L\ge\frac{\mathfrak b_L}{2}n_L
-\delta_E\sum_\alpha\mathbb E_I\|F_{\alpha,L}\zeta_I\|^2,
\qquad \delta_E=\Delta/E=O(1).
\tag{19}
$$

The conditional Clifford average behind (18) intertwines the exact superspin, although it can be nonlocal. It is used only to estimate the label leakage in the unprojected extraction.

## Complementary energy

Sum the actual [outer Schur estimate](su3-fixed-tail-outer-schur.md) over the finite ordinary reducing support. Once $A$ is sufficiently large, (8) implies on every $L\ge AR$

$$
L_0\ge\underline\tau+c_0L,\qquad L_0-E\ge cL,
\qquad h_L=1+\frac E{cL}=O(1).
\tag{20}
$$

Here $L_0$ is the actual complementary form compression. The proof retains all internal colors and all cross-block occupations. The estimate $q_2^{\rm ung}\ge0$ and the physical vacuum threshold absorb the entire occupied-channel loss once $L\gg\max_{\lambda\in\mathcal B_\kappa}\tau^J_{\lambda,\chi}$. Taking $A$ still larger also absorbs the bounded ratio $\Delta/R$ in (20).

Choose one physical charge for the restricted-input Schur square completion; its output is unrestricted. If $g_*(f)$ is the complementary minimizing vector, define

$$
M_L=\mathbb E_I\|(L_0-E)^{1/2}(g_{L,I}-g_*(f_{L,I}))\|^2,
\qquad
D_L=\mathbb E_I(q_H[u_{L,I}]-E\|u_{L,I}\|^2).
$$

The exact square completion and retained charge estimates give

$$
D_L\ge(1-a_L)t_L-En_L-c_L^0n_L+M_L,
\quad a_L=C_0h_LL^{-3},\quad c_L^0=C_0h_LL^{-2}.
\tag{21}
$$

They also give the minimizer bounds

$$
\mathbb E_I\|g_*(f_{L,I})\|^2
\le Ch_L(L^{-4}t_L+L^{-3}n_L),
$$

$$
\mathbb E_I\ell_0[g_*(f_{L,I})]
\le Ch_L^2(L^{-3}t_L+L^{-2}n_L).
\tag{22}
$$

The second follows from the exact resolvent formula for the minimizer and $\ell_0[(L_0-E)^{-1/2}v]\le h_L\|v\|^2$. It requires no upper cutoff on slow energy.

The actual retained charge difference and raw complementary extraction bound imply, uniformly in all sixteen charges,

$$
\begin{aligned}
\|F_{\alpha,L}\zeta_I\|^2\le C\bigl[&
L^{-6}q_s[f_{L,I}]+L^{-5}\|f_{L,I}\|^2
+L^{-3}\ell_0[g_{L,I}]+L^{-2}\|g_{L,I}\|^2\\
&+\|j_{\alpha,L,I}\|^2\bigr],
\qquad j_{\alpha,L,I}=J_L^*[Q_\alpha,\eta_L]\zeta_I.
\end{aligned}
\tag{23}
$$

These are the same actual estimates as in [superspin threshold gluing](superspin-threshold-gluing.md#actual-complement-and-charge-defect). Their constants here are uniform by the raw internal tube bound $T_B+V_B\le q_2+C\varepsilon L$, as proved in the outer Schur note. No high-internal-angular coercivity constant is needed.

Decompose $g=g_*+(g-g_*)$ and use (20), (22). With $J_L^{\rm loc}=\sum_\alpha\mathbb E_I\|j_{\alpha,L,I}\|^2$, this gives

$$
\delta_E\sum_\alpha\mathbb E_I\|F_{\alpha,L}\zeta_I\|^2
\le\beta_Lt_L+c_L^1n_L+d_LM_L+C\delta_EJ_L^{\rm loc},
\tag{24}
$$

where

$$
\beta_L=C\delta_Eh_L^2L^{-6},\qquad
c_L^1=C\delta_Eh_L^2L^{-5},\qquad
d_L=C\delta_Eh_LL^{-3}.
\tag{25}
$$

All estimates concern the actual annular form domains. They are applied before any exact superspin projection of a localized physical vector.

## Exterior absorption

At $L\ge AR$, $E=O(R)$, $\delta_E=O(1)$, and $h_L=O(1)$. The coefficients in (21), (25) satisfy, uniformly over the whole exterior,

$$
a_L+\beta_L+d_L=o(1),\qquad
\frac{(a_L+\beta_L)E+c_L^0+c_L^1}{\mathfrak b_L}=o(1).
\tag{26}
$$

For example,

$$
\frac{a_LE}{\mathfrak b_L}\le C\frac E{b^2L}=O(b^{-2}),
\qquad
\frac{c_L^0}{\mathfrak b_L}\le Cb^{-2},
$$

while the terms from $\beta_L,c_L^1$ contain three additional inverse powers of $L$. Thus bounded $\delta_E$ suffices; no small relative threshold gap is assumed.

Combine (19), (24) with (21), retaining a positive fraction of $t_L$. Specifically set $\epsilon_L=a_L+\beta_L$ and $\vartheta_L=1-2\epsilon_L$. Write $t_L-En_L$ with coefficient $\vartheta_L$ in (21) and keep the remaining coefficient of $t_L$. Its value after substitution is

$$
1-a_L-\vartheta_L-\vartheta_L\beta_L
=\epsilon_L+2\epsilon_L\beta_L\ge\epsilon_L.
$$

Using (26) in the scalar and complementary coefficients yields

$$
\widetilde D_L:=D_L+C\delta_EJ_L^{\rm loc}
\ge\epsilon_Lt_L+c_1\mathfrak b_Ln_L+c_1M_L.
\tag{27}
$$

This positive retained fraction is necessary; a negative multiple of the slow energy cannot be controlled with a lower bound on that energy.

The same decomposition of $g$ gives

$$
\mathbb E_I\|g_{L,I}\|^2
\le C[L^{-1}M_L+h_LL^{-4}t_L+h_LL^{-3}n_L].
\tag{28}
$$

Set $\omega_b(L)=\min\{L,\mathfrak b_L\}$. Because $\epsilon_L\ge c h_LL^{-3}$, (27)--(28) control $\omega_b(L)$ times the full norm, not only the retained norm. Also $\mathfrak b_L/L\le\beta/A^3$, so after increasing $A$ one has $\omega_b(L)=\mathfrak b_L$. Consequently

$$
\boxed{
D_L\ge c\frac{b^2}{L^2}\mathbb E_I\|u_{L,I}\|^2
-C\delta_EJ_L^{\rm loc},\qquad L\ge AR.
}
\tag{29}
$$

Finally extraction is contractive and the charges are first order, so

$$
J_L^{\rm loc}\le C\mathbb E_I
\int|\nabla\eta_L|^2|\zeta_I|^2.
\tag{30}
$$

The new error is therefore a bounded multiple of the physical IMS density. No projected-position weight enters the estimate.

## Global contradiction

Join the core cutoff from (12) to the invariant exterior partition at $\rho\asymp AR$. On pair-collision pieces use (29). On regular three-singleton pieces the scalar fast vacuum is absent for every ordinary constituent in $\mathcal B_\kappa$: their third rows exceed four, while the two-Cartan Clifford fiber has lower-row sum at most four. The actual full-occupation Cartan number form gives $q_H\ge c_\varepsilon\rho$ there. On the remaining noncommuting pieces $V_4\ge c_\varepsilon\rho^4$ and $V_F\ge-C_F\rho$. Taking $A$ large makes both exterior margins exceed $E$ by a positive multiple of $\rho$.

All exterior shape partitions have fixed invariant widths and radial ratios. Their IMS density is $C\rho^{-2}$, and the final core transition costs $C_AR^{-2}$. The full internal tube is retained throughout the pair collar. Introducing an additional internal cutoff at radius $O(R)$ would leave a fixed error at arbitrarily large outer separation; none is used.

For each $\zeta_I$ the exact eigenfunction IMS identity is

$$
\sum_a\bigl(q_H[\eta_a\zeta_I]-E\|\eta_a\zeta_I\|^2\bigr)
=\frac12\int\sum_a|\nabla\eta_a|^2|\zeta_I|^2.
\tag{31}
$$

Average over the finite charge orbit. The core margin is $c_AR$, while the transition error is $O_A(R^{-2})$. On all exterior pieces the weakest margin is $cb^2/\rho^2$, whereas (30) and the ordinary IMS cost together are bounded by $C(1+\delta_E)\rho^{-2}$. Since $\delta_E=O(1)$ and $b\to\infty$, every error is absorbed, uniformly to infinity. The remaining inequality is a strictly positive physical weight integrated against $\mathbb E_I|\zeta_I|^2$, bounded above by zero. This contradicts $\psi\ne0$.

The localization argument holds first on finite bounded-overlap truncations. An eigenvector belongs to the global charge domain; bounded-gradient localizations remain in that domain. The Schur lower bound controls the retained forms, and the actual charge estimates make (23) finite. Form closure and monotone exhaustion justify the full partition without assuming a first spatial moment or decay beyond square integrability.

Thus (9), including $E=\tau$, is impossible. The constituent transfer already excludes every eigenvalue at or below $B$ and supplies a positive lower bound on the whole superspin restriction. Every spectral point below the established essential threshold would be a discrete eigenvalue. Its exclusion and the essential half-line now prove (2).

## Scope

The theorem treats both weight lattices, both canonical signs, every fixed tail with $m>6$, and all $n\ge b$ once $b$ is sufficiently large. It keeps the exact superspin threshold throughout. The difference from the smallest ordinary constituent threshold can have the full order $b^{2/3}$; the exterior argument pays that difference by the quadratic normalized-charge defect and uses the much larger low-outer-harmonic internal gap $b^{4/3}$.

The selected core transfer is an eigencharge-orbit estimate. The conclusion does not include a radial weighted quadratic-form inequality for arbitrary exact-superspin vectors. It also leaves the finite residual angular set, the low-third-row region $m\le6$, and all embedded point spectrum above the own threshold unresolved. The constants and the eventual value of $b_0$ are existential.
