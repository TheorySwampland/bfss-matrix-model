# Binary stationary matching product

Date: 2026-10-20. Batch: 056. Status: an exact ordered source identity realizes the remaining signed cap pairing as a bounded Hilbert-space pairing. A reciprocal free matrix Schrödinger example then shows that the accepted source-specific detector estimates, including the order-three complementary source and its improved paired estimate, permit complete cancellation of the stationary product. The complementary cap term can have the same leading norm as the cap. An adjoint-source Gram gives a positive source-specific alternative, but it does not supply an observation on the entire exact core matching kernel. These deductions await independent review. The unit [ENTRY](../ENTRY.md) was reread in full; the forum is closed and no partner unit is used.

The target is \(A_{\mathrm{sq},2}\beta_h\), with the actual cap diagonal \(\beta_h\) from [global diagonal transfer](binary-global-diagonal-transfer.md). It is different from the already nonzero ordered observation of \(A_{\mathrm{sq},2}\alpha_h\) in [incoming complement transfer](binary-incoming-complement-transfer.md). No new lower bound for the target product is claimed.

## Ordered adjoint source

Use the unchanged compatible incoming frame and its full physical Gram:

$$
S=S_{\mathrm{sq},2},\qquad
G=S^*J_-S,\qquad
\Gamma=G^{-1}S^*J_-,\qquad
A(E)=\Gamma(E)\mathcal C_-\Psi_{\rm ch}(E).
\tag{1}
$$

Let \(b_h(E)\) be the actual incoming coefficient from that note and put \(g_h(E)=G(E)b_h(E)\). On its common finite source identification, write

$$
\|g\|_{\mathcal X_h}
=\|g\|_{L^2_E}+\|h\partial_Eg\|_{L^2_E},
\qquad
\|g_h\|_{\mathcal X_h}\le C.
\tag{2}
$$

Every source has the stated compact energy cutoff. The source action and Hermite energy envelope stay in \(b_h\). The accepted frame bounds imply
\(\|\Gamma^*g\|_{\mathcal X_h}\le C\|g\|_{\mathcal X_h}\) on this source graph.

Choose a fixed physical energy filter \(\phi(H)\) equal to one on that energy support. The complete filtered trace and its adjoint are bounded:

$$
T_h=\mathcal C_-\phi(H),\qquad
\|T_h\|\le Ch^{-1/2},\qquad
T_h^*=\phi(H)\mathcal C_-^*.
\tag{3}
$$

The adjoint in (3) contains both physical surface rows. Define an actual Hilbert-space source family and its exact channel diagonal by

$$
\begin{aligned}
q_{{\rm ad},h}[g](E)
&=ih\,T_h^*\Gamma(E)^*g(E),\\
\mathcal K_hg
&=\mathfrak d_{\rm ch}[T_h^*\Gamma^*g],\\
\gamma_h
&=\mathfrak d_{\rm ch}[q_{{\rm ad},h}[g_h]]
=ih\,\mathcal K_hg_h.
\end{aligned}
\tag{4}
$$

Here \(\mathfrak d_{\rm ch}\) is the Hilbert-valued ordered diagonal established in the global-transfer note. The source estimate before taking the diagonal gives

$$
\|q_{{\rm ad},h}[g]\|_{\mathcal X_h(\mathscr H)}
\le Ch^{1/2}\|g\|_{\mathcal X_h},
\qquad
\|\mathcal K_hg\|_{L^2_E}\le Ch^{-1}\|g\|_{\mathcal X_h}.
\tag{5}
$$

There is no source-rank factor. In a regular stationary chart,
\(\mathcal K_hg(E)=A(E)^*g(E)\), with the energy-normalized channel column. Formula (4), rather than that pointwise expression, defines the completed graph realization.

For the actual \(g_h=Gb_h\), the exact Gram identity gives

$$
\Gamma^*g_h=J_-Sb_h,\qquad
q_{{\rm ad},h}[g_h]
=ih\,\phi(H)\mathcal C_-^*J_-Sb_h.
\tag{6}
$$

Thus this is the incoming Green-layer source of the original reference part of the actual incoming trace. It is not the outgoing cap source. The fixed physical filter in (6) regularizes the surface source without changing its on-shell channel coefficient.

The physical ordered synthesis retains its atomic contributions before applying the reducing channel transform. That transform removes the atoms of the full synthesized source; no separate cap residue is declared zero.

Define the incoming observation as a graph-dual map
\(\mathfrak A_h:L^2_{\rm ch}\to\mathcal X_h'\) by

$$
[g,\mathfrak A_hf]
:=\langle\mathcal K_hg,f\rangle_{L^2_E}.
\tag{7}
$$

The pairing is conjugate linear in \(g\) and linear in \(f\). In a regular chart it equals \(\int\langle g(E),A(E)f(E)\rangle\,dE\). Formula (5) makes (7) bounded for every \(f\in L^2_{\rm ch}\); a global \(L^2_E\) bound for the stationary row is unnecessary.

Write the accepted incoming observation and cap current, using the same actual physical overlap \(M_h\), as

$$
\begin{aligned}
\mathcal L_h
&=\sqrt{2\pi h}\int
\langle A(E)\alpha_h(E),g_h(E)\rangle\,dE
 =M_h+O(h^{9/2}),\\
\mathcal I_h
&=M_h+O(h^5),\\
M_h&=c_hh^{25/6}+O(h^{67/16}),
\qquad |c_h|\ge c>0,\qquad \|\alpha_h\|_2=1.
\end{aligned}
\tag{8}
$$

The first integral is ordered as in (7). The exact current normalizations then give

$$
\begin{aligned}
\langle\alpha_h,\gamma_h\rangle
&=i\sqrt{\frac h{2\pi}}\,\mathcal L_h,\\
\langle\alpha_h,\beta_h\rangle
&=i\sqrt{\frac h{2\pi}}\,\mathcal I_h,\\
\|\gamma_h\|_2&\ge c_1h^{14/3},
\qquad
\|\beta_h\|_2\ge c_2h^{14/3}.
\end{aligned}
\tag{9}
$$

The positive adjoint-source observation is consequently

$$
\boxed{
[g_h,\mathfrak A_h\gamma_h]
=\frac{i}{h}\|\gamma_h\|_2^2,
\qquad
\operatorname{Im}[g_h,\mathfrak A_h\gamma_h]
\ge c h^{25/3}.
}
\tag{10}
$$

This is a bounded positive observation of the new source (6). It establishes a nonzero direction of its Gram form. It does not identify \(\gamma_h\) with \(\beta_h\).

## Actual signed cap term

Keep the original outgoing source \(q_{+,h}\) and define

$$
\begin{aligned}
q_{{\rm rem},h}(E)
&=q_{{\rm ad},h}[g_h](E)-q_{+,h}(E),\\
r_h&=\mathfrak d_{\rm ch}[q_{{\rm rem},h}]
=\gamma_h-\beta_h.
\end{aligned}
\tag{11}
$$

Both terms in the first line have their actual energy graphs. This definition does not require identifying the two separately constructed local corrections as one homogeneous field on a larger corridor. If such a continued corridor is supplied, (11) is exactly the full complementary-source remainder of [the cap optical identity](stationary-original-cap-optical-identity.md), with its incoming reference correction. Any lateral, fast, interface, temporal-endpoint, and local-correction contributions remain in the source difference.

Equations (7) and (11) now give the exact, bounded version of the remaining optical criterion:

$$
\boxed{
\begin{aligned}
[g_h,\mathfrak A_h\beta_h]
&=\frac{i}{h}\langle\gamma_h,\beta_h\rangle\\
&=\frac{i}{h}
\left(\|\beta_h\|_2^2+\langle r_h,\beta_h\rangle\right),\\
\operatorname{Im}[g_h,\mathfrak A_h\beta_h]
&=\frac1h
\left(\|\beta_h\|_2^2+
\operatorname{Re}\langle r_h,\beta_h\rangle\right).
\end{aligned}
}
\tag{12}
$$

In particular, a signed lower bound on the expression in parentheses proves a nonzero ordered target observation even when \(A\beta_h\) has not been placed in \(L^2_E\). The accepted results also imply the additional, but different, estimate

$$
\boxed{\langle\alpha_h,r_h\rangle=O(h^5).}
\tag{13}
$$

The common \(M_h\) in (8) cancels before estimating this difference. The \(O(h^{67/16})\) error is therefore not counted twice as an unrelated error in (13).

Estimate (13) controls one scalar projection of the remainder. It places no bound on the signed pairing in (12). The following exact local differential example exhibits the full cancellation at the known cap scale.

## Reciprocal cap obstruction

For this example only, put

$$
a=h^{25/6},\qquad
\delta=h^3,\qquad
N=(1+\delta^2)^{1/2},\qquad
K=
\begin{pmatrix}
a&0\\
-a/\delta&a/\delta
\end{pmatrix}.
\tag{14}
$$

For small \(h\), \(\|K\|<1\). Set

$$
Q=(I_2-K^*K)^{1/2},\qquad
V=\binom KQ:\mathbb C^2\longrightarrow\mathbb C^4.
\tag{15}
$$

Then \(V^*V=I_2\). All matrices are real. The positive square root in (15) is the ordinary matrix square root; it is unrelated to a complementary incoming Cauchy projector.

Consider the actual free matrix Schrödinger operator

$$
H_{\rm f}=-\frac{h^2}{2}\partial_x^2\otimes I_4
\quad\text{on }L^2(\mathbb R;\mathbb C^4).
\tag{16}
$$

Select its reducing right-moving channel with internal fiber \(V\mathbb C^2\). The other internal channels and the left-moving channel remain in the full physical Hilbert space. The operator is real, its full scattering matrix is the identity, and the real isometry \(V\) can be completed to an orthogonal channel basis. Thus the example respects reciprocal, conservative propagation; no absorptive or non-self-adjoint dynamics is introduced.

On any fixed compact energy interval \(I\subset(0,\infty)\), let \(k=\sqrt{2E}\) and introduce the complete positive-current embedding

$$
\mathcal P_k z=
\binom{k^{-1/2}z}{k^{1/2}z},
\qquad
J=\frac12
\begin{pmatrix}0&I_4\\I_4&0\end{pmatrix},
\qquad
\mathcal P_k^*J\mathcal P_k=I_4.
\tag{17}
$$

At the incoming section \(x=0\), use the independent frame
\(S=\mathcal P_ke_1\), so \(G=1\) and \(\Gamma=S^*J\). The exact energy-normalized channel trace and coefficient row are

$$
T(E)=(2\pi h)^{-1/2}\mathcal P_kV,
\qquad
A(E)=\Gamma T(E)
=(2\pi h)^{-1/2}(a,0).
\tag{18}
$$

Keep one normalized energy envelope \(f_h(E)\) for every leg. It may have zeros and may be a smoothly cut off Hermite envelope; only its compact energy support, unit \(L^2\) norm and bounded scaled first derivative are used. Additional normalized spectator variables may be tensor factors. No division by \(f_h\) occurs.

The exact stationary local field, its coefficient and its complementary pair are

$$
\begin{aligned}
U_h(E,x)
&=k^{-1/2}e^{ikx/h}
\frac{e_1+\delta e_2}{N}\,f_h(E),\\
b_h(E)&=\frac{f_h(E)}N,\\
e_h(E)&=\frac{\delta}{N}\mathcal P_ke_2\,f_h(E),
\qquad \Gamma e_h=0.
\end{aligned}
\tag{19}
$$

The full physical source packet obtained by energy synthesis is normalized. Its complementary incoming pair is \(O(h^3)\) in the same one-derivative graph. This discrepancy is retained.

Let \(\chi_\downarrow\) be any real smooth outgoing cap with derivative of compact support and total decrease one. For the actual source
\(q_{+,h}(E)=[H_{\rm f},\chi_\downarrow]U_h(E)\), the exact cap calculation with both rows gives

$$
\beta_h(E)
=i\sqrt{\frac h{2\pi}}\,
V^*\frac{e_1+\delta e_2}{N}\,f_h(E).
\tag{20}
$$

Indeed, the \(\chi_\downarrow''\) term integrates to zero, while the first derivative term contributes its total decrease. This is the energy-normalized decreasing-cap convention used in the existing optical identity, with no current factor removed.

The elementary identities that determine the example are

$$
V^*e_1=(a,0)^t,\qquad
V^*e_2=(-a/\delta,a/\delta)^t,\qquad
V^*(e_1+\delta e_2)=(0,a)^t.
\tag{21}
$$

Consequently, with \(d_h=i\sqrt{h/(2\pi)}\),

$$
\begin{aligned}
\gamma_h(E)&=\frac{d_h}{N}(a,0)^t f_h(E)
=ihA(E)^*b_h(E),\\
\beta_h(E)&=\frac{d_h}{N}(0,a)^t f_h(E),\\
r_h(E)&=\frac{d_h}{N}(a,-a)^t f_h(E)
=-ih\,T(E)^*Je_h(E).
\end{aligned}
\tag{22}
$$

Thus this example has the exact incoming-complement remainder, with no independent lateral source needed to arrange the cancellation.

Choose the normalized detector coefficient

$$
\alpha_h(E)=\frac1{\sqrt2}(1,1)^t f_h(E).
\tag{23}
$$

It satisfies all of the following simultaneously:

$$
\boxed{
\begin{aligned}
\sqrt{2\pi h}\int\langle A\alpha_h,b_h\rangle\,dE
&=\frac{a}{\sqrt2N},\\
\langle\alpha_h,\gamma_h\rangle
&=\langle\alpha_h,\beta_h\rangle
=\frac{ia}{N}\sqrt{\frac h{4\pi}},\\
\langle\alpha_h,r_h\rangle&=0,\\
\|\beta_h\|_2&=\frac{h^{14/3}}{\sqrt{2\pi}N},\\
A(E)\beta_h(E)&=0\quad\text{for every }E\in I.
\end{aligned}
}
\tag{24}
$$

The improved paired complement estimate does not exclude this example. On the first two physical internal components,

$$
K\frac{(1,1)^t}{\sqrt2}
=\frac1{\sqrt2}(a,0)^t.
\tag{25}
$$

The detector's \(Q(1,1)^t/\sqrt2\) component lies in the other two internal components and is exactly orthogonal to the complete source in (19). Its source-facing component has norm \(O(a)\), which is smaller than \(O(h^{3/2})\). Its pairing with \(e_h\) is exactly zero. Thus the estimate actually used for the original detector is obeyed, with exact internal orthogonality replacing its geometric separation.

That estimate is not uniform over channel directions. For the normalized cap direction, the corresponding source-facing component is

$$
K(0,1)^t=(0,a/\delta)^t,
\qquad a/\delta=h^{7/6}.
\tag{26}
$$

It is larger than the detector-specific \(O(h^{3/2})\) bound. Its pairing with the order-three source complement has size
\(\delta(a/\delta)=a\), exactly the signal scale. Replacing the established detector by the normalized cap would therefore require a new trace estimate.

The cancellation in the optical criterion is exact and of the same leading size:

$$
\boxed{
\|r_h\|_2=\sqrt2\,\|\beta_h\|_2,
\qquad
\operatorname{Re}\langle r_h,\beta_h\rangle
=-\|\beta_h\|_2^2.
}
\tag{27}
$$

This is an obstruction to an inference from the accepted estimates and reciprocity, not a model of the BFSS interaction and not a BFSS eigenstate. It leaves open the possibility that additional information about the actual cap trace proves a different estimate. It shows precisely which additional information is necessary: the estimate must control the cap direction or the signed pairing in (12), rather than only its projection against \(\alpha_h\).

The scalar source coordinate in the displayed example is not essential. Add orthogonal spectator source and channel directions to obtain any finite source rank. Then make any smooth invertible right change of source coordinates \(C(E)\). If the initial frame is \(S_0\), the actual transformed matrices are

$$
S=S_0C,\qquad
G=C^*G_0C,\qquad
\Gamma=C^{-1}\Gamma_0,\qquad
b=C^{-1}b_0,\qquad A=C^{-1}A_0.
$$

Both \(A\beta=0\) and \(A^*Gb=A_0^*G_0b_0\) persist. Thus retaining a full non-diagonal energy-dependent Gram does not remove the demonstrated cancellation.

## Positive cap and squared tolerance

A separate finite-dimensional example records why ordinary positivity of a finite-time cap is insufficient after an exact channel projection. It also identifies the error scale required by that route.

Let \(P\) project \(\mathbb C^3\), with basis \(e_0,e_1,e_2\), onto \(\operatorname{span}\{e_1,e_2\}\). For \(0<\epsilon<1/\sqrt5\), set

$$
\begin{aligned}
s_0&=\sqrt{1-\epsilon^2},&
s&=s_0e_0+\epsilon e_1,&
\alpha&=(e_1+e_2)/\sqrt2,\\
q&=\frac{\sqrt{1-\epsilon^2}-\sqrt{1-5\epsilon^2}}2,&
y&=q e_0+\epsilon e_2.
\end{aligned}
\tag{28}
$$

Then \(q(s_0-q)=\epsilon^2\). The vector \(s-y\) is orthogonal to both \(y\) and \(\alpha\). Let \(C\) be the orthogonal projection onto their span. It follows that

$$
C\ge0,\qquad C^2=C,\qquad
Cs=y,\qquad C\alpha=\alpha,\qquad
Ps=\epsilon e_1,\qquad PCs=\epsilon e_2.
\tag{29}
$$

The detector lies exactly on the cap plateau. Both detector pairings are the same nonzero number \(\epsilon/\sqrt2\). Nevertheless,

$$
\begin{aligned}
\langle Ps,PCs\rangle&=0,\\
\langle s,Cs\rangle&=\|Cs\|^2=s_0q>0,\\
\|(I-P)Cs\|&=q=\epsilon^2+O(\epsilon^4),\\
\langle s,(I-P)Cs\rangle&=s_0q.
\end{aligned}
\tag{30}
$$

The small component outside the channel cancels the whole positive cap form when that form is compressed into the channel.

For a general normalized \(s\), orthogonal cap \(C\), and orthogonal channel projection \(P\), the exact comparison is

$$
\operatorname{Re}\langle Ps,PCs\rangle
=\|Cs\|^2-\operatorname{Re}\langle s,(I-P)Cs\rangle
\ge \|Cs\|^2-\|(I-P)Cs\|.
\tag{31}
$$

Hence this route needs an error smaller than the **squared** captured amplitude. At the present amplitude \(\epsilon=h^{25/6}\), the required scale is \(o(h^{25/3})\). The example has a channel error of exactly that squared size, already \(o(h^5)\), and still cancels completely. A fifth-order absolute channel approximation, even if proved for the cap output rather than only for the normalized detector, would not suffice by itself.

If the incoming adjoint source uses \(s_{\rm ad}=s+d\), (31) has the further possible error
\(\|d\|\,\|PCs\|\). A source-specific paired estimate can improve that term, but it must be established for the entire cap output used in the quadratic expression. The estimate for one normalized detector does not automatically do so.

## Matching compression

The exact finite core criterion remains

$$
M_E=A_{{\rm core},E}-iT_E^*T_E,\qquad
\ker M_E=\ker A_{{\rm core},E}\cap\ker T_E.
\tag{32}
$$

This uses the full physical radiation map and the exact Schur lift, including interior pole coordinates, from [finite core radiation matrix](finite-core-radiation-matrix.md). To avoid confusion, \(A_{{\rm core},E}\) in (32) is Hermitian; it is not the incoming row \(A(E)\) in (1).

At a fixed regular energy, let \(Z_E\) be an isometric coordinate inclusion with range
\(\ker A_{{\rm core},E}\). The actual positive matrix that would decide the question at that energy is

$$
\mathcal R_E=Z_E^*T_E^*T_EZ_E.
\tag{33}
$$

For an arbitrary known observation \(F_E\) on the full outgoing channel fiber, the weaker positive matrix

$$
\mathcal R_{F,E}
=Z_E^*T_E^*F_E^*F_ET_EZ_E
\tag{34}
$$

would suffice if it were positive definite: then \(T_EZ_E\) is injective. A nonzero matrix, a positive trace, or one positive eigenvalue of (34) is insufficient.

Neither (10) nor (24) evaluates an entry of (34). Their source coefficient \(b_h\) and detector \(\alpha_h\) have not been shown to arise from the exact lift of \(Z_E\). The adjoint Green source gives a controllable source direction; it does not provide the missing map from every Hermitian matching coordinate into that direction.

The distinction survives passivity and an exact reconstruction norm derivative. Given any radiating self-adjoint model with matching matrix \(M_0(z)\), append a decoupled one-dimensional physical state of energy \(\lambda>0\). Its exact augmented matrix and radiation row are

$$
\widetilde M(z)=
\begin{pmatrix}M_0(z)&0\\0&\lambda-z\end{pmatrix},
\qquad
\widetilde T(E)=(T_0(E),0).
\tag{35}
$$

All prepared channel observations on the first summand, including any finite collection of adjoint-source Gram matrices, are unchanged. At \(E=\lambda\), the last coordinate belongs to the genuine joint kernel and its derivative is exactly \(-1\), the negative squared norm of the appended physical state. Thus this observation data cannot exclude an unobserved matching direction. This is a logical obstruction to the proposed implication, not permission to append a state to the actual BFSS Hamiltonian.

Finally, all actual quantitative bounds (8)--(13) are energy-averaged graph observations. They do not impose a bound at a prescribed energy. The reciprocal example is stronger in a different sense: its product is zero at every energy while its averaged detector observation has the required size. A smooth common energy envelope can also vanish at a selected energy without changing any of these integrated conclusions.

## Resulting target

There are two concrete remaining routes.

* For the unchanged stationary cap, prove
  \(\operatorname{Re}\langle r_h,\beta_h\rangle>-\|\beta_h\|_2^2\), quantitatively if a lower bound is desired, with \(r_h\) defined by the actual source difference (11). Equivalently obtain a cap-specific incoming complement estimate strong enough for (12). The original detector estimate alone is insufficient by (24)--(27).
* For exclusion on the entire matching kernel, construct and bound an actual matrix such as (34), with the exact core lift on the right and enough channel observations to make it positive definite at the relevant energy. The new adjoint source is usable as one test, but no coverage of that lift has been established.

For example, the minimum additional signed estimate in the first route can be written, for some \(\eta_h>0\), as

$$
\operatorname{Re}\langle r_h,\beta_h\rangle
\ge-(1-\eta_h)\|\beta_h\|_2^2
\quad\Longrightarrow\quad
\|\mathfrak A_h\beta_h\|_{\mathcal X_h'}
\ge c\,\eta_h h^{25/3}.
\tag{36}
$$

The estimate uses the actual remainder (11) and does not require a global \(L^2_E\) incoming trace. The reciprocal example has \(\eta_h=0\) exactly. No such strictly positive \(\eta_h\) has been proved for BFSS here.

No accepted calculation was rerun. The new work is the bounded graph-dual optical identity for the actual two source families, the reciprocal differential cap counterexample at the exact powers of \(h\), and the squared-amplitude obstruction to the separate positive-cap proposal.
