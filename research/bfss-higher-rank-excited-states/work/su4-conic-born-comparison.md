# SU(4) conic Born comparison

Date: 2026-10-20. Batch: 064. Status: a compact, norm-continuous comparison between the actual complete-child Born sandwich and its free fine counterpart, for the original comparable transition with arbitrary fixed strength. The selected Born equation is Fredholm of index zero at every real energy in the fixed window. This is a global complete-child comparison; it does not yet identify its finite kernel or invert the full coupled interface. The unit [entry](../ENTRY.md) was reread in full.

The inputs are the actual [whole fine leaf extension](su4-whole-fine-leaf-extension.md), [positive-child conic propagation](su4-positive-child-conic-propagation.md), and [low-child closed-leaf estimate](su4-low-child-closed-leaf.md). The original source amplitudes and their discrepancy remain those of the extension note. No source weight or incidence angle is changed.

## Actual comparison operator

Fix a complete positive SU(2) eigenspace at energy \(e>0\). Write

$$
h=H_3,\qquad
L=h+T_y,\qquad
l=e+T_x+T_y,
\qquad x,y\in\mathbb R^9.
\tag{1}
$$

The coarse Hilbert space contains the complete actual \(H_3\); the fine space
\(\mathscr F=L^2_{x,y}(\mathscr E_e\otimes\mathscr C)\)
has the complete finite leaf and its center Clifford factor. Put
\(\rho=\langle X_3\rangle\), \(r_x=\langle x\rangle\), and
\(r_y=\langle y\rangle\).

Keep the actual nonnegative Born multiplier

$$
v=\frac12|\nabla\theta|^2,\qquad
\operatorname{supp}v
\subset\{c_-r_y\le r_x\le c_+r_y\},
\qquad v\le C r_y^{-2}.
\tag{2}
$$

The constants in (2) can depend on the original narrow transition. In particular \(C\) need not be small.

Use the normalized finite-leaf section from the extension note, and introduce a fixed child radial cutoff \(\chi\), equal to one on the entire support of \(v\), and supported where that exterior section and its dressing are defined. Extend

$$
U=U_e\chi,\qquad
D(z)=U_{d,e}(z)\chi
\tag{3}
$$

to the complete product spaces. The global identities are

$$
\begin{aligned}
(L-z)D(z)&=U(l-z)+F(z),\\
U^*D(z)&=\chi^2,\\
F(z)&=F_e(z)\chi+U_e[l,\chi].
\end{aligned}
\tag{4}
$$

The last term is retained. Its input center lies in a fixed inner annulus and its physical child output lies in a bounded region, while its \(y\) spectator remains unrestricted. It is not declared compact before propagation.

The point of the fixed cutoff is that (4) holds for every fine input, including a propagated input that has left the original conic source support. Nevertheless

$$
\sqrt v\,\chi^2=\sqrt v
\tag{5}
$$

holds exactly. Thus the auxiliary inner Gram defect drops out in the Born comparison below. A global isometry on an inadmissible child collision region is not required.

Define the selected sandwiches, initially at nonreal \(z\), by

$$
\begin{aligned}
\mathfrak B(z)&=\sqrt v\,U^*(L-z)^{-1}U\sqrt v,\\
\mathfrak B_f(z)&=\sqrt v\,(l-z)^{-1}\sqrt v.
\end{aligned}
\tag{6}
$$

Both are uniformly bounded on the ordinary fine Hilbert space in the fixed energy window. For example, \(U\) commutes with outer multipliers and \(r_yU\sqrt v\) is bounded, so the complete free-\(y\) critical estimate controls the first line. Its child operator is exactly \(H_3\). The second line has the same bound with the independent inner free operator. Their selected critical families are strongly continuous; critical norm continuity at \(E=e\) is not presumed.

## Compact comparison

For either physical side and every real energy in the fixed window,

$$
\boxed{
\mathfrak B^\pm(E)-\mathfrak B_f^\pm(E)
\ \text{is compact on }\mathscr F
\ \text{and is norm continuous in }E.
}
\tag{7}
$$

The statement includes nonreal-to-boundary norm convergence of the difference. All actual child atoms and continua are retained.

Here is the decomposition that proves it. Choose a real smooth \(\eta\), equal to one near zero and supported below \(e/2\). Choose the fixed finite actual positive point projection \(P\) so that every child atom in the relevant positive on-shell window, outside the region where \(\eta=1\), is included. Put

$$
Q=1-P,\qquad
q=Q(1-\eta(h)^2),\qquad
1-q=\eta(h)^2+P(1-\eta(h)^2).
\tag{8}
$$

The function in \(q\) equals one at high child energies. Those energies are gapped from the total window and need no additional point subtraction. The low child sector, including zero and its complete continuum, is the first term in \(1-q\).

Let \(R=(L-z)^{-1}\) and \(R_f=(l-z)^{-1}\). Equation (4) gives

$$
R U=D R_f-RF R_f.
\tag{9}
$$

Since \(q\) commutes with \(R\), (5) and (9) imply the exact identity

$$
\boxed{
\begin{aligned}
\mathfrak B-\mathfrak B_f
={}&
\sqrt v\,U^*(1-q)R U\sqrt v\\
&-\sqrt v\,U^*(1-q)D R_f\sqrt v\\
&-\sqrt v\,U^*qR F R_f\sqrt v .
\end{aligned}
}
\tag{10}
$$

No spectral cutoff has been commuted through \(U\), \(D\), \(v\), or \(F\).

## Low and point contribution

The first line of (10) splits exactly according to (8). Its low part is

$$
\sqrt v\,U^*\eta(h)R\eta(h)U\sqrt v.
\tag{11}
$$

The actual gapped positive-leaf calculation proves that
\(\eta(h)U\) gains \(3/2\) child weights. On the cone (2), multiplication by \(\sqrt v\) supplies one further total weight. The low-child note uses the complete free-\(y\) inverse, with compact energy-normalized end factors, to prove that (11) is compact and norm continuous through every total energy. It uses no zero-energy LAP for \(H_3\).

For a positive child point space \(P_\mu\), the actual extracted vectors \(U^*P_\mu\) have a positive \(x\)-moment. The two conic Born factors therefore improve the outer weight past one. The exact atomic term is

$$
\bigl(P_\mu U\sqrt v\bigr)^*
(T_y+\mu-z)^{-1}
\bigl(P_\mu U\sqrt v\bigr).
\tag{12}
$$

The stronger-than-critical nine-dimensional free theorem makes (12) compact and norm continuous, including at \(E=\mu\). This is a two-sided sandwich statement. An atomic outer resolvent is not treated as an unweighted one-leg map.

For the second line of (10), choose

$$
1<p<\frac32.
\tag{13}
$$

The actual low-energy result and the complementary correction estimate give
\((1-q)D(z)r_x^p\) as a uniformly bounded map from the fine first form graph to the coarse Hilbert space. For the low component this uses the proved \(3/2\) gain of \(\eta(h)U\) and of \(V_e\), with the latter retaining its form-graph input. For the finite point component it uses the positive child moments and the same \(V_e\) bound.

The free conic propagation corollary gives

$$
r_x^{-p}R_f^\pm(E)\sqrt v:
\mathscr F\longrightarrow\mathcal V_f
\quad\text{compact and norm continuous}.
\tag{14}
$$

Thus the second line of (10) is compact and norm continuous. The dependence of \(D\) on \(z\) and on outer momentum remains in its bounded coefficient. It is norm continuous in the indicated graph maps because it is formed with the single gapped fast inverse. No \(5/2\) gain is assigned to the dressed column itself.

## Genuine source contribution

Choose a smooth fixed fine energy factor \(f(l)\), equal to one on a neighborhood of the total energy window. The actual extension supplies two different estimates, used in their proper slots:

$$
\begin{aligned}
F(z)f(l)
&=\rho^{-5/4}\,\mathcal C(z,D_y)\,r_x^{-5/4},
&\mathcal C&:\mathcal V_f\to\mathcal V_c^*,\\
F(z)&=\rho^{-1}\mathcal C_1(z,D_y),
&\mathcal C_1&:\mathcal V_f\to\mathcal V_c^*.
\end{aligned}
\tag{15}
$$

The coefficients and their reflected adjoints are uniformly bounded. The first is the actual filtered \(5/2\) source estimate. The second is the weaker, unfiltered gain-one form estimate, obtained from the complete charge defect and the gain-one form bound of \(V_e\). The fixed inner commutator in (4) satisfies both weighted estimates without making its spectator compact.

For the energy-localized part of the third line of (10), the exact product is

$$
\bigl[\rho^{-5/4}R(\bar z)qU\sqrt v\bigr]^*
\mathcal C(z,D_y)
\bigl[r_x^{-5/4}R_f(z)\sqrt v\bigr].
\tag{16}
$$

The first bracket is the actual compact conic-to-deep product-graph leg. Its proof uses the true reduced critical \(H_3\) inverse, compact-valued outer Fourier calculus, and the conic input tail. Its inner truncation error is \(O(A^{-1/4})\). The second bracket is the compact free fine leg. Therefore (16) is compact and norm continuous, although \(\mathcal C\) itself can persist in \(y\).

For the remaining energy block put

$$
R_{\rm off}(z)=(1-f(l))(l-z)^{-1}.
\tag{17}
$$

Its spectral multiplier is smooth through the target window and has order minus one in the free energy. Hence

$$
R_{\rm off}(z)\sqrt v:
\mathscr F\longrightarrow\mathcal V_f
\quad\text{is compact and norm continuous}.
\tag{18}
$$

To see compactness directly, the tail of \(\sqrt v\) is small in the complete fine radius, while the fine fiber is finite dimensional. On a bounded input region the adjoint local \(H^2\)-to-\(H^1\) Rellich argument applies. Its first-graph norm depends continuously on \(z\), since the spectral gap is fixed.

The unfiltered estimate in the second line of (15) now gives the factorization

$$
\sqrt v\,U^*qR F R_{\rm off}\sqrt v
=
\bigl[\rho^{-1}R(\bar z)qU\sqrt v\bigr]^*
\mathcal C_1(z,D_y)R_{\rm off}(z)\sqrt v.
\tag{19}
$$

The critical left leg is uniformly bounded on the complete product form graph, with selected strong continuity and reflected continuity. This follows from the positive-child critical estimate and its energy-testing/duality extension; its low child spectrum has already been removed by \(q\). The last factor is compact and norm continuous by (18). Uniform strong continuity on the compact image proves norm continuity of (19). This argument does not claim a \(5/2\) unfiltered estimate or move \(f(l)\) through the source.

Equations (11)–(19) prove (7).

## Actual Fredholm consequence

The positive Born perturbation of the complete product is

$$
L_v=L+UvU^*.
\tag{20}
$$

Its selected coefficient equation is

$$
\mathcal F_v^\pm(E)
=1+\mathfrak B^\pm(E).
\tag{21}
$$

For every real \(E\) in the fixed window, (21) is Fredholm of index zero on the ordinary fine Hilbert space.

At the fine opening \(E=e\), the free comparator is a bounded nonnegative operator:

$$
\mathfrak B_f(e)
=\sqrt v\,(T_x+T_y)^{-1}\sqrt v\ge0,
\qquad
1+\mathfrak B_f(e)\ge1.
\tag{22}
$$

It has its form-selected Newton meaning. The critical free bound proves boundedness; (22) proves bounded invertibility of \(1+\mathfrak B_f(e)\). Equation (7) therefore proves the Fredholm assertion at the opening, for arbitrary strength of \(v\).

At \(E\ne e\), \(\mathfrak B_f^\pm(E)\) itself is compact. For positive free energy, choose a free LAP exponent strictly between \(1/2\) and one. The factors \(\sqrt v=O(\langle x,y\rangle^{-1})\) leave a strictly positive exterior truncation margin, while local ellipticity gives compactness on bounded regions. At negative free energy the gapped inverse gives the same conclusion directly. Thus (7) makes (21) the identity plus a compact operator there.

This result retains all child continua, point spaces and the original narrow angle. It identifies a finite-dimensional selected obstruction for the actual complete-child Born equation; it does not prove that this obstruction vanishes.

The full interface still contains the off-diagonal connection \(U_eD_\theta\), the massive fine slot, and the exact transformed source discrepancy. To obtain its global selected inverse one must finish that coupled Schur step and identify any finite kernel with the required physical domain. Pointwise Fredholmness in (21) alone does not supply uniform reduced bounds or operator-norm continuity across a kernel. The original source discrepancy, especially an unmatched order-two amplitude, is not absorbed into (7).

The advance is the global arbitrary-strength comparison (7): propagation through the actual deep child no longer has to be assumed compact, and the narrow transition no longer has to satisfy the small Born constant from the earlier sufficient theorem.
