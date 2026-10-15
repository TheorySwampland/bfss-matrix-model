# Positive threshold penalty reference

Date: 2026-10-16. Status: an actual bounded positive perturbation removes a fixed positive child threshold from the asymptotic channel list. Its physical Hamiltonian has a compact Mourre estimate and a local Dini current at the original threshold. A further positive finite rank perturbation can remove an auxiliary atom there, yielding a physical weighted reference inverse. This does not establish a threshold inverse for the original Hamiltonian. These deductions await independent review.

The unit [entry](../ENTRY.md) was read in full. The inputs are the [nonthreshold continuous resolvent](su3-nonthreshold-continuous-resolvent.md), [opening penalty commutator](su3-opening-penalty-commutator.md), [homogeneous extraction](su3-homogeneous-extraction.md), [current domain](su3-low-current-domain.md), and [localized child intertwiner](su3-local-child-intertwiner.md). The present note supplies the actual reference energy comparison and positivity missing from the opening penalty module. All constants refer to one fixed threshold and one fixed energy neighborhood.

## Statement

Write $H=H_3=Q^2$, $h=H_2$, and $\rho=\langle X\rangle$. Fix a positive child point energy $\tau$ and let $\pi_\tau$ be its complete eigenspace projection. This projection has finite rank, its vectors are Schwartz, and it commutes with the child charges. For every proper channel use the original physical cut extraction $L_a$ and its adjoint $I_a=L_a^*$. Define

$$
V_\gamma=\gamma\sum_{a\text{ proper}}I_a\pi_\tau L_a,
\qquad H_\gamma=H+V_\gamma,
\qquad \gamma>0.
\tag{1}
$$

All cone, inner radial and compact fast cutoffs remain in these maps. A finite frame refinement is included with its squared partition factors. Then $V_\gamma$ is a bounded positive self-adjoint operator, and

$$
D(H_\gamma)=D(H),\qquad
D(H_\gamma^{1/2})=D(Q),\qquad H_\gamma\ge H\ge0.
\tag{2}
$$

There exist a bounded positive finite rank operator $W$ and a number $t\ge0$ such that

$$
H_{\rm ref}=H_\gamma+tW
\tag{3}
$$

is self-adjoint on $D(H)$, has no eigenvalue at $\tau$, and obeys, on some interval $J$ containing $\tau$,

$$
\boxed{
\sup_{\lambda\in J,\ 0<|\mu|\le1}
\|\rho^{-s}(H_{\rm ref}-\lambda-i\mu)^{-1}\rho^{-s}\|
<\infty,\qquad s>1/2.
}
\tag{4}
$$

The two boundary values are norm continuous on $J$. If $H_\gamma$ already has no atom at $\tau$, take $tW=0$. No spatial moment of an $H_\gamma$ eigenvector is assumed. The construction does not make an opening-channel extraction into an exact reducing projection for $H$.

## Shifted model

Choose a relatively compact positive interval $U$ containing $\tau$ and containing no other child point energy. Shrink it so that

$$
\sup U<\tau+\gamma.
\tag{5}
$$

The exact asymptotic model in a proper channel is

$$
K_{a,\gamma}=K_a+\gamma\pi_\tau,
\qquad K_a=h+T_y=S_a^2,
\qquad T_y=-\Delta_y/2.
\tag{6}
$$

The regular model is unchanged. The opening penalty module proves this comparison with the original physical cutoffs:

$$
G_a:=\gamma\pi_\tau L_a-L_aV_\gamma
\tag{7}
$$

has arbitrarily high inverse-power exterior bounds after the fixed graph factors needed in the expression being estimated. In a regular channel set $G_a=-L_aV_\gamma$, with the same conclusion. On child inputs truncated at radius $L$, the proper section lies on its plateau once $r_a\ge cL$; the self-channel term then has precisely the coefficient $\gamma$, and incompatible channel terms vanish. On the remaining transition, the child radius is comparable to $r_a$, so Schwartz tails of $\pi_\tau$ pay every prescribed fixed power. This also treats differentiated cutoff terms. A frame refinement contributes its squared sum, so there is no additional frame multiplicity in (6).

The same construction permits the Gram-normalized opening embedding used in a channel reconstruction. In each distinct deep proper channel, let $I_\tau$ be the normalized opening section and put $I=\chi_0 I_\tau$, so that $I^*I=\chi_0^2$ on the direct sum of opening coordinates. Replace (1) by $V_\gamma=\gamma II^*$. The finite child Gram matrix before normalization is the identity plus a rapidly decaying neck error; above a fixed radius its inverse square root and all required derivatives have the same bounds. Normalization and the deep-channel restriction therefore change the original penalty only by rapidly decaying internal-neck terms and a fixed compact collar. After the required energy factors, these differences and their current forms have compact approximants with the bounds (23). The boundedness, domain, spatial commutator and shifted-model arguments below consequently apply unchanged to this version. In the exact reconstruction formulas one then uses $J=I$ and $G=\chi_0^2$, retaining the collar factor rather than declaring $G=1$.

Choose the boundedly corrected child generator $a_*$ of the nonthreshold note, with every child point level up to the required finite ceiling included in its point projection $\pi$. In particular,

$$
a_*\pi_\tau=\pi_\tau a_*=0.
\tag{8}
$$

On the relevant child energy plateau,

$$
i[h,a_*]=2h(1-\pi)+\overline K_T,
\qquad \|\overline K_T\|\longrightarrow0
\quad(T\longrightarrow\infty),
\tag{9}
$$

where $\overline K_T$ acts only in the continuous child space and has the established internal power-tail and Dini approximation. Thus $[\pi_\tau,a_*+a_y]=0$, and the shifted and unshifted product currents agree.

Let $e_-:=\inf U>0$ and let $\delta$ be the smallest allowed value of $e-\lambda$ for $e\in\overline U$ and a child point energy $\lambda<\tau$. The ground level is included. By the choice of $U$ and local finiteness of the child point set, $\delta>0$. The $\pi_\tau$ component does not meet the model energy support, by (5). Higher point levels do not meet it either. The continuous child component has current at least $2e_- -\|\overline K_T\|$, and each admitted lower point component has current $2T_y\ge2\delta$. Choose a finite $T$ so that $\|\overline K_T\|<e_-$. Then

$$
\boxed{
f(K_{a,\gamma})i[K_{a,\gamma},a_*+a_y]f(K_{a,\gamma})
\ge c_U f(K_{a,\gamma})^2,
\quad c_U=\min\{e_-,2\delta\}>0,
}
\tag{10}
$$

for every real smooth $f$ supported in $U$. The regular model has current at least $2e_-$ there. The continuous child energy may approach zero; its positive total model energy is the quantity used in (10).

## Physical generator

Let $C$ be the assembled raw generator with this $a_*$ in each proper channel and the usual Cartan dilation in each regular channel. Retain the child ground correction. Omit the optional parent ground compression. Choose a smooth parent filter $F(H)$ equal to one on a sufficiently broad nonnegative energy interval, and put

$$
A=\overline{F(H)CF(H)}.
\tag{11}
$$

The domain construction before its optional parent compression, together with the bounded child correction, gives self-adjointness and

$$
D(\rho)\subset D(A),\qquad
A\rho^{-1}\in\mathcal B,
\qquad [F(H),C]\in\mathcal B,
\qquad CF(H)\rho^{-1}\in\mathcal B.
\tag{12}
$$

It also gives $H\in C^1(A)$ and a bounded full current $i[H,A]$. Where the homogeneous proof uses parent ground orthogonality, its inhomogeneous version adds a bounded mass term; compact energy localization is sufficient here. No new supersymmetry is assigned to $H_\gamma$.

The opening penalty module proves

$$
V_\gamma\in C^1(A),\qquad
B_V=i[V_\gamma,A]\in\mathcal K,
\qquad
\int_0^1\|e^{itA}B_Ve^{-itA}-B_V\|\,\frac{dt}{t}<\infty.
\tag{13}
$$

In particular $H_\gamma\in C^1(A)$ and $B_\gamma=i[H_\gamma,A]$ is bounded. The filter part of (13) uses the ordinary weighted estimate

$$
\rho^{1+\epsilon}[F(H),V_\gamma],\quad
[F(H),V_\gamma]\rho^{1+\epsilon}\in\mathcal B,
\qquad 0<\epsilon<1/2.
\tag{14}
$$

It does not require an extra charge on the output of this commutator. In particular, writing $E=[F(H),V_\gamma]$, the term $FCE$ is rewritten as $CFE+[F,C]E$, after which (12) and $\rho E\in\mathcal K$ apply. This distinction matters for the outgoing fast complement.

## Actual energy insertion

The physical spectral factors in this proof are functions of $H_\gamma$. They cannot simply be replaced by functions of $H$. Set

$$
\mathcal F_a=S_aL_a-L_aQ.
\tag{15}
$$

The arbitrary-vector extraction bound is

$$
\|r_a\mathcal F_av\|\le C\|v\|_{D(Q)}.
\tag{16}
$$

This is the inhomogeneous estimate, including the angular source. Since $V_\gamma$ is bounded, $R_\gamma(z)=(H_\gamma-z)^{-1}$ maps into $D(H)$, with graph norm polynomially bounded in $|z|$ and $|\operatorname{Im}z|^{-1}$. Consequently both $\mathcal F_aR_\gamma(z)$ and $\mathcal F_aQR_\gamma(z)$ have the $r_a$ bound in (16).

On a common core, or equivalently as the charge-square form identity,

$$
(K_{a,\gamma}-z)L_a-L_a(H_\gamma-z)
=S_a\mathcal F_a+\mathcal F_aQ+G_a.
\tag{17}
$$

Thus, with $R_{a,\gamma}(z)=(K_{a,\gamma}-z)^{-1}$,

$$
L_aR_\gamma(z)-R_{a,\gamma}(z)L_a
=R_{a,\gamma}(z)
(S_a\mathcal F_a+\mathcal F_aQ+G_a)R_\gamma(z).
\tag{18}
$$

The first term is interpreted as $R_{a,\gamma}S_a\mathcal F_aR_\gamma$. Both $S_aR_{a,\gamma}$ and $S_a^2R_{a,\gamma}$ are bounded because $[S_a,\pi_\tau]=0$. Therefore (18) has an $r_a$-weighted bound in the model $D(S_a)$ norm. Commuting $r_a$ through the model resolvent costs only the bounded first charge commutator and further resolvent factors. This proves the graph bound without differentiating $\mathcal F_aR_\gamma$.

Almost analytic functional calculus now gives the following statement. If $\eta$ is a smooth compact reference energy factor and $f=1$ on a neighborhood of its support, then

$$
\boxed{
\|(1-f(K_{a,\gamma}))L_a\eta(H_\gamma)\|_{D(S_a);\ r_a>R}
\le CR^{-1}.
}
\tag{19}
$$

For the charge pair there is also the exact identity

$$
S_af(K_{a,\gamma})L_a\eta(H_\gamma)
-f(K_{a,\gamma})L_aQ\eta(H_\gamma)
=f(K_{a,\gamma})\mathcal F_a\eta(H_\gamma).
\tag{20}
$$

The right side has exterior $D(S_a)$ norm $O(R^{-1})$: both $f(K_{a,\gamma})$ and $S_af(K_{a,\gamma})$ are bounded fixed spectral factors. The same assertions hold in regular channels.

There are sufficient spatial estimates for compactness and Dini regularity of this insertion. For any smooth compact $f$,

$$
f(K_{a,\gamma})
=f(K_a)+\bigl(f(K_a+\gamma)-f(K_a)\bigr)\pi_\tau.
\tag{21}
$$

The first term has the original charge Fourier locality; the second has a finite Schwartz child factor and ordinary free outer functional calculus. Thus the internal leakage beyond an enlarged radius-$R$ model ball, after outer truncation to $r_a\le2R$, has arbitrarily high inverse-power decay, also with one model charge. This supplies the same extra internal truncation used in the original insertion proof.

On the physical side, the kernels of $V_\gamma$ preserve the outer coordinate. Their child columns are Schwartz and their compact fast sections have all required fixed moments. Consequently every fixed iterated commutator $\operatorname{ad}_\rho^j(V_\gamma)$ is bounded. The form identity

$$
[\rho,H_\gamma]=[\rho,Q]Q+Q[\rho,Q]+[\rho,V_\gamma]
\tag{22}
$$

and $H_\gamma\ge H$ give spatial resolvent estimates and preservation of every fixed polynomial moment by smooth compact functions of $H_\gamma$. More explicitly, the first scalar commutator of $H$ is a charge form, its second is bounded, and its higher scalar commutators vanish. In the iterated resolvent identity, adjacent form factors are controlled by the bounded form operator $QR_\gamma(z)Q$, using $H_\gamma\ge H$. Induction therefore gives bounded $\operatorname{ad}_\rho^j R_\gamma(z)$ with polynomial losses in $|\operatorname{Im}z|^{-1}$ at every fixed $j$. Choosing the almost analytic order separately for each $j$ proves the stated moment preservation. Local $H^2$ bounds follow from $D(H_\gamma)=D(H)$ and ellipticity of $H$; the bounded term $V_\gamma$ changes the right side of the local elliptic estimate by a bounded term.

Truncate the actual insertion form using (19), then the enlarged model ball using (21). Before differentiation, its two slots have compact model support. Transferring its finitely many derivatives to a coefficient map gives polynomial local Sobolev bounds, and (22) gives polynomial first physical moments after the remaining physical spectral factor. Therefore its bounded error representative has approximants satisfying

$$
\|E-E_R\|\le CR^{-\epsilon},\qquad
\|\rho E_R\|+\|\rho E_R^*\|\le CR^M
\tag{23}
$$

for some $\epsilon>0$ and finite $M$. These approximants are compact by local ellipticity. Equation (12) and optimization of $R$ give a positive Hölder, hence Dini, orbit modulus. This is an estimate for the actual filtered insertion; it is not a claim that its spectral factors preserve cones.

## Broad filter removal

Choose a second smooth function $g_0$ supported strictly inside $\{F=1\}$ and equal to one on a neighborhood of $[0,\sup U]$. For $\eta$ supported in $U$, put

$$
D=(1-g_0(H))\eta(H_\gamma).
\tag{24}
$$

Its leading model multiplier vanishes:

$$
(1-g_0(K_a))\eta(K_{a,\gamma})=0.
\tag{25}
$$

Indeed $K_a\ge0$ and $K_a\le K_{a,\gamma}$, with commuting spectral resolutions. Apply (19) and the original unshifted energy comparison to $L_aD$. The latter comparison remains valid with $\eta(H_\gamma)$ on the input because that factor maps boundedly into $D(H)$; its proof only uses the charge graph of that input. Equation (25) then gives

$$
\|L_aD\|_{D(S_a);\ r_a>R}\le CR^{-1}.
\tag{26}
$$

Also $QD$ is bounded. The complete-cover omitted fast mass estimate consequently gives an $O(R^{-1/2})$ exterior bound for the missing part of $D$. The compact and massive remainders have the same or better bound. Hence

$$
\|\mathbf1_{\rho>R}D\|\le CR^{-1/2}.
\tag{27}
$$

Local compactness follows from the local $H^2$ bound of both factors defining (24). The adjoint has a power tail too. To see this, use

$$
D^*-D=[g_0(H),\eta(H_\gamma)]
\tag{28}
$$

and the resolvent formula for this commutator, whose source is $[g_0(H),V_\gamma]$. The weighted estimate (14), valid for $g_0$ as well as $F$, and the physical spatial calculus from (22) give its two-sided weighted bound. Thus double physical radius truncation gives compact approximants to $D$ with a positive power error and polynomial first moments. In particular $D$ is compact and Dini under $A$.

Equation (26), including its model graph norm, is what permits the broad old physical filter to be removed inside the assembled current form. The associated graph-form errors have the compact approximants (23). Bare compactness of $D$ alone would not justify multiplication by an unbounded raw current.

## Mourre estimate and regularity

Apply the established signed aggregate current identity to the extracted pair in (19)--(20), and use the broad filter removal just proved. The opening penalty has the compact Dini current (13). The resulting bounded-operator identity on the reference window is

$$
\eta(H_\gamma)B_\gamma\eta(H_\gamma)
=\sum_a\eta(H_\gamma)I_a
f(K_{a,\gamma})i[K_{a,\gamma},a_a]f(K_{a,\gamma})
L_a\eta(H_\gamma)+E,
\tag{29}
$$

where $a_a=a_*+a_y$ in a proper channel and $E$ is compact. The original signed overlap cancellation is retained before taking norms. Its decaying error, the penalty error, and the energy insertion error have the power approximation (23). The omitted fast mass and (19) give

$$
\sum_a\eta(H_\gamma)I_af(K_{a,\gamma})^2L_a\eta(H_\gamma)
=\eta(H_\gamma)^2+K_0,
\qquad K_0\in\mathcal K.
\tag{30}
$$

Combining (10), (29) and (30) yields

$$
\boxed{
\eta(H_\gamma)B_\gamma\eta(H_\gamma)
\ge c_U\eta(H_\gamma)^2+K_U,
\qquad K_U=K_U^*\in\mathcal K.
}
\tag{31}
$$

The local Dini assertion also requires the persistent child terms in (29). For these use the original internally truncated intertwiner, now with a model factor $f(K_{a,\gamma})$. Formula (21), together with $a_*\pi_\tau=0$, reduces its generator bound to the already proved unshifted bound and the same bound composed with $\pi_\tau$. The bounded child correction changes the estimate by bounded terms. Therefore

$$
T_{0,L}=g_0(H)I_a\kappa_Lf(K_{a,\gamma}),
\qquad
\|AT_{0,L}-T_{0,L}a_a\|\le C(1+L)^M.
\tag{32}
$$

Its domain inclusion is part of this estimate. Since $H_\gamma\in C^1(A)$, multiplication by $\eta(H_\gamma)$ gives

$$
T_{\gamma,L}=\eta(H_\gamma)T_{0,L},
\qquad
\|AT_{\gamma,L}-T_{\gamma,L}a_a\|\le C'(1+L)^M.
\tag{33}
$$

The product child current retains its internal power approximation and Dini modulus from (9); adding $\gamma\pi_\tau$ commutes with the model generator and only changes fixed smooth spectral factors as in (21). Duhamel applied to (33), followed by optimization of the internal cutoff $L$, transfers that modulus to its actual lift. The insertion and broad-filter errors have (23), and $B_V$ has (13). The principal energy term is also Dini: between the fixed reference factors it can be written using $H=H_\gamma-V_\gamma$, while $V_\gamma\in C^1(A)$. Thus

$$
\boxed{
\int_0^1
\|e^{itA}\eta(H_\gamma)B_\gamma\eta(H_\gamma)e^{-itA}
-\eta(H_\gamma)B_\gamma\eta(H_\gamma)\|
\,\frac{dt}{t}<\infty.
}
\tag{34}
$$

All statements are local on the chosen plateau. No global Dini inheritance under an arbitrary parent energy filter is used.

## Auxiliary atom removal

The compact Mourre estimate (31) makes $\mathcal E=\ker(H_\gamma-\tau)$ finite dimensional. If it vanishes, compact-error absorption about $\tau$ already gives a strict estimate. Otherwise choose compact smooth physical probes $u_1,\ldots,u_n$ separating $\mathcal E$. Let $\eta_0=1$ near $\tau$, with compact support strictly inside the Dini plateau, and set

$$
\phi_j=\eta_0(H_\gamma)u_j,
\qquad
W=\sum_{j=1}^n|\phi_j\rangle\langle\phi_j|.
\tag{35}
$$

The overlap with any $\tau$ eigenvector is unchanged by $\eta_0(H_\gamma)$, so $\mathcal E\cap\ker W=\{0\}$. The spatial calculus (22) gives $\phi_j\in\bigcap_{m\ge0}D(\rho^m)$; in particular the same chosen probes lie in $D(\rho^4)$ or any other prescribed fixed finite spatial weight. The constants depend on the chosen moment, and no uniform estimate as $m\to\infty$ is asserted. The raw annular estimate with one extra weight gives

$$
A:D(\rho^2)\longrightarrow D(\rho).
\tag{36}
$$

The nonlocal child factors are harmless here because the input and output cutoffs force both physical radii to be comparable to the same outer radius. Equations (12) and (36) give $\phi_j\in D(A^2)$, hence $W\in C^2(A)$. Its first current is finite rank and norm Lipschitz under $A$.

Only finitely many real $t$ can leave $\tau$ as an eigenvalue of $H_\gamma+tW$. For distinct such parameters $s,t$ and corresponding nonzero eigenvectors, self-adjointness gives

$$
(t-s)\langle W^{1/2}\psi_s,W^{1/2}\psi_t\rangle=0.
\tag{37}
$$

Each $W^{1/2}\psi_t$ is nonzero; otherwise $\psi_t\in\mathcal E\cap\ker W$. Therefore distinct bad parameters provide orthogonal nonzero vectors in $\operatorname{Ran}W$, and

$$
\#\{t\in\mathbb R:\tau\in\sigma_{\rm p}(H_\gamma+tW)\}
\le\operatorname{rank}W.
\tag{38}
$$

Choose a positive parameter outside this finite set. Arbitrarily small positive choices are available. This is an existence construction, not a numerical test for which candidate parameter succeeds.

The range of $W$ lies in a compact spectral subspace of $H_\gamma$ strictly inside the Dini plateau. That subspace reduces both $H_\gamma$ and $H_\gamma+tW$; outside it the operators agree. A sufficiently narrow reference energy factor $f(H_{\rm ref})$ therefore satisfies $\eta(H_\gamma)f(H_{\rm ref})=f(H_{\rm ref})$ for a plateau factor $\eta$. Since $f(H_{\rm ref})\in C^1(A)$, (34) and $W\in C^2(A)$ give the localized Dini current for $H_{\rm ref}$. Compact Mourre passes to this finite rank perturbation by the resolvent identity and functional calculus modulo compact operators.

Now $\mathbf1_{(\tau-\delta,\tau+\delta)}(H_{\rm ref})$ converges strongly to zero as $\delta\downarrow0$, because the atom at $\tau$ is absent. Its compression of the compact remainder tends to zero in norm. This gives a strict Mourre estimate on some interval $J$ containing $\tau$. The [local Dini criterion](local-mourre-dini-criterion.md) gives the reference LAP with $\langle A\rangle^{-q}$ weights, $q>1/2$. Interpolation of (12) gives $\langle A\rangle^q\rho^{-q}\in\mathcal B$ for $0\le q\le1$; taking $1/2<q\le\min\{s,1\}$ proves (4).

## Reconstruction boundary

The actual reference can be used without inventing a physical complementary projection. Let

$$
\mathcal H_{\rm op}=\bigoplus_{a\text{ proper}}
\bigl(\operatorname{Ran}\pi_\tau\otimes L^2_y\bigr),
\qquad J(f_a)_a=\sum_aI_af_a,
\tag{39}
$$

with all original cutoffs retained. Then $V_\gamma=\gamma JJ^*$ and the Gram operator $G=J^*J$ is not assumed to be the identity. Write $W=\Phi\Phi^*$ and $\mathcal T=(\sqrt\gamma J,\sqrt t\Phi)$. For nonreal $z$, the exact resolvent reconstruction is

$$
(H-z)^{-1}
=R_{\rm ref}(z)+R_{\rm ref}(z)\mathcal T
\bigl(1-\mathcal T^*R_{\rm ref}(z)\mathcal T\bigr)^{-1}
\mathcal T^*R_{\rm ref}(z),
\tag{40}
$$

where $R_{\rm ref}(z)=(H_{\rm ref}-z)^{-1}$. The finite source coordinates from $\Phi$ remain in this formula.

The threshold cancellation is explicit on the opening block. Put $K_\tau=\tau+T_y$, $K_{\tau,\gamma}=K_\tau+\gamma$ on the direct sum, and define the defect $\mathcal D=H_{\rm ref}J-JK_{\tau,\gamma}$ first on the cut channel core. Then

$$
\begin{aligned}
R_{\rm ref}(z)J
&=J(K_{\tau,\gamma}-z)^{-1}
-R_{\rm ref}(z)\mathcal D(K_{\tau,\gamma}-z)^{-1},\\
\bigl(1-\gamma J^*R_{\rm ref}(z)J\bigr)(K_{\tau,\gamma}-z)
&=K_\tau-z+\gamma(1-G)+\gamma J^*R_{\rm ref}(z)\mathcal D.
\end{aligned}
\tag{41}
$$

These identities are understood on that core and then on any weighted spaces justified for the displayed defect; no bounded unweighted Hamiltonian defect is asserted. The regular reference inverse is the completed input. The remaining operator in (40)--(41) contains the true opening threshold and must still be inverted, or reduced around its actual kernel, in a suitable weighted space. The reference Mourre estimate does not provide that step. In particular, it does not exclude a threshold eigenvector of the original $H$, and it does not resolve the loss in spatial weights caused by the available opening-to-continuous coupling estimate. Uniform threshold or growing-energy-window constants are also outside the result.
