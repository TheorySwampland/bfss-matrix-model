# SU(3) filtered fast bootstrap

Date: 2026-10-22. Batch: 074. Status: a fixed smooth physical energy filter gives three halves of a spatial power for the actual full-fast component, together with one power in its charge graph. The estimate holds for both the original child and the unchanged positive penalty reference. It also improves the intrinsic low-opening overlap to five halves without a cutoff on the opening momentum. It is an actual supported operator estimate, not an eigenfunction reconstruction. The unit [entry](../ENTRY.md) was reread in full. These deductions await independent review.

## Supported realization

Write \(H=H_3=q^2\), \(\rho=\langle X_3\rangle\), and use the weighted Hilbert, charge-graph and dual spaces
\[
\mathcal H_a=L^2_a,\qquad
\mathcal D_a=\{u:\rho^au\in D(q)\},\qquad
\mathcal Y_a=(\mathcal D_{-a})^*.
\]
In a padded proper tube let \(J\) be the intrinsic complete-child fast section, including its exact density and normalized compact fast profile. Put
\[
P_{\mathrm f}=JJ^*,\qquad Q_{\mathrm f}=1-P_{\mathrm f}.
\]
These are the full fast projections, before any positive child point restriction. Let \(r=\langle x\rangle\) be the retained center radius.

Use the same supported cutoff \(\kappa\) as in [fast overlap gain](positive-threshold-fast-overlap-gain.md), equations (2)–(5). It has its fixed smooth inner recut and vanishes before the artificial tube boundary. Its slow factors commute with \(P_{\mathrm f}\); its fast factor is one on the entire kernel of \(P_{\mathrm f}\), so
\[
[\kappa,P_{\mathrm f}]=[r^a,P_{\mathrm f}]=0.
\]
The physical radius and \(r\) are comparable on its support. Nested enlarged cutoffs use the same section.

The derivative of \(\kappa\) has three types. Slow relative and exterior radial derivatives are \(O(r^{-1})\). A fixed fast derivative is supported at a fixed positive normal distance from the scalar stratum, where the actual external coercivity gives \(V_{\mathrm{bos}}\ge c\rho^2\). The inner derivative has bounded physical support. These pieces stay in every current below.

Choose one fixed real \(z_*\) below the large exterior fast gap. The single minimal-form inverse is

$$
R_{\mathrm f}=(D_{\mathrm f}-z_*)^{-1}.
\tag{1}
$$

All weighted estimates use this one inverse and its established radial off-diagonal bounds.

## Complementary equation

For \(u\) with \(u,Hu\in\mathcal D_a\), define
\[
f=J^*\kappa u,\qquad g=Q_{\mathrm f}\kappa u.
\]
The supported fields belong to the minimal tube form domain. Let \(b_{\mathrm{full}}=Q_{\mathrm f}HJ\) have its closed form meaning on the complete retained graph. The exact equation is

$$
\boxed{
(D_{\mathrm f}-z_*)g
 =Q_{\mathrm f}\kappa(H-z_*)u
 -b_{\mathrm{full}}f+Q_{\mathrm f}[H,\kappa]u.
}
\tag{2}
$$

It follows by writing \(\kappa u=Jf+g\) and applying \(Q_{\mathrm f}\) to \((H-z_*)\kappa u\). In particular, no equation \(Hu=Eu\) is assumed.

The half-power estimate proved in [fast overlap gain](positive-threshold-fast-overlap-gain.md), equation (5), applied to \((H-z_*)u\), gives
\[
Q_{\mathrm f}\kappa(H-z_*)u\in L^2_{a+1/2}(\Omega).
\]
The gapped inverse has the actual maps

$$
R_{\mathrm f}:L^2_b(\Omega)
\longrightarrow L^2_{b+1}(\Omega)\cap\mathcal D^{\mathrm f}_{b+1/2},
\qquad
R_{\mathrm f}:\mathcal Y^{\mathrm f}_b
\longrightarrow L^2_{b+1/2}(\Omega)\cap\mathcal D^{\mathrm f}_b.
\tag{3}
$$

Here \(\mathcal D^{\mathrm f}\) is the physical charge graph restricted to the full fast complement. These are the weighted versions of the gap and form inverse, not an inverse on a finite-leaf complement.

The original extraction bounds \(f\) in its complete retained graph with weight \(a\). The unrestricted charge blocks of [continuous source map](su3-continuous-source-map.md), equations (5)–(6), imply

$$
R_{\mathrm f}b_{\mathrm{full}}:
\mathcal D^{\mathrm{ret}}_a
\longrightarrow L^2_{a+3/2}(\Omega)\cap\mathcal D^{\mathrm f}_{a+1}.
\tag{4}
$$

One can check the powers directly against \(v=R_{\mathrm f}\zeta\). The extracted fast charge has size
\[
\|J^*qv\|\le C(r^{-3/2}\|qv\|+r^{-1}\|v\|),
\]
while the retained-to-fast charge has size
\[
\|Q_{\mathrm f}qJf\|
\le C(r^{-3/2}\|S_{\mathrm{ret}}f\|+r^{-1}\|f\|).
\]
Using \(\|v\|=O(r^{-1})\|\zeta\|\) and \(\|qv\|=O(r^{-1/2})\|\zeta\|\) gives the Hilbert power \(3/2\); testing with the form-normalized inverse gives the graph power one. This calculation retains all child types and all center momenta.

## Actual cutoff current

Put \(c=[q,\kappa]\). The exact form identity is
\[
[H,\kappa]u=q(cu)+cqu.
\]
For the slow derivative part, \(|c|\le Cr^{-1}\) immediately gives
\[
cu,\ cqu\in\mathcal H_{a+1}
\]
with norm controlled by \(\|u\|_{\mathcal D_a}\).

For the fixed-fast derivative part, use a larger coercive collar. The bounded-gradient coercive localization in [fixed-rank cluster cover](fixed-rank-cluster-cover.md), and its explicit charge proof in [cluster cover](su4-cluster-cover.md), equations (28)–(29), gives
\[
\|\rho\,v\|_{\text{smaller collar}}\le C\|v\|_{D(q)}.
\]
Apply it to the weighted versions of both \(v=u\) and \(v=qu\). The latter is admissible because \(q(qu)=Hu\). Scalar weight product rules retain the same bound at each fixed weight. Thus this part also puts \(cu\) and \(cqu\) in \(\mathcal H_{a+1}\). The fixed inner collar has all these weights with its actual finite constants.

Since \(q:\mathcal H_b\to\mathcal Y_b\) is bounded in its distributional placement, this proves

$$
\boxed{
[H,\kappa]u\in\mathcal Y_{a+1},
\qquad
\|[H,\kappa]u\|_{\mathcal Y_{a+1}}
\le C_a\bigl(\|u\|_{\mathcal D_a}+\|Hu\|_{\mathcal D_a}\bigr).
}
\tag{5}
$$

No separate unweighted bosonic kinetic estimate is used outside the coercive derivative collar. The full-fast projection is bounded on the form and dual spaces, so (3) applies to the last term of (2).

Combining (2)–(5) yields

$$
\boxed{
\|Q_{\mathrm f}\kappa u\|_{L^2_{a+3/2}}
+\|Q_{\mathrm f}\kappa u\|_{\mathcal D^{\mathrm f}_{a+1}}
\le C_a\bigl(\|u\|_{\mathcal D_a}+\|Hu\|_{\mathcal D_a}\bigr).
}
\tag{6}
$$

Ambient weighted graph norms and the tube norms agree on the supported output, with bounded scalar weight product rules. Compatible annular summation and the single inverse's separated-annulus estimates give the displayed global maps.

## Fixed physical spectral filter

Let \(\chi\in C_c^\infty(\mathbb R)\) be fixed. The actual weighted spectral calculus for \(H=q^2\) gives
\[
\chi(H),\ H\chi(H):\mathcal H_a\longrightarrow\mathcal D_a.
\]
Consequently (6) proves

$$
\boxed{
Q_{\mathrm f}\kappa\chi(H):
\mathcal H_a\longrightarrow
L^2_{a+3/2}(\Omega)\cap\mathcal D^{\mathrm f}_{a+1}.
}
\tag{7}
$$

The same conclusion holds for the unchanged penalty reference \(h=H+V\), \(V=C_3C_3^*\):

$$
\boxed{
Q_{\mathrm f}\kappa\chi(h):
\mathcal H_a\longrightarrow
L^2_{a+3/2}(\Omega)\cap\mathcal D^{\mathrm f}_{a+1}.
}
\tag{8}
$$

Here the actual cut extraction maps \(\mathcal D_a\) to the full opening \(H^1_a\) graph and the reconstruction maps that graph back to \(\mathcal D_a\). The finite probe has the required graph moments. Hence \(V:\mathcal D_a\to\mathcal D_a\) is bounded, with all original source rows present. The reference's weighted spectral calculus gives \(\chi(h),h\chi(h):\mathcal H_a\to\mathcal D_a\); therefore
\[
H\chi(h)=h\chi(h)-V\chi(h)
\]
has the graph bound required in (6). This uses a fixed smooth filter. No uniform weighted constant for a shrinking filter is asserted.

## Improved intrinsic opening overlap

Reflection of the Hilbert part of (7), followed by a slightly larger smooth energy factor, gives

$$
\chi(H)\kappa Q_{\mathrm f}:
L^2_a(\Omega)\longrightarrow\mathcal D_{a+3/2}.
\tag{9}
$$

For the graph upgrade, choose \(\widetilde\chi=1\) on \(\operatorname{supp}\chi\) and use \(\widetilde\chi(H)\chi(H)=\chi(H)\). Smooth weighted functional calculus maps the reflected Hilbert output into its first charge graph. This does not assign a \(3/2\) gain to an unfiltered resolvent.

Let \(I\) be the intrinsic normalized positive-band opening and \(V_*\) its actual fast correction. Its pre-cut inverse response has the old \(H^1_a\to L^2_{a+3/2}\) estimate. Equation (9) consequently gives
\[
\chi(H)V_*:H^1_a\longrightarrow\mathcal D_{a+3}.
\]

Take a fixed \(\vartheta\) below the least positive opening energy, and choose \(\chi=1\) on \(\operatorname{supp}\vartheta\), with support still below that energy. The exact almost-analytic formula from [low-energy penalty overlap](positive-threshold-low-energy-penalty-overlap.md), equation (14), can be multiplied on the left by \(\chi(H)\). Since it commutes with the physical resolvent, its literal form is

$$
\vartheta(H)I
=\mathfrak A_\vartheta\!\left[
R(z)\chi(H)\bigl((z-z_*)V_*-E_*\bigr)R_k(z)
\right].
\tag{10}
$$

The filtered \(V_*\) term now has three powers, while the original \(E_*\) has its established \(5/2\) form-dual gain. The massive factor \(R_k(z)\Lambda:L^2_a\to H^1_a\) retains all opening momenta. The physical off-real resolvent preserves every fixed weighted form scale with a finite polynomial imaginary-part loss. Choosing a sufficiently high almost-analytic order proves

$$
\boxed{
\vartheta(H)I\Lambda:
L^2_a\longrightarrow\mathcal D_{a+5/2}.
}
\tag{11}
$$

This is an improvement for the intrinsic opening. An individual original physical source row still has the actual order-two discrepancy of [original opening cut overlap](su3-original-opening-cut-overlap.md). It is not promoted to \(5/2\) by (11). Its coherent physical penalty and any further zero-inverse consequence require their own exact original-source calculation.
