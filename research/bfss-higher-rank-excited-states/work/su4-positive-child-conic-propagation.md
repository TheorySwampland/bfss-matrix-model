# SU(4) positive-child conic propagation

Date: 2026-10-20. Batch: 064. Status: a compact conic-to-deep propagation map for the actual positive-energy SU(3) child continuum, and a separate compactness result for every finite positive child point block in the original Born sandwich. The proof retains the full child operator and does not assign conic support to its propagated response. The low child-energy block, including zero, is separate. The unit [entry](../ENTRY.md) was reread in full. These deductions await independent review.

The starting operators are the complete-child principal in [interface fast factorization](su4-interface-fast-factorization.md), equations (27)–(32), and the solved angular model in [covariant interface resolvent](su4-covariant-interface-resolvent.md). No angular model calculation is repeated here. The actual child inputs are the [positive threshold endpoint](su3-positive-threshold-endpoint.md), the [continuous threshold inverse](su3-positive-threshold-continuous-resolvent.md), and the known positive eigenvector moments.

## Actual child and source

Put \(h=H_3\), let \(\rho=\langle X_3\rangle\) be its full physical radius, and retain its complete physical Hilbert space \(\mathscr H_3\). Let

$$
L=h+T_y,\qquad T_y=-\tfrac12\Delta_y,\qquad y\in\mathbb R^9.
\tag{1}
$$

Fix a compact total-energy interval \(\mathcal I\subset[0,E_*]\) and a number \(\delta>0\). Choose a real smooth function \(\eta_+\) that is zero on \([0,\delta]\) and one above \(2\delta\). A compact upper cutoff may be included. Let \(P\) contain all actual positive child eigenspaces in a slightly enlarged neighborhood of \([\delta/2,E_*+1]\), and put \(Q=1-P\). This is a finite-rank physical projection. Other child energies are unchanged. The choice of \(P\) is fixed throughout the construction.

Let

$$
U_e:\mathscr F_e\longrightarrow\mathscr H_3,\qquad
\mathscr F_e=L^2_x(\mathscr E_e\otimes\mathscr C),\qquad
r_x=\langle x\rangle,
\tag{2}
$$

be the actual cut positive-leaf opening column, with the entire finite SU(2) eigenspace \(\mathscr E_e\) and its center Clifford factor. Only the established weighted bound

$$
\|\rho U_e r_x^{-1}\|<\infty
\tag{3}
$$

is needed for the propagation theorem. It follows from the actual cut product tube and its normalized fast section; it is not inferred from an abstract isometry. The column is independent of \(y\).

Let \(v(x,y)\ge0\) be the actual Born multiplier on its admitted transition, or any bounded multiplier satisfying

$$
\operatorname{supp}v
\subset\{c_-r_y\le r_x\le c_+r_y\},\qquad
v\le C r_y^{-2},\qquad r_y=\langle y\rangle,
\tag{4}
$$

for fixed \(c_\pm>0\). No smallness of \(C\), of the angle, or of its angular derivative is imposed. In particular

$$
m(x,y):=r_x\sqrt{v(x,y)}
\tag{5}
$$

is bounded.

An inner localizer \(\mathfrak a\) below can be a smooth compactly supported physical multiplier, or a first-order physical differential operator with smooth compactly supported coefficients. Its support is bounded in the full child configuration, including every fast and residual child variable.

## Compact one-leg family

For real \(\lambda\le E_*\), define the selected family

$$
\mathcal A^\pm(\lambda)
=\mathfrak a\,Q(h-\lambda\mp i0)^{-1}Q
\eta_+(h)U_e r_x^{-1}.
\tag{6}
$$

The corresponding nonreal formula has the same meaning before the boundary limit. Then

$$
\boxed{
\mathcal A^\pm(\lambda)\in\mathcal K(\mathscr F_e,\mathscr H_3),\qquad
\lambda\longmapsto\mathcal A^\pm(\lambda)
\text{ is norm continuous},\qquad
\|\mathcal A^\pm(\lambda)\|\longrightarrow0
\quad(\lambda\to-\infty).
}
\tag{7}
$$

Continuity is separate on the two physical sides at positive energies. The family includes every inherited positive child threshold after the true parent atoms in \(P\) have been removed.

Here are the endpoint details needed for (7). On every fixed compact positive interval the actual critical child theorem gives

$$
\sup_z\|\rho^{-1}Q(h-z)^{-1}Q\rho^{-1}\|<\infty.
\tag{8}
$$

The fixed smooth factor \(\eta_+(h)\) preserves the one-weight space. Indeed write its compactly supported part as \(g(Q_3)\), where \(Q_3^2=h\). The scalar charge commutator \([Q_3,\rho]\) is bounded. Fourier functional calculus and
\[
[e^{itQ_3},\rho]
=i\int_0^t e^{i(t-s)Q_3}[Q_3,\rho]e^{isQ_3}\,ds
\]
show that \([g(Q_3),\rho]\) is bounded. Thus \(\rho\eta_+(h)\rho^{-1}\) is bounded. The finite projection \(P\) also preserves the one-weight space because its positive eigenvectors have a first physical moment. Combining these facts with (3) makes the source in (6) eligible for (8).

The critical child boundary family is strongly continuous on each selected side. This conclusion uses the actual endpoint return rather than an assertion of critical norm continuity. In equations (10)–(15) of the endpoint note, the preconditioned return is norm continuous and Fredholm on \(L^2_{-1}\) plus the finite border. Its free forcing is strongly continuous at weight one by the free critical boundary theorem, while its other forcing and reconstruction factors are norm continuous in the displayed weighted mappings. Add the physical orthogonality equations for the true finite eigenspace, as in equations (21)–(25) of the continuous threshold note. The augmented return is bounded below at the limiting energy. Subtracting its equations for a fixed source therefore proves strong convergence of the coordinate and then of the physical response in \(\mathcal H_{-1}\). A finite cover gives this conclusion on the whole fixed positive interval. Extra finite point subtractions preserve it.

For a compact scalar localizer \(a\), the family

$$
aQ(h-z)^{-1}Q\rho^{-1}
\tag{9}
$$

is collectively compact. Equation (8) bounds the response locally in \(L^2\); its equation has locally bounded \(L^2\) forcing. Interior elliptic regularity therefore bounds it in local \(H^2\), uniformly in the fixed window. Rellich compactness on the fixed support of \(a\) proves the assertion. The adjoints of (9) are strongly continuous by the preceding critical strong convergence, because \(\rho a^*\) is bounded. Collective compactness and adjoint strong continuity imply norm continuity of (9).

For a first-order localizer, the same local \(H^2\) estimate gives collective compactness into its \(L^2\) output. Norm continuity follows by applying local interpolation to the difference of two scalar-localized responses: local \(L^2\) convergence in operator norm and the uniform local \(H^2\) bound give local \(H^1\) convergence in operator norm. Thus no critical form-dual compactness is presumed.

For \(\lambda\le\delta/2\), the factor \(\eta_+(h)\) places the entire response a fixed distance above \(\lambda\). The spectral theorem gives a bounded operator-domain inverse there, with norm continuity in \(\lambda\). The same local elliptic argument proves compactness. As \(\lambda\to-\infty\), the Hilbert resolvent norm tends to zero; a localized first derivative tends to zero as well by the energy estimate and local interpolation. These observations prove (7), including its negative half-line and its high-outer-momentum tail.

The compact family in (7) is uniformly compact on \((-\infty,E_*]\): its image is a norm-compact subset of compact operators, after adjoining its zero limit at \(-\infty\). Consequently

$$
\boxed{
\lim_{R\to\infty}\
\sup_{\lambda\le E_*}
\|\mathcal A^\pm(\lambda)\mathbf1_{\{r_x>R\}}\|=0.
}
\tag{10}
$$

This is a norm tail statement on the input of the actual child response. It does not restrict the support of its output.

## Conic-to-deep compactness

The positive-child continuum propagation map is

$$
\mathcal T_E^\pm
=\mathfrak a\,Q
(h+T_y-E\mp i0)^{-1}Q
\eta_+(h)U_e\sqrt v.
\tag{11}
$$

It has an unweighted Hilbert-space interpretation

$$
\boxed{
\mathcal T_E^\pm:
L^2_y(\mathscr F_e)\longrightarrow L^2_y(\mathscr H_3)
\quad\text{is compact and norm continuous in }E\in\mathcal I.
}
\tag{12}
$$

Only the reduced positive-child part is asserted in (11)–(12). The original atomic propagation would generally have outgoing outer waves and is treated in its two-sided sandwich below.

Fourier transformation in \(y\) gives the exact factorization

$$
\mathcal T_E^\pm
=\mathcal A_E^\pm(D_y)m(x,y),\qquad
\mathcal A_E^\pm(p)
=\mathcal A^\pm(E-|p|^2/2).
\tag{13}
$$

Equation (7) says that this is a continuous, compact-operator-valued symbol vanishing at \(|p|=\infty\). The properties are uniform for \(E\in\mathcal I\).

Let \(\chi_R(y)\) equal one for \(r_y\le R\) and vanish for \(r_y\ge2R\). On the input of \(m(1-\chi_R)\), equation (4) gives \(r_x\ge c_-R\). Since an inner cutoff commutes with the outer Fourier multiplier,

$$
\begin{aligned}
\|\mathcal T_E^\pm(1-\chi_R)\|
&\le
\sup_p
\|\mathcal A_E^\pm(p)\mathbf1_{\{r_x\ge c_-R\}}\|
\,\|m\|\\
&\longrightarrow0
\end{aligned}
\tag{14}
$$

uniformly in \(E\). This is where the actual conic placement is used. Neither the product resolvent nor the compact child localizer is assigned the original conic support.

For fixed \(R\), the operator \(\mathcal A_E^\pm(D_y)\chi_R\) is compact. To prove it, approximate its symbol in the uniform operator norm by a finite sum
\[
\sum_j f_j(p)K_j,
\]
where \(f_j\) is compactly supported in momentum and \(K_j\) has finite rank between the child spaces. Such an approximation follows from (7), compactness of the momentum support after truncation, and a finite partition of unity. Each \(f_j(D_y)\chi_R\) is Hilbert–Schmidt on the scalar outer space, since both \(f_j\) and \(\chi_R\) are in \(L^2\). Tensoring with \(K_j\) preserves compactness. Uniform symbol approximation proves the claim. Multiplication on the right by the bounded \(m\) preserves compactness.

Equation (14) now proves (12). Norm continuity in \(E\) follows from joint norm continuity of the symbol on bounded momentum sets, its uniform vanishing at large momentum, and the uniform tail approximation (14).

The proof also supplies selected nonreal-to-boundary norm convergence for (11). It is not a compactness assertion for an outer Fourier multiplier alone: the bounded outer input cutoff is essential, and the conic input-tail argument justifies its removal.

## Weighted product graph

The localized theorem supplies the inner half-weight needed in the actual defect form. For every \(\alpha>1\), including \(\alpha=5/4\), the three maps

$$
\boxed{
\rho^{-\alpha}(1,Q_3,\nabla_y)\,
Q(L-E\mp i0)^{-1}Q\eta_+(h)U_e\sqrt v
\quad\text{are compact and norm continuous on }\mathcal I.
}
\tag{14a}
$$

The notation denotes the direct sum of the Hilbert component, the child-charge component and the nine outer derivative components. Equivalently the response is compact in the inner-weighted complete product charge graph. Moving the scalar weight through the charge changes only an additional bounded multiplication term with a stronger inverse radius.

The required global estimate comes directly from weighted energy testing. In a child fiber let
\[
u=Q(h-z)^{-1}Q\eta_+(h)U_e r_x^{-1}f,\qquad w=\rho^{-1}.
\]
The critical estimate, together with the gapped low-\(\lambda\) range, bounds \(\|wu\|\) uniformly for \(\operatorname{Re}z\le E_*\). The source \(g=(h-z)u\) is bounded in \(L^2\). The exact scalar charge localization identity gives

$$
\|Q_3(wu)\|^2
=\operatorname{Re}\langle wu,wg\rangle
+\operatorname{Re}z\,\|wu\|^2
+\|[Q_3,w]u\|^2.
\tag{14b}
$$

Since \([Q_3,w]=O(\rho^{-2})\), this bounds both \(Q_3(wu)\) and \(wQ_3u\). Use bounded outer cutoffs first, then pass to the selected boundary. No child angular kinetic estimate or unweighted child derivative bound is substituted for the charge identity.

For bounded outer momentum the same estimate controls the product graph. For large \(|p|\), the child parameter is \(\lambda=E-|p|^2/2<0\), and the spectral theorem gives
\[
\|(h-\lambda)^{-1}\eta_+(h)\|=O(|p|^{-2}),\qquad
\|h^{1/2}(h-\lambda)^{-1}\eta_+(h)\|=O(|p|^{-1}).
\]
The outer derivative adds only \(|p|\). Thus the localized graph-valued symbols are compact, norm continuous, and vanish at high momentum, exactly as required in (13).

Let \(\zeta_L(\rho)=1\) for \(\rho\le L\) and vanish for \(\rho\ge2L\). The global critical graph bound just established gives

$$
\left\|
(1-\zeta_L)\rho^{-\alpha}(1,Q_3,\nabla_y)
Q(L-E\mp i0)^{-1}Q\eta_+(h)U_e\sqrt v
\right\|
\le C L^{1-\alpha}.
\tag{14c}
$$

The factor \(m=r_x\sqrt v\) is bounded and is placed after the complete Fourier multiplier when applying this bound. Each compactly localized graph leg is covered by (12), its first-order localizer version, and the bounded/high-momentum split for \(\nabla_y\). Equation (14c) proves (14a) by norm approximation. At \(\alpha=5/4\), the inner truncation error is \(O(L^{-1/4})\).

## Free fine leg

For the complete finite positive leaf let \(L_f=e+T_x+T_y\), with \(x,y\in\mathbb R^9\). The same proof gives, for every \(p>1\),

$$
\boxed{
r_x^{-p}(1,\nabla_x,\nabla_y)
(L_f-E\mp i0)^{-1}\sqrt v
\quad\text{compact and norm continuous for }E\in\mathcal I.
}
\tag{14d}
$$

There is no low-energy exclusion in (14d). The inner free nine-dimensional inverse has the uniform critical bound and selected strong limits at every scalar energy, including zero. Compact inner localization therefore gives the compact, norm-continuous one-leg family exactly as in (7)–(10). Outer Fourier transformation, the conic input-tail argument and the compact-valued symbol approximation prove its localized version. The free weighted energy identity and its massive high-momentum estimate remove the inner cutoff with norm error \(O(L^{1-p})\), as in (14b)–(14c). These are already established free inputs; no child zero-energy theorem is invoked.

Consequently, if an actual coefficient \(C(z)\) has the displayed bounded weighted graph map
\[
C(z)r_x^p:H^1_{x,y}(\mathscr F_e)\longrightarrow\mathscr K,
\qquad 1<p<3/2,
\]
with the admitted reflected boundary continuity, then \(C(z)R_f(z)\sqrt v\) is compact and norm continuous. Scalar weight commutators put \(r_x^{-p}R_f\sqrt v\) in the full first graph by (14d), so this is an ordinary bounded-map/compact-map composition. This applies in the actual slots where \(C\) is the low-child part of \(U_d\), or a finite positive point part of \(U_d\): the former uses the \(3/2\) low-column graph bound in [low child closed leaf](su4-low-child-closed-leaf.md), and the latter uses positive eigenvector moments for \(P U_e\) together with the \(3/2\) complementary dressing graph bound. Fixed fine energy factors, when required by a dressing estimate, remain in those displayed slots. The corollary does not upgrade an energy-filtered coefficient bound to an unfiltered one or assign a \(5/2\) gain to the low dressed column.

## Positive atom in the original Born sandwich

Let \(P_\mu\) be a complete positive child eigenspace with \(0<\mu\le E_*+1\). There are finitely many such spaces in the fixed window. Define its actual extracted vectors by

$$
\varphi_\mu=U_e^*P_\mu:
\operatorname{Ran}P_\mu\longrightarrow\mathscr F_e.
\tag{15}
$$

The known positive child moments and weighted extraction give, for a fixed \(q>0\) below the available moment endpoint,

$$
\|r_x^q\varphi_\mu\|<\infty.
\tag{16}
$$

Let
\[
B_\mu(y)=P_\mu U_e\sqrt{v(\,\cdot\,,y)}.
\]
Equation (4) and (16) imply the operator-valued estimate

$$
\boxed{
\|r_y B_\mu(y)\|
\le C_q r_y^{-q}.
}
\tag{17}
$$

The original atomic contribution to the Born sandwich is exactly

$$
\mathfrak B_\mu^\pm(E)
=B_\mu^*(T_y+\mu-E\mp i0)^{-1}B_\mu.
\tag{18}
$$

Choose \(1<s<1+q\), and put \(D_{\mu,s}(y)=r_y^sB_\mu(y)\). This is bounded and tends to zero in operator norm as \(r_y\to\infty\). Hence

$$
\mathfrak B_\mu^\pm(E)
=D_{\mu,s}^*
\bigl[r_y^{-s}(T_y+\mu-E\mp i0)^{-1}r_y^{-s}\bigr]
D_{\mu,s}.
\tag{19}
$$

The middle operator acts in nine free dimensions with the finite fiber \(\operatorname{Ran}P_\mu\). It is compact and norm continuous through \(E=\mu\), by the stronger-than-critical free theorem. Thus (19) is compact and norm continuous on the complete original source space. The finite sum over positive atoms has the same property.

This argument never regards \(P_\mu(h+T_y-E\mp i0)^{-1}\) as an unweighted outer inverse. The two physical Born factors and the positive child moments are both retained. The zero atom and low child continuum are left to the separate low-energy block; no ground-state existence or moment hypothesis is inserted here.

## Use in the actual comparison

The result applies to each compact inner localizer arising after truncating an inner-gain factor in the actual matched defect \(F_c\). Corollary (14a) includes its \(5/4\) inner half-weight directly in the full product charge graph. The relevant localization is in the full physical child configuration. A cutoff only in the free coordinate \(x\) would not, by itself, supply the local elliptic compactness used above.

For example, on a legitimate full-support dressed opening, write
\[
(h+T_y-z)U_d
=U_e(e+T_x+T_y-z)+F_c,\qquad U_e^*U_d=1.
\]
With \(q=Q\eta_+(h)\), \(R_q=q(h+T_y-z)^{-1}\), and \(R_f=(e+T_x+T_y-z)^{-1}\), the exact identity is

$$
U_e^*R_qU_e-R_f
=-U_e^*(1-q)U_dR_f-U_e^*R_qF_cR_f.
\tag{20}
$$

Choose \(\eta_+=1-\eta_{\rm low}^2\) if desired. Then \(1-q=\eta_{\rm low}^2+P(1-\eta_{\rm low}^2)\), so the complement has exactly a low-energy part and a finite positive point part. The child factor equals one at high energy; no additional high-energy intertwining remainder is introduced.

The left defect leg in the second term is now controlled by (12) or directly by (14a), and the original positive atomic Born contribution is controlled by (19). A first-order localizer is permitted, so the result can be used in the product charge graph. A bounded middle factor may retain its actual dependence on outer momentum; it is not required to be compact, provided the compact leg occurs with the exact established bounded graph mappings.

To complete the full comparison one must still insert the actual two-sided inner-gain factorization of \(F_c\), its radial tails, the finite point part of \((1-q)U_dR_f\), the low child-energy block, and the existing fine inverse, in their correct slots. The global dressed identity in (20) also requires the whole-support section extension discussed in the factorization note. None of these is replaced by the word “compact.”

The new conclusion is the missing actual positive-child propagation step: a conic input can propagate through the unrestricted deep SU(3) continuum and still give the compact local defect leg (12). Its proof uses the true critical child inverse, local ellipticity and compact-valued outer Fourier calculus. It does not approximate the child continuum by eigenvectors, change the narrow incidence angle, or assume that propagation remains inside a comparable cone.
