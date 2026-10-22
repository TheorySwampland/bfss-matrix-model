# Spectator planar finite quantum map

Date: 2026-10-22. Batch: 077. Status: the actual nonlinear planar side-to-Cartesian finite map has a full forty-four-pair quantum transfer with a uniform homogeneous-scale source estimate, physical flux normalization, and an explicit residual and endpoint-current budget. The unit [ENTRY](../ENTRY.md) was read fully for this batch.

The new geometric input is the frozen [finite canonical map](spectator-planar-finite-canonical-map.md). The finite local quantum construction is already available in [tetrahedral quantum section](spectator-tetrahedral-quantum-section.md), equations (8), (10)–(18), and in the covered bridge estimate (15) of [forced lateral flux](spectator-planar-forced-lateral-flux.md). Those results are inputs, not new generic FIO theorems here. The new application follows the actual nonlinear planar side, passes its radial turn, and ends at its Cartesian port; its parameter is \(h/R^3\), rather than the \(h/r^2\) of the earlier [thin annular return](spectator-thin-section-quantum-return.md). No earlier certificate or calculation is rerun.

## Branch and operator

Use the complete forty-five-dimensional quartic normal operator on its inherited finite coefficient space \(\mathscr E\):

$$
P_{h,\zeta}
=-\frac{h^2}{2}\operatorname{div}(G\nabla)
+V_4(q)+hF(q)-\zeta h^{4/3},
\qquad
F(q)=\mathcal F_1(s)+\mathcal F_r(b),
\qquad \zeta\in\mathbb R.
\tag{1}
$$

The actual indefinite matrix \(G\), quartic potential, full Hermitian Clifford coefficient, and inherited symmetry identifications are those of the input notes. No instantaneous Clifford eigenspace is selected. All estimates below are local estimates for this actual quartic operator and restrict to its minimal graph domain without choosing a self-adjoint completion at infinity.

At normalized radius one, choose one compactly contained transverse source patch on the actual positive nonlinear unstable side. An outgoing radial patch is an alternative source, related by a short finite transfer; it is not imposed simultaneously as a second section equation. The canonical-map note supplies a compact finite flow tube to the selected crossing of

$$
\Sigma_{\mathrm{ret}}^E
=\{\langle c,p_c\rangle=0,\ H=E\}
\quad\text{near the reference endpoint }c=0,\ p_c\ne0.
\tag{2}
$$

This crossing is the later Cartesian event, not the earlier zero of \(\langle c,p_c\rangle\) at the radial maximum. The source and target are transverse on common sufficiently small normalized neighborhoods. Their fixed-energy sections each have dimension 88. The hitting times lie in a fixed interval \([T_-,T_+]\), and the full flow and section derivatives have the compact-segment bounds proved in the canonical-map note. These facts persist on a small real energy interval \(|E|<E_0\).

The target in (2) is \(K\)-invariant. On an orientation chart it can be connected by a short local flow to
\(r=\langle e,c\rangle=0\), with \(p_r>0\). Its trace variables are
\(Y=(s,c_\perp,a,b)\in\mathbb R^{44}\), and

$$
H=-\frac\mu2p_r^2+H_{\mathrm{tan}}(r,Y,\eta),
\qquad
p_r=\sqrt{\frac2\mu(H_{\mathrm{tan}}-E)},
\qquad X_Hr=-\mu p_r<0.
\tag{3}
$$

The six components \(c_\perp\) are free section coordinates. Requiring all of \(c=0\) would destroy this open section. The short chart transfer is included in every operator below; the invariant port (2) remains the geometric endpoint.

## Exact dilation

Let \(\mathcal S_R\) be the unitary bulk dilation from normalized to physical configuration space,

$$
(\mathcal S_Rv)(q)=R^{-45/2}v(q/R),
\qquad \varepsilon=\frac h{R^3}.
\tag{4}
$$

Quartic and linear homogeneity give the exact operator identity

$$
\boxed{
R^{-4}\mathcal S_R^*P_{h,\zeta}\mathcal S_R
=P_{\varepsilon,\zeta}
=-\frac{\varepsilon^2}{2}\operatorname{div}(G\nabla)
+V_4+\varepsilon F-\zeta\varepsilon^{4/3}.
}
\tag{5}
$$

In particular, \(h^{4/3}/R^4=\varepsilon^{4/3}\). The normalized canonical relation is the actual map at energy

$$
E_\varepsilon=\zeta\varepsilon^{4/3}.
\tag{6}
$$

This shift is retained in the eikonal and the local normal root. Dropping it would generally create a phase error of order \(\varepsilon^{1/3}\), incompatible with an arbitrary prescribed symbolic precision. For \(|\zeta|\le Z\) and sufficiently small \(\varepsilon\), (6) lies in the common energy interval of the finite tube. All constants below are uniform in this range and in \(R\); they may depend on the selected normalized branch and its compact inner and outer patches.

## Normalized finite operator

Fix an integer \(N\ge1\). The inherited finite-bridge construction, applied to the full tube above, gives a transfer
\(\mathcal M_{\varepsilon,\zeta}^{(N)}\) between its positive-flux trace spaces. On a compact inner source patch and its complete corresponding target patch,

$$
\boxed{
\begin{aligned}
\|(\mathcal M_{\varepsilon,\zeta}^{(N)})^*
\mathcal M_{\varepsilon,\zeta}^{(N)}-I\|
&\le C_N\varepsilon^N,\\
\|\mathcal M_{\varepsilon,\zeta}^{(N)}
(\mathcal M_{\varepsilon,\zeta}^{(N)})^*-I\|
&\le C_N\varepsilon^N.
\end{aligned}}
\tag{7}
$$

These identities are microlocal identities on the specified patches; extending the cut-off map by zero does not make it a global unitary on unrelated section data. Its canonical relation is the complete forty-four-pair hitting map at (6). No tangent pair is removed.

Here is the finite operator construction and its budget. The principal vector field is nonzero throughout the selected segment: a solution of the smooth autonomous Hamilton equation cannot reach a stationary point at a finite time unless it was stationary already. A finite cover therefore gives real-principal-type canonical flow boxes, including at the radial turn. In each box use the inherited symmetric factorization, with orientation chosen along the flow,

$$
P_{\varepsilon,\zeta}
=B_\varepsilon^*
(\varepsilon D_t-A_{\varepsilon,E_\varepsilon}(t))B_\varepsilon
+\varepsilon^{N+1}\mathcal R_{N,\varepsilon}.
\tag{8}
$$

This is an identity between nested compact phase cutoffs after its canonical conjugation. The elliptic factors and their inverses are uniformly bounded there, \(A_{\varepsilon,E}(t)\) has a bounded self-adjoint compact extension, and \(\mathcal R_{N,\varepsilon}\) is uniformly bounded on \(L^2\). The finite coefficient recursion divides only by the scalar crossing factor bounded away from zero in that box. Smoothness on the compact tube gives the required finite symbol seminorms uniformly in \(E\). If a higher symbolic order is needed for a chosen operator-norm bound, solve that finite number of additional transport equations before using (8).

The leading matrix equation in Hamilton time is

$$
\frac{d\Gamma}{dt}=-iF(q(t))\Gamma,
\qquad \Gamma(0)=I,
\qquad \Gamma(t)^*\Gamma(t)=I.
\tag{9}
$$

Its inherited representation connection is included when a moving frame is used. After separating the scalar half-density, every further amplitude coefficient solves the corresponding inhomogeneous transport equation. Variation of constants writes it as the same full matrix propagator times the integral of its already determined forcing. The bounded flight time and compact coefficient bounds control each such integral. Thus finitely many amplitude equations give an \(L^2\)-operator Poisson residual \(O(\varepsilon^{N+1})\), not merely a formal leading phase.

At a configuration caustic, use a mixed position-momentum phase chart and retain its Fourier and Maslov transition. Only finitely many such charts are needed. Their matching errors are included at the same finite order. Neither \(|c|\) nor \(r\) is used as a propagation coordinate across the radial maximum. The full nonlinear eikonal is retained; a quadratic approximation along the entire excursion is not used.

The exact homogeneous evolution of the compact self-adjoint first-order model in (8) is unitary. If its forced equation is
\((\varepsilon D_t-A)w=f\), Duhamel gives

$$
\|w(t_1)-U(t_1,t_0)w(t_0)\|
\le\frac{\sqrt{t_1-t_0}}{\varepsilon}
\|f\|_{L^2_tL^2_Y}.
\tag{10}
$$

Finite composition proves the following actual graph estimate. Let \(a_{i,\varepsilon}(v)\) and \(a_{f,\varepsilon}(v)\) be the compactly localized positive-flux traces on the selected branch. Then

$$
\boxed{
\|a_{f,\varepsilon}(v)
-\mathcal M_{\varepsilon,\zeta}^{(N)}a_{i,\varepsilon}(v)\|
\le C\varepsilon^{-1}\mathfrak f_\varepsilon(v)
+C_N\varepsilon^N\|v\|.
}
\tag{11}
$$

Here \(\mathfrak f_\varepsilon\) is the sum of the actual residual norms tested in the finite padded flow boxes. For a completely covered transported tube,
\(\mathfrak f_\varepsilon(v)\le C\|P_{\varepsilon,\zeta}v\|\), with the separated-support errors placed in the displayed remainder. An independently imposed, nontransported cutoff contributes its true term
\(\|[P_{\varepsilon,\zeta},B]v\|\) to \(\mathfrak f_\varepsilon\). An uncovered incoming branch contributes its actual incoming datum. Neither term is an arbitrary-order remainder.

The \(\varepsilon^{N+1}\) factorization remainder in (8), after the single \(\varepsilon^{-1}\) in (10), gives the stated \(\varepsilon^N\|v\|\) budget. The same equation defines the traces continuously in the localized graph norm; it does not assume an unregularized restriction of every domain vector to a hypersurface. Starting on the compact smooth inherited core and taking its graph closure proves (11) on the minimal domain. The bounded first-order extension is a local comparison device, not a global realization of the indefinite quartic operator.

## Physical flux normalization

For a flow cutoff \(\chi_R=\mathcal S_R\chi\mathcal S_R^*\), (5) gives the exact commutator scaling

$$
\mathcal S_R^*\frac ih[P_{h,\zeta},\chi_R]\mathcal S_R
=R\frac i\varepsilon[P_{\varepsilon,\zeta},\chi].
\tag{12}
$$

Thus physical flux is \(R\) times normalized flux. In the Cartesian chart, orient the target by decreasing \(r\). Its positive trace factor has principal symbol

$$
(\mu p_r)^{1/2},\qquad p_r>0.
\tag{13}
$$

Under the dilation \(p_r=R^2P_r\), this factor contributes \(R\). Together with the bulk density \(R^{-45/2}\) and the section density of forty-four coordinates, it gives exactly the square-root factor in (12).

Let \(\mathcal V_{j,R}\) be the unitary identification of normalized and dilated section half-densities. In a configuration section it is
\((\mathcal V_{j,R}a)(Y)=R^{-22}a(Y/R)\); in a mixed chart it is the corresponding unitary canonical identification. Choose the finite-order trace normalizers compatibly with dilation. Then

$$
a_{j,h,R}(\mathcal S_Rv)
=\sqrt R\,\mathcal V_{j,R}a_{j,\varepsilon}(v),
\qquad
\mathcal U_{h,R,\zeta}^{(N)}
=\mathcal V_{f,R}\mathcal M_{\varepsilon,\zeta}^{(N)}
\mathcal V_{i,R}^*.
\tag{14}
$$

The transfer therefore obeys (7) with the same \(C_N\varepsilon^N\) error in the physical positive-flux norms. For the actual complete physical source budget \(\mathfrak F_{h,R}(u)\), obtained by dilating the tested residuals and any true untransported cutoff sources, (11) becomes

$$
\boxed{
\|a_{f,h,R}(u)
-\mathcal U_{h,R,\zeta}^{(N)}a_{i,h,R}(u)\|
\le\frac C{h\sqrt R}\mathfrak F_{h,R}(u)
+C_N\sqrt R\,\varepsilon^N\|u\|.
}
\tag{15}
$$

For the completely covered transported tube one can take
\(\mathfrak F_{h,R}(u)\le C\|P_{h,\zeta}u\|\). A genuine extra cutoff adds its commutator norm to this budget. The coefficient in (15) follows from
\(\sqrt R\,\varepsilon^{-1}R^{-4}=1/(h\sqrt R)\). If normalized flux is used instead, the raw physical residual coefficient is \(1/(hR)\); these two conventions must not be mixed.

For \(R\ge1\), \(\|u_h\|=O(1)\), and \(\|P_{h,\zeta}u_h\|=o(h^{4/3})\), the covered-source contribution is \(o(h^{1/3}R^{-1/2})\). Taking \(N=1\) already makes the displayed symbolic error \(O(hR^{-5/2})\). Extra interface sources retain their own size; this estimate does not set them to zero.

## Poisson and current budget

Let \(\mathcal K_{\varepsilon,\zeta}^{(N)}\) be the finite Poisson extension over the normalized interior tube, with one unit of normalized entrance flux. The construction above gives

$$
\|\mathcal K_{\varepsilon,\zeta}^{(N)}a\|\le C\|a\|,
\qquad
\|P_{\varepsilon,\zeta}
\mathcal K_{\varepsilon,\zeta}^{(N)}a\|_{\mathrm{interior}}
\le C_N\varepsilon^{N+1}\|a\|.
\tag{16}
$$

The physical unit-flux extension is

$$
\mathcal K_{h,R,\zeta}^{(N)}
=R^{-1/2}\mathcal S_R
\mathcal K_{\varepsilon,\zeta}^{(N)}\mathcal V_{i,R}^*.
\tag{17}
$$

Equations (5), (12), and (16) give the explicit budget

$$
\boxed{
\begin{aligned}
\|\mathcal K_{h,R,\zeta}^{(N)}a\|
&\le CR^{-1/2}\|a\|,\\
\|P_{h,\zeta}\mathcal K_{h,R,\zeta}^{(N)}a\|_{\mathrm{interior}}
&\le C_N R^{7/2}\varepsilon^{N+1}\|a\|,\\
\|[P_{h,\zeta},\chi_{j,R}]
\mathcal K_{h,R,\zeta}^{(N)}a\|
&\le Ch\sqrt R\,\|a\|.
\end{aligned}}
\tag{18}
$$

The final line is the complete smooth endpoint commutator on a fixed normalized collar. It includes the chart realization and the full matrix coefficient. Its size is not absorbed into the interior residual. For example, \(N=2\) gives interior residual
\(O(h^3R^{-11/2})\|a\|\), or
\(O(h^{5/3}R^{-11/2})\|a\|\) after division by the spectral scale \(h^{4/3}\). The retained endpoint current after that division has size \(O(h^{-1/3}\sqrt R)\|a\|\).

Cutting the Poisson wave off at its two ends therefore produces the exact source identity

$$
P_{h,\zeta}(\chi_R\mathcal K_{h,R,\zeta}^{(N)}a)
=[P_{h,\zeta},\chi_R]\mathcal K_{h,R,\zeta}^{(N)}a
+\chi_R P_{h,\zeta}\mathcal K_{h,R,\zeta}^{(N)}a.
\tag{19}
$$

Both entrance and return currents remain in the first term, with their actual signs. A small interior residual alone does not produce a global approximate eigenvector.

The Clifford scale is also exact. Along the dilated ray \(q_R(t)=Rq_1(Rt)\),
\(F(q_R(t))\,dt=F(q_1(\tau))\,d\tau\), \(\tau=Rt\). Hence the full time-ordered matrix in (9) is unchanged by dilation, as are its Hermitian norm bounds. This identity agrees with the \(\varepsilon F\) term in (5); it does not replace that matrix by a scalar phase.

## Rest port and physical sector

The map quantizes one actual covered side cap and its full finite image. It does not capture every outgoing lateral datum. All other side caps, incoming branches and endpoint data remain in the complementary port of any assembled exterior problem.

Even inside the finite image, a selected target observation must retain its loss. Let \(E_{\mathrm{ret}}\) be an arbitrary contraction on the target trace space and put
\(E_{\mathrm{rest}}=(I-E_{\mathrm{ret}}^*E_{\mathrm{ret}})^{1/2}\). For an admissible datum \(a\) in the inner source patch, (7) gives

$$
\boxed{
\|E_{\mathrm{ret}}\mathcal U_{h,R,\zeta}^{(N)}a\|^2
+\|E_{\mathrm{rest}}\mathcal U_{h,R,\zeta}^{(N)}a\|^2
=\|a\|^2+O_N(\varepsilon^N)\|a\|^2.
}
\tag{20}
$$

An additional input contraction has the separate input-discard term of the exact compression identity in the tetrahedral section note. The full Hermitian Clifford transport supplies no positive dissipation term. No lower bound on the selected return component follows after dropping the rest component.

The construction can be made on a finite compact-symmetry atlas and restricted to the image of actual inherited equivariant local solutions. The invariant source and port, their finite transport, and the flux form preserve those identifications. Orientation remains a phase variable; no global orientation slice or smooth quotient of the singular zero-moment set is asserted. In particular, the estimate does not assume that every abstract Clifford vector is an admissible physical trace at the symmetric reference ray.

The endpoint has a uniform normalized separation from the occupied invariant manifold. The canonical-map note gives \(|p_c|/R^2\ge c_*>0\) on a sufficiently small target patch, whereas the occupied manifold has \(c=p_c=b=p_b=0\). This keeps the target root uniformly non-glancing and identifies the return as a nonoccupied Cartesian port. An occupied trace at \(p_r=0\) does not belong to the root chart (3). No projection onto that glancing trace, occupied reinjection, later crossing, or repeated quantum itinerary is supplied here.

The estimates are uniform for the dilated finite segments of the exact quartic normal operator. They do not extend the original BFSS normal approximation uniformly to arbitrary large normal coordinates. The completed input is the finite operator (14), its actual source estimate (15), the residual and retained-current budget (18), and the rest-port identity (20).
