# Diagonal derivative of the graph leakage shift

This note addresses the diagonal part of the [graph leakage shift task](live-graph-shift-task18.md). The graph and its slow/fast projections are fixed as in the [sparse graph bound](live-graph-bound18.md#fixed-projection). The actual diagonal tuple varies. Every norm below uses the physical Hilbert–Schmidt metric, including both orientations of an off-diagonal root. All nine spatial directions are included.

The main estimate is

\[
\boxed{\quad
\|d_DY_0[H]\|_{\rm HS}
\le\frac{2\sqrt\mu\,\sigma^2}{r^2}\,
\|H\|_{\rm diag}.
\quad}
\tag{1}
\]

Its hypotheses are the vertex cap `Σ_j|a_ij|²≤σ²`, the actual fast-gap bound `|d_i−d_j|≥r>0`, and the graph definition of `μ` as the maximum number of common slow neighbors at a fast pair. The leakage is held fixed when differentiating the diagonal tuple; this is exact because its fast output depends only on the slow off-diagonal tuple. The ordinary derivative in (1) need not be transverse. Its orthogonal transverse projection satisfies the same bound.

## Exterior convention

Use the complex bilinear wedge on `C⁹`, with Hermitian norms

\[
|z|^2=\sum_I|z_I|^2,
\qquad
|L|^2=\sum_{I<J}|L_{IJ}|^2.
\tag{2}
\]

For real `d`, contraction means `(ι_dL)_J=Σ_I d_I L_IJ`. In particular, `ι_d(d∧z)=|d|²z−d(d·z)`, and

\[
\|\iota_d:\Lambda^2\mathbb C^9\longrightarrow\mathbb C^9\|=|d|.
\tag{3}
\]

The equality follows by taking `L=(d/|d|)∧z` with `z` a unit vector orthogonal to `d`; the upper bound follows in an orthonormal frame with first axis `d/|d|`. The transpose/bilinear dot in the transversality condition agrees with Hermitian orthogonality because `d` is real.

For nonzero `d`, define

\[
T_dL=\frac{i\iota_dL}{|d|^2},
\qquad
P_d^{(2)}L=\frac{d\wedge\iota_dL}{|d|^2},
\qquad
P_d^{(1)}=I-\frac{dd^T}{|d|^2}.
\tag{4}
\]

Here `P_d^(2)` is the orthogonal projection onto `d∧d^⊥`, and `P_d^(1)` projects onto the transverse vector space. Since the diagonal curl is `C_dz=−i d∧z`, the signs give exactly

\[
d\cdot T_dL=0,
\qquad
C_dT_dL=P_d^{(2)}L,
\qquad
|C_dz+L|^2
=|C_d(z+T_dL)|^2+|(I-P_d^{(2)})L|^2.
\tag{5}
\]

The last identity holds for every `z`, including longitudinal components; the curl kills those components. Thus the translated coordinate is `y=z+T_dL`, with original coordinate `z=y−T_dL`.

## Root orientation

For a fast ordered pair set `d_ij=d_i−d_j` and let `L_ij` be the spatial two-form entry of the Hermitian leakage `P_f(-i[A,A])`. Then `d_ji=−d_ij` and `L_ji=overline(L_ij)`. The factor `i` in (4) is essential:

\[
T_{d_{ji}}L_{ji}
=-i\frac{\iota_{d_{ij}}\overline{L_{ij}}}{|d_{ij}|^2}
=\overline{T_{d_{ij}}L_{ij}}.
\tag{6}
\]

Consequently `(Y_0)_ij=T_{d_ij}L_ij`, with zero slow and diagonal entries, is a Hermitian traceless matrix tuple. It is transverse on each fast root.

## Exact diagonal differential

For a real variation `h` of `d` and fixed `L`, differentiate both numerator and denominator:

\[
\begin{aligned}
(D_hT)_dL
&=\frac{i}{|d|^2}
\left(\iota_hL-2\frac{d\cdot h}{|d|^2}\iota_dL\right)\\
&=\frac{i}{|d|^2}\iota_{R_dh}L,
\qquad
R_d=I-2\frac{dd^T}{|d|^2}.
\end{aligned}
\tag{7}
\]

The matrix `R_d` is an orthogonal reflection. Equations (3) and (7) therefore give the sharp local bound

\[
|(D_hT)_dL|\le\frac{|h|\,|L|}{|d|^2}.
\tag{8}
\]

No spatial dimension factor occurs. For nonzero `h`, equality is attained by a unit decomposable form with one factor parallel to `R_dh`. The numerator and denominator terms in the first line of (7) must be combined to obtain this constant.

Differentiating transversality gives

\[
d\cdot (D_hT)_dL=-h\cdot T_dL.
\tag{9}
\]

Thus the ordinary derivative generally leaves `d^⊥`, even when `h⊥d`. The induced orthogonal connection on the transverse bundle uses `P_d^(1)(D_hT)_dL`, which obeys (8) by contraction. With `h_ji=−h_ij`, equation (7) also gives the Hermitian pairing of the derivative on opposite roots.

## Leakage row bound

Let `a_ik=((A_I)_ik)_I`, `b_ik=|a_ik|`, and `s_i=Σ_k b_ik²≤σ²`. At a fast pair,

\[
L_{ij}=-i\sum_{k\in N_G(i)\cap N_G(j)}a_{ik}\wedge a_{kj},
\qquad
|L_{ij}|^2\le\mu
\sum_{k\in N_G(i)\cap N_G(j)}b_{ik}^2b_{kj}^2.
\tag{10}
\]

The wedge bound is valid for complex spatial vectors, with exactly the norm (2). Summing only over fast `j` and then enlarging the inner endpoint sum proves the required row estimate:

\[
\begin{aligned}
\sum_{j:\,ij\ {\rm fast}}|L_{ij}|^2
&\le\mu\sum_{k\in N_G(i)}b_{ik}^2
\sum_{j:\,ij\ {\rm fast},\ j\in N_G(k)}b_{kj}^2\\
&\le\mu\sum_kb_{ik}^2s_k
\le\mu\sigma^2s_i
\le\mu\sigma^4.
\end{aligned}
\tag{11}
\]

The ordinary row sum also satisfies

\[
\begin{aligned}
\sum_{j:\,ij\ {\rm fast}}|L_{ij}|
&\le\sum_{k\in N_G(i)}b_{ik}\sum_{j\in N_G(k)}b_{kj}\\
&\le\sqrt\Delta\,\sigma\sum_{k\in N_G(i)}b_{ik}
\le\Delta\sigma^2.
\end{aligned}
\tag{12}
\]

These are rowwise estimates, stronger than using only the total Hilbert–Schmidt leakage bound. Hermiticity gives the identical column estimates. If `μ=0`, the leakage and all derivatives considered here vanish.

## Physical derivative norm

A diagonal variation is `H_I=diag(h_1,I,…,h_N,I)`, with `h_i∈R⁹` and `Σ_i h_i=0`. Its physical norm is `||H||²_diag=Σ_i|h_i|²`. Let `J=d_DY_0`. Since `L` is independent of `D`, equation (7) gives

\[
(JH)_{ij}=\frac{i}{|d_{ij}|^2}
\iota_{R_{d_{ij}}(h_i-h_j)}L_{ij}.
\tag{13}
\]

The physical output norm is the sum over ordered fast pairs. Thus, by (8), symmetry under `i↔j`, and (11),

\[
\begin{aligned}
\|JH\|_{\rm HS}^2
&\le\frac1{r^4}\sum_{ij\ {\rm fast,\ ordered}}
|L_{ij}|^2|h_i-h_j|^2\\
&\le\frac2{r^4}\sum_{ij\ {\rm fast,\ ordered}}
|L_{ij}|^2\bigl(|h_i|^2+|h_j|^2\bigr)\\
&=\frac4{r^4}\sum_i|h_i|^2\sum_{j:\,ij\ {\rm fast}}|L_{ij}|^2\\
&\le\frac{4\mu\sigma^4}{r^4}\|H\|_{\rm diag}^2.
\end{aligned}
\tag{14}
\]

This proves (1). A factor of two is already built into the ordered-root output norm: in normalized real root coordinates the physical squared norm is `2Σ_{i<j}|(JH)_ij|²`. It must not be inserted again. The constant two in (1) is sharp for the weighted incidence inequality used in (14); no claim of simultaneous sharpness under every leakage and vertex-cap constraint is needed.

## Adjoint structure

There is a more precise graph operator behind (14). Regard

\[
K_{ij}:\mathbb R^9\longrightarrow\mathbb C^9,
\qquad
K_{ij}h=\frac{i}{|d_{ij}|^2}\iota_{R_{d_{ij}}h}L_{ij}
\tag{15}
\]

as a real-linear map into `C⁹` with its real Hermitian inner product. Let `K_ij^#` be its real adjoint, `W_ij=K_ij^#K_ij`, and `w_ij=|L_ij|²/|d_ij|⁴`. Then `W_ji=W_ij` and `0≤W_ij≤w_ij I_9`. The exact physical adjoint and squared derivative are

\[
(J^*Z)_i=2\sum_{j:\,ij\ {\rm fast}}K_{ij}^{\#}Z_{ij},
\qquad
(J^*JH)_i=2\sum_{j:\,ij\ {\rm fast}}W_{ij}(h_i-h_j).
\tag{16}
\]

The first formula assumes the output tuple `Z` has Hermitian pairing. Its color sum vanishes, so the adjoint already lies in the traceless diagonal tangent space. If `L_w` denotes the scalar weighted graph Laplacian with edge weight `w_ij`, this gives

\[
J^*J\le2(L_w\otimes I_9),
\qquad
\|J\|^2\le2\|L_w\|
\le4\max_i\sum_jw_{ij}
\le\frac{4\mu\sigma^4}{r^4}.
\tag{17}
\]

This refinement retains the actual gaps and weighted graph instead of replacing them by their worst values. It also proves the same norm bound for the adjoint, which is the derivative that enters a triangular-coordinate kinetic connection.

## Derivative row and column sum

The complete diagonal derivative also has a rank-independent row/column estimate as a family of color matrices. Let `h^a`, for `1≤a≤N−1`, be an orthonormal basis of real traceless diagonal color vectors. Use the orthonormal physical diagonal variations `H^(a,K)_i=h_i^a e_K`, with `1≤K≤9`, and put `J_(a,K),I=(JH^(a,K))_I`. These are Hermitian color matrices. Define the rectangular complex matrix `C`, with row index `i` and column index `(j,K,I)`, by

\[
C_{i;(j,K,I)}=(K_{ij}e_K)_I,
\qquad
K_{ij}=0\quad\hbox{when }ij\hbox{ is not fast}.
\tag{18}
\]

Thus `C` has `N` rows and `81N` columns. At each color pair `(i,j)`, its coefficients list the nine-by-nine spatial matrix of `K_ij`; it is an auxiliary organization of the derivative coefficients, rather than the physical map `J` itself.

The contraction identity gives the exact Frobenius square

\[
\|K_{ij}\|_F^2
=\frac1{|d_{ij}|^4}\sum_{K=1}^9|\iota_{R_{d_{ij}}e_K}L_{ij}|^2
=\frac{2|L_{ij}|^2}{|d_{ij}|^4}.
\tag{19}
\]

The sum over all spatial input directions in (19) counts each two-form coefficient exactly twice, not nine times. Diagonal completeness yields
`Σ_a(h_i^a−h_j^a)(h_j^a−h_k^a)=δ_ij+δ_jk−δ_ik−1`.
Since `K_ii=0` and `K_jk=−overline(K_kj)`, this proves the exact color-matrix identity

\[
\sum_{a,K,I}J_{(a,K),I}^{\,2}
=CC^*+\operatorname{diag}(CC^*).
\tag{20}
\]

Block Schur estimation of `C` by the scalar matrix with entries `||K_ij||_F`, followed by (12), gives `||C||≤√2 Δσ²/r²`. Equations (11) and (19) give `max_i(CC*)_ii≤2μσ⁴/r⁴`. Hence

\[
\boxed{\quad
\left\|\sum_{a,K,I}J_{(a,K),I}^{\,2}\right\|
\le\frac{2(\Delta^2+\mu)\sigma^4}{r^4}.
\quad}
\tag{21}
\]

Because every `J_(a,K),I` is Hermitian, the row and column sums coincide with the displayed positive matrix. This is a bound on the whole derivative family in a different operator organization from (1); it is not an improved Hilbert-operator constant for `J`.

## Frequency-weighted trace

Let `ω_ij=|d_ij|`, and let `Ω` multiply every ambient fast output vector component at root `ij` by `ω_ij`. This is a scalar positive weight on all nine spatial components; it does not assert a physical harmonic restoring force in the longitudinal direction. The trace below is the real Hilbert-space trace in the physical coordinate metrics.

Using the physical orthonormal diagonal basis from (18), incidence completeness gives `Σ_a(h_i^a−h_j^a)²=2`. Summing the spatial input directions then uses the exact factor two in (19). Consequently,

\[
\begin{aligned}
\operatorname{Tr}_{\mathbb R}(\Omega JJ^*)
&=\sum_{a,K}\|\Omega^{1/2}JH^{(a,K)}\|_{\rm HS}^2\\
&=\sum_{ij\ {\rm fast,\ ordered}}
\omega_{ij}
\left(\sum_a(h_i^a-h_j^a)^2\right)
\left(\sum_K|K_{ij}e_K|^2\right)\\
&=4\sum_{ij\ {\rm fast,\ ordered}}
\frac{|L_{ij}|^2}{\omega_{ij}^3}.
\end{aligned}
\tag{22}
\]

There is no additional root factor or factor counting the nine spatial coordinates. The global form of (10), obtained by summing the two endpoint indices before the common-neighbor index, is `Σ_ij,fast |L_ij|²≤μΣ_k s_k²`. Hence

\[
\boxed{\quad
\operatorname{Tr}_{\mathbb R}(\Omega JJ^*)
\le\frac{4\mu}{r^3}\sum_i s_i^2
\le\frac{4N\mu\sigma^4}{r^3}.
\quad}
\tag{23}
\]

The weighted operator norm follows separately from the incidence argument in (14), now with edge weight `|L_ij|²/ω_ij³`:

\[
\boxed{\quad
\|\Omega^{1/2}J\|
\le\frac{2\sqrt\mu\,\sigma^2}{r^{3/2}}.
\quad}
\tag{24}
\]

If the output is projected onto its transverse subspace, `Ω` commutes with that projection. Both upper bounds remain valid, while (22) becomes an inequality unless the discarded longitudinal derivative vanishes.

## Scope

The derivative above is exact for a fixed graph and its actual variable diagonal tuple, on an open region where every retained fast gap is nonzero. The estimates use a lower bound on those actual gaps. They do not differentiate the graph decision across a threshold, and they do not replace the diagonal coordinates by a single axial direction.

The shift and its ordinary ambient derivative are well defined in the original physical metric. Equation (9) must be retained when expressing them in a moving transverse frame. The induced transverse connection, the derivative of that frame, and any gauge-slice metric still require their own accounting. These estimates alone establish neither a physical moving chart nor a heat comparator and do not remove the paired half-Yukawa term or any other retained interaction.

An independent analytic checker verified all 21 displays preceding the frequency-weighted extension, including the contraction/reflection identity, Hermitian pairing, failure of ordinary derivative transversality, leakage row bound, exact adjoint, and derivative-family row/column identity and constant. The frequency-weighted extension is checked separately with the same real-coordinate convention.
