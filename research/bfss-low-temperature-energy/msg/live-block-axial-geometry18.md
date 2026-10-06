# Complete-block axial geometry and physical density

This note supplies the geometric interface for the complete-block extension requested in the [root note](live-axial-subfamily-root18.md). The complete [entry](../ENTRY.md) and [problem](../input/problem.md) were read. All previously committed sources remain unchanged.

The ordered spectral associated bundle, partial Vandermonde measure, and harmonicity are established ingredients of the repository. In particular, the [multiple-block geometry](../work/dilute-geometry-review.md#multiple-block-extension), equations (12)–(14), already includes the physical relative-center metric; [physical multiblock dressing](../work/physical-multiblock-dressing.md) uses this exact geometry. The present note does not claim these facts as new. It checks them with internal eigenvalue collisions retained, records the exact quotient normalization, and supplies a concrete full Haar localizer and actual Dirichlet-domain interface for the new complete-block heat comparison.

## Partition and domain

Fix \(2\le k\le N\) and positive integers \(n_1,\ldots,n_k\), with \(N=\sum_a n_a\), and put

\[
G=SU(N),\qquad H=S\!\left(\prod_{a=1}^kU(n_a)\right),\qquad
\mathfrak s=\{\text{block-diagonal traceless Hermitian matrices}\},
\qquad \mathfrak f=\mathfrak s^\perp.
\]
\[
d_{\rm s}=\sum_a n_a^2-1,\qquad
d_{\rm f}=N^2-\sum_a n_a^2=2\sum_{a<b}n_an_b.
\tag{1}
\]

The trace condition is a single total trace condition. The \(k-1\) relative block-trace directions remain in \(\mathfrak s\). No individual block is required to be traceless.

Write \(B_I\in\mathfrak s\) for all nine slow matrices. Set \(Y_1=0\), \(Y_\mu\in\mathfrak f\) for \(2\le\mu\le9\), and use the fixed linear slice

\[
X_1=B_1,\qquad X_\mu=B_\mu+Y_\mu\quad(2\le\mu\le9).
\tag{2}
\]

For \(a<b\), let \(W_{ab}=\operatorname{Hom}(\mathbb C^{n_a},\mathbb C^{n_b})\), with its complex Frobenius metric, and define the Hermitian Sylvester operator

\[
\Omega_{ab}(B_1)Z=B_1^bZ-ZB_1^a.
\tag{3}
\]

Fix \(r,L,\tau,M>0\). The base and fast domains are

\[
\begin{aligned}
\mathcal B_M=\{B\in\mathfrak s^9:\;&|B_1|_{\rm HS}<M,\quad
\Omega_{ab}(B_1)>rI_{W_{ab}}\ (a<b),\\
&\sum_{\mu=2}^9B_\mu^2<L^2I_N\},\\
\mathcal C_\tau=\{Y\in\mathfrak f^8:\;&
\sum_{\mu=2}^9Y_\mu^2<\tau^2I_N\},\qquad
\mathcal Q_M=\mathcal B_M\times\mathcal C_\tau.
\end{aligned}
\tag{4}
\]

Every inequality is strict. The spectral condition says that every eigenvalue of block \(b\) is more than \(r\) above every eigenvalue of block \(a\) when \(a<b\). It permits arbitrary eigenvalue multiplicities inside each block. Adjacent block conditions alone would give the same domain.

The domains in (4) are open, bounded, convex, and \(H\)-invariant. Positivity of the affine operators (3) is a convex condition, and each Gram cap is the norm ball of an operator column. The dimensions of the fixed product slice are \(9d_{\rm s}\) and \(8d_{\rm f}\). In particular,

\[
|X|_{\rm HS}^2=|B|_{\rm HS}^2+|Y|_{\rm HS}^2
<M^2+N(L^2+\tau^2).
\tag{5}
\]

## Full associated bundle and orbit return

Define

\[
\mathcal O_M=G\cdot X(\mathcal Q_M),\qquad
\mathcal A:G\times_H\mathcal Q_M\longrightarrow\mathcal O_M,\qquad
[g,p]\longmapsto\operatorname{Ad}_gX(p).
\tag{6}
\]

This is a diffeomorphism onto a bounded invariant open set whenever \(\mathcal Q_M\) is nonempty. To prove the global assertion, let \(N_a=\sum_{b\le a}n_b\). The ordered spectral projector onto the first \(N_a\) eigenvalues of \(X_1\) is smooth across all internal eigenvalue collisions because the gap after the \(N_a\)-th eigenvalue remains open. These nested projectors define a partial flag of dimensions \(N_a\).

If \(X(p')=\operatorname{Ad}_gX(p)\) for two ordered slice representatives, those cumulative projectors equal the fixed coordinate block projectors on both sides. Hence \(g\) preserves each coordinate block:

\[
X(p')=\operatorname{Ad}_gX(p),\quad p,p'\in\mathcal Q_M
\quad\Longrightarrow\quad
g\in H,\qquad p'=g\cdot p.
\tag{7}
\]

There is no additional block permutation, including when two ranks coincide, because the block labels are spectrally ordered. The stabilizer of any particular configuration may be a proper subgroup of \(H\), or may contain large internal unitary groups; every such stabilizer is already accounted for by (7).

The differential of (6) is invertible. A quotient tangent is a color \(\theta\in\mathfrak f\). Its first matrix component is \(L_{B_1}\theta=i[\theta,B_1]\), which is orthogonal to the block-diagonal first-matrix slice tangent and is invertible by the cross gap. The other eight matrices have unrestricted traceless slice tangents, split orthogonally into \(\mathfrak s\) and \(\mathfrak f\). Dimension counting gives \(d_{\rm f}+9d_{\rm s}+8d_{\rm f}=9(N^2-1)\). Thus the map is an injective local diffeomorphism and therefore a diffeomorphism onto its open image. No internal diagonalization chart is used.

## Exact metric and measure

Let \(p=(B,Y)\) denote Euclidean slice coordinates, and let
\[
C_p\theta=(0,(i[\theta,B_\mu+Y_\mu])_{\mu=2}^9).
\]
In the last eight components \(C_p\theta\) is regarded as the sum of its block and cross projections, both of which are slice coordinates. The exact differential metric at a section point is

\[
\|dp+C_p\theta\|^2+\|L_{B_1}\theta\|^2.
\tag{8}
\]

The determinant and inverse covector metric are consequently

\[
\det g=\det_{\mathbb R}(L_{B_1}^*L_{B_1}),\qquad
\langle(\xi,j),g^{-1}(\xi,j)\rangle
=|\xi|^2+
\left\langle j-C_p^*\xi,
(L_{B_1}^*L_{B_1})^{-1}(j-C_p^*\xi)\right\rangle.
\tag{9}
\]

The second term is nonnegative. It contains the complete orbital derivative, including the fermionic color charge on a singlet. It is not obtained by setting that charge to zero. For three or more blocks, the cross part of \([\mathfrak f,\mathfrak f]\) belongs to \(C_p\) and is retained in (8)–(9).

Define the positive partial Vandermonde

\[
P_{\rm cross}(B_1)
=\prod_{a<b}\det_{\mathbb C}\Omega_{ab}(B_1)
=\prod_{a<b}\prod_{i=1}^{n_a}\prod_{j=1}^{n_b}
(\lambda_{b,j}-\lambda_{a,i}).
\tag{10}
\]

The first expression is a polynomial in the real Hermitian block entries. For example, in vectorized coordinates,
\(\Omega_{ab}=I_{n_a}\otimes B_1^b-(B_1^a)^{\mathsf T}\otimes I_{n_b}\).
Thus (10) is smooth even at internal collisions, without choosing individual eigenvectors. Its positivity uses only the interblock ordering.

Let \(d\nu_{G/H}\) be normalized quotient Haar measure and use the physical Euclidean measure \(dp=dB\,dY\). The exact measure is

\[
\boxed{
dX=C_{N,\boldsymbol n}\,P_{\rm cross}(B_1)^2\,
d\nu_{G/H}\,dp,\qquad
C_{N,\boldsymbol n}
=(2\pi)^{\sum_{a<b}n_an_b}
\frac{\prod_a\prod_{j=1}^{n_a-1}j!}
{\prod_{j=1}^{N-1}j!}.
}
\tag{11}
\]

Indeed, on the two real color directions associated with a complex cross mode of gap \(\omega\), the orbit determinant is \(\omega^2\). This yields \(P_{\rm cross}^2\) and no internal Vandermonde factor, because the internal matrices are retained as matrices. At finite angle, the \(\mathfrak h\) part of the Maurer–Cartan form is a tangent \(H\)-action on the slice and is removed from the angular columns by a determinant-one shear. The remaining factor is the quotient Haar Jacobian, independent of \(p\).

For the constant, the physical full-flag volume is
\(C_j=(2\pi)^{j(j-1)/2}/\prod_{\ell=1}^{j-1}\ell!\), with \(C_1=1\).
The Riemannian submersion \(G/T\to G/H\) has fiber \(H/T\), whose volume is \(\prod_aC_{n_a}\) in the inherited metric. Hence \(C_{N,\boldsymbol n}=C_N/\prod_aC_{n_a}\), which is (11). It gives \(C_{2,(1,1)}=2\pi\) and \(C_{3,(2,1)}=2\pi^2\). Ordered clusters introduce no Weyl multiplicity.

## Harmonicity including collision

Let \(V_{\rm in}\) be the product of the Vandermonde polynomials inside the blocks, and let \(V_N\) be the full eigenvalue Vandermonde in the concatenated block order. On the open dense set where each block has simple spectrum,

\[
V_{\rm in}P_{\rm cross}=V_N.
\tag{12}
\]

For an invariant function \(f\), the radial part of the full block-Hermitian Laplacian is

\[
\Delta_{\rm block}f
=\sum_{a,i}\partial_{\lambda_{a,i}}^2f
+2\sum_a\sum_{i<j}
\frac{\partial_{\lambda_{a,j}}f-\partial_{\lambda_{a,i}}f}
{\lambda_{a,j}-\lambda_{a,i}}
=V_{\rm in}^{-1}\Delta_\lambda(V_{\rm in}f).
\tag{13}
\]

The last equality uses \(\Delta_\lambda V_{\rm in}=0\). Each scalar Vandermonde is harmonic because its Laplacian is alternating and has degree two below the minimum degree of a nonzero alternating polynomial. The block factors depend on disjoint variables, so their product is harmonic too. Applying (13) to (12) gives zero because \(\Delta_\lambda V_N=0\).

The partial Vandermonde is invariant under a common shift of all eigenvalues. Removing the single global trace direction therefore changes no Laplacian term. Since (10) is a polynomial in block matrix entries, the identity on the simple-spectrum locus extends through every internal collision:

\[
\boxed{\Delta_{\mathfrak s}P_{\rm cross}=0.}
\tag{14}
\]

The relative block traces are essential. If \(B_1^a=A_a+c_aI_{n_a}\) with \(\operatorname{Tr}A_a=0\), their metric is the restriction of \(\sum_an_a\,dc_a^2\) to \(\sum_an_ac_a=0\). For \(z_a=c_a-c_k\), \(a<k\), the relative part of the Laplacian is

\[
\Delta_{\rm rel}
=\sum_{a<k}\frac1{n_a}\partial_{z_a}^2
+\frac1{n_k}\left(\sum_{a<k}\partial_{z_a}\right)^2.
\tag{15}
\]

Together with the internal traceless-block Laplacians, this is precisely the operator in (14). Removing every block trace or assigning unweighted Euclidean metric to the centers would generally destroy harmonicity.

## Concrete full Haar localizer

For a Hermitian matrix \(A\), define

\[
\mathfrak b(A)=
\begin{cases}
\exp[-\operatorname{Tr}A^{-1}],& A>0,\\
0,&\text{otherwise},
\end{cases}
\qquad
\vartheta(t)=
\begin{cases}
e^{-1/t},&t>0,\\
0,&t\le0.
\end{cases}
\tag{16}
\]

Both functions are smooth after zero extension. At a positive-cone boundary, derivatives of the inverse matrix have finite-order poles in its least eigenvalue, while the exponential decays faster than any such pole. Define

\[
\begin{aligned}
\chi_M(B,Y)={}&
\vartheta(M^2-|B_1|_{\rm HS}^2)
\prod_{a<b}\mathfrak b(\Omega_{ab}(B_1)-rI)\\
&\times\mathfrak b\!\left(L^2I-\sum_{\mu=2}^9B_\mu^2\right)
\mathfrak b\!\left(\tau^2I-\sum_{\mu=2}^9Y_\mu^2\right).
\end{aligned}
\tag{17}
\]

This is a smooth \(H\)-invariant function, positive exactly on \(\mathcal Q_M\). Its support is compact and lies strictly inside an outer spectral slice with gap \(r/2\), larger radius, and larger Gram caps. Internal collisions do not enter any denominator in (17).

A concrete partial-flag chart is obtained by block QR decomposition of a lower unit block-triangular complex matrix. Requiring each diagonal block of the upper factor to be positive Hermitian fixes the frame modulo \(H\). Its unitary has determinant one, since the lower unit matrix has determinant one and the upper factor has positive determinant. The strictly lower blocks provide a Euclidean chart on the open partial-flag cell. Choose a nonzero smooth \(h\) supported compactly in this chart, for example \(\vartheta(1-|z|^2)\), and let \(c_h=\int h^2d\nu_{G/H}>0\).

On the associated bundle set

\[
\eta_M(\operatorname{Ad}_gX(p))=h(gH)^2\chi_M(p)^2.
\tag{18}
\]

The definition is independent of the representative because \(\chi_M\) is \(H\)-invariant. Extend by zero outside the corresponding outer ambient chart. This gives a compact smooth admissible localizer. Full Haar averaging and the actual finite-angle numerator satisfy

\[
\bar\eta_M(X(p))=c_h\chi_M(p)^2,\qquad
J_{\eta_M}(p)
=C_{N,\boldsymbol n}P_{\rm cross}(B_1)^2c_h\chi_M(p)^2.
\]
\[
\boxed{W(p)=\frac{J_{\eta_M}(p)}{\bar\eta_M(X(p))}
=C_{N,\boldsymbol n}P_{\rm cross}(B_1)^2.}
\tag{19}
\]

Every cutoff factor cancels before differentiation. No derivative bound on \(\chi_M\), no angular localization cost, and no lower estimate of \(c_h\) is needed. This uses full \(SU(N)\) Haar averaging and the proved \(H\)-bundle; it is not a formal substitution of a smaller gauge group.

## Physical isometry and Dirichlet domain

Let \(\mathcal F\) be the complete original fermion module. Full singlets correspond exactly to slice functions with

\[
f(h\cdot p)=R_{\mathcal F}(h)f(p)\quad(h\in H),\qquad
u=\sqrt{C_{N,\boldsymbol n}}\,P_{\rm cross}(B_1)f.
\tag{20}
\]

All residual stabilizer conditions are included. Reconstruction is
\(\Psi(\operatorname{Ad}_gX(p))=R_{\mathcal F}(g)f(p)\).
Equation (11) proves that (20) is an exact isometry onto the \(H\)-equivariant subspace of \(L^2(\mathcal Q_M,dp;\mathcal F)\). The constant in (11) creates no trace multiplicity.

For arbitrary \(L^2\) singlets, restriction is defined by associated-bundle disintegration, rather than by evaluating an unrestricted ambient \(L^2\) function on a lower-dimensional slice. The physical space is nonzero: a nonzero \(H\)-invariant compact scalar bump times the \(G\)-invariant vacuum in the realization with eight complex adjoint fermion species reconstructs a nonzero smooth compact singlet.

Orthogonal projection of the ambient gradient onto the fixed linear slice gives coefficient one in every retained direction. Equation (14), applied by compact-core integration by parts, removes the entire half-density potential:

\[
\int P_{\rm cross}^2
\left|\nabla(P_{\rm cross}^{-1}u)\right|^2dp
=\int\left(|\nabla u|^2+
\frac{\Delta_{\mathfrak s}P_{\rm cross}}{P_{\rm cross}}|u|^2\right)dp
=\int|\nabla u|^2dp.
\]
\[
\boxed{
q_T[\Psi]\ge
\frac1{2N}\int_{\mathcal Q_M}
\left(|\nabla_Bu|^2+|\nabla_Yu|^2\right)dp.
}
\tag{21}
\]

The exact inverse metric (9) describes the discarded nonnegative complement. No fermion is removed, and no scalar full-Fock estimate is used to justify (21). The density allowance is exactly zero.

A smooth compact physical core state on \(\mathcal O_M\) restricts to a smooth compact slice state. Compactness follows from the global associated bundle and compactness of \(G/H\); a slice sequence approaching the boundary of (4) cannot remain in a compact subset of \(\mathcal O_M\), because the spectral, radius, and Gram conditions are invariant under \(H\). The polynomial multiplier in (20) remains smooth at internal collisions. Hence

\[
U\,C_c^\infty(\mathcal O_M;\mathcal F)^G
\subset C_c^\infty(\mathcal Q_M;\mathcal F)^H
\subset H_0^1(\mathcal Q_M;\mathcal F)^H.
\tag{22}
\]

This is the actual zero-extension inclusion for the fixed fast Gram cap. It is not a boundary condition imposed on a maximal weighted comparison domain.

At finite \(M,N\), the complete multiplication potential is bounded on (5), so (21) gives coercivity for passage to the physical Dirichlet form closure. There is also a bound uniform in the radius cutoff at fixed \(N,m>0\). The complete Yukawa satisfies
\(\|F(X)\|\le24(N^2-1)|X|_{\rm HS}\), by the nine-gamma row norm and the commutator column estimate. With \(K_N=24(N^2-1)\),

\[
q_{H_{N,m}}[\Psi]
+\frac{K_N^2}{Nm^2}\|\Psi\|^2
\ge q_T[\Psi]
+\frac{Nm^2}{4}\int |X|_{\rm HS}^2|\Psi(X)|^2\,dX.
\tag{23}
\]

This finite-rank estimate is used only to prove closure. Its constant is not inserted into the prospective heat error. The actual multiplication potential transports unchanged under the scalar isometry (20).

As \(M\to\infty\), the domains increase. Every compact physical core support in their union belongs to some finite \(\mathcal O_M\). Dirichlet form convergence, together with (22)–(23), supplies the corresponding image inclusion and exhaustion on the unbounded axial base with the same fixed Gram caps. Any heat estimate uniform in \(M\) can therefore pass by lower semicontinuity of the positive trace. The interaction comparison and that heat estimate are separate inputs.

## Fixed block number and radius

This extension avoids the \(N^4\) mass cost forced by separating every eigenvalue on a line. Let \(p_a=n_a/N\), let \(\bar a=\sum_ap_aa\), and take

\[
q=\operatorname{diag}(c_aI_{n_a}),\qquad
c_a=2r(a-\bar a).
\tag{24}
\]

The center is traceless, adjacent block centers differ by \(2r\), and

\[
\operatorname{Tr}q^2
=4Nr^2\operatorname{Var}_{p}(a)
\le N r^2(k-1)^2.
\tag{25}
\]

Allow every block-diagonal matrix \(B_1\) with
\(\|B_1-q\|_{\rm op}<r/4\), subject only to total tracelessness. Weyl's bound gives all adjacent block gaps \(>3r/2\). This open neighborhood includes the maximally degenerate internal block point \(B_1=q\). Moreover

\[
|B_1|_{\rm HS}^2
\le N r^2\left(k-1+\frac14\right)^2,\qquad
|X|_{\rm HS}^2
\le N\left[
r^2\left(k-1+\frac14\right)^2+L^2+\tau^2
\right].
\tag{26}
\]

Choosing \(M>\sqrt N\,r(k-1+1/4)\) makes this a nonempty subfamily of (4). All eight transverse block matrices and every cross coordinate remain dynamical inside the caps. For fixed \(k\), its radius square is \(O(Nr^2)\), uniformly in the positive block ranks, and the positive regulator is only \(O(m^2N^2r^2)\).

Conversely the spectral gap itself implies the compatible lower bound

\[
\operatorname{Tr}B_1^2
\ge\frac{r^2}{N}\sum_{a<b}n_an_b(b-a)^2
=Nr^2\operatorname{Var}_{p}(a).
\tag{27}
\]

To see this, use the traceless identity \(N^{-1}\sum_{i<j}(\lambda_j-\lambda_i)^2=\sum_i\lambda_i^2\), discard the nonnegative within-block terms, and use the ordered consecutive cluster gaps. For fixed macroscopic fractions this remains an extensive radius, rather than the \(N^3r^2\) singleton radius. Neither (26) nor (27) proves that these domains cover the thermal measure.

## Prior result and check

The principal geometry is a reuse: [dilute-block geometry](../work/dilute-geometry-review.md), equations (1)–(7) and (12)–(14), already gives the metric, measure, internal-collision-safe projectors, and harmonicity with relative centers. [Physical multiblock dressing](../work/physical-multiblock-dressing.md), equations (5)–(7), and its [review](../work/physical-multiblock-dressing-review.md#coordinate-and-domain) use the associated bundle for a specified Gaussian family. [Two-block Gauss heat](../work/two-block-gauss-heat.md) is an actual heat theorem on a selected moving-normal tube, with canonical charged internal traces; it is not this fixed axial all-block product domain.

There is also an earlier actual multiblock axial heat theorem: [local cluster trace](../work/cluster-local-trace.md), equations (1)–(8). It caps all nine internal traceless matrices while leaving relative centers and fast coordinates unrestricted. Its equations (14)–(16) additionally recover the full internal quartic and the accompanying prose retains the complete internal Hamiltonian coefficients. The present domain (4) instead permits unbounded axial internal spread and caps the total transverse block tuple and the fast tuple. Neither domain contains the other in general. The new assembly must therefore not be described as the first multiblock heat theorem or the first recovery of all slow coefficients.

The present verified interface consists of the exact normalization (11), the explicit compact matrix-cone localizer and complete Haar cancellation (17)–(19), the full physical Dirichlet image inclusion (22)–(23), and the finite-\(k\) radius bookkeeping. The [prior-source audit](live-block-axial-prior18.md) records the comparison with earlier geometry, Gaussian compression, and actual heat results. The harmonicity and measure are independently checked in [the harmonic calculation](live-block-axial-harmonic18.md), and all twenty-seven numbered displays pass the complete [geometry audit](live-block-axial-geometry-check18.md). The full interacting block heat comparison remains the parent task. No source has been promoted, and no frozen source, status, journal, or commit has been modified.
