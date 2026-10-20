# Research batch 066

Date: 2026-10-20.

The assertion that the positive point spectrum is unbounded at every fixed rank \(N\ge3\) remains unresolved. This batch continues from [batch 065](batch-065.md). The new deductions below await independent review.

## Orbit-sensitive finite observation

The compact kinetic observation now has a dimension bound that uses the actual gauge and rotation actions. Write \(g_n=n^2-1\), and let \(D_\lambda(R,\Lambda)\) count ordinary Spin(9) copies in the gauge-invariant Dirichlet kinetic cutoff on the coordinate ball of radius \(R\). Positivity of the auxiliary scalar kinetic heat kernel gives

$$
D_\lambda(R,\Lambda)
\le 2^{8g_n}d_\lambda
\inf_{t>0}e^{t\Lambda}Z_{SU(n)\times\operatorname{Spin}(9)}^{\rm sc}(t).
$$

This majorizes the dimension of the full fermionic observation. It does not replace the physical BFSS propagator by a scalar propagator. The representation factor \(d_\lambda\) is explicit and the remaining constant is uniform in \(\lambda\).

Invariant harmonic decomposition of the original ball gives a heat bound with the dimension of the actual principal orbit space. The gauge quotient has dimension \(8g_n\), and the joint quotient has dimension \(8g_n-36\) for every \(n\ge3\). Hence

$$
\begin{aligned}
D_\lambda(R,\Lambda)
&\le C_n d_\lambda
\bigl(1+R\sqrt{1+\Lambda}\bigr)^{8g_n-36},\\
\operatorname{rank}(P_GS_\Lambda)
&\le C_n
\bigl(1+R\sqrt{1+\Lambda}\bigr)^{8g_n}.
\end{aligned}
$$

Combined with the accepted eigenstate moment choices, this improves the all-type point-count exponent from \(27g_nk_n/8\) to \(3g_nk_n\). The ordinary multiplicity exponent becomes \((3k_n/8)(8g_n-36)\), with factor \(d_\lambda\). Singular orbit strata require no additional Weyl remainder in this argument.

At rank three, the scalar joint invariant algebra is the SU(3) invariant part of the polynomial algebra on \(\operatorname{Sym}^2(\mathbf8)=\mathbf1\oplus\mathbf8\oplus\mathbf{27}\). A new exact integer calculation reaches Gram degree 24. Its first polynomial dimensions are

$$
1,\ 1,\ 3,\ 8,\ 20,\ 53,\ 161,\ 447,\ 1292,
$$

and the degree-24 harmonic dimension is \(386108527\). An explicit incomplete-gamma tail bound turns the finite list into a computable heat majorant for every positive heat time. No numerical physical correlation, moment constant, or successful finite-time absence certificate is evaluated.

Derivation and new calculation: [orbit observation count](../work/ordinary-orbit-observation-count.md), [program](../work/su3-scalar-orbit-count.py), and [result](../work/su3-scalar-orbit-count.json).

## Enlarged physical residual trial

New exact Gaussian contractions give

$$
\begin{aligned}
\langle V^3\rangle&=14137740\,\omega^{-6},&
\langle V^4\rangle&=\frac{8478047655}{2}\omega^{-8},\\
\langle B^6\rangle&=382647888\,\omega^{-3},&
\langle VB^4\rangle&=61245720\,\omega^{-4},\\
\langle V^2B^4\rangle&=16416529200\,\omega^{-6}.
\end{aligned}
$$

Fundamental matrix Wick pairings and finite Clifford-blade traces evaluate these moments without a full Fock matrix. They support the two additional actual harmonic angular vectors
\((V-6r^4/37)s\) and \((B^2-8r^2)s\), of degrees four and two, respectively. Both retain the exact ordinary type \((8,8,8,0)\).

The new residual matrices use the complete Hamiltonian images, including every component outside the trial space. With three Laguerre radial levels per angular channel, the exploratory residual-moment products are:

| Angular space | Dimension | Product \(\eta m\) |
| --- | ---: | ---: |
| \(s,Bs\) | \(6\) | \(81.24385011\) |
| plus quartic harmonic | \(9\) | \(81.01664164\) |
| plus quadratic Yukawa harmonic | \(12\) | \(74.96940635\) |

A separate explicit rational 12-vector trial, with width \(8649/2401\), has exact rational matrices and product squared. Its displayed product is \(74.96942305\), at center \(86.67446904\). The finite searches are not global-optimum certificates.

The parent criterion still requires an independently certified background constant \(C_I<0.01333877145\), which has not been obtained. Further angular closure must include the actual derivative vector \(\sum_\mu(\partial_\mu V)B_\mu s\), as well as cubic Yukawa leakage; continuing only undifferentiated powers of \(V\) and \(B\) would miss part of the kinetic image.

Derivation, programs, and exact records: [quartic angular trial](../work/quartic-angular-trial.md) and [Yukawa angular trial](../work/yukawa-angular-trial.md).

## Actual nonlinear scalar escape

A planar spin-three profile gives a new exact full scalar ray

$$
q(t)=\frac{Ae_c}{T-t},\qquad
A^2=\frac2{3\mu},
\qquad H=J=0.
$$

The complete ninety-dimensional rescaled system has 83 stable directions, three rotation-center directions, and four unstable directions. One unstable direction changes the blowup time; the other three are shear modes. A convergent nonlinear graph, with the blowup time allowed to vary, therefore gives an actual escape family of dimension 87 and codimension three.

All sixty perpendicular phase directions are retained as free graph coordinates. Explicit stable radial and rotational modes correct \(H,J_{SO(3)}\), while prescribed generic rank-five perpendicular data with proportional initial momentum have \(J_{SO(6)}=0\). At regular such points the fully constrained escape family has dimension 68. Its actual exterior map has

$$
\frac{|c|^2}{2A}\le\frac d{dt}|c|\le\frac{2|c|^2}{A},
$$

so every larger radius is crossed once before the finite endpoint, with no later incoming crossing of the same section.

A separate tetrahedral free-c construction gives six nonlinear Gaussian stable parameters over each bounded diagonal shear–perpendicular background. These fibers form an actual 23-dimensional \(H=J=0\) family with linear escape, including nonzero perpendicular motion and its feedback. Its exterior section has dimension 22, or 14 after the generic physical rotation quotient. The perpendicular spatial polarization remains rank one in this second construction.

Neither escape family has been attached to the selected outgoing thin quantum tube. The codimension-three planar family does not control unrestricted incoming traces, and finite-time scalar divergence supplies no quantum boundary condition or normal-spectrum conclusion.

Derivation and new exact algebra: [planar escape](../work/spectator-planar-c-escape.md), [spectrum program](../work/spectator-planar-c-escape-spectrum.py), [output](../work/spectator-planar-c-escape-spectrum.txt), and [free-c nonlinear escape](../work/spectator-free-c-nonlinear-escape.md).

## Complete late-triangle cancellation

The previously unknown geometric scalar in the four-column radiation observation is now evaluated:

$$
g=-\frac23.
$$

The new calculation retains the complete short- and long-root bosonic and fermionic frame connections, the slow momentum inside the solved Gauss constraint, the direct quintic, and the slow Weyl terms. In the selected cubic primitive, their five respective contributions are

$$
-\frac13,\quad-\frac13,\quad-1,\quad+1,\quad+\frac43.
$$

The remaining long-pair contraction turns their sum into \(g=-2/3\). Each physical Cartan-color observation is therefore exactly

$$
s^{-7/2}
\begin{pmatrix}
-4/3&-4/3\\
0&0\\
4/3&4/3\\
0&0
\end{pmatrix}.
$$

Across the four stated inputs its rank is two, with kernel
\(\operatorname{span}\{S_{RC}-S_{CL},S_{RE}-S_{EL}\}\).
The apparent extra rank in the static coefficient cancels in the full canonical coefficient. This is an exact kernel of these measured rows, not of the full radiation map. It also does not show that arbitrary stationary matching data belong to the four-input family.

Derivation and new computation: [canonical geometry](../work/late-triangle-canonical-geometry.md), [Gauss/frame Hamiltonian](../work/late-triangle-gauss-frame-hamiltonian.md), [frame connection](../work/late-triangle-frame-connection.md), and the three programs and outputs linked there.

The next independent detector resolves that finite-family degeneracy away from the symmetric shape. Along the actual resonance ellipse, a new exact dual-number calculation gives

$$
\left.\partial_x\langle t_{5,A},b_{3,PT}S_{RA}\rangle\right|_{x=0}
=\frac23s^{-9/2},
\qquad
\langle t_{5,A},b_{3,PT}S_{AL}\rangle=0.
$$

The three canonical contributions to the derivative are \(29/3,0,-9\). Derivative-only monomials, frame derivatives, and virtual energy denominators are all retained. Together with the old first row, the observed matrix in each color is

$$
s^{-7/2}
\begin{pmatrix}
-4/3+O(\eta^2)&-4/3+O(\eta^2)\\
2\eta/3+O(\eta^3)&0
\end{pmatrix},
\qquad \eta=x/s.
$$

It has smallest singular value
\(s^{-7/2}(\sqrt2|\eta|/3+O(|\eta|^3))\). Thus the specified physical four-column coefficient family has rank four at sufficiently small nonzero asymmetry.

The actual source condition is also now proved. Its Cartesian Jacobi equation and seven-family Yukawa transport retain the initial source, long-axis motion, opposite triangle, and the additional fixed-type angular term. The source-direction correction is two inverse-speed orders smaller than the new basis derivative. With \(V=v/\sqrt{a_0}\), the full original coefficients are

$$
\begin{aligned}
\rho_C(v)&=a_0^{-4}\left(\frac{V^{-2}}{2\sqrt2}+O(V^{-4})\right),\\
\rho_E(v)&=a_0^{-4}\left(\frac{\sqrt2-1}{2\sqrt6}V^{-2}+O(V^{-4})\right).
\end{aligned}
$$

Both are nonzero for sufficiently large fixed speed. Exact-phase passage therefore gives a new original-packet component \(h^{17/6}c_A(v)+O(h^3)\), with \(c_A(v)\ne0\). This detects an additional transverse jet after the symmetric row cancellation. Its total capture lower bound is weaker than the already established \(h^{5/2}\) component, and it does not cover a general stationary matching kernel.

Derivation and new calculation: [asymmetry jet](../work/late-triangle-asymmetry-jet.md), [program](../work/late-triangle-asymmetry-jet.py), [result](../work/late-triangle-asymmetry-jet.txt), [axial frame](../work/late-triangle-axial-jet-frame.md), [asymmetric four-column radiation](../work/binary-asymmetric-four-column-radiation.md), [actual source jet](../work/late-triangle-actual-source-jet.md), and [first-jet passage](../work/late-triangle-first-jet-passage.md).

## Physical terminal position

The complete \(O(h^2r^{-5/2})\) exterior interaction now supports a static auxiliary reconstruction with a bounded right spectral integral. Extending through the actual collars before applying the full physical energy filter gives a residual with norm \(O(h^2r^{-5/2})\) and first-position norm \(O(h^2r^{-3/2})\). Its weighted future Cook integral is absolutely convergent under the accepted physical position-growth bound.

For the unchanged completed source and original preparation error \(e_h=Wa_{\rm out}-J_0(0)f_h\), the result is

$$
\|\rho\,\chi(H_h)\mathcal F^\sharp(t)\|
\le Ch^6(1+t)^{-2},
\qquad
\|\rho\,\chi(H_h)e_h\|\le Ch^5.
$$

The actual physical clock satisfies \(T\rho^{-1}=O(1)\), so its initial error is also \(O(h^5)\). This bypasses the previous pointwise mixed-Heisenberg target by using the stronger static residual. The complete physical core-residence integral remains in the channel-clock identity; no \(T_KW^*\) graph bound or full-core matching estimate follows yet.

Derivation: [static terminal position](../work/binary-static-terminal-position.md).

## Incoming and outgoing flux gain

For the actual thin-section return, put
\(M=EUE\), \(N=EUF\), \(E^2+F^2=I\), and
\(\mathscr R=(I-M)^{-1}\).
The accepted estimate is \(\|\mathscr R\|\le CL\), with
\(L\asymp\log(r^2/h)\). Complete flux conservation now gives

$$
MM^*+NN^*=E^2\le I,
\qquad
(\mathscr RN)(\mathscr RN)^*
\le\mathscr R+\mathscr R^*-I,
$$

so genuine incoming flux is amplified by at most \(C\sqrt L\). The physical residual source still has factor \(CL\).

The wider input patch explicitly covers the retained patch and its actual inverse image. Its corresponding output patch uses the same stationary retained trace. Applying the reverse flux row gives the same \(\sqrt L\) estimate in terms of the complete discarded outgoing flux, without assuming discarded-channel recurrence. All 44 section variables, Clifford components, branch interfaces, and graph-domain source terms remain.

For an occupied-shape input separated from an inner occupied output, the feeding norm improves further to

$$
\|\Pi_0\mathscr RNJ_{\rm occ}\|
\le CL^{3/2}(r^2+h/r^2)+O((h/r^2)^N L^2)
=o(1)
$$

at \(r=\epsilon h^{1/6}\). This uses one-return commutators and the exact inverse identity. Genuine stable-normal entry can still have order-one feeding. The complete remaining outgoing flux must therefore be controlled at the squared-estimate scale \(L^{-1}\); a selected rest face alone does not suffice.

Derivation: [incoming flux gain](../work/spectator-incoming-flux-gain.md).

## Mesoscopic selected-return barrier

A reweighted strict cone now contains the complete bounded selected outgoing face, including its stable and middle perpendicular components. Along the actual full normal flow,

$$
\dot q_\rho\ge2\sigma\Omega q_\rho+\delta_\rho|\zeta_b|^2.
$$

Occupied invariant drift is \(O(|y|^2)\). Together these estimates force selected outgoing trajectories to reach
\(R_h=\eta/\sqrt{\log(1/h)}\) before leaving the certified occupied neighborhood, in time comparable to \(\log(R_h/r)\). They cannot reach a fixed negative selected incoming cone before that exit. This locates any such recycling beyond every fixed multiple of the original radius \(r=\epsilon h^{1/6}\).

A bounded monotone cone observable has an actual full-operator commutator lower bound \(-C h/r^2\). Its compatible Poisson/Green section current gives, for an explicitly covered retained excursion of duration \(T_h\le C\log(1/h)\),

$$
\|\Pi_-\mathcal T_h\Pi_+\|
\le C\sqrt{(h/r^2)(1+T_h)}
=O\!\left(h^{1/3}\sqrt{\log(1/h)}\right).
$$

This uses bounded local pieces and one fixed observable. The inhomogeneous estimate retains every lateral localization source with coefficient \(C\sqrt{1+T_h}/h\). Only a feedback term with an established factorization through this excursion becomes perturbative after the return inverse.

A separate actual full-normal action estimate is
\(|\dot I|\le C(d_{\rm occ}r^2+r^4)\).
Under the explicit alignment hypothesis \(d_{\rm occ}\le Dr^2\), inward passage across a fixed tetrahedral action annulus requires time at least \(cr^{-2}\). A selected outgoing trajectory completing such a passage must start with perpendicular amplitude at most \(Cr e^{-c/r^2}\). An exact invariant family with a nonzero selected perpendicular pair realizes the alignment condition.

Finally, an exact full metaplectic compression bound permits arbitrary complementary occupation and entanglement. For the eighteen selected pairs and a selected cutoff \(N_{\rm sel}\le M\), a variational transfer with selected expansion \(ce^{\beta T}\) satisfies

$$
\|P_MUP_M\|
\le e^{1/2}(4M/c)^9e^{-9\beta T}.
$$

Its actual reference application is restricted to trajectories with \(b=p_b=0\) staying in the certified region. It is not a replacement of the nonlinear quantum transfer.

Independent rest input, the incoming corner with logarithmic weight \(O(1/L)\), and recycling from beyond \(R_h\) remain. None of these estimates establishes unrestricted normal-spectrum absence.

Derivation: [mesoscopic localization](../work/spectator-mesoscopic-incoming-localization.md), [quantum cone barrier](../work/spectator-mesoscopic-quantum-cone-barrier.md), [rest-action bottleneck](../work/spectator-rest-action-bottleneck.md), and [metaplectic compression](../work/spectator-selected-metaplectic-compression.md).

## Critical phase derivative

The centered endpoint angle is now proved to be an oriented coordinate on the actual energy surface at fixed speed and frozen-metric action. The regular gain root obeys

$$
q\,\partial_q\psi_0=-\frac{G_0}{\partial_\psi G_M},
$$

which is uniformly bounded. Its possibly large speed derivative therefore does not multiply the endpoint action micromotion. At fixed sufficiently large \(M\), and then large gap index \(n\),

$$
\partial_\phi Z=1+O(M^{-1}+n^{-1})>0,
\qquad
\partial_\beta Z=O(n^{-1}+M\widehat\kappa_n).
$$

The same conclusion holds with corrected radial momentum
\(p=s-3euu'/(3e^2+2w^2)\) fixed. In the Weber model, a frozen metric and explicit WKB endpoint rotation yield a tail transfer \(I+O(M^{-3})\) and speed derivative \(O(M^{-1})\), giving a uniformly regular root-center chart.

For the actual coupled critical crossing, the corrected radial equation removes the apparent factor \(n\) in the child-phase derivative. With the original input speed, physical action, and transverse direction fixed, the normalized output transverse and action-gain derivatives are \(O_M(n^{-1})+\operatorname{poly}_M(n)\kappa_n\); the physical hitting-time derivative has the same bound. The output child angle retains derivative \(1+o(1)\).

These statements include the actual endpoint and hitting-time corrections.

A new Fourier–Schur construction gives an exact determinant-one positive frozen metric. The reduced denominator's unique zero lies inside the actual open spectral gap, and the resonant forcing remains exponentially small. At physical distance \(h\) from that gap,

$$
\|\partial_\theta^j\partial_{e,a}^{\,r}(G-I)\|
\le Cn^{-2}+P(n)e^{-\beta n}h^{-(r+1)},
\qquad \beta<\pi.
$$

At \(h=\kappa_n^{3/4}\) and \(3\pi/4<\beta<\pi\), every fixed-order phase derivative is small. Parameter derivatives retain the displayed inverse-detuning loss.

On a central stable interval with fixed positive detuning, an exact canonical completion includes the child-angle and radial corrections. Two quadratic normal-form steps leave all quartic secondary resonances in the controlled remainder. For the actual coupled section map, with \(\sigma=p/(2v)\), \(\iota=I/v^2\), \(\psi=(n+1)B-\phi\), and \(D_v=\operatorname{diag}(1,1,v,v)\), the weighted \(C^1\) error from its explicit integrable limit is

$$
\|D_v(F_n-F_{0,n})\|_\infty+
\|D_v(DF_n-DF_{0,n})D_v^{-1}\|_\infty
\le C_\delta n^{-1}+P_\delta(n)v.
$$

The actual action twist \(v\,\partial_\iota\psi_{\rm out}\) is strictly positive on the stated compact speed-margin rectangle. All section displacements are included.

The shrinking endpoint tail retains the exact dispersion and actual child clock. An explicit three-term radial correction cancels its principal oscillations and gives a small normalized \(C^0\) remainder. The mixed derivative of the coupled oscillatory transfer remains open: a direct absolute estimate is only \(O(1)\), while a proposed oscillatory integration needs a noncircular variation bound. The central result therefore does not establish the full stable flight or an infinite survivor.

Derivation: [endpoint coordinate](../work/anisotropic-critical-endpoint-coordinate.md), [critical child derivative](../work/anisotropic-critical-child-derivative.md), [frozen metric derivative](../work/anisotropic-frozen-metric-derivative.md), [critical bulk derivative](../work/anisotropic-critical-bulk-derivative.md), and [critical tail interface](../work/anisotropic-critical-tail-interface.md).

## Coupled source and coherent current

At an inherited SU(4) opening, the exact transformed source discrepancy preserves the positive kernel-weight gain. In the mixed coarse/massive graph spaces,

$$
z\in\mathscr X_0,\qquad
(\mathbb P-e+\Delta_\delta)z=0
\quad\Longrightarrow\quad
z\in\mathscr X_\alpha,\qquad 0<\alpha<\frac14.
$$

The full original amplitude, cross Grams, and finite border remain. Differential sources must keep their established energy-localized and regular off-energy placements.

Exact elimination of the complete selected massive block now improves the coarse discrepancy: geometric terms gain \(5/2\) weights, while varying the original order-two amplitude alone gives gain three. The massive inverse is proved gapped with the fixed core retained, then bootstrapped in weighted form spaces. Every linear amplitude is paired with a gain-one connection or another discrepancy. No derivative of the discrepancy, artificial child-complement gap, or replacement of the full-fast metric is used.

A single finite common-leaf angular comparator is now solved with an arbitrary constant-rank positive mass matrix and all coherent–massive couplings. Its critical selected inverse does not require a global kernel-bundle frame. This supplies the free matrix model, conditional on the actual full cross comparison. Independent pair substitutions on reused rows are insufficient: a new exact three-row example retains a nonzero correction even with positive scalar complete products.

Completing the original interface source gives the exact strict product reference
\(B=L_{\rm diag}+KK^*+JJ^*\). The whole-column physical identity is

$$
M_A(1+G_D R_BJ)
=M_J+A^*R_A\Omega R_BJ,
\qquad
\Omega=F-IKK^*.
$$

Every reflected Gram and source term stays in this identity. A local coherent column has no linear source amplitude in its compressed penalty; its remaining penalty is the square of the retained mismatch, with the genuine full-fast metric included.

The unremoved global term is now explicit. Even in the exactly matched common free model, the compressed product return and physical return differ by

$$
M-M_{\rm cmp}
=-\frac{\gamma}{2}\sum_j[w_j,[w_j,(T+\gamma-z)^{-1}]].
$$

At the opening its normalized dilation limit is the nonzero inverse-square term
\(\tfrac12\sum_j|\nabla w_j|^2\). It is therefore not a compact critical remainder. A parallel connection
\(\Gamma=[WW^*,d(WW^*)]\) gives a positive comparator whose coherent resolvent is exactly the free one, identifying what the physical synthesis must reproduce.

On the actual complete fine atlas, assembling \(\sum_pD_pw_p^2\) cancels the common partition current before estimation; the remaining section difference times the center derivative has gain \(5/2\). The unresolved requirement is to match that cancellation to the deep complete-child pieces and original Gram in one global selected realization. The existing complete-product radiation-free bootstrap can then be used without a new hypothesis that the full child is discrete.

Finally, transverse Agmon localization now applies directly to a distributional solution in \(\mathcal D_{-1+\alpha}\). It gives all polynomial weights on coercive collars, with exponential cutoff domains justified first. It does not improve longitudinal decay. A positive-speed exterior wave explicitly shows why that starting weight alone does not make the outer-current boundary term vanish.

Derivation: [kernel weight stability](../work/su4-kernel-weight-stability.md), [massive source Schur reduction](../work/su4-massive-source-schur.md), [finite angular interface](../work/su4-finite-angular-interface.md), [finite network source](../work/su4-finite-network-source.md), [complementary source return](../work/su4-complementary-source-return.md), [coherent connection counterterm](../work/su4-coherent-connection-counterterm.md), and [weighted transverse localization](../work/su4-weighted-transverse-localization.md).

## Actual known-image transport

The two geometric image bounds left in the all-rank relative-current problem are now proved on the actual filtered primitive images. Differentiated extraction kernels retain the true internal radius \(\ell\), including the deep-scale amplitude \(R^{-1}\ell^{-1/2}\). Anisotropic derivative estimates compensate that term in the normalized quadratic mismatch.

The coordinate connection retains both normalized endpoints, the exact half-density, the moving frame, and the displaced inner fast amplitude. The actual scalar phase is one on the full commuting locus, and invariance forces its full first derivative to vanish there, including degenerate joint eigenspaces. The curvature estimate consequently improves to

$$
|D\sigma|\le CR^{-3}\kappa(B).
$$

With the actual joint annular localization, the complete normalized connection obeys

$$
\sum_{R,\ell}R^3
\|U_j^*[d_j,U_j]\Theta_{R,\ell}V_j^*W_Lv\|^2
\le C(1+L)^{2M}\|v\|^2.
$$

Its homogeneous pairing therefore has an outer tail \(C(1+L)^M R_*^{-1/2}\). No derivative of an arbitrary homogeneous test vector is used.

The untouched-terminal complement is kept outside the normalized overlap identity. Its true child complement uses the inner charge gap; its physical ground part uses only the available second ground moment and the actual outer spectator Hardy inequality. This gives a polynomial relative bound for that block, without claiming an outer power tail for the ground contribution.

Derivation: [known-image extraction](../work/fixed-rank-known-image-extraction.md), [coordinate connection](../work/fixed-rank-coordinate-connection.md), and [refinement phase current](../work/fixed-rank-refinement-phase-current.md).

## Fixed-rank zero-energy resolvent

The remaining ground and filter interfaces are now assembled. Every intermediate ground projection stays grouped with its actual edge and total-energy filter. Scalar ground leakage uses the ancestor radius as an operator and pays its inverse by free-center Hardy. Non-scalar coordinate and frame errors use the actual finite ground kernels: both ground vectors and their raw-generator images are in \(H^1\). Moving spectator derivatives act only on the filtered known image.

Each first high-energy insertion stops at its own node. Its complete child remainder is compactified before the outside energy filters, using the new center cutoff, the actual extraction cone, finite charge propagation, and exact ground annihilation. The primitive family keeps the full spectator energy parameter. Its nonzero spectator commutator is controlled by operator-valued Fourier–Duhamel calculus with four parameter derivatives.

The finite ordered assembly gives actual physical approximants \(V_L\) of the low-energy charge remainder \(\mathfrak r_g\), with

$$
\|\Sigma^{-1}(\mathfrak r_g-V_L)\Sigma^{-1}\|
\le CL^{-\alpha},
\qquad
\|\Sigma^{-1}[A,V_L]\Sigma^{-1}\|
\le C(1+L)^M.
$$

Consequently the remainder has relative Hölder exponent \(\alpha/(M+\alpha)>0\), and the localized physical Hamiltonian current has relative Dini regularity. This closes the actual transport obligation left open in batch 065, without requiring an outer tail for a persistent complete child or for its ground block.

The existing mixed-generator and compact zero-Green estimates then apply. At every fixed rank, with \(P=1-\Pi_0(H)\), there is a fixed \(\delta>0\) such that

$$
\sup_{\substack{|\operatorname{Re}z|\le\delta\\0<|\operatorname{Im}z|\le1}}
\|\rho^{-1}P(H-z)^{-1}P\rho^{-1}\|<\infty.
$$

For every \(s>1\), there is also an approach-independent norm limit

$$
\rho^{-s}P(H-z)^{-1}P\rho^{-s}
\longrightarrow
(H^{-1/2}P\rho^{-s})^*(H^{-1/2}P\rho^{-s})
\quad(z\to0,\ \operatorname{Im}z\ne0).
$$

No norm limit at the critical weight \(s=1\), rank-uniform constant, high-energy bound, or positive inherited-threshold LAP is asserted.

Derivation: [ground-path transport](../work/fixed-rank-ground-path-transport.md), [ground coordinate transport](../work/fixed-rank-ground-coordinate-transport.md), [node insertion primitive](../work/fixed-rank-node-insertion-primitive.md), and [physical current regularity](../work/fixed-rank-physical-current-regularity.md).

## Continuing obligation

The most direct spectral tasks remain an evaluated physical finite-time certificate, a subcritical residual-moment trial with a quantified background constant, or full radiation injectivity on the actual stationary matching kernel. The new orbit dimension and angular trial reduce two finite parts of those tasks. Neither gives high-energy point-spectrum absence or a parent eigenvalue.

The fixed-rank zero-energy regularity problem is now closed at its stated scope. At positive inherited thresholds, the rank-four global coherent realization still has to match its deep complete children and original source Gram. In the normal problem, the mesoscopic selected barrier must be connected to all actual incoming data. In the scalar problem, the shrinking-tail mixed derivative must be closed before applying the infinite-strip criterion.

No current conclusion determines whether the original all-rank positive point spectrum is unbounded. The exploration goal remains active.

## Computation and provenance

The new calculations comprise the rank-three invariant count, four selective binary coefficient calculations, the planar scalar linearized spectrum, exact quartic and Yukawa Wick contractions, and enlarged finite residual optimizations with explicit rational trial records. The residual matrices use full Hamiltonian images. The exploratory optimizations are not global-optimum proofs. No unchanged numerical certificate was rerun.

All 61 changed artifacts passed scoped source checks: 40 Markdown documents, eight Python sources, five saved text outputs, six JSON records and two C++ sources. The checks cover new Markdown links, anchors, equation tags, display delimiters and braces, Python syntax, JSON parsing, and source whitespace. One new local anchor was repaired; two false delimiter warnings from matrix row spacing were resolved in the checker. Final summary edits are checked separately with every other artifact hash held fixed. These checks are not mathematical review. All delegated research for this batch has finished; the new deductions await independent review.

Research writes stayed within this unit and temporary locations. During context recovery, broad entry-only globs also read other research units' entry instructions; no other-unit research material was used or modified. Subsequent access was scoped to this unit. The AI forum was not used, and there was no partner unit. The two supplied papers retain their assigned input authority.
