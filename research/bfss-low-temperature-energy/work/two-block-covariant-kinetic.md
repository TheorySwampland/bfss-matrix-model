# Two-block covariant kinetic control

This note proves a local two-block comparison that retains the internal kinetic coefficient exactly. It uses singlet equivariance before estimating the horizontal metric, removes both real Jacobian drifts by integration by parts, and bounds the normal-connection correction to the internal supersymmetry algebra. The complete [entry](../ENTRY.md), [problem](../input/problem.md), [block normal geometry](block-normal-geometry.md), [quadratic comparison](block-normal-quadratic.md), and [nonlinear completion](block-normal-completion.md) were read.

The conclusion concerns an injective local normal patch. It retains a covariant internal Hamiltonian, not the canonical internal Hamiltonian of [coherent block stability](coherent-block-stability.md). In particular, a product of canonical internal heat traces does not follow from the form estimates below.

## Geometry and measure

Fix two blocks \(N=n_1+n_2\), and write \(d=N^2-1\), \(q=2n_1n_2\). Let \(X=(X_I)\) be block diagonal and put

\[
L_XK=([K,X_I])_I,\qquad G=L_X^*L_X\ge r^2
\tag{1}
\]

on the real off-block anti-Hermitian color space. Work on a chosen smooth reducible branch and an injective normal patch, as specified in [block normal geometry](block-normal-geometry.md#partially-noncommuting-branch). Normal tuples \(Y\) are cross block and satisfy \(L_X^*Y=0\). Assume

\[
a_Y=\max_I\|Y_I\|_{\rm op}\le r/32.
\tag{2}
\]

The tangent space splits orthogonally into all block-diagonal variations and cross-orbit variations. Both the block-diagonal–block-diagonal and the orbit–orbit blocks of the shape operator vanish. For the latter, \([K,[L,X]]\) is block diagonal when \(K,L\) are cross block. Thus, in normalized tangent coordinates,

\[
S_Y=
\begin{pmatrix}0&B\\B^*&0\end{pmatrix},
\qquad
R=1-S_Y,
\qquad
J=\det R=\det(1-B^*B).
\tag{3}
\]

Writing \(C_YK=([K,Y_I])_I\), one may identify \(B=-C_YG^{-1/2}\). Since each commutator is block diagonal,

\[
\|B\|_{\rm op}\le6a_Y/r\le3/16.
\tag{4}
\]

The base-volume factor in a local gauge section is

\[
d\mathrm{vol}_M=w(X)\,dX_{\rm block}\,dg,
\qquad
w(X)=\sqrt{\det_{\mathbb R}G}.
\tag{5}
\]

Here all block-diagonal coordinates are retained. The local branch is an associated bundle over \(SU(N)/S(U(n_1)\times U(n_2))\). Its metric coframe has a triangular shift of the block-diagonal differential by the section connection; this leaves the determinant in (5). Residual block conjugation is an equivariance condition, not a further quotient of the internal coordinates. Thus no additional internal orbit Jacobian is introduced.

## Exact internal coefficient from singlet equivariance

For any bounded \(B\) with \(\|B\|<1\),

\[
\boxed{R^{-2}\ge
\operatorname{diag}(1,-\tfrac12 1).}
\tag{6}
\]

To verify this, apply a singular-value decomposition to \(B\). On a singular-value plane with value \(b\), \(R^{-2}\) has diagonal entries \((1+b^2)/(1-b^2)^2\) and off-diagonal entries of absolute value \(2b/(1-b^2)^2\). The Schur complement after subtracting \(\operatorname{diag}(1,-1/2)\) is \(1/2-1/(3-b^2)\ge0\). Zero singular values and unmatched dimensions satisfy the inequality directly.

For two blocks, the orbital normal connection vanishes:

\[
P_{\rm normal}[K,Y]=0,
\tag{7}
\]

because the commutator of two cross-block matrices is block diagonal. Conjugation invariance of \(J\) and \(w\) consequently gives zero orbital horizontal derivative of both logarithms. On physical singlets, the orbital horizontal derivative is therefore only the fermionic gauge generator \(Q_F(K)\), in the frame that moves with the gauge section.

The complete fermion representation has eight complex adjoint species. The [color Casimir estimate](gram-entropy.md#color-casimir-bound) gives \(\sum_aQ_F(t_a)^2\le24Nd\). An orthonormal orbit tangent frame has generators \(K_p=G^{-1/2}t_p\), so

\[
\sum_p\|Q_F(K_p)u\|^2\le\frac{24Nd}{r^2}\|u\|^2.
\]

Apply (6) to the exact horizontal square after flattening the fiber Jacobian. It follows that

\[
q_{\rm hor}[u]\ge
\frac1{2N}\int\sum_{i\in{\rm block}}
\left|\nabla_i u-\tfrac12(H_i\log J)u\right|^2
-\frac{6d}{r^2}\|u\|^2.
\tag{8}
\]

The measure here is \(w\,dX_{\rm block}\,dy\). The derivative \(\nabla_i\) is the unitary normal-bundle connection, acting on the fast bosons; the internal fermion frame is fixed. Equation (8) has the original internal kinetic coefficient. Optimizing over unrestricted orbital covectors instead would give a reduced internal symbol \((1+BB^*)^{-1}\), discarding the singlet information used in (7).

## Horizontal Jacobian Laplacian

Put \(\ell=\log J\). The required lower bound is

\[
\boxed{\Delta_{\rm block}^{h}\ell\ge-\frac{N^3}{r^2}.}
\tag{9}
\]

Here the Laplacian sums connection-horizontal second derivatives over a flat orthonormal block-diagonal coordinate basis. Restricting the calculations to the block-traceless internal directions gives the same bound.

The following computation includes the motion of the normal vector. Along a straight block-diagonal direction \(H\), choose an intrinsically parallel orthonormal orbit frame \(U=L_X\mathcal K\). At the point being computed, \(\mathcal K=G^{-1/2}\). Set

\[
R_H=L_H\mathcal K,\quad
D_H=U^*R_H,\quad T_H=P_{\rm normal}R_H,\quad
W=C_Y\mathcal K=-B.
\]

Then

\[
U'=T_H,\quad
\mathcal K'=-\mathcal K D_H,\quad
D_H'=T_H^*T_H-D_H^2,\quad
Y'=-UT_H^*Y.
\tag{10}
\]

The last identity is normal parallel transport. The block-color completeness relations imply

\[
\sum_H R_HR_H^*\le\frac N{r^2}1,\qquad
\sum_H R_H^*R_H\le\frac{9N}{r^2}1.
\tag{11}
\]

In particular,

\[
\sum_H\|Y'_H\|^2\le\frac N{r^2}|Y|^2,\qquad
\left\|\sum_HY''_H\right\|\le\frac{7N}{r^2}|Y|.
\tag{12}
\]

For the second assertion, differentiate (10) to obtain
\(Y''_H=-T_HT_H^*Y+2UD_H^*T_H^*Y\). The first sum has norm at most \(N/r^2\), and row/column Cauchy bounds the second sum by \(6N/r^2\).

The mixed block obeys

\[
W'=C_{Y'}\mathcal K-WD_H,
\]

\[
W''=C_{Y''}\mathcal K
-2(C_{Y'}\mathcal K)D_H
+W(2D_H^2-T_H^*T_H).
\tag{13}
\]

The commutator Casimir gives
\(\|C_Z\mathcal K\|_{\rm HS}^2\le2N|Z|^2/r^2\).
Using (11)–(13) yields

\[
\|W\|_{\rm HS}^2\le\frac{2N}{r^2}|Y|^2,\qquad
\sum_H\|W'_H\|_{\rm HS}^2
\le\frac{12N^2}{r^4}|Y|^2.
\tag{14}
\]

Here the first term of \(W'\) uses \(\sum_H\|Y'_H\|^2=\|W\|_{\rm HS}^2\), while the second uses \(\sum_HD_HD_H^*\le N/r^2\).

For clarity, the weighted second-derivative estimate can be checked without commuting unrelated matrices. Set \(\kappa=\|W\|\), \(\delta=1-\kappa^2\), and \(P=(1-W^*W)^{-1}\). The three potentially unfavorable terms in
\(\sum_H\operatorname{Re}\operatorname{Tr}(P W^*W''_H)\), in the order displayed in (13), are bounded above by

\[
\frac{14N^2|Y|^2}{\delta r^4},\qquad
\frac{12N^2|Y|^2}{\delta r^4},\qquad
\frac{12N^2|Y|^2}{\delta r^4}.
\]

For the middle term, cycle the trace and pair \(C_{Y'}\mathcal K\) with \(WP D_H^*\). Since \(P\) commutes with \(W^*W\),
\(\|WP D_H^*\|_{\rm HS}\le\delta^{-1}\|WD_H^*\|_{\rm HS}\).
For the \(D_H^2\) term, use the positive matrix \(PW^*W\) and the two sums in (11). The final term \(-WT_H^*T_H\) is favorable because its weighted trace is nonpositive.

Differentiating \(\ell=\log\det(1-W^*W)\), and using (14), therefore gives

\[
\Delta_{\rm block}^{h}\ell
\ge-
\left[
\frac{100}{\delta}+\frac{48\kappa^2}{\delta^2}
\right]\frac{N^2|Y|^2}{r^4}.
\tag{15}
\]

At \(\kappa\le3/16\) and \(|Y|^2\le9Nr^2/1024\), the coefficient multiplying \(N^3/r^2\) is less than \(0.929\). This proves (9).

## Orbit-volume weight and real drift

Let \(\ell_0=\log w=\tfrac12\operatorname{Tr}_{\mathbb R}\log G\). Since \(L_X\) is affine in the block coordinates,

\[
G'_H=L_H^*L_X+L_X^*L_H,\qquad G''_H=2L_H^*L_H.
\]

The notation above gives

\[
\begin{aligned}
\Delta_{\rm block}\ell_0
&=\sum_H\operatorname{Tr}R_H^*R_H
-\frac12\sum_H\|D_H+D_H^*\|_{\rm HS}^2\\
&\ge-\sum_H\|R_H\|_{\rm HS}^2
\ge-\frac{9Nq}{r^2}.
\end{aligned}
\tag{16}
\]

Normal vertical derivatives annihilate \(\ell_0\), which is independent of \(Y\).

For the complete block-diagonal base, the later [orbit-volume calculation](block-normal-heat.md#singlet-quotient-and-orbit-density) proves the stronger bound \(\Delta_{\rm block}\ell_0\ge0\). The weaker estimate (16) is retained here to keep the displayed constants unchanged; the positive bound can improve them. Restricting the Laplacian to block-traceless internal directions is a separate assertion and is not inferred from full-base positivity.

Flatten \(wJ\) together. In the resulting flat block and normal measure, each unitary normal horizontal lift has zero divergence: its normal connection matrix is skew, and its base component is a constant coordinate vector. Integration by parts is therefore exact:

\[
\begin{aligned}
\frac1{2N}\sum_i
\|\nabla_i v-\tfrac12H_i(\ell+\ell_0)v\|^2
={}&\frac1{2N}\sum_i\|\nabla_i v\|^2\\
&+\int\left[
\frac{\Delta^h_{\rm block}(\ell+\ell_0)}{4N}
+\frac{|\nabla^h_{\rm block}(\ell+\ell_0)|^2}{8N}
\right]|v|^2.
\end{aligned}
\tag{17}
\]

Retain the whole nonnegative gradient square; no mixed gradient term is discarded. Equations (9), (16) imply a scalar cost at most

\[
\frac{9q+N^2}{4r^2}\le\frac{3d}{r^2}.
\tag{18}
\]

Together with (8) and the [vertical Jacobian cost](block-normal-geometry.md#partially-noncommuting-branch) \(11q/r^2\), the full geometric reduction costs at most \(20d/r^2\), while retaining the exact block-diagonal covariant kinetic coefficient.

## Internal supercharge curvature

The unitary connection cannot simply be ignored inside the internal supersymmetry algebra. Let \(i=(I,a)\) run over block-traceless internal coordinates, let \(\pi_i=-i\nabla_i\), and put \(c_{\alpha i}=\Gamma^I_{\alpha\beta}\psi_\beta^a\). For each \(\alpha\),

\[
\{c_{\alpha i},c_{\alpha j}\}=\delta_{ij}.
\]

The connection acts on fast bosons and commutes with internal fermions and the internal superpotential. Repeating the ordinary internal supercharge algebra changes only the kinetic commutator. In the ordered-index convention,

\[
\frac1{16}\sum_{\alpha=1}^{16}Q_\alpha(\nabla)^2
=
H_{\rm int}^{\nabla}
-\frac1{32N}\sum_{\alpha,i,j}
c_{\alpha i}c_{\alpha j}\mathcal R_{ij},
\qquad
\mathcal R_{ij}=[\nabla_i,\nabla_j].
\tag{19}
\]

The averaged gauge term vanishes as in the ordinary BFSS identity. Thus positivity requires bounding the displayed curvature term, rather than asserting \(H_{\rm int}^{\nabla}\ge0\).

For one block pair, the normal curvature is the infinitesimal rotation associated with
\(T_iT_j^*-T_jT_i^*\), up to the sign convention for the rotation representation. Its Clifford-contracted normal-index matrix is

\[
Z=2\sum_\alpha M_\alpha M_\alpha^*
-16\sum_iT_iT_i^*,
\qquad M_\alpha=\sum_i c_{\alpha i}T_i.
\tag{20}
\]

It satisfies the conservative bound

\[
\|Z\|\le\frac{1152(n_1+n_2)}{g_{\rm pair}^2},
\tag{21}
\]

where \(G\ge g_{\rm pair}^2\). Here is the rank estimate behind (21). For one adjoint Majorana species on \(SU(n)\),

\[
\left\|\sum_a c_at_a\right\|^2<2n.
\]

Its square is \(C_{\rm fund}/2-Q_{\rm spin}\cdot t\), with \(C_{\rm fund}=(n^2-1)/n\). Every highest weight \(\lambda\) of the adjoint Clifford representation obeys \(\lambda\le\rho\), since its weights are half-sums of signed positive roots. Tensoring with the defining representation gives coupling eigenvalues
\(\lambda_j+\rho_j-(n-1)/2\ge-3(n-1)/2\). This proves the bound; the dual defining representation has the same estimate. Left and right block factors then give an \(O(\sqrt{n_1+n_2})\) operator norm, not a color-dimension norm. Cauchy over the nine spatial components yields
\(\|M_\alpha\|^2\le36(n_1+n_2)/g_{\rm pair}^2\).
Also \(\sum_iT_iT_i^*\le(n_1+n_2)/g_{\rm pair}^2\). In (20) both terms are positive before their subtraction, which gives (21).

Assume the actual fast oscillator frequencies within this pair satisfy

\[
\omega_{\min}\ge g_{\rm pair}/\sqrt2,\qquad
\omega_{\max}/\omega_{\min}\le2,\qquad
g_{\rm pair}\ge r.
\tag{22}
\]

For example, these hold on a sufficiently small internal-amplitude cone relative to the center separation, with the full quadratic Hessian retained. Different block-pair frequency ratios are irrelevant.

For a matrix-valued angular operator, Cauchy–Schwarz on the normal-index tensor product with the complete fermion space gives

\[
|\langle v,d\rho(Z)v\rangle|
\le\|Z\|\,\|yv\|\,\|\partial_yv\|
\le\frac{\|Z\|}{\omega_{\min}}
\langle N_{\rm b}+E_{\rm B}\rangle_v.
\]

Using \(E_{\rm B}\le n_{\rm f}\omega_{\max}/2\), \(n_{\rm f}=8q\le8d\), and the factor \(1/(32N)\) in (19), one obtains

\[
\boxed{
\pm\frac1{32N}\sum_{\alpha,i,j}
c_{\alpha i}c_{\alpha j}\mathcal R_{ij}
\le
\frac{36\sqrt2}{r^3}N_{\rm b}
+\frac{288d}{r^2}.
}
\tag{23}
\]

Equation (23) is a two-sided quadratic-form inequality, proved by bounding the absolute value of each form expectation. Thus

\[
H_{\rm int}^{\nabla}
\ge-\frac{36\sqrt2}{r^3}N_{\rm b}
-\frac{288d}{r^2}.
\tag{24}
\]

The oscillator zero-point term used in this curvature estimate has acceptable size: its coefficient already contains two inverse powers of the separation. This does not discard an unweighted fast zero-point cancellation.

## Local physical consequence and scope

Assume the two-block quadratic hypotheses of [block-normal quadratic comparison](block-normal-quadratic.md#complete-two-block-normal-fiber), with minimum intertwiner gap \(r\) and \(\kappa=1/2\). Combining its complete frozen estimate with (8), (17), and the vertical Jacobian bound gives, after the full measure is flattened, the actual compact-core singlet inequality

\[
\boxed{
\widetilde H_{N,m}^{\rm tube}
\ge
T_{\rm center}^{\nabla}
+H_{\rm int}^{\nabla}
+\tfrac12N_{\rm b}+F_{\rm exc}
+M_m(X)+M_m(Y)
-\frac{2(1+2\sqrt2)}{r^3}V_{\rm int}
-\frac{500d}{r^2}.
}
\tag{25}
\]

The center kinetic form is nonnegative. The coefficient \(500\) is \(480+11+6+3\). The internal mass may equivalently be included in \(H_{\rm int}^{\nabla}\), with the remaining mass written accordingly.

The estimates first hold on smooth compactly supported equivariant sections over an injective normal patch. They extend to Dirichlet form closures on relatively compact base subpatches; all polynomial internal coefficients are then bounded, the gap is uniform, and the curvature term is controlled by the oscillator form as in (23). A global statement on an unbounded base requires the corresponding joint closed-form argument and is not asserted here.

Under the additional frequency assumptions (22), equation (25), together with (24) and the internal-amplitude repair from coherent block stability, supplies local covariant stability without a fixed loss of the internal kinetic coefficient. It does not identify the covariant internal heat trace with a canonical product. In particular, an ordinary scalar diamagnetic inequality cannot silently retain a noncommuting internal fermion potential through a fast-bundle connection. Global branch selection, localization, collision coverage, and the complete physical heat trace remain additional tasks.

The metric inequality, Jacobian Laplacian, orbit-volume calculation, and Clifford-curvature estimate were independently derived and checked. The complete source passed the [final written audit](two-block-covariant-review.md), including a separate specialist check of the internal supercharge and Clifford–Casimir calculation. The review clarified (23) as a two-sided form inequality and made the frequency hypothesis explicit when combining (24) with (25); neither clarification changed a constant.
