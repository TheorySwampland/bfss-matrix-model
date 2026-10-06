# Cubic excess and conditional Gaussian obstruction

The actual bound \(\langle K_3-B_3\rangle=O_{m,I}(N^2)\), and every useful power improvement for the requested single-trace fourth moment, remain unproved. This focused attempt tests conditional Gaussianity and supersymmetric thermal cancellation. It produces an exact obstruction to the simplest conditional argument, rather than another global energy estimate. The complete [entry](../ENTRY.md) and [problem](../input/problem.md) were read; the exact [cubic Ward identity](single-trace-stress-response18.md) and [fermion current bound](single-trace-current-response18.md) are inputs. An independent subagent checked the conditional action, static fermion trace, and source minimization below.

## Bosonic conditional calculation

Fix a gauge holonomy and the eight paths \(X_1,\ldots,X_8\), and put \(Y=X_9\). The part of the bosonic Euclidean action depending on \(Y\) is exactly quadratic:

\[
S_B[Y]=\frac N2\int_0^\beta\!\left(\|D_\tau Y\|_{\mathrm{HS}}^2+m^2\|Y\|_{\mathrm{HS}}^2+\sum_{i=1}^8\|[X_i,Y]\|_{\mathrm{HS}}^2\right)d\tau.
\tag{1}
\]

Thus its centered Gaussian covariance is dominated by the free massive covariance with the same holonomy. At equal time it obeys

\[
C_\tau\le\frac{c_{m,\beta}}N\mathbf1,
\qquad c_{m,\beta}=\frac1{2m}\coth\frac{\beta m}2.
\tag{2}
\]

Here the free twisted covariance has eigenvalue phases in its periodic image sum, so its equal-time upper bound is the untwisted value; comparison between full kernels with distinct boundary conditions is not claimed.

For any centered Hermitian Gaussian matrix with the covariance bound (2), Wick's formula gives

\[
\mathbb E\operatorname{Tr}Y^4\le3c_{m,\beta}^2N.
\tag{3}
\]

To see the rank dependence without assuming independent entries, write \(Y=\sum_r\gamma_r A_r\). Covariance domination and traceless completeness imply \(V:=\sum_r A_r^2\le c_{m,\beta}(1-N^{-2})\mathbf1\). Two Wick pairings contribute \(\operatorname{Tr}V^2\); the third is \(\sum_{r,s}\operatorname{Tr}A_rA_sA_rA_s\le\operatorname{Tr}V^2\), by Hilbert–Schmidt Cauchy–Schwarz. Equation (3) would therefore prove the target if the actual Gibbs measure were a positive mixture of these centered conditional Gaussians. It is not such a mixture by the available representation.

## Retained fermion obstruction

The exact full-singlet Euclidean formula retains

\[
w_F[X,g]=\operatorname{Tr}_{\mathcal F}\left[\rho_F(g)\,\mathcal T\exp\!\left(-\int_0^\beta F(X(\tau))\,d\tau\right)\right].
\tag{4}
\]

This changes the conditional law in (1). The existing [Euclidean sign calculation](../work/euclidean-sign.md) gives an exact finite-rank BFSS path and holonomy with complex \(w_F\), including an open neighborhood with that property. Thus the normalized expression after conditioning the bosonic path integral is not generally a positive conditional probability measure. Taking its modulus would change the prescribed ensemble and require an independent denominator comparison.

There is also a simpler obstruction even where (4) is positive. Set the eight other paths to zero, take trivial holonomy, and restrict to constant diagonal \(Y\), with eigenvalues \(y_1,\ldots,y_N\). Keeping every fermion mode gives exactly

\[
w_F(Y,1)=2^{8(N-1)}\prod_{i<j}\left[2\cosh\frac{\beta(y_i-y_j)}2\right]^{16}.
\tag{5}
\]

For a constant traceless perturbation \(Z\), the second directional derivative at zero of the log of the full scalar weight along this family is

\[
\left.\frac{d^2}{ds^2}\log\left(e^{-\beta Nm^2\operatorname{Tr}(sZ)^2/2}w_F(sZ,1)\right)\right|_{s=0}
=N\beta(4\beta-m^2)\operatorname{Tr}Z^2.
\tag{6}
\]

The identity \(\sum_{i<j}(z_i-z_j)^2=N\operatorname{Tr}Z^2\) fixes the coefficient. Hence for \(m^2<4\beta\) this logarithm is locally convex, not concave. Even this commuting, positive slice therefore does not retain the centered Gaussian law or the log-concavity hypothesis needed by the proposed convex-measure argument. This slice calculation diagnoses the proposed mechanism; it does not assert that these conditioned paths have positive probability or disprove the actual moment estimate.

The exact source norm supplies additional useful information but does not repair (4):

\[
\|F_9(Y)\|=8\sum_{i<j}|y_i-y_j|,
\qquad
\frac{Nm^2}2\operatorname{Tr}Y^2+F_9(Y)
\ge-\frac{32(N^2-1)}{3m^2}\mathbf1.
\tag{7}
\]

For sorted eigenvalues write \(w_j=2j-N-1\). Completing the scalar square uses \(\sum_jw_j^2=N(N^2-1)/3\), and the minimum in (7) is attained at the source-optimal eigenvalues \(y_j=8w_j/(Nm^2)\), together with the appropriate fermion ground occupation. These eigenvalues are uniformly \(O(m^{-2})\); so the current bound itself is compatible with the desired rank scaling. What is missing is a normalized quantum conditional comparison that retains the fermion evolution and the singlet projection. The scalar lower bound (7) alone pays an exponential of order \(N^2\) in heat comparison and does not provide that comparison.

## Supersymmetric thermal obstruction

The massless supercharges are singlet preserving and satisfy the exact traced identity \(\sum_\alpha Q_\alpha^2=16H_N\), as recorded in the [operator audit](../work/operator-audit.md). This does not give vanishing ordinary thermal anticommutators. Even if a supercharge commuted with the Hamiltonian, cyclicity of the ordinary trace would yield \(\langle\{Q,O\}\rangle=2\langle QO\rangle\), not zero. For example, \(H=E\mathbf1\), \(Q=\sqrt E\,\sigma_x\), and \(O=Q\) give \(\langle\{Q,O\}\rangle=2E\). A graded-trace cancellation would concern a different ensemble. In the present problem the positive scalar mass additionally breaks the massless supercharge commutation with the Hamiltonian.

Consequently no supersymmetric cancellation of the cubic excess follows from cyclicity or positivity alone. A genuinely thermal estimate on the relevant anticommutator, or a positive normalized conditional comparison stronger than (7), would be new input. Neither was established in this attempt.

## Handoff

Equation (3) pinpoints why single-matrix Gaussianity would have the correct rank power. Equations (4)–(6) pinpoint where the actual model invalidates that argument, while (7) shows that the fermion source's static rank scale is not by itself the difficulty. The conditional route must control the normalized time-ordered fermionic functional and the gauge projection; simply conditioning the quartic action, applying Wick's formula, or invoking a supersymmetric thermal cancellation does not bound \(\langle K_3-B_3\rangle\).
