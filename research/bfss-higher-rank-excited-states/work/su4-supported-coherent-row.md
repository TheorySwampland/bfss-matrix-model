# SU(4) supported coherent row

Date: 2026-10-20. Batch: 067. Status: an exact global supported rotation using the actual auxiliary cut embedding; the precise correction for the original scalar coarse cutoff; and an exact remaining full-child current. The auxiliary cutoff does not obstruct unitarity. Realizing the promoted coarse row from the original physical source, including its outer support and complementary sector, remains a separate obligation. The unit [entry](../ENTRY.md) was reread in full.

## Actual comparison space

Keep the complete coarse product

$$
L_c=H_3+T_y,\qquad
\mathscr H_c=\mathscr H_3\otimes L^2_y.
\tag{1}
$$

On a selected complete positive eigenspace of $H_2$, let
$\mathscr H_f=\mathscr E_e\otimes L^2_{x,y}$ and $h=e+T_{x,y}$.
Every other coarse and fine component remains present. A finite sum of complete positive eigenspaces can be used with its finite energy matrix.

The [whole fine leaf extension](su4-whole-fine-leaf-extension.md), equations (13), (15)–(19), and (19h)–(19j), supplies

$$
U=U_e\chi,\qquad U_d(z)=U_{d,e}(z)\chi=U+V(z),
$$

$$
U^*U=U^*U_d(z)=U_d(\bar z)^*U=\chi^2,\qquad
U^*V(z)=V(\bar z)^*U=0.
\tag{2}
$$

Here $\chi$ is the fixed padded child radial cutoff. It is identically one near the supports of $b=c-1$, $s$, and their derivatives, where $c^2+s^2=1$. These supports satisfy the actual child exterior condition $|x|\ge\delta\langle y\rangle$. Consequently

$$
\chi^2b=b,\qquad \chi^2s=s.
\tag{3}
$$

The full coarse form graph is preserved by the supported compositions in (2). The dressing has the stated first-form-graph bounds; it is not silently promoted to a bounded map on the entire unfiltered Hilbert space.

Let $D_c(z)$ and $D_f(z)$ denote physical comparison columns from the corresponding model form graphs to the parent physical graph. These are comparison maps, not automatically the bounded, spectral-parameter-independent source columns defining the original positive penalty. A unitary rotation of their model variables does not by itself prove a coisometric change of that original penalty.

The identities below first hold on their common graph core at nonreal parameter. No product of boundary resolvents is assigned an action outside its already established source and target spaces.

## Exact supported unitary

Set

$$
A_0=1+UbU^*,\qquad
R_0=
\begin{pmatrix}
A_0&-Us\\
sU^*&c
\end{pmatrix}.
\tag{4}
$$

Although $U$ is globally only a contraction, equations (2)–(3) give

$$
A_0^*=A_0,\qquad
A_0^2=1-Us^2U^*,\qquad
A_0U=Uc,\qquad U^*A_0=cU^*.
\tag{5}
$$

For example $A_0^2=1+U(2b+b\chi^2b)U^*=1-Us^2U^*$. Thus

$$
\boxed{
R_0^{-1}=R_0^*=
\begin{pmatrix}
A_0&Us\\
-sU^*&c
\end{pmatrix}.
}
\tag{6}
$$

The supported form bounds already proved for $U_e,U_e^*$ make both matrices bounded on the complete direct-sum form graph. No polar normalization, inverse of $\chi$, or globally isometric zero extension is needed.

For the promoted comparison row

$$
\mathcal D_0=(D_cA_0,D_fs),
\qquad E=(D_f-D_cU)s,
\tag{7}
$$

one obtains the exact identity

$$
\boxed{
\mathcal D_0R_0=(D_c+EsU^*,Ec).
}
\tag{8}
$$

Only the supported mismatch $E$ is needed; neither $D_cU$ nor a comparison between $D_c$ and $D_f$ has to be declared valid outside that support. No scalar multiplier has been commuted through a comparison column.

When $E=0$, the first coordinate in (8) is exactly $D_c$, before applying the parent Hamiltonian. Thus there is no partition-current contribution from differentiating the two incidence factors separately. This is the legitimate cancellation mechanism. It remains conditional on the actual row being (7), and on an estimate for $E$ in the required spaces.

## Original scalar coarse cutoff

The original coarse row can instead be

$$
\mathcal D_{\mathrm{orig}}=(D_c\widetilde c,D_fs),
\tag{9}
$$

where $\widetilde c$ is the actual scalar cutoff on the **whole** coarse child. Define, without replacing that cutoff,

$$
E_{\mathrm{cut}}=\widetilde c-A_0,\qquad
K_0=\widetilde c\,U-Uc=E_{\mathrm{cut}}U.
\tag{10}
$$

Direct multiplication gives the full identity

$$
\boxed{
\mathcal D_{\mathrm{orig}}R_0
=
\left(
D_c+EsU^*+D_cE_{\mathrm{cut}}A_0,\quad
Ec-D_cK_0s
\right).
}
\tag{11}
$$

This retains a possible failure of the physical cutoff to be a common-center lift. The order-two physical-radius discrepancy discussed in [comparable interface source](su4-comparable-interface-source.md), equations (24)–(29), belongs in $K_0$; it is not assigned a $5/2$ differential gain.

If the common-center lift is exact, so $K_0=0$, then $E_{\mathrm{cut}}A_0=E_{\mathrm{cut}}$ and

$$
\boxed{
\mathcal D_{\mathrm{orig}}R_0
=
\left(
D_c+D_cE_{\mathrm{cut}}+EsU^*,\quad Ec
\right).
}
\tag{12}
$$

Moreover

$$
E_{\mathrm{cut}}
=(\widetilde c-1)(1-UU^*).
\tag{13}
$$

Formula (13) is an operator identity under the exact lift condition. It does not assert that $1-UU^*$ is globally a projection.

On an isometric plateau write $P=UU^*$ and $Q=1-P$. The first row of (12) is

$$
D_c(P+\widetilde cQ)+EsU^*.
\tag{14}
$$

The common fine sector has acquired coefficient one. The entire complementary sector retains its original coefficient $\widetilde c$. Replacing (14) by $D_c+EsU^*$ would remove a real part of the original cutoff.

For the finite-leaf embedding in (2), $Q$ contains the retained child continuum and the other retained leaf components. It is not the full fast complement used to construct the child dressing. Consequently neither $Q$ nor $E_{\mathrm{cut}}$ has a fast gap merely by this finite-leaf rotation.

## Dressed rotation and source metric

Using the asymmetric dressed inclusion avoids replacing its source identity by an ordinary intertwiner. Define

$$
A_d(z)=1+U_d(z)bU^*,\qquad
R_d(z)=
\begin{pmatrix}
A_d(z)&-U_d(z)s\\
sU^*&c
\end{pmatrix}.
\tag{15}
$$

The supported left inverse in (2) gives

$$
\boxed{
R_d(z)^{-1}=
\begin{pmatrix}
A_d(z)&U_d(z)s\\
-sU^*&c
\end{pmatrix}.
}
\tag{16}
$$

This is an exact form-space isomorphism, generally not a unitary. Indeed

$$
\|R_d(z)(0,f)\|^2
=\|f\|^2+\|V(z)sf\|^2
\tag{17}
$$

whenever the displayed vectors lie in the graph domain.

Put $E_d=(D_f-D_cU_d)s$. If the comparison row is simultaneously changed to $(D_cA_d,D_fs)$, then

$$
(D_cA_d,D_fs)R_d=(D_c+E_dsU^*,E_dc).
\tag{18}
$$

If the row remains the undressed one in (7), the exact answer instead is

$$
\boxed{
(D_cA_0,D_fs)R_d
=
\left(
D_c+E_dsU^*-D_cVbcU^*,\quad
E_dc+D_cVbs
\right).
}
\tag{19}
$$

For the original scalar row (9), add
$(D_cE_{\mathrm{cut}}A_d,-D_cE_{\mathrm{cut}}U_ds)$
to the right side of (19).

The corrections in (19) are not optional. Likewise, whenever $R_d$ has additionally been realized as a bounded invertible map on the Hilbert source of a bounded row $J$, its nonunitary source transformation requires the full inverse metric:

$$
JJ^*
=(JR_d)\bigl(R_d^{-1}R_d^{-*}\bigr)(JR_d)^*.
\tag{20}
$$

A reflected analytic form calculation uses the corresponding $\bar z$ placements. The available graph-space isomorphism alone is not that additional Hilbert-source realization. Deleting the metric where the transformation is admissible changes the source Gram. The exact form congruence in [interface fast factorization](su4-interface-fast-factorization.md) retains that information.

Polar normalization of $U_d$ supplies no shortcut under the available graph bounds. Even if additional Hilbert-space hypotheses permitted an isometric normalization $T=U_dq$, $q=(U_d^*U_d)^{-1/2}$, the asymmetric identity
$(L_c-z)U_d=U(h-z)+F_c$
would give

$$
(L_c-z)T-T(h-z)
=F_cq-Vq(h-z)+U[h,q].
\tag{21}
$$

Neither of the last two terms has been proved to have the required $5/2$ source gain. At an actual zero of $\chi$, a global inverse overlap is unavailable in any case. The supported unitary (6) solves the auxiliary cutoff issue directly, without these additional assumptions.

## Exact remaining full-child current

Suppose the actual coarse column has its admitted global source identity

$$
(H_4-z)D_c=I_c(L_c-z)+F_c,
\qquad F_c=F_{c,\mathrm{fast}}+G_{\chi_c},
\tag{22}
$$

where $G_{\chi_c}$ is the original outer conic current from [deep child return source](su4-deep-child-return-source.md). It is separate from the good fast source.

The additional coarse comparison in (12) obeys exactly

$$
(H_4-z)D_cE_{\mathrm{cut}}
=
I_cE_{\mathrm{cut}}(L_c-z)
+\underbrace{F_cE_{\mathrm{cut}}
+I_c[L_c,E_{\mathrm{cut}}]}_{\mathfrak F_{\mathrm{cut}}(z)}.
\tag{23}
$$

Thus the concrete unresolved term after complete-child propagation is

$$
\boxed{
\mathfrak F_{\mathrm{cut}}(z)(L_c-z)^{-1}C_3,
}
\tag{24}
$$

with every actual cutoff and the complete child source $C_3$ in the indicated order. When $K_0\ne0$, the second term of (11) adds its own actual source-discrepancy contribution.

The source-range estimate for $E_{\mathrm{cut}}C_3$ alone does not bound (24). The exact distinction is

$$
[L_c,E_{\mathrm{cut}}](L_c-z)^{-1}C_3
=
(L_c-z)E_{\mathrm{cut}}(L_c-z)^{-1}C_3
-E_{\mathrm{cut}}C_3.
\tag{25}
$$

The propagated complete-child response in the first term can leave the original fine source range. No finite-leaf projection or source support is assigned to that response.

There is another legitimate route: construct a promoted pair $(D_{\mathrm{pr}},I_{\mathrm{pr}})$ with a genuinely good source, and keep the original penalty discrepancy
$\Delta_{\mathrm{src}}=Aq-I_{\mathrm{pr}}C_3$.
The exact source-discrepancy return identity then retains $\Delta_{\mathrm{src}}$ undifferentiated. That route requires both the promoted column's physical support construction and the correct estimate for this actual source discrepancy. Equation (8) supplies neither automatically.

## Genuine fast correction

On a comparable collar, the full fast projection must be taken **before** finite-leaf restriction. With $P_{\mathrm f}=JJ^*$ and $Q_{\mathrm f}=1-P_{\mathrm f}$, the source inventory in [inherited penalty comparison](su4-inherited-penalty-comparison.md) has one surviving same-leaf term; incompatible leaves and the fixed child probe have their retained tails. Thus a source discrepancy of the form
$(1-\widetilde c)Q_{\mathrm f}C_3$
can be treated through the genuine fast sector when its actual cutoff and graph estimates have been established.

The exact fast Schur calculation retains the full source metric. After the kinetic triangular factorization, let $d$ be the actual fast source column, $a_z$ the actual retained column, and $D_Q(z)$ the genuinely gapped fast form. Eliminating the full block $D_Q+dd^*$ gives

$$
S_{\mathrm{ret}}(z)
+a_z\bigl(1+d^*D_Q(z)^{-1}d\bigr)^{-1}a_{\bar z}^*.
\tag{26}
$$

In particular

$$
\bigl(1+d^*D_Q^{-1}d\bigr)^{-1}-1
=-d^*(D_Q+dd^*)^{-1}d.
\tag{27}
$$

The known $3/2$ source discrepancy and one fast inverse can improve the resulting quadratic and mixed forms, in their established filtered slots. Formula (27) never justifies deleting an unweighted complementary coordinate or treating the finite-leaf complement as fast. Every cross Gram remains in (26).

To use this mechanism in the present global assembly, one still has to identify the original discrepancy with such an actual $Q_{\mathrm f}$ column, retain its source metric, and account for its remaining retained part. A bound on $Q_{\mathrm f}C_3$ on the source range is not itself a bound on $Q_{\mathrm f}(L_c-z)^{-1}C_3$.

## Outer support

The whole-fine construction extends the **inner** comparison into the abstract complete product $H_3+T_y$ wherever $|x|\ge\delta\langle y\rangle$. It explicitly does not extend the physical outer $31$ embedding to the far fine plateau or through an outer collision.

One may keep an actual globally cut outer $D_c$, which vanishes where that outer channel is unavailable. Then (8) remains an exact formula for the supported comparison maps, but its source still contains the original cut current in (22). Alternatively a promoted global $D_cA_0$ needs a concrete physical extension or a retained complement term. An inner polar lift cannot supply that missing outer geometry.

The present deduction therefore closes the exact supported rotation and identifies the precise scalar-cutoff and dressing corrections. The remaining global question is the actual physical realization and control of (24), or a source-preserving promoted construction that replaces it by an admitted undifferentiated source discrepancy. No free comparator or complete-child spectral truncation has been substituted.
