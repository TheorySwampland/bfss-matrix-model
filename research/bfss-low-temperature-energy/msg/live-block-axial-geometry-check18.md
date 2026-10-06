# Complete block axial geometry check

## Result and scope

The complete-block axial slice has an exact global associated-bundle parametrization, including every internal eigenvalue collision. Its residual group is the genuine subgroup \(H=S\prod_aU(n_a)\). On one explicit bounded domain, a compact smooth localizer is positive on the entire prescribed spectral-gap and Gram-cap domain. The full Haar denominator cancels the finite-angle numerator, leaving the density \(C_{N,\mathbf n}P_\times^2\). Its square root is harmonic in the physical block-Hermitian metric, so its half-density kinetic potential is exactly zero. The physical Dirichlet image belongs to the flat product-cap Dirichlet domain, and the construction has an increasing axial exhaustion.

This is a geometry, density, and domain result. The complete-block interaction comparison and uniform heat composition remain separate steps. The [entry](../ENTRY.md), [problem](../input/problem.md), and complete [root block-extension proposal](live-axial-subfamily-root18.md) were read. Previously completed messages and frozen sources are unchanged.

The associated bundle, partial Vandermonde, and harmonicity are reused geometric ingredients, already present in the multiple-block extension of the [dilute geometry review](../work/dilute-geometry-review.md), equations (12)–(14), and in [physical multiblock dressing](../work/physical-multiblock-dressing.md). This independent proof checks their use in the present whole-cap physical domain; it does not claim them as new.

## Block space and domain

Fix an ordered partition \(\mathbf n=(n_1,\ldots,n_k)\) of \(N\), with \(n_a\ge1\), and fixed mutually orthogonal coordinate subspaces \(E_a\) of these dimensions. Let
\[
G=SU(N),\qquad H=S\bigl(U(n_1)\times\cdots\times U(n_k)\bigr),
\qquad
\mathfrak s=\{B=B^*:B\text{ block diagonal},\ \operatorname{Tr}B=0\},
\quad \mathfrak f=\mathfrak s^\perp\subset\operatorname{Herm}_0(N).
\tag{1}
\]
The physical real Hilbert–Schmidt dimensions are
\[
d_S=\sum_an_a^2-1,\qquad d_F=N^2-\sum_an_a^2,
\qquad d_S+d_F=N^2-1.
\tag{2}
\]
Only the single global trace is removed in (1). All relative block-center coordinates remain. Removing each block trace separately would change the kinetic problem and can destroy the harmonic identity below.

Write the fixed linear axial slice as
\[
X_1=B_1\in\mathfrak s,\qquad
X_\mu=B_\mu+Y_\mu,\quad B_\mu\in\mathfrak s,\quad Y_\mu\in\mathfrak f,
\quad 2\le\mu\le9,
\qquad Y_1=0.
\tag{3}
\]
For \(a<b\), let \(B_{1,a}\) be the restriction of \(B_1\) to \(E_a\), and define the Hermitian Sylvester matrix on \(\operatorname{Hom}(E_b,E_a)\), in column-vectorization coordinates, by
\[
L_{ab}(B_1)=B_{1,b}^{\mathsf T}\otimes I_{n_a}-I_{n_b}\otimes B_{1,a}.
\tag{4}
\]
Its eigenvalues are all differences \(\lambda_{b,j}-\lambda_{a,i}\), including multiplicity. It is conjugated unitarily by \(\overline h_b\otimes h_a\) under the block group. Consequently
\[
L_{ab}>rI\quad\Longleftrightarrow\quad
\min\operatorname{spec}B_{1,b}-\max\operatorname{spec}B_{1,a}>r.
\tag{5}
\]
This condition allows arbitrary collisions within each block. No internal eigenvalue label or diagonalizer is used.

For \(r,L,\tau,M>0\), set
\[
\begin{aligned}
\mathcal B_M={}&\left\{B\in\mathfrak s^9:
\|B_1\|_{\rm HS}<M,\quad L_{ab}(B_1)>rI\ (a<b),\quad
\sum_{\mu=2}^9B_\mu^2<L^2I_N\right\},\\
\mathcal C_\tau={}&\left\{Y\in\mathfrak f^8:
\sum_{\mu=2}^9Y_\mu^2<\tau^2I_N\right\},\qquad
\mathcal Q_M=\mathcal B_M\times\mathcal C_\tau.
\end{aligned}
\tag{6}
\]
The Gram caps in (6) are the complete tuple caps. They imply only the rank-dependent bounds \(\sum_{\mu\ge2}\|B_\mu\|_{\rm HS}^2<NL^2\) and \(\sum_{\mu\ge2}\|Y_\mu\|_{\rm HS}^2<N\tau^2\); no extra Hilbert–Schmidt restriction independent of rank is imposed. The domains are bounded, open, convex, and \(H\)-invariant. Convexity follows from the linear Sylvester inequalities and the row-operator norm descriptions of the Gram caps.

They are nonempty for sufficiently large finite \(M\): choose \(B_{1,a}=c_aI_{n_a}\), where \(c_a=2r(a-\bar a)\) and \(\bar a=N^{-1}\sum_an_aa\), and take all other variables zero. Then \(\sum_an_ac_a=0\), all cross-block gaps exceed \(r\), and one only needs \(M^2>\sum_an_ac_a^2\). This example has maximal internal collisions. For \(k=1\), omit the empty spectral-gap and fast-coordinate conditions; the conclusions reduce to the identity parametrization.

## Global orbit map

Let \(X(p)\) denote (3), and put \(\mathcal O_M=G\cdot X(\mathcal Q_M)\). Then
\[
\boxed{
\mathcal F:G\times_H\mathcal Q_M\longrightarrow\mathcal O_M,
\qquad [g,p]\longmapsto\operatorname{Ad}_gX(p)
\quad\text{is a diffeomorphism}.
}
\tag{7}
\]
To prove the orbit-return statement, suppose \(X(p')=\operatorname{Ad}_gX(p)\). For each block, its ordered position in the spectrum of \(X_1\) selects a unique spectral cluster of rank \(n_a\). The gap in (5) makes the corresponding spectral projector well-defined even if eigenvalues inside the cluster coincide. At both axial representatives this projector is the fixed coordinate projector onto \(E_a\). Conjugation carries corresponding ordered cluster projectors to one another, so \(gE_a=E_a\) for every \(a\), hence \(g\in H\). Conversely every \(h\in H\) acts within the slice. Equal block sizes create no extra permutation because the spectral clusters are ordered. Internal permutations and rotations already belong to \(H\).

The differential is invertible. A cross-block angular variation contributes \(i[K,B_1]\) to the cross-block part of \(X_1\); every \(L_{ab}\) is invertible. The slice supplies the entire block-diagonal part of \(X_1\) and every traceless variation of each \(X_\mu\), \(\mu\ge2\). Thus its differential is triangular with invertible diagonal blocks. Conjugation gives the same conclusion at any flag. Together with the orbit-return argument, this proves (7) as a bijective local diffeomorphism. Stabilizers inside \(H\) cause no singularity in the associated bundle, whose quotient action on its group factor is free.

The set \(\mathcal O_M\) is therefore nonempty, bounded, open, and invariant. This conclusion does not require simple individual eigenvalues or a choice of eigenvector within a block.

## Exact volume

Define the positive polynomial
\[
P_\times(B_1)=\prod_{a<b}\det_{\mathbb C}L_{ab}(B_1)
=\prod_{a<b}\prod_{i=1}^{n_a}\prod_{j=1}^{n_b}
(\lambda_{b,j}-\lambda_{a,i})>0.
\tag{8}
\]
The determinant expression defines it in all block-Hermitian entries without selecting eigenvalues; the displayed spectral product only evaluates that polynomial. Its degree is \(d_F/2\).

At zero angle, one complex cross-block orbit variation is mapped by \(iL_{ab}\). Its determinant as a real map between the physical Hermitian root coordinates is \(|\det_{\mathbb C}(iL_{ab})|^2=(\det L_{ab})^2\). Angular contributions in directions \(\mu\ge2\) are eliminated by the full corresponding slice columns. Therefore the ordinary product Jacobian is exactly \(P_\times^2\), independent of \(B_\mu\) and \(Y_\mu\) for \(\mu\ge2\).

Let \(C_{N,\mathbf n}=\operatorname{vol}(G/H)\) in the quotient metric induced by the physical Hilbert–Schmidt metric, and let \(d\nu\) be normalized invariant quotient measure. For any local section \(g(z)\), decompose \(-ig^{-1}dg\) into its \(\mathfrak f\) and \(\mathfrak s\) parts. The latter is tangent to the actual \(H\)-action on the slice, so a determinant-one shear removes it from the angular columns. The remaining flag determinant is precisely the quotient Riemannian density \(J_{G/H}(z)\). Hence
\[
\boxed{
j(z,p)=J_{G/H}(z)P_\times(B_1)^2,
\qquad
dX=C_{N,\mathbf n}P_\times(B_1)^2\,d\nu(gH)\,dp.
}
\tag{9}
\]
Here \(dp\) is ordinary Euclidean measure on the fixed linear slice. Globally the right side is interpreted in local bundle sections; transitions preserve \(dp\) and \(P_\times\). There is no internal Vandermonde factor because the blocks of \(B_1\) remain full Hermitian matrices. There is no additional Weyl multiplicity for the ordered clusters.

The normalization can be made explicit. With \(C_j=(2\pi)^{j(j-1)/2}/\prod_{l=1}^{j-1}l!\), \(C_1=1\), the Riemannian submersion \(G/T\to G/H\) has fiber \(H/T\) isometric to the product of the internal full flags. Its scalar block directions already lie in \(T\). Thus \(C_{N,\mathbf n}=C_N/\prod_aC_{n_a}=(2\pi)^{\sum_{a<b}n_an_b}\prod_a\prod_{j=1}^{n_a-1}j!/\prod_{j=1}^{N-1}j!\). There is no extra center index or relative-center volume factor; for the partition \((2,1)\), the value is \(2\pi^2\).

## Compact localizer on the full domain

For a real number \(t\), put \(\vartheta(t)=e^{-1/t}\) if \(t>0\), and zero otherwise. For a finite-dimensional Hermitian matrix \(A\), put
\[
\Theta(A)=
\begin{cases}
\exp[-\operatorname{Tr}(A^{-1})],&A>0,\\
0,&A\not>0.
\end{cases}
\tag{10}
\]
This is smooth after extension by zero. Near a finite boundary point, every derivative of \(A^{-1}\) grows at most as a finite power of \(\lambda_{\min}(A)^{-1}\), while \(\exp[-\operatorname{Tr}A^{-1}]\le\exp[-1/\lambda_{\min}(A)]\) vanishes faster than every such power. This also proves smoothness at intersections of several spectral boundary faces.

The explicit slice cutoff is
\[
\begin{aligned}
\chi_M(B,Y)={}&\vartheta(M^2-\|B_1\|_{\rm HS}^2)
\prod_{a<b}\Theta(L_{ab}(B_1)-rI)\\
&\times\Theta\!\left(L^2I_N-\sum_{\mu=2}^9B_\mu^2\right)
\Theta\!\left(\tau^2I_N-\sum_{\mu=2}^9Y_\mu^2\right).
\end{aligned}
\tag{11}
\]
It is \(H\)-invariant, compactly supported, smooth in all matrix entries, and positive exactly on \(\mathcal Q_M\). In particular, it remains smooth and positive at every allowed internal eigenvalue collision.

For a concrete flag section, take \(Z\) strictly block lower triangular and perform ordinary complex QR decomposition with positive diagonal on \(I+Z\). The unitary factor has determinant one and gives a smooth section of the open partial-flag cell in \(G/H\). Put \(h(Z)=\vartheta(1-\|Z\|_{\rm HS}^2)\) there, and extend by zero to the rest of \(G/H\). Its support is compactly contained in that cell. For the zero-dimensional flag, take \(h=1\). In all cases \(c_h:=\int_{G/H}h^2d\nu>0\).

Use an outer axial domain with gap \(r/2\) and bounds \(2M,2L,2\tau\), so it contains \(\overline{\mathcal Q_M}\) in its interior. On its associated bundle define
\[
\eta_M(\mathcal F([g,p]))=h(gH)^2\chi_M(p)^2,
\tag{12}
\]
and extend by zero outside. The \(H\)-invariance of \(\chi_M\) makes this well-defined. The support margins in the outer domain and in the flag cell show that \(\eta_M\) is the square of a compact smooth function supported strictly inside one actual ambient axial chart.

The full Haar average and actual finite-angle numerator are, separately,
\[
\bar\eta_M(X(p))=c_h\chi_M(p)^2,
\qquad
J_{\eta_M}(p)=C_{N,\mathbf n}c_h\chi_M(p)^2P_\times(B_1)^2.
\tag{13}
\]
Thus \(\{\bar\eta_M>0\}=\mathcal O_M\), and the genuine physical restriction weight is
\[
\boxed{\quad W(p)=C_{N,\mathbf n}P_\times(B_1)^2,\qquad p\in\mathcal Q_M.\quad}
\tag{14}
\]
The full spectral domain and both whole Gram caps are retained. All cutoff and finite-angle mass factors cancel before taking derivatives. This is Haar disintegration of invariant integrands, not multiplication of a physical state by an angular cutoff, so there is no IMS allowance.

## Harmonic density

The polynomial in (8) obeys
\[
\boxed{\quad \Delta_{\mathfrak s}P_\times=0.\quad}
\tag{15}
\]
Here the Laplacian uses all real block-Hermitian entries with the physical Hilbert–Schmidt metric and only the single global trace removed. To prove the identity, first allow all block traces and work on the dense set where each block has simple internal spectrum. Let
\[
\Delta_{\rm int}(\lambda)=\prod_a\prod_{i<j}(\lambda_{a,j}-\lambda_{a,i}),
\qquad
\Delta_{\rm all}(\lambda)=\Delta_{\rm int}(\lambda)P_\times(\lambda).
\tag{16}
\]
For a block-conjugation-invariant function, the radial block-Hermitian Laplacian is
\[
\Delta_{\rm block}f
=\Delta_\lambda f+
2\sum_a\sum_{i<j}\frac{(\partial_{a,i}-\partial_{a,j})f}{\lambda_{a,i}-\lambda_{a,j}}
=\Delta_{\rm int}^{-1}\Delta_\lambda(\Delta_{\rm int}f).
\tag{17}
\]
The coefficient two comes from the two physical real off-diagonal directions. The last identity uses \(\Delta_\lambda\Delta_{\rm int}=0\); each block Vandermonde is harmonic, and the blocks involve disjoint variables. The full Vandermonde is harmonic for the same alternating-polynomial degree reason. Taking \(f=P_\times\) in (17) proves \(\Delta_{\rm block}P_\times=0\) wherever the internal spectra are simple. Both \(P_\times\) and its block Laplacian are polynomials in all real matrix entries, so the identity extends across every internal collision. Finally \(P_\times(B_1+cI_N)=P_\times(B_1)\); its derivative in the normalized common-center direction vanishes, proving (15) on the globally traceless space.

As a normalization check, for block sizes \((2,1)\), write the first block with diagonal entries \(a_1,a_2\) and off-diagonal entry \((x+iy)/\sqrt2\), and the second block as \(b\). Then \(P_\times=(b-a_1)(b-a_2)-(x^2+y^2)/2\). Its physical Laplacian is \(2-1-1=0\). This also shows why discarding relative block traces would be incorrect.

## Physical isometry and Dirichlet image

A physical singlet restricts to a function \(f(p)=\Psi(X(p))\) obeying the complete residual relation
\[
f(h\cdot p)=R_{\mathcal F}(h)f(p),\qquad h\in H.
\tag{18}
\]
Conversely this relation reconstructs an equivariant wavefunction through (7). It includes stabilizers of individual configurations and retains the full Clifford module. No internal block Gauss generator is removed.

Haar disintegration and (14) show that
\[
u=\sqrt{C_{N,\mathbf n}}\,P_\times f,
\qquad
\|u\|_{L^2(\mathcal Q_M,dp)}=\|\Psi\|_{L^2(\mathcal O_M)}.
\tag{19}
\]
This is a unitary map onto the corresponding \(H\)-equivariant flat slice space. It does not create a trace multiplicity from \(C_{N,\mathbf n}\).

The slice (3) is a fixed linear subspace of the full configuration space. Orthogonal gradient projection keeps coefficient one in every base and fast direction. Full equivariance transports this inequality to each flag, and the invariant Haar identity integrates it. On the compact physical core,
\[
\begin{aligned}
q_T[\Psi]
&\ge\frac1{2N}\int_{\mathcal Q_M}W
\bigl(|\nabla_Bf|^2+|\nabla_Yf|^2\bigr)\,dp\\
&=\frac1{2N}\int_{\mathcal Q_M}
\bigl(|\nabla_Bu|^2+|\nabla_Yu|^2\bigr)\,dp.
\end{aligned}
\tag{20}
\]
The equality follows by integration by parts: flattening \(P_\times^2\) contributes \(\Delta_{\mathfrak s}P_\times/P_\times=0\), and the other slice derivatives annihilate that multiplier. There is no moving-fiber connection. The complementary orbital gradient, including its full fermionic charge, remains nonnegative on the physical side.

Every smooth compactly supported physical state on \(\mathcal O_M\) gives \(u\in C_c^\infty(\mathcal Q_M;\mathcal F)\). For the support statement, use the associated bundle on the larger outer domain from (12): the inverse image of a compact physical support is compact, and its intersection with the closed fiber above the identity flag is compact. It lies strictly inside \(\mathcal Q_M\) because that support lies in \(\mathcal O_M\). Thus extension by zero gives the actual flat product-cap Dirichlet domain, including the entire fast Gram cap.

At fixed finite \(M,N\), the complete BFSS multiplication potential and regulator are bounded on the bounded domain. Equation (20) controls the transported \(H^1\) norm by the physical form norm plus a fixed norm term. Apply it to differences of physical core approximants. Closedness of \(H_0^1(\mathcal Q_M;\mathcal F)\) proves the actual physical image inclusion on the complete Dirichlet form domain. In particular, with \(\mathcal V_m\) the full original multiplication potential,
\[
q_{H_{N,m},\mathcal O_M}^{\rm sing}[\Psi]
\ge\frac1{2N}\int_{\mathcal Q_M}
\bigl(|\nabla_Bu|^2+|\nabla_Yu|^2\bigr)\,dp
+\int_{\mathcal Q_M}\langle u,\mathcal V_m(B+Y)u\rangle\,dp.
\tag{21}
\]
The bounded-potential argument is used only for the fixed-domain closure; it is not an additive physical allowance. Any proposed interaction comparator must still supply its own uniform coercivity and semibounded sum estimate before a uniform heat bound is concluded.

## Axial exhaustion and check

As \(M\uparrow\infty\), both \(\mathcal Q_M\) and \(\mathcal O_M\) increase. Their unions retain the same ordered block gaps and full Gram caps. Every compact physical core state in \(\mathcal O_\infty:=\bigcup_M\mathcal O_M\) belongs to one finite member: \(\|B_1\|_{\rm HS}=\|X_1\|_{\rm HS}\) is invariant and bounded on that compact support. Thus the union of the finite-domain cores is the compact physical core on \(\mathcal O_\infty\), and the Dirichlet realizations exhaust the union realization. A finite heat bound uniform in \(M\), once proved by the separate interaction and heat argument, passes to this exhaustion by monotone Dirichlet form convergence and trace Fatou. No such uniform interaction estimate is inferred solely from boundedness at each finite \(M\).

The Sylvester Jacobian and harmonic-density calculation have an additional independent check. That check verifies the physical radial coefficient two, the \((2,1)\) coordinate example, polynomial extension through internal collisions, removal of only the common trace, and absence of an internal Vandermonde factor. The complete geometry retains the actual \(H\) subgroup, all its equivariance constraints, and the full Clifford space. It supplies no general sparse-graph subgroup, global cover, or conclusion about the full low-temperature limit.

## Complete source audit

**PASS for all 27 numbered displays** in the [complete geometry source](live-block-axial-geometry18.md). The source correctly identifies the associated-bundle geometry, partial Vandermonde, and harmonicity as reused ingredients. The earlier [multiple-block derivation](../work/dilute-geometry-review.md) was read directly and supports that attribution.

The global ordered-cluster projectors classify all orbit returns, including equal block sizes and arbitrary internal collisions. The metric and inverse metric in its (8)–(9) retain every cross projection of the transverse commutator and the full orbital Clifford derivative. The finite-angle subgroup shear and quotient volume in (11) are exact. The fiber \(H/T\) is the product of the internal full flags with their physical metrics; relative scalar directions already lie in \(T\), so no center volume or finite index is missing. The values \(C_{2,(1,1)}=2\pi\) and \(C_{3,(2,1)}=2\pi^2\) check the normalization.

The radial factor two in (13), the polynomial extension through internal collisions, and the relative-center inverse metric in (15) are correct. The matrix-cone cutoff (17) is smooth and positive on the whole prescribed product domain. The positive block-QR normalization produces a smooth partial-flag section in \(SU(N)\); its compact coordinate cutoff and the outer spectral collar justify smooth ambient zero extension. The resulting full Haar ratio has no omitted localizer term.

The physical core inclusion and closure passage in (21)–(23) are valid. The generic nine-gamma estimate gives \(\|F(X)\|\le24(N^2-1)|X|_{\rm HS}\). Completing the square in \((Nm^2/4)|X|^2-K_N|X|\) gives exactly the constant \(K_N^2/(Nm^2)\) in (23). This bound is uniform in the axial cutoff at fixed rank and positive mass, and is correctly used only for closure. It is not charged as a prospective uniform heat allowance.

For (24)–(27), the weighted center variance satisfies \(\operatorname{Var}_p(a)\le(k-1)^2/4\). A perturbation of operator norm less than \(r/4\) preserves adjacent cluster gaps larger than \(3r/2\) and has Hilbert–Schmidt norm less than \(\sqrt N r/4\), yielding (26). The lower bound follows by discarding within-block contributions to the trace-zero eigenvalue variance and using cross gaps at least \((b-a)r\). The construction therefore has radius squared \(O(Nr^2)\) for fixed block number and fixed caps, with the stated rank-uniform upper estimate. The source explicitly assumes \(2\le k\le N\), as required for a nonzero extensive lower bound at fixed macroscopic fractions; the degenerate \(k=1\) endpoint considered separately in this check is outside that claim. The explicit choice \(M>\sqrt N r(k-1+1/4)\) has also been read back.

The final additions concerning \(L^2\) disintegration and a nonzero compact physical singlet core are correct. An \(H\)-invariant compact scalar bump times the invariant vacuum in the eight-complex-adjoint realization reconstructs a smooth compact full singlet; rough states use bundle disintegration rather than codimension evaluation. The closer prior comparison with [local cluster trace](../work/cluster-local-trace.md), equations (1)–(8) and (14)–(16), was read directly. That earlier source already contains an actual multiblock heat theorem and recovery of the full internal quartic coefficients, on generally non-nested caps. The present source correctly makes neither a first-heat claim nor a first-full-coefficient claim.

A further independent whole-source check passes all 21 displays of this geometry check, including the global chart, partial-flag QR section, smoothness at every positive-cone boundary stratum, actual compact support collar, physical Dirichlet inclusion, and exhaustion. Its additional targeted audit of the main source independently confirms the quotient constant (11), the full-Fock bound and coercivity constant (23), and all center, variance, gap, and radius bounds (24)–(27). No requested correction remains. Final verdict: **PASS**.
