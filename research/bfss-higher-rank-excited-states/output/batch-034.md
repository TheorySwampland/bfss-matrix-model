# Thirty-fourth exploration batch

Date: 2026-10-14. The root [ENTRY](../ENTRY.md) was read in full on continuing the active exploration. The preceding batch made concrete progress. The objective remains to determine whether positive point spectrum is unbounded at every fixed rank $N\ge3$. **The assertion remains unresolved.** The new deductions below await independent review.

## Nonlinear instability

The [mixed-polarization calculation](../work/nonlinear-mixed-polarization.md) finds an exact classical instability direction omitted by the preceding positive restricted normal forms. It uses two commuting color quadrupoles in different perpendicular spatial directions,

\[
D=\operatorname{diag}(1,-1,0),\qquad
E=\frac1{\sqrt3}\operatorname{diag}(1,1,-2),
\qquad D^2+E^2=\frac43I.
\]

With $X_i=qT_i$ for $i=1,2,3$, $X_4=dD$, and $X_5=dE$, the full bosonic equations restrict exactly to

\[
\ddot q=-2q^3-4qd^2,\qquad
\ddot d=-6q^2d,
\qquad
H=3\dot q^2+2\dot d^2+3q^4+12q^2d^2.
\]

All Gauss and angular momenta vanish exactly. The combined square is scalar, so the two polarizations cancel the induced anisotropic shear that supplied a positive contribution in the previous smaller subsystem. At fixed fast action, the averaged Hamiltonian has

\[
H=h(J)+\frac{p^2}{16}-\frac{16}{21}b^4+O_{\mathrm w}(5).
\]

An outward invariant cone around $p=16b^2/\sqrt{21}$ proves orbital Lyapunov instability of the breathing orbit in the actual constrained bosonic model. Initial normal size $b=\varepsilon$ reaches a fixed sufficiently small size on a time scale $\Theta(\varepsilon^{-1})$. The departure is from a neighborhood of this orbit; it is not a proof of escape to infinity.

The earlier positive results remain valid inside their stated invariant subsystems. They do not extend to all perpendicular spatial polarizations. The actual quantum core construction also remains intact: it uses the complete linearized flow and an explicit finite Hermite remainder through $T=h^{-\epsilon}$, $\epsilon<1/8$, rather than a nonlinear stability hypothesis. The new classical instability alone neither excludes eigenstates nor supplies quantum decay.

## Actual prepared higher-pair passage

The [higher-pair comparison](../work/higher-pair-local-comparison.md) turns the preceding complete equilateral coefficient into an actual full-space local statement for a specified prepared input. In ordinary type $(6,6,6,0)$ and negative conjugation sign,

\[
\mathscr S^{\mathrm{phys}}_{pD,h}[\psi_v g]
=-\frac{8i\pi c_v}{\alpha s_*^4}h^3\mathcal M_\alpha g
+O_{L^2}(h^{7/2}),
\qquad
c_v=i\frac{9(\sqrt6-2)}{4\sqrt2}\frac{\sqrt a}{v}+O(v^{-3}).
\]

Here $v$ is sufficiently large and fixed, $\alpha\ne0$ is the crossing slope, $s_*$ is the event root length, and $\mathcal M_\alpha$ is the unitary transverse Fresnel phase. The normalized incoming envelope has an odd aspect factor. The selected probability has positive leading order $h^6$ and error $O(h^{13/2})$.

A finite-source symbol recursion constructs the actual physical reconstruction through fourth order. Every source lies in a finite oscillator enlargement, and only the gap between the complete retained cluster and its complement is inverted. An actual Taylor remainder on the compact tube gives operator defect $O(h^5)$, fixed-time propagation error $O(h^4)$, and Gram error $O(h^5)$. Third-order retained endpoint corrections are required separately. A third-order reconstruction on a shrinking interval is sufficient for the weaker $O(h^{19/6})$ remainder, but cannot give a generic fixed-time error smaller than the $h^3$ signal.

All six neutral occupation-four levels and all their Bose/Fermi decorations remain in the effective evolution. Only two length-two pair-transfer paths reach the selected target at order $h^3$. The proof also uses both the selected third-order row cancellation throughout the neighborhood and the entire third-order block cancellation at the event; the former alone would not control a rotating target polarization.

An isometric Spin(7) coefficient and Schur-normalized Spin(9) lift avoid any shrinking projection norm. The odd aspect factor enforces the twofold normalizer condition. At the equilateral point the remaining three Weyl cosets have distinct momenta because the gap slope is nonzero, giving microlocal separation and preserving the normalized coefficient.

The occupation-four cluster is not isolated all the way back to the original collinear contact. Thus the transported contact vector specifies a locally prepared polarization here; this result does not reconstruct the entire prior contact output. Full-source coherent matching, competing background paths, and asymptotic four-quantum emission remain open.

## Positive conormal identity

The [actual positive-form calculation](../work/core-conormal-obstruction.md) gives an exact formula for the retained conormal Gram. For zero extension $J$ of the interior spectral window, its Dirichlet operator $D$, and the fixed physical conormal map $G$,

\[
G^*G=D+1-\bigl[J^*(P_h+1)^{-1}J\bigr]^{-1},
\qquad 0\le G^*G\le D.
\]

Thus $\|G\|\le\sqrt{1+w}$ independently of the growing matching radius and window dimension. The formula uses the actual global resolvent at negative energy. On each exact Dirichlet pole space its smallest eigenvalue is positive by the established Cauchy uniqueness, but no uniform lower rate is proved. Extracting a very small conormal by subtracting these positive matrices requires relative error control; the representation is not automatically numerically well conditioned.

At a constrained conservative zero $w=x+y$ with unit pure core part $x=(0,a)$, Rayleigh value $\lambda$, physical correction mass $m=\|\Psi(y)\|$, and initial conormal norm $\tau$, the exact form identity gives

\[
q_{P_h}[\Psi(y)]=e m^2+\lambda-e,
\qquad
\|\mathcal L(e)w\|
\le\tau+\sqrt{e(e+1)m^2+\lambda-e}.
\]

Using the negative full physical norm in the crossing derivative absorbs the potentially large $m$. This removes both the earlier full matching-matrix norm and an upper physical Poisson-Gram bound from the sufficient uniqueness test. If the conservative complementary gap is at least $c h^\gamma$ and the radiation-kernel motion ratio is $O(h^{-b})$, a sufficient power condition is now $\gamma+b<1+\epsilon$ for the $O(h^{1+\epsilon})$ core vector.

Those gap and motion estimates remain unevaluated. Even a unique constrained crossing must satisfy the separate exact transverse equation $\mathcal L(e_c)w(e_c)=0$. The new identity and upper estimate do not prove that equation or produce an eigenvalue.

## Recursive distortion requirement

The [frozen-child calculation](../work/frozen-child-distortion.md) adds a second obstruction to simple complex scaling. The earlier fixed-weight prescription could not extend smoothly across all exterior collisions. Freezing a nonabelian child throughout a relative binary cone avoids that particular geometric contradiction but fails to remove its continuum from the real axis.

For the local prescription $B\mapsto B$, $y\mapsto e^{i\theta}y$, $Y\mapsto e^{-i\theta/2}Y$, every closed distorted realization containing the specified smooth local core satisfies

\[
\sigma(H_2)+e^{-2i\theta}[0,\infty)
\subset\sigma_{\mathrm{ess,F}}(H_\theta),
\]

provided the frozen region contains every compact child configuration at sufficiently large outer separation. A scalar fast vacuum plus a finite complementary correction gives an actual local operator residual tending to zero for each fixed compact child vector. A diagonal choice of outer radii then lifts a child Weyl sequence; no uniform bound on its growing child seminorms is assumed. The resulting weakly vanishing singular sequence excludes Fredholmness directly, without a self-adjoint Weyl criterion for the distorted operator.

The unrestricted SU(2) child has spectrum $[0,\infty)$, so the entire positive real axis persists. This assertion does not automatically hold in every fixed parent ordinary type. A recursive prescription that leaves only a fixed bounded child core undeformed is not excluded. Such a construction still needs compatible charts and a closed analytic realization; successful spectral rotation would isolate possible embedded eigenvalues rather than eliminate them.

## Calculation and continuation

New symbolic profile identities and cell calculations support the exact nonlinear reduction. Four new DOP853 integrations of its exact equations show the predicted inverse-amplitude departure scale; their floating-point energy drifts are recorded in the note. A separate new periodic-loop quadrature approaches the analytic coefficient $-16/21$. These numerical calculations support the analytic derivation and are not interval-certified proofs. The new higher-pair comparison uses existing unchanged coefficient certificates without rerunning them. Thirteen changed Markdown artifacts passed source publication checks for local links, anchors, equation delimiters, tags, environments and whitespace. These checks are not an independent mathematical review; no such review was commissioned.

The next central task is still the exact stationary joint kernel. The positive-form conormal identity gives a concrete evaluation target and a sharper conditional crossing test, while leaving the conservative gap, radiation-kernel motion, and transverse zero unresolved. The new classical unstable direction motivates studying where its local departure goes; it supplies no eigenvalue exclusion. The actual higher-pair local packet needs coherent contact-history matching and then asymptotic propagation. The deformation route requires recursive treatment of internal escape rather than a frozen relative cone.

All new research reads and writes stayed within this unit, temporary calculation files, and authorized public literature. No partner-unit content was read, no descendants were spawned, and no changes were made to repository instruction files. The original assertion remains unresolved and the exploration goal remains active.
