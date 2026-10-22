# SU(4) holomorphic full-charge transfer

Date: 2026-10-23. Batch: 080. Status: the actual complete-child coarse/fine charge lift can be chosen holomorphically in one fixed complex spectral disk. A single minimal fast charge and its fixed closed-range inverse suffice; no spectral-parameter-dependent cokernel or self-adjoint Dirichlet charge is used. The construction retains the full unpenalized child and gives a five-half-power residual, its reflected slot and its two physical square-root branches. Original incidence currents remain explicit. The unit [entry](../ENTRY.md) was reread in full. These deductions await independent review.

## Complete local pair

On an actual padded comparable \(31\to211\) collar use

$$
S_o^2=H_3+T_y,\qquad
S_f^2=H_2+T_x+T_y,
\qquad T^*T=1,\qquad P=TT^*,\quad Q=1-P.
\tag{1}
$$

The maps, physical Gauss constraint, exact density and fast profile are those of [local coarse charge lift](su4-local-coarse-charge-lift.md). The scale is \(r_x\asymp L\), with the original terminal relative cone and \(|y|\le CL\). Inputs are supported in the smaller collar; outputs use its fixed padding. No positive point projection is made in (1). The whole ground, continuum and other child modes remain.

The same argument applies to the actual \(22\to211\) active-child comparison. Its unchanged child is a complete spectator, as in [fixed-rank hybrid source](fixed-rank-hybrid-current-source.md), equations (9)–(16). There the estimates below carry the complete spectator graph. They do not assign a position support to a nonlocal spectator response.

Keep the actual charge blocks

$$
T^*S_oT=S_f+\Delta,\qquad
B=QS_oT,\qquad U=T^*S_oQ,\qquad
C=QS_oQ.
\tag{2}
$$

The minimal operator \(C\) is closed and symmetric on the complementary minimal form domain \(\mathcal V_Q^0\). The accepted bounds are

$$
\begin{aligned}
\|\Delta f\|&\le CL^{-5/2}\|f\|_{\mathcal V_f},&
\|Bf\|&\le CL^{-1}\|f\|_{\mathcal V_f},\\
\|Uw\|&\le C\bigl(L^{-3/2}\|w\|_{\mathcal V_o}+L^{-1}\|w\|\bigr),&
\|Cw\|&\ge c\|w\|_{\mathcal V_o},\qquad
\|Cw\|\ge cL^{1/2}\|w\|.
\end{aligned}
\tag{3}
$$

They retain the full charge graph. In particular (3) does not assert that \(C\) is onto or self-adjoint.

## One fixed inverse

Let \(\Pi\) be the orthogonal projection onto \(\ker C^*\), and let \(G\) be the inverse of \(C\) on its closed range, extended by zero on \(\ker C^*\). Then

$$
CG=1-\Pi,\qquad GCw=w\quad(w\in D(C)),
\qquad
\|G\|_{\mathcal H\to\mathcal V_o}\le C,
\qquad \|G\|_{\mathcal H\to\mathcal H}\le CL^{-1/2}.
\tag{4}
$$

Both \(G\) and \(\Pi\) are fixed at charge parameter zero. Fix \(Q_*<\infty\). After one exterior enlargement, \(\|qG\|\le1/2\) for \(|q|\le Q_*\). Define

$$
N(q)=(1-qG)^{-1},\qquad
G(q)=GN(q).
\tag{5}
$$

These are holomorphic operator families on a neighborhood of that closed disk. The exact identity is

$$
\boxed{
(C-q)G(q)=1-\Pi N(q).
}
\tag{6}
$$

The right side is not set equal to one. In particular \(\Pi N(q)h\) need not be small in the whole local Hilbert space, even for a compactly supported original source \(h\). Its interior placement will be used instead.

Differentiating the bounded Neumann family in its actual graph slot gives, for every fixed integer \(k\ge0\),

$$
\begin{aligned}
\|\partial_q^kG(q)\|_{\mathcal H\to\mathcal H}
&\le C_kL^{-(k+1)/2},\\
\|\partial_q^kG(q)\|_{\mathcal H\to\mathcal V_o}
&\le C_kL^{-k/2}.
\end{aligned}
\tag{7}
$$

There is no differentiation of a moving projection or a minimal domain in (7).

## Interior cokernel and analytic trimming

The fixed interior graph lemma for \(C\) supplies a stronger operator placement than a bound only on \(\Pi Bf\). If \(\xi\) is a fixed smooth multiplier supported a positive distance inside every artificial boundary, with \([\xi,P]=0\), then

$$
\boxed{
\|\xi\Pi\|_{\mathcal H\to\mathcal H}
\le C_{\xi,m}L^{-m}
\quad\text{for every prescribed finite }m.
}
\tag{8}
$$

Indeed, for \(u\in\ker C^*\), the same local domain identity is \(C(\xi u)=Q[S_o,\xi]u\). Nested interior collars and (3) give one factor \(L^{-1/2}\) at every step; their fixed fast derivatives are allowed to be bounded. Taking an arbitrary fixed finite number of steps proves (8). The complete spectator version follows by the already established removal of its temporary spectral truncations. This uses the existing domain lemma, with its output multiplier kept, rather than a false global bound for \(\Pi\).

For \(h=Bf\), put
\[
g_0(q)=-G(q)h,
\qquad
(C-q)g_0=-h+\Pi N(q)h.
\]
Choose fixed slow and fast output multipliers \(\alpha,\beta\), independent of \(q\). The slow factor is one on the input support, compact in the padded slow collar, and has derivative \(O(L^{-1})\). The fast factor is one on the entire fast support of \(T\) and \(Bf\), and is compact before the fast boundary. Both commute with \(P\). Define

$$
\boxed{
Z_L(q)f=\alpha\beta g_0(q)
=-\alpha\beta G(1-qG)^{-1}Bf.
}
\tag{9}
$$

The fast trimming current is small uniformly on the complex disk. To prove this, take nested compact fast annuli around \(\operatorname{supp}d\beta\), all separated from the support of \(T,Bf\) and from the outer boundary. Include sufficiently large compact slow padding. For each such multiplier \(\zeta\),
\[
(C-q)(\zeta g_0)
=\zeta\Pi N(q)h+Q[S_o,\zeta]g_0.
\]
The first term has arbitrary prescribed inverse powers by (8) and \(\|N(q)\|\le2\). The uniform gap for \(C-q\), obtained from (3) by \(|q|\le Q_*\), gives another factor \(L^{-1/2}\) for the second term on each nested annulus. Iteration makes \(g_0\) on the chosen fast trimming collar smaller than every prescribed inverse power of \(L\) times \(\|h\|\). Thus
\[
\|\alpha[C,\beta]g_0\|\le C_mL^{-m}\|h\|.
\]
Only compact interior annuli are used here. No smallness of the maximal-boundary part of \(\Pi N(q)h\) is assumed.

The other terms are direct. Equation (8) bounds \(\alpha\beta\Pi N(q)h\), while the slow current costs
\[
\|[C,\alpha]\beta g_0\|
\le CL^{-1}\|g_0\|
\le CL^{-3/2}\|h\|.
\]
Consequently the exact complementary residual obeys

$$
\boxed{
\|h+(C-q)Z_L(q)f\|
\le CL^{-3/2}\|h\|
\le CL^{-5/2}\|f\|_{\mathcal V_f}.
}
\tag{10}
$$

All output multipliers are fixed before taking a boundary limit. Holomorphy of (9) is therefore preserved by the trimming.

## Full charge identity

The same inverse and product-rule estimates give

$$
\boxed{
T^*Z_L(q)=0,\qquad
\|Z_L(q)f\|_{\mathcal V_o}\le CL^{-1}\|f\|_{\mathcal V_f},
\qquad
\|Z_L(q)f\|\le CL^{-3/2}\|f\|_{\mathcal V_f}.
}
\tag{11}
$$

The exact retained/fast split is
\[
(S_o-q)(T+Z_L(q))-T(S_f-q)
=T(\Delta+UZ_L(q))+B+(C-q)Z_L(q).
\]
Using (3), (10) and (11) proves the new holomorphic transfer statement

$$
\boxed{
\mathcal E_L(q):=(S_o-q)(T+Z_L(q))-T(S_f-q),
\qquad
\|\mathcal E_L(q)\|_{\mathcal V_f\to\mathcal H_o}
\le CL^{-5/2},\qquad |q|\le Q_*.
}
\tag{12}
$$

Its source and output supports are the original padded ones. It contains every child mode. A selected positive point splitting can be applied afterwards in its literal slots; it is not used to define the fast inverse.

The families in (11)–(12) have holomorphic extensions to a slightly larger disk, with the same bounds after enlarging the lower scale once. Cauchy's formula therefore supplies uniform bounds of the same displayed orders for every required fixed spectral derivative on a smaller disk. This avoids inferring derivative bounds from a real-parameter estimate.

## Inner-scale assembly and incidence

On the extension region \(L\gtrsim\langle y\rangle\), use the same squared inner-scale partition as the existing hybrid construction, with \(\sum_j\beta_j^2=1\). Put

$$
\mathcal L(q)=\sum_j\beta_j(T+Z_{L_j}(q))\beta_j.
\tag{13}
$$

The two principal scalar cutoff sums cancel by \(\sum_j\beta_jd\beta_j=0\). The remaining correction currents have size \(L_j^{-1}\|Z_{L_j}(q)\beta_jf\|\), hence retain the power \(L_j^{-5/2}\). The output is supported in \(\langle y\rangle\le C'L_j\). Finite overlap gives a holomorphic assembled map and

$$
\boxed{
(S_o-q)\mathcal L(q)=T(S_f-q)+\mathcal E(q),\qquad
T^*\mathcal L(q)=1,
\qquad
\|\langle y\rangle^{5/2}\mathcal E(q)f\|
\le C\|f\|_{\mathcal V_f}.
}
\tag{14}
$$

The equality and the last bound have the original extension-domain meaning. Weighted versions multiply each input annular graph by its actual scale weight; they do not insert a weight into the unbounded spectator variables of an output. On a comparable physical collar all the admitted center weights are equivalent to the total radius.

For a further original fine cutoff \(c_f\), the exact ordered identity remains

$$
\boxed{
(S_o-q)\mathcal L(q)c_f
=Tc_f(S_f-q)+T[S_f,c_f]+\mathcal E(q)c_f.
}
\tag{15}
$$

The first-order incidence term in (15) is principal. It is not included in the five-half-power error. A physical coarse cutoff has its own original slot and current; neither it nor a point projection is commuted through \(\mathcal L(q)\). The full connection and source metric of the global construction must retain these terms collectively.

## Selected spectral meaning

Fix a compact positive Hamiltonian energy interval. On a complex neighborhood choose the branch \(q(z)=\sqrt z\) positive on that interval. Both \(\mathcal L(q(z))\) and \(\mathcal L(-q(z))\) are holomorphic, and their two one-sided limits are the limits of these same maps. The exact scalar-charge identity for either complete product is

$$
\boxed{
(K-z)^{-1}
=\frac1{2q(z)}
\bigl((S-q(z))^{-1}-(S+q(z))^{-1}\bigr),
\qquad K=S^2.
}
\tag{16}
$$

For \(\operatorname{Im}z>0\), the two charge parameters have opposite imaginary signs. Retaining that pair gives the physical outgoing Hamiltonian boundary; assigning the same charge sign to both would change it. The reflected transfer is always \(\mathcal L^\sharp(q)=\mathcal L(\bar q)^*\), with its original endpoint order and metric. The lift is not asserted to be unitary.

At the regular unpenalized fine product of [unpenalized fine product](su4-unpenalized-fine-product.md), the established full-form Hamiltonian LAP implies the corresponding charge inverse \(\mathcal H_\sigma\to\mathcal V_{-\sigma}\), \(\sigma>1/2\). Indeed \((S-q)^{-1}=(S+q)(K-q^2)^{-1}\); the form LAP supplies its weighted Hilbert bound, and \(S(S-q)^{-1}=1+q(S-q)^{-1}\), with the bounded scalar-weight commutator, supplies its weighted charge graph. The same deduction applies to a critically weighted product in its own established positive-data range.

For the network choose \(1/2<\sigma<1\). On a comparable collar, (12) maps a regular \(\mathcal V_{-\sigma}\) coefficient into Hilbert weight \(5/2-\sigma\), and a critical \(\mathcal V_{-1}\) coefficient into weight \(3/2\). These are actual positive source placements. With any strict smaller target weight and the original local graph input, exterior decay and local Rellich give compactness in the corresponding form dual. The noncompact term in (15) is still outside this conclusion.

The construction therefore removes a specific selected-range ambiguity: the full-child correction is one holomorphic family on the nonreal parameters and their boundaries, rather than a fresh least-squares choice on each real fiber. It supplies an actual complete-child comparison for the global incidence problem. It does not equate independently chosen coarse and fine resolvents across a vanishing physical cutoff, nor prove that the full global principal containing (15) already has a Fredholm boundary inverse.
