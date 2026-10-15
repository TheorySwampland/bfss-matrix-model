# Growing energy exterior height

Date: 2026-10-16. Batch: 047. Status: a quantitative growing-window consequence of the actual compact-response derivative. The complete retained window has a polynomial exterior height budget and therefore a controlled polynomial height below the threshold-mesh scale. A vanishing error at a height comparable to that mesh is not established. The unit [entry](../ENTRY.md) was read in full. The deduction awaits independent review.

## Result

Let $E_*\ge1$ be an energy ceiling. Keep a fixed finite parent ordinary sum $\mathscr M$ with third row greater than four, and retain the complete child window

$$
\Pi_\Lambda=\mathbf1_{[0,\Lambda]}(A),\qquad
\Lambda\ge E_*+4\delta,
\tag{1}
$$

where $\delta>0$ is a chosen buffer. All child eigenspaces and relative angular degrees admitted by this window remain present. No lower open channel or nearby opening is removed. The buffer is unrelated to the smallest separation between two retained thresholds.

There is a polynomially large exterior radius $R_0$, depending on $E_*,\Lambda$, the finite parent angular scale, and $\delta^{\pm1}$, for which the actual exterior inverse exists on both physical sides throughout the energy window. For a compact physical source column, including the source and derivative norms specified below, its exact response satisfies

$$
\boxed{
\sup_{0\le x\le E_*}
\|\mathcal B(x\pm i\eta)-\mathcal B^\pm(x)\|
\le C_{\rm ht}\eta,
\qquad 0\le\eta\le\eta_0.
}
\tag{2}
$$

Here $\eta_0$ is a fixed fraction of the reserved complementary neighborhood. The usable constant (8) below is polynomial in the window and radius parameters and the specified source seminorms. It is independent of the number of retained thresholds, their minimum spacing, and their magnetic multiplicities. Numerical evaluation of the finite-word constants is not supplied.

In particular, take a fixed buffer, $\Lambda=E_*+O(1)$, a fixed parent ordinary sum, polynomial exterior and source-support radii, and polynomially normalized physical source columns and their energy derivatives. Then for some finite fixed exponent $K$,

$$
\boxed{C_{\rm ht}\le C(1+E_*)^K.}
\tag{3}
$$

The exponent is determined by the fixed word, filter, radius, and source budgets below; it is not a channel-count exponent. Equation (3) is sufficient to choose a controlled polynomial spectral height below $E_*^{-1/2}$. It does not assert $K<1/2$ and therefore does not imply a vanishing error at $\eta=cE_*^{-1/2}$.

## Exact physical response

Use the actual complementary inverse $R_Q(z)$, the retained/complementary block sources $s_P,s_Q$, the mixed form $b$, and the energy-independent normal form $B_{\rm nf}$. The source and regular term are exactly

$$
\begin{aligned}
C(z)=B_{\rm nf}^*[s_P(z)-b^*R_Q(z)s_Q(z)],\qquad
S(z)=P D_{L,z}C(z),\\
\mathcal E(z)=s_Q(\bar z)^*R_Q(z)s_Q(z)
+C(\bar z)^*H_zC(z),\\
\mathcal B(z)=\mathcal E(z)+S(\bar z)^*G_zS(z),\qquad
G_z=(K_0-z+V_z)^{-1}.
\end{aligned}
\tag{4}
$$

Here $V_z=V_{{\rm eff},z}$, $P,D_{L,z},H_z$ are the exact smooth-energy factors. Neither the complementary response nor the noncompact transformed-source tail is dropped. These are the same operators as in the accepted [compact-response derivative](positive-threshold-compact-response-c1.md); this note quantifies their dependence on the growing window.

Choose one fixed $1<s<5/4$ and put $q=4-s>11/4$. With $X_a=H^1_a$ and $Y_a=(X_{-a})^*$, define

$$
\begin{aligned}
\sigma_a&=\sup_z\|S(z)\|_{Y_a},&
\dot\sigma_s&=\sup_z\|S'(z)\|_{Y_s},&
\epsilon_1&=\sup_z\|\mathcal E'(z)\|,\\
C_4&=\sup_z\|V_z\|_{X_{-s}\to Y_q},&
\dot C_4&=\sup_z\|V_z'\|_{X_{-s}\to Y_q}.&&
\end{aligned}
\tag{5}
$$

The suprema include the reflected physical side and a slightly larger neighborhood where needed for differentiation. The formulas in [growing compact source budget](growing-compact-source-budget.md), equations (17), (19), and (22), give $\sigma_a,\dot\sigma_s,\epsilon_1$ from the actual initial source. For example a compact $L^2$ source supported at adapted radius at most $R_s$ has initial weighted norm at most $R_s^a\|s\|$. Form-dual collar sources retain the actual physical extension graph norm. Source amplitude, oscillation, and support radius cannot be omitted from a quantitative statement.

## Explicit height budget

The all-angular free estimate in [uniform free radial derivative](uniform-free-radial-derivative.md) gives

$$
\|R_z'\|_{Y_q\to X_{-q}}
\le\mathfrak C_q(E_*)R_0^{4-2q},\qquad
\mathfrak C_q(E_*)=4[1+2M b_0(q)+M^2b_1(q)],
\tag{6}
$$

where $M=E_*+2+q^2/2$,
$b_0(q)=2/\sqrt{(2q-1)(2q-2)}$, and
$b_1(q)=4/\sqrt{6(2q-3)(2q-4)}$.
The natural angular form estimate implies the same bound on the weaker radial $H^1/H^{-1}$ pair by inclusion. It holds for all closed as well as open retained thresholds; the nonnegative threshold shift does not enlarge $\mathfrak C_q$.

The sufficient radius conditions of [growing energy smooth elimination](growing-energy-smooth-elimination.md), equation (24), give

$$
M_G:=\sup_z\|G_z\|_{Y_s\to X_{-s}}
\le2K_sR_0^{2-2s},\qquad K_s\le C_s(1+E_*+\Lambda).
\tag{7}
$$

Put $U=2K_sR_0^{2-2s}\sigma_s$ and $J=\sigma_q+C_4U$. A fully specified composition budget is

$$
\boxed{
C_{\rm ht}
=\epsilon_1+2\dot\sigma_sU
+R_0^{2s-4}\left[
\mathfrak C_q(E_*)J^2+C_s\dot C_4U^2
\right].
}
\tag{8}
$$

The factor $R_0^{2s-4}$ in the last term is the actual inclusion $Y_q\hookrightarrow Y_s$; it was harmlessly suppressed in the fixed-window estimate. The same factor occurs in the free term because $4-2q=2s-4$.

To verify (8), retain the corrected sources

$$
u_z=G_zS(z),\qquad j_z=S(z)-V_zu_z.
$$

Their norms obey $\|u_z\|_{X_{-s}}\le U$ and $\|j_z\|_{Y_q}\le J$. The accepted exact derivative is

$$
\mathcal B'(z)=\mathcal E'(z)
+S'(\bar z)^*u_z+u_{\bar z}^*S'(z)
+j_{\bar z}^*R_z'j_z-u_{\bar z}^*V_z'u_z.
\tag{9}
$$

Applying (5)–(7), with the weighted inclusion, proves (8). Integrating along a vertical physical segment proves (2). The reflected bra is essential in (9), since lower open channels are present. No differentiation of a discontinuously changing channel list occurs.

If $\rho>0$ is the reserved distance to the boundary of the complementary holomorphy region, the strong four-weight Cauchy estimate gives

$$
\dot C_4\le C\rho^{-1}C_4^{\rm enlarged}.
\tag{10}
$$

One can take $\rho$ to be a fixed fraction of $\min(1,\delta)$. The larger-neighborhood four-weight budget is the same polynomial construction. Thus (10) introduces no retained-threshold denominator.

There is a sharper actual-source variant which avoids the quadratic energy cost in (6). Output smoothing in the exact filter gives the $L^2$ four-weight bound $C_4^{(2)}$ and corrected-source estimate in the elimination note, equations (21a)–(21c). For any fixed $2<t<4-s$, put

$$
J_t^{(2)}=p_{1,Q}\mathfrak d\,c_t
+C_4^{(2)}R_0^{t+s-4}U,
\qquad c_t=\sup_z\|C(z)\|_{Y_t}.
\tag{10a}
$$

Then the actual corrected source satisfies $\|j_z\|_{L^2_t}\le J_t^{(2)}$, including its full tail, and one may replace (8) by

$$
\boxed{
C_{\rm ht}^{(2)}
=\epsilon_1+2\dot\sigma_sU
+b_1(t)R_0^{4-2t}(J_t^{(2)})^2
+C_s\dot C_4R_0^{2s-4}U^2.
}
\tag{10b}
$$

The factor $p_{1,Q}$ is the actual $Y_t\to L^2_t$ filter norm, bounded by $CH$; $\mathfrak d\le2$ is defined in (12). All these factors are retained. The free kernel estimate used in (10b) has no energy factor. Its channelwise $1/\nu$ improvement can also be kept if the corresponding angular components of $j_z$ are controlled. This refinement remains a complete-window statement and does not discard components fed into lower channels by the interaction.

## Polynomial dependence

The new input [growing child window word bound](growing-child-window-word-bound.md) proves, uniformly on the entire actual child sum $\mu_2>2$,

$$
\|\langle B\rangle^a\partial_B^m\Pi_\Lambda\|
\le C_{a,m}(1+\Lambda)^{a+2m}.
\tag{11}
$$

The sharper first-derivative bound gives child angular size at most $C(1+\Lambda)^{3/2}$. Consequently all admitted relative angular degrees have polynomial size at fixed parent ordinary type. Every fixed finite source word, cutoff derivative, and Gram derivative in the actual four-power calculation has a polynomial budget. This supplies the growing-window control that finiteness and Schwartz regularity alone would not provide.

The complementary onset is polynomial as well. Its local Schur inverse is controlled once $R_0\ge C(1+E_*+\delta)$; the lower comparison error is at most $C(1+E_*+\delta)R_0^{-5/2}$. Applying it above the complete buffered child cutoff, adding the regular and noncommuting gaps, and absorbing the fixed IMS and Gram errors yields the explicit onset conditions in the elimination note. The gap is on the full actual complement.

For clarity, a usable list of the subsequent elimination factors is

$$
\begin{aligned}
e_Q&\le C_Q,& p_Q&\le C_QH,\\
p_{N,Q}&\le C_{N,Q}(1+c+\Lambda+d/R_0^2)^{n-1}H^n,
&n&=\lceil(N+1)/2\rceil,\\
\mathfrak d&=(1-C_Qe_Qw_QR_0^{-5/2})^{-1}\le2,
&H&=1+c+E_*+\Lambda,\qquad c\le2+2Q^2.
\end{aligned}
\tag{12}
$$

Here $Q$ is a fixed sufficiently large weight range, $N$ the fixed derivative order required by the finite source proof, $d=\|D\|$, and $w_Q$ the original $5/2$ gain budget. The exact four-weight constant is bounded by

$$
\boxed{
C_4\le A_{N,Q}p_{N,Q}^2
+C_QR_0^{-1}p_Q^2w_Q^2e_Q\mathfrak d,
}
\tag{13}
$$

with

$$
A_{N,Q}=C_{N,Q}[a_N+R_c^{3/2}w_Q+s_Q\Psi_Q(\kappa)],
\qquad R_c\le CR_0.
\tag{14}
$$

The far-annulus budget $a_N$, original budget $w_Q$, and separated-support budget $s_Q$ are finite polynomials in the energy, child-word, angular, and complementary-gap parameters. The explicit exponential sum $\Psi_Q(\kappa)$ is bounded by a fixed power of $1+\kappa^{-1}$, with $\kappa=c\min(1,\sqrt\delta)$. The compact transition contributes $R_c^{3/2}w_Q$ and remains in (14).

The exterior inverse uses $R_0^{1/2}\ge C_sH^3w_Q$, as well as the elliptic smallness and geometric onset conditions. These are polynomial radius requirements because the upper budgets for $w_Q$ are independent of subsequent increases of $R_0$. This avoids using the collar-dependent four-weight constant itself as a radius-small perturbation.

Finally, the source formulas retain the complementary gap, mixed form, normal-form derivative, smooth filter, and both varying source factors. Their norms are polynomial under the source normalization stated above. Combining these facts with (8), or the sharper (10b), proves (3). The argument gives a usable product budget. The fixed finite word list determines its degree, but this batch has not enumerated that degree as one numerical value of $K$ or evaluated its geometric prefactor.

## Height below the mesh

Suppose (3) holds and the desired response error is $\varepsilon(E_*)=(1+E_*)^{-\beta}$ with $\beta>0$. A usable height is

$$
\boxed{
\eta(E_*)\le
\min\left\{
\eta_0,\ (1+E_*)^{-1/2},\ C^{-1}(1+E_*)^{-(K+\beta)}
\right\}.
}
\tag{15}
$$

Then (2) gives an error at most $(1+E_*)^{-\beta}$, uniformly across the entire retained physical window. Equivalently, use any polynomial exponent greater than both $1/2$ and $K+\beta$. This is an actual quantitative bridge to a height at or below the threshold-mesh scale; its constants belong to the regular exterior problem and its actual source response.

At the particular height $\eta=cE_*^{-1/2}$, the current majorant is $O(E_*^{K-1/2})$. It proves decay only if the actual total budget is $o(E_*^{1/2})$. A comparison beginning at height $(\log E_*)E_*^{-1/2}$ would similarly require $C_{\rm ht}=o(E_*^{1/2}/\log E_*)$. No such growth reduction is supplied by the polynomial bookkeeping alone.

## Concrete radius dependency

The source-radius cost has a simple exact free example. Fix one centrifugal channel on $r>R$, choose a nonzero smooth $f$ supported in $2<r<3$, and set

$$
f_R(r)=R^{-1/2}f(r/R),\qquad \|f_R\|_2=\|f\|_2.
$$

At that channel's opening, dilation gives

$$
B_R(\zeta):=\langle f_R,(H_{\nu,R}-\zeta)^{-1}f_R\rangle
=R^2 b_\nu(R^2\zeta),\qquad
B_R'(0)=R^4 b_\nu'(0)>0.
\tag{16}
$$

The derivative is finite because $\nu\ge7/2$; it is the squared $L^2$ norm of the zero-energy Green solution. Thus even normalized compact sources can have a response derivative growing like $R^4$ when their collar is dilated. This matches the free term of (8): a weighted source norm of order $R^q$, squared and multiplied by $R^{4-2q}$, gives $R^4$.

There is also a direct finite-height comparison. Positivity at zero and the spectral theorem give

$$
B_R(0)=R^2b_\nu(0),\qquad
|B_R(i\eta)|\le\eta^{-1}\|f\|^2.
\tag{17}
$$

For fixed $\nu$ and $R^2\gg E_*^{1/2}$, the difference at $\eta=E_*^{-1/2}$ therefore cannot tend to zero. If $\nu$ also grows, the variational inequality gives $b_\nu(0)\ge c_f/(1+\nu^2)$, so the same conclusion follows whenever $R^2/(1+\nu^2)\gg E_*^{1/2}$. This free-channel example identifies a genuine source/radius dependency of the estimate. It is not a counterexample for a particular BFSS core-forcing family; that family could have additional cancellation or normalization.

The free kernel bound has an extra factor $O(\nu^{-1})$ in the $L^2$ derivative norm. Exploiting it in the actual response requires control of the angular components of the corrected source $j_z$, including any low-angular components generated by $V_z$. The remaining source, elliptic, and $V_z'$ terms in (9) also remain. Uniformity in angular order alone does not supply these source-specific gains.

## Scope

The estimates concern the regular physical exterior response with its full complementary and smooth-energy reconstruction. They control neither an unweighted outgoing field's $L^2$ boundary value nor a later inverse of the global core matching operator. That matching inverse may be singular at a genuine eigenvalue. No continuation through the spectral cut, resonance exclusion, or positive-eigenvalue existence or absence follows from (2) or (15).
