# Spectator planar logarithmic quantum itinerary

Date: 2026-10-23. Batch: 080. Status: an actual nonzero physical class propagated through a growing finite number of four-port cycles, with its original minimal-domain graph source. The unit [ENTRY](../ENTRY.md) was read fully. Inputs are the accepted [oscillatory channel](spectator-planar-oscillatory-channel.md), [full finite normal map](spectator-planar-oscillatory-normal-map.md), the new [occupied block](spectator-planar-oscillatory-occupied-block.md) and [perpendicular block](spectator-planar-oscillatory-perpendicular-block.md), the accepted [physical coefficient construction](squeezed-quantum-core.md#fixed-type-section-and-half-return), and the established [finite quantum map](spectator-planar-finite-quantum-map.md) and [Cartesian collar source](spectator-planar-cartesian-matching-source.md). No normal multiplier classification or new numerical run is used here.

There is a nonzero physical initial class that follows the actual oscillatory itinerary through \(N\asymp\log(1/\varepsilon_0)\) cycles. Its full scalar and Clifford propagation can be compared to a physical Gaussian/metaplectic reference with a vanishing error. The corresponding compact physical field belongs directly to the original minimal domain. After bulk normalization, every internal and small discarded-rest source is \(o(h^{4/3})\). The actual entrance and terminal currents remain; the terminal cut makes the total residual much larger than \(h^{4/3}\).

This is a growing finite quantum itinerary, not an infinite aperture theorem. It does not require either a contracting or an expanding normal multiplier, and it does not replace either endpoint by an assumed continuation.

## Actual scale and operator

Write \(P_{h,\zeta}\) for the actual full quartic normal operator with real energy shift \(h^{4/3}\zeta\), for \(\zeta\) in a fixed compact interval. It retains all forty-five configuration variables, the complete inherited Clifford fiber, and the original physical covariance and domain.

Start at the already reached axial port with direction \(\eta_0\in I\). Every cycle in this note consists of four actual subsequent cubic returns. Thus

$$
\eta_j=g^{2j}(\eta_0),\qquad
B_j=A(\eta_j)A(g\eta_j),\qquad
R_{j+1}=B_jR_j,
$$

$$
9<B_j<16,\qquad
\varepsilon_j=\frac{h}{R_j^3},\qquad
\varepsilon_j\le\varepsilon_0\,9^{-3j}.
\tag{1}
$$

The initial scale satisfies \(R_0\ge1\), and \(\varepsilon_0\to0\). The reflected two-port scalar convention is not used as a quantum symmetry.

The central normalized four-port flights form a compact smooth family, with bounded duration and transverse events. The full finite hitting maps, their physical trace charts, and their matrix coefficients consequently have uniform bounds on a sufficiently small fixed neighborhood of this family. This is a finite-flight neighborhood; its infinite forward invariance is not assumed.

Choose a constant \(K\ge2\) that bounds the full balanced linearized transfer, its within-cycle versions, and the fixed chart identifications. More concretely, if \(M\) bounds the required derivatives of the actual Hamiltonian, Clifford coefficient, and charts on this compact neighborhood, and \(T_4\) bounds the normalized duration, one may enlarge

$$
K\ge 2C_{\rm chart}\,16^{3/2}\exp(CMT_4)
\tag{2}
$$

once to cover the normal and orbital moment estimates below. Its finiteness follows from this actual compact family. No spectral-radius bound is substituted for it, and no numerical value for \(K\) is claimed.

Set

$$
L=\log\frac1{\varepsilon_0},\qquad
c=\frac1{24(1+\log K+\log16)},\qquad
N=\lfloor cL\rfloor.
\tag{3}
$$

In particular \(N\to\infty\). The initial quantum class is fixed for this entire \(N\)-cycle propagation; a new independent packet is not chosen at each port.

## Nonzero physical initial class

At an axial port the phase orbit of the compact physical \(SO(3)\) action is a three-dimensional isotropic manifold \(\mathcal O\simeq SO(3)/D_3\), with the inherited covering identifications. Its zero moment is the reason for isotropy. An equivariant symplectic neighborhood of this orbit in the eighty-eight-dimensional section has a cotangent orbit part and an eighty-two-dimensional symplectic normal fiber.

The physical polarization can be described explicitly. Under \(D_3\), the occupied configuration representations are

$$
s_5=A_1\oplus2E,\qquad
a_3=A_2\oplus E,\qquad
c_7=A_1\oplus2A_2\oplus2E.
\tag{4}
$$

The Cartesian energy section removes the planar \(c\) pair of type \(A_1\). The orbit tangent has type \(A_2\oplus E\). Its axis-rotation \(A_2\) direction is a momentum direction at this port; an equivariant partial Fourier interchange on the corresponding sine-cubic pair places it in the orbit-base polarization. The other orbit directions are straightened equivariantly. The resulting normal configuration fiber is

$$
\mathcal V_q=
\underbrace{A_1\oplus2A_2\oplus4E}_{11\ {m occupied}}
\ \oplus\
\underbrace{\mathbb R^6\otimes(A_1\oplus E\oplus E)}_{30\ {m perpendicular}}.
\tag{5}
$$

Its forty-one configurations, together with the three orbit variables, are the full forty-four trace configurations. The conjugate orbit momenta remain as actual covariant derivatives. They are not removed from the quantum equation.

The new perpendicular calculation makes the residual moment particularly explicit. In color-first coordinates \(Y,\Pi\in\mathbb R^{5\times6}\), its quadratic equations are

$$
\dot Y=\frac12\Pi,\qquad
\dot\Pi=-2\operatorname{diag}(K_0,K_1,K_1,K_2,K_2)Y,
$$

$$
\begin{aligned}
K_0&=\kappa x^2-\frac65\mu^2z^2,\\
K_1&=\left(\frac16+\frac{3\kappa}{8}\right)x^2-\frac35\mu^2z^2,\\
K_2&=\frac23x^2+\frac65\mu^2z^2,
\end{aligned}
\qquad
J_6=Y^T\Pi-\Pi^TY.
\tag{6}
$$

The three scalar phase blocks have multiplicities \(6,12,12\). Their identical action on the six spatial copies preserves \(J_6\) exactly. Their two color \(E\) representations are equivalent as abstract \(D_3\) representations; the absence of mixing in (6) follows from the actual Hessian, not from that representation equivalence.

Choose an invariant positive inner product on (5), and put a normalized isotropic coherent Gaussian in its forty-one coordinates. More generally, its perpendicular factor can be

$$
\exp\!\left[-\frac1{2\varepsilon_0}
\sum_{m=0}^2\gamma_m\|Y_m\|_F^2\right],
\qquad \operatorname{Re}\gamma_m>0.
\tag{7}
$$

It is invariant under \(SO(6)\times D_3\), and every bosonic residual \(SO(6)\) moment generator annihilates it. Equation (6) preserves this invariant Gaussian form under quadratic metaplectic propagation. No smooth quotient of the singular zero-moment cone is invoked.

The accepted coefficient construction supplies an explicit nonzero element

$$
F_\chi\in
\operatorname{Hom}_{\operatorname{Spin}(3)_{\rm diag}\times\operatorname{Spin}(6)}
\bigl(V_{\lambda_0},\mathscr F_{C=-1}\bigr),
\qquad F_\chi\ne0.
\tag{8}
$$

Restrict this intertwiner to the axial stabilizer, tensor it with the invariant normal Gaussian, and induce over the compact phase orbit. The coefficient is an intertwiner in the complete inherited fiber; it is not a chosen trivial Clifford vector or an eigenspace of the fermion transport. Its norm is nonzero by the actual Schur identity

$$
\int\|U_{\mathscr F}(g)F_\chi D_{\lambda_0}(g)^{-1}v\|^2\,dg
=\frac{\operatorname{Tr}(F_\chi^*F_\chi)}{\dim V_{\lambda_0}}\|v\|^2.
\tag{9}
$$

The integral in (9) is the original compact-group reconstruction integral. In the residual normal section the coefficient has its inherited Hilbert–Schmidt fiber norm; in particular \(\|F_\chi\|_{\rm HS}>0\). The invariant normal profile and the equivariant half-density transfer preserve this positivity. If a required finite conjugation or half-return identification moves the source cap to another phase cap, include its actual symmetry copies with the prescribed character. Disjoint copies give a nonzero sign sum. If the cap is stabilized, the coefficient and invariant Gaussian already supply that character. No unproved two-port reflection on the quantum operator is used.

Applying the proper equivariant phase-orbit FIO and fixed configuration/phase cutoffs gives an actual physical incoming trace. One may take its coefficient class \(\mathscr C\) to be just the span of this nonzero prepared seed; a finite family is allowed after retaining its positive Gram. After constant normalization of the seed and microlocally unitary normalization of the FIO, that Gram is \(I+O(\varepsilon_0^M)\) for every prescribed fixed order \(M\). Its positive square root gives an isometric nonzero inclusion \(\iota_h\) and an initial vector

$$
a_0=\iota_hv,\qquad v\in\mathscr C,\qquad \|v\|=1,\qquad \|a_0\|=1.
\tag{10}
$$

There is no group-projection denominator whose nonvanishing is assumed. All estimates below are uniform on this fixed finite coefficient class.

## Full propagation and physical moment

Let \(\mathcal U_j\) be the actual finite physical four-port map, including all its matrix transport, half-density, phase, and complete side/rest output. Use a proper cutoff equal to one on a fixed smaller full neighborhood of the central outgoing port. Continue that retained datum into the next four-port piece, and retain the complementary output as a genuine rest amplitude.

Let \(g_j\) denote the reference obtained by the full quadratic normal propagation, the exact central Clifford transport, and the scalar center phase. The metaplectic lift follows the actual finite path; none of its signs or rotations is reset between cycles. The three orientation variables are the induced coefficient section over the compact orbit, rather than additional scalar Gaussian variables.

In body coordinates, a covariant angular momentum contains the finite source and Clifford generators and the normal orbital generator. The latter is quadratic in normal position and momentum. Its action remains in the equation. After the physical covariance is imposed, its contributions to the Taylor estimate occur in the same cubic and quartic moment terms as the other normal variables. This preserves the full physical constraint rather than replacing the orbital momentum by a finite matrix.

For every fixed order \(r\), the dimensionless normal/orbital moments of the quadratic reference satisfy

$$
\|Z^r g_j\|\le C_rK^{r(j+1)}.
\tag{11}
$$

Here a physical normalized normal variable is \(\sqrt{\varepsilon_j}Z\). The estimate follows from the linear metaplectic moment transformation and the bound (2); fixed coefficient and orbit derivatives are included. The constants \(C_r\) may depend on \(r\), while \(K\) is fixed. Arbitrarily high fixed orders control the proper-cutoff tails; orders three and four suffice for the nonlinear propagation error.

On one actual compact flow box, Taylor expansion around the central orbit and Duhamel's formula give the error

$$
\delta_j\le C\left[
\sqrt{\varepsilon_j}\,K^{3(j+1)}
+\varepsilon_jK^{4(j+1)}
+\sqrt{\varepsilon_j}\,K^{j+1}
\right]
+\text{proper-cutoff tail}.
\tag{12}
$$

The first two terms are the scalar cubic and quartic remainders after division by \(\varepsilon_j\). The third includes the variation of the full Clifford and subprincipal matrix. The original polynomial operator has no missing higher scalar Taylor term; smooth chart and factorization remainders have the corresponding bounded Taylor estimates on the same neighborhood. The finite Poisson construction can be taken to any fixed symbolic order.

The real spectral shift rescales to \(\zeta\varepsilon_j^{4/3}\). Its first-order center phase, of size \(\varepsilon_j^{1/3}\), is included in the reference. Its remaining linear fluctuation is bounded by
\(C\varepsilon_j^{5/6}K^{j+1}\), which is smaller than the last term in (12). Thus the result is uniform on the stated real energy window, not only at zero spectral parameter.

Summing the actual finite-map discrepancy and using their flux bounds gives, uniformly for \(m\le N\),

$$
\boxed{
\|a_m-g_m\|\le e_N,
\qquad
e_N=C L\left[
\varepsilon_0^{1/2-3c\log K}
+\varepsilon_0^{1-4c\log K}
\right].
}
\tag{13}
$$

This intentionally discards the favorable geometric decrease of \(\varepsilon_j\), so it needs no computed normal multiplier. From (3),

$$
3c\log K<\frac18,
\qquad
\frac12-c\log K>\frac{11}{24}.
\tag{14}
$$

The normalized Gaussian width through the entire itinerary is at most
\(C\sqrt{\varepsilon_0}K^N\le C\varepsilon_0^{11/24}\). Consequently it stays inside the original fixed full neighborhood. The high moment estimates (11) make every proper-cap tail smaller than any prescribed power, including the fixed inverse powers occurring in a source operator. Equation (12) is therefore applied only where its actual Taylor bounds hold.

In particular \(e_N\to0\), and one may bound it by \(C\varepsilon_0^\delta\) for any fixed \(\delta<3/8\). The actual terminal norm obeys

$$
\|a_N\|\ge1-e_N-o(1).
\tag{15}
$$

The norm of every discarded rest component is bounded by the same accumulated discrepancy, together with its proper-cap tail. These are complete physical outputs. They are included as collar sources below; they are not treated as absorbed flux. The nonlinear actual field, rather than just its quadratic reference, remains exactly in the inherited physical sector because each map and cutoff is equivariant.

## Original graph reconstruction

Glue the retained actual Poisson pieces through their genuine common germs. Use smooth proper configuration cutoffs, including one entrance cutoff and one terminal cutoff. Put every discarded rest component and every small genuine germ discrepancy into the actual source. This produces a smooth compact physical field \(U_h\), so

$$
U_h\in C^\infty_{c,\rm phys}
\subset D(P_{\min}).
\tag{16}
$$

There is no endpoint domain completion in this finite construction. All forty-five original coordinates and the full Clifford fiber are still present in \(U_h\).

The actual Poisson scaling gives a bulk bound \(C R_j^{-1/2}\|a_j\|\) on the \(j\)-th piece. The normalized flight family has \(|q|\asymp R_j\), so the geometric scales give proper bounded overlap. An initial interior subcollar carries the nonzero unit flux and gives the matching lower bound. Hence

$$
\boxed{\quad
c_0R_0^{-1/2}\le\|U_h\|\le C_0R_0^{-1/2}.
\quad}
\tag{17}
$$

Write its actual source as

$$
P_{h,\zeta}U_h
=S_{\rm in}a_0+S_{\rm end}a_N+F_{\rm int}.
\tag{18}
$$

The operators \(S_{\rm in}\) and \(S_{\rm end}\) are the genuine compact collar currents. The remaining term retains every internal parametrix error and every small rest/matching source. The established unit-flux collar identity gives the weight \(h\sqrt{R_j}\) for a germ mismatch at scale \(R_j\). Since

$$
\sum_{j=0}^N R_j\le\frac98R_N,
\tag{19}
$$

proper bounded overlap and (13) imply

$$
\|F_{\rm int}\|
\le Ch\sqrt{R_N}\,e_N
+C_Mh\sqrt{R_0}\,\varepsilon_0^M,
\qquad M\ge1.
\tag{20}
$$

The last term is the high-order actual Poisson remainder. Its geometric sum is dominated by the first scale. This estimate does not replace an arbitrary rest source by a small one: the small rest amplitudes here have been proved small for the specific nonzero class (10) by the actual propagation estimate.

Normalize \(\widehat U_h=U_h/\|U_h\|\). Equations (1), (3), (13), and (17) give

$$
\frac{\|F_{\rm int}\|}{h^{4/3}\|U_h\|}
\le CL\left[\varepsilon_0^{\alpha_1}
+\varepsilon_0^{\alpha_2}\right]
+C_M\varepsilon_0^{M-1/3},
$$

$$
\begin{aligned}
\alpha_1&=\frac16-c\left(3\log K+\frac12\log16\right)\ge\frac1{24},\\
\alpha_2&=\frac23-c\left(4\log K+\frac12\log16\right)\ge\frac12.
\end{aligned}
\tag{21}
$$

Thus all these internal sources are \(o(h^{4/3})\) after unit bulk normalization. This conclusion uses the physical current weight, not merely an unweighted small trace error.

## Endpoint current and necessary continuation

The entrance and terminal terms in (18) are not part of (21). On their actual nonzero cutoff collars the unit-flux current Gram gives

$$
\|S_{\rm in}a_0\|\asymp h\sqrt{R_0},\qquad
\|S_{\rm end}a_N\|\asymp h\sqrt{R_N}.
\tag{22}
$$

A proper phase localization at the terminal collar isolates its nonzero current from the entrance and the other pieces. The accepted collar lower bound applies to its complete physical amplitude, without a Clifford projection. Together with (15) and (21), it proves

$$
\boxed{
\|P_{h,\zeta}\widehat U_h\|\asymp h\sqrt{R_0R_N}.
}
\tag{23}
$$

In particular its ratio to \(h^{4/3}\) is bounded above and below, respectively, by constant multiples of

$$
\varepsilon_0^{-1/3}16^{N/2}
\qquad\text{and}\qquad
\varepsilon_0^{-1/3}9^{N/2}.
\tag{24}
$$

The ratio diverges. The growing finite physical field is therefore not a quasimode at the target scale. Its internal propagation error is small, while its actual endpoint current is large.

Replacing either cut requires an actual incoming or outgoing continuation with the same physical Poisson germ. Let \(D_{\rm in}\) and \(D_{\rm end}\) be the genuine mismatch amplitudes for the already bulk-normalized field. To retain an \(o(h^{4/3})\) source on these separated collars, their exact current estimate requires

$$
R_0\|D_{\rm in}\|^2+R_N\|D_{\rm end}\|^2
=o(h^{2/3}).
\tag{25}
$$

In the original unit-flux coordinates \(d_i=\|U_h\|D_i\), this is equivalently

$$
\|d_{\rm in}\|=o(\varepsilon_0^{1/3}),\qquad
\|d_{\rm end}\|=
o\!\left(\varepsilon_0^{1/3}\sqrt{\frac{R_0}{R_N}}\right).
\tag{26}
$$

Exact continuation makes the corresponding mismatch zero even when the common amplitude is large. The finite itinerary supplies neither continuation. In particular, increasing the number of accurately propagated cycles does not improve the unmatched terminal source.

## Matching scope

The original global matching operator remains

$$
\mathcal G_\lambda=
\begin{pmatrix}Q_{\rm internal,\lambda}\\ I-\mathcal W_\lambda T_\lambda\end{pmatrix}.
\tag{27}
$$

The first row is the established internal completion consistency. The new construction is an actual finite physical channel and a quantitative source budget for its two ends. To turn it into information about (27), one still has to identify its launch component in the actual matching input and construct or observe the complete continuations required in (25). An additional exterior range condition must not be renamed \(Q_{\rm internal,\lambda}\).

The previously established sufficient global budget is
\(h^{1/3}L_h/\alpha_h=O(1)\) for a lower bound
\(\|\mathcal G_\lambda y\|\ge\alpha_h\|y\|\), with all exterior sources retained. Equation (21) pays for the internal approximation in this one new physical class. Equations (22)–(26) show exactly what it does not pay for. The construction produces neither a near-kernel nor a positive lower bound for the complete global row.

The result uses the actual constrained representation, actual full finite maps, and actual original-variable collar sources for a return count tending to infinity. It makes no assertion about one fixed positive quantum aperture surviving every cycle, the maximal/minimal domain of an infinite tail, or uniform validity of the original BFSS normal approximation at arbitrarily large normal coordinates. Those questions still require new full dynamics and continuation information.
