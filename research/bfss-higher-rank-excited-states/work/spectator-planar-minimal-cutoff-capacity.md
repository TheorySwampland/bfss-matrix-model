# Planar minimal-domain cutoff capacity

Date: 2026-10-22. Batch: 079. Status: an actual graph-approximation criterion for the realized Poisson matching class, with a sharp criterion for a specified separated scalar-profile family. New deductions await independent review. The unit [ENTRY](../ENTRY.md) was read fully.

The accepted [Poisson incoming admissibility](spectator-planar-poisson-incoming-admissibility.md) supplies a realized full-operator matching field \(u\in D(P_{\max})\). Its complete physical Poisson germs, volume sources, unmatched-interface sources, finite-order errors and bounded-overlap cover remain part of the input. The accepted endpoint conclusion is not used to identify \(D(P_{\max})\) with \(D(P_{\min})\).

The companion [weighted port gain](spectator-planar-weighted-port-gain.md) analyzes a stronger sufficient regime in which complete weighted outgoing observation and the actual matching-source budget allow an abrupt cutoff. The scalar-capacity criterion below does not require that stronger regime.

## Result

Let \(G=(V,E)\) be the graph of the actual Poisson realization. Vertices are its finite flow pieces, and an edge records a shared physical germ collar. Every lateral, Cartesian and rest continuation used by the realization is included. A missing continuation remains an unmatched physical source or an additional edge; it is not erased by calling a radial trace internal.

For an edge at homogeneous scale \(R_e\), let \(a_e\) be its complete positive-flux germ amplitude and put
\[
c_e=h^2R_e\|a_e\|^2.
\tag{1}
\]
The full Clifford and inherited coefficient norm is used in (1). The actual source Gram of a fixed unit-jump collar is uniformly comparable to this quantity.

Consider finite-support scalar vertex profiles
\[
0\leq\chi_v\leq1,\qquad
\mathcal E_c(\chi)
=\sum_{\{v,w\}\in E}c_{\{v,w\}}|\chi_v-\chi_w|^2.
\tag{2}
\]
Profiles must preserve all physical identifications: cells identified by an inherited symmetry receive the same scalar coefficient.

If there is a sequence of such profiles with
\[
\chi^{(n)}_v\longrightarrow1
\quad\text{for every fixed }v,
\qquad
\mathcal E_c(\chi^{(n)})\longrightarrow0,
\tag{3}
\]
then the actual realized field belongs to the minimal domain:
\[
\boxed{u\in D(P_{\min}).}
\tag{4}
\]
The criterion keeps every germ interface. In general it is sufficient; a necessity statement requires the additional lower source-Gram condition specified below.

For an isolated radial chain, the optimal transition energy is an elementary resistance sum. In particular, an actual chain with
\[
\|a_j\|^2\asymp R_j^{-1}
\]
admits long compact tapers with graph error tending to zero, although its abrupt radial-cut error need not tend to zero.

## Physical realization

Retain the complete quartic normal operator
\[
P=P_h-\zeta h^{4/3}
=-\frac{h^2}{2}\operatorname{div}(G\nabla)
+V_4(q)+hF(q)-\zeta h^{4/3},
\qquad F(q)=F(q)^*,
\tag{5}
\]
with constant real principal matrix \(G\), all forty-five configuration variables and the full finite coefficient fiber. No scalar reducing sector is selected.

The realization has at most a uniformly bounded number of fixed finite normalized pieces per dyadic scale. Their physical configuration supports satisfy \(|q|\asymp R\), and their proper realizations have bounded overlap. Shared collars therefore connect comparable scales and have uniformly bounded local overlap. Any exterior portion outside this cover needs its own mass, source and overlap budget before this note applies to the complete field.

For the physical unit-flux Poisson operator on one such piece,
\[
\mathcal K_{h,R}^{(N)}
=R^{-1/2}\mathcal S_R
\mathcal K_{h/R^3}^{(N)}\mathcal V_R^*,
\]
the accepted construction gives
\[
\|\mathcal K_{h,R}^{(N)}a\|
\leq CR^{-1/2}\|a\|,
\qquad
\|P\mathcal K_{h,R}^{(N)}a\|_{\rm interior}
\leq C_Nh^{N+1}R^{1/2-3N}\|a\|.
\tag{6}
\]
For a physical volume source on the same finite piece, the zero-entrance source operator has norm at most \(C/(hR)\).

All these are estimates for the actual finite nonlinear flow, with its complete Hermitian transport. They include the spectral shift in (5).

## Unit-jump source

Choose a fixed smooth transition \(\vartheta\) on a complete shared collar. In normalized coordinates its derivative lies inside a compact transverse flow box, and the same transition and canonical frame are used on both incident pieces. The physical cutoff is its dilation \(\vartheta_R\).

For the homogeneous common germ, exact dilation gives
\[
[P,\vartheta_R]\mathcal K_{h,R}^{(N)}a
=R^{7/2}\mathcal S_R
[P_\varepsilon,\vartheta]
\mathcal K_\varepsilon^{(N)}\mathcal V_R^*a,
\qquad \varepsilon=h/R^3.
\tag{7}
\]
In the full first-order flow model, the leading source is
\[
-i\varepsilon\,\vartheta'(s)\,U(s)a,
\]
with the actual elliptic factor restored. The full matrix \(U(s)\) is unitary. Its finite collar length, the nonzero crossing factor, and the compact elliptic bounds give
\[
\|[P,\vartheta_R]\mathcal K_{h,R}^{(N)}a\|
\leq Ch\sqrt R\,\|a\|.
\tag{8}
\]
On a collar chosen to contain a complete nonzero transition, with no omitted input preimage, its exact source Gram satisfies
\[
c_0h^2R\|a\|^2
\leq
\|[P,\vartheta_R]\mathcal K_{h,R}^{(N)}a\|^2
\leq
C_0h^2R\|a\|^2
\tag{9}
\]
for sufficiently small \(\varepsilon\), after including the finite-order correction in that Gram. This is a local edge statement. It does not give a lower bound for a coherent sum of sources on different edges.

If the two adjacent scalar values are \(\chi_v,\chi_w\), the source (7) is multiplied by \(\chi_v-\chi_w\). Thus its squared cost is comparable to (1) times \(|\chi_v-\chi_w|^2\). A zero-amplitude edge has zero conductance.

The same cutoff acting on an inhomogeneous local field costs at most a constant times its actual \(L^2\) source norm:
\[
hR\,\|\mathcal T_{h,R}f\|
\leq C\|f\|.
\tag{10}
\]
An unmatched shared germ \(d_e\) has the already retained source \(h\sqrt{R_e}\,d_e\). These terms belong to the physical source budget, not to an unrecorded zero-conductance edge.

## Scalar profile assembly

Use the same actual Poisson partition and shared-collar transitions that realize \(u\). Multiply the contribution of vertex \(v\) by \(\chi_v\), and denote the resulting field by \(u_\chi\).

On an exactly matched collar, the two common-germ cutoff sources have opposite signs. Their weighted sum is therefore
\[
(\chi_v-\chi_w)S_e,
\tag{11}
\]
where \(S_e\) is the actual unit-jump source in (7). At a multiple overlap, a finite subordinate partition supplies the same edge regrouping; all resulting collars are retained. In a proper phase-space realization the partition identity has its prescribed finite-order remainder, which is kept below.

Consequently the graph difference has the form
\[
P(u_\chi-u)
=
\sum_{e=\{v,w\}}(\chi_v-\chi_w)S_e
+\mathcal R_\chi.
\tag{12}
\]
Here \(\mathcal R_\chi\) contains the actual volume-source tails, inhomogeneous collar terms, unmatched-germ source tails, and finite-order realization tails. Their coefficients are bounded by fixed multiples of \(|1-\chi_v|\) or \(|\chi_v-\chi_w|\).

The accepted realization budgets imply
\[
\|\mathcal R_{\chi^{(n)}}\|\longrightarrow0
\tag{13}
\]
for every sequence of profiles in \([0,1]\) tending pointwise to one. This is dominated convergence in the bounded-overlap physical source sum. In particular, the finite-order terms obey the summable estimate
\[
\sum_v h^{2N+2}R_v^{1-6N}\|a_v\|^2<\infty,
\qquad N\geq1,
\tag{14}
\]
for the bounded internal amplitudes of the accepted class. The outgoing and incoming face data and any additional piece amplitudes retain their stated budgets.

The lower scalar commutator terms also remain controlled. For example, the second derivative of a fixed normalized configuration cutoff contributes \(O(h^2R^{-5/2})\|a\|\), which is smaller than (8) by \(h/R^3\). Its squared shell sum is bounded by \(Ch^4\sum R^{-5}\|a\|^2\). No unweighted tail of the wider field is inserted in (13).

Proper bounded overlap and (8) give
\[
\left\|
\sum_e(\chi_v-\chi_w)S_e
\right\|^2
\leq C\mathcal E_c(\chi).
\tag{15}
\]
Combining (12)–(15) proves graph convergence when (3) holds.

The bulk convergence is separate and automatic for these profiles:
\[
\|u_{\chi^{(n)}}-u\|\longrightarrow0.
\tag{16}
\]
Indeed the physical piece norms are dominated by the summable bulk budgets \(R_v^{-1}\|a_v\|^2\) and \((hR_v)^{-2}\|f_v\|^2\), with the same proper overlap. This is precisely why bounded internal amplitudes can be used.

## Compact approximation on the actual domain

A finite-support profile uses only finitely many physical pieces, so \(u_\chi\) has compact configuration support. The source construction above places it in \(D(P_{\max})\). It need not already be smooth.

For the actual operator (5), every compactly supported maximal-domain field can be approximated in graph norm by compact smooth physical fields. To see this, let \(\rho_\delta\) be a radial compact mollifier. The constant second-order part commutes with convolution. On a fixed compact neighborhood of the support, the matrix potential
\[
W(q)=V_4(q)+hF(q)-\zeta h^{4/3}
\]
is smooth and bounded. Hence
\[
P(\rho_\delta*v)
=\rho_\delta*(Pv)
+W(\rho_\delta*v)-\rho_\delta*(Wv),
\tag{17}
\]
and the last two terms tend to zero in \(L^2\). The support remains compact. Radial convolution preserves the inherited equivariance under the orthogonal configuration action, while acting as the identity on the finite fiber.

Thus \(u_\chi\in D(P_{\min})\). Equations (12)–(16), followed by closedness of \(P_{\min}\), prove (4).

This step uses the actual constant principal coefficients. It does not infer local elliptic regularity for an indefinite operator, and it does not assume joint weighted-core density.

## Radial resistance

For a single radial chain write \(c_j=h^2R_j\|a_j\|^2\). Prescribe \(\chi_j=1\) through vertex \(m\) and \(\chi_j=0\) from vertex \(n+1\) onward. If \(c_j>0\) on the transition, Cauchy–Schwarz gives
\[
1
=\left|\sum_{j=m}^n(\chi_j-\chi_{j+1})\right|^2
\leq
\left(\sum_{j=m}^n c_j|\chi_j-\chi_{j+1}|^2\right)
\left(\sum_{j=m}^n c_j^{-1}\right).
\]
Equality is attained by the resistance-weighted drops
\[
\chi_j-\chi_{j+1}
=
\frac{c_j^{-1}}{\sum_{k=m}^n c_k^{-1}}.
\]
Therefore
\[
\boxed{
\inf\mathcal E_c(\chi)
=
\left(\sum_{j=m}^n c_j^{-1}\right)^{-1}.
}
\tag{18}
\]
A zero-conductance edge permits a zero-cost drop across that edge. The criterion is applied beyond every fixed compact initial segment; an isolated zero edge does not settle a separate infinite component beyond it.

For an eventually positive chain, compact profiles satisfying (3) exist exactly when
\[
\sum_{j\geq m}\frac1{h^2R_j\|a_j\|^2}
=\infty
\tag{19}
\]
for every fixed \(m\). This is an exact assertion about the scalar profile energy. Its implication for the actual field is the sufficient theorem above.

At the critical size
\[
\|a_j\|^2\asymp R_j^{-1},
\]
one has \(c_j\asymp h^2\). A taper across \(L\) successive dyadic edges has
\[
\mathcal E_c(\chi)\leq Ch^2/L\longrightarrow0.
\tag{20}
\]
An abrupt cut has energy comparable to \(h^2\), so abrupt-cut failure does not obstruct the long-taper proof of minimal-domain membership.

More generally, if an actual chain has \(\|a_j\|^2\asymp R_j^{-\beta}\), its scalar capacity vanishes for \(\beta\geq1\). For \(0<\beta<1\), the endpoint amplitudes still tend to zero, but the resistance sum is finite and this scalar-profile criterion fails. These are conditional profile diagnostics, not a construction of BFSS states with those coefficient sequences.

## Complete finite-width network

Suppose the actual realization has a dyadic level function and every shared collar joins levels at distance at most a fixed integer \(M\). Let
\[
C_k=\sum_{\substack{e=\{v,w\}\\
\min(j(v),j(w))\leq k<\max(j(v),j(w))}}c_e.
\tag{21}
\]
The sum includes every physical edge crossing that level, including lateral, Cartesian and rest continuations.

Assign the same radial value \(\phi_k\) to every vertex of level \(k\). Since
\[
|\phi_{j(v)}-\phi_{j(w)}|^2
\leq M\sum_{k\ {\rm crossed\ by}\ e}
|\phi_k-\phi_{k+1}|^2,
\]
one obtains
\[
\mathcal E_c(\chi)
\leq M\sum_k C_k|\phi_k-\phi_{k+1}|^2.
\tag{22}
\]
Thus divergence of the full level-resistance sum \(\sum_k C_k^{-1}\) is a sufficient condition for (3), with the same zero-edge qualification as above.

This radial condition is only sufficient for a network: profiles varying between different branches may do better. Edges within one level have zero jump for this particular profile, because the same scalar is assigned on both sides. An exterior component not covered by the finite-width realization cannot be omitted from (21); it needs its own capacity and source analysis.

## Spectral-scale source budget

For a family \(u_h\) of realized fields, a cutoff that merely makes the graph error small at fixed \(h\) need not preserve the desired spectral-scale residual. The actual sufficient budget is
\[
\mathcal E_{c_h}(\chi_h)^{1/2}
+\|\mathcal R_{\chi_h}\|
=o(h^{4/3}),
\qquad
\|u_{\chi_h}-u_h\|=o(1).
\tag{23}
\]
The subsequent compact mollification is chosen with another \(o(h^{4/3})\) graph error and \(o(1)\) bulk error. If \(\|u_h\|=1\) and \(\|Pu_h\|=o(h^{4/3})\), the normalized compact physical approximants then retain that same residual scale.

When the zero-capacity criterion and the physical summability assumptions hold for each \(h\), such a diagonal choice exists: first exhaust a finite core so that the actual bulk and source tails are below prescribed tolerances, then choose a finite capacity profile with energy below the square of the graph tolerance. The capacity statement is applied to the complete field and every edge, not just the radial retained component.

For the critical ray with the uniform bound \(c_j\leq C h^2\), the \(L\)-cell taper in (20) has commutator norm at most \(Ch/\sqrt L\). Therefore
\[
L(h)\gg h^{-2/3}
\tag{24}
\]
makes this term \(o(h^{4/3})\). If instead \(c_j\leq K_hh^2\), the corresponding requirement is \(L(h)\gg K_hh^{-2/3}\). The actual volume-source, unmatched-germ and finite-order tails must separately meet (23).

This diagonal argument gives no uniform upper bound on the outer cutoff radius. It concerns the actual quartic normal operator (5). It does not extend a BFSS normal approximation uniformly to those potentially large radii.

## Necessity boundary

Bounded overlap alone proves (15), not its reverse. Different physical edge sources can interfere. Accordingly, failure of the conductance criterion does not in general prove failure of scalar graph approximation.

For a specified profile family with mutually separated derivative collars, or with a proved uniform positive lower source Gram, one additionally has
\[
\left\|
\sum_e(\chi_v-\chi_w)S_e
\right\|^2
\geq c\mathcal E_c(\chi)-o(1)
\tag{25}
\]
along profiles tending to one. The \(o(1)\) contains only the already summable physical tail errors. Separated radial collars in the actual finite Poisson chain provide such a realization through (9), with their proper off-diagonal errors retained.

Under this extra condition, (12)–(13) show that graph convergence within this chosen scalar-profile family requires \(\mathcal E_c(\chi)\to0\). Thus (19) is sharp for that family.

It still does not characterize \(D(P_{\min})\) among all possible approximations. A general compact-core approximation may change the field by more than multiplication of its fixed Poisson germs by scalar vertex values. No necessity assertion for that larger class is made.
