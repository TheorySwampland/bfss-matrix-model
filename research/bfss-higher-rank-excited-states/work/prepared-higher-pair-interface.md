# Prepared higher-pair interface

Date: 2026-10-14. Batch: 037. Status: a new finite-interface construction connecting the specified prepared higher-pair passage to the actual fourth-order binary Cook detector. The derivation awaits independent review. The unit [ENTRY](../ENTRY.md) was read in full. The coefficient and local physical preparation are those of [higher-pair local comparison](higher-pair-local-comparison.md); the binary theorem used below is [binary Sylvester locality](binary-sylvester-locality.md). No coefficient certificate was rerun.

## Result

Keep the normalized, fourth-order reconstructed local $D=(2,2,0)$ preparation, ordinary type $\Lambda=(6,6,6,0)$, physical conjugation sign $-1$, and third-order retained endpoint identification of the local comparison. Fix the geometric parameters, the binary interface, all energy windows, and a sufficiently large bend speed independently of $h$. There is a normalized physical absolutely continuous detector $\Xi_h$ such that, with the same scalar-action convention as the local comparison,

$$
\boxed{
\left\langle\Xi_h,e^{-it_f\mathbb H_h/h}\Psi_{D,h}\right\rangle
=C_vh^3+O(h^{7/2}),\qquad
C_v=-\frac{8i\pi}{\alpha s_*^4}\langle d+\sqrt3e,\psi_v\rangle\ne0.
}
\tag{1}
$$

The detector envelope is the normalized propagated image of $\mathcal M_\alpha g$ in the local statement. Here $t_f$ is the fixed travel time from that statement's initial preparation to the chosen binary interface. The estimate applies to every normalized column of the physical $V_\Lambda$ multiplet with its equivariant detector. In particular,

$$
\|P_{\mathrm{ac}}(\mathbb H_h)\Psi_{D,h}\|
\ge |C_v|h^3-Ch^{7/2}.
\tag{2}
$$

The finite continuation retains the complete later resonant bundles. It uses no inverse of the $P$--$(1,1,1)$ gap at $r/s=3/2$ or of either $P$--short-pair gap at $r/s=2$. The conclusion concerns the prepared local source. It does not identify the complete earlier contact output with that preparation, give a sharp-energy radiation width, or exclude BFSS point spectrum.

## Common occupation frame

Write $n=(n_{12},n_{23},n_{13})$, $|n|=n_{12}+n_{23}+n_{13}$ and $E_n=n_{12}r_{12}+n_{23}r_{23}+n_{13}s$. All decorations and Cartan Clifford factors are included. On a compact noncollinear regular region every root length and every triangle deficit is bounded below by a positive constant. The common scalar slow kinetic symbol cancels in differences $E_m-E_n$.

The first-order interaction has fast degree at most three. After its off-occupation elimination, the second-order coefficient has fast degree at most four, by the cancellation of the degree-six part of the cubic commutator used in [higher-pair asymptotic observation](higher-pair-asymptotic-observation.md#later-resonance). Neutrality makes the three components of an occupation change all even or all odd. Thus the nonzero changes through second order are contained in

$$
\Delta n\in
\{\pm2e_i,\ \pm4e_i,\ \pm2e_i\pm2e_j,
\ (\pm1,\pm1,\pm1)\}.
\tag{3}
$$

The only possible zero energy difference in (3) is

$$
\Delta n=2e_i-2e_j,\qquad r_i=r_j.
\tag{4}
$$

Indeed single-root and same-sign even changes have positive absolute gaps, while the odd changes are bounded away from zero by the strict triangle inequalities. Equation (4) preserves $|n|$. Consequently every *supported* change of total occupation at orders one and two has a uniformly nonzero denominator. This is not a spectral gap between the whole occupation-four sector and its complement.

Perform those first- and second-order off-total homological operations in the finite-source regular calculus of the local comparison. Retain every within-total matrix, including (4), and normalize the common frame through order four. Denote its physical realization by $\mathcal J$. On the finite source families used below,

$$
\mathcal J^*\mathcal J=1+O(h^5),\qquad
\mathbb H_h\mathcal J-\mathcal J B=O(h^5),
\tag{5}
$$

where, with $\Pi=\Pi_{|n|=4}$,

$$
B=B_{\mathrm d}+V,
\qquad [B_{\mathrm d},\Pi]=0,
\qquad \Pi V\Pi=(1-\Pi)V(1-\Pi)=0,
\qquad V=h^3C_3+h^4C_4.
\tag{6}
$$

The remaining within-complement couplings belong to $B_{\mathrm d}$. The $O(h^5)$ physical defect includes the omitted higher-order symbol remainder. Every matrix in (6) is Hermitian after the common normalization. Compact phase cutoffs make the displayed $C_j$ bounded on the required graph class.

For clarity, (5) does not use a gapped truncation of all oscillator levels. At each prescribed order the Taylor coefficients and homological maps send a finite oscillator source into a finite enlargement. First-order internal evolution preserves each occupation, and second-order interoccupation evolution preserves total occupation. The latter is a bounded $O(h)$ interaction after division by $h$. A finite Dyson expansion, with sufficiently many insertions to leave an $O(h^4)$ norm remainder, therefore visits only finitely many occupations. Include their complete decorations, extend the resulting finite matrix coefficients smoothly, and use larger phase cutoffs. The same Taylor remainder and compact-output domain argument as in the local comparison gives (5) on these families and an $O(h^4)$ actual propagation error. No inverse across the artificial outer boundary of that finite list is used. In particular, no estimate on an unrestricted high-occupation harmonic complement is asserted.

## Later resonance

For the symmetric selected ray the later resonances with $P=(0,0,4)$ are exactly

| Complete occupation bundle | Crossing | First possible Hamiltonian coupling |
| --- | --- | --- |
| $(1,1,1)$ | $r/s=3/2$ | $h^3$ |
| $(2,0,0)$ and $(0,2,0)$ | $r/s=2$ | $h^3$ |

The fast-factor distances from $P$ are respectively five and six. The first two coefficients therefore vanish, as already established in the asymptotic-observation note. Every decoration and both short-pair bundles remain in (6); their third- and fourth-order couplings are retained without dividing by their gaps. Other resonant histories reached in the finite enlargement, including higher-total occupations, are handled in exactly the same way.

Let $U(t,s)$ denote the finite propagator of $B$ and $U_{\mathrm d}(t,s)$ that of $B_{\mathrm d}$. On a fixed interval the interaction-picture norm of $V/h$ is $O(h^2)$. The first insertion changes the $\Pi$ block. Thus Duhamel and the even part of its Dyson series give

$$
\boxed{
\|(1-\Pi)U(t,s)\Pi\|\le Ch^2,
\qquad
\|\Pi U(t,s)\Pi-U_4(t,s)\|\le Ch^4,
}
\tag{7}
$$

where $U_4=U_{\mathrm d}|_{\Pi}$. These estimates need no stationary-phase gain and no gap between the two blocks. At a simple crossing an individual third-order transition may enjoy the sharper $h^{5/2}$ bound; that improvement is unnecessary here. A higher-total background can have greater radial acceleration than $P$ without changing (7). Returning from that background to the measured occupation-four sector still requires a second off-block insertion.

The physical source at the exit of the local equilateral neighborhood has, in the common frame,

$$
\Psi_{\mathrm{exit},h}
=\mathcal J(\varphi_{4,h}+\rho_{\mathrm s,h})+O(h^4),
\quad \Pi\varphi_{4,h}=\varphi_{4,h},
\quad (1-\Pi)\rho_{\mathrm s,h}=\rho_{\mathrm s,h},
\quad \|\rho_{\mathrm s,h}\|=O(h^3).
\tag{8}
$$

The third-order tail in (8) is present because the local source was reconstructed through order four, whereas only the first two off-total orders were removed in the common corridor frame. Its retained gauge is matched through order three. The complete $\varphi_{4,h}$ is used, including its unit-sized backgrounds; it is not replaced by the small selected $P$ component.

At the final interface a fully dressed isolated $P$ detector likewise has a common-frame expansion

$$
d_{\mathrm{reg},h}
=\mathcal J(\eta_{4,h}+\rho_{\mathrm d,h})+O(h^4),
\quad \Pi\eta_{4,h}=\eta_{4,h},
\quad (1-\Pi)\rho_{\mathrm d,h}=\rho_{\mathrm d,h},
\quad \|\rho_{\mathrm d,h}\|=O(h^3).
\tag{9}
$$

After using (5), each pairing containing just one endpoint tail in (8)--(9) has size $O(h^3)O(h^2)=O(h^5)$ by (7); the pairing of both tails is $O(h^6)$. Hence the overlap with the *complete* physical state reduces to

$$
\left\langle d_{\mathrm{reg},h},
e^{-i(t_f-t_0)\mathbb H_h/h}\Psi_{\mathrm{exit},h}\right\rangle
=\langle\eta_{4,h},U_4(t_f,t_0)\varphi_{4,h}\rangle+O(h^4).
\tag{10}
$$

This is the needed background pairing estimate. It replaces a claim that all higher-total backgrounds can be discarded by radial separation.

## Regular corridor

The corridor and the finite cutoffs in (5) can be chosen for the actual bend. Use the orthonormal Jacobi variables $x=(q,y)$ of the asymptotic-observation note. Each root length satisfies $|\nabla_x r_i|=\sqrt2$, so

$$
|\nabla_x E_n|\le\sqrt2|n|.
\tag{11}
$$

Let $N_{\max}$ bound the finite occupation list required above. Every continuous broken principal history from $(x_*,\xi_*)$ then satisfies

$$
|x(t)-x_*-t\xi_*|\le\frac{N_{\max}}{\sqrt2}t^2,
\qquad
|\xi(t)-\xi_*|\le\sqrt2N_{\max}t,
\tag{12}
$$

independently of its switching times. The accepted bent ray has

$$
a_*=a_0+O(v^{-2}),\qquad
\dot a_*=O(v^{-1}),\qquad
\dot z_*=v+O(v^{-1}).
\tag{13}
$$

Choose a fixed final $z_f$ so large that the perpendicular configuration $a=a_*$, $z=z_f$ lies in a strict binary cone and its outer fast gap exceeds all fixed interface energy windows described below. Transit to this section takes $O(v^{-1})$ for fixed $z_f$. Equation (12) puts all required histories within $O(N_{\max}v^{-2})$, with constants depending on $z_f$, of the straight segment $a=a_*$, $\sqrt3a_*\le z\le z_f$. That compact segment has positive root lengths and positive triangle deficits. Taking $v$ sufficiently large once preserves those margins and the final cone margin. Backward detector histories obey the same bound, with $N_{\max}+4$ in place of $N_{\max}$. Wavepacket widths then fit the chosen margins for small $h$.

Choose the exit section $z_0=\sqrt3a_*+\epsilon$, with fixed small $\epsilon>0$. Along the subsequent tubes,

$$
r_{12}-s\ge c_\epsilon>0,
\qquad r_{23}-s\ge c_\epsilon>0.
\tag{14}
$$

Every other neutral total-four occupation has a positive energy difference from $P$ there. For example, its energy differences are sums of $2(r_{12}-s)$ and $2(r_{23}-s)$. Thus *within occupation four* the isolated $P$ block has a uniformly positive gap from the other five levels. Construct its regular adiabatic reconstruction through order four along this tube, retaining the whole degenerate $P$ fiber and its internal transport. Its actual finite-model propagation error is $O(h^4)$. The initial column agrees with the local third-order endpoint identification up to $O(h^4)$ once their retained gauges are matched.

Consequently one can choose the unit $\eta_{4,h}$ in (9) so that

$$
\langle\eta_{4,h},U_4(t_f,t_0)\varphi_{4,h}\rangle
=C_vh^3+O(h^{7/2}).
\tag{15}
$$

At the final deep-cone section $r_i/s>2$ the $P$ column is also separated from its entire neutral complement on a small regular neighborhood: every nonzero outer-root occupation costs more than $4s$, while different child-only occupations have a fixed root gap. It therefore has a fully dressed regular realization $d_{\mathrm{reg},h}$ through order four, as used in (9). The entire occupation-four bundle need not be isolated there; other occupations in that bundle may still cross higher totals. Only the final $P$ column is given this additional endpoint dressing.

## Endpoint identity

Matching the retained endpoint gauge through third order is essential in (8), (9), and (15). If a common isometric reconstruction has expansion $j=j_0+hj_1+h^2j_2+h^3j_3+\cdots$, its cubic Gram identity is

$$
j_0^*j_3+j_1^*j_2+j_2^*j_1+j_3^*j_0=0.
\tag{16}
$$

The middle terms can pair the source $D$ and target $P$: a common virtual triangle fiber is allowed by the relevant degree counts. They are not excluded by the later principal-ray separation. Keeping the source and detector $j_3$ terms and the retained factors $\exp(h^2S_2+h^3S_3)$ makes their sum cancel as in (16). Discarding either cubic endpoint correction can change the coefficient of $h^3$.

The common frame in (5) may be constructed with a different retained gauge from the local canonical frame. On their overlap compute and retain the induced unitary through third order, applying its inverse to the coefficient. This changes no physical state or overlap. In particular the original source dressing is transported rather than silently replaced by a bare $D$ oscillator. Adding a fourth-order endpoint term changes a unit-vector overlap by only $O(h^4)$.

## Binary plateau

It remains to match the actual binary reconstruction, rather than just its leading cross-root vacuum. Denote the four maps of the Sylvester-locality theorem by $\mathcal A_i$ to distinguish them from $\mathcal J$. In one common physical boosted/Kato frame they satisfy

$$
\begin{aligned}
H\mathcal A_i-\mathcal A_iK-ih\dot{\mathcal A}_i
&=\mathcal A_{i+1}r_i+\mathcal E_i,
&\mathcal E_i&=O(h^{5-i}),\quad i=0,1,2,\\
H\mathcal A_3-\mathcal A_3K-ih\dot{\mathcal A}_3
&=O(h^2),
&r_i&=O(h^2),
\end{aligned}
\tag{17}
$$

at this fixed interface. Here $K$ remains the exact child-plus-outer operator; the powers of the fixed starting radius are absorbed in constants. The localized physical maps are the same actual maps used in the Cook theorem.

Choose their windows as follows. First fix a regular compact child phase box around $a=a_0$ and bounded child momentum, and a bounded outer fluctuation-momentum box. The regular interface $P$ column, its child virtual components, and every coefficient jet required through order four span a finite oscillator enlargement over those boxes. Choose the original *inner* retained plateau to contain every child-plus-fluctuation principal energy in this enlargement, with a strict margin. Choose the remaining nested windows as required for the three global source insertions. Then choose the starting outer separation large enough that every one of these windows lies below the outer excited gap. The moving boost removes the large central outer kinetic energy from these windows. A finite cover by sufficiently small momentum patches keeps the fluctuation ceilings fixed. The bend speed is subsequently chosen to reach this fixed interface before child collapse, as in (12)--(13), while staying in the preselected child phase box, and to satisfy the exact-child capture speed inequalities for the largest window.

This order of choices is possible because the child configuration and momenta on the interface source family stay in a fixed compact regular set as $v$ increases; $\dot a_*=O(v^{-1})$. The finite oscillator degrees in the required closure are independent of the interface outer distance and the bend speed. All parameters are then frozen before $h\downarrow0$.

These enlarged initial plateaux matter. Applying a narrow exact-child filter after dropping a virtual component may change the interface by $O(h)$, which is too large. Here the filter equals one on the whole finite retained jet closure. The different larger windows are still retained in the actual infinite-time source construction; they are not replaced by one narrow global filter.

## Actual interface jet

The maps in (17) have regular finite-source jets with actual norm remainders. This extra statement is needed to use outer-gap uniqueness; a residual identity alone would allow rapidly oscillating embeddings.

Here is a direct local proof. Make the exact coordinate, half-density, gauge, and moving-frame identification on the common regular/binary interior. For a finite oscillator source, the Taylor argument of the local comparison expands the actual differential expression through order four, with an $O(h^5)$ remainder in a fixed finite collection of semiclassical slow graph norms. At nonreal $z$, recursively construct a properly supported finite-source resolvent parametrix $P_4(z)$ with

$$
(H-z)P_4(z)w=w+O(h^5)|\operatorname{Im}z|^{-m}.
\tag{18}
$$

The leading inverse is diagonal in the finite oscillator sources. Each recursion enlarges that finite set and incurs only a finite power of $|\operatorname{Im}z|^{-1}$. Larger phase cutoffs and the compact fast realization give the actual operator-domain residual in (18). Applying the *actual* resolvent, whose norm is at most $|\operatorname{Im}z|^{-1}$, gives

$$
(H-z)^{-1}w-P_4(z)w
=O(h^5)|\operatorname{Im}z|^{-m-1}.
\tag{19}
$$

A finite-order almost-analytic integration proves the corresponding actual jets for every compact smooth spectral filter. The same proof applies to the exact child $K$ on the regular source class. External parameter derivatives are handled before integration by the differentiated local recursion and the common-form resolvent identity. They preserve the regular jet class; no factor $e^{-it/h}$ is inserted into a reconstruction coefficient.

For the Sylvester map use its actual fixed-contour representation. First expand the compact multiplier $B(H)$ in the clamped operator $\widetilde H=H+B(H)$. Construct its local parametrix and correct its remainder with the actual uniformly bounded separated resolvent $(\widetilde H-z)^{-1}$. The right multiplier $\rho(K)(z-K)^{-1}$ has its fixed contour margin. Integrating along that contour therefore gives the same finite-source jet conclusion for every Sylvester correction. Finite products and the time derivatives appearing in the defect reduction preserve it. This proves the assertion for all $\mathcal A_i$ and $r_i$ in (17), without expanding the exact child on arbitrary states. The established separated-support locality makes common-interior box replacement and physical cutoffs smaller than the required norm remainder.

## Common outer graph

Consider the outer vacuum against its excited complement, retaining the complete local child jet class. Its principal energy separation is positive by the plateau choice. Represent the range of $\mathcal A_i$ locally as a normal graph $Z_i$ over that retained space, allowing an arbitrary invertible tangential coefficient. This is a local graph in the finite-source symbol calculus, not a global inverse of an energy cutoff. The leading graph is the common outer-vacuum inclusion.

Let $\mathcal F(Z)$ denote the normal invariance defect, including the moving-frame derivative. Its linear principal operator on each finite jet is the invertible outer Sylvester map. Equation (17) implies

$$
\mathcal F(Z_i)
=(Z_{i+1}-Z_i)\widetilde r_i+O(h^{5-i}),
\qquad \widetilde r_i=O(h^2),\quad i=0,1,2,
\tag{20}
$$

and $\mathcal F(Z_3)=O(h^2)$. The first nonzero graph coefficient is therefore the same for all four maps: it solves the same order-$h$ outer-gap equation. In particular,

$$
Z_i-Z_j=O(h^2).
\tag{21}
$$

Substituting (21) into (20) gives $\mathcal F(Z_0),\mathcal F(Z_1)=O(h^4)$. Uniqueness of the graph recursion through order three now gives

$$
Z_0=Z_{\mathrm{can}}+O(h^4),
\qquad Z_1=Z_{\mathrm{can}}+O(h^4),
\tag{22}
$$

where $Z_{\mathrm{can}}$ is the regular outer adiabatic graph. The regularity established in (18)--(19) is what permits this coefficient-by-coefficient conclusion. Equivalently, the transverse part of $\mathcal A_1$ relative to the $\mathcal A_0$ range is $O(h^2)$; multiplying by $r_0=O(h^2)$ leaves only an $O(h^4)$ normal defect. Tangential $O(h)$ changes are absorbed into the retained generator and coefficient. Exact Gram normalization alone, without this transverse estimate, would not prove (22).

The fully dressed regular $P$ column at the final section lies in $Z_{\mathrm{can}}$ through the needed order. This can also be seen by first constructing the exact-child regular $P$ column and then its outer graph: both constructions solve the same full regular homological equations, with their tangential gauge identified. Child internal virtual components remain in the retained coefficient, including those of orders one, two, and three. Thus a local Gram left parametrix through order three,

$$
L_0=(\mathcal A_0^*\mathcal A_0)^{-1}\mathcal A_0^*,
\tag{23}
$$

where the inverse is understood on the inner local plateau to the prescribed order, gives a coefficient $f_{\mathrm{pre},h}=L_0d_{\mathrm{reg},h}$ with

$$
\boxed{\ \mathcal A_0f_{\mathrm{pre},h}=d_{\mathrm{reg},h}+O(h^4).\ }
\tag{24}
$$

One may implement (23) by a finite Neumann parametrix with nested cutoffs; no inverse of the globally vanishing smooth filter is taken. Its actual remainder is controlled by the finite-source lemma. Restore exact child energy, outer momentum, and compact prefilter-position cutoffs with the chosen margins. The plateau lemma and separated-support locality change (24) by only $O(h^4)$ and put the coefficient in the captured class of the binary theorem. After separate coefficient and physical normalization, (24) still holds in the form

$$
\frac{\mathcal A_0f_h}{\|\mathcal A_0f_h\|}
=d_{\mathrm{reg},h}+O(h^4),\qquad \|f_h\|=1.
\tag{25}
$$

The estimate is in actual physical norm. Its pairing error is therefore $O(h^4)$ against any normalized complete source state; no unproved smallness of a background is used at this interface replacement.

## Asymptotic detector

Apply the actual Sylvester-locality Cook theorem to this captured $f_h$. Its three source insertions, successively enlarged energy windows, exact-child propagation, localized operator graphs, and time gluing give

$$
W_ha_{\mathrm{out},h}=\mathcal A_0f_h+O(h^4),
\qquad a_{\mathrm{out},h}=f_h+O(h).
\tag{26}
$$

The adjusted coefficient, rather than the unchanged $f_h$, is used. Since the binary wave operator is isometric and its reducing channel is absolutely continuous, the normalized vector

$$
\Xi_h=\frac{W_ha_{\mathrm{out},h}}{\|a_{\mathrm{out},h}\|}
\in\mathcal H_{\mathrm{ac}}(\mathbb H_h)
\tag{27}
$$

satisfies $\Xi_h=d_{\mathrm{reg},h}+O(h^4)$ by (25)--(26). Combining this with (10) and (15) proves (1). Equation (2) follows because the absolutely continuous projector commutes with physical evolution.

Choose the local recursions and interface cutoffs covariantly. The equilateral Weyl preparation is already physical by the phase-space construction in the local-comparison note. Continuation uses the full bundles when their configuration charts overlap. At the binary end, the finitely many designated-child Weyl charts lie in disjoint strict cones and can be saturated with their existing normalization. The actual binary wave operator intertwines rotations and physical conjugation. Alternatively apply the bounded exact type-and-sign projector to (26); because its normalized right side differs from the physical $d_{\mathrm{reg},h}$ by $O(h^4)$, the projected norm is $1+O(h^4)$ and the same error survives normalization. This retains $\Lambda$, conjugation sign, and the normalized physical Weyl sector without a small projection denominator.

## Scope

The new ingredients are the off-total support argument through second order, the two-insertion $O(h^4)$ complete-state feedback bound, a compact corridor for every required finite history, and actual common-outer-graph matching of the binary map through third order. Together with the accepted local coefficient and fourth-order Cook theorem, they give a nonzero $h^3$ absolutely continuous observation for the explicitly prepared local source.

Constants may depend on the fixed bend speed, final separation, finite occupation closure, and chosen filter margins. No uniform claim is made as the child gap closes at this finite interface, as $v$ or the oscillator cutoff grows with $h^{-1}$, or as the regular flight time grows. Subsequent child collapse belongs to the exact-child binary theorem and is not treated by extending the regular oscillator expansion through it. The complete contact-to-equilateral source history, a stationary radiation matrix, asymptotic completeness, and the existence or absence of positive point spectrum remain separate questions.

## Batch 038 continuation

The [complete contact observation](complete-contact-higher-pair-observation.md) now supplies the earlier history for the unchanged normalized contact preparation. It uses a new separated-event estimate at the actual $h^{1/3}$ asymmetry width, retains the outgoing inverse-gap endpoint cancellation, and pairs the original source graph discrepancy with the backward detector. The [fifth-order binary comparison](binary-fifth-order-comparison.md) preserves its smaller $h^{25/6}$ complete-state signal. Stationary radiation injectivity is still not inferred.
