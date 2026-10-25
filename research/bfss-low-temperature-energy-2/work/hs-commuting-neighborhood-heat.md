# Hilbert–Schmidt commuting neighborhood heat

The original physical BFSS heat is extensive on every fixed normalized Hilbert–Schmidt neighborhood of the commuting variety, apart from a rank-linear logarithmic radius term. This includes residuals with large operator norm. A finite operator-mesh cover represents those residuals by arbitrary centers, and the complete affine-supercharge local theorem is uniform in every such center.

The [entry](../ENTRY.md) was read in full, and the Markdown style skill was applied. The geometric input is [Hilbert–Schmidt to operator cover](hs-to-operator-cover.md), read in full. The analytic input is [uniform local core heat](uniform-local-core-heat.md). These new deductions have not undergone independent review.

## Source region

Let \(n\ge2\), and let \(\mathcal C_n\subset\mathfrak{su}(n)^9\) be the closed cone of commuting traceless Hermitian nine-tuples. Use the tuple norms

\[
|X|^2=\sum_{I=1}^9\|X_I\|_{\rm HS}^2,
\qquad
\|X\|_{\max}=\max_I\|X_I\|_{\rm op}.
\tag{1}
\]

For \(D\ge1\) and \(r>0\), define

\[
\mathcal T_{r,D}
=\left\{X:|X|\le\sqrt n\,D,
\quad \operatorname{dist}_{\rm HS}(X,\mathcal C_n)
\le\sqrt n\,r\right\}.
\tag{2}
\]

Take any \(SU(n)\)-invariant open Dirichlet region
\(\Omega\subset\mathcal T_{r,D}\). All distances and radii in (2) are measured in the original configuration space. There is no choice of a smooth nearest-point projection in the definition.

Let \(H_{n,s}\) be the original rank-\(n\) Hamiltonian, with kinetic coefficient \(1/(2n)\), complete fermion module \(\mathscr F_n\), and unchanged nonnegative scalar mass potential \(V_s\). Let \(M_\Omega\ge0\) be a lower bound for \(V_s\) on \(\Omega\). Let \(\mathscr V\) be any unitary \(SU(n)\)-module, and let \(A\ge0\) have spectral projections commuting with that representation and finite thermal trace.

## Physical heat bound

For every fixed \(\beta_0>0\),

\[
\boxed{
\begin{aligned}
&\operatorname{Tr}_{(L^2(\Omega)\otimes\mathscr F_n\otimes\mathscr V)^{SU(n)}}
e^{-\beta(H_{n,s}^{\Omega,D}\otimes I+I\otimes A)}\\
&\quad\le
\exp\!\left[
C_{\beta_0}n^2+8192n^2r^2
+9n\log(\mathrm e+D)-\beta M_\Omega
\right]
\operatorname{Tr}_{\mathscr V}e^{-\beta A},
\qquad \beta\ge\beta_0.
\end{aligned}
}
\tag{3}
\]

Here the superscript \(D\) denotes the Dirichlet realization; it is unrelated to the radius parameter in (2). The constant is independent of \(n,r,D\), the auxiliary representation, every spectral gap, and every multiplicity of a nearest commuting tuple. In particular, fixed \(r\) gives

\[
\log Z_{{\rm phys},\Omega}(\beta;A)
\le C_{\beta_0,r}n^2+9n\log(\mathrm e+D)
-\beta M_\Omega
+\log\operatorname{Tr}_{\mathscr V}e^{-\beta A}.
\tag{4}
\]

The auxiliary factor and the source mass floor remain at the original inverse temperature \(\beta\).

## Nearest commuting pair

For each \(X\in\mathcal T_{r,D}\), a Hilbert–Schmidt nearest commuting tuple \(C\) exists: the commuting cone is closed in a finite-dimensional Euclidean space, and the distance minimization may be restricted to a bounded ball. Write \(Y=X-C\).

Since \(tC\) is commuting for every real \(t\), differentiating \(|X-tC|^2\) at \(t=1\) gives

\[
\langle Y,C\rangle=0,
\qquad
|X|^2=|C|^2+|Y|^2,
\qquad
|C|\le\sqrt n\,D,
\quad |Y|\le\sqrt n\,r.
\tag{5}
\]

This also holds when \(C=0\). Simultaneous conjugation diagonalizes \(C\) without changing these bounds. A scalar phase changes a unitary diagonalizer into an \(SU(n)\) diagonalizer while leaving its conjugation action unchanged.

Apply the occupied-product-cell construction of the geometric input to all these actual nearest pairs. At operator mesh \(K=1\), it supplies actual total-tuple centers \(B_j=C_j+Y_j\) and

\[
\boxed{
\begin{aligned}
\mathcal T_{r,D}
&\subset\bigcup_{j=1}^J
\left\{X:\inf_{U\in SU(n)}\|X-UB_jU^\dagger\|_{\max}\le1\right\},\\
\log J
&\le\log2+8192n^2r^2
+9n\log\!\left[5(1+4D)\right].
\end{aligned}
}
\tag{6}
\]

Every center may be chosen from the source pair set. Neither \(B_j\) nor its residual \(Y_j\) is required to have bounded operator norm independent of \(n,D\). No nearest-point uniqueness, fiber transport, or continuous diagonalizer is used.

## Uniform local assembly

The arbitrary-center local theorem gives, for every traceless Hermitian \(B\),

\[
\operatorname{Tr}_{L^2(B+\mathcal O)\otimes\mathscr F_n}
e^{-bH_{n,0}^{B+\mathcal O,D}}
\le e^{C_{b,L}n^2},
\qquad
\mathcal O\subset\{Y:\|Y\|_{\max}<L\},
\tag{7}
\]

with ordinary Dirichlet boundary condition and all original coordinates and fermions. Its constant does not depend on \(B\). The retained affine residual is \([B,B]_R=\mathcal L_BB/2\); translating the corresponding oscillator only translates its bounded soft-coordinate domain. Thus (7) applies to every center in (6), including the centers representing operator-norm spikes.

Use the arbitrary-center orbit transfer with \(a=1\): seeds have operator width \(2\), outer ordinary tubes width \(3\), and the compact invariant convolution scale is \(1/4\). The ambient isometry has physical IMS loss \(Cn^2\), independently of \(J\). Retain the source mass floor, warm the original nonnegative massless operator to \(\beta_0\), and keep the auxiliary weight at \(\beta\). The resulting actual joint physical heat comparison is

\[
Z_{{\rm phys},\Omega}(\beta;A)
\le
e^{C_{\beta_0}n^2+\log J-\beta M_\Omega}
\operatorname{Tr}_{\mathscr V}e^{-\beta A}.
\tag{8}
\]

Inserting (6), using \(1+4D\le4(\mathrm e+D)\), and absorbing the rank-linear constant into \(C_{\beta_0}n^2\) proves (3).

## Scope

The normalized Hilbert–Schmidt width \(r\) may be any fixed constant. There is no global operator-width assumption on \(X-C\), no center-density restriction, and no restriction on collision-block number or balance. Formula (3) also records the explicit \(n^2r^2\) cost when the width varies.

The theorem is an actual Dirichlet heat bound for the source region (2). It does not infer proximity to the commuting variety from a small commutator potential, and it does not estimate a full-space heat trace with an inserted spatial cutoff. A global radial decomposition or a geometric bridge from a different class must supply those additional steps separately.
