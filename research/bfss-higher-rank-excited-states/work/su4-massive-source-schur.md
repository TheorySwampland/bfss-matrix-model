# SU(4) massive source Schur reduction

Date: 2026-10-20. Batch: 066. Status: an exact elimination of the full selected massive source block shows that the actual geometric discrepancy contributes a \(5/2\)-gain coarse form, while its original order-two amplitude contributes gain three. The conclusion retains the full source metric, every cross Gram and the fixed core. It uses the existing unfiltered form-to-source estimates, without differentiating a source discrepancy. The global reflected physical return is still a separate construction. The unit [entry](../ENTRY.md) was reread in full.

The inputs are [mixed source discrepancy](su4-mixed-source-discrepancy.md), [whole fine leaf extension](su4-whole-fine-leaf-extension.md), [coupled interface Fredholm family](su4-coupled-interface-fredholm.md), and the actual full-fast metric in [interface fast factorization](su4-interface-fast-factorization.md). The opening kernel weight from [conic kernel weight](su4-conic-kernel-weight.md) and its actual discrepancy stability are the initial class for the optical consequence below.

## Actual block and source

Keep the complete coarse product and only the selected massive fine leaf:

$$
L=H_3+T_y,\qquad l=e+T_{x,y},\qquad e>0,
\qquad C=C_e,\qquad CC^*=\gamma\,1_{\mathscr F_e}.
\tag{1}
$$

The fiber \(\mathscr F_e\) contains the complete positive eigenspace and all its center and Clifford factors. Every unused fine child component remains outside this massive elimination. In particular no gap is assigned to the complement of a finite child eigenspace.

Write the original covariant principal as

$$
\mathbb P-z=
\begin{pmatrix}
A(z)&B\\
B^*&D(z)+CC^*
\end{pmatrix},
\quad
A(z)=L+UvU^*-z,\quad
B=UD_\theta,\quad
D(z)=l+v-z.
\tag{2}
$$

Here \(v=|\nabla\theta|^2/2\), \(D_\theta^*=-D_\theta\), and the original angle and all scalar supports are unchanged. Its selected lower inverse is

$$
R_m(z)=(D(z)+CC^*)^{-1}.
\tag{3}
$$

The actual transformed discrepancy from the mixed note has two rows:

$$
\varepsilon_z=\binom{p_z}{q_z}
=
\binom{-\delta-UbU_d(\bar z)^*\delta}
{sU_d(\bar z)^*\delta},
\qquad
\delta=C_3s-UsC .
\tag{4}
$$

Its source is the same selected source space \(\mathscr S\) as \(C\). The lower row \(q_z\) takes values in the selected fine leaf. Any off-leaf child output in \(\delta\) stays in the complete coarse row \(p_z\).

For the complete-coarse instance (1)–(4), set \(N(z)=1\). Its exact source column is \((p_z,C+q_z)^T\).

There is a second instance of the same two-block algebra after the actual full-fast elimination. In that instance the upper block is the retained fine graph, not the complete \(H_3\) graph; take \(A=l+v-z\), \(B=D_\theta\), keep the differential \(E_c\) blocks separately, and put

$$
p_z=-c\,a_z,\qquad q_z=s\,a_z,\qquad
a_z=U^*\delta+V(\bar z)^*d .
\tag{4a}
$$

That instance has the exact retained metric

$$
N(z)=M_d(z)^{-1},
\qquad
M_d(z)=1+d^*R_{\mathrm f}(z)d .
\tag{5}
$$

Keep \(N\) literally in the following formulas, with the rows belonging to its own instance. In particular (5) is not inserted into the unchanged complete-coarse rows (4). It has the reflection \(N(\bar z)^*=N(z)\). At the real opening, the fast gap gives a bounded positive inverse metric. No source index or cross Gram is removed.

Put \(M_z=C+q_z\), and use \(X^\sharp(z)=X(\bar z)^*\). The source-perturbed matrix is exactly

$$
\mathbb K(z)=
\begin{pmatrix}
A(z)+p_zN(z)p^\sharp(z)
&
B+p_zN(z)M^\sharp(z)
\\
B^*+M_zN(z)p^\sharp(z)
&
D(z)+M_zN(z)M^\sharp(z)
\end{pmatrix}.
\tag{6}
$$

The separate differential remainder containing \(F_e\) is not hidden in (6). Its original energy-factor placements are retained when that remainder is subsequently added.

## Unfiltered form estimate

Let \(\mathcal V_{c,a}\), \(\mathcal V_{f,a}\) be the total-radius weighted upper and lower form spaces, and let \(\mathcal Y_{i,a}=(\mathcal V_{i,-a})^*\). In the complete-coarse instance the upper graph is the complete physical child product; in (4a) it is the retained fine graph. Let \(\mathscr S_a\) be the weighted source Hilbert space. The actual extraction bounds give

$$
\begin{aligned}
p^\sharp&:\mathcal V_{c,a}\longrightarrow\mathscr S_{a+\nu},\\
q^\sharp&:\mathcal V_{f,a}\longrightarrow\mathscr S_{a+\nu},
\end{aligned}
\qquad
\nu=
\begin{cases}
3/2,&\text{geometric discrepancy},\\
2,&\text{original amplitude alone}.
\end{cases}
\tag{7}
$$

Their reflected duals are

$$
p:\mathscr S_a\longrightarrow\mathcal Y_{c,a+\nu},
\qquad
q:\mathscr S_a\longrightarrow\mathcal Y_{f,a+\nu}.
\tag{8}
$$

These statements need no fine energy factor. For (4) they follow from the unfiltered arbitrary-physical-form extraction in the mixed note and the weighted form preservation of the actual \(\mathcal W_e\). For (4a), use \(a^\sharp=\delta^*(U+V)\) and the same weighted form preservation before multiplying by \(c,s\). They do not assert that a source extraction belongs to a fine first derivative graph.

The conic connection has the actual first-form maps

$$
B^*:\mathcal V_{c,a}\longrightarrow\mathcal Y_{f,a+1},
\qquad
B:\mathcal V_{f,a}\longrightarrow\mathcal Y_{c,a+1}.
\tag{9}
$$

Indeed \(U^*\) preserves the admitted product form, \(\nabla\theta=O(r^{-1})\), and \(\Delta\theta=O(r^{-2})\). The derivative remains on the form input. Equation (9) does not differentiate \(p\) or \(q\).

For (5), the same full-fast form maps give

$$
N(z)-1:\mathscr S_a\longrightarrow\mathscr S_{a+2\nu_d},
\qquad \nu_d\ge\frac32,
\tag{10}
$$

at the form level needed here. Use the exact identity
\[
N-1=-d^*(H_{Q_{\mathrm f}}-z+dd^*)^{-1}d,
\]
the two gain-\(\nu_d\) extraction maps, and the weighted full-fast inverse. The sharper energy-filtered estimates of the fast-factorization note remain available, but are not required for (10). The inverse metric preserves the fixed source weights: its identity plus weight-gaining correction gives the usual finite bootstrap from its bounded unweighted inverse, with negative weights supplied by reflection.

Thus \(N-1\) is more decaying than either row in (7). On every fixed finite weight interval all these maps have the existing annular off-diagonal control. Their finite-radius parts have the compactness already proved in the mixed note.

## Full massive inverse

Define the actual lower inverse

$$
\widehat R(z)
=\bigl[D(z)+M_zN(z)M^\sharp(z)\bigr]^{-1}.
\tag{11}
$$

At \(z=e\), its form is

$$
\widehat H
=T_{x,y}+v+M_eN(e)M_e^*\ge0.
\tag{12}
$$

It has a strictly positive gap on the selected fine leaf, including the fixed core. Here is a proof using only the established form maps.

Suppose normalized \(u_n\) had \(\widehat H[u_n]\to0\). Then \(\nabla u_n\to0\), while \(u_n\) remains bounded in \(H^1\). Any weak \(H^1\) limit is a constant distribution and an \(L^2\) vector, hence zero. The actual map
\[
q_e^*:H^1\longrightarrow\mathscr S
\]
is compact by the local extraction/Rellich argument and the decaying tail in the mixed note. Thus \(q_e^*u_n\to0\). Bounded invertibility of \(N(e)^{1/2}\) and (12) also give
\[
C^*u_n+q_e^*u_n\longrightarrow0.
\]
Since \(CC^*=\gamma\), this contradicts \(\|u_n\|=1\). Therefore

$$
\widehat H\ge c\,1,\qquad
\widehat R(e):H^{-1}\longrightarrow H^1
\quad\text{bounded}.
\tag{13}
$$

The form also controls the gradient, so its norm is equivalent to the ordinary fine \(H^1\) norm. This argument neither uses \(q:L^2\to L^2\) nor discards a core eigenvector.

For weighted inversion compare with \(D_m=T_{x,y}+\gamma\):

$$
\widehat H=D_m+E_m,\qquad
E_m:\mathcal V_{f,a}\longrightarrow\mathcal Y_{f,a+\mu},
\qquad
\mu=\min(2,\nu)>0.
\tag{14}
$$

The terms in \(E_m\) are \(v\), \(Cq^*+qC^*+qq^*\), and the exact correction \(M_e(N(e)-1)M_e^*\). Equations (7)–(10) give their displayed form gain, including their fixed core.

For a source \(g\in\mathcal Y_{f,a}\), \(a\ge0\), start from the unweighted inverse and use the exact equation

$$
u=D_m^{-1}(g-E_mu).
\tag{15}
$$

The free massive inverse preserves every fixed polynomial form weight. Equation (15) improves weight zero to \(\min(a,\mu)\), then to \(\min(a,2\mu)\), and so on. Finitely many steps prove

$$
\boxed{
\widehat R(e):\mathcal Y_{f,a}\longrightarrow\mathcal V_{f,a}
\quad\text{for every fixed }a.
}
\tag{16}
$$

Negative weights follow by reflected duality. Uniqueness on a negative weighted space follows by applying (15) to a homogeneous solution until it reaches the unweighted space, where (13) applies. The actual gapped factors in (4)–(5) are norm holomorphic in their stated form maps. The inverse in (16) therefore persists on a sufficiently small complex neighborhood of \(e\), with reflected boundary values. The neighborhood and constants may depend on the fixed core and original angle.

## Exact coarse Schur difference

Eliminate only the lower block (11). The exact coarse Schur form is

$$
S(z)=
A(z)+pNp^\sharp
-(B+pNM^\sharp)\widehat R(B^*+MNp^\sharp).
\tag{17}
$$

The original principal Schur form is \(S_0(z)=A(z)-BR_m(z)B^*\). Direct multiplication gives

$$
\boxed{
\begin{aligned}
S-S_0={}&B(R_m-\widehat R)B^*
-B\widehat R MNp^\sharp
-pNM^\sharp\widehat R B^*\\
&+p\bigl[N-NM^\sharp\widehat R MN\bigr]p^\sharp .
\end{aligned}
}
\tag{18}
$$

Every displayed parameter is \(z\), and every adjoint has its reflected meaning. No commutation of a source coefficient with \(N\), \(R_m\), \(\widehat R\), or a scalar source weight is made.

Let

$$
\Delta_m=MNM^\sharp-CC^*.
\tag{19}
$$

The exact resolvent identity is

$$
R_m-\widehat R=R_m\Delta_m\widehat R.
\tag{20}
$$

The maps in (7)–(10) give \(\Delta_m:\mathcal V_{f,a}\to\mathcal Y_{f,a+\nu}\), with the smaller geometric exponent when both discrepancy parts are present. The four terms in (18) therefore have gains

$$
2+\nu,\qquad 1+\nu,\qquad 1+\nu,\qquad 2\nu,
\tag{21}
$$

respectively. These are compositions of the actual form maps (7)–(9) and the weighted inverse (16), rather than powers assigned to an unqualified operator product.

Consequently,

$$
\boxed{
S(z)-S_0(z):
\mathcal V_{c,a}\longrightarrow
\mathcal Y_{c,a+5/2}
}
\tag{22}
$$

for the complete geometric discrepancy, including its original order-two amplitude. In the \(N=1\) instance this is a complete-coarse form; in the \(M_d^{-1}\) instance it is the corresponding exact retained form after full-fast elimination. If only the amplitude is varied while the geometric part is fixed in the baseline, the additional upper form has gain at least three. Mixed geometric/amplitude products have the stronger sum of their exponents.

The coefficient of a linear amplitude in a massive diagonal block remains of order two. Equation (18) shows why it does not become an order-two opening interaction: it is flanked by two gain-one connection maps in (20). A linear open-to-massive amplitude is paired with one connection map. The open-to-open source square is quadratic.

At \(z=e\), \(D(e)=T_{x,y}+v\ge0\). Therefore
\[
N-NM^*\widehat R(e)MN\ge0
\]
in the source form sense. This positivity is compatible with (18), but no sign is assigned to its separate mixed terms, and positivity is not needed to count the gains in (21).

The full-fast metric in (5) is retained in every line. Its presence adds the more decaying term in (19); it cannot create a missing linear order-two opening term.

## Differential comparison and source

The genuine differential remainder \(\mathcal E_F\) is separate. With its already proved fixed energy factors it has gain \(5/2\). A product in which those factors remain in their proved slots retains that gain under further bounded weighted form compositions with \(\widehat R\). This does not prove a bound for an unfiltered block \(\mathcal E_F\widehat R\), or insert a missing factor between them. Thus the source discrepancy no longer lowers the admitted differential gain in a coarse comparison that has supplied its actual energy-factor placements.

This statement does not extend an energy-filtered estimate to an unfiltered \(F_e\), commute a factor through \(c,s\), or differentiate \(\delta\). The off-energy pieces remain in the separate regular realization from the whole-leaf and Born notes. If a proposed global matching has not supplied those actual energy-factor placements, (22) alone does not supply them.

For inhomogeneous coarse and massive data \((f,g)\), the exact reconstruction is

$$
u_m=\widehat R\bigl(g-(B^*+MNp^\sharp)u_c\bigr),
\qquad
S u_c=f-(B+pNM^\sharp)\widehat Rg.
\tag{23}
$$

These formulas retain every source cross term and every finite border. A border column in the coarse row simply adds its true finite source to the right side of (23).

## Optical pairing

At the real opening, the actual selected kernel has the improved class
\[
u_c\in\mathcal V_{c,-1+\epsilon},
\qquad u_m\in\mathcal V_f,
\qquad \epsilon>0,
\]
from the conic kernel calculation and its discrepancy stability. On this class, the coarse Schur discrepancy (22) has a well-defined real quadratic pairing: it gains strictly more than the two negative endpoint weights. The same is true of the fixed core and every reflected finite block.

In particular the old apparent amplitude endpoint is removed in an actual equation, not by an assumed scalar partition cancellation. Whenever the exact coherent reflected return has its principal selected product \(L_0\), its remaining local source can now use the genuine \(5/2\) bound in (22).

For clarity, suppose that exact return has been realized as

$$
(L_0-E)f+
(\mathcal A_{\rm loc}x)_{\rm o}
-(\mathfrak F^*G^+(E)\mathfrak F x)_{\rm o}=0,
\qquad x=(f,c),
\tag{24}
$$

including its finite row, and with selected relation
\[
f=R_{L_0}^+(E)k,\qquad
k=-(\mathcal A_{\rm loc}x)_{\rm o}
+(\mathfrak F^*G^+(E)\mathfrak F x)_{\rm o}.
\]
The pairing in (24) has the exact two-sign identity

$$
\operatorname{Im}\langle f,k\rangle
=\operatorname{Im}\langle\mathfrak F x,G^+(E)\mathfrak F x\rangle
\ge0,
\qquad
\operatorname{Im}\langle f,k\rangle
=-\operatorname{Im}\langle k,R_{L_0}^+(E)k\rangle
\le0.
\tag{25}
$$

Thus both optical forms vanish. No real pairing with the unbounded kinetic term \(-E\|f\|^2\) is needed. Equation (25) uses the actual Hermitian local form and lower finite row; an unmatched Gram or seam term would remain in it.

The already proved [complete-product radiation-free division](complete-product-radiation-free-division.md), equations (16a)–(16h) and (26a), applies uniformly through every child spectral fiber:

$$
k\in\mathcal Y_A^{\rm out},\quad
\operatorname{Im}\langle k,R_{L_0}^+(E)k\rangle=0
\quad\Longrightarrow\quad
f\in\mathcal V_{A-2}^{\rm out},
\qquad 1<A\le2.
\tag{26}
$$

It retains the full child continuum, zero fibers and positive atoms. There is no new child zero-energy assumption in this step.

With the actual \(5/2\)-gain local and reflected source maps, (26) increases the opening weight by \(1/2\) at each applicable step until it reaches weight zero. The strict regular-reference radiation-free theorem applies as soon as its source has weight greater than one; the initial positive improvement already supplies that strict inequality when a remaining undifferentiated gain-two source is in its regular slot. After the regular response is unweighted, the reflected \(5/2\)-gain equation has its full bootstrap range.

Equations (18)–(22) now provide the formerly missing source-amplitude estimate in this implication. They do not themselves construct (24) on the complete physical atlas. That construction must retain the original physical synthesis, full Gram, every deep product and the connection terms of the complete source partition. If its assembled source still has an explicit unmatched term, that term remains in (24) and its optical pairing; it is not removed by the present massive calculation.

## Remaining physical source

The exact [complementary-source return](su4-complementary-source-return.md) makes the remaining term explicit. For the actual physical whole column,
\[
(H_4-z)D=I(L_{\rm diag}-z)+F,\qquad
L_{\rm int}=L_{\rm diag}+KK^*,
\]
the source in the reflected comparison with \(L_{\rm int}\) is

$$
\Omega=F-IKK^*.
\tag{27}
$$

The massive calculation above controls the complete original source-discrepancy part of (27). It does not cancel a common cutoff commutator in \(F\). Even in the flat exact-section case this commutator is \(I_0([T,c],[T,s])\). Its form gain is one; on an independent product field of weight \(-1+\alpha\), it supplies only source weight \(\alpha\). The known small positive kernel improvement has \(\alpha<1/4\), so that raw source is below the regular-reference LAP range \(t>1/2\), before radiation-free division can be considered.

On an actual complete common fine atlas the coherent column instead obeys

$$
(H_4-z)\sum_pD_pw_p^2
=
\left(\sum_pI_pw_p^2\right)(h-z)
+\sum_pF_pw_p^2
+\sum_p(I_p-I_0)[h,w_p^2].
\tag{28}
$$

Here \(\sum_pw_p^2=1\), so the common \(I_0[h,\sum_pw_p^2]\) cancels exactly. The last displayed source has gain \(3/2+1=5/2\). Equation (28) is applicable on its actual common fine support; it cannot replace the complete \(H_3+T_y\) on a deep child piece by \(e+T_{18}\).

The remaining global task is therefore to realize this coherent cancellation and its exact Gram across the complete physical fine atlas and the complete-child pieces. Once that supplies the actual reflected equation (24), the two optical forms and the complete-product division (25)–(26) close its kernel bootstrap. The surviving raw commutator in (27), if that matching has not been performed, is the explicit term preventing that conclusion.
