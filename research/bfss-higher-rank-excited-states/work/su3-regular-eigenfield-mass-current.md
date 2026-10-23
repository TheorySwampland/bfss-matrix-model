# SU(3) regular eigenfield mass current

Date: 2026-10-23. Batch: 084. The actual regular retained bulk has an \(R^{-5/2}\) bound in physical local mass once \(M\lesssim R\); the earlier graph-mass bound unnecessarily spent an additional factor \(\sqrt{1+M}\). The original overlap estimate has the same improvement after its mass and derivative terms are kept separate. With the corresponding actual nested bulk, the complete ordinary fine-current comparison costs \((1+M)/R\) times physical mass, while every exceptional and core source remains explicit.

The research [entry](../ENTRY.md) was read fully. Inputs are the [regular charge coefficient and gap](su3-numerical-regular-charge-graph.md), the original [overlap extraction](su3-numerical-overlap-extraction.md), and the [whole projection current](su3-numerical-projection-transition-current.md). The nested input used in the final comparison is the new [complete eigenfield mass residual](su3-eigenfield-mass-residual.md). The existing coefficient calculations are not repeated. These deductions concern the actual charge equation and await independent review.

## Retained derivative and multiplier

Use the original regular three-root chart, physical embedding \(J\), projection \(P=JJ^*\), and complement \(Q=1-P\). Let

\[
C_0=2^{40}\delta^{-12},\qquad
R\ge\max\{2C_0,64M/\delta\},\qquad 0<\delta\le1.
\tag{1}
\]

Write \(S_o^2=H_3\), \(S_f^2=-\Delta_A/2\), and

\[
B=QS_oJ,\qquad U=J^*S_oQ,\qquad
\Delta=J^*S_oJ-S_f,
\qquad \mathsf C=QS_oQ.
\tag{2}
\]

The accepted first-order coefficient inventory, before collapsing to its coarser graph norm, gives

\[
\boxed{
\begin{aligned}
\|Bf\|&\le C_0\left(R^{-3/2}\|S_ff\|+R^{-1}\|f\|\right),\\
\|\Delta f\|&\le C_0\left(R^{-3}\|S_ff\|+R^{-5/2}\|f\|\right).
\end{aligned}}
\tag{3}
\]

For the first line, the uncompressed derivative row in equation (22) of the regular input is at most \(2^8(\delta R)^{-3/2}\), while its multiplier in equation (23) is at most \(2^{20}\delta^{-2}R^{-1}\). Use \(\|\nabla_Af\|=\sqrt2\|S_ff\|\). For the second line, its compressed derivative in equation (30) is at most \(2^{12}(\delta R)^{-3}\|\nabla_Af\|\), and its retained multiplier inventory is bounded by \(2^{26}\delta^{-4}R^{-5/2}\|f\|\). All four coefficients are smaller than \(C_0\). Thus (3) uses already evaluated terms; it does not assert a new cancellation or discard the triangle, Gauss, density, or Clifford contributions.

Let \(G_q\) be the accepted inverse of the minimal closed complementary charge \(\mathsf C-q\) on its closed range, extended by zero on its maximal-domain cokernel. The existing bounds give

\[
\|G_q\|\le4(\delta R)^{-1/2},\qquad
\|G_q\|_{L^2\to\mathcal V_o}\le3,
\qquad
\|UG_qz\|\le3C_0R^{-3/2}\|z\|.
\tag{4}
\]

No surjectivity or self-adjoint complementary boundary condition is introduced.

## Actual source closure

Take an actual localized charge-sign field

\[
(S_o-q)u=k,\qquad q^2=E\le M,
\qquad f=J^*u,\quad g=Qu,
\tag{5}
\]

with the same interior padding and original physical multiplier convention as the numerical construction. For example \(u=\tau\psi_q\) and \(k=[S_o,\tau]\psi_q\), with \(S_o\psi_q=q\psi_q\). The extraction graph theorem places \(f\) in the free charge domain and \(g\) in the minimal complementary domain. Their exact equations are

\[
(S_f-q)f=J^*k+b,\qquad
g=G_q(-Bf+Qk),\qquad
b=-\Delta f-UG_q(-Bf+Qk).
\tag{6}
\]

The combined complementary forcing belongs to the range. Separate terms are acted on by the already defined bounded extension of \(G_q\); they are not asserted to lie individually in that range.

Put \(n=\|f\|\), \(t=\|S_ff\|\), and \(k_0=\|k\|\). Equations (3)--(4) imply

\[
\|b\|\le4C_0^2R^{-3}t
+4C_0^2R^{-5/2}n
+3C_0R^{-3/2}k_0.
\tag{7}
\]

The first row of (6), rather than a graph estimate on an unrelated input, gives

\[
t\le|q|n+k_0+\|b\|.
\tag{8}
\]

At (1), \(4C_0^2R^{-3}\le1/(2C_0)<1/2\), and \(|q|\le\sqrt R/8\). Substituting (8) into (7), absorbing the small \(b\)-term, and using \(C_0\ge2^{40}\), gives

\[
\boxed{
\|b\|\le16C_0^2R^{-5/2}\|f\|
+8C_0R^{-3/2}\|k\|.
}
\tag{9}
\]

For the source coefficient, the elementary bound \(8C_0^2R^{-3}\le C_0R^{-3/2}\) holds at (1). For the mass coefficient, \(2(4C_0^2/8+4C_0^2)<16C_0^2\). These are the two roundings used in (9).

The exact first row now also improves the actual fine charge to

\[
\boxed{
\|S_ff\|\le(|q|+1)\|f\|+2\|k\|.
}
\tag{10}
\]

Indeed \(16C_0^2R^{-5/2}\le1\) and \(8C_0R^{-3/2}\le1\) at the unchanged onset. Since \(J^*\) is an \(L^2\) contraction, every mass on the right can be replaced by \(\|u\|\). No estimate of a derivative of \(k\) occurs.

Substitution in the first line of (3) and then in (4) gives useful complete-component bounds:

\[
\boxed{
\begin{aligned}
\|Bf\|&\le2C_0R^{-1}\|f\|+2C_0R^{-3/2}\|k\|,\\
\|g\|&\le8\delta^{-1/2}
\left(C_0R^{-3/2}\|f\|+R^{-1/2}\|k\|\right),\\
\|g\|_{\mathcal V_o}&\le6C_0R^{-1}\|f\|+6\|k\|.
\end{aligned}}
\tag{11}
\]

These estimates apply to the actual localized complement, not to a substituted trial correction. They retain the original minimal domain and complete physical Clifford coefficient.

## Ordinary mass and extra source

Split only the already formed source coefficient norm into ordinary and extra pieces:

\[
k=k_{\mathrm{ord}}+k_{\mathrm{extra}},\qquad
\|u\|\le m_R,\qquad
\|k_{\mathrm{ord}}\|\le\frac{\Gamma}{R}m_R.
\tag{12}
\]

Here \(m_R\) is the physical mass of the specified padded input, or the Euclidean sum of a fixed finite set of such masses. The extra term retains exceptional, inner-core, and any separately placed source column. Restricting a source norm to its exceptional set is not multiplication of the charge-form input by a discontinuous indicator.

Equation (9) yields

\[
\|b\|\le(16C_0^2+8C_0\Gamma)R^{-5/2}m_R
+8C_0R^{-3/2}\|k_{\mathrm{extra}}\|.
\tag{13}
\]

For the existing generous allowance \(\Gamma\le C_0^2\), the ordinary coefficient is at most \(32C_0^3\). In particular, on the protected comparison with \(\delta_*=2^{-54}\), \(C_0=2^{688}\),

\[
\boxed{
\|b_d\|\le2^{2069}R^{-5/2}m_R
+2^{691}R^{-3/2}\|k_{\mathrm{extra}}\|.
}
\tag{14}
\]

The old coefficient of order \(2^{2068}\) multiplied a physical graph norm. The slightly larger coefficient (14) multiplies physical mass. At \(M\lesssim R\), the derivative coefficient \(R^{-3}\) in (3) pays the actual charge energy before any graph norm is replaced by \(\sqrt{1+M}\) times mass.

## Overlap extraction in actual mass

The accepted overlap theorem retains separate terms. For the original physical nested and direct extractions, with \(C_{\mathrm{ov}}=2^{150}\delta^{-30}\),

\[
\|(L_n-L_d)u\|
\le C_{\mathrm{ov}}
\left(R^{-3/2}\|u\|+R^{-2}\|S_ou\|\right).
\tag{15}
\]

For a field satisfying (5), this gives, without any new coordinate differentiation,

\[
\boxed{
\|(L_n-L_d)u\|
\le C_{\mathrm{ov}}
\left((1+|q|/\sqrt R)R^{-3/2}\|u\|
+R^{-2}\|k\|\right).
}
\tag{16}
\]

If \(q^2\le R\), (12) holds, and \(\Gamma\le R^{3/2}\), then

\[
\|(L_n-L_d)u\|
\le3C_{\mathrm{ov}}R^{-3/2}m_R
+C_{\mathrm{ov}}R^{-2}\|k_{\mathrm{extra}}\|.
\tag{17}
\]

Thus the Hilbert mismatch has a mass coefficient \(R^{-3/2}\). This does not turn (15) into an unrestricted \(L^2\) operator bound: its additional input is the actual charge equation and its explicitly retained source.

The shared-cutoff source from the same overlap has the accepted split

\[
\|\mathcal N_Ru\|
\le C_s\left(R^{-5/2}\|u\|+R^{-3}\|S_ou\|\right),
\qquad C_s=2^{200}\delta^{-32},
\tag{18}
\]

for its displayed four-label base partition. Equations (5) and (12) therefore give

\[
\boxed{
\|\mathcal N_Ru\|
\le3C_sR^{-5/2}m_R
+C_sR^{-3}\|k_{\mathrm{extra}}\|.
}
\tag{19}
\]

For additional specified common factors, replace \(C_s\) by the parameterized coefficient \(2^{156}\delta^{-30}(1+G_1+G_2)\) from the original equation (27). The conditions on \(q\), \(\Gamma\), and the actual source are unchanged. The multiplier remains in its original physical position before extraction; (19) does not commute it through a fast projection.

On the overlap \(\rho_{c,+}<7R\). The existing complete dual constant and the actual matched pair \((2q\mathcal N_Ru,\mathcal N_Ru)\) convert (19) into the explicit bound

\[
\boxed{
|\mathfrak R_{N,\mathrm{cut}}|
\le\nu\mathcal E_{N,\mathrm{fine}}
+\frac{2^{480}\delta^{-64}(4M+1)}\nu
\left(R^{-1}m_R^2+R^{-2}\|k_{\mathrm{extra}}\|^2\right).
}
\tag{20}
\]

For example, the weighted ordinary source square costs at most \(18\cdot2^{12}C_s^2R^{-1}m_R^2\); multiplication by the squared dual constant, below \(2^{62}\), fits the displayed power. The partner-source factor is retained. Only the unnecessary graph-localization energy factor has been removed.

## Complete fine graph mismatch

Now specialize to the actual protected comparison and its original physical multipliers from the projection-current note:

\[
\delta_*=2^{-54},\qquad
R\ge\max\{2^{708},2^{62}M\}.
\tag{21}
\]

Let \(m_R\) collect the masses of the fixed padded actual inputs once, and let \(K_R\) collect the exceptional and core charge-source norms once. The ordinary scalar products have the already evaluated first- and second-derivative allowances \(2^{64}/R\) and \(2^{128}/R^2\). Thus the conditions after (16) hold with a large margin.

Keeping the physical placement remainders of the overlap theorem, (17) gives the convenient ordinary Hilbert coefficient \(2^{1773}R^{-3/2}m_R\). The separate source-symbol estimate uses only known coefficient derivatives and the Hilbert mismatch; it gives the same ordinary coefficient as before,

\[
\|N_n-N_d\|_{\mathrm{ord}}
\le2^{1912}R^{-5/2}m_R.
\tag{22}
\]

Indeed each source is compared with the same scalar symbol \(c_s(D\vartheta)\). The two symbol remainders in the original equation (23) already multiply physical mass. Its remaining term is that common symbol applied to (17), producing \(R^{-5/2}m_R\) and the explicit additional source term, not a derivative of an unknown source. The undifferentiated placement remainder is \(O(R^{-3})m_R\) and fits the displayed Hilbert coefficient at (21).

For clarity, the nested input needed from the complete eigenfield mass residual note is

\[
\|r_n\|_{\mathrm{ord}}\le2^{310}R^{-5/2}m_R,
\tag{23}
\]

with its actual inner source and source-response legs retained. Equation (14) gives the direct counterpart \(\|r_d\|_{\mathrm{ord}}\le2^{2069}R^{-5/2}m_R\), with \(r_d=-b_d\). These statements use the actual nested and direct charge equations; neither replaces the complete child by a selected child state.

The exact difference equation is

\[
S_f(f_n-f_d)
=q(f_n-f_d)+(N_n-N_d)-(r_n-r_d).
\tag{24}
\]

Using (17), (22)--(24), and \(R\ge2^{708}\), gives the ordinary graph bound \(2^{1776}(1+\sqrt M)R^{-3/2}m_R\). The term with coefficient \(2^{2070}R^{-5/2}\) is at most \(2^{1362}R^{-3/2}\), well inside this allowance.

The extra-source leg in (17) is not discarded. Its contribution in (24) contains \(C_{\mathrm{ov}}(1+|q|)R^{-2}K_R\), in addition to the direct extra-source and inverse-response terms already retained in the projection-current construction. At (21), the former is below \(2^{714}K_R\). The following deliberately larger common bound includes it and the existing complete extra-source terms:

\[
\boxed{
\|f_n-f_d\|_{\mathcal V_f}
\le2^{1776}(1+\sqrt M)R^{-3/2}m_R
+2^{1800}K_R.
}
\tag{25}
\]

This source coefficient is larger than the old abbreviated \(2^{10}K_R\) graph allowance. It explicitly pays the source term introduced by substituting the actual charge equation in the geometric overlap estimate. Its whole-current cost remains far below the existing extra-source budget, as checked next. No bound on the graph norm of \(k_{\mathrm{extra}}\) is assumed.

## Whole ordinary current

The accepted positive fine form obeys

\[
0\le\mathfrak C_N[e]\le2^{123}R^2\|e\|_{\mathcal V_f}^2.
\tag{26}
\]

Equation (25), together with \((1+\sqrt M)^2\le2(1+M)\), gives

\[
\mathfrak C_N[e]
\le2^{3677}(1+M)R^{-1}m_R^2
+2^{3724}R^2K_R^2.
\tag{27}
\]

Polarizing the positive form against the direct coefficient, and subtracting the two exact whole source identities as in the projection-current note, retains the complete ordinary currents \(\mathfrak L_n,\mathfrak L_d\). The bulk-source pairing still uses \((2qr_j,r_j)\). Applying its dual estimate to (14) and (23), and allocating the small positive-form fractions as in that subtraction, yields the following envelopes, with only the extra-source constant enlarged:

\[
\boxed{
|\mathfrak L_n-\mathfrak L_d|
\le\nu\mathfrak C_N[f_d]
+\frac{2^{4220}(4M+1)}{\nu R}m_R^2
+\frac{2^{4310}(4M+1)}\nu R^2K_R^2,
\quad 0<\nu\le1.
}
\tag{28}
\]

Here is the relevant new power allowance. Each ordinary bulk coefficient is at most \(2^{2069}R^{-5/2}m_R\); weighting costs less than \(2^{12}R^4\) in its square, and the squared joint dual constant is below \(2^{62}\). With source absorption \(\nu/16\), their two contributions fit below \(2^{4217}(4M+1)m_R^2/(\nu R)\). The ordinary polarization cost from (27) is smaller than \(2^{3681}(1+M)m_R^2/(\nu R)\). For the extra mismatch, (27) costs less than \(2^{3728}R^2K_R^2/\nu\). The original direct, cokernel, inverse-feedback and output-commutator extra terms retain the already proved whole-current envelope \(2^{4300}\). Reserving absorption \(\nu/16\) for that envelope and adding the new geometric source leg fits \(2^{4310}\), without reassessing any of its old coefficients. Thus (28) does not require another physical graph-localization factor.

Equation (28) concerns the complete nested/direct ordinary comparison. The separate coarse/nested macro-current and the compact/dyadic extension use the actual complete-child estimates in the eigenfield mass residual note; they are not inferred from (28). Once those terms are assembled, their physical padded masses have only the fixed overlap count, rather than the factor \(1+M\) of a graph-mass sum.

## Scope

The new input is the exact localized charge equation with \(q^2\lesssim R\). It allows the smaller derivative coefficients to absorb the energy scale before a source is bounded by graph mass. The universal matched-source energy factor remains necessary, in agreement with [matched source energy loss](matched-source-energy-loss.md).

Every statement retains the original physical multipliers, the complete source \(k\), the minimal complementary domain and its cokernel, and both charge-sign components. Summation over the normalized charge orbit uses its existing squared-mass identity and adds no orbit-count factor. No actual eigenfield source has been replaced by a freely chosen coefficient, and no microscopic cutoff has been differentiated through a fast projection.

The regular bulk, shared-cutoff source, and complete nested/direct ordinary current now have the required physical-mass form. The global radius and capture conclusion require the separate complete binary and extension estimates and their full finite assembly. No new positive eigenvalue or all-rank spectral conclusion follows from this local improvement alone.
