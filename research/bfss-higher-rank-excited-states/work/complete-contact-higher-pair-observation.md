# Complete contact higher-pair observation

Date: 2026-10-14. Batch: 038. Status: a new coherent continuation of the specified normalized contact preparation, with its original filtered reconstruction and shrinking endpoint rotation retained. The derivation below gives a nonzero higher-pair absolutely continuous observation of the complete prepared state. It awaits independent review. The unit [ENTRY](../ENTRY.md) was read in full. No unchanged coefficient certificate was rerun.

The starting preparation is exactly the one in [fixed-type crossing packet](fixed-type-crossing-packet.md), not a newly chosen canonical $D$ source. The accepted internal coefficients are [actual double-short overlap](actual-double-short-overlap.md), [planar double-pair transport](planar-double-pair-transport.md), and [complete equilateral transfer](complete-equilateral-transfer.md). The final comparison uses the new [fifth-order binary construction](binary-fifth-order-comparison.md).

## Result

Let $\Psi_{T,h}^{\mathrm{orig}}$ be a normalized column of the physical multiplet in the fixed-type contact construction. It has ordinary type $\Lambda=(6,6,6,0)$ and physical conjugation sign $-1$. Keep its squeezed tangential envelope, normal momentum shell, exact second-order filtered reconstruction, and endpoint factor $T_\rho=\exp(hS_\rho)$, with

$$
\rho=h^{5/16},\qquad \sigma_h=h^{2/3},\qquad
\chi=\frac32,\qquad
\kappa=\frac{3\nu^2}{2a_0},\qquad
c_1=3^{1/6}\Gamma(2/3),\qquad b_Y=\frac{\sqrt{24}}{a_0^2}.
\tag{1}
$$

Choose a sufficiently large fixed bend speed, corresponding to the fixed normal momentum radius $\nu$, and then take $h\downarrow0$. The speed, travel section, regular neighborhoods, energy windows, and finite occupation enlargements do not depend on $h$.

There is a normalized physical absolutely continuous detector $\Xi_h$ in the same type and sign such that

$$
\boxed{
\left\langle\Xi_h,e^{-it_{f,h}\mathbb H_h/h}
\Psi_{T,h}^{\mathrm{orig}}\right\rangle
=A_D\mu_\Theta C_v h^{25/6}+O(h^{67/16}),
\qquad A_D\mu_\Theta C_v\ne0.
}
\tag{2}
$$

Here $t_{f,h}$ includes the original shrinking incoming contact time and the fixed subsequent flight. Scalar actions are absorbed into the detector phase. The constants are

$$
A_D=\sqrt{\frac\chi2}\,c_1\kappa^{-2/3}b_Y>0,
\qquad
C_v=-\frac{8\pi i}{\alpha s_*^4}\,c_v,
\qquad
c_v=\left\langle d+\sqrt3e,
U_v\frac{\beta(a_0)}{b_Y}\right\rangle\ne0.
\tag{3}
$$

The accepted complete-row calculation gives $c_v=i[9(\sqrt6-2)/(4\sqrt2)]\sqrt{a_0}/v+O(v^{-3})$. The positive constant $\mu_\Theta$ is specified below; it comes from a normalized even selection of the original odd tangential Hermite profile. Since $67/16-25/6=1/48$, the remainder is smaller than the leading term. Consequently,

$$
\|P_{\mathrm{ac}}(\mathbb H_h)\Psi_{T,h}^{\mathrm{orig}}\|
\ge A_D\mu_\Theta|C_v|h^{25/6}-Ch^{67/16}.
\tag{4}
$$

This is a wavepacket observation for the specified original local preparation. It is not a statement about every stationary source in this symmetry sector, a sharp-energy radiation width, or the absence of positive point spectrum.

## Contact coefficient

The fixed-type theorem gives the complete measured reconstructed $D=(2,2,0)$ coefficient

$$
P_D\mathscr S_{\Lambda,h}^{d}\Psi_h
=i\sqrt\chi\,c_1\kappa^{-2/3}h^{2/3}
g_{\sigma_h}L_{D,q}Y_TF_h+O(h^{19/16}).
\tag{5}
$$

Its norm convention is the direct Hilbert--Schmidt multiplicity normalization of that theorem. The physical lift has Gram exactly $I_{V_\Lambda}$; there is no shrinking angular projection norm. All statements below are in this same multiplicity norm or the corresponding physical column norm.

Let $x=(|p|-\nu)/\sqrt h$. The leading radial derivative of the shell in momentum space is $ih f_h'=-i\sqrt h\,x f_h$. Thus (5) has the normalized form

$$
P_D\mathscr S_{\Lambda,h}^{d}\Psi_h
=A_Dh^{7/6}f_{D,h}+O(h^{19/16}),
\qquad \|f_{D,h}\|=1+O(h^{1/2}),
\tag{6}
$$

where its leading radial scalar profile is

$$
\phi_1(x)=\sqrt2x\,\pi^{-1/4}e^{-x^2/2},
\tag{7}
$$

and its angular internal coefficient is $\beta(\omega)/b_Y$. The angular derivative part of the shell is smaller and belongs to the remainder. Exact normalization of $f_{D,h}$ changes neither the leading constant nor the stated error. Equation (6) is a radiative coefficient after the original endpoint identification, not the bare geometric $D$ component of the physical state at $+\rho$.

## Outgoing contact tail

The distinction in the last sentence is substantive. Acting on the unit-sized transported $T=(1,1,1)$ source, $T_\rho$ has a bare $D$ component of order $h$: the vertex is $O(\rho)$, its inverse gap is $O(\rho^{-2})$, and internal rotation of the dark source supplies an additional $\rho$. Feeding this component independently into the later order-$h^3$ map would create an apparent $h^4$ contribution, larger than (2). It is the first boundary term of the outgoing nonresonant continuation and must cancel there.

Use the exact scalar fixed-type operator of the contact calculation,

$$
H_j^{\mathrm{sc}}=
\frac12\left(p_R^2+p_C^2+p_q^2+R^{-2}\sum_aM_a^2\right)
+\frac{6h^2}{R^2}+V_j,
\qquad M_a=Cp_a-q_ap_C.
\tag{8}
$$

In particular the compensated normal angular kinetic energy stays inside $p_q^2/2$. Let $G_j(t)$ be this scalar propagation, let $D_T=G_TV_T$ include the complete internal transport, and let $\delta=V_D-V_T$. On the outgoing annulus set

$$
\Delta_t=G_T(t)^*\delta G_T(t),\qquad
W(t)=G_D(t)^*G_T(t),\qquad
a(t)=G_T(t)^*C_{DT}G_T(t)V_T(t)\Psi_h.
\tag{9}
$$

Then $W'=(i/h)W\Delta_t$. The inverse gaps below include moving annular cutoffs around $|q(t)|\asymp\nu t$, between $\rho$ and a fixed sufficiently small outgoing time $t_0$. Their collar terms have arbitrary prescribed powers of $h$ because $\sqrt h/t\le h^{3/16}$ and the original packet has arbitrarily many normalized moments.

The actual scalar commutators and the fixed-type annihilator identities give, on every finitely inserted normalized graph family,

$$
a(t)=a_0+ta_1+t^2\beta_0+r_3(t),
\quad
\|a_0\|_{\mathrm{wt}}\le Ch,
\quad \|a_1\|_{\mathrm{wt}}\le C\sqrt h,
\quad \|\beta_0\|_{\mathrm{wt}}\le C,
\quad \|\partial_t^kr_3(t)\|_{\mathrm{wt}}\le Ct^{3-k}\quad(k\le2).
\tag{10}
$$

Here $\|\cdot\|_{\mathrm{wt}}$ denotes the fixed finite collection of Cartesian semiclassical graphs and normalized position moments used in the original contact proof. The first estimate is $L_{D,q}F_h=O(h)$. The leading scalar first commutator is $L_{D,p}F_h=0$; the remaining coefficient and internal terms have one position insertion and are $O(\sqrt h)$. The third commutator is bounded on those graphs. No estimate replaces a singular radial angular term by its separate multiplication norm.

The key inverse-gap quotient is $Q_t=t^2\Delta_t^{-1}$. For the leading quadratic gap its derivative is the exact ordered identity

$$
Q_t'=\alpha_c\Delta_t^{-1}
\bigl(2tq^2+t^2(q\cdot p+p\cdot q)\bigr)\Delta_t^{-1},
\qquad \alpha_c=\frac{3}{2a_0}.
\tag{11}
$$

The full potential and the $M_a$ kinetic terms preserve the bounds

$$
\begin{aligned}
\|Q_t'u\|_{\mathrm{wt}}&\le C(h/t^3+\sqrt h/t^2+1),\\
\|Q_t''u\|_{\mathrm{wt}}&\le C(h/t^4+\sqrt h/t^3+t^{-1}).
\end{aligned}
\tag{12}
$$

For these corrections use the actual moment scales $E(t)=\sigma_h+t(h/\sigma_h)+t^2$ and the closed annihilator system in the contact theorem. Their extra quotient terms are bounded by $E(t)/t\le\sigma_h/t+h/\sigma_h+t\le C$, and by $C/t$ after one derivative. Thus the final terms of (12) allow the actual shape metric and tangential momentum spread. The first two terms retain the small source norms $\|q^2u\|=O(h)$ and $\|(q\cdot p+p\cdot q)u\|=O(\sqrt h)$ from the original normalized shell.

Include target internal transport in the covariant derivative $\mathcal D_D$. For $F=\Delta_t^{-1}a$ and $G=\Delta_t^{-1}\mathcal D_DF$, (10)--(12) imply

$$
\|\mathcal D_DF\|_{\mathrm{wt}}
\le C(h/t^3+\sqrt h/t^2+1),\qquad
\|\mathcal D_DG\|_{\mathrm{wt}}
\le C(h/t^6+\sqrt h/t^5+t^{-3}).
\tag{13}
$$

Twice integrate $W'=(i/h)W\Delta_t$. The lower first boundary is canceled by the original $T_\rho$; the upper first boundary is canceled by the matched outgoing $D$ identification. Their signs are fixed by $(S_\rho)_{DT}=-C_{DT}/(V_D-V_T)$. The surviving boundaries and integral obey

$$
\boxed{
\|R_{\mathrm{tail}}\|
\le C\left(h^3\rho^{-5}+h^{5/2}\rho^{-4}+h^2\rho^{-2}\right)
=O(h^{5/4}).
}
\tag{14}
$$

The three powers respectively use the $O(h)$ source in (10), its $O(\sqrt h)$ source, and the bounded smooth/internal remainder. Using a scalar $\kappa t^2$ inverse instead of the actual gap would omit an $O(h^{3/2}/t)$ dilation boundary term. The original endpoint includes that term automatically.

This first-action estimate controls the full continuation. After the first endpoint rotation the remaining off-diagonal generator is $O(h/t^2)$; its first action on this source has integrated norm $O(h)$. Further Dyson terms are $O(h^2/\rho)$, and higher conjugation terms are $O(h^2/\rho^2)$, both smaller than (14). Exceptional contact occupations are retained; their order-$h^2$ edges have return effect $O(h^2)$ on this fixed interval. Direct second-order off-group sources obey the same inverse-gap estimate. Hence (6), with its original $O(h^{19/16})$ remainder, remains valid as a matched outgoing $D$ radiation coefficient at $t_0$. The additional error (14) is smaller.

## Unchanged physical preparation

The actual original reconstruction is $\mathcal J_2=\chi(H)W\phi(B_{\mathrm{eff}})$ from [second-order band dressing](second-order-band-dressing.md). Its local uniformly gapped occupation identification is the original $U_{\mathrm{nf}}=\exp(hS_1^w+h^2S_2^w)$; the source also keeps the same $T_\rho$. Neither is replaced in the definition of $\Psi_{T,h}^{\mathrm{orig}}$.

Let $P_c$ be the complete collinear contact cluster: $D$, both triangle orientations, the two exceptional occupations $(4,0,0),(0,4,0)$, and the two-quantum long pair before the exact type/sign projection. The last fiber vanishes in the physical sector under discussion. All decorations remain in $P_c$. On a fixed neighborhood this entire cluster is separated from its remaining fiber spectrum. Let $J_{c,5}$ be its positive-normalized finite-source reconstruction through order five. The actual maps satisfy

$$
\boxed{
\|(\mathcal J_2U_{\mathrm{nf}}-J_{c,5})f_h\|\le Ch^3
}
\tag{15}
$$

on the original contact Cartesian graph class, including $f_h=T_\rho D_h(-\rho,0)\Psi_h$. There is no inverse power of $\rho$ in (15).

Here is an actual-operator proof of the requisite jets. Write the exact global mixed Sylvester equation as $DX-XA=C\rho_A(A)$, and put $U=U_{\mathrm{nf}}P_c$ with its fixed inner cluster energy filter. The original local normal form gives $B_{\mathrm{eff}}U-Ub_c=O(h^3)$ and $A-B_{\mathrm{eff}}=O(h^2)$. Nested functional calculus gives

$$
AU-Ub_c=O(h^2),\qquad
(\rho_A(A)-1)U=O_{\mathrm{graph}}(h^2),
\tag{16}
$$

and consequently

$$
D(XU)-(XU)b_c
=CU+C(\rho_A(A)-1)U+X(AU-Ub_c)
=CU+O_{\mathrm{form}}(h^3).
\tag{17}
$$

The actual separated Sylvester inverse uses the complementary lower bound versus the low cluster window. A finite-occupation approximate solution through second order has the same equation; that inverse bounds its actual weighted error by $Ch^3$. This does not introduce an unfiltered inverse between the whole retained band and its complement. The original right filter satisfies $\phi(B_{\mathrm{eff}})U=U+O(h^3)$, as in the local contact normal-form construction.

Before the left filter, the cluster diagonal of $WU$ is

$$
I-\frac{h^2}{2}
\bigl[(X_1P_c)^*X_1P_c+(S_1P_c)^*S_1P_c\bigr]+O(h^3).
\tag{18}
$$

Its skew part is zero, and there is no order-$h$ retained gauge. Since the left filter equals one on the cluster, its change to (18) is $O(h^3)$: compare first with the canonical cluster column, use their first-jet agreement, and use $P_c(\chi(H_0)-1)=0$. Transverse homological uniqueness then fixes the remaining second-order jets and proves (15) in the stated positive gauge. All these maps preserve the exact ordinary type, physical conjugation sign, and Weyl condition.

Only the computed jets have finite oscillator support; the exact residual in (15) has an actual norm and energy-graph bound. Fixed nested phase cutoffs and finite-source actual resolvent/Sylvester parametrices give its separated-phase tails to any prescribed finite order. One can increase the finite jet order for this locality assertion without changing the original map. The common endpoint $T_\rho$ has uniformly bounded Cartesian graphs, so it creates no $\rho$ loss. Separate exact normalization preserves (15).

An $O(h^3)$ norm estimate alone is insufficient for (2). Its paired use is proved below: the detector's order-one backward component is separated from this entire original source phase, while its genuinely emitted remainder has norm $O(h^{3/2})$. Thus (15) costs $O(h^{9/2})$, not $O(h^3)$, in the final observation. The fifth-order model's own propagation error is $O(h^5)$; its third and higher contact coefficients alter the local $D$ coefficient by at most $O(h^2\rho)$, below the remainder in (6).

## Squeezed equilateral passage

The original tangential position width is $h^{2/3}$, while its tangential momentum width is

$$
\delta_h=h^{1/3}.
\tag{19}
$$

A fixed flight therefore produces shape width $\delta_h$. The width-$\sqrt h$ formula of the prepared higher-pair theorem cannot be substituted for this packet: a cubic scalar action term now has size $\delta_h^3/h=1$.

Choose a smooth nonnegative $\theta$ supported in a fixed positive interval $[c,C]$, $c>0$, and use the physical even selector

$$
\Theta(s)=\theta(s)+\theta(-s),\qquad s=p_C/\delta_h.
\tag{20}
$$

It is imposed on the contact coefficient and transported with the exact $D$ principal flow. The positive and negative pieces give the two reflected time orders. Keeping both is necessary for the disconnected Weyl condition. The original $C$-Hermite function has momentum profile $\phi_1(s)$, up to a constant phase, so

$$
\mu_\Theta=
\frac{\int\Theta(s)|\phi_1(s)|^2\,ds}
{\left(\int\Theta(s)^2|\phi_1(s)|^2\,ds\right)^{1/2}}>0.
\tag{21}
$$

This is an $h$-independent normalization. The selector changes the detector, not the original source.

Let $x$ be the middle-center axial asymmetry coordinate used at the equilateral point. Linearizing the true $D$ flow gives

$$
x_* =J_C(v)p_C+O(C_0+\rho|p_C|),\qquad
J_C(v)=\sqrt{3/2}\,t_*+O(v^{-3})>0,
\tag{22}
$$

on slightly enlarged local supports, where the leading ray has $t_*=\sqrt3a_0/v+O(v^{-3})$. The free leading Jacobi solution is $C=t p_C$; its mechanical angular momentum $Cp_q-qp_C$ vanishes. The smooth force correction is of the displayed higher order. On either selected component, $|x_*|\asymp\delta_h$, and the two elementary pair crossing times satisfy

$$
t_{23}-t_{12}=-\frac{2x_*}{\alpha}+O(\delta_h^2),
\qquad |t_{23}-t_{12}|\asymp\delta_h\gg\sqrt h.
\tag{23}
$$

Follow the actual principal flow through $D\to M_i\to P$, changing Hamiltonians at the two gap-zero sections. Energy equality at each switch makes this a canonical map. Its intermediate force changes the second hitting time by $O(\delta_h^2)$ and remains in the map. Let $V_h^\pm$ quantize its exact action and normalized half-density. No quadratic-action truncation is used. The two pieces, together with the physical Weyl translates, define a microlocally unitary map $V_h$ on the selected coefficient.

Each second-order pair transfer has interaction coefficient $-ih$. For the correct time order the two stationary points lie in the interior of the ordered domain. Their Hessian is $\operatorname{diag}(\alpha,\alpha)+O(\delta_h)$, and their scalar factor is $2\pi ih/\alpha$ at leading order. The selected tensor for this single order is $4s_*^{-4}\langle d+\sqrt3e,\cdot\rangle$. Thus its coefficient is exactly the $C_v$ in (3), rather than half that coefficient. At simultaneous crossing two half-plane contributions gave the same total.

There are two necessary remainder estimates. First, the wrong order has a causal boundary and is not $O(h^\infty)$. One integration in its nonstationary normal variable costs $h/\delta_h$, followed by stationary phase in the tangential variable with factor $\sqrt h$. Its total size is

$$
h^2\frac h{\delta_h}\sqrt h=h^{19/6}.
\tag{24}
$$

Second, the direct third-order $D\to P$ term uses both established zeros:

$$
\langle p(b),b_3(b,\xi)\Pi_D\rangle=0
\quad\text{throughout the regular planar neighborhood},
\qquad
\Pi_Pb_3(b_*,\xi_*)\Pi_D=0.
\tag{25}
$$

The first zero holds for every incoming decoration, so source internal rotation does not restore a linear-asymmetry selected row. The target bra transported between the two separated events differs from the instantaneous $p(b)$ row by $O(\delta_h)$. The full block in the second identity is also $O(\delta_h)$ on the actual packet. Their product, rather than either factor alone, therefore enters the direct stationary integral:

$$
h^{5/2}O(\delta_h^2)=O(h^{19/6}).
\tag{26}
$$

This excludes the otherwise possible $h^{17/6}$ direct term. Form the smooth selected-row composition before inserting the shrinking scalar masks; its Weyl correction is $O(h)$ and does not acquire a derivative of those masks.

For a uniform cutoff estimate, allow the remaining phase deviations to be $O(\rho)$ and take the incoming $C_0$ window to be a small fixed multiple of $\delta_h$. Recenter at the common crossing time. All masks are in $S_{1/3}$, with calculus parameter $h/\delta_h^2=h^{1/3}$. The correct interior stationary expansion has relative error $O(h^{1/3})$. On this larger set (26) is conservatively $h^{5/2}\rho^2=h^{25/8}=o(h^3)$. The crossing and causal-boundary canonical graphs have uniformly bounded local graph realizations. Consequently the selected row has $L^2$ norm $O(h^3)$ on its enlarged incoming support; in particular its adjoint applied to the normalized selected detector has $D$ norm at most $Ch^3$. Enlarging that support covers the backward stationary relations, whose additional initial momentum and position shifts are $O(\delta_h/v^2)$ and $O(\delta_h/v^3)$.

For the actual Gaussian/Hermite source, weighted deviations are $O(\delta_h)$, so the sharper result is

$$
\mathscr S_{pD,h}f_{D,h}
=C_vh^3V_hf_{D,h}+O(h^{19/6})
\tag{27}
$$

on the selected pair of cones. The unit detector $V_h\Theta(p_C/\delta_h)f_{D,h}/\|\Theta f_{D,h}\|$ therefore has overlap $\mu_\Theta C_vh^3+O(h^{19/6})$ with this output. Its paired error against the unrestricted $D$ remainder in (6) is at most $Ch^{67/16}$ by the adjoint $D$ bound. The broad $O(\rho)$ cutoffs remove the actual source tails to arbitrary fixed order; they introduce no further fixed normalization loss.

The entire six-occupation level is retained during this calculation. Endpoint reconstruction includes $S_2,S_3,S_4$ and the common fifth-order physical reconstruction. Dropping $S_3$ against the $h^{7/6}$ incident $D$ coefficient would create an error exactly of size $h^{25/6}$. The coefficient in (27) therefore refers to matched endpoint extraction throughout.

## Competing history

The full state contains a unit-sized $T$ component, not just (6). The following controls its possible contribution and the other occupations.

The [exact extremal selection rule](extremal-angular-selection.md#result) excludes every two-quantum single-root pair, with all decorations, in $(\Lambda,C)=((6,6,6,0),-1)$. This applies to its Weyl images as genuine geometric occupation projectors. It does not exclude occupations of total five or six.

Away from collinearity the supported first- and second-order changes of total occupation have nonzero gaps: positivity and strict triangle inequalities leave only neutral pair transfers at equal root lengths, which preserve total occupation. The support proof and actual finite-source normalization are those of [prepared higher-pair interface](prepared-higher-pair-interface.md#common-occupation-frame). Do not replace this statement by a spectral gap between all totals.

On the symmetric ray put $x=r/s>1/2$. The $T$ energy is $2r+s$. Solving $n_{\mathrm{short}}x+n_{13}=2x+1$ with neutral nonnegative occupations shows that, beyond the original contact, its first possible distinct resonances are only

$$
(0,0,2k),\qquad x=(2k-1)/2,\qquad k\ge2.
\tag{28}
$$

They are transverse for fixed sufficiently large $v$. Their first possible Hamiltonian coupling is order $h^3$, hence the emitted norm is $O(h^{5/2})$. A route through a non-four intermediate before reaching $P=(0,0,4)$ requires another change of total occupation; its conservative fixed-time cost is $h^2$. Such contributions are $O(h^{9/2})$. Nonresonant lower-order components are virtual endpoint components, not independent launches.

The direct late $T\to P$ event at $x=3/2$ could produce an $h^{5/2}$ wave. It is separated from the desired $D\to P$ wave by an explicit invariant momentum difference. For $V=mr+2ka$ the symmetric equations are $\ddot a=-(m/2)a/r-k$ and $\ddot z=-(3m/2)z/r$. Comparing $D$ until $z/a=\sqrt3$, then $P$, with $T$ until $z/a=2\sqrt2$, then $P$, gives

$$
\dot a_{TP}-\dot a_{DP}
=\frac{a_0}{v}
\left[2\operatorname{arsinh}\sqrt3-\operatorname{arsinh}(2\sqrt2)
+6\sqrt2-4\sqrt3\right]+O(v^{-3}).
\tag{29}
$$

The bracket is positive, approximately $2.428$. Once both histories are in $P$, both have $\ddot a=-4$, so this separation persists. For fixed $v$ it dominates all selected $h^{1/3}$ widths. The radial momentum cutoff is invariant under rotations and is transported to each Weyl chart. Thus this entire late wave, with its unknown third-order tensor, has negligible overlap with the selected detector.

The exceptional contact occupations $A=(4,0,0)$ and $B=(0,4,0)$ have outgoing norm at most $O(h\rho)$ by the retained contact source estimate. After the fixed outgoing section, the symmetric $T$--$A,B$ gap is $2r-s>0$ and remains nonzero in the supported tube. The common occupation normal form removes all supported order-$h$ and order-$h^2$ cross-total edges there; the remaining order-$h^3$ Hamiltonian coupling gives an $O(h^2)$ fixed-time emitted norm from the intact $T$ sheet. Additional $D\leftrightarrow A,B$ mixing costs $O(h)$ on fixed time. The selected $A,B\to P$ transfer has norm $O(h^3)$: first and second order fail the distance-eight test; a third-order word cannot change $(-4,0,+4)$ or $(0,-4,+4)$ using three triangular/rootwise first-order insertions. Two triangular insertions and one rootwise pair cannot supply both required changes of four, while odd numbers of triangles have the wrong parity. The first possible leading route is again two second-order transfers. The original exceptional contact contribution is therefore $O(h^{69/16})$, while the subsequent matched $T\to A,B\to P$ contribution is $O(h^5)$.

Higher virtual occupations must still be retained. For example, the backward $P$ sheet crosses $(3,1,1),(1,3,1)$ at $x=3/4$, with first candidate Hamiltonian order three, and pure-short total-six occupations at $x=2/3$, with first candidate order four. Treating the initial first-order $T\to(3,1,1)$ dressing as a free launch would create an apparent $h^{7/2}$ contribution. Treating the virtual $M=(2,0,2),(0,2,2)$ component as free would create an apparent $h^{5/2}$ contribution. Both are removed by the matched physical source graph (15) and retained endpoint identification, not by an angular exclusion.

## Source mismatch pairing

For completeness, the order-one backward detector component is the fully dressed unbroken $P$ branch. At the original contact time its velocity is

$$
\dot a_{P,\mathrm{back}}(0)
=\frac{a_0}{v}\left[4\sqrt3-2\operatorname{arsinh}\sqrt3\right]
+O(v^{-3})>0,
\tag{30}
$$

whereas the original source has $\dot a(0)=0$. This follows from $\dot a_D(t_*)=-2a_0\operatorname{arsinh}\sqrt3/v+O(v^{-3})$ and the backward $P$ equation $\ddot a=-4$. At the actual initial time $-\rho$, the difference changes by $O(\rho)$ and remains positive. The backward normal position at contact is also positive,

$$
z_{P,\mathrm{back}}(0)
=\frac{3a_0^2}{v^2}
\left[2\sqrt3-\operatorname{arsinh}\sqrt3\right]+O(v^{-4}).
\tag{31}
$$

Thus that branch does not encounter the collinear first-order contact before the original input section. Its nonresonant first-order components belong to its dressing and share its separated slow phase.

Every genuinely emitted backward detector component has norm $O(h^{3/2})$ or smaller. The first second-order departures from $P$ are the two simple pair-transfer crossings; cross-total departures start at third order and have conservative norm $O(h^2)$. Internal propagation is unitary, and subsequent insertions preserve this upper bound. The $S_{1/3}$ selector retains the uniform simple-crossing estimate. Fixed phase separation gives an arbitrary-order pairing bound for the primary branch against the original preparation mismatch in (15), including its actual filtered tails. The remainder therefore contributes

$$
\left|\langle\text{backward detector},
(\mathcal J_2U_{\mathrm{nf}}-J_{c,5})f_h\rangle\right|
\le Ch^3h^{3/2}+O(h^N)=O(h^{9/2}).
\tag{32}
$$

This is the paired justification for using the high-order model to analyze the unchanged original source. It does not identify that source with $J_{c,5}f_h$ in norm at precision $o(h^{25/6})$.

## Final comparison

Only finitely many occupations and switches are needed below the stated error order. Include all their decorations and use the finite-source physical normal form through order five. On a fixed compact regular corridor $|\nabla V_n|\le\sqrt2|n|$, so every such broken trajectory stays within $O(N_{\max}v^{-2})$ of its straight high-speed segment. This supplies the common tube and cutoff control, as in the prepared-interface note. All later resonances are retained; no zero gap is inverted. The full physical remainder is $O(h^5)$.

At the final strict binary section, match the detector through order four in the retained endpoint and through order five in its physical reconstruction. The [fifth-order binary theorem](binary-fifth-order-comparison.md) gives the actual norm comparison $W_ha_{\mathrm{out},h}=d_{\mathrm{reg},h}+O(h^5)$ after normalization, with the adjusted channel coefficient and exact child Hamiltonian. Its output is absolutely continuous. Fixed-type and sign projection preserves this error because the regular detector already has that exact symmetry and unit norm up to the displayed remainder. The even selector and Weyl saturation have fixed positive normalization throughout.

The relevant error ledger is

| Contribution | Paired size |
| --- | --- |
| Contact $D$ coefficient followed by two pair transfers | $A_D\mu_\Theta C_vh^{25/6}$ |
| Contact $D$ remainder | $O(h^{19/16}h^3)=O(h^{67/16})$ |
| Additional outgoing contact tail | $O(h^{5/4}h^3)=O(h^{17/4})$ |
| Squeezed-packet equilateral remainder | $O(h^{7/6}h^{19/6})=O(h^{13/3})$ |
| Exceptional contact $A,B$ source | $O(h^{69/16})$ |
| A further cross-total route from intact $T$ | $O(h^{9/2})$ |
| Original physical source mismatch | $O(h^{9/2})$ |
| Actual regular and binary comparison | $O(h^5)$ |

The late direct $T\to P$ wave and the unbroken backward $P$ branch are excluded by (29)--(31), rather than inserted into this power ledger. The virtual $h^{5/2}$, $h^{7/2}$, and $h^4$ artifacts identified above cancel in the common reconstruction and endpoint references. Equations (6), (14), (27), and (32), followed by the actual binary comparison, prove (2).

## Scope

The new result connects the complete original fixed-type contact preparation to a nonzero absolutely continuous detector. Its proof uses a new separated-event passage for the actual squeezed envelope, an actual inverse-gap outgoing-tail estimate, and a paired comparison of the unchanged second-order source reconstruction. It does not follow by multiplying the prior prepared coefficients alone.

All constants may depend on the fixed large speed, chosen positive selector interval, finite regular section, occupation enlargement, and energy margins. No simultaneous $v\to\infty$ and $h\to0$ limit is asserted. The regular oscillator analysis stops before child collapse; later child dynamics remains exact in the binary theorem. The derivation does not establish that an arbitrary global stationary state has this incoming preparation, nor does it decide the research unit's positive-point-spectrum question.
