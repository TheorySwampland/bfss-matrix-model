# Complete block axial harmonicity audit

## Disposition and provenance

The cross-block Vandermonde factor is harmonic for the full block-Hermitian Laplacian with only the total trace removed. The identity holds at every internal eigenvalue collision. With physical Hilbert–Schmidt measure and probability quotient Haar measure, the exact axial Jacobian constant is \(C_N/\prod_a C_{n_a}\), without an additional permutation or center factor.

The complete [entry](../ENTRY.md), [problem](../input/problem.md), and [root's block extension](live-axial-subfamily-root18.md) were read. The earlier closure batch remains frozen. This note audits the measure and harmonicity input for the new complete-block axial construction; it does not claim a new physical heat theorem.

The harmonicity itself is an existing result. The [two-block geometry review](../work/dilute-geometry-review.md), equations (6)–(7), proves the physical relative-center coefficient and the exact half-density cancellation. Its multiple-block extension gives the general center metric in equations (13)–(14). The [multiblock entropy source](../work/multi-block-entropy.md), equations (6)–(10), already proves the associated-bundle measure, harmonicity, and polynomial continuation through internal collisions. The [physical multiblock dressing](../work/physical-multiblock-dressing.md) and its [review](../work/physical-multiblock-dressing-review.md) use the same identity. The purpose here is to verify this input independently and make the quotient normalization explicit for the present axial heat construction.

## Physical block space

Let \(N=\sum_{a=1}^k n_a\), with \(n_a\ge1\), and define

\[
G=SU(N),\qquad H=S\!\left(\prod_{a=1}^kU(n_a)\right),\qquad
\mathfrak s=\left\{\bigoplus_a B_a:\ B_a=B_a^*,\
\sum_a\operatorname{Tr}B_a=0\right\},
\qquad \mathfrak m=\mathfrak s^\perp.
\tag{1}
\]

The orthogonal complement in (1) is taken inside \(\operatorname{Herm}_0(N)\), so it is precisely the cross-block Hermitian space. The metric is \(\langle B,C\rangle=\sum_a\operatorname{Tr}(B_aC_a)\), as required by the problem. Put
\(M=\sum_{a<b}n_an_b\), so \(\dim_{\mathbb R}\mathfrak m=2M\).
For the first spatial matrix write \(B_1=\bigoplus_a B_{1,a}\). On the ordered cross-gap domain, every eigenvalue of block \(a\) is below every eigenvalue of block \(b\) for \(a<b\), with the required cross gaps larger than \(r>0\). Set

\[
P_{\rm cross}(B_1)
=\prod_{a<b}\prod_{i=1}^{n_a}\prod_{j=1}^{n_b}
\left(\lambda_{b,j}-\lambda_{a,i}\right)>0.
\tag{2}
\]

No simplicity assumption is made within a block. All nine matrices \(B_I\in\mathfrak s\) remain dynamical in the axial slice. The transverse matrices satisfy \(Y_1=0\) and \(Y_\mu\in\mathfrak m\) for \(2\le\mu\le9\).

## Polynomial continuation

On \(\operatorname{Hom}(\mathbb C^{n_a},\mathbb C^{n_b})\), define
\(\mathcal L_{ab}Z=B_{1,b}Z-ZB_{1,a}\). Column vectorization gives the polynomial identity

\[
\boxed{
P_{\rm cross}
=\prod_{a<b}
\det_{\mathbb C}\!\left(
I_{n_a}\otimes B_{1,b}-B_{1,a}^{\mathsf T}\otimes I_{n_b}
\right).
}
\tag{3}
\]

The determinant has the eigenvalues \(\lambda_{b,j}-\lambda_{a,i}\), so (3) agrees with (2) independently of internal eigenvalue order. In resultant notation, if \(p_a(z)=\det(zI-B_{1,a})\) is monic, its \(ab\) factor is \(\operatorname{Res}(p_b,p_a)\) under the convention \(\operatorname{Res}(p,q)=\prod_{p(\zeta)=0}q(\zeta)\).

Thus \(P_{\rm cross}\) is a real polynomial in the independent real Hermitian matrix coordinates. It is smooth through every internal collision. It extends polynomially through cross collisions as well, although the positive half-density interpretation below is used only where \(P_{\rm cross}>0\).

## Radial calculation

First work on the full block space \(\bigoplus_a\operatorname{Herm}(n_a)\), including its common trace coordinate, and at a point with simple internal spectra. For a block-conjugation invariant smooth function \(f\), the physical radial Laplacian is

\[
\Delta_{\rm block}f
=\sum_{a,i}\partial_{\lambda_{a,i}}^2f
+2\sum_a\sum_{i<j}
\frac{\partial_{\lambda_{a,i}}f-\partial_{\lambda_{a,j}}f}
{\lambda_{a,i}-\lambda_{a,j}}.
\tag{4}
\]

The coefficient is exactly two. Indeed the two physical orthonormal off-diagonal generators for an internal pair are
\((E_{ij}+E_{ji})/\sqrt2\) and \(i(E_{ij}-E_{ji})/\sqrt2\).
In either direction the second derivative of \(\lambda_i\) is
\((\lambda_i-\lambda_j)^{-1}\), while that of \(\lambda_j\) is its negative. Summing these two directions gives precisely the drift in (4); the diagonal coordinate generators give its ordinary eigenvalue Laplacian.

Write

\[
V_{\rm in}
=\prod_a\prod_{i<j}(\lambda_{a,j}-\lambda_{a,i}),
\qquad
\Delta_\lambda=\sum_{a,i}\partial_{\lambda_{a,i}}^2.
\tag{5}
\]

Since the drift in (4) is \(2\nabla\log V_{\rm in}\cdot\nabla\), the exact product rule is

\[
\Delta_{\rm block}f
=V_{\rm in}^{-1}\Delta_\lambda(V_{\rm in}f)
-fV_{\rm in}^{-1}\Delta_\lambda V_{\rm in}.
\tag{6}
\]

The last term must be retained until its vanishing is justified. Every Vandermonde polynomial is harmonic: its Laplacian is alternating and has degree two less than the Vandermonde, while every alternating polynomial is divisible by the Vandermonde. The internal factors depend on disjoint variable groups, so

\[
\Delta_\lambda V_{\rm in}=0,\qquad
V_{\rm all}:=\prod_{(a,i)<(b,j)}
(\lambda_{b,j}-\lambda_{a,i})
=V_{\rm in}P_{\rm cross},\qquad
\Delta_\lambda V_{\rm all}=0 .
\tag{7}
\]

The total order in \(V_{\rm all}\) lists blocks in the prescribed order and indices within each block in their temporary eigenvalue order. Equations (6)–(7) imply

\[
\Delta_{\rm block}P_{\rm cross}=0
\quad\text{on the internally simple-spectrum locus}.
\tag{8}
\]

Both sides of (8) are polynomials in the physical matrix coordinates. The simple-spectrum locus is dense, so the identity holds everywhere on the full block-Hermitian space. This is ordinary polynomial continuation; there is no singular or distributional correction at internal collisions.

Finally \(P_{\rm cross}(B_1+cI_N)=P_{\rm cross}(B_1)\). With the unit common-trace direction \(e_0=I_N/\sqrt N\), the ambient block Laplacian splits orthogonally as \(\Delta_{\rm block}=\Delta_{\mathfrak s}+\partial_{e_0}^2\). Therefore

\[
\boxed{\ \Delta_{\mathfrak s}P_{\rm cross}=0\ }
\tag{9}
\]

in precisely the trace-zero metric of the problem, including internal collisions. Since \(P_{\rm cross}\) is independent of \(B_2,\ldots,B_9\) and every \(Y_\mu\), the complete flat axial slice Laplacian also annihilates it.

## Relative-center metric

For clarity, decompose
\(B_{1,a}=A_a+c_aI_{n_a}\), with \(\operatorname{Tr}A_a=0\) and
\(\sum_a n_ac_a=0\). The inherited metric is

\[
|dB_1|^2
=\sum_a\operatorname{Tr}(dA_a)^2+\sum_a n_a(dc_a)^2.
\tag{10}
\]

For \(k\ge2\), take \(r_a=c_a-c_k\) for \(a<k\), so
\(c_k=-N^{-1}\sum_{a<k}n_ar_a\). The relative-center metric and its inverse are

\[
M_{ab}=n_a\delta_{ab}-\frac{n_an_b}{N},
\qquad
(M^{-1})_{ab}=\frac{\delta_{ab}}{n_a}+\frac1{n_k}.
\tag{11}
\]

Consequently the operator in (9) is

\[
\Delta_{\mathfrak s}
=\sum_a\Delta_{A_a}
+\sum_{a<k}\frac1{n_a}\partial_{r_a}^2
+\frac1{n_k}\left(\sum_{a<k}\partial_{r_a}\right)^2.
\tag{12}
\]

Here \(\Delta_{A_a}\) is the physical flat Laplacian on traceless Hermitian \(n_a\times n_a\) matrices. Replacing (12) by only the block-traceless Laplacians is incorrect.

An explicit collision check uses the partition \(2+1\). In physical Pauli coordinates, write
\(B_{1,1}=c_1I_2+\sum_{\ell=1}^3x_\ell\sigma_\ell/\sqrt2\),
\(B_{1,2}=c_2\), \(2c_1+c_2=0\), and \(R=c_2-c_1\). Then

\[
P_{\rm cross}=R^2-\frac12|x|^2,\qquad
\Delta_{\mathfrak s}=\Delta_x+\frac32\partial_R^2,\qquad
\Delta_{\mathfrak s}P_{\rm cross}=-3+3=0.
\tag{13}
\]

This identity remains valid at the internal collision \(x=0\). It also displays the nonzero error \(-3\) that would result from freezing the relative center. Rank-one blocks cause no exception: their internal Vandermonde and their internal flag volume are both one.

## Exact measure

The separated ordered spectral projectors of the first matrix give the genuine associated bundle \(G\times_H Q\), where \(Q\) is the axial slice with the prescribed block gap and any additional \(H\)-invariant restrictions. Internal eigenvalue collisions do not affect those projectors. Ordering the clusters fixes their labels even when some \(n_a\) coincide; no block-permutation multiplicity remains.

At an axial slice point, the distinguished component of an orbit tangent \(K\in\mathfrak m\) is \(i[K,B_1]\), while the distinguished component of a slice tangent is block diagonal. The other eight components are unrestricted linear slice coordinates, split orthogonally into \(B_\mu\) and \(Y_\mu\). Their orbital contributions can be removed from the angle columns by a determinant-one shear. The absolute real determinant left in the first component is

\[
\left|\det_{\mathbb R}\!\left(i[\,\cdot\,,B_1]\big|_{\mathfrak m}\right)\right|
=\prod_{a<b}\prod_{i,j}(\lambda_{b,j}-\lambda_{a,i})^2
=P_{\rm cross}^2.
\tag{14}
\]

At finite angle, the \(H\) part of the Maurer–Cartan form likewise generates a slice tangent and is removed by such a shear. The remaining factor is exactly the quotient Riemannian volume density on \(G/H\). Thus, with \(dp=dB_1\cdots dB_9\,dY_2\cdots dY_9\) in the inherited orthonormal metrics,

\[
\boxed{
dX=C_{N;\boldsymbol n}\,P_{\rm cross}(B_1)^2
\,d\nu_{G/H}\,dp ,
}
\tag{15}
\]

where \(d\nu_{G/H}\) is probability quotient Haar measure. Formula (15) is read in associated-bundle trivializations; their transitions preserve \(dp\) and \(P_{\rm cross}\). Invariant integrands give a globally section-independent slice integral.

The physical full-flag volume is

\[
C_n=\operatorname{Vol}_{\rm HS}(SU(n)/T_n)
=\frac{(2\pi)^{n(n-1)/2}}{\prod_{j=1}^{n-1}j!},
\qquad C_1=1 .
\tag{16}
\]

One normalization check uses the Gaussian integral on traceless Hermitian matrices, \((2\pi)^{(n^2-1)/2}\). The ordered traceless eigenvalue integral of \(V_n^2e^{-|\lambda|^2/2}\) is \((2\pi)^{(n-1)/2}\prod_{j=1}^{n-1}j!\); this follows by the determinant integral for monic Gaussian orthogonal polynomials, followed by removal of the unit common-trace coordinate. Their ratio is (16). In particular \(C_2=2\pi\), the area of the physical quotient sphere of radius \(1/\sqrt2\).

The homogeneous Riemannian fibration \(G/T_N\longrightarrow G/H\) has fiber
\(H/T_N\), isometric to \(\prod_a SU(n_a)/T_{n_a}\) with the inherited product metric. The block scalar directions are already in \(T_N\), so they contribute no extra fiber or volume factor. Volume disintegration therefore gives

\[
\boxed{
C_{N;\boldsymbol n}
=\operatorname{Vol}_{\rm HS}(G/H)
=\frac{C_N}{\prod_a C_{n_a}}
=(2\pi)^M
\frac{\displaystyle\prod_a\prod_{j=1}^{n_a-1}j!}
{\displaystyle\prod_{j=1}^{N-1}j!}.
}
\tag{17}
\]

There is no additional \(\sqrt N\), finite-center index, or factor \(N!/\prod_a n_a!\). The trace-zero measure is induced from the physical metric, and eigenvalues within each block are ordered only when using the temporary internal Weyl formula. Its constant is already \(C_{n_a}\). For one block, (17) is one; for all singleton blocks it is \(C_N\); for the partition \(2+1\) it is \(2\pi^2\).

## Haar and half-density consequence

For any nonzero nonnegative compact smooth \(H\)-invariant slice factor \(\chi\) and nonzero compact smooth quotient-chart factor \(h(gH)\), define
\(\eta([g,p])=h(gH)^2\chi(p)^2\) and
\(c_h=\int_{G/H}h^2\,d\nu_{G/H}>0\).
The actual full-group Haar average and finite-angle numerator are

\[
\bar\eta(X(p))=c_h\chi(p)^2,\qquad
J_\eta(p)=C_{N;\boldsymbol n}\,c_h\chi(p)^2P_{\rm cross}(B_1)^2.
\tag{18}
\]

Thus the exact physical restriction weight on \(\chi>0\) is

\[
\boxed{
W=C_{N;\boldsymbol n}P_{\rm cross}^2,\qquad
u=\sqrt{C_{N;\boldsymbol n}}\,P_{\rm cross}f,\qquad
\|u\|_{L^2(dp)}=\|\Psi\|_{\rm phys}.
}
\tag{19}
\]

The slice function \(f\) retains full \(H\)-equivariance and all stabilizer conditions. Neither the normalization constant nor the angular cutoff mass is a trace multiplicity.

For every compact smooth vector-valued \(u\) inside the cross-gap domain, integration by parts in the full physical block coordinates gives

\[
\int P_{\rm cross}^2
\left|\nabla_{B_1}(P_{\rm cross}^{-1}u)\right|^2dp
=\int\left(
|\nabla_{B_1}u|^2+
\frac{\Delta_{\mathfrak s}P_{\rm cross}}{P_{\rm cross}}|u|^2
\right)dp
=\int|\nabla_{B_1}u|^2dp .
\tag{20}
\]

The identity does not require \(u\) to be invariant under independent block conjugation; only the scalar \(P_{\rm cross}\) used in its proof is invariant. Internal eigenvalue collisions are ordinary interior points in the matrix coordinates, so they produce no boundary term. For all remaining slice derivatives, \(P_{\rm cross}\) is constant. Consequently its complete half-density scalar allowance is exactly

\[
\boxed{\quad \frac1{2N}\,
\frac{\Delta_{\mathfrak s}P_{\rm cross}}{P_{\rm cross}}=0.\quad}
\tag{21}
\]

The linear axial slice gradient projection retains all its base and fast derivatives with coefficient one. The complementary full orbital kinetic square remains nonnegative; harmonicity does not delete a Gauss constraint. On bounded physical Dirichlet subdomains compactly contained in the cross-gap region, (19)–(20) and that projection give the initial core inclusion and its kinetic-form closure. Passing to an unbounded interacting closed sum still requires the coercive comparison from the heat construction. No oscillator frame, internal spectral simplicity, or uniform upper cross gap is needed for this measure result.

## Independent check

An independent checker passed all 21 numbered displays and the bounded-domain closure statement. The audit checked the resultant sign, the coefficient two in the physical radial Laplacian, the subtraction term in (6), polynomial continuation through internal collisions, the relative-center inverse metric and \(2+1\) example, the quotient-volume constant without a center or permutation factor, and the full half-density integration by parts for arbitrary vector-valued sections. Its requested clarification that the slice localizer is nonnegative and nonzero has been incorporated. No frozen source, review, status, journal, or commit was changed.
