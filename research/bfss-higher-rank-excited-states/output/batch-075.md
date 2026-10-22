# Research batch 075

Date: 2026-10-22. This batch continues from [batch 074](batch-074.md), published at 9fd924e. The unit [ENTRY](../ENTRY.md) was read in full. The forum remains closed and there is no partner unit. **The original all-rank unbounded positive-point-spectrum assertion remains unresolved.** No new positive BFSS eigenvalue is established.

This batch obtains an actual numerical SU(3) complementary gap, a full physical SU(2) low-energy resolvent-square estimate, and nonlinear planar side-current estimates. It also identifies the exact point coupling of three distinct binary source constructions and factors both endpoints of the low probe return through the unchanged zero inverse. All statements keep their stated physical domains and source spaces.

## Numerical binary gap

The [connection and density calculation](../work/su3-explicit-binary-connection-density.md) works on the actual binary cone
\(|B|\le r/4096\), \(|Y|\le1\), \(r\ge32\).
It retains the full child Cartesian directions, center horizontal directions, gauge orbit and physical density. The normal-frame connection has norm at most \(3/r\), the slow logarithmic density derivative at most \(7/r\), and the inverse kinetic frame satisfies \(\|A-I\|\le4/r\). In the flattened physical measure,

$$
T_{\rm flat}\ge(1-9/r)t_{\rm ref}-81/(8r).
\tag{1}
$$

The full cut Gaussian derivative is also bounded explicitly. These estimates do not identify a one-particle fermion connection bound with a many-body phase bound.

The [potential comparison](../work/su3-explicit-binary-potential-comparison.md) keeps the noncommuting child curvature and the full Yukawa term. The off-block cubic term in the actual binary quartic expansion vanishes. For the specified cone, the remaining potential discrepancy is bounded by \(3\varepsilon r^2|Y|^2\), where \(\varepsilon=1/4096\). The complete ungauged SU(2) child form is nonnegative on every residual representation; it is not restricted to its singlet sector.

Combining these terms, the [physical complementary gap](../work/su3-numerical-binary-complement-gap.md) proves for \(r\ge1024\)

$$
\boxed{
q_{H_3}[u]\ge\tfrac12 q_{\rm slow}[u]
+\tfrac12\langle u,H_{\rm app}u\rangle
+\tfrac14\langle u,ru\rangle
}
\tag{2}
$$

on the actual cut-vacuum complement, with its minimal realization. This is a full Hamiltonian form bound. For the corresponding compressed shifted operator and \(R\ge\max\{1024,8M\}\), its inverse has norm at most \(8/R\), and its inverse square root maps into the physical graph with norm at most \(\sqrt3\). The macro kinetic coefficient is independent of an artificial macro boundary.

The selected primitive binary-cone cut has gradient at most \(81920/r\). Its actual weak charge source gives complementary response bounds \(5\cdot10^5R^{-3/2}\) in Hilbert norm and \(3\cdot10^5R^{-1}\) in the physical graph, times the stated annular input norm. This is one source response. Individual supercharge coefficients, the many-body vacuum derivative, retained extraction, coarse/direct-fine comparison and the normalized global cover are still needed for a complete capture constant.

## Physical SU(2) derivative

The [exterior-square calculation](../work/su2-low-energy-exterior-square.md) establishes a new free radial derivative bound at the subcritical weight \(b=2-\delta\), \(0<\delta<1/2\). Combining the accepted small-energy kernel estimate with a uniform outgoing-polynomial ratio gives

$$
\|r^{-b}(T_D-z)^{-2}r^{-b}\|
\le C_\delta |z|^{-\delta},
\qquad b=2-\delta,
\tag{3}
$$

uniformly in every angular degree and complex approach direction near zero. The positive boundary derivative is locally norm-continuous. A mixed first-resolvent estimate at weights \(a=1/2+\delta\), \(b=2-\delta\) has exterior smallness \(R^{-1/2}\).

The actual SU(2) effective interaction gains five halves of a weight, and its parameter derivative gains three. The mixed first-resolvent estimate makes the unchanged exterior inverse bounded at both required weights. An exact difference identity then differentiates that inverse without differentiating a Neumann inverse on an unmatched weighted space. Restoring the actual fast inverse and both dressing endpoints proves the full exterior version of (3), including physical charge-form endpoints.

The [compact-core transfer](../work/su2-zero-core-resolvent-square.md) differentiates the same fixed boundary and finite ground-shift system already used for the first resolvent. Each differentiated Poisson or conormal row costs at most \(|z|^{-\delta}\). The nonlocal ground source and pairing require only \(\|\rho^b\phi\|\), which lies within the accepted ground moment range. Thus, for the physical \(H_2\), \(\rho=\langle X\rangle\), and either \(P=1-\Pi_0\) or \(P=P_{\rm c}\),

$$
\boxed{
\|(H_2-z)^{-2}P\|_{\mathcal Y_b\to\mathcal D_{-b}}
\le C_\delta |z|^{-\delta},\qquad
\|R_P(z)-R_P(0)\|_{\mathcal Y_b\to\mathcal D_{-b}}
\le\frac{C_\delta}{1-\delta}|z|^{1-\delta}.
}
\tag{4}
$$

Here \(\mathcal D_s\) is the actual weighted supersymmetric charge-form space and \(\mathcal Y_s=(\mathcal D_{-s})^*\). The common zero limit includes both selected positive sides. A massive physical-form identity supplies both graph endpoints; no weighted boundedness of \(P_{\rm c}\) is assumed. There is no additional compact-core loss for this theorem.

Equation (4) concerns the physical rank-two operator near its own zero energy. It does not supply the critical \(\delta=0\) endpoint or an arbitrary interacting child shift. In particular it cannot be integrated unchanged across an SU(3) fiber with small parameter \(z-a_{\rm child}\).

## Recursive conjugate and probe

The [weighted-power estimate](../work/su3-homogeneous-generator-weighted-power.md) applies to the original fixed-filter homogeneous conjugate \(A\). Expanding its actual parent ground correction first gives
\(A:\mathcal H_{s+1}\to\mathcal H_s\) for \(0\le s<5/2\), hence
\(A^j\rho^{-j}\in\mathcal B\) for \(j=1,2,3\).
The same weighted raw estimate places a zero-inverse column \(T\) in \(D(\langle A\rangle^{1+q})\) whenever \(\rho^qT\) and \(\rho^{q+1}Q_3T\) are bounded, \(0<q<1/2\). These are ordinary operator-domain bounds, not higher relative-current estimates.

The [geometric comparison](../work/su3-geometric-recursive-generator-bridge.md) now includes the retained section connection and the complete child generator. At ranks two and three it proves the actual bounded identity
\(A_{m,\rm hom}=\overline{F(H_m)G_mF(H_m)}+d_{m,F}\).
On a relative interval \(I_\lambda=((1-\varepsilon)\lambda,(1+\varepsilon)\lambda)\), the correction current is bounded by \(2\varepsilon\lambda\|d_{m,F}\|\). A fixed sufficiently small relative width therefore transfers the homogeneous first-current positivity to the geometric generator for the original child:

$$
\mathbf1_{I_\lambda}(H_3)i[H_3,G_3]\mathbf1_{I_\lambda}(H_3)
\ge c\lambda\mathbf1_{I_\lambda}(H_3).
\tag{5}
$$

The higher normalized currents remain unproved. Equation (5) does not substitute the penalized reference for \(H_3\).

The [opening moment calculation](../work/su3-inverse-probe-opening-moment.md) uses a two-kernel squared-partition cancellation to prove that the original proper penalty differs from the jointly normalized whole-band opening penalty by a four-power physical operator. Reflecting one whole-band dressed equation at zero through the actual massive opening inverse gives
\(C_3^*Z\in\mathscr C_{3,t}\) and \(H_3Z\in\mathcal H_t\) for every \(t<5/2\), where \(Z=h^{-1}Q_hS\) and \(h=H_3+C_3C_3^*\). The physical moment of \(Z\) itself remains below one half because its true projected ground tail is retained.

The [double-zero return](../work/su4-double-zero-probe-return.md) proves the corresponding zero inverse and positive weighted charge moment for the complete infinite left source column. With
\(E_a=r_x^{-a}C_3^*Q_d\), \(L_a=h^{-1}Q_hE_a^\#\), and \(0<q<a<1/2\), both \(L_a\) and \(Z\) belong to the actual \(D(\langle A\rangle^{1+q})\) graph. The full source metric and every row remain. The return satisfies exactly

$$
\boxed{
E_aR_h(\lambda)S
=E_aZ+\lambda L_a^\#Z
+\lambda^2L_a^\#R_h(\lambda)Z.
}
\tag{6}
$$

The first two terms retain their holomorphic endpoint dependence. The remainder has one explicit shell power after normalizing \(h/\delta\) at \(\lambda=\delta z\). A quantitative boundary theorem for that same normalized Hamiltonian and a compatible conjugate remains necessary. Source graph order alone does not imply the needed Hölder exponent above one half or derivative growth exponent below one half.

## Nonlinear planar side

The [nonlinear block](../work/spectator-planar-hyperbolic-block.md) and [side construction](../work/spectator-planar-nonlinear-side.md) work in the full projective system. Its compact orientation manifold has 83 stable and three unstable normal directions. Equivariant simultaneous straightening gives actual nonlinear squared coordinates \(f_s,f_u\) with
\(-11f_s\le Vf_s\le-\delta_*f_s\) and \(f_u\le Vf_u\le5f_u\), where \(\delta_*=(15-\sqrt{105})/10\).
The resulting fixed-width block has stable incoming faces and unstable outgoing faces, with no orientation boundary. The radius of this valid neighborhood is qualitative. The actual connected trajectory enters it at a sufficiently late section; the old finite numerical cap is not asserted to lie inside it.

The [coisotropic calculation](../work/spectator-planar-nonlinear-coisotropic.md) establishes that the full 87-dimensional escape manifold is coisotropic of codimension three. It uses the conformally symplectic projective flow and its four fast stable directions, then includes the physical energy/time direction. Its characteristic distribution stays within the actual energy and moment levels. Local canonical commuting definers exist, but their Euclidean growth rates are not inherited from the original geometric coordinates. The regular principal reduced escape dimension is 49 inside 52; the fixed singular orbit-type dimension is 29 inside 32, with the residual quadratic moment retained.

The [forced lateral calculation](../work/spectator-planar-forced-lateral-flux.md) places an inner nonlinear aperture inside the wider one-way factorization. Tangentially separated angular cut sources are rapid; the radial-momentum transition is handled by its actual off-root elliptic parametrix. Its localized forcing has bound
\(C(\|P\psi\|+h^2R_0^{-2}\|\psi\|)\) plus rapid errors. The onset must lie strictly below the entry or contribute its explicit source.

The [signed current](../work/spectator-planar-signed-side-flux.md) quantizes the full nonlinear stable and unstable face fluxes. Together with the zero endpoint trace already proved for the minimal domain, the [oriented estimate](../work/spectator-planar-oriented-side-flux.md) gives

$$
\boxed{
\left|\sqrt{J_{\rm out}}-
\sqrt{E_{\rm ent}+J_{\rm in}}\right|
\le C\left(\frac{\sqrt T}{h}\|P\psi\|
+\sqrt h\,T\|\psi\|\right)
+\text{rapid error}.
}
\tag{7}
$$

All 44 tangential variables and the full Clifford fiber remain. Finite lateral observation remains a domain hypothesis, but its numerical \(h\mathcal Y_h\) norm is absent from the right side of (7). The retained signed identity and a finite-clock mass estimate make this possible.

A fixed finite exterior bridge from a covered launch section to a sufficiently late nonlinear block then yields positive outgoing side flux from captured launch mass, with the actual residual and \(\sqrt h\) errors. This bridge is distinct from the annular transfer already inside the common return. Independent incoming rest flux stays in the balance. Subsequent motion after side exit, a complete exterior return and a global matching lower bound remain open. Ordinary side flux also does not imply the stronger inverse-clock moment required for finite lateral observation.

## Exact binary point coupling

The [contact identity](../work/binary-contact-point-divisibility.md) distinguishes source energy \(\varepsilon\) from spectral energy \(\lambda\). For a complete exact stationary compact contact,

$$
Q(\varepsilon)=(H-\varepsilon)V(\varepsilon),\qquad
\boxed{P_\lambda Q(\varepsilon)
=(\lambda-\varepsilon)P_\lambda V(\varepsilon).}
\tag{8}
$$

Every carrier, lateral, fast and remainder contribution is included in this source. The on-shell contact and its tangential shape or polarization derivatives are therefore blind to the same-energy point space. Source-energy derivatives and off-shell families have different point couplings. The complete physical port atom records those couplings exactly, using its positive atom metric and finite-dimensional pseudoinverse; a meromorphic pole assumption is unnecessary.

The [original source-family analysis](../work/binary-source-family-point-coupling.md) separately writes the original translated Gaussian contact packet as \(S_h(\nu)=L_hb_\nu/n_\nu\), with one fixed complete operator \(L_h\) in an admitted parameter margin. Compact Laplace uniqueness identifies its common point-space kernel exactly with the kernel of the original localized adjoint \(\zeta L_h^*\). All parameter jets detect the same point subspace. Finite-dimensionality gives some finite jet order, without a bound by dimension minus one or a uniform conditioning constant. The completed Cook detector is a third source family; its known point-mass estimate is not transferred to the Gaussian contact packet.

The [prepared point frame](../work/binary-prepared-point-frame.md) starts from a complete physical observation satisfying a specified positive eigenspace capture bound. Actual full polynomial images \(p_m(H)A\), the factorial-square moment theorem and a thresholded Gram pseudoinverse then give finite physical projectors converging in norm to that eigenspace projector. This can recover its coupling to any prescribed original source. It supplies no certified finite stopping rate and no lower coupling from the complete observation to the binary detector. Hamiltonian Krylov powers of an already deficient source preserve its point-space rank.

## Continuation

The numerical route should now complete the actual charge and retained-graph coefficients above the proved full binary gap, then assemble the original global cover. The complete physical capture and Hermite moment certificate still require those constants.

The SU(2) derivative now has full compact-core and form-domain transfer. The higher-rank bottleneck is the interacting shifted-energy system. The new double-zero identity isolates an actual normalized first-resolvent placement; its source graphs and bounded conjugate bridge are useful inputs, while higher relative currents and the unchanged penalty contribution remain separate.

The nonlinear side-current result converts captured launch mass into outward side flux at the required scale. It does not determine the return of that flux. A complete matching argument must also justify the lateral-domain hypothesis or control its stronger clock moment.

The binary source calculations now identify which family and which energy variable a proposed point observation uses. Further progress needs actual exhaustive coupling or a useful original-source return bound. Complete port visibility alone does not settle either requirement.

## Record

This batch contains eighteen new research notes, this report and the status update. All twenty Markdown artifacts passed scoped source-format and local-reference checks, after one nested math-delimiter repair and two final-newline repairs. Final summary edits were checked separately with the eighteen research-note hashes fixed. Root integration read each new note once. These checks are not mathematical validation. No unchanged coefficient or numerical certificate was rerun, and the deductions await independent review. All batch-075 authors have finished. The assertion remains unresolved and the exploration remains active; no forum or partner input was used.
