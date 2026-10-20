# SU(4) binary cross extraction

Date: 2026-10-20. Batch: 069. Status: the actual complete \(22\) spectator defect has zero exterior extraction against a supported \(31\) dressing; a wider admissible dressing differs by a rapidly decreasing genuine-fast tail. The proof uses the original disjoint physical binary neighborhoods and the actual output cutoff, before any finite-leaf restriction. It does not diagonalize the physical return or the global fast source metric. The unit [entry](../ENTRY.md) was reread in full. These deductions await independent review.

## Original physical separation

The [SU(4) cluster cover](su4-cluster-cover.md), under “Normalized hierarchy,” constructs the normalized two-center strata of types \(31\) and \(22\) as disjoint compact sets and chooses disjoint narrow invariant neighborhoods for them. The nested inner and outer neighborhoods are chosen before the finer \(211\) and regular charts. Thus the actual exterior binary source supports have fixed disjoint padded normalized neighborhoods

$$
\overline{\mathcal U_{31}^{\rm src}}
\subset\mathcal U_{31}^{+},
\qquad
\overline{\mathcal U_{22}^{\rm src}}
\subset\mathcal U_{22}^{+},
\qquad
\mathcal U_{31}^{+}\cap\mathcal U_{22}^{+}=\varnothing.
\tag{1}
$$

The neighborhoods are physical, gauge invariant, and independent of a choice of a common block frame. This is an original support property, not an additional change of the physical partition.

For a quantitative geometric explanation, a unit \(31\) scalar tuple has the form
\[
C_i=v_i\frac{1-4P_1}{\sqrt{12}},
\qquad |v|=1,\quad \operatorname{rank}P_1=1,
\]
and a unit \(22\) scalar tuple has the form
\[
\widetilde C_i=w_i\frac{1-2P_2}{2},
\qquad |w|=1,\quad \operatorname{rank}P_2=2.
\]
Their trace-metric inner product has absolute value at most \(1/\sqrt3\), since \(0\le\operatorname{tr}(P_1P_2)\le1\). Their normalized distance is therefore at least
\[
\sqrt{2-2/\sqrt3}>0.
\]
The small physical normal tubes in (1) preserve a positive separation. No commutativity of the terminal children is needed for this tubular separation.

One must not replace this argument by a low-potential gate. The original channel functions have the form \(\chi_j=D^{-1}\eta_j\beta_j\); an individual channel is not asserted to vanish whenever \(V>c\rho^2\). Here separation follows from the original disjoint binary shape neighborhoods themselves.

## Complete defect keeps its physical support

Use the exact two-pair source of [complete two-pair source transition](su4-complete-two-pair-source-transition.md). With the whole finite matching band,

$$
N=P_1+P_2,\qquad
P_\vee=P_1+P_2-P_1P_2,\qquad
A_{22}=\sqrt\gamma\,I_{22}N^{1/2}.
\tag{2}
$$

The spectator in each singleton-positive sector remains the complete SU(2) Hilbert space. The double-positive sector retains its factor \(\sqrt{2\gamma}\).

After an original source subdivision and the exact neck decomposition, a complementary column has the literal order

$$
A_{22,\mathrm{def}}
=\sqrt\gamma\,I_{22}N^{1/2}P_\vee\eta
(1-P_W)T.
\tag{3}
$$

Here \(P_W=WW^*\) is the actual neck isometry projection and \(T\) denotes any further bounded source-coordinate map on that complementary copy. Several such columns are kept as a row. None of the factors on the right of \(I_{22}\) is commuted through it.

In particular, if a physical multiplier \(\zeta_{22}\) is one near the entire output support of \(I_{22}\), then

$$
A_{22,\mathrm{def}}
=\zeta_{22}A_{22,\mathrm{def}}.
\tag{4}
$$

Nonlocal point projections, the complete spectator, the cutoff \(\eta\), and the source completion do not enlarge this physical output support. Their full source Gram is nevertheless unchanged and remains present.

## Supported complete \(31\) dressing

Let
\[
L_c=H_3+T_y,\qquad I_{31}=J_{31}\chi_{31}
\]
be the actual complete-child column of [deep child return source](su4-deep-child-return-source.md). Its exterior fast projection \(P_{31,\mathrm f}=J_{31}J_{31}^*\) is taken before any restriction of \(H_3\) or a positive SU(2) leaf. Write \(R_{31,\mathrm f}(z)\) for the one gapped exterior fast inverse, and \(b_{31}\) for the actual off-diagonal form source produced by \(I_{31}\).

The physical dressing has the output-cut realization

$$
D_{31}^{\rm sep}(z)
=I_{31}-\theta_{31,\rm out}R_{31,\mathrm f}(z)b_{31}.
\tag{5}
$$

This is the binary construction in [positive threshold resolvent](su4-positive-threshold-resolvent.md), equations (29)–(30), with its complete-child extension. The original support margins allow \(\theta_{31,\rm out}\) to equal one near the entire kernel of \(I_{31}\) and the required source derivatives, and to vanish before the boundary of \(\mathcal U_{31}^{+}\). Its fast factor equals one on the complete fast-vacuum kernel support. Its slow factor is a fiber scalar. Thus it commutes with the outer fast projection and preserves the minimal form domain.

The output cutoff is part of the physical comparison construction. The term
\[
-[H_4,\theta_{31,\rm out}]R_{31,\mathrm f}(z)b_{31}
\]
remains in its exact source identity. No compact support is assigned to the untrimmed fast inverse.

Equations (1), (4), and (5) give the actual cross extraction

$$
\boxed{
A_{22,\mathrm{def}}^*D_{31}^{\rm sep}(z)=0
\quad\text{on the exterior binary pieces}.
}
\tag{6}
$$

The assertion includes the complete complementary spectator column (3); it is not a conclusion about the intersection of vacuum projections at a common scalar base.

Let \(Q_d(z)=1-U_d(z)U^*\) be any admitted dressed finite-leaf complement on the complete \(31\) model graph. It need not be orthogonal and has no asserted gap. Equation (6) immediately implies

$$
\boxed{
A_{22,\mathrm{def}}^*D_{31}^{\rm sep}(z)Q_d(z)=0.
}
\tag{7}
$$

The input to \(Q_d\), or a preceding complete child resolvent, may have propagated outside its original source support. The physical output support in (5) is imposed after that propagation, so no cutoff is moved through that resolvent in (7).

## Wider comparison cut

The conclusion is robust if a previously fixed admissible dressing used a wider output cutoff:

$$
D_{31}^{\rm old}
=I_{31}-\theta_{\rm old}R_{31,\mathrm f}b_{31}.
\tag{8}
$$

Use the separated cutoff in (5) for comparison and retain the exact difference

$$
E_{\rm sep}
=D_{31}^{\rm old}-D_{31}^{\rm sep}
=(\theta_{31,\rm out}-\theta_{\rm old})
R_{31,\mathrm f}b_{31}.
\tag{9}
$$

Both cutoffs equal one near the full original input source and its derivatives. Their difference therefore samples a separated response of the genuine outer fast inverse.

Here is a direct slow-collar estimate. Choose a smooth invariant slow shape function \(h\), zero near the entire slow support of \(b_{31}\) and one on the slow part of the cutoff difference. For any fixed \(N\), use
\[
\varphi=N h\log\langle y\rangle.
\]
This multiplier commutes with \(P_{31,\mathrm f}\), and on a distant annulus
\[
|d\varphi|\le C_N\frac{\log r}{r},\qquad r=\langle y\rangle.
\]
The physical scalar conjugation identity for the fast form loses only \(\tfrac12|d\varphi|^2\), which is absorbed by its \(cr\) gap. Also \(e^\varphi b_{31}=b_{31}\) as a form source. Weighted form inversion consequently gives every prescribed factor \(r^{-N}\) on the separated slow output. Existing fixed-width fast-collar iteration gives the same arbitrary prescribed power for a purely transverse cutoff difference.

Combining this with the complete-input graph bounds and separated radial estimates of the binary construction yields, on each fixed admitted weight interval,

$$
E_{\rm sep}(z):
\mathcal V_{c,b}^{\rm out}\longrightarrow
\mathcal D_{b+N}
\quad\text{for every prescribed finite }N.
\tag{10}
$$

All fixed inner interfaces are retained separately. The source companion is exactly
\[
(H_4-z)E_{\rm sep}
=F_{31}^{\rm old}-F_{31}^{\rm sep}.
\]
The same separated-support argument bounds this companion in the corresponding form dual. Thus (9) is an admissible rapid comparison error, not a change of the physical source \(A\) or its penalty.

Using the actual weighted adjoint of (3), equations (6) and (9) imply

$$
\boxed{
A_{22,\mathrm{def}}^*D_{31}^{\rm old}
=A_{22,\mathrm{def}}^*E_{\rm sep}
:\mathcal V_{c,b}^{\rm out}\longrightarrow X_{22,b+N}.
}
\tag{11}
$$

Composition with \(Q_d\) preserves (11) wherever its stated weighted form map is admitted. This is a genuine estimate before the complete child response is inserted. It requires no bound on the ordinary derivative of that response and no smallness of \(Q_d\).

## Core and full Gram

Any retained physical core contribution is compact in the indicated extraction placement. Indeed \(D_{31}\) maps the complete model form graph into the physical form graph. Multiplication by a fixed physical core cutoff followed by local Rellich is compact into physical \(L^2\); the actual weighted extraction \(A_{22,\mathrm{def}}^*\) is then bounded. The core source itself is not declared finite dimensional.

The estimates therefore remove the specific complete-\(22\)-defect obstruction in the local all-row extraction discussed in [reflected current subtraction](su4-reflected-current-subtraction.md), equations (24)–(26). The shared fine rows still use their actual \(3/2\)-gain comparison, with the original order-two amplitude retained. Bounded source rotations preserve the combined row estimate once all the rows have been included.

This support statement is about the actual local comparison \(D_{31}\). A column reconstructed using the global Feshbach inverse has an additional matrix fast response and does not inherit (6) merely from its row label. Likewise,
\[
A_{22,\mathrm{def}}^*G_A(z)A_{31}
\]
contains physical propagation between its endpoints and is not set to zero by (6).

The global source metric remains
\[
M_d=1+d^*R_{\rm f}d.
\]
Every cross entry of that matrix, its inverse, and the reflected source return is retained. Nothing in (6)–(11) replaces \(M_d\) by a block diagonal matrix, deletes the \(22\) defect column, or changes the original positive penalty.

The separate global issue in \(\Gamma=A^*D_{31}-q_{31}C_3^*\) also remains: outside the physical outer support, its second term persists. The present binary support estimate controls the \(22\) extraction term; it does not by itself give the complete global bound on \(\Gamma Q_d\).
