# Binary Hamiltonian intertwining

Date: 2026-10-14. Status: a proposed actual operator-domain binary reconstruction, including a moving-frame complementary gap and an integrable defect. The derivation is new and awaits independent review. The [entry](../ENTRY.md) was read in full. No child bound-state hypothesis or child collision expansion is used.

Batch 032 continuation: the [actual dynamical graph](binary-dynamical-graph.md) resolves the high-output domain correction and retains a low-channel source. Its [exact-child propagation](binary-effective-propagation.md) gives Cook error $O(h^2)$ with an adjusted asymptotic coefficient, hence the complete-state outgoing observation. The first-order construction below remains the underlying input.

## Result

Write

$$
K_h=A_h+\frac12p_y^2,\qquad A_h=H_{2,h},\qquad p_y=-ih\nabla_y,
$$

and use the scaled physical SU(3) Hamiltonian $\mathbb H_h$ of [binary crossing exit](binary-crossing-exit.md). Fix a sufficiently small binary cone and then a sufficiently large, fixed outgoing velocity $v n$. The constants below may depend on this velocity. They are uniform as $h\downarrow0$ and as time tends to infinity.

The coefficient need not be a product. The construction applies to a normalized joint child–outer coefficient $f_h$ with the following preparation.

* Its child factor is obtained by a fixed smooth compact energy filter $\chi_2(A_h)$ from a coefficient supported in $|B|\le R_0$.
* Its outer momentum is smoothly supported in $|p_y-vn|<a$, with $a$ small compared with $v$.
* Its initial outer position has all prescribed Schwartz moments about the outgoing center $y_*=vn/2$. A compact outer position cutoff before the momentum filter is sufficient. Finite Clifford entanglement and joint coherent-moment profiles are allowed.

The position, energy, and velocity margins are those in [binary phase space capture](binary-phase-space-capture.md). In particular, the exact coefficient

$$
u_h(t)=e^{-itK_h/h}f_h
$$

stays in a proper outgoing binary cone with a strict collar. For such a coefficient there is a smooth physical reconstruction $J_h(t)$, with $J_h(t)u_h(t)\in D(\mathbb H_h)$, for which

$$
\begin{aligned}
\|J_h(0)f_h-J_{{\rm bin},h}f_h\|&\le C_v h,\\
\|J_h(t)u_h(t)\|&\longrightarrow1,\\
\|[\mathbb H_hJ_h(t)-J_h(t)K_h-ih\dot J_h(t)]u_h(t)\|
&\le C_vh^2(1+t)^{-2}.
\end{aligned}
\tag{1}
$$

An arbitrarily high, integrable cutoff tail can be added to the last line and absorbed by choosing its finite order sufficiently large. Thus the actual Cook comparison has size $O(h)$:

$$
\frac1h\int_0^\infty
\|[\mathbb H_hJ_h-J_hK_h-ih\dot J_h]u_h(t)\|\,dt
\le C_vh.
\tag{2}
$$

The proof below uses an exact child operator inside an actual energy filter. A symbol expansion which treats all child coordinates as slow would not prove (1). A frozen spectral filter without transport of its fast projection would not prove it either.

This is a reconstruction of the specified outgoing coefficient. It does not identify that coefficient inside the complete crossing state or estimate its overlap with the other crossing branches. Those are separate requirements even though (2) preserves an isolated $h^{4/3}$ or $h^{5/3}$ component relatively.

## Why the ordinary gap is the wrong gap

At the early interface $|y|\asymp v$, the total packet energy is $v^2/2+O(1)$ while the first cross-block excitation has energy of order $v$. The energy filters in [regular band dressed dynamics](regular-band-dressed-dynamics.md) therefore cannot be applied in the original frame with the scalar cross-block vacuum as the retained band.

The common center kinetic energy can be removed at the level of the actual tube operator. This does not require replacing its metric by the product metric.

On a moving interval work in an actual binary slice with center coordinate

$$
y=z+a(t),\qquad \dot a(t)=vn,
\qquad |y|\asymp R,
\qquad |B|\le\epsilon R,
\qquad |Y|\le\epsilon_fR.
\tag{3}
$$

The $B,z,Y$ domain is fixed on that interval; its size is proportional to $R$. Include the exact half-density and gauge reconstruction. Apply the scalar phase $e^{ivn\cdot y/h}$, translate the center by $a(t)$, and remove the constant phase $v^2t/2$. The resulting actual generator is denoted $H^v(t)$. On the flat slice it is the phase-conjugated actual Hamiltonian minus $vn\cdot p_z+v^2/2$.

Here is a useful exact kinetic identity. In the notation of [intrinsic tube kinetic comparison](intrinsic-tube-kinetic-comparison.md), let $\xi=(\xi_s,\xi_t,\xi_\ell)$ be the ambient orthogonal momentum components, including the gauge-spin term. Put

$$
a_v=(vn,C_tvn,C_\ell vn),\qquad
\eta_v=d_X(vn\cdot y).
$$

The orbit–slice differential gives $\eta_v\cdot a_v=v^2$. The real quadratic form of the boosted and translated kinetic expression is exactly

$$
\boxed{
\frac12|\xi+\eta_v-a_v|^2
-\frac12\bigl(|C_tvn|^2+|C_\ell vn|^2\bigr).
}
\tag{4}
$$

Indeed, $vn\cdot p_z=\xi\cdot a_v$ in the real form pairing, and expanding the square proves (4). The half-density formulation gives the same identity; the real pairing removes the corresponding divergence term. Since $C_t,C_\ell$ vanish in internal directions, the internal momentum component is unchanged. The negative multiplier satisfies

$$
\frac12\bigl(|C_tvn|^2+|C_\ell vn|^2\bigr)
\le C_v\frac{|Y|^2}{R^2}.
\tag{5}
$$

It is absorbed by the actual fast quadratic potential $cR^2|Y|^2/h^2$ for small $h$. Completing the remaining fast magnetic square costs an arbitrarily small fixed fraction of its kinetic and quadratic-potential forms, rather than a loss $Cv^2$ from the bottom of the spectrum.

The proof of [actual threshold-relative complementary gap](actual-threshold-complement-gap.md), with the unrestricted nonnegative averaged internal form in place of its ordinary occupation inequality, consequently gives

$$
D^v(t):=(1-P_t)H^v(t)(1-P_t)\ge cR.
\tag{6}
$$

These are actual Dirichlet form compressions. Take the scalar comparison fast cutoff at $|Y|\sim MhR^{-1/2}$; its IMS loss is $CR/M^2$, and its scalar-vacuum tail is $e^{-cM^2}$. The covariant line differs from the scalar line by $O(\epsilon)$ and a remote cutoff tail. Choose $\epsilon$ small and $M$ large, then $h$ small. The ungauged child form is nonnegative by its averaged charge identity, so no child angular restriction is needed. The same proof absorbs (5), the fast magnetic term in (4), and the $O(h^2/R^2)$ density term. Finally choose the starting center radius sufficiently large that $cR$ lies above the fixed child-plus-fluctuation energy window.

## Uniform form input

Let $I_t$ be the exact normalized covariant fast-line isometry, with a smooth even fast cutoff inside the actual tube. Set $P_t=I_tI_t^*$. The unboosted normalized charges are denoted $q_\alpha$, and the exact child-plus-center charges are $s_\alpha$. Put

$$
\mathfrak c(B)^*\mathfrak c(B)
=\sum_{i<j}|[B_i,B_j]|^2,
\qquad
\mathcal G_h(f)=\|p_{B,y}f\|+h^{-1}\|\mathfrak c(B)f\|.
$$

Rescaling equations (1) and (3) of [covariant channel diagonal form](covariant-channel-diagonal-form.md) gives the actual charge blocks

$$
\begin{aligned}
\|\Delta_\alpha f\|
&\le Ch^2R^{-3}\mathcal G_h(f)+Ch^2R^{-5/2}\|f\|,\\
\|B_\alpha f\|
&\le ChR^{-3/2}\mathcal G_h(f)+ChR^{-1}\|f\|,\\
\Delta_\alpha&=I_t^*q_\alpha I_t-s_\alpha,
\qquad B_\alpha=(1-P_t)q_\alpha I_t.
\end{aligned}
\tag{7}
$$

On the whole retained form domain of the fixed moving box,

$$
\mathcal G_h(f)\le C R^{1/2}\|(K+1)^{1/2}f\|.
\tag{8}
$$

Here $K$ is the exact Dirichlet child Hamiltonian plus the free fluctuation-center kinetic energy, with the fixed spectator Clifford factor. Equation (8) follows from the matrix bound $|V_F(B)|\le C\epsilon R$ and positivity of the scalar kinetic and quartic forms. It is a local radius-dependent estimate, not the false global inequality $T_B+h^{-2}V_4\le CA_h$.

The adjoint charge block has the stronger complementary estimate

$$
\|B_\alpha^*w\|\le ChR^{-3/2}\|(D^v)^{1/2}w\|.
\tag{9}
$$

To obtain (9), transfer the finite fast derivatives onto the covariant bra and its smooth coefficient. The remaining slow derivatives and $h^{-1}\mathfrak c(B)$ are controlled by the actual kinetic/quartic form. The tube quartic comparison and $D^v\ge cR$ absorb the Yukawa shift $CR\|w\|^2$. The scalar $hR^{-1}\|w\|$ term in the adjoint of (7) is also bounded by its right side. All statements are first proved on the invariant smooth core and then pass to the form domain.

The exact charge form identity now gives two different bounds:

$$
\begin{aligned}
|q[I_tf,I_tg]-q_K[f,g]|
&\le Ch^2R^{-2}\|(K+1)^{1/2}f\|\|(K+1)^{1/2}g\|,\\
|q[w,I_tf]|
&\le ChR^{-1}\|D^{1/2}w\|\|(K+1)^{1/2}f\|.
\end{aligned}
\tag{10}
$$

For the second line, use
$q_\alpha I_tf=I_t(s_\alpha+\Delta_\alpha)f+B_\alpha f$,
then estimate the first contraction with (9) and the second with (7). This is a bound on the actual mixed Hamiltonian **form**. It is not an identification of that mixed Hamiltonian with $B_\alpha$.

The boost preserves these orders. In the retained block, phase conjugation merely replaces the center momentum by $p_z+vn$. The subtraction of $vn\cdot p_z$ adds the Berry term $ihvn\cdot I_t^*\partial_yI_t$. The commuting-locus Berry cancellation proved in the diagonal-form note and the rank-one-minors estimate give

$$
\|I_t^*\partial_yI_t\|\le C\frac{|\mathfrak c(B)|}{R^3}.
\tag{11}
$$

Its filtered/form size is therefore $O(h^2R^{-5/2})$. In the mixed block the subtracted drift adds $ihvn\cdot(1-P_t)\partial_yI_t$, whose $D^{-1/2}$-weighted size is $O(hR^{-3/2})$. Both are within (10).

The needed parameter derivatives are external derivatives only. A derivative at fixed $B,z,Y$ along (3) adds $R^{-1}$ to the coefficient bounds. In particular it does not differentiate the stiff internal multiplier $h^{-2}V_4(B)$. The finite parameter derivatives and oscillator moments needed for this statement are supplied by the covariant-section construction. Differentiating the vanishing-on-commuting coefficient in an external center direction preserves that vanishing, so (11) and the first line of (7) retain their commutator factors.

## Transport the projection

A frozen filter is insufficient: $\dot I_t$ has an off-diagonal part of size $O(R^{-1})$, so the term $-ih\dot I_t$ would only be $O(hR^{-1})$. Incorporate it into the generator before filtering.

The following skew-adjoint, fiberwise bounded generator satisfies $G_tI_t=\dot I_t$ and $(1-P_t)G_t(1-P_t)=0$:

$$
G_t=\dot I_tI_t^*-I_t\dot I_t^*
-I_t(I_t^*\dot I_t)I_t^*.
\tag{12}
$$

Let $V_t$ solve $\dot V_t=G_tV_t$, with $V_{t_j}=1$, after identifying the initial retained inclusion as $I_0$. Then $V_tI_0=I_t$. The generator has compact fast support and smooth finite-rank fast kernels. It preserves the common local form domain, and, at fixed $h,R$, the actual operator domain. It does not translate or spectrally project the child coordinate.

In the fixed splitting $I_0\mathcal H_K\oplus\mathcal H_Q$, the actual dynamical generator is

$$
\widehat H(t)=V_t^*H^v(t)V_t-ihV_t^*\dot V_t
=\begin{pmatrix}K+E(t)&C(t)^*\\ C(t)&D(t)\end{pmatrix}.
\tag{13}
$$

The diagonal Berry term and the mixed $-ih(1-P_t)\dot I_t$ term are now included. The complementary block is unitarily equivalent to $D^v(t)$ because the $QQ$ part of (12) is zero. The preceding estimates yield

$$
\begin{aligned}
D(t)&\ge cR,\\
\|(K+1)^{-1/2}E(t)(K+1)^{-1/2}\|&\le Ch^2R^{-2},\\
\|D(t)^{-1/2}C(t)(K+1)^{-1/2}\|&\le ChR^{-1}.
\end{aligned}
\tag{14}
$$

Products in (14) are form-dual products. They do not assert boundedness of the unfiltered mixed differential operator.

Their differentiated versions, on the same fixed form domain, are

$$
\begin{aligned}
|\dot d_t[w,w]|&\le CR^{-1}d_t[w,w],\\
\|(K+1)^{-1/2}\dot E(t)(K+1)^{-1/2}\|&\le Ch^2R^{-3},\\
\|D(t)^{-1/2}\dot C(t)(K+1)^{-1/2}\|&\le ChR^{-2}.
\end{aligned}
\tag{15}
$$

For the first line, external differentiation of the exact metric, fast quadratic potential, and fast Yukawa coefficient has relative size $R^{-1}$; the child form is constant. The extra frame commutator has one $G_t=O(R^{-1})$ factor. Its $QQ$ pairing uses a mixed block because $QG_tQ=0$, and is smaller.

There is an essential cancellation in the mixed derivative. With $L_t=Q_t\dot I_t$, its geometric part contains

$$
Q_t\dot H^v(t)I_t+D^v(t)L_t-L_tA^v(t).
\tag{15a}
$$

The frozen-fast part of $D^vL_t$ has size one, so estimating the three terms separately would destroy (15). Their sum is the covariant derivative of the already contracted mixed residual. At charge level the map $E_\alpha P_{\rm cov}$ vanishes at every commuting child tuple and every scalar center. Its external derivative has the same vanishing; the rank-one-minors argument, using one further bounded parameter derivative, retains its factor $\mathfrak c(B)/R^2$. Thus differentiation of (7) and of the actual mixed form gives the stated extra $R^{-1}$, rather than an uncancelled frozen-fast term of size one.

The required complementary graph is also stronger than the gap alone. On the tube, $V_F\ge-CR$ and the exact kinetic/quartic form is controlled by $D^v+CR\le CD^v$. Together with the internal-quartic tube comparison, this controls slow derivatives and $h^{-1}\mathfrak c(B)$ on arbitrary complementary vectors. It justifies (9) and its differentiated version. In particular the slow commutator with $G_t$ only differentiates its coefficient: the scalar child quartic potential and the slow-fermion Yukawa matrix commute with its fast-even kernel. Its coefficient derivative is $h\partial_{B,z}G_t=O(hR^{-2})$. The fast derivative uses the same finite oscillator moments. The explicit transport source in (13) has derivative $O(hR^{-2})$ before the complementary weight and is smaller than the final bound. These facts prove (15) without a commutator $[A_h,p_B]$ or a separate higher child kinetic graph.

## Actual filtered defect

Choose fixed real smooth energy cutoffs $\phi,\chi$ such that $\chi=1$ near $\operatorname{supp}\phi$ and the supports lie strictly below $cR$ for every box used. The right cutoff is one on the prescribed child-plus-fluctuation energy support. Define

$$
F_t=\chi(\widehat H(t))I_0\phi(K).
\tag{16}
$$

Both $\widehat H(t)F_t$ and $F_tK$ are bounded, and $F_t$ takes values in $D(\widehat H(t))$. This settles the operator-domain issue before the defect calculation.

The actual low-energy complementary block equation, exactly as in the weighted-leakage proof of [regular band dressed dynamics](regular-band-dressed-dynamics.md), gives

$$
\|D^{1/2}Q\chi(\widehat H)\|
+\|\chi(\widehat H)QD^{1/2}\|
\le ChR^{-1}.
\tag{17}
$$

In the retained block, $E$ is a relative form error $O(h^2R^{-2})$. Pairing the actual defect against a vector in the left spectral range therefore yields

$$
\boxed{\|\widehat H(t)F_t-F_tK\|\le Ch^2R^{-2}.}
\tag{18}
$$

Explicitly, its mixed term is the product of the two bounded factors
$[\chi(\widehat H)QD^{1/2}][D^{-1/2}C\phi(K)]$.
Its retained term is the form pairing with $E$, with both spectral ranges bounded in their retained form graph. Thus (18) is an actual bounded operator identity, even though $E$ and $C$ were estimated as forms.

For the time derivative put $H_0(t)=K\oplus D(t)$. Equations (14)–(15) say that the relative form perturbation has size $h/R$ and its derivative has size $h/R^2$, while the reference form derivative has relative size $R^{-1}$. Differentiate the form resolvent identity and integrate a fixed almost-analytic extension of $\chi$. Uniform weighted resolvent bounds give

$$
\|\partial_t[\chi(\widehat H(t))-\chi(H_0(t))]\|\le ChR^{-2}.
\tag{19}
$$

The apparent derivative of $D$ in the reference term vanishes on the retained input: $\chi(H_0(t))I_0\phi(K)=I_0\phi(K)$ is constant. Consequently

$$
\|\dot F_t\|\le ChR^{-2},\qquad
\boxed{\|\widehat H(t)F_t-F_tK-ih\dot F_t\|\le Ch^2R^{-2}.}
\tag{20}
$$

No finite-time approximation to the child propagator appears in (16)–(20).

Two endpoint refinements are useful for physical cutoffs:

$$
\begin{aligned}
\|QF_t\|&\le ChR^{-3/2},\\
\|P_0F_t-I_0\phi(K)\|&\le Ch^2R^{-2},\\
\|(H_0+1)^{1/2}[F_t-I_0\phi(K)]\|&\le ChR^{-1}.
\end{aligned}
\tag{21}
$$

The first follows from (17) and $D\ge cR$. The second follows by taking the $PP$ block of the form resolvent identity twice: a return to $P$ has two mixed factors, each of relative size $h/R$, while the direct retained discrepancy is already $h^2/R^2$. The third is the weighted form-resolvent estimate. These estimates also imply that the correction has physical local kinetic graph $O(h/R)$: the kinetic/quartic graph is bounded by the full form graph plus $CR$ times its squared norm, and the sharper norm in the first two lines is exactly sufficient for that extra term.

## Full-space collar and time gluing

Choose dyadic overlapping time intervals with $R_j\asymp v(1+t_j)$ and length comparable with $1+t_j$. The exact child cone estimate provides a fixed relative interior collar in $|B|<\epsilon R_j$ on each interval. The free outer position and momentum bounds provide the center collar in the translated coordinate $z$.

Use nested smooth input and output cutoffs with derivatives $O(R_j^{-1})$. The input tails, including the graphs required by their commutators, are smaller than every fixed power of $h/R_j$ after choosing the finite wave/Fourier order sufficiently high. For the child, apply the finite-wave-speed argument also to $A_h\chi_2(A_h)$ and use the local matrix bound $|V_F|\le CR_j$ to recover the kinetic collar graph. For the outer factor, use the smooth compact momentum cutoff and nonstationary phase outside its velocity cone. A merely uniform Gaussian norm tail would not justify this time-integrable cutoff step.

The energy-filtered full-channel vector can be replaced inside the smaller box by its exact Dirichlet $K$ realization to the same order, by separated-support wave functional calculus. The compact spectral margin makes the right factor $\phi(K)$ equal to one there, up to that tail. This is a local comparison of the exact child operators, not an internal Hermite approximation.

Multiply the reconstructed output by the larger interior cutoff before zero extension and physical gauge reconstruction. The bare term $I_t\phi(K)$ has negligible collar. For its dressed correction, (21) gives a physical kinetic graph $O(h/R_j)$. The actual Hamiltonian commutator is a first-order operator of size $h/R_j$ on that graph, plus a scalar term of size $h^2/R_j^2$. Hence the full-space collar source is

$$
O(h^2R_j^{-2}).
\tag{22}
$$

The cutoff output lies in the full physical operator domain. The bounded frame generator in (12), boost, and translation preserve this statement before the output cutoff is applied.

Finally take a smooth time partition with bounded overlap, sum one, and derivatives $O(R_j^{-1})$. On overlaps both reconstructions have the same bare physical embedding and differ from it by $O(hR_j^{-3/2})$, with a smaller retained correction. The time-partition source is therefore $O(h^2R_j^{-5/2})$. Equations (20), (22), and the arbitrarily high input tails yield (1). Equation (21) and $R_j\to\infty$ give asymptotic norm one. This completes the actual-domain Cook construction (2).

## Child graph and a failed shortcut

There is also a useful actual operator graph for the prepared exact child. The capture estimate gives $\||B|u_h(t)\|\le C(1+t)$. Set $T=|p_B|^2/2$ and $V=h^{-2}V_4(B)$. For compact core vectors,

$$
\|(T+V)u\|^2
=\|Tu\|^2+\|Vu\|^2
+\int V|p_Bu|^2
-\frac{h^2}{2}\int(\Delta V)|u|^2.
\tag{23}
$$

Since $h^2\Delta V=\Delta V_4\le C|B|^2$ and $T+V=A_h-V_F$, the exact energy filter and position moment imply

$$
\|Tu_h(t)\|+\|Vu_h(t)\|\le C(1+t).
\tag{24}
$$

The statement passes to the filtered vector by closure and local approximation. It supplies an operator graph, not only the first quadratic-form moment.

Even (24) does not justify treating the child as an ordinary slow symbol. A candidate local correction containing $hR^{-2}p_B$ has the commutator

$$
[h^{-2}V_4(B),hR^{-2}p_B]
=iR^{-2}\nabla_BV_4(B)
\tag{25}
$$

when $R$ is an external frozen scale. On the captured energy-filtered family, its available size is $O(hR^{-1/2})$, the same size as a leading mixed fast source, rather than the desired $O(h^2R^{-2})$. The exact child energy filter and form-resolvent construction above avoid this term instead of dropping it.

The separate [binary vacuum coefficient](binary-vacuum-coefficient.md) supplies explicit scalar-child Hamiltonian coefficients. In particular the bare Yukawa source has size $hR^{-1/2}$, while a fixed-coordinate radial virtual term has size $h^2p_r^2R^{-3}$. Their integrability properties agree with the need for dressing and with the precision of (2); the scalar calculation is not used as a substitute for the noncommuting-child estimates.

## Full-state background gap

The [finite bridge](short-packet-binary-overlap.md#exact-comparison-continuation), equations (26)–(28), identifies a weaker sufficient target than spatial locality of the entire first Cook correction. Its leading $T,D$ backgrounds have respectively two and four occupied cross-block quanta. Consequently their contraction with the leading vacuum embedding is $O(h)$, including the actual finite-Hermite coordinate and endpoint-dressing error. It would therefore suffice to prove

$$
W_hf_h=\zeta_h+hJ_{{\rm bin},h}g_h+h k_h+O(h^2),
\qquad \|g_h\|+\|k_h\|\le C,
\tag{26}
$$

where $k_h$ is localized near the initial $P$ packet to accuracy $O(h)$ and $g_h$ is any admissible bounded binary coefficient. The $g_h$ term need not be localized in the child coordinate. The bridge also has a fixed outer momentum separation, equation (17a), so sufficient outer momentum localization of a leading correction would provide another possible separation mechanism.

The Cook estimate (2) does **not** prove (26). It only bounds the norm of the sum of its retained and complementary corrections by $Ch$. This pairs acceptably with the bridge's $O(h^{2/5})$ remainder, but its pairing with the norm-one $T,D$ background could still be $O(h)$ and mask the $h^{4/3}$ coefficient. Locality of the instantaneous reconstruction $J_h(0)$ does not automatically pass to the integral containing the full backward SU(3) propagator.

There is a concrete next dynamical graph equation. In the fixed moving-frame splitting (13), let $A=K+E$ and solve the exact-child, energy-filtered static Sylvester equation

$$
DX-XA=C\rho(A),
\qquad \|D^{1/2}X\|=O(hR^{-1}),
\qquad \|X\|=O(hR^{-3/2}).
\tag{27}
$$

The parameter estimates (15) give $\|D^{1/2}\dot X\|=O(hR^{-2})$. The first normalized graph has a dynamical complementary residual $ih\dot X$. Its next correction is obtained from

$$
DY-YA=ih\dot X\,\rho_1(A),
\qquad
\|D^{1/2}Y\|=O(h^2R^{-3}),
\qquad
\|Y\|=O(h^2R^{-7/2}),
\tag{28}
$$

with fixed nested energy margins. The remaining retained term includes the actual compression and the virtual correction

$$
-\frac12\bigl[(C\rho(A))^*X+X^*C\rho(A)\bigr],
\tag{29}
$$

of size $h^2R^{-2}$. It must be retained in the effective coefficient dynamics or in $g_h$ of (26). Its time integral divided by $h$ naturally has size $h$; improving only the mixed dressing does not remove it. The radial term in the scalar coefficient calculation is one explicit example.

There is an operator-domain trap in applying (28). Inserting $Y$ inside the old narrow left filter $\chi(\widehat H)$ does not preserve its intended correction. Equation (17) gives

$$
\|\chi(\widehat H)QY\|
\le ChR^{-1}\|D^{-1/2}Y\|
=O(h^3R^{-5}).
\tag{30}
$$

Thus that filter suppresses the $h^2$ complementary correction by an additional power of $h$. It cannot cancel the $ih\dot X$ term that motivated (28). One needs a genuine superadiabatic graph/domain realization, a regularizer retaining its complementary graph, or a new graph rotation followed by the spectral filter of the **transformed dynamical generator**. The last possibility would conjugate the full generator by the first graph unitary and include its time connection before filtering; it has not been carried out here.

Establishing that domain construction and the retained/complementary range decomposition (26), including physical collar terms, is the remaining propagation input for the complete-state conclusion in the finite bridge's equation (28). No such conclusion follows from (1)–(2) alone.

## Scope

The family is gauge physical and covariant under simultaneous rotation or conjugation of its velocity, cutoffs, and coefficient. Ordinary type projections may be imposed on a correspondingly normalized family when their child energy and packet bounds are available. No nonlocal exact-superspin projection is commuted through a child-position cutoff.

Equations (1)–(2) supply the actual binary propagation input for an already isolated normalized outgoing coefficient. Combining them with the $O(h)$ nested overlap gives a channel comparison error $O(h)$ on that coefficient. This is enough to preserve the norm of an isolated amplitude $\alpha_h$ relatively. It does not make the overlap of the norm-one background with the reconstructed channel $o(\alpha_h)$; that still requires the spatial/microlocal separation in the finite bridge. The proposed construction makes no claim of asymptotic completeness, absence of embedded eigenvalues, or resolution of the main higher-rank question.
