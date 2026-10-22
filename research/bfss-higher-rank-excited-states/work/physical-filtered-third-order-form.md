# Physical filtered third-order form

Date: 2026-10-22. Batch: 076. Status: actual weighted first and second ordinary derivative bounds after a fixed physical energy filter, a direct normalized-resolvent extension, and resulting payments for a decaying third-order form. The fixed-filter bounds use the physical cancelling charge norm with one inverse spatial weight; the direct second-derivative bound also uses the Hamiltonian graph. They do not assert an unfiltered third-order bound on the first-charge form space or identify a particular lifted-current kernel with the coefficient class below. The unit [entry](../ENTRY.md) was read in full. These deductions await independent review.

This addresses the differential terms that can occur when a nonlocal child-ground correction is lifted through an actual parent chart. A small coefficient multiplying a third derivative is not bounded on the unfiltered first-charge form space. The fixed energy factors already used in the physical homogeneous conjugate provide additional regularity, quantified here.

## Fixed physical filter

Fix one rank \(N\ge2\), the actual physical Hilbert space and the normalization in the [problem](../input/69-bfss-higher-rank-excited-states.md). Write

$$
H=Q_\alpha^2=T+V+W,\qquad
T=-\frac12\Delta_X,\qquad
\rho=\langle X\rangle.
\tag{1}
$$

The scalar quartic \(V\) is nonnegative and the full Hermitian Yukawa matrix \(W\) is linear. At this fixed rank,

$$
\|W(X)\|\le C_N\rho,
\qquad |\Delta V(X)|\le C_N\rho^2.
\tag{2}
$$

The second bound follows from the degree-four polynomial itself. It does not require a lower bound for \(V\) along commuting valleys. All ordinary derivatives below are the ambient physical coordinate derivatives of the complete invariant field, with its entire Clifford module.

Choose one fixed real \(F\in C_c^\infty(\mathbb R)\). Define the homogeneous norm with an inverse-square mass term,

$$
\|u\|_{\mathcal E}^2
=\|Q_\alpha u\|^2+\|\rho^{-1}u\|^2.
\tag{3}
$$

The new estimates are

$$
\boxed{
\|\rho^{-3/2}\nabla F(H)u\|
+\|\rho^{-2}\nabla^2F(H)u\|
+\|V\rho^{-2}F(H)u\|
\le C_{N,F}\|u\|_{\mathcal E}.
}
\tag{4}
$$

The filter is fixed. No constant is assigned to \(F(H/\lambda)\) by (4).

Only the following elementary fixed-filter placements are needed:

$$
\begin{aligned}
\|Q_\alpha F(H)u\|&\le C_F\|Q_\alpha u\|,\qquad
\|HF(H)u\|\le C_F\|Q_\alpha u\|,\\
\|\rho^{-1}F(H)u\|&\le C_F\|\rho^{-1}u\|.
\end{aligned}
\tag{5}
$$

The first two follow directly from the spectral calculus of \(Q_\alpha\). For the last, write \(F(H)=f(Q_\alpha)\), where \(f(t)=F(t^2)\) is smooth and compactly supported. The scalar charge product rule gives a bounded \([Q_\alpha,\rho]\). Duhamel, with bounded spatial truncations first, bounds
\(\rho e^{itQ_\alpha}\rho^{-1}\) by \(1+C|t|\); adjunction gives the opposite weighted placement. Fourier integration against the rapidly decreasing \(\widehat f(t)\) proves the last line of (5). This uses the same actual charge realization as [finite propagation capture](charge-orbit-finite-propagation-capture.md), not a normalized charge on a spectral superposition.

## Weighted first derivative

For a compact smooth physical vector \(v\), (1)–(2) and \(V\ge0\) give

$$
\frac12\|\nabla v\|^2
\le\|Q_\alpha v\|^2+C_N\|\rho^{1/2}v\|^2.
\tag{6}
$$

Apply this to \(v=\rho^{-3/2}F(H)u\). The scalar charge product rule gives
\[
Q_\alpha v
=\rho^{-3/2}Q_\alpha F(H)u
+[Q_\alpha,\rho^{-3/2}]F(H)u,
\qquad
\|[Q_\alpha,\rho^{-3/2}]\|\le C\rho^{-5/2}
\quad\text{pointwise}.
\]
Both this expression and \(\rho^{1/2}v=\rho^{-1}F(H)u\) are bounded by (5) and (3). The ordinary product rule for \(\nabla v\) then proves

$$
\boxed{
\|\rho^{-3/2}\nabla F(H)u\|
\le C_{N,F}\|u\|_{\mathcal E}.
}
\tag{7}
$$

The argument extends from compact tests by radial truncation and local smooth approximation. In particular the right side controls the displayed weighted derivative of the actual filtered vector. The same product-rule argument before filtering gives the first part of (14) below; it does not control the full unweighted kinetic energy.

## Weighted second derivative

There is a stronger elementary bosonic identity on compact smooth vectors:

$$
\begin{aligned}
\|(T+V)v\|^2
={}&\|Tv\|^2+\|Vv\|^2
+\int V|\nabla v|^2\,dX
-\frac12\int(\Delta V)|v|^2\,dX.
\end{aligned}
\tag{8}
$$

It holds componentwise for the full Clifford-valued field. Equations (1)–(2) and (8) imply

$$
\boxed{
\|\nabla^2v\|+\|Vv\|
\le C_N\bigl(\|Hv\|+\|\rho v\|\bigr).
}
\tag{9}
$$

Here the complete Euclidean Hessian norm equals the Laplacian norm by Fourier transform. The negative Yukawa part costs precisely the linear spatial weight in (9); it has not been omitted from the physical Hamiltonian.

Now put \(v=\rho^{-2}F(H)u\). Distributionally,

$$
Hv=\rho^{-2}HF(H)u+[T,\rho^{-2}]F(H)u,
\qquad
[T,\rho^{-2}]
=-\nabla\rho^{-2}\cdot\nabla
-\frac12\Delta\rho^{-2}.
\tag{10}
$$

The first term is bounded by (5). The coefficients of the commutator are \(O(\rho^{-3})\) and \(O(\rho^{-4})\), so (7) and (5) pay it. Also \(\|\rho v\|=\|\rho^{-1}F(H)u\|\) has the bound in (5).

To justify (9) for this vector without an unproved bosonic domain identification, note first that \(v\) and \(\nabla v\) are in \(L^2\), by (7). Equation (10) puts its distributional \(Hv\) in \(L^2\), and \(\rho v\in L^2\). Multiplying by radial cutoffs tending to one makes the commutator with \(H\) tend to zero using this first derivative. The cut vectors can be smoothed locally, with their physical symmetry retained. Apply (9) to those compact approximants; weak compactness and closedness of the distributional Hessian and scalar multiplication identify the limit. Thus (9) applies to the displayed \(v\).

Finally, expand \(\nabla^2(\rho^{-2}F(H)u)\). Its cross terms are controlled by (7) and (5). This proves the second and third terms of (4), including their actual domain meaning. The estimates extend by continuity to the completion in (3) when only these filtered weighted images are required.

## Annular third-order payment

Here is a precise kernel criterion to which (4) applies. Let \(\chi_R\) be a dyadic physical partition with bounded overlap, supported where \(\rho\asymp R\), and with first two derivative bounds \(C R^{-1}\), \(C R^{-2}\). Equation (4) and the cutoff product rules imply

$$
\begin{aligned}
\sum_R\|R^{-3/2}\nabla(\chi_RF(H)u)\|^2
&\le C\|u\|_{\mathcal E}^2,\\
\sum_R\|R^{-2}\nabla^2(\chi_RF(H)u)\|^2
&\le C\|u\|_{\mathcal E}^2.
\end{aligned}
\tag{11}
$$

Suppose an actual annular coefficient kernel \(K_R\), between the relevant first- and second-derivative Hilbert spaces, has
\(\|K_R\|\le C_0R^{-9/2}\).
Both its physical legs lie on that annulus, and the sum has bounded overlap. The third-order form with one derivative on one leg and two on the other then satisfies

$$
\boxed{
\begin{aligned}
\left|\sum_{R\ge R_0}
\langle\nabla(\chi_RF(H)u),
K_R\nabla^2(\chi_RF(H)v)\rangle\right|
\le\frac{C C_0}{R_0}\,
\|u\|_{\mathcal E}\|v\|_{\mathcal E}.
\end{aligned}
}
\tag{12}
$$

Indeed the two derivatives in (11) pay \(R^{3/2}\) and \(R^2\), leaving \(R^{-1}\) from the coefficient. Cauchy–Schwarz over the annuli proves (12). The same proof allows different uniformly bounded-overlap input and output annuli of comparable radius.

The criterion is stated after derivatives have been put on those two legs. If an operator expression initially places all three derivatives on one leg, integration by parts also differentiates its actual kernel. Those additional terms require their own coefficient bounds. For example an order-two remainder with coefficient \(O(R^{-11/2})\), split as one derivative on each leg, is stronger than (12). A nonlocal kernel cannot be replaced by a scalar coefficient without retaining its derivatives and both physical legs.

Uniformly bounded changes of derivative frame, with the corresponding first coefficient derivatives controlled, can be included by the ordinary product rule. The actual gauge, normal and density conversion has to supply those bounds; (12) does not assign them to an unspecified chart.

On a physical ground complement where the accepted Hardy estimate gives \(\|\rho^{-1}u\|\le C\|H^{1/2}u\|\), (12) becomes a homogeneous relative form bound:

$$
\left|\mathfrak t_{R_0}[F(H)u,F(H)v]\right|
\le\frac C{R_0}
\|H^{1/2}u\|\,\|H^{1/2}v\|.
\tag{13}
$$

This deduction is available at the fixed ranks for which that physical Hardy input has already been established. It is not a new all-rank Hardy assertion.

## Direct normalized resolvent

The derivative proof can also be used before a fixed filter, with the Hamiltonian graph retained for the second derivative. For every actual physical \(w\in D(H)\), the same cutoff and local approximation as above gives

$$
\boxed{
\begin{aligned}
\|\rho^{-3/2}\nabla w\|
&\le C_N\bigl(\|H^{1/2}w\|+\|\rho^{-1}w\|\bigr),\\
\|\rho^{-2}\nabla^2w\|+\|V\rho^{-2}w\|
&\le C_N\bigl(\|Hw\|+\|H^{1/2}w\|+\|\rho^{-1}w\|\bigr).
\end{aligned}
}
\tag{14}
$$

For the first line apply (6) to \(\rho^{-3/2}w\) and use the scalar charge product rule. For the second line apply (9) to \(\rho^{-2}w\); its commutator with \(H\) has the coefficients in (10), and the first line pays its first derivative. The cutoff extension uses only these weighted derivatives. Equation (14) is a bound on the full Hamiltonian graph, rather than a third-order bound on the first-charge form domain.

Let \(P\) be a reducing physical ground complement for which the accepted Hardy estimate is available. For \(0<\delta\le1\), set

$$
R_\delta^\pm=\delta(H\pm i\delta)^{-1}P.
\tag{15}
$$

The exact spectral bounds and Hardy estimate give, for both signs,

$$
\begin{aligned}
\|R_\delta^\pm\|&\le1,&
\|HR_\delta^\pm\|&\le\delta,&
\|H^{1/2}R_\delta^\pm\|&\le\sqrt{\delta/2},\\
\|\rho^{-1}R_\delta^\pm\|&\le C\sqrt\delta.
\end{aligned}
\tag{16}
$$

Inserting (16) into (14) therefore proves the uniform actual operator bound

$$
\boxed{
\|\rho^{-3/2}\nabla R_\delta^\pm\|
+\|\rho^{-2}\nabla^2R_\delta^\pm\|
+\|V\rho^{-2}R_\delta^\pm\|
\le C\sqrt\delta.
}
\tag{17}
$$

No shrinking energy-filter calculus is used. The resolvent itself supplies both the physical energy norm and the extra Hamiltonian derivative. The constants are independent of \(\delta\) and its two signs; their rank and Hardy dependence is retained.

The annular proof of (12) now applies with \(R_\delta^\sigma\) and \(R_\delta^\tau\) on the two legs. For the same literal third-order coefficient criterion, including the stated bounds for differentiated kernels, it gives

$$
\boxed{
\bigl\|(R_\delta^\sigma)^*\mathfrak t_{R_0}R_\delta^\tau\bigr\|
\le\frac{C\delta}{R_0},
\qquad \sigma,\tau\in\{+,-\}.
}
\tag{18}
$$

Here the operator is defined by its bounded sesquilinear form. First-order cutoff terms also have the required \(\sqrt\delta\) bound by (16). The same conclusion for any additional lower-order term requires its actual coefficient placement, exactly as in the fixed-filter argument. Equation (18) pays a formal second-current term once that term has been identified with this kernel class. Identifying it with an iterated commutator of a self-adjoint conjugate still requires the corresponding common-domain argument.

## Scope

The weighted derivative bounds (4) are actual physical filter estimates at fixed rank, and (17) is their direct normalized-resolvent replacement on an admitted Hardy complement. Equations (12) and (18) explain how an explicitly verified decaying third-order kernel can be controlled between these actual factors. They do not make an unfiltered third-order operator graph-bounded, prove norm \(C^2\) regularity of a lifted conjugate, or certify the complete second current of such a lift. Those conclusions still require its literal coefficient, commutator, domain and source placements.
