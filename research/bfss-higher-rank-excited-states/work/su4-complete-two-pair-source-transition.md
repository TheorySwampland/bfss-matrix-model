# SU(4) complete two-pair source transition

Date: 2026-10-20. Batch: 067. Status: an exact quotient of the fixed two-leaf redundancy, a uniformly normalized actual source transition on a breaking-pair neck, and a filtered \(5/2\) estimate for the complete spectator cutoff current. Every original physical cut and source cross Gram remains present. The construction applies to the fixed finite positive matching band; it does not replace a complete spectator by that band or construct the global physical inherited return. The unit [entry](../ENTRY.md) was reread in full. These deductions await independent review.

## Fixed source quotient

Let \(P=P_2^+\) be the actual finite positive spectral projection used in the reference penalty, with inclusion \(\iota:\mathscr E\to\mathscr H_2\). Its complete eigenspaces have the weighted Sobolev bounds of [positive child decay](su2-positive-eigenfunction-decay.md). In the complete product

$$
\mathscr H_{22}
=\mathscr H_2\otimes\mathscr H_2\otimes L^2_y,
\qquad
k_{22}=H_2\otimes1+1\otimes H_2+T_y,
\tag{1}
$$

put

$$
P_1=P\otimes1,\quad P_2=1\otimes P,\quad
N=P_1+P_2,\quad
P_\vee=P_1+P_2-P_1P_2,\quad
\mathscr R=P_\vee\mathscr H_{22}.
\tag{2}
$$

All finite Clifford and permutation identifications are the actual ones, and the outer center identity is understood in each displayed operator.

Write \(U_1=\iota\otimes1\), \(U_2=1\otimes\iota\), and \(U=[U_1,U_2]\). Thus \(UU^*=N\). On \(\mathscr R\), the eigenvalues of \(N\) are one and two, so

$$
S=N^{-1/2}U,\qquad SS^*=1_{\mathscr R},
\qquad
\boxed{\sqrt\gamma\,I_{22}U
=\sqrt\gamma\,I_{22}N^{1/2}S.}
\tag{3}
$$

Here \(I_{22}\) is the original physical embedding, including every physical cut, density, frame, and scalar amplitude. Equation (3) requires no commutation of \(I_{22}\) with either point projection.

The kernel of \(S\) is exactly the antisymmetric difference of the two copies of \(\mathscr E\otimes\mathscr E\). Its diagonal copy remains, with column amplitude \(\sqrt{2\gamma}\). The reduced column

$$
A_{22}=\sqrt\gamma\,I_{22}N^{1/2}:
\mathscr R\longrightarrow\mathscr H_4
\tag{4}
$$

therefore preserves the original physical penalty. In particular it does not replace \(N\) by \(P_\vee\).

This quotient is valid inside the full parent source row. If \(B\) denotes all other columns and \(\mathcal G(z)\) is any admitted parent reference resolvent, use the coisometry \(\operatorname{diag}(S,1)\) on \([A_{22},B]\). The resulting return is the original return plus its exact identity block on \(\ker S\); all entries \(A_{22}^*\mathcal G B\) and \(B^*\mathcal G A_{22}\) remain. The physical two-pair Gram is

$$
A_{22}^*A_{22}
=\gamma N^{1/2}I_{22}^*I_{22}N^{1/2}.
\tag{5}
$$

It is not replaced by \(\gamma N\). These are the exact coisometric identities of [inherited return Gram](su4-inherited-return-gram.md) in an explicit reduced coordinate.

The maps \(S,S^*\), \(N^{1/2}\), and \(N^{-1/2}\) preserve the required weighted first form graphs. They are finite combinations of the identity and the actual positive point projections; the latter preserve those graphs by their weighted Sobolev vectors. The full unprojected factor in each singleton sector is still the complete spectator \(\mathscr H_2\).

## Actual neck isometry

Consider the neck where the first pair survives and the second pair breaks. Let \(J_0\) be the actual normalized exterior SU(2) fast section used in [energy-adapted spectator defect](su4-energy-adapted-spectator-defect.md), equation (3). Its domain is the padded exterior center space; its radial core is retained separately. It includes the normalized fast profile and the exact physical identifications. Define

$$
V=\iota\otimes J_0\otimes1_y:
\mathscr F\longrightarrow\mathscr R,
\qquad
V^*V=1,\qquad P_1V=V.
\tag{6}
$$

The finite first factor may be the entire matching band. It need not be a single chosen vector.

Since \(N^{-1}=1_{\mathscr R}-\tfrac12P_1P_2\), put

$$
G=V^*N^{-1}V
=1-\tfrac12V^*P_2V,
\qquad
\tfrac12\le G\le1,
\qquad
W=N^{-1/2}VG^{-1/2}.
\tag{7}
$$

The normalization has a uniform gap independent of the neck radius and of vanishing physical chart weights. It gives the exact identities

$$
\boxed{
W^*W=1,\qquad
A_{22}W=\sqrt\gamma\,I_{22}VG^{-1/2}.
}
\tag{8}
$$

No inverse of the cut Gram (5) occurs.

The correction \(G^{-1/2}-1\) has a particularly explicit form. Let \(Z=P_2V\), \(H=ZZ^*\) on the finite internal double-point space, and

$$
g(t)=
\frac{(1-t/2)^{-1/2}-1}{t},
\qquad g(0)=\tfrac14.
$$

Then

$$
G^{-1/2}=1+Z^*g(H)Z.
\tag{9}
$$

The spectrum of \(H\) is in \([0,1]\), so this finite matrix is uniformly bounded. The columns of \(Z^*\) are actual \(J_0^*\) extractions of complete positive spectator point vectors. Their child weighted Sobolev norms of every fixed order are finite: differentiating the normalized section costs at most fixed powers of the child radius, while the point vectors have every such norm. Thus (9), with its outer identity retained, preserves all required weighted first graphs.

The same argument proves that \(G^{-1/2}-1\) and \(W-V\) have rapidly decreasing kernels in the breaking child variables, in the admitted graph placements. These are child estimates. They become arbitrary total-radius gains only after the actual comparable-neck support is imposed, where the breaking child radius is comparable with the full product radius. They are not compact operators on the complete product merely because the internal point space is finite dimensional.

## Complete complementary column

Put \(P_V=VV^*\), \(P_W=WW^*\), and \(C_0=\sqrt\gamma N^{1/2}\) on \(\mathscr R\). The map

$$
[W,\iota_{W^\perp}]:
\mathscr F\oplus W^\perp\mathscr R
\longrightarrow\mathscr R
\tag{10}
$$

is unitary, with no choice of a trivialization of \(W^\perp\mathscr R\). Consequently

$$
A_{22}A_{22}^*
=A_{22}WW^*A_{22}^*
+A_{22}(1-P_W)A_{22}^*
\tag{11}
$$

is an exact source split.

The complement is identifiable without dropping the second positive leaf. Set

$$
a=1-\frac1{\sqrt2},\qquad b=2-\sqrt2.
$$

Direct multiplication gives

$$
\boxed{
\frac{C_0(1-P_W)-\sqrt\gamma(P_1-P_V)}{\sqrt\gamma}
=(1-bP_1)P_2
+VG^{-1}V^*P_2
\left(a1_{\mathscr R}-\tfrac12P_V\right).
}
\tag{12}
$$

Indeed, \(N^{1/2}=P_1+P_2-bP_1P_2\), \(N^{-1/2}=1_{\mathscr R}-aP_1P_2\), and
\[
G^{-1}-1=\tfrac12G^{-1}V^*P_2V.
\]
Every term on the right of (12) contains the broken positive spectator projection. The useful push-through identity is

$$
VG^{-1}V^*P_2
=P_VP_2
\left(1-\tfrac12P_2P_VP_2\right)^{-1}
\quad\text{on }\operatorname{Ran}P_2.
\tag{13}
$$

The inverse in (13) has norm at most two and acts in the finite internal positive spectator fiber. Its extracted kernels therefore have the same child weighted Sobolev bounds.

The leading term \(P_1-P_V\) is exactly the complete spectator fast complement:
\[
P_1-P_V
=P\otimes(1-J_0J_0^*)\otimes1_y.
\]
Thus the complementary source in (11) is the genuine full fast source plus the explicit rapidly decreasing broken-positive terms (12), after the admitted neck cuts. The full fast source is treated by the accepted return elimination, not by assigning an unfiltered decay estimate to it. The original \(I_{22}\) stays leftmost in every application of (12).

For the other breaking neck exchange the two factors. If both child radii are comparable with the outer radius, both positive-leaf columns have the existing rapid point tails. The deep two-pair region retains the complete column (4), including its \(2\gamma\) double-point sector.

## Exact cutoff placement

The preceding normalization does not authorize moving an original cut through \(N\), \(V\), or \(W\). There is a source subdivision which avoids such a move altogether.

For a smooth squared partition \(\sum_j\eta_j^2=1\) on the ambient complete product, define

$$
T_j=\eta_j\iota_{\mathscr R}:
\mathscr R\longrightarrow\mathscr H_{22},
\qquad
\sum_jT_j^*T_j=1_{\mathscr R}.
\tag{14}
$$

It gives the exact replacement
\[
A_{22}\longmapsto
\{A_{22}P_\vee\eta_j\}_j.
\]
All deep, neck, and core columns are retained. In a neck copy one may apply the unitary decomposition (10), extended by the identity on the unused ambient complement. Its coherent column is literally

$$
A_{22}P_\vee\eta_jW.
\tag{15}
$$

If it is compared with \(A_{22}W\eta_{j,\mathrm f}\), the discrepancy is the actual term
\[
A_{22}(P_\vee\eta_jW-W\eta_{j,\mathrm f}).
\]
It remains part of the original cutoff and amplitude inventory. The construction never sets this difference to zero.

On the padded common-center placements used in [coisometric return reduction](su4-coisometric-return-reduction.md), the finite point corrections (9), (12) add only rapid neck terms. The genuine geometric section mismatch and the original order-two scalar amplitude keep their previously proved estimates. In particular this source normalization neither improves nor discards that original amplitude.

Equations (3), (10), and (14) are source coisometries or unitaries. Their composition preserves the physical penalty and every cross entry with the \(31\), \(211\), lifted probe, and parent border sources exactly. It is unnecessary to divide by any individual neck weight.

## Complete spectator cutoff current

There is a separate estimate which pays the cutoff current on the genuine spectator fast part. Fix a first positive eigenvalue \(e\), or its finite diagonal energy matrix, and let

$$
k=e+H_2+T_y,\qquad
Q_{\rm sp}=1-J_0J_0^*.
\tag{16}
$$

The \(H_2\) in (16) is the complete breaking spectator, including its ground space and continuum.

Let \(c(B,y)\) be an actual smooth gauge-invariant conic source cutoff on a fixed comparable neck. For example the added source subdivision may use a smooth function of \(|B|/\langle y\rangle\). Its scaled derivatives satisfy the usual \(R^{-j}\) bounds on an annulus of total radius \(R\). In the fixed SU(2) tube, with principal-axis coordinates \((re,Z)\), gauge invariance forces its first normal derivative at \(Z=0\) to vanish. Hence

$$
|\nabla_{\rm slow}c|\le CR^{-1},\qquad
|\nabla_Zc|\le C|Z|R^{-2},\qquad
|\Delta c|\le CR^{-2}.
\tag{17}
$$

The same estimates hold for the original invariant radius cutoffs in that placement. A cutoff with an uncontrolled linear normal derivative is not covered by this argument.

Write \(\mathcal V_a\) for the weighted complete product form graph and \(\mathcal Y_a=(\mathcal V_{-a})^*\). Then

$$
\boxed{
[k,c]:L_a^2\longrightarrow\mathcal Y_{a+1}
}
\tag{18}
$$

locally on the neck, with the actual padded cutoffs.

To prove (18), move the derivative in the kinetic commutator onto the form test:
\[
\langle v,[k,c]u\rangle
=\langle\nabla v,\nabla c\,u\rangle
+\tfrac12\langle v,(\Delta c)u\rangle
\]
on the physical core, with the induced metric and density included. The potential commutes with \(c\). Equation (19) of [global SU(2) balanced form](su2-global-balanced-form.md) controls the radial and horizontal center derivatives by the physical form norm. It also implies, on an annulus \(r\asymp R\),
\[
\|\nabla_Zv\|\le CR^{1/2}\|v\|_{\mathcal V},
\]
because the nonnegative oscillator form controls the fast kinetic after adding \(CR\|v\|^2\). Thus the normal part in (17) costs at most \(CR^{-3/2}\|v\|_{\mathcal V}\|u\|\), which is stronger than the required \(R^{-1}\) bound. Outside the fixed tube, equation (15) of that note controls the full kinetic form. The outer \(y\) derivative is already in the product form. Lower-order metric, density, and weight terms obey the same or stronger bounds. Summing the bounded-overlap annuli proves (18). No full unweighted kinetic bound on a fast vacuum is used.

Choose \(f\in C_c^\infty(\mathbb R)\) in the accepted energy slot and a padded neck multiplier \(\eta\), equal to one near \(\operatorname{supp}dc\). The complete-product estimate (23) of [energy-adapted spectator defect](su4-energy-adapted-spectator-defect.md) is

$$
\eta Q_{\rm sp}f(k):
L_a^2\longrightarrow L_{a+3/2}^2.
\tag{19}
$$

Combining the two displayed maps in their original order yields

$$
\boxed{
[k,c]\,\eta Q_{\rm sp}f(k):
L_a^2\longrightarrow\mathcal Y_{a+5/2}.
}
\tag{20}
$$

The derivative is paid by the form test, not by differentiating \(Q_{\rm sp}f(k)\). Reflection gives the corresponding transposed bound. Inserting (12) adds only rapid positive-spectator terms on the same neck.

Equation (20) is a filtered form-dual source estimate. It does not assert a \(3/2\) gain in the complementary form output norm, does not commute \(f(k)\) through a source multiplier, and does not apply to an arbitrary unfiltered coarse field. The fixed core and any off-energy block remain in their original realization.

## Gram projection and scope

The exact fixed quotient (3) is different from taking the polar support of an arbitrary cut physical row. Even a smooth scalar column \(J=\chi\), with \(\chi\) vanishing on an open cone, has source support projection \(1_{\{\chi\ne0\}}\); that sharp support multiplier need not preserve \(H^1\). Nearly coincident but nonidentical physical columns create another issue: their small nonzero Gram modes remain active under the exact support projection. Such a projection does not select only the intended coherent mode.

Here the only inverse Gram used is (7), whose uniform lower bound follows from the exact two-leaf count. The rapidly decreasing difference modes and the genuine full fast modes stay visible until the already established return reduction is applied.

The resulting module supplies an actual complete \(22\)-to-fine source transition with its normalization and a \(5/2\) cutoff-current estimate on the retained fast complement. It creates no new critical connection from the double-leaf metric. The common fine connection must still be cancelled by the original coherent squared partition. A deep \(31\) row continues to contain its complete \(H_3\), its lifted probe, and its original return; none is identified with this finite matching band.

Consequently this note is usable in the global physical assembly, but it does not itself prove that the assembled return has the required selected boundary realization or that its kernel reconstructs an unweighted physical eigenvector.
