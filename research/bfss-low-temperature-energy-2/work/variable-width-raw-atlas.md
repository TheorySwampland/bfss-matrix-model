# Variable width raw atlas

A moving-core atlas can preserve fixed internal and offcell widths even when the center separation tends to infinity. The outer slice need only allow diagonal width \(3R+729U^2/\rho\) and offcell row width \(30U\). Its ambient thickness is a fixed multiple of \(\min\{R,U/\sqrt m,D\}\), with no inverse power of the separation. Quantizing the scalar block centers at the fixed width scale gives a finite atlas without allowing \(O(\rho)\) center variation inside one chart.

This is a new refinement of [raw chart thickness](raw-chart-thickness.md); that note and its dense-scale constants are unchanged. The [entry](../ENTRY.md) was read in full, and the Markdown style skill was applied. The only nonlinear gauge input is the single-exponential theorem of [moving core Coulomb chart](moving-core-coulomb-chart.md). The deductions below have not undergone independent review.

## Width parameter

Fix \(m\ge1\) core cells, scalar centers \(c_p\), core projection \(P\), and buffer \(Q=1-P\). Use the complete far threshold \(E=\bigoplus_{|c_p-c_q|\ge\rho}\mathfrak g_{pq}\). For a tuple \(X\), let \(d_C(X)\) be its maximum diagonal-cell operator width about the scalar centers, and let \(u_C(X)\) be the offcell row norm
\[
u_C(X)=\sqrt m\max_p
\|(P_pX_1(P-P_p),\ldots,P_pX_9(P-P_p))\|_{\rm op}.
\tag{1}
\]
The norm is the same one used in the existing one-exponential construction.

Let \(R,U>0\) be independent width parameters. Assume
\[
\boxed{\rho\ge\max\{288R,30000U\}.}
\tag{2}
\]
The parameter \(R\) bounds the diagonal-cell width; \(U\) bounds a row norm, not just the largest offcell operator norm. Set
\[
R_{\rm out}=3R+729U^2/\rho,\qquad
U_{\rm out}=30U.
\tag{3}
\]

For an ambient normalized radius \(D\ge1\), define target and seed sets
\[
T=\{d_C(X)\le R,\ u_C(X)\le U,\ |X|_{\rm HS}\le\sqrt N D\},
\]
\[
V=\{d_C(X)<2R,\ u_C(X)<2U,\ |X|_{\rm HS}<\tfrac32\sqrt N D\}.
\tag{4}
\]
The buffer is unrestricted except for this total radius. The notation \(V\) denotes the seed here, to distinguish it from the width parameter \(U\).

## Two thickness margin

Put
\[
\boxed{
k=\frac1{100}\min\{R,U/\sqrt m,D\}.
}
\tag{5}
\]
For any traceless tuple \(Z\) with \(\max_I\|Z_I\|_{\rm op}\le k\), the compression and row estimates give
\[
d_C(X+Z)\le d_C(X)+k,\qquad
u_C(X+Z)\le u_C(X)+3\sqrt m\,k,
\]
\[
|Z|_{\rm HS}\le3\sqrt N\,k.
\tag{6}
\]
Consequently
\[
\boxed{T+\mathcal B_k\subset V,}
\tag{7}
\]
where \(\mathcal B_k\) is the closed ambient operator-norm ball. All three margins are strict: the target widths grow by at most \(R/100\) and \(3U/100\), and its normalized radius grows by at most \(3D/100\).

If \(X\in\overline V\), the perturbed raw tuple instead satisfies
\[
d_C(X+Z)\le2.01R<3R,\qquad
u_C(X+Z)\le2.03U<3U,
\]
\[
|X+Z|_{\rm HS}\le1.53\sqrt N D<2\sqrt N D.
\tag{8}
\]
By (2), its diagonal width is below \(\rho/96\), and its row norm is below \(\rho/10000\). The existing one-exponential solver therefore applies directly to \(X+Z\).

Write the solver's output as
\[
e^{iv}(X+Z)e^{-iv}=b'+U'+\beta',
\qquad v\in E,\qquad
\mathcal G_{b'}^*U'_E=0.
\tag{9}
\]
Its quantitative bounds imply
\[
\boxed{
\|v\|_{\rm op}\le24U/\rho,\qquad
\|U'\|_*<30U,\qquad
d_C(b')<3R+729U^2/\rho.
}
\tag{10}
\]
The diagonal drift is the existing estimate \(81u_{\rm in}^2/\rho\), with \(u_{\rm in}<3U\). No new fixed-point estimate is needed.

The full norm in (8) is preserved by conjugation. Under (2),
\[
R_{\rm out}/\rho
\le1/96+729/30000^2<1/48,
\qquad U_{\rm out}\le\rho/1000,
\]
and \(24U/\rho\le1/1250<1/32\). Thus the outer domain with
\[
\|w\|_{\rm op}<1/32,\qquad
d_C(b)<R_{\rm out},\qquad
\|U_{\rm slice}\|_*<U_{\rm out},\qquad
|\chi|_{\rm HS}<2\sqrt N D
\tag{11}
\]
is contained in the known injective moving-core chart. With the forward chart convention, its single group coordinate for (9) is \(w=-v\in E\). It follows that
\[
\boxed{\overline V+\mathcal B_k\subset\Omega^{\rm out}.}
\tag{12}
\]
There is no composition of far exponentials and no weak-coordinate Baker–Campbell–Hausdorff remainder.

As in the fixed-scale construction, conjugation invariance of \(\mathcal B_k\) turns (7) into a saturation thickness statement, while (12) controls the support of the convolved cutoff. The [convolved gauge partition](convolved-gauge-chart-partition.md) therefore applies with this new value of \(k\), provided the chosen targets cover the desired physical region.

## Width on the outer slice

The outer width has the explicit bound
\[
R_{\rm out}\le3R+0.0243U
\tag{13}
\]
under (2). Both the diagonal-cell field and the total offcell field therefore remain \(O(R+U)\), uniformly as \(\rho\to\infty\). The output is not enlarged to a diagonal ball of radius proportional to \(\rho\).

The exact graph bound from the moving-core chart applies with
\[
e=R_{\rm out}/\rho,\qquad K_E\le U_{\rm out}.
\]
It gives
\[
\boxed{
\alpha^2\le
\frac{36(R_{\rm out}^2+U_{\rm out}^2)}
{\rho^2(1-6R_{\rm out}/\rho)^2}
\le C\frac{(R+U)^2}{\rho^2},
\qquad q=1+J^*J.
}
\tag{14}
\]
The normalized density matrix has
\[
\|\mathcal B_w-1\|
\le\|w\|_{\rm op}
+6\sqrt{1+\alpha^2}\,
\frac{R_{\rm out}+U_{\rm out}}{\rho}<1
\tag{15}
\]
throughout (11), with a universal margin. Restricting to this smaller outer domain preserves the existing exact metric and density identities. In particular, the [moving density Hessian](moving-graph-density-hessian.md) and [graph metric density reduction](graph-metric-density-reduction.md) estimates retain their scalar floor of order
\[
C\,\frac{n\,\dim E}{N\rho^2},
\tag{16}
\]
where \(n=\operatorname{rank}P\); no \(R\)- or \(U\)-dependent radius enlargement is hidden in this statement.

When \(P=1\), write a slice point as \(X=C+Z\). Equations (3), (11) give directly
\[
\max_I\|Z_I\|_{\rm op}
\le R_{\rm out}+U_{\rm out}\le3R+30.025U.
\tag{17}
\]
Thus the bounded internal and normal radii used in a cold or adaptive Yukawa comparison survive on the whole outer slice.

For a nonempty unrestricted buffer, (17) is only a core estimate. A cold bound for the full Yukawa operator still requires a separate bound for that buffer. If needed, impose a target bound \(\max_I\|\beta_I\|_{\rm op}\le B\), a seed bound below \(2B\), and add \(k\le B/4\). The buffer extraction of an ambient noise tuple has operator norm at most \(2k\). Core conjugation preserves the full buffer-incident matrix norm exactly, so the outer buffer can then be restricted to width \(3B\). This is an optional additional domain condition, not a consequence of the core geometry.

## Row versus operator width

The theorem uses \(u_C(X)\le U\). If one starts only with an offcell tuple operator bound \(\max_I\|X_{{\rm off},I}\|_{\rm op}\le K\), then
\[
u_C(X)\le3\sqrt m\,K.
\tag{18}
\]
One may apply the theorem with \(U=3\sqrt m\,K\), but the resulting outer operator width is then \(O(\sqrt m\,K)\). This is a fixed constant when the number of occupied blocks is bounded independently of \(N,D\). It is not a uniform-in-\(m\) replacement of the row hypothesis. Alternatively, a configuration already satisfying the stronger row bound \(U=K\) keeps an outer width \(O(K)\) for all \(m\).

## Fixed width center grid

Consider now a complete block partition, with no unrestricted buffer, block ranks \(n_p\ge1\), and \(s\le N\) blocks. Suppose its scalar centers obey
\[
\sum_{p=1}^s n_pc_p=0,\qquad
\sum_{p=1}^s n_p|c_p|^2\le C_0ND^2,
\tag{19}
\]
and its internal block tuple has maximum operator norm at most \(R/2\). The actual offcell row bound is \(U\).

Use a fixed Cartesian grid of side \(R/12\) in \(\mathbb R^9\). Rounding to its cube centers gives raw labels \(\gamma_p^0\) with
\[
|\gamma_p^0-c_p|\le R/8.
\]
For each rank profile, subtract the weighted rounding mean:
\[
\mu=N^{-1}\sum_pn_p\gamma_p^0,\qquad
\gamma_p=\gamma_p^0-\mu.
\tag{20}
\]
Because the original weighted mean is zero, \(|\mu|\le R/8\), and
\[
|\gamma_p-c_p|\le R/4,\qquad
\sum_pn_p\gamma_p=0.
\tag{21}
\]
The new internal width is at most \(3R/4<R\), so it lies strictly inside the raw target. The mean correction is determined by the finite center labels and ranks; it introduces no additional chart label.

The common mean cancels from pair differences. Every pair gap changes by at most \(R/4\). If the original cross-block gaps are at least \(g\), take \(\rho=g/2\); whenever the scale condition (2) holds, all cross-block pairs are still selected after rounding. Hence the ordinary chart is the complete offblock chart for this partition.

The scalar reference is fixed within each chart. Its \(O(R)\) rounding error is retained inside the diagonal coordinate width. A center family varying over a large distance is covered by several such fixed-width charts, rather than by allowing \(O(\rho)\) center variation in one chart.

## Finite count and floor stability

Equation (19) implies \(|c_p|\le\sqrt{C_0N}\,D\). The number of available raw grid labels is therefore at most
\[
M_R\le\left(1+C\sqrt N\,D/R\right)^9.
\tag{22}
\]
For fixed \(s\), an upper bound on the ordered center/rank data is
\[
J_s\le M_R^s\binom{N-1}{s-1}.
\tag{23}
\]
A unitary sends the block projectors exactly to the canonical partition with these ranks; a scalar phase makes it determinant one without altering conjugation. No orientation net or internal-matrix net is needed. Ordering or repetition restrictions on the center labels can only reduce (23).

Summing over \(1\le s\le N\) gives
\[
\sum_sJ_s\le M_R(1+M_R)^{N-1}\le(1+M_R)^N.
\]
Consequently
\[
\boxed{
\log J\le CN^2+CN\log(\mathrm e+D/R).
}
\tag{24}
\]
Here \(N\log(N+1)\) has been absorbed into \(CN^2\). For a fixed upper bound \(s\le s_0\), the sharper count is
\[
\boxed{
\log J\le C s_0\bigl[\log(N+1)+\log(\mathrm e+D/R)\bigr]
+C_{s_0}.
}
\tag{25}
\]
For fixed positive \(R\), this has the desired radius dependence. There is no \(N^2\log N\) contribution.

The rounding also preserves an adaptive scalar-center Yukawa floor. If \(r_{pq}=|c_p-c_q|\) and \(r'_{pq}=|\gamma_p-\gamma_q|\), then
\[
\left|
\sum_{p<q}n_pn_qr'_{pq}
-\sum_{p<q}n_pn_qr_{pq}
\right|
\le\frac R4\sum_{p<q}n_pn_q
\le\frac{RN^2}{8}.
\tag{26}
\]
Thus a center floor \(8\sum_{p<q}n_pn_qr_{pq}=O(N^2)\) remains \(O_R(N^2)\) after quantization. Together with (17), the full outer-domain Yukawa floor in the bounded-field setting remains \(O_{R,U}(N^2)\). This is the precise domain preservation needed by [adaptive warm radius](adaptive-warm-radius.md).

## Cold localization budget

The convolved partition has Fisher cost \(I_\gamma\le CN^3/k^2\), so its physical kinetic IMS cost is at most \(CN^2/k^2\). Equation (5) gives
\[
\boxed{
E_{\rm IMS}\le
CN^2\left(R^{-2}+mU^{-2}+D^{-2}\right).
}
\tag{27}
\]
If \(R,U\) have fixed positive lower bounds and \(m\le m_0\) is fixed, this is \(O_{R,U,m_0}(N^2)\) at a fixed positive inverse temperature. The moving density cost (16) is smaller at large separation. The finite count (25) adds only the displayed rank and radius logarithms.

For the no-buffer complete-partition target, the outer widths in [cold separated block heat](cold-separated-block-heat.md) can therefore be taken to be \(K_B=R_{\rm out}\), \(K_Y=U_{\rm out}\). The rounded minimum gap is at least \(\rho=g/2\), and the weighted center radius changes only by \(O(R)\). Thus a hypothesis \(g^2\gtrsim D\) remains sufficient for that local cold bound when \(R,U\) are fixed. The atlas supplies its bounded-width domains and the localization/count budget; the oscillator comparison is the separate input from that note.

This geometry supplies a bounded-width atlas for the specified raw target class. It does not assert that every collision configuration has bounded internal radius or bounded offcell row norm, nor does it supply the cold fast-mode heat estimate. Those are separate hypotheses or operator inputs. In particular, a macroscopic block whose internal radius grows with \(D\) is not brought into the bounded-width class by the atlas construction.
