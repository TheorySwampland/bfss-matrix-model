# Pair center weighted heat

The full physical BFSS heat on a fixed operator-width neighborhood of arbitrary two-active centers has an extensive rank cost \(Cn^2\), with radius cost \(2(n-1)\log(\mathrm e+D)\). The centers may have arbitrary amplitude, curvature, and color structure. All nine bosonic matrices and all original fermions remain dynamic in the local tubes.

The proof converts the retained Mehler penalty into a logarithmic profile of a commuting repair, with an arbitrarily small coefficient on the penalty. An actual-center spectral cover then has a summable weighted count. The vacuum gap remains nonnegative and is not needed for this closure.

The [entry](../ENTRY.md) was read in full, and the Markdown style skill was applied. The new assembly uses [Mehler trace curvature repair](mehler-trace-curvature-repair.md), [trace commutator pair cover](trace-commutator-pair-cover.md), [spectral residual operator cover](spectral-residual-operator-cover.md), and the physical weighted orbit transfer in [global Dirichlet ball heat](global-dirichlet-ball-heat.md). These inputs are used without independent re-review. The present consequence has not undergone independent review.

## Pair center and local weight

Let \(n\ge2\), \(D\ge1\), and fix an operator width \(a\ge0\). Define the two-active center class

\[
\mathscr P_n(D)=
\{B\in\mathfrak{su}(n)^9:
B_3=\cdots=B_9=0,\quad |B|_{\rm HS}\le\sqrt nD\}.
\tag{1}
\]

The spatial axes in (1) are fixed. Color conjugation preserves this class. Its width-\(a\) neighborhood is

\[
\mathscr U_{n,a}(D)
=\{X\in\mathfrak{su}(n)^9:
\|X-B\|_{\max}\le a
\text{ for some }B\in\mathscr P_n(D)\},
\qquad
\|X\|_{\max}=\max_I\|X_I\|_{\rm op}.
\tag{2}
\]

Fix \(\beta_0>0\), and put

\[
L=3(a+1),\qquad \tau=\beta_0/2,
\qquad p(B)=\mathcal P_{\tau,L}(B).
\tag{3}
\]

Here the full nine-coordinate penalty is

\[
\begin{aligned}
\mathcal L_BY&=([B_I,Y_J]_R+[Y_I,B_J]_R)_{I<J},\\
\Omega_B&=(\mathcal L_B^*\mathcal L_B)^{1/2},\\
\mathcal P_{\tau,L}(B)
&=\min_{\|Y\|_{\max}\le L}
\langle B/2+Y,\Omega_B\tanh(\tau\Omega_B/2)(B/2+Y)\rangle.
\end{aligned}
\tag{4}
\]

All tuples in this minimum are traceless Hermitian. The original rank-\(n\) Hamiltonian has kinetic coefficient \(1/(2n)\). Its ordinary local heat on a width-\(L\) Dirichlet tube about \(B\) satisfies

\[
\boxed{
Z_{\rm local}(\beta_0;B)
\le\exp[C_{\beta_0,a}n^2-np(B)/2].
}
\tag{5}
\]

Equation (5) is the retained Mehler estimate for the complete nonlinear operator, including all fermions. No two-matrix truncation of the Hamiltonian occurs.

## Commuting repair with a tunable profile

Use the dyadic profile

\[
J_\sigma(E)=\sum_{I=1}^9\sum_{s\ge0}
\nu_{2^s\sigma}(E_I),
\qquad \sigma=1/8,
\tag{6}
\]

where \(\nu_t\) counts singular values at least \(t\). For every \(\varepsilon>0\), every \(B\in\mathscr P_n(D)\) admits a traceless commuting two-active tuple \(C\) such that

\[
\boxed{
|C|_{\rm HS}\le\sqrt n(D+3L),
\qquad
J_{1/8}(B-C)
\le C_{\varepsilon,\beta_0,a}n+\varepsilon p(B).
}
\tag{7}
\]

To prove this, the active pair and the other seven spatial coordinates are orthogonal reducing subspaces for \(\mathcal L_B^*\mathcal L_B\). The inactive contribution to the objective in (4) is nonnegative and has zero background displacement. A minimizer can therefore be chosen with \(Y_3=\cdots=Y_9=0\). Spectral correction by a function of \(\Omega_B\) also stays in the active pair.

Apply the adjustable trace-curvature repair at mesh \(\sigma/2\). For any prescribed \(\eta>0\), it produces a traceless two-active tuple \(X\) with

\[
\begin{aligned}
J_{\sigma/2}(B-X)&\le C_\eta n+\eta p(B),\\
S:=\|[X_1,X_2]\|_1&\le C_\eta n+\eta p(B).
\end{aligned}
\tag{8}
\]

Its spectral construction has the exact form

\[
X=B/2+\mathbf1_{[0,h)}(\Omega_B)(B/2+Y).
\tag{9}
\]

Consequently, by Hilbert–Schmidt contractivity of the spectral projection,

\[
|X|_{\rm HS}\le|B|_{\rm HS}+|Y|_{\rm HS}
\le\sqrt n(D+3L).
\tag{10}
\]

Apply the trace-commutator pair lemma to \(X_1,X_2\), using a fixed bin width \(h_0<\sigma/2\). It gives a commuting pair \(C_1,C_2\) for which

\[
J_{\sigma/2}(X-C)
\le C_\sigma n\log\left(1+\sqrt{S/n}\right)
\le A_\sigma(n+S).
\tag{11}
\]

The bin means and pinching preserve both traces and contract the sum of the two Hilbert–Schmidt norms squared. Thus \(C\) is traceless and \(|C|\le|X|\). The singular-value sum inequality gives

\[
J_\sigma(B-C)
\le J_{\sigma/2}(B-X)+J_{\sigma/2}(X-C).
\tag{12}
\]

Combining (8), (11), and (12), and choosing
\(\eta=\varepsilon/(1+A_\sigma)\), proves (7). All constants may depend on the fixed mesh, \(\beta_0,a,\varepsilon\), but not on \(n,D,B\).

There is also a useful normalized logarithmic form. Use a fixed spectral cutoff in the repair, giving \(|B-X|^2\le C(n+p)\) and \(S\le C(n+p)\). The Hilbert–Schmidt-to-logarithmic-profile bound and (11) then give, for a suitable commuting \(C\) with the same radius bound,

\[
\boxed{
J_{1/8}(B-C)
\le C_{\beta_0,a}n\left[1+\log\left(1+\frac{p(B)}n\right)\right].
}
\tag{13}
\]

For example, the movement estimate uses
\(J_\sigma(E)\le Cn\log(1+|E|/(\sigma\sqrt n))\), with a constant depending only on the fixed number of active components. Either (7) or (13) controls the required entropy. The proof below uses (7) to make the absorption coefficient explicit.

## Actual-center weighted cover

There is a finite unit-width color-orbit cover of \(\mathscr P_n(D)\), with centers \(B_j\) selected from that class, such that

\[
\boxed{
\log\sum_j e^{-np(B_j)/2}
\le C_{\beta_0,a}n^2+2(n-1)\log(\mathrm e+D).
}
\tag{14}
\]

The same construction applies to any subset of \(\mathscr P_n(D)\), selecting its centers from that subset.

Choose \(\varepsilon=1/144\) in (7), and split the center class into the disjoint penalty shells

\[
\mathscr S_k=\{B\in\mathscr P_n(D):k\le p(B)<k+1\},
\qquad k=0,1,2,\ldots.
\tag{15}
\]

Only finitely many shells are nonempty. Indeed \(\mathscr P_n(D)\) is compact and the objective in (4), evaluated at \(Y=0\), gives a finite uniform upper bound for its minimum.

For each center in a nonempty shell choose one repair from (7), and simultaneously diagonalize its commuting component. With
\(D'=D+3L\), these diagonal pairs belong to the tracefree space of dimension \(2(n-1)\) and have maximum-coordinate radius at most \(\sqrt nD'\). A volumetric net of radius \(1/8\) in that normed space has cardinality at most

\[
(1+16\sqrt nD')^{2(n-1)}.
\tag{16}
\]

The residual profile in shell \(k\) is at most
\(C_\varepsilon n+\varepsilon(k+1)\). The spectral residual construction at \(\sigma=1/8\) supplies an auxiliary operator cover of radius \(1/4\) and logarithmic cardinality at most

\[
18n\bigl(C_\varepsilon n+\varepsilon(k+1)\bigr).
\tag{17}
\]

From each occupied product cell select one actual source pair and its total tuple. Two pairs assigned to that cell have diagonal parts differing by at most \(1/4\) and residuals differing by at most \(1/2\). Their total tuples are within \(3/4<1\) in orbit distance. The selected total centers retain their exact membership of \(\mathscr S_k\); in particular, their local heat weight is at most \(e^{-nk/2}\).

Let

\[
\mathcal A_n(D)=C_{\beta_0,a}n^2
+2(n-1)\log(1+16\sqrt nD').
\tag{18}
\]

Since \(18\varepsilon=1/8\), the sum of the weights in shell \(k\) is at most

\[
\exp[\mathcal A_n(D)+n/8-3nk/8].
\tag{19}
\]

Summing the finite set of shells and then bounding by the full geometric series gives

\[
\sum_j e^{-np(B_j)/2}
\le
\frac{\exp[\mathcal A_n(D)+n/8]}{1-e^{-3n/8}}
\le2\exp[\mathcal A_n(D)+n/8],
\qquad n\ge2.
\tag{20}
\]

Finally,

\[
2(n-1)\log(1+16\sqrt n(D+3L))
\le2(n-1)\log(\mathrm e+D)+C_a n\log(\mathrm e+n).
\tag{21}
\]

The last rank term is at most \(C_a n^2\), proving (14). Thus the residual entropy has no \(n^2\log n\) loss. No number-of-shells factor depending on \(D\) remains.

## Physical neighborhood heat

Let \(H_{n,s}\) be the original rank-\(n\) BFSS Hamiltonian, with its complete fermion module and unchanged nonnegative scalar mass potential \(V_s\). Take any \(SU(n)\)-invariant open Dirichlet region

\[
\Omega\subset\mathscr U_{n,a}(D),
\tag{22}
\]

and let \(M_\Omega\ge0\) be any lower bound for \(V_s\) on this actual source. Let \(\mathscr V\) be any unitary auxiliary \(SU(n)\)-module, and let \(\mathsf A\ge0\) have commuting spectral projections and finite thermal trace. Then

\[
\boxed{
\begin{aligned}
&\operatorname{Tr}_{(L^2(\Omega)\otimes\mathscr F_n\otimes\mathscr V)^{SU(n)}}
e^{-\beta(H_{n,s}^{\Omega,\mathrm{Dir}}\otimes I+I\otimes\mathsf A)}\\
&\quad\le
\exp\!\left[
C_{\beta_0,a}n^2+2(n-1)\log(\mathrm e+D)-\beta M_\Omega
\right]
\operatorname{Tr}_{\mathscr V}e^{-\beta\mathsf A},
\qquad\beta\ge\beta_0.
\end{aligned}
}
\tag{23}
\]

Indeed, the unit-width orbit cover of pair centers covers their width-\(a\) neighborhood by tubes of width \(a+1\) with the same centers. The ambient orbit partition has outer tubes of width \(3(a+1)=L\), so their ordinary local traces have exactly the penalty used in (3)–(5). Its physical IMS cost is \(C_a n^2\), independently of the number of centers. The weighted isometric heat comparison is therefore

\[
Z_{{\rm phys},\Omega}(\beta;\mathsf A)
\le e^{C_{\beta_0,a}n^2-\beta M_\Omega}
\left(\sum_j e^{-np(B_j)/2}\right)
\operatorname{Tr}_{\mathscr V}e^{-\beta\mathsf A}.
\tag{24}
\]

Insert (14). As in the original orbit theorem, retain the source mass floor before warming the nonnegative massless operator to \(\beta_0\); the mass floor and auxiliary weight stay at the original \(\beta\).

The neighborhood in (22) has all nine ambient matrix coordinates. Only its reference centers have two active spatial components. No bosonic coordinate, mixed interaction, fermion, or gauge charge is removed from the source Hamiltonian. The full \(SU(n)\) singlet constraint is handled by the physical isometry, not by a separate neutral pair factor.

## Scope

Equation (23) removes the rank logarithm for every fixed-width neighborhood of the fixed-axis two-active center class. It imposes no potential bound, low-rank curvature hypothesis, distance from the commuting cone, or restriction on the amplitudes of the two matrices. The structured shift and Cauchy examples are covered by this general statement.

The argument recorded here uses the pair-specific commuting repair and does not itself establish the unrestricted nine-active bound. The trace-curvature reduction applies to all nine, and the separate [approximate centralizer entropy](approximate-centralizer-entropy.md) supplies a direct nine-tuple covering route without constructing a commuting repair. No iteration of the pair repair through the remaining matrices is asserted here.
