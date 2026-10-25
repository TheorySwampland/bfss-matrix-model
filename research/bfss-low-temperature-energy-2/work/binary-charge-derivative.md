# Binary charge derivative

For a binary color split, the quartic horizontal-derivative remainder of the corrected Gauss cubic has norm at most \(C\kappa\sqrt{1+\kappa^2}\,n\Delta/(Ng^2)\). The derivative is the actual natural horizontal derivative, including the motion of the normal fiber. The proof retains the rational charge coefficient and factors its derivative into contracted current rows. It introduces no factor equal to the slow or normal dimension.

The [entry](../ENTRY.md), [input authority](../input/README.md), and [question](../input/21-bfss-low-temperature-energy.md) were read in full. The Markdown style skill was applied. The geometric inputs are [moving normal slice density](moving-normal-slice-density.md) and the binary coefficient of its equation (11d). The algebraic inputs are the corrected cubic in [actual charge Clifford primitive](actual-charge-clifford-primitive.md), the [Gauss connection curvature](gauss-connection-curvature.md) Clifford derivative-row lemma, the [contracted offblock current row](contracted-offblock-current-row.md), and the distinguished-offblock-leg estimate in [intrinsic Gauss cubic norm](intrinsic-gauss-cubic-norm.md). This is a new deduction without independent review. It uses the complete original fermion module; no bound uniform in an arbitrary added auxiliary gauge generator is asserted.

## Binary coefficient and horizontal derivative

Split \(n=n_1+n_2\), and write \(\mathfrak k\) and \(\mathfrak m\) for the block-diagonal and offblock real color spaces. Then

\[
[\mathfrak k,\mathfrak m]\subset\mathfrak m,
\qquad [\mathfrak m,\mathfrak m]\subset\mathfrak k,
\qquad \Delta=2n_1n_2.
\tag{1}
\]

Let \(b\in\mathfrak k^9\), \(Y\in\mathfrak m^9\), and impose the intrinsic normal constraint \(G_b^*Y=0\). Set

\[
G=G_b:\mathfrak m\to\mathfrak m^9,
\quad H=G_Y:\mathfrak m\to\mathfrak k^9,
\quad M=G^*G\succeq g^2I,
\quad B=HM^{-1/2},
\quad \|B\|\le\kappa.
\tag{2}
\]

An operator-norm normal tube supplies \(\kappa=6K/g\). Since \(G\) and \(H\) have orthogonal ranges, the matrix called \(A\) in the slice-density calculation and its geometric normal map \(C\) both vanish. Its \(L\) is the identity. Consequently the actual charge coefficient in the modified slow momentum is exactly

\[
\boxed{
\mathcal A
=\mathsf K M^{-1/2}
=2B(I+B^*B)^{-1}M^{-1/2}
=2H J^{-1},
\qquad J=M+H^*H.
}
\tag{3}
\]

The coefficient \(\mathcal A:\mathfrak m\to\mathfrak k^9\) is distinguished from the vanished geometric matrix in the preceding paragraph. In particular, the full modified slow momentum has no additional normal vector field in this binary case; it retains the natural orthogonal connection and the multiplier \(\mathcal A G_F^{\mathfrak m}\).

Put

\[
Z=G+H=G_{b+Y},
\qquad T=ZJ^{-1},
\qquad P_Z=ZJ^{-1}Z^*.
\tag{4}
\]

The last map is an orthogonal projection on the full ambient spatial-color space. The natural horizontal lift of \(v\in\mathfrak k^9\) is

\[
\boxed{
\mathcal Vv=v+S_Yv,
\qquad
S_Y=GM^{-1}H^*,
\qquad
\|S_Y\|\le\kappa,
\qquad \|\mathcal V\|\le\sqrt{1+\kappa^2}.
}
\tag{5}
\]

The two terms in \(\mathcal Vv\) belong to orthogonal slow and offblock spaces. Therefore, if \(D_v\) denotes this actual horizontal derivative,

\[
D_vZ=G_{\mathcal Vv}.
\]

Differentiating the pseudoinverse coefficient gives the exact identity

\[
\boxed{
D_v\mathcal A
=2P_k\left[
(I-P_Z)G_{\mathcal Vv}J^{-1}
-T(G_{\mathcal Vv})^*T
\right].
}
\tag{6}
\]

Here \(P_k\) projects onto \(\mathfrak k^9\). Formula (6) follows by differentiating \(Z(Z^*Z)^{-1}\); it includes both \(D_vG\) and \(D_vH\). It is not a derivative at fixed \(Y\).

The numerical bounds used below are

\[
\begin{aligned}
\|J^{-1}\|&\le g^{-2},
&\|T\|&\le g^{-1},\\
\|P_kT\|&\le\kappa g^{-1},
&\|P_kP_Z\|&\le\kappa.
\end{aligned}
\tag{7}
\]

Indeed, \(ZJ^{-1/2}\) is an isometry, and \(J\succeq M\). Thus
\(\|HJ^{-1/2}\|\le\|HM^{-1/2}\|\,\|M^{1/2}J^{-1/2}\|\le\kappa\), which proves the two refined bounds in (7). These estimates have no inverse power of \(1-\kappa\).

## A full-output current row

One auxiliary form of the accepted current estimate is useful. Let \(P_{\mathfrak m}\) be the offblock color projection. For arbitrary numerical maps \(M_1,M_2\) into one Majorana coefficient space, define the pure quadratic current

\[
r_a(M_1,M_2P_{\mathfrak m})
=-\frac i2\sum_{b,c}f^{abc}
[\chi(M_1e_b),\chi(M_2P_{\mathfrak m}e_c)].
\]

Then the row may range over all color outputs:

\[
\boxed{
\sum_{a\in\mathfrak{su}(n)}
 r_a(M_1,M_2P_{\mathfrak m})^2
\preceq C n\Delta\,\|M_1\|^2\|M_2\|^2I.
}
\tag{8}
\]

This follows directly from the two accepted cubic lemmas. In three independent Majorana copies, the Hermitian pure cubic

\[
\mathcal S=i\sum_{a,b,c}f^{abc}
\chi_a^{(1)}\chi(P_{\mathfrak m}e_b)^{(2)}\chi_c^{(3)}
\]

has norm squared at most \(Cn\Delta\), by the distinguished-offblock-leg cubic estimate. Apply the degree-three Clifford derivative-row inequality to the entire first copy:
\(\sum_a\{\chi_a^{(1)},\mathcal S\}^*\{\chi_a^{(1)},\mathcal S\}\preceq18\|\mathcal S\|^2I\).
Its derivatives are precisely the independent-copy quadratic currents with one offblock input. Numerical contractions on the other two copies, followed by the same unital CAR contraction that returns them to a common coefficient space, preserve this row bound up to a fixed factor. This gives (8). Interchanging the two input legs changes no bound.

Thus both current-row forms are available: an offblock output row with arbitrary contracted inputs, and a full output row with one offblock-supported input. Overlap between the images of the numerical leg maps is allowed; the exterior quadratic part, rather than an unsymmetrized Majorana product, is essential.

## Corrected cubic structure

Write \(t_{\alpha,Ih}=\Gamma^I_{\alpha\eta}\psi_\eta^h\). In a binary split, an offblock gauge generator contains one slow and one offblock Majorana; its two-offblock-fermion part is zero. After relabeling the two slow color indices, every term of the corrected cubic \(S_\alpha^\sharp\) has the same color tensor

\[
N^{-1/2}\mathcal A_{Ih,a}f^{akc}
\bigl[\psi^h\psi^k\psi^c\bigr]_3,
\qquad h,k\in\mathfrak k,\quad a,c\in\mathfrak m.
\tag{9}
\]

The four terms arising from the identity, color flip, gamma-trace projection, and their product change only fixed spin coefficients, the order of the two slow fermion legs, and a sign. Their numerical coefficients are fixed rational constants, independent of rank, \(b\), and \(Y\). In particular all coordinate derivatives act only on \(\mathcal A\), and every term of the derivative remainder is a fixed spin/spatial contraction of

\[
\frac1N\operatorname{gr}_4
\sum_{\mu,a}
\chi(F e_\mu)\,
\chi\bigl(Q(D_\mu\mathcal A)e_a\bigr)\,
\mathfrak j_a.
\tag{10}
\]

Here \(F,Q\) are numerical maps of uniformly bounded norm, obtained by selecting fixed spin and spatial indices, and \(\mathfrak j_a\) is a contracted pure quadratic current with offblock output \(a\). All its numerical leg maps have uniformly bounded norms. Thus
\(\sum_a\mathfrak j_a^*\mathfrak j_a\preceq Cn\Delta I\).
There are only a fixed number of terms in (10). The notation \(Q\) in this paragraph is a numerical Clifford coefficient map, not a supercharge or the slice matrix \(\mathsf Q\).

For completeness, the fixed spin changes do not move the offblock current leg: the identity term has spin pattern \(\Gamma^I_{\alpha\eta}[\psi^h_\eta\psi^k_\beta\psi^c_\beta]_3\), while the color-flipped term has \(\Gamma^I_{\alpha\eta}[\psi^h_\beta\psi^k_\eta\psi^c_\beta]_3\), with opposite sign. Gamma-trace projection inserts only the finite matrix \(\Gamma^J_{\alpha\eta}(\Gamma^J\Gamma^I)_{\sigma\gamma}/9\). This explains why the same color-row estimates apply after correction.

## First derivative factor

Insert the first term of (6) into (10). The contraction of its first two Clifford factors becomes a quadratic current row with offblock output \(b\), followed by the numerical matrix \(J^{-1}_{ba}\) and the current \(\mathfrak j_a\). For each spatial index, its leg maps are of the form

\[
h\longmapsto F\mathcal V^*e_{Ih},
\qquad
c\longmapsto QP_k(I-P_Z)e_{Ic}.
\tag{11}
\]

The refined factor \(\kappa\) is retained by splitting \(\mathcal Vv=v+S_Yv\). For the first part, \(G_v\) has range in \(\mathfrak m^9\), so

\[
P_k(I-P_Z)G_v=-P_kP_ZG_v.
\tag{12}
\]

The second numerical leg in that contribution therefore has norm at most \(\kappa\), by (7). For the second part, the first leg in (11) contains \(S_Y^*\) and has norm at most \(\kappa\), while the second leg is bounded by one. The accepted offblock-output current row, the finite spatial sum, and the row-column operator inequality consequently give

\[
\left\|\operatorname{gr}_4
\sum_{\mu,a}
\chi(F e_\mu)
\chi\bigl(QP_k(I-P_Z)G_{\mathcal Ve_\mu}J^{-1}e_a\bigr)
\mathfrak j_a\right\|
\le C\kappa\frac{n\Delta}{g^2}.
\tag{13}
\]

The projection \(\operatorname{gr}_4\) costs only the fixed factor eight on products of quadratic currents, by the accepted CAR attenuation formula.

## Second derivative factor

For the second term of (6), expansion of the adjoint bracket derivative gives a current row indexed by \((I,c)\), where \(c\) may now be any color. Its two coefficient maps, up to an irrelevant bracket sign, are

\[
h\longmapsto F\mathcal V^*e_{Ih},
\qquad
b\longmapsto QP_kT P_{\mathfrak m}e_b.
\tag{14}
\]

The second input is explicitly offblock-supported. Equation (8), together with (5) and (7), therefore bounds the squared norm of this full current row by
\(C\kappa^2(1+\kappa^2)n\Delta/g^2\).
The remaining column is
\(\sum_aT_{(I,c),a}\mathfrak j_a\), whose squared row norm is at most \(Cn\Delta/g^2\). Applying the operator row-column inequality and then extracting degree four proves

\[
\left\|\operatorname{gr}_4
\sum_{\mu,a}
\chi(F e_\mu)
\chi\bigl(QP_kT(G_{\mathcal Ve_\mu})^*Te_a\bigr)
\mathfrak j_a\right\|
\le C\kappa\sqrt{1+\kappa^2}\frac{n\Delta}{g^2}.
\tag{15}
\]

The full-output row is the point where an unrestricted full-color Casimir estimate would lose the rank defect. The offblock support of its second input is retained in (14).

## Actual quartic remainder

Define the Hermitian quartic multiplier

\[
R_0^\sharp
=-\frac{i}{32\sqrt N}
\sum_{\alpha,\mu}
[t_{\alpha\mu},D_\mu S_\alpha^\sharp].
\tag{16}
\]

The commutator of a degree-one Clifford element with a degree-three element is twice the degree-four part of their product. Equations (6), (9)–(10), (13), and (15), including the two inherited factors \(N^{-1/2}\), therefore prove

\[
\boxed{
\|R_0^\sharp(b,Y)\|
\le C\kappa\sqrt{1+\kappa^2}
\frac{n\Delta}{Ng^2}.
}
\tag{17}
\]

The constant depends only on the fixed spin and spatial dimensions and on the fixed numerical correction coefficients. The bound is uniform in the child ranks, internal noncommutativity, and the largest eigenvalue of \(M\). It holds pointwise on the binary normal tube, on the full original fermion module. In particular the remainder vanishes at \(Y=0\), consistently with \(\mathcal A=0\) and \(S_Y=0\) there.

The statement bounds the multiplier in (16), not a generic derivative norm of every coefficient separately. It uses the actual horizontal lift and the contracted current products; no factor proportional to the coordinate count is hidden in the constant.

## Boundary

The binary identity \(C=0\) removes the nonlinear normal vector field from the complete modified derivative. For more than two blocks, that vector field is generally present, and (6) does not describe its entire differentiated charge coefficient. No extension to those terms is asserted here.

The corrected cubic and (17) can be inserted into a complete covariant slow-supercharge identity while keeping its longitudinal multiplier and charge square visible. Such a comparison is separate from a heat estimate. The present result neither compares matrix heat traces under a generic connection nor extends a fixed-fiber envelope through a normal Dirichlet compression.
