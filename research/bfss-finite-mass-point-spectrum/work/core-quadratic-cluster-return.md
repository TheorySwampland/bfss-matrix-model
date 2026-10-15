# Physical cluster reconstruction and positive return

## Result

The finite peeled-cluster localization from the preceding batch can be connected to the original physical observation in the mass-scaled form norm. Its discarded curvature component is small in that norm as well. These statements hold at the critical cluster scale $r=\delta h^{1/6}$, where the cluster IMS cost is of mass order, and at the preceding scale $r=h^{7/48}$, where that cost is smaller than mass order.

The original observation also has a positive scalar approximation through the exact cluster row. In the global realization, positive charge-time averaging turns this approximation into a strict near-mass return whose source is the actual geometric cluster observation. This last return approximates the original observation in the mass-scaled physical form norm, without an output spectral projection in its definition.

These are sixtieth-batch direct derivations, pending independent review. They use the accepted [physical graph reconstruction](core-quadratic-graph-reconstruction.md), [weighted native lift](core-quadratic-weighted-lift.md) and [finite cluster geometry](core-quadratic-cluster-geometry.md). They do not supply an observation lower bound, a new internal fast reduction, a child spectral count or an exact atom.

## Actual row and cluster scale

Retain the original global or full native Dirichlet physical operator $H$, all sixteen charges, and

$$
h=(N^2-1)^{-1},\qquad s^2=(N^2-1)/N,
\qquad m=hN^{-4/3}\asymp h^{5/3},\qquad
\Pi=1_{[0,e]}(H),\quad e\le\Lambda m.
\tag{1}
$$

Fix the external observation geometry $a$ and peeled-rank bound $K$. Let $R$ be its original real scalar observation row, with all original labels retained, and $T$ the unchanged contractively normalized physical lift. Both take values in copies of the original physical space. Write $D=(T-R)\Pi$. The accepted interfaces are

$$
\begin{gathered}
\|D\|\le d:=C_a h^{1/4},\qquad
\|(H^\oplus)^{1/2}D\|\le k:=C_a h^{41/48},\\
\|T\psi\|^2\le\|R\psi\|^2\le\|\psi\|^2,\qquad
q[T\psi]\le q[R\psi]+C_a h^{41/24}\|\psi\|^2,\\
\|\kappa_A T\psi\|^2\le C_a(h/s)\|R\psi\|^2,
\qquad \psi\in\operatorname{Ran}\Pi.
\end{gathered}
\tag{2}
$$

The charge commutator of the original scalar row satisfies

$$
C_\beta=Q_\beta^\oplus R-RQ_\beta,
\qquad
\|C_\beta\Pi\|\le C_a h,
\qquad
\|C_\beta\|\le C_a hs^{3/2}.
\tag{3}
$$

Superpolynomial errors have been absorbed in the displayed powers. The first estimate in (3) is only an original spectral-input estimate; the second remains available for an arbitrary output error.

For $0<r\le r_0$, use the real factors of the preceding cluster construction,

$$
c_r=\cos\vartheta(\kappa_A^2/\nu_r),\qquad
b_r=\sin\vartheta(\kappa_A^2/\nu_r),\qquad
\nu_r=r^4/(128K^2),\qquad c_r^2+b_r^2=1.
\tag{4}
$$

The good factor is supported where $\kappa_A\le r^2/(8K)$. Let $(f_\tau)_\tau$ be the actual pulled-back scalar cluster row there and define

$$
\mathcal F_r u=(f_\tau c_ru)_\tau,\qquad
R_r=\mathcal F_rR,\qquad T_r=\mathcal F_rT.
\tag{5}
$$

The weights preserve the full physical Gauss condition. All formulas include integration over the original labels and summation over the finite new cluster labels. No factor equal to the number of labels is introduced. A spatially covariant version uses the accepted Haar-labelled rotation of the whole scalar construction.

The original fixed outer buffers contain the supports of $R$ and $T$. All scalar estimates below are needed only on those buffers. Scalar extensions with fixed additional margins give the same form-domain product rules. No projection is differentiated across its external gap boundary.

The actual pullback and exact square sum give

$$
\begin{gathered}
\sum_\tau f_\tau^2=1,
\qquad \sum_\tau|\nabla f_\tau|^2\le C_{a,K}r^{-2},\\
|\nabla b_r|+|\nabla c_r|\le C_{a,K}r^{-2},\qquad
|\nabla b_r|^2+|\nabla c_r|^2
\le C_{a,K}r^{-8}\kappa_A^2,\\
\sum_\tau|\nabla(f_\tau c_r)|^2
\le C_{a,K}(r^{-2}+r^{-4}).
\end{gathered}
\tag{6}
$$

The first cluster bound is used only where $c_r$ or its derivative is nonzero. The mixed derivative in the last line cancels because $\sum f_\tau\nabla f_\tau=0$. These are bounds in the original physical metric, with no bulk-rank factor.

## Scalar energy identity

For a real scalar contraction row $B=(B_j)_j$ preserving the physical form domain, put $C_B=Q^\oplus B-BQ$. If $\psi\in\operatorname{Ran}\Pi$, the exact scalar identity is

$$
q[B\psi]
=\operatorname{Re}\langle H\psi,B^*B\psi\rangle
+\|C_B\psi\|^2.
\tag{7}
$$

Indeed $Q(B_j^2\psi)=B_j^2Q\psi+2B_j[Q,B_j]\psi$. Comparing this with the expansion of $\|Q(B_j\psi)\|^2$ and summing proves (7). Approximation from the compact physical core proves it on the original global and native forms. Only $\psi$ belongs to the Hamiltonian operator domain; $B^*B\psi$ needs its form domain. Consequently

$$
q[B\psi]
\le e\,\|B\psi\|\,\|\psi\|
+\|C_B\psi\|^2.
\tag{8}
$$

The factor in the first term is the norm, not the squared norm, of the observed vector. This retains the original spectral-input dependence.

## Discarded curvature energy

Put

$$
v_r=C_{a,K}\sqrt{h/s}\,r^{-2},\qquad
j_r=C_{a,K}\left(h+h\sqrt{h/s}\,r^{-4}+hd\,r^{-2}\right).
\tag{9}
$$

The accepted lifted curvature moment gives $\|b_rT\Pi\|\le v_r$, hence

$$
\|b_rR\Pi\|\le d+v_r.
\tag{10}
$$

To estimate the scalar derivative on the original observation, use $R\Pi=T\Pi-D$ inside the multiplication operator $\nabla b_r$. This is a weighted norm estimate, not differentiation of $D$:

$$
\begin{aligned}
h\|\nabla b_r\,R\Pi\|
&\le h\|\nabla b_r\,T\Pi\|
+h\|\nabla b_r\,D\|\\
&\le C_{a,K}\left(h\sqrt{h/s}\,r^{-4}
+hd\,r^{-2}\right).
\end{aligned}
\tag{11}
$$

The first term uses the full untruncated moment in (2); the second uses the bounded multiplier in (6). By (3), the complete scalar row $B_r=b_rR$ therefore has

$$
\|(Q_\beta^\oplus B_r-B_rQ_\beta)\Pi\|\le j_r,
\qquad
q[B_r\psi]\le\left(e(d+v_r)+j_r^2\right)\|\psi\|^2.
\tag{12}
$$

The actual graph estimate for $D$ now permits the product rule on $b_rD$:

$$
\|Q_\beta^\oplus b_rD\|
\le C_{a,K}(k+hd\,r^{-2}).
\tag{13}
$$

Thus the discarded lifted component has the genuine physical bound

$$
\boxed{
q[b_rT\psi]
\le C_{a,K}\left(e(d+v_r)+j_r^2+k^2+h^2d^2r^{-4}\right)
\|\psi\|^2.
}
\tag{14}
$$

Fix $\delta>0$ and suppose $r\ge\delta h^{1/6}$. Then $v_r=O_\delta(h^{7/24})$, $d+v_r=O_\delta(h^{1/4})$ and $j_r=O_\delta(h^{11/12})$. In particular

$$
\boxed{
q[b_rR\psi]\le C_{a,K,\delta}h^{11/6}\|\psi\|^2,
\qquad
q[b_rT\psi]\le C_{a,K,\delta}h^{41/24}\|\psi\|^2.
}
\tag{15}
$$

Both powers exceed $5/3$. At the preceding scale $r=h^{7/48}$, the first bound improves to $C_{a,K}h^{23/12}\|\psi\|^2$. The discarded lifted squared norm retains its sharper bound $v_r^2$, equal to $O_\delta(h^{7/12})$ at the critical scale and $O(h^{2/3})$ at the preceding scale.

The result is specific to the actual reconstructed row and original spectral input. A small norm alone would not give (14).

## Cluster graph and synthesis

The final line of (6) and the product rule give

$$
\|(T_r-R_r)\Pi\|\le d,\qquad
\|Q_\beta^\oplus(T_r-R_r)\Pi\|
\le C_{a,K}(k+hd\,r^{-2}).
\tag{16}
$$

For $r\ge\delta h^{1/6}$, this yields on the same output for all sixteen charges

$$
\boxed{
\|(I+H^\oplus/m)^{1/2}(T_r-R_r)\Pi\|
\le C_{a,K,\delta}h^{1/48}.
}
\tag{17}
$$

The physical scalar synthesis is exact:
$\mathcal F_r^*T_r=c_r^2T$. Its discrepancy from $T$ is $-b_r^2T$. Applying the product rule once more to $b_r(b_rT)$ costs $Chr^{-2}v_r$, which is $O_\delta(h^{23/24})$ at the critical scale. Equations (2) and (15) therefore give

$$
\boxed{
\|(I+H^\oplus/m)^{1/2}
(\mathcal F_r^*T_r-R)\Pi\|
\le C_{a,K,\delta}h^{1/48}.
}
\tag{18}
$$

This is reconstruction of the original observed row after the actual cluster synthesis. The synthesis is not declared isometric on arbitrary row vectors.

The accepted energy estimate continues to give

$$
q[T_r\psi]\le q[R\psi]+C_ah^{41/24}\|\psi\|^2
+C_{a,K}\left(\frac{h^3}{sr^8}+\frac{h^2}{r^2}\right)\|\psi\|^2.
\tag{19}
$$

For $R_r$, use the exact scalar IMS first on $(c_r,b_r)R\psi$, then on the good cluster row. Equation (11) applies to both scalar derivatives and gives

$$
q[R_r\psi]\le q[R\psi]
+C_{a,K}\left(\frac{h^3}{sr^8}
+\frac{h^2d^2}{r^4}+\frac{h^2}{r^2}\right)\|\psi\|^2.
\tag{20}
$$

Thus both rows have energy $O_{a,K,\delta}(m)$ at $r=\delta h^{1/6}$. The cluster term $h^2/r^2$ is then of mass order and is not called negligible. At $r=h^{7/48}$, (19)--(20) retain leading energy coefficient one and error $O(h^{41/24})=o(m)$. No physical child factorization has been inferred from these scalar identities.

## Positive original observation

Define the bounded scalar multipliers on the original physical space

$$
A=R^*R,\qquad A_r=R_r^*R_r=R^*c_r^2R,
\qquad M_r=A-A_r=B_r^*B_r.
\tag{21}
$$

They satisfy $0\le A_r\le A\le I$. The cluster derivatives cancel exactly in $A_r$. Equation (10) gives the positive observed defect

$$
\boxed{0\le\Pi(A-A_r)\Pi\le(d+v_r)^2\Pi.}
\tag{22}
$$

The full norm defect is at most $d+v_r$. Pointwise Cauchy--Schwarz for the real row gives $|\nabla M_r|^2\le4\sum_j|\nabla(B_r)_j|^2$, because $\sum_j(B_r)_j^2\le1$. Hence $\|[Q_\beta,M_r]\Pi\|\le2j_r$. Applying (7) to the single real multiplier $M_r$ yields

$$
q[M_r\psi]\le\left(e(d+v_r)+4j_r^2\right)\|\psi\|^2.
\tag{23}
$$

At the critical scale, therefore,

$$
\boxed{
\|(I+H/m)^{1/2}(A-A_r)\Pi\|
\le C_{a,K,\delta}h^{1/12}.
}
\tag{24}
$$

At $r=h^{7/48}$ this improves to $C_{a,K}h^{1/8}$. These form estimates require neither a positive observation lower bound nor global charge invariance of a native spectral interval.

## Positive global return through the cluster row

This section uses the global realization, where every $Q_\beta$ is self-adjoint and preserves $\Pi$. Take the nonnegative even Schwartz time density $k_0$ from the accepted [positive global return](core-frequency-form-return.md), normalized to integral one, with Fourier support in $[-1,1]$. For $\gamma>0$, put $\varrho=\gamma\sqrt m$ and

$$
U_\beta(t)=e^{itQ_\beta/\varrho},\qquad
\mathcal N_{\varrho}(B)
=\frac1{16}\sum_{\beta=1}^{16}
\int k_0(t)U_\beta(t)B U_\beta(t)^*\,dt,
\qquad \Omega_r=\mathcal N_{\varrho}(A_r).
\tag{25}
$$

The subscript $r$ records the geometric cluster scale; $\varrho$ is the distinct charge-frequency width. The map is positive and unital, so $\Omega_r$ is a positive contraction. Its actual source is

$$
(\mathcal X_r\psi)_{\beta,t}=\tfrac14 R_rU_\beta(t)^*\psi,
\qquad \Omega_r=\mathcal X_r^*\mathcal X_r,
\tag{26}
$$

with the measure $k_0(t)dt$. Every pre-return source component has the original compact observation support and exact good cluster geometry. For mass inputs its integrated physical form is $O_{a,K,\delta}(m)\|\psi\|^2$ by (20). No new source label is treated as an independent original state. The corresponding source with $T_r$ in place of $R_r$ is close in the mass-scaled row form norm by (17); no exact factorization of $\Omega_r$ through that substituted source is asserted.

The accepted signed-charge spectral transfer argument gives

$$
\boxed{
\Omega_r\Pi
=1_{[0,(\sqrt\Lambda+\gamma)^2m]}(H)\Omega_r\Pi.
}
\tag{27}
$$

This is a consequence of the definition (25), not an added output projection. For a covariant scalar observation the full sixteen-charge average is Spin(9) invariant and preserves parity, as in the preceding construction.

The original multiplier $A$ has $\|[Q_\beta,A]\Pi\|\le C_a h$, by the same pointwise scalar-row inequality used above and (3). Duhamel on the invariant global input window gives

$$
\|(\mathcal N_{\varrho}(A)-A)\Pi\|
\le C_a h/\varrho.
\tag{28}
$$

The contraction average and preservation of $\Pi$ also give
$\|\mathcal N_{\varrho}(A-A_r)\Pi\|\le d+v_r$. Thus

$$
\|(\Omega_r-A)\Pi\|
\le d+v_r+C_a h/(\gamma\sqrt m).
\tag{29}
$$

The small derivative of the original observation is sufficient here. No global derivative bound for the narrower cluster cutoff is substituted into the time filter.

## Form norm of the strict return

The strict output support upgrades (29) to a physical form comparison. Fix a charge and let $P'=1_{[0,(\sqrt\Lambda+\gamma)^2m]}(H)$. On each signed high-charge output space, $X=(1-P')A\Pi$ solves the actual Sylvester equation
$Q_{\rm out}X-XQ_{\rm in}=(1-P')[Q,A]\Pi$, with signed separation at least $\gamma\sqrt m$. The same positive/negative semigroup proof as in the [local comparison](core-frequency-local-return.md) gives

$$
\|X\|\le C_a h/(\gamma\sqrt m),\qquad
\|H^{1/2}X\|\le C_{a,\Lambda}h(1+\gamma^{-1}).
\tag{30}
$$

For the second estimate, use $Q_{\rm out}X=XQ_{\rm in}+C$ after the first one, and combine the two orthogonal signed outputs. All operators on the input are bounded. This also proves the asserted output graph membership.

Now $(1-P')(\Omega_r-A)\Pi=-X$, whereas the low-output piece has form norm at most $\sqrt{(\sqrt\Lambda+\gamma)^2m}$ times its ordinary norm. Combining (29)--(30), for $0<\gamma\le1$, proves

$$
\boxed{
\|(I+H/m)^{1/2}(\Omega_r-A)\Pi\|
\le C_{a,K,\delta,\Lambda}
\left(h^{1/4}+\frac{h^{1/6}}\gamma\right).
}
\tag{31}
$$

For example $\gamma=h^{1/12}$ gives error $O(h^{1/12})$ and exact output endpoint $(\Lambda+o(1))m$. The charge evolution has finite propagation speed $h$; since $A_r$ is supported in the original annulus, the same positive average has a tail bounded by $C_M(1+\varrho d_0/h)^{-M}$ outside its fixed $d_0$ enlargement. This argument needs no derivative of $A_r$. The output need not retain exact cluster support after the return.

The global spectral-window argument in (28)--(31) is not assigned to a native minimal charge. The native-scope conclusions of this note are (14)--(24), which use only actual physical forms and scalar multiplication.

## Remaining dynamic interface

The original observed row now has a physical cluster reconstruction, a form-small curvature discard, and a positive strict global return through its exact geometric cluster source. The critical cluster scale is admissible at a fixed enlarged mass threshold, while the preceding larger scale retains a submass IMS error. This allows a subsequent child-counting or dynamic argument to choose the scale appropriate to its actual constants.

The output is still the original physical system. Neither a canonical internal child split nor elimination of the external fast Gauss sector follows from these scalar operations. Such a reduction requires its own charge, domain and connection estimates. The positive operator $A$ is not asserted to dominate the identity, and the returned near-mass vectors need not be point-spectrum vectors. The original increasing-rank positive-atom question remains unresolved.

Only accepted own-unit interfaces and the new scalar form, weighted multiplier, graph product and signed spectral arguments above were used. The exact own-unit ENTRY was read in full at the start of this batch. No external research source, numerical research computation, other research unit, partner-local or partner-linked material, or excluded batch source was used.

## Subsequent development

The sixty-first batch constructs the cluster directly on the accepted ordinary canonical coefficient, proves its original positive Gram comparison and supplies a trace estimate for the actual bounded continuous-label maps. The physical reconstruction proved here remains available. See the [new derivation](core-quadratic-canonical-cluster.md).
