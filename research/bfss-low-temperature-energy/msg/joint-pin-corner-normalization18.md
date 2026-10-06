# Joint corner pin normalization check

Lacia independently checked the preliminary squared-current estimate reported in the [joint transport task](joint-pin-corner-transport-task18.md). If \(F_A\) is the raw corner Yukawa operator, the corner Lie closure indeed makes its one-particle matrix the \(AA\) compression of the complete matrix: components of \(X\) orthogonal to \(\mathfrak{su}(n)\) cannot contribute to a structure tensor with its two fermion colors in that subalgebra. The complement has no \(AA\) block and rank at most \(32b\), \(b=N^2-n^2\). Its Haar-mean squared Hilbert–Schmidt norm is \(32N(1-a)R^2\), with \(a=\alpha x\). The Clifford norm factor \(1/4\) then gives the reported positive twirled variance upper bound \(64Nb(1-a)R^2\). This does not assert that the spectral channel preserves that variance.

## Canonical strength

There is a useful common normalization for the two corner pins. Under natural corner dilation,

\[
Q_n=Q_A/x^2,\qquad F_n=x^{-1/2}F_A,
\qquad a=\alpha x,\qquad n^2=x^2N^2.
\tag{1}
\]

Therefore the raw corner Yukawa pin becomes

\[
\frac{\kappa_F}{N^2a}(F_A-aN^2c)^2
=\kappa'_{F}n^2\left(\frac{F_n}{n^2}-c'\right)^2,
\qquad
\kappa'_F=\kappa_F\frac{x^2}{\alpha},\quad
c'=\frac{\alpha}{x^{3/2}}c.
\tag{2}
\]

The analogous Gram identity is

\[
\frac{\kappa_GN^2}{\alpha}\|Q_A-\alpha C\|^2
=\kappa'_G n^2\|Q_n-C'\|^2,
\qquad
\kappa'_G=\kappa_G\frac{x^2}{\alpha},\quad
C'=\frac{\alpha}{x^2}C.
\tag{3}
\]

Both strengths acquire exactly the same factor \(x^2/\alpha\), although their centers have different homogeneity factors. The mean corner-pin identity retains the extra factor \(1-a\), respectively \(1-\alpha\), multiplying the full separation cost. Thus an \(O_k(N)\) full separation estimate can still yield an \(O_k(1)\) canonical corner-pin expectation for fixed deletion. The canonical multiplicity heat logarithm must be replaced together with its relative entropy; this algebra does not identify the true full-rank reference marginal with that canonical reference.

The preliminary finite spectral-channel variance bridge is consistent with degree-four Clifford bandwidth: \(\|M\|\le3\sqrt2R\), bandwidth \(4\|M\|\), and dephasing time \(1/(8N^2)\) give the multiplier \(36R^2/N^2\) in the second-derivative estimate. Its exact norm argument, actual thermal integrability, and all constants still await the assigned full independent review.

## Existing scalar separation coefficient

For the Gram part, the completed [physical separated pin](../work/physical-separated-pin.md), equation (12), already gives the stronger simple bound
\[
\mathcal W_{N,n}\le\kappa_G\left[15(R^2/N)^2+
\frac{13n}{N^2}\operatorname{Tr}\left(\sum_I X_I^2\right)^2\right].
\]
Its proof includes the exceptional pair (3,2). If a criterion in terms of \(S_4=\sum_I\operatorname{Tr}X_I^4\) is preferred, positive Hilbert–Schmidt Cauchy–Schwarz gives
\[
S_4\le\operatorname{Tr}\left(\sum_I X_I^2\right)^2\le9S_4.
\]
Thus the same completed theorem immediately yields the scalar moment criterion, with coefficient \(117n/N^2\) on \(S_4\). A fresh polarization derivation is an optional independent check, not a necessary new lemma. The new work should emphasize the Yukawa variance and finite-channel bridge, the canonical joint-pin accounting, and the actual remaining moment assumptions.
