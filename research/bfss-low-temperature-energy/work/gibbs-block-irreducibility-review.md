# Gibbs block irreducibility review

The complete twenty-four-equation source [Gibbs block irreducibility](gibbs-block-irreducibility.md) passes this audit. Its probabilistic statement concerns the actual full-singlet position measure at fixed positive mass, uniformly over a compact positive inverse-temperature interval. All color subspaces of the specified macroscopic ranks are covered, including subspaces depending on the configuration. No positivity of a fermion path weight is assumed.

The complete [entry](../ENTRY.md), [problem](../input/problem.md), source, and relevant [radial heat domination](radial-core-reduction.md#matrix-heat-domination) were read. The probability and coarea estimates were independently reconstructed before this source audit. The Gaussian-subspace argument for the bulk spectrum was first supplied by this reviewer and then independently rederived by the source author; that separate check supplies its independent review. No mathematical correction is required.

## Physical measure comparison

The pointwise matrix-potential inequality is

\[
V+M+F\ge\frac{Nm^2}{4}R^2-\frac{32d}{m^2}.
\tag{R1}
\]

Matrix Feynman–Kac norm domination, or its positive spectral-truncation and closed-form limit, therefore bounds the matrix heat kernel by the frequency-\(m/\sqrt2\) scalar oscillator kernel times \(e^{32\beta d/m^2}\). Taking the fermion trace contributes \(2^{8d}\). The scalar trace and normalized diagonal are respectively

\[
[2\sinh(\beta\Omega/2)]^{-9d},
\qquad
\left(\frac{Nq}{\pi}\right)^{9d/2}e^{-NqR^2},
\quad
\Omega=m/\sqrt2,
\quad q=\Omega\tanh(\beta\Omega/2).
\tag{R2}
\]

The actual singlet trial gives \(Z_s\ge e^{-\beta d e_0(m)}\). This verifies the exact \(A_{\beta,m}\) and Gaussian comparison in source equations (3)–(5).

Since the full singlet projector commutes with the ambient heat operator, \(0\le P_se^{-\beta H}\le e^{-\beta H}\). Sandwiching with a position indicator and taking the positive trace works for every measurable set, even a set defined by one fixed color projection. Neither invariance of that individual event nor commutation of its indicator with \(H\) is necessary. This matters because the net events are not individually gauge invariant. Their containing union and the original minimizing event are well defined as ambient position events of the singlet state.

The radial Chernoff bound uses the Gaussian exponential moment at half its quadratic exponent. Its factor is exactly \(2^{9d/2}\), giving source equation (7). Choosing \(K\) on a compact inverse-temperature interval uses \(q_->0\), with all constants allowed to depend on the fixed positive mass.

## Projection covering and small ball

The rectangular operator norm is a norm on a real vector space of dimension \(2Nn\). A maximal \(\delta\)-separated subset of the Stiefel manifold lies in its unit ball. Ambient balls of radius \(\delta/2\) around those points are disjoint and contained in the ball of radius \(1+\delta/2\), so the volume ratio is exactly bounded by \((1+2/\delta)^{2Nn}\). The centers remain isometries, and maximality gives a net. No dimension-changing comparison with a Hilbert–Schmidt ball occurs.

The two Lipschitz estimates are

\[
\|UU^*-VV^*\|_{\rm op}\le2\|U-V\|_{\rm op},
\qquad
|\ell_P-\ell_Q|\le2\|P-Q\|_{\rm op}R.
\tag{R3}
\]

Thus \(\delta=\varepsilon/(4\sqrt K)\), together with \(R\le\sqrt{KN}\), increases the leakage threshold by at most \(\varepsilon\sqrt N\). Both the factor two in the net threshold and the net cardinality in equation (10) are correct.

For a fixed rank-\(n\) projection, the nine complex cross blocks have exactly \(18n(N-n)\) orthonormal real coordinates. Their traceless constraint is vacuous, their variance is \(1/(2Nq)\), and the commutator norm equals their full cross-block Hilbert–Schmidt norm. Therefore

\[
2Nq\ell_Q^2\sim\chi^2_{18n(N-n)}.
\tag{R4}
\]

At threshold \(\ell_Q\le2\varepsilon\sqrt N\), the chi-square argument is \(8q\varepsilon^2N^2\). The optimized lower-tail estimate gives precisely

\[
\left(\frac{4eq\varepsilon^2}{9f(1-f)}\right)^{9f(1-f)N^2},
\qquad f=n/N,
\tag{R5}
\]

under the displayed smallness condition. Replacing ranks greater than \(N/2\) by complementary projections preserves leakage. The remaining union over ranks costs at most \(N\), which is absorbed after the exponent is made smaller than \(-2\gamma N^2\).

The coefficient determining whether the covering loss can be absorbed is

\[
18f(1-f)-2f=f(16-18f)\ge7f\ge7\eta,
\qquad \eta\le f\le\frac12.
\tag{R6}
\]

It is uniformly positive. Consequently one fixed sufficiently small \(\varepsilon\) absorbs the Gaussian measure-comparison cost and every covering constant. Combining the exceptional events proves source equation (2), with its factor \(2e^{-\gamma N^2}\). Compactness of each projection Grassmannian justifies measurability of the minimizing event.

## Coarea and orbit spectrum

For any Hermitian generator \(B\), diagonalize it and write \(w_{ab}=\sum_I|(X_I)_{ab}|^2\). Integrating the spectral cut exactly counts the interval between each pair of eigenvalues:

\[
\int_{\mathbb R}\ell_{\mathbf1_{(t,\infty)}(B)}^2\,dt
=\sum_{a,b}w_{ab}|b_a-b_b|
\le R\sqrt{\mathcal E_X(B)}.
\tag{R7}
\]

There is no missing factor two: both sides sum the two ordered cross orientations. For almost every threshold between \(b_k\) and \(b_{N-k+1}\), the cut rank lies between \(k\) and \(N-k\). The balanced-cut lower bound and \(R^2\le KN\) give exactly \(\mathcal E_X(B)\ge\varepsilon^4N(b_{N-k+1}-b_k)^2/K\). Repeated eigenvalues cause no difficulty. Keeping the outer \(k-1\) eigenvalues at each end in a separate matrix yields the stated rank \(2(k-1)\) and the factor \(1/2\) in the operator-norm remainder.

The positive operator \(\mathcal L_X=\sum_I[X_I,[X_I,\cdot]]\) acts on the real traceless Hermitian space. On its spectral subspace below \(\lambda_*=\varepsilon^4/K\), the central eigenvalue width of each \(B\) is at most \(\|B\|_{\rm HS}/\sqrt N\). Subtracting the central midpoint and using \(\operatorname{Tr}B=0\) gives

\[
\|B\|_{\rm HS}^2
\le\frac14\|B\|_{\rm HS}^2+4r\|B\|_{\rm op}^2,
\qquad r=2(k-1).
\tag{R8}
\]

This is valid for every element of the linear spectral subspace, rather than just for its eigenbasis.

For a standard Gaussian in any real \(s\)-dimensional traceless Hermitian subspace, Bessel's inequality gives variance at most one for each scalar quadratic form \(v^*Gv\). A complex unit-sphere \(1/4\)-net has at most \(9^{2N}\) points and approximates the Hermitian operator norm with factor two. Integrating the resulting Gaussian tail yields

\[
\mathbb E\|G\|_{\rm op}^2
\le16N\log9+8\log2+8\le48N,
\qquad N\ge2.
\tag{R9}
\]

Since \(\mathbb E\|G\|_{\rm HS}^2=s\), equation (R8) proves \(s\le256rN\). For \(k=\lceil\eta N\rceil\), one has \(r\le2\eta N\), giving the source's \(512\eta N^2\) bound.

Finally, the spectral proportion is at most one on the exceptional event. For each fixed \(\eta\), the good event gives its bound at every \(a\le\lambda_*(\eta)\), uniformly over the temperature interval. Taking the rank upper limit, then \(\eta\downarrow0\), and using monotonicity in \(a\) proves source equation (24). This statement does not assume existence of a limiting spectral measure: it directly controls the indicated ordered upper limit of the actual expectation.

## Scope

The theorem excludes approximate reducing subspaces of macroscopic rank in the actual position measure. It does not exclude small-rank spikes, provide a uniform smallest eigenvalue of the orbit inertia, or select a common exceptional color subspace for all soft generators. Its radius and irreducibility scale depend on mass. The spectral consequence therefore supplies bulk geometric information, but does not neutralize corner charge, compare internal ordinary traces to singlet traces, give rank recovery, establish rank uniqueness, or prove the requested mass-removal and low-temperature limits. The source preserves all of these limitations.
