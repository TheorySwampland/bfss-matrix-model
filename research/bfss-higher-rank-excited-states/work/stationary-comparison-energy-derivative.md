# Stationary comparison energy derivative

Date: 2026-10-16. Batch: 048. Status: an exact mixed-commutator framework for the derivative of the binary comparison error, a proved two-row Green estimate on a strictly open exact-child window, and an exact factorization preserving the small residual under coefficient normalization. The passage from the actual Cook error to the complete incoming-test Cauchy error remains unproved. The unit [ENTRY](../ENTRY.md) was reread in full. No previous certificate was rerun.

## Modulation and energy

Write $H=\mathbb H_h$ and retain the exact binary comparison $K=A_h+|p_y|^2/2$ and its isometric intertwiner $W$. The [actual terminal channel completion](binary-terminal-channel-completion.md) uses

$$
v^\sharp(t)=\sum_{i=0}^3J_i(t)u_i(t)+Wu_4(t).
\tag{1}
$$

It has the same initial preparation and asymptotic coefficient as the [fifth-order comparison](binary-fifth-order-comparison.md). The terminal source is $(F_4-W)r_3u_3$, rather than $(HF_4-F_4K-ih\dot F_4)u_4$. The birth-time comparison bounds it by $Ch^6(1+t)^{-3}$. Together with the refined capture remainder, this gives the first-moment estimate used here:

$$
\mathcal R_h(t)=(H-ih\partial_t)v^\sharp(t),
\qquad
\int_0^\infty(1+t)\|\mathcal R_h(t)\|\,dt\le Ch^6.
\tag{2}
$$

For a bounded captured input family, interpret $\mathcal R_h(t)$ as its source operator; the same formulas hold for a single prepared vector. This note does not identify (2) with a stationary weighted source at a prescribed energy.

The physical comparison error is

$$
\mathcal D_h=Wa_{\rm out}-J_0(0)
=\frac ih\int_0^\infty e^{itH/h}\mathcal R_h(t)\,dt.
\tag{3}
$$

Its external modulation

$$
\mathcal D_h(\omega)
=\frac ih\int_0^\infty e^{it\omega/h}e^{itH/h}\mathcal R_h(t)\,dt
\tag{4}
$$

satisfies $\|\mathcal D_h(0)\|=O(h^5)$ and $\|\partial_\omega\mathcal D_h(\omega)\|=O(h^4)$ by (2). This is a genuine physical operator estimate. The auxiliary frequency $\omega$ has not yet been identified with the simultaneous physical and input spectral energy of a stationary comparison.

## Exact energy conjugate

On a strict outer momentum annulus, put

$$
T_K=\frac12\left(y\cdot\frac{p_y}{|p_y|^2}
+\frac{p_y}{|p_y|^2}\cdot y\right).
\tag{5}
$$

Work first on a smooth core inside the annulus; exterior momentum cutoffs introduce only their displayed collar terms. The exact child commutes with every factor in (5). In dimension $d=9$, the outer momentum expression is

$$
T_K=ih\left(r^{-1}\partial_r+\frac7{2r^2}\right).
\tag{6}
$$

The exact coarea transform multiplies the radial Fourier coefficient by $r^{7/2}$ and sets $E=\lambda+r^2/2$, where $\lambda$ is the exact child spectral variable. Consequently

$$
\mathscr F_KT_K\mathscr F_K^{-1}=ih\nabla_E,
\qquad [T_K,K]=ih.
\tag{7}
$$

The derivative is covariant if the channel fiber basis varies with energy. It includes the coarea half-density; a derivative of the bare radial Fourier coefficient has a different connection term. No child momentum commutator is used.

Let $P_{\rm ch}=WW^*$ and define $T_H=WT_KW^*$ on this actual reducing channel. This gives a precise output energy derivative, but is not an independent local estimate for that unbounded operator. Projection by $W^*$ only measures $P_{\rm ch}\mathcal D_h$; it does not control the physical complement $(I-P_{\rm ch})\mathcal D_h$.

For the following identity write $\mathcal R_h(t)=F_h(t)e^{-itK/h}$ on a common input core. Then

$$
\boxed{
T_H P_{\rm ch}\mathcal D_h- P_{\rm ch}\mathcal D_hT_K
=\frac ih\int_0^\infty e^{itH/h}
\bigl(T_HP_{\rm ch}F_h(t)-P_{\rm ch}F_h(t)T_K\bigr)
e^{-itK/h}\,dt.
}
\tag{8}
$$

Indeed, commuting $T_H$ through $e^{itH/h}$ gives $-t$, while commuting the input $T_K$ through $e^{-itK/h}$ gives the same term with the opposite sign. They cancel. The equality is first a quadratic-form identity on compact energy cores; an integrable graph bound on its right side and closedness of the energy derivative justify the operator statement.

The same cancellation is visible in a double spectral kernel. The phase is $e^{it(E-\lambda)/h}$, whereas the derivative along the energy diagonal is $\partial_E+\partial_\lambda$. That derivative kills the phase. The first moment in (2) controls the phase contribution to an output-energy derivative with the input held fixed; it does not control the remaining derivative of the source kernel along the diagonal.

## Sufficient error estimate

Suppose the actual residual obeys, on the stated source domain,

$$
\begin{aligned}
\int_0^\infty\|F_h(t)\|\,dt&\le Ch^6,\\
\int_0^\infty
\|T_HP_{\rm ch}F_h(t)-P_{\rm ch}F_h(t)T_K\|\,dt&\le Ch^6.
\end{aligned}
\tag{9}
$$

Equivalently, this condition can be tested directly on the proved physical residual in (2), without declaring it to be a stationary source. Put $\widehat{\mathcal R}_h(t)=\mathscr F_KW^*\mathcal R_h(t)$. The precise missing bound is

$$
\int_0^\infty
\bigl\|ih\nabla_E\widehat{\mathcal R}_h(t)
-\widehat{\mathcal R}_h(t)T_K
-t\widehat{\mathcal R}_h(t)\bigr\|\,dt
\le Ch^6
\tag{9a}
$$

on the common input energy graph. The established first moment bounds the last term. It does not bound the first two. In the two-sided formulation their explicit time terms cancel, giving exactly (9); no loss of the propagated input derivative is allowed.

For captured inputs with $\|f_h\|+\|T_Kf_h\|\le C$, (8) gives the channel spectral error

$$
e_h=\mathscr F_KW^*\mathcal D_hf_h,
\qquad
\boxed{\|e_h\|_{L^2_E}=O(h^5),\quad
\|\nabla_Ee_h\|_{L^2_E}=O(h^4).}
\tag{10}
$$

These are error estimates; separate bounds for the derivatives of the two compared responses are not substituted. The second estimate is an $H^1$ bound, not a pointwise derivative bound. On $[E_0-r_h,E_0+r_h]$, one-dimensional Hilbert-valued interpolation yields

$$
\boxed{
\|e_h(E_0)\|
\le C\left(h^{9/2}+h^5r_h^{-1/2}\right).
}
\tag{11}
$$

In particular $r_h\gtrsim h$ gives $O(h^{9/2})=o(h^{13/3})$. For a normalized energy envelope of width $\delta$, (7) gives $\|T_Kf_{h,\delta}\|\le C(1+h/\delta)$, including a bounded phase-center term. Thus $\delta\gtrsim h$ preserves the required input graph. The actual [capture restriction](sharp-energy-capture-obstruction.md) must still hold for the chosen envelope; differentiating an energy-dependent preparation or its normalization cannot be omitted.

There is a stronger operator conclusion only under a stronger identification. If the compared operator is exactly decomposable between the two energy representations, and (8) is bounded by $Ch^5$ on the base $L^2$ spaces, then its multiplier $d_h(E)$ satisfies

$$
\|d_h\|_{L^\infty_E}=O(h^5),
\qquad
\|\nabla_E^{\rm Hom}d_h\|_{L^\infty_E}=O(h^4).
\tag{12}
$$

The existing captured preparation error is not known to have this decomposability. In particular the retained adjustment $a_{\rm out}=A_{\rm out}f$ need not commute with $K$. Already its first insertion has

$$
[K,A_1]= -\frac ih\int_0^\infty
e^{itK/h}[K,r_0(t)]e^{-itK/h}\,dt,
\tag{13}
$$

whenever this expression is defined. The actual position, phase-space, and time-dependent capture factors do not commute with $K$. Equation (13) identifies energy mixing; it does not claim that $A_{\rm out}$ lacks energy regularity.

A constructive retained target is instead $[T_K,r_i]$. For example, $[T_K,\phi(K)]=ih\phi'(K)$ exactly, and child-only factors commute with $T_K$. On a captured outer region $|y|\asymp R$, the commutator with an outer coefficient differentiated on scale $R$ has no extra factor $R$: the factor $y$ in (5) compensates its $R^{-1}$ derivative. If the actual filtered source maps satisfy $\|[T_K,r_i(t)]\|\le Ch^3R_t^{-2}$ on their nested source graphs, the exact interaction-picture recursion gives $\|[T_K,A_i(t)]\|\le Ch^{i+1}$ and hence $\|[T_K,A_{\rm out}]\|=O(h^2)$. This controls spectral variation of the retained correction without assuming energy diagonality. The stated commutator estimate must include the actual Sylvester output, cutoff restoration and source ranges; the external-center derivative estimates alone are not that estimate.

To isolate the physical part of (9), choose an actual localized exterior time observable $T_{\rm ext}$ and put

$$
L_h=W^*T_{\rm ext}-T_KW^*.
\tag{14}
$$

Then the output-channel mixed residual is exactly

$$
T_KW^*F_h-W^*F_hT_K
=W^*(T_{\rm ext}F_h-F_hT_K)-L_hF_h.
\tag{15}
$$

The first term involves only an actual exterior commutator on the captured residual. The second is a source-specific comparison of the physical and asymptotic time observables. Defining $T_H$ by $W$ does not estimate it. Formula (15) gives a concrete way to prove (9) without treating $T_H$ as an already controlled local differential operator.

## Terminal energy graph

One part of that graph can be estimated directly for the actual terminal replacement. Put $B_4(t)=W^*F_4(t)$ and $b_4(t)=r_3(t)u_3(t)$. Its captured birth seminorm satisfies $\mathcal N_t(b_4)\le Ch^5R_t^{-2}$. The explicit captured-source class is stable under $T_K-t$, with

$$
\mathcal N_t((T_K-t)b_4)\le C R_t\mathcal N_t(b_4).
\tag{15a}
$$

To see this, use its finite outer decomposition $b_\alpha(p_y)q_{\alpha,t}(y)g_\alpha$, with $q_{\alpha,t}$ supported at $|y|\le CR_t$ and momentum bounded away from zero. Commuting $y$ through $b_\alpha(p_y)$ adds $ih\partial_pb_\alpha$; multiplication by $yq_{\alpha,t}$ costs $R_t$. Child-only factors commute, while a smooth total-energy filter contributes $ih\phi'(K)$. The same fixed margins and finite differentiated source class therefore apply. This assertion concerns the displayed captured birth, not an uncontrolled discarded tail.

The already proved coarse birth-time comparison consequently bounds

$$
\|(B_4-I)(T_K-t)b_4\|
\le \frac{Ch}{R_t}\mathcal N_t((T_K-t)b_4)
\le Ch^6R_t^{-2}.
\tag{15b}
$$

This is time integrable. The exact terminal decomposition is

$$
(T_K-t)(B_4-I)b_4
=(B_4-I)(T_K-t)b_4+[T_K,B_4]b_4.
\tag{15c}
$$

Thus the minimal additional terminal estimate is $\|[T_K,B_4(t)]g\|\le Ch\mathcal N_t(g)$, or just its integrated version on $b_4$. Norm closeness $B_4-I=O(h/R_t)$ does not imply this commutator estimate.

The coarse Cook identity does provide a Volterra expression on every future-captured birth,

$$
B_4(t)-I=-\frac ih\int_t^\infty
e^{i(s-t)K/h}W^*E_{4,2}(s)e^{-i(s-t)K/h}\,ds,
\tag{15d}
$$

but its $T_K$ commutator still contains $T_KW^*E_{4,2}-W^*E_{4,2}T_K$. No closed retained Volterra equation for this term follows from the norm estimate. Such a closure would require a controlled retained factorization of the transformed defect and its mixed commutator.

The high-output shortcut does not currently provide that factorization. Exact intertwining does annihilate $\mathbf1_I(K)W^*q(H)$ when the **global** spectral supports are disjoint. In the actual Sylvester construction, however, $q_i$ is a function of the local moving covariant generator: it contains the boosted laboratory operator and the Kato-frame term. It is not $q_i(H)$.

The leading frame mismatch has an exact cancellation, but that cancellation is insufficient for the proposed shortcut. On the common captured interior, write the laboratory generator in the same physical moving coordinates as

$$
\overline H=\mathfrak H+B+\tfrac12|v|^2,
\qquad B=v\cdot p+ihG,
\qquad \nabla_v T=v\cdot\partial_yT-[G,T].
\tag{15e}
$$

The original fast projection obeys $[G,P]=v\cdot\partial_yP$, so $[B,P]=0$ exactly: the off-diagonal boost term and the Kato term cancel. For the actual spectral multiplier, the corresponding identity is instead

$$
[B,q(\mathfrak H)]
=-ih\,Dq(\mathfrak H)[\nabla_v\mathfrak H].
\tag{15f}
$$

Here $Dq$ is the Fréchet derivative of smooth functional calculus. Its resolvent formula inserts $\nabla_v\mathfrak H$ between two resolvents; in the transported block its mixed insertion is the actual $\nabla_v C$, bounded by $O(hR^{-2})$ in the weighted form, rather than identically zero. The common-interior collar errors already have arbitrary order. Thus the existing calculus gives finite-order control of (15f), not arbitrary-order global/moving spectral-filter compatibility. On a fluctuation-momentum patch $|p|\le a$ and a target laboratory-energy window below $\Lambda$, choosing the high threshold $b>\Lambda-|v|^2/2+|v|a+\delta$ and then $cR_0>b$ removes reference spectral overlap. It does not remove (15f). No nonzero BFSS mismatch coefficient is asserted here; an additional cancellation or spectral rotation for the actual source would be needed to prove the proposed annihilation.

Moreover the actual improved defects contain $T_iE-ih\partial_tY$ and product subtractions, not only high-output factors. Therefore the other terms $W^*\mathcal E_i u_i$ and the physical capture remainder in (2) retain their own mixed energy graphs in (9a). Equations (15b)--(15c) isolate a controlled terminal contribution and the concrete missing commutator without claiming that the whole condition has closed.

## Two physical rows on an open window

There is an exact comparison-operator estimate that avoids a generic trace loss. Split the outer Cartesian variable into a chosen normal coordinate $s$ and transverse variables. Write

$$
K=-\frac{h^2}{2}\partial_s^2+B_h,
\qquad B_h=A_h+\frac{|p_\perp|^2}{2}.
\tag{16}
$$

Choose a fixed reducing spectral window $\Pi$ for $B_h$ and an energy interval $I$ such that

$$
\kappa^2\le 2(E-B_h)\le\kappa_1^2
\quad\text{on }\operatorname{Ran}\Pi,\qquad E\in I,
\tag{17}
$$

with $0<\kappa<\kappa_1<\infty$. All child spectra and degeneracies in this window are exact. Put $D(E)=\sqrt{2(E-B_h)}\Pi$. The full-line incoming and outgoing Green kernels on this window are

$$
R_0^\pm(s,t;E)
=\frac{\pm i}{hD(E)}
\exp\left(\frac{\pm iD(E)|s-t|}{h}\right).
\tag{18}
$$

The jump of the first derivative verifies $(K-E)R_0^\pm=\Pi$ exactly. For the complete comparison pair $\mathcal C_{s_0}u=(u(s_0),-ih\partial_su(s_0))$, functional calculus and $D'=D^{-1}$ give

$$
\begin{aligned}
\|\mathcal C_{s_0}R_0^\pm(E)f\|
&\le \frac Ch\int\|f(t)\|\,dt,\\
\|\partial_E[\mathcal C_{s_0}R_0^\pm(E)]f\|
&\le C\int\left(h^{-1}+h^{-2}|t-s_0|\right)\|f(t)\|\,dt.
\end{aligned}
\tag{19}
$$

For the momentum row, the factor $D$ from differentiation cancels $D^{-1}$ in (18). Its energy derivative is controlled by the phase derivative in (19). This proves both rows together; no bulk-to-boundary restriction theorem is used.

Consequently a differentiable actual comparison source satisfying

$$
\int(1+|t-s_0|)\|f(E,t)\|\,dt\le Ch^6,
\qquad
\int\|\nabla_E f(E,t)\|\,dt\le Ch^5
\tag{20}
$$

has

$$
\boxed{
\|\mathcal C_{s_0}R_0^\pm f\|=O(h^5),
\qquad
\|\nabla_E(\mathcal C_{s_0}R_0^\pm f)\|=O(h^4).
}
\tag{21}
$$

The unit-current homogeneous columns are $D^{-1/2}e^{\pm iD(s-s_0)/h}$. Their two rows at the anchor are $(D^{-1/2},\pm D^{1/2})$, with bounded normalization and energy derivative on (17). At a bounded nonzero distance their derivative costs at most $h^{-1}$. Thus the energy normalization in (19)--(21) includes both signs and both physical comparison rows.

These are proved estimates for the exact binary comparison on the specified strictly open window. They are not yet estimates for every physical fast row or every channel of the global field. They do not pass through a vanishing normal root. A curved physical cut, the actual endpoint reconstruction, the eliminated fast response, and the complementary channel components require their own bounded identifications.

For an actual effective exterior inverse $G^\pm$ with interaction $V^\pm$, its exact corrected free source is

$$
j=f-V^\pm G^\pm f,
\quad
\nabla_Ej=f'- (V^\pm)'G^\pm f
-V^\pm(G^\pm)'f-V^\pm G^\pm f'.
\tag{22}
$$

The established four-weight interaction gain, together with its actual Hilbert-valued output reconstruction, gives a first spatial moment after the corresponding radial or Cartesian channel identification: weighted $L^2$ exponent $q>3/2$ suffices for $L^1$ with one normal moment. A form-dual weight alone is insufficient for this step. The available exponent $q=4-s_0>11/4$ is stronger. It does not by itself prove the $h^6$ and $h^5$ grades in (20) for $j,j'$. Those grades retain the actual inverse, interaction derivative, source derivative, and their growing-window constants. In particular, polynomial dependence on the physical energy or growing child window can consume powers of $h$. Applying (19) to $j$ keeps the small source factor; replacing this step by two independent compact-response $C^1$ bounds loses it.

## Exact normalized difference

There is an analogous stationary formulation which preserves that factor algebraically. Let $J(E)$ be a physical reference column on a fixed differentiable source space, $F(E)$ its residual, and $R(E)$ a specified exact correction. Put

$$
Z=J-RF,
\quad B=\Gamma\mathcal C_-J,
\quad A=\Gamma\mathcal C_-Z=B-\Gamma\mathcal C_-RF,
\tag{23}
$$

and suppose the displayed source matrices are invertible. Both $\Gamma$ and $\mathcal C_-$ retain their original energy-dependent physical conventions. Define $Q=I-JB^{-1}\Gamma\mathcal C_-$. Direct subtraction gives

$$
\boxed{ZA^{-1}-JB^{-1}=-QRF A^{-1}.}
\tag{24}
$$

For any other complete physical section pair $\mathcal C_\Sigma(E)$, the derivative of this difference is exactly

$$
\begin{aligned}
\nabla_E\bigl[\mathcal C_\Sigma(ZA^{-1}-JB^{-1})\bigr]
={}&-\bigl[(\mathcal C_\Sigma Q)'RF
+\mathcal C_\Sigma Q R'F
+\mathcal C_\Sigma Q RF'\bigr]A^{-1}\\
&+\mathcal C_\Sigma QRF A^{-1}A'A^{-1}.
\end{aligned}
\tag{25}
$$

Every term contains the small residual or its derivative. This is the correct comparison before estimating source normalization; separate estimates for the two large columns are unnecessary. The derivative of an input $a(E)$ adds the final difference times $a'(E)$.

For a cutoff local jet, the source derivative itself is

$$
F=\chi(E)(H-E)J(E),\qquad
F'=\chi'(H-E)J+\chi\bigl((H-E)J'-J\bigr).
\tag{26}
$$

The term $-\chi J$ must be canceled to the appropriate order by the differentiated jet equation. A uniform $O(h^6)$ residual alone does not prove $F'=O(h^5)$. Differentiable common source coordinates are also required: an energy-varying sharp spectral source projector can jump when its cutoff eigenvalues cross.

Sufficient full-pair estimates are

$$
\|\mathcal C_\Sigma R\|_{X_0\to Y_\Sigma}\le Ch^{-1},
\qquad
\|\nabla_E(\mathcal C_\Sigma R)\|_{X_1\to Y_\Sigma}\le Ch^{-2},
\quad F=O_{X_1}(h^6),\quad F'=O_{X_0}(h^5),
\tag{27}
$$

together with bounded normalization factors and their displayed product derivatives. Then the unnormalized pair difference is $O(h^5)$ and its derivative is $O(h^4)$. Formula (25) specifies the additional normalization terms to retain. The strict-open theorem proves the model instance of (27) with $X_0=L^1$ and $X_1$ the first-moment source space.

## Local inverse and trace loss

The [connected local inverse](stationary-connected-source-realization.md) can be given a definite analytic energy choice on a small interval. Choose buffered domains $\Omega_a\Subset\Omega_b$, let $\mathcal E$ be bounded zero extension of $L^2(\Omega_a)$ into $L^2(\Omega_b)$, and set

$$
K_0=\operatorname{res}_{\Omega_a}\mathcal R_{E_0}\mathcal E.
\tag{28}
$$

The buffered local estimate gives $\|K_0\|_{L^2\to H_h^2}\le Ch^{-1}$ and $(H-E_0)K_0=I$ on $\Omega_a$. Hence, for $|E-E_0|\le ch$ with $c$ sufficiently small,

$$
\boxed{
K_E=K_0[I-(E-E_0)K_0]^{-1},
\quad (H-E)K_E=I,
\quad K_E'=K_E^2.
}
\tag{29}
$$

This constructs an actual selected local analytic family. It is not an identity for every previously selected duality inverse and does not turn a local right inverse into the global incoming or outgoing resolvent. Its interior estimates are $K_E=O(h^{-1})$, $K_E'=O(h^{-2})$ in the local $H_h^2$ graph. The available generic complete trace estimate adds $h^{-1/2}$, giving

$$
\|\mathcal C_\Sigma K_E\|\lesssim h^{-3/2},
\qquad
\|\mathcal C_\Sigma K_E'\|\lesssim h^{-5/2}.
\tag{30}
$$

Thus $F=O(h^6)$ and $F'=O(h^5)$ give only an $O(h^{7/2})$ complete-pair derivative by this argument. One more residual order would give $O(h^{9/2})$ with the same generic bounds; alternatively the actual correction must satisfy a trace estimate of the form (27).

The trace issue is genuine even for a free nontrapping operator. For $P(E)=-h^2\Delta-E$ on $\mathbb R^2$, take smooth compact cutoffs with $x\chi\ne0$ and $\psi(0)\ne0$, and set

$$
w=h^5h^{-1/4}\chi(x)\psi(y/\sqrt h)e^{i\sqrt E x/h},
\qquad F=-P(E)w.
\tag{31}
$$

Then $F=O_{L^2}(h^6)$, $F'=O_{L^2}(h^5)$, and $w=-R^\pm(E)F$, while on $\Sigma=\{y=0\}$,

$$
\|\gamma_\Sigma w'\|\asymp h^{15/4}.
\tag{32}
$$

The normal direction is glancing for this packet. Its value row already exceeds an $O(h^4)$ bound. Strict openness must therefore control the actual correction at the cut, not merely the leading local detector before the full resolvent response.

## Global source and return

For outgoing-amplitude normalization, a genuine reference field $J_{\rm out}(E)$ with the prescribed outgoing tail is corrected using the incoming boundary resolvent:

$$
\Psi_{\rm out}(E)=J_{\rm out}(E)-R^-(E)(H-E)J_{\rm out}(E),
\tag{33}
$$

with the established kernel normalization and solvability conditions retained. The correction has only incoming asymptotic amplitudes, so it preserves the outgoing one. A local jet's interior residual is not automatically the global source in (33); its connecting collars and every cutoff commutator remain. For a compactly supported reference $J$ and its entire source, $R^\pm(E)(H-E)J=J$ away from the corresponding eigenfield ambiguity, so this procedure gives zero rather than a nonzero scattering column.

Equivalently, write the actual complete return equation from [the reverse-port construction](stationary-reverse-port-return.md) as

$$
L(E)a_-(E)=T_{\rm in}(E)\alpha(E),
\qquad L=I-R_eR_i.
\tag{34}
$$

Its derivative satisfies the exact equation

$$
L a_-'
=T_{\rm in}'\alpha+T_{\rm in}\alpha'
+(R_eR_i)'a_-.
\tag{35}
$$

A distinguished solution also differentiates its kernel normalization; a varying pseudoinverse cannot be differentiated as an ordinary inverse without that condition. For the outgoing-normalized alternative, $\alpha=S_{\rm gl}^*v$, so $\alpha'=(S_{\rm gl}^*)'v+S_{\rm gl}^*v'$. Unitarity bounds $S_{\rm gl}$, not its derivative or the inverse needed in (35). The exact complete return has norm one, and no uniform bound for this differentiated solve follows from the local passage coefficient.

This also preserves the normal-sign distinction: a positive-normal local detector propagated backward remains positive-normal. A wave physically incident from that same binary end has the opposite normal sign. Formula (33), or the actual outgoing-normalized return solution, is the correct alternative when comparing to the former; fixing an outgoing open amplitude does not set its unobserved finite-cut components to zero.

The new positive results are the mixed-error criterion (8)--(11), the exact-child two-row estimate (19)--(21), the normalization factorization (24)--(25), and the selected analytic local family (29). The remaining actual inputs are the mixed residual estimate (9), or a genuine stationary source satisfying (20)/(27), followed by the complete physical reconstruction and differentiated return. The improved first time moment supplies the modulation derivative (4) but does not alone supply those inputs.
