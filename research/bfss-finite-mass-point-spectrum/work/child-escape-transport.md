# Child escape transport

## Result

The actual rank-two child escape observable can be transported into the free Cartan channel with an error that becomes small on a growing far region. The correct statement is a quadratic-form estimate with both test vectors in that region. It does not require a spatial-tail bound for the escape observable.

Let $Q$ be one canonical physical $SU(2)$ charge, $H=Q^2$, and retain the actual comparison maps

$$
T=I^*F_f,\qquad J=T^*,\qquad
E=DT-TQ,\qquad W=1-JT,
\tag{1}
$$

from [Child continuum propagation](child-continuum-propagation.md). Here $D^2=-\Delta_b/2$ is the free Cartan charge on its constant-Weyl reducing space. Fix a real positive-energy filter $g\in C_c^\infty((0,\infty))$, put $G=g(H)P_c$, and use the actual positive escape observable

$$
A_L=\int_0^\infty e^{-itH}G\chi_L^2G e^{itH}\,dt,
\qquad i[H,A_L]=B_L:=G\chi_L^2G.
\tag{2}
$$

The radial profile $\chi_L=\chi(r/L)$ is smooth, constant near zero, and compactly supported. The integral, commutator, and radius derivative are the ones established in [Local continuous-child propagation](continuous-child-channel.md#radius-derivative-of-the-escape-observable). All constants below keep this positive filter fixed.

Define $Z_L=TA_LJ$. For every fixed $c>0$, all sufficiently large $L$, and every $v\in H^1$ supported in $|b|\ge cL$,

$$
\boxed{
\left|\langle v,i[D^2,Z_L]v\rangle
-\|\chi_LGJv\|^2\right|
\le C_cL^{-1/2}\bigl(\|Dv\|\|v\|+\|v\|^2\bigr).
}
\tag{3}
$$

The actual positive observation also has a free interpretation:

$$
\boxed{
\left|\|\chi_LGJv\|^2
-\|\chi_L^0g(D^2)v\|^2\right|
\le C_cL^{-3/2}\|v\|^2,
\qquad \chi_L^0(b)=\chi(|b|/L).
}
\tag{4}
$$

The proof of (4) retains the true Gram operator $TJ$ and bounds its contribution after filtering. Combining the two formulas yields a free positive observation with the $O(L^{-1/2})$ graph-form error.

The same transport estimate holds for the physically localized escape $\kappa_LA_{CL}\kappa_L$, with its entire physical cutoff current retained on the right. For $L(c)=\delta\langle c\rangle$, multiplication by a truncated first center weight makes the transport error $o(1)$ relative to that weighted free graph form as the starting center radius tends to infinity. The center derivative and any extra spatial-cutoff current are separate explicit terms below. These results do not by themselves prove the full coupled Graf inequality. Written 2026-10-12, eighteenth batch.

## Domain and graph bound

The accepted actual analysis and synthesis satisfy

$$
T:D(Q)\longrightarrow H^1,
\qquad J:H^1\longrightarrow D(Q),
\qquad
\|\langle b\rangle^{3/2}Eu\|
\le C(\|Qu\|+\|u\|).
\tag{5}
$$

The maps $T,J$ are contractions on the underlying Hilbert spaces and preserve fixed radial weighted spaces. Their fixed fast gates imply $r^2=|b|^2+|t|^2$ with $|t|\le2$ on every individual analysis or synthesis path. These are actual frame maps, including the core through $W$, and not an ideal Gaussian projection.

The spectral support of $A_L$ lies on both sides in one fixed compact physical energy interval: $A_L=P_I A_LP_I$. The established smoothing and radius-derivative estimates therefore imply

$$
\begin{aligned}
\|Q^jA_L\|+\|A_LQ^j\|&\le C_jL,\\
\|Q^j\partial_LA_L\|+\|(\partial_LA_L)Q^j\|&\le C_j,
\qquad j=0,1,2.
\end{aligned}
\tag{6}
$$

Right products mean their bounded extensions. No commutation of $A_L$ with $Q$ is asserted. In particular, $QA_L$ maps $L^2$ into $D(Q)$, because $Q^2A_L$ is bounded. This extra graph fact is needed in the squared-charge commutator.

Put

$$
K_L=EA_LJ,\qquad N_L=EQA_LJ.
\tag{7}
$$

Equations (5)--(6) prove

$$
\boxed{
\|\langle b\rangle^{3/2}K_L\|
+\|\langle b\rangle^{3/2}N_L\|\le CL.
}
\tag{8}
$$

Both are bounded operators on the free Hilbert space with weighted output. Their adjoints are used as bounded adjoints; a formal expression involving $QE^*$ is not assigned an unproved domain.

The operator $Z_L$ is bounded, self-adjoint, and positive. Moreover

$$
DZ_L=TQA_LJ+EA_LJ,
\qquad
\|Z_L\|+\|DZ_L\|+\|Z_LD\|\le CL,
\tag{9}
$$

and the same norms of $\partial_LZ_L=T(\partial_LA_L)J$ are bounded by a constant. Thus $Z_L$ preserves the ordinary free charge domain and has a bounded charge commutator. No assertion that $Z_L$ maps into $D(D^2)$ is needed.

## Exact transport identity

On $H^1\times H^1$, the exact squared-charge form identity is

$$
\boxed{
i[D^2,Z_L]
=TB_LJ+i(DK_L-K_L^*D)+i(N_L-N_L^*).
}
\tag{10}
$$

For clarity, with inner products antilinear in the first entry, its error pairing is

$$
\begin{aligned}
\mathfrak e_L(f,h)
={}&i\langle Df,K_Lh\rangle-i\langle K_Lf,Dh\rangle\\
&+i\langle f,N_Lh\rangle-i\langle N_Lf,h\rangle.
\end{aligned}
\tag{11}
$$

To prove it, use $JD=QJ+E^*$ on $H^1$ and substitute (9) into the free kinetic-form commutator. The terms containing $QJf$ and $QJh$ give the physical form $\langle Jf,i[H,A_L]Jh\rangle$. Moving the remaining $E^*$ to the other side produces $EQA_LJ$, exactly as in (7). In formal notation the underlying identity is

$$
[D^2,TA_LJ]
=T[H,A_L]J+DEA_LJ-TA_LE^*D
+EQA_LJ-TA_LQE^*.
\tag{12}
$$

Equation (11), rather than the unbounded products in (12), is its definition on the claimed domain. In particular, $EQA_L$ cannot be replaced by $EA_LQ$: the commutator $[Q,A_L]$ is generally nonzero.

If both $f,h$ are supported in $|b|\ge cL$, then their free first derivatives have the same support. Localize only the final outputs in (8). This gives

$$
\boxed{
|\mathfrak e_L(f,h)|
\le C_cL^{-1/2}
\left(\|Df\|\|h\|+\|f\|\|Dh\|+\|f\|\|h\|\right).
}
\tag{13}
$$

For example, $A_LJ h$ may have a large core component. Nevertheless $EA_LJ h$ has a weighted output by (8), so its pairing with the far-supported $Df$ gains $L^{-3/2}$. Multiplication by the $O(L)$ escape graph bound leaves $L^{-1/2}$. The adjoint term uses the far support on the other test. There is no spatial-locality premise for $A_L$.

Equivalently, if $\eta_L$ is a smooth far cutoff supported in $|b|\ge cL$ with $|\nabla\eta_L|\le C/L$, then

$$
\|\eta_L(i[D^2,Z_L]-TB_LJ)\eta_L\|_{H^1\to H^{-1}}
\le C_cL^{-1/2}.
\tag{14}
$$

For a fixed compact free-energy filter $f_0(D^2)$, sandwiching (14) by $f_0(D^2)$ makes it an ordinary $L^2$ operator estimate with the same power, since $\eta_Lf_0(D^2):L^2\to H^1$ is uniformly bounded.

## Actual Gram

Define

$$
\mathcal G=TJ=J^*J,
\qquad Y_L=\chi_LGJ,
\qquad C_L=TY_L.
\tag{15}
$$

The true positive term in (10) is

$$
TB_LJ=Y_L^*Y_L=C_L^*C_L+Y_L^*WY_L,
\qquad W=1-JT\ge0.
\tag{16}
$$

Also $\mathcal G-\mathcal G^2=TWJ\ge0$. Thus $\mathcal G$ is a positive contraction, not the identity, and neither $JT$ nor $\mathcal G$ is presumed to be a projection. No Gram inverse is introduced.

One can compare directly with a physical observation. If $u\in D(Q)$ is supported in $r\ge cL$, radial locality puts $Tu$ in a comparable free far region and puts $Wu$ there as well. The accepted half-power discard estimate gives

$$
\|Wu\|\le C_cL^{-1/2}\|u\|_{D(Q)}.
\tag{17}
$$

Consequently

$$
\|\chi_LGJTu-\chi_LGu\|
\le C_cL^{-1/2}\|u\|_{D(Q)}.
\tag{18}
$$

Together with (3), this identifies the transported positive observation on the actual analyzed vector, with an error bounded by $CL^{-1/2}\|u\|_{D(Q)}^2$. Formula (18) does not assume that a spectral projection preserves spatial support.

## Filtered free observation

There is a stronger identification on arbitrary far-supported free inputs. For every real $\varphi\in C_c^\infty(\mathbb R)$,

$$
\boxed{
\Delta_\varphi:=\varphi(D)T-T\varphi(Q):
L^2_{\rm phys}\longrightarrow L^2_{3/2}
\quad\text{bounded}.
}
\tag{19}
$$

Indeed the exact resolvent intertwining is

$$
(D-z)^{-1}T-T(Q-z)^{-1}
=-(D-z)^{-1}E(Q-z)^{-1}.
\tag{20}
$$

The right physical resolvent maps $L^2$ to $D(Q)$ with polynomial loss in $|\operatorname{Im}z|^{-1}$. Equation (5) then gives weighted output. The free resolvent is bounded on the same weighted space $L^2_{3/2}$ with another polynomial loss: commute integer coordinate weights through the constant-coefficient free charge and interpolate. An almost-analytic extension of sufficiently high order integrates these bounds in the smooth functional calculus, proving (19). This argument uses nonreal resolvents and requires no real-energy limiting-absorption estimate for an unweighted physical forcing.

Taking adjoints gives

$$
\|(\varphi(Q)J-J\varphi(D))v\|
\le C_{\varphi,c}L^{-3/2}\|v\|,
\qquad \operatorname{supp}v\subset\{|b|\ge cL\}.
\tag{21}
$$

Set $\varphi(q)=g(q^2)$. The point contribution $g(H)P_{\mathrm{pp}}$ has finite rank and Schwartz vectors because the support of $g$ is a fixed compact positive interval. Their pairings with $Jv$ in (21) have arbitrarily high inverse powers of $L$, by radial locality and weighted boundedness of $T$. Thus

$$
\boxed{
\|GJv-Jg(D^2)v\|\le C_cL^{-3/2}\|v\|.
}
\tag{22}
$$

This treats the finite point subtraction explicitly; it is not a weighted boundedness assertion about the full continuous projection.

The scalar observation can be moved through $J$ with a smaller error. On every gated synthesis path $r^2=|b|^2+|t|^2$, $|t|\le2$. The two radial profiles can differ only in $|b|\asymp L$, where $|r-|b||\le C/L$. Hence

$$
\|\chi_LJ-J\chi_L^0\|\le CL^{-2}.
\tag{23}
$$

Combining (22)--(23), with $y=\chi_L^0g(D^2)v$, gives

$$
\chi_LGJv=Jy+e_L,
\qquad\|e_L\|\le CL^{-3/2}\|v\|.
\tag{24}
$$

Now retain $\|Jy\|^2=\langle y,\mathcal Gy\rangle$. The multiplier $g(D^2)$ has a Schwartz convolution kernel, as do its first derivatives. Its output from a far-supported input has arbitrarily small $H^1$ norm in $|b|\le cL/2$. The actual annular Gram estimate on the remaining output is

$$
\|\mathbf1_{A_R}(\mathcal G-1)y\|
\le C\left(R^{-3/2}\|y\|_{\widetilde A_R}
+R^{-2}\|\nabla_by\|_{\widetilde A_R}\right).
\tag{25}
$$

Radial locality prevents a far input to this kernel from producing an unrelated core output. Since $\|y\|_{H^1}\le C_g\|v\|$, splitting off the negligible core and applying (25) gives

$$
|\langle y,(\mathcal G-1)y\rangle|
\le CL^{-3/2}\|v\|^2.
\tag{26}
$$

Equations (24)--(26) prove (4). Every Gram term has thus been retained until its actual filtered estimate is applied.

## Localized physical escape

To transport the observable used at the physical neck, take

$$
\mathcal A_L=\kappa_LA_{CL}\kappa_L,
\qquad \kappa_L=\kappa(r/L),
\tag{27}
$$

where $\kappa=1$ near the origin and vanishes for $r/L\ge2$. The profile is smooth at zero. Although $\mathcal A_L$ is no longer spectrally supported, it still satisfies all graph estimates required above:

$$
\boxed{
\|\mathcal A_L\|+\|Q\mathcal A_L\|+\|H\mathcal A_L\|\le CL,
\qquad
\|\partial_L\mathcal A_L\|+\|Q\partial_L\mathcal A_L\|
+\|H\partial_L\mathcal A_L\|\le C.
}
\tag{28}
$$

Here is the physical estimate behind the extra Hamiltonian graph bound. On a ball of radius comparable to $L$, the actual form with $V\ge0$ and $F\ge-Cr$ gives

$$
\|\mathbf1_{r\lesssim L}\nabla_Xv\|
\le C\bigl(\|Qv\|+\sqrt L\,\|v\|\bigr).
\tag{29}
$$

Insert a slightly wider radial cutoff and use its bounded charge commutator to obtain (29) on $D(Q)$. The full physical gradient occurs here. With $a_L=A_{CL}$,

$$
H\mathcal A_L=\kappa_LHa_L\kappa_L+[H,\kappa_L]a_L\kappa_L,
\qquad
[H,\kappa_L]=-
\nabla_X\kappa_L\cdot\nabla_X-\tfrac12\Delta_X\kappa_L.
\tag{30}
$$

The first term is $O(L)$ by spectral support. The second is $O(L^{1/2})$ by (29), since $|\nabla\kappa_L|\le C/L$, $|\Delta\kappa_L|\le C/L^2$, and $\|a_L\|+\|Qa_L\|=O(L)$. The distributional product lies in $L^2$, giving the claimed Hamiltonian domain. After one radius derivative, the leading terms are $O(1)$ and the commutator terms are $O(L^{-1/2})$. This proves (28); the charge graph follows also from the Hamiltonian graph and positivity.

The exact physical commutator is

$$
\begin{aligned}
i[H,\mathcal A_L]
&=\kappa_LG\chi_{CL}^2G\kappa_L+\mathcal N_L,\\
\mathcal N_L
&=i\left([H,\kappa_L]a_L\kappa_L
+\kappa_La_L[H,\kappa_L]\right).
\end{aligned}
\tag{31}
$$

The neck current is a bounded self-adjoint operator with $\|\mathcal N_L\|\le C\sqrt L$. It can also be kept in its first-order charge-form representation from [Coupled channel escape](coupled-channel-escape.md#exact-neck-current). It is not an $O(L^{-1/2})$ error.

Apply (10)--(14) with $A_L$ replaced by $\mathcal A_L$. The result is

$$
\boxed{
i[D^2,T\mathcal A_LJ]
=T\bigl(\kappa_LG\chi_{CL}^2G\kappa_L+\mathcal N_L\bigr)J
+\mathcal R_L,
\qquad
\|\eta_L\mathcal R_L\eta_L\|_{H^1\to H^{-1}}
\le CL^{-1/2}.
}
\tag{32}
$$

This transports the entire physical cutoff current. No free cutoff is commuted through $J$ to obtain (32), and no physical fast-normal component is declared absent.

For a later application to an actual physical vector $u=Jv+w$, the current replacement error has the explicit bound

$$
\left|\langle u,\mathcal N_Lu\rangle
-\langle Jv,\mathcal N_LJv\rangle\right|
\le C\sqrt L\bigl(\|w\|\|u\|+\|w\|^2\bigr).
\tag{33}
$$

For $L=\delta\rho$, an already established actual discard $\rho^{3/2}w\in L^2$ pays (33) after multiplying by $\rho$ and integrating: the cross term is bounded by $C\sqrt\delta\,\|\rho^{3/2}w\|\|u\|$. This uses the actual stronger discard premise, rather than the generic half-power all-form estimate. It controls the bounded child-current replacement; differential currents involving center derivatives require their corresponding graph-discard estimate.

## Radial cutoff row

There is also a direct estimate for the physical radial-cutoff symbol needed by a differential center generator. Let $\theta_L^{\rm p}=\theta(r/L)$ and $\theta_L^{\rm f}=\theta(|b|/L)$, where $\theta'$ has compact annular support. The actual synthesis satisfies

$$
\boxed{
\|\theta_L^{\rm p}J-J\theta_L^{\rm f}\|\le CL^{-3},
\qquad
\|[Q,\theta_L^{\rm p}]J-J[D,\theta_L^{\rm f}]\|
\le CL^{-5/2}.
}
\tag{33a}
$$

Their first radius derivatives gain another factor $L^{-1}$. The input and output of these error columns lie in comparable neck annuli, up to the fixed gates. Taking adjoints gives the same rows against an arbitrary physical vector, including its entire fast-normal complement. No derivative of that vector is required.

To see the second bound, work on one actual axial Gaussian lift $S_e$. Write $B=|b|$ and $r^2=B^2+|t|^2$. Let $c_s(\widehat b)$ be the free slow radial Clifford symbol and let $\Theta_f(t)$ be the fast Clifford contraction, of norm at most $C|t|$. Up to the fixed charge normalization, the difference column is

$$
-i\left\{
\left[\frac{\theta'(r/L)B}{Lr}
-\frac{\theta'(B/L)}L\right]S_ec_s(\widehat b)
+\frac{\theta'(r/L)}{Lr}\Theta_f(t)S_e
\right\}.
\tag{33b}
$$

The orbit-momentum contribution vanishes for the radial gradient, since radius is constant along a gauge orbit. The half-density commutes with the scalar cutoff. Thus (33b) is an actual physical slice symbol, not one obtained by dropping missing momenta. On $B\asymp L$ its slow coefficient is $O(|t|^2L^{-3})$, while the normal coefficient is $O(|t|L^{-2})$. The normalized Gaussian moments $\||t|S_e\|\le CB^{-1/2}$ and $\||t|^2S_e\|\le CB^{-1}$ give $O(L^{-4})$ and $O(L^{-5/2})$, respectively. The first estimate in (33a) follows from $|r-B|\le C|t|^2/B$, giving $O(L^{-3})$. Summing the fixed scalar-frame family and its exact free Parseval column preserves these bounds. Radius differentiation changes only the profiles and gives the stated extra power.

Inside a center-only Graf buffer, let

$$
A_R^c=\tfrac12(a_R(c)\cdot p_c+p_c\cdot a_R(c)),
\qquad |a_R|\le C\rho^2,
\quad|\nabla_ca_R|\le C\rho,
\tag{33c}
$$

uniformly in its bounded truncation. The fixed child map $J$ commutes with this center generator. For $L=\delta\rho$, composition of the second error column in (33a) with $A_R^c$ is bounded pointwise by

$$
C_\delta\left(
\rho^{-1/2}\|p_cv(c)\|
+\rho^{-3/2}\|v(c)\|\right).
\tag{33d}
$$

The scalar-column error instead gives $C_\delta(\rho^{-1}\|p_cv\|+\rho^{-2}\|v\|)$; commuting $A_R^c$ past that column has the same lower-order bound by its radius derivative. These estimates pay the new radial-symbol and scalar-cutoff representation errors using ordinary center form regularity.

They do not delete the separate charge reconstruction $QJ=JD-E^*$. In a complete squared-current comparison its contribution must still be kept, or canceled using the exact compressed charge of the chosen normalized local lift. For the global frame it includes the actual Gram correction. The transport identity (10) handles that contribution without placing an unbounded $E^*$ on an unspecified second-order domain.

## Growing center radius

Let $c$ be a spectator center coordinate, $\rho=\langle c\rangle$, and $L(c)=\delta\rho\ge1$. Use the bounded radial truncation

$$
w_R(c)=\frac{\rho}{(1+\rho/R)^3},
\qquad\mathbb Z_R(c)=w_R(c)Z_{L(c)}.
\tag{34}
$$

The same statements hold with $Z_L=T\mathcal A_LJ$. Since $w_RL$ is bounded for every fixed $R$, (9) makes $\mathbb Z_R$ bounded with bounded child-charge commutator. Equations (6) and (9) imply

$$
\|\nabla_c\mathbb Z_R(c)\|
\le C\delta w_R(c),
\tag{35}
$$

because $|\nabla w_R|\le Cw_R/\rho$ and $|\nabla L|\le\delta$. Thus $\mathbb Z_R$ preserves the ordinary total free product-charge domain. All estimates have their usual componentwise meaning after adding spectator fermions; the observables are even.

Let $\mathbb H=D^2-\Delta_c/2$. Its form commutator is the child commutator above plus the exact center current

$$
\mathcal C_R[v]=
\operatorname{Re}\sum_j\int
\langle p_{c,j}v,(\partial_{c,j}\mathbb Z_R)v\rangle\,dc,
\tag{36}
$$

which obeys

$$
|\mathcal C_R[v]|
\le C\delta
\left(\int w_R\|p_cv\|^2dc\right)^{1/2}
\left(\int w_R\|v\|^2dc\right)^{1/2}.
\tag{37}
$$

No second center derivative of the state or observable is used.

Suppose the form test is supported in $|b|\ge c_0L(c)$ and $\rho\ge R_*$. Integrating (13) gives the concrete small comparison

$$
\boxed{
\left|\int w_R\mathfrak e_{L(c)}(v(c),v(c))\,dc\right|
\le C(\delta R_*)^{-1/2}
\int w_R\left(\|Dv(c)\|^2+\|v(c)\|^2\right)dc.
}
\tag{38}
$$

It is uniform in the bounded truncation $R$. Thus, after $\delta$ is fixed, this transport term can be absorbed into any positive far/neck free form controlling the weighted mass and child kinetic energy with a fixed coefficient, by taking the exterior starting radius large. Equation (37) remains the ordinary center current for that coupled form to handle.

## Cutoff boundary

The two-sided far condition in (13)--(14) matters. For an additional free spatial cutoff $\eta_L$, the exact identity is

$$
\begin{aligned}
i[D^2,\eta_LZ_L\eta_L]
={}&\eta_L i[D^2,Z_L]\eta_L\\
&+i[D^2,\eta_L]Z_L\eta_L
+i\eta_LZ_L[D^2,\eta_L].
\end{aligned}
\tag{39}
$$

The last line has only an $O(1)$ graph-form bound from $|\nabla\eta_L|=O(L^{-1})$ and $\|Z_L\|+\|DZ_L\|=O(L)$. It is not part of the small error (38). The same issue arises if an arbitrary equation is cut off to manufacture a far-supported test: its cutoff source must be retained.

The result therefore supplies a controlled transport of the positive observation and of the actual localized physical escape current. It does not erase the current introduced by a new cutoff, produce positivity for the coupled Graf generator, or identify different forest channels by an isometry. The existing weighted direct/nested comparison can be used separately to change free current representations. The positive far form and its matching to the physical differential neck current remain separate parts of that construction.

## Normalized local Graf current

The differential-current comparison has a stronger local statement when the lift is fiber-normalized. This section uses a single actual child germ, not the global forest synthesis $J$ from (1). It records the normalized-lift calculation of the `ground_transform` subagent, with the separate fast-tail scope used in [Coupled channel propagation](coupled-channel-propagation.md).

Let $M$ be the canonical physical child charge, let $D_b^2=-\Delta_b/2$, and put $h_c=-\Delta_c/2$. On a fixed regular child chart, let $S$ be the normalized Gaussian lift or its normalized compact-line version. The required exact identities are

$$
\boxed{
S^*S=1,\qquad S^*MS=D_b,\qquad [S,p_c]=0.
}
\tag{40}
$$

The scalar half-density, the physical orbit symbol, the real Berry phase, and the actual child fermions are included in $S$ and $M$. The diagonal cancellation is the one in [Three-center channel](three-center-channel.md#simultaneous-normal-line), specialized to the child when appropriate. Normalizing a cutoff Gaussian preserves that cancellation. In particular, with $\mathcal R=MS-SD_b$,

$$
S^*\mathcal R=0,
\qquad
\|\mathcal R v\|
\le C_\delta\left(
\|\rho^{-1}v\|+\|\rho^{-3/2}\nabla_bv\|
\right)
\tag{41}
$$

on the enlarged neck $|b|\asymp\delta\rho$, $\rho=\langle c\rangle\ge R_0\ge1$. The derivative is part of the normal-column estimate; (41) does not declare $MS-SD_b$ to be a bounded zeroth-order map. These identities do not hold with $S$ replaced by the forest map $J$ without the Gram and compressed-charge corrections already retained above.

Write $\theta_p=\theta(r_x/(\delta\rho))$ and $\theta_f=\theta(|b|/(\delta\rho))$, where the real profile is constant off a fixed transition annulus. The child chart is extended, when needed for its fast tail, with the actual radial-comparability collar. Let

$$
A_R^c=\tfrac12(a_R(c)\cdot p_c+p_c\cdot a_R(c)),
\qquad
|\partial_c^j a_R|\le C_j\rho^{2-j},\quad 0\le j\le3,
\tag{42}
$$

uniformly in the Graf truncation $R$. For each fixed truncation the coefficients are bounded. The vector field is center-only throughout the larger comparison buffer; in particular $[M,A_R^c]=0$ there. Constants below may depend on the fixed neck ratio $\delta$, chart collar, and cutoff profiles, but not on $R$.

Use the coefficient-weighted bulk convention for the neck current. For $H_p=M^2+h_c$, define

$$
\begin{aligned}
\mathfrak b_{\theta,a}[u]
&=\int\theta^2\sum_{j,k}(\operatorname{sym}\nabla_ca)_{jk}
\operatorname{Re}\langle\partial_{c,j}u,\partial_{c,k}u\rangle
-\frac14\int\theta^2\Delta_c\operatorname{div}_ca\,|u|^2,\\
\mathcal J^p_{\theta,R}[u]
&=\langle u,i[H_p,\theta_pA_R^c\theta_p]u\rangle
-\mathfrak b_{\theta_p,a_R}[u].
\end{aligned}
\tag{43}
$$

The free current $\mathcal J^f_{\theta,R}$ uses $D_b^2+h_c$ and $\theta_f$. Equation (43) is first defined on smooth compactly supported local sections and then by the first-derivative form below. It is not an assertion that $\theta A_R^c\theta u$ belongs to the Hamiltonian domain for an arbitrary form vector. This convention is useful for complementary cutoffs: if $\theta^2+\kappa^2=1$, then $\theta A_R^c\theta+\kappa A_R^c\kappa=A_R^c$ and $\mathfrak b_{\theta,a_R}+\mathfrak b_{\kappa,a_R}=\mathfrak b_{1,a_R}$. The corresponding neck currents therefore cancel exactly for the same differential generator.

There are two explicit pieces in (43). Put $B_p=i[M,\theta_p]$ and

$$
C_p=B_pA_R^c\theta_p+\theta_pA_R^cB_p.
\qquad
\mathcal J^{p,\mathrm{child}}_{\theta,R}[u]
=2\operatorname{Re}\langle Mu,C_pu\rangle.
\tag{44}
$$

The center piece is

$$
\begin{aligned}
\mathcal J^{p,\mathrm{center}}_{\theta,R}[u]
={}&2\operatorname{Re}\int
\theta_p\langle a_R\cdot\nabla_cu,
\nabla_c\theta_p\cdot\nabla_cu\rangle\\
&-\frac14\int\left[
\Delta_c\operatorname{div}_c(\theta_p^2a_R)
-\theta_p^2\Delta_c\operatorname{div}_ca_R
\right]|u|^2.
\end{aligned}
\tag{45}
$$

Thus its derivative coefficient is $O_\delta(\rho)$ and its scalar coefficient is $O_\delta(\rho^{-1})$. All lower cutoff terms in (45) are retained. Equations (44)--(45) contain only $Mu$ and $\nabla_cu$. They follow by doing the integrations by parts before removing a smooth graph approximation; no mixed derivative $M\nabla_cu$ and no differentiated source is required.

Assume the actual local decomposition on the larger neck is

$$
u=Sv+w+t.
\tag{46}
$$

Here $w$ is the hard-tube normal remainder, with $S^*w=0$ for the normalized compact-line decomposition, and $t$ is the separately removed fast tail. The finite bound below does not use the orthogonality of $w$ to delete cross terms. The tail and its graph derivatives are supported outside a fixed fast collar, where $S$, $MS$, and their center-current columns have arbitrary inverse-power Gaussian bounds. Compact-line normalization errors use their own arbitrary inverse-power column bounds. Define, with all norms on a fixed larger comparison collar,

$$
\begin{aligned}
\mathcal V&=\|v\|+\|D_bv\|+\|\nabla_cv\|,\\
W_0&=\|\rho^{3/2}w\|,
\qquad W_M=\|\rho Mw\|,
\qquad W_c=\|\rho\nabla_cw\|,\\
\mathcal T&=\|\rho^{3/2}t\|
+\|\rho^{1/2}Mt\|+\|\rho^{1/2}\nabla_ct\|.
\end{aligned}
\tag{47}
$$

All these quantities are assumed finite. The resulting complete current comparison is

$$
\boxed{
\begin{aligned}
\left|\mathcal J^p_{\theta,R}[Sv+w+t]
-\mathcal J^f_{\theta,R}[v]\right|
\le C_\delta\bigl[&
R_0^{-1/2}\mathcal V^2
+\mathcal V(W_M+W_c)
+R_0^{-3/2}\mathcal V W_0\\
&+R_0^{-1}(W_M+W_c)^2
+R_0^{-4}W_0^2
+\mathcal V\mathcal T+\mathcal T^2
\bigr].
\end{aligned}
}
\tag{48}
$$

It is uniform in $R$. It gives a finite representation-change error, not a sign for the common current and not a claim that every term tends to zero from an unweighted form bound alone.

For completeness, the estimates giving (48) can be tracked directly. Set

$$
E_\theta=\theta_pS-S\theta_f,
\qquad N_\theta=B_pS-SB_f,
\qquad B_f=i[D_b,\theta_f].
\tag{49}
$$

The actual radial-symbol calculation (33a)--(33b), applied to $S$, gives

$$
\begin{aligned}
\|E_\theta\|_f&\le C_\delta\rho^{-3},
&\|\nabla_cE_\theta\|_f&\le C_\delta\rho^{-4},\\
\|N_\theta\|_f&\le C_\delta\rho^{-5/2},
&\|\nabla_cN_\theta\|_f&\le C_\delta\rho^{-7/2}.
\end{aligned}
\tag{50}
$$

Radius differentiation supplies the same hierarchy for the further center derivatives needed in (45). Expanding $C_pS-SC_f$, where $C_f=B_fA_R^c\theta_f+\theta_fA_R^cB_f$, gives only these error columns and their center derivatives. Consequently

$$
\|(C_pS-SC_f)v\|
\le C_\delta\left(
\|\rho^{-1/2}\nabla_cv\|
+\|\rho^{-3/2}v\|
\right).
\tag{51}
$$

In the child current, insert $MSv=SD_bv+\mathcal Rv$. The leading normal pairing is exactly zero:

$$
\langle\mathcal Rv,SC_fv\rangle=0.
\tag{52}
$$

The remaining error is bounded by $C_\delta R_0^{-1/2}\mathcal V^2$ using (41) and (51). In the center current, $S$ commutes with $\nabla_c$ and is an exact fiber isometry. The scalar-cutoff mismatch in (50) changes the derivative coefficient of (45) by $O_\delta(\rho^{-2})$ and changes its scalar coefficient by a still smaller term. This proves the same bound for the pure-lift center comparison. The coefficient-weighted bulk in (43) has a finite comparison error of this smaller order as well, when the whole localized Graf form is being matched.

For the hard-tube remainder, $C_p$ has the pointwise first-order bound $C_\delta(\rho|\nabla_c\cdot|+|\cdot|)$. The $Sv$--$w$ pairings in (44)--(45) are therefore bounded by

$$
C_\delta\left[
\mathcal V(W_M+W_c)+R_0^{-3/2}\mathcal V W_0
\right],
\tag{53}
$$

and the pure-$w$ part is bounded by $C_\delta[R_0^{-1}(W_M+W_c)^2+R_0^{-4}W_0^2]$. For example, the main product has size $\rho|Mw||\nabla_cw|$, and its two order-one weighted graph factors leave $\rho^{-1}$. The lower product $|Mw||w|$ leaves $\rho^{-5/2}$ and is paid by the two squared terms just displayed.

The pure-tail current instead uses the two half-weighted graph factors: $\rho|Mt||\nabla_ct|$ and $\rho|\nabla_ct|^2$ are bounded by $C\mathcal T^2$. The $Sv$--$t$ terms have arbitrary Gaussian suppression on the fixed fast collar and are bounded by $C_\delta\mathcal V\mathcal T$. The remaining $w$--$t$ pairings are bounded by

$$
C_\delta\left[
R_0^{-1/2}(W_M+W_c)\mathcal T
+R_0^{-2}W_0\mathcal T
\right].
\tag{54}
$$

Young's inequality puts (54) into the already present hard-tube squares and $C_\delta\mathcal T^2$. This proves (48). It does not require $\rho Mt$ or $\rho\nabla_ct$ to be square integrable.

The source and reconstruction scope is as follows. The weighted compact-complement form in [Eigenstate fast source](eigenstate-fast-source.md#weighted-normal-column), together with its multiplier argument, supplies the hard-tube graph weights when its complete localized source and normal-column hypotheses hold. The separate fast-tail scalar multiplier supplies the $3/2$ tail norm and the half-weighted physical graph. The actual canonical charge and center derivatives in (47) must be carried through the chosen local slice; a radius moment of the whole discard alone is not a replacement for these graph premises.

For a coefficient first represented by the scalar root frame, [Scalar frame graph](scalar-frame-graph.md) supplies the separate compatibility step. With that note's notation, $z=(1-\mathsf V\mathsf V^*)\eta$ obeys the exact multiplet identity

$$
\begin{aligned}
T_\alpha z
&=\sqrt\varepsilon\,z\Gamma_\alpha
+(1-P)b_\alpha+\mathsf V L_\alpha^*z,
\qquad P=\mathsf V\mathsf V^*,\\
b_\alpha
&=s_{f,\alpha}+K_{f0,\alpha}\eta_0
+(K_{ff,\alpha}-\widetilde W_{f,\alpha}-C_\alpha)\eta.
\end{aligned}
\tag{55}
$$

The core row $K_{f0,\alpha}\eta_0$ is retained. The complete near-tube $5/2$ source and the known near-tube $3/2$ norm of $z$ give its canonical child-charge and center graph with weight $3/2$, by that note's equations (7), (10), and (12). That statement concerns frame compatibility; it does not make the forest synthesis into the normalized fiber isometry in (40). One must then use the actual child extraction and the direct/nested weighted graph overlap, as in [Coupled channel escape](coupled-channel-escape.md#weighted-graph-overlap), to put both currents in the same normalized local germ. A finite family of such local comparisons yields the summed version of (48), with all chart-cutoff sources retained. This section adds no independent assumption that different forest channels have identical coefficients.
