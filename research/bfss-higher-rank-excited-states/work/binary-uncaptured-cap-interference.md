# Binary uncaptured cap interference

Date: 2026-10-20. Batch: 058. Status: the actual full-cap problem is reduced further by a source-exhaustive current identity, an explicit independent incoming root, and a nonzero connected-root history of the unchanged source. A local complete-trace refinement also gives an actual $O(h^{7/2})$ global source remainder at the permitted sufficiently large fixed speed. The source-exhaustive cap is a separately specified admissible cap unless the original cap already has the stronger plateau property stated below. These results do not prove the full original product or the required signed uncaptured margin. The deductions await independent review. The unit [ENTRY](../ENTRY.md) was reread in full; the forum is closed and no partner unit is used.

The accepted input is [cap-specific transfer](binary-cap-specific-transfer.md), including its exact growing packet projection $\mathsf P_h$, original cap $\beta_h$, source coefficient $g_h$, adjoint-source diagonal $\gamma_h$, and ordered incoming map $\mathfrak A_h$. No unchanged coefficient calculation is repeated.

## Fixed target

Use $U(t)=e^{-itH/h}$, the same normalized original source $s_h$, and the exact reducing channel transform $\mathscr F_{\rm ch}$. Let $d_h=i\sqrt{h/(2\pi)}$. The existing bounded identity is

$$
[g_h,\mathfrak A_h f]=\frac ih\langle\gamma_h,f\rangle,
\qquad
\operatorname{Im}[g_h,\mathfrak A_h\beta_h]
=h^{-1}\operatorname{Re}\langle\gamma_h,\beta_h\rangle.
\tag{1}
$$

The known projection obeys

$$
\|\mathsf P_h(\gamma_h-\beta_h)\|\le Ch^5,
\qquad
\|\mathsf P_h\beta_h\|\ge ch^{14/3}.
\tag{2}
$$

The missing part is exactly

$$
\operatorname{Re}\langle(I-\mathsf P_h)\gamma_h,
(I-\mathsf P_h)\beta_h\rangle.
\tag{3}
$$

The analysis below identifies actual information which finite occupation enlargement and stationary homogeneity do not supply. It also gives a useful stronger cap choice while keeping the distinction from the original cap explicit.

## Exact cap partition

For the original scalar increasing cutoff $\chi$, write

$$
J_\chi=\frac ih[H,\chi],
\qquad
J_{\rm miss}=J_\chi-\mathcal J_{\rm cap},
\qquad
c_{0,h}=\int\eta(t)U(-t)\mathcal J_{\rm cap}U(t)s_h\,dt.
\tag{4}
$$

All cutoffs and current operators in (4) are the original ones. Differentiate $U(-t)\chi U(t)$ and integrate against the compact time cutoff. This gives the exact vector identity

$$
\boxed{
 c_{0,h}
=-\int\eta'(t)U(-t)\chi U(t)s_h\,dt
-\int\eta(t)U(-t)J_{\rm miss}U(t)s_h\,dt.
}
\tag{5}
$$

The original cap diagonal consequently has

$$
\beta_h=d_h\mathscr F_{\rm ch}\vartheta(H)c_{0,h}
+O_{L^2}(h^{11/2}).
\tag{6}
$$

The error in (6) is the actual local stationary correction already included in cap-specific transfer. Equation (5) retains both temporal transitions and every omitted current piece.

If $\eta$ has one monotone rise and one monotone fall, the first term in (5) is $(K_{\rm late}-K_{\rm early})s_h$, where

$$
K_{\rm early}=\int_{\rm rise}\eta'(t)U(-t)\chi U(t)\,dt,
\qquad
K_{\rm late}=\int_{\rm fall}-\eta'(t)U(-t)\chi U(t)\,dt.
\tag{7}
$$

For $0\le\chi\le1$, both are positive contractions. This does not make their difference positive, remove $J_{\rm miss}$, or make either operator commute with the exact channel projection. Commutation of that projection with $H$ alone is insufficient.

The vector identity $c_{0,h}=s_h+O(h^5)$ follows if the following three estimates hold in the actual current graphs:

$$
\begin{array}{ll}
\chi U(t)s_h=O(h^5),&t\text{ on the early transition},\\
(1-\chi)U(t)s_h=O(h^5),&t\text{ on the late transition},\\
J_{\rm miss}U(t)s_h=O(h^5),&t\in\operatorname{supp}\eta.
\end{array}
\tag{8}
$$

The published [local synthesis](binary-local-energy-synthesis.md#integrated-observation) uses the late plateau for the detector and bounds omitted **mixed pairings**. Those weaker statements do not imply (8) for every admissible localized cap. Thus (8) is a precise sufficient property of the original cap, not an automatic consequence of its observed current.

## Source-exhaustive cap

There is an admissible cap with (8). Its construction needs only the existing finite source history, not asymptotic completeness or a statement about its future escape.

Expand the **original filtered initial map**, with its actual order-three discrepancy, through the finite source order already used in local synthesis. On the fixed time interval,

$$
U(t)s_h=u_{{\rm fin},h}(t)+e_h(t),
\qquad
\|e_h(t)\|_{\rm current\ graph}\le Ch^5.
\tag{9}
$$

The complete finite list contains the intact $T$ branch, the measured $D$ branch, exceptional occupations, and every further history needed at this precision. On its regular corridor all accelerations are bounded by a fixed multiple of $N_{\max}$. At the chosen large fixed speed,

$$
x(t)=x_*+t\xi_*+O(N_{\max}v^{-2}),
\qquad
\dot z(t)=v+O(N_{\max}/v)>c_v>0
\tag{10}
$$

over the required flight, with fixed geometric constants absorbed in the notation. These estimates are the finite-source corridor bounds of [complete contact observation](complete-contact-higher-pair-observation.md#final-comparison).

Choose the scalar cutoff and temporal transitions so that every calculated source history lies before its early plateau and after its late plateau. Localize its current with a unity collar around the whole compact union of the finite source passages. Use the same exact physical density, conormal and chart partition. Then all three left sides of (8) vanish on $u_{{\rm fin},h}$ up to a prescribed smaller localization remainder. Equation (9) proves (8) for the exact source.

Put hats on this explicitly source-exhaustive choice. Build its outgoing locally homogeneous field by the same Fourier-and-local-inverse construction; its source remains $s_h$. The original incoming frame, coefficient $g_h$ and adjoint source $\gamma_h$ are unchanged. Equations (5)--(9) imply

$$
\boxed{
\widehat c_{0,h}=s_h+O(h^5),
\qquad
\widehat\beta_h=d_h\mathscr F_{\rm ch}s_h+O_{L^2}(h^{11/2}).
}
\tag{11}
$$

The scalar physical energy filter has an $O(h^6)$ tail on the original source and is absorbed in the displayed error. Every finite source history crosses this cap once during the chosen interval, even if it is confined on its principal surface and turns at a later time. The construction does not identify an early crossing with ultimate escape.

If the original localizer already had the unity collar in (8), all hats may be removed. Otherwise (11) concerns this newly specified admissible cap. It is not a redefinition of the original $\beta_h$.

Both caps reproduce the same exact mixed overlap for the entire controlled family of cap-specific transfer. Hence that theorem also gives

$$
\|\mathsf P_h(\widehat\beta_h-\beta_h)\|
\le Ch^{11/2}.
\tag{12}
$$

Thus their proved captured component agrees at higher precision, while no such comparison of their uncaptured components follows. For the new cap the full physical question is especially transparent: its channel coefficient is that of the unchanged original source itself, with the fixed factor $d_h$.

## Independent incoming root

A possible shortcut would infer from stationary homogeneity that the complete complementary incoming trace is an $O(h^3)$ multiple of the measured row. The actual incoming spectrum does not permit that inference.

At the symmetric incoming source point, set the tangential covectors $p_C=p_R=0$. Write the root lengths as $r_{12}=r_{23}=r=\sqrt{a^2+z^2}$ and $r_{13}=s=2a$, with $z=O(\rho)$ and $\rho=h^{5/16}$. For the principal $T=(1,1,1)$ source, take

$$
E=\frac{\nu^2}{2}+2r+s.
\tag{13}
$$

Its positive normal root is $\nu$. The physically admitted complementary $P=(0,0,4)$ has potential $4s$, and at exactly the same energy and tangential covector its positive normal root is

$$
\boxed{
k_P=\sqrt{\nu^2+2(2r+s-4s)}
=\sqrt{\nu^2-8a+O(\rho^2)}>0.
}
\tag{14}
$$

The last inequality holds at the sufficiently large fixed speed used in the actual construction. The $P004$ fiber is allowed in the same physical symmetry sector; it is the higher-pair fiber of the accepted observation. It lies outside the original collinear contact source cluster. Its fixed fiber-energy gap does not make (14) imaginary.

Bulk phase points on the two roots have different normal momenta. Restriction to the boundary retains $E$ and tangential phase, and the complete value/conormal pair retains both normal-root columns. A tangential phase projector cannot discard the $P$ column. The shrinking time gate selects the passage time, not one of these normal roots.

More explicitly, let $F_+(E)$ be a high-order complete positive-current source-cluster column, and let $T_{\rm comp}(E)$ contain the other open positive and negative normal-root columns. These are local homogeneous Cauchy columns with their actual dressing and complete conormal. Normalize their full current form, retaining all degeneracies. On the finite source phase support write

$$
\mathcal C_-\Psi_{\rm ch}
=F_+a_+ +T_{\rm comp}c_{\rm comp}+O(h^N).
\tag{15}
$$

This is a finite-order local decomposition. It does not assert that the global channel restriction makes $c_{\rm comp}$ arbitrary. It exhibits the additional row which must be controlled if one wants a restriction on the actual channel.

Keep the original order-two frame $S$, extractor $\Gamma$ and $Q=I-S\Gamma$. Set

$$
B=\Gamma F_+=I+O(h^3),
\qquad L=\Gamma T_{\rm comp}=O(h^3),
\qquad R=QF_+B^{-1}=O(h^3).
\tag{16}
$$

The identity matrix in (16) uses the common coefficient identification. Complete Green orthogonality holds between the exact source-root group and its other normal-root groups; the finite-order difference between $S$ and $F_+$ gives the displayed leakage into $\Gamma$. The inverse $B^{-1}$ is only on this source identification.

Eliminate $a_+$ using $A=\Gamma\mathcal C_-\Psi_{\rm ch}$. The actual factorization is

$$
\boxed{
Q\mathcal C_-\Psi_{\rm ch}
=RA+(QT_{\rm comp}-RL)c_{\rm comp}+O(h^N).
}
\tag{17}
$$

The first column is $O(h^3)$. The second is order one: for the independent $P$ column, $QT_P=T_P+O(h^3)$. Pairing the actual source complement of size $h^3$ with the first term gains another $h^3$, but its pairing with the independent row has no such relative gain. This is the concrete normal-root obstruction to eliminating the full uncaptured term by the local source gap alone.

A bulk normal-momentum cutoff, or a full source-root Cauchy projector, would remove $T_{\rm comp}$ on the projected detector leg. That is a new projection of the observable. It does not prove (17) without its second term for the original full channel row.

## Nonzero connected history

There is also a quantitatively nonzero actual regular history outside every local outer-vacuum binary family. It is larger than the selected $P004$ wave.

The unchanged matched contact source has

$$
D220=A_Dh^{7/6}f_{D,h}+O(h^{19/16}),
\qquad \|f_{D,h}\|=1+O(h^{1/2}),
\tag{18}
$$

along with the unit-sized intact $T111$ branch and exceptional $A400,B040$ components of size $O(h^{21/16})$. The coefficient $A_D$ is nonzero. Keep the same normalized even selection of the squeezed tangential momentum profile as in complete contact observation.

On each correct chronological lobe, the accepted nonzero two-switch coefficient is a product through $M202$ or $M022$. Therefore the first matrix applied to the actual incoming $D$ polarization is nonzero on at least one lobe. If it vanished on both physical partners, their selected second-switch product would vanish as well, contrary to $C_v\ne0$.

The first simple pair crossing contributes

$$
-i e^{i\pi/4}\sqrt{\frac{2\pi}{\alpha}}\,
 h^{3/2}B_{MD},
\tag{19}
$$

with the actual internal transports and switching canonical map understood. On a closed subinterval of a lobe where the tensor is nonzero, the finite-source stationary expansion and (18) therefore give a matched emitted packet with

$$
\boxed{
\|m_h\|=c_Mh^{8/3}+o(h^{8/3}),
\qquad c_M>0,
\qquad m_h\text{ in }M202\text{ or }M022.
}
\tag{20}
$$

It can be observed just after the first crossing, or carried to a fixed later regular section with the same finite matched propagation. It is a genuinely emitted component, not the virtual $M$ part of the initial dressing.

The leading error powers are controlled without computing a new tensor. The contact error in (18) followed by one pair crossing gives $h^{43/16}=o(h^{8/3})$. The squeezed single-crossing expansion has a positive relative power of $h$. Exceptional $A/B$ incidence followed by a pair crossing gives at most $h^{45/16}$. The matched direct $T$--$M$ energy difference is the nonzero long-root length, so its residual cross-total source is at most $O(h^3)$ after the nonresonant endpoint matching. The original physical preparation discrepancy is $O(h^3)$ and the retained physical propagation error is smaller. Further fixed-time pair interactions change (20) only at higher order. All physical Weyl partners and the original type/sign projection remain.

The support distinction can be read from the occupation graph. A single occupied root has an outer-vacuum partition, while two roots joining all three centers cross every nontrivial binary partition:

| Occupation | Local outer-vacuum binary partition |
| --- | --- |
| $A400$ | $12\mid3$ |
| $B040$ | $23\mid1$ |
| $P004$ | $13\mid2$ |
| $D220,M202,M022,T111$ | None |

For example, in the coordinates $a=|\mathbf A|$, $m=|\mathbf M|$ of [reverse binary geometry](stationary-reverse-binary-geometry.md),

$$
V_D=2(r_{12}+r_{23})\ge4a,
\qquad V_D\ge4m,
\qquad
V_T=r_{12}+r_{23}+2a\ge2m+2a.
\tag{21}
$$

The corresponding bounds for $M202$ and $M022$ follow after permuting the designated child. Their fixed-energy principal sublevels are bounded in all relative positions and momenta. Enlarging exact child-energy windows or taking all three binary partitions does not turn these connected-root rows into an outer vacuum. Their later interaction must be analyzed before the terminal captured-source theorem can be applied.

In particular, (20) is not a lower bound on $\|(I-\mathsf P_h)\beta_h\|$. A physical regular component may have an unknown exact channel projection after subsequent evolution. The actual quantity is

$$
(I-\mathsf P_h)\beta_h
=d_h\mathscr F_{\rm ch}U(-t_f)(I-P_{J,h})y_h
+O_{L^2}(h^{11/2}),
\tag{22}
$$

with the physical prepared projection and actual cap vector of cap-specific transfer. Controlling $P_{\rm ch}(I-P_{J,h})y_h$ is stronger than listing its local occupations.

## Later regular limitation

The intact $T$ branch has a possible direct transition to $P004$ at $r/s=3/2$. Its first allowed Hamiltonian order is three, giving a possible emitted size $h^{5/2}$. Its tensor has not been computed. Its actual outgoing radial momentum differs from the selected two-switch wave by

$$
\frac{a_0}{v}
\left[2\operatorname{arsinh}\sqrt3-\operatorname{arsinh}(2\sqrt2)
+6\sqrt2-4\sqrt3\right]+O(v^{-3}),
\tag{23}
$$

which is positive at fixed large $v$. It lies outside the original captured box. This is a concrete additional candidate for an enlarged capture family, but an allowed order and a distinct phase do not establish a nonzero coefficient.

The unbroken connected surfaces also cannot be followed indefinitely with the existing regular oscillator proof. On the symmetric $T$ ray,

$$
a''=-\frac a{\sqrt{a^2+z^2}}-1\le-1,
\qquad z''=-3\frac z{\sqrt{a^2+z^2}}.
\tag{24}
$$

With $a(0)=a_0$, $a'(0)=0$ and $z'(0)=v$, the first inequality forces $a=0$ by $t\le\sqrt{2a_0}$. For large fixed $v$, $z(t)\ge vt-3t^2/2>0$ up to that event, so it is a child collision. On the central $D$ ray,

$$
a''=-2\frac a{\sqrt{a^2+z^2}}<0\qquad(a>0).
\tag{25}
$$

After any positive regular time its negative radial velocity and concavity likewise force a finite-time child collision. The finite-width quantum source may resolve or redistribute around this central event. Equations (24)--(25) require an exact child or a new uniform collision analysis; they do not justify continuation of a fixed regular occupation column through the collision.

Bounded principal sublevels and these collisions are not a proof of a return to the original incoming source, nor of a nonzero quantum return amplitude. They explain concretely where extending the current finite regular argument would need new input.

## Local complete-trace refinement

There is a stronger norm estimate for the **actual** incoming complementary source than the generic ordered-diagonal inequality alone provides. It retains the independent roots in (17), and therefore does not contradict that obstruction.

Use the decomposition from [incoming complement transfer](binary-incoming-complement-transfer.md#actual-source-complement),

$$
e_{0,h}=e_{{\rm src},h}+e_{{\rm rem},h},
\qquad
\|e_{{\rm src},h}\|_{\mathcal X_h}\le Ch^3,
\qquad
\|e_{{\rm rem},h}\|_{\mathcal X_h}\le Ch^{11/2}.
\tag{26}
$$

Its first term has the finite actual boundary jets of the original source, each bounded by $Ch^3$ in the normalized source seminorm, and a prescribed smaller actual graph remainder. Its inverse temporal transform is localized to the source passage of width $\rho$ up to the already controlled projector tail. The sum of the finite jet bounds, rather than the norm of a possibly cancelling representation, is used below.

Fix this finite source closure first. Choose the original sufficiently large fixed speed, as permitted in the source construction, above its potential and tangential-energy ceiling. On a sufficiently small phase plateau all normal roots generated by these finite jets then obey

$$
k_j(E,y,\eta)^2
=\nu^2+2\bigl(V_T-V_j\bigr)+O(\text{phase width})
\ge k_*^2>0.
\tag{27}
$$

This is a condition on a finite list at a fixed speed, not a uniform assertion over all oscillator occupations. It is compatible with the existing order of choices in the high-speed corridor. If a separately fixed numerical source speed has not been checked against this finite ceiling, the refinement must be read with (27) as its additional hypothesis; no speed is changed as a function of $h$.

Retain the entire coupled normal system on this finite closure. Split its positive and negative normal blocks by their sum gap, and retain every internal crossing inside a block. The complete value/conormal columns decompose arbitrary boundary data into these two flux-normalized blocks with uniformly bounded inverse. Each block propagates locally by the actual one-way Poisson equation. Its time-to-normal-momentum coarea and physical half-density make the adjoint map from $L^2(dt\,d\Sigma)$ to physical $L^2$ an operator of order zero. Equivalently, the corresponding finite-source localized trace obeys

$$
\left\|Z_{{\rm src},h}\mathcal C_-\phi(H)U(t)f
\right\|_{L^2(|t|\le b\rho;\Sigma)}
\le C\|f\|.
\tag{28}
$$

For clarity, one may prove the adjoint form of (28) directly on each finite boundary jet. Local Poisson propagation has a canonical graph because the normal velocity is separated from zero. The normal coarea factor is its inverse square root. The two signs contribute the sum of their absolute flux norms; no sign cancellation is used to bound the norm. Internal degeneracies are handled by the coupled flux form. The finite-source physical parametrix transfers this to the exact Hamiltonian, with the higher-order remainder controlled by the already available generic trace estimate. Thus no extra regularity of an arbitrary tested global detector is assumed.

There is no shrinking-section loss. Under $q=\rho Q$ and $t=\rho\tau$, the semiclassical parameter is $h/\rho$. The physical trace half-density supplies $\rho^{-1/2}$ and the time norm supplies $\rho^{1/2}$. They cancel. The source geometry and complete conormal are retained under this rescaling.

Only the finite jets satisfying (27) use this no-loss estimate. Outside-closure and exact high-fast tails stay in their actual small graph remainders and use the generic bound. They are not declared absent. A finite closed or glancing root cannot be inserted into the argument without a separate estimate; the high-speed finite-closure choice in (27) is what avoids that issue.

Let $T_h=\mathcal C_-\phi(H)$ and write $\check e_{{\rm src},h}$ for the inverse semiclassical temporal transform. The exact ordered-synthesis normalization is

$$
ih\,\mathfrak d_{\rm ch}[T_h^*J_-e_{{\rm src},h}]
=d_h\mathscr F_{\rm ch}
\int U(-t)T_h^*J_-\check e_{{\rm src},h}(t)\,dt.
\tag{29}
$$

Duality in (28), applied to its finite jet representation, proves

$$
\boxed{
\left\|ih\,\mathfrak d_{\rm ch}
[T_h^*J_-e_{{\rm src},h}]\right\|
\le Ch^{7/2}.
}
\tag{30}
$$

The temporal tail uses the old pointwise $h^{-1/2}$ filtered trace and its controlled $L^1_t$ tail. The other source and local-correction terms remain higher order under the old ordered graph estimate. In particular the incoming correction has complete-trace graph size $h^{171/32}$, and the two generic $h^{-1/2}$ losses are canceled by the factor $h$ in its adjoint source.

The source-exhaustive **incoming** current gives the exact source vector, up to that higher-order correction. This uses the source on both temporal plateaus; no localization property of the tested channel packet is needed. Combining it with the exact reference/complement decomposition yields

$$
\boxed{
\left\|\gamma_h-d_h\mathscr F_{\rm ch}s_h\right\|
\le Ch^{7/2},
\qquad
\|\gamma_h-\widehat\beta_h\|\le Ch^{7/2}.
}
\tag{31}
$$

The first estimate concerns the original source and incoming coefficient. The second uses the separately specified cap (11), or the original cap when (8) holds. For a general original cap, the precise relation instead is

$$
\gamma_h-\beta_h
=d_h\mathscr F_{\rm ch}\bigl(s_h-\vartheta(H)c_{0,h}\bigr)
+O_{L^2}(h^{7/2}).
\tag{32}
$$

This separates the actual incoming finite-source error from the original cap's possibly incomplete physical passage.

## Resulting quantitative threshold

For the source-exhaustive cap, put $\widehat r_h=\gamma_h-\widehat\beta_h$ and $\widehat\beta_{U,h}=(I-\mathsf P_h)\widehat\beta_h$. Equation (31) gives the genuine global lower bound

$$
\begin{aligned}
\operatorname{Re}\langle(I-\mathsf P_h)\gamma_h,
\widehat\beta_{U,h}\rangle
&\ge\|\widehat\beta_{U,h}\|^2
-Ch^{7/2}\|\widehat\beta_{U,h}\|\\
&\ge-C' h^7.
\end{aligned}
\tag{33}
$$

This is still insufficient for the desired margin: the known positive captured square is only bounded below at order $h^{28/3}$, and $h^7$ is larger.

For the full source-exhaustive cap, the same estimate gives a useful threshold:

$$
\operatorname{Im}[g_h,\mathfrak A_h\widehat\beta_h]
\ge h^{-1}\|\widehat\beta_h\|
\bigl(\|\widehat\beta_h\|-Ch^{7/2}\bigr).
\tag{34}
$$

Consequently an actual source leakage bound

$$
\boxed{
\|P_{\rm ch}s_h\|\gg h^3
}
\tag{35}
$$

would make the full ordered product positive. The established lower bound $ch^{25/6}$ does not meet this threshold. Conversely, a nonpositive full product in (34) forces $\|P_{\rm ch}s_h\|=O(h^3)$. This narrows the possible cancellation regime without asserting its absence.

For example, a proved outgoing observation of size $h^\mu$ with $\mu<3$ would give a positive full product of order at least $h^{2\mu}$ for this cap. The actual connected packet (20) has amplitude $h^{8/3}$, so controlling its later conversion and escape without another small transition factor would suffice. A nonzero isolated late $T\to P$ coefficient of the possible order $h^{5/2}$ would also suffice. Neither required additional fact is proved here. These are concrete next targets supplied by the new threshold, not conclusions drawn from an allowed coupling order.

## Scope

For the original cap, the required signed condition (3) remains open. For the explicitly source-exhaustive cap, (11) removes the cap partition ambiguity, and the finite complete-trace argument gives the global $h^{7/2}$ remainder (31) and the leakage threshold (35). The independent open normal root in (14)--(17) shows why local stationarity alone cannot make that error relative to an arbitrarily small measured row. The nonzero $h^{8/3}$ history in (20) shows why adding all local binary vacuum columns does not exhaust the finite physical source.

Neither result is a generic countermodel. Both use actual physical occupation support, the chosen high-speed source, and the accepted nonzero transition product. No value or sign is assigned to an uncomputed later-return coefficient. All projections remain packet projections; none is promoted to an energy-reducing projection, a prescribed-energy matrix, or coverage of the exact matching kernel.

Only this new note was created. No previous coefficient certificate or unchanged test was rerun.
