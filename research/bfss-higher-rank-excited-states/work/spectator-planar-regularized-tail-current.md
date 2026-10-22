# Spectator planar regularized tail current

Date: 2026-10-22. Batch: 074. Status: an extension of the actual full planar-tail weighted estimate to the minimal-domain intersection with finite lateral observation, using a bounded regularizer and the maximal adjoint domain; new deductions await independent review. The unit [ENTRY](../ENTRY.md) was read fully. The accepted input is the [full-operator weighted current](spectator-planar-tail-weighted-current.md). No earlier coefficient, trajectory, or numerical certificate is rerun.

## Result

Use the full forty-five-variable operator, the nested planar outgoing phase cones, and the weighted observations \(\mathcal X_h,\mathcal Y_h,\mathcal Z_h\) of the accepted current. In particular, \(\mathcal Y_h\) includes a fixed padded neighborhood of every angular transition used here. All Clifford and physical coefficient variables remain present.

For every

$$
u\in D(P_{h,\zeta,\min}),\qquad \mathcal Y_h(u)<\infty,
\qquad \zeta\in\mathbb R,
\tag{1}
$$

one now has \(\mathcal X_h(u)<\infty\) and

$$
\boxed{
h\mathcal X_h(u)
\le C\|P_{h,\zeta,\min}u\|
+Ch\mathcal Y_h(u)
+ChR_0\mathcal Z_h(u)
+O_N(h^N)\|u\|.
}
\tag{2}
$$

The constants are uniform for sufficiently small \(h/R_0^3\), with the fixed cones and \(R_0\) held fixed. This extends the preceding estimate beyond its previously specified weighted-core closure.

The proof does not assume that a minimal graph approximation converges in \(\mathcal Y_h\). It does not first claim that the regularized observable preserves the minimal domain. Instead, its commutator places the observed vector in the maximal adjoint domain, which is sufficient for the exact Green pairing.

## Globally defined regularizer

Write \(r=|c|\), and retain the invariant radial symbol

$$
a_0=-\frac{c\cdot p_c}{r^2}.
\tag{3}
$$

On the fixed outgoing cone,

$$
c_1r\le a_0\le C_1r,\qquad H_pa_0\ge c_2r^2.
\tag{4}
$$

These are the accepted actual full-quartic inequalities. The exact matrix coefficient is \(F_1(s)+F_r(b)\); it commutes with the uncut observable depending only on \((c,p_c)\).

Choose a real smooth bounded function \(F\) on the whole line which equals \(t/(1+t)\) for \(t\ge0\). A nonsingular construction keeps that same formula on \(t>-1/2\), joins it smoothly to zero before \(t=-3/4\), and defines it to be zero farther left. In particular, the apparent pole at \(t=-1\) is never used.

For \(M\ge R_0\), put

$$
f_M(t)=M F(t/M).
\tag{5}
$$

Thus \(f_M\) is defined globally, including where \(a_0\) is negative away from the outgoing cone. On the support used in the argument,

$$
f_M(a_0)=\frac{a_0}{1+a_0/M},\qquad
f_M'(a_0)=\frac1{(1+a_0/M)^2}.
\tag{6}
$$

The symbol \(a_0\) itself may be extended smoothly near \(r=0\); the radial cutoff below is zero there.

Let \(\vartheta(r/R_0)\) and \(\chi\) be the fixed radial and angular cutoffs from the weighted-current construction. Define the real symbol and its proper selfadjoint Weyl realization by

$$
a_M=\vartheta^2\chi^2f_M(a_0),
\qquad A_M=\operatorname{Op}_h^w(a_M),
\qquad \|A_M\|\le CM.
\tag{7}
$$

A proper symmetric realization and invariant cutoffs preserve the physical coefficient space. This is ordinary symbol composition. It is not the critical functional calculus of an unbounded operator.

Regularizing \(a_0\) itself is essential. The alternative \(a_0/(1+r/M)\) would introduce a difference involving \(H_pa_0-a_0H_pr/r\); away from the exact planar ray its sign is uncontrolled. Equation (6) gives the exact favorable derivative

$$
H_p f_M(a_0)=f_M'(a_0)H_pa_0
\ge c\,\frac{r^2}{(1+r/M)^2}.
\tag{8}
$$

## Uniform weighted form

Let \(R_j=2^jR_0\), and keep the same fixed proper localizations \(X_j,Y_j,Z_0\) as in the accepted estimate. Set

$$
w_M(R)=\frac{R}{1+R/M},\qquad
\mathcal X_{h,M}(u)^2
=\sum_{j\ge0}w_M(R_j)^2\|X_ju\|^2,
\tag{9}
$$

$$
\mathcal Y_h(u)^2=\sum_{j\ge0}R_j^2\|Y_ju\|^2,
\qquad
\mathcal Z_h(u)=\|Z_0u\|.
\tag{10}
$$

The cutoffs are independent of \(M\). The norm \(\mathcal X_{h,M}\) is finite on all \(L^2\), since \(w_M\le M\) and the frame has bounded overlap.

The proper shell calculus gives

$$
\|A_Mu\|
\le C\bigl(\mathcal X_{h,M}(u)
+\mathcal Y_h(u)+R_0\mathcal Z_h(u)\bigr)
+O_N(h^N)\|u\|,
\tag{11}
$$

and the uniform core inequality

$$
\boxed{
\begin{aligned}
\langle u,i[P_{h,\zeta},A_M]u\rangle
\ge{}&ch\mathcal X_{h,M}(u)^2
-Ch\mathcal Y_h(u)^2\\
&-ChR_0^2\mathcal Z_h(u)^2
-O_N(h^N)\|u\|^2.
\end{aligned}
}
\tag{12}
$$

Here and below arbitrary polynomial losses can be covered by increasing the remainder index. The constants in (11)–(12) are independent of \(M\).

The new uniformity can be checked directly. For \(t>0\) and \(k\ge1\),

$$
|t^{k-1}f_M^{(k)}(t)|
\le k!\,f_M'(t).
\tag{13}
$$

On a shell, the quartic scaling has parameter \(h_j=h/R_j^3\). Every differentiated term in the uncut regularized radial symbol is therefore controlled by \(w_M(R_j)^2\) after taking the Hamilton derivative. Its quantum form error is \(O(h_j)\) relative to that weight, and is absorbed for small \(h/R_0^3\).

When a derivative hits an angular cutoff, its principal size is at most

$$
C R_jw_M(R_j)\le CR_j^2,
\tag{14}
$$

and its support lies in the fixed side padding. Those terms are observed by \(\mathcal Y_h^2\). The inner radial transitions are retained in \(R_0^2\mathcal Z_h^2\). The complete Clifford commutator occurs only at the cutoffs and has the same or smaller supported bounds.

As before, one estimates the single global observable (7) using a radial partition; radial partition derivatives do not create new physical currents. Remainders retain their shell supports and powers of \(h_j\), so the infinite sum is uniform. No uncontrolled sum of global operator-norm errors is used.

## Commutator in the maximal domain

The essential additional estimate is an operator bound at each fixed \(M\):

$$
\boxed{
K_M:=\frac ih[P_{h,\zeta},A_M],
\qquad
\|K_Mu\|
\le C\bigl(M^2\|u\|+M\mathcal Y_h(u)\bigr).
}
\tag{15}
$$

The harmless fixed inner-collar contribution is included in \(CM^2\|u\|\), since \(M\ge R_0\). The bound holds for every \(u\) in the side-observation domain.

To prove (15), the radial part of the commutator has shell size
\(w_M(R_j)^2\le M^2\). The angular part has shell size
\(R_jw_M(R_j)\le MR_j\).
Choose the padded \(Y_j\) equal to one near its symbol support. A local parametrix factors that part through \(R_jY_j\), with uniformly bounded synthesis on the direct sum. The leftover proper smoothing terms are bounded; their shell weights are summable. Equivalently, for bounded operators \(B_M,C_M\),

$$
K_M=B_M+C_M\mathscr Y_h,\qquad
\mathscr Y_hu=(R_jY_ju)_{j\ge0},
$$

$$
\|B_M\|\le CM^2,\qquad \|C_M\|\le CM.
\tag{16}
$$

This is an operator estimate, rather than only a quadratic-form estimate. It is the reason that the next domain argument is available.

Let \(P_{\max}=P_{\min}^*\) in the inherited physical Hilbert space. For \(u\) satisfying (1), \(A_Mu\in L^2\), and the distributional identity gives

$$
P(A_Mu)=A_MP_{\min}u+\frac h i K_Mu\in L^2.
\tag{17}
$$

Thus

$$
A_Mu\in D(P_{\max}).
\tag{18}
$$

The adjoint relation now supplies the exact min/max Green identity. With the inner product linear in the second entry,

$$
\langle P_{\min}u,A_Mu\rangle
=\langle u,P_{\max}A_Mu\rangle.
\tag{19}
$$

Since \(A_M=A_M^*\), (17)–(19) imply

$$
\left|\langle u,i[P,A_M]u\rangle\right|
\le2\|P_{\min}u\|\,\|A_Mu\|.
\tag{20}
$$

No assertion \(A_Mu\in D(P_{\min})\) is used. In particular, no approximation of \(u\) in the unbounded side norm has been smuggled into this pairing.

Only the side-observation domain is needed to extend (12); no joint graph-density assertion is required. For that side domain alone, configuration truncation is elementary. On shells meeting \(r\asymp S\), the commutator of \(R_jY_j\) with a smooth cutoff of \(r/S\) has norm \(O(h/S^2)\): its momentum derivative has size \(R_j^{-1}\), and the configuration cutoff contributes \(S^{-1}\). Properness and the rapid off-shell remainder give the same direct-sum estimate. Thus a vector with finite \(\mathcal Y_h\) is approximated in \(L^2+\mathcal Y_h\) by vectors truncated in the \(c\)-radius. A second full-configuration cutoff at a much larger radius removes their remaining \(L^2\) tail; the conic proper side frame only sees \(|q|\le CS\), so it does not alter the side observation once that second cutoff is sufficiently large. On compact configuration support the side frame is bounded on \(L^2\), and ordinary compact smoothing finishes the approximation. Equivariant averaging preserves the physical space.

The bounded radial part and factorization (16) therefore extend (12) to this side domain. Combining it with (11) and (20) gives (2) with \(\mathcal X_h\) replaced by \(\mathcal X_{h,M}\), uniformly in \(M\).

## Limit and actual cutoff domain

The weights in (9) increase to \(R_j\). Monotone convergence therefore gives

$$
\lim_{M\to\infty}\mathcal X_{h,M}(u)^2
=\sum_{j\ge0}R_j^2\|X_ju\|^2
=\mathcal X_h(u)^2.
\tag{21}
$$

The uniform estimate proves finiteness and yields (2). This completes the full-operator minimal-domain intersection theorem.

The new [weighted cutoff domain](spectator-planar-weighted-cutoff-domain.md) applies this conclusion to an actual proper inner localization \(B_hu\), with its transitions covered by the same side frame. It proves that configuration cutoffs of \(B_hu\) converge in the full graph norm and the weighted side norm. This is a density theorem for the localized tail vector. It does not identify the entire unlocalized space in (1) with the earlier weighted-core closure.

This distinction is enough for genuine one-way tail reduction: the localized vector has an actual compact-core approximation, and its source remains

$$
B_hP_{\min}u+[P,B_h]u,
\tag{22}
$$

with the commutator controlled by the observed side weight. The new [one-way flux construction](spectator-planar-one-way-flux.md) performs that reduction with the complete forty-four-variable transverse operator and obtains a zero interaction-picture endpoint trace on this localized class. Its source estimate retains the same side observation. That trace is constructed from the full operator; it is not inferred from the radial restriction.

The new conclusion removes the weighted-core hypothesis from the interior estimate and proves the domain input needed for that local reduction. It retains every lateral mode and does not bound \(\mathcal Y_h(u)\) by the physical residual. Consequently it does not yet supply a lower bound for the complete exterior matching row.
