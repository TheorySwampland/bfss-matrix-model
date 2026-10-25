# Actual charge Clifford primitive

The first-order Clifford defect of the actual moving-slice charge can be repaired algebraically. On the mixed slow-fast fermion sector, the averaged Clifford Gram operator has eigenvalues \(7/8,23/16,9/8,9/16\). Its inverse therefore has a rank-independent bound. Applying that inverse before forming the cubic gives exactly the desired charge connection when the sixteen slow supercharge squares are averaged.

The corrected cubic retains the rank-defect norm bound \(Cn\Delta\|\mathsf A\|^2/N\). This conclusion uses the color structure after forming the exterior cubic; it does not treat a color partial transpose as a norm-contractive map on an operator-valued row. The remaining derivative and potential anticommutators are displayed explicitly, without asserting that they already match the complete physical Yukawa operator.

The [entry](../ENTRY.md), [input authority](../input/README.md), and [question](../input/21-bfss-low-temperature-energy.md) were read in full. The Markdown style skill was applied. This note continues [actual slow Clifford defect](actual-slow-clifford-defect.md), using the accepted distinguished-leg estimate from [intrinsic Gauss cubic norm](intrinsic-gauss-cubic-norm.md). The [moving normal slice density](moving-normal-slice-density.md) supplies the actual coefficient. This is a new deduction without independent review.

## Mixed connection coefficient

Let \(\mathfrak k\) and \(\mathfrak m\) be the fixed block-diagonal and offblock real color spaces. The slow kinetic Clifford coefficients are

\[
t_{\alpha,Ih}=\sum_\beta\Gamma^I_{\alpha\beta}\psi_\beta^h,
\qquad h\in\mathfrak k,
\qquad \{t_{\alpha\mu},t_{\alpha\nu}\}=\delta_{\mu\nu}.
\tag{1}
\]

A Hermitian mixed quadratic connection has the unique coefficient form

\[
\mathcal C_{Ih}^{\rm sf}
=i\sum_{k\in\mathfrak k,\beta,w}
 c_{Ih;k\beta,w}\psi_\beta^k\eta_w,
\tag{2}
\]

where \(\eta_w\) ranges over fast Majoranas and the coefficients \(c\) are real. For the actual charge, \(w=(c,\gamma)\) with \(c\in\mathfrak m\), and

\[
\mathcal C_\mu=\sum_{a\in\mathfrak m}\mathsf A_{\mu a}G_F^a,
\qquad
\mathsf A=\mathsf K M^{-1/2}.
\tag{3}
\]

Because \([\mathfrak k,\mathfrak k]\subset\mathfrak k\), the offblock current \(G_F^a\) has no slow-slow bilinear component. Thus \(\mathcal C=\mathcal C^{\rm sf}+\mathcal C^{\rm ff}\). The fast-fast part commutes with all coefficients (1).

For a quadratic connection \(C\), define its unnormalized cubic lift and averaged extraction by

\[
(\mathscr D C)_\alpha=\frac12\sum_\mu\{t_{\alpha\mu},C_\mu\},
\qquad
(\mathscr E S)_\nu=\frac1{16}\sum_\alpha\{t_{\alpha\nu},S_\alpha\}.
\tag{4}
\]

The Gram operator is \(\mathscr L=\mathscr E\mathscr D\). On the fast-fast sector it is the identity. The mixed sector is the only one requiring an inverse.

## Exact Gram spectrum

Let \(\tau\) exchange the two slow color indices in (2):

\[
(\tau c)_{Ih;k\beta,w}=c_{Ik;h\beta,w}.
\tag{5}
\]

On the spatial and slow-spin indices, define the gamma trace

\[
(\mathscr T c)_{h;k\sigma,w}
=\sum_{I,\beta}\Gamma^I_{\sigma\beta}c_{Ih;k\beta,w},
\qquad
\mathscr T\mathscr T^*=9I,
\qquad
P_\gamma=\frac19\mathscr T^*\mathscr T,
\quad P_\perp=I-P_\gamma.
\tag{6}
\]

The operators \(\tau\) and \(P_\gamma\) commute. A direct double Clifford contraction, retaining the order of the gamma matrices, gives

\[
\boxed{
\mathscr L=I-\frac1{16}\tau\mathscr B,
\qquad
(\mathscr Bc)_{Jh;k\sigma,w}
=\sum_{I,\beta}(\Gamma^I\Gamma^J)_{\sigma\beta}
 c_{Ih;k\beta,w}.
}
\tag{7}
\]

Indeed, \([i\psi_\beta^k\eta_w,t_{\alpha,Jl}]
=-i\delta_{kl}\Gamma^J_{\alpha\beta}\eta_w\), and the outer commutator with \(t_{\alpha,Ih}\) contributes the color exchange in (5). The spinor average is \(\frac1{16}(\Gamma^I\Gamma^J)_{\sigma\beta}\). The Clifford relation now gives

\[
\mathscr B=2I-\mathscr T^*\mathscr T
=2P_\perp-7P_\gamma,
\qquad
\mathscr B^2+5\mathscr B-14I=0.
\tag{8}
\]

Thus the four simultaneous eigenspaces have the following Gram eigenvalues:

| Slow-color symmetry | Gamma-traceless sector | Gamma-trace sector |
| --- | --- | --- |
| \(\tau=+1\) | \(7/8\) | \(23/16\) |
| \(\tau=-1\) | \(9/8\) | \(9/16\) |

In particular, in the Euclidean coefficient scalar product,

\[
\boxed{\frac9{16}I\preceq\mathscr L\preceq\frac{23}{16}I.}
\tag{9}
\]

Its exact inverse is

\[
\boxed{
\mathscr L^{-1}
=P_\perp\frac{64}{63}\left(I+\frac\tau8\right)
+P_\gamma\frac{256}{207}\left(I-\frac{7\tau}{16}\right).
}
\tag{10}
\]

Equations (8)–(10) hold with every fast index as a spectator. They therefore apply to the full mixed current, without a restriction on fast flavor or color multiplicity. They also show that the repair has no coefficient-space kernel. The lower bound (9) alone is not being used as an operator-norm estimate for Clifford multipliers.

## Corrected primitive

Apply (10) to the coefficient tensor of the mixed connection and leave the fast-fast part fixed:

\[
\mathcal C^\sharp
=\mathcal C^{\rm ff}+\mathscr L^{-1}\mathcal C^{\rm sf},
\qquad
S_\alpha^\sharp
=\frac1{\sqrt N}(\mathscr D\mathcal C^\sharp)_\alpha.
\tag{11}
\]

Every \(S_\alpha^\sharp\) is a Hermitian exterior cubic. By construction,

\[
\boxed{
\frac1{16}\sum_\alpha
\{t_{\alpha\nu},S_\alpha^\sharp\}
=\frac1{\sqrt N}\mathcal C_\nu.
}
\tag{12}
\]

Thus its averaged first-order coefficient is exactly the actual charge, rather than the charge plus the defect in the preceding note. The construction preserves residual gauge covariance: \(\tau\) is the canonical exchange of two copies of the same real block-adjoint color space, and the gamma projections act only on spatial and spin indices.

## Rank-defect cubic bound

For the actual current (3), the mixed coefficient before the transform is

\[
c_{Ih;k\beta,c\gamma}
=-\sum_{a\in\mathfrak m}
\mathsf A_{Ih,a}f^{akc}\delta_{\beta\gamma}.
\tag{13}
\]

The inverse (10) is a fixed linear combination of \(I,\tau,P_\gamma,\tau P_\gamma\). After applying \(\mathscr D\), each of these four terms is a finite sum of exterior cubics whose color structure is

\[
\sum_{a\in\mathfrak m,b,c}
 f^{abc}\operatorname{gr}_3
\left[
\psi(M_1\mathsf A_I e_a)
\psi(M_2P_{\mathfrak k}e_b)
\psi(M_3P_{\mathfrak m}e_c)
\right],
\tag{14}
\]

with possible permutations of the three Clifford legs. Here \(\mathsf A_I:\mathfrak m\to\mathfrak k\) is a spatial component of \(\mathsf A\), and the maps \(M_j\) act only on the fixed spin and spatial labels. Their norms and the number of summands are bounded by universal constants depending only on nine spatial and sixteen spin dimensions.

For the color exchange, this statement follows by relabelling \(h\leftrightarrow k\) after cubic formation. The coefficient \(\mathsf A_{Ik,a}f^{ahc}\), multiplying the two slow Clifford legs with colors \(h,k\), becomes \(\mathsf A_{Ih,a}f^{akc}\) with those exterior legs exchanged. The distinguished offblock input \(a\) still enters one leg through \(\mathsf A_I\). The gamma projection only adds finite sums of matrices \(\Gamma^J\Gamma^I\) on spin indices; it does not exchange a color index with a matrix-operator index. The fast-fast part has the same representation with both current legs projected to \(\mathfrak m\).

Apply the accepted independent-copy offblock distinguished-leg cubic estimate to each term in (14), then return its exterior degree-three component to the original Clifford module. This proves

\[
\boxed{
\sup_\alpha\|S_\alpha^\sharp\|^2
\le C\frac{n\Delta}{N}\|\mathsf A\|^2,
\qquad \Delta=\dim\mathfrak m.
}
\tag{15}
\]

This is the operator-norm step. It neither bounds the color exchange on arbitrary operator-valued rows nor substitutes coefficient Hilbert–Schmidt norm for Clifford operator norm. On the actual tube, \(\|\mathsf A\|\le b_\kappa\kappa/g\), so

\[
\boxed{
\sup_\alpha\|S_\alpha^\sharp\|^2
\le C_\kappa\frac{n\Delta\kappa^2}{Ng^2}.
}
\tag{16}
\]

## Corrected square identity

Retain the symmetric orbital operators \(P_\mu=-i(X_\mu+\operatorname{div}X_\mu/2)\), the orbital supercharges \(Q_\alpha^{\rm orb}\), and the curvature \(\Xi_\alpha\) from the preceding note. Define

\[
\begin{aligned}
\widetilde Q_\alpha^\sharp&=Q_\alpha^{\rm orb}+S_\alpha^\sharp,\\
F^\sharp&=\overline{\{L_\alpha,S_\alpha^\sharp\}},
\qquad
R_0^\sharp=-\frac{i}{32\sqrt N}
\sum_{\alpha,\mu}[t_{\alpha\mu},X_\mu S_\alpha^\sharp].
\end{aligned}
\tag{17}
\]

Using (12) in the same symmetric-ordering computation gives the exact local identity

\[
\boxed{
H_{\rm slow}^{\widehat p}
=\overline{(\widetilde Q_\alpha^\sharp)^2}
-\overline\Xi-F^\sharp-R_0^\sharp
-\overline{(S_\alpha^\sharp)^2}
+W_{\mathcal C}+V_{\rm div}.
}
\tag{18}
\]

There is no additional first-order Clifford defect in (18). The divergence term retains the original ordered momentum, and \(W_{\mathcal C}=(2N)^{-1}\sum\mathcal C_\mu^2\) uses the actual charge rather than \(\mathcal C^\sharp\). The derivative remainder \(R_0^\sharp\) is pure Clifford degree four. Equation (18) isolates its bound, the orbital curvature, and the potential anticommutator as the next questions; the Gram inversion itself resolves only the first-order charge coefficient.

## Binary coefficient factorization

For any two-block partition, \([\mathfrak m,\mathfrak m]\subset\mathfrak k\). Write \(G=G_b\), \(H=G_Y\), and \(M=G^*G\). Then \(H\) has image in \(\mathfrak k^9\), so \(G^*H=0\), the geometric map \(C=P_HHM^{-1/2}\) vanishes, and the moving-slice matrix \(L\) equals \(I\). Consequently

\[
\boxed{
\mathsf A=\mathsf K M^{-1/2}
=2H(M+H^*H)^{-1}.
}
\tag{19}
\]

This gives a useful exact derivative factorization. Set \(Z=(G,H)\), \(J=Z^*Z=M+H^*H\), and \(P_Z=ZJ^{-1}Z^*\). If \(P_s\) selects the \(H\) component, then

\[
\boxed{
 d\mathsf A
=2P_s\left[(I-P_Z)(dZ)J^{-1}
-ZJ^{-1}(dZ)^*ZJ^{-1}\right].
}
\tag{20}
\]

Along the natural horizontal lift of a slow vector \(v\),

\[
dZ=(G_v,G_{S_Yv}),
\qquad
S_Yv=GM^{-1}H^*v,
\qquad \|S_Y\|\le\kappa.
\tag{21}
\]

Thus the corrected derivative remainder can be investigated using the same projected pseudoinverse structure as the intrinsic Gauss cubic. Equations (19)–(21) are coefficient identities, not a completed bound for that remainder. They provide a direct route to the remaining contraction while retaining the actual binary-slice charge.
