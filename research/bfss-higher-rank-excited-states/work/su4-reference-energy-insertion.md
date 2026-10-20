# SU(4) reference energy insertion

Date: 2026-10-20. Batch: 058. Status: the shifted energy insertion is compact into the complete model form graph, with a positive power tail. The bounded child-correction current has the corresponding compact compression, without a commutation assumption between a modified child Hamiltonian and its old charge. These deductions await independent review. The unit [entry](../ENTRY.md) was read in full.

The actual operators and defect estimates are those in [inherited penalty comparison](su4-inherited-penalty-comparison.md). This note supplies the graph and compactness details used in [reference current realization](su4-reference-current-realization.md), including its unbounded current forms.

## Shifted form resolvent

Suppress a fixed channel label and write

$$
h=H_4+V_4=Q^2+V_4,\qquad
K^{\rm r}=K+V_a=S^2+V_a,\qquad
R(z)=(h-z)^{-1},\quad R_a(z)=(K^{\rm r}-z)^{-1}.
\tag{1}
$$

Both penalties are the actual bounded positive operators. In particular

$$
\mathcal V=D(Q)=D((h+1)^{1/2}),\qquad
\mathcal V_a=D(S)=D((K^{\rm r}+1)^{1/2})
\tag{2}
$$

with equivalent graph norms. No commutation of \(S\) with \(V_a\) is assumed.

Put \(W=(K^{\rm r}+1)^{1/2}\). The form inequality \(S^2\le K^{\rm r}\) gives bounded extensions of \(SW^{-1}\) and \(W^{-1}S\). Consequently

$$
\begin{aligned}
WR_a(z)S
&=(K^{\rm r}+1)R_a(z)\,(W^{-1}S),\\
SR_a(z)S
&=(SW^{-1})\,(K^{\rm r}+1)R_a(z)\,(W^{-1}S).
\end{aligned}
\tag{3}
$$

These are bounded operators with polynomial losses in \(|\operatorname{Im}z|^{-1}\) on bounded real spectral sets. Thus

$$
\boxed{
R_a(z),\ R_a(z)S:\mathscr H_a\longrightarrow\mathcal V_a
}
\tag{4}
$$

are bounded. The final \(S\) in (3)–(4) is interpreted by its form extension. No estimate for \(S^2R_a(z)S\), and no replacement of \(R_aS\) by \(SR_a\), is used.

Let \(L\) be the original physical cut extraction and define

$$
\mathcal F=SL-LQ,\qquad
\mathcal G=V_aL-LV_4.
\tag{5}
$$

The actual input is

$$
r\mathcal F:\mathcal V\to\mathscr H_a\ \text{bounded},\qquad
\|\mathbf1_{r>R}\mathcal G\|_{\mathcal V\to\mathscr H_a}
\le CR^{-3/2},
\qquad r=\langle y\rangle.
\tag{6}
$$

The second estimate and dyadic summation imply that \(r\mathcal G:\mathcal V\to\mathscr H_a\) is bounded as well. The inner block has fixed bounded constants.

The exact form identity is

$$
(K^{\rm r}-z)L-L(h-z)=S\mathcal F+\mathcal FQ+\mathcal G.
\tag{7}
$$

On the physical side \(R(z)\) maps into \(D(Q^2)\), since \(V_4\) is bounded. Also

$$
Q^2R(z)=hR(z)-V_4R(z)
\tag{8}
$$

is bounded. Hence \(QR(z):\mathcal H\to\mathcal V\) is bounded; the term \(\mathcal FQR(z)\) is estimated in its own input form graph.

Multiplying (7) by the two resolvents gives

$$
\boxed{
LR(z)-R_a(z)L
=R_a(z)S\mathcal FR(z)
+R_a(z)\mathcal FQR(z)
+R_a(z)\mathcal GR(z).
}
\tag{9}
$$

Each summand maps the physical Hilbert space into \(\mathcal V_a\) by (4), (6), and (8). This is already stronger than a Hilbert-space resolvent identity.

## Outer weight

The model penalty acts only on internal coordinates, so \([V_a,r]=0\). Let \(C=[S,r]\), which is a bounded Clifford multiplier. On the form core,

$$
[r,R_a]=R_a(SC+CS)R_a,
\tag{10}
$$

and therefore

$$
[r,R_aS]
=R_aSC R_aS+R_aC S R_aS+R_a[r,S].
\tag{11}
$$

Every term on the right of (11) maps \(\mathscr H_a\) into \(\mathcal V_a\), by the sandwich bound in (3). The same is true of (10). Bounded smooth truncations of \(r\), with uniformly bounded first derivatives, justify these identities before the weight is removed.

Move \(r\) through the two leftmost resolvent factors in (9), and use (6) on the remaining source. It follows that

$$
\boxed{
r\bigl(LR(z)-R_a(z)L\bigr):
\mathcal H\longrightarrow\mathcal V_a
\quad\text{is bounded}.
}
\tag{12}
$$

The bound has only polynomial nonreal-parameter losses. The graph norm here is the norm of the multiplied field \(ru\), so it also controls the ordinary localized exterior form graph.

For real smooth compact \(f,F\), almost analytic functional calculus yields

$$
J_{f,F}
=f(K^{\rm r})LF(h)-Lf(h)F(h),
\qquad
\boxed{\|rJ_{f,F}\|_{\mathcal H\to\mathcal V_a}\le C_{f,F}.}
\tag{13}
$$

In particular a smooth exterior cutoff at \(r\asymp R\) gives an \(O(R^{-1})\) tail in the model form norm. The scalar cutoff commutator with \(S\) has the same or a smaller order.

## Internal truncation and compactness

An outer-radius truncation alone is not compact when the entire child is retained. Let \(\beta\) be the complete internal position radius. The original extraction has support in \(\beta\le Cr\). No such support is assigned to \(f(K^{\rm r})L\).

The actual child penalty satisfies

$$
[V_a,\beta]\in\mathcal B.
\tag{14}
$$

For \(31\), this is the lower-rank positive-penalty spatial calculus, including its finite smooth probe. For \(22\) and \(211\), it follows from the finite Schwartz point columns. Since \([S,\beta]\) is bounded, the form-resolvent identity

$$
[\beta,R_a]
=R_a\bigl(S[S,\beta]+[S,\beta]S+[V_a,\beta]\bigr)R_a
\tag{15}
$$

and (3)–(4) give

$$
[\beta,f(K^{\rm r})]:\mathscr H_a\longrightarrow\mathcal V_a
\quad\text{bounded}.
\tag{16}
$$

There is also rapid outer separated-support decay for this smooth model factor. Indeed \(K^{\rm r}=b_a+T_y\), with \(b_a\ge0\) self-adjoint on the complete internal space. In the spectral resolution of \(b_a\), the outer multiplier is
\(f(\lambda+|p_y|^2/2)\). Its momentum symbols have uniform compact support and every fixed derivative bound for \(\lambda\ge0\). Their outer kernels are uniformly rapidly decreasing. The same assertion holds into \(\mathcal V_a\): the admitted internal energy bounds the old internal form by \(b_a\), and one outer derivative differentiates the same smooth kernel. This argument does not require \(b_a\) to commute with an old individual child charge.

Let \(\xi_R\) cut the output to \(r\le2R\), and let \(\widetilde\xi_R\) be one on \(r\le4R\), with fixed padding. The separated part of
\(\xi_R f(K^{\rm r})(1-\widetilde\xi_R)LF(h)\)
is \(O(R^{-N})\) into \(\mathcal V_a\), for every fixed \(N\). On the remaining input the original cone gives

$$
\|\beta\,\widetilde\xi_RLF(h)\|\le CR.
\tag{17}
$$

Using (16), \(f(K^{\rm r}):\mathscr H_a\to\mathcal V_a\), and (17), one obtains

$$
\|\beta f(K^{\rm r})\widetilde\xi_RLF(h)\|_{\mathcal V_a}
\le CR.
\tag{18}
$$

An internal output cutoff at \(\beta\le L\) therefore leaves a graph tail bounded by \(CR/L\). The other term in (13), after the outer cutoff, already has \(\beta\le CR\). Choosing \(L=R^2\) and combining with (13) proves a compact-radius approximation with

$$
\boxed{
\|J_{f,F}-J_{f,F;R}\|_{\mathcal H\to\mathcal V_a}
\le CR^{-1}.
}
\tag{19}
$$

Fixed-radius compactness is local. The first term in (13) maps boundedly into \(D(K^{\rm r})=D(K)\), hence into local \(H^2\) in all slow variables. The second term has the corresponding local \(H^2\) bound from the physical factor \(f(h)F(h)\in\mathcal B(\mathcal H,D(H_4))\), the smooth compact fast kernel, and the original extraction cutoff. On a fixed full model ball, the form norm is controlled by the local \(H^1\) norm. Rellich compactness proves that \(J_{f,F;R}\) is compact into \(\mathcal V_a\). Its coefficient and local elliptic constants have polynomial bounds in the chosen radii.

Thus (13) is compact into the complete model form space, with the quantitative approximation (19). The entire child continuum remains present.

If \(B_a:\mathcal V_a\to\mathcal V_a^*\) is a bounded current form, \(X=L\eta(h)\), and \(f=1\) near \(\operatorname{supp}\eta\), put \(Z=(1-f(K^{\rm r}))X\). Then

$$
X^*B_aX-(fX)^*B_a(fX)
=Z^*B_aX+X^*B_aZ-Z^*B_aZ.
\tag{20}
$$

Every term is compact with a power approximation by (19). This is the graph-level justification for energy insertion in an unbounded product current.

## Child correction domain

Let \(d\) be a bounded self-adjoint even internal correction with two-sided compact spectral support for the modified child \(b_a\). In the \(31\) row this means, for some fixed \(M_d\),

$$
d=\mathbf1_{[0,M_d]}(h_3)d\,\mathbf1_{[0,M_d]}(h_3).
\tag{21}
$$

A smooth compact child support gives the same conclusion with a slightly enlarged interval. Since \(H_3\le h_3\),

$$
Q_3d\in\mathcal B,\qquad dQ_3\in\mathcal B,
\tag{22}
$$

with the second assertion understood by adjunction. This requires no identity \([Q_3,h_3]=0\).

The full product charge also contains the spectator momentum. Hence \(Sd\) need not be bounded on the product Hilbert space. The correct statement is

$$
\boxed{
d:\mathcal V_a\to\mathcal V_a,\qquad
Sd:\mathcal V_a\to\mathscr H_a\quad\text{bounded}.
}
\tag{23}
$$

For \(31\), the complete form identity and commutation of the internal \(d\) with \(T_y\) give

$$
\|Sdu\|^2
=\|Q_3du\|^2+\|T_y^{1/2}du\|^2
\le \|d\|^2\bigl(M_d\|u\|^2+\|Su\|^2\bigr).
\tag{24}
$$

The corresponding bound holds for a finite sum of corrections in \(22\) and \(211\). In addition

$$
i[K^{\rm r},d]=i[b_a,d]\in\mathcal B,
\tag{25}
$$

because the child energy support controls both \(b_ad\) and \(db_a\). The spectator commutes with the even child correction.

## Correction current and compact error

On \(D(h)=D(Q^2)\), interpret \(E=S\mathcal F+\mathcal FQ+\mathcal G\) as the form defect in (7). Directly from \(K^{\rm r}L-Lh=E\),

$$
\boxed{
i[h,L^*dL]-L^*i[K^{\rm r},d]L
=i(L^*dE-E^*dL)
}
\tag{26}
$$

as forms. With the inner product anti-linear in its first slot, the right side pairs \(u,v\) as

$$
\begin{aligned}
i\bigl\{&
\langle SdLu,\mathcal Fv\rangle
-\langle\mathcal Fu,SdLv\rangle\\
&+\langle dLu,\mathcal FQv\rangle
-\langle\mathcal FQu,dLv\rangle\\
&+\langle dLu,\mathcal Gv\rangle
-\langle\mathcal Gu,dLv\rangle
\bigr\}.
\end{aligned}
\tag{27}
$$

Take \(u=c(h)\xi\) and \(v=c(h)\zeta\), where \(c\) is real, smooth and compactly supported. Then \(SdLc(h)\) is bounded by (23), and \(\mathcal FQc(h)\) is bounded by (8) and its own input form graph.

Insert an exterior cutoff \(\theta_R\) in both Hilbert slots of every pairing in (27). Equations (6) and (23) bound the resulting exterior operator by

$$
\begin{aligned}
\|\mathcal R_R^{\rm out}\|
\le{}&
2\|SdLc(h)\|\,\|\theta_R\mathcal Fc(h)\|\\
&+2\|dLc(h)\|
\bigl(\|\theta_R\mathcal FQc(h)\|
+\|\theta_R\mathcal Gc(h)\|\bigr)
\le CR^{-1}.
\end{aligned}
\tag{28}
$$

Use a complementary squared cutoff \(\kappa_R^2+\theta_R^2=1\) for the exact interior/exterior split. For fixed \(R\), the original cone and fast cutoffs make
\(\kappa_RLc(h)\) compact from \(\mathcal H\) to \(\mathcal V_a\), by local \(H^2\to H^1\) Rellich. Since \(d\) commutes with the outer cutoff,

$$
\begin{aligned}
\kappa_RdLc(h)&=d\kappa_RLc(h),\\
\kappa_RSdLc(h)
&=Sd\kappa_RLc(h)
-[S,\kappa_R]d\kappa'_RLc(h),
\end{aligned}
\tag{29}
$$

where \(\kappa'_R=1\) on the derivative support. Both maps in (29) are compact into \(\mathscr H_a\). Every interior pairing in (27) consequently has a compact \(d\)-side factor opposite a bounded factor.

This proves compactness of the localized error in (26), with the power tail (28). It does not require compactness of \(\mathcal FQc(h)\), a spatial tail for \(d\) itself, or cone support for the nonlocal output \(dLc(h)\). Polynomial local bounds of the actual correction approximants give the corresponding polynomial bounds for these compact pieces when needed for current regularity.

The penalty part can also be checked separately. From \(\mathcal G=V_aL-LV_4\),

$$
[V_4,L^*dL]
=L^*[V_a,d]L-\mathcal G^*dL+L^*d\mathcal G.
\tag{30}
$$

This is the exact sign and slot placement used in the main realization. Equation (26) retains it together with both charge-square errors.

Finally apply the energy insertion (20), or its simpler Hilbert-space version for the bounded current (25), after this correction comparison. There is no need to insert an outer spectral multiplier into \(d\) before proving (28)–(29).

The actual shifted insertion and bounded-correction compression therefore have the strength required in the current assembly. Neither calculation uses old-Hamiltonian energy factors in place of modified ones, nor assumes that positive total energy makes an internal child nonthreshold.
