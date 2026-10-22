# Source-compatible transfer of the child curvature

## Result

The actual canonical source estimate $g=o(q)$ has a stronger consequence than a small mean child energy: it removes the positive-energy tails that prevent a charge-scale curvature estimate from passing to forced child coefficients. Combined with the new signed form envelope, it permits a shrinking canonical spectral cutoff at an $o(q)$ cost in the complete child curvature form.

Let $T_\alpha$ be the exact canonical product charges, with common square $\mathscr H$, on a complete stopped pattern or orthogonal sum of patterns. Let the normalized actual coefficient satisfy

$$
\|\eta_q\|\le1,\qquad
(T_\alpha-q\mathsf R_\alpha)\eta_q=g_{\alpha,q},
\qquad
r_q:=\|g_q\|_{\rm rms}=o(q),
\tag{1}
$$

where $\mathsf R_\alpha$ is the original right Clifford action. The Hilbert norm may be the normalized column norm of the actual finite charge multiplet. The source in (1) is the complete $e-B\eta$, with every mixed connection retained, as proved in [wavelength escape](stopped-wavelength-escape.md) and [weighted Hardy control](point-weighted-hardy-escape.md).

Fix $c>1$ and put

$$
P_q^c=\mathbf1_{[0,c^2q^2]}(\mathscr H),\qquad
u_q=P_q^c\eta_q,\qquad v_q=(I-P_q^c)\eta_q.
\tag{2}
$$

Then

$$
\boxed{
\|v_q\|\le\frac{r_q}{(c-1)q},\qquad
\|\mathscr H^{1/2}v_q\|\le\frac{c}{c-1}r_q.
}
\tag{3}
$$

Let $M_s$ be any fixed real-spinor component of the complete graded child curvature sum. The [physical charge-form envelope](physical-charge-form-envelope.md) gives, on this actual product form domain,

$$
|M_s[z,z]|
\le C_N\left(\mathscr q[z]+
\mathscr q[z]^{1/2}\|z\|\right),
\qquad \mathscr q[z]=\|\mathscr H^{1/2}z\|^2.
\tag{4}
$$

Consequently

$$
\boxed{
|M_s[\eta_q,\eta_q]-M_s[u_q,u_q]|
\le C_{N,c}\left(r_q+\frac{r_q^2}{q}\right)=o(q).
}
\tag{5}
$$

All children, their spectator factors, source correlations and right Clifford components remain. The cutoff in (2) is used to estimate the original quadratic form; it is not substituted as a new physical source or claimed to preserve geometric support.

This is a batch-77 derivation, pending independent review. The result is a rate-preserving interface for the actual forced coefficient. It is not an assertion that a child coefficient is a child eigenvector.

## Exact source-controlled tail

Write $s=\sqrt{\mathscr H}$. The simultaneous-charge calculation in [the resonant source map](stopped-resonant-source-map.md) gives

$$
\operatorname{av}_\alpha(T_\alpha-q\mathsf R_\alpha)^2
\ge(s-q)^2.
\tag{6}
$$

Thus $\|(s-q)\eta_q\|\le r_q$. On $s>cq$, one has $s-q>(c-1)q$ and $s/(s-q)\le c/(c-1)$. Spectral calculus proves both inequalities in (3). It also gives

$$
\|s\eta_q\|\le q+r_q,
\qquad
\|su_q\|\le cq.
\tag{7}
$$

The second estimate in (3) is essential. A small discarded norm by itself would not control the unbounded child form or its cross term.

There is a simpler fixed-energy consequence which does not need the improved envelope. Let $H_a$ be any individual stopped child Hamiltonian and fix $a>0$. All canonical child Hamiltonians commute with the product charges and with one another, and $H_a\le\mathscr H$. For $q<\sqrt a/2$,

$$
\boxed{
\|\mathbf1_{[a,\infty)}(H_a)\eta_q\|
\le\frac{2r_q}{\sqrt a},\qquad
\|\mathscr H^{1/2}\mathbf1_{[a,\infty)}(H_a)\eta_q\|
\le2r_q.
}
\tag{8}
$$

The same estimate holds with $H_a$ replaced by any sum of stopped children. Thus every fixed positive-energy child tail is $o(q)$ even in the full canonical graph norm. This rules out, for these actual coefficients, the ground-plus-small-fixed-band example that obstructs an inference from mean energy alone. No point or continuous spectral component has been silently removed in obtaining (8).

## Complete row envelope

For clarity, (4) retains the whole ordinary product. For each proper physical child $a$, the signed envelope is

$$
|M_a[z,z]|
\le C_a\left(q_a[z]+q_a[z]^{1/2}\|z\|\right).
\tag{9}
$$

Tensoring with the other factors preserves this inequality. A grading on a separate factor is a commuting self-adjoint unitary; splitting its two eigenspaces preserves the same bound. If a pattern has $p$ interacting children, sum (9) and use

$$
\sum_aq_a[z]\le\mathscr q[z],\qquad
\sum_aq_a[z]^{1/2}\le\sqrt p\,\mathscr q[z]^{1/2}.
\tag{10}
$$

Every pattern has at most $N$ children. For an orthogonal row sum, a further Cauchy–Schwarz inequality uses the actual summed energy and norm. It introduces no factor counting charts or source labels. This proves (4) with a fixed-rank constant; no product-state assumption enters.

The form estimate supplies a useful common positive sandwich. For $t>0$, Young's inequality gives

$$
-F_t\le M_s\le F_t,
\qquad
F_t=C_N\left((1+t)\mathscr H+\frac1{4t}I\right).
\tag{11}
$$

The bounded self-adjoint sandwich $F_t^{-1/2}M_sF_t^{-1/2}$ therefore has norm at most one, so

$$
|M_s[z,w]|\le F_t[z]^{1/2}F_t[w]^{1/2}.
\tag{12}
$$

This is a signed form statement. It does not replace $M_s$ by its absolute multiplication operator.

## Charge-scale spectral insertion

Take $0<q\le1$ and $t=q^{-1}$ in (11). Equations (2)–(3) give

$$
F_{1/q}[u_q]\le C_{N,c}q,
\qquad
F_{1/q}[v_q]\le C_{N,c}\frac{r_q^2}{q}.
\tag{13}
$$

The first bound uses $\|u_q\|\le1$ and $\mathscr q[u_q]\le c^2q^2$. The second retains both the small tail energy and the norm bound $r_q/((c-1)q)$. Formula (12) yields

$$
|M_s[u_q,v_q]|\le C_{N,c}r_q,
\qquad
|M_s[v_q,v_q]|\le C_{N,c}\frac{r_q^2}{q}.
\tag{14}
$$

Expanding the original diagonal form proves (5). A naive use of the older $H+1$ graph bound would leave a term of order $r_q/q$, which need not be $o(q)$. The common energy-dependent sandwich is what preserves the charge scale.

Let

$$
\omega_{<N}(E)
=\max_{2\le m<N}\max_\alpha
\|P_{[0,E]}(H_m)M_{m,\alpha}P_{[0,E]}(H_m)\|.
\tag{15}
$$

On the range of $P_q^c$, every child energy is at most $c^2q^2$. Each child multiplier commutes with the spectator spectral projections. Applying its actual compressed form bound and summing as in (10) gives

$$
\boxed{
|M_s[\eta_q,\eta_q]|
\le N\omega_{<N}(c^2q^2)
+C_{N,c}\left(r_q+\frac{r_q^2}{q}\right).
}
\tag{16}
$$

In particular, if all proper children under consideration satisfy $\omega_m(E)=o(\sqrt E)$, then their complete forced curvature sum is $o(q)$. This is a conditional threshold descent with an explicit actual-source hypothesis. The already proved qualitative limit $\omega_m(E)\to0$ alone is insufficient for that conclusion.

More quantitatively, if $\omega_m(E)\le C E^\gamma$ for these children, $\gamma>1/2$, their contribution is $O(q^{2\gamma})+o(q)$. No spectral gap in the continuous child Hamiltonian is required. A positive point gap by itself does not imply this compression estimate.

## Bounded-map version for a low spectral interval

There is an operator version which keeps a varying physical energy on the input. Let $Q$ and $T$ be self-adjoint charges with $Q^2=H$ and $T^2=\mathscr H$. Let $F$ be a bounded analysis map preserving the relevant charge graphs, and suppose

$$
\|(TF-FQ)P_{[0,q^2]}(H)\|\le r(q).
\tag{17}
$$

Then, with $P_{\rm hi}=\mathbf1_{(c^2q^2,\infty)}(\mathscr H)$,

$$
\boxed{
\|P_{\rm hi}FP_{[0,q^2]}(H)\|
\le\frac{\sqrt2\,r(q)}{(c-1)q},\qquad
\|\mathscr H^{1/2}P_{\rm hi}FP_{[0,q^2]}(H)\|
\le\frac{\sqrt2c}{c-1}r(q).
}
\tag{18}
$$

To prove this in operator norm, split the output into $T>cq$ and $T<-cq$. On the positive output, the Sylvester equation $AX-XB=E_+$ has $A\ge cq$ and $-q\le B\le q$. Its exact solution is

$$
X=\int_0^\infty e^{-tA}E_+e^{tB}\,dt.
\tag{19}
$$

The spectral separation makes the integral norm-convergent and bounds $\|X\|$ by $r(q)/((c-1)q)$. The equation then gives $\|AX\|\le cr(q)/(c-1)$. Apply the same argument to $-T,-Q$ on the negative output and combine the two orthogonal ranges. This proves (18), without assigning a finite-dimensional right Clifford module to a continuous spectral interval.

If $\|F\|\le1$, the same sandwich (11) proves the operator-norm curvature insertion bound of order $r(q)+r(q)^2/q$, with the original input spectral projections kept on both sides. Therefore an $o(q)$ intertwining error would transfer a strict proper-child compression rate to this interval, subject to the separate core and current estimates.

The actual full-interval analysis map does not yet satisfy that premise. Returning from the corrected common-frame charge to the exact canonical charge restores the scalar root-partition connection. Its inverse-radius term can have norm of order $q$ on continuous wavelength-scale states. The actual point-state result (1) improves that term through escape beyond the wavelength. These two interfaces must not be interchanged.

## Remaining rank step

The complete source controls both norm and energy tails, and the physical signed envelope makes those tails harmless at the charge scale. Thus a forced child is no longer estimated from its mean energy alone. The remaining input to (16) is a strict proper-child spectral compression rate, or another actual estimate of that same complete retained form.

The scalar root connection in the full-band version, the critical weighted point source and uniform control of constants as rank grows remain separate. This note does not prove a uniform rank exclusion, discard a child-continuum sector, or construct a positive spectral atom.

The exact unit entry was reread in full. The forum is closed, there is no partner, and no other research unit or `AGENTS2.md` was read. The actual source theorem, weak form envelope and child compression interfaces are used at their stated scopes. The new tail and sandwich calculations are displayed above; no numerical or external premise is used. The original existence problem remains active.
