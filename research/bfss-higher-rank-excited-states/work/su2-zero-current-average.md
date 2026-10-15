# SU(2) zero current average

Date: 2026-10-16. Batch: 050. Status: a quantitative norm rate for the actual continuous-child current on one fixed zero-energy strip. It uses the proved physical SU(2) zero resolvent and the localized current identity. It supplies no bound polynomial in a growing upper energy ceiling. The unit [entry](../ENTRY.md) was read in full.

## Result

Let $H=H_2=Q^2$, $P_c=1-P_{\rm pp}(H)$, and $A=IaI^*$ be the actual adapted scalar-channel generator. Choose a fixed real smooth filter $\eta_0$ supported inside the neighborhood of the established [zero resolvent](su2-zero-resolvent.md), equal to one near zero. Put

$$
K_0=\eta_0(H)\bigl(i[H,A]-2H\bigr)\eta_0(H).
\tag{1}
$$

The commutator is the bounded filtered weak current. For every fixed $s>1$,

$$
\boxed{
\left\|\frac1T\int_0^T e^{itH}P_cK_0P_ce^{-itH}\,dt\right\|
\le C_s T^{-1/(4s+1)},\qquad T\ge1.
}
\tag{2}
$$

Thus every exponent strictly smaller than $1/5$ is available. The constant depends on the fixed zero strip, its actual zero-resolvent norm, the fixed filter, and the physical extraction. It is independent of angular multiplicity and of $T$. In particular $T\ge(C_s/\varepsilon)^{4s+1}$ suffices for error $\varepsilon$.

## Actual localized current

Use the notation of [relative child current tail](relative-child-current-tail.md): $L=I^*$, $S^2=-\Delta_y/2$, $F=SL-LQ$, $M=(1-L^*L)^{1/2}$, and the adapted radius $\beta\asymp\langle B\rangle$. On the extraction kernel $L\beta=rL$, and $M$ commutes with $\beta$. The already established exact identity is

$$
\begin{aligned}
\mathfrak k[v]
={}&-2\|MQv\|^2+2\operatorname{Re}\langle LQv,Fv\rangle\\
&+2\operatorname{Im}\langle FQv,aLv\rangle
+2\operatorname{Im}\langle Fv,aLQv\rangle.
\end{aligned}
\tag{3}
$$

Let $\mathfrak k_R$ be exactly its truncated form from that note: insert $\chi_R(\beta)^2$ in the first pairing and $\chi_R(r)^2$ in the other three, where $\chi_R=1$ below $R$ and vanishes above $2R$. The accepted tail estimate gives

$$
\|P_c\eta_0(\mathfrak k-\mathfrak k_R)\eta_0P_c\|
\le C R^{-1/2},\qquad R\ge R_*.
\tag{4}
$$

Indeed its explicit form bound is $CR^{-1/2}\|Qv\|\|Hv\|+CR^{-1}\|Hv\|^2$ on the ground complement, and both spectral factors are bounded on the fixed filter.

The new local estimate retains the charge structure rather than separate large polynomial potential coefficients. Choose a smooth physical cutoff $\zeta_R$, equal to one on a neighborhood of all endpoints of the truncated kernels, supported in $\beta\le CR$, with $|d\zeta_R|\le C/R$. Then

$$
\boxed{
|\mathfrak k_R[v]|
\le C\left(\|\zeta_Rv\|^2+\|\zeta_RQv\|^2+\|\zeta_RHv\|^2\right).
}
\tag{5}
$$

A harmless fixed enlargement of $\zeta_R$ is understood. Its constant is independent of $R$.

To verify (5), the inhomogeneous extraction estimates preceding equation (11) of [low-energy child current](su3-low-energy-child-current.md) give, for arbitrary physical charge-form vectors $w$,

$$
\|rFw\|+\|r^{-1}aLw\|+\|r^{-1}Lw\|
\le C\bigl(\|Qw\|+\|\beta^{-1}w\|\bigr).
\tag{6}
$$

Ground orthogonality is needed only for the subsequent Hardy simplification, which is not used here. Apply (6) first to $w=\zeta_Rv$ and then to $w=\zeta_RQv$. The charge product rule costs $C/R$ times the corresponding local mass. On the support of $\chi_R$, the extraction and defect see the same input as before localization; the cutoff is constant on a neighborhood of their entire physical kernel support. Thus the localized $rFv$ and $r^{-1}aLv$ are bounded by the first two norms in (5), while $rFQv$ and $r^{-1}aLQv$ are bounded by its last two norms. Pair the last two terms of (3) as $rF$ against $r^{-1}aL$. Pair its second term as $rFv$ against $r^{-1}LQv$. The omitted-mass term is bounded by $\|\chi_RQv\|^2$, since $M$ is a contraction commuting with the radial cutoff. Cauchy–Schwarz proves (5). No positive power of $R$ from $a$ survives this paired estimate.

## Physical zero smoothing

The actual zero-resolvent theorem implies fixed-band physical smoothing: for a slightly larger filter equal to one on $\operatorname{supp}\eta_0$,

$$
\int_{\mathbb R}\|\beta^{-s}e^{-itH}P_c\eta_0(H)u\|^2\,dt
\le C_s\|u\|^2,\qquad s>1.
\tag{7}
$$

This is the spectral-theorem time-integrated consequence of its uniform reduced weighted resolvent bound, including zero. It is an established physical SU(2) bound, not a hypothesized high-energy limiting-absorption constant. Charges preserve the continuous subspace and commute with $H$. Applying the same smoothing estimate with the larger filter to $Q^j\eta_0(H)u$, for $j=0,1,2$, gives

$$
\int_{\mathbb R}\|\zeta_RQ^je^{-itH}P_c\eta_0(H)u\|^2\,dt
\le C_sR^{2s}\|u\|^2.
\tag{8}
$$

Here $Q^2=H$, and the charge powers are bounded on the fixed energy support. Localization costs only $\sup_{\operatorname{supp}\zeta_R}\beta^{2s}\le CR^{2s}$.

Integrating (5), then using self-adjointness of the averaged form, proves

$$
\left\|\frac1T\int_0^T e^{itH}P_c\eta_0\mathfrak k_R\eta_0P_ce^{-itH}\,dt\right\|
\le C_sR^{2s}/T.
\tag{9}
$$

Combine (4) and (9): the full average is bounded by $C_s(R^{-1/2}+R^{2s}/T)$. Taking $R=\max(R_*,T^{2/(4s+1)})$ proves (2), after changing its constant for bounded $T$.

## Scope

The previously established low-energy relative-current inequality already provides a fixed positive ground-removed current without time averaging. Equation (2) adds a quantitative averaging rate for its actual compact remainder. It does not replace that simpler positivity argument.

For a growing filter $\eta_\Lambda$, the same localization mechanism would require a quantitative continuous smoothing budget over the growing positive band. The zero theorem supplies that budget only on the fixed strip used here. Neither the polynomial positive point-band estimate nor removal of its eigenprojections controls narrow continuous spectral concentration at higher energy. The unrestricted growing-energy averaging time therefore remains separate. No closed-channel source bypass or high-angular coercivity is silently applied to this continuous subspace.
