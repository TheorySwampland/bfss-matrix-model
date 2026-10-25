# SU(4) ground and unrestricted child return

Date: 2026-10-25. Batch: 104. Status: a strict asymmetric outer source weight gives an operator-norm continuous selected return for a complete nonnegative child plus nine free coordinates, through every outer zero-energy threshold. The result keeps the full child form and all child spectral branches. It applies to the genuine \(22\) ground times unrestricted-child source, including a moving complementary source slot, whenever the literal ground-current source has the stated positive weight. The source gain itself is a separate physical-current estimate. The unit [entry](../ENTRY.md) was read fully; the current status and next step 5 were consulted.

The input is the complete critical asymmetric estimate of [asymmetric product source return](su4-asymmetric-product-source-return.md), equations (4), (6), (11)–(12) and (16). The new point is that a strict source-weight margin gives norm continuity before any compact child source is inserted. This removes the need to restrict the remaining child to a low spectral band. It does not supply a threshold trace for \(H_3\).

## Selected return

Let \(A\ge0\) be a fixed self-adjoint operator on a physical child Hilbert space, with arbitrary spectral type and multiplicity. Put

\[
K=A+T_Y,\qquad T_Y=-\tfrac12\Delta_Y,
\qquad Y\in\mathbb R^9,\qquad m=\langle Y\rangle.
\tag{1}
\]

The same proof works after a fixed positive center-mass change. Use the full product form and its physical-pivot dual:

\[
\begin{aligned}
\mathcal V_s^{\rm out}
&=\{v:m^sv\in D((1+K)^{1/2})\},\\
\|v\|_{\mathcal V_s^{\rm out}}^2
&=\|m^sv\|^2+\|A^{1/2}m^sv\|^2
+\tfrac12\|\nabla_Y(m^sv)\|^2,\\
\mathcal Y_s^{\rm out}&=(\mathcal V_{-s}^{\rm out})^*.
\end{aligned}
\tag{2}
\]

Fix a compact real interval \(I\), a finite strip height, and one selected side. For

\[
\boxed{
\tfrac12<t<1,\qquad \sigma>2-t,
}
\tag{3}
\]

the actual nonreal resolvent extends to

\[
\boxed{
R_K^\pm(z):\mathcal Y_\sigma^{\rm out}
\longrightarrow\mathcal V_{-t}^{\rm out},
\quad\text{uniformly bounded and operator-norm continuous}
}
\tag{4}
\]

on the corresponding closed strip over \(I\). The bound and continuity modulus can be chosen independently of \(A\), its spectral type and its multiplicity. Every fiber with child energy equal to the real parent energy is included. In particular, zero outer kinetic energy is not removed from (4).

Its exact physical-pivot adjoint is
\[
R_K^\mp(\bar z):\mathcal Y_t^{\rm out}
\longrightarrow\mathcal V_{-\sigma}^{\rm out},
\]
with the same continuity statement and the selected side exchanged. The source and observation endpoints are not interchanged without this adjunction.

At the endpoint \(\sigma=2-t\), the established critical theorem still gives a bounded strongly continuous selected family. The norm-continuity conclusion here uses the strict inequality in (3). Compactness of (4) is not asserted.

For the actual physical child charge \(D\), \(A=D^2\), the child term in (2) is exactly \(\|Dm^sv\|^2\). Thus (4) includes both form endpoints, not only a weighted Hilbert sandwich.

## Outer source truncation

Set \(a=2-t\), so \(1<a<3/2\). The critical theorem gives

\[
\|R_K^\pm(z)\|_{\mathcal Y_a^{\rm out}\to\mathcal V_{-t}^{\rm out}}
\le C.
\tag{5}
\]

The source embedding \(\mathcal Y_\sigma^{\rm out}\subset\mathcal Y_a^{\rm out}\) proves the uniform bound in (4).

Let \(\chi_M(Y)\) be one smooth outer cutoff, equal to one on \(m\le M\) and zero on \(m\ge2M\). The physical form product rule gives

\[
\|(1-\chi_M)F\|_{\mathcal Y_a^{\rm out}}
\le C M^{a-\sigma}\|F\|_{\mathcal Y_\sigma^{\rm out}}.
\tag{6}
\]

Indeed, by duality it is enough to multiply a test in \(\mathcal V_{-a}^{\rm out}\) by \(1-\chi_M\) and measure it in \(\mathcal V_{-\sigma}^{\rm out}\). After conjugating the weight, the multiplier is \(m^{a-\sigma}(1-\chi_M)\); its size and bounded first derivative are \(O(M^{a-\sigma})\). It commutes with the child form. The derivative of \(\chi_M\) is part of this estimate.

Consequently, uniformly for two selected parameters,
\[
\|(R_K^\pm(z)-R_K^\pm(w))(1-\chi_M)\|
_{\mathcal Y_\sigma^{\rm out}\to\mathcal V_{-t}^{\rm out}}
\le C M^{a-\sigma}.
\]
This is an operator-norm approximation by a bounded outer source region. No child compactness or physical child-position cutoff has been used.

## Free threshold continuity

First take \(A=0\), and write \(R_T(\zeta)=(T_Y-\zeta)^{-1}\). The established compact-source zero estimate is

\[
R_T(0)\chi_M:\mathcal Y_a^{\rm out}\longrightarrow L_a^2,
\qquad
\|(R_T^\pm(\zeta)-R_T(0))\chi_M\|
_{\mathcal Y_a^{\rm out}\to\mathcal V_{-t}^{\rm out}}
\le C_M|\zeta|.
\tag{7}
\]

Its dimension requirement is satisfied in dimension nine: the Newton tail of a compact form source has the required \(L_a^2\) moment because \(a<3/2<(9-4)/2\). The second estimate is the actual resolvent identity applied to the first map and (5). The form-source contact term and both derivative endpoints are already included in that input.

At a fixed positive free energy \(e\), split the free momentum into a smooth part supported away from zero and a low part with \(T_Y<e/2\). On a sufficiently small neighborhood of \(e\), the first part has the norm-continuous strict free form LAP of the cited equation (16); the second is a genuine spectral-gap map. At a negative free energy, the whole free inverse has a gap. Thus \(R_T^\pm(\zeta)\chi_M\) is norm continuous on every compact subset of either closed free half-plane, including \(\zeta=0\).

Combining this fact with (6), and then letting \(M\to\infty\), proves

\[
R_T^\pm(\zeta):\mathcal Y_\sigma^{\rm out}
\longrightarrow\mathcal V_{-t}^{\rm out}
\quad\text{norm continuous on each closed half-plane locally.}
\tag{8}
\]

In detail, first choose \(M\) so that the two source tails are small, and then choose \(|\zeta-\omega|\) small for the fixed truncated-source map. A compact free parameter set gives a uniform modulus by uniform continuity. Tensoring with an arbitrary Hilbert multiplicity leaves that modulus unchanged.

This proof uses only a spatial cutoff on the source of the free inverse. It does not move a physical child cut or a moving spectral cap through any resolvent.

## Unrestricted child

Resolve the actual spectrum of \(A\), keeping its physical multiplicity space. The fiber inverse is precisely
\[
(T_Y+\lambda-z)^{-1}=R_T(z-\lambda),\qquad \lambda\ge0.
\]
Outer weights commute with this resolution. The fiber form norm in (2) is the free form norm with mass \(1+\lambda\).

Choose \(L>2(1+\sup I)\), increased if necessary to be positive. On \(0\le\lambda\le L\), this fiber form and its dual are uniformly equivalent to the free mass-one form and its dual. The shifted parameter \(z-\lambda\) lies in one fixed compact free strip. Equation (8) therefore supplies a common norm-continuity modulus for every bounded-energy child fiber, including every \(\lambda=\operatorname{Re}z\). Taking the essential supremum in the direct integral proves the same assertion on \(\mathbf1_{[0,L]}(A)\).

On the remaining physical subspace, \(K\ge L\). With \(\mathcal V_0=D((1+K)^{1/2})\), the full unweighted form resolvent difference satisfies

\[
\begin{aligned}
&\|\mathbf1_{(L,\infty)}(A)(R_K(z)-R_K(w))\|
_{\mathcal V_0^*\to\mathcal V_0}\\
&\qquad\le |z-w|\sup_{\mu\ge L}
\frac{1+\mu}{|\mu-z|\,|\mu-w|}
\le C_L|z-w|.
\end{aligned}
\tag{9}
\]

One may take \(C_L\le C/L\) with the above choice of \(L\). This is a two-form-endpoint gap estimate: the factor \(1+\mu\) includes the entire child and outer form energy. The embeddings
\(\mathcal Y_\sigma^{\rm out}\subset\mathcal V_0^*\) and
\(\mathcal V_0\subset\mathcal V_{-t}^{\rm out}\) preserve (9), with constants independent of the child. The high child subspace is retained; it is not discarded as inaccessible.

The bounded-energy direct integral and (9) prove the norm-continuity assertion in (4). This also gives its selected interpretation: on nonreal parameters it is the original full form resolvent, and its boundary extension is the unique operator-norm limit on the specified positive source space.

## Physical ground sector

Return to the genuine two-child product

\[
\begin{gathered}
K_{22}=H_1+H_2+T_Y,\qquad H_i=D_i^2,\qquad Y\in\mathbb R^9,\\
G_i=\mathbf1_{\{0\}}(H_i),\qquad
\mathcal A_{22}v=(v,D_1v,D_2v,p_Yv).
\end{gathered}
\tag{10}
\]

All tensor, gauge and Clifford multiplicities are physical. The subscripts distinguish the two actual SU(2) children. No ground existence, uniqueness or rank assumption is needed for the following map; if \(G_1=0\), its sector is zero.

The projection \(G_1\) is bounded in every outer form and dual form, and \(D_1G_1=0\). Its reducing range carries exactly the product
\(H_2+T_Y\), with the first ground space as a multiplicity. Hence (4) proves

\[
\boxed{
R_{22}^\pm(z)G_1:
\mathcal Y_\sigma^{22,\rm out}
\longrightarrow\mathcal V_{-t}^{22,\rm out},
\quad \sigma>2-t,\quad\tfrac12<t<1,
}
\tag{11}
\]

boundedly and in operator norm continuously through every child threshold. The second child remains unrestricted: its ground, all positive atoms, its full continuum, and its arbitrarily high energy are present. In particular the free outer threshold at a positive second-child atom or continuum energy equal to \(\operatorname{Re}z\) is covered by (7)–(9), rather than by a positive outer-energy separation.

The exchanged statement with \(G_2\) is identical. This result is distinct from the two-low-child response in [shrinking child band gain](su4-shrinking-child-band-gain.md), equation (19), whose positive free-energy separation used both low caps.

## Moving complement slot

Let \(\pi_R(Y)\) be a fixed smooth bounded-overlap outer partition with \(\sum_R\pi_R=1\), \(R=2^n\), and \(|\nabla\pi_R|\le C/R\). Keep the actual second-child complement from the source decomposition:

\[
\begin{gathered}
C_{2,R}=(1-G_2)\bigl(1-\chi(H_2/(\varepsilon_{2,0}R^{-2\nu_2}))\bigr),\\
\mathcal C_2^{\rm src}(Y)=\sum_R\pi_R(Y)C_{2,R},\\
F_{GC}=\sum_RG_1C_{2,R}\pi_RF
=\mathcal C_2^{\rm src}G_1F.
\end{gathered}
\tag{12}
\]

Here \(F\) is a literal source, for example the complete ordered intermediate current before projection. Equation (12) places each cap after its original physical current and before the resolvent. It does not cap the field before forming that current.

The operator-valued multiplier \(\mathcal C_2^{\rm src}\) has bounded norm, outer derivative \(O(m^{-1})\), and commutes with both child charges on their form domains. Therefore it is bounded on every fixed outer form and dual form. This follows directly from
\(p_Y\mathcal C_2^{\rm src}v=\mathcal C_2^{\rm src}p_Yv-i(\nabla_Y\mathcal C_2^{\rm src})v\).
No low-energy property of \(C_{2,R}\) is used; indeed it includes all the higher second-child energies.

If the actual ground-current estimate supplies
\[
\|G_1F\|_{\mathcal Y_\sigma^{22,\rm out}}\le CN
\quad\text{for some}\quad\sigma>2-t,
\]
then (11)–(12) give the genuine uncapped-complement return

\[
\boxed{
\left\|R_{22}^\pm(z)
\sum_RG_1C_{2,R}\pi_RF\right\|
_{\mathcal V_{-t}^{22,\rm out}}
\le CN.
}
\tag{13}
\]

The same conclusion follows directly from a supported graph-dual coefficient estimate for the projected annular sources: every constant \(C_{2,R}\) commutes with \(D_1,D_2,p_Y\) and is bounded on each coefficient. The projection can destroy child support, but it preserves the outer annular support, which is the weight used here. The \(D_1\) source coefficient vanishes after \(G_1D_1=0\); all other coefficients and their zeroth-order product-rule companions remain.

A smooth moving complement
\(C_2(Y)=(1-G_2)(1-\chi(H_2/(\varepsilon_{2,0}m^{-2\nu_2})))\)
is likewise bounded on the same source space: its first outer derivative is a bounded spectral profile times \(m^{-1}\). It can replace the source multiplier in (12) when that is the literal source slot. If it is instead applied to the field, its exact equation has the additional term
\[
(K_{22}-z)G_1C_2a_{22}
=G_1C_2S_{22}+G_1[T_Y,C_2]a_{22}.
\]
The latter is a separate source. Equation (13) estimates it only if its own positive-source condition is established; it is not removed by source boundedness.

## Actual joined source

The source placement remains that of the original row equation:

\[
\begin{gathered}
(H_4-z)u=F_{\rm phys}=Ar_a+I_{\rm phys}r_s,\\
r_a=M_d^{-1}(\xi-j^\sharp f),
\qquad r_s=\mathcal S_Af-jM_d^{-1}\xi,\\
(K_{22}-z)a_{22}=S_{22}
=J_{22}^*\chi_{22}F_{\rm phys}-\Delta_{22}a_{22}
-\mathcal M_{22}^*g_{22}+J_{22}^*[H_4,\chi_{22}]u.
\end{gathered}
\tag{14}
\]

For the two-child interior cut \(\Theta\), the complete opposite currents are \(\mathcal J_{22}a_{22}\) and \(-\mathcal J_{22}a_{22}\), with \(\mathcal J_{22}=[K_{22},\Theta]\). Applying the same original partition and the same \(G_1C_{2,R}\) source factor retains both companions and their exact source cancellation. Every mixed outer derivative and zeroth-order part of the complete current remains in \(F\) of (12). This statement does not replace either complete row equation by an independent source equation.

All proper/probe columns, full \(M_d\), cut Grams, old residuals, original gates and physical common-refinement transports remain in (14) and in the source which is actually estimated. An original reducing child projection can stay in its adjacent spectral slot; no physical cut is commuted through it. Norm continuity of a bounded actual source operator into the space in (3) gives norm continuity of its return by (4). Strong source convergence gives strong regular output convergence; weak source convergence gives weak regular output convergence. A stronger conclusion from weak convergence requires an independently proved compact source map.

## Scope

The new result is the complete threshold-uniform map (4), its physical mixed ground application (11), and the actual moving-complement source return (13). For example, \(t=4/5\) requires a ground-source exponent strictly greater than \(6/5\); source weight merely greater than \(1/2\) does not suffice for this unrestricted child return.

The positive source exponent must come from the literal projected current, with its support, derivative and tail estimates. The present argument supplies the selected inverse once that source is proved. It does not assign this weight to \(G_1S_{22}\) in full, to an arbitrary critical field, or to every moving-cap commutator. It does not control the sector with neither a ground nor an established low-band source gain, and it does not settle the complete \(31\) equation or the global interface.
