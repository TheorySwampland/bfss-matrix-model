# Binary finite-order source recursion

Date: 2026-10-20. Batch: 069. Status: an explicit finite recurrence for the actual filtered/Sylvester binary maps, its terminal completion, and a graded retained-clock comparison between nested orders. Taking order nine gives a corrected observing detector with \(O(h^9)\) Cook error while preserving its fifth-order preparation through \(O(h^6)\). The original compact source, cap and wave operator are unchanged. The stronger refactorization of the exact fifth-order detector is a separate question. The unit [ENTRY](../ENTRY.md) was reread in full; no earlier coefficient certificate was rerun.

## Fixed finite order

Fix an integer \(N\ge3\). Use the exact child comparison \(K_h=A_h+p_y^2/2\), actual moving-box Hamiltonian \(H(t)\), covariant inclusion \(I\), and fixed captured class of [fifth-order comparison](binary-fifth-order-comparison.md). Set \(R_t=1+t\), with the fixed speed absorbed in constants. Choose \(N\) nested retained and physical energy plateaux,

$$
F_i(t)=\chi_i(H(t))I\phi_i(K),
\qquad 0\le i\le N-1,
\qquad
\mathcal R(J)=HJ-JK-ih\dot J .
\tag{1}
$$

All margins are fixed before \(h\to0\). They include the finite child-position, outer-position and momentum capture margins. The actual complementary gap lies above the largest of these fixed windows. For a nested extension, keep the earlier plateaux and capture maps and place the additional finite plateaux inside the existing unused strict ambient buffer. The same ambient energy ceiling, fixed speed and binary wave operator \(W_h\) then suffice. No \(h\)-dependent speed, window count or cutoff width is introduced. The estimates below require these displayed fixed strict margins; an arbitrary construction whose final support exhausts its ambient buffer is not silently enlarged.

For the algebra through order \(N\), the external common-form estimates are needed through \(N\) derivatives, and the starting filtered defect through \(N-1\):

$$
\begin{aligned}
\|(K+1)^{-1/2}E^{(j)}(K+1)^{-1/2}\|
&\le C_jh^2R^{-2-j},\\
\|D^{-1/2}C^{(j)}(K+1)^{-1/2}\|
&\le C_jhR^{-1-j},\\
\|(H+c_*)^{-1/2}H^{(j)}(H+c_*)^{-1/2}\|
&\le C_jR^{-j},\\
\|\partial_t^j\mathcal R(F_i)\|
&\le C_jh^2R^{-2-j},
\qquad 0\le j\le N-1 .
\end{aligned}
\tag{2}
$$

The first three estimates have the same ranges as their counterparts in the fifth-order construction, with the external derivative ceiling increased to \(N\). Their finite extension differentiates the same contracted covariant residual. Terms vanishing at commuting child tuples retain their child-commutator factor; other coefficients gain one factor \(R^{-1}\) per external derivative. The child quartic multiplier is not differentiated. The fast section supplies every prescribed finite derivative and moment. The last line uses one additional derivative of \(F_i\) in its dynamic term.

Capture and the clock calculation below use a further finite set of mixed external, phase and momentum-conjugation derivatives. Their required orders are specified where used. All come from the same common-form coefficient calculation; none requires a child momentum commutator or an \(H\dot Y\) Hilbert estimate.

## Primitive reduction

For \(i<N-1\), retain the actual low-output cutoff \(\ell_i\), its complement \(q_i\), the next retained cutoff \(\psi_{i+1}\), and the fixed separated actual-output contour from [Sylvester locality](binary-sylvester-locality.md). For a right-filtered bounded source \(B\), define

$$
\begin{aligned}
Y_i(B)&=-\mathcal L_{H,K}^{-1}\!\left(q_i(H)B\right),\\
r_i(B)&=\psi_{i+1}(K)I^*\ell_i(H)B,\\
P_i(B)&=T_iB-ih\partial_tY_i(B),\\
T_i&=\ell_i(H)-F_{i+1}\psi_{i+1}(K)I^*\ell_i(H).
\end{aligned}
\tag{3}
$$

The exact identity is

$$
B+\mathcal R\!\left(Y_i(B)\right)
=F_{i+1}r_i(B)+P_i(B).
\tag{4}
$$

If \(B\) and its needed derivatives have grade \(h^mR^{-m}\), then \(Y_i(B)\) and \(r_i(B)\) have that grade, while \(P_i(B)\) has grade \(h^{m+1}R^{-m-1}\). More explicitly,

$$
\begin{aligned}
\|\partial_t^jY_i(B)\|_{\mathrm{form}}
+\|\partial_t^jr_i(B)\|
&\le C_jh^mR^{-m-j},\\
\|\partial_t^jP_i(B)\|
&\le C_jh^{m+1}R^{-m-1-j},\\
\operatorname{Ran}Y_i(B)&\subset D(H),
\qquad
\|HY_i(B)\|\le Ch^mR^{-m}.
\end{aligned}
\tag{5}
$$

The first line for \(j\ge1\) uses the common form domain. The last line is undifferentiated. The reduction consumes one source derivative in the second line. Its small factors are the actual \(T_i=O(h/R)\) and the displayed \(h\partial_t\), not an asserted large Sylvester gap.

## Triangular recurrence

Put \(M_i=N-i\) for \(0\le i\le N-2\), and initialize

$$
E_{i,2}=\mathcal R(F_i).
\tag{6}
$$

For \(m=2,\ldots,M_i\), form the finite convolution

$$
\begin{aligned}
C_{i,m}
&=\sum_{\substack{a+b=m\\a,b\ge2}}
Y_{i+1,a}r_{i,b},\\
B_{i,m}&=E_{i,m}-C_{i,m},\\
(Y_{i,m},r_{i,m},E_{i,m+1})
&=\bigl(Y_i(B_{i,m}),r_i(B_{i,m}),P_i(B_{i,m})\bigr).
\end{aligned}
\tag{7}
$$

An empty sum is zero. Only already available coefficients enter: \(a,b\le m-2\), and the next row has every required \(Y_{i+1,a}\). One may compute all rows at degree two, then all eligible rows at degree three, and so forth. The original right filter remains on every product, while its intermediate retained range lies inside the next plateau.

The derivative induction closes with

$$
\|\partial_t^jE_{i,m}\|
+\|\partial_t^jB_{i,m}\|
\le C_{i,m,j}h^mR^{-m-j},
\qquad
0\le j\le M_i-m+1.
\tag{8}
$$

Indeed a reduction at degree \(m\) leaves one fewer available derivative at degree \(m+1\). In a product with \(a+b=m\), the next-row \(Y_{i+1,a}\) is available through \(M_i-a\) derivatives and \(r_{i,b}\) through \(M_i-b+1\), both at least the order required in (8). Ordinary finite product differentiation therefore suffices.

Define

$$
\begin{aligned}
J_i^{(N)}&=F_i+\sum_{m=2}^{M_i}Y_{i,m},
&
r_i^{(N)}&=\sum_{m=2}^{M_i}r_{i,m},
&&0\le i\le N-2,\\
J_{N-1}^{(N)}&=F_{N-1}.
\end{aligned}
\tag{9}
$$

Summing (4), with the subtractions in (7), gives the exact remainder

$$
\boxed{
\begin{aligned}
\mathcal R(J_i^{(N)})
&=J_{i+1}^{(N)}r_i^{(N)}+\mathcal E_i^{(N)},\\
\mathcal E_i^{(N)}
&=E_{i,M_i+1}
-\!\!\sum_{\substack{2\le a\le M_i-1,\ 2\le b\le M_i\\
a+b\ge M_i+1}}
Y_{i+1,a}r_{i,b}.
\end{aligned}}
\tag{10}
$$

Every product left in (10) has grade at least \(h^{M_i+1}R^{-M_i-1}\). Thus

$$
\boxed{
\|\mathcal E_i^{(N)}\|
\le C_Nh^{N+1-i}R^{-N-1+i},
\quad 0\le i\le N-2,
\qquad
\|\mathcal R(F_{N-1})\|\le Ch^2R^{-2}.
}
\tag{11}
$$

For \(N=5\), (7) subtracts \(Y_{i+1,2}r_{i,2}\) at degree four and \(Y_{1,2}r_{0,3}+Y_{1,3}r_{0,2}\) at degree five, reproducing the published finite table. The recurrence never applies \(\mathcal R\) to \(Yr\); it introduces no \([K,r]\).

## Capture and domain

The finite operations in (7) preserve the base, fast, common-form and mixed phase locality classes established in [capture time moment](binary-capture-time-moment.md). A phase commutator of order \(L\) gives \(h^LR^{-L/2}\). Consequently a discarded-source bound \(h^{N+1}R^{-P}\) before multiplication by a history is obtained by choosing

$$
L\ge\max\{N+1,\,2P+1\}
\tag{12}
$$

for the Hilbert estimate and one local physical kinetic graph. Any additional specified finite polynomial graph loss is added to this finite requirement as in the original locality proof. For \(N=9\), \(P=3\), the basic choice \(L=10\) suffices before those extra graph requirements. This is a finite differentiability and collar prescription, not an appeal to an unweighted negligible remainder.

Use \(N-1\) successive captured births with the existing explicit compact prefilters and exact smooth child and outer filters. The strict child and outer margins are unchanged in form:

$$
\begin{aligned}
b_{i+1}R_t-b_iR_s-V_i(t-s)&\ge\delta_iR_t,\\
D_iR_t-d_iR_s-a_i(t-s)&\ge\delta_i'R_t,
\qquad 0\le s\le t.
\end{aligned}
\tag{13}
$$

The exact child wave estimate and free outer propagation therefore apply uniformly in birth and observation time. For the captured recursions

$$
\begin{aligned}
u_0(t)&=e^{-itK_h/h}f_h,\\
u_{i+1}(t)&=-\frac ih\int_0^t
e^{-i(t-s)K_h/h}r_i^{(N)}(s)u_i(s)\,ds,
\end{aligned}
\tag{14}
$$

induction gives \(\|u_i(t)\|\le C_Nh^i\). Each birth has an explicit captured seed seminorm bounded by \(C_Nh^{i+2}R_s^{-2}\). The discarded part of its source is bounded by \(C_Nh^{i+N+1}R_t^{-P}\); the physical collar, zero-extension and neighboring-box errors can be placed at the same or smaller total order.

All \(Y_{i,m}\) belong to the actual output operator domain by the fixed contour. Physical localization uses their local kinetic collar graphs and common-interior resolvent comparison. This proves, after gluing, an actual full-space approximation with

$$
v_N(t)=\sum_{i=0}^{N-1}J_i^{(N)}(t)u_i(t)\in D(H_h),
\qquad
\|(H_h-ih\partial_t)v_N(t)\|
\le C_Nh^{N+1}R_t^{-2}.
\tag{15}
$$

The separate localization errors can be made \(O(h^{N+1}R_t^{-3})\); the slower decay in (15) comes from the terminal term \(\mathcal R(F_{N-1})u_{N-1}\).

## Terminal completion

The convergent retained integrals define

$$
\begin{aligned}
a_{j,h}^{(N)}
&=-\frac ih\int_0^\infty
e^{itK_h/h}r_{j-1}^{(N)}(t)u_{j-1}(t)\,dt,
\qquad 1\le j\le N-1,\\
\alpha_N&=f_h+\sum_{j=1}^{N-1}a_{j,h}^{(N)},
\qquad \|a_{j,h}^{(N)}\|\le C_Nh^j .
\end{aligned}
\tag{16}
$$

Replace only the terminal reconstruction by the same exact wave operator:

$$
v_N^\sharp(t)
=\sum_{i=0}^{N-2}J_i^{(N)}(t)u_i(t)
+W_hu_{N-1}(t).
\tag{17}
$$

Its initial vector is still \(J_0^{(N)}(0)f_h\), since all later histories vanish at zero, and its outgoing coefficient is still exactly \(\alpha_N\). The last birth \(b_{N-1}=r_{N-2}^{(N)}u_{N-2}\) has captured seminorm \(C_Nh^NR_t^{-2}\). The existing coarse future Cook estimate from that birth gives

$$
\|(W_h-F_{N-1}(t))b_{N-1}(t)\|
\le C_Nh^{N+1}R_t^{-3}.
\tag{18}
$$

The exact residual is the finite sum of \(\mathcal E_i^{(N)}u_i\), this terminal difference, and the separately retained physical capture defects. Equations (11)–(18) prove

$$
\boxed{
\|\mathcal F_N^\sharp(t)\|
\le C_Nh^{N+1}R_t^{-3},
\qquad
\int_0^\infty R_t\|\mathcal F_N^\sharp(t)\|\,dt
\le C_Nh^{N+1},
\qquad
\|W_h\alpha_N-J_0^{(N)}(0)f_h\|\le C_Nh^N.
}
\tag{19}
$$

No additional wave operator is constructed, and no source is propagated backward under an assumed capture property.

The first-position argument of [static terminal position](binary-static-terminal-position.md) also scales directly. The local part of the residual has physical output radius \(CR_t\), while its last noncompact term is treated by the same static exterior reconstruction on the actual captured last birth. Therefore, for the same fixed global energy filter \(\chi\),

$$
\boxed{
e_N=\chi(H_h)\bigl(W_h\alpha_N-J_0^{(N)}(0)f_h\bigr),
\qquad
\|e_N\|+\|\rho e_N\|\le C_Nh^N.
}
\tag{20}
$$

The input to that static estimate is its captured seminorm \(h^NR_t^{-2}\); the coarse static factor \(h\) yields \(h^{N+1}R_t^{-2}\) in the weighted completed defect. The globally filtered position-growth estimate then gives (20) after the Cook factor \(h^{-1}\). No stronger decay of the static interaction is assumed.

## Graded retained clock

Let \(T_K\) be the fixed channel clock on the common strict outer-momentum annulus. The exact momentum-conjugation argument of [on-shell tail derivative](binary-on-shell-tail-derivative.md#retained-source-graph) extends to each source grade, giving

$$
\boxed{
\|r_{i,m}^{\mathrm{cap}}(t)\|
\le Ch^mR_t^{-m},
\qquad
\|[T_K,r_{i,m}^{\mathrm{cap}}(t)]\|
\le Ch^{m+1}R_t^{-m}.
}
\tag{21}
$$

Here one exact momentum-conjugation derivative and its needed mixed external derivatives are included. Conjugate the whole construction by \(e^{i\theta\cdot y/h}\), including \(K_\theta=A_h+|p+\theta|^2/2\), every right filter \(\phi_i(K_\theta)\), the complete drift and connection, and the capture cutoffs. This is not differentiation of a central boost parameter alone. At the reference operator the complete low-output defect remains zero for every \(\theta\); differentiating that reference identity retains the small block difference. The separated contour preserves the \(h^m\) source estimate for \(Y_i(B)\) and \(r_i(B)\). Differentiating \(T_iB-ih\partial_tY_i(B)\) preserves its extra \(h\), because the differentiated \(T_i\) is still \(O(h/R)\). Products in (7) preserve the sum of grades. The external translation commutator contributes \(hR^{-1}\), and the position commutator contributes \(h\) times the exact conjugation derivative. In the symmetrized clock the former is multiplied by a captured position of size \(R_t\). Both therefore give the second bound in (21). Cutoff commutators retain the same grade.

In interaction picture, the scalar clock time shifts cancel at the strict momentum plateaux. The finite recurrence consequently yields

$$
\|a_{j,h}^{(N)}\|+\|T_Ka_{j,h}^{(N)}\|
\le C_Nh^j
\bigl(\|f_h\|+\|T_Kf_h\|\bigr),
\qquad
\|\alpha_N\|+\|T_K\alpha_N\|\le C_N.
\tag{22}
$$

This is a graph estimate for the actual retained coefficient. It makes no assertion about \(T_KW_h^*\) on the physical error \(e_N\).

## Nested order comparison

Extend order five to order nine with the same first five filtered inclusions, primitive reductions, physical identifications and capture cutoffs. The recurrence is consistent degree by degree. In particular,

$$
\begin{aligned}
J_0^{(9)}-J_0^{(5)}
&=\sum_{m=6}^{9}Y_{0,m}=O(h^6R^{-6}),\\
\Delta r_i:=r_i^{(9)}-r_i^{(5)}
&=\sum_{m=6-i}^{9-i}r_{i,m},
\qquad 0\le i\le3,\\
\|\Delta r_i\|&\le Ch^{6-i}R^{-6+i},\\
\|[T_K,\Delta r_i]\|&\le Ch^{7-i}R^{-6+i}.
\end{aligned}
\tag{23}
$$

Thus the old low-degree maps remain actual summands. Expanding the ordered integrals retains all the old four histories, with additional terms containing a higher-degree source or a later history. It is not a replacement of the original embedding by an unrelated close map.

More generally, suppose captured seeds \(f_9,f_5\) satisfy

$$
\|f_9-f_5\|+\|T_K(f_9-f_5)\|\le Ch^5.
\tag{24}
$$

In interaction picture the difference of the first four histories obeys

$$
\Delta a_{i+1}(t)
=-\frac ih\int_0^t
\left(\widetilde r_i^{(9)}(s)\Delta a_i(s)
+\Delta\widetilde r_i(s)a_i^{(5)}(s)\right)\,ds .
\tag{25}
$$

The second term has grade \(h^{-1}h^{6-i}h^i=h^5\). Its clock commutator has one additional \(h\); the old history clock graph is \(O(h^i)\). The first term is controlled by the induction hypothesis. The new histories of indices \(j\ge5\) are \(O(h^j)\) in the same graph. Therefore

$$
\boxed{
\|\alpha_9-\alpha_5\|
+\|T_K(\alpha_9-\alpha_5)\|\le Ch^5.
}
\tag{26}
$$

In the exact coarea representation \(T_K=ih\partial_E\), so the one-dimensional Hilbert-valued Sobolev inequality gives

$$
\boxed{
\sup_E\|\alpha_9(E)-\alpha_5(E)\|\le Ch^{9/2}.
}
\tag{27}
$$

Fixed smooth spectral cutoffs preserve (24)–(27), with their explicit \(ih\chi'\) commutator. Separately normalizing the two coefficients also preserves these bounds: their norm difference is \(O(h^5)\), their norms stay bounded below, and their individual clock graphs are bounded.

## Corrected observing detector

For the corrected-observer construction, take exactly the old captured seed \(f_9=f_5\). Define \(d_9\) and \(d_5\) by separately normalizing \(J_0^{(9)}(0)f_5\) and \(J_0^{(5)}(0)f_5\). Then

$$
\boxed{
\|d_9-d_5\|\le Ch^6,\qquad
\left\|W_h\frac{\alpha_9}{\|\alpha_9\|}-d_9\right\|
\le Ch^9.
}
\tag{28}
$$

Thus no new matching to a separately prescribed regular detector is required for this use. The fifth-order range comparison already puts \(d_5\) within \(O(h^5)\) of the original regular bright detector; \(d_9\) has the same property. Pairing either change with any bounded spectral observation of the unchanged normalized compact source costs at most that norm error. In particular the original \(ch^2\delta_h\) mesoscopic cross observation survives for every fixed \(1/2<a<1\), \(\delta_h=h^a\).

Equations (20) and (28) apply to the corrected observer, with its complete eight-history coefficient. They do not alone improve the original fifth-order physical error. To transfer (27) to that error would additionally require a same-vector representation of \(\chi(H_h)d_5\) by an order-nine captured preparation with \(O(h^9)\) physical error and the graph control (24). Norm closeness of two physical detectors does not supply such a representation or a graph estimate after \(W_h^*\).

The new construction changes only the observing detector within the stated norm error. It keeps the original compact source, source-exhaustive cap, physical sign, ordinary type, exact child and wave operator. No growing-energy matching-kernel coverage follows from the finite recursion itself.
