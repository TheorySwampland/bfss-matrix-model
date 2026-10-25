# Uniform shifted neighborhood heat

The fixed-width neighborhood of an entire bounded exact shifted commutator fiber has actual subgroup-equivariant Dirichlet heat bounded by
\(\exp[Cn^2+C(nr+n)\log(\mathrm e+D)]\).
There is no spectral-gap condition or additional rank logarithm.

For zero curvature, this is an original physical BFSS heat theorem on a fixed global operator-width neighborhood of the entire commuting variety:
\(\log Z\le Cn^2+9(n-1)\log(\mathrm e+D)\).
The commuting reference may have any number of coincident or separated blocks, with arbitrary ranks and center distribution. Only the global operator width of the residual is fixed.

The [entry](../ENTRY.md) was read in full, and the Markdown style skill was applied. The new [gap-free commutator fiber cover](gap-free-commutator-fiber-cover.md) and [algebraic entropy in an arbitrary norm](algebraic-norm-entropy.md) were read in full. The analytic transfer is the already proved abstract theorem in [shifted fiber neighborhood heat](shifted-fiber-neighborhood-heat.md). The present result improves the entropy term in [gap-free shifted neighborhood heat](gap-free-shifted-neighborhood-heat.md); those earlier notes are unchanged. These new deductions have not undergone independent review.

## Full shifted fiber theorem

Fix \(2\le n\le N\le\Lambda n\), a width \(w>0\), and \(\beta_0>0\). Let \(K=(K_{IJ})_{I<J}\) be a fixed Hermitian two-form supported on a common \(r\)-dimensional subspace \(W\subset\mathbb C^n\), with \(0\le r<n\). Put

\[
\begin{aligned}
H&=SU(W^\perp),\\
K^0_{IJ}&=K_{IJ}-\frac{\operatorname{Tr}K_{IJ}}nI,
\qquad
c_K=\frac N{2n}\sum_{I<J}(\operatorname{Tr}K_{IJ})^2,\\
\kappa_{n,r}&=9(2nr-r^2+n-r-1)
\le C(nr+n).
\end{aligned}
\tag{1}
\]

The group \(H\) fixes \(K\). Retain the actual nonlinear operator

\[
H_K=
-\frac1{2N}\Delta
+\frac N2\sum_{I<J}
\|[X_I,X_J]_R+K_{IJ}\|_{\rm HS}^2
+F_n(X),
\qquad [X,Y]_R=-i[X,Y],
\tag{2}
\]

with all \(9(n^2-1)\) ambient real coordinates and the complete fermion module \(\mathscr F_n\). Its ordinary shifted-supercharge identity gives \(H_K\ge c_K\).

For \(D\ge1\), define

\[
\begin{aligned}
\mathcal F_{K,D}
&=\{B\in\mathfrak{su}(n)^9:
[B_I,B_J]_R=-K^0_{IJ},\
\max_I\|B_I\|_{\rm op}\le D\},\\
\mathcal U_w(\mathcal F_{K,D})
&=\{X:\inf_{B\in\mathcal F_{K,D}}
\max_I\|X_I-B_I\|_{\rm op}<w\}.
\end{aligned}
\tag{3}
\]

Take any \(H\)-invariant open Dirichlet region
\(\Omega\subset\mathcal U_w(\mathcal F_{K,D})\).
Let \(\mathscr V\) be any unitary auxiliary \(H\)-module, and let \(A\ge0\) have spectral projections commuting with that representation and finite \(\operatorname{Tr}_{\mathscr V}e^{-\beta A}\). Then

\[
\boxed{
\begin{aligned}
&\operatorname{Tr}_{(L^2(\Omega)\otimes\mathscr F_n\otimes\mathscr V)^H}
e^{-\beta(H_K^{\Omega,D}\otimes I+I\otimes A)}\\
&\quad\le
\exp\!\left[
C_{\Lambda,\beta_0,w}n^2
+\kappa_{n,r}\log(\mathrm e+D)
-\beta c_K
\right]
\operatorname{Tr}_{\mathscr V}e^{-\beta A},
\qquad \beta\ge\beta_0.
\end{aligned}
}
\tag{4}
\]

The operator superscript denotes the Dirichlet realization. The constant is uniform in \(D,K,W\), all spectral multiplicities, every nonzero spectral gap, and the auxiliary representation. An empty exact fiber gives an empty source and zero trace. No condition involving \(r\log n\) is required.

## Exact cover and analytic transfer

Set \(\eta=\min\{w/4,1/4\}\). The new gap-free cover supplies actual centers in \(\mathcal F_{K,D}\), with \(H\)-orbit operator mesh \(\eta\), and

\[
\boxed{
\log J
\le Cn^2+\kappa_{n,r}\log(1+D/\eta).
}
\tag{5}
\]

This holds for the entire fiber, including collision strata. It follows from fixed-degree slices in the original matrix entries and their arbitrary-norm entropy; no minimum denominator or spectral separation is inserted.

Every point of \(\Omega\) is within \(w+\eta<2w\), after an \(H\) conjugation, of one of these exact centers. The abstract heat theorem therefore applies with radius \(a=2w\): ordinary seeds have width \(4w\), outer tubes have width \(6w\), and the invariant convolution scale is \(w/2\). Its kinetic IMS cost is \(Cn^3/(Nw^2)=O_w(n^2)\), with no factor \(J\).

The complete nonlinear ordinary tube trace is \(e^{C_{\Lambda,\beta_0,w}n^2}\) at the fixed inverse temperature \(\beta_0\). Warming occurs on the original nonnegative source operator before localization. The auxiliary weight and the central constant retain their original \(\beta\). Hence

\[
Z_{\Omega,H}(\beta;A)
\le
e^{C_{\Lambda,\beta_0,w}n^2+\log J-\beta c_K}
\operatorname{Tr}_{\mathscr V}e^{-\beta A}.
\tag{6}
\]

Since \(\kappa_{n,r}\le9(n^2-1)\) and \(\eta\) depends only on \(w\), (5)–(6) prove (4). This is the actual nonlinear Dirichlet heat on the neighborhood, not merely a covering number or a frozen fiber trace.

For a Gram source with \(r\le9q\), the radius-dependent term is \(O((nq+n)\log(\mathrm e+D))\). Thus \((r+1)\log(\mathrm e+D)=O(n)\) suffices for an extensive exponent, without a separate rank-log hypothesis.

## Original physical commuting neighborhood

Take \(K=0\), \(r=0\), \(N=n\). Then \(H=SU(n)\), \(c_K=0\), and
\(\kappa_{n,0}=9(n-1)\). The exact fiber is the full bounded commuting variety

\[
\mathcal C_D=
\{C\in\mathfrak{su}(n)^9:
[C_I,C_J]=0,\
\max_I\|C_I\|_{\rm op}\le D\}.
\tag{7}
\]

For every \(SU(n)\)-invariant open Dirichlet region
\(\Omega\subset\mathcal U_w(\mathcal C_D)\), the original physical trace obeys

\[
\boxed{
Z_{{\rm phys},\Omega}(\beta;A)
\le
\exp\!\left[
C_{\beta_0,w}n^2+
9(n-1)\log(\mathrm e+D)
\right]
\operatorname{Tr}_{\mathscr V}e^{-\beta A},
\qquad \beta\ge\beta_0.
}
\tag{8}
\]

Here \(\mathscr V\) is an arbitrary unitary \(SU(n)\)-module, \(A\) is an invariant positive auxiliary weight, and the invariant space is the full joint physical space of the original bosons, fermions, and auxiliary module.

There is no center-density condition, no lower pair gap, no bound on the number of occupied blocks, and no balance condition on their ranks. Ordinary gauge-coordinate modes remain in each local heat calculation; the ambient orbit partition supplies the physical comparison.

The same radius dependence holds with a normalized Hilbert–Schmidt source radius instead of an operator bound on a chosen commuting reference. Suppose

\[
\Omega\subset
\left\{X:
|X|_{\rm HS}\le\sqrt n D,\
\inf_{[C_I,C_J]=0}\max_I\|X_I-C_I\|_{\rm op}<w
\right\},
\qquad D\ge1,
\tag{9}
\]

where the reference tuples are traceless Hermitian. For a witnessing reference,
\(|C|_{\rm HS}\le\sqrt n(D+3w)\), so its operator radius is at most \(\sqrt n(D+3w)\). Applying (8) with this larger reference radius gives again
\[
\log Z_{{\rm phys},\Omega}(\beta;A)
\le C_{\beta_0,w}n^2+9(n-1)\log(\mathrm e+D)
+\log\operatorname{Tr}_{\mathscr V}e^{-\beta A}.
\]
The additional \(n\log n\) from the radius conversion is absorbed into \(Cn^2\).

If an unchanged positive scalar mass potential has source lower floor \(M_\Omega\), retain the additional factor \(e^{-\beta M_\Omega}\) on the right of (8) or its version for (9). The floor is paid at the original inverse temperature, before warming the remaining nonnegative BFSS operator. No energy subtraction or auxiliary temperature change is made.

## Consequence for bounded block residual

Suppose a raw configuration has any scalar block-center reference \(C\), and

\[
X=C+B_{\rm diag}+Y_{\rm raw},
\qquad
\max_I\|(B_{\rm diag})_I\|_{\rm op}\le R_0,
\qquad
\max_I\|(Y_{\rm raw})_I\|_{\rm op}\le K_0,
\tag{10}
\]

where \(R_0,K_0\) are fixed independently of \(n,D\). These are norms of the full matrices, not a row norm enlarged by the number of blocks. Because \(C\) is commuting,

\[
\boxed{
\max_I\|X_I-C_I\|_{\rm op}\le R_0+K_0.
}
\tag{11}
\]

Choose any fixed \(w>R_0+K_0\). The original physical Dirichlet heat on an invariant region of these configurations, with the stated radius control, is covered by (8) or (9). No separate block warming, row conversion, center gap, or retained-rank entropy condition is required.

Thus the earlier separated-block and intermediate-block results with fixed raw internal and full offblock operator widths are contained in this commuting-neighborhood theorem. Their particular block decompositions may still be useful geometrically, but they are unnecessary for the heat estimate once (11) is known.

The fixed global width is essential to this conclusion. If \(R_0+K_0\), or a more general operator residual from the commuting variety, grows with \(D\), the local nonlinear scalar cost grows with the fourth power of that tube width and its constants are no longer uniform. The present corollary does not cover that regime.

## Scope

The shifted theorem retains a fixed curvature, fixed common support, and the subgroup that fixes them. Only its zero-curvature specialization uses the original full-\(SU(n)\) physical constraint. Dynamic Gram columns and mixed terms of a larger core–buffer operator remain separate.

The theorem controls the fixed-width neighborhood of the bounded exact fiber. It does not prove that small shifted potential implies such operator-norm proximity, nor that every configuration lies near a commuting tuple with fixed global width. The source trace is Dirichlet; no full-space cutoff numerator is inferred from it.
