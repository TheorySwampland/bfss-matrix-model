# SU(4) spectator uniform child dressing

Date: 2026-10-25. Batch: 099. Status: the actual inner SU(2) fast dressing has a defect of outer source weight \(3/2\) in its literal original regular-row slot. The estimate is uniform over the complete spectator kinetic spectrum. The physical extension retains the original inner cutoff and the nonlocal complementary inverse, including its collar term. The complete product inverse gives a regular selected response for this defect. The unit [entry](../ENTRY.md) was reread in full, together with the current status.

## Original slot

Use the same original regular row, scalar section and admitted right padding as in [fixed child core selected range](su4-fixed-child-core-selected-range.md). In its actual mass-normalized Jacobi coordinates put

\[
Y\in\mathbb R^{18},\qquad b\in\mathbb R^9,\qquad
K=H_2+T_Y,\qquad K_0=T_b+T_Y,\qquad T=\mathcal J\chi_0.
\tag{1}
\]

Here both free kinetic terms have coefficient \(1/2\). The embedding \(\mathcal J\) includes the physical density, normalized compact fast factor and Clifford map; \(\chi_0\) is the unchanged original inner cutoff. Write \(r=\langle b\rangle\), \(m=\langle Y\rangle\), and \(\varrho=\langle b,Y\rangle\). The original padding \(\sigma_r\) obeys, outside its fixed core,

\[
r\ge c_*\varrho\quad\text{on }\operatorname{supp}\sigma_r,
\qquad \sigma_rc_r=c_r,
\qquad \|c_r\|_{H^1_{-1}(\varrho)}\le CN.
\tag{2}
\]

All derivatives of its smooth original multipliers have their usual scaled bounds. Equation (2) is a support statement for the actual extraction. It is not assigned to a propagated free coefficient. The bounded-core conclusion and its positive source estimate are already proved in the linked note and are used below without repeating that argument.

Let \(\mathcal X_a\) be the complete free product first graph with child weight \(r^a\): its equivalent norm is
\[
\|r^af\|+\|r^a\nabla_bf\|+\|r^a\nabla_Yf\|,
\qquad \mathcal Y_a^0=(\mathcal X_{-a})^*.
\]
These are child-weighted spaces, distinct from the outer spaces \(\mathcal V_s^{\rm out}(K)\), \(\mathcal Y_s^{\rm out}(K)\) used in the final response estimate.

## Complete complementary inverse

Choose one auxiliary exterior \(\Omega=\{r_{\rm ext}>R\}\), with \(r_{\rm ext}\asymp\langle X_2\rangle\) and equal to \(r\) near the entire section support. The letter \(r\) also denotes this physical extension on the complementary space. The exterior can be chosen as large as the fixed finite weight range below requires. This changes no original cutoff: its omitted part will remain an explicit fixed-child-core term.

Use the actual minimal exterior compression from [SU(2) Schur resolvent map](su2-schur-resolvent-map.md), with
\[
P=\mathcal J\mathcal J^*,\quad Q=1-P,\quad L_Q\ge cr_{\rm ext},
\quad M=QH_2\mathcal J
\]
in the stated charge-form sense. The inverse and exact retained defect are

\[
\begin{aligned}
\mathscr R(z)&=(L_Q+T_Y-z)^{-1},\\
V_Y(z)&=H_P-T_b-M^*\mathscr R(z)M,
\qquad H_P=\mathcal J^*H_2\mathcal J.
\end{aligned}
\tag{3}
\]

There is no spectator cap in (3). For \(\operatorname{Re}z\le E_*\), increase \(R\) once so that the full complementary form is uniformly coercive. Let \(\mathcal E_Y\) be its unshifted graph with squared norm
\(\|L_Q^{1/2}g\|^2+\|T_Y^{1/2}g\|^2\). Weighted conjugation by \(r^a m^s\) uses only the charge product rule. Its real part loses the square of the bounded logarithmic derivative; the loss is absorbed by \(L_Q\ge cr\). Thus every fixed pair of polynomial weights has its actual gapped form inverse.

In particular, the weighted coupling estimate from the Schur note gives

\[
\boxed{
\|r^{a+1}\mathscr R_s(z)Mf\|_{\mathcal E_Y}
+\|r^{a+3/2}\mathscr R_s(z)Mf\|
\le C_{a,s,E_*}\|f\|_{\mathcal X_a},
\qquad
\mathscr R_s=m^s\mathscr Rm^{-s}.
}
\tag{4}
\]

To see that the added kinetic energy causes no loss, the original off-diagonal estimate is
\(\|r^pMf\|_{\mathcal E^*}\le C(\|r^{p-3/2}\nabla_bf\|+\|r^{p-1}f\|)\).
The full product dual norm is no larger; take \(p=a+1\) and use the conjugated coercive inverse. Its gap gives the second term in (4). The spectator derivative in the first term is retained. These are bounds for the global physical complementary inverse, not for independently frozen oscillators.

## Uniform improved defect

The [SU(2) zero resolvent](su2-zero-resolvent.md), equation (8), proves the actual zero-energy improvement

\[
V(0)=H_P-T_b-M^*L_Q^{-1}M:
H^1_a(b)\longrightarrow H^{-1}_{a+5/2}(b).
\tag{5}
\]

Tensoring this operator with the identity in \(Y\) preserves the estimate on the complete product graph. The necessary new point is that its comparison with (3) is uniform even when the shifted energy tends to minus infinity.

Fourier transform only in \(Y\), and set \(\tau=|p_Y|^2/2\), \(\lambda=z-\tau\). On a child annulus \(r\asymp L\), use
\[
\eta_L(f)^2=L^{-3}\|\nabla_bf\|^2+L^{-2}\|f\|^2,
\quad
\|f\|_{1,\tau}^2=\|\nabla_bf\|^2+(1+\tau)\|f\|^2.
\]
The exact resolvent identity and the annular complementary gap give

\[
\begin{aligned}
V(\lambda)-V(0)&=-\lambda M^*(L_Q-\lambda)^{-1}L_Q^{-1}M,\\
|\langle h,(V(\lambda)-V(0))f\rangle|
&\le C\frac{1+\tau}{L+\tau}\eta_L(h)\eta_L(f)\\
&\le CL^{-3}\|h\|_{1,\tau}\|f\|_{1,\tau}.
\end{aligned}
\tag{6}
\]

The middle spectral factor is \(L_Q(L_Q-\lambda)^{-1}L_Q^{-1}=(L_Q-\lambda)^{-1}\), with norm at most \(C/(L+\tau)\) on the enlarged annular realization. The last inequality follows from
\[
\frac{1+\tau}{L+\tau}
\left(L^{-3}+\frac{L^{-2}}{1+\tau}\right)
\le CL^{-3}.
\]
Thus the undifferentiated source at large spectator momentum is paid for by the full graph, not by a bounded-energy assumption on \(\lambda\).

The same radial and transverse collar comparisons used in (5) globalize (6). Their complementary gap is now \(cL+\tau\), so their separated-annulus bounds are uniform in \(\tau\); neighboring annuli use (6), and separated annuli have the existing exponentially small error with this stronger gap. The first Dirichlet annulus uses the same zero-trace strip estimate. Dyadic summation and the complete Fourier integral therefore prove

\[
\boxed{
V_Y(z)-V(0)\otimes1:
\mathcal X_a\longrightarrow\mathcal Y^0_{a+3},
\qquad
V_Y(z):\mathcal X_a\longrightarrow\mathcal Y^0_{a+5/2}.
}
\tag{7}
\]

Constants are uniform on a fixed bounded real-energy strip and bounded imaginary interval, with every spectator momentum and angular mode included. All products in (6) are complementary form products.

## Outer weight

For \(w=m^s\), define \(B_s=wT_Yw^{-1}-T_Y\). This is a first-order form with bounded coefficients and bounded zero-order part. Since \(w\) commutes with the exact child maps,

\[
\boxed{
wV_Y(z)w^{-1}-V_Y(z)
=M^*\mathscr R(z)B_s\mathscr R_s(z)M.
}
\tag{8}
\]

The first-order form pairing is bounded by the sum of a spectator derivative on either fast factor times the Hilbert norm of the other. Equation (4) gives child-weight gain one on the full graph and gain \(3/2\) on the Hilbert factor. For \(f\in\mathcal X_a\), \(h\in\mathcal X_{-a-5/2}\), pair the graph weight \(-a-3/2\) on the reflected \(h\) factor with Hilbert weight \(a+3/2\) on the \(f\) factor, and reverse those roles for the second term. Hence

\[
\boxed{
wV_Y(z)w^{-1}:\mathcal X_a\longrightarrow
\mathcal Y^0_{a+5/2}
\quad\text{for every fixed }s.
}
\tag{9}
\]

This accounts for the noncommutation with the outer weight. In particular, one cannot obtain (9) merely by taking the supremum of a Fourier multiplier bound and then inserting \(m^s\).

For every fixed smooth multiplier \(a_0(b)\) supported away from the auxiliary boundary and with bounded derivatives, (2) gives
\[
\|m^{3/2}a_0\sigma_rf\|_{\mathcal X_{-5/2}}
\le C\|f\|_{H^1_{-1}(\varrho)}.
\]
Choose a fixed left cutoff \(\theta_b\) vanishing near that boundary. It makes the reflected Schur test a zero-trace vector. The section and reflected section preserve the complete product form, so applying (9) proves the physical source bound

\[
\boxed{
\mathcal J\theta_b V_Y(z)a_0\sigma_r:
H^1_{-1}(\varrho)\longrightarrow
\mathcal Y^{\rm out}_{3/2}(K).
}
\tag{10}
\]

No support is assigned to the nonlocal output. The support margin is used only on the original input in the displayed norm inequality.

## Exact physical dressing

Choose auxiliary child cutoffs \(\chi_e\) and \(\theta\) as follows. Both vanish near the artificial exterior boundary, \(\chi_e=1\) beyond a fixed larger child radius, and \(\theta=1\) near the entire support of \(\chi_e\). The physical extension of \(\theta\) is a function of \(r_{\rm ext}\), equal to its slow version \(\theta_b\) on the section kernel. Set

\[
a=\chi_e\chi_0,\qquad b_0=(1-\chi_e)\chi_0,
\qquad G(z)=\mathscr R(z)Ma,
\qquad T_d(z)=T-\theta G(z).
\tag{11}
\]

The correction \(\theta G\) extends by zero to the full physical child form because \(\theta\) vanishes near the artificial boundary. No conormal boundary term is discarded. Locality in the slow coordinate gives \(\theta Ma=Ma\) and \(\theta_b(H_P-T_b)a=(H_P-T_b)a\). Block multiplication in the exterior and the full physical cutoff product rule now give the exact identity

\[
\boxed{
(K-z)T_d(z)=T(K_0-z)+F_d(z),
}
\tag{12}
\]

where, in the displayed order,

\[
\boxed{
\begin{aligned}
F_d(z)={}&\mathcal J\theta_b V_Y(z)a
+(H_2\mathcal J-\mathcal JT_b)b_0
+\mathcal J[T_b,\chi_0]\\
&-[H_2,\theta]G(z).
\end{aligned}
}
\tag{13}
\]

This retains the original fixed cutoff current. The left factor \(\theta_b\) in the Schur term is essential for its actual exterior form domain. Formally expanding that term gives \(\mathcal JV_Ya+\mathcal J(1-\theta_b)M^*G\), since the corresponding local retained term vanishes on \(1-\theta_b\); (13) keeps their already combined, zero-trace form. The two local core terms have the positive source bounds of the batch-098 fixed-core result after \(\sigma_r\). The last line is nonlocal and is not identified with a compactly supported input operator.

Nevertheless that last line has every fixed positive outer source weight in this slot. Its output observation lies in a fixed child collar. For any fixed \(s\ge0\), (2) gives
\[
\|m^sa\sigma_rf\|_{\mathcal X_{-s-1}}
\le C_s\|f\|_{H^1_{-1}(\varrho)}.
\]
Apply (4) with exponent \(-s-1\) to \(m^sG\sigma_rf\). Its fast graph is controlled with child weight \(-s\), which is equivalent to the unweighted graph on that fixed output collar. The first-order physical current maps that graph to the local physical form dual. Since it commutes with \(m^s\), this proves its outer source weight \(s\). This argument controls the actual nonlocal tail by weighted inversion; it does not assume that its output retains the regular cone.

Together with (10), these observations prove

\[
\boxed{
F_d(z)\sigma_r:
H^1_{-1}(\varrho)\longrightarrow
\mathcal Y_{3/2}^{\rm out}(K)
\quad\text{uniformly}.
}
\tag{14}
\]

The family is norm continuous in this displayed operator space through the real axis. Indeed the fast inverse is gapped there; its resolvent difference has two reconstructed Hilbert factors, of combined child gain three. The same weighted argument applies to the collar observations. No compactness is asserted for the full defect, whose principal retained error can have second differential order.

For reference, the correction itself satisfies
\[
\|\theta G(z)\sigma_rf\|_{\mathcal V_0(K)}
\le C\|f\|_{H^1_{-1}(\varrho)}.
\]
This follows from (4) with exponent \(-1\) and (2). Thus the dressing adds an actual controlled fast field to the original critical extraction.

## Selected response and retained companion

For every \(1/2<t<1\), the full [asymmetric product source return](su4-asymmetric-product-source-return.md), equation (6), applies with \(2-t<3/2\). Hence

\[
\boxed{
(K-z)^{-1}_\pm F_d(z)\sigma_r:
H^1_{-1}(\varrho)\longrightarrow
\mathcal V^{\rm out}_{-t}(K)
\quad\text{uniformly on the original energy strip}.
}
\tag{15}
\]

At nonreal \(z\) this is the ordinary physical form resolvent of the positive source in (14). At real \(z\) it has its actual selected strong limit for every fixed input, and for every strongly convergent input family. Bounded weakly convergent inputs have the corresponding weak selected limit, using the reflected strong product limit. A merely weak input does not give strong convergence.

Every child spectral projection commutes with the outer weight and is bounded on the complete product form. Thus (14)–(15) hold after the original \(q\), any of its ground or positive point pieces, or the complete continuous projection. The physical estimate itself keeps all of them. No physical moment of a modified atom and no spectral exclusion near a spectator threshold is used.

To keep the original source and comparison equations explicit, retain
\[
(H_4-z)u=F=Ar_a+I_{\rm phys}r_s,
\quad r_a=M_d^{-1}(\xi-j^\sharp f),
\quad r_s=\mathcal S_Af-jM_d^{-1}\xi.
\]
For the actual pair and regular extractions, set
\[
a_c=E_cu,\quad c_r=E_ru,\quad
S_c=(K-z)a_c,\quad S_r=(K_0-z)c_r.
\]
Both sources retain their complete extraction defects and the same \(F\). Equation (12) gives

\[
\boxed{
(K-z)(a_c-T_d(z)c_r)=S_c-TS_r-F_d(z)c_r.
}
\tag{16}
\]

All proper and finite-probe columns, the full metric \(M_d\), source Grams, original caps and independent old residuals remain in these expressions. In particular, (16) imposes no equality of independent source coordinates and assigns no separate optical zero.

There are two useful ordering cautions which follow directly from (12):

\[
\begin{aligned}
(K-z)T_d\sigma_r
&=T\sigma_r(K_0-z)+T[K_0,\sigma_r]+F_d\sigma_r,\\
KT_d-T_dK_0
&=F_d+(T-T_d)(K_0-z).
\end{aligned}
\tag{17}
\]

Thus replacing the right-hand \(T\) by \(T_d\) creates the displayed residual companion. The original angular current is still in its actual order; its scalar selected return is the separate result in [regular angular source return](su4-regular-angular-source-return.md). Equation (14) does not authorize moving \(\sigma_r\) through a free inverse and applying it to an unrestricted propagated coefficient.

The new result supplies the actual exterior fast-dressing defect and its real selected range in the original supported row. It leaves the remaining propagated overlap current and the complete physical comparison Grams in the joined system.
