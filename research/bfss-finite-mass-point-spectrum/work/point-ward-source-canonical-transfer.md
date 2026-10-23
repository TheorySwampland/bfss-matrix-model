# Canonical transfer of the actual Ward source

**Batch 82 correction.** The later [charge-scale theorem](point-ward-capture-scale.md) bounds the low-window source by $O_N(q)$ along a fixed-rank primitive point sequence. The $\ell$-normalized transfer below remains valid, but its positive-fraction premise is impossible at fixed rank. The new $q$-normalized transfer uses a sufficiently slowly shrinking window and has no proved positive source capture. The [resonant conditional mean](point-resonant-conditional-mean.md) explains why positivity alone does not supply that capture.

## Result and scope

At a fixed rank, the actual physical Ward source in a specified shrinking relative-energy shell can be transferred into the original exterior canonical resonance without an upper position-moment assumption. The transfer retains the source's norm relative to the full curvature leakage, including when that norm tends to zero. Thus the physical-to-canonical capture step is available for this source; a lower bound for its physical capture is still missing.

Fix a rank $N$ and a hypothetical primitive positive point sequence

$$
H\Psi_j=q_j^2\Psi_j,\qquad q_j\downarrow0,\qquad
Q_\alpha\Psi_j=q_j\Psi_j\Gamma_\alpha,\qquad
\|\Psi_j\|_{\rm col}=1.
\tag{1}
$$

Write $\ell_j=\|R_j\|_{\rm rms,col}^2$ for its physical curvature leakage and $W_j$ for its full sixteen-charge resonant Ward component. The accepted fixed-rank results give

$$
\ell_j\longrightarrow\infty,\qquad
q_j\ell_j\longrightarrow\infty,\qquad
\langle\rho\rangle_{\Psi_j}\le C_N(1+\ell_j),
\qquad \rho=(1+r^2)^{1/2}.
\tag{2}
$$

Take a fixed $0\le\chi\le1$ in $C_c^\infty((-2,2))$ equal to one on $[-1,1]$. Define the actual shrinking source

$$
\delta_j=\sqrt{q_j},\qquad
Z_j=\chi\left(\frac{H/q_j^2-1}{\delta_j}\right)W_j,
\qquad
Y_j=\frac{Z_j}{\sqrt{\ell_j}}.
\tag{3}
$$

For all sufficiently large $j$, the shell stays inside positive physical energy. Its whole physical $q_j^2$ atom is absent because the Ward source vanishes there. There is no replacement by the quadratic primitive or by a freely chosen canonical vector.

The new estimate is

$$
\boxed{
\|\rho^{-1}Y_j\|=o(q_j),\qquad
\|(Q-q_j\mathsf R)Y_j\|_{\rm rms}=O(q_j^{3/2}),
\qquad
\|Y_j\|\le1.
}
\tag{4}
$$

Here $\mathsf R_\alpha U=U\Gamma_\alpha$. More explicitly, with

$$
\varepsilon_j=q_j^{3/4}+(q_j\ell_j)^{-1/4}\longrightarrow0,
\tag{5}
$$

the proof gives

$$
\|\rho^{-1/2}Y_j\|\le C_Nq_j^{1/2}\varepsilon_j,
\qquad
\|\rho^{-1}Y_j\|\le C_Nq_j\sqrt{\varepsilon_j}.
\tag{6}
$$

Let $F_R$ be the original actual analysis at a fixed admissible root floor $R$, including its physical core and all original mixed connections, and let $J_{\rm ext}$ select its exterior canonical part. Denote its simultaneous resonant projection by $\mathscr P_R^{\rm can}$, and let $\mathcal I_{j,\theta}^{\rm can}$ select $|\sqrt{\mathscr H_R}/q_j-1|\le\theta$, with fixed $0<\theta<1$. Then

$$
\boxed{
\lim_{R\to\infty}\limsup_{j\to\infty}
\left|
\|\mathcal I_{j,\theta}^{\rm can}\mathscr P_R^{\rm can}
J_{\rm ext}F_RY_j\|^2-\|Y_j\|^2
\right|=0.
}
\tag{7}
$$

This transfers the actual filtered Ward source, whereas [the earlier probe transfer](point-quadratic-probe-transfer.md) transferred its quadratic-position primitive. The order of limits in (7) is essential, and all constants here are fixed-rank constants. No rank-uniform counterpart of (2), (6), or the forest comparison is claimed. The original increasing-rank finite-mass problem remains unresolved.

## A half-weight estimate for the angular source

Use the actual angular operator of [the preceding source theorem](point-angular-ward-source.md):

$$
\mathsf B=\frac{i}{16}\sum_\alpha[C_\alpha,Q_\alpha],
\qquad
\mathsf B\Psi=2iq\,\operatorname{av}_\alpha C_\alpha\Psi\Gamma_\alpha-iA\Psi,
\qquad
W=\frac{\sqrt H+q}{3}\mathscr P^{\rm ph}\mathsf B\Psi.
\tag{8}
$$

The operator $\mathsf B$ commutes with radial multipliers, but has no positive sign. The following estimate uses the original point equation rather than treating $\mathsf B$ as positive:

$$
\boxed{
\|\rho^{-1/2}\mathsf B\Psi\|_{\rm col}^2
\le C_N\left(E\langle\rho\rangle_\Psi
+\sqrt{\langle V_B\rangle_\Psi}+1\right).
}
\tag{9}
$$

To prove it, put $w=\rho^{1/2}$ and $u=w\Psi$. Primitive regularity gives the required closed polynomial-weighted domains. The exact real-multiplier identity yields

$$
q_H[u]=E\langle\rho\rangle_\Psi
+\frac12\|\nabla w\,\Psi\|^2
\le E\langle\rho\rangle_\Psi+\frac18.
\tag{10}
$$

Let $\widehat C_\alpha=\sqrt2\,C_\alpha/r$ be the normalized radial Clifford multiplier. The actual compact-core response identity used in [the radial graph theorem](low-window-radial-bound.md#radial-clifford-form-domain) gives

$$
\begin{aligned}
q_H[\widehat C_\alpha u]
={}&q_H[u]
-2\operatorname{Re}\langle r^{-2}C_\alpha u,iQ_\alpha u\rangle\\
&+6\operatorname{Re}
\langle u,r^{-2}iC_\alpha M_\alpha u\rangle
+\frac12\|r^{-1}u\|^2,
\end{aligned}
\tag{11}
$$

where $M_\alpha^2=V_B$ and $\{C_\alpha,M_\alpha\}=0$. These are the full physical multipliers.

At fixed rank and $E\le1$, $\|r^{-1}u\|\le C_N$. On $r\ge1$, this follows from $\rho/r^2\le\sqrt2$. On the unit ball, choose a scalar cutoff supported in the ball of radius two. Its exact point-state localization energy is bounded; the potential is bounded there, so its ordinary gradient is bounded as well. The usual dimension-$9(N^2-1)$ Hardy inequality controls the remaining inverse-radius norm. This argument is independent of an outer position moment.

The charge cross term in (11) is therefore bounded by $C_N\sqrt{q_H[u]}$. For the potential term,

$$
\|iC_\alpha M_\alpha\|=r\sqrt{V_B/2},
\qquad
\int\frac{\rho}{r}\sqrt{V_B}\,|\Psi|_{\rm col}^2
\le C_N\left(1+\sqrt{\langle V_B\rangle_\Psi}\right).
\tag{12}
$$

The exterior part uses $\rho/r\le\sqrt2$ and Cauchy--Schwarz. In the unit ball, the scalar bound $\sqrt{V_B}\le C_Nr^2$ makes the integrand coefficient bounded. Equations (10)--(12), first with annular cutoffs and then by graph closure, prove

$$
q_H[\widehat C_\alpha u]
\le C_N\left(E\langle\rho\rangle_\Psi
+\sqrt{\langle V_B\rangle_\Psi}+1\right).
\tag{13}
$$

The full polar derivative

$$
\mathscr T=\partial_r+\frac{9(N^2-1)-1}{2r},
\qquad
\{Q_\alpha,\widehat C_\alpha\}=-i\sqrt2\,\mathscr T,
\qquad
A=-i\left(r\mathscr T+\frac12\right)
\tag{14}
$$

then controls $\mathscr T u$ by the two charge norms in (10) and (13). Since $w'$ is bounded, it also controls $w\mathscr T\Psi$. The first term in the middle expression in (8), after multiplication by $\rho^{-1/2}$, has squared norm at most $2E\langle\rho\rangle_\Psi$. The dilation term is bounded by the obtained norm of $w\mathscr T\Psi$ and a constant. This proves (9), retaining the complete half-density derivative.

The exact Ward identity $\langle V_B\rangle=\ell+E/9$ and (2) give, along (1),

$$
\boxed{
\|\rho^{-1/2}\mathsf B\Psi_j\|
\le C_N\left(q_j\sqrt{\ell_j}+\ell_j^{1/4}\right)
}
\tag{15}
$$

for all sufficiently large $j$. The first-moment comparison in (2) is used only at this fixed-rank step; it is not promoted to a uniform estimate in $N$.

## Fractional radial conjugation of the complete filter

For $0<q\le1$ and $0<\delta\le1/4$, define the bounded column operator

$$
U_{q,\delta}
=q^{-1}\chi\left(\frac{H/q^2-1}{\delta}\right)
(\sqrt H+q)\mathscr P^{\rm ph}.
\tag{16}
$$

The exact sixteen-factor smooth charge representation in [the angular-source theorem](point-angular-ward-source.md#weighted-smooth-charge-calculus), with fixed intermediate cutoffs, gives

$$
\|U_{q,\delta}\|\le C_\chi,\qquad
\|[\rho,U_{q,\delta}]\|\le\frac{C_\chi}{\delta q}.
\tag{17}
$$

For clarity, the second bound applies the bounded scalar-symbol commutator to each of the sixteen factors and to the outer shrinking filter, then uses the product rule. Each undifferentiated factor is bounded. Only one commutator is taken; multiplying sixteen separate growing conjugation bounds would lose the estimate.

A general fractional commutator bound gives

$$
\|[\rho^{1/2},U]\|
\le C\|U\|^{1/2}\|[\rho,U]\|^{1/2}
\tag{18}
$$

for bounded $U$ with bounded $[\rho,U]$. Indeed the positive-resolvent integral for $\rho^{1/2}$ represents this commutator by an integral with integrand bounded by

$$
t^{1/2}\min\left\{
\frac{2\|U\|}{t},
\frac{\|[\rho,U]\|}{t^2}
\right\},\qquad t>0.
\tag{19}
$$

Splitting at $t=\|[\rho,U]\|/\|U\|$ proves (18). Bounded radial approximants and the maximal multiplication domain justify the unbounded $\rho$ limit. Applying the result to $U$ and $U^*$, and using $\|\rho^{-1/2}\|\le1$, proves

$$
\boxed{
\|\rho^{-1/2}U_{q,\delta}\rho^{1/2}\|
\le C_\chi\left[1+(\delta q)^{-1/2}\right].
}
\tag{20}
$$

This bound contains the full physical simultaneous polarization. It requires neither a separate weighted bound for a sharp energy projection nor commutation of the right Clifford matrices through that polarization.

## Strict inverse-radius control of the source

Equations (8), (15), and (20) yield

$$
\|\rho^{-1/2}Z_j\|
\le C_N\delta_j^{-1/2}q_j^{1/2}
\left(q_j\sqrt{\ell_j}+\ell_j^{1/4}\right).
\tag{21}
$$

Here $1+(\delta_jq_j)^{-1/2}$ was absorbed into its second term, since $\delta_jq_j\le1$. Divide by $\sqrt{\ell_j}$ and put $\delta_j=\sqrt{q_j}$ to obtain

$$
\|\rho^{-1/2}Y_j\|
\le C_Nq_j^{1/2}
\left[q_j^{3/4}+(q_j\ell_j)^{-1/4}\right].
\tag{22}
$$

The right side is $o(q_j^{1/2})$ by the actual wavelength-escape consequence in (2). This is where the exact point origin of the source supplies more than a generic low-window estimate.

By construction, $Y_j$ lies in the full positive spectral interval $(0,(1+2\delta_j)q_j^2]$. Also $\|Y_j\|\le1$, since the sixteen-charge projection and average defining $W_j$ are contractions relative to $\sqrt{\ell_j}$. The accepted [reduced Hardy theorem](binary-improved-threshold-inverse.md#reduced-hardy-estimate), at exponent $3/2$, therefore gives

$$
\|\rho^{-3/2}Y_j\|
\le C_Nq_j^{3/2}\|Y_j\|
\le C_Nq_j^{3/2}.
\tag{23}
$$

Spatial Cauchy--Schwarz between the weights $1/2$ and $3/2$ proves

$$
\|\rho^{-1}Y_j\|^2
\le\|\rho^{-1/2}Y_j\|\,\|\rho^{-3/2}Y_j\|
\le C_Nq_j^2\varepsilon_j.
\tag{24}
$$

This is the second estimate in (6). The regularized inverse-radius weight is sufficient for the actual forest estimate below.

Finally $Y_j$ remains in the simultaneous physical resonant polarization. Thus $Q_\alpha Y_j=\sqrt H\,Y_j\Gamma_\alpha$, and on its actual spectral support,

$$
\|(Q_\alpha-q_j\mathsf R_\alpha)Y_j\|
=\|(\sqrt H-q_j)Y_j\|
\le C\delta_jq_j\|Y_j\|
\le Cq_j^{3/2}.
\tag{25}
$$

This proves (4), including all sixteen charge rows. The whole physical $E_j$ atom remains absent throughout (16)--(25).

## Ordered transfer through the original analysis

Use exactly the actual all-form allocation and observation from [the normalized probe transfer](point-quadratic-probe-transfer.md#actual-exterior-canonical-transfer-at-a-fixed-rank). At each fixed admissible root floor $R$,

$$
\|(T F_R-F_RQ)u\|_{\rm rms}
\le\kappa_R\|Qu\|_{\rm rms}+C_N\|\rho^{-1}u\|,
\qquad \kappa_R\longrightarrow0.
\tag{26}
$$

The actual maps, physical core, scalar gates, auxiliary refinements and inherited connection are unchanged. If the fixed-floor constant in the second term is recorded as $C_{N,R}$, the argument is identical because $j\to\infty$ precedes $R\to\infty$.

Put $\eta^W_{Rj}=J_{\rm ext}F_RY_j$ and let $r_{\alpha j}=(Q_\alpha-q_j\mathsf R_\alpha)Y_j$. Its complete canonical equation is

$$
\begin{aligned}
(T_\alpha-q_j\mathsf R_\alpha)\eta^W_{Rj}
&=g^W_{\alpha,Rj},\\
g^W_{\alpha,Rj}
&=J_{\rm ext}\left[
F_Rr_{\alpha j}
+\bigl((T_\alpha+B_{R,\alpha})F_R-F_RQ_\alpha\bigr)Y_j
-B_{R,\alpha}F_RY_j
\right].
\end{aligned}
\tag{27}
$$

The full coefficient $F_RY_j$ stays on the right of every connection, including $B_{\rm aux}+HB_0H^*$ and any intrinsic discard feedback. No retained-only input or separately projected canonical product replaces it.

Since $\|QY_j\|\le(1+2\delta_j)^{1/2}q_j$, equations (24)--(27) give

$$
\frac{\|g^W_{Rj}\|_{\rm rms}}{q_j}
\le Cq_j^{1/2}
+\kappa_R(1+2\delta_j)^{1/2}
+C_{N,R}\sqrt{\varepsilon_j},
\qquad
\limsup_j\frac{\|g^W_{Rj}\|_{\rm rms}}{q_j}
\le\kappa_R.
\tag{28}
$$

The original all-form observation and the bounded physical core give

$$
\|\eta^W_{Rj}\|^2
\ge\|Y_j\|^2-b_R-C_Rq_j^2-C_R\|\rho^{-1}Y_j\|^2,
\qquad b_R\longrightarrow0.
\tag{29}
$$

Here the core loss is paid by its fixed radius times $\|\rho^{-1}Y_j\|$; it is not paid by an assumed positive moment. The actual analysis is contractive, so $\|\eta^W_{Rj}\|\le\|Y_j\|$.

Apply the complete canonical charge normal-operator inequality to (27), retaining its own canonical projection. For fixed $0<\theta<1$ this yields

$$
\limsup_j\left[
\|Y_j\|^2
-\|\mathcal I_{j,\theta}^{\rm can}\mathscr P_R^{\rm can}\eta^W_{Rj}\|^2
\right]
\le b_R+(16+\theta^{-2})\kappa_R^2.
\tag{30}
$$

The left bracket is nonnegative by contractivity. Letting $R\to\infty$ proves (7).

## Remaining capture and source matching

If the physical fraction $\|Z_j\|^2/\ell_j$ stays positive, equation (7) transfers that same positive fraction into the actual exterior canonical resonant space. If the fraction vanishes, the theorem does not manufacture a new one. Thus a lower bound for this particular shrinking physical Ward component remains a genuine independent requirement.

Furthermore $\eta^W_{Rj}$ is the actual analysis of the physical Ward source. Its equation (27) is distinct from the original eigenvector's connection equation for $\eta_j=F_R\Psi_j$. The theorem preserves every connection in both roles; it does not identify $g^W_{Rj}$ with $J_{\rm f}KB\eta_j$ or with its stopped-energy resonant part. The companion [angular transport identity](point-angular-source-transport.md) keeps the corresponding local coordinate and Euler defects explicit.

The new conclusion is a source-specific strict inverse-radius estimate and an actual canonical transfer for $W_j$ itself at the fixed-rank shrinking width $\delta_j=E_j^{1/4}$. It does not prove physical resonant capture, a useful rank-uniform source comparison, or the original finite-mass existence or exclusion statement.

## Provenance

The own-unit entry was reread in full for batch 81. The lead derived the half-weight angular-source estimate, complete fractional filter bound, Hardy interpolation and actual canonical transfer. The accepted primitive domain, fixed-rank first-moment/leakage comparison, wavelength escape, radial Clifford response identity and original all-form analysis were used at their established scopes. A distinct focused helper derived the companion local angular transport and scalar-copy cancellation. No unchanged proof or certificate, external source, numerical calculation, forum or other research unit was used. No shared metadata or commit is changed by this route. New mathematical conclusions await independent review.
