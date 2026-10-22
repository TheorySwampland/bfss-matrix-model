# SU(3) original opening cut overlap

Date: 2026-10-22. Batch: 073. Status: the actual supported fast correction retains its full-fast range before an additional physical partition multiplier. The retained leakage after such a multiplier has a two-power Hilbert bound. For every original whole-band opening column, quadratic contact of the physical partition with the scalar pair stratum gives a two-power source-column discrepancy. This transfers the companion low-filter estimate to the unchanged complete penalty source. No physical cutoff is commuted through the Hamiltonian. The unit [entry](../ENTRY.md) was reread in full. These deductions await independent review.

## Original source and fast range

Keep the actual reference and source of [inherited threshold reference](su4-inherited-threshold-reference.md), equations (1)–(4), and [inherited threshold return](su4-inherited-threshold-return.md), equations (1)–(2):

$$
H=H_3,\qquad h=H+C_3C_3^*,\qquad
C_3=\left(\left(I_{32,a}(\sqrt\gamma\,\iota_{\mathscr E}\otimes1_x)\right)_a,B_3\right).
\tag{1}
$$

Here \(\mathscr E\) is the entire finite positive matching band, with all multiplicities. Every \(I_{32,a}=L_{32,a}^*\) retains its original physical partition factor. The finite probe and the reference remain fixed throughout this note.

Inside one enlarged proper tube, let \(J\) be the normalized intrinsic section on the complete retained child space, with its density and compact fast profile included. Put

$$
P_{\mathrm f}=JJ^*,\qquad Q_{\mathrm f}=1-P_{\mathrm f}.
\tag{2}
$$

This projection is pointwise in the complete retained variables \((B,x)\). It is formed before restricting the child to \(\mathscr E\). The only growing gap used below is on this full fast complement.

The literal correction of [opening threshold fast dressing](opening-threshold-fast-dressing.md), equation (12), has the form

$$
V_*=-\chi_0\kappa R_{\mathrm f}(z_*)b_{\mathscr E},
\qquad R_{\mathrm f}(z_*)=(D_{\mathrm f}-z_*)^{-1}.
\tag{3}
$$

An admitted input radial recut can also be present on the right. The original smooth inner cutoff \(\chi_0\) is the one in [mixed positive threshold reference](mixed-positive-threshold-reference.md), equations (2) and (6). Its derivative sources are retained in the Hamiltonian defect.

Every factor in (3) has its stated full-fast placement. The inverse maps into \(Q_{\mathrm f}\). The slow factors of \(\kappa\), including the relative internal cutoff, are fiberwise scalars. Its fast factor equals one on the entire compact kernel of \(P_{\mathrm f}\), in both fast variables; hence it commutes with that projection. The inner radial factor does likewise. The whole-band inclusion and its joint finite Gram normalization are applied on the input, after construction of the full-fast inverse. Therefore

$$
\boxed{Q_{\mathrm f}V_*=V_*,\qquad P_{\mathrm f}V_*=0.}
\tag{4}
$$

This equality survives any of the admitted left or right slow radial recuts. Their commutators change the source identity, not (4). It also holds in compatible angular charts: the actual gauge, Clifford and half-density transition maps conjugate the same intrinsic projection. A finite angular cover is not an independent collection of physical fast vacua.

The full-band extension in [whole fine leaf extension](su4-whole-fine-leaf-extension.md), equations (10)–(19), supplies exactly this order of restriction. Its matrix Gram includes the cross entries between distinct positive eigenvalues. No gap is assigned to the complement of that finite band.

## Additional physical multiplier

An arbitrary original physical partition function \(\mu\) need not commute with \(P_{\mathrm f}\). The exact retained component after inserting it is

$$
P_{\mathrm f}\mu V_*=[P_{\mathrm f},\mu]V_*.
\tag{5}
$$

This is the literal nonfast term. It is not set to zero by calling \(\mu\) a scalar.

Nevertheless, its bound is stronger than the original correction's Hilbert bound. Fix the retained base \((B,x)\), with \(r=\langle x\rangle\), and write the normalized fast kernel as \(\omega_{B,x}(Y)\). The covariance estimates of [fixed-partition fast vacuum](fixed-partition-fast-vacuum.md), equations (3)–(4), give
\[
\||Y|\omega_{B,x}\|\le Cr^{-1/2}
\]
uniformly on the whole retained relative cone. In the exact density trivialization, multiplication is still multiplication by \(\mu(B,x,Y)\). Subtract its value at \(Y=0\) inside the rank-one fast commutator. The bounded-gradient estimate then yields

$$
\begin{aligned}
\|[P_{\mathrm f},\mu]\|
&\le 2\|(\mu(B,x,Y)-\mu(B,x,0))\omega_{B,x}\|\\
&\le C\|\nabla_Y\mu\|_{\infty}\,r^{-1/2}.
\end{aligned}
\tag{6}
$$

The estimate is also valid when the fast line is tensored with the complete retained Clifford space. No child spectral restriction is used in (6).

The original cutoffs have precisely the required derivative bounds. [Fixed-rank cluster cover](fixed-rank-cluster-cover.md), equations (6)–(7) and their following paragraph, splits their gradients into homogeneous shape derivatives of size \(O(r^{-1})\) and bounded derivatives on the potential or fixed-fast-width transition. In particular the whole original \(\mu\) has bounded normal gradient, while its homogeneous shape part has normal gradient \(O(r^{-1})\). Thus (6) gives, respectively, half a power and three halves of a power.

The old correction estimate is
\[
V_*:H^1_a\longrightarrow\mathcal H_{a+3/2},
\qquad \mathcal H_b=\{u:\rho^bu\in L^2\},\quad \rho=\langle X_3\rangle.
\]
On its actual output tube \(\rho\asymp r\). Equations (5)–(6), with the existing weighted radial off-diagonal bounds, therefore prove

$$
\boxed{
P_{\mathrm f}\mu V_*:H^1_a\longrightarrow\mathcal H_{a+2}.
}
\tag{7}
$$

For the homogeneous shape part the same calculation gives \(\mathcal H_{a+3}\). The fixed inner collar has every fixed weight and is retained with its actual constants. The bounded-gradient part of the physical cut has not been falsely assigned homogeneous derivative bounds.

Equivalently, the companion fast-dual estimate can be multiplied directly by \(\mu\): bounded scalar multipliers with bounded charge commutator preserve the weighted form dual. Formula (7) is useful because it separately identifies and controls the actual retained leakage.

## Original column at the scalar pair base

Let \(I_{\mathscr E}\) denote one jointly normalized intrinsic positive-band opening, with its fixed smooth inner cutoff. All center directions are retained. On the exterior its kernel is
\[
J\,a(B/r)\iota_{\mathscr E}g_{\mathscr E}(x)^{-1/2},
\qquad
g_{\mathscr E}=\iota_{\mathscr E}^*a(B/r)^2\iota_{\mathscr E}.
\]
The matrix \(g_{\mathscr E}-1\), and every required fixed derivative, is rapidly decreasing by the whole positive-band moments. The intrinsic and original chart representatives are identified by their exact physical transitions before making the following scalar comparison.

For a proper source center \(x\), let \(X_0(x)\) be its scalar \(2+1\) configuration, with the traceless internal pair tuple and the external fast normal both zero. For each original physical cut \(\mu_a\), define

$$
w_a(x)=\mu_a(X_0(x)).
\tag{8}
$$

These are bounded source multipliers on the full band. On a source core they can be extended boundedly; the resulting core difference is retained. No division by a vanishing partition factor, Gram of physical columns, or replacement of the original source occurs.

There is an exact column decomposition

$$
\boxed{
I_{32,a}(\iota_{\mathscr E}\otimes1_x)
=I_{\mathscr E}w_a+\Delta_a,
\qquad
\Delta_a:L^2_b\longrightarrow\mathcal H_{b+2}.
}
\tag{9}
$$

The definition of \(\Delta_a\) is the literal difference in (9). It contains the original inner collar, internal-neck difference, joint finite normalization and any fixed compact-fast-profile difference. Those last differences have every prescribed fixed weight: the internal-neck kernel is supported where \(|B|\gtrsim r\), the full finite band is Schwartz, and two admissible fixed fast profiles agree near zero and differ only on a Gaussian tail. The original common intrinsic frame is used; a coordinate deformation of arbitrary physical vectors is not estimated here.

It remains to prove the bound for the actual scalar amplitude in (9). The original physical partition in [fixed-rank cluster cover](fixed-rank-cluster-cover.md) is
\[
\mu_a=\frac{\eta_a\beta_a}{(\sum_j\eta_j^2\beta_j^2+\psi^2)^{1/2}},
\qquad \psi=h_\mathrm{cut}(V/\rho^2).
\]
Choose any fixed \(0<\alpha<1/2\). On the part of the opening kernel where \(|B|\le r^\alpha\) and \(|Y|\le\kappa_0\), with \(\kappa_0>0\) sufficiently small, the physical quartic satisfies

$$
\frac{V(X_0+B+Y)}{\rho^2}
\le C\bigl(r^{4\alpha-2}+|Y|^2+r^{-2}|Y|^4\bigr).
\tag{10}
$$

For sufficiently large \(r\), this lies below the original potential plateau threshold. All active fast cuts equal one by the actual cover property. The normalized configuration lies in the strict neighborhood of the two-center stratum, so the trimmed three-center cuts are absent. The original amplitude there is exactly the homogeneous invariant function

$$
\widehat\mu_a(X)
=\frac{\eta_a(X)}{\bigl(\sum_{j\in21}\eta_j(X)^2\bigr)^{1/2}},
\qquad \|d^2\widehat\mu_a(X)\|\le Cr^{-2}.
\tag{11}
$$

At \(X_0(x)\), the stabilizer contains \(S(U(2)\times U(1))\). The differential of a gauge-invariant scalar is invariant under that stabilizer. There is no invariant real linear functional on the traceless pair tuple \(B\), or on its off-block normal \(Y\). Consequently
\[
d\widehat\mu_a(X_0)(B+Y)=0.
\]
Taylor's theorem on the fixed relative neighborhood gives the actual pointwise estimate

$$
|\widehat\mu_a(X_0+B+Y)-w_a(x)|
\le Cr^{-2}(|B|^2+|Y|^2).
\tag{12}
$$

The whole finite band has a bounded second internal moment, including the joint normalization. The fast section has a bounded second fast moment, with the stronger size \(O(r^{-1})\). Thus multiplication of the opening kernel by the right side of (12) has operator norm \(O(r^{-2})\) from its full multiplicity space. No input momentum restriction or derivative of a source coefficient is involved.

The discarded part \(|B|>r^\alpha\) is smaller than any prescribed inverse power after choosing the corresponding finite child moment. The part \(|Y|>\kappa_0\) is a Gaussian tail with the same conclusion. The physical partition itself is bounded there. This proves (9), including all original potential and fast gates, without assigning an \(r^{-2}\) Hessian bound to those gates globally. Weighted summation uses the actual kernel support \(\rho\asymp r\); the fixed core is retained.

The argument is the SU(3) scalar-pair instance of the already recorded physical source comparison in [whole-band frame extraction](su4-whole-band-frame-extraction.md), equations (16)–(19). Here no source coisometry is needed: boundedness of the literal \(w_a\) suffices, and every original row stays present.

## Transfer to the unchanged penalty source

Let \(e_*>0\) be the smallest energy in \(\mathscr E\), and choose a fixed smooth physical filter \(\vartheta\) with \(\sup\operatorname{supp}\vartheta<e_*\). Write \(\mathcal D_b\) for the physical first-charge graph with weight \(\rho^b\). The companion [fast overlap gain](positive-threshold-fast-overlap-gain.md) proves on the intrinsic opening, with full center momentum,

$$
\vartheta(H)I_{\mathscr E}\Lambda:L^2\longrightarrow\mathcal D_2,
\qquad \Lambda=(E_{\mathscr E}+T_x+1)^{1/2}.
\tag{13}
$$

Only its weaker consequence \(\vartheta(H)I_{\mathscr E}:L^2\to\mathcal D_2\) is needed for the original row. Apply \(\vartheta(H)\) in the literal order in (9):

$$
\vartheta(H)I_{32,a}(\iota_{\mathscr E}\otimes1_x)
=\vartheta(H)I_{\mathscr E}w_a+\vartheta(H)\Delta_a.
\tag{14}
$$

The first term is bounded into \(\mathcal D_2\) by (13) and boundedness of \(w_a\). The second has the same bound because smooth physical functional calculus maps \(\mathcal H_2\) to \(\mathcal D_2\). In particular no derivative estimate for \(\Delta_a\), and no commutator \([H,\mu_a]\), is required in (14).

The finite probe \(B_3\) has every prescribed physical moment, so \(\vartheta(H)B_3\) has the same target graph. Summing the finite original row set gives

$$
\boxed{\vartheta(H)C_3:\mathscr C_3\longrightarrow\mathcal D_2.}
\tag{15}
$$

The original ground projection \(\Pi_0=\mathbf1_{\{0\}}(H)\) has every weight strictly below \(5/2\), with its charge graph. Hence the literal ground subtraction
\[
\vartheta(H)(1-\Pi_0)C_3
=\vartheta(H)C_3-\vartheta(0)\Pi_0C_3
\]
also maps to \(\mathcal D_2\). For the exact residual source of [penalty zero resolvent](su3-penalty-zero-resolvent.md), equations (7)–(8), this yields

$$
\boxed{
\vartheta(H)D:\mathscr C_3\longrightarrow\mathcal D_2,
\qquad D=(1-\Pi_0)C_3(1-\Pi_{\mathcal R}).
}
\tag{16}
$$

Only boundedness of the actual source projection \(\Pi_{\mathcal R}\) on the unweighted complete source space is used. Its cross-source entries are retained; it is not required to commute with a source position weight.

The reference in (1) is unchanged. In particular the prescribed \(B_3=\sqrt{t_3}\eta_0(h_0)u\) retains the exact bare positive spectral gap of [zero probe spectral factor](su4-zero-probe-spectral-factor.md), equations (2)–(4). Its reflected dressed column and the complete modified ground coordinate remain those of that note, equations (5)–(14). Equations (15)–(16) improve the actual low-penalty source moment. They do not on their own assert a quantitative Hölder modulus for the full modified zero resolvent or eliminate any principal ground or point coordinate.
