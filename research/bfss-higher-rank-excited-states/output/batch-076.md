# Research batch 076

Date: 2026-10-22. This batch continues from [batch 075](batch-075.md), published at db4b4ca. The unit [ENTRY](../ENTRY.md) was read in full. The forum remains closed and there is no partner unit. **The original all-rank unbounded positive-point-spectrum assertion remains unresolved.** No new positive BFSS eigenvalue is established.

The numerical route now has an actual retained charge-graph constant. The low-energy route obtains a complete product first resolvent, a positive-boundary probe Hölder exponent above one half, and its fractional total-weight consequence. The planar route identifies an actual nonlinear side return and replaces the old absolute side hypothesis by a more precise incoming-flux completion. The binary route gives an exact source adjoint equation and a finite conditional source-capture certificate.

## Numerical physical extraction

The [fast-vacuum derivative](../work/su3-explicit-fast-vacuum-derivative.md) estimates the prescribed positive-overlap many-body section, including its phase. On the original binary cone, its fermion derivative is at most \(60/r\) in each unit slow direction. The complete cut section has derivative norm at most \(576/r\) over all 36 slow directions; retaining the actual normal rotation gives horizontal derivative norm at most \(960/r\). The child is allowed to be noncommuting, and the entire slow Clifford space remains.

The [frozen-charge calculation](../work/su3-numerical-frozen-charge-curvature.md) gives
\(\|E_v\chi\|\le8\kappa(B)r^{-3/2}+r^{-1}\) on the working cone, where \(\kappa(B)^2=2V_2(B)\). The estimate retains actual child curvature rather than replacing it by child radius. The additional unprojected slow principal coefficient is at most \(5r^{-3/2}\), and its complete covariant divergence is at most \(13200r^{-5/2}\).

The [retained graph assembly](../work/su3-numerical-retained-graph.md) adds the physical Gauss momentum, half-density derivative, normal connection and quadratic fast bracket. On \(R<r<5R\), with the specified cone and \(R\ge1024\), each individual charge satisfies

$$
\|Q_3J-JS_f\|_{\mathcal V_f\to L^2}
+\|J^*Q_3-S_fJ^*\|_{\mathcal V_o\to L^2}
\le\frac{32768}{R}.
\tag{1}
$$

Each summand separately is at most \(16384/R\). The exact isometry \(J\) therefore gives

$$
\boxed{
R\ge16384\quad\Longrightarrow\quad
\|J^*w\|_{\mathcal V_f}^2
\le4\bigl(q_{H_3}[w]+\|w\|^2\bigr).
}
\tag{2}
$$

All child and independent macro kinetic energy remains in these graph norms. For an actual eigenvector component \(\zeta_I\) and an actual scalar physical cutoff \(\tau\), equation (2) becomes
\(4[(E+1)\|\tau\zeta_I\|^2+\tfrac12\||\nabla\tau|\zeta_I\|^2]\).
The three specified primitive cutoffs have combined gradient below 26, giving the local coefficient \(4(M+339)\), or 1360 for \(M\le1\), wherever no further chart factor is required. Additional angular derivatives remain explicit.

On the true complementary space the sharper individual-charge leakage is \(18000R^{-3/2}\|Q_3w\|\). For \(R\ge\max\{2048,64M\}\), the minimal compressed charge inverse has Hilbert norm at most \(4R^{-1/2}\) and physical graph norm at most three, with its cokernel retained. The sharp retained \(R^{-5/2}\) cancellation constant, compact lift collars, coarse/direct-fine comparison and normalized global cover still require numerical assembly.

## Complete low-child response

The [physical density theorem](../work/su2-low-energy-spectral-density.md) uses the full SU(2) resolvent square from batch 075. For \(b=2-\delta\), \(0<\delta<1/2\), the actual ground-reduced spectral density has
\(\|A(\lambda)\|_{\mathcal Y_b\to\mathcal D_{-b}}\le C\lambda^{1-\delta}\) and
\(\|A'(\lambda)\|\le C\lambda^{-\delta}\).
Stone's formula gives the complete low-band factor \(E_H((0,\varepsilon))P:\mathcal Y_b\to\mathcal H\) with norm \(O(\varepsilon^{1-\delta/2})\), including every angular component. The ground term stays separate.

For a fixed smooth low-energy cutoff, Hilbert-valued Plancherel yields

$$
\int_{\mathbb R}(1+\varepsilon^2t^2)
\|e^{-itH_2}\chi(H_2/\varepsilon)Pf\|_{\mathcal D_{-b}}^2dt
\le C\varepsilon^{3-2\delta}\|f\|_{\mathcal Y_b}^2.
\tag{3}
$$

Consequently each actual source has time-integrable charge response with bound \(C\varepsilon^{1-\delta}\|f\|\). The corresponding retarded response maps \(L^1_t\mathcal Y_b\) to \(L^1_t\mathcal D_{-b}\) with that same small factor. This is a strong vector estimate; integrability of the operator-norm kernel is not claimed.

The [product extension](../work/su2-low-child-product-resolvent.md) repeats this Hilbert-valued argument after tensoring an arbitrary spectator space. Unitarity of its evolution then preserves (3) for \(K=H_2\otimes1+1\otimes A\), for any self-adjoint \(A\ge0\), including unbounded operators and entangled sources. With \(Q_\varepsilon=\chi(H_2/\varepsilon)P\otimes1\), the actual first resolvent satisfies

$$
\boxed{
\begin{aligned}
\|(K-z)^{-1}Q_\varepsilon\|_{\mathscr Y_b\to\mathscr D_{-b}}
&\le C\varepsilon^{1-\delta},\\
\|\mathcal R^\pm(z)-\mathcal R^\pm(w)\|
&\le C\varepsilon^{1/2-\delta}|z-w|^{1/2}.
\end{aligned}
}
\tag{4}
$$

The second estimate uses parameters in the same closed half-plane. Uniform vector tail bounds prove operator-norm Abel limits at every real energy, including arbitrary spectator shifts. The weights and charge graph act only on the child; no spectator charge or total-radius norm is asserted. The exact branch \(\Pi_0\otimes(A-z)^{-1}\) remains principal. This first-resolvent theorem does not give a shifted squared resolvent or an exponent strictly above one half.

## Positive probe expansion

The [penalty current calculation](../work/su3-penalty-relative-low-current.md) keeps the original physical reference \(h=H_3+C_3C_3^*\) and the original filtered homogeneous conjugate \(A_{\rm hom}\). The covariant opening-column derivative retains its entire positive band, off-band child column, physical filter difference, full-fast term and parent ground correction. It proves on the actual modified low-energy subspace

$$
\boxed{
i[h,A_{\rm hom}]=2h+O(\sqrt\delta\,h)
\quad\text{as a form on }\mathbf1_{(0,\delta]}(h).
}
\tag{5}
$$

The original \(H_3\) spectral cutoff is not replaced by an \(h\) cutoff in this proof. The complete bare probe and source Gram remain unchanged. Higher relative-current regularity is a further requirement.

The [positive zero expansion](../work/su4-positive-probe-zero-expansion.md) instead uses the original child's already established homogeneous current. An exact spectral-cutoff commutator qualifies the moving low-energy source with cost \(\delta^{(q-1)/2}\). The full persistent source inverse and the finite lifted-ground Schur blocks then give
\(\|T_1^*R_h(z)T_2\|\le C|z|^{q-1}\) for the literal zero-inverse columns \(T_j=L_a,Z\), \(0<q<a<1/2\).

Applying this to the exact double-zero identity from batch 075 proves

$$
\boxed{
F_a^\pm(\lambda)
=P_a(0)+\lambda P_a'(0)+O(\lambda^{1+q}),
\qquad 0<q<a<\frac12.
}
\tag{6}
$$

Both positive sides have the same first-order coefficients as the negative side. The analytic endpoint dependence, infinite left source and every finite ground block remain. Equation (6) is a quantitative expansion at zero; it does not control rapid variation between two nearby positive energies inside one shell.

The [rank-two ground correction](../work/su2-ground-smooth-geometric-correction.md) proves an unfiltered weighted geometric-generator estimate and puts the entire ground space in \(D(G_2^3)\), using only the accepted spatial moments below \(5/2\). The finite-rank correction \(P_2G_2P_2-G_2\) belongs to \(C^2(G_2)\). For this corrected conjugate, the first three rank-two Hamiltonian currents are bounded by the homogeneous energy form, hence have order \(\lambda\) on relative energy shells.

The [rank-three unfiltered estimate](../work/su3-unfiltered-geometric-charge-bound.md) extends the actual weighted charge bound through the complete retained child and proves the analogous parent ground-domain statement. Correcting the parent ground alone does not remove the persistent child-ground contribution in a proper channel. Its actual lift and the required normalized higher-current estimate remain distinct from these domain bounds.

The [geometric endpoint calculation](../work/su4-geometric-probe-endpoint.md) now matches the literal return to that geometric conjugate. Reflecting the whole-band massive opening equation also controls the original \(H_3\) forcing of the infinite left column. After one fixed original-child spectral factor, both zero-inverse endpoints belong to the geometric graph of order \(1+q\), while the full persistent Schur column and finite ground-coupling column have order two. The final argument below uses these actual source spaces together with uniform normalized resolvent regularity; ordinary higher regularity on fixed positive charts alone would not bound the shrinking-shell constant.

The [literal child-ground lift](../work/su3-filtered-child-ground-current.md) retains the full original row sum and the outer cubic differential kernel caused by nonmatching center velocities. Its coefficient has order \(r^{-9/2}\). The root [physical derivative estimate](../work/physical-filtered-third-order-form.md) proves weighted first and second ordinary derivatives with weights \(\rho^{-3/2}\) and \(\rho^{-2}\), retaining the linear Yukawa loss. For the actual \(R_\delta^\pm=\delta(H_3\pm i\delta)^{-1}P_0\), both derivative norms are \(O(\sqrt\delta)\). Splitting the cubic term into one derivative on one leg and two on the other therefore gives an \(O(\delta)\) form placement.

The [unfiltered normalized-current theorem](../work/su3-unfiltered-normalized-resolvent-current.md) uses exactly \(A=P_0(G_3+D)P_0\), where \(D\) is that complete child correction. Its global first current is a homogeneous energy form, while the complete second current is estimated directly between the two resolvents. A joint Hamiltonian-graph and generator-image charge-graph core approximation identifies the actual weak commutators. The result is a uniform \(C^2(A)\) bound for \(R_\delta^\pm\), hence uniform noninteger regularity below two. A globally energy-bounded second Hamiltonian current is not asserted, and the whole generator is not energy-filtered.

The [final Hölder assembly](../work/su4-positive-probe-holder-closure.md) qualifies the literal source graphs for this same unfiltered conjugate. For a fixed low source \(v=\psi(H_3)P_0T\), the stronger weighted Hamiltonian image gives \(Av\in\mathcal D_q\). Interpolation on the weighted charge graph then supplies \(v\in D(\langle A\rangle^{1+q})\). This does not assume that \(A\rho^{-1}\) is Hilbert bounded. The complete persistent and finite ground-coupling columns have graph order two and their actual inverse-energy factors.

The sharp first-resolvent boundary theorem now has uniform constants on normalized relative shells. The [complete Schur bookkeeping](../work/su4-relative-current-holder-transfer.md) retains the full inverse source matrix, both mixed returns and every finite ground block. Together with their sharper actual supremum bounds, it gives normalized Hölder seminorm \(C\delta^{-1}\) for the literal \(T_1^*R_h(\delta\cdot)T_2\) return. The exact double-zero factor in (6) then gives

$$
\boxed{
\begin{gathered}
\|F_a^\pm(\delta\cdot)-P_a(\delta\cdot)\|_{C^\beta}
\le C\delta,\\
r_x^{-a}F^\pm\in C^\beta\ \text{through zero},
\qquad \frac12<\beta<\frac12+q,
\quad 0<q<a<\frac12.
\end{gathered}
}
\tag{7}
$$

The first line has the stronger supremum bound \(C\delta^{1+q}\). Comparable energies are joined within a fixed finite chain of relative shells; noncomparable energies use that common zero expansion. Thus (7) is a genuine two-point estimate. The actual fractional symbol lemma now gives the low-continuous-probe map \(L^2_{-s_0}(y)\to X_{-s_0}\) for \(1/2<s_0<\beta\), on the original compact outer momentum cap. Free ground and positive point coordinates remain principal. The full selected interface inverse and physical kernel identification are still open.

## Actual nonlinear side return

The [weighted virial calculation](../work/spectator-planar-weighted-virial.md) rules out a global positive quadratic-inertia convexity argument on the full \(H=J=0\) characteristic set. The kinetic form has signature \((35,10)\). Its homogeneous energy virial uses an indefinite inertia, and exact zero-energy examples make every proposed positive quadratic inertia accelerate negatively somewhere, at arbitrarily large radius. A positive-potential cone gives a valid conditional escape comparison only while it remains invariant.

The separate [global turning construction](../work/spectator-global-radial-turn.md) holds the occupied shear energy fixed. Actual tetrahedral-channel trajectories turn at arbitrarily large positive mass radius and return to a fixed compact phase set. Returning data also approach a free escaping channel at every finite cap. These trajectories alone do not identify the destination of a planar unstable exit.

That destination is addressed directly by the [planar side-return theorem](../work/spectator-planar-side-return.md). The actual symmetry-fixed axial shear/planar-c subsystem has

$$
\begin{aligned}
H&=\tfrac12(\dot x^2-\dot z^2)
+\tfrac\kappa4x^4-\tfrac\beta2x^2z^2+\tfrac\alpha4z^4,\\
\frac{d}{dt}(z\dot x-x\dot z)
&=xz[(\beta-\alpha)z^2+(\beta-\kappa)x^2]>0
\quad(x,z>0).
\end{aligned}
\tag{8}
$$

Here \(\alpha=3\mu^2\), \(\beta=18\mu^2=6\alpha>\kappa\). Positive outward data on the axial unstable branch satisfy \(z\dot x-x\dot z>0\). The increasing ratio \(x/z\) forces a strict maximum of \(z\), then an inward crossing of its original radial level in finite time. This is an actual exit from the nonlinear unstable side followed by return through the same \(|c|\) section.

Before turning, the orbit crosses \(V_4=0\) with nonzero null kinetic velocity. It therefore leaves precisely the coercive cone needed by the conditional virial. Transversality extends the finite return to a relatively open set of full regular constrained outgoing-side data: dimension 70 before group or time quotient, or 69 after fixing the initial radius. Homogeneity makes the mechanism persist at every scale. Return to the occupied tube and quantum reinjection remain unproved.

## Incoming completion and endpoint

The [incoming-flux exhaustion](../work/spectator-planar-incoming-flux-exhaustion.md) applies to actual maximal-domain vectors with finite ordinary incoming side current. It obtains finite outgoing current and a nonnegative endpoint form \(e_\infty\), without assuming the old weighted lateral norm. The complete balance retains
\(\sqrt{J_{\rm out}+e_\infty}\), compared with \(\sqrt{E_{\rm ent}+J_{\rm in}}\), with the same residual-scale error as before.

The [minimal flux completion](../work/spectator-planar-minimal-flux-completion.md) identifies a precise zero-defect class. A vector belongs to it exactly when some physical compact-core sequence converges in the actual minimal graph and has bounded incoming observations. Weak compactness and convex combinations produce a strong incoming approximation; the signed estimate then controls the outgoing approximation and forces \(e_\infty=0\). On this class, captured launch mass again gives outward side flux with error \(C\|P\psi\|/h+C\sqrt h\|\psi\|\). Equality with the full raw intersection of the minimal domain and finite incoming flux is not proved.

The [inverse-clock estimate](../work/spectator-planar-inverse-clock-flux.md) controls weighted incoming flux and Hardy bulk from weighted outgoing flux and the physical residual. The direction is fixed by the signed identity. Its compact-core completion has the stronger endpoint \(\|C_aw(t)\|^2=o(t)\) and is contained in the ordinary incoming completion. The weighted outgoing observation and any uncovered faces remain inputs.

The root [cubic compactification](../work/spectator-quartic-cubic-compactification.md) gives an exact full-dimensional boundary formulation. For \(x=|q|^{-3}\), the physical unitary map is \(U\psi=3^{-1/2}x^{15}\psi(x^{-1/3}\theta)\) into density \(x^{-46}dx\,d\theta\). The symmetric conjugation \(L=x^{2/3}UPU^{-1}x^{2/3}\) has a scattering differential kinetic expression, a complete \(hxF(\theta)\) Clifford term, and the exact density correction. Its physical graph is

$$
\boxed{
\|x^{2/3}w\|_{\rm sc}^2
+\|x^{-2/3}Lw\|_{\rm sc}^2,
\qquad U\psi=x^{2/3}w.
}
\tag{9}
$$

The spectral problem is a weighted pencil with right side \(\zeta h^{4/3}x^{4/3}w\). A standard unit-flux scattering amplitude is integrable in physical mass but need not have the first physical radial moment. The planar boundary set retains its orientation manifold and unstable normal directions. Standard unweighted scattering domains or source/sink theorems are therefore not substituted for this physical boundary problem.

## Original binary source

The [adjoint reduction](../work/binary-source-adjoint-reduction.md) retains the original tubular Dirichlet filter, full complementary inverse and collar forcing. The tubular filter cannot act as the scalar value of the full-space eigenenergy. Compact normal support makes the radial source extraction entire; its vanishing imposes the actual coupled degree-five/degree-seven equation

$$
\boxed{
(s\partial_s-5)a_5(s)+(s\partial_s+13)a_7(s)=0.
}
\tag{10}
$$

It does not separately annihilate either angular component. The exact projected source-return system requires its actual common operator domain, with every filter commutator and boundary pullback retained.

The [coupling frame](../work/binary-source-coupling-propagation.md) proves that the original dark row and the admissible double-short coupling together observe the entire decorated triangle fiber, with frame Gram between one and two. The complete differential equation still contains unobserved derivatives, other occupations and complementary forcing. The radial Gaussian annihilator does not by itself supply the two pointwise frame rows. An unrestricted positive long-pair Gram has a forbidden target in the original sector and is not used.

The [source-plus-range certificate](../work/binary-source-range-capture.md) supplies a different finite stopping test. Given an actual exhaustive capture frame \(A\) with fraction \(\kappa\), fit it by original source samples \(SC\) and complete physical range columns \((H-E)G_ND\). For
\(B=[S,(H-E)G_N]\), \(J=B^*B\), \(K=B^*A\), the strict finite condition
\(\|I-K^*J^\dagger K\|<\kappa\)
proves exhaustive point coupling by those same source samples. Full Hamiltonian images through degree \(N+4\) remain, and a direct physical graph-core argument proves eventual completeness when the sources cover the point space. No successful residual margin, source mixed matrix or capture constant is evaluated here.

## Continuation

The numerical route now needs the sharper retained cancellation and the remaining global cover and lift terms. The actual low-child first resolvent is ready for compatible product source placements. The low-continuous probe now has the required two-point positive-boundary modulus and fractional total-weight map. The next task is the complete selected principal system, retaining the exact positive-point border and free ground-center coordinate. Negatively weighted point forcing cannot be sent separately through a free boundary inverse; its source couplings remain principal.

The planar outgoing side has a demonstrated return mechanism. A complete exterior matching construction must retain it, together with independent incoming data and the physical endpoint domain. The binary route must close either its actual differential source-return equation or a concrete finite source-capture margin. None of these intermediate conclusions is an exact higher-rank eigenvalue or a bound on the full positive point spectrum.

## Record

Root integration read each of the twenty-five new research notes once, together with the specific subsequently completed sections. All twenty-seven changed Markdown artifacts passed scoped source checks for math delimiters, environments, equation tags, local references and whitespace. One extra final blank line was removed. The checker was corrected to recognize a valid LaTeX row-spacing command; the mathematical source involved was unchanged. Only those two affected files were rechecked, with the remaining hashes fixed. Final summary edits are checked separately with all twenty-five research-note hashes fixed.

These are source checks, not mathematical validation. No unchanged coefficient, numerical enclosure or certificate was rerun. All batch-076 authors have finished. The new deductions await independent review. The assertion remains unresolved and the exploration remains active; no forum or partner input is used.
