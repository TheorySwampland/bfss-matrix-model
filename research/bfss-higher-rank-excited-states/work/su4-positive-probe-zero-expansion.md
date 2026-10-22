# SU(4) positive probe zero expansion

Date: 2026-10-22. Batch: 076. Status: the actual ground-reduced probe return has a common first-order expansion at zero from both positive real boundaries, with remainder \(O(\lambda^{1+q})\) for each \(0<q<a<1/2\) after the original source output weight \(r_x^{-a}\). The estimate follows from the original child's relative current, a quantitative source spectral-cutoff calculation, and the complete unchanged penalty Schur reconstruction. It does not assert a two-point Hölder bound or a positive-boundary derivative bound. The unit [entry](../ENTRY.md) was reread in full. These deductions await independent review.

## Actual source and target

Keep the fixed whole-band reference and the literal endpoints of [double zero probe return](su4-double-zero-probe-return.md):

$$
\begin{gathered}
H=H_3=Q_3^2,\qquad h=H+C_3C_3^*,\qquad
N=\mathbf1_{\{0\}}(h),\quad Q_h=1-N,\\
E_a(\zeta)=r_x^{-a}C_3^*Q_d(\zeta),\qquad
S(\zeta)=Q_d^\#(\zeta)B_3,\\
L_a(\zeta)=h^{-1}Q_hE_a^\#(\zeta),\qquad
Z(\zeta)=h^{-1}Q_hS(\zeta),\qquad
0<q<a<\frac12.
\end{gathered}
\tag{1}
$$

Here reflection is \(T^\#(\zeta)=T(\bar\zeta)^*\). The left column retains the complete infinite source Hilbert space. The original finite probe, all proper rows, their physical cuts and the full source Gram remain unchanged.

The cited note gives, for \(T=L_a\) or \(Z\), uniformly on a fixed small closed parameter disk,

$$
\rho^qT\in\mathcal B,\qquad
\rho^{q+1}Q_3T\in\mathcal B,\qquad
\rho^qAT\in\mathcal B,\qquad
T\mathcal G\subset D(A),
\tag{2}
$$

where \(A=A_{\mathrm{hom}}\) is the original homogeneous conjugate for \(H\), with its original fixed filter and original parent ground compression. In particular the present argument does not replace \(H\) by \(h\) in its current theorem.

The actual zero-factor identity is

$$
\begin{aligned}
F_a(\zeta)&=E_a(\zeta)Q_h(h-\zeta)^{-1}Q_hS(\zeta),\\
P_a(\zeta)&=E_a(\zeta)Z(\zeta)
+\zeta L_a^\#(\zeta)Z(\zeta),\\
F_a(\zeta)-P_a(\zeta)
&=\zeta^2L_a^\#(\zeta)Q_h(h-\zeta)^{-1}Q_hZ(\zeta).
\end{aligned}
\tag{3}
$$

The family \(P_a\) is holomorphic. Its actual parameter dependence is retained in (3).

## Original homogeneous source norm

Put \(\Pi_0=\mathbf1_{\{0\}}(H)\), \(P_0=1-\Pi_0\), and work first on \(P_0\mathscr H_3\). The established [zero-uniform original theorem](su3-zero-uniform-lap.md) has the same \(H,A\), globally relative first current and relative Dini regularity. Write its bounded homogeneous representative as

$$
B=i[H,A]=H^{1/2}\mathcal K H^{1/2},
\qquad \mathcal K\in\mathcal B(P_0\mathscr H_3).
\tag{4}
$$

The equality is a homogeneous form identity. The original fixed energy factors remain in \(B\). No corresponding identity for \(i[h,A]\) is assumed.

For a source \(U\) with range in \(D(A)\), define

$$
\mathfrak n_b(U)
=\|U\|+\|H^{-b/2}U\|+\|H^{-b/2}AU\|,
\qquad 0<b\le1.
\tag{5}
$$

The negative powers are on \(P_0\). The original critical Hardy factor and interpolation give \(H^{-q/2}P_0\rho^{-q}\in\mathcal B\). Since \(A\Pi_0=\Pi_0A=0\) and the original ground moments include weight \(q\), (2) therefore proves

$$
\boxed{\mathfrak n_q(P_0T)<\infty,\qquad T=L_a,Z.}
\tag{6}
$$

All constants are uniform for the same parameter family as (2). This is an original-\(H\) qualification derived from the actual physical source bounds.

The [relative Dini criterion](relative-mourre-zero-criterion.md), equations (7)–(8), has the quantitative homogeneous consequence

$$
\|U_1^*P_0(H-z)^{-1}P_0U_2\|
\le C\,\mathfrak n_1(U_1)\mathfrak n_1(U_2)
\tag{7}
$$

through its fixed zero strip. To see the uniform dependence, apply that fixed theorem to the block source with columns \(U_j/\mathfrak n_1(U_j)\). Its proof has uniform constants when the two norms in its source hypothesis are at most one; each off-diagonal block then gives (7). No new current estimate is needed for each source.

## Moving spectral cutoff

Choose one real \(\chi\in C_c^\infty((1/4,4))\), equal to one on \([1/2,2]\), and put \(\chi_\delta=\chi(H/\delta)\). If \(\mathfrak n_b(U)<\infty\), then

$$
\|H^{-1/2}\chi_\delta U\|
+\|H^{-1/2}\chi_\delta AU\|
\le C_b\delta^{(b-1)/2}\mathfrak n_b(U).
\tag{8}
$$

The commutator cannot be omitted. The exact almost-analytic formula, using (4), is

$$
\begin{aligned}
H^{-1/2}[A,\chi(H/\delta)]H^{b/2}
={}&c\delta\int
\bar\partial\widetilde\chi(w)\,
(H-\delta w)^{-1}\mathcal K\\
&\hspace{4em}\cdot H^{(1+b)/2}(H-\delta w)^{-1}\,d^2w,
\end{aligned}
\tag{9}
$$

where the harmless constant and sign depend on the almost-analytic convention. The integral first acts with lower spectral cutoffs on a common core. Its displayed bounded estimate identifies the homogeneous extension.

On the fixed support of the extension, the spectral theorem gives
\[
\|(H-\delta w)^{-1}\|
\le\delta^{-1}|\operatorname{Im}w|^{-1},\qquad
\|H^{(1+b)/2}(H-\delta w)^{-1}\|
\le C_b\delta^{(b-1)/2}|\operatorname{Im}w|^{-1}.
\]
The second estimate is also valid at \(b=1\). A sufficiently high almost-analytic order makes the integral finite. Combining (8)–(9), with the literal product rule for \(A\chi_\delta U\), proves

$$
\boxed{
\mathfrak n_1(\chi_\delta U)
\le C_b\delta^{(b-1)/2}\mathfrak n_b(U),
\qquad 0<\delta\le1.
}
\tag{10}
$$

The range of \(\chi_\delta U\) is in \(D(A)\), since \(H\in C^1(A)\). Thus (10) supplies the actual moving-cutoff domain and norm needed in (7). It does not commute \(A\) through a spectral factor of \(h\).

## Original resolvent pairing

Let \(R(z)=P_0(H-z)^{-1}P_0\), and let \(|z|=\delta\). Apply (7) and (10) to the resonant spectral piece \(\chi_\delta R(z)\chi_\delta\). For sources with finite \(\mathfrak n_{b_j}(U_j)\), this gives the power \(\delta^{(b_1+b_2)/2-1}\).

The complementary piece has the same power directly. Its middle spectral multiplier is
\[
t^{(b_1+b_2)/2}\frac{1-\chi(t/\delta)^2}{t-z}.
\]
Its supremum is at most \(C\delta^{(b_1+b_2)/2-1}\) for \(0<b_1,b_2\le1\). Outside the plateau of \(\chi\), \(t\) is separated from \(|z|\); the exponent is at most one, so the high-energy part is bounded as well. Hence

$$
\boxed{
\|U_1^*R(z)U_2\|
\le C\,|z|^{(b_1+b_2)/2-1}
\mathfrak n_{b_1}(U_1)\mathfrak n_{b_2}(U_2).
}
\tag{11}
$$

This holds in both physical half-planes in a sufficiently small disk. On each fixed positive compact interval, the existing original positive-current LAP gives the selected boundary in the source graphs used here, so the same estimate passes to both real boundaries. Equivalently one may take those boundaries in the already established physical placements before using (11).

## Complete penalty source

Use exactly the original zero-Schur coordinates, as in [penalty zero inverse column](su3-penalty-zero-inverse-column.md):

$$
\begin{gathered}
C_0=\Pi_0C_3,\quad \mathcal E_0=\operatorname{Ran}C_0,
\quad A_0=C_0C_0^*|_{\mathcal E_0}>0,\\
C_1=P_0C_3,\quad B_0=C_1C_0^*,\quad
\Pi_{\mathcal R}=C_0^*A_0^{-1}C_0,\quad
D=C_1(1-\Pi_{\mathcal R}),\\
M(z)=1+D^*R(z)D,\qquad
R_D(z)=R(z)-R(z)D M(z)^{-1}D^*R(z).
\end{gathered}
\tag{12}
$$

Here \(B_0\) denotes the finite original-ground coupling, not the prescribed probe \(B_3\). The actual theorem gives \(\sup\|M(z)^{-1}\|<\infty\) near zero, on the full persistent source space.

For one fixed smooth \(\chi_0\), equal to one on that zero neighborhood, the actual improved source estimate is
\[
\chi_0(H)D:\mathscr C_3\longrightarrow\mathcal D_2.
\]
The source \(B_0\) has every physical moment below \(5/2\), including two. The [weighted generator power](su3-homogeneous-generator-weighted-power.md), equation (5), maps \(\mathcal H_2\) to \(\mathcal H_1\). Hardy therefore gives

$$
\boxed{
\mathfrak n_1(\chi_0(H)D)<\infty,\qquad
\mathfrak n_1(B_0)<\infty.
}
\tag{13}
$$

In the second assertion the fixed outer energy filter already present in \(A\) preserves the required weighted norms. Both columns lie in the original ground complement. Also \(H^{-1/2}D\) is bounded: its low part follows from the same source estimate, and its high part from the spectral gap away from zero. No global domain assertion for \(AD\) on arbitrary source vectors is made.

Apply (11) to the fixed low-energy parts in (13). The high-energy parts of the resolvent are analytic, with the required unweighted bounds. For each qualified \(U\) of order \(q\), this proves

$$
\begin{aligned}
\|D^*R(z)U\|+\|U^*R(z)D\|
&\le C_U|z|^{(q-1)/2},\\
\|B_0^*R(z)U\|+\|U^*R(z)B_0\|
&\le C_U|z|^{(q-1)/2},\\
\|D^*R(z)D\|+\|D^*R(z)B_0\|
+\|B_0^*R(z)B_0\|&\le C.
\end{aligned}
\tag{14}
$$

For the low piece of the second source in a mixed pairing, (9) with a fixed smooth cutoff shows that its order-\(q\) qualification is preserved. Alternatively the moving cutoff in the resonant term lies wholly in the plateau of \(\chi_0\). The off-energy mixed piece uses the bounded \(H^{-1/2}D\) just proved. Thus (14) does not assume weighted boundedness of \(M^{-1}\) on an unstated source scale.

Substitution into the exact formula in (12) gives

$$
\begin{aligned}
\|U_1^*R_D(z)U_2\|&\le C|z|^{q-1},\\
\|B_0^*R_D(z)U_j\|+\|U_j^*R_D(z)B_0\|
&\le C|z|^{(q-1)/2},\qquad
\|B_0^*R_D(z)B_0\|\le C.
\end{aligned}
\tag{15}
$$

Both actual mixed products in the Woodbury term are kept.

## Finite ground reconstruction

The full reduced \(h\)-resolvent is the unchanged finite-ground formula from [low probe dyadic criterion](su4-low-probe-dyadic-criterion.md), equations (21)–(22):

$$
R_h(z)
=(A_0-z)^{-1}|_{\mathcal E_0}
+\mathcal L(z)
\bigl[R_D(z)+zR_D(z)B_0\mathcal K_0(z)B_0^*R_D(z)\bigr]
\mathcal L^\#(z),
\tag{16}
$$

where
\[
\mathcal L(z)=\binom{-(A_0-z)^{-1}B_0^*}{1}
\]
and \(\mathcal K_0(z)\) is the same uniformly bounded finite Schur coefficient. When \(\mathcal E_0=0\), these finite blocks are omitted.

For an actual source \(T_j=L_a\) or \(Z\), its source in (16) is
\[
\mathcal L^\#(z)T_j
=P_0T_j-B_0(A_0-z)^{-1}\Pi_{\mathcal E_0}T_j.
\]
It has order-\(q\) qualification uniformly by (6) and (13). The finite diagonal term is bounded. The middle \(R_D\) pairing is \(O(|z|^{q-1})\) by (15). The final term, with its displayed factor \(z\), is \(O(|z|^q)\). Consequently

$$
\boxed{
\|T_1(\zeta)^*R_h(z)T_2(\xi)\|
\le C|z|^{q-1},
\qquad T_1,T_2\in\{L_a,Z\},
}
\tag{17}
$$

uniformly for their admissible endpoint parameters. The estimate applies to the reflected endpoints in (3) by taking the corresponding conjugate parameter. The actual reduced ground space is always \(Q_h\), and the lifted original-ground block in (16) has not been discarded.

## Positive-boundary expansion

Apply (17) to the exact identity (3). It proves

$$
\boxed{
\|F_a(z)-P_a(z)\|
\le C_{a,q}|z|^{1+q},
\qquad 0<q<a<\frac12.
}
\tag{18}
$$

This holds off the spectrum in both half-planes and passes to the actual selected boundaries on the positive atom-free interval. Their existence in the original endpoint placement is already known; (18) supplies its new quantitative zero rate. The analytic family in (3) then gives

$$
\boxed{
F_a^\pm(\lambda)
=P_a(0)+\lambda P_a'(0)+O(\lambda^{1+q}),
\qquad \lambda\downarrow0,\quad 0<q<a<\frac12.
}
\tag{19}
$$

Both selected positive values have the same first-order coefficients, also agreeing with the already identified negative-side coefficients. In particular their difference is \(O(\lambda^{1+q})\). This is an endpoint expansion in the complete weighted child-source norm.

The estimate controls the distance to the actual first-order value at zero. It does not bound \(F_a^\pm(\lambda)-F_a^\pm(\mu)\) by a power of \(|\lambda-\mu|\) for two nearby positive energies. Rapid variation inside a small positive shell is still a separate question. Thus no Hölder exponent above \(1/2\), no dyadic derivative exponent below \(1/2\), and no inverse for the full principal interface system is claimed.

Every proper source row and finite probe coordinate remains in (12)–(16). The ground free-center coordinate and all retained positive point coordinates stay principal; the atom-free zero window is only the one previously justified for this fixed reference.
