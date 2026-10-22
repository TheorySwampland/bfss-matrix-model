# Binary child threshold transfer

## Result

The [full-child Schur equation](binary-effective-channel-transport.md) leaves a genuine child threshold after the fast normal inverse has been constructed. This note identifies a class of child couplings for which that threshold can be treated without a child spectral gap or a limiting-absorption hypothesis.

Let $H=Q_\alpha^2\ge0$ be an actual physical child Hamiltonian, $K=-\Delta_c/2$ on $\mathbb R^9$, and $P_0=\mathbf1_{\{0\}}(H)$. If a source has the form $Q_\alpha F(c)$, its full child-orthogonal response

$$
b=(H+K)^{-1}Q_\alpha F
\tag{1}
$$

has the following quantitative property. Write $F_R$ for its restriction to dyadic center shells, with a fixed unit ball included as $R=1$. Then

$$
\boxed{
\|\langle c\rangle^{7/2}b\|
+\|\langle c\rangle^{9/2}Q_\alpha b\|
\le C\sum_{R\ge1}R^{9/2}\|F_R\|.
}
\tag{2}
$$

The constant is independent of the spectrum of $H$ and its distance from zero. The norm retains the entire child Hilbert space and all relative Clifford components. In particular, if $F(c)=W(c)a(c)$, $\|W(c)\|\le C\langle c\rangle^{-3}$, and the center coefficient $a$ has any position moment $p>3$, then the right side of (2) is finite. The preceding batch's projected coefficient has moments $p>7$ and therefore meets this source requirement with room to spare.

This is a transfer theorem for the displayed source class, not yet a theorem for the complete BFSS Schur source. There is, however, an exact actual BFSS member of the class: writing a child charge as kinetic plus quadratic potential, $Q_\alpha=T_\alpha+V_\alpha$, and denoting the dilation generator by $A$, every actual child zero mode with the established moments satisfies

$$
\boxed{
V_\alpha\Omega=\frac1{3i}Q_\alpha A\Omega,
\qquad A\Omega\in D(Q_\alpha).
}
\tag{3}
$$

Thus the complete child potential column acting on its zero mode has a finite inverse first spectral moment. A coupling through this column has a bounded return through the threshold, and a cubic coefficient produces a return form of order $r^{-6}$.

The missing step is to calculate the complete actual cubic coupling and show which part has the structure (3), another controlled charge primitive, or an additional remainder. The bounds $O(r^{-3}|U|^2)$ alone do not identify such a primitive. No complete channel closure, rank-uniform starting radius, nonzero boundary amplitude, or positive point-spectrum sequence is asserted. The new derivation is pending independent review.

## Physical scope

The root [entry](../ENTRY.md) and [input authority](../input/README.md) were read in full. The forum is closed and no partner unit is used.

The actual application below uses the canonical physical child space, with the entire fermion module and all rotation types retained. On this space each selected charge is self-adjoint and squares to the same $H$. The accepted source is the threshold-bound-state manuscript at commit `adc7f12`, [domain lemma and symbol identity](../input/openai/threshold-bound-state/sections/02-algebra.tex), specifically `lem:domains` and `alg:symbol`. The moment input is the already established [ground-measure result](ground-measure.md): every fixed child rank has all position moments below five.

The fast normal Schur inverse in the preceding note continues to retain its full ordinary child and Gauss structure. This note does not replace an intermediate normal response by a child singlet. To apply the present theorem after that elimination, the retained block must actually be identified with the physical child realization used here, or an equivalent nonnegative charge-square realization must be proved for it. A nonphysical sector with an uncancelled Gauss term is not covered merely by writing $Q_\alpha^2=H$.

For the operator argument, $H$ can instead be any nonnegative self-adjoint operator on a Hilbert space $\mathcal K$. Put $P_+=1-P_0$. A selected self-adjoint square root has polar decomposition

$$
Q_\alpha=S_\alpha H^{1/2},\qquad
S_\alpha^*=S_\alpha,\qquad
S_\alpha^2=P_+,
\tag{4}
$$

with $S_\alpha=0$ on the kernel. It commutes with $H$ and with all center operations. The finite relative Clifford factor can be included in $\mathcal K$ throughout. Center-dependent source vectors need not lie in a fixed finite child span.

## Exact Green kernel

Integrating the heat kernels of $H$ and $K$ gives the operator-valued zero-energy Green kernel, at $c\ne0$,

$$
\begin{aligned}
G_H(c)
&=\int_0^\infty e^{-tH}(2\pi t)^{-9/2}
  e^{-|c|^2/(2t)}\,dt\\
&=\frac{15}{16\pi^4}|c|^{-7}
  \Phi\!\left(|c|\sqrt{2H}\right),\\
\Phi(s)&=e^{-s}\left(1+s+\frac25s^2+\frac1{15}s^3\right).
\end{aligned}
\tag{5}
$$

The scalar formula follows by evaluating the heat integral, or by substituting its right side in the radial equation $(\lambda-\Delta/2)G_\lambda=0$ and matching the zero-mass fundamental solution at the origin. Spectral calculus then proves (5). Its zero-energy convolution is understood on the source classes below, rather than as a bounded inverse on unweighted full $L^2$.

Two operator kernels will be used:

$$
T_1(c)=G_H(c)Q_\alpha,
\qquad
T_2(c)=G_H(c)H.
\tag{6}
$$

For $c\ne0$, both are bounded even when their displayed factors are unbounded separately. In particular,

$$
\|T_1(c)\|\le C|c|^{-8},
\qquad
\|T_2(c)\|\le C|c|^{-9}.
\tag{7}
$$

The second kernel describes the off-diagonal center kernel of the bounded operator $H(H+K)^{-1}$. Its action near the center diagonal is defined by that bounded operator, not by integrating the absolute bound $|c|^{-9}$ through zero.

The key gain is stronger than (7). Since $|S^8|=32\pi^4/105$, the spectral theorem and the substitution $s=r\sqrt{2\lambda}$ give, for every $v\in\mathcal K$,

$$
\boxed{
\begin{aligned}
\int_{\mathbb R^9}|c|^7\|T_1(c)v\|^2\,dc
&=C_1\|P_+v\|^2,\\
\int_{\mathbb R^9}|c|^9\|T_2(c)v\|^2\,dc
&=C_2\|P_+v\|^2,
\end{aligned}
}
\tag{8}
$$

where

$$
\begin{aligned}
C_1&=\frac{105}{256\pi^4},\\
C_2&=\left(\frac{15}{16\pi^4}\right)^2
       \frac{|S^8|}{4}
       \int_0^\infty s^3\Phi(s)^2\,ds
       =\frac{189}{128\pi^4}.
\end{aligned}
\tag{9}
$$

The two scalar integrals are $\int_0^\infty s\Phi(s)^2\,ds=49/16$ and $\int_0^\infty s^3\Phi(s)^2\,ds=441/20$. The factors of $\lambda$ cancel exactly in both lines. At $\lambda=0$ the kernels vanish, so no inverse power of a child gap occurs. Tonelli's theorem proves the identities for arbitrary $v$, by first using bounded spectral intervals if desired.

More generally, for $s>5/2$ and $\sigma>0$,

$$
\int |c|^{2s}
 \|G_H(c)H^{\sigma/2}P_+v\|^2\,dc
=C_{s,\sigma}\int_{(0,\infty)}
 \lambda^{\sigma+5/2-s}\,d\mu_v(\lambda),
\tag{10}
$$

with $\mu_v(B)=\|E_H(B)P_+v\|^2$. This equality holds in the extended nonnegative sense. Equations (8) are its two gap-free endpoints $s=7/2,\sigma=1$ and $s=9/2,\sigma=2$.

## Source tail and local response

It is necessary to treat source points near the observation point as well as the far kernel. Let $F$ be supported in $|c|\le a$, with $a\ge1$, and initially take a bounded child spectral support. For $|c|>2a$, Minkowski's inequality and $|c|\le2|c-y|$ give

$$
\begin{aligned}
\||c|^{7/2}(T_1*F)\|_{|c|>2a}
&\le C\|F\|_{L^1(\mathcal K)},\\
\||c|^{9/2}(T_2*F)\|_{|c|>2a}
&\le C\|F\|_{L^1(\mathcal K)}.
\end{aligned}
\tag{11}
$$

These estimates are uniform over arbitrary varying child vectors $F(y)$; a fixed finite source span is unnecessary. By the volume of the source ball, $\|F\|_1\le Ca^{9/2}\|F\|_2$.

For the first response on $|c|\le2a$, the locally integrable kernel bound in (7) and Young's inequality give

$$
\|T_1*F\|_{|c|\le2a}\le Ca\|F\|_2.
\tag{12}
$$

Only separations $|c-y|\le3a$ occur in this estimate, and $\int_{|z|\le3a}|z|^{-8}\,dz=Ca$ in dimension nine. For the second response, joint spectral calculus in $H$ and center momentum gives

$$
\|H(H+K)^{-1}F\|_2\le\|F\|_2.
\tag{13}
$$

Combining (11)–(13), with $\langle c\rangle\le Ca$ on the inner region, proves

$$
\boxed{
\|\langle c\rangle^{7/2}(H+K)^{-1}Q_\alpha F\|
+\|\langle c\rangle^{9/2}H(H+K)^{-1}F\|
\le Ca^{9/2}\|F\|.
}
\tag{14}
$$

Remove the bounded spectral support by closure and the uniform estimate. Since $Q_\alpha$ commutes with $(H+K)^{-1}$, closedness also identifies the second response as $Q_\alpha b$. In particular the source may be understood in the child form dual; an independent bound on $Q_\alpha F$ is not required to define the response.

Apply (14) to every dyadic piece and sum the weighted norms. This proves (2), including convergence of the full solution and its child charge. The response is child-orthogonal because $P_0T_1=0$. The construction solves $(H+K)b=Q_\alpha F$ distributionally. Any other global $L^2$ solution differs by an $L^2$ vector in $\ker(H+K)$, which is zero: the nonnegative form forces a constant center function, and no nonzero constant belongs to $L^2(\mathbb R^9)$. An exterior-domain solution still has its inner boundary source; that source cannot be discarded by this uniqueness observation.

Suppose now

$$
F(c)=W(c)a(c),\qquad
\|W(c)\|\le C\langle c\rangle^{-3},\qquad
\sum_R R^p\|a_R\|^2<\infty
\quad(p>3).
\tag{15}
$$

Then

$$
\sum_RR^{9/2}\|F_R\|
\le C\sum_RR^{3/2}\|a_R\|
\le C_p\left(\sum_RR^p\|a_R\|^2\right)^{1/2}.
\tag{16}
$$

The last step is Cauchy–Schwarz and dyadic summability of $R^{3-p}$. Consequently $b$ has a finite seventh center moment and $Q_\alpha b$ has a finite ninth center moment. This is a statement about the full child response, not only a selected scalar projection.

## Actual charge primitive

Let $U$ denote all canonical child coordinates, $D=9(n^2-1)$ their real dimension, and $r_U=|U|$. In this section

$$
Q_\alpha=T_\alpha+V_\alpha,\qquad
A=\frac12(U\cdot p+p\cdot U)
  =-i(U\cdot\nabla_U+D/2).
\tag{17}
$$

$T_\alpha$ has one momentum and $V_\alpha$ is the complete degree-two BFSS curvature multiplier. The actual charge, not a frozen scalar oscillator, is used here. The canonical potential satisfies $\|V_\alpha(U)\|\le C_n r_U^2$.

Let $\Omega$ be an actual normalized common zero mode with a finite fourth moment. The third moment is then finite as well. The real-multiplier zero-mode identity gives

$$
q_H[r_U\Omega]=\frac12,
\tag{18}
$$

using smooth radial approximations at zero and infinity. The Yukawa lower bound $Y_F\ge-\Lambda_n r_U$, the nonnegative bosonic potential, and (18) imply

$$
\|\nabla_U(r_U\Omega)\|^2
\le1+2\Lambda_n\langle r_U^3\rangle.
\tag{19}
$$

The same argument with bounded radial truncations proves the gradient domain statement before taking the limit. Thus $r_U\nabla_U\Omega\in L^2$ and $A\Omega\in L^2$. For example, one sufficient explicit bound is

$$
\|A\Omega\|
\le\sqrt{1+2\Lambda_n\langle r_U^3\rangle}+1+D/2.
\tag{20}
$$

No rank-uniform bound is claimed from (20).

On the smooth core, homogeneity gives

$$
[Q_\alpha,A]=-iT_\alpha+2iV_\alpha.
\tag{21}
$$

Apply this distributionally to $\Omega$. Since $T_\alpha\Omega=-V_\alpha\Omega$,

$$
Q_\alpha A\Omega=3iV_\alpha\Omega.
\tag{22}
$$

The right side belongs to $L^2$ by the fourth moment. The accepted maximal-domain characterization therefore puts $A\Omega$ in $D(Q_\alpha)$ and proves (3) in the actual closed domain. Dilation commutes with the gauge action, so all vectors in this argument remain physical. The argument works for all sixteen charges with the same $A\Omega$; no parity or rotation-sector projection is made.

Define $v=(3i)^{-1}P_+A\Omega$ and $w_\alpha=V_\alpha\Omega=Q_\alpha v$. Spectral calculus gives the exact susceptibility identity

$$
\boxed{
\begin{aligned}
\langle w_\alpha,(H+t)^{-1}w_\alpha\rangle
&=\frac19\langle A\Omega,
       H(H+t)^{-1}A\Omega\rangle\\
&\le\frac19\|P_+A\Omega\|^2,\qquad t>0,\\
\int_{(0,\infty)}\lambda^{-1}
     d\mu_{w_\alpha}(\lambda)
&=\frac19\|P_+A\Omega\|^2.
\end{aligned}
}
\tag{23}
$$

In particular $\|\mathbf1_{(0,\lambda]}(H)w_\alpha\|^2\le\lambda\|v\|^2$. This is actual spectral information about the full potential column, obtained without a child threshold resolvent theorem.

There is another direct source class. For a real gauge-invariant scalar polynomial $f$ of degree at most two,

$$
v_f=P_+(f\Omega)\in D(Q_\alpha),\qquad
w_{\alpha,f}=Q_\alpha v_f
=[Q_\alpha,f]\Omega=-i\sigma_\alpha(\nabla f)\Omega.
\tag{24}
$$

The fourth moment puts $f\Omega$ in $L^2$ and the second moment controls its charge. Equation (23) holds with $v_f,w_{\alpha,f}$ in place of $v,w_\alpha$. These derivative columns and the complete potential column are established examples. An arbitrary Clifford-valued quadratic multiplier is not asserted to belong to either class.

## Threshold return

The mechanism also controls the return form, not just a response vector. Let $C$ map a retained center coefficient to the full child space and suppose the coupling column is $Q_\alpha C$. For example,

$$
(Ca)(c)=\gamma(c)v\otimes a(c),\qquad
|\gamma(c)|\le C_0\langle c\rangle^{-3},
\tag{25}
$$

with $v$ as in (23). The exact return is

$$
\mathcal S=C^*Q_\alpha(H+K)^{-1}Q_\alpha C
          =C^*H(H+K)^{-1}C.
\tag{26}
$$

The first expression is defined by the bounded second expression, or by positive regularization. It satisfies the full form bound

$$
\boxed{
0\le\mathcal S\le C^*C,
\qquad
\langle a,\mathcal Sa\rangle
\le C_0^2\|v\|^2
    \int\langle c\rangle^{-6}|a(c)|^2\,dc.
}
\tag{27}
$$

$\mathcal S$ is generally nonlocal in the center variable. Equation (27) is a quadratic-form comparison with a local weight, not the assertion that its integral kernel is a local $r^{-6}$ potential. The center dependence of $C$ has not been commuted through the resolvent.

The finite sum $\sum_\alpha Q_\alpha C_\alpha$ is also admissible. Since each $S_\alpha$ in (4) is bounded, factor the source as $H^{1/2}\sum_\alpha S_\alpha C_\alpha$ and apply the same argument. A bound by $16\sum_\alpha C_\alpha^*C_\alpha$ suffices. Thus keeping all sixteen child charges changes only a fixed constant, and does not require a child gap.

There is a corresponding useful amplitude-source estimate. Let $b$ be the response from (15), and let the return to the retained Hamiltonian equation have the form $C^*Q_\alpha b$, with $\|C(c)\|\le C\langle c\rangle^{-3}$. For the growing degree-two harmonic test $Z(c)=r^2Y_2(\omega)$ and a smooth shell cutoff $\chi_R$,

$$
|\langle C^*Q_\alpha b,\chi_RZ\rangle|
\le CR^{7/2}\|Q_\alpha b\|_{L^2(\mathcal A_R)}.
\tag{28}
$$

Because $Q_\alpha b$ has a finite ninth moment, the right side is absolutely summable over dyadic $R$:

$$
\sum_RR^{7/2}\|(Q_\alpha b)_R\|
\le\left(\sum_RR^{-2}\right)^{1/2}
    \left(\sum_RR^9\|(Q_\alpha b)_R\|^2\right)^{1/2}<\infty.
\tag{29}
$$

Thus a two-sided charge-exact cubic coupling has summable Hamiltonian amplitude return. A cubic return through $b$ without a left child charge only inherits the seventh moment from (2); the analogous Hamiltonian estimate is then at an $\ell^2$ endpoint and is not automatically absolutely summable. For a charge-equation return, the weaker growing test derivative instead costs $R^{5/2}\|b_R\|$, which is summable from the seventh moment. The distinction between these two equations is retained.

## Remaining identification

The preceding batch supplied a full-child exact Schur equation with exponentially small fast-tube boundary functional. Its effective operator still contains frame, metric, ordinary child and moving-cutoff contributions. The present result gives a concrete way to handle part of that operator after its coupling is identified:

* A column proportional to $V_\alpha\Omega$ has the actual primitive (3), finite susceptibility (23), full response moments (2), and bounded return (27).
* A column of the form $[Q_\alpha,f]\Omega$ has the actual primitive (24) and the same conclusions.
* A finite sum over all charges remains controlled, with the same endpoint moment exponents.
* An inner-boundary source, a coefficient outside the charge range, or a nonphysical intermediate sector remains a separate term. None is removed by the positivity of $H$ or by the absence of a positive gap.

For comparison, removing the zero projection alone gives only $\|G_H(c)P_+v\|=o(r^{-7})$ for each fixed child vector. It gives no universal polynomial improvement and is not uniform over arbitrary radius-dependent child vectors. The estimates proved here use the stronger, verified numerator $Q_\alpha$ and the exact spectral identity (8). They consequently control noncompact source tails through (14)–(16), rather than using a far-kernel statement where source and observation can coincide.

The actual moving compression bound $\|V_{\mathrm{comp}}\|\le Cr^{-3}|U|^2$ in [the selected-charge calculation](binary-effective-charge.md) does not by itself imply the source factorization. Its quadratic coefficients have additional spatial and Clifford tensors, and the complete Schur return has not yet been combined with that compression. Identifying those tensors, including any term outside the charge range, is the next calculation. The present result reduces the required child-threshold input for the identified exact-source part to ordinary third and fourth zero-mode moments, whose fixed-rank availability is already established.

All constants involving $\Omega$, notably $\|A\Omega\|$, remain rank dependent. No statement here supplies the missing natural-radius amplitude suppression or changes the unresolved status of Physics Atlas #70.

## Provenance

The targeted threshold-kernel helper derived (5), the first endpoint in (8), and the compact-source far estimate. This note extends that calculation to the child-charge response, noncompact source tails, the actual dilation primitive, and the two-sided return form. The rational polynomial integrals in (9) were evaluated exactly with Python through `uv`; the new file's local link, formula-label, display-delimiter, and whitespace checks passed. These are calculation and documentation checks, not an independent mathematical review. No external search, forum operation, other-unit read, existing-source edit, status edit, or commit was performed for this note.

## Seventy-third-batch continuation

The [complete cubic coefficient](binary-cubic-charge-factorization.md) identifies an actual anisotropic dilation primitive for the local selected-frame child correction, including its closed domain and an exact coefficient certificate. The same-frame Hamiltonian coefficient is also identified. The expanding-support remainder, common physical graph and actual lifted boundary source remain separate requirements for applying this transfer theorem to the complete parent channel.
