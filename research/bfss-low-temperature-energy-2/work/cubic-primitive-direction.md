# Cubic primitive direction

Status: an operator bound for a cubic fermion chain with an arbitrary matrix inserted at one color vertex, and its application to the first directional derivative of the three-block primitive \(D_3\). The matrix insertion is controlled by its Hilbert–Schmidt norm without a factor depending on its rank. On a finite-width separated chart, the derivative has size \(N^{3/2}/g^2\), improving on an estimate obtained by summing individual color derivatives.

This is a bound on the matrix-valued principal symbol. It is not yet a bound on the full variable-coefficient kinetic quadratic form or its Gibbs expectation. The [entry](../ENTRY.md) was read in full. The note continues [cubic primitive norm](cubic-primitive-norm.md), keeps the moving spectral frame, and uses no forum or partner unit.

## Fermionic Gram matrix

Let \(f_{i\alpha}\), \(i=1,\ldots,m\), \(\alpha=1,\ldots,r\), be complex CAR generators and define the operator-valued matrix

\[
E_{ij}=\sum_{\alpha=1}^r f_{i\alpha}^\dagger f_{j\alpha}.
\tag{1}
\]

As an operator on \(\mathbb C^m\otimes\mathcal F\), it obeys

\[
\boxed{
0\le E\le(m+r-1)I,\qquad
-(m-1)I\le E^{\mathsf T}\le rI.
}
\tag{2}
\]

Positivity is immediate by testing a vector \((\xi_j)\):
\(\sum_{ij}\langle\xi_i,E_{ij}\xi_j\rangle
=\sum_\alpha\|\sum_jf_{j\alpha}\xi_j\|^2\).
For the upper bound, decompose the Fock representation under \(U(m)\). Every highest weight \(\lambda\) satisfies \(0\le\lambda_i\le r\), because each diagonal number operator has spectrum \(0,\ldots,r\). Coupling to the dual defining representation gives the possible highest weights \(\lambda-e_i\), when dominant. With the normalization
\(c(\lambda)=\sum_i\lambda_i(\lambda_i+m+1-2i)\), the matrix (1) is half the difference between the uncoupled and coupled Casimirs. Its eigenvalues are

\[
\frac{c(\lambda)+m-c(\lambda-e_i)}2
=\lambda_i+m-i\le r+m-1.
\]

This is the defining-representation tensor rule; no estimate of a many-body operator by its fermion trace is involved. Finally, particle-hole conjugation gives the positive Gram matrix
\(\widetilde E=rI-E^{\mathsf T}\), to which the same upper bound applies. This proves both transpose inequalities in (2).

## Weighted vertex

Consider three independent complex CAR families \(A_{ab},B_{bc},C_{ac}\), of dimensions \(p\times q,q\times r,p\times r\), and nonnegative real weights \(h_a\). Put

\[
\mathfrak q_h^\dagger
=\sum_{a,b,c}h_aA_{ab}^\dagger B_{bc}^\dagger C_{ac}^\dagger,
\qquad
Q_h=\mathfrak q_h+\mathfrak q_h^\dagger,
\qquad N_*=p+q+r.
\tag{3}
\]

Then

\[
\boxed{
\|Q_h\|^2
\le\left[r(N_*-1)+q(N_*-2)\right]\sum_a h_a^2
\le(q+r)N_*\|h\|_2^2.
}
\tag{4}
\]

To prove this, particle-hole conjugate \(C\). Combine the resulting \(p\) rows with the \(q\) rows of \(B\) into a \(U(p+q)\) number matrix \(E\) with \(r\) flavors. Its off-diagonal block is

\[
E_{ba}=\sum_cB_{bc}^\dagger \widetilde C_{ac},
\qquad
\mathfrak q_h^\dagger=\sum_{a,b}h_aA_{ab}^\dagger E_{ba}.
\]

The \(A\) family is independent of \(E\). Its CAR and
\([E_{ba},E_{a'b'}]=\delta_{aa'}E_{bb'}-\delta_{bb'}E_{a'a}\)
give the exact square

\[
\begin{aligned}
Q_h^2={}&
\sum_{a,b}h_a^2E_{ab}E_{ba}\\
&+\sum_{a,b,b'}h_a^2A_{ab}^\dagger E_{bb'}A_{ab'}\\
&-\sum_{b,a,a'}h_ah_{a'}A_{ab}^\dagger E_{a'a}A_{a'b}.
\end{aligned}
\tag{5}
\]

The first term is at most
\((N_*-1)\sum_a h_a^2 E_{aa}\le r(N_*-1)\|h\|_2^2\), by \(E^2\le(N_*-1)E\). In the second term the \(q\times q\) Gram block has norm at most \(q+r-1\), and each \(A\) row has occupation at most \(q\). Its upper bound is \(q(q+r-1)\|h\|_2^2\). For the last term, the transpose bound (2) on the \(p\times p\) block gives
\(q(p-1)\|h\|_2^2\). Adding the three estimates proves (4).

For a general complex vertex matrix \(H\), consider

\[
\mathfrak q_H^\dagger
=\sum_{a,a',b,c}
H_{aa'}A_{ab}^\dagger B_{bc}^\dagger C_{a'c}^\dagger.
\tag{6}
\]

Independent unitary row rotations of the \(A\) and \(C\) families reduce \(H\) to its singular values in (3). Padding a rectangular vertex with zero rows if necessary gives

\[
\boxed{\|Q_H\|\le \sqrt{(q+r)N_*}\,\|H\|_{\rm HS}
\le N_*\|H\|_{\rm HS}.}
\tag{7}
\]

Here \(N_*\) is the sum of the padded vertex dimension and the two other color dimensions. For the vertex insertions below, the other two vertices are disjoint subspaces of the original \(N\)-dimensional color space. Their dimensions sum to at most \(N\), and the padded vertex dimension is at most \(N\), so \(N_*\le2N\). The bound therefore has a numerical constant independent of all ranks.

In particular, setting \(H=I_p\) gives \(\|Q\|\le N_*\sqrt p\), and a single fixed color vertex gives \(\|Q\|=O(q+r)\). More importantly, (7) controls a whole Hilbert–Schmidt direction at once. Summing separate singular-value bounds by the triangle inequality would lose this improvement.

## Repeated fermion leg

The matrix variation of a primitive can contain overlapping color rectangles or a fermion appearing in more than one of its three leg positions. The independent-family estimate remains applicable, with a fixed numerical cost.

Use three independent copies of the CAR space and the diagonal embedding of its one-particle space,

\[
u\longmapsto\frac{(u,u,u)}{\sqrt3}.
\]

Take the tracial conditional expectation over the two orthogonal copy combinations. It is unital and norm contractive. For a cubic exterior tensor, the expectation of the product with its three legs assigned to distinct copies is the original degree-three Clifford tensor divided by \(3^{3/2}\). Any contractions are proportional to the one-particle metric and vanish against the antisymmetric exterior tensor. Thus decoupling three overlapping legs costs at most \(3\sqrt3\).

Hermitian matrix-fermion legs may be split into creation and annihilation parts. There are at most eight patterns; particle-hole conjugation in each independent leg converts a pattern into the all-creation form used above. These operations add only a fixed numerical factor. Extending a traceless Hermitian color fermion to \(U(N)\) by an independent central Majorana, and then taking the tracial expectation over that central mode, is also contractive on the exterior tensor.

Consequently (7), with a universal numerical constant, applies to the degree-three color chains obtained by differentiating the original traceless Hermitian fermions. It is not necessary to assume that the new leg rectangles remain disjoint.

## Separated chart

Take exactly three ordered spectral bands of \(X_1\), with projectors \(P_1,P_2,P_3\), and assume the two adjacent spectral gaps are at least \(g>0\). Write \(r_{\rm out}\) for the gap between the first and third bands; then \(r_{\rm out}\ge2g\). Use the arithmetic block-center gradient

\[
v=\sum_{p=1}^3c_pP_p,\qquad
c_p=\frac{\operatorname{Tr}(P_pX_1)}{n_p},
\qquad
\Lambda_v=\frac{\|v\|_{\rm HS}}{\sqrt N\,g}.
\tag{8}
\]

Define its largest cross divided difference by

\[
\Omega_v=
\max_{\substack{a,b\\p(a)\ne p(b)}}
\frac{|c_{p(a)}-c_{p(b)}|}{|\lambda_a-\lambda_b|}.
\tag{9}
\]

The horizontal derivative of \(v\) is the orthogonal projection onto the block-center subspace, and its cross derivative is multiplication by the divided differences in (9). Therefore

\[
\|\partial_Hv\|_{\rm HS}
\le\max\{1,\Omega_v\}\|H\|_{\rm HS}.
\tag{10}
\]

For bands whose widths are at most \(\kappa g\), one has \(\Omega_v\le1+2\kappa\). The estimate below retains \(\Omega_v\), so no width-to-gap approximation is substituted into the operator.

Let \(D_3(X_1)\) be the smooth primitive defined intrinsically by the three-band creation expression and its inverse outer-gap-squared coefficient, as in the norm note. There is a numerical constant \(C\), depending only on the fixed sixteen-spin multiplicity, such that

\[
\boxed{
\|\partial_HD_3(X_1)\|
\le
C\,\frac{N^{3/2}}{g^2}
\left[\max\{1,\Omega_v\}+\Lambda_v\right]
\|H\|_{\rm HS}.
}
\tag{11}
\]

This is a full fermion operator-norm bound for every traceless Hermitian direction \(H\). It is not restricted to a single root direction.

## Derivative decomposition

Split \(H=H_{\mathfrak h}+H_{\mathfrak m}\) into block-diagonal and cross-block parts at the given point. There is a cross-block anti-Hermitian \(K\) satisfying

\[
[K,X_1]=H_{\mathfrak m},
\qquad
\|K\|_{\rm HS}\le g^{-1}\|H_{\mathfrak m}\|_{\rm HS}.
\tag{12}
\]

For example, \(K_{ab}=H_{ab}/(\lambda_b-\lambda_a)\) in a diagonal frame. The horizontal variation keeps the three projectors fixed. The cross variation is the infinitesimal gauge rotation generated by \(K\).

Differentiating the primitive has three types of terms:

* Differentiating \(\zeta_\beta=v\cdot\psi_\beta^{\rm slow}\) costs \(\|\partial_Hv\|_{\rm HS}/\sqrt2\). The cubic factor has full operator norm \(O(N^{3/2}/r_{\rm out}^2)\), by the norm note. Equation (10) gives the first term in (11).
* Differentiating a leg through the moving frame inserts \(K\) on one of its two color indices. There are only three legs and two endpoints per leg. The vertex estimate (7), with the fixed decoupling cost above, bounds each resulting weighted cubic by \(C N\|K\|_{\rm HS}/r_{\rm out}^2\). Multiplication by \(\|\zeta_\beta\|=\|v\|_{\rm HS}/\sqrt2\), followed by (12), gives \(C\Lambda_vN^{3/2}\|H\|_{\rm HS}/g^2\).
* Differentiating the inverse-gap coefficient in a horizontal direction gives a vertex insertion of \(H_{\mathfrak h}\), bounded by \(C N\|H_{\mathfrak h}\|_{\rm HS}/r_{\rm out}^3\). Multiplication by the same slow factor gives the remaining contribution of that size.

For clarity, the last two weighted estimates can be obtained without differentiating individual eigenvectors inside a band. Use

\[
\frac1{(\lambda_c-\lambda_a)^2}
=\int_0^\infty t\,e^{t\lambda_a}e^{-t\lambda_c}\,dt,
\qquad a\in1,\ c\in3.
\tag{13}
\]

After extracting \(e^{-tr_{\rm out}}\), the endpoint exponentials are contractions. Attenuation of each independent CAR leg by these contraction matrices is norm contractive; alternatively, diagonalize the endpoint matrices and use the random-sign attenuation from the norm note. A matrix inserted at an endpoint is sandwiched between contractions, so its Hilbert–Schmidt norm does not increase.

For a horizontal matrix derivative, Duhamel's formula gives

\[
\partial_He^{tA}
=\int_0^t e^{sA}He^{(t-s)A}\,ds.
\tag{14}
\]

There is therefore one additional factor of \(t\), and
\(\int_0^\infty t^2e^{-tr_{\rm out}}dt=2/r_{\rm out}^3\).
For a pure frame variation the eigenvalues stay fixed; only the color legs rotate, so \(\int_0^\infty te^{-tr_{\rm out}}dt=1/r_{\rm out}^2\) suffices. The slow-factor variation is already included in (10). This retains both the denominator response and the moving-frame response, and proves (11).

## Kinetic scope

The first-order symbol of \([T_1,D_3]\) is consequently bounded at the improved scale \(N^{1/2}/g^2\) times the classical momentum norm. This removes the extra rank factor at the level of a directional matrix symbol. A variable-coefficient operator estimate still has to control its quantization and the second-derivative correction. In particular, a directional bound does not by itself justify replacing \(\sum_a(\partial_aD_3)^\dagger(\partial_aD_3)\) by its directional supremum.

If a scalar cutoff \(\chi\) is introduced, its derivative contributes the additional exact term \((\partial_H\chi)D_3\). Maintaining the scale in (11) requires a corresponding cutoff derivative estimate, for example \(|\partial_H\chi|\le C\|H\|_{\rm HS}/(\sqrt N\,g)\) on the supported geometry. No arbitrary cutoff is silently assigned that scaling.

Thus (11) is a positive input to an actual Gibbs kinetic estimate, rather than an assertion that the hard-chart kinetic remainder has already been bounded. The [coherent-state transfer](coherent-state-current-transfer.md) supplies a positive kinetic expectation estimate once the corresponding global directional bounds hold. The [soft spectral construction](soft-spectral-coherent-current.md) verifies those bounds for a filtered three-creation channel without a chart cutoff. The complete current estimate and the original low-temperature proposition remain open.
