# Binary incoming complement transfer

Date: 2026-10-20. Batch: 055. Status: a source-specific estimate for the complementary incoming pair gives a nonzero incoming spectral observation of the unchanged completed detector. The incoming frame is an independently constructed, compatible order-two physical frame on a fixed safe phase plateau containing the squeezed source. Its phase projector is different from the earlier fixed-lobe projector; no equality with that earlier row is asserted. The actual physical preparation, longitudinal Hermite profile, endpoint map, four outgoing histories and full matrix Gram remain unchanged. The deduction awaits independent review. The unit [ENTRY](../ENTRY.md) was reread in full; the forum is closed and no partner unit is used.

The result concerns $A_{\mathrm{sq},2}\alpha_h$, where $\alpha_h$ is the actual normalized outgoing detector coefficient. It does not prove that $A_{\mathrm{sq},2}\beta_h$ is nonzero for the stationary cap diagonal of [global diagonal transfer](binary-global-diagonal-transfer.md), and it does not prove injectivity on an entire incoming source space. Those distinctions remain relevant to the point-spectrum objective.

## Result

Use the unchanged normalized source $s_h$, regular detector $d_h^{\rm reg}$, final time $t_f$, exact binary channel $W$, and full outgoing coefficient $a_h$. The accepted [complete contact observation](complete-contact-higher-pair-observation.md) gives

$$
\begin{aligned}
M_h
&=\langle d_h^{\rm reg},e^{-it_fH/h}s_h\rangle
=c_hh^{25/6}+O(h^{67/16}),\qquad |c_h|\ge c>0,\\
D_h&=e^{it_fH/h}W a_h/\|a_h\|,\qquad
\alpha_h(E)=[\mathscr F_{\rm ch}D_h](E),\qquad
\|\alpha_h\|_{L^2_E}=1.
\end{aligned}
\tag{1}
$$

Here $H=\mathbb H_h$, the source has ordinary type $(6,6,6,0)$ and physical conjugation sign $-1$, and $\|Wa_h/\|a_h\|-d_h^{\rm reg}\|\le Ch^5$. In particular, $a_h$ includes every retained birth history.

At the actual incoming section, construct the frame $S_{\mathrm{sq},2}(E)$ below and retain

$$
\begin{aligned}
G_{\mathrm{sq},2}
&=S_{\mathrm{sq},2}^*J_-S_{\mathrm{sq},2},\\
\Gamma_{\mathrm{sq},2}
&=G_{\mathrm{sq},2}^{-1}S_{\mathrm{sq},2}^*J_-,\\
A_{\mathrm{sq},2}(E)
&=\Gamma_{\mathrm{sq},2}(E)\mathcal C_-\Psi_{\rm ch}(E).
\end{aligned}
\tag{2}
$$

Both physical Cauchy rows and the exact source Gram are part of (2). Let $U_h(E)$ be the local stationary family derived below from the same time-dependent source, and define its actual coefficient and complement:

$$
b_h(E)=\Gamma_{\mathrm{sq},2}(E)\mathcal C_-U_h(E),\qquad
e_h(E)=Q_2(E)\mathcal C_-U_h(E),\qquad
Q_2=I-S_{\mathrm{sq},2}\Gamma_{\mathrm{sq},2}.
\tag{3}
$$

A smooth compact energy cutoff equal to one on the preparation band is included in these families. No energy envelope or bright coefficient is reset. Their source graph satisfies

$$
\|G_{\mathrm{sq},2}b_h\|_{L^2_E}
+\|h\partial_E(G_{\mathrm{sq},2}b_h)\|_{L^2_E}\le C.
\tag{4}
$$

In the ordered spectral sense specified below, the new estimate and observation are

$$
\boxed{
\begin{aligned}
\mathcal E_h
&:=\sqrt{2\pi h}\int
\langle \mathcal C_-\Psi_{\rm ch}(E)\alpha_h(E),
J_-e_h(E)\rangle\,dE
=O(h^{9/2}),\\
\mathcal L_h
&:=\sqrt{2\pi h}\int
\langle A_{\mathrm{sq},2}(E)\alpha_h(E),
G_{\mathrm{sq},2}(E)b_h(E)\rangle\,dE\\
&=c_hh^{25/6}+O(h^{67/16})+O(h^{9/2}).
\end{aligned}
}
\tag{5}
$$

Thus $\mathcal L_h\ne0$ for sufficiently small $h$. This is a nonzero bounded mixed incoming observation of the actual detector in the stated compatible frame. It is not inferred from positivity of a cap density.

## Independent physical frame

The original physical source is

$$
s_h=\operatorname{Norm}
\left[\mathcal J_2U_{\rm nf}T_\rho
D_h^{\rm in}(-\rho,0)\Psi_h^{\rm seed}\right],
\qquad
\rho=h^{5/16},\qquad
\mathcal J_2=\chi(H)W_{\rm dress}\phi(B_{\rm eff}).
\tag{6}
$$

The notation $W_{\rm dress}$ in (6) is the original band dressing, not the binary channel $W$ in (1). The seed has $C=O(h^{2/3})$, $p_C=O(h^{1/3})$, and its original normal momentum shell. Formula (6) fixes the preparation throughout this note.

Choose a compact incoming phase box before the focus in the common strictly positive normal-root window. Its interior contains the pulled-back squeezed packet and the finite source jets of (6). It contains $C=0$; no inverse of a retained occupation gap at $C=0$ is used. Retain the entire contact cluster, all of its decorations, and the actual ordinary type and physical sign. The source projector is the exact finite-rank projector

$$
\Pi_h=\mathbf1_{[c,1]}(B_h^*B_h),\qquad
B_h=\chi_x\chi_\xi(hD_y)\chi_x,\qquad
0<c<1,
\tag{7}
$$

with the equivariant bundle version understood. The cutoffs have a fixed plateau surrounding the source phase. This is the construction of [incoming coefficient normalization](incoming-coefficient-schur-normalization.md#hilbert-source), applied on a safe box containing the actual squeezed family. It is selected from the physical source phase before choosing an outgoing detector or a local inverse.

The exact spectral inequality

$$
\|(I-\Pi_h)f\|
\le (1-c)^{-1}\|(I-B_h^*B_h)f\|
\tag{8}
$$

captures the original coefficient and every fixed source-microlocal jet to $O(h^K)$ for any prescribed fixed $K$. The same is true after the finite differentiated graphs used below. A sharp spectral projector is not differentiated as a pseudodifferential symbol.

At the incoming anchor, let $F_{2,h}(E)$ be the physical positive-root Cauchy column built from $J_{c,2}$ and the full coupled order-two normal factorization of [the contact Poisson map](stationary-contact-poisson-map.md). Its lower row is obtained after normal on-shell reduction and contains the differentiated reconstruction, density, connection, mixed conormal and endpoint map. The root is the coupled positive root; it is not the diagonal normal derivative of the original time-slice packet.

The exact scalar shape kinetic operator and the section's density and curvature are common to every reconstruction order. In particular, a term already present as $h^2/\rho^2$ in that kinetic geometry is not removed from the order-two root and subsequently counted as a higher-order physical defect. The order label refers to the additional physical reconstruction and Hamiltonian jets.

Let $V_h(E)$ denote the actual coefficient transport from the original source coordinates to this anchor. On the enlarged phase box it is elliptic and invertible microlocally, with a uniformly bounded finite-source inverse. It contains the original action and flux half-density. Then

$$
S_{\mathrm{sq},2}(E)=F_{2,h}(E)V_h(E)\Pi_h
\tag{9}
$$

microlocally to any specified remainder order, with the actual physical two-row realization used to define the exact frame and its Gram. Every symbol and transformation in (9) comes from the physical Hamiltonian and the original reconstruction convention. The frame is not defined to be $\mathcal C_-U_h$.

The endpoint factor has a particularly important exact check. In a simple momentum-row notation, write $D_s=hD_s^{\rm differential}$, let $u=Gv$, and let $A_+$ be the full positive root in the $u$ coordinate. The transformed root is

$$
A_+^G=G^{-1}A_+G-G^{-1}[D_s,G].
\tag{10}
$$

Thus

$$
\binom{u}{D_su}
=\binom{Gv}{GA_+^Gv+[D_s,G]v}
=\binom{Gv}{A_+Gv}.
\tag{11}
$$

The general physical conormal uses the corresponding exact two-row transformation in the cited Poisson construction. Therefore $G=T_\rho$ is an invertible right source transformation of the complete coupled graph when its transformed root and differentiated lower row are retained. The previously recorded $O(h^2\rho^{-2})$ mismatch with a diagonal reference is not an error term in (11). Dropping the lower-left transformation term would reintroduce that larger mismatch.

The Hermite index is not part of the invertible matrix $V_h(E)$. Its longitudinal wavefunction remains an energy profile, including its zeros. No pointwise division by that profile occurs.

The earlier fixed-lobe source projector has a different support. Equations (7)--(9) do not identify its row with (2). They provide a compatible physical frame for the original squeezed preparation, with the discrepancy between the exact original map in (6) and its canonical finite jets retained below.

## Locality of the full Gram projector

Right source-coordinate transport does not change a full Gram projector. For any invertible right map $V$,

$$
(FV)[(FV)^*J_-(FV)]^{-1}(FV)^*J_-
=F(F^*J_-F)^{-1}F^*J_-.
\tag{12}
$$

This identity does not replace the matrix Gram by a scalar. It explains why the rapid energy action in $V_h(E)$ is absent from the physical range projector, even though that action remains in the coefficient $b_h$ and in the row $A_{\mathrm{sq},2}$.

The compression in (9) can be handled on the actual source plateau. Put

$$
g_{2,h}=F_{2,h}^*J_-F_{2,h},\qquad
p_{2,h}=F_{2,h}g_{2,h}^{-1}F_{2,h}^*J_-.
\tag{13}
$$

Here the inverse is the actual elliptic operator inverse on a safe extension, or its finite parametrix to any requested source remainder order. If $y$ is source-microlocal, set

$$
x=V_h^{-1}g_{2,h}^{-1}F_{2,h}^*J_-y.
\tag{14}
$$

The pulled-back phase lies in the plateau of (7), so $\Pi_hx-x=O(h^K)$. In the compressed Gram equation, the candidate coefficient $\Pi_hx$ has residual

$$
\Pi_hV_h^*g_{2,h}V_h(\Pi_h-I)x=O(h^K).
\tag{15}
$$

The uniformly bounded exact inverse $G_{\mathrm{sq},2}^{-1}$ corrects this residual without a rank factor. Consequently

$$
\boxed{
S_{\mathrm{sq},2}\Gamma_{\mathrm{sq},2}y
=p_{2,h}y+O(h^K)
}
\tag{16}
$$

on the source class. One scaled energy derivative has the same estimate after increasing the finite source remainder order. Derivatives of $V_h$ can cost $h^{-1}$; the prefactor $h$ absorbs that cost. Formula (16) does not assert that the exact sharp projector is a globally smooth symbol.

After a compact energy cutoff, the local complement symbol $q_{2,h}=I-p_{2,h}$ can be chosen with

$$
\|\partial_E^Nq_{2,h}(E)\|\le C_N\rho^{-2N}
\tag{17}
$$

in each fixed source graph used here. This is a conservative bound. The local energy dependence comes from the strictly positive coupled root, its flux Gram and finite on-shell reconstruction. Differentiating the root solves a Sylvester equation whose denominators are sums of positive normal roots. Physical reconstruction coefficients are smooth in the regular Cartesian cluster chart. The exact endpoint action has canceled by (10)--(12); the remaining semiclassical spatial terms have $h/\rho$ or $h/\rho^2$ gains. Repeated energy differentiation therefore satisfies (17) on the safe extension. No difference of two crossing retained roots is inverted.

For the temporal kernel

$$
K_h(\tau)=(2\pi h)^{-1}
\int e^{-i\tau E/h}q_{2,h}(E)\,dE,
\tag{18}
$$

integration by parts gives, for any fixed $a>0$,

$$
\begin{aligned}
\int_{|\tau|\ge a\rho}\|K_h(\tau)\|\,d\tau
&\le C_{N,a}h^{-1}(h/\rho^2)^N\rho^{1-N}\\
&=C_{N,a}h^{N/16-11/16}.
\end{aligned}
\tag{19}
$$

Thus this complement preserves an incoming time window of width $O(\rho)$ up to any fixed power of $h$. For example $N=128$ gives an $L^1$ tail $O(h^{117/16})$. Only finitely many energy derivatives are needed. High energy derivatives are applied to the local symbol (17), while the exact projection error in (16) is handled in the one-derivative spectral graph.

## One incoming passage

Use time zero for the original incoming packet in (6). The focus occurs a time of order $\rho$ later. Choose the incoming section through the original radial packet center and orient its normal toward the focus. Equivalently work in the finite smooth Cartesian angular cover of that shrinking section, with the exact density and angular partition retained.

Choose constants $0<a<b$ small enough that $|t|\le b\rho$ is before the outgoing recrossing. The source is uniformly transverse to this section. Take

$$
\eta_h(t)=\eta(t/\rho),\qquad
\eta=1\ \hbox{on the passage},\qquad
\operatorname{supp}\eta\subset(-a,a).
\tag{20}
$$

There is a spatial section tube of thickness $c\rho$, with $c<a$, such that the temporal transitions in (20) occur before entry and after departure from that tube. Its $h$-width trace collar fits inside the tube because $h/\rho\to0$. The buffer $|t|\le b\rho$ still contains only the original incoming passage. This choice avoids treating an outgoing recrossing as a small incoming complement.

The full finite source evolution can be carried one order beyond the preceding local synthesis. The actual original filtered map in (6), not just a bare canonical column, is expanded through order six. Its order-three through order-six coefficients are retained. The finite oscillator recursion of [the interior comparison](higher-pair-local-comparison.md#interior-reconstruction), applied to the complete contact cluster, gives an actual Hamiltonian residual $O(h^7)$ in each required enlarged graph. Duhamel on a fixed bounded time interval then gives an $O(h^6)$ graph error.

This statement uses the separated complement or the connected characteristic cover where required; it never inverts an internal contact gap. Increasing the finite source order changes the approximation to the fixed map in (6), not the map or the physical packet. Gaussian fast tails and nested phase cutoffs give the same arbitrary finite localization order as in the original comparison.

Since the finite jets miss the temporal endcap tube, the exact source has $O(h^6)$ graph norm there. Define

$$
U_{0,h}(E)=\mathcal F_h(\eta_hu_h)(E),\qquad
u_h(t)=e^{-itH/h}s_h,\qquad
r_h=(H-E)U_{0,h}=-ih\mathcal F_h(\eta_h'u_h).
\tag{21}
$$

For a spatial cutoff $\zeta_1$ on the incoming tube,

$$
\|\zeta_1r_h\|_{L^2_E}
+\|h\partial_E(\zeta_1r_h)\|_{L^2_E}
\le Ch^7\rho^{-1/2}=Ch^{219/32}.
\tag{22}
$$

The factor $\rho^{-1/2}$ is $\|\eta_h'\|_{L^2_t}$; it is not omitted. The scaled energy derivative inserts $it$, with $|t|\le a\rho$, and is no larger. Spatial cutoff derivatives are bounded in the fixed semiclassical graphs because $h/\rho<1$.

Use the smooth local inverse on a fixed buffered physical domain from [global diagonal transfer](binary-global-diagonal-transfer.md#smooth-local-correction). Its right-hand side is supported in the shrinking tube, but its $O(h^{-1})$ and energy-derivative $O(h^{-2})$ bounds are on that fixed domain. Put

$$
w_h=\mathcal R_h(E)\zeta_1r_h,\qquad
U_h=U_{0,h}-w_h.
\tag{23}
$$

Then $(H-E)U_h=0$ on the smaller incoming tube and

$$
\boxed{
\|w_h\|_{L^2_EH_h^2}
+\|h\partial_Ew_h\|_{L^2_EH_h^2}
\le Ch^{187/32}.
}
\tag{24}
$$

The actual conormal trace, including the shrinking-sphere density, obeys the accepted $h^{-1/2}$ trace bound on its $h$-width collar. Thus the same graph of $\mathcal C_-w_h$ is $O(h^{171/32})$.

## Actual source complement

The finite-source comparison to a canonical sixth-order column is still

$$
\delta s_h
=s_h-s_{c,6,h}=O(h^3)
\tag{25}
$$

in the original normalized physical source graphs. Its order-three and higher jets have the original source phase, including every virtual occupation. This is the same actual discrepancy in [unchanged physical preparation](complete-contact-higher-pair-observation.md#unchanged-physical-preparation), with its further coefficients retained. It is not discarded because a higher canonical jet was constructed.

On the incoming passage the canonical evolution has a complete positive-root factorization

$$
\mathcal C_-\mathcal F_h(\eta_hu_{c,6,h})(E)
=F_{6,h}(E)b_{6,h}(E)+r_{6,h}(E).
\tag{26}
$$

The coefficient $b_{6,h}$ is obtained from the same initial canonical data by the local time-to-energy change of the positive one-way equation. Its normal coarea factor is the actual inverse square root of normal velocity; its action has energy derivative equal to travel time. It retains the radial Hermite energy function, the squeezed transverse variables and the original endpoint transport. It is not a freely selected stationary input. The finite-source positive-current estimate gives

$$
\|b_{6,h}\|_{L^2_E}
+\|h\partial_Eb_{6,h}\|_{L^2_E}\le C.
\tag{27}
$$

The endcap and exact-evolution remainder in (26) can be taken $O(h^{11/2})$ in this graph. For example the $O(h^6)$ physical graph error has complete trace $O(h^{11/2})$ before even using the duration gain $\rho^{1/2}$. The finite one-way factorization and its on-shell reduction can be constructed to the same finite order.

The source frames $F_{6,h}$ and $F_{2,h}$ use identical physical and coupled-root jets through order two, the common exact scalar geometry just specified, and the identical exact endpoint map. The complete source comparison from [connected source realization](stationary-connected-source-realization.md) therefore gives

$$
Q_2(E)F_{6,h}(E)=O(h^3)
\tag{28}
$$

on the actual source plateau, with one scaled energy derivative. The larger diagonal-reference endpoint mismatch is already absent by (10)--(11).

Propagate the actual discrepancy (25) through the same incoming interval. Its finite jets have amplitude $O(h^3)$ and positive normal speed bounded away from zero. Integrating their complete flux gives an incoming complete-trace $L^2_t$ bound $O(h^3)$. The exact residual is estimated with the additional finite jets just described. Its temporal transform has the same bound with one scaled energy derivative. This is a source-specific trace estimate for (25); it is not an unrestricted trace bound for an arbitrary $O(h^3)$ physical vector.

Combining (16), (26)--(28), and this propagated discrepancy gives

$$
e_{0,h}:=Q_2\mathcal C_-U_{0,h}
=e_{{\rm src},h}+e_{{\rm rem},h},
\tag{29}
$$

where

$$
\begin{aligned}
\|e_{{\rm src},h}\|_{L^2_E}
+\|h\partial_Ee_{{\rm src},h}\|_{L^2_E}
&\le Ch^3,\\
\|e_{{\rm rem},h}\|_{L^2_E}
+\|h\partial_Ee_{{\rm rem},h}\|_{L^2_E}
&\le Ch^{11/2}.
\end{aligned}
\tag{30}
$$

The first term has the original slow source phase. Its inverse temporal transform is supported in the buffered incoming window up to the kernel tail (19). The assertion follows by applying the local $q_{2,h}$ to the compact-time source and placing the exact projector error (16) in the second line. No all-time phase localization of the global detector is asserted.

In particular, the $O(h^3)$ complement is real and remains in the calculation. The improvement below is a paired estimate, not an artificial promotion of its norm to $O(h^6)$.

## Pairing with the true channel detector

The actual finite-time backward regular detector has the decomposition used in [source mismatch pairing](complete-contact-higher-pair-observation.md#source-mismatch-pairing). On the buffered incoming window,

$$
\mathcal C_-v_h^{\rm reg}
=\ell_{\rm primary}+\ell_{\rm emitted}+\ell_{\rm remainder}.
\tag{31}
$$

The primary term is the entire dressed unbroken $P$ branch, not a bare occupation. Its backward normal position at the original input has the strictly positive fixed leading value

$$
z_{P,\mathrm{back}}(0)
=\frac{3a_0^2}{v^2}
\left(2\sqrt3-\operatorname{arsinh}\sqrt3\right)
+O(v^{-4}).
\tag{32}
$$

The original source section approaches the contact on scale $\rho$. The fixed separation in (32), together with the recorded momentum separation, therefore persists on $|t|\le b\rho$. It excludes the primary term from the complete source phase in (30) to any prescribed finite order.

Every genuinely emitted backward component has amplitude $O(h^{3/2})$ or smaller. The same finite positive-root flux estimate, applied to the whole finite backward cover, gives

$$
\|\ell_{\rm emitted}\|_{L^2(|t|\le b\rho)}
\le Ch^{3/2}.
\tag{33}
$$

This includes the complete physical rows, all retained occupations and all virtual reconstructions. It follows from the source amplitudes and nonglancing finite passage, rather than a generic pointwise trace inequality. The finite physical remainder is of higher order than required below.

Let $\check e_{{\rm src},h}$ denote the inverse semiclassical temporal transform. By Plancherel, its buffered norm is $O(h^3)$. Equations (30)--(33) give

$$
\left|
\int_{|t|\le b\rho}
\langle\mathcal C_-v_h^{\rm reg}(t),
J_-\check e_{{\rm src},h}(t)\rangle\,dt
\right|
\le Ch^{9/2}.
\tag{34}
$$

For the time tail, use the full energy-filtered trace bound $\|\mathcal C_-\phi(H)e^{-itH/h}d_h^{\rm reg}\|\le Ch^{-1/2}$. The source trace before projection has $L^1_t$ norm $O(\rho^{1/2})$ by its positive-current $L^2_t$ bound. Taking $N=128$ in (19), the omitted tail pairing is bounded by

$$
Ch^{-1/2}\rho^{1/2}h^{117/16}
=Ch^{223/32}.
\tag{35}
$$

Thus it is well below (34). This is precisely where temporal locality of the physical range projector is used; scaled derivative estimates of the coefficient row alone would not imply (35).

The remaining estimates use the ordered spectral diagonal theorem from [global diagonal transfer](binary-global-diagonal-transfer.md#hilbert-valued-diagonal). For a complete pair $e(E)$ with compact energy support, that theorem and $T_h=\mathcal C_-\phi(H)=O(h^{-1/2})$ give

$$
\sqrt{2\pi h}
\left|\int
\langle \mathcal C_-\Psi_{\rm ch}(E)\alpha_h(E),J_-e(E)\rangle\,dE\right|
\le Ch^{-1/2}
\bigl(\|e\|_{L^2_E}+\|h\partial_Ee\|_{L^2_E}\bigr).
\tag{36}
$$

Apply (36) to $e_{{\rm rem},h}$ and to $Q_2\mathcal C_-w_h$. Their contributions are respectively

$$
O(h^5),\qquad
O(h^{155/32}),
\qquad \frac{155}{32}>\frac92.
\tag{37}
$$

The smooth full Gram factors have bounded scaled first derivatives, so applying $Q_2$ preserves the second bound. In particular the extra finite jet has removed the previous $O(h^4)$ generic correction error.

Finally replace the regular detector by the true channel detector in (1). The corresponding complete-pair observation is a bounded physical functional of norm $Ch^{-1/2}$, since the tested pair has bounded one-derivative energy graph. The accepted $O(h^5)$ physical detector difference therefore costs $O(h^{9/2})$. This estimate includes any actual atom of the regular preparation. The exact channel detector has no atom because it lies in the reducing channel.

Combining (34)--(37) proves the first line of (5).

## Incoming current and coefficient

The complete current through the single incoming section recovers $M_h$. One can verify this using a real radial cutoff that is zero before the source enters the section tube and one after it passes through, with transition width $O(\rho)$. At the two time endpoints the source is on the corresponding plateaus up to the retained finite-source remainder. The exact mixed current identity gives the constant physical overlap between the source and the backward detector.

Deforming this collar current to the full value/conormal pair retains the exact density and all angular chart boundaries. The angular partition boundaries cancel in the full sum; the actual fast and outer localization errors are controlled on the finite source graphs. No nonzero opposite-sign recrossing lies in the time window (20). Hence the complete spectral current of the corrected family satisfies

$$
\sqrt{2\pi h}\int
\langle\mathcal C_-\Psi_{\rm ch}(E)\alpha_h(E),
J_-\mathcal C_-U_h(E)\rangle\,dE
=M_h+O(h^{9/2}).
\tag{38}
$$

The local correction in this identity is bounded by the second term of (37), and the channel replacement by the preceding bounded-functional argument. The temporal endcaps in (21)--(24) have not been deleted.

Since $G_{\mathrm{sq},2}$ is the full physical Gram, the exact algebra is

$$
\begin{aligned}
\langle \mathcal C_-\Psi_{\rm ch}\alpha_h,
J_-\mathcal C_-U_h\rangle
={}&
\langle A_{\mathrm{sq},2}\alpha_h,G_{\mathrm{sq},2}b_h\rangle\\
&+\langle \mathcal C_-\Psi_{\rm ch}\alpha_h,J_-e_h\rangle.
\end{aligned}
\tag{39}
$$

Subtracting the first line of (5) from (38) proves the second line of (5).

No global square-integrable trace theorem has been invoked. The integrals in (5), (36), and (38) are bounded ordered spectral observations, defined by applying the Hilbert-valued diagonal map to the dual physical trace source $T_h^*J_-e(E)$ or to $T_h^*\Gamma_{\mathrm{sq},2}(E)^*G_{\mathrm{sq},2}(E)b_h(E)$. This retains the full two-row source and the order of spectral synthesis.

Where a stationary chart realizes $A_{\mathrm{sq},2}\alpha_h$ as a square-integrable coefficient, (4)--(5) imply

$$
\|A_{\mathrm{sq},2}\alpha_h\|_{L^2_E}\ge c' h^{11/3}.
\tag{40}
$$

Without that extra square-integrability, the established statement is the nonzero bounded observation (5). The argument supplies neither a global trace upper bound nor a pointwise normalization at a zero of the Hermite envelope.

## Remaining distinction

The construction changes the admissible phase projector so that it contains the actual squeezed preparation. It keeps the physical order-two reconstruction, coupled normal root, original endpoint transformation and full Gram. The small relation to the exact original map in (6) is not used as a bare norm estimate: its real $O(h^3)$ discrepancy is carried through (25)--(34). This is the link to the actual core preparation that prevents the frame from being a tautological choice of the observed trace.

The output is a source-specific nonzero observation of $A_{\mathrm{sq},2}\alpha_h$ for the unchanged completed binary detector. It does not imply $A_{\mathrm{sq},2}\beta_h\ne0$ from the cap-diagonal lower bound, since $\beta_h$ need not be proportional to $\alpha_h$. Their known nonzero overlap does not identify their images under a different operator. The signed complementary-cap interference in the optical identity therefore remains.

The old fixed-lobe row, exact matching of an arbitrary full incoming pair, core compatibility at a prescribed energy, and absence or existence of physical positive eigenstates are not consequences of (5). No claim of the all-rank point-spectrum assertion is made.

No numerical certificate or unchanged test was run. The new work is the compatible physical projector construction, its time localization, the extra-order endcap correction, and the actual paired complement estimate.
