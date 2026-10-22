# Smoothed binary channel amplitude

Batch 75 continuation: the same intrinsic coefficient now has an [actual strong channel asymptotic](binary-weak-channel-asymptotic.md), using the separately proved [one-derivative interface](binary-low-test-regularity.md). Its possible leading profile is the [unique full-module quadrupole singlet](binary-quadrupole-kernel.md). Nonvanishing, unsmoothed derivative flux and rank-uniform control remain unproved. The original smooth-flux argument below is unchanged.

## Result

An actual global weak channel estimate at precision $o(R^{-1-s})$, $2<s<5/2$, has a concrete consequence beyond the previous finite-moment result: every quadratic harmonic channel has a cutoff-independent smoothed amplitude at infinity. The proof only uses smooth shell tests. It does not require an $H^1$ test estimate, a pointwise radial-flux bound, or a complete asymptotic expansion of the parent state.

The actual expanding-child estimate is developed in [the finite parametrix](binary-expanding-charge-parametrix.md). Its application here uses the physical intrinsic-chart matching and global common-target construction in [the angular gluing note](binary-intrinsic-channel-gluing.md). Both estimates are needed: rotating the spinor basis alone would not supply the physical chart comparison. Their combined weak interface is stated explicitly in (4).

Let $\Psi_N$ and $\Omega_{N-1}$ be actual normalized physical common zero modes. Suppose

$$
\int\rho^{p_0}|\Psi_N|^2<\infty,
\qquad
\int\langle U\rangle^{2s}|\Omega_{N-1}|^2<\infty,
\qquad
4<p_0<5,\quad 2<s<\frac52,\quad p_0+2s>9.
\tag{1}
$$

The accepted fixed-rank moments below five permit these choices. Let $a(C)$ be the actual full $256$-component coefficient of the normalized intrinsic binary target, including its child dilation and physical cutoffs. The coordinate $C\in\mathbb R^9$ is the canonically normalized relative center, so the constant center charges satisfy $D_\alpha^2=-\Delta_C/2$.

For every fixed spinor-valued homogeneous harmonic quadratic polynomial $Z(C)$, and any smooth radial cutoff $\chi$ equal to one near zero and zero outside a fixed ball, define

$$
\boxed{
\mathcal A_R^\chi(Z)
=-\frac1{11}\langle a,[\Delta_C,\chi(|C|/R)]Z\rangle.
}
\tag{2}
$$

The pairing is supported in a finite annulus. There is a finite limit

$$
\boxed{
\mathcal A_\infty(Z)=\lim_{R\to\infty}\mathcal A_R^\chi(Z),
}
\tag{3}
$$

independent of the chosen cutoff. For every $0<\delta<1/2$, the accepted moment range permits a bound $\mathcal A_R^\chi(Z)-\mathcal A_\infty(Z)=o(R^{-\delta})$, with constants depending on the fixed rank, zero modes, cutoff and $Z$.

This is a limit of actual smooth shell flux functionals. It is not yet a nonzero-amplitude theorem, an unsmoothed radial-flux limit, an $r^{-9}Y_2$ expansion of the whole coefficient, or a uniform-in-rank amplitude estimate. Other binary or multi-cluster channels and the parent mass outside the selected tube remain present. The original positive point-spectrum question is unchanged.

## Actual weak interface

Here is the target definition. In the intrinsic slice $c\cdot z=0$, with $c=C/\sqrt{(N-1)/N}$, use the actual orbit-density unitary to write the parent state as $\widetilde\Psi_N(C,U,z)$. Let $J_{\rm ref}$ be the global normalized central fast vacuum plus its common first child jet from the gluing note. Give it the physical fast cutoff with fixed tube margin and normalize each fast fiber; the resulting modification is exponentially small. Define

$$
\begin{aligned}
L(C)&=\delta_N|C|,\\
v_C(U)&=
\exp\!\left(i|c|^{-3}A(c/|c|)\right)
\frac{\chi(U/L(C))\Omega_{N-1}}
 {\|\chi(U/L(C))\Omega_{N-1}\|},\\
a(C)&=(J_{\rm ref}v_C)^*\widetilde\Psi_N(C,\cdot,\cdot).
\end{aligned}
\tag{3a}
$$

The adjoint in the last line integrates the child and fast variables and leaves the full relative Clifford module. The intrinsic measure, residual Gauss equivariance and physical cutoff order are those of the two construction notes. The fixed small $\delta_N$ and sufficiently large starting radius put the cutoff support inside the common tube and bound its normalization away from zero. At rank two the construction can be made on the usual binary double cover and then restricted to its physical Weyl symmetry. No new boundary condition at the commuting valley is imposed. Pairings below are linear in the channel coefficient, fixing the normalization in (12).

For every smooth fixed-shape test supported in a fixed center annulus, write $\varphi_R(C)=R^{-9/2}\varphi(C/R)$. The finite parametrix and chart correction permit $m=8$ and give a sequence $\epsilon_R\to0$ such that

$$
\boxed{
|\langle a,D_\alpha\varphi_R\rangle|
\le\epsilon_R R^{-1-s}\sqrt{M_R}\,
   \|\varphi\|_{H^m},\qquad \alpha=1,\ldots,16.
}
\tag{4}
$$

Here $M_R$ is the parent mass in a slightly enlarged actual physical shell containing the support of the constructed tests. These shells lie in $c_NR\le\rho\le C_NR$ and have finite overlap on dyadic scales. Consequently

$$
\sum_{R\ {\rm dyadic}}R^{p_0}M_R<\infty.
\tag{5}
$$

Equation (4) keeps the full error, paired against the actual parent state. It does not replace $M_R$ by the selected channel mass. The error sequence includes the finite normal recurrence, the expanding child cutoff, the retained cubic remainder, the normalized child dilation, the selected-row connection and the physical chart correction. Fast cutoffs contribute only their already controlled Gaussian tails.

The selected spinors may vary with the angle. Their actual adjoint rows have center targets $D(v_a)^*=\sum_\beta D_\beta v_{a\beta}$. Once the target is common, an angular partition $\sum_\nu\eta_\nu=1$ and the orthonormal spinor frames give

$$
\sum_{\nu,a}
D(v_{\nu,a})^*(\eta_\nu v_{\nu,a\alpha}\varphi_R)
=D_\alpha\varphi_R.
\tag{6}
$$

Both derivatives of the partition and of the spinor frame cancel in this identity. It is an identity for adjoint differential rows, not an assertion that an angle-dependent selected charge is self-adjoint. Actual common-target matching is still essential before using (6).

No derivative of the parent state is needed to use the center-coordinate Taylor terms here. Additional center derivatives are retained in the fixed $H^m$ test norm. The old moment-gain argument required a different, lower-order source norm; this proof does not claim that a higher negative-Sobolev source norm supplies the same weighted inverse theorem.

## Summable quadratic source

Let $Z(C)=|C|^2Y_2(C/|C|)$, where $Y_2$ is any fixed vector-valued spherical harmonic of degree two. No restriction to one relative fermion parity or one Spin(9) component is made. For a fixed smooth annular scalar test $\vartheta$, the function $D_\alpha(\vartheta(C/R)Z(C))$ has the form

$$
D_\alpha(\vartheta(C/R)Z(C))
=R^{11/2}\psi_R(C),
\qquad
\psi_R(C)=R^{-9/2}\psi(C/R),
\tag{7}
$$

with every fixed scaled Sobolev norm of $\psi$ bounded by a constant depending only on $Z$ and $\vartheta$. Apply (4) to this test and use $D_\alpha^2=-\Delta_C/2$. It follows that

$$
\boxed{
|\langle\Delta_C a,\vartheta(C/R)Z(C)\rangle|
\le C_{Z,\vartheta}\epsilon_R
R^{9/2-s}\sqrt{M_R}.
}
\tag{8}
$$

This step uses only a finite number of smooth test derivatives. The possible lack of an $H^1$ source estimate at the new precision is therefore harmless for (8).

Set

$$
\delta_0=\frac{p_0+2s-9}{2}>0,
\qquad b_R=R^{p_0/2}\sqrt{M_R}.
\tag{9}
$$

The right side of (8) is $C\epsilon_RR^{-\delta_0}b_R$. Since $b_R$ is square summable by (5), Cauchy–Schwarz on dyadic scales proves absolute summability of all such shell-source bounds. This is where the strict condition $p_0+2s>9$ enters. It has not been replaced by an endpoint assertion.

## Flux limit

The cutoff difference $\chi(|C|/R)-\chi(|C|/(2R))$ vanishes near the origin and is compactly supported in a fixed-shape annulus. Since $\Delta_C Z=0$, distributional integration by parts gives the exact identity

$$
\mathcal A_R^\chi(Z)-\mathcal A_{2R}^\chi(Z)
=-\frac1{11}\left\langle\Delta_Ca,
  \bigl(\chi(|C|/R)-\chi(|C|/(2R))\bigr)Z\right\rangle.
\tag{10}
$$

No inner boundary contribution has been discarded: both cutoffs have the same value one there, so their difference is an exterior compact test. Equation (8) makes the right side absolutely summable. Thus $\mathcal A_{2^jR_0}^\chi(Z)$ is Cauchy.

The convergence is not restricted to dyadic radii. If $R\le T\le2R$, the difference of the two cutoffs is again supported in a common fixed annulus and has uniformly bounded scaled derivatives. Equations (8)–(9) therefore bound $|\mathcal A_T^\chi-\mathcal A_R^\chi|$ uniformly by the same vanishing shell budget. This proves the full limit (3).

For two admissible cutoffs $\chi$ and $\widetilde\chi$, their difference is also an exterior annular test. The same argument shows $\mathcal A_R^\chi(Z)-\mathcal A_R^{\widetilde\chi}(Z)\to0$. Hence the limit is intrinsic to this channel coefficient and the quadratic test $Z$, rather than to a chosen smoothing profile.

One quantitative version, allowing a fixed enlargement of the shells, is

$$
|\mathcal A_R^\chi(Z)-\mathcal A_\infty(Z)|
\le C R^{-\delta_0}
\sup_{T\ge cR}\epsilon_T
\left(\sum_{T\ge cR}T^{p_0}M_T\right)^{1/2}.
\tag{11}
$$

The sequence on the right is taken on the corresponding dyadic scales; replacing $\epsilon_T$ by a decreasing envelope makes the displayed supremum literal. The tail in (5) tends to zero. The moment range permits $\delta_0$ arbitrarily close to $1/2$ from below, proving the rate stated after (3).

The factor eleven in (2) has the expected normalization. If $\|Y_2\|_{L^2(S^8)}=1$ and $a(C)=A|C|^{-9}Y_2(C/|C|)$ on the tested annulus, direct radial integration gives

$$
\langle a,[\Delta_C,\chi(|C|/R)]Z\rangle
=A\int_0^\infty\bigl(r\chi_R''(r)+12\chi_R'(r)\bigr)\,dr
=-11A.
\tag{12}
$$

Thus $\mathcal A_R^\chi(Z)=A$ on the free decaying branch. Equation (3) establishes the corresponding smoothed coefficient for the actual coupled channel without assuming that branch expansion in advance.

## Scope and remaining quantity

The new result controls an actual exterior amplitude functional by combining the expanding-child estimate and physical angular matching in (4). It does not show that the limit is nonzero. Normalization of the parent zero mode is not a lower bound on its projection to this child channel, and a vanishing limit is compatible with the estimate.

The higher test norm in (4) also matters for the interpretation. It proves the smoothed flux limit above, but does not by itself rule out finer radial oscillations in an unsmoothed flux, give a full $L^2$ multipole expansion, or improve the moments of the complete parent state. Such conclusions require a separate regularity or lower-order source estimate.

All tube widths, starting radii, child moment constants and finite-parametrix constants remain fixed-rank quantities. The limit in (3) consequently provides no uniform estimate of its dependence on $N$, and does not supply the natural-shell amplitude suppression identified in the earlier binary-capacity analysis. The existence of exact positive point-spectrum levels with finite limiting invariant mass remains unresolved.

## Provenance

The unit entry was read in full for this continuation. The forum is closed and no partner or other research unit is used. The Markdown style skill is applied. The new local graph and finite-parametrix estimate, and the actual angular matching, are linked above. The flux argument is a direct distributional calculation from the complete weak interface (4), with the actual parent shell mass retained. No external source, numerical experiment, shared status/source edit, historical batch edit, or commit is part of this note. Local links, display delimiters, equation-tag uniqueness and whitespace were checked. The result is pending independent review.
