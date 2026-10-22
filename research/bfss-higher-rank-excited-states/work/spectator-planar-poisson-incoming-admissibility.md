# Planar Poisson incoming admissibility

Date: 2026-10-22. Batch: 078. Status: an ordinary incoming-flux bound for actual finite-Poisson matching fields, including countable dyadic assemblies whose internal radial data need only be bounded. New deductions await independent review. The unit [ENTRY](../ENTRY.md) was read fully.

The [finite quantum map](spectator-planar-finite-quantum-map.md) supplies the actual full-fiber local Poisson construction and its homogeneous scaling. The [oriented side current](spectator-planar-oriented-side-flux.md) supplies the strict stable incoming face and its positive observation. The accepted [endpoint-zero theorem](spectator-planar-endpoint-zero-flux.md) is used after admissibility is established; it is not reproved.

The conclusion concerns the actual quartic normal operator, all forty-five configuration variables, all forty-four section pairs, and the complete inherited Clifford coefficient space. It does not import the weighted resolvent of a different exterior Hamiltonian.

## Result and physical class

Fix \(h>0\), a bounded real \(\zeta\), and
\[
P=P_h-\zeta h^{4/3},\qquad
P_{\max}=P_{\min}^{*},\qquad
R_j=2^jR_0,\qquad \varepsilon_j=h/R_j^3.
\tag{1}
\]
Choose \(R_0\) so that the fixed normalized planar block and its proper quantization apply. The internal radial sections and the stable and unstable side faces are those of this actual block.

The input class consists of fields made from the actual finite Poisson and source operators described below, with the following data:

* One initial radial datum \(a_0\) in the inherited positive-flux trace space.
* True incoming stable-face data \(y=(y_{j,\alpha})\), with \(\sum_{j,\alpha}\|y_{j,\alpha}\|^2<\infty\). The index \(\alpha\) labels the finitely many physical face patches, including all retained coefficient and symmetry identifications.
* Physical volume sources \(f_j\) with \(\sum_j\|f_j\|^2<\infty\).
* Compatible actual Poisson germs on every shared collar. An unmatched normalized germ \(d_j\) instead contributes its real endpoint source, and must satisfy \(\sum_j h^2R_j\|d_j\|^2<\infty\).

Every lateral collar is covered by this last item. A formal boundary matrix or a radial cutoff complement does not supply the missing physical continuation.

The realization cover contains at most a uniformly bounded number of fixed finite normalized Poisson pieces per dyadic scale, including every exterior continuation piece used in the assembly. Their physical configuration supports have \(|q|\asymp R_j\), and their proper realizations have bounded overlap. The actual finite side-to-Cartesian pieces can be included in such a cover. An uncovered exterior continuation or a recurrent network is not automatically included: its remaining pieces require their own bulk-mass, overlap and physical-source budget before the global \(L^2\) conclusion below applies.

In the estimates below, \(f\) denotes the complete physical source after adding any retained jump source. Its squared data budget is bounded by a constant times
\[
\sum_j\|f_j^{\rm vol}\|^2
+h^2\sum_jR_j\|d_j\|^2.
\]
The summable finite-order Poisson remainders are displayed separately.

For such a realized matching field, the construction below gives
\[
\boxed{
u\in D(P_{\max}),\qquad
J_{\rm in}(u)<\infty.
}
\tag{2}
\]
The internal radial coefficients \(a_j\) need not be in \(\ell^2\). Their uniform bound suffices because the physical residence volume of one unit of flux in the \(j\)-th slab is \(O(R_j^{-1})\).

The data above are construction data, not a restatement of membership in the incoming graph domain. In particular, the proof estimates the actual ordinary current of the synthesized field. It does not assume that current finite.

## True incoming face

Use the nonlinear stable norm \(f_s\) and unstable norm \(f_u\) of the actual planar block. The accepted inequalities include
\[
-11f_s\leq V_{\log r}f_s\leq-\delta_*f_s,
\qquad \delta_*>0.
\tag{3}
\]
On a fixed incoming transition band
\[
0<b_-<f_s<b_+,
\]
the stable coordinate is strictly decreasing along every actual outgoing-root trajectory. Its complete passage through the band has logarithmic duration at most
\[
D_s=\delta_*^{-1}\log(b_+/b_-).
\tag{4}
\]
Choose the radial partition on this face as smooth functions \(\chi_j(\log(r/R_0))\) satisfying
\[
\sum_j\chi_j^2=1.
\tag{5}
\]
Their supports have uniformly bounded overlap. Because of (4), a face collar and its complete finite preimage meet only a bounded number of neighboring radial bins. Corner pieces are assigned through this same partition and the actual positive-flux metric.

The coefficient \(y_{j,\alpha}\) is a flux-normalized Poisson datum on a transverse patch of this physical face, with the weight (5). It is not the complement \(F b_j\) of a smooth mask on a radial section.

The smooth current profile has
\[
j_{\rm in}
=\chi_u(f_u/\delta_u^2)
[-\chi_s'(f_s/\delta_s^2)]
\frac{-V_{\log r}f_s}{\delta_s^2}.
\tag{6}
\]
In a finite flow box across the stable band, the factor \(-V_{\log r}f_s\) is exactly the coarea crossing factor. Integrating the smooth transition profile gives a bounded positive multiple of the transverse flux norm. Thus finite face Poisson propagation identifies the observation defined by (6) with the supplied face data, with uniformly bounded operator norm.

The complete radial datum can contain a part that is still crossing the incoming transition band. Backward propagation through that band reaches its true incoming face within the fixed time (4), or reaches the initial radial section. Consequently this part is reconstructed from only finitely many neighboring face bins, the physical source on those finite collars, and a possible initial transition datum. The latter is retained as a finite initial face port.

The remaining radial core part is strictly inside the inner edge of the stable transition band. By (3), its actual forward canonical image cannot reach the incoming face. Full finite-time Poisson propagation then gives an \(O(\varepsilon_j^N)\) incoming-face amplitude, for any chosen finite construction order \(N\). All intermediate annular pieces and corner data belong to the actual face cover; they are not silently placed in this core part. The symbol \(a_j\) below still denotes the complete radial datum, so the finite-cell Green identity does not omit its transition-band energy.

This separation is what prevents a persistent internal coefficient from being counted as a fresh incoming side input on every radial slab.

## Actual finite operator

At \(r\asymp R\), use the exact dilation
\[
(\mathcal S_Rv)(q)=R^{-45/2}v(q/R),
\qquad \varepsilon=h/R^3.
\]
The actual operator obeys
\[
R^{-4}\mathcal S_R^*P_{h,\zeta}\mathcal S_R
=P_{\varepsilon,\zeta}.
\tag{7}
\]
The real spectral shift is included in this identity and in every normal root.

The compact normalized incoming face patches, radial patches and their finite preimages are transverse for the actual Hamiltonian. The full finite-flow construction therefore supplies normalized Poisson operators \(\mathcal K_\varepsilon^{(N)}\) and zero-entrance source operators \(\mathcal T_\varepsilon\). All forty-four tangential variables and the full matrix transport are retained.

Their physical versions have
\[
\begin{aligned}
\mathcal K_{h,R}^{(N)}
&=R^{-1/2}\mathcal S_R
\mathcal K_\varepsilon^{(N)}\mathcal V_R^*,\\
\mathcal T_{h,R}
&=R^{-4}\mathcal S_R
\mathcal T_\varepsilon\mathcal S_R^*,
\end{aligned}
\tag{8}
\]
where \(\mathcal V_R\) is the unitary section half-density dilation. The normalized source inverse has norm \(O(\varepsilon^{-1})\) by finite-time Duhamel.

Consequently,
\[
\boxed{
\begin{aligned}
\|\mathcal K_{h,R}^{(N)}b\|
&\leq C R^{-1/2}\|b\|,\\
\|\mathcal T_{h,R}f\|
&\leq \frac{C}{hR}\|f\|,\\
\|P\mathcal K_{h,R}^{(N)}b\|_{\rm interior}
&\leq C_N h^{N+1}R^{1/2-3N}\|b\|.
\end{aligned}}
\tag{9}
\]
These are the actual finite-Poisson estimates, with the upper and lower endpoint currents still present.

On a physical shell, the ordinary incoming row has norm bounded by \(C\sqrt R\) on the properly localized bulk space. Indeed,
\[
J_{\rm in}
=\int \frac1t\|J_-(t)w(t)\|^2\,dt,
\qquad t\asymp R^{-1},
\tag{10}
\]
and the actual wide one-way map is bounded into \(L^2(dt)\). Combining (9) and (10), and using the separation after (6), gives the cell estimate
\[
\boxed{
J_{{\rm in},j}(u_j)^{1/2}
\leq C\|y_{{\rm near}\,j}\|
+C_N\varepsilon_j^N\|a_j\|
+\frac{C}{h\sqrt{R_j}}\|f_{{\rm near}\,j}\|.
}
\tag{11}
\]
Here “near” denotes only the fixed finite set of neighboring bins forced by (4) and proper padding. The estimate also includes the complete incoming face trace range and any physical-sector consistency conditions. It makes no assertion that arbitrary abstract boundary vectors have a physical Poisson realization.

Every genuine extra incoming interface is added to \(y\). A nontransported cutoff is added to \(f\) through its exact commutator. The artificial completion coordinates of a smooth-mask unitary dilation are not identified with physical stable-face coefficients.

## Finite-cell flux bound

The actual finite-cell Green identity, with the same positive metric on every shared radial section, relates its radial input, radial output, true incoming face and true outgoing face. Write these as \(a_j,a_{j+1},y_j,z_j\), respectively. On a compatible homogeneous Poisson field its principal flux balance is
\[
\|a_{j+1}\|^2+\|z_j\|^2
=\|a_j\|^2+\|y_j\|^2,
\tag{12}
\]
with the controlled operator defect and source pairing retained in the actual identity. In particular, the positive face realization in the oriented-current theorem leaves an \(O(\varepsilon_j)\) quadratic-form error. It is not replaced by an arbitrary-order error.

Equation (12) is an identity on the actual Poisson-compatible boundary relation. It is not a claim of surjectivity of a global scattering matrix. If a compact unitary completion is used to represent that relation, its completion output and its trace-range constraints must also be imposed.

The physical source and finite-Poisson amplitude defect in one cell are at most
\[
g_j
\leq
\frac{C}{h\sqrt{R_j}}\|f_{{\rm near}\,j}\|
+C_N\varepsilon_j^N
\bigl(\|a_j\|+\|y_{{\rm near}\,j}\|\bigr).
\tag{13}
\]
The squared flux defect is bounded by the corresponding coherent cross term and \(Cg_j^2\). The physical residence estimate (9) gives the same bound directly in the finite Green identity.

The additional positive-current realization error is at most
\[
C\varepsilon_j
\bigl(\|a_j\|^2+\|y_{{\rm near}\,j}\|^2\bigr)
+\frac{C\varepsilon_j}{h^2R_j}\|f_{{\rm near}\,j}\|^2.
\]
It has a summable coefficient in \(j\), so a discrete Gronwall estimate retains it without a new input norm.

Summing the finite-cell identity, applying that discrete Gronwall estimate, and estimating its coherent source terms yields
\[
\sup_{0\leq j\leq m}\|a_j\|^2
+\sum_{j<m}\|z_j\|^2
\leq
C\left(
\|a_0\|+\|y\|_{\ell^2}
+\sum_{j<m}g_j
\right)^2.
\tag{14}
\]
Equivalently, on an exact compatible completed model this is the norm bound for the finite chain; the actual finite-order error is already in (13).

The constant in (14) includes the bounded factor \(\exp(C\sum_j\varepsilon_j)\). The crucial physical source summation is
\[
\sum_j\frac{\|f_j\|}{h\sqrt{R_j}}
\leq
\frac{C}{h\sqrt{R_0}}
\left(\sum_j\|f_j\|^2\right)^{1/2}.
\tag{15}
\]
Also \(\sum_j\varepsilon_j^N\) is finite and can be made small by choosing the initial normalized parameter sufficiently small. Absorb its contribution involving \(\sup_j\|a_j\|\) in (14). Thus
\[
\boxed{
\sup_j\|a_j\|+\|z\|_{\ell^2}
\leq C\mathcal B,\qquad
\mathcal B=
\|a_0\|+\|y\|_{\ell^2}
+\frac{\|f\|_{\ell^2}}{h\sqrt{R_0}}.
}
\tag{16}
\]
No \(\ell^2\) bound on the internal sequence \(a_j\) has been used or proved.

## Physical gluing

Choose a partition in overlapping radial slabs, with uniformly bounded normalized derivatives. On a shared collar, compare the two actual Poisson germs in the same canonical and Clifford frame.

If their physical flux-normalized mismatch is \(d_j\), its local bulk representative has norm at most \(CR_j^{-1/2}\|d_j\|\). The commutator of a physical cutoff has size \(hR_j\) on this shell. Hence its actual gluing source obeys
\[
\boxed{
\|[P,\chi_j](u_j-u_{j+1})\|
\leq Ch\sqrt{R_j}\|d_j\|
+C_N h^{N+1}R_j^{1/2-3N}\mathcal B_j,
}
\tag{17}
\]
where \(\mathcal B_j\) contains the neighboring internal, incoming and source amplitudes. The second term is the finite-order matched-germ error.

The same rule applies to a lateral collar. If an incoming or outgoing side wave is merely cut off, its endpoint current costs \(h\sqrt{R_j}\) times its amplitude. Ordinary \(\ell^2\) face data alone do not make these uncancelled sources square-integrable. They must be matched to actual exterior Poisson germs or retained in the explicit weighted jump budget.

This is why an abstract unitary boundary recursion does not by itself construct a vector in \(D(P_{\max})\). The present class requires actual compatible germs, or the stated physical source budget, at every such interface.

For complete matching, (9), (16), and bounded proper overlap give
\[
\sum_j\|u_j\|^2
\leq
\frac{C}{R_0}\mathcal B^2
+\frac{C}{h^2R_0^2}\|f\|_{\ell^2}^2<\infty.
\tag{18}
\]
The interior and matched-overlap residuals are square-summable because
\[
\sum_j
h^{2N+2}R_j^{1-6N}\mathcal B^2
\leq
C_Nh^{2N+2}R_0^{1-6N}\mathcal B^2,
\qquad N\geq1.
\tag{19}
\]
The actual \(f_j\) and the unmatched jump sources in (17) are square-summable by the class assumptions.

The locally finite properly supported assembly therefore defines \(u\in L^2\), and its distributional \(Pu\) is the sum of an \(L^2\) source and the summable remainders (19). Testing against the inherited compact smooth physical core then proves \(u\in D(P_{\max})\). All Poisson operators and shared-germ identifications preserve that physical coefficient space. This uses distributional local gluing, not convergence of compact cutoffs in the minimal graph norm.

In particular, truncating the assembly at an outer radial section may create a source of size \(h\sqrt{R_m}\|a_m\|\). That term need not tend to zero. The argument does not place this class in \(D(P_{\min})\), and does not need to do so.

## Incoming bound and endpoint

Sum (11) using the actual face partition (5), bounded neighboring-bin overlap, and (16). One obtains
\[
\boxed{
J_{\rm in}(u)
\leq
C\|y\|_{\ell^2}^2
+C_N\varepsilon_0^{2N}\mathcal B^2
+\frac{C}{h^2R_0}\|f\|_{\ell^2}^2
<\infty.
}
\tag{20}
\]
An explicitly retained jump source is included in \(f\), with its physical norm from (17).

The raw incoming row is closed: its restriction to a compact radius interval is bounded on the properly localized bulk space, and its full norm is the increasing limit of those truncated positive observations. Local convergence of the assembled fields and positive exhaustion therefore give (20) by Fatou's inequality. Thus (20) is an actual domain statement for the synthesized field, not only a formal sum of flux symbols.

Equations (18)–(20) prove (2). The accepted endpoint-zero theorem now applies on \(D(P_{\max})\cap\operatorname{Dom}C_{\rm in}\) and gives
\[
e_\infty(u)=0.
\tag{21}
\]
Here the internal radial datum is chosen as the actual positive-flux aperture trace \(C_aw\) on \(r=R_j\), expressed in the compatible unitary section frame. If the finite Poisson coordinates are used instead, their trace identification retains an error bounded by
\[
C_N\varepsilon_j^N\mathcal B
+\frac{C}{h\sqrt{R_j}}\|f_{{\rm near}\,j}\|,
\]
which tends to zero. The finite-memory corner terms from neighboring incoming bins tend to zero as well because \(y\in\ell^2\). With this actual trace identification, (21) gives \(\|a_j\|\to0\). It does not imply \(\sum_j\|a_j\|^2<\infty\), an inverse-clock side moment, or the absolute weighted side norm \(Y\).

## Admissibility boundary

The gain is specific. The actual Poisson construction accepts ordinary square-summable physical side inputs and square-integrable physical sources, while its persistent internal data are controlled only in \(\ell^\infty\). Homogeneous scaling then supplies the bulk summability missing from an unweighted sequence argument, and the strict stable-face geometry keeps that internal mass out of the incoming observation.

The statement does not prove that every formal compatible matrix sequence has an actual exterior continuation. It does not prove that every \(u\in D(P_{\min})\) has finite incoming flux. For an unconstructed matching candidate, the remaining task is to provide its complete physical Poisson germs and the actual source and lateral jump budgets required above. These are concrete construction conditions; none can be replaced by setting an unobserved side input to zero.
