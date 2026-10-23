# BFSS axial quantum return source

Date: 2026-10-23. Batch: 090. The [entry](../ENTRY.md) was reread fully. This note closes two source-incidence questions for the [certified corrected aperture](bfss-axial-corrected-aperture.md): the previously controlled shrinking normal source is separated from this fixed aperture, whereas a new nonzero source in the same exact physical symmetry sector can be prepared inside it. The companion [physical coefficient construction](bfss-axial-physical-source-incidence.md) supplies the new stabilizer and positive quantum Gram. No trajectory, old coefficient, or previous check is rerun. The deductions await independent review.

The distinction is essential. Same-sector admission supplies a new returning Poisson field; it does not continue or cancel the previously constructed terminal germ. The old controlled source misses this aperture by a fixed invariant distance. Its actual continuation remains unconstructed.

## Invariant separation

Write \(h\) for the original energy-one BFSS semiclassical parameter, denoted \(\hbar\) in the [finite BFSS normal-scale comparison](spectator-finite-bfss-normal-scale.md). The complete physical operator and spectral parameter are

$$
P_h=-\frac{h^2}{2}\Delta+V_4(X)+hV_F(X),\qquad
e_h=1+zh^{4/3},\qquad z\in[-Z,Z]\subset\mathbb R.
\tag{1}
$$

All 72 Cartesian bosonic coordinates and the complete Clifford module are retained. This is the positive-kinetic BFSS operator, not the indefinite homogeneous normal operator.

The compact breathing phase orbit \(\Sigma\), including its gauge and spatial saturation, obeys

$$
\mathcal R^2=\sum_I\operatorname{Tr}X_I^2
=6A^2q^2\le6A^2=2\sqrt3<3.464102,
\qquad A=3^{-1/4}.
\tag{2}
$$

For every exact launch in the new physical section aperture, the accepted interval root and central shear give

$$
\begin{aligned}
\mathcal R^2&=6r^2+s^2+b^2>3.4682522391047,\\
\mathcal R-\max_\Sigma\mathcal R
&>0.0011147001248>10^{-3}.
\end{aligned}
\tag{3}
$$

The [new arithmetic enclosure](bfss-axial-quantum-return-source.json), produced by the [source-placement script](bfss-axial-quantum-return-source.py), obtains (3) directly from the already certified launch intervals. It does not integrate the trajectory or reevaluate a launch coefficient. Matrix radius is invariant under every gauge/spatial symmetry and canonical conjugation. Consequently saturating either set by these symmetries cannot remove the separation. The \(N_{15}<10^{-400}\) thickening changes radius by less than \(10^{-400}/15\).

The previously controlled terminal class has normal scale

$$
L_{max}=o(h^{-2/15}),\qquad
\delta_h=h^{1/3}L_{max}=o(h^{1/5})\longrightarrow0.
\tag{4}
$$

Its exact finite equivariant graph and generating flows therefore place its physical wavefront support in a shrinking neighborhood of \(\Sigma\). More explicitly, on their fixed compact graph there is a finite constant \(C_{\rm gr}\) such that the configuration distance is at most \(C_{\rm gr}\delta_h\), after fixed profile padding. If

$$
C_{\rm gr}\delta_h<\frac1{2000},
\tag{5}
$$

that physical support has \(\mathcal R^2<3.466\), while the new launch is in \(\mathcal R^2>3.468\). Condition (5) holds eventually under (4). The source construction already has arbitrarily high finite-order separated-support control. Hence an invariant physical cutoff supported in \(\mathcal R^2>3.467\) annihilates the old controlled terminal germ to \(O(h^N)\), for any prescribed \(N\) after choosing the existing construction order sufficiently high. Its polynomial bulk and source normalizations do not change this conclusion.

Thus the old nonzero controlled germ is not contained in the new aperture. This assertion concerns the established shrinking class (4), not every hypothetical source outside that class. No explicit numerical threshold for (5) is claimed because the old finite graph's constant \(C_{\rm gr}\) was not enclosed.

Equivalently, reaching the fixed physical displacement \(\delta=1/16\) through the native normal scaling would require

$$
L=\frac1{16}h^{-1/3},\qquad
\frac{L}{h^{-2/15}}=\frac1{16}h^{-1/5}\longrightarrow\infty.
\tag{6}
$$

This leaves the established comparison window. Failure of that sufficient window alone would not prove a dynamical obstruction; the independent radius separation (2)–(5) proves the actual source nonincidence within the controlled class.

## A new physical source

Let \(z_0\) be the central exact energy-one launch of the corrected section map. The companion note proves that its phase stabilizer is the inherited lift of \(D_{3,\rm diag}\times SO(6)\), a subgroup of the old breathing stabilizer. The previously admitted nonzero coefficient \(F_\chi\) therefore remains an intertwiner for this new stabilizer, with gauge-trivial ordinary type \(\lambda_0=(6,6,6,0)\). It also proves exact conjugation sign minus: \(Cz_0=kz_0\) for a diagonal \(\pi/3\) rotation \(k\) already intertwining \(F_\chi\). No additional sign projection is made.

Its coherent-orbit integral \(A_h:V_{\lambda_0}\to L^2(\mathbb R^{72};\mathscr F)\) has the proved positive Gram

$$
A_h^*A_h=c_0h^{29/2}(I+O(h^{1/2})),\qquad c_0>0.
\tag{7}
$$

This closes the nonzero physical-source incidence: normalization does not divide by an unknown type-projection norm. The entire finite Clifford coefficient is retained. The old label \(\chi\) can be retained, as can its allowed sequence of \(h\)'s. It is not a new dynamical half-return or monodromy condition for this nonperiodic flight.

For the exact neighboring spectral energy, set

$$
z_e=(e^{1/4}X_0,e^{1/2}P_0),\qquad
H_{\rm bos}(z_e)=e,\qquad \mathcal O_e=Gz_e.
\tag{8}
$$

The stabilizer, coefficient restriction and conjugation argument are unchanged. Near \(e=1\), the accepted launch bounds \(|X_0|<1.863\), \(|P_0|<0.0062\) give

$$
N_{15}(z_e-z_0)<8|e-1|.
\tag{9}
$$

Choose the fixed phase padding \(\rho=10^{-402}\). Requiring

$$
8Zh^{4/3}<\rho/4
\tag{10}
$$

places the neighboring-energy center inside a strict interior fraction of the certified ambient radius \(10^{-400}\). The analytic full-matrix tube estimate was proved before imposing the exact classical constraints; it applies to every nearby initial phase point. It therefore also applies to this energy shift and to the small quantum fluctuations of the complete moment, rather than incorrectly imposing bosonic zero charge as a quantum equation.

An invariant source section through the center is

$$
\Sigma_e=\{H_{\rm bos}=e,\ \mathcal Q=\mathcal Q_e\},\qquad
\mathcal Q=\langle X,P\rangle,\quad
\mathcal Q_e=\langle e^{1/4}X_0,e^{1/2}P_0\rangle.
\tag{11}
$$

It has \(X_H\mathcal Q=6T-4e<-3.99\) on a sufficiently small fixed neighborhood of the chosen center. This is an invariant mixed-polarization section through the point of the exact physical aperture, not an additional condition on every point of the earlier four-dimensional box. The short local flow identifies it canonically with a section through that original launch. Its raw BFSS trace has 71 pairs, including 29 orbit pairs and 42 normal pairs with their actual stabilizer incidence. No pair count from the separate quartic normal operator is substituted.

## Quantitative source cutoff

Use \(N_{15}^2=225|\Delta X|^2+|\Delta P|^2\). Let \(a_\rho\) be a smooth scalar phase cutoff, equal to one when the \(N_{15}\) distance to \(\mathcal O_e\) is below \(\rho/2\), and zero when it is above \(\rho\). It can be made exactly \(G\)- and \(C\)-invariant by convolving the indicator of an intermediate invariant distance neighborhood with an invariant mollifier. This construction requires no smooth quotient of the zero-moment set. It gives derivative bounds \(|\partial^\alpha a_\rho|\le C_\alpha\rho^{-|\alpha|}\).

There is an explicit placement bound for the newly constructed coherent-orbit source. Quantize \(a_\rho\) by the positive anti-Wick cutoff \(B_{\rho,h}\). For a normalized coherent-orbit field \(v_h\) from (7),

$$
\boxed{
\|(I-B_{\rho,h})v_h\|^2
\le C_{\mathcal O}\,h^{-29/2}
\exp\!\left(-\frac{\rho^2}{3600h}\right),
}
\tag{12}
$$

for sufficiently small \(h\), uniformly on the fixed finite source representation and the neighboring energies in (10). One may take a fixed enlarged constant
\(C_{\mathcal O}>2^{73}\sup_e\operatorname{Vol}_{\rm ph}(\mathcal O_e)/(4\pi)^{29/2}\).

To obtain (12), use the exact coherent overlap and Cauchy–Schwarz in the normalized group integral. Outside the \(N_{15}\) tube of radius \(\rho/2\), every coherent center is at Euclidean phase distance at least \(\rho/30\). The 144-dimensional coherent Husimi Gaussian has radial tail at most \(2^{72}\exp[-\rho^2/(3600h)]\), by the exponential-moment bound for a gamma variable of shape 72. Divide only by the positive lower Gram \((c_0/2)h^{29/2}\) from (7). Finally, \(0\le B_{\rho,h}\le I\) gives \((I-B_{\rho,h})^2\le I-B_{\rho,h}\). The Clifford coefficient cancels from the ratio of the positive Gram constants; no scalar expectation of its transport is used.

For example, a sufficient explicit placement inequality for error at most \(h^N\) is

$$
\frac{\rho^2}{3600h}
\ge\left(2N+\frac{29}{2}\right)\log(1/h)+\log C_{\mathcal O}.
\tag{13}
$$

This exposes the very small quantum scale needed to use the conservative classical tube: \(h\) must be much smaller than \(\rho^2=10^{-804}\), with the displayed logarithmic padding. It is a source-placement bound, not a numerical bound on every higher transport coefficient. Those finite-order constants remain fixed constants of the chosen compact tube.

The equivariant noncharacteristic Cauchy trace of this localized field supplies a nonzero datum on (11). In an elliptic flow box the longitudinal coherent Gaussian contributes the usual positive \(h^{-1/4}\) trace factor; multiplying by \(h^{1/4}\) and the positive flux normalizer leaves a nonzero leading Gram. Normalize that finite Gram once. The section cutoff is chosen inside the same strict phase padding, so it preserves this lower bound for small \(h\). The resulting normalized datum \(a_h\) is an actual physical trace with exact gauge, ordinary-type and conjugation covariance. Complete body and normal orbital generators, including their order-\(h\) fermionic incidence, are retained as specified in the companion note.

## Complete finite Poisson field

The source-domain and nonzero-incidence hypotheses are now supplied for this newly chosen datum. Apply the already established compact equivariant finite Poisson construction to the actual operator (1) on the certified full BFSS tube. Its principal relation is the full hitting map to the inward radius-three section at energy \(e_h\). The strict source and return crossing factors, the compact flight below time 60, and the fixed padding give the required finite cover. This is an application to the admitted source above, not a new generic FIO theorem or a claim that the old normal source has arrived there.

Let \(K_h^{(N)}\) denote this Poisson field and \(M_h^{(N)}\) its complete flux-normalized return trace. For any prescribed finite order \(N\), the accepted construction gives

$$
\begin{aligned}
\|K_h^{(N)}a_h\|&\le C_\rho,\\
\|(P_h-e_h)K_h^{(N)}a_h\|_{\rm interior}
&\le C_{N,\rho}h^{N+1},\\
\|(M_h^{(N)})^*M_h^{(N)}a_h-a_h\|
&\le C_{N,\rho}h^N.
\end{aligned}
\tag{14}
$$

All constants concern this fixed compact neighborhood and may be very large. No numeric uniform onset for (14) is inferred solely from (13). The eikonal uses \(e_h\). In Cartesian Clifford trivialization the leading matrix amplitude is the actual time-ordered operator \(\Gamma(t)=\mathcal T\exp[-i\int_0^t V_F(X(s))\,ds]\), with the inherited representation connection included after any moving-frame change. It may mix the entire Clifford fiber. There is no projection back to \(F_\chi\), no scalar Clifford replacement, and no assumption that the initial coefficient range is a reducing subspace.

For any selected output contraction \(E_{\rm sel}\), retain \(E_{\rm rest}=(I-E_{\rm sel}^*E_{\rm sel})^{1/2}\). The complete return obeys

$$
\|E_{\rm sel}M_h^{(N)}a_h\|^2
+\|E_{\rm rest}M_h^{(N)}a_h\|^2
=1+O_{N,\rho}(h^N).
\tag{15}
$$

An input contraction has its separate input-discard term. Other independent incoming ports of a larger matching problem are not set to zero by (15). If the selected observation is the old shrinking breathing-core extractor, it is separated from this radius-three return, so its term is \(O(h^N)\) for arbitrarily high chosen order. The complementary term then retains the returning norm. Thus even this new complete radius-three field is not an occupied-core reinjection.

## Physical domain and endpoint source

Choose entrance and terminal Hamilton-time collars of width \(\tau=10^{-3}\). The entrance lies in a short backward extension of the initial source section. The accepted initial bounds, energy conservation and \(|F(X)|\le2\sqrt{2E}|X|\) give, throughout \(|t|\le\tau\),

$$
|X|<1.865,\qquad |P|<0.0116,\qquad
3.4681<|X|^2<3.4684.
\tag{16}
$$

The new arithmetic check supplies the margins in (16). Nearby source points and the neighboring-energy shifts are far smaller than those margins. The return collar may be placed in \(2.99<|X|<3.01\). Both sides of the actual certified return bracket have time margins greater than \(0.02\), obtained from its endpoint radius margins and the energy speed bound. Hence this terminal collar lies within the already controlled flight.

Use smooth transported endpoint cutoffs, and a fixed invariant configuration cutoff equal to one on \(|X|\le5\) and zero on \(|X|\ge6\). The latter boundary is separated from the entire tube, so its differential error is of arbitrarily high chosen order. Proper realization gives an actual field \(u_h\in C_c^\infty(\mathbb R^{72};\mathscr F)\) in the same physical sector, with the exact source decomposition

$$
(P_h-e_h)u_h=f_{{\rm ent},h}+f_{{\rm ret},h}+r_{N,h},
\quad
\|f_{{\rm ent},h}\|+\|f_{{\rm ret},h}\|
\le C_\rho h\tau^{-1/2},\quad
\|r_{N,h}\|\le C_{N,\rho}h^{N+1}.
\tag{17}
$$

The two true endpoint sources can be localized in the disjoint configuration collars in (16) and near radius three, with the separated errors assigned to \(r_{N,h}\). They are not absorbed into the interior remainder. Their Green pairings carry the corresponding full positive entrance/return trace Grams. In particular the terminal commutator has pairing magnitude \(h(1+O(h^N))\); since its collar field has norm at most \(C\sqrt\tau\), its source norm is bounded below by \(c_\rho h\tau^{-1/2}\). The complete Hermitian Clifford transport cancels from this scalar cutoff-current identity without being discarded from the solution.

Thus a compact truncation of the newly admitted returning field still has a nonzero endpoint current. Under the exact BFSS dilation \(E=h^{-4/3}\), this source has original-energy size of order \(h^{-1/3}\), rather than a vanishing quasimode residual. A continuation must cancel its actual complete germ to remove it.

## Scope

The new incidence result is two-sided and concrete. A nonzero exact-sector source can be placed directly on the fixed corrected aperture and continued by the complete finite quantum Poisson construction, with explicit phase padding, a quantitative preparation estimate, physical compact support and retained endpoint/rest output. The previously controlled shrinking source cannot be that datum: its invariant radius support is separated from the aperture, and the new radius-three output is also separated from the old incoming-core extractor.

No transport from the old terminal germ to this aperture, no occupied-core return, no cancellation of the original unmatched source, and no spectral conclusion has been established. Choosing a new source with the same intertwiner does not supply those missing identifications.
