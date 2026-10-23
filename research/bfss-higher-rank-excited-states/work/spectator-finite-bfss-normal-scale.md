# Spectator finite BFSS normal scale

Date: 2026-10-23. Batch: 083. Status: a uniform growing-profile transfer from the homogeneous quartic normal operator to the actual physical SU(3) BFSS operator, and persistence of the finite terminal current in an explicit growing-radius window. The unit [ENTRY](../ENTRY.md) was reread fully. The accepted [weighted quartic operator](weighted-quartic-core-operator.md), [squeezed physical transfer](squeezed-quantum-core.md), and [finite physical itinerary](spectator-planar-logarithmic-quantum-itinerary.md) are inputs. The new [fifth-weight symmetry and charge calculation](core-weight-five-charge-incidence.md) supplies the scalar parity and exact fixed-type Noether statements used below. No quartic coefficient, normal-cocycle certificate, or infinite-aperture calculation is repeated.

There are two different small parameters. The original core semiclassical parameter is denoted \(\hbar\). The Planck parameter in a quartic normal annulus of absolute radius \(L\) is \(L^{-3}\). The corresponding small physical normal displacement in core coordinates is \(\delta=\hbar^{1/3}L\). Keeping this distinction gives an actual finite-scale comparison rather than identifying the indefinite normal operator with the global positive-kinetic BFSS Hamiltonian.

On the fixed physical sector, the new comparison remainder is bounded by \(C(\delta^6+\hbar\delta^2+\hbar^2)\). In particular, a realized finite oscillatory chain retains its actual terminal-current lower bound in BFSS whenever its final normal radius satisfies \(L_{\max}=o(\hbar^{-2/15})\). This is a sufficient controlled window. No sixth-order coefficient establishing an optimal radius or a regularization mechanism is computed here.

## Core and normal scale

The exact BFSS core dilation is

$$
E=\hbar^{-4/3},
\qquad
E^{-1}H_3\simeq P_\hbar
=-\frac{\hbar^2}{2}\Delta+V_4+\hbar V_F.
\tag{1}
$$

The compact group-saturated breathing phase orbit lies at principal energy one. Use the fixed gauge-singlet ordinary type \(\lambda_0=(6,6,6,0)\), conjugation sign minus, and one of the inherited nonzero half-return sectors already constructed. The allowed \(\hbar\)'s follow the accepted fast action/Maslov quantization sequence.

Put

$$
\varepsilon=\hbar^{1/3},
\qquad
Q=\varepsilon y,
\qquad
P_Q=\varepsilon^2D_y.
\tag{2}
$$

Here \(Q,P_Q\) are the actual canonical slow coordinates after the exact cubic gauge, while \(y,D_y\) are the coordinates of the complete Planck-one normal operator \(\mathcal K_4\). For normal data microlocalized where

$$
|y|\le CL,
\qquad |D_y|\le CL^2,
\qquad L\ge1,
\tag{3}
$$

the core sizes are

$$
|Q|\lesssim\delta,
\qquad |P_Q|\lesssim\delta^2,
\qquad
\delta=\varepsilon L,
\qquad
\frac{\hbar}{\delta^3}=L^{-3}.
\tag{4}
$$

The geometric normal chart requires \(\delta\ll1\). This condition alone does not make the operator error small at the original-energy or quantum-current scale.

For comparison with the earlier notation \(P_{h,z}\) for the homogeneous normal operator, if its native Planck parameter is \(h\) and its local homogeneous radius is \(R\), then

$$
L=h^{-1/3}R,
\qquad
\delta=\hbar^{1/3}h^{-1/3}R.
\tag{5}
$$

Thus \(h\) in that normal model is not the core parameter \(\hbar\) in (1).

## Exact charge placement

The complete bosonic Noether generator is related to the total physical generator by

$$
J_a^{\rm bos}=J_a^{\rm tot}-\hbar S_a^{\rm F}.
\tag{6}
$$

The gauge total generator vanishes on the physical space, the total Spin(9) type is fixed, and the full fermion module is finite dimensional. Consequently

$$
\sum_a\|J_a^{\rm bos}u\|^2
\le C_{\lambda_0,\mathscr F}\hbar^2\|u\|^2
\tag{7}
$$

on this sector. Passing to body components uses an orthogonal adjoint matrix and preserves the bound. The exact equivariant FIO and invariant unitary gauges preserve the same identity.

The local covariant moment contains normal orbital \(QP_Q\) terms. Those terms cannot individually be replaced by a fixed matrix or discarded. Their combination with the body derivative and representation connection is precisely the physical moment in (6). Applying (7) to that complete combination is different from estimating each local summand by \(O(\delta^3)\).

The charge cell has a genuine fifth-weight term. In the notation of the companion note its full charge contribution is

$$
-\frac{\mu}{2A^2}
(\ell-d(Q))^{\mathsf T}G^{-1}(\ell-d(Q)),
\tag{8}
$$

and its term linear in the complete physical broken charge is

$$
\frac{\mu}{A^2}\ell^{\mathsf T}G^{-1}d(Q).
\tag{9}
$$

The quadratic map \(d(Q)\) is not zero. Thus no generic fifth-order scalar cancellation is being claimed after arbitrary angular momenta are introduced. On the actual fixed sector, however, (7) makes (9) an \(O(\hbar\delta^2)\) operator. Ordering its bounded coefficient past the moment gives another \(\hbar\)-weighted quadratic term, retained at the same size. This argument keeps the full angular, gauge, and Clifford incidence.

The purely normal scalar averaged terms of weight five, with no fast or group momentum and no factor \(\hbar\), vanish by the companion parity calculation. Matrix terms \(\hbar Q^2\) and \(\hbar P_Q\) need not vanish and are retained. A fast-momentum term such as \(\tau Q^2\) can also be retained: on the leading fast-kernel coefficient, right-ordering \(\tau=\hbar D_t\) either annihilates that coefficient or produces a \(\hbar Q^2\) commutator. No unproved smallness of an independent fast derivative is required.

## Periodic unitary averaging on a growing profile

The earlier fixed-profile proof uses the correction \(\phi+\varepsilon w(t)\), where \(D_tw=-(K_4(t)-\mathcal K_4)\phi\). On a profile at scale \(L\), its norm can be as large as \(\varepsilon L^4\). Expanding that correction is therefore not uniform in the growing range needed here.

Use exact periodic unitaries instead. After the accepted scalar cubic phase and full orbit Clifford transport, the weighted symbol begins with \(\tau\) and the complete time-periodic weight-four operator. Choose the zero-mean scalar weight-four generating symbol \(G_4(t)\), together with the Hermitian matrix generator \(\hbar G_1^{\rm F}(t,Q)\), that solve the weight-four homological equation. Their average is the already computed complete \(\mathcal K_4\), including its charge cell and full linear Clifford coefficient. The generators respect the inherited compact action, conjugation, and half-return identification.

After fixed proper outer cutoffs, their Weyl realizations are selfadjoint. Use

$$
W_{4,\hbar}(t)
=\exp\left[\frac{i}{\hbar}
\operatorname{Op}_\hbar^w
\bigl(G_4(t)+\hbar G_1^{\rm F}(t,Q)\bigr)\right].
\tag{10}
$$

The exponent need not be small. This is an exact unitary, not a first-order expansion. Its scalar canonical flow is nevertheless near the identity on the anisotropic box (4): a weight-four generator changes \(Q\) by \(O(\delta^2)\) and \(P_Q\) by \(O(\delta^3)\) in one unit of generating time. Thus it preserves a fixed enlargement of that box when \(\delta\) is small. The matrix factor has generator of size \(O(\delta)\) after division by \(\hbar\), and retains the full fiber.

The conjugation is controlled by differentiating the exact unitary in its generating time. A scalar Poisson bracket reduces weighted degree by three. Accordingly, after the weight-four homological cancellation, the extra brackets of two weight-four terms start at weight five. Matrix commutators of the two \(\hbar\)-linear terms also start at weight five. The integral Duhamel formula for these commutators, over a bounded generating interval, gives the corresponding weighted symbol remainder; it does not require the norm of \(G_4/\hbar\) to tend to zero. Higher Moyal terms have the same weighted bookkeeping, with their explicit powers of \(\hbar\) retained.

The purely normal scalar weight-five remainder has zero time average. Choose its zero-mean primitive \(G_5(t)\) and apply a second exact scalar unitary

$$
W_{5,\hbar}(t)
=\exp\left[\frac{i}{\hbar}
\operatorname{Op}_\hbar^w G_5(t)\right].
\tag{11}
$$

Its generating flow changes \(Q,P_Q\) by \(O(\delta^3),O(\delta^4)\). Its brackets with weight-four terms start at weight six. The scalar symmetry-preserving normal gauge and zero-mean primitive ensure that (11) has the same physical covariance and half-return gluing. The matrix and charge terms of weight five remain; they are estimated using (7), not declared zero.

This is a finite construction. The smooth compact graph, finite generating flows, and bounded generating-time intervals give uniform coefficient bounds on a fixed neighborhood of the isotropic base. The action/Maslov line and fast sequence are unchanged, since the new generators are periodic with the inherited half-return covariance. No long-time physical evolution is used in this averaging step.

After right-ordering fast and complete angular momenta, the resulting remainder on a leading fast-kernel, fixed-sector coefficient has the form

$$
\text{pure normal weighted order at least six}
+\hbar\,\text{normal weighted order at least two}
+\hbar^2\,\text{bounded coefficient}.
\tag{12}
$$

The second term includes the actual surviving matrix, gauge, connection, and ordering terms. A right-ordered group momentum is bounded by (7); a right-ordered fast momentum annihilates the leading fast-kernel coefficient. Their commutators are included in (12). Thus this form is an operator statement on the actual sector, not a scalar restriction to the axial ray.

## Uniform operator estimate

Let \(B_L\) be any of the proper native phase localizers used by the finite itinerary, with support (3), a fixed enlarged support, and the previously declared amplitude padding. Its normal moment bounds are

$$
\|y^\alpha D_y^\beta B_L\|
\le C_{\alpha\beta}L^{|\alpha|+2|\beta|}.
\tag{13}
$$

They follow from the rescaled compact symbol calculus at native parameter \(L^{-3}\). The shrinking padding belongs to the symbol class with exponent \(1/8<1/2\); it changes the required finite symbolic order but not the displayed powers. No derivative norm of the freely varying input vector occurs in (13).

Weighted Taylor factorization of (12), followed by (13), gives

$$
\boxed{
\|\mathcal R_\hbar B_L\|
\le C\left(\delta^6+\hbar\delta^2+\hbar^2\right),
\qquad \delta=\hbar^{1/3}L\le\delta_*.
}
\tag{14}
$$

For clarity, place the normal monomials on the right in each fixed compact chart. Their commutators insert \(\hbar\), of weight three, and preserve the weighted estimate. Complete angular generators are right-ordered before (7) is applied. Fast-momentum commutators are included as described above. The smooth coefficient operators are uniformly bounded after anisotropic rescaling, whose effective parameter is \(\hbar/\delta^3=L^{-3}\le1\). A sufficiently high ordinary Taylor remainder has the same bound by Hadamard factorization. The compact base uses finitely many charts.

The original graph-FIO error is \(O(\hbar^2)\) in bounded operator norm before application to the profile. Exact unitary factors do not enlarge that error. The fixed physical compact cutoff is chosen equal to one around the compact breathing orbit. When \(\delta\to0\), its discarded phase support is separated from every localizer above, so its differential cutoff error is arbitrarily small after choosing the finite symbol order sufficiently high. This keeps the original smooth compact physical domain.

Write \(J_\hbar\) for the resulting full physical transfer, including (2), the exact cubic gauge, (10)–(11), the full orbit matrix transport, and the equivariant graph FIO. It is asymptotically isometric on these localized profiles. For real bounded \(z\),

$$
\begin{aligned}
&(P_\hbar-1-\hbar^{4/3}z)J_\hbar\phi_L\\
&\qquad=\hbar^{4/3}J_\hbar
(\mathcal K_4-z)\phi_L+\mathcal E_\hbar\phi_L,
\end{aligned}
\tag{15}
$$

with

$$
\boxed{
\hbar^{-4/3}\|\mathcal E_\hbar\phi_L\|
\le C\left(
\varepsilon^2L^6+\varepsilon L^2+\varepsilon^2
\right)\|\phi_L\|.
}
\tag{16}
$$

The same leading transfer acts on the complete normal source in (15). Its norm is controlled by the microlocal isometry, not by an independent projection estimate. Equation (16) improves the formerly profile-dependent error to an explicit radius estimate. For one normalized annular profile a sufficient original-energy vanishing-error window is

$$
L=o(\hbar^{-1/9}).
\tag{17}
$$

No optimality is asserted: the first omitted sixth-weight scalar coefficient on the oscillatory ray has not been evaluated.

## Finite oscillatory chain

Return to Planck-one normal coordinates. Let the actual finite chain have scales

$$
L_{j+1}=B_jL_j,
\qquad 9<B_j<16,
\qquad 0\le j<N,
\qquad L_N=L_{\max}.
\tag{18}
$$

Choose \(L_0\) sufficiently large for the admitted physical aperture. It may be fixed while \(\hbar\to0\). The accepted construction gives pieces with bounded flux, bulk norm \(O(L_j^{-1/2})\), complete internal source budgets, and true finite entrance and terminal collars. Their proper cover has bounded overlap. It may be either one outgoing chain or the finite outgoing/incoming sum from [bidirectional endpoint form](spectator-planar-bidirectional-endpoint-form.md).

Let \(\Phi_N\) denote the compact normal field before bulk normalization. Its norm is comparable to \(L_0^{-1/2}\) times the fixed coefficient norm. Summing (16) on its actual pieces gives the original-energy comparison error

$$
\boxed{
\hbar^{-4/3}\|\mathcal E_\hbar\Phi_N\|
\le C\left(
\varepsilon^2L_N^{11/2}
+\varepsilon L_N^{3/2}
+\varepsilon^2L_0^{-1/2}
\right)\|v\|.
}
\tag{19}
$$

For example, the first term is the geometric sum of \(\varepsilon^2L_j^6\) times the actual unit-flux bulk factor \(L_j^{-1/2}\). The \(\hbar^2\) graph error instead sums to a constant times the total bulk norm. This distinction is why the chain bound differs from a worst-radius operator norm applied to the entire field.

After bulk normalization, (19) becomes

$$
C\left(
\varepsilon^2\sqrt{L_0}L_N^{11/2}
+\varepsilon\sqrt{L_0}L_N^{3/2}
+\varepsilon^2
\right).
\tag{20}
$$

With fixed \(L_0\), a sufficient window for this complete original-energy comparison error to vanish is

$$
L_N=o(\hbar^{-4/33}).
\tag{21}
$$

The normal source already has its actual late-collar lower bound \(c\sqrt{L_N}\|v\|\), or \(c\sqrt{L_0L_N}\) after bulk normalization. The terminal Gram is positive for both directions, even when their signed self currents cancel. Dividing (19) by that actual source scale gives the relative error

$$
C\left(
\varepsilon^2L_N^5
+\varepsilon L_N
+\frac{\varepsilon^2}{\sqrt{L_0L_N}}
\right).
\tag{22}
$$

Consequently the full BFSS transfer preserves the terminal-current lower bound whenever

$$
\boxed{L_N=o(\hbar^{-2/15}).}
\tag{23}
$$

In this window \(\delta_N=\hbar^{1/3}L_N=o(\hbar^{1/5})\), so the entire chain lies in a shrinking neighborhood of the original compact breathing phase orbit. The physical core cutoff and all angular and gauge identifications therefore remain valid. The transferred normalized actual BFSS vector obeys

$$
\boxed{
\|(H_3-E-z)\widetilde\Phi_{\hbar,N}\|
\ge c\sqrt{L_0L_N}
}
\tag{24}
$$

after decreasing \(\hbar\) and retaining the prescribed finite-order internal source errors. Equivalently its core-scaled residual is at least \(c\hbar^{4/3}\sqrt{L_0L_N}\). The estimate applies to these actual truncated physical chain classes; it is not a lower bound for every vector in the original Hilbert space.

The finite canonical image of the normal terminal port is an actual BFSS source port. It remains in the core neighborhood rather than automatically entering a distant regular breakup channel. A genuine continuation there may cancel its complete germ. In its absence, the small normal-form correction cannot cancel the current in the range (23).

The object transferred here is a stationary finite Poisson reconstruction and its complete differential source. No operator-norm comparison of the full BFSS time evolution over the accumulated physical flight time is asserted. The finite source statement follows directly from (15)–(22).

Since the amplitudes grow geometrically, a power choice \(L_N\asymp\hbar^{-\beta}\) with \(0<\beta<2/15\) allows a number of genuine four-port cycles proportional to \(\log(1/\hbar)\), after the fixed entrance scale is selected. The result therefore covers a growing finite physical itinerary with an explicit BFSS comparison. It does not carry the normal model to its infinite endpoint.

## Comparison window and limitation

The three sufficient windows answer different questions:

| Controlled quantity | Normal radius, with fixed initial scale |
| --- | --- |
| Original-energy error on one normalized annular profile | \(L=o(\hbar^{-1/9})\) |
| Original-energy error on the complete unit-bulk finite chain | \(L_N=o(\hbar^{-4/33})\) |
| Relative error against its actual terminal differential source | \(L_N=o(\hbar^{-2/15})\) |

The larger geometric chart condition \(L\ll\hbar^{-1/3}\) proves none of these quantum estimates by itself. Conversely, failure of a sufficient inequality above does not prove that the actual dynamics changes there. A sixth-weight coefficient, a higher normal form, or an actual continuation could improve the comparison.

The nonzero charge term (9) shows why all fifth-weight effects cannot be erased by scalar parity. Its suppression is an exact fixed-type Noether statement, with orbital incidence retained. The sixth-weight scalar remainder is the leading bound at large normal radius, but its sign and value on the oscillatory ray remain uncomputed. No first omitted term has therefore been shown to regularize the scalar normal escape.

The infinite quartic endpoint obstruction from batches 081–082 does not transfer to BFSS infinity. The present result stops at finite normal scale, in the original smooth compact physical domain, and identifies a true finite source that an actual matching construction must fill. It establishes no embedded eigenvalue, global spectral exclusion, or all-rank conclusion. The new deductions await independent review.
