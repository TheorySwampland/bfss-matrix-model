# SU(3) numerical physical capture

Date: 2026-10-23. Batch: 079. Status: a fully numerical assembly of the actual physical core inequality, including the whole projection current, direct regular full graph, refined physical fast gate, and actual core-source feedback. The new deduction awaits independent review. The research [entry](../ENTRY.md) was read fully. This note keeps the complete physical SU(2) child and the complete charge orbit; it makes no child spectral assumption.

The scalar mass margin and current identity are the established [degree-four physical core current](degree-four-physical-core-current.md), with \(\gamma=11/4\). The numerical operator inputs are the [binary eigenstate bulk](su3-numerical-eigenstate-bulk.md), [regular charge graph](su3-numerical-regular-charge-graph.md), [projection transition and common-row current](su3-numerical-projection-transition-current.md), [compact binary charge lift](su3-numerical-compact-charge-lift.md), [complete dyadic extension](su2-numerical-dyadic-extension.md), and the [physical core-input budget](su3-numerical-inner-core-budget.md). The exact physical partition remains the [batch-078 cover](su3-numerical-physical-cover.md); its denominator is not changed or recomputed here.

## Fixed constant

Put
\[
P_M=1+M,\qquad c_*=2^{-200},\qquad
C_M=(8(M+29)+2)e^{4(M+29)/5},\qquad
K_M=2^{6000}P_M^4.
\tag{1}
\]
The physical onset and selected capture radius are
\[
R_{\rm ad}(M)=2^{800}P_M,
\qquad R_*(M)=2^{6010}P_M^4.
\tag{2}
\]
The large powers deliberately allow every displayed local constant, scale comparison, finite incidence count, and current absorption. The derivation below records those inclusions; the powers are not substitutes for an unspecified operator bound.

Let \(\bar\rho=(1+|X|^2)^{1/2}\), let \(\zeta_I\) be the complete normalized-charge orbit of an energy-\(E\) state, \(0<E\le M\), and put \(\mathsf G=\sum_I\|\zeta_I\|^2\). Let \(\sigma_R\) be a real physical radial cutoff with
\[
\sigma_R=1\text{ on }\bar\rho\le8R,\qquad
\sigma_R=0\text{ on }\bar\rho\ge16R,\qquad
0\le\sigma_R\le1,\qquad |D\sigma_R|\le1/R.
\tag{3}
\]
For instance use the explicit flat profile from the cover over this width. Denote \(\mathsf C_R=\sum_I\|\mathbf1_{\bar\rho\le16R}\zeta_I\|^2\). The smooth \(\sigma_R\) is used only for input padding; its derivative-annulus mass is bounded by this physical ball observation.

The resulting fully numerical physical inequality is
\[
\frac{11}{4}\sum_I\|\mathbf1_{\bar\rho>8R}\zeta_I\|^2
\le\left(\frac{K_M}{R}+K_MC_MR^4e^{-c_*R/5}\right)\mathsf G
+K_MR^2\mathsf C_R,
\qquad R\ge R_{\rm ad}(M).
\tag{4}
\]
All coefficients are independent of the lower positive energy endpoint. No positivity gap for the retained SU(2) Hamiltonian is used.

## Physical refinement and exceptional set

Keep the three exterior normalized weights of the existing physical cover. Insert an additional physical radial pair at radius \(R\), using
\(\sin(\pi H(\bar\rho/R-1)/2)\) and its cosine. Its collective gradient is at most \(8/R\), and its derivative is supported in \(R\le\bar\rho\le2R\). The old compact core is already inside this new core. No new normalization denominator occurs.

The inner refinement requires a physical fast gate in addition to the outer binary gate. Its construction can be stated without a singular choice of principal color axis. On the binary base let \(b=|B|\), \(r=|C|\), and let \(d_2(B)\) be the Euclidean distance to the rank-one commuting SU(2) cone. Write
\[
\eta=10^{-11}e^{-8},\qquad
w=H\!\left(\frac{4b}{\eta\langle C\rangle}-1\right),\qquad
c_w=\cos(\pi w/2),\quad s_w=\sin(\pi w/2),
\]
\[
\beta_2=\cos\!\left(\frac\pi2H(4d_2-3)\right),\qquad
\xi_2=\sin\!\left(\frac\pi2H(4d_2-3)\right).
\tag{5}
\]
The fixed profile obeys \(|H'|\le3\), \(|H''|\le12\). The binary physical piece has the exact subordinate squared partition
\[
c_w^2+(s_w\beta_2)^2+(s_w\xi_2)^2=1.
\tag{6}
\]
The first piece remains in the protected coarse plateau, the second permits the actual inner extraction, and the third is assigned to the physical exceptional budget. The pure regular piece is unchanged.

The distance \(d_2\) is globally Lipschitz. On its transition \(3/4<d_2<1\), with \(s_w\ne0\), the largest singular value of the \(9\times3\) child matrix is simple by a large margin, so the distance and the principal-axis foot are smooth there. The gate is constant across any remote singular-axis collision. Since \(b\) is bounded away from zero on \(dw\), the other factors are smooth as well. Products with \(s_w\) can therefore be extended through the small-child region by their constant values.

The actual binary tuple differential is bounded by \(2^{10}\), and its second differential by \(2^{25}/r\). Together with \(\eta^{-1}<2^{49}\), these give
\[
|Dw|\le2^{64}/\bar\rho,\qquad
\|D^2w\|\le2^{128}/\bar\rho^2,
\qquad
\left(|D\beta_2|^2+|D\xi_2|^2\right)^{1/2}\le2^{15}
\tag{7}
\]
on their active physical supports, after enlarging the harmless fixed radius comparisons. These are new derivative bounds for (5), rather than an appeal to the old cover denominator. Combined with the old cover and the new radial pair, the squared gradient of the complete subordinate physical partition is bounded by \(2^{132}\) on \(\bar\rho\ge R_{\rm ad}\). Thus its actual physical graph cost is at most \((M+2^{133})\mathsf G\).

Use the enlarged exceptional coefficient set
\[
\Omega_*:=\{V_3(X)\ge c_*\bar\rho^2\}.
\tag{8}
\]
This is a split of already formed coefficient norms, not a characteristic multiplier applied to a charge-form input. It creates no derivative. The earlier exceptional set is contained in (8), and all its previous ordinary estimates remain valid on the smaller complement of (8).

For the new inner fast gate, write the child singular values as \(\ell\ge\sigma_2\ge\sigma_3\), so that \(d_2^2=\sigma_2^2+\sigma_3^2\), \(b^2=\ell^2+d_2^2\), and
\[
\kappa(B)^2
=2\bigl(\ell^2d_2^2+\sigma_2^2\sigma_3^2\bigr)
\ge2\ell^2d_2^2.
\tag{9}
\]
Here \(\kappa(X)^2=2V_3(X)\). Projection of the full commutator onto the child block, on the original binary fast tube \(|Y_3|<1\), gives \(\kappa(X)\ge\kappa(B)-2\). On \(s_w\ne0\), \(b\ge\eta\bar\rho/8\); hence \(\ell\ge b/\sqrt3\). If \(\xi_2\ne0\), then \(d_2>3/4\), so
\[
V_3(X)\ge\frac{\eta^2}{2048}\bar\rho^2>2^{-200}\bar\rho^2,
\qquad \bar\rho\ge2^{800}.
\tag{10}
\]
Thus the entire discarded inner-fast part and its derivative collar have a numerical physical transverse bound. Conversely, outside (8), \(\kappa(B)\le2^{-99}\bar\rho+2\). Equations (9) and the active lower bound imply \(d_2<2^{-44}\). The inner fast gate is exactly one there; the inner normal chart and direct all-singleton chart are then valid with the conservative common gap margin
\[
\delta_*=2^{-54}.
\tag{11}
\]
On the commuting base, (5) is the specified protected switch in the complete center coordinates. Since \(b=(\ell^2+d_2^2)^{1/2}\), its physical and common-base versions have identical values and first normal jets at \(d_2=0\). The quadratic placement error is included in the numerical source comparison with \(G_1=2^{64}\), \(G_2=2^{128}\).

## Scale and graph packet

Use the unchanged logarithmic partitions in the outer and active inner radii. The active inner radius satisfies \(\ell\ge(\eta/10)\bar\rho\) where a fine extension is present; its dyadic input scale is at least a quarter of that radius. Outer annuli have scale at least \(\bar\rho/8\). Allowing the specified support padding, every exterior active local scale \(L\) therefore satisfies
\[
L\ge2^{-60}R,
\qquad r_{\rm center,+}\le2^{60}L.
\tag{12}
\]
The latter comparison includes the literal macro cutoff of a completed extension. It is not a claim that an untrimmed inverse preserves macro support.

At \(\delta_*\), the regular coefficient is \(C_{\delta_*}=2^{688}\). Its graph onset is below \(2^{690}\), and its energy onset is \(2^{60}M\). The actual overlap comparison has onset \(2^{708}\); the inner SU(2) and binary inverses have smaller onsets. Equations (2) and (12) put every admitted local map above each of these thresholds.

Let \(n_{L,a}\) denote the physical graph-and-mass packets used by these local maps, with their actual enlarged input annuli. Summing the physical IMS identity, the graph extractions of norm at most two or four, the inner dyadic IMS factor two, the protected-switch graph factor three, and the three incidence types gives
\[
\sum_{L,a,I,\pm}n_{L,a}^2\le2^{160}P_M\mathsf G.
\tag{13}
\]
The enlarged outer annuli have overlap at most sixteen. The same estimate holds with \(\mathsf G\) replaced by \(\mathsf C_R\) for the core-input packets, because the initial physical input padding lies inside \(\bar\rho\le8R\), and its last smooth compact padding and derivative support lie inside \(\bar\rho\le16R\). The inner dyadic sum acts on a complete fine graph and adds no second independent macro partition.

## Ordinary current ledger

The local quantities in the following table are the actual source, graph, or current norms on the named complete spaces. Ordinary principal columns are first combined by their exact signed squared-partition identity. They are never separately bounded in the degree-four weighted norm.

| Contribution | Numerical input before the common packet sum |
|---|---:|
| Binary actual retained bulk | \(2^{39}L^{-5/2}n\) on the protected plateau; the general bound is smaller than \(2^{60}L^{-5/2}n\) |
| Direct regular actual retained bulk, using \(\delta_*\) | \(2^{2068}L^{-5/2}n\) |
| Individual shared-cutoff source difference | \(2^{1912}L^{-5/2}n\) |
| Nested/direct retained graph mismatch | \(2^{1775}(1+\sqrt M)L^{-3/2}n\) |
| Actual whole projection and row current | \(2^{4220}(4M+1)(\nu L)^{-1}n^2\) |
| Complete dyadic extension source current | \(4\cdot10^{98}(4M+1)(\nu L)^{-1}\|f\|_{\mathcal V_f}^2\) |
| Complete dyadic extension state current | \(3\cdot10^{39}L^{-1}\|f\|_{\mathcal V_f}^2\) |

The sharp regular bulk follows from its actual equation \(g=G(-Bf+Qk)\), exactly as in the binary bulk note. Its ordinary source derivative obeys \(G_1\le C_{\delta_*}^2\); hence \(\|b_d\|\le16C_{\delta_*}^3L^{-5/2}n=2^{2068}L^{-5/2}n\). The two-row charge equation, rather than differentiation of a Hilbert comparison, gives the displayed graph mismatch.

For the whole fine current, the scalar derivative estimate gives \(\|D^2U\|\le45r_{\rm center}^2\) and \(\|D^4U\|\le2^{110}\). The second bound follows from the established \(2900/t^2\) untrimmed estimate with \(t\ge\eta\), and the flat-start bound \(10000+805000\cdot10^{-6}\). Therefore \(|\Delta^2U|\le2^{119}\), and on a center ball of radius \(6L\),
\[
|\mathfrak C[e]|\le2^{123}L^2\|e\|_{\mathcal V_f}^2.
\tag{14}
\]
Positivity of the complete current permits polarization and Young absorption; a large uncancelled cross term is not estimated alone. The projection-current note includes this step in its displayed whole-row bound.

Here is one explicit envelope for the sum. All ordinary charge sources in the table are bounded by \(2^{2100}L^{-5/2}n\). Multiplying by the center weight in (12), squaring, using the dual constant \(D^2<2^{62}\), and retaining the matched source pair \((2qF,F)\), costs at most
\[
2^{4504}P_M\nu^{-1}L^{-1}n^2.
\tag{15}
\]
The remaining whole-current terms in the table, with the additional radius factor from (12) if needed, fit the same envelope. There are fewer than thirty-two types of charge/current columns and fewer than sixteen local row incidences. A factor \(2^{20}\) bounds all finite multiplicities and padding duplications. Group each type before Cauchy--Schwarz and take \(\nu=2^{-12}\). Their energy absorption is less than one half of the positive summed current. Equations (12)--(13) then give an ordinary current cost less than
\[
2^{4800}P_M^2R^{-1}\mathsf G.
\tag{16}
\]
The explicit binary and regular complementary masses, the Hilbert row mismatch, and the dyadic state correction similarly have a joint reconstruction cost below \(2^{4200}P_M^2R^{-3}\mathsf G\). This includes the exact isometry identities and the complete complementary component. It is absorbed by the larger \(K_M/R\) term of (4), after multiplication by the fixed scalar mass coefficient \(11/2\).

## New exceptional and core ledger

On (8), the complete derivative budget of (7) and the old physical cover is at most \(2^{66}\), including inner-fast and physical radial columns if they are assigned there. The exact Clifford symbol therefore gives collective squared charge-multiplier norm at most \(2^{131}\). The accepted transverse localization theorem is now applied with the new constant \(c_*\), not with its previous \(2^{-104}\) value. For \(R\ge20/c_*\),
\[
\sum\|\bar\rho^2 k_{\rm exc}\|^2
\le2^{132}C_MR^4e^{-c_*R/5}\mathsf G.
\tag{17}
\]
The additional factor two allows the outer annular overlap. This is a new numerical budget for the larger coefficient set. It does not replace a term in the frozen cover note.

The whole projection/current estimate has an additional source allowance \(2^{4300}(4M+1)\nu^{-1}L^2\|k_{\rm extra}\|^2\). Source feedback through the binary or regular minimal inverse is bounded by its explicit \(UG\) coefficient; the ordinary large constants in (15) also dominate these feedback coefficients. Actual inner complements retain the translation-invariant whole-macro inverse. A smooth output multiplier equal to one on the actual localized complement is inserted before splitting its forcing columns. Its commutator is kept. Thus no support property of \(Gk_{\rm extra}\) is inferred from the input support.

Using (12), the physical fourth weight in (17) dominates each quadratic output-center weight, and the source-current dual estimate dominates each retained weighted source. The finite count, Young factor, and new derivative constant give a total exceptional current and reconstruction cost less than
\[
2^{5000}P_M^3C_MR^4e^{-c_*R/5}\mathsf G.
\tag{18}
\]
The exceptional physical mass itself has the same bound with a smaller coefficient. This includes the discarded inner-fast branch of (6).

The physical core-input note treats the direct radial column \([S_o,s_R]\psi\), its retained map \((J^*-UGQ)k_{\rm core}\), the inner complementary source, the exact output-cutoff commutator, and every compact extension/cokernel column. All their inputs lie inside \(\bar\rho\le8R\), with the full graph padding covered by (3). The constructed extension output may spread to its explicit macro cutoff; its already evaluated weighted estimate is used. The resulting current and reconstruction core budget is below
\[
2^{5000}P_M^4R^2\mathsf C_R.
\tag{19}
\]
Neither (18) nor (19) assumes that an inverse or a correction preserves physical input support.

## Capture conclusion

The exact normalized physical mass identity, the coherent-row reconstruction factor \(1/2\), scalar plateau margin \(11\), and reservation of half the positive current give \(\gamma=11/4\), as in the physical core-current input. Equations (16), (18), and (19), including the reconstruction budgets, are dominated by (4).

For completeness, \(\log C_M\le M+29\). At \(R=R_*\), the algebraic error in (4) is \(2^{-10}\). Moreover
\[
\log(K_MC_MR_*^4)\le21000+21M,
\qquad
c_*R_*/5=2^{5810}P_M^4/5>21000+21M+10.
\tag{20}
\]
Thus the exceptional error is below \(e^{-10}<2^{-10}\), and the sum is below \(\gamma/2\). Since the complement of the tail in (4) lies inside the physical ball observed by \(\mathsf C_R\), one obtains the explicit orbit core bound
\[
\boxed{
\mathsf C_{R_*}\ge\kappa_{\rm orb}(M)\mathsf G,
\qquad
\kappa_{\rm orb}(M)=
\frac{11}{2\bigl(11+4K_MR_*^2\bigr)}.
}
\tag{21}
\]
This is the formula \(\gamma/[2(\gamma+B_M)]\) with \(B_M=K_MR_*^2\). It is a physical position cutoff estimate, not a parent spectral projection.

For the representative band \(1/2\le E\le1\),
\[
R_*=2^{6014},\qquad K_1R_*^2=2^{18032},
\qquad \kappa_{\rm orb}(1)>2^{-18034}.
\tag{22}
\]
The existing [finite-propagation charge-orbit conversion](charge-orbit-finite-propagation-capture.md) and [physical core-to-Hermite conversion](physical-core-hermite-capture.md) may then be used with the actual observation radius \(16R_*\), this orbit constant, and the specified positive lower band endpoint. Any direct Hermite-frame constant must retain the conversion's factor \(\kappa_{\rm orb}/8\); there is no further loss on passing to the exact finite physical source quotient.

## Explicit Hermite observation

For the band in (22), finite propagation gives physical mass at least \(2^{-18034}\) in
\[
\bar\rho\le2^{6018}+8\pi<2^{6019}=:R_{\rm cap}.
\tag{23}
\]
Use the complete seventy-two-dimensional physical oscillator, with every fermionic component retained. Choose
\[
\boxed{
\omega=2^{-3010},\qquad L=2^{27088},\qquad
\kappa_{\rm H}=2^{-18037}.
}
\tag{24}
\]
These parameters satisfy the complete physical Hermite criterion directly. Indeed, take the position cutoff equal to one on the physical ball of radius \(R_{\rm cap}\), decreasing to zero by \(R_1=2R_{\rm cap}=2^{6020}\), with derivative bound \(l=2^{-6019}\). The full Yukawa constant is at most 28. Therefore the conversion's quantities obey
\[
A(\omega)^2
=1+28R_1+l^2/2+\omega^2R_1^2/2<2^{6025},
\qquad B(\omega)=A(\omega)+\sqrt{72}\,l,
\qquad B(\omega)^2<2^{6027}.
\tag{25}
\]
For \(\underline\kappa=2^{-18034}\),
\[
\frac{2B(\omega)^2}{\underline\kappa\,\omega}
\log\frac8{\underline\kappa}
<2^{27072}\,2^{15}=2^{27087}<L+37.
\tag{26}
\]
Thus the exact finite physical Hermite projection through total bosonic degree \(L\) satisfies
\[
\boxed{
\|\Pi_{L,\omega}^{\rm phys}\psi\|^2
\ge\kappa_{\rm H}\|\psi\|^2,
\qquad H_3\psi=E\psi,\quad \tfrac12\le E\le1.
}
\tag{27}
\]
The physical gauge projection commutes with the oscillator; no angular, fermionic, or child-spectrum component has been removed. The dimension is finite, with the elementary unreduced upper bound \(2^{64}\binom{L+72}{72}\). The exact physical source quotient preserves this capture inequality without another loss.

The capture estimate does not exclude positive eigenvalues. It supplies a fully specified finite physical observation for a later independent radiation or finite-rank certificate.
