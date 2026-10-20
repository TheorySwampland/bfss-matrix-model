# Binary late triangle transfer

Date: 2026-10-20. Batch: 059. Status: a new exact selection result for the original source on its symmetric late triangle ray, together with a conditional propagation and capture statement. The complete third-order row into the previously selected all-bosonic, trace-free $P004$ coefficient vanishes after the actual internal $T111$ transport. Both a bare bosonic calculation and a calculation with a real rather than null polarization would give false nonzero answers. The full decorated $P004$ tensor and the transverse jet of the selected row remain uncomputed. No stronger leakage or positive full matching product is established. The deductions await independent review. The unit [ENTRY](../ENTRY.md) was reread in full; no forum, partner unit, or unchanged certificate was used.

## Scope

The source, fixed physical type, full Cartan module, squeezed profile and speed convention are those of [complete contact observation](complete-contact-higher-pair-observation.md). The new target is the first late direct crossing of its intact triangle component, rather than the earlier double-short emission. The relevant current threshold is [the source-exhaustive cap result](binary-uncaptured-cap-interference.md): a proved channel norm larger than $h^3$ would suffice there.

The result concerns the same normalized coefficient

$$
p=\frac{(B_{13,z}^{\dagger}B_{31,u}^{\dagger})^2
-(B_{13,u}^{\dagger}B_{31,z}^{\dagger})^2}{2\sqrt2}
\Omega\otimes c_4,
\qquad z\cdot z=0,\quad \overline z\cdot z=1,\quad z\perp u,
\tag{1}
$$

used in [complete equilateral transfer](complete-equilateral-transfer.md). The in-plane vector $u$ is transported horizontally on each root, and $c_4$ is the original four-factor Cartan highest coefficient. The scalar products below use the physical angular Gram; no Cartan expectation is substituted for the retained Cartan operator.

Let $u_{T,v}$ be the original normalized triangle coefficient transported by its exact internal equation along the symmetric principal $T$ ray to the late crossing. In the common canonical reconstruction convention, the new conclusion is

$$
\boxed{\langle p,b_{3,PT}u_{T,v}\rangle=0.}
\tag{2}
$$

This holds for the central symmetric family, with its actual fixed sufficiently large $v$. It does not assert $b_{3,PT}u_{T,v}=0$ in the whole decorated target. Nor does it assert that the finite squeezed packet has zero overlap with every detector continuing $p$: a transverse derivative of (2) has not been calculated.

## Late crossing

Write $a$ for the outer half-spacing and $z_b$ for the middle-center bend. On the symmetric ray,

$$
s=2a,\qquad r=\sqrt{a^2+z_b^2},\qquad
V_T=2r+s,\qquad V_P=4s,\qquad
\Delta=V_P-V_T=6a-2r.
\tag{3}
$$

The first allowed direct $T111\to P004$ resonance is $r=3a$, or $r/s=3/2$. The intact principal triangle dynamics satisfies

$$
\ddot a=-a/r-1,\qquad
\ddot z_b=-3z_b/r,\qquad
(a,z_b,\dot a,\dot z_b)(0)=(a_0,0,0,v).
\tag{4}
$$

For sufficiently large fixed $v$, its crossing time and slope are

$$
t_\ell=\frac{2\sqrt2a_0}{v}+O(v^{-3}),\qquad
\beta_\ell=H_T\Delta
=-\frac{4\sqrt2}{3}v+O(v^{-1})<0.
\tag{5}
$$

The same fixed speed may be chosen after the finite phase and graph closure required by the preceding cap argument. Neither $v$ nor a child window depends on $h$.

The normal-form occupation distance is five:

$$
(1,1,1)\longrightarrow(0,0,4),\qquad
|\Delta N_{12}|+|\Delta N_{23}|+|\Delta N_{13}|=5.
\tag{6}
$$

Consequently a contributing minimal row annihilates the two short-root quanta and creates three long-root quanta. The original long-root quantum is a spectator. Removing and replacing it would need at least seven external factors. First and second Hamiltonian orders do not have the required row. The order-three candidate must include all canonical virtual, spin, Gauss, connection and slow Weyl terms; an allowed occupation change alone does not evaluate it.

## Exact transported source

The splitting tensor of [actual double-short overlap](actual-double-short-overlap.md) contains both

$$
K_\pm z=a_0^{-3/2}
\left(u\otimes z+z\otimes u
-\frac12\gamma(u)\gamma(z)\big|_{S_\pm}\right).
\tag{7}
$$

Its fermionic term is essential in the present calculation.

Use the common exterior realization in that note. For a real family vector $w$, put

$$
P(w)=\frac{
f^\dagger(w,1)f^\dagger(w,2)
+f^\dagger(w,3)f^\dagger(w,4)}{\sqrt2}.
\tag{8}
$$

Let $R=(e_{\mathrm{short},1}-e_{\mathrm{short},2})/\sqrt2$ and $L=e_{\mathrm{long}}$. The two active family systems are $(R,C_+,E_-,L)$ and $(R,C_-,E_+,L)$. All inactive families remain at their original highest vectors. The complete transported source has the exact form

$$
\begin{aligned}
w_+&=(x_R,x_C,x_E,x_L),&
w_-&=(x_R,-x_C,x_E,-x_L),\\
u_{T,v}&=\frac{-P(w_+)+P(w_-)}{\sqrt2}\Omega,&
(x_R,x_C,x_E,x_L)(0)&=(-1,0,0,0).
\end{aligned}
\tag{9}
$$

The two terms in (9) occupy the two distinct triangle orientations. Their signs include the negative-root Pin identification; they are not two vectors in one triangle fiber.

Put $\theta=\arctan(z_b/a)$, $c=\cos(\theta/2)$ and $d=\sin(\theta/2)$. Direct restriction of the complete internal Yukawa equation gives the real skew system

$$
\begin{aligned}
\dot x_R&=\frac{\sqrt3c}{\sqrt r}x_C+
                 \frac d{\sqrt r}x_E,\\
\dot x_C&=-\frac{\sqrt3c}{\sqrt r}x_R,\\
\dot x_E&=-\frac d{\sqrt r}x_R+\frac{x_L}{\sqrt a},\\
\dot x_L&=-\frac{x_E}{\sqrt a}.
\end{aligned}
\tag{10}
$$

This retains the full source Clifford transport; it is not transport of its bosonic part alone. At the late crossing,

$$
\begin{aligned}
x_C&=\frac{2\sqrt{3a_0}}v+O(v^{-3}),&
x_E&=\frac{2\sqrt{a_0}(\sqrt2-1)}v+O(v^{-3}),\\
x_L&=-\frac{a_0}{v^2}\left(\frac{20}{3}-4\sqrt2\right)+O(v^{-4}),&
x_R&=-1+\frac{a_0[6+2(\sqrt2-1)^2]}{v^2}+O(v^{-4}).
\end{aligned}
\tag{11}
$$

Only the exact decomposition (9), rather than these asymptotic coefficients, is needed for (2). Projection onto the original Cartan column gives

$$
\Pi_{c_4}u_{T,v}
=\frac{-P(x_RR+x_LL)+P(x_RR-x_LL)}{\sqrt2}\Omega.
\tag{12}
$$

Again the two displayed summands belong to distinct orientations. Thus the tested source is the sum of its $RR$, $RL$ and $LL$ terms. The $RR$ term is the original short split, including its $BB$ and $FF$ pieces. The $RL$ term has one long fast fermion and one short fast fermion. The $LL$ term is the purely bosonic coefficient $z_{\rm short,1}z_{\rm short,2}u_{\rm long}$.

## Static quintic coefficient

Here the calculation uses the fixed-$e$ slice, its positive scalar oscillator frames, and the same off-energy-only canonical convention as [equilateral pair transfer](equilateral-pair-transfer.md). Set $s=1$, $a=1/2$ and $z_b=\sqrt2$ during the finite coefficient calculation. Homogeneity restores a factor $s^{-7/2}$ to every quintic coefficient.

Let $H_1$ be the purely fast cubic term, including bosonic and three-root fermionic terms, and let $H_2$ include the quartic potential and the complete fast Gauss square. The cubic occupation gaps are nonzero at this shape. Set

$$
[H_0,S_1]=-H_1,\qquad
\mathcal B_3^{\rm stat}
=[H_2,S_1]+\frac13[[H_1,S_1],S_1].
\tag{13}
$$

Only the maximal, normally ordered fast degree five is extracted in (13). Each fast bracket uses one contraction. Subsequent off-energy elimination does not change this resonant selected degree-five row. The sourcewise exclusions in the next section supply the terms not contained in (13).

For the $RR$ source, each of the two bosonic short-root orders gives the following coefficient of the three creation and two annihilation monomial:

| Source order | $[H_2,S_1]$ | Triple term in (13) | Sum |
| --- | ---: | ---: | ---: |
| $u_{12}z_{23}$ | $-11/6$ | $4/3$ | $-1/2$ |
| $z_{12}u_{23}$ | $-11/6$ | $4/3$ | $-1/2$ |
| Original short $FF$ coefficient | $-1/3$ | $4/3$ | $1$ |
| Complete short split | $-4$ | $4$ | $0$ |

The last two rows have already contracted the short source tensor, in the same raw external-monomial normalization as the sum of the first two rows. Common oscillator factorials and the source normalization multiply the zero.

The exact full calculation is preserved in [the static coefficient note](late-triangle-static-quintic.md) and [its field-arithmetic certificate](late-triangle-static-quintic.py). It includes all eight transverse bosonic modes and the fast spin modules. Its coefficients are built directly in $\mathbb Q(i,\sqrt2,\sqrt3)$. In particular, a normal product $A_{12,F}A_{23,F}$ acting on the ordered state $F_{12}^\dagger F_{23}^\dagger\Omega$ contributes an additional minus sign. Omitting that sign would reverse the physical cancellation.

The independent [bosonic certificate](binary_late_triangle_bosonic.py), with its [successful new-run record](binary-late-triangle-bosonic.txt), gives the first two rows and the new $LL$ contraction. For $LL$ one must use the complex null $z$, not a single real transverse direction. With $z=(f+ig)/\sqrt2$, it obtains

$$
\boxed{
\langle LL\text{ row},[H_2,S_1]\rangle=\frac83,\qquad
\left\langle LL\text{ row},
\frac13[[H_1,S_1],S_1]\right\rangle=-\frac83.}
\tag{14}
$$

The sum is zero. A single real polarization instead gives the nonzero coefficient $1/12$; that value is a trace contribution and is not the physical null row. The certificate performs the complex projection before asserting (14).

For this purely bosonic degree-five row, a fast-fermion loop cannot add a missing term. Removing all fermions from two Yukawa vertices would use two contractions between those same two vertices; the third cubic vertex would be disconnected. The maximal term of the nested bracket is a connected two-edge contraction tree. The quartic–cubic bracket has the corresponding one-edge restriction. Modes perpendicular to the external $u,f,g$ span similarly cannot survive such a tree without an unwanted external polarization.

Finally, the $RL$ term has an original long fermion. An all-bosonic target must remove it as well as the two short quanta, then create four long quanta. Its minimum external degree is seven, so

$$
\langle p,\mathcal B_3^{\rm stat}(RR)\rangle
=\langle p,\mathcal B_3^{\rm stat}(RL)\rangle
=\langle p,\mathcal B_3^{\rm stat}(LL)\rangle=0.
\tag{15}
$$

## Remaining third-order term

The exact fixed-slice Hamiltonian acquires further cubic-order terms after oscillator trivialization. These cannot be omitted on the ground that the bare potential stops at quartic order.

For the degree count, write the first coefficient schematically as $F_3+F_2\eta+D_2(\xi)$, where $\eta$ is a Cartan Clifford generator. Retaining a Cartan factor in an ordinary even commutator forces a fast contraction. A Cartan contraction can avoid that loss, but at total fast degree five it removes the only two Cartan factors. Terms with an uncontracted Cartan factor have fast degree at most four and cannot realize (6). The maximal slow Moyal term uses $\partial_\xi D_2$; the cubic fast and Cartan–root coefficients are independent of $\xi$. Thus the selected maximal-degree operator is Cartan-scalar, and (12) is the complete source projection relevant to (1).

Two Cartan–root insertions can nevertheless contribute to a Cartan-scalar maximal coefficient. Their exclusion here is sourcewise; it is not a universal assertion that every such operator is a scalar trace:

* On $RR$, the two additional bosons must be on the long root. The remaining cubic merges the original short vector into a long $z$. Together with the original long $z$, this leaves a $z$ on both long orientations, orthogonal to both terms of (1).
* On $LL$, the remaining cubic would merge the short highest vector $z\otimes z$, of first weight two, into one boson, whose first weight is at most one. That coefficient vanishes.
* On $RL$, a raw seven-leg word would have to use every leg externally. A Cartan–root operation removing its short fermion creates an unwanted short boson. A contraction repairing that boson reduces the external degree and again cannot remove the original long fermion.

The mixed Gauss term $F_3\eta$ paired with a rootwise $F_2\eta$ has a separate direct exclusion. Contracting their Cartan factors leaves all five fast legs external. The triangular three-leg factor changes each root by at most one, so the additional rootwise change must create a pair on $13$. A Cartan–root pair creator includes a fast fermion, incompatible with the all-bosonic target. Putting the rootwise factor on a short root would require annihilating two quanta there, while each incoming short root has only one. A fast contraction would lower the degree below five.

The connection and slow Weyl terms have a different exclusion. Their maximal degree-five part has a triangular cubic and an additional quadratic pair. The root change in (6) forces that pair onto root $13$. On the aligned long root the oscillator quadratic form and its first derivative are scalar in the transverse polarization. Its bosonic pair creator is proportional to

$$
Q_{13}^{\dagger}=\sum_jB_{13,j}^{\dagger}B_{31,j}^{\dagger}.
\tag{16}
$$

The direct third-order Gauss–frame term leaves this factor uncontracted: the aligned longitudinal linear momentum is zero. The relevant quartic–cubic fast brackets leave the same factor, and the maximal slow Moyal term differentiates the momentum-linear quadratic connection. Its degree-five part again contains (16). Occupation-number factors from derivatives of $H_f$ do not change polarization or occupation support: a triangle-supported term still changes long occupation by at most one, and a term supplying the additional pair again retains (16). Fermionic pair creation cannot reach the all-bosonic target.

Neither term of (1) contains (16) as a subpair: its two long orientations have orthogonal $z$ and $u$ polarizations. This proves the geometric exclusion for both the original long-$z$ spectator and the transported long-$u$ spectator. The $RL$ degree obstruction remains unchanged. Combining these exclusions with (15) proves (2).

## Conditional propagation

The following implication retains a useful consequence of the geometry, without assigning a nonzero value to an uncomputed row. Suppose the complete decorated tensor on the original transported source obeyed

$$
\kappa_v:=\|b_{3,PT}u_{T,v}\|>0.
\tag{17}
$$

This is the ordinary physical norm for one normalized angular column. An unnormalized Hilbert–Schmidt norm would require the corresponding angular-dimension factor.

A fixed small phase box about (5) has a unique crossing. The matched one-switch operator has the form

$$
\mathscr T_{PT,h}Q_h
=h^{5/2}\mathcal F_{\ell,h}+O_{2\to2}(h^{7/2}),\qquad
\sigma(\mathcal F_{\ell,h})
=-i e^{-i\pi/4}
\sqrt{\frac{2\pi}{|\beta_\ell|}}\,b_{3,PT}.
\tag{18}
$$

The exact switched action and its unitary half-density must be retained. Since (18) is an operator statement on the fixed box, it accepts the original position width $h^{2/3}$ and momentum width $h^{1/3}$ without replacing that packet by a coherent Gaussian or losing derivatives of its squeezed factor. Its odd Hermite factor and normal radial Gaussian remain the original ones; the derivative profile of the emitted $D$ branch is not used.

The intact $T$ reference differs from the original contact output by a sufficient coarse bound

$$
O(\rho^2+h/\rho+\sqrt h\,\rho)=O(h^{5/8}),
\qquad \rho=h^{5/16}.
\tag{19}
$$

After (18), this contributes $O(h^{25/8})$. Common physical reconstruction is essential: an $O(h)$ virtual $M$ component propagated independently would produce a spurious early contribution, and a bare second-order $P$ component also cannot be treated as an emitted wave. The original second-order map and the higher matched map differ by $O(h^3)$ on this source, which is already below the hypothetical $h^{5/2}$ signal.

The other finite histories admit the following sufficient bounds at the late target:

| History | Bound |
| --- | ---: |
| Original $D220=O(h^{7/6})$ | $O(h^{19/6})$ |
| $D$ contact remainder $O(h^{19/16})$ | $O(h^{51/16})$ |
| $A400,B040=O(h^{21/16})$ | $O(h^{53/16})$ |
| Regular $T\to M\to P$ | $O(h^3)$ |
| Regular $T\to A/B,D\to P$ | $O(h^4)$ |
| Other later single-root resonance, followed by conversion to $P004$ | $O(h^{9/2})$ |
| Matched endpoint and original reconstruction remainder | $O(h^3)$ |

For the first three rows, the source-to-$P$ occupation distance is eight. A fixed-time transition costs at least one third-order vertex or two second-order vertices, hence at least $h^2$ in propagation. Total occupation three contains only the triangle level, so all unit-sized internal evolution is already in $u_{T,v}$. Coherent virtual words collapsing into the same late event belong in $b_{3,PT}$ and must not be counted again as independent backgrounds.

The old final time remains available. Its strict binary section has $r_i/s>2$, while (5) occurs at $r/s=3/2$. Thus

$$
t_f-t_\ell
=\frac{z_f-2\sqrt2a_0}{v}+O(v^{-3})>c_v>0.
\tag{20}
$$

Fix the new late target box after choosing $v$, so that its hitting-time variation is smaller than this margin. The larger existing child and outer plateaux contain it, although the old narrow selected target box need not. At the interface,

$$
a=a_0+O(v^{-2}),\qquad
p_a=O(v^{-1}),\qquad
\dot z_b=v-\frac{6a_0}{v}+O(v^{-3}).
\tag{21}
$$

The same exact channel map $W$ and the full four-history terminal completion therefore apply. They would give, under (17), a normalized actual channel detector with

$$
\langle\Xi_{\ell,h},U(t_f)s_h\rangle
=h^{5/2}c_{\ell,h}+O(h^3),\qquad
c_{\ell,h}\longrightarrow
\sqrt{\frac{2\pi}{|\beta_\ell|}}\kappa_v>0.
\tag{22}
$$

Freezing the central coefficient gives an $O(h^{17/6})$ remainder because of the original $h^{1/3}$ phase width. No source or profile has been renormalized on a smaller phase set.

For a cap containing this late-passage plateau, the current normalization would be

$$
\langle\alpha_{\ell,h},\beta_{\rm cap,h}\rangle
=i\sqrt{\frac h{2\pi}}\,
\langle\Xi_{\ell,h},U(t_f)s_h\rangle+O(h^{11/2}).
\tag{23}
$$

The explicitly source-exhaustive cap of the preceding note has this plateau. Equations (17)–(23), together with its actual $O(h^{7/2})$ adjoint remainder, would imply

$$
\|P_{\rm ch}s_h\|\ge ch^{5/2},\qquad
\|\widehat\beta_h\|\ge ch^3,\qquad
\operatorname{Im}[g_h,\mathfrak A_h\widehat\beta_h]\ge ch^5.
\tag{24}
$$

The hat cannot be removed from a general original cap without verifying its late-passage plateau. More importantly, (17) is not proved by the present calculation.

## Remaining target

The exact result (2) removes the $h^{5/2}$ central coefficient in the tested row. Smoothness and the original phase concentration give only an upper bound of order $h^{17/6}$ for its first possible transverse variation, together with the $O(h^3)$ history remainder. Its derivative may itself vanish; no value is assigned to it.

Other $P004$ decorations can pair with the actual transported source's changed Cartan components. A Cartan-scalar operator preserves those components rather than removing them. Thus (2) does not make the full triangle source dark, and the exact four-family transport remains usable for a subsequent complete target calculation.

The new exact arithmetic, the sourcewise geometric exclusions, and the conditional capture implication are the completed scope of this batch. No prescribed-energy statement, exact matching-kernel coverage, or full positive product is inferred.
