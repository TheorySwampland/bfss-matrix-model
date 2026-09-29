# Coherent block stability

This note combines the [nonlinear adapted-fiber estimate](block-normal-completion.md) with the complete internal BFSS Hamiltonians. It proves an all-state form and heat bound for a joint model with canonical internal kinetic energy. A small internal-quartic loss becomes a scalar cost of order \((N^2-1)/g^2\), while a coefficient tending to one of every full internal Hamiltonian is retained. Internal fermions are not replaced by a chosen vacuum or restricted to singlets.

The complete [entry](../ENTRY.md) and [problem](../input/problem.md) were read. The actual BFSS horizontal metric and normal connection have not been identified with the canonical internal kinetic energy used here. Thus the theorem closes an internal-stability and trace step for the stated model; it is not yet a physical collision-tube trace theorem.

The complete form, trace, domain, and normalization argument passed an [independent written audit](coherent-block-stability-review.md).

## Model and result

Fix a partition \(N=n_1+\cdots+n_K\), with \(K\ge2\), and put

\[
d=N^2-1,\qquad d_{\rm int}=\sum_s(n_s^2-1),
\qquad Q=\sum_{s<t}n_sn_t,\qquad c_*=1+2\sqrt2.
\tag{1}
\]

Choose fixed scalar block centers \(c_s\in\mathbb R^9\), satisfying \(\sum_s n_sc_s=0\) and \(|c_s-c_t|\ge2g\). Assume

\[
g^3\ge4c_*,\qquad a=g/32,\qquad
\mathcal A=\prod_s\{A_s:\operatorname{Tr}A_{s,I}=0,
\ \max_I\|A_{s,I}\|_{\rm op}<a\}.
\tag{2}
\]

Set \(B_{s,I}=c_{s,I}1_{n_s}+A_{s,I}\). The cross normal space is the real space of off-block Hermitian tuples satisfying, for each pair,

\[
\sum_I(B_{s,I}Y_{st,I}-Y_{st,I}B_{t,I})=0.
\tag{3}
\]

Choose a smooth orthogonal trivialization of these spaces over \(\mathcal A\), identifying them with a fixed \(\mathbb R^{16Q}\). Such a trivialization exists here: the cross column operator differs from its scalar-center value by at most \(6a\), whereas every center singular value \(\omega\) is at least \(2g\). If \(P_B\) is the background-normal projection and \(y\) is center-normal, then \(\|(1-P_B)y\|\le6a\|y\|/(\omega-6a)\le3\|y\|/29\). Projection of the fixed center-normal space onto (3), followed by polar normalization, is therefore an invertible smooth isometry, extending to the closed amplitude cone. The model below is defined using canonical derivatives in this chosen trivialization. It does not insert a connection into those derivatives.

Let

\[
H_{{\rm int},m}=T_A+V_{\rm int}(A)+F_{\rm int}(A)
+\frac{Nm^2}{2}|A|^2,\qquad
T_A=-\frac1{2N}\Delta_A,
\tag{4}
\]

with Dirichlet realization on \(\mathcal A\), and with the full internal fermion space. Every block has ambient coupling \(1/N\), not \(1/n_s\). For a rank-one block its internal Hilbert space is one dimensional. Denote its ordinary full trace by \(Z^D_{n_s\mid N,m}(\beta;a)\).

At each \(A\), let \(H_{\rm fib}(A)\) be the complete adapted cross-fiber operator from [the nonlinear source](block-normal-completion.md): Euclidean normal kinetic energy, the full potential \(V(B+Y)-V_{\rm int}(A)\), the complete cross-fermion term \(F_{\rm cross}(B)\), and every Yukawa term linear in \(Y\). In particular the last term can mix internal, relative, and cross fermions. Its Dirichlet fiber domain is

\[
\max_I\|Y_I\|_{\rm op}<\frac{g}{64\sqrt2}.
\tag{5}
\]

Define the joint model by the Friedrichs closure of

\[
\mathscr K_{N,m}=H_{{\rm int},m}+H_{\rm fib}(A),
\tag{6}
\]

on smooth compactly supported sections of (2), (5), with all fermions retained. A nonnegative normal mass may also be added. Write

\[
\varepsilon=\frac{2c_*}{g^3},\qquad \theta=1-\varepsilon\ge\frac12.
\tag{7}
\]

Let \(N_{\rm b}(A)\) be the positive bosonic excitation of the actual adapted quadratic Hessian, and let \(F_{\rm exc}(A)\) be the complete cross-fermion Hamiltonian above its pointwise ground energy. Then

\[
\boxed{\quad
\mathscr K_{N,m}\ge
\theta H_{{\rm int},m}
+\frac5{16}N_{\rm b}(A)+F_{\rm exc}(A)
-\frac{2082d}{g^2}.
\quad}
\tag{8}
\]

The associated ordinary trace satisfies, for \(m\ge0\) and \(\beta>0\),

\[
\boxed{\begin{aligned}
\operatorname{Tr}e^{-\beta\mathscr K_{N,m}}
\le{}&e^{2082\beta d/g^2}\,
256^{K-1}
\coth\!\left(\frac{5\beta g}{32\sqrt2}\right)^{16Q}
\prod_s Z^D_{n_s\mid N,m}(\theta\beta;a).
\end{aligned}}
\tag{9}
\]

All internal traces are finite even at \(m=0\), since their Dirichlet configuration domains are bounded. The constants in (8), (9) are independent of the ranks, number of blocks, center amplitudes, and ratios between center separations. The centers remain fixed parameters in this theorem.

## Uniform hypothesis check

On \(\operatorname{Hom}(\mathbb C^{n_t},\mathbb C^{n_s})\), put \(D_I=L_{B_{s,I}}-R_{B_{t,I}}\), \(S=\sum_I D_I^2\), and \(E_{IJ}=[D_I,D_J]\). For \(\nu=(c_s-c_t)/|c_s-c_t|\),

\[
D_\nu\ge(|c_s-c_t|-6a)1\ge g1,
\qquad S\ge D_\nu^2\ge g^2 1.
\tag{10}
\]

Each commutator has norm at most \(4a^2\), so the vector curvature matrix satisfies \(\|E\|\le32a^2\le g^2/4\). Hence the true normal bosonic Hessian is positive, with every oscillator frequency at least \(g/\sqrt2\). These are the hypotheses of the [quadratic normal theorem](block-normal-quadratic.md) and its nonlinear continuation.

The one-particle cross fermion operator is \(h=\Gamma^I D_I\). Its scalar-center part has eigenvalues \(\pm|c_s-c_t|\), and its internal perturbation has norm at most \(18a\). Thus every fermion excitation frequency is at least \(2g-18a>g\). The spectral projections may vary with \(A\); this gap statement does not choose a fixed fast vacuum.

The nonlinear adapted-fiber estimate consequently gives

\[
H_{\rm fib}(A)\ge
\frac5{16}N_{\rm b}(A)+F_{\rm exc}(A)
-\frac{2064d}{g^2}-\varepsilon V_{\rm int}(A).
\tag{11}
\]

The quartic coefficient follows from the exact cross-commutator identity

\[
\sum_{s<t}\sum_{I<J}\|[D_I,D_J]\|_{\rm HS}^2
=\sum_s(N-n_s)\sum_{I<J}
\|[A_{s,I},A_{s,J}]\|_{\rm HS}^2
\le2V_{\rm int}.
\tag{12}
\]

In particular the factor in (11) is uniform over partitions.

## Internal coefficient retained

The [traced supercharge identity](operator-review.md#clifford-check) gives \(H_{{\rm int},0}\ge0\) on the full internal space with ambient coupling \(1/N\). It applies independently to every block. The positive mass term and a Dirichlet restriction preserve this positivity.

For the Yukawa norm, each spatial term in a rank-\(n\) block can be diagonalized in color. Its full Clifford norm is \(8\sum_{u<v}|\lambda_u-\lambda_v|\), bounded by \(8n(n-1)a\le8(n^2-1)a\). Summing nine spatial directions and all blocks gives

\[
\|F_{\rm int}(A)\|\le72d_{\rm int}a.
\tag{13}
\]

The following exact coefficient identity is the useful step:

\[
\begin{aligned}
H_{{\rm int},m}-\varepsilon V_{\rm int}
&=(1-\varepsilon)H_{{\rm int},m}
+\varepsilon\left(T_A+\frac{Nm^2}{2}|A|^2+F_{\rm int}\right)\\
&\ge\theta H_{{\rm int},m}
-72\varepsilon d_{\rm int}a.
\end{aligned}
\tag{14}
\]

It is not an assertion that an arbitrary quartic loss leaves BFSS nonnegative. Its scalar repair explicitly uses the amplitude cone. Since \(a=g/32\), the last cost is \((9/2)c_*d_{\rm int}/g^2\). Adding (11) gives (8), because \(d_{\rm int}\le d\) and \(2064+(9/2)(1+2\sqrt2)<2082\). This is an inequality on all states, including charged internal sectors and states entangled with the fast variables.

## Full trace proof

After applying (8), enlarge the Dirichlet fiber domain to its complete normal space. In the chosen trivialization this gives the comparison

\[
L=\theta H_{{\rm int},m}\otimes1+\mathcal B(A),
\qquad \mathcal B(A)=\frac5{16}N_{\rm b}(A)+F_{\rm exc}(A)\ge0.
\tag{15}
\]

The operator \(\mathcal B(A)\) acts as the identity on internal fermions. There are \(16Q\) real bosonic oscillator modes, \(16Q\) complex cross-fermion modes, and \(8(K-1)\) complex relative fermion zero modes. The gap bounds above imply

\[
\operatorname{Tr}_{\rm fast}e^{-\beta\mathcal B(A)}
\le C_{\beta,g}:=
256^{K-1}\coth\!\left(\frac{5\beta g}{32\sqrt2}\right)^{16Q}.
\tag{16}
\]

Every occupation of every fast mode is included.

To justify the infinite fiber, let \(P_j\) project onto total Hermite degree at most \(j\) of a fixed-frequency isotropic oscillator in the chosen fixed normal coordinates, with all fast fermions included. These projections are independent of \(A\), hence commute with \(H_{{\rm int},m}\). The compressed \(\mathcal B_j=P_j\mathcal B P_j\) is a bounded matrix-valued multiplication operator on the bounded base domain. Fiber min–max gives \(\operatorname{tr}e^{-\beta\mathcal B_j(A)}\le C_{\beta,g}\).

The trace Golden–Thompson inequality, in its bounded-perturbation form, now gives

\[
\begin{aligned}
\operatorname{Tr}e^{-\beta(\theta H_{{\rm int},m}\otimes1+\mathcal B_j)}
&\le\operatorname{Tr}\left[
e^{-\theta\beta H_{{\rm int},m}/2}
e^{-\beta\mathcal B_j}
e^{-\theta\beta H_{{\rm int},m}/2}\right]\\
&\le C_{\beta,g}\operatorname{Tr}e^{-\theta\beta H_{{\rm int},m}}.
\end{aligned}
\tag{17}
\]

The trace inequality originates with [Golden](https://journals.aps.org/pr/abstract/10.1103/PhysRev.137.B1127). In the second line, partial trace over the finite fast space turns \(e^{-\beta\mathcal B_j(A)}\) into a scalar multiplication operator bounded by \(C_{\beta,g}\), while leaving the internal heat operator intact. No positivity of individual entries of its matrix kernel is required. Equivalently, its diagonal kernel is positive semidefinite, which yields the same inequality after integration. The fast exponential is not claimed to be bounded by a scalar multiple of the identity using its eigenvalue ordering under a different operator.

For each fixed center configuration, the normal oscillator coefficients and their inverses are uniformly bounded on the closure of \(\mathcal A\); the lower gap is positive there. Its forms are uniformly equivalent to the fixed isotropic oscillator form, up to an additive constant. Hermite truncation therefore approximates a compact base-smooth form core in the fast form norm. It also converges in the internal Sobolev form norm, since \(P_j\) is base independent. Cutting off Hermite functions at large normal radius puts the approximants in the defining compact core. Thus these compressions exhaust the Friedrichs form of (15). Strong semigroup convergence and lower semicontinuity of the positive trace pass (17) to \(L\).

Finally, the internal domain is a product and its Hamiltonian is a sum of independent block Hamiltonians. Hence its trace factors into the product in (9). Min–max applied to (8), followed by the Dirichlet enlargement, proves (9).

## Two-block improvement

When \(K=2\), the [complete two-block estimate](block-normal-quadratic.md#complete-two-block-normal-fiber) needs no normal amplitude cutoff: its cubic interaction vanishes and its remaining normal quartic is nonnegative. For the same canonical joint model, one may therefore omit (5), retain \(N_{\rm b}/2\) in (8), and replace \(2082\) by \(498\). The scalar calculation is \(480+(9/2)c_*<498\). Its heat bound is

\[
\boxed{
\operatorname{Tr}e^{-\beta\mathscr K_{N,m}}
\le e^{498\beta d/g^2}\,256\,
\coth\!\left(\frac{\beta g}{4\sqrt2}\right)^{16n_1n_2}
\prod_{s=1}^2 Z^D_{n_s\mid N,m}(\theta\beta;a).
}
\tag{18}
\]

The lower comparison controls the oscillator form on the complete fast space. The original positive quartic defines the usual Friedrichs form sum after the bounded-below matrix potential is included. Its compact core and the same comparison-domain enlargement justify min–max; only the quadratic comparison operator is Hermite compressed in the heat proof. This removes the fast-amplitude restriction for two blocks without changing the canonical-internal-kinetic scope.

## Scope

The complete nonlinear cross potential and every cross-coordinate Yukawa term are present in (6). The form bound preserves full internal Hamiltonians, and the heat bound uses their actual ordinary traces. No internal or cross vacuum projection is used.

The prescribed joint model has canonical internal derivatives in a chosen normal trivialization. The actual Euclidean BFSS tube has a horizontal connection, a shape-dependent metric, and a Jacobian. Identifying or controlling those terms while preserving the internal supersymmetric coefficients is a separate task. A fixed loss of internal kinetic energy alone cannot be silently inserted into (14). The current theorem therefore does not supply a physical collision-tube upper bound, a global localization cover, a mass-removed thermal-energy estimate, or any of the required rank-first full-sequence limits.
