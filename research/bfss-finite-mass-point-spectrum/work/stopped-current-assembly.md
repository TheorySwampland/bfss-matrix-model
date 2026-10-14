# Assembly of the stopped descendant current

## Result and scope

The new [angular estimate](stopped-free-principal-current.md), equation (1), supplies the favorable angular input to the actual descendant-current decomposition. Together with the retained radial square and perturbative local diagonal, it gives the following alternative. Write

$$
Q=q^2M^2,
\qquad E_s=E_{\rm stop},
\qquad E_f=E_{\rm free},
\qquad M=\|\Psi\|.
$$

For each prescribed $0<\theta<1/8$, polynomial choices of the auxiliary cutoffs and the radius floor give a polynomial $K_{N,\theta}$ such that

$$
\boxed{
\begin{aligned}
E_f+\mathcal Z_\sigma
&\le K_{N,\theta}E_s+\mathcal S_\sigma+\theta Q,\\
(1+K_{N,\theta})E_s
&\ge (1-\theta)Q+\mathcal Z_\sigma-\mathcal S_\sigma.
\end{aligned}
}
\tag{1}
$$

Here $\mathcal Z_\sigma\ge0$ is the original sum of radial squares and $\mathcal S_\sigma$ is the explicitly retained radial spectator cost, defined in (4). The second line includes the established canonical energy error in its $\theta$ budget. No number of terminal labels enters $K_{N,\theta}$.

Consequently, if $\mathcal S_\sigma\le s_0Q$ for some $s_0<1$ and $\theta\le(1-s_0)/2$, then

$$
\boxed{
E_s\ge
\frac{1-s_0}{2(1+K_{N,\theta})}Q
+\frac{\mathcal Z_\sigma}{1+K_{N,\theta}}.
}
\tag{2}
$$

This is a polynomial lower bound on energy retained in stopped interacting factors. It is not an upper bound on that energy, a moment propagation theorem, a macroscopic-child conclusion, or a positive spectral atom. The spectator smallness premise in (2) must be checked: the published radial constant is unspecified, so the original choice $\delta=(8\sqrt N)^{-1}$ by itself does not certify that premise.

This is a forty-second-batch forward assembly, pending independent review. The entry was reread in full. The new angular theorem is taken as given, without auditing its proof. The earlier [current limit](stopped-current-limit.md), [radial comparison](stopped-descendant-current.md), [diagonal estimate](stopped-angular-current.md), and [canonical energy comparison](stopped-child-current.md) are used unchanged. Only this new note is written.

## Actual current budget

The accepted identities and decomposition are

$$
\begin{aligned}
|E_f+\mathcal J_{\rm desc}|&\le e_{0,N}(R)Q,\\
|E_s+E_f-Q|&\le\zeta_N(R)Q,\\
\mathcal J_{\rm desc}
&=\sum_k\mathcal J_{{\rm rad},k}
+\sum_k\mathcal J_{{\rm ang},k}
+\mathcal J_W+\mathcal R_{\rm comp}.
\end{aligned}
\tag{3}
$$

The first line is equation (4) of the current-limit note, with its old, ancestor and spectator-current errors included in $e_{0,N}$. The last remainder includes the already retained fast-transport and copied-discard terms of the primitive decomposition. It does not include the radial spectator *energy* cost. The local diagonal and these compatibility terms are perturbative at their existing polynomial floors.

Use separate cutoffs $\sigma$ for the radial auxiliary coefficient and $\tau$ for the angular synthesis. Their definitions involve different scalar profiles and need not use the same numerical value. With the notation of the radial comparison, set

$$
\begin{aligned}
\mathcal Z_\sigma
&=c_0\sum_k\|\sqrt{b_k}\,F_{v(k)}\xi^{\rm rad}_{k,\sigma}\|^2,\\
\mathcal S_\sigma
&=C_r\delta^2\sum_kE_o[\xi^{\rm rad}_{k,\sigma}].
\end{aligned}
\tag{4}
$$

The fixed constant $C_r$ is enlarged, if needed, to dominate the radial constants below. Every $E_o$ contains the complete outside canonical energy, including interacting spectators. For $R\ge\max\{1,q^{-1}\}$, equations (18), (27), (30) and (32) of the radial comparison give polynomial constants $B_N,G_N$, depending on the original profiles and on $\delta^{-1}$, with

$$
\begin{aligned}
\sum_k\mathcal J_{{\rm rad},k}
\ge{}&\mathcal Z_\sigma-C_rN\sigma^{-2}E_s-\mathcal S_\sigma\\
&-\left(C_rN\delta^{-1}\sqrt\sigma
+\frac{B_N\sigma^{-8}}{qR}\right)Q,\\
\gamma_\sigma(R)&\le G_N\sigma^{-3/2}R^{-1}.
\end{aligned}
\tag{5}
$$

The power $\sigma^{-8}$ is a convenient conservative compression of the already displayed budgets. Their profile transport coefficients and $H_{b,N}$ are bounded by a polynomial times $\sigma^{-4}$; the squared stopped-energy comparison therefore costs at most $\sigma^{-8}$. All remaining radial errors, after removal of the $\sqrt\sigma$ term, have at least one inverse radius. Since $qR\ge1$, a term proportional to $(qR)^{-2}$ is bounded by one proportional to $(qR)^{-1}$. The massive-band upper bound on $q$ absorbs its positive powers into the fixed constants. No new comparison estimate is used in (5).

Let $P_N\ge1$ be the polynomial from the new angular theorem and put $A_N=NP_N$. The at most $N-1$ original insertions and the accepted bound $\sum_kE_{{\rm stop},k}^{\eta}\le NE_s$ give

$$
\left|\sum_k\mathcal J_{{\rm ang},k}\right|
\le\frac{A_N}{\mu\tau^2}E_s
+\left(N\mu+A_N\tau^{1/4}
+\frac{A_N}{\mu\tau^5qR}\right)Q.
\tag{6}
$$

At $R\ge N/q$ and the previous floors, the diagonal estimate and five-halves compatibility errors can be bounded by

$$
|\mathcal J_W+\mathcal R_{\rm comp}|
\le D_NR^{-3/4}Q
\tag{7}
$$

for another polynomial $D_N$. The actual diagonal has decay $R^{-3/4}$; the compatibility terms have the stronger decay $R^{-3/2}$. The factor $1+N/(qR)$ in their original bounds is bounded at the stated floor.

Define

$$
\begin{aligned}
K_N(\sigma,\tau,\mu)
&=C_rN\sigma^{-2}+\frac{A_N}{\mu\tau^2},\\
h_N(\sigma,\tau,\mu,R)
&=e_{0,N}(R)+D_NR^{-3/4}
+C_rN\delta^{-1}\sqrt\sigma+N\mu+A_N\tau^{1/4}\\
&\quad+\frac{B_N\sigma^{-8}}{qR}
+\frac{A_N}{\mu\tau^5qR}.
\end{aligned}
\tag{8}
$$

Equations (3)--(7) immediately yield the precise unabsorbed statement

$$
\boxed{
\begin{aligned}
\mathcal J_{\rm desc}
&\ge\mathcal Z_\sigma-K_NE_s-\mathcal S_\sigma
-(h_N-e_{0,N})Q,\\
E_f+\mathcal Z_\sigma
&\le K_NE_s+\mathcal S_\sigma+h_NQ,\\
(1+K_N)E_s
&\ge(1-h_N-\zeta_N)Q+\mathcal Z_\sigma-\mathcal S_\sigma.
\end{aligned}
}
\tag{9}
$$

The sign is useful: a sufficiently small stopped-energy sector cannot support a macroscopic free-energy fraction unless the explicit spectator loss consumes that fraction. There is no absorption of the positive coefficient $K_N$ into the left side of the first energy inequality.

## Polynomial parameter choice

Fix $0<\theta<1/8$. One sufficient choice is

$$
\boxed{
\begin{aligned}
\sigma&=\min\left\{\frac18,
\left(\frac{\theta\delta}{10C_rN}\right)^2\right\},\\
\mu&=\frac{\theta}{10N},\\
\tau&=\min\left\{\frac18,
\left(\frac{\theta}{10A_N}\right)^4\right\}.
\end{aligned}
}
\tag{10}
$$

In addition to every prior floor, including the new angular theorem's floor, require

$$
\boxed{
R\ge\max\left\{
1,\frac Nq,
\frac{10B_N\sigma^{-8}}{\theta q},
\frac{10A_N}{\theta\mu\tau^5q},
\left(\frac{10D_N}{\theta}\right)^{4/3},
\frac{10G_N\sigma^{-3/2}}{\theta q}
\right\}.
}
\tag{11}
$$

Choose the existing source/current floor constants and, where required by the earlier massive-band statement, the rank threshold so that

$$
e_{0,N}(R)+\zeta_N(R)\le\theta/10.
\tag{12}
$$

Each of the seven contributions to $h_N+\zeta_N$ in (8), after combining its old energy errors as in (12), is then at most $\theta/10$. Thus $h_N+\zeta_N\le\theta$, proving (1). The last condition in (11) also gives $\gamma_\sigma/q\le\theta/10$.

All choices are polynomial in $N$, $\delta^{-1}$ and $\theta^{-1}$ on $a_*/(2N)\le q^2\le b_*/(2N)$. For orientation, at the original $\delta=(8\sqrt N)^{-1}$ one may summarize their stopped-energy cost as

$$
K_{N,\theta}
\le C N^7\theta^{-4}
+C N A_N^9\theta^{-9}.
\tag{13}
$$

No optimized global radius exponent is asserted. The new angular radius term alone is bounded by an explicit polynomial of size $CNA_N^{21}\theta^{-22}q^{-1}$ with this choice. This large polynomial is a legitimate floor cost; it is not a natural-radius localization result.

## Spectator budget and stopped-energy consequence

The actual radial forcing estimate gives

$$
\boxed{
\mathcal S_\sigma
\le C_r\delta^2N\left(1+\frac{\gamma_\sigma(R)}q\right)^2Q
\le C_r\delta^2N(1+\theta/10)^2Q.
}
\tag{14}
$$

For the frozen parameter $\delta=(8\sqrt N)^{-1}$, this upper bound approaches $C_rQ/64$, not zero, as the floor increases. The stated proofs do not give a numerical upper bound $C_r<64$. Accordingly (9), with the actual $\mathcal S_\sigma$ retained, is the unconditional assembled conclusion from the frozen records; (2) requires either a sufficiently small actual spectator budget or a quantitative bound on its fixed constant.

A prospective route is to rebuild the entire parameterized construction with $\delta=\kappa N^{-1/2}$ for a sufficiently small fixed $\kappa$. The inequality $C_r\kappa^2(1+\theta/10)^2\le s_0<1$ would make the displayed spectator bound sufficient, and the available dependence on $\delta^{-1}$ suggests only polynomial floor costs. Every prior estimate would have to be instantiated for that rebuilt frame; this note does not replace $\delta$ inside a frozen map. This route would not remove the substantive stopped-energy obstruction: even with $s_0$ arbitrarily small, (2) is only a lower bound on $E_s$.

The energy is a sum over actual terminal factors and their actual analyzed coefficients. It need not be concentrated in a single terminal label, need not lie in a child eigenspace, and need not belong to a child whose rank is proportional to $N$. The retained moving cores also do not supply a fixed natural-radius support condition.

## Remaining global condition

The favorable descendant-current estimate previously requested in the fast-transport discussion is now available in the explicit form (9), with its stopped and spectator energy costs. Calling this a completed propagation theorem would add a further hypothesis that has not been proved.

For exclusion through this energy argument, one precise sufficient missing input is an actual-coefficient upper bound $E_s\le u_NQ$ satisfying

$$
\boxed{
(1+K_{N,\theta})u_N+s_0+\theta<1,
\qquad \mathcal S_\sigma\le s_0Q.
}
\tag{15}
$$

Indeed (1), even after dropping $\mathcal Z_\sigma$, would then be contradictory. The present estimates prove the reverse type of statement: surviving eigenstates must place a polynomial fraction of their energy in stopped factors when the spectator budget is small enough. They supply no bound of the form (15).

For moment propagation, the separate [forest conjugate form](forest-conjugate-form.md), equation (25), still retains its correction form $\mathfrak b_L$ for a quadratically growing center escape field. One needs positivity or an absorbable bound for that actual corrected escape form, uniform in the escape truncation $L$, with the stopped-child and transition-region terms controlled. The present degree-one descendant dilation has no outer-radius weight and does not establish that estimate. It also does not identify terminal-diagonal escape fields across distinct canonical products.

Thus the local angular obstruction is removed, while global stopped-energy exclusion or coupled moment propagation remains open. No exact earlier named conditional propagation theorem has been shown here to have all its hypotheses satisfied. The original finite-mass positive point-spectrum question remains unresolved.

The forty-third-batch [weighted escape calculation](stopped-weighted-escape.md) derives the corresponding growing canonical form and actual correction-current reduction, with uniform truncated-radius source and norm capture. Its weighted cut cancellation keeps the original maps and charges weighted stopped energy. The complete geometric escape inequality and a uniform weighted stopped-energy bound remain separate propagation requirements; the unweighted lower alternative here does not supply them.

## Forty-fourth-batch continuation

The [weighted assembly continuation](stopped-weighted-assembly.md) completes the analogous current comparison with $h_L=L\Omega/(L+\Omega)$ on the same original frame. It retains a weighted stopped-energy cost and an explicit spectator-energy cost whose frozen-aperture coefficient is not certified absorbable. The [stopped spectral-band reduction](stopped-weighted-energy.md) provides a uniform high-energy bound and identifies the remaining actual positive-band moment. The original point-spectrum question stays open.
