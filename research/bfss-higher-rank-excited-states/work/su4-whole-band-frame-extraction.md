# SU(4) whole-band frame extraction

Date: 2026-10-20. Batch: 069. Status: the literal matrix of coarse-frame Gram corrections, a joint comparison for the entire actual positive child band, and an actual deep source-frame coisometry with an error gaining two outer powers. The coisometry acts on the original source copies and retains its complete return. It does not replace the literal coarse inclusion or prove a global \(\Gamma Q_d\) estimate. The unit [entry](../ENTRY.md) was reread in full. These deductions await independent review.

## Literal frame matrix

Let \(a\) index the original \(31\) frame copies after their intrinsic child spaces have been identified. Their source-coordinate inclusions satisfy

$$
Aq_a=I_aC_3,\qquad q_b^*q_a=\delta_{ba}1.
\tag{1}
$$

Here \(C_3=\mathcal J_3\otimes1_y\) contains every original proper child source and the persistent finite child probe. The physical reference \(A\) and its complete source Gram are unchanged.

For the actual local dressings \(D_a(z)\), put

$$
\Gamma_a(z)=A^*D_a(z)-q_aC_3^*,\qquad
G_{ba}(z)=I_b^*D_a(z).
\tag{2}
$$

The exact coarse-frame entries are

$$
\boxed{
q_b^*\Gamma_a Q_d
=\bigl(C_3^*G_{ba}-\delta_{ba}C_3^*\bigr)Q_d.
}
\tag{3}
$$

The factors in (3) are not reordered. In particular, neither \(G_{aa}\) nor an individual physical frame weight is replaced by one.

In the special common-profile realization
\[
I_a=Jw_a,\qquad D_a=Jw_a+V_a,\qquad
J^*J=1,\quad J^*V_a=0,
\]
with real scalar slow weights, one has exactly

$$
G_{ba}=w_bw_a.
\tag{4}
$$

If those weights commute with \(C_3\), the matrix in (3) becomes
\[
(ww^*-1)\,C_3^*Q_d.
\]
Even where \(w^*w=1\), the matrix \(ww^*-1\) is \(-1\) on the orthogonal frame directions. It is a zeroth-order matrix principal term, not a decaying error.

For the actual profiles, use
\[
G_{ba}=w_bw_a+\Delta G_{ba}
\]
as a definition of the full discrepancy and retain \(C_3^*\Delta G_{ba}Q_d\). This notation does not assign a decay rate to a profile or cut-placement discrepancy before its actual estimate has been supplied.

The \(q\) used in [reflected current subtraction](su4-reflected-current-subtraction.md), equations (15)–(22), is a literal chosen coarse inclusion as in (1). That note does not identify it with an aggregate coherent frame coordinate. Thus a squared partition identity for all frames cannot be inserted into its single-frame \(\Gamma\).

## Joint child band

Let

$$
\mathscr E=\operatorname{Ran}P_2^+,\qquad
\iota_{\mathscr E}:\mathscr E\to\mathscr H_2,\qquad
E_{\mathscr E}=H_2|_{\mathscr E}.
\tag{5}
$$

This is the entire finite positive matching band actually used in the reference, with all its multiplicities. Its vectors have every required weighted Sobolev norm.

Use the intrinsic complete-child \(2+1\) fast embedding \(J\) of [whole fine leaf extension](su4-whole-fine-leaf-extension.md). It is constructed before a point restriction, and its angular or ordered representatives obey the exact physical bundle transitions. There is one unordered proper type \(2+1\) in SU(3); frame representatives are not extra physical positive leaves.

For the same padded child cutoff \(a(B/r)\), normalize the entire band jointly:

$$
\begin{aligned}
g_{\mathscr E}(x)
&=\iota_{\mathscr E}^*a(B/r)^2\iota_{\mathscr E},\\
A_{\mathscr E}
&=a(B/r)\iota_{\mathscr E}g_{\mathscr E}^{-1/2},\\
U_{\mathscr E}&=JA_{\mathscr E},\qquad r=\langle x\rangle.
\end{aligned}
\tag{6}
$$

The finite-band moments imply that \(g_{\mathscr E}-1\), with every required finite derivative, decreases faster than every prescribed inverse power of \(r\). After the fixed child exterior enlargement,
\[
g_{\mathscr E}\ge\tfrac12,\qquad U_{\mathscr E}^*U_{\mathscr E}=1.
\]
Joint normalization matters: independently cut and normalized eigenvalue columns need not be mutually orthogonal.

The same full-fast inverse gives a dressed column \(U_{d,\mathscr E}\) with

$$
\begin{aligned}
U_{\mathscr E}^*U_{d,\mathscr E}&=1,\\
(H_3+T_y-z)U_{d,\mathscr E}
&=U_{\mathscr E}(E_{\mathscr E}+T_x+T_y-z)
+F_{\mathscr E}.
\end{aligned}
\tag{7}
$$

The new finite matrix commutator with \(E_{\mathscr E}\) is rapidly decreasing because \(g_{\mathscr E}-1\) is. All original cutoff companions of the supported extension remain in \(F_{\mathscr E}\).

Every original proper source column can be compared with this same band section:

$$
C_{3,b}=U_{\mathscr E}W_b+E_b.
\tag{8}
$$

The maps \(W_b\) contain the actual common-center scalar amplitudes, source multiplicities, and physical frame transports. The errors retain the original physical cut placement, Gaussian and density comparison, finite-band normalization, and phase discrepancy. The arbitrary-form extraction estimate of [inherited penalty comparison](su4-inherited-penalty-comparison.md), together with the intrinsic frame identifications, gives their child-annular \(3/2\) bound. An order-two scalar amplitude remains within that estimate. The finite probe \(B_3\) is retained as a separate source; its exterior extraction has all required child powers.

No equality such as \(\sum_bW_bW_b^*=1\) is needed for (8), and none is asserted. In particular, (6) normalizes a single finite-band comparison section, not the original physical source row or its full Gram.

Define the whole-band dressed complement

$$
Q_{d,\mathscr E}=1-U_{d,\mathscr E}U_{\mathscr E}^*.
\tag{9}
$$

On the admitted child exterior,

$$
\boxed{
C_{3,b}^*Q_{d,\mathscr E}=E_b^*Q_{d,\mathscr E}.
}
\tag{10}
$$

This is a child-radius extraction estimate. It has not yet acquired an outer \(y\) weight in a deep product.

A complement constructed from one selected eigenvalue does not satisfy (10) for the other positive eigenvalues in the reference band. Replacing it by (9) requires retaining all the corresponding fine coefficients and the full matrix \(E_{\mathscr E}+T_x+T_y\) in the reconstruction. The difference between those two decompositions cannot be deleted as a small source.

## Deep aggregate source Gram

There is a useful estimate for the original physical cut-source Gram. In one intrinsic coarse fast trivialization define

$$
\gamma_{31}^{\rm cut}
=J_{31}^*
\left(\sum_{a\in31}\chi_a^2\right)J_{31}.
\tag{11}
$$

Every \(\chi_a\) in (11) is the original physical partition function, including its denominator, potential transition, and fast cutoff. This is an aggregate source Gram. It is not an assertion that an individual dressed \(G_{aa}\) equals one, or that (11) supplies a source-coordinate coisometry.

Choose a source-side multiplier \(\zeta_{\rm deep}(x,y)\), supported where
\[
|x|\le\delta\langle y\rangle,
\]
with \(\delta\) below the trimmed support margins of the other channel types. On each original proper child source kernel, its relative child cone and fixed fast support give
\[
\beta_3\le C\langle x\rangle.
\]
Then, for every prescribed finite \(N\),

$$
\boxed{
(\gamma_{31}^{\rm cut}-1)
C_{3,b}\zeta_{\rm deep}
\quad\text{has an outer }\langle y\rangle^{-N}
\text{ source bound}.
}
\tag{12}
$$

Here the bound is in the admitted Hilbert or physical form placements of the original cut source. It includes the spectator identity, rather than making the probe finite in the parent.

To see (12), first restrict the positive SU(2) internal variable to
\[
|B_2|\le \langle y\rangle^\alpha,\qquad 0<\alpha<\tfrac12,
\]
and the outer fast variable to \(|Y|\le\kappa_0\), where \(\kappa_0\) is a sufficiently small fixed constant. The proper child fast variable remains in its original fixed support. Its actual curvature has the bound
\[
V_3\le C\bigl(|B_2|^4+|x|^2K^2+K^4\bigr).
\]
Choose \(\delta,\kappa_0\) small and then the parent radius large. The full \(V_4/\langle y\rangle^2\) is below the original coercive threshold there, and the other trimmed channel shape weights vanish. The actual squared partition consequently has \(\sum_{a\in31}\chi_a^2=1\) on this restricted source kernel.

The discarded positive internal tail is smaller than every prescribed outer power by the full band's moments. The discarded outer fast tail is Gaussian-small. For the finite child probe, use the split \(|X_3|\le\langle y\rangle^\alpha\) and its established moments; the same conclusion follows. This proves the aggregate source-kernel statement without claiming that a physical channel is individually low-potential gated.

Reflection of (12) places \(\zeta_{\rm deep}\) on the source output, to the left of \(C_{3,b}^*(\gamma_{31}^{\rm cut}-1)\). This is the useful placement when a propagated child field follows that extraction. It moves no cutoff through \(Q_d\) or \(G_{3,y}\).

On the complementary source-output region, \(|x|\gtrsim\langle y\rangle\). The child section error in (8) then has at least the corresponding outer \(3/2\) decay, while the original physical-radius discrepancy has order two. These statements still retain their full input and output weights; they do not by themselves prove the stronger moment endpoints of a global coordinate correction.

## Exact scalar-frame special case

If the original frame weights genuinely act on full source copies in a common scalar order, write

$$
W=(w_a)_a:\bigoplus_a\mathscr C_3\to\mathscr C_3,
\qquad WW^*=1.
\tag{13}
$$

Suppose the literal source row has the realization

$$
A_{\rm frame}=JC_3W+E.
\tag{14}
$$

The error \(E\) is retained with its actual source maps. It includes all discrepancies needed to obtain the stated source-side order. No factorization of an arbitrary physical cutoff through \(C_3\) is implicit in (14).

For \(E=0\), the original return on these copies is exactly

$$
\boxed{
1-W^*C_3^*J^*G_AJC_3W
=(1-W^*W)
+W^*\bigl(1-C_3^*J^*G_AJC_3\bigr)W.
}
\tag{15}
$$

Thus \(\ker W\) carries an identity return. A scalar orthogonal frame completion can expose this block without inverting a cut physical Gram.

For the actual \(E\), equation (15) has the additional exact terms
\[
-W^*C_3^*J^*G_AE
-E^*G_AJC_3W
-E^*G_AE.
\]
They and the corresponding physical source penalty are kept. An exact source rotation preserves the latter; deleting the error columns does not.

The source operations in [coisometric return reduction](su4-coisometric-return-reduction.md) provide this kind of explicit scalar-frame completion when their actual common-source weights and placements have been identified. They do not identify the single \(q_a\) in (1) with the coherent coordinate of (13). The following construction supplies actual deep source weights; it still does not identify that literal inclusion with their coherent coordinate.

## Actual deep source factorization

Subdivide each original coarse source by real source multipliers
\[
\eta_{\rm deep}^2+\eta_{\rm neck}^2=1,
\]
where the support of \(\eta_{\rm deep}\) has a fixed collar inside the strict deep region used in (12). Every neck copy is retained. The subdivision preserves the physical source penalty exactly. The additional orthogonal source directions have their exact identity return; they are not deleted.

For a proper positive child source, let
\[
X_0(x,y)=C_{\rm out}(y)+C_{\rm in}(x)
\]
be its common physical scalar base, with the positive SU(2) internal variable and both fast normals set to zero. Evaluate the original exterior physical partition there:

$$
w_a(x,y)=\chi_a(X_0(x,y)),\qquad
\sum_{a\in31}w_a(x,y)^2=1
\quad\text{on a collar of }\operatorname{supp}\eta_{\rm deep}.
\tag{16}
$$

The equality is exact: \(V(X_0)=0\), all relevant fast cutoffs equal one, and the other trimmed channel types are absent. For a finite child-probe source, use \(X_0(y)=C_{\rm out}(y)\). The \(w_a\) act diagonally on the original proper-source and probe summands and as the identity on their whole positive-band multiplicity spaces.

Only weighted Hilbert source maps are needed below. Thus one may define \(w\) to be any unit vector off the deep collar, leaving its values on \(\operatorname{supp}\eta_{\rm deep}\) unchanged. A bounded measurable extension already suffices. Equivalently, work on the source subspace supported in that collar and retain its zero-column complement with identity return. This makes
\[
W=(w_a)_a,\qquad WW^*=1
\]
an exact source coisometry without taking a polar factor of a physical Gram.

Identify the \(31\) frame copies by their exact intrinsic gauge, Clifford, and density transitions. Let
\[
A_0=J_{31}\kappa C_3\eta_{\rm deep},
\]
where the padded outer cutoff \(\kappa\) equals one on all proper deep source kernels. It only removes a rapid outer tail of the finite child probe. The literal columns are \(A_{{\rm deep},a}=I_aC_3\eta_{\rm deep}\), with their original physical scalar cuts. Define

$$
\boxed{
A_{\rm deep}=A_0W+E,\qquad
E_a=A_{{\rm deep},a}-A_0w_a.
}
\tag{17}
$$

This definition retains the literal order of every scalar cut. It compares different copies of the same intrinsic \(31\) embedding; it does not compare an iterated fast vacuum with a direct fine vacuum. Any fixed compact fast-profile difference between equivalent realizations is supported away from zero and contributes its usual rapid Gaussian tail.

The actual error in (17) has the source estimate

$$
\boxed{
E:X_b^{\rm deep}\longrightarrow L^2_{b+2}(\mathscr H_4)
\quad\text{bounded on each fixed admitted weight interval}.
}
\tag{18}
$$

The weights on the source are the outer \(\langle y\rangle\) weights; on this physical deep output they are comparable to the physical-radius weights. No derivative of the source input is used in (18).

Here is the quadratic-contact argument. On the part of the source kernel used in the proof of (12), the original physical cut is exactly the homogeneous function
\[
\widehat\chi_a(X)
=\frac{\eta_a(X)}
{\left(\sum_{b\in31}\eta_b(X)^2\right)^{1/2}}.
\]
Its second physical derivatives are \(O(\langle y\rangle^{-2})\) on the fixed relative neighborhood. At \(X_0(x,y)\), the stabilizer contains \(U(2)\times U(1)\times U(1)\), with the determinant constraint understood. The differential of a gauge-invariant scalar is invariant under this stabilizer. There is no invariant linear functional on the traceless positive SU(2) internal tuple, on the inner off-block normal, or on the outer off-block normal. Its differential therefore vanishes on their sum
\[
\Delta X=B_2+Z_{\rm in}+Y_{\rm out}.
\]
Taylor's formula gives

$$
|\widehat\chi_a(X_0+\Delta X)-\widehat\chi_a(X_0)|
\le
C\langle y\rangle^{-2}
\bigl(|B_2|^2+|Z_{\rm in}|^2+|Y_{\rm out}|^2\bigr).
\tag{19}
$$

The whole finite positive SU(2) band satisfies \(\||B_2|^2\iota_{\mathscr E}\|<\infty\). The normalized inner and outer fast vacua have uniformly bounded \(L^2\) norms after multiplication by the squared fast norm; the inner bound is in fact \(O(\langle x\rangle^{-1})\). Applying (19) to the actual normalized source kernels proves the two-power Hilbert bound. For the finite child probe, the stabilizer is \(U(3)\times U(1)\). It kills the differential on the complete traceless child tuple, and \(\||X_3|^2B_3\|<\infty\) gives the same estimate.

This argument does not assign a homogeneous Hessian bound to the potential gate or to a fixed-width fast cutoff. Those factors are flat on the restricted kernel used above. Their remaining contribution lies in the discarded positive internal tail, a fixed outer Gaussian tail, or the finite-probe tail from the proof of (12), and is rapid in \(\langle y\rangle\). The padded \(\kappa\) error has the same finite-probe estimate. They are included in \(E\).

In particular, for every \(1/2<t<1\),

$$
E:X_{-1}^{\rm deep}\longrightarrow Y_t
\quad\text{is compact}.
\tag{20}
$$

Indeed (18) lands in \(L^2_1\); the tail into \(Y_t\) is \(O(R^{t-1})\), and a bounded physical core uses the compact local inclusion \(L^2\hookrightarrow\mathcal V^*\), dual to local Rellich. This is compactness into the physical form dual, so no compactness in the unfiltered slow \(L^2\) variables is asserted.

There is an exact basis-free return reduction. Put
\[
P=W^*W,\qquad
B=A_{\rm deep}W^*=A_0+EW^*,\qquad
E_\perp=E|_{\ker W}.
\]
Under the unitary identification of the copied source with the coherent source plus \(\ker W\), the corresponding block of the original return is

$$
\boxed{
\begin{pmatrix}
1-B^*G_A(z)B&-B^*G_A(z)E_\perp\\
-E_\perp^*G_A(z)B&1_{\ker W}-E_\perp^*G_A(z)E_\perp
\end{pmatrix}.
}
\tag{21}
$$

All other source rows and their cross entries remain in the full matrix. The physical reference \(G_A\), the original positive source penalty, and the complete fast metric \(M_d\) are unchanged. Formula (21) keeps both linear error returns and the quadratic error return exactly.

The strict reference boundary value can consequently be applied to the inactive error input \(E_\perp X_{-1}^{\rm deep}\) using (20). This does not yet bound the reflected mixed return on a negatively weighted active input: \(B\) still contains the persistent common source \(A_0\). Nor does the source-only construction provide differentiability of the optional off-support extension of \(W\), a transformed kinetic formula, or a whole-child reconstruction. Those are unnecessary for the bounded source change and are not claimed here.

## Remaining coordinate condition

The complete \(22\) spectator defect entry in (3) is controlled by [binary cross extraction](su4-binary-cross-extraction.md): it vanishes for the actual supported local \(D_{31}\), up to a rapid recut error and the retained compact physical core. This statement does not apply automatically to a globally reconstructed Feshbach column.

The literal coarse-frame family still has the matrix principal term in (3). On the strict deep source pieces, equations (16)–(21) now give an actual source-preserving frame operation and its complete two-power error. The neck copies, their cross returns, and the full weighted reflected mixed return remain to be treated. A source transformation does not retroactively redefine the single-frame \(\Gamma_a\).

In particular, (10) and (12) do not yet prove a global map for
\[
r_{\rm target}^{-1+\varepsilon}\Gamma Q_d
\]
from a child form space of weight \(-(5/2-\varepsilon)\), or its version with an input \(y_j\). Such a claim would additionally require the corresponding whole-band reconstruction, control of the retained neck and mixed return, and the actual weighted dependence of the gapped dressing on \(y\). The multiplier \(y_j\) must remain on its specified input side until those maps are proved.

The pure binary cross extraction is closed, the whole positive-band comparison uses no normalization of the physical source Gram, and the actual deep source-frame reduction has an error gaining two outer powers. The single-frame matrix principal term and the remaining global moment problem stay explicit.
