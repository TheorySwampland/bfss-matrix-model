# Stationary contact selected history

Date: 2026-10-14. Batch: 042. Status: competing-history and selected coefficient bounds for the complete local contact cluster. The bounds are for the fixed smooth stationary Poisson source described below, not the former normal-energy envelope. The scalar propagation through the focus and the complete endpoint graph comparison are proved in [the retained passage calculation](stationary-contact-retained-passage.md). The derivation awaits independent review. The unit [ENTRY](../ENTRY.md) was read in full. No unchanged finite-fiber calculation was repeated.

## Source and interaction

Use the complete retained cluster and positive-flux normal equation of [the actual stationary Poisson construction](stationary-contact-poisson-map.md). Its two principal parts are

$$
\mathcal Q=P_{002}\oplus T_{111}\oplus D_{220},
\qquad
\mathcal E=A_{400}\oplus B_{040}.
\tag{1}
$$

Both triangle orientations and every Clifford decoration are retained. The source is a fixed smooth compact transverse profile \(g(R,C)\) multiplying the exact aspect-adapted dark map

$$
J_{R,C,\omega}:\mathcal E_P\longrightarrow T,
\qquad
L_{P\oplus D,\omega}(R,C)J_{R,C,\omega}=0,
\tag{2}
$$

with the ordinary type \(\Lambda=(6,6,6,0)\), the physical conjugation sign \(-1\), and the angular/Weyl lift in [the stationary flowbox](stationary-contact-flowbox.md). Tangential semiclassical momenta on the principal contact section are \(O(h)\). Keep the actual shape-dependent normal root, metric and scalar force; \(g\) is not replaced by a point mass at \(C=0\).

Let \(D_E(t,s)\) be the exact occupation-diagonal positive-flux propagator, including the internal Yukawa matrices and the diagonal higher-order terms. After conjugation by \(D_E\), the off-diagonal interaction has the form

$$
i\partial_t v=
\bigl(C^I(t)+hB^I(t)+h^2R^I_h(t)\bigr)v.
\tag{3}
$$

Here \(C\) is the first-order interoccupation vertex, \(B\) includes the complete canonical second coefficient and its positive-root/flux corrections, and \(R_h\) is bounded on a fixed finite family of inherited semiclassical graph norms. This is the interaction equation obtained from the actual operator, rather than from a prescribed finite-dimensional trajectory.

The scalar/Poisson input needed for the estimates is the following uniform finite-graph bound on \(|t|\le\rho\):

$$
\begin{aligned}
\eta_h&:=
\int_{-\rho}^{\rho}
\|C^I(t)\|_{\mathcal G_m\to\mathcal G_{m-1}}\,dt
\le C\left(\rho^2+h\left|\log\frac{\rho}{h}\right|\right),\\
\int_{-\rho}^{\rho}
\bigl(\|B^I(t)\|+\|R_h^I(t)\|\bigr)\,dt
&\le C\rho,
\qquad
\rho=h^{5/16}.
\end{aligned}
\tag{4}
$$

The finitely many graph orders in (4) cover the Duhamel insertions below; compact phase filters supply bounded operator realizations. At this width \(\eta_h=O(\rho^2)\). Multiplication by the smooth Cartesian vertex gives the leading \(O(|t|)\) term. The weaker logarithmic allowance accommodates the finite angular/WKB conversion. The [uniform interaction graph proof](stationary-contact-retained-passage.md#uniform-interaction-graph) establishes (4) through the actual regular focus. With this bound, no oscillatory estimate is needed for the competing histories.

## Exact occupation support

The first interoccupation coefficient has the exact star

$$
P\longleftrightarrow T\longleftrightarrow D.
\tag{5}
$$

The diagonal Yukawa terms preserve each occupation and are already in \(D_E\). A three-root first-order monomial changes each root occupation by one. Rootwise quadratic or connection terms can change a single root occupation by two. These support rules exclude \(P\leftrightarrow D\) and the exchange of the two triangle charge orientations.

They also exclude every first-order edge between \(\mathcal E\) and \(\mathcal Q\). For \(A=(4,0,0)\), the differences from \(P,T,D\) are respectively

$$
(4,0,-2),\qquad (3,-1,-1),\qquad (2,-2,0).
\tag{6}
$$

None has the allowed first-order support; the statement for \(B=(0,4,0)\) follows by exchange of the two short roots. It is an identity on the regular coordinate neighborhood, not only at the symmetric point. Positive-root and flux reduction preserve this first-order zero because their leading homological equations are occupation diagonal.

It follows that the pure two-\(C\) Dyson coefficient from \(T\) to \(D\) is exactly zero:

$$
P_D\int_{t_1<t_2}
C^I(t_2)C^I(t_1)\,dt_1dt_2\,P_T=0.
\tag{7}
$$

By (4), the sum of terms containing at least three \(C\) edges is bounded by \(C\eta_h^3\). Equivalently, one may stop the exact Duhamel expansion after two insertions and keep the full propagator in the last remainder. The bounded local realization then gives the same estimate.

The mixed two-edge terms and the remaining higher-order interaction give

$$
\begin{aligned}
\|\text{at least three }C\text{ edges}\|&\le C\rho^6,\\
\|\text{one }C\text{ and one }hB\|&\le Ch\rho^3,\\
\|\text{two }hB\text{ edges}\|&\le Ch^2\rho^2,\\
\|\text{first }h^2R_h\text{ action}\|&\le Ch^2\rho.
\end{aligned}
\tag{8}
$$

At \(\rho=h^{5/16}\), their exponents are respectively \(15/8\), \(31/16\), \(21/8\) and \(37/16\), all larger than \(4/3\). The estimates retain every internal transport inside \(D_E\).

## Exceptional return

The cross block \(\mathcal Q\leftrightarrow\mathcal E\) starts at order \(hB\) in (3). Consequently an initially \(\mathcal Q\) source can have an exceptional output of size \(O(h\rho)\); that output alone is not an error smaller than the desired coefficient. A return to the observed \(D\) block requires a second cross edge, giving

$$
\boxed{
\|P_{\mathcal Q}(U_E-U_E^{\mathrm{dec}})P_{\mathcal Q}\|
\le Ch^2\rho^2.
}
\tag{9}
$$

Here \(U_E^{\mathrm{dec}}\) retains the complete diagonal evolution in both \(\mathcal Q\) and \(\mathcal E\) and removes only their cross block. Formula (9) follows from two exact Duhamel insertions and unitarity in the positive-flux norm. No exceptional scalar gap is inverted.

The original inverse-gap endpoint rotation \(T_\rho\) has entries only within \(\mathcal Q\), so it commutes with the exceptional occupation projection. It cannot remove the need for the second return edge. Any virtual exceptional component already present in the common physical reconstruction remains in that reconstruction.

## Selected second coefficient

Let \(P_{C,4}\) be the Cartan \(H=\operatorname{Spin}(7)\) type \((4,0,0)\) containing the incoming highest Cartan vector, and let \(P_{C,3}\) be the invariant Cartan type \((3,0,0)\) detector of [the Clifford/angular symbol](stationary-contact-clifford-angular-symbol.md). Source and detector use the same transported spin frame.

At a regular collinear contact, the canonical \(D,T\) second coefficient has at most one Cartan generator. The triangle has three fast excitations and the double pair four, so an operator joining them has odd total fast degree. A direct term with two Cartan factors comes from two Cartan-root spin factors and has even fast degree. A virtual term with two Cartan factors uses two Cartan-root Yukawa factors and again has even fast degree. Both vanish in the \(D,T\) block. Odd-fast-degree virtual cubic/Yukawa products contain only one Cartan factor. The actual local virtual coefficient agrees with this canonical symbol up to \(O(h^3)\) in the Hamiltonian, by [the local virtual-band comparison](local-virtual-band-coefficient.md).

At contact the first interoccupation coefficient is zero. Hence the order-two positive-root products with a diagonal connection or Yukawa factor have zero \(D,T\) value there. Products of two first interoccupation factors also have zero \(D,T\) value by (5). A differentiated off-diagonal vertex is Cartan-free, and a differentiated Yukawa coefficient has one Cartan generator.

A common Cartan Spin-frame rotation, when used, must be applied simultaneously to every occupation, source and detector. It rotates the Clifford generators linearly and cancels from a Cartan-free interoccupation vertex. This basis covariance does not prove that the complete off-center axis connection can be removed from the transport. Only the contact value is used here. A connection times a nonzero off-contact vertex can have two Cartan factors, but carries an additional \(O(t)\) in the estimate below.

For the complete matched second coefficient, retain the smooth contact value

$$
b_0(z)=P_{C,3}(z)\,b_{DT}(0,z)\,P_{C,4}(z),
\qquad b_0(z_0)=0
\tag{10}
$$

at the symmetric central phase point \(z_0\). The central zero is the independently determined symbol selection: a Cartan-free value preserves \((4,0,0)\), and a value with one Cartan Clifford generator has odd Cartan parity. Both are excluded by the even \((3,0,0)\) detector. The canonical degree count applies at every base aspect, but a uniform zero for the complete off-center moving-axis, root and Cauchy convention is not needed here. Any such smooth contact contribution stays in \(b_0(z)\).

Let \(B_0^I(t)\) denote this contact value transported by the same common principal Poisson flow and scalar phase as \(B^I(t)\). Symbol composition contributes \(O(h)\), and smooth coefficient, source and target transport differences contribute \(O(|t|)\). Consequently

$$
\begin{aligned}
\left\|
P_{C,3}P_D
h\int_{-\rho}^{\rho}(B^I(t)-B_0^I(t))\,dt\,
Jg
\right\|
&\le Ch\int_{-\rho}^{\rho}(|t|+h)\,dt\\
&\le C(h\rho^2+h^2\rho).
\end{aligned}
\tag{11}
$$

Allowing a finite angular conversion remainder \(h/(|t|+h)\) adds at most \(Ch^2|\log h|\). Hence

$$
\boxed{
\text{selected first }hB
=\text{retained contact action }hb_0+O(h^{13/8}).
}
\tag{12}
$$

The retained contact action contributes
\(-ic_0\kappa(z)^{-1/3}h^{4/3}b_0(z)J(z)\)
to the smooth leading symbol under the common outgoing FIO. It vanishes at \(z_0\), but is kept elsewhere. This estimate does not treat a nonzero fixed-width shape value as a power of \(h\).

## Moving dark section

The aspect-adapted \(J(R,C,\omega)\) acts on fast factors and identically on the Cartan module. Its scalar-flow derivatives therefore preserve the incoming Cartan \((4,0,0)\) type. The same is true for fast-only connection terms. At the symmetric central phase point, the accepted horizontal frame has diagonal order-one value

$$
G_j(0)=Y_j,\qquad
G_j'(0)=G_j^{\prime[0]}(0)+G_j^{\prime[1]}(0),
\tag{13}
$$

where the superscript records Cartan Clifford degree. The axis connection vanishes there and its relevant first jet adds no two-Cartan \(D,T\) value. The higher-order diagonal terms may have larger Cartan degree; their interaction factor \(h\) places them in the already bounded remainder class.

Write the classical first vertex as \(C_{DT}(t)=tL+O(t^2)\), and keep the exact source and target internal rotations. Uniformly over the fixed shape neighborhood, the selected value has the conservative Taylor form

$$
P_{C,3}U_D(t)^*C_{DT}(t)U_T(t)J
=t^2a_2(z)+t^3a_3(z)+O_{\mathcal G}(t^4).
\tag{14}
$$

The first power vanishes by exact darkness. An off-center axis Cartan rotation can contribute to \(a_2\), so no uniform assertion \(a_2=0\) is made without a full covariant transport calculation. Both coefficients are smooth finite-matrix symbols; this is sufficient for division by the quadratic gap.

At the symmetric contact, the quadratic term is excluded: a Cartan-free term retains \((4,0,0)\), and a single Yukawa insertion has odd Cartan parity. At the cubic power the only surviving even Cartan contribution uses two Yukawa insertions. The moving dark section, raw cubic vertex and the derivative terms in (13) are excluded by the same grading. Hence at that point,

$$
a_2=0,\qquad a_3=\sqrt\chi\,\nu Q,\qquad
Q=Y_D L_{D,u}Y_TJ-\frac12L_{D,u}Y_T^2J.
\tag{15}
$$

Its value and its combination with the angular term are those already calculated in the preceding batch. Away from that point, the full smooth coefficients in (14) remain in the stationary symbol. Equation (14) records the required remainder structure; it does not replace that coefficient by its central value.

## Endpoint sandwich

The physical contact map retains the original exact unitary \(T_\rho=e^{hS_\rho}\) at both endpoints and its full Cauchy lift. On the annulus,

$$
T_\rho-I=O_{\mathcal G}(h/\rho),\qquad
h/\rho^2\longrightarrow0.
\tag{16}
$$

Although the pure two-\(C\) \(D,T\) entry is zero before dressing, its endpoint sandwich need not be zero. Expanding just one endpoint difference gives the sufficient bound

$$
\frac h\rho\,\eta_h^2=O(h\rho^3).
\tag{17}
$$

Similarly, endpoint corrections to the first \(hB\) action cost at most \((h/\rho)(h\rho)=O(h^2)\). The exact unitary factors preserve the higher-history estimates.

All zero- and one-\(C\) endpoint terms remain in the principal matched first-action calculation. In particular the boundary of the divided cubic value has size \(h\rho\), which is larger than \(h^{4/3}\) at this window. It must cancel against the retained endpoint map. Estimating that boundary independently would invalidate the coefficient calculation.

Combining (8), (9), (12) and (17), every competing history after the complete matched first action, including its retained \(hb_0\) contact term, is

$$
\boxed{O(h^{13/8}).}
\tag{18}
$$

The Cauchy graph and inverse-flux extraction error \(O(h^2\rho^{-2})\), proved using both boundary rows in the Poisson endpoint calculation, is a separate and larger error. It is not part of the cancellation in (18).

## First-action error budget

For reference, suppose the actual scalar/FIO calculation has reduced the selected first action in a common flow coordinate to

$$
e^{i\Phi(t,z)/h}
\left(h\,a_0(z)-i\bigl(t^2a_2(z)+t^3a_3(z)\bigr)
+O_{\mathcal G}(h|t|+|t|^4)\right),
\quad
\Phi'(t,z)=t^2(\kappa(z)+\kappa_1(z)t+O(t^2)),
\quad \kappa(z)\ge\kappa_0>0.
\tag{19}
$$

The coefficient \(a_0\) includes the fixed-energy Cartesian/Bessel angular correction and the retained \(-ib_0J\) term; neither is counted twice. Formula (14) supplies the classical value part of (19), with the Born factor \(-i\) shown explicitly. The scalar/FIO estimate must supply its operator interpretation and its angular remainder through the focus.

Divide the value term by the exact gap and integrate by parts, keeping its exact endpoint:

$$
\frac{t^2a_2+t^3a_3+O(t^4)}{\Phi'}
=\frac{a_2}{\kappa}
+t\left(\frac{a_3}{\kappa}-\frac{\kappa_1a_2}{\kappa^2}\right)
+O(t^2).
\tag{20}
$$

The constant quotient is an endpoint term and is canceled by the original inverse-gap endpoint map. After that cancellation the bulk amplitude is
\(h[a_0+a_3/\kappa-\kappa_1a_2/\kappa^2+O(t)]\),
in the Born sign convention of the preceding symbol calculation. At a time-symmetric principal contact \(\kappa_1=0\); the more general formula does not require that symmetry. Replacing \(\Phi\) by its cubic jet costs at most \(C\rho^5\), since \(\Phi-\kappa t^3/3=O(t^4)\). The amplitude remainder costs \(Ch\rho^2\). Extending the cubic integral beyond the endpoint costs \(Ch^2/\rho^2\). Thus the outer error is bounded by

$$
C\left(h\rho^2+\rho^5+\frac{h^2}{\rho^2}
+h^2|\log h|\right).
\tag{21}
$$

The through-focus Poisson construction uses an artificial inner radius \(r_h=h^{3/5}\). Its comparison solution must retain the frozen complete diagonal generator in addition to the free Herglotz field. The scalar and varying-matrix residual then has size \(O(r_h^2+hr_h+h^2)\). The positive Cartesian Volterra estimate gives a diagonal field error
\(O(r_h^3/h+r_h^2+hr_h)=O(h^{4/5})\).
The first omitted outer WKB field term is \((h/r_h)^2=O(h^{4/5})\). Multiplication by the first-edge integral (4) makes either field matching error \(O(h^{57/40})\).

The selected inner angular action costs \(hr_h=h^{8/5}\), and the first internal correction costs at most \(r_h^3=h^{9/5}\). The scalar comparison error times the inner generic first edge is \(r_h^5/h=h^2\). Artificial boundaries must be paired across the focus. The two leading angular boundaries \(h^2a_0/(\kappa t^2)\) have equal even leading parts. Their difference is bounded by \(h^2/r_h+hr_h=O(h^{7/5})\). The constant \(ha_2/\kappa\) value boundary changes by at most \(hr_h+r_h^3\), and the linear quotient boundary is \(O(hr_h)\). All of these powers exceed \(11/8\). These are error budgets for the actual matched Poisson field, not a justification for discarding either artificial boundary.

At \(\rho=h^{5/16}\), (18), (21), these inner and matching bounds, and the full endpoint graph error are all at most \(O(h^{11/8})\). Since \(11/8-4/3=1/24>0\), they give a nonzero \(h^{4/3}\) selected law when combined with (4) and (19), established for the actual scalar/FIO passage in [the complete retained proof](stationary-contact-retained-passage.md).

The result of this note is the complete competing-history bound (18) and the selected internal jet (14), together with an explicit error budget for their use. The [retained passage theorem](stationary-contact-retained-passage.md#result) combines these with the actual through-focus Poisson and two-row endpoint estimates. The independent [local Schur correction](local-stationary-schur-correction.md#result) produces an exact local physical stationary family with complete Cauchy change $O(h^{3/2})$. A global outgoing radiation construction is not claimed.
