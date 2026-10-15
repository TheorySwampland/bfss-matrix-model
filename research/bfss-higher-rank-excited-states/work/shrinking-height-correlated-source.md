# Shrinking-height correlated source

Date: 2026-10-16. Batch: 050. Status: a height-independent compact growing-core source with a uniform centered graph bound has a nonzero physical fixed-section response for every height $\eta=h^\beta$ with $0<\beta<1/24$. Its actual complete-frame background response has the corresponding lower bound $c\eta h^{1/6}$. An exact extended-source identity reaches every positive height, but that different source includes bulk forcing through the detector region and does not prove the same background statement. The target height $h^{2/3}$ remains outside the compact-source result. The deduction awaits independent review.

The unit [ENTRY](../ENTRY.md) was read in full. Inputs are the actual [maximal outgoing packet](quartic-escape-maximal-domain.md), its [selected flux](selected-quartic-escape-flux.md), the [growing transfer](growing-tube-profile-transfer.md), and the accepted [nonlinear stationary physical detector](nonlinear-stationary-physical-detector.md). The new argument uses the sign of the physical resolvent together with the same outgoing test, rather than multiplying every error by its whole resolvent norm. The complete Clifford module, ordinary type, conjugation sign, inherited half-return, and every actual finite carrier/occupation selection are retained.

## Result

Write

$$
\varepsilon=h^{1/3},\qquad E=\varepsilon^{-4},\qquad
T_h=E(P_h-1),\qquad R_h(z)=(T_h-z)^{-1}.
\tag{1}
$$

Fix a real original-energy offset $x$ in a compact interval. The construction below supplies a normal packet $u_x$ with the original strictly positive outgoing flux and a compact physical seed $g_h(x)$, independent of the imaginary height, such that

$$
\|g_h(x)\|=1,\qquad \|T_hg_h(x)\|\le C,
\qquad \|P_h^j g_h(x)\|\le C_j
\tag{2}
$$

for every fixed $j$. Its source radius in normal coordinates can be chosen as $R=h^{-1/48}$; its physical canonical radius is $O(\varepsilon R)=O(h^{5/16})$. Choose the connecting-tube entry radius $L=h^{-1/24}$ in normal coordinates. For the actual fixed small outgoing section $r\asymp\delta$ there is a physical probe projection $D_{\delta,h}$ such that, for each fixed $0<\beta<1/24$,

$$
\boxed{
\|D_{\delta,h}R_h(x+ih^\beta)g_h(x)\|
\ge c_{\delta,x,\beta}h^{1/6}.
}
\tag{3}
$$

The same seed works for all these heights; it is not prepared using $\eta$. The estimates hold uniformly over the actual finite choice used to complete the physical parity/carrier frame. For that full isometric frame $\mathcal J_h$, put

$$
Q_h=I-\mathcal J_h\mathcal J_h^*,\quad
B_h=Q_hT_hQ_h,\quad
\mathbf F_h=Q_hT_h\mathcal J_h.
\tag{4}
$$

The actual complete-frame background satisfies

$$
\boxed{
\|D_{\delta,h}(B_h-x-ih^\beta)^{-1}\mathbf F_h\|
\ge c_{\delta,x,\beta}h^{\beta+1/6}.
}
\tag{5}
$$

No scalar reduction of the frame resolvent is needed for (5). These are positive-height forced-response bounds. They do not assert a real boundary density, an on-shell width, or a resonance.

## Correlated resolvent inequality

Let $T$ be self-adjoint, $U\in D(T)$, and $J,G,e\in\mathcal H$ satisfy the exact identity

$$
(T-x)U=J+G+e,
\qquad \operatorname{Im}\langle J,U\rangle\le-b<0.
\tag{6}
$$

Use inner products conjugate-linear in the first entry. For $z=x+i\eta$,

$$
R(z)G=U+i\eta R(z)U-R(z)J-R(z)e.
\tag{7}
$$

The exact spectral identity gives $\operatorname{Im}\langle J,R(z)J\rangle=\eta\|R(z)J\|^2$. Normality of the resolvent also gives $\|R(z)^*J\|=\|R(z)J\|$. Therefore, with $a=\|R(z)J\|$,

$$
\begin{aligned}
\operatorname{Im}\langle J,R(z)G\rangle
&\le-b-\eta a^2+a\,[\eta\|U\|+\|e\|]\\
&\le-b+\frac{[\eta\|U\|+\|e\|]^2}{4\eta}.
\end{aligned}
\tag{8}
$$

This is the useful cancellation. A bounded $U$ and $\|e\|=o(\sqrt\eta)$ preserve the signed current as $\eta\downarrow0$. The stronger condition $\|e\|=o(\eta)$ is unnecessary. Equation (8) is an exact physical identity and does not require convergence to a normal generalized resolvent.

There is also an exact completed source

$$
F^{\mathrm{ext}}(x)=(T-x)U-J=G+e.
\tag{9}
$$

It is independent of $\eta$, and (8) with $e=0$ yields

$$
\operatorname{Im}\langle J,R(x+i\eta)F^{\mathrm{ext}}(x)\rangle
\le-b+\frac\eta4\|U\|^2.
\tag{10}
$$

Thus a bounded completed source reaches every sufficiently small positive height. Its spatial and graph properties must be checked separately; norm closeness to $G$ does not identify their near-axis responses.

## One terminal normal correction

The original packet proves only $u,Ku\in L^2$. Its leading bounded normal residual need not have a bounded image under a second application of $K$. This matters because a source $\chi_R(K-x)u$ must have a uniform $K$ graph norm to provide the centered bound in (2).

Use $\rho$ for the normal radius and $\tau=\log\rho$. After the exact tube density, massive dilation, and outgoing phase $\varphi=2\rho^3/(3\sqrt{21})$, write the complete actual operator on the tube as

$$
(K-x)\,\mathcal T[e^{i\varphi}\rho^{-1}v]
=\mathcal T\left[e^{i\varphi}\rho^{-1}
\left(-\frac\rho{\sqrt{21}}\mathcal Dv+\mathcal C_x(\rho)v\right)\right],
\tag{11}
$$

where

$$
\mathcal D=i\partial_\tau-B_0
-\sqrt{21}\,e^{-\tau/2}L_\omega(c)\cdot w.
\tag{12}
$$

The operator $\mathcal C_x$ is the complete remainder already estimated in the maximal-domain proof. It includes the flat kinetic and quartic terms, the remaining polynomial fluctuation terms, full Clifford fluctuation, exact cone geometry, and lower radial derivatives. It may contain up to two $\tau$ derivatives. Its action and every fixed coefficient derivative are uniformly bounded between suitable fixed Schwartz seminorms on the accepted section class. Smooth tube extensions and their rapidly decreasing cutoff errors have the same property. This is precisely the bounded-remainder statement following that note's equation (22), applied also to the fixed differentiated seminorms.

Let $v_0$ be the accepted exact forced solution $\mathcal Dv_0=0$. Its propagator $U_0(\tau,s)$ is bounded uniformly on every prescribed finite Schwartz seminorm for $\tau,s\ge\tau_*$: the unforced massive metaplectic group is bounded, and the linear force is integrable over this entire interval. It preserves compact $c$ support, all finite-fiber components, and the required covariance.

Define the actual terminal integral

$$
v_1(\tau)=i\sqrt{21}\int_\tau^\infty
U_0(\tau,s)e^{-s}\mathcal C_x(e^s)v_0(s)\,ds.
\tag{13}
$$

This is an absolutely convergent integral in every fixed seminorm needed here. No unbounded cubic or quartic exponential is asserted. Differentiation of the exact variation-of-constants formula gives

$$
\mathcal Dv_1=\sqrt{21}\rho^{-1}\mathcal C_x(\rho)v_0,
\qquad v_1=O(\rho^{-1})
\tag{14}
$$

with every fixed transverse, angular, and $\tau$ derivative. Insert $v_0+v_1$ in (11). The terms $\mathcal C_xv_0$ cancel exactly, leaving $\mathcal C_xv_1=O(\rho^{-1})$.

Use the original invariant lower and tube cutoffs to define the resulting global smooth normal section $u_x$. Lower-cutoff errors are compact; tube-cutoff errors decrease to every prescribed order. Set $f_x=(K-x)u_x$. The cancellation proves

$$
\begin{aligned}
\|\mathbf1_{\rho>R}u_x\|&\le CR^{-1/2},\\
\|\mathbf1_{\rho>R}f_x\|&\le CR^{-3/2},\\
\|\mathbf1_{\rho>R}Kf_x\|&\le CR^{-1/2}.
\end{aligned}
\tag{15}
$$

For the last line, the leading factor $\rho\mathcal D$ acts on a coefficient which, with its fixed $\tau$ derivatives, is $O(\rho^{-1})$. It consequently leaves a bounded coefficient after the common radial density is stripped. The remaining terms are smaller. In particular $u_x\in D((S^*)^2)$, where $S$ is the actual minimal normal closure; no self-adjoint normal extension is chosen.

The correction tends to zero in the transverse coefficient at infinity, so it changes no outgoing boundary flux:

$$
\mathcal B(u_x,u_x)=-i\mathfrak f,\qquad
\operatorname{Im}\langle u_x,f_x\rangle=-\mathfrak f/2.
\tag{16}
$$

All bounds are uniform for $x$ in the fixed compact interval. The terminal source in (13) depends on $x$ but not on $\eta$. Its equivariance follows from that of the actual coefficients. The bounded selected weights commute with the radial geometry and the normal operator; the same construction and tails hold in every selected quotient. The common leading fourth jet is unchanged, so the accepted positive selected flux floor remains uniform over the actual finite choice.

## Compact source and centered graph budget

Let $f_{x,R}=\chi_Rf_x$. Its cutoff commutator has norm $O(R^{-1/2})$: the outgoing radial current costs $\sqrt R$, while the new coefficient $f_x$ gains $R^{-1}$ on that collar. Equations (15) therefore give

$$
\|f_{x,R}\|+\|Kf_{x,R}\|\le C,
\qquad \|f_x-f_{x,R}\|\le CR^{-3/2}.
\tag{17}
$$

The source norm is bounded below for sufficiently large $R$, uniformly in $x$, because

$$
\|f_x\|\ge\frac{\mathfrak f}{2\|u_x\|}>0.
\tag{18}
$$

Its fixed weighted seminorms improve by one radial power:

$$
\mathsf S_m(f_{x,R})\le C_m(1+R^{\max(m-3/2,0)}).
\tag{19}
$$

The physical transfer is the same common linear compact transfer, or its exact periodic resummation $\widehat I_h$ used by the stationary tube. The accepted growing transfer applied to (19), and the differentiated unitary comparison, give

$$
\|T_h\widehat I_hf_{x,R}\|
\le C\left[1+\varepsilon R^{13/2}
+\varepsilon^2R^{21/2}\right]+O(h^N).
\tag{20}
$$

Here the first additional term is the weight-eight transfer error on $f_{x,R}$; the second is the weight-twelve resummation comparison. The norm of $\widehat I_hKf_{x,R}$ is bounded by (17), with its smaller weighted correction. Thus (20) is a centered original-energy estimate, not merely a bound for $P_h$.

Choose $R=h^{-1/48}$. Both additional terms in (20) tend to zero, and the physical source norm has uniform positive upper and lower bounds. Its normalized version gives (2). Every fixed uncentered $P_h$ graph bound follows from the fixed compact microlocal chart and its arbitrarily small cutoff tails. More specifically, applying a fixed $P_h^j$ to the bounded centered residual preserves its compact-phase norm estimate; hence $\|P_h^j(P_h-1)g_h\|=O(E^{-1})$ for the fixed graph orders used in the complete-frame construction.

For an actual denominator-cleared map $A_h$, use $A_h\widehat I_hf_{x,R}$ before normalization. Exact commutation with $T_h$ and the established compact-phase bounds preserve (20). The selected normal flux gives the normalization floor. These statements apply to the complete ordinary multiplet and to all actual parity/carrier choices; no separately chosen fermion seed is inserted into the tube. The balanced complete-frame algorithm can therefore be applied to this new physical source with the same charge formulas and uniform centered coupling budget.

## Physical gluing and current sign

Apply the accepted nonlinear tube construction to the boundary value of $u_x$ at normal radius $L$. The new terminal correction has size $O(L^{-1})$ with its differentiated seminorms. It changes the entry collar comparison only by the already admissible $O(L^{-1})$ amplitude and $O(L^{-2})$ phase-stripped radial derivative. The original leading $c^2w$ force, full matrix micromotion, eikonal, and flux normalization remain the same.

Let $a_L=\chi_Lu_x$. Join its transferred inner part to the physical connecting tube $V_h$:

$$
U_h=\widehat I_ha_L+V_h,
\qquad \|U_h\|\le C,\qquad \|V_h\|=O(L^{-1/2}).
\tag{21}
$$

The exact real-energy gluing identity is

$$
(T_h-x)U_h
=J_{\delta,h}+\widehat I_hf_{x,L}+e_h,
\qquad \|J_{\delta,h}\|\le C_\delta\varepsilon^{-1/2}.
\tag{22}
$$

This identity uses the complete entry source row, not only its leading current. The accepted finite preparation and tube estimates, with their explicit radius powers retained, give

$$
\|e_h\|\le C\rho_h(L),\qquad
\rho_h(L)=L^{-1/2}\sqrt{1+\log(\delta/(\varepsilon L))}
+\varepsilon L^{15/2}+\sqrt\varepsilon.
\tag{23}
$$

The smaller entry phase term $\varepsilon L^{9/2}$, higher unitary comparison $\varepsilon^2L^{23/2}$, longitudinal terms, and bounded FIO remainder are absorbed in (23) whenever $\varepsilon L^4\to0$. No shell-profile intertwining estimate is required here. The bounded-probe range $L=h^{-\alpha}$, $0<\alpha<2/45$, suffices. The original choice $\alpha=1/30$ is not built into the finite estimates.

Self-adjointness now proves the sign of the actual outer current without a resolvent limit. From (22),

$$
\operatorname{Im}\langle J_{\delta,h},U_h\rangle
=\operatorname{Im}\langle U_h,\widehat I_hf_{x,L}+e_h\rangle
\longrightarrow-\mathfrak f/2.
\tag{24}
$$

Indeed $V_h$ tends to zero in norm, $e_h\to0$, and the common transferred bounded pair tends in its pairing to $\langle u_x,f_x\rangle$. The latter convergence follows by comparison with one fixed large normal cutoff and then the uniform growing-profile norm estimates. This uses no rate for a generalized resolvent. The same argument after applying one common $A_h$ uses the selected flux floor and remains uniform over the finite choice. Thus there is a common $b>0$ such that the current hypothesis in (6) holds for all sufficiently small allowed $h$.

## Height and source radius

Use the smaller source radius $R\le L$, and write the actual compact core source as

$$
G_h(x)=\widehat I_hf_{x,R}.
\tag{25}
$$

Moving the omitted source tail into the error in (22) gives

$$
\|(T_h-x)U_h-J_{\delta,h}-G_h(x)\|
\le C[\rho_h(L)+R^{-3/2}].
\tag{26}
$$

Uniform boundedness of the exact resummed transfer gives the tail term directly; using the original first correction adds a smaller term already covered by (23). Equation (8) now applies to this height-independent compact source.

For

$$
L=h^{-\alpha},\qquad R=h^{-\gamma},\qquad \eta=h^\beta,
\quad 0<\gamma\le\alpha<2/45,
\tag{27}
$$

the available error has square $o(\eta)$ whenever

$$
\boxed{
\beta<\alpha,\qquad
\beta<\frac23-15\alpha,\qquad
\beta<3\gamma.
}
\tag{28}
$$

The additional $\sqrt\varepsilon$ term requires $\beta<1/3$, which is automatic in the range optimized below. Strict inequalities absorb the logarithm. The source graph constraints in (20) are also satisfied for the choices below.

The largest height exponent certified by this particular finite-preparation error budget is

$$
\sup_{0<\alpha<2/45}
\min\left(\alpha,\frac23-15\alpha\right)=\frac1{24}.
\tag{29}
$$

Take $\alpha=1/24$, $\gamma=1/48$. Then (28) holds for every fixed $\beta<1/24$, and (8), (22), and the source norm bounds prove (3). At the older fixed choice $\alpha=1/30$, the same argument gives every $\beta<1/30$. Equation (29) is the limit of the proved error budget, not a lower bound on the actual remainder and not an impossibility theorem for better preparation.

A fixed source cutoff $R_*$ cannot be inserted in this shrinking-height conclusion. Its omitted tail in (26) remains a fixed nonzero error bound, and (8) then contains a term of order $R_*^{-3}/\eta$. The old uncorrected packet had only $R_*^{-1/2}$ source-tail control. The present one-step correction improves that control and the graph budget, but does not turn a finite cutoff into an exactly supported normal source. The growing $R$ is part of the explicitly defined new family.

## Whole-frame background

Complete the new core seed by the actual physical frame algorithm. Every column retains the uniform centered graph bound and stays microlocal at the shrinking breathing core; finite charge polynomials and compact Haar completion preserve this localization. Consequently

$$
\|D_{\delta,h}\mathcal J_h\|=O(h^N)
\quad\text{for every prescribed }N.
\tag{30}
$$

This is separation in phase space, not a sharp configuration-space assertion. The selected source in (3) is one column, with its prescribed coefficient-slot identification, of this complete frame.

Use the exact full-matrix Schur identity from [compact frame boundary profile choice, equation (15)](compact-frame-boundary-profile-choice.md). With $\mathcal G_h(z)=\mathcal J_h^*R_h(z)\mathcal J_h$,

$$
(B_h-z)^{-1}\mathbf F_h\,\mathcal G_h(z)
=\mathcal J_h\mathcal G_h(z)-R_h(z)\mathcal J_h,
\qquad \|\mathcal G_h(z)\|\le\eta^{-1}.
\tag{31}
$$

The imaginary part of this finite matrix is strictly positive, so the usual inverse formulation is also valid. Applying the detector to the displayed formulation gives directly

$$
\|D_{\delta,h}(B_h-z)^{-1}\mathbf F_h\|
\ge\eta\|D_{\delta,h}R_h(z)\mathcal J_h\|
-\|D_{\delta,h}\mathcal J_h\|.
\tag{32}
$$

Combining (3), (30), and (32) proves (5), including its single factor of $\eta$. The normalized physical source and the whole coupling are different objects: (3) has size $h^{1/6}$, while (5) has size $\eta h^{1/6}$. No parity block, carrier, or finite superspin component has been discarded to obtain this factor.

## Extended source and remaining height

The exact completed source

$$
F_h^{\mathrm{ext}}(x)=(T_h-x)U_h-J_{\delta,h}
=\widehat I_hf_{x,L}+e_h
\tag{33}
$$

has positive upper and lower norm bounds, is independent of $\eta$, and obeys (10). Thus its normalized physical fixed-section response is at least $c h^{1/6}$ for every $0<\eta\le\eta_0$, including $\eta=h^{2/3}=E^{-1/2}$. All actual symmetries and finite selections persist, because the same exact commuting map is applied to $U_h$, $J_{\delta,h}$, and their identity.

This source includes the complete bulk residual on the tube through the fixed $\delta$ collar. It is compact in the physical construction but is not confined to the shrinking core. The difference from a growing normal source tends to zero in norm; at small height that fact does not transfer (10) to the core source.

Two further facts prevent using (33) as if it were the seed of the compact-core frame theorem. First, the accepted tube estimates control $e_h$ in $L^2$ and fixed uncentered semiclassical graph norms, not $T_he_h=E(P_h-1)e_h$ uniformly. The one terminal correction proves the normal source graph budget, but does not prove $\|T_hF_h^{\mathrm{ext}}\|=O(1)$. Second, its bulk forcing can overlap the outer probe: $D_{\delta,h}F_h^{\mathrm{ext}}$ has not been shown negligible compared with $\eta h^{1/6}$. The subtraction term in (32) therefore cannot be dropped for a frame built from this extended source, even if a graph bound were separately obtained.

For the actual compact growing-core family, reaching $\eta=h^{2/3}$ would require a tube/source comparison with error $o(h^{1/3})$ after the cancellation (8), together with the centered graph and localization bounds. The present best balanced error is only of order $h^{1/48}\sqrt{|\log h|}$. Further finite transport corrections may improve it, but no such higher-order estimate is claimed here. The positive-height results do not evaluate the physical reflection parameter or provide a real-axis radiation Gram.
