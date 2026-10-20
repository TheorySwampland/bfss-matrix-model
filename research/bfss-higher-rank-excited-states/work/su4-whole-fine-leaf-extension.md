# SU(4) whole fine leaf extension

Date: 2026-10-20. Batch: 064. Status: a source-preserving extension of the normalized comparison section and its asymmetric dressing over the whole original fine plateau. The full fast complement is constructed before restriction to a complete finite positive child eigenspace. The resulting finite-leaf complement is never assigned a fast gap. This closes the section-support premise in [interface fast factorization](su4-interface-fast-factorization.md), subject to the actual source support condition stated below; it does not supply the selected inverse of the resulting coupled principal. The unit [entry](../ENTRY.md) was read in full. The new deduction awaits independent review.

## Support and order of restriction

Keep the original source weights \(c=w_3\), \(s=w_f\), \(c^2+s^2=1\), and put \(b=c-1\). On an active \(31\to211\) source row the refined support has

$$
\operatorname{supp}(b,s)\subset
\{r=|x|\ge\delta |y|,\quad |y|\ge R_4\},
\qquad \delta>0.
\tag{1}
$$

More generally, the construction only needs \(r\ge R_{\mathrm{in}}\) and \(r\ge\delta\langle y\rangle\) on these supports. The fixed source core is retained separately. Choose the child exterior radius \(R_3\) and the parent exterior radius in their allowed order so that \(\delta R_4>4R_3\). No further restriction \(r\lesssim |y|\) is imposed. In particular the entire original fine plateau \(s=1,c=0\), including \(r/|y|\to\infty\), is covered.

The physical outer \(31\) embedding need not exist on that plateau. The operator to be transformed contains the abstract complete product

$$
L_c=H_3+T_y.
\tag{2}
$$

Its inner \(2+1\) channel only requires an exterior child separation \(r\). The other center \(y\) is a spectator.

There is a genuine distinction between retaining all of \(H_2\) while constructing the fast inverse and demanding an isometric \(H_2\) embedding outside every child cone. The latter is unnecessary here. For unrestricted \(B\), the fixed \(2+1\) off-block separation can vanish when \(|B|\asymp r\), so its fast gap cannot be extended through that collision by an angular frame change. We use the complete retained child only inside its actual separated cone, construct the fast correction there, and then restrict to the full finite positive eigenspace

$$
\mathscr E_e=\ker(H_2-e),\qquad e>0,
\quad \iota_e:\mathscr E_e\hookrightarrow\mathscr H_2.
\tag{3}
$$

The existing [positive child decay](su2-positive-eigenfunction-decay.md) gives finite dimension and every Schwartz seminorm on this entire eigenspace. No projection onto a chosen eigenvector is used. The other fine child components stay unchanged in the final physical transformation.

## Intrinsic child section

Choose fixed nested relative cones
\[
|B|<\epsilon_0r<\epsilon_1r<\epsilon_2r
\]
and nested fixed fast tubes, with enough separation for the cutoff steps below. On the largest cone and tube, the [fixed-partition fast vacuum](fixed-partition-fast-vacuum.md) supplies one normalized intrinsic \(2+1\) section \(J\), including the physical density, equivariant fermion phase and a normalized compact fast profile. It acts on the complete retained \(H_2\) coordinate in this cone. Put

$$
P_{\mathrm f}=JJ^*,\qquad Q_{\mathrm f}=1-P_{\mathrm f}.
\tag{4}
$$

These are the full fast projections before (3). Their ranges include every retained child state allowed by the cone. In particular \(Q_{\mathrm f}\) is not \(1-J\iota_e\iota_e^*J^*\).

This section is defined over every direction \(x/r\). A global normal frame is unnecessary. In angular charts let \(T^c_{ij}\), \(T^f_{ij}\) denote the exact physical and retained unitary transition maps, including the coordinate half density and the gauge and Clifford action. Then

$$
T^c_{ij}J_j=J_iT^f_{ij}.
\tag{5}
$$

The scalar-center fermion line has the equivariant unit section of the fixed-partition construction. Its positive-overlap continuation to small \(B/r\) has a denominator bounded away from zero. The Gaussian is intrinsic on the normal bundle. Thus (5) is an exact identification of chart representatives of one section, rather than an approximate comparison of independently chosen nested and direct embeddings. A finite angular cover is used to estimate this one section; no chart average or polar normalization of a chart sum is performed.

## One exterior full fast inverse

Let \(\Omega_2\) be the largest child cone and fast tube with \(r>R_3\). Take the closed minimal physical form on this domain, with the complete spectator \(y\), and restrict it to \(Q_{\mathrm f}\). The local full-fast estimate of [comparable interface source](su4-comparable-interface-source.md), equations (2)–(6), is uniform in the child angular chart and the spectator. It gives the global form estimate

$$
q_{Q_{\mathrm f}}[v]\ge c\|r^{1/2}v\|^2,
\qquad v\in\mathcal V_{Q_{\mathrm f}}^0,
\tag{6}
$$

after enlarging \(R_3\).

Indeed, use a squared annular partition commuting with \(P_{\mathrm f}\), apply the local estimate on each annulus, and subtract its scalar IMS term \(O(r^{-2})\|v\|^2\). The term is absorbed by the right side of (6). Angular charts describe the same form by (5), so they create no additional boundary. This constructs one Friedrichs form operator \(H_{Q_{\mathrm f}}\) on \(\Omega_2\), rather than summing inverses with separate annular boundary conditions.

For the fixed bounded spectral window set

$$
R_{\mathrm f}(z)=(H_{Q_{\mathrm f}}-z)^{-1},
\qquad
V(z)=-R_{\mathrm f}(z)Q_{\mathrm f}(L_c-z)J.
\tag{7}
$$

The complementary source in (7) has its actual form-dual meaning. It is formed on the complete retained graph before applying \(\iota_e\). The local estimates and the retained off-diagonal bounds of the single exterior inverse give

$$
J^*V(z)=0,\qquad
V:\mathcal V_{\mathrm{ret},a}\to L^2_{a+3/2},
\qquad
V:\mathcal V_{\mathrm{ret},a}\to\mathcal V_{c,a+1}.
\tag{8}
$$

Here the weights are first the child radius \(r\). The asymmetric identity is

$$
(L_c-z)(J+V(z))
=J(h-z)+F(z),\qquad h=H_2+T_{x,y},
\tag{9}
$$

where \(F\) has the admitted \(5/2\) form gain. Initially (9) is an identity against tests in the largest physical domain. The output cutoff below converts it into an identity against arbitrary tests of the complete \(H_3+T_y\).

There is no dependence on an outer \(31\) cone in (6)–(9). The spectator kinetic energy is nonnegative and is retained in \(H_{Q_{\mathrm f}}\). Equivalently, its spectral parameter shifts \(z\) to \(z-\mu\), \(\mu\ge0\); the gap estimates remain uniform. Fixed model-energy factors can remain in their original slots.

## Finite leaf normalization

Choose a smooth invariant \(a(B/r)\), equal to one for \(|B|\le\epsilon_0r\) and zero before \(|B|=\epsilon_1r\). Define the finite matrix

$$
g_e(x)=\iota_e^*a(B/r)^2\iota_e,
\qquad
A_e(x)=a(B/r)\iota_e g_e(x)^{-1/2}.
\tag{10}
$$

The adjoint in (10) integrates over the complete child variable and its Clifford and physical factors. For every \(N\) and every fixed derivative order \(k\),

$$
\|\partial_x^k(g_e-1)\|
+\|\partial_x^k(g_e^{-1/2}-1)\|
\le C_{N,k}r^{-N}.
\tag{11}
$$

For the first bound, \(1-a^2\) and its derivatives are supported on \(|B|\ge\epsilon_0r\), and all leaf vectors have every weighted Sobolev norm. Increase \(R_3\) so \(g_e\ge\frac12\). Finite-dimensional functional calculus then gives the second bound. In particular

$$
A_e^*A_e=1_{\mathscr E_e}.
\tag{12}
$$

This normalization never divides by a vanishing original source weight. It normalizes an auxiliary comparison embedding constructed from the actual geometric section on a padded child cone. The original physical source is retained separately below.

The complete eigenspace is invariant under the physical frame actions. Since \(a\) is invariant, \(g_e\) transforms by unitary conjugation on frame overlaps, and so does its inverse square root. Thus

$$
U_e=JA_e
\tag{13}
$$

is one global bundle map on \(r>R_3\), with \(U_e^*U_e=1\). All \(x\) directions and their physical identifications are included.

Put \(h_e=e+T_{x,y}\). The cutoff and normalization defect satisfies

$$
B_e:=hA_e-A_eh_e:
H^1_{x,y}(\mathscr E_e)\longrightarrow
L^2(\mathscr H_2\otimes\text{center}),
\qquad
\|B_e\|_{r\asymp R}\le C_NR^{-N}
\tag{14}
$$

for every fixed \(N\). To check this directly, \([H_2,a]\iota_e\) contains only derivatives of \(a\) times Schwartz leaf vectors and their first derivatives. The center commutator differentiates \(a\) or \(g_e^{-1/2}\) and differentiates the center coefficient at most once. The child energy is \(e\) on all of \(\mathscr E_e\). This also gives the corresponding reflected form estimate. It does not assign Schwartz bounds to the complete child continuum.

The same construction can normalize a finite sum of complete positive eigenspaces at once. Replace \(e\) by its finite diagonal energy matrix and form the full matrix \(g\), including its cross entries. The additional commutator of that energy matrix with \(g^{-1/2}\) has arbitrary inverse-power decay by (11). Thus no inter-leaf Gram entry has to be deleted to obtain (12)–(14).

## Physical extension and tail

Choose an invariant output cutoff \(\kappa\) whose slow factor is one near \(\operatorname{supp}a\) and vanishes before the boundary of \(\Omega_2\). Its fast factor is one on a neighborhood of the entire compact fast support of \(J\) and vanishes before the larger fast boundary. An inner radial factor is one for \(r>2R_3\) and vanishes near \(R_3\). On the supports in (1), \(\kappa JA_e=JA_e\). Every factor commutes with \(P_{\mathrm f}\): the slow factors are fiber scalars, while the fast factor is one on the whole kernel support of \(P_{\mathrm f}\).

Define, on the full support needed by \(b,s\),

$$
V_e(z)=\kappa V(z)A_e,\qquad
U_{d,e}(z)=U_e+V_e(z).
\tag{15}
$$

The output extends by zero to the complete physical form domain of \(H_3+T_y\). There is no Dirichlet boundary flux: the displayed output vanishes on a neighborhood of every artificial boundary before it is extended.

The cutoff does not destroy the exact left inverse:

$$
\boxed{
U_e^*V_e(z)
=A_e^*J^*\kappa Q_{\mathrm f}V(z)A_e=0,
\qquad U_e^*U_{d,e}(z)=1.
}
\tag{16}
$$

This is the required identity on the whole original fine plateau.

The omitted correction tails remain in the source of (15). On a separated collar the right side of the complementary equation vanishes. Scalar collar multipliers commute with \(Q_{\mathrm f}\), so testing the homogeneous equation and using (6) gives one factor \(R^{-1/2}\) for a fixed fast collar step and \(R^{-3/2}\) for a slow collar step of width comparable with \(R\). Repeating through any fixed number of nested collars gives every prescribed polynomial power for the separated tails. This is the same complementary iteration used in [local coarse charge lift](su4-local-coarse-charge-lift.md); it now applies to the one global inverse (7).

For a fast collar the multiplier is chosen constant on the complete support of \(J\), which is exactly why it preserves the complementary subspace. For a slow collar it is fiberwise scalar. The fixed inner radial collar has the retained off-diagonal decay from a distant input annulus. A bounded input annulus intersecting (1) also bounds \(y\), so its inner contribution is a fixed total-radius core. The construction retains these tails; it does not assert that the untrimmed inverse has compact support.

Combining (9), (14), and the cutoff product rule gives the exact ambient form identity

$$
\boxed{
(L_c-z)U_{d,e}(z)
=U_e(h_e-z)+F_e(z),
}
\tag{17}
$$

where, on the source support,

$$
F_e(z)
=\kappa F(z)A_e+JB_e
+[L_c,\kappa]V(z)A_e.
\tag{18}
$$

The last term includes every slow, fast, and inner collar source. Its separated-tail estimate supplies any required finite decay. Consequently \(F_e\) has the same \(5/2\) reflected form gain as the first term. Equations (8) also give

$$
V_e:H^1_{x,y,a}\to L^2_{a+3/2},
\qquad
V_e:H^1_{x,y,a}\to\mathcal V_{c,a+1}.
\tag{19}
$$

On (1), \(r\) is comparable with the total source radius \(\langle x,y\rangle\), even on the far fine plateau. The single-inverse radial tails transfer (18)–(19) to the corresponding total-radius weighted maps. No inner gain is transferred to the outer radius on a deep coarse region where (1) fails.

The local physical charge product rule for \(J,J^*\), the finite leaf bounds, and (11) prove form preservation for \(U_e,U_e^*\). The correction and its reflected adjoint have the bounds (19). To use these maps on the full global spaces, insert a padded child radial cutoff equal to one on \(\operatorname{supp}(b,s)\), supported in \(r>R_3\). The composed maps \(U_{d,e}s\), \(U_{d,e}bU_e^*\), \(sU_e^*\) are form bounded. There is no need to give an unmultiplied sharp zero extension at \(r=R_3\) a false global \(H^1\) bound.

## Whole child weighted factor

For global operator estimates, fix a padded input cutoff \(\eta(r)\), equal to one on (1), vanishing for \(r\le2R_3\), and supported where (17) is defined. In this section \(F_e\) denotes the extension by zero of \(F_e\eta\). It agrees with the original source on every active \(b,s\) input. Thus the expression \(F_e f(h_e)\) below has the literal order \(F_e^{\mathrm{local}}\eta f(h_e)\); the input cutoff is not commuted through the energy factor.

Let \(\rho_3=\langle|X_3|\rangle\) be the complete physical child radius and \(\rho_x=\langle x\rangle\). Every output in (18), including the cutoff-current source, lies in the padded child cone with a fixed fast width. Therefore

$$
\rho_3\asymp\rho_x
\tag{19a}
$$

at its output coordinate, uniformly over the complete cone and every angular chart. This concerns the whole physical child radius, not just the center coordinate on an uncut Gaussian. The inverse between input and output coordinates still has its genuine radial tails.

To make the weighted implication precise, let \(\chi_n\) and \(\widetilde\chi_m\) be dyadic input-center and output-child localizations. The local \(5/2\) estimate, the single-inverse off-diagonal estimate, and the separated collar calculation give, for every prescribed \(K\),

$$
\|\widetilde\chi_m F_e(z)f(h_e)\chi_n\|
_{\mathcal V_e\to\mathcal V_c^*}
\le
C_K\,2^{-5n/2}\,2^{-K|m-n|}.
\tag{19b}
$$

Enlarging \(C_K\) includes the finitely many inner annuli. A smooth fixed fine energy factor \(f\) is displayed in its actual right slot; it is not commuted through a source multiplier or the dressing. Its radial kernel has the corresponding arbitrarily summable tails. Reflection gives the transposed estimate for \(f(h_e)F_e(\bar z)^*\).

Multiplying the dyadic estimate by \(2^{pm+qn}\), and applying the Schur bound to its summable annular matrix, proves

$$
\boxed{
F_e(z)f(h_e)
=\rho_3^{-p}\,\mathcal B_{p,q}(z,D_y)\,\rho_x^{-q},
\qquad
p,q\ge0,\quad p+q\le\tfrac52,
}
\tag{19c}
$$

where \(\mathcal B_{p,q}:\mathcal V_e\to\mathcal V_c^*\) is uniformly bounded and has the reflected adjoint bound. The form-graph endpoints in this formula are essential. In particular

$$
F_e(z)f(h_e)
=\rho_3^{-5/4}\,
\mathcal B_{5/4,5/4}(z,D_y)\,
\rho_x^{-5/4}.
\tag{19d}
$$

For the spectator assertion, diagonalize \(T_y\). The child inverse is evaluated at \(z-\mu\), while the fine factor is \(f(e+T_x+\mu)\). On its support \(\mu\) remains in a fixed bounded interval. The child full-fast gap and all preceding estimates are uniform on that enlarged bounded parameter set, including their reflected limits. The direct integral therefore gives the stated uniform operator-valued bound in \(D_y\). This argument does not infer a child-radius weight from a spectator-only resolvent estimate.

Likewise, the Hilbert estimate for \(V_e\), with its form-graph input endpoint, permits \(p+q\le3/2\) in the corresponding two-radius factorization. Thus its one-leg exponent can be chosen below \(3/2\). This weaker rate belongs to the complementary correction itself; the \(5/2\) rate in (19c) belongs to the actual asymmetric source (18).

## Unfiltered one-weight source

The off-energy part does not require extending the filtered \(5/2\) assertion by a commutation. There is an independent weaker estimate on the complete center form graph:

$$
\boxed{
\rho_3 F_e(z):
\mathcal V_e\longrightarrow\mathcal V_c^*,
\qquad
F_e(\bar z)^*\rho_3:
\mathcal V_c\longrightarrow\mathcal V_e^*
\quad\text{are uniformly bounded.}
}
\tag{19e}
$$

No fine energy factor occurs in (19e). The bounded physical spectral window for \(z\) is fixed, while all center and spectator frequencies are allowed in the displayed graphs.

Here is a direct proof using only the weaker charge and dressing bounds. Let \(S_c^2=L_c\), \(S_e^2=h_e\) be the compatible physical product charges, restricted to the complete eigenspace only after the full child construction, and put
\[
\mathcal A_e=S_cU_e-U_eS_e.
\]
On an annulus \(r\asymp R\), the actual coefficient inventory and its adjoint give

$$
\|\mathcal A_e f\|
\le CR^{-1}\|f\|_{\mathcal V_e},
\qquad
\|\mathcal A_e^*v\|
\le CR^{-1}\|v\|_{\mathcal V_c}.
\tag{19f}
$$

For the adjoint bound, first split \(v=P_{\mathrm f}v+Q_{\mathrm f}v\). The complementary part uses the actual extraction bound \(J^*S_cQ_{\mathrm f}\), whose coefficients are \(R^{-3/2}\) on the physical graph and \(R^{-1}\) on the Hilbert norm. The retained part uses the retained charge defect and the bounded complete retained extraction. Restriction by \(A_e^*\) adds only the rapidly decreasing cutoff and finite-matrix defects. Equivalently, a first derivative on a physical test has coefficient \(O(R^{-3/2})\); the available \(R^{1/2}\) kinetic loss leaves the \(R^{-1}\) bound in (19f). This argument uses the full fast projection (4), not the finite-leaf complement.

In forms, the exact identity is

$$
L_cU_e-U_eh_e
=S_c\mathcal A_e+\mathcal A_eS_e.
\tag{19g}
$$

Pairing its first term with \(S_cv\) and its second with \(\mathcal A_e^*v\) proves one annular form weight. The output lies in the child cone, so (19a) turns this into a \(\rho_3\) weight after the bounded-overlap annular sum.

For the remaining term use the global form estimate in (19):
\[
\|\rho_3V_e(z)f\|_{\mathcal V_c}
\le C\|f\|_{\mathcal V_e}.
\]
The scalar product rule, with bounded \(\nabla\rho_3\), gives
\[
\|\rho_3(L_c-z)V_e(z)f\|_{\mathcal V_c^*}
\le C\bigl(
\|\rho_3V_e(z)f\|_{\mathcal V_c}
+\|V_e(z)f\|_{\mathcal V_c}\bigr).
\]
Together with \(F_e=(L_cU_e-U_eh_e)+(L_c-z)V_e\), on the admitted support, this proves (19e). The padded input cutoff and its reflected adjoint preserve the displayed form bounds. The finite inner part is bounded separately. Since \(T_y\) remains in both product graphs, this proof is uniform at high spectator momentum; it does not require a bound uniform in an unbounded negative child spectral parameter after discarding that graph.

Consequently an actual off-energy fine resolvent may be treated with its graph gain and the single output child weight (19e), while the low-energy source uses the stronger split (19d). These are two stated bounds for the same exact source. Neither operation replaces \(F_e(1-f)\) by a filtered \(5/2\) source.

## Global cut identity

A resolvent applied to a conic source can propagate beyond its original support. For a comparison involving that propagated vector, use an explicitly global cut identity rather than applying (17) outside its domain.

Choose a fixed child radial \(\chi\) supported where the exterior identity (17) holds, equal to one on all of \(\operatorname{supp}(b,s)\), and vanishing on a neighborhood of the inner radial boundary. Define the zero-extended maps

$$
U_0=U_e\chi,\qquad D_0(z)=U_{d,e}(z)\chi.
\tag{19h}
$$

They are globally bounded on the physical form graphs. The exact identity on all fine graph inputs is

$$
\boxed{
(L_c-z)D_0(z)=U_0(h_e-z)+F_0(z),
\qquad
F_0(z)=F_e(z)\chi+U_e[h_e,\chi].
}
\tag{19i}
$$

The last term is \(U_e[h_e,\chi]\), with the undressed \(U_e\) in that slot. The asymmetric source law determines this placement.

Both exact overlap identities are

$$
U_0^*D_0(z)=\chi^2,
\qquad
D_0(\bar z)^*U_0=\chi^2.
\tag{19j}
$$

Thus these global maps are not declared isometric. If \(g=\sqrt{v_\theta}\), then \(\chi=1\) on its support and
\[
g\chi^2=g=\chi^2g.
\]
The radial overlap factor therefore cancels exactly in this source sandwich. The same applies to the original \(b,s\) and their derivative supports. No information about the support of a propagated free resolvent vector is needed for (19i).

The additional core source \(F_{\mathrm{core}}=U_e[h_e,\chi]\) is supported in a fixed child radial annulus. Its physical output has bounded \(B\) because of \(a(B/r)\), and bounded fast coordinate because of the compact profile of \(J\). Consequently, for every fixed \(p,q\ge0\),

$$
\rho_3^pF_{\mathrm{core}}\rho_x^q:
\mathcal V_e\longrightarrow\mathcal V_c^*
\quad\text{is bounded, with its reflected adjoint.}
\tag{19k}
$$

The commutator differentiates the fine center coefficient only once. It commutes with the spectator \(T_y\), which remains in the form graphs. The source is not declared finite rank or compact in the complete product: its \(y\) factor persists. It has the arbitrary child weights required to add it to (19c) and (19e). Every other cutoff tail is already part of (18). Hence (19i) supplies a genuine global comparison source with the filtered split \(5/4+5/4\), the unfiltered output weight one, and the correct global overlap \(\chi^2\).

## Exact preservation of the source

The construction changes a comparison section. It does not change the physical penalty. On this source row set \(C_e=\sqrt\gamma\,1_{\mathscr E_e}\), with the actual center and Clifford factors, and retain

$$
\delta_e=C_3s-U_esC_e.
\tag{20}
$$

Every original scalar amplitude, physical cutoff, profile difference, shear, phase, and source cross entry remains in (20). The extra difference between the cut finite leaf and its normalization has arbitrary inverse-power decay by (11). This fact does not improve an unrelated order-two amplitude in \(C_3\); that amplitude remains in \(\delta_e\) with its original bound.

The full fine product decomposes invariantly into \(\mathscr E_e\) and its orthogonal complement. Apply the next transformation only to the \(\mathscr E_e\) copy, and use the identity on every unused fine component and source row. This retains the complete fine continuum and the complete coarse \(H_3\). It also retains the original source multiplicity; in a genuine double-leaf row its actual coefficient is used instead of replacing it by \(\sqrt\gamma\).

On \(\mathscr H_c\oplus(\mathscr E_e\otimes L^2_{x,y})\), set

$$
\mathcal W_e(z)=
\begin{pmatrix}
1+U_{d,e}(z)bU_e^*&-U_{d,e}(z)s\\
sU_e^*&c
\end{pmatrix}.
\tag{21}
$$

The inverse is obtained by reversing the signs of the off-diagonal entries. Equation (16), \(c^2+s^2=1\), and the form bounds above prove this exactly on the whole physical form space, with the identity extension on the unused fine space. In particular no gap is asserted for \(1-U_eU_e^*\).

For the ideal column \(\mathcal K_{0,e}=(-U_esC_e,cC_e)^T\),

$$
\mathcal W_e(\bar z)^*\mathcal K_{0,e}
=\binom0{C_e}.
\tag{22}
$$

The actual extra column is exactly

$$
\mathcal W_e(\bar z)^*\binom{-\delta_e}{0}
=
\binom{-\delta_e-U_ebU_{d,e}(\bar z)^*\delta_e}
{sU_{d,e}(\bar z)^*\delta_e}.
\tag{23}
$$

Its square and every cross product with (22) are retained. Therefore the original \(\mathcal K\mathcal K^*\), and hence the original \(L_{\mathrm{int}}\), is unchanged before the exact form congruence.

## Global principal and boundary

Use (17) in the algebra of [interface fast factorization](su4-interface-fast-factorization.md), equations (27)–(32). It now holds on all of \(\operatorname{supp}(b,s)\), including the original fine plateau. With

$$
v_\theta=\tfrac12|\nabla\theta|^2,\qquad
D_\theta=\nabla\theta\cdot\nabla+\tfrac12\Delta\theta,
\quad c=\cos\theta,\quad s=\sin\theta,
\tag{24}
$$

the principal on the selected copy is

$$
\boxed{
\mathbb P_{\theta,e}=
\begin{pmatrix}
H_3+T_y+U_ev_\theta U_e^*&U_eD_\theta\\
-D_\theta U_e^*&e+T_{x,y}+v_\theta+C_eC_e^*
\end{pmatrix}.
}
\tag{25}
$$

The complete unused fine complement remains as its unchanged diagonal product. The congruence error contains \(F_e\) in exactly the slots specified by the earlier formula, and therefore has the same \(5/2\) form gain after the fixed energy factors. The actual source discrepancy is (23), not a replacement source.

The construction uses the original \(\theta\). In particular it supplies no small angular derivative constant when the original incidence transition is narrow. It establishes the global section and physical form realization needed to state (25), but it does not prove the selected inverse, a Birman–Schwinger bound for its coupling, or the final inherited return theorem.

If an original source support does not obey the exterior child condition (1), its offending core or different refinement row must be retained explicitly. Neither this construction nor a change of angular chart makes a fixed \(2+1\) fast gap valid at an actual off-block collision. Under (1), finite-leaf localization after full-fast construction resolves that collision issue without deleting a continuum or modifying the physical source amplitudes.
