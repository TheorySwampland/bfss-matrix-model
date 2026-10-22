# SU(2) numerical charge coefficient

Date: 2026-10-22. Batch: 073. This note gives explicit retained and off-diagonal charge constants for the same physical cut vacuum and principal-axis tube as the [explicit active complement gap](su2-explicit-active-complement-gap.md). It supplies the coefficient input for the [numerical local charge lift](su2-numerical-local-charge-lift.md). No global hybrid cover or background resolvent constant is asserted.

The research [entry](../ENTRY.md) was read fully. The exact differential and density are those of [principal-axis geometry](su2-principal-axis-geometry.md). The leading retained orbit-spin/density cancellation and physical charge convention are those of [fixed-rank retained supercharge](fixed-rank-retained-supercharge.md), equations (5), (9), and (13). Only their present numerical SU(2) specialization is developed.

## Numerical statement

Use the half-density physical principal-axis chart

\[
X=(re,z_2,z_3),\qquad Z=(z_2,z_3),\qquad e^TZ=0,
\qquad r\ge L\ge64,\qquad s=|Z|<1.
\tag{1}
\]

Let \(T f=\chi f\) be the normalized cut-vacuum embedding specified in the linked gap note, with support \(s\le3/4\), and put \(P=TT^*\), \(Q=1-P\). The unchanged rank-three macro coordinate is \(y\in\mathbb R^9\). For one fixed physical charge, use the complete product charges

\[
S_o^2=H_2+T_y,\qquad S_f^2=T_x+T_y,
\qquad \mathcal V_f:\ \|f\|_{\mathcal V_f}^2
=\|f\|^2+\tfrac12\|\nabla_{x,y}f\|^2.
\tag{2}
\]

Here \(x=re\), and horizontal derivatives in the moving fast bundle are understood. The embedding is even, so the macro charge intertwines exactly. Define

\[
\Delta=T^*S_oT-S_f,\qquad B=QS_oT,\qquad U=T^*S_oQ.
\tag{3}
\]

The following constants are valid on the physical compact core and extend to the indicated graph domains:

\[
\boxed{
\begin{aligned}
\|Bf\|&\le145L^{-1}\|f\|_{\mathcal V_f},\\
\|Uw\|&\le210L^{-3/2}\|S_ow\|,\qquad Pw=0,\\
\|\Delta f\|&\le3L^{-5/2}\|f\|_{\mathcal V_f}.
\end{aligned}}
\tag{4}
\]

The complementary estimate uses the actual form inequality from the gap note:

\[
\|S_ow\|^2\ge\frac25\|\nabla_x^{\rm hor}w\|^2
+\frac12\|r^{1/2}w\|^2+T_y[w],\qquad Pw=0.
\tag{5}
\]

No macro-momentum cutoff or child spectral assumption occurs in these estimates.

## Cut Gaussian and its derivative

Write \(\omega=\sqrt2r\) and

\[
g_r(Z)=(\omega/\pi)^4e^{-\omega s^2/2},\qquad
\chi=c(r)^{-1}\kappa(s)g_r(Z)\Omega(e),\qquad
c(r)^2=\|\kappa g_r\|^2.
\tag{6}
\]

The fixed cutoff equals one on \(s\le1/2\), vanishes on \(s\ge3/4\), and satisfies \(|\kappa'|\le20\). The gap note gives

\[
c(r)^2\ge255/256,\qquad
\tau(r):=\int_{s>1/2}|g_r|^2\le256e^{-\sqrt2r/8}.
\tag{7}
\]

Also \(r\sqrt{\tau(r)}\le4\) for \(r\ge64\): the displayed upper bound for this expression is decreasing there and is less than four at 64. Conditional Gaussian moments therefore satisfy

\[
m_2:=\langle s^2\rangle_\chi\le\frac6r,\qquad
m_4\le\frac{37}{r^2},\qquad
m_6\le\frac{256}{r^3}.
\tag{8}
\]

For example, the uncut moments are \(4\sqrt2/r\), \(36/r^2\), and \(180\sqrt2/r^3\); division by \(255/256\) gives (8).

Normalization is included when differentiating the bosonic factor:

\[
\partial_r(c^{-1}\kappa g_r)
=-\frac{s^2-m_2}{\sqrt2}\,c^{-1}\kappa g_r.
\tag{9}
\]

Thus \(\|\partial_r\chi\|\le5/r\). Its weighted squared norm is bounded by
\(\tfrac12(m_6+m_2^3)\le236/r^3\).

For a unit angular tangent, the spinor rotation generator has norm \(1/2\) on each real sixteen-dimensional fast-color spinor space. Its Clifford implementer has norm at most two per fast color, hence at most four for the two colors. Consequently each unit Cartesian tangent derivative of \(\Omega(e)\) has norm at most \(4/r\). The phase convention has zero Berry coefficient. The radial Gaussian is invariant under the normal-frame connection. Combining one radial and eight angular directions gives

\[
\boxed{\quad
\|\nabla_x^{\rm hor}\chi\|\le\frac{13}{r},\qquad
\|s\nabla_x^{\rm hor}\chi\|\le\frac{36}{r^{3/2}}.
\quad}
\tag{10}
\]

Indeed the squared constants may be taken as \(25+8\cdot16=153<169\) and \(236+8\cdot16\cdot6=1004<1296\).

## Exact extra principal symbol

Put

\[
A=Z/r,\qquad D=(I_2-A^TA)^{-1},\qquad
t=s^2/r^2\le1/4096.
\tag{11}
\]

In the exact principal-axis inverse differential, the slow angular covector \(p_{\rm ang}\) acquires the additional ambient covector

\[
F p_{\rm ang}
=\bigl(AD A^Tp_{\rm ang},\ eD A^Tp_{\rm ang}\bigr).
\tag{12}
\]

The first component is in the slow color; the two columns of the second component are in the fast colors. Formula (12) already vanishes on radial slow covectors. The macro symbol is unchanged.

For the actual charge normalization, Clifford multiplication by a real ambient covector \(v\) has operator norm \(|v|/\sqrt2\). Hence

\[
\|F\|_{\rm HS}^2
\le\frac{s^2(1+t)}{r^2(1-t)^2},\qquad
\left(\sum_{j=1}^9\|b_j\|_{\rm fast,op}^2\right)^{1/2}
\le2r^{-3/2},
\tag{13}
\]

where

\[
Bf=\sum_{j=1}^9b_j\nabla_{x_j}f+b_0f,
\qquad b_j=Q\,c(F_j)\chi.
\tag{14}
\]

Here \(c\) denotes charge Clifford multiplication. Inequality (13) follows by integrating the pointwise Clifford norm and using \(m_2\le6/r\); the factor before \(r^{-3/2}\) is less than two. It bounds a row operator on the nine slow derivative components, rather than only one directional symbol.

## Multiplier inventory

At a point choose an orthonormal normal frame parallel in the relevant slow direction. The exact differential, Gauss substitution and half-density transformation leave the following multiplier contributions to \(S_oT-TS_f\). The estimates below are made before the final projection \(Q\), which has norm one.

| Contribution | Bound on its action on a unit slow Clifford vector |
|---|---:|
| Ordinary slow charge differentiating \(\chi\) | \(30/r\) |
| Extra principal symbol (12) differentiating \(\chi\) | \(72/r^{5/2}\) |
| Exact two off-axis Gauss-spin terms | \(32/r\) |
| Exact half-density multiplier | \(4/r\) |
| Quadratic fast bracket in the charge | \(4/r\) |
| Frozen fast charge acting on the cutoff | \(64/r\) |

The first row uses \((3/\sqrt2)\|\nabla_x\chi\|<30/r\). For the second, the pointwise norm in (13), followed by (10), gives even \(36/r^{5/2}\); the stated allowance is larger.

Each geometric off-axis Gauss generator is a sum of sixteen Majorana bilinears of norm \(1/2\), so its norm is at most eight. Its exact coefficients contain \(r^{-1}D\) and \(r^{-1}AD\). Since \(t\le1/4096\), summing the two generators and the two ambient rows is bounded by \(32/r\).

For \(j=r^2\det(I_2-Z^TZ/r^2)\),

\[
\partial_r\log j=\frac2r(\operatorname{tr}D-1),\qquad
\nabla_Z\log j=-2r^{-2}ZD.
\tag{15}
\]

The combined derivative norm is less than \(8/r\); the factor \(1/2\) from half-density conjugation and the charge Clifford norm give the fourth row. There is no horizontal angular density derivative.

The SU(2) quadratic charge bracket is a decomposable two-form in the two fast color vectors. Its norm is at most \(|z_2\wedge z_3|\le s^2/2\), hence its vacuum norm is at most \(\sqrt{m_4}/2<4/r\). The frozen uncut fast charge kills its vacuum. Its only cutoff term has norm at most
\(20\sqrt{\tau}/(\sqrt2 c)\le64/r\), proving the last row.

There is no internal child-curvature term or fast-color triangle term in this SU(2) refinement. The normal-frame connection annihilates the radial bosonic section; the remaining fermion-section derivative is already included in (10). Thus the inventory gives

\[
\boxed{\quad \|b_0\|_{\rm fast,op}\le144r^{-1}.\quad}
\tag{16}
\]

In fact the displayed total is \(134/r+72/r^{5/2}<135/r\) at \(r\ge64\). The larger constant leaves room without introducing an unspecified coefficient.

## Adjoint coefficient

The required derivative of (13) can be computed directly, without estimating nine unrelated coordinate derivatives. With fast vectors parallel transported, for a Cartesian slow direction \(h\),

\[
\nabla_h A=-\frac{eA^Th+(e\cdot h)A}{r},\qquad
\nabla_h D=-\frac{2(e\cdot h)}rD(A^TA)D.
\tag{17}
\]

Taking the Cartesian slow divergence of (12) gives the exact ambient covector

\[
\boxed{\quad
\operatorname{div}_x^{\rm hor}F
=\frac1r\bigl(-e\operatorname{tr}(DA^TA),\ (AD)_1,\ (AD)_2\bigr).
\quad}
\tag{18}
\]

In particular

\[
|\operatorname{div}F|^2
\le\frac{s^2(1+t)}{r^4(1-t)^2},\qquad
\|c(\operatorname{div}F)\chi\|\le2r^{-5/2}.
\tag{19}
\]

Differentiate (14) covariantly. The projection derivative contributes at most
\(2\|\nabla\chi\|(\sum_j\|c(F_j)\chi\|^2)^{1/2}\le52r^{-5/2}\).
The section derivative contributes at most \(72r^{-5/2}\), by the same weighted estimate used in the multiplier inventory. Together with (19),

\[
\|\operatorname{div}^{\rm hor}b\|_{\rm fast,op}
\le126r^{-5/2}\le1024r^{-5/2}.
\tag{20}
\]

Integration by parts in the exact flat measure uses the covariant divergence in (20); the normal-frame connection is skew and volume preserving. Therefore no unbounded normal-frame generator is moved onto \(w\). Since \(1024r^{-5/2}\le2r^{-1}\) at \(r\ge64\), (13), (16), and (20) give

\[
\boxed{\quad
\|Uw\|\le2\|r^{-3/2}\nabla_x^{\rm hor}w\|
+146\|r^{-1}w\|.
\quad}
\tag{21}
\]

Using (5) and \(r\ge L\), the right side is at most

\[
\left(2\sqrt{5/2}+146\sqrt2\right)L^{-3/2}\|S_ow\|
<210L^{-3/2}\|S_ow\|.
\tag{22}
\]

Similarly, (13) and (16) imply
\(\|Bf\|\le(144+2\sqrt{2/L})L^{-1}\|f\|_{\mathcal V_f}\le145L^{-1}\|f\|_{\mathcal V_f}\).

## Retained coefficient

The leading orbit-spin/radial-density pair cancels by the exact physical contraction in the retained-supercharge input. The remaining compression is particularly simple here.

* The frozen fast charge, including its cutoff derivative, is fast-fermion odd.
* The quadratic fast bracket has zero expectation under the invariant radial bosonic cut.
* The normalized radial bosonic derivative and the fermionic Berry coefficient have zero expectation.
* The extra fast longitudinal derivative symbol is fast-fermion odd.
* In the extra slow symbol \(AD A^T\), the radial column is zero. Its action on the angular fermion derivative has zero compression because its coefficient is purely bosonic and the Berry coefficient is zero. The normal-frame action on the radial bosonic factor is zero.
* The slow-color Gauss term contains one fast fermion and has zero compression. The normal density multiplier is also fast-fermion odd.

The surviving slow derivative coefficient is the expectation of \(c_s(AD A^T)\). Positivity of \(AD A^T\), its trace bound, (8), and the Clifford norm give a row norm smaller than \(10r^{-3}\). The only remaining multiplier terms are the fast Gauss correction involving \(D-I\) and the radial density correction involving \(\partial_r\log j-2/r\). They satisfy

\[
\operatorname{tr}(D-I)\le\frac{s^2/r^2}{1-1/4096},\qquad
\partial_r\log j-\frac2r
=\frac2r\operatorname{tr}(D-I).
\tag{23}
\]

For the fast Gauss correction, the two generator norms bounded by eight give a vacuum bound at most \(8r^{-1}\langle\operatorname{tr}(D-I)\rangle\). The radial density correction is at most \((\sqrt2r)^{-1}\langle\operatorname{tr}(D-I)\rangle\). Thus their sum is less than \(80r^{-4}\), and in particular is bounded by \(256r^{-4}\). This proves the explicit uncompressed-derivative estimate

\[
\boxed{\quad
\|\Delta f\|
\le10\|r^{-3}\nabla_xf\|+256\|r^{-4}f\|.
\quad}
\tag{24}
\]

For \(L\ge64\),

\[
10\sqrt2L^{-3}+256L^{-4}
\le3L^{-5/2},
\tag{25}
\]

which is the last assertion of (4).

## Minimal-charge consequence

Let \(C=QS_oQ\) be the minimal compressed charge on the padded physical chart. The two charge output rows are orthogonal, so (22) gives

\[
\|Cw\|^2\ge(1-210^2L^{-3})\|S_ow\|^2.
\tag{26}
\]

For \(|q|\le\sqrt M\), \(L\ge\max\{64,32M\}\), and \(Pw=0\), equations (5) and (26) imply

\[
\boxed{\quad
\|(C-q)w\|\ge\tfrac12\|S_ow\|,
\qquad
\|(C-q)w\|\ge\sqrt{L/8}\,\|w\|.
\quad}
\tag{27}
\]

Indeed \(210L^{-3/2}<1/2\) and \(\sqrt{2M/L}\le1/4\), leaving more than \(1/2\) after the shift. The range inverse consequently has Hilbert norm at most \(\sqrt{8/L}\) and graph norm at most \(2\sqrt{1+2/L}<3\), where the graph norm is \((\|S_ow\|^2+\|w\|^2)^{1/2}\). This does not assert surjectivity or self-adjointness of the minimal compression. The cokernel collars and compact correction are retained in the linked local-lift note.
