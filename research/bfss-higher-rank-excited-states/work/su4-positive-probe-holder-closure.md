# SU(4) positive probe Hölder closure

Date: 2026-10-22. Batch: 076. Status: the actual ground-reduced low-continuous probe has a two-point positive-boundary Hölder exponent above \(1/2\), after its original source weight \(r_x^{-a}\), with the complete penalty Schur reconstruction retained. The uniform normalized resolvent regularity is obtained for the unfiltered corrected geometric conjugate. A global second-current bound on the first-charge form space is not required. The unit [entry](../ENTRY.md) was reread in full. These deductions await independent review.

## Actual conjugate and resolvent

Keep \(H=H_3\), \(P=1-\Pi_0(H)\), and the unchanged reference \(h=H+C_3C_3^*\). To distinguish the geometric correction from the persistent penalty source \(D\), write

$$
\begin{aligned}
D_{\mathrm g}&=\sum_{b\ \mathrm{proper}}L_b^*K_{2,b}L_b,
\qquad K_2=P_2G_2P_2-G_2,\\
W&=\overline{P(G_3+D_{\mathrm g})P}.
\end{aligned}
\tag{1}
$$

These are the original proper extraction rows, with their complete fast sections, physical cuts, frames and outer spectators. The actual [child-ground correction](su2-ground-smooth-geometric-correction.md) is bounded. The parent-ground image is also bounded, so \(W\) is self-adjoint on \(D(G_3)\) as a bounded self-adjoint perturbation of \(G_3\). It annihilates the parent ground space. It contains no energy filter multiplying the unbounded geometric generator.

The [direct normalized-current calculation](su3-unfiltered-normalized-resolvent-current.md) proves the global first-current form bound

$$
B_1=i[H,W]=H^{1/2}\mathcal K H^{1/2},
\qquad \mathcal K\in\mathcal B(P\mathscr H_3),
\tag{2}
$$

and the corresponding local boundedness of the group of \(W\) on the homogeneous energy space. Its second current \(B_2=i[B_1,W]\) is used only in the more regular placements below.

For \(\sigma\in\{+,-\}\), put

$$
R_\delta^\sigma
=\delta(H+\sigma i\delta)^{-1}P,
\qquad 0<\delta\le\delta_*.
\tag{3}
$$

Equations (14)–(18) of [physical weighted derivative payment](physical-filtered-third-order-form.md) give, for both signs,

$$
\begin{aligned}
&\|Q R_\delta^\sigma\|
+\|\rho^{-1}R_\delta^\sigma\|
+\|\rho^{-3/2}\nabla R_\delta^\sigma\|
+\|\rho^{-2}\nabla^2R_\delta^\sigma\|
\le C\delta^{1/2},\\
&\|H R_\delta^\sigma\|\le\delta.
\end{aligned}
\tag{4}
$$

The exact bosonic identity and the linear Yukawa estimate establish (4) for the actual physical resolvent. In particular it is not a statement about an energy filter with unspecified scale dependence.

The literal coefficient bounds in [filtered child-ground current](su3-filtered-child-ground-current.md), equations (12)–(16), are independent of the energy factor used to pay their derivative norms. Their order-three term has coefficient \(O(r^{-9/2})\), with one ordinary derivative on one leg and two on the other. All original row products and the finite parent-ground term are included. Equation (4) pays every row of that table and therefore gives

$$
\boxed{
\|(R_\delta^\sigma)^*B_2R_\delta^\tau\|
\le C\delta,
\qquad \sigma,\tau\in\{+,-\}.
}
\tag{5}
$$

The cited direct-current note supplies the common-core passage: the original row lift preserves the charge form domain; the first resolvent commutator maps the required \(W\)-domain vectors back into that form domain; radial truncation and local smoothing pass the weak second-current identity to the endpoints in (5). The bounded weak-commutator criterion then identifies the actual second resolvent derivative. This domain argument is part of (5), not a formal inference from a sandwiched differential expression.

## Uniform normalized regularity

Write \(R_\delta=R_\delta^+\). The first and second commutator identities are

$$
\begin{aligned}
\operatorname{ad}_{iW}R_\delta
&=-\delta^{-1}R_\delta B_1R_\delta,\\
\operatorname{ad}_{iW}^{\,2}R_\delta
&=2\delta^{-2}R_\delta B_1R_\delta B_1R_\delta
-\delta^{-1}R_\delta B_2R_\delta.
\end{aligned}
\tag{6}
$$

The second term in the last line is uniformly bounded by (5), using the opposite sign in the adjoint slot. The first term is uniformly bounded by (2), because

$$
\|H^{1/2}R_\delta\|\le C\delta^{1/2},
\qquad
\|H^{1/2}R_\delta H^{1/2}\|\le C\delta.
\tag{7}
$$

Thus the triple product in (6) is \(O(\delta^2)\). The same argument bounds the first derivative. Consequently

$$
\boxed{
\sup_{0<\delta\le\delta_*}
\| (H/\delta+i)^{-1}P\|_{C^2(W)}<\infty.
}
\tag{8}
$$

Here \(C^2\) includes the actual bounded weak derivatives, equivalently the strong orbit derivatives with the indicated uniform norms. In particular it supplies uniform norm regularity of every noninteger order below two. Equation (8) does not assert \(B_2\in\mathcal B(\dot{\mathcal V}_H,\dot{\mathcal V}_H^*)\).

For any fixed smooth shell cutoff \(\chi\), the resolvent identity transfers (8) from the point \(-i\) to the nonreal parameters in a fixed almost-analytic integral. The constants have only a fixed polynomial dependence on the inverse imaginary part. A sufficiently high almost-analytic order therefore gives

$$
\boxed{
\sup_{0<\delta\le\delta_*}
\|\chi(H/\delta)\|_{C^2(W)}<\infty.
}
\tag{9}
$$

This proves the shrinking-cutoff regularity directly. A localized bound \(\chi_0(H)B_2\chi_0(H)\) alone would not establish (8)–(9).

The original homogeneous comparison also gives a strict first-current estimate for this same \(W\) on fixed narrow relative shells. Indeed, within the plateau of the original fixed filter, the compressed difference between \(W\) and the original homogeneous conjugate is uniformly bounded. Its current on \([(1-\varepsilon)\delta,(1+\varepsilon)\delta]\) is bounded by \(2\varepsilon\delta\) times that norm. Choose \(\varepsilon>0\) once, sufficiently small. The original strict estimate then gives

$$
E_{I_\delta}(H)B_1E_{I_\delta}(H)
\ge c\delta E_{I_\delta}(H),
\qquad
I_\delta=[(1-\varepsilon)\delta,(1+\varepsilon)\delta].
\tag{10}
$$

After dividing \(H\) by \(\delta\), (8) and (10) are common regularity and strict-conjugacy data on one fixed interval.

## Literal source graph

Keep the actual zero-inverse columns

$$
\begin{gathered}
E_a(\zeta)=r_x^{-a}C_3^*Q_d(\zeta),\qquad
S(\zeta)=Q_d^\#(\zeta)B_3,\\
L_a(\zeta)=h^{-1}Q_hE_a^\#(\zeta),\qquad
Z(\zeta)=h^{-1}Q_hS(\zeta),\qquad
Q_h=1-\mathbf1_{\{0\}}(h),\\
0<q<a<\frac12.
\end{gathered}
\tag{11}
$$

The left column retains the complete infinite source space. For \(T=L_a\) or \(Z\), choose one fixed \(\psi\in C_c^\infty\), equal to one near zero, and put \(v=\psi(H)PT\). Equations (6)–(8) of [geometric probe endpoint](su4-geometric-probe-endpoint.md) give the stronger source data

$$
v\in\mathcal H_q,\qquad
Qv\in\mathcal H_{q+1},\qquad
Hv\in\mathcal H_{q+2},\qquad
G_3v\in\mathcal D_q.
\tag{12}
$$

The last assertion follows from \(QG_3v=G_3Qv+[Q,G_3]v\); it uses the displayed Hamiltonian image and not merely a moment of \(v\).

The original lift \(D_{\mathrm g}\) preserves the weighted charge graph. Its finite child columns and their charge images have the required moments, its center is unchanged, and both physical kernel endpoints have radius comparable to that center. The parent compression has the same weighted graph placement by the actual parent-ground derivative bounds. Hence (12) implies

$$
W\psi(H)PT\in\mathcal D_q.
\tag{13}
$$

The unfiltered geometric charge estimate also holds with \(W\) in place of \(G_3\). Interpolating
\[
\langle W\rangle^z\rho^{-z}(H+c)^{-1/2},
\qquad 0\le\operatorname{Re}z\le1,
\]
as in the geometric endpoint note, therefore gives \(\langle W\rangle^q:\mathcal D_q\to L^2\). Combining this with (13) proves

$$
\boxed{
\langle W\rangle^{1+q}\psi(H)PT\in\mathcal B,
\qquad T=L_a,Z.
}
\tag{14}
$$

This interpolation is on the weighted charge graph. No boundedness of the unfiltered differential operator \(W\rho^{-1}\) on Hilbert space is asserted.

For the full persistent penalty source \(D\) and the finite original-ground coupling \(B_0\), the same argument uses their actual weight-two charge graphs and weight-two Hamiltonian images. Their first \(W\)-images belong to \(\mathcal D_1\), so a second application gives

$$
\begin{aligned}
&\langle W\rangle^2\psi(H)D\in\mathcal B,
\qquad
\langle W\rangle^2\psi(H)B_0\in\mathcal B,\\
&H^{-1}D\in\mathcal B,
\qquad H^{-1}B_0\in\mathcal B.
\end{aligned}
\tag{15}
$$

The inverse-energy factors are the original actual columns from [penalty zero inverse](su3-penalty-zero-inverse-column.md). The source space of \(D\) remains complete. All bounds (12)–(15) hold uniformly for the original analytic endpoint parameters and their required finite derivatives.

## Sharp boundary estimate and complete return

Fix

$$
s=1+q,\qquad
\frac12<\beta<\frac12+q,
\qquad 0<q<a<\frac12.
\tag{16}
$$

The precise sharp first-resolvent theorem is Boutet de Monvel–Georgescu–Sahbani, *Boundary Values of Regular Resolvent Families*, Theorem A(a), with its Besov-to-Hilbert embeddings recorded in the geometric endpoint note. Its [author-provided text](https://www.researchgate.net/publication/298941712_Boundary_values_of_regular_resolvent_families) applies because the normalized original Hamiltonian is semibounded, (8) provides uniform regularity strictly below order two, and (10) supplies a uniform strict estimate. Taking the strict inequality in (16) leaves room inside that regularity class. The constants in its regularization argument use these common bounds and one common spectral interval, so are uniform in \(\delta\).

Consequently the normalized original resolvent has a uniform \(C^\beta\) bound between the \(W\)-graphs of order \(s\). Equations (9), (15) and interpolation give the sharper moving-source estimate

$$
\|\langle W\rangle^s\chi(H/\delta)D\|
+\|\langle W\rangle^s\chi(H/\delta)B_0\|
\le C_s\delta^{1-s/2}.
\tag{17}
$$

Indeed their ordinary norms are \(O(\delta)\) by the inverse-energy factors, and their second graph norms are uniformly bounded by (9), (15). The corresponding endpoint graph for \(\chi(H/\delta)PT\) is uniformly bounded by (9), (14).

Write \([\cdot]_{\beta,\delta}\) for the seminorm in the normalized parameter of \(R(\delta z)=P(H-\delta z)^{-1}P\). Applying the sharp theorem and retaining the off-shell analytic part gives

$$
\begin{aligned}
[T_1^*R(\delta\cdot)T_2]_{\beta,\delta}
&\le C\delta^{-1},\\
[T^*R(\delta\cdot)D]_{\beta,\delta}
+[D^*R(\delta\cdot)T]_{\beta,\delta}
&\le C\delta^{-(1+q)/2},\\
[D^*R(\delta\cdot)D]_{\beta,\delta}
&\le C\delta^{-q}.
\end{aligned}
\tag{18}
$$

Either penalty-source slot can also be \(B_0\). The unchanged actual supremum bounds from [positive zero expansion](su4-positive-probe-zero-expansion.md) are, respectively, \(\delta^{q-1}\), \(\delta^{(q-1)/2}\), and \(1\). They were proved using the original homogeneous conjugate and remain valid independently of the new proof conjugate.

The full algebra in [relative-current Hölder transfer](su4-relative-current-holder-transfer.md), equations (10)–(13), now applies verbatim to these bounds. Its previously conditional normalized regularity and source inputs have been proved here by (8)–(18); its stronger global second-form hypothesis is not used. Explicitly, keep
\[
M=1+D^*RD,\qquad R_D=R-RDM^{-1}D^*R,
\]
with the actual uniformly bounded inverse on the full persistent source space. The three varied factors in its \(T_1,T_2\) pairing have powers
\[
\delta^{-(1+q)/2}\delta^{(q-1)/2}
=\delta^{-1},\qquad
\delta^{(q-1)/2}\delta^{-q}\delta^{(q-1)/2}
=\delta^{-1},
\]
and the reflected mixed variation is identical. The exact finite-ground reconstruction, including its \(\lambda R_DB_0\mathcal K_0B_0^*R_D\) term and the parameter-dependent lifted sources, then gives

$$
\boxed{
[T_1^*Q_h(h-\delta\cdot)^{-1}Q_hT_2]_{\beta,\delta}
\le C\delta^{-1},
\qquad
\|T_1^*Q_h(h-\delta z)^{-1}Q_hT_2\|
\le C\delta^{q-1}.
}
\tag{19}
$$

Thus the actual modified reference enters only through its complete unchanged Schur formula. No current theorem for \(H\) has been applied after replacing \(H\) by \(h\).

## Positive Hölder conclusion

The exact double-zero identity is

$$
\begin{aligned}
F_a(\zeta)-P_a(\zeta)
&=\zeta^2L_a^\#(\zeta)Q_h(h-\zeta)^{-1}Q_hZ(\zeta),\\
P_a(\zeta)
&=E_a(\zeta)Z(\zeta)+\zeta L_a^\#(\zeta)Z(\zeta).
\end{aligned}
\tag{20}
$$

The family \(P_a\) is holomorphic. Equation (19) and the analytic endpoint dependence give, for either selected positive boundary,

$$
\boxed{
\|F_a^\pm(\delta\cdot)-P_a(\delta\cdot)\|_{C^\beta}
\le C\delta.
}
\tag{21}
$$

Its supremum has the stronger previously established bound \(C\delta^{1+q}\). Returning to physical energy changes the seminorm in (21) to \(C\delta^{1-\beta}\), which stays bounded as \(\delta\downarrow0\). Comparable positive energies are covered by a fixed finite chain of the relative shells in (10). For noncomparable energies, their distance is comparable to the larger energy, and the \(O(\lambda^{1+q})\) distance to the common analytic family pays the difference through zero. The already controlled negative-side background has the same value at zero. Therefore

$$
\boxed{
r_x^{-a}F^\pm\in C^\beta\ \text{through zero},
\qquad
\frac12<\beta<\frac12+q,
\quad 0<q<a<\frac12.
}
\tag{22}
$$

These are two-point boundary estimates in the complete original weighted child-source norm. The two signs retain their own positive boundary values and share the actual first-order expansion at zero.

The actual unweighted symbol bound is already known. The [fractional total-weight lemma](mixed-weight-fractional-symbol-bound.md) now applies for

$$
\frac12<s_0<\beta,
\qquad a<s_0,
\tag{23}
$$

and yields the actual low-continuous-probe map \(L^2_{-s_0}(y)\to X_{-s_0}\) on the original compact outer momentum cap. The second inequality in (23) is automatic from \(a<1/2\). Every original proper source row, the finite probe, the whole-band penalty and its full source Gram remain present.

This closes the low-continuous-probe Hölder and fractional total-weight step. The free ground-center coordinate and every retained positive point coordinate remain principal. No inverse for the entire principal interface system, absence of positive eigenvalues, or all-rank spectral conclusion follows from this note alone.

The next interface obligation is to solve the complete selected principal system on these total-weight coordinates, including the exact point border in [point-branch source border](su4-point-branch-source-border.md), equation (16), and the free ground-center coordinate. In particular a point forcing with only negative outer weight must remain in that coupled system; (22) does not turn it into admissible positively weighted input for a separate free boundary inverse. Any finite selected kernel of the completed system must still be identified in its actual physical solution space.
