# Core radiation normal diagnostic

Date: 2026-10-14. Batch: 037. Status: the actual BFSS charge fails to preserve the Dirichlet core, with an exact boundary defect and order-one core/background mixing. A positive filtered background-resolvent Gram gives a concrete diagnostic for radiation at conservative roots, with explicit local-regularity, remote-measure, and computation errors. Neither the Gram nor its required regularity constants are evaluated here. No positive overlap angle, positive eigenvalue exclusion, or resonance is established. The deduction awaits independent review.

The unit [ENTRY](../ENTRY.md) was read in full. Inputs are the accepted [core Fano reduction](core-fano-reduction.md), [quantitative pole conormal](quantitative-pole-conormal.md), and [squeezed quantum core](squeezed-quantum-core.md). The exact massless charge algebra is used from the supplied [threshold-bound-state source](../input/openai/threshold-bound-state/sections/02-algebra.tex). Existing constructions and certificates are not rerun.

## Fixed core and target

Keep the fixed physical operator $P=P_h\ge0$, interface, retained Dirichlet space $Z$, coordinate norm, and core matrix $D=P_D|_Z$ of the Fano reduction. Extension by zero is the isometry $J:Z\to\mathscr H$. Its range belongs to the global form domain. On a real interval where the actual background matrix is invertible, write

$$
\begin{aligned}
M_b(e)&=A_b(e)-iT_b(e)^*T_b(e),\\
\Sigma(e)&=G^*M_b(e)^{-1}G,\\
\Gamma(e)&=\operatorname{Im}\Sigma(e)
=W(e)^*W(e),\qquad W=T_bM_b^{-1}G,\\
H_c(e)&=D-e-\operatorname{Re}\Sigma(e).
\end{aligned}
\tag{1}
$$

The remaining test is positivity of $\Gamma(e)$ on $\ker H_c(e)$, or, equivalently, absence of a nonzero conservative-root vector whose conormal lies in $A_b\ker T_b$. Every closed, threshold, and complementary component remains in these operators. The squeezed quasimode residual $O(h^{4/3})$ does not evaluate this test.

## Actual charge defect

For a unit real spinor $v$, the scaled massless charge has the form

$$
Q_{v,h}
=-ih\sum_{i,A}\theta(\gamma^i v)^A\partial_{i,A}
-\sum_{i<j}\theta(\gamma^{ij}v)\cdot[X_i,X_j],
\qquad Q_{v,h}^2=P_h
\tag{2}
$$

on the physical domain. The Clifford normalization is $\{\theta_\alpha^A,\theta_\beta^B\}=\delta_{\alpha\beta}\delta^{AB}$. Its principal symbol in a unit normal $n$ satisfies

$$
\sigma_v(n)=\sum_{i,A}n_i^A\theta(\gamma^i v)^A,
\qquad \sigma_v(n)^2=\tfrac12 I.
\tag{3}
$$

Indeed the squared coefficient norm is $\sum_A\|\sum_i n_i^A\gamma^i v\|^2=|n|^2$, since the antisymmetric gamma products cancel against $n_i^An_j^A$.

Let $a$ be a smooth exact Dirichlet core eigenvector. Its tangential derivative and its multiplication term in (2) vanish at the interface, so

$$
\boxed{\begin{aligned}
\operatorname{tr}(Q_{v,h}a)&=-ih\sigma_v(n)\partial_n a,\\
\|\operatorname{tr}(Q_{v,h}a)\|_{L^2(\Sigma)}^2
&=\frac{h^2}{2}\|\partial_n a\|_{L^2(\Sigma)}^2>0.
\end{aligned}}
\tag{4}
$$

The strict inequality is the accepted exact-pole Cauchy uniqueness, also quantified by the complete-conormal estimate. This is a boundary-trace identity, not an identification of the $L^2$ trace norm with the adapted conormal norm.

Because $a$ has zero boundary trace, $Q_{v,h}Ja$ is the $L^2$ zero extension of $Q_{v,h}a$. Its nonzero trace in (4) means that this zero extension is not in the global form domain: it has a jump across the interface. Therefore adjoining the charge images of a Dirichlet pole does not produce another finite Dirichlet core in that form domain. The exact square in (2) cannot be applied twice to $Ja$ as an operator-domain identity.

There is a second, quantitative obstruction in the present fixed ordinary integral-spin, even-fermion sector. A real charge changes fermion parity and sends this sector into other ordinary representations. Embed the core into the full physical Hilbert space when using the charge, and put $\Pi=JJ^*$. Then

$$
J^*Q_{v,h}J=0,
\qquad
\|Q_{v,h}Ja\|^2=q_P[Ja]=\langle a,Da\rangle.
\tag{5}
$$

With $R_v=(1-\Pi)Q_{v,h}J$, the finite-rank commutator has a bounded extension and

$$
\boxed{
[Q_{v,h},\Pi]
=\begin{pmatrix}0&-R_v^*\\R_v&0\end{pmatrix},
\qquad R_v^*R_v=D,
\qquad \|[Q_{v,h},\Pi]\|=\sqrt{\|D\|}.
}
\tag{6}
$$

For $\sigma(D)\subset[1-w,1+w]$, this mixing has order one even when the complete conormal of the localized core is exponentially small. Adding the other ordinary sectors as decoupled summands does not change the background spectral measure coupled to $JZ$: $P$ preserves the original ordinary sector. Thus (6) identifies an obstruction to transferring the global charge algebra to this actual compressed background, rather than an artifact of changing its coupling measure. It does not prove that a more elaborate supersymmetric boundary construction is impossible, and it gives no lower bound on $\Gamma(e)$.

## Positive spectral filter

Use the actual nonnegative constrained background $B_0$ and form coupling $V$ of the Fano reduction. Thus $B_0$ is generated by $q_P$ restricted to $(JZ)^\perp$, and

$$
\Sigma(z)=V^*(B_0-z)^{-1}V
=\int_{[0,\infty)}\frac{t+1}{t-z}\,d\Omega(t),
\qquad
\Omega([0,\infty))=G^*G\le D.
\tag{7}
$$

Here $\Omega(\Delta)=S^*\mathbf1_\Delta(B_0)S$ for $S=(B_0+1)^{-1/2}V$. The first resolvent in (7) acts from the form dual to the form space. This definition is global at nonreal energy and does not require continuing one finite boundary chart to all spectral energies.

For $\eta>0$ define

$$
\boxed{\begin{aligned}
\mathcal D_\eta(e)
&=2\operatorname{Im}\Sigma(e+i\eta)
-\operatorname{Im}\Sigma(e+2i\eta)\\
&=\int_{[0,\infty)}
\frac{6\eta^3(t+1)}{
[(t-e)^2+\eta^2][(t-e)^2+4\eta^2]}
\,d\Omega(t)\ \succeq0.
\end{aligned}}
\tag{8}
$$

The subtraction in the first line is positive by the exact second line. It suppresses remote spectral coupling by $\eta^3$, whereas a single imaginary part has an $O(\eta)$ remote contribution. In particular it distinguishes the desired local density more efficiently from the positive total conormal mass.

It also has a positive Gram realization:

$$
\boxed{\begin{aligned}
Z_\eta(e)&=(B_0-e-i\eta)^{-1}(B_0-e-2i\eta)^{-1}V,\\
\mathcal D_\eta(e)&=6\eta^3 Z_\eta(e)^*Z_\eta(e).
\end{aligned}}
\tag{9}
$$

Consequently the specific matrix element to compute for core vectors $a_j$ is $6\eta^3\langle z_j,z_k\rangle$, using the sequential actual background equations

$$
(B_0-e-2i\eta)y_j=Va_j,
\qquad (B_0-e-i\eta)z_j=y_j.
\tag{10}
$$

The first source is a form-dual source; the second is an ordinary $L^2$ source. Both inverses exist because $B_0$ is self-adjoint and $\eta>0$. The constrained interior, exterior, closed, and threshold fields are part of both solves. Equation (9) avoids numerical subtraction of nearly equal imaginary parts.

If an approximation $\widehat Z_\eta$ has certified operator error $\|\widehat Z_\eta-Z_\eta\|\le\varepsilon_Z$, then the computed Gram $\widehat{\mathcal D}_\eta=6\eta^3\widehat Z_\eta^*\widehat Z_\eta$ has certified error

$$
\|\widehat{\mathcal D}_\eta-\mathcal D_\eta\|
\le6\eta^3\varepsilon_Z
\bigl(2\|\widehat Z_\eta\|+\varepsilon_Z\bigr)
=:\varepsilon_D.
\tag{11}
$$

Strict positivity of $\mathcal D_\eta$ at a fixed $\eta$ alone proves nothing about $\Gamma(e)$. Nearby spectral mass can fill an on-shell kernel. The following error bound is necessary for its use as a width certificate.

## Local density certificate

Fix $0<d<e$. Suppose the coupling measure has no singular part in $I_d=(e-d,e+d)$ and its local density is the continuous matrix $\Gamma(t)/[\pi(t+1)]$. If $\Gamma$ is twice continuously differentiable there and

$$
\sup_{t\in I_d}\|\Gamma''(t)\|\le L_2,
\tag{12}
$$

then

$$
\boxed{
\Gamma(e)\succeq
\mathcal D_\eta(e)-L_2\eta^2 I
-6\eta^3\left(\frac{e+1}{d^4}+\frac1{d^3}\right)G^*G.
}
\tag{13}
$$

To see this, use the normalized even positive kernel

$$
k_\eta(x)=\frac{6\eta^3}{\pi(x^2+\eta^2)(x^2+4\eta^2)},
\qquad
\int_{\mathbb R}k_\eta=1,
\quad
\int_{\mathbb R}x^2k_\eta=2\eta^2.
\tag{14}
$$

On $|x|<d$, Taylor's linear term integrates to zero and the remainder is bounded in norm by $L_2\eta^2$. The coefficient multiplying $\Gamma(e)\succeq0$ is at most one. On $|t-e|\ge d$, the matrix contribution to (8) is bounded above by the final term in (13), because $t+1\le e+1+|t-e|$ and the denominator is at least $(t-e)^4$. This proves the Loewner lower bound without a global smoothness assumption on the density or a global absence of singular measure.

A weaker local Lipschitz bound $\|\Gamma(e+x)-\Gamma(e)\|\le L_1|x|$ replaces $L_2\eta^2$ in (13) by

$$
\frac{4\log2}{\pi}L_1\eta,
\qquad
\int_{\mathbb R}|x|k_\eta(x)\,dx
=\frac{4\log2}{\pi}\eta.
\tag{15}
$$

A stated modulus of continuity can likewise be integrated against $k_\eta$ on $|x|<d$. At a threshold, neither (12) nor a uniform Lipschitz constant is supplied just by the existing norm-continuous matching construction. A threshold version of (13) therefore requires its actual modulus, as well as exclusion or explicit retention of any local singular coupling measure. The complex solves themselves remain valid across thresholds.

Where a fixed exact boundary chart is twice differentiable and uniformly invertible on $I_d$, the required constants can be bounded by its actual matrix elements. With $R=M_b^{-1}$ and fixed $G$,

$$
\begin{aligned}
\|\Gamma'(t)\|
&\le\|G\|^2\|R\|^2\|M_b'\|,\\
\|\Gamma''(t)\|
&\le\|G\|^2\bigl(
2\|R\|^3\|M_b'\|^2+\|R\|^2\|M_b''\|
\bigr).
\end{aligned}
\tag{16}
$$

These follow by differentiating $\Sigma=G^*RG$. They specify measurements still needed; they do not assert the differentiability, inverse bounds, or their uniformity as $h\to0$. A background pole must be retained before applying such a chart estimate.

## Conservative-root restriction

Suppose a conservative root $e_*$ lies in a certified enclosure $|e_*-e_0|\le\rho$. Let $A_*$ be an orthonormal frame for $\ker H_c(e_*)$, and suppose a computed orthonormal frame $A_0$ is aligned so that $\|A_*-A_0\|\le\delta_A$. Assume the hypotheses of (13) at $e_0$, a bound $\|\Gamma'\|\le L_1$ between $e_0$ and $e_*$, and the computation error (11). Then

$$
\boxed{\begin{aligned}
\lambda_{\min}\bigl(A_*^*\Gamma(e_*)A_*\bigr)
\ge{}&\lambda_{\min}\bigl(A_0^*\widehat{\mathcal D}_\eta(e_0)A_0\bigr)
-\varepsilon_D-L_2\eta^2-L_1\rho\\
&-6\eta^3\left(\frac{e_0+1}{d^4}+\frac1{d^3}\right)\|G\|^2
-2\|\widehat{\mathcal D}_\eta(e_0)\|\delta_A.
\end{aligned}}
\tag{17}
$$

The last estimate uses the two isometric frames directly; the quadratic-form difference for a bounded matrix is at most twice its norm times their distance. A strictly positive right side excludes every eigenvector through this conservative kernel. It certifies the required conormal overlap there by the two-sided comparison in the Fano reduction, even when $\Gamma$ cannot be positive on the whole retained core because there are fewer open channels than core coordinates.

For a simple scalar core no frame error is needed. For a multidimensional or nearly multiple conservative root, a frame certificate requires the actual conservative complementary spectral gap. No such gap or matrix evaluation is obtained in this note. The accepted $G^*G\le D$ controls the remote error, but the exponentially small lower conormal bound does not give a lower bound on the computed term in (17).

## Normalization at a radiation-free root

The same filter has a necessary vanishing rate at a genuine $L^2$ eigenstate. Let $a$ be its fixed core coefficient, $v\in\mathscr H_b$ its reconstructed background field, and $e_*$ its energy, on the invertible-background domain. Write $d\Omega_a=\langle a,d\Omega\,a\rangle$. Then the accepted spectral normalization identity gives

$$
m_a^2:=\|v\|^2
=\int\frac{t+1}{(t-e_*)^2}\,d\Omega_a(t)<\infty,
\qquad
\frac{\langle a,\operatorname{Im}\Sigma(e_*+i\eta)a\rangle}{\eta}
\longrightarrow m_a^2.
\tag{18}
$$

Consequently

$$
\boxed{
\frac{\langle a,\mathcal D_\eta(e_*)a\rangle}{\eta}
=2\left[
\frac{\langle a,\operatorname{Im}\Sigma(e_*+i\eta)a\rangle}{\eta}
-\frac{\langle a,\operatorname{Im}\Sigma(e_*+2i\eta)a\rangle}{2\eta}
\right]\longrightarrow0.
}
\tag{19}
$$

Thus a positive limiting lower bound for this filtered quantity divided by $\eta$ would exclude an $L^2$ eigenstate in that direction, including a putative radiation-free root whose background normalization diverges. Conversely, the limit zero does not establish finite normalization: a slowly divergent inverse-square spectral moment can still have vanishing successive differences. Equation (19) is a necessary condition, not a replacement for the matching theorem.

The new actual obstruction is (4)–(6): the Dirichlet truncation loses charge-domain invariance and has order-one charge mixing. The concrete unresolved computation is now (9)–(11), restricted at conservative roots with the error control (13)–(17). Global BFSS positivity, complete-conormal nonvanishing, and the improved core quasimode do not evaluate those matrix elements. The actual high-energy overlap remains open.

## Batch 038 continuation

The [interface-flight calculation](core-interface-flight.md) evaluates this diagnostic from above on the actual smoothly filtered squeezed-core trajectory: it is superalgebraically small at every polynomial resolution through the distant interface flight time. The source is the full-window filtered vector, not an identified conservative-kernel vector. That distinction and the actual background constraint prevent a trapping or exact-width inference.
