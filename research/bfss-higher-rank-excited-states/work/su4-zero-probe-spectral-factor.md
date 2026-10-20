# SU(4) zero probe spectral factor

Date: 2026-10-20. Batch: 072. Status: an exact positive spectral gap for the prescribed bare finite probe, an inverse square-root factor and a half-power low-spectral bound for its actual reflected dressed column, and the explicit remaining ground pole. The latter bound has no proved exponent strictly greater than one half. This note does not supply the zero-energy fractional return estimate or the complete coupled inverse. The unit [entry](../ENTRY.md) was reread in full. These deductions await independent review.

## Fixed probe and reference

Keep the unchanged whole-band reference

$$
h_0=H_3+C_{3,\mathrm{proper}}C_{3,\mathrm{proper}}^*,
\qquad h=h_0+BB^*=H_3+C_3C_3^*,
\qquad C_3=(C_{3,\mathrm{proper}},B),
\tag{1}
$$

where \(B=B_3:\mathbb C^m\to\mathscr H_3\). The entire positive matching band, all multiplicities and original proper-source cuts are those of [inherited threshold reference](su4-inherited-threshold-reference.md), equations (1)–(4). The prescribed probe construction in its equation (4) is the construction of [positive threshold penalty reference](positive-threshold-penalty-reference.md), equations (35)–(38), applied to this fixed \(h_0\):

$$
Bv=\sqrt{t_3}\sum_{j=1}^m
v_j\eta_0(h_0)u_j.
\tag{2}
$$

Here \(u_j\) are the chosen compact smooth physical probes and \(\eta_0\) is smooth, compactly supported strictly inside a positive Dini plateau about the prescribed \(\tau>0\). Choose \(0<a<b<\infty\) with
\[
\operatorname{supp}\eta_0\subset[a,b].
\]
The case \(t_3=0\) makes all the following probe statements trivial.

The parent source \(\mathbb C^m\otimes L^2_y\) remains infinite dimensional. No new probe or child reference is introduced as the shifted energy changes.

## Exact bare spectral gap

Let \(P_\eta=\mathbf1_{[a,b]}(h_0)\). Equation (2) gives \(P_\eta B=B\), so \(P_\eta\) reduces both \(h_0\) and \(BB^*\), and hence reduces \(h\). On its range,
\[
h\big|_{\operatorname{Ran}P_\eta}\ge a.
\]
Consequently,

$$
\boxed{
\mathbf1_{[0,a)}(h)B=0,\qquad
NB=0,\qquad
\|h^{-k}B\|\le a^{-k}\|B\|
\quad(k\ge0),
}
\qquad N=\mathbf1_{\{0\}}(h).
\tag{3}
$$

This uses the actual spectral support in (2). The weaker inequality \(BB^*\le h\) alone only gives the contraction
\[
B=h^{1/2}K_B,\qquad K_B=h^{-1/2}B,\qquad \|K_B\|\le1.
\]
It does not by itself give \(h^{-1}B\).

The bare resolvent column is analytic at zero in every fixed spatial weight required here. One direct verification also retains the finite source Gram. Define
\[
F(\lambda)=(h_0-\lambda)^{-1}B
\]
using only the positive spectral support of \(B\). For \(|\lambda|<a/2\), this is the smooth compact spectral multiplier \(\eta_0(t)/(t-\lambda)\) applied to the original \(u_j\). The established spatial functional calculus therefore gives every prescribed fixed weight and local graph moment, uniformly on a smaller disk. Put
\[
M_B(\lambda)=1+B^*F(\lambda).
\]
Since \(M_B(0)\ge1\), it is invertible on a fixed disk about zero, and the exact identity is

$$
(h-\lambda)^{-1}B
 =F(\lambda)M_B(\lambda)^{-1}.
\tag{4}
$$

Indeed, applying \(h-\lambda\) to the right side yields \(B\); no inverse of \(h_0\) on its ground space is used. Differentiation of (4) gives the same fixed weighted analyticity for \((h-\lambda)^{-2}B\). Thus the bare probe contribution is not the zero-energy obstruction in the return.

## Actual reflected dressing

Use the same supported whole-band section and single full-fast inverse as [whole fine leaf extension](su4-whole-fine-leaf-extension.md), equations (7), (15)–(19), and [whole-band frame extraction](su4-whole-band-frame-extraction.md), equations (6)–(10). Abbreviate them as \(U,U_d(\lambda)\), with
\[
U^*U_d=1,\qquad
Q_d(\lambda)=1-U_d(\lambda)U^*,
\qquad
Q_d^\#(\lambda)=1-UU_d(\bar\lambda)^*.
\]
The fixed radial extensions and cutoff companions are retained. This complement has no asserted finite-leaf gap.

For the actual finite endpoint of [probe return first moment](su4-probe-return-first-moment.md), equation (27), set

$$
S(\lambda)=Q_d^\#(\lambda)B
 =B-Ua(\lambda),\qquad
a(\lambda)=U_d(\bar\lambda)^*B.
\tag{5}
$$

For every \(0<\delta<a\), the bare gap gives the exact identity

$$
\boxed{
\mathbf1_{[0,\delta]}(h)S(\lambda)
 =-\mathbf1_{[0,\delta]}(h)U a(\lambda).
}
\tag{6}
$$

It is invalid to apply (3) after moving \(Q_d^\#\) across the spectral projection. The complete remaining low-energy source is the displayed dressed column.

The finite column \(S(\lambda)\), before applying a ground projection, has every prescribed child weight and graph placement used here. This follows from the original probe moments and the weighted, separated-tail bounds of the genuine full-fast inverse, as already used in the endpoint analysis of [probe return first moment](su4-probe-return-first-moment.md), equations (8)–(12). There is a fixed complex disk about zero on which these finite columns are analytic in those norms: the fast operator remains separated from zero by its actual exterior gap.

For clarity, on the supported section write
\[
U_d(\lambda)=U-\kappa R_{\mathrm f}(\lambda)
\mathcal B A_{\mathscr E},\qquad
R_{\mathrm f}(\lambda)=(H_{Q_{\mathrm f}}-\lambda)^{-1}.
\]
The raw complementary source \(\mathcal B=Q_{\mathrm f}H_3J\) is independent of \(\lambda\). All adjoints in the next display have their original reflected form placements. The gapped resolvent identity gives

$$
\begin{aligned}
a(\lambda)&=a(0)-\lambda T(\lambda),\\
T(\lambda)&=
A_{\mathscr E}^*\mathcal B^*
R_{\mathrm f}(\lambda)R_{\mathrm f}(0)\kappa^*B,\\
S(\lambda)&=S(0)+\lambda U T(\lambda).
\end{aligned}
\tag{7}
$$

Every fixed weighted bound on \(T\) follows from the same gapped inverse and finite source moments. In particular, first shifted-energy derivatives are bounded before applying the full child resolvent. Formula (7) does not give an extra power of \(h\) to \(S(0)\).

## Reduced inverse square-root factor

Put \(Q_h=1-N\) and \(\rho=\langle X_3\rangle\). The established [penalty zero resolvent](su3-penalty-zero-resolvent.md), equations (18)–(19), gives

$$
h^{-1/2}Q_h\rho^{-1}\in\mathcal B.
\tag{8}
$$

For example, take the critical resolvent sandwich at negative energy and use monotone convergence in the nonnegative spectral calculus. The ground projection stays adjacent to \(h\); it is not commuted through a spatial weight.

Since \(\rho S(\lambda)\) and \(\rho\partial_\lambda S(\lambda)\) are bounded finite columns, (8) proves

$$
\boxed{
K(\lambda):=h^{-1/2}Q_hS(\lambda)\in\mathcal B,\qquad
h^{-1/2}Q_h\partial_\lambda S(\lambda)\in\mathcal B.
}
\tag{9}
$$

These maps are analytic on a smaller fixed disk in their finite-column Hilbert norms. The factorization has its exact closed-operator meaning:
\[
Q_hS(\lambda)=h^{1/2}K(\lambda).
\]
It preserves all the actual cutoff tails. The inverse square-root factor for the dressed column comes from (8) and the actual weighted endpoint, not merely from \(h\ge BB^*\).

For \(E_\delta=\mathbf1_{(0,\delta]}(h)\),

$$
\|E_\delta S(\lambda)\|
\le\delta^{1/2}\|E_\delta K(\lambda)\|
\le C\delta^{1/2}.
\tag{10}
$$

The stronger statement
\[
\sup_{\lambda\ {\rm in\ a\ fixed\ smaller\ closed\ disk}}
\|E_\delta S(\lambda)\|=o(\delta^{1/2})
\]
also holds. The family \(K(\lambda)\) is norm continuous with finite-dimensional source, so its images of the source unit ball form one compact subset of the child Hilbert space. Strong convergence \(E_\delta\to0\) is uniform on that subset. The same argument applies to the derivative column.

Equation (10) is exactly a half-power estimate, with a vanishing coefficient but no proved positive power in that coefficient. For dyadic \(\delta_j=2^{-j}\delta_*\) and \(E_j=\mathbf1_{(\delta_j/2,\delta_j]}(h)\), it also gives the precise square-summable form

$$
\sum_{j\ge0}\delta_j^{-1}
\|E_jS(\lambda)\|_{\mathrm{HS}}^2
\le\|K(\lambda)\|_{\mathrm{HS}}^2.
\tag{11}
$$

The Hilbert–Schmidt norm is available because the source is finite dimensional in the child variable. This statement does not make its product with \(L^2_y\) compact or finite dimensional.

By (6), every low-energy contribution in (10)–(11) comes from \(Q_hUa(\lambda)\). These are bounds on the actual remaining column, including all original cutoff and fast-inverse tails.

## Ground component

Positivity still identifies
\[
\ker h=\ker H_3\cap\ker C_3^*.
\]
Thus \(C_3^*N=0\), but this does not imply \(NU=0\). In particular,

$$
NS(\lambda)=-NUa(\lambda).
\tag{12}
$$

The exact ground part of the probe response is

$$
(h-\lambda)^{-1}NS(\lambda)
=-\lambda^{-1}NS(0)-NU T(\lambda)
=\lambda^{-1}NUa(0)-NU T(\lambda).
\tag{13}
$$

All of \(N\) is retained in this formula. Its residue can vanish in a particular realization, but neither the bare probe gap nor the full-fast gap proves that it vanishes.

After restoring \(\lambda=z-T_y\), the ground response remains a principal free-center coordinate:

$$
(T_y-z)t_0
 =NQ_d^\#(z-T_y)(B\otimes1_y)c,
\qquad
{\rm output}=C_3^*Q_d(z-T_y)t_0.
\tag{14}
$$

There is no selected inverse claim on arbitrary negative-weight forcing in (14). The original positive point coordinates are retained separately exactly as before.

## Numerical limit of the result

The preceding bounds do not establish
\[
h^{-1}Q_hS(\lambda)\in\mathcal B.
\]
In dyadic terms, that conclusion requires
\[
\sum_{j\ge0}\delta_j^{-2}
\|E_jS(\lambda)\|_{\mathrm{HS}}^2<\infty,
\]
which is stronger than (11) by one full inverse energy power. The extra gapped inverse in (7) controls the endpoint derivative, not this missing inverse power of the complete \(h\).

The exponent limitation is substantive even for a single finite column. As an abstract spectral example, let \(h\) be multiplication by \(t\) on \(L^2((0,e^{-2}),dt)\), let \(K(t)=1/(\sqrt t\log(1/t))\), and let \(S(t)=1/\log(1/t)\). Then \(K\in L^2\), \(S=h^{1/2}K\), and
\[
\|\mathbf1_{(0,\delta]}(h)S\|
\asymp \frac{\delta^{1/2}}{\log(1/\delta)}.
\]
There is no bound by \(C_\epsilon\delta^{1/2+\epsilon}\) for any \(\epsilon>0\), and \(h^{-1}S\notin L^2\). This example only records what cannot be inferred from the inverse square-root factor; it is not a model of the BFSS geometry.

The stronger-weight zero theorem gives a norm continuity modulus for its sandwiched resolvent. Its stated conclusion supplies no numerical Hölder exponent. Combining that continuity with (9) therefore does not produce a weighted return Hölder exponent \(\alpha>1/2\), or a uniform weighted \(C_3^*Q_d(h-\lambda)^{-2}S(\lambda)\) bound. Such a statement needs additional quantitative information on the actual low-energy dressed column in (6) or on the full zero Schur inverse.

The completed result is the analytic bare probe return, the exact remaining dressed and ground columns, and the genuine half-power dyadic bound (10)–(11). The full source Gram, the whole matching band, the original finite probe and all point-coordinate couplings remain unchanged.
