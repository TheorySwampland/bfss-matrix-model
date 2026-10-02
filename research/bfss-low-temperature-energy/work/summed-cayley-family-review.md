# Summed Cayley family review

All twenty-three equations of [the source](summed-cayley-family.md) pass this independent audit. The full [entry](../ENTRY.md), [problem](../input/problem.md), [normal frame](normal-screen-frame.md), [adaptive vacuum](adaptive-normal-vacuum.md), [quadratic generator](adaptive-quadratic-generator.md), [harmonic generator](harmonic-adaptive-generator.md), [Cayley gauge](cayley-adaptive-gauge.md), [CP refinement](harmonic-cp-generator.md), and [smooth local color gauge](summed-cayley-local-gauge.md) were read.

The result controls all corner derivatives of one actual smooth equivariant isometry at the specified zero-spectator family and its color orbits. Its normalized cost is \(O(q/n)\) at \(R=\sqrt n\) under the full stated charge cutoff. The proof does not control an open region of uniform width or an expander background.

## Spectrum and compression

The three two-planes in source (6) are mutually orthogonal. The actual Kato endpoint sends \(u_i\) to \(-ie_{9,i}\) and fixes \(v_i\). Thus direct evaluation of \(V^*PV\) gives exactly source (7), including
\[
f_1=\frac{4R^2+2}{R^2+1},\qquad
f_3=\frac{16R^2+2}{4R^2+1}.
\tag{1}
\]
Every other spatial-color mode is either an unchanged physical mode or a normalized orbit column; its frequency is one of the displayed \(p_i\) or \(2\). There are at most eight spectral values independently of multiplicity. The spectral high and low bounds therefore hold uniformly for \(R\ge2\).

For \(T=V^*PLG^{-1}\), the projection of each orbit column against \(P\) leaves only its partner \(v_i\). For example, on the second column,
\[
\langle v_2,PL e_2\rangle
=\frac{p_1-p_3}{\sqrt2}
=-\frac{3R^2}{\sqrt2},
\qquad
G_{22}=2.
\tag{2}
\]
The first and third columns similarly give the coefficients in source (8). Their absolute values are at most one; every other column vanishes because \(P\) is scalar on its support. This checks the sign and normalization of the large column, not only its order.

Differentiating \(L^*V=0\) and \(V^*V=1\) gives the exact extrinsic derivative \((1-VV^*)dV=-LG^{-1}D^*V\). Intrinsic frame terms cancel in the covariant derivative of \(F\), yielding source (9). No derivative of the actual normal space has been dropped.

On a low spectral vector, \(\|A_I^{\rm amb}VP_{\rm lo}\|\le2\), since \((A_I^{\rm amb})^2\le P\) and \(F\le4\) there. This gives intrinsic low–low size \(O(1)\), and high–low and high–high size \(O(R)\). The low part of \(T\) is bounded and its high part has norm \(O(R^2)\). The extrinsic blocks therefore have the sizes in source (10).

There is a direct dimension-free check of the functional-calculus step. For \(b=x^{1/4}\), \(c=z^{1/4}\), and \(h(x)=ib(b-iy)/(b+iy)\),
\[
\frac{h^{[1]}(x,z)}{h(z)}
=
\frac{i\left(1+2y^2/((b+iy)(c+iy))\right)}
{(b+c)(b^2+c^2)\,O_y(c)c}.
\tag{3}
\]
The numerator is uniformly bounded on the stated spectral ranges. The multiplier is \(O(1)\) on low–low, \(O(R^{-3/2})\) on either high–low order using the larger bound, and \(O(R^{-2})\) on high–high. Summing at most \(8^2\) spectral blocks proves \(\|J(H)\|\le C\sqrt R\), as in source (11), without an operator-Lipschitz assertion depending on dimension.

All base factors preserve the exceptional four-color space and each bulk sign space. Consequently derivative block support is retained by both compression and functional calculus. For same-sign bulk directions only \(\partial p=2sH\) survives, while opposite-sign directions give zero. At \(F=2\), the real logarithmic coefficient is \((1/4)(2s/2)=s/4\), proving source (12). Its remaining scalar coefficient is imaginary and bounded. In particular these bulk directions have no traceless-flavor part.

## CP and one-body bound

The full Hermitian derivative basis can be chosen as the disjoint union of exceptional, exceptional–bulk root, and bulk families. It is legitimate to bound the desired traceless sum by this larger positive sum. The exceptional family has only \(9\cdot4^2\) directions. Each coefficient is supported on four colors and has squared norm \(O(R)\), so normalized flavor contraction gives its Kraus square \(O(rR)\) and its CP norm \(O(rR)\).

For a root connecting the exceptional space to one bulk color, the coefficient has only those off-diagonal blocks. Its squared norm is \(O(R)\). There are a bounded number of such roots per bulk color, giving
\[
b_E\le CrnR,\qquad b_L\le CrR.
\tag{4}
\]
Subtracting the positive mean square in the flavor Kraus sum preserves these upper bounds. Each individual traceless-flavor color Kraus matrix remains off-diagonal for the same exceptional–bulk split.

The CP lemma used here was checked directly. For Kraus matrices \(\left(\begin{smallmatrix}0&A_\xi\\A_\xi^*&0\end{smallmatrix}\right)\), the diagonal color blocks are exchanged by a rectangular CP map with Schatten-infinity and Schatten-one norms \(b_E,b_L\). Its Hilbert–Schmidt norm is at most \(\sqrt{b_Eb_L}\). The off-diagonal color blocks are exchanged by \(Z\mapsto\sum_\xi A_\xi Z A_\xi\); the two Hilbert–Schmidt Cauchy estimates give norms at most \(b_E\) and \(b_L\), hence at most their geometric mean. The orthogonal block decomposition proves the claimed full map bound. With (4), this gives source (15), \(\lambda_S+\lambda_H\le CrR\sqrt n\). Replacing it by \(rnR\) would lose the essential factor.

For \(T_S=r^{-1}\operatorname{Tr}_{\rm flavor}\sum S_a^2\), the exceptional block is \(O(nR)\) on four colors. The bulk block is \(O(R+n)\): the star part contributes \(O(R)\), while the complete same-sign Hermitian basis has square sum equal to its block dimension. Thus
\[
\|T_S\|_{\rm HS}
\le C\sqrt{4n^2R^2+n(R+n)^2}
\le C(nR+n^{3/2}),
\qquad
r\operatorname{Tr}T_S\le Cr(nR+n^2).
\tag{5}
\]
This verifies source (16)–(17), including the exact vacuum identity.

Every star Kraus matrix is color traceless, so it contributes nothing to \(E_H\). For the exceptional Kraus matrices, support on four colors gives \(|\operatorname{Tr}C|\le2\|C\|_{\rm HS}\), and hence \(\|E_H\|_{\rm HS}\le2\operatorname{Tr}B_H^{\rm exc}\le CrR\). The source uses a harmless larger factor four. Meanwhile (4) gives \(\|B_H\|_{\rm HS}\le CrnR\). Therefore
\[
\left\|\frac{rB_H-E_H}{r^2-1}\right\|_{\rm HS}\le CnR.
\tag{6}
\]
This checks source (18). The bulk scalar coefficients do not enter either \(B_H\) or \(E_H\).

## Actual equivariant gauge

The local-gauge dependency was independently checked in full. The orbit stabilizer is constant for \(R>1\). On its orthogonal Lie algebra complement, the nonzero \(A_1\) gaps control every off-diagonal entry except the \(1,4\) pair. That pair is controlled by separate entries of \([X,A_2]\); the remaining chain diagonal is controlled by the \(1,2\) and \(2,3\) commutators. Hence \(\|X\|_{\rm HS}\le\|[X,A]\|_{\rm HS}\). The radial velocity is orthogonal to those orbit directions.

The spectral high subspace has entirely high physical color image under \(V\). Low spectral vectors have high physical color leakage only through \(v_1,v_3\), of order \(R^{-1}\). Equivariance gives exactly
\[
M_{C_0}([X,A])
=X_{\rm in}-C_0(V^*X_{\rm amb}V)C_0^{-1}.
\tag{7}
\]
The physical high–low color gap bounds the cross block of \(X\) by \(C/R\) times its actual orbit tangent norm. Together with the leakage estimate, this compensates the \(O(\sqrt R)\) high–low dilation ratio. The orbit mean is therefore uniformly bounded in the corner tangent metric.

Radially, the rotating two-plane basis has connection \(\alpha=-\dot Z Z^*\). Substitution into the exact pullback cancels the potentially amplified moving-basis terms. Its remaining phase derivatives are \(O(R^{-3/2})\), and the real rotation has zero flavor trace. This checks the radial bound used in the local-gauge source.

Finally that source constructs one equivariant tube extension, rather than independently prescribing jets. The embedded orbit-radial manifold has an invariant variable-radius normal tube. Exponentiating its smooth normal linear form, with normal and radial cutoffs, gives \(u=1\) on the entire family and
\[
du(H)=-m_{C_0}(P_{\rm N}H).
\tag{8}
\]
The stabilizer acts compatibly on this formula. The tube width may depend on rank and radius, but smooth extension by the identity is valid. Consequently the corrected mean is \(m_{C_0}(P_{\rm T}H)\), proving the complete directional Gram bound used in source (19). The construction does not assume that the tangential mean vanishes.

At those points the correction adds only a mean-color anti-Hermitian coefficient. It leaves the Hermitian family, vacuum trace, and traceless-flavor passive family unchanged. Thus the CP estimates above remain the relevant ones.

## Connection and carrier

The remaining actual normal connection is split off as in source (20). The frame estimate gives \(\sum\alpha_a^*\alpha_a\le Cn1\). Schwarz for normalized partial trace gives the same bound for its mean; a two-term square estimate bounds its mean-zero part by \(4Cn1\). The harmonic-generator bound with zero mean and zero Hermitian part therefore costs \(CnC_{\rm b}/r\). The full Hermitian version of the frame derivative theorem supplies this estimate on precisely the larger basis used in the proof.

After common flavor averaging, mean and traceless passive coefficients are orthogonal. The pair annihilator, pair creator, and passive term also have different output bidegrees on the original carrier. The CP refinement accordingly gives
\[
\begin{aligned}
\text{pair}&\le D+\|T_S\|_{\rm HS}
(\sqrt{c_\alpha}+\sqrt{c_\beta})
+\lambda_SC_{\rm b}/(r^2-1),\\
\text{traceless passive}
&\le\lambda_HC_{\rm b}/(r^2-1)
+\|R_H\|_{\rm HS}(\sqrt{c_\alpha}+\sqrt{c_\beta}).
\end{aligned}
\tag{9}
\]
These are source (21)–(22). They follow by dropping the negative mixed-color square in the exact CP identity and applying Cauchy to the two fixed-sector color generators. No assumption that creation outputs remain harmonic is made.

The mean term is bounded by \(CC_\lambda\). Combining (5)–(6), (9), and the connection allowance, with a squared triangle inequality only for the two traceless passive pieces, gives
\[
C\left[
r(n^2+nR)
+\left(1+\frac{n+R\sqrt n}{r}\right)C_\lambda
+(nR+n^{3/2})\sqrt{C_\lambda}
\right].
\tag{10}
\]
This is the full statement (3). External correlations cause no change: each inequality is a form inequality on the original carrier before the squeeze.

At \(R=\sqrt n\), \(r=8q\), \(M\ge n\), and \(C_\lambda\le32nq^2\), dividing (10) by \(2Mn^2\) gives respectively \(O(q/n)\), \(O(q/n+q^2/n^2)\), and \(O(q/n)\). Since \(q/n\le1/32\), source (4) follows. The physical kinetic coefficient has not been replaced by a coordinate convention.

## Finite diagnostic

The independently written [summed matrix diagnostic](check-summed-cayley-gauge.py) constructs the full orbit, frame, compression, and covariant derivative in every requested spatial-color direction. It separates intrinsic and extrinsic terms, uses the stable Cayley Fréchet multiplier, and computes the actual CP maps and one-body coefficients by flavor contraction. An explicit traceless Hermitian flavor-basis comparison verifies the CP and \(E_H\) contraction conventions. The code also checks CP self-adjointness and \(B_H=r(T_H-\sum A_a^2)\).

Commands of the form \(\texttt{uv run research/bfss-low-temperature-energy/work/check-summed-cayley-gauge.py --n 6 --amplitude 2 7 31 --sum-all --full-hermitian}\), and the same command with \(n=10\), completed successfully. They sum \(9n^2\) directions, including the trace directions used by the proof. For \(q=1\), selected output is:

| \(n\) | \(R\) | \(\lambda_S\) | \(\lambda_H\) | \(\|T_S\|_{\rm HS}\) | \(\|R_H\|_{\rm HS}\) | \(D\) |
| ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| 6 | 2 | 0.67861 | 0.67775 | 0.50296 | 0.20107 | 9.7488 |
| 6 | 7 | 2.83297 | 2.88094 | 0.98816 | 0.82235 | 18.1642 |
| 6 | 31 | 14.05196 | 14.46281 | 4.11108 | 4.08484 | 72.1991 |
| 10 | 2 | 0.96099 | 0.96933 | 1.10525 | 0.36943 | 27.7783 |
| 10 | 7 | 4.34662 | 4.49274 | 2.11968 | 1.70135 | 49.2489 |
| 10 | 31 | 21.92150 | 22.76021 | 8.62361 | 8.60017 | 178.2457 |

These diagnostics test the covariant coefficient matrices underlying the analytic scaling. They do not numerically implement the slice gauge or the normal connection, whose bounds were checked analytically above. The sampled small ranks need not satisfy the eventual carrier row restriction; the matrix identities themselves do not use it.

All source equations (1)–(23) pass with their stated scope. The single smooth map and the full derivative sum are established at the family points. A bound on a whole base region, a useful tube width, an expander extension, carrier support, and a complete interacting or thermal comparison remain separate.
