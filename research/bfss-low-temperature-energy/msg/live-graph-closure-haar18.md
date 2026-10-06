# Empty graph Haar closure

## Result and scope

For a collinear diagonal reference with adjacent gaps at least \(r\), a sufficiently small Hilbert–Schmidt ball in the original moving normal slice has no orbit returns except the actual diagonal torus. Its full \(SU(N)\) saturation is consequently an associated bundle. This gives a concrete admissible localizer for which the complete Haar restriction weight is exactly a constant times the already controlled ordinary zero-angle Jacobian. The constant depends only on the normalization of flag volume; it has no derivatives.

The result applies to the empty slow graph, retaining all off-diagonal roots as fast and all Clifford generators. It uses the original condition \(d_{ij}\cdot Y_{ij}=0\), not a replacement slice that diagonalizes one matrix. It supplies the Haar-density step and a Dirichlet image inclusion, with an actual density-kinetic allowance at most \(20N^2/R^2\). It does not by itself prove the remaining coherent-potential comparison or a global graph cover.

The [physical closure task](live-graph-physical-closure-task18.md), [entry](../ENTRY.md), and [problem](../input/problem.md) govern this new message. The [frozen slice theorem](../work/sparse-root-graph-slice.md) is used as a proved dependency and is not modified. The orbit-return argument was proposed in the parallel Clifford closure calculation; the geodesic minimizer, weighted logarithm, inverse projection, bundle measure, and density conversion are independently checked here.

## Domain

Let \(N\ge2\), \(G=SU(N)\), and let \(T\subset G\) be its diagonal maximal torus. Fix
\[
D^0_1=\operatorname{diag}(\lambda^0_1,\ldots,\lambda^0_N),\qquad
D^0_I=0\quad(I>1),\qquad
\lambda^0_{i+1}-\lambda^0_i\ge r>0.
\tag{1}
\]
The diagonal matrices are traceless. Set \(0<\kappa\le1/40\), and choose \(s,\tau>0\) satisfying
\[
s+\tau\le\frac{\kappa r}{16}.
\tag{2}
\]
For \(b\in\{1,2\}\), define the moving-normal domain
\[
\mathcal Q_b=\left\{p=(D,Y):
D=D^0+H,\ H\text{ diagonal},\ \|H\|_{\rm HS}<bs,
\ Y_{ii}=0,\ d_{ij}\cdot Y_{ij}=0,\ \|Y\|_{\rm HS}<b\tau
\right\}.
\tag{3}
\]
All norms and fiber measures are physical real Hilbert–Schmidt norms. The torus acts on \(Y\) by conjugation and fixes \(D\). Both domains are \(T\)-invariant. Their actual gaps are positive. On \(\mathcal Q_1\), write
\[
R=r-\sqrt2s>0,\qquad
d_F=N(N-1),\qquad
c_*:=\frac{2\tau}{R},\qquad
a_*=(1+c_*^2)^{-1}.
\tag{4}
\]
In particular, (2) implies \(c_*<1/4\). Using the larger domain \(\mathcal Q_2\) provides a collar around \(\overline{\mathcal Q_1}\); that collar is used for the smooth localizer and the Dirichlet argument.

## Orbit return

More generally, put \(\varepsilon=s_1+\tau_1\le\kappa r/8\), and suppose
\(X=D+Y\), \(X'=D'+Y'\) belong to the corresponding domain with radii \(s_1,\tau_1\). If \(X'=\operatorname{Ad}_gX\), then
\[
\|\operatorname{Ad}_gD^0-D^0\|_{\rm HS}\le2\varepsilon,
\qquad
\|\operatorname{offdiag}g\|_{\rm HS}\le\frac{2\varepsilon}{r}.
\tag{5}
\]
The second estimate follows entrywise from
\([D^0_1,g]_{ij}=(\lambda^0_i-\lambda^0_j)g_{ij}\). No largest gap appears.

For completeness, minimize the Hilbert–Schmidt Riemannian distance from \(g\) to the full diagonal torus \(T_U\subset U(N)\). If \(t_0\) is obtained by replacing each nonzero \(g_{ii}\) by its phase, unitarity gives
\[
\|g-t_0\|_{\rm HS}^2\le2\|\operatorname{offdiag}g\|_{\rm HS}^2,
\qquad
\operatorname{dist}(g,T_U)\le\frac\pi2\|g-t_0\|_{\rm HS}
\le\frac{\sqrt2\pi\varepsilon}{r}.
\tag{6}
\]
Here \(|\theta|\le(\pi/2)|e^{i\theta}-1|\) bounds the principal eigenangles. The right side is less than \(\pi\), so at a distance minimizer the short logarithm is unambiguous. Write \(g=e^{iK}t\). The first variation in every diagonal Hermitian direction gives \(\operatorname{diag}K=0\). Hence \(\operatorname{Tr}K=0\), and \(\det g=1\) implies \(t\in T\). Also
\[
\|K\|_{\rm HS}\le\frac{\sqrt2\pi\varepsilon}{r}.
\tag{7}
\]
This use of the full \(U(N)\) torus is only a device to prove the factorization; its minimizing element is in the physical \(SU(N)\) torus.

Let \(q=\Omega_0K\), where \(\Omega_0\) is the root-frequency operator of \(D^0\). With \(C=i[K,D^0]\), Duhamel's identity gives
\[
\operatorname{Ad}_{e^{iK}}D^0-D^0=\int_0^1\operatorname{Ad}_{e^{iuK}}C\,du,
\qquad
\left\|\int_0^1\operatorname{Ad}_{e^{iuK}}C\,du-C\right\|_{
\rm HS}\le\|K\|_{\rm op}\|C\|_{\rm HS}.
\]
Consequently,
\[
\|q\|=\|C\|_{\rm HS}
\le\frac{2\varepsilon}{1-\|K\|_{\rm op}}
<3\varepsilon<\kappa r.
\tag{8}
\]
This is the weighted angle estimate required by the frozen injective chart; it remains independent of the largest reference gap.

For every root, \(|d_{ij}-d^0_{ij}|\le\sqrt2s_1\). The inverse of \(P_d:d_0^\perp\to d^\perp\) therefore has norm at most \((1-2s_1^2/r^2)^{-1/2}<2\). Thus the reference-normal preimage \(Z\) of \(Y\) satisfies \(\rho(Z)\le\|Z\|_{\rm HS}<2\tau_1\). The points
\[
(q,H,Z(tY))\quad\hbox{and}\quad(0,H',Z(Y'))
\]
belong to the same frozen chart with normal parameter cap \(2\tau_1\), since \(2\tau_1\le\kappa r/4\). Their images agree. Its injectivity forces \(K=0\), \(D'=D\), and \(Y'=\operatorname{Ad}_tY\). We have proved
\[
\boxed{\quad
X,X'\in X(\mathcal Q_2),\quad X'=\operatorname{Ad}_gX
\quad\Longrightarrow\quad g\in T.
\quad}
\tag{9}
\]
Stabilizers contained in \(T\) are allowed; no freeness of the physical orbit is asserted.

## Associated bundle and volume

The map
\[
\mathcal F:G\times_T\mathcal Q_2\longrightarrow\mathcal O_2:=G\cdot X(\mathcal Q_2),
\qquad [g,p]\longmapsto\operatorname{Ad}_gX(p)
\tag{10}
\]
is a diffeomorphism. Equation (9) proves injectivity. The frozen chart proves that its derivative is invertible near \([1,p]\); conjugation proves the same at every point. A bijective local diffeomorphism is a global diffeomorphism. The quotient defining the associated bundle is smooth even at slice points with a torus stabilizer, because the torus action on its group factor is free. In particular, \(\mathcal O_2\) is a bounded invariant open set.

Give \(G/T\) the invariant Riemannian density whose value at the identity flag is ordinary Lebesgue density on off-diagonal Hermitian matrices. Denote its total volume by \(C_N>0\). In the local section \(g(K)=e^{iK}\), let that flag density be \(\theta(K)\,dK\), so \(\theta(0)=1\). Haar probability pushes forward to \(C_N^{-1}\theta(K)\,dK\).

Write \(j_*(p)=j_{\rm prod}(0,p)\), relative to diagonal Lebesgue measure followed by Euclidean moving-fiber measure. Then the exact finite-angle Jacobian is
\[
\boxed{\quad j_{\rm prod}(K,p)=\theta(K)j_*(p).\quad}
\tag{11}
\]
Indeed, write the Maurer–Cartan differential \(-ig^{-1}dg=a_F+a_T\). The term \(i[a_T,X]\) is a tangent vector to the slice torus action. Subtracting its slice-coordinate columns from the angular columns leaves the off-diagonal orbit map composed with \(a_F\). The latter map has determinant \(\theta(K)\). The remaining zero-angle determinant is exactly \(j_*\). Conjugation is an ambient orthogonal map. These operations prove (11) relative to product fiber measure, without introducing induced surface measure or an extra normal-bundle volume factor.

By the frozen Schur formula,
\[
j_*(D,Y)=P(D)^2e^{\ell(D,Y)},\qquad
P(D)=\prod_{i<j}\omega_{ij},\qquad
\ell=\log\det_{\mathbb R}V,
\quad
V=I+R_D^*O_Y\Omega^{-1}-C_Y^*C_Y.
\tag{12}
\]
Here \(R_D=O_D\Omega^{-1}\), \(C_Y=P_{\rm diag}O_Y\Omega^{-1}\), and \(V\) is positive in determinant with invertible real matrix throughout the chosen chart; symmetry of \(V\) is not required. The notation \(R_D\) in (12) is an orbit isometry, distinct from the scalar lower gap \(R\) in (4).

## Concrete localizer

Set \(b(u)=\exp[-1/(1-u)]\) for \(u<1\), and \(b(u)=0\) for \(u\ge1\). On \(\mathcal Q_2\), take
\[
\chi(D,Y)=b(\|H\|_{\rm HS}^2/s^2)b(\|Y\|_{\rm HS}^2/\tau^2).
\tag{13}
\]
This is smooth, torus invariant, positive precisely on \(\mathcal Q_1\), and has support compactly contained in \(\mathcal Q_2\). Choose a nonzero smooth \(h\) on \(G/T\) with support compactly inside an exponential flag patch satisfying \(\|\Omega_0K\|<\kappa r/2\). Define, using (10),
\[
\eta(\mathcal F([g,p]))=h(gT)^2\chi(p)^2
\tag{14}
\]
and extend by zero outside \(\mathcal O_2\). Torus invariance of \(\chi\) makes this well-defined. Its support lies strictly inside the frozen ambient chart: on this support \(\|H\|\le s\), the reference-normal norm is less than \(2\tau\), and one may use the larger frozen parameter cap \(4\tau\). Thus \(\eta\in C_c^\infty(U)\) is an admissible actual-chart localizer.

Let \(d\mu\) be normalized invariant flag measure. Full-group Haar averaging and (11) give, for \(p\in\mathcal Q_1\),
\[
\begin{aligned}
\bar\eta(X(p))
&=\chi(p)^2\int_{G/T}h^2\,d\mu,\\
\int\eta(\Phi(K,p))j_{\rm prod}(K,p)\,dK
&=C_N\chi(p)^2j_*(p)\int_{G/T}h^2\,d\mu.
\end{aligned}
\tag{15}
\]
The positivity domain of the Haar average is exactly \(\mathcal O_1=G\cdot X(\mathcal Q_1)\), and the numerator's positive slice domain is exactly \(\mathcal Q_1\). Therefore the true restriction weight is
\[
\boxed{\quad W(p)=C_Nj_*(p)=C_NP(D)^2e^{\ell(D,Y)}.\quad}
\tag{16}
\]
Both the finite-angle numerator and the full Haar denominator have been evaluated. All derivatives of the selectable cutoffs cancel exactly. This construction uses an isometric disintegration of a physical invariant integral and carries no IMS localization cost. The constant \(C_N\) can be removed by a constant unitary rescaling; its rank dependence has no effect on the heat trace.

## Dirichlet image

Let \(\Psi\) belong to the smooth compactly supported singlet core of the physical invariant Dirichlet realization on \(\mathcal O_1\), and let \(f(p)=\Psi(X(p))\) in the original color frame. The map
\[
\Psi\longmapsto u=\sqrt W\,f
\tag{17}
\]
is an exact norm isometry onto a constrained subspace of flat \(L^2(\mathcal Q_1,dp;\mathcal F)\). The full Clifford module and the torus equivariance \(f(tp)=R_{\mathcal F}(t)f(p)\) are retained. The earlier full Gauss constraints remain the origin of this relation.

Moreover, \(u\in C_c^\infty(\mathcal Q_1;\mathcal F)\). To verify compact support, use the diffeomorphism on the larger \(\mathcal O_2\). The preimage of a compact physical support is compact in \(G\times_T\mathcal Q_2\), and its slice intersection is compact because \(G/T\) is compact and the canonical slice over the identity flag is closed. Positivity of \(\bar\eta\) keeps this compact set inside \(\mathcal Q_1\). The larger collar excludes spurious boundary sequences. Both \(P\) and \(e^{\ell/2}\) are smooth and strictly positive on \(\overline{\mathcal Q_1}\).

The image therefore has zero extension in the Dirichlet form domain of the original moving normal cap; the Hilbert–Schmidt ball may also be zero-extended into a containing Gram cap, since \(\rho(Y)\le\|Y\|_{\rm HS}\). This is an actual Dirichlet statement, stronger here than the previously available inclusion only in a maximal weighted domain.

For passage to closure, use the frozen physical kinetic comparison and
\[
\begin{aligned}
\int\bigl(|\nabla_Yu|^2+a_*|\nabla_D^{\rm nor}u|^2\bigr)\,dp
&\le2\int W\bigl(|\nabla_Yf|^2+a_*|\nabla_D^{\rm nor}f|^2\bigr)\,dp\\
&\quad+\frac12\sup_{\mathcal Q_1}
\bigl(|\nabla_Y\log W|^2+a_*|\nabla_D^{\rm nor}\log W|^2\bigr)\|u\|^2.
\end{aligned}
\tag{18}
\]
The supremum is finite at fixed \(N,D^0,r\). In fact the existing contracted Schur estimates and the edge-incidence estimate
\( |\nabla_D\log(P^2)|^2\le2Nd_F/R^2\)
bound it by an absolute constant times \(Nd_F/R^2\). The integral \(\int W(|\nabla_Yf|^2+a_*|\nabla_D^{\rm nor}f|^2)\,dp\) is at most \(2Nq_T[\Psi]\), so its doubled contribution in (18) is at most \(4Nq_T[\Psi]\). Thus the transported Dirichlet form norm is controlled by the physical form norm. The full multiplication potential is bounded on the bounded local domain at fixed parameters; that fact justifies this closure passage and is not charged as a physical scalar allowance. Applying (18) to differences of physical core approximants proves the claimed image inclusion for the complete physical Dirichlet form domain.

## Quantitative density conversion

The density conversion can preserve the fast kinetic coefficient exactly. Since
\(\|V-I\|\le c_*+c_*^2<1/2\), put \(C=\sup\|V^{-1}\|\le2\). The frozen fast Hessian bound gives
\[
\sum_a|\partial_{Y_a}^2\ell|
\le\frac{d_F}{R^2}\left[36C+C^2\bigl(\sqrt{2N}+2c_*\sqrt{18}\bigr)^2\right]
\le\frac{70Nd_F}{R^2}.
\tag{19}
\]
The corresponding fast half-density potential is bounded below by \(-18N^2/R^2\). The horizontal bound gives
\[
|\nabla_D^{\rm nor}\ell|^2
\le\frac{2Nd_FC^2}{R^2}
\left\{1+\left[c_*\sqrt{1+4c_*^2}+2(c_*+c_*^2)\right]^2\right\}
\le\frac{16Nd_F}{R^2}.
\tag{20}
\]
For (19), \((\sqrt{2N}+2c_*\sqrt{18})^2\le4N+9\) and \(16N+108\le70N\) for \(N\ge2\). For (20), the expression inside the squared bracket is at most \(0.90451<1\).

First put \(v=\sqrt{C_N}e^{\ell/2}f\), retaining the measure \(P^2dp\). Vertical integration by parts yields the fast scalar
\( |\nabla_Y\ell|^2/(8N)+\Delta_Y\ell/(4N)\), with its nonnegative gradient square retained. Horizontally, the sharp elementary estimate
\[
|\nabla_D^{\rm nor}v-\tfrac12(\nabla_D^{\rm nor}\ell)v|^2
\ge\tfrac12|\nabla_D^{\rm nor}v|^2
-\tfrac14|\nabla_D^{\rm nor}\ell|^2|v|^2
\tag{21}
\]
costs at most \(2N^2/R^2\) after multiplication by \(a_*/(2N)\).

Next put \(u=Pv\). The normal connection is metric compatible; in an orthonormal fiber frame its linear vertical vector field has zero divergence. It annihilates \(P\) through its vertical part, so the exact horizontal identity is
\[
\int P^2|\nabla_D^{\rm nor}v|^2\,dp
=\int\left[|\nabla_D^{\rm nor}u|^2
+\left(|\nabla_D\log P|^2+\Delta_D\log P\right)|u|^2\right]dp,
\qquad
\Delta_D\log P=14\sum_{i<j}\omega_{ij}^{-2}\ge0.
\tag{22}
\]
The factor \(14\) is \(2(9-2)\): each root difference has nine spatial components, and its diagonal incidence vector has squared norm two. Passing to the traceless diagonal subspace changes no term because \(P\) is independent of the center. There is no additional normal-connection or Clifford-connection scalar in (22); a unitary Clifford connection likewise commutes with the scalar multiplier and satisfies the same integration by parts identity.

Combining (19)–(22) with the physical kinetic projection proves on the full physical Dirichlet form domain
\[
\boxed{
q_T[\Psi]\ge
\frac1{2N}\int_{\mathcal Q_1}
\left(|\nabla_Yu|^2+\frac{a_*}{2}|\nabla_D^{\rm nor}u|^2\right)dp
-\frac{20N^2}{R^2}\|u\|^2.
}
\tag{23}
\]
Here \(u=Pv=\sqrt Wf\) has exactly the physical norm. All multiplication potentials transport exactly under this isometry, so the same inequality holds after adding the complete BFSS potential on each side. Equation (23) has fast coefficient one and a uniform normalized density allowance tending to zero as \(R\to\infty\), with no upper fast-gap hypothesis. Its base coefficient is deliberately reduced to \(a_*/2\); no fractional fast loss has been introduced.

The remaining interface is the complete coherent-potential comparison in these coordinates and its use in the physical heat estimate. The result above supplies the actual Haar weight, the zero-extension inclusion, and the density conversion required for that interface. It does not replace the full Gauss action by a smaller graph group.

## Optional normalized Haar localization identity

An independent general identity remains useful when the associated-bundle construction is unavailable. For a real \(\xi\in C_c^\infty(U)\), put \(h_\xi(X)=\int_G\xi(gX)^2\,dg\), \(w=\xi/\sqrt{h_\xi}\), and \(\mathcal O_\xi=\{h_\xi>0\}\). On its compact physical core,
\[
q_H[w\Psi]=q_H[\Psi]+\frac1{2N}\int I_\xi(X)\|\Psi(X)\|^2\,dX,
\qquad
I_\xi=\frac{\int_G|\nabla\xi(gX)|^2\,dg}{h_\xi}
-\frac{|\nabla h_\xi|^2}{4h_\xi^2}\ge0.
\tag{24}
\]
This follows from \(\int_Gw(gX)^2dg=1\), full fermionic equivariance, and the vector-valued IMS identity. It is an isometry into the ambient chart Dirichlet core, whose image need not be singlet. Multiplication by a nonnegative invariant cutoff does not alter the normalized multiplier or \(I_\xi\) wherever that cutoff is positive, although it changes the support domain. A bounded \(I_\xi\) supplies the corresponding closure estimate. No needed rank-uniform bound for a general chart cutoff is asserted; the exact associated-bundle cancellation (16) avoids this optional localization cost altogether.

## Consolidation check

**PASS.** An independent complete readback of all 21 numbered displays in the [density consolidation](live-graph-closure-density18.md) finds no mathematical correction needed. The larger tube and smaller positive cutoff domain provide the required support collar, and the full bundle proof evaluates both parts of the genuine Haar ratio. Neither the orbital Clifford action nor torus stabilizer conditions are discarded in the isometry.

The explicit constants in its (13) are valid. For its general Young parameter, the combined scalar coefficient is exactly bounded by \(18+2(\delta^{-1}-1)=16+2/\delta\), in units of \(N^2/R^2\). Its (14) has the correct factor \(14\), and metric compatibility removes any additional fiber-divergence term when the leading density is flattened. Its (16) is coercive enough to pass the actual compact-core zero extension to the complete physical Dirichlet form domain. The asymptotic choice \(\delta=r^{-1}\) requires \(r>1\); the total base coefficient tends to one when also \(\tau/R\to0\), for example for bounded \(\tau\) or \(\tau=L/\sqrt r\). Without that additional scaling, only the Young part of the base loss vanishes. This prose qualification is now incorporated in the consolidation and has been read back; the associated inline mathematical delimiter corrections are also complete.

The axial statement is correctly separate. The scalar Vandermonde is harmonic, since its Laplacian is an alternating polynomial of degree below that of every nonzero alternating polynomial. Translation invariance makes this the physical traceless-Cartan Laplacian as well. Its vanishing half-density potential does not claim the same identity for the moving normal fiber.

The rank boundary in its (20)–(21) is necessary and has the correct coefficient. Adjacent gaps imply \(\sum_i\lambda_i^2\ge r^2N(N^2-1)/12\), and multiplication by the original regulator coefficient \(Nm^2/2\) gives \(m^2r^2N^2(N^2-1)/24\). Weyl's bound replaces \(r\) by \(r-2(s+\tau)\) on the dynamic tube. Hence this separated family has regulator energy of order \(N^4\) at fixed positive \(m,r\); its successful local density closure supplies no thermally relevant planar cover or conclusion about the full low-temperature limit.

A further independent targeted check confirms the constants, general Young coefficient, exact axial harmonicity, traceless restriction, gap variance identity, and both regulator bounds. The only requested asymptotic prose qualification is closed. Final mathematical verdict: **PASS**.

Source hygiene for this Haar calculation verifies 24 sequential numbered displays, balanced mathematical delimiters, resolving local links, and absence of carriage-return bytes. Frozen source, status, journal, and commit remain unchanged.
