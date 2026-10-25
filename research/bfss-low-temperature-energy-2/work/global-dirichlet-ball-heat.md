# Global Dirichlet ball heat

The original physical BFSS heat on the entire bounded configuration ball has a radius cost equal to the dimension of the commuting diagonal space. The remaining cost is \(Cn^2\log(\mathrm e+n)\). The proof combines a finite-rank repair of almost commuting Hermitian tuples with the retained affine Mehler penalty, then sums actual-reference covers of distance shells.

The [entry](../ENTRY.md) was read in full, and the Markdown style skill was applied. The inputs [absolute commutator finite-rank cover](absolute-commutator-finite-rank-cover.md), [displaced affine Mehler penalty](displaced-affine-mehler-penalty.md), [directional curvature weighted cover](directional-curvature-weighted-cover.md), and [two matrix Mehler repair](two-matrix-mehler-repair.md) were read in full. The spectral cover input is [spectral residual operator cover](spectral-residual-operator-cover.md). The new argument below applies the spectral correction to all nine matrices and uses the elementary finite-rank repair in place of the two-matrix normal-approximation theorem. These new deductions have not undergone independent review.

## Physical theorem

Let \(n\ge2\), \(D\ge1\), and \(\beta\ge\beta_0>0\). Let

\[
\mathbb B_n(D)=\{X\in\operatorname{Herm}_0(n)^9:|X|<\sqrt n\,D\},
\qquad
|X|^2=\sum_{I=1}^9\|X_I\|_{\rm HS}^2.
\tag{1}
\]

Take any \(SU(n)\)-invariant open Dirichlet region \(\Omega\subset\mathbb B_n(D)\), including the entire ball. Let \(H_{n,s}\) be the original rank-\(n\) BFSS Hamiltonian with kinetic coefficient \(1/(2n)\), complete fermion module \(\mathscr F_n\) of dimension \(2^{8(n^2-1)}\), and unchanged nonnegative scalar mass potential \(V_s\). Let \(M_\Omega\ge0\) be any lower bound for \(V_s\) on the source \(\Omega\).

Let \(\mathscr V\) be any unitary \(SU(n)\)-module, and let \(\mathsf A\ge0\) have spectral projections commuting with that representation and finite thermal trace. Then

\[
\boxed{
\begin{aligned}
&\operatorname{Tr}_{(L^2(\Omega)\otimes\mathscr F_n\otimes\mathscr V)^{SU(n)}}
e^{-\beta(H_{n,s}^{\Omega,\mathrm{Dir}}\otimes I+I\otimes\mathsf A)}\\
&\quad\le
\exp\!\left[
C_{\beta_0}n^2\log(\mathrm e+n)
+9(n-1)\log(\mathrm e+D)-\beta M_\Omega
\right]
\operatorname{Tr}_{\mathscr V}e^{-\beta\mathsf A}.
\end{aligned}
}
\tag{2}
\]

There is no geometric hypothesis on the source beyond its radius. The constant is independent of \(n,D,\beta\ge\beta_0\), the mass parameter, and the auxiliary representation. The auxiliary factor and source mass floor retain the original inverse temperature \(\beta\).

## Retained local weight

For a traceless Hermitian center \(B\), write

\[
\begin{aligned}
[X,Y]_R&=-i[X,Y],
&C_B&=([B_I,B_J]_R)_{I<J},\\
(\mathcal L_BY)_{IJ}
&=[B_I,Y_J]_R+[Y_I,B_J]_R,
&T_B&=(\mathcal L_B^*\mathcal L_B)^{1/2},\\
\mathcal P_{\tau,L}(B)
&=\min_{\|Y\|_{\max}\le L}
\langle B/2+Y,T_B\tanh(\tau T_B/2)(B/2+Y)\rangle,
&\|Y\|_{\max}&=\max_I\|Y_I\|_{\rm op}.
\end{aligned}
\tag{3}
\]

The minimum is over the real traceless Hermitian tuple space. Its constraint set is compact. Two-form norms sum over \(I<J\), and \(\mathcal L_BB/2=C_B\).

For a unit-width orbit cover, fix throughout

\[
L=3,\qquad \tau=\beta_0/2,
\qquad p(B)=\mathcal P_{\tau,3}(B).
\tag{4}
\]

The complete affine comparison and retained scalar Mehler Gaussian give the ordinary local trace bound

\[
\operatorname{Tr}e^{-\beta_0H_{n,0}^{B+\mathcal O,\mathrm{Dir}}}
\le\exp[C_{\beta_0}n^2-np(B)/2],
\qquad
\mathcal O\subset\{Y:\|Y\|_{\max}<3\}.
\tag{5}
\]

This includes all nine momenta and all original fermions. The center's actual curvature is retained inside the complete affine square before comparison. The penalty is invariant under color conjugation.

Consequently, for any finite unit-width orbit cover of the source by arbitrary centers \(B_j\), the isometric ambient orbit partition gives

\[
Z_{{\rm phys},\Omega}(\beta;\mathsf A)
\le
e^{C_{\beta_0}n^2-\beta M_\Omega}
\left(\sum_j e^{-np(B_j)/2}\right)
\operatorname{Tr}_{\mathscr V}e^{-\beta\mathsf A}.
\tag{6}
\]

Here the genuine source floor is retained before warming the original nonnegative massless operator to \(\beta_0\). The auxiliary operator is not warmed. The ordinary outer tubes have width \(3\), and the physical IMS loss is \(C n^2\), independently of the number of centers. Formula (6) is the weighted orbit theorem from the cited input; no separate singlet factorization is used.

## Finite-rank commuting repair

For any traceless Hermitian nine-tuple \(X\), define

\[
\kappa(X)=\max_{I<J}\|[X_I,X_J]\|_{\rm HS},
\qquad
d_{\rm op}(X,\mathcal C_n)
=\inf_{C\in\mathcal C_n}\|X-C\|_{\max},
\tag{7}
\]

where \(\mathcal C_n\) is the commuting traceless cone. The elementary finite-rank repair gives

\[
d_{\rm op}(X,\mathcal C_n)
\le A_9 n\sqrt{\kappa(X)},
\qquad A_9=\sum_{j=0}^8 3^{j/2}.
\tag{8}
\]

To recall why the constant is independent of the amplitude, suppose the current commutator norms are bounded by \(\eta\). Diagonalize the next matrix within the current common blocks and cut its eigenvalue list at every consecutive gap at least \(\sqrt\eta\). Pinching each remaining matrix to the new blocks changes it by Hilbert–Schmidt norm at most \(\sqrt\eta\). The identity
\([P X,P Y]=P[X,Y]-P[(1-P)X,(1-P)Y]\), interpreted for the block pinching, bounds the new commutator norms by \(3\eta\). Replacing the processed matrix by its eigenvalue mean on each new cluster costs at most \((n-1)\sqrt\eta\) in operator norm. Cluster means and pinching preserve trace. Iterating through nine matrices gives (8); if \(\kappa=0\), take \(C=X\).

No clipping or bound on \(\|X\|_{\max}\) is required in (8).

## Spectral correction of small penalty

For this subsection allow any \(\tau>0\), \(L\ge0\), and put \(p=\mathcal P_{\tau,L}(B)\). Let \(Y\) attain the minimum in (3), and set \(Z=B/2+Y\).

First suppose \(p>0\), and choose

\[
c_0=\tanh1,
\qquad s=p^{1/3},
\qquad h=\max\{2/\tau,\ p/(c_0s^2)\},
\qquad
\delta=-\mathbf1_{[h,\infty)}(T_B)Z.
\tag{9}
\]

The spectral projection acts on the full real traceless Hermitian nine-tuple space. Thus all corrected coordinates remain admissible Hermitian coordinates, without any assumption on active spatial directions. Since \(\tau h/2\ge1\),

\[
|\delta|^2
\le\frac{p}{h\tanh(\tau h/2)}
\le\frac{p}{c_0h}\le s^2.
\tag{10}
\]

In particular, every component has operator norm at most \(s\). The remaining affine curvature is

\[
R=\mathcal L_B(Z+\delta).
\]

The scalar function \(t\coth(\tau t/2)\) increases on \(t\ge0\), with its continuous value \(2/\tau\) at zero. Spectral calculus on the remaining frequencies below \(h\) therefore gives

\[
\|R\|_{\rm HS}^2
\le h\coth(\tau h/2)p
\le\frac{2p}{c_0\tau}+\frac{p^{4/3}}{c_0^2}.
\tag{11}
\]

The monotonicity follows because the derivative of \(x\coth x\) has the sign of \(\sinh x\cosh x-x\ge0\).

Put \(T=Y+\delta\) and \(X=B+T\). The exact curvature identity and the component operator-width bound give

\[
\begin{aligned}
([X_I,X_J]_R)_{I<J}&=R+[T,T]_R,\\
\|T\|_{\max}&\le L+s,\\
\kappa(X)
&\le\|R\|_{\rm HS}+12\sqrt n\,(L+s)^2.
\end{aligned}
\tag{12}
\]

For the last estimate, each of the \(36\) quadratic commutators has Hilbert–Schmidt norm at most \(2\sqrt n\,(L+s)^2\). Applying (8), then adding the displacement \(T\), proves

\[
\boxed{
d_{\rm op}(B,\mathcal C_n)
\le C_9 n^{5/4}
\left[L+p^{1/3}+(p/\tau)^{1/4}\right].
}
\tag{13}
\]

Indeed, the square root of the first term in (12), using (11), costs at most \(C[(p/\tau)^{1/4}+p^{1/3}]\), while the square root of its quadratic term costs \(C n^{1/4}(L+s)\). The factor \(n\) in (8) yields (13).

If \(p=0\), positivity of \(t\tanh(\tau t/2)\) away from zero implies \(\mathcal L_BZ=0\). Take \(\delta=0\). Then (12) holds with \(R=0\), and (8) gives (13) with only its \(L\) term. Thus (13) includes zero penalty and requires no limiting argument.

## Inverse distance weight

Define the normalized Hilbert–Schmidt distance

\[
r(B)=n^{-1/2}\operatorname{dist}_{\rm HS}(B,\mathcal C_n).
\tag{14}
\]

Since a nine-tuple satisfies \(|T|\le3\sqrt n\,\|T\|_{\max}\), one has \(r(B)\le3d_{\rm op}(B,\mathcal C_n)\). Increase a universal constant \(C_*\ge1\) so that (13) implies

\[
r(B)\le C_*n^{5/4}
\left[L+p^{1/3}+(p/\tau)^{1/4}\right].
\]

For \(u=(r(B)/(C_*n^{5/4})-L)_+\), at least one of \(p^{1/3}\), \((p/\tau)^{1/4}\) is at least \(u/2\). Hence

\[
\boxed{
p\ge\frac1{16}\min\{u^3,\tau u^4\}.
}
\tag{15}
\]

In particular, whenever \(r(B)\ge2C_*(L+1)n^{5/4}\), one has \(u\ge r(B)/(2C_*n^{5/4})\ge1\), and therefore

\[
\boxed{
\frac n2p(B)
\ge\gamma_\tau\frac{r(B)^3}{n^{11/4}},
\qquad
\gamma_\tau=\frac{\min\{1,\tau\}}{256C_*^3}>0.
}
\tag{16}
\]

From now on return to the fixed values in (4). The constants in (16) are independent of the center amplitude and matrix size.

## Actual distance-shell cover

For every subset of the closed radius ball \(|B|\le\sqrt nD\) on which \(r(B)\le R\), the spectral-residual construction supplies a unit-width orbit cover by actual points of that subset, with

\[
\boxed{
\log M\le C_0n^2\log(1+R)
+9(n-1)\log(1+16\sqrt nD),
}
\tag{17}
\]

where \(C_0\) is universal. The subset may include any exact distance-shell restriction.

Here is the center-radius and counting detail. A nearest commuting tuple \(C\) exists because the commuting cone is closed. The scaling variation \(tC\) gives

\[
\langle B-C,C\rangle=0,
\qquad |C|^2+|B-C|^2=|B|^2.
\tag{18}
\]

Thus \(|C|\le\sqrt nD\) and \(|B-C|\le\sqrt nR\). Diagonalize \(C\) pointwise. A volumetric net of radius \(1/8\) in the tracefree diagonal space, of real dimension \(9(n-1)\) and maximum-operator radius at most \(\sqrt nD\), has at most \((1+16\sqrt nD)^{9(n-1)}\) centers.

For the residual \(Y=B-C\), the spectral-profile construction has an auxiliary cover of radius \(1/4\) with logarithmic size at most

\[
\frac{324}{\log2}\,n^2\log(1+8R/3)
\le C_0n^2\log(1+R).
\tag{19}
\]

Take occupied product cells and choose one actual source pair from each. Two such pairs in the same cell differ in their commuting components by at most \(1/4\) and in their residuals by at most \(1/2\). Their total tuples differ by at most \(3/4<1\). Taking their \(SU(n)\) orbits proves (17). The selected total tuples retain their exact distance-shell membership. No residual is transported to a different normal fiber, and no gauge or spectral projection is differentiated.

## Summable weighted shell

Choose a constant \(M_*>0\), depending only on \(\beta_0\), such that

\[
M_*\ge\max\{1,2C_*(L+1)\},
\qquad
\gamma_\tau M_*^3\ge C_0\log2+1,
\qquad R_n=M_*n^2.
\tag{20}
\]

Split the closed radius ball into the inner class \(r(B)\le R_n\) and the disjoint outer classes

\[
2^{k-1}R_n<r(B)\le2^kR_n,
\qquad k=1,2,\ldots.
\tag{21}
\]

Only finitely many are nonempty, because \(r(B)\le |B|/\sqrt n\le D\), using zero as a commuting comparison. Cover every nonempty class by (17), with actual centers in that class. Their union is a finite cover of the entire closed ball.

Put

\[
\mathcal A_n(D)
=C_0n^2\log(1+R_n)
+9(n-1)\log(1+16\sqrt nD).
\]

The inner class has at most \(e^{\mathcal A_n(D)}\) centers, each of weight at most one. The \(k\)-th outer class has logarithmic count at most \(\mathcal A_n(D)+C_0n^2k\log2\). Every one of its actual centers satisfies (16), and

\[
\begin{aligned}
\frac n2p(B)
&\ge\gamma_\tau
\frac{(2^{k-1}R_n)^3}{n^{11/4}}\\
&=\gamma_\tau M_*^3 n^{13/4}8^{k-1}
\ge\gamma_\tau M_*^3 n^2 8^{k-1}.
\end{aligned}
\tag{22}
\]

Since \(k\le8^{k-1}\), the choice (20) makes the total weight of that class at most \(e^{\mathcal A_n(D)-n^2 8^{k-1}}\). Summing the finite family and then bounding it by the infinite positive series gives

\[
\boxed{
\begin{aligned}
\sum_j e^{-np(B_j)/2}
&\le e^{\mathcal A_n(D)}
\left(1+\sum_{k\ge1}e^{-n^2 8^{k-1}}\right)\\
&\le2e^{\mathcal A_n(D)}.
\end{aligned}
}
\tag{23}
\]

The series bound holds for \(n\ge2\), for example by \(8^{k-1}\ge k\). It introduces no factor depending on the number of shells or on \(D\).

Finally,

\[
\begin{aligned}
\log(1+M_*n^2)&\le C_{\beta_0}\log(\mathrm e+n),\\
\log(1+16\sqrt nD)
&\le\log(\mathrm e+D)+\tfrac12\log n+\log17.
\end{aligned}
\tag{24}
\]

Equations (23)–(24) bound the logarithm of the weighted covering sum by

\[
C_{\beta_0}n^2\log(\mathrm e+n)
+9(n-1)\log(\mathrm e+D).
\tag{25}
\]

Insert this into (6) to prove (2).

## Scope

The bound applies to the entire Dirichlet ball, without a commuting-neighborhood, curvature-support, low-potential, or active-spatial-direction restriction. All coordinates, mixed interactions, fermions, and the original full \(SU(n)\) constraint remain in the source operator.

The rank cost proved here is \(n^2\log n\). Removing that extra logarithm would require a stronger geometric or weighted-entropy estimate. The radius coefficient \(9(n-1)\) is the dimension of the commuting tracefree diagonal tuple space; the \(O(n\log n)\) cost of its operator-radius net is included in the larger rank term.

This is an actual Dirichlet heat estimate. It does not by itself compare a full-space trace with an inserted spatial cutoff or complete a global radial localization argument.
