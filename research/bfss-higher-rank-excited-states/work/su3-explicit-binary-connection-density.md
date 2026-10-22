# SU(3) explicit binary connection and density

Date: 2026-10-22. Batch: 075. This note supplies the missing first normal-connection and slow-density constants for the actual binary \(2+1\) chart. It converts the covariant metric of [SU(3) explicit binary normal geometry](su3-explicit-binary-normal-geometry.md) into a comparison with independent child Cartesian derivatives and canonical horizontal center derivatives, with a loss decaying as \(r^{-1}\). The full coarse orbit covector and the entire Clifford module are retained.

The exact coordinate differential and density are those of [multi-child ungauged normal form](multi-child-ungauged-normal-form.md), equations (14)–(18). The numerical Gram, normal-angle and inverse bounds from the batch-074 geometry note are used as fixed inputs. The research [entry](../ENTRY.md) was read fully. No previous numerical calculation is rerun.

## Result

Use the notation of the geometry note: \(b=C+B\) is the block-diagonal base, \(r=|C|\), and \(Y\in N_b\) is the actual normal coordinate. Choose the final cone
\[
\boxed{\qquad |B|\le r/4096,\qquad |Y|\le1,\qquad r\ge32.\qquad}
\tag{1}
\]
This is contained in the larger cone used for the batch-074 constants.

Write \(z\in N_C\) for the scalar-normal coordinate and \(Y=T_bz\). Let \(p_b\) mean the independent Cartesian child covectors together with the canonical horizontal center covector. Let \(p_z\) be the fast covector, and let
\[
k=S^{-1/2}\eta
\]
retain the full coarse orbit covector \(\eta\). Define the reference kinetic density and form by
\[
t_{\mathrm{ref}}[u]
=\tfrac12\left(|p_bu|^2+|p_zu|^2+|ku|^2\right),
\qquad
T_{\mathrm{ref}}[u]=\int t_{\mathrm{ref}}[u].
\tag{2}
\]
The reference measure is base Lebesgue measure, normal fiber measure and invariant flag measure, after exact half-density flattening.

The connection and density constants proved below are
\[
\boxed{\displaystyle
\|C_t\|\le3/r,\qquad
|d_b\log j|\le7/r,\qquad
|\nabla_z\log j|\le12/r^2,\qquad
|d\log j|_{\mathrm{ref}}\le8/r.}
\tag{3}
\]
The orbital derivative of \(j\) is zero exactly. If \(\mathsf A\) is the exact inverse-metric map from \((p_b,p_z,k)\) to ambient orthonormal covectors, then
\[
\boxed{\displaystyle
\|\mathsf A-I\|\le4/r,\qquad
|\mathsf A\,d\log j|\le9/r.}
\tag{4}
\]
Consequently the actual flattened kinetic form satisfies
\[
\boxed{\displaystyle
T_{\mathrm{flat}}[u]
\ge\int(1-9/r)t_{\mathrm{ref}}[u]
-\frac{81}{8}\int r^{-1}|u|^2.}
\tag{5}
\]
For a uniform lower onset \(r\ge R\ge32\), this implies
\[
T_{\mathrm{flat}}[u]\ge(1-9/R)T_{\mathrm{ref}}[u]
-\frac{81}{8R}\|u\|^2.
\tag{6}
\]
An upper comparison from the same calculation is
\[
T_{\mathrm{flat}}[u]
\le\int(1+10/r)t_{\mathrm{ref}}[u]
+11\int r^{-1}|u|^2.
\tag{7}
\]
These first-derivative estimates deliberately use a scalar loss of order \(r^{-1}\). No second-density derivative or integrated \(O(r^{-2})\) scalar-potential estimate is asserted.

## Projection derivative

Let \(L\) be the external orbit map, \(S=L^*L\), and set
\[
P=\Pi_b=I-LS^{-1}L^*,\qquad Q=\Pi_C.
\]
Here \(P,Q\) denote normal-space projections, not supercharges. The inherited constants are
\[
\|L\|\le5r/4,\qquad s_{\min}(L)\ge6r/5,\qquad
\|P-Q\|\le1/50.
\tag{8}
\]
The linearity of \(L\) in the block-diagonal base and the Hilbert–Schmidt commutator inequality give
\[
\|dL[\dot b]\|\le\sqrt2\,|\dot b|.
\]
The derivative of an orthogonal range projection is off diagonal with respect to its range and kernel. Its two off-diagonal blocks are adjoints, so its norm is the norm of one block. Therefore
\[
\|dP[\dot b]\|
\le\frac{\|dL[\dot b]\|}{s_{\min}(L)}
\le\frac{6}{5r}|\dot b|.
\tag{9}
\]
For the scalar-center projection, \(Q\) is \(I-e e^T\) on the spatial factor, tensored with the external color identity. Since \(|de|\le|dC|/r\),
\[
\|dQ[\dot b]\|\le|\dot b|/r.
\tag{10}
\]
These estimates are intrinsic operator bounds; no derivative of an arbitrary local orthonormal frame is introduced.

## Canonical normal connection

Use the full Kato orthogonal intertwiner
\[
\mathcal U_b=
\bigl[PQ+(I-P)(I-Q)\bigr]
\bigl[I-(P-Q)^2\bigr]^{-1/2}.
\tag{11}
\]
It sends \(N_C\) to \(N_b\), and its restriction to \(N_C\) is the canonical isometry \(T_b\) of the normal form. Put
\[
\mathcal A=PQ+(I-P)(I-Q),\qquad
\mathcal D=I-(P-Q)^2.
\]
The projection identities imply \(\|\mathcal A\|\le1\), while (8) gives
\[
\mathcal D\ge(2499/2500)I,\qquad
\|\mathcal D^{-1/2}\|<1001/1000.
\]
Equations (9)–(10) give
\[
\|d\mathcal A\|\le\frac{11}{5r},\qquad
\|d\mathcal D\|\le\frac{11}{125r}.
\]
For a positive matrix with lower bound \(mI\), the resolvent-integral formula for the inverse square root gives
\[
\|d(\mathcal D^{-1/2})\|
\le\tfrac12m^{-3/2}\|d\mathcal D\|.
\]
Here the prefactor is less than one. Hence
\[
\|d\mathcal U_b\|
\le\frac{1001}{1000}\frac{11}{5r}+\frac{11}{125r}
<\frac3r.
\tag{12}
\]

When \(z\in N_C\) is transported by the canonical horizontal connection, its ambient derivative is normal to \(N_C\) and has norm at most \(|z|/r\), by (10). Since \(\mathcal U_b\) sends \(N_C^\perp\) to \(N_b^\perp\), this latter derivative contributes no \(N_b\)-component to \(d_bY\). Thus the normal connection in the exact differential obeys
\[
\|C_t\|\le3|Y|/r\le3/r.
\tag{13}
\]
The full ambient derivative, including its orbit-range component, obeys the slightly larger bound
\[
|d_bY|\le4|Y|/r.
\tag{14}
\]
In particular, the child directions in \(p_b\) are still ordinary independent Cartesian derivatives. Only the scalar-center factor uses the explicitly specified canonical horizontal connection.

## Slow density derivative

For a binary partition the exact density matrix is
\[
\mathsf H=S^{1/2}-C_\ell\mathcal A_0,\qquad
j=|\det_{\mathbb R}\mathsf H|,
\tag{15}
\]
where
\[
\mathcal A_0w=[Y,w]_{\mathbb R},\qquad
C_\ell\dot b=-S^{-1/2}(dL[\dot b])^*Y.
\]
The determinant has four real factors. The batch-074 bounds give
\[
\|\mathsf H^{-1}\|\le16/(19r),\qquad
\|\mathcal A_0\|\le\sqrt2|Y|,\qquad
\|C_\ell\|\le\frac{5\sqrt2}{6r}|Y|.
\tag{16}
\]

Since \(S=L^*L\),
\[
\|dS\|\le2\|L\|\|dL\|
\le\frac{5\sqrt2}{2}r.
\]
The Sylvester equation for \(dS^{1/2}\), together with \(S^{1/2}\ge6r/5\), gives
\[
\|dS^{1/2}\|\le\frac{25\sqrt2}{24}<\frac32.
\]
Differentiating its inverse gives
\[
\|dS^{-1/2}\|
\le\frac{25}{24r^2}.
\tag{17}
\]
In taking a slow derivative of \(C_\ell\), \(dL[\dot b]\) is constant in independent base Cartesian directions. Using (14) and (17),
\[
\|d_bC_\ell\|
\le\left(\frac{25\sqrt2}{24}
+\frac{20\sqrt2}{6}\right)\frac{|Y|}{r^2}
<7|Y|/r^2.
\]
Also
\[
\|d_b\mathcal A_0\|\le4\sqrt2|Y|/r<6|Y|/r.
\]
Consequently, on \(|Y|\le1\),
\[
\|d_b\mathsf H\|
\le\frac32+\frac{18}{r^2}\le2
\qquad(r\ge32).
\tag{18}
\]
Differentiating the real determinant now gives the full slow first-derivative bound
\[
|d_b\log j|
\le4\|\mathsf H^{-1}\|\|d_b\mathsf H\|
\le\frac{128}{19r}<\frac7r.
\tag{19}
\]
This bound is for the norm of the differential over the complete slow base, rather than one coordinate at a time, so no additional factor for the thirty-six slow coordinates is needed.

The inherited fast bound is
\[
|\nabla_z\log j|=|\nabla_Y\log j|
\le12|Y|/r^2\le12/r^2.
\tag{20}
\]
Gauge invariance makes the full orbital derivative of \(j\) vanish. Combining (19)–(20) proves
\[
|d\log j|_{\mathrm{ref}}^2
\le49/r^2+144/r^4\le64/r^2.
\tag{21}
\]

## Decaying metric comparison

Put \(p_h=p_b-C_t^*p_z\). The exact ambient covectors are
\[
\xi_t=p_z,\qquad
\xi_\ell=\mathsf H^{-*}(S^{1/2}k-\mathcal A_0^*p_h),
\qquad
\xi_s=p_h-C_\ell^*\xi_\ell.
\tag{22}
\]
The coefficient estimates, now keeping their radius dependence instead of replacing it by a fixed cone constant, are
\[
\begin{aligned}
\|C_t\|&\le3/r,&
\|C_\ell\|&\le6/(5r),&
\|\mathsf H^{-*}\mathcal A_0^*\|&\le6/(5r),\\
\|\mathsf H^{-*}S^{1/2}-I\|&\le3/r^2.
\end{aligned}
\tag{23}
\]
For the last inequality, the relative perturbation has norm at most \(2/r^2\), and its inverse series gives \( (2/r^2)/(1-2/r^2)\le3/r^2\).

Expanding (22) with \(p_h=p_b-C_t^*p_z\), and using \(r\ge32\), yields
\[
\begin{pmatrix}
|\xi_s-p_b|\\
|\xi_\ell-k|
\end{pmatrix}
\le\frac1r
\begin{pmatrix}
1/20&61/20&5/4\\
6/5&1/8&1/10
\end{pmatrix}
\begin{pmatrix}|p_b|\\|p_z|\\|k|\end{pmatrix}.
\tag{24}
\]
For example, the unrounded first row is
\[
\left(
\frac{36}{25r^2},\
\frac3r+\frac{108}{25r^3},\
\frac6{5r}+\frac{18}{5r^3}
\right),
\]
and the unrounded second row is
\[
\left(\frac6{5r},\frac{18}{5r^2},\frac3{r^2}\right).
\]
The squared Frobenius norm of the numerical matrix in (24) is \(19733/1600<16\). Since \(\xi_t=p_z\), the full inverse-metric map therefore satisfies
\[
\|\mathsf A-I\|\le4/r,\qquad
(1-4/r)^2|v|^2\le|\mathsf A v|^2\le(1+4/r)^2|v|^2,
\tag{25}
\]
where \(v=(p_b,p_z,k)\). This comparison includes arbitrary orbital covectors. Imposing Gauss invariance afterwards does not change its constants.

## Exact half-density square

Let \(\ell=d\log j\), expressed in the reference covectors. The exact flattened kinetic form is
\[
T_{\mathrm{flat}}[u]
=\frac12\int\left|
\mathsf A\left(pu+\frac i2\ell\,u\right)\right|^2,
\tag{26}
\]
where \(p=(p_b,p_z,k)\). This identity follows directly from applying derivatives to \(j^{-1/2}u\); it uses no integration by parts. Any unitary Clifford connection is retained inside \(p\), and the scalar \(j\) commutes with it.

Equations (21) and (25) give, for \(r\ge32\),
\[
|\mathsf A\ell|\le(1+4/r)\frac8r\le\frac9r.
\tag{27}
\]
Apply the pointwise Hilbert-space Young inequality with parameter \(1/r\). The lower bound in (26) is
\[
(1-1/r)\frac12|\mathsf A pu|^2
-\frac{r-1}{8}|\mathsf A\ell|^2|u|^2.
\]
Using (25) and (27), together with
\[
(1-1/r)(1-4/r)^2\ge1-9/r,
\]
proves (5). The corresponding upper Young inequality uses
\[
(1+1/r)(1+4/r)^2\le1+10/r,\qquad
\frac{81(r+1)}{8r^2}\le11/r
\quad(r\ge32),
\]
and proves (7).

These are quadratic-form estimates. They begin on the invariant smooth compact core in the stated chart and pass to its physical form closure. No truncation of the orbital or Clifford variables is used, and no derivative of an unknown spectral projection enters the argument.

## First vacuum-matrix consequence

For possible use in a later extraction estimate, the same first derivatives give two immediate finite-matrix bounds. In scalar-normal covariant coordinates,
\[
\widehat\Omega=T_b^*(I_9\otimes S^{1/2})T_b
\]
satisfies
\[
\|d_b\widehat\Omega\|
\le\frac32+2\left(\frac3r\right)\left(\frac54r\right)=9,
\qquad
\widehat\Omega\ge6r/5.
\tag{28}
\]
For a normalized real Gaussian in thirty-two fast variables and any unit slow direction, differentiation of its covariance gives
\[
\|d_bg_{\widehat\Omega}\|^2
=\frac18\operatorname{tr}\left[
\left(\widehat\Omega^{-1/2}
(d_b\widehat\Omega)\widehat\Omega^{-1/2}\right)^2\right]
\le\frac{225}{r^2}.
\]
The normalized radial cut used in the batch-074 note therefore has bosonic directional derivative norm at most \(31/r\) for \(r\ge112\), using its normalization lower bound \(\sqrt{255/256}\). If the full sum of squared derivatives over the thirty-six slow coordinates is needed, these directional bounds give \(90/r\) for the uncut Gaussian and \(186/r\) for the normalized cut Gaussian. The latter distinction matters in a charge product-rule budget.

For the one-particle fermion matrix
\(\mathcal D=\sum_iK_i\otimes\gamma^i\), one has
\[
\|d_b\mathcal D\|\le3\sqrt2,\qquad
|\mathcal D|\ge9r/8.
\]
The differential of its polar complex structure consequently obeys
\[
\|d_bJ_F[\dot b]\|\le\frac{3\sqrt2}{9r/8}|\dot b|<\frac4r|\dot b|.
\tag{29}
\]
These are first derivatives of the covariance and one-particle complex structure. They do not by themselves give a numerical derivative bound for the prescribed many-body fermion vacuum section with its fixed phase. No such section bound is asserted in this note.

## Scope

Equations (3)–(7) close the requested first-connection and half-density part of the actual binary kinetic comparison with constants \(C_{\mathrm{kin}}=9\) and scalar loss \(81/(8r)\). In particular the kinetic loss decays with radius; it is not the fixed \(1/10\) loss of the earlier covariant cone comparison.

The child Cartesian graph, normal oscillator, fermion and potential terms must still be combined in the full SU(3) Hamiltonian estimate. This note supplies that assembly with a numerical kinetic input while retaining the orbit, canonical horizontal center connection and all Clifford components. It does not on its own claim the full physical gap or the retained extraction-graph constant.
