# Two-block canonical heat comparison

This note proves an actual local singlet heat bound with canonical internal BFSS heat traces and scalar cost \(802(N^2-1)/r^2\). It combines the [canonical connection comparison](two-block-canonical-connection.md) with two applications of Golden–Thompson. The remaining center connection is controlled through a positive diagonal heat kernel, so the argument does not assume that ordered internal fermion path weights are positive.

The complete [entry](../ENTRY.md), [problem](../input/problem.md), [two-block covariant source](two-block-covariant-kinetic.md), [canonical connection source](two-block-canonical-connection.md), and [canonical joint-model comparison](coherent-block-stability.md) fix the conventions and scope. The result concerns a chosen injective two-block normal tube; no collision cover or complete physical heat bound follows from this local theorem alone.

## Actual tube and comparison domain

Fix \(N=n_1+n_2\), \(d=N^2-1\), \(q=2n_1n_2\), and \(n_{\rm f}=8q=16n_1n_2\). Choose constants \(R,M>0\) with

\[
M\le\frac R{64},\qquad r=R-6M\ge8.
\tag{1}
\]

The block-scalar center \(C\) satisfies \(|c_1-c_2|\ge R\). The block-traceless internal tuple belongs to

\[
\mathcal A_M=\{A:\max_I\|A_I\|_{\rm op}<M\}.
\tag{2}
\]

Let \(\Omega_{\rm tube}\) be a gauge-invariant Dirichlet domain in an injective normal patch of the chosen reducible branch. Assume its coordinates satisfy (1)–(2) and

\[
L_{C+A}^*Y=0,\qquad \max_I\|Y_I\|_{\rm op}<r/32.
\tag{3}
\]

The branch and injectivity requirements are the ones in [block normal geometry](block-normal-geometry.md#branch-qualification). They are assumptions on this physical tube, not consequences of the scalar center separation.

At each center, use radial Kato transport from the center-normal space to the true background-normal space. Its reference fast space depends on \(C\), but is independent of \(A\). In this frame the internal derivatives are canonical and the center derivative is a unitary normal connection acting on fast bosons. The internal and cross fermion frames remain fixed.

The [uniform form comparison](two-block-canonical-connection.md) implies on the actual compact singlet Dirichlet core

\[
\widetilde H_{N,m}^{\Omega_{\rm tube}}
\ge T_C^\nabla+M_m(C)
+\frac14H_{{\rm int},m}^{\rm can}
+\frac14N_{\rm b}(C,A)+F_{\rm exc}(C,A)
-\frac{802d}{r^2}.
\tag{4}
\]

The nonnegative normal mass has been dropped. The canonical internal Hamiltonian is the sum of the two complete block Hamiltonians with ambient kinetic coefficient \(1/(2N)\), ambient quartic coefficient \(N/2\) in the unordered-pair convention, the original Yukawa term, and positive mass \(Nm^2|A|^2/2\). It is nonnegative on the full internal Hilbert space, before imposing an internal singlet condition.

The physical cone in (3) need not become a product domain after Kato transport. First establish (4) on that domain, then extend its Dirichlet sections by zero into the comparison bundle over

\[
\mathcal C_R\times\mathcal A_M,
\qquad
\mathcal C_R=\{C:|c_1-c_2|>R\},
\tag{5}
\]

with the complete reference fast fiber. If the original center domain is smaller, enlarge it to (5). These are enlargements of the comparison form domain, not an assertion that the physical normal addition map is injective on the enlarged set. The canonical comparison bundle and its orthogonal center connection are defined there independently of that map.

Residual block equivariance may also be removed for an upper heat bound. Hence all internal ordinary fermion states and all fast states occur in the comparison. The relative block-center fermions give a factor \(256\). No product of internal singlet heat traces is used.

## Fast factor

The hypotheses imply both excitation gaps are at least

\[
g=\frac r{\sqrt2}.
\tag{6}
\]

For the bosons, this follows from the actual normal Hessian estimate in the canonical connection source. For the fermions, write \(D_I=B_I^1\,\cdot-\,\cdot\,B_I^2\), \(S=\sum_ID_I^2\ge r^2\), and \(C_{IJ}=[D_I,D_J]\). The internal amplitude bound gives

\[
\|C_{IJ}\|\le4M^2,\qquad
\left\|\sum_{I<J}\Gamma^I\Gamma^J\otimes C_{IJ}\right\|
\le144M^2\le\frac{144}{58^2}r^2<\frac{r^2}{2}.
\tag{7}
\]

Thus the square of the cross one-particle fermion operator is at least \(r^2/2\). There are \(n_{\rm f}\) real bosonic oscillators and \(n_{\rm f}\) complex fermion excitation modes. Put

\[
\mathcal B(C,A)=\frac14N_{\rm b}(C,A)+F_{\rm exc}(C,A)\ge0.
\]

Its complete fiber heat trace obeys the uniform estimate

\[
\operatorname{Tr}_{\rm fast}e^{-\beta\mathcal B(C,A)}
\le\mathfrak F_{\beta,r}
:=
\left(
\frac{1+e^{-\beta r/\sqrt2}}
{1-e^{-\beta r/(4\sqrt2)}}
\right)^{n_{\rm f}}.
\tag{8}
\]

No vacuum sector was selected. One can weaken (8) to
\(\coth(\beta r/(8\sqrt2))^{n_{\rm f}}\), but the displayed numerator keeps the full fermionic coefficient.

## Positive diagonal kernel lemma

The following argument is the heat step specific to the split in (4). Temporarily compress the fast bosons to a finite isotropic Hermite bundle. Orthogonal normal transport preserves every total Hermite-degree cutoff, so this compression is preserved by the center connection. It is also independent of \(A\) in the Kato frame. Keep the full finite cross fermion space.

On the product base, define

\[
\mathscr A=T_C^\nabla+M_m(C),\qquad
\mathscr B=\frac14H_{{\rm int},m}^{D,\mathcal A_M}+\mathcal B(C,A).
\tag{9}
\]

The first operator is a direct integral over the internal coordinate \(A\); the second is a direct integral over \(C\). Both are nonnegative. A compressed fast operator is understood in (9) during this finite-bundle step.

Golden–Thompson is used in its positive sandwich form,

\[
\operatorname{Tr}e^{-\beta(\mathscr A+\mathscr B)}
\le
\operatorname{Tr}\!\left(
e^{-\beta\mathscr A/2}e^{-\beta\mathscr B}e^{-\beta\mathscr A/2}
\right).
\tag{10}
\]

The right side means
\(\|e^{-\beta\mathscr B/2}e^{-\beta\mathscr A/2}\|_{\rm HS}^2\).
Neither separate exponential is required to be trace class on the joint base. In particular, no unproved cyclic trace-class property of the unsymmetrized product is needed.

Let \(K_{\mathscr A}^{A}(C,C')\) and \(K_{\mathscr B}^{C}(A,A')\) denote their fiberwise kernels. The complementary direct-integral structure turns the sandwich trace into

\[
\int_{\mathcal C_R}\!dC\int_{\mathcal A_M}\!dA\,
\operatorname{tr}\!\left[
K_{\mathscr A}^{A}(C,C)
K_{\mathscr B}^{C}(A,A)
\right].
\tag{11}
\]

One can obtain (11) directly by writing the Hilbert–Schmidt norm in (10), then applying the semigroup property in the two complementary variables. The integrands are traces of products of positive operators.

For each fixed internal \(A\), the finite vector-bundle Feynman–Kac formula, with only the scalar center mass potential, applies as in [regular-tube heat](regular-tube-heat.md#finite-bundle-heat-estimate); see [Güneysu, Theorem 2.11](https://arxiv.org/pdf/1109.0151). Parallel transport is unitary, and killing imposes the Dirichlet boundary, so

\[
\|K_{\mathscr A}^{A}(C,C')\|_{\rm op}
\le k_{C,m}^{D}(C,C').
\]

The diagonal kernel of a self-adjoint heat semigroup is positive semidefinite, by its half-time semigroup factorization. Hence the stronger diagonal order statement holds:

\[
0\le K_{\mathscr A}^{A}(C,C)
\le k_{C,m}^{D}(C,C)I.
\tag{12}
\]

This is applied to the entire positive matrix \(K_{\mathscr B}^{C}(A,A)\), rather than to a fermion weight along an individual path. Combining (10)–(12),

\[
\operatorname{Tr}e^{-\beta(\mathscr A+\mathscr B)}
\le\int_{\mathcal C_R}dC\,
k_{C,m}^{D}(C,C)\,
\operatorname{Tr}_{A,\rm int,fast}e^{-\beta\mathscr B(C)}.
\tag{13}
\]

## Canonical internal trace

At each fixed \(C\), apply Golden–Thompson once more, now between the canonical internal Hamiltonian and the multiplication operator \(\mathcal B(C,A)\). Its positive sandwich trace has diagonal expression

\[
\int_{\mathcal A_M}dA\,
\operatorname{tr}_{\rm int}\!\left[
K_{{\rm int},\beta/4}^{D}(A,A)
\right]
\operatorname{Tr}_{\rm fast}e^{-\beta\mathcal B(C,A)}.
\tag{14}
\]

The tensor-factor separation in (14) is exact: the internal heat operator acts on internal fermions, while \(\mathcal B\) acts on fast bosons and cross fermions. Their dependence on the same coordinate \(A\) does not cause a problem for this diagonal expression. Equation (8) therefore gives

\[
\operatorname{Tr}e^{-\beta\mathscr B(C)}
\le\mathfrak F_{\beta,r}
\operatorname{Tr}e^{-\beta H_{{\rm int},m}^{D,\mathcal A_M}/4}.
\tag{15}
\]

For a finite Hermite compression, the compressed fiber heat trace is at most its complete fiber heat trace by the variational principle. Thus the same constant in (15) is uniform in that compression.

Dirichlet domain enlargement bounds the remaining internal trace by the complete ordinary product

\[
\operatorname{Tr}e^{-\beta H_{{\rm int},m}^{D,\mathcal A_M}/4}
\le\prod_{s=1}^2 Z_{n_s,m}^{(N),\rm all}(\beta/4).
\tag{16}
\]

Here \(Z_{n,m}^{(N),\rm all}(u)\) is the full trace of a center-removed rank-\(n\) BFSS block with ambient coupling \(1/N\), positive mass \(m\), and inverse temperature \(u\), without a singlet projection. Set \(Z_{1,m}^{(N),\rm all}=1\). These finite-rank positive-mass traces are finite by the same scalar confinement and linear fermion estimate as for the full ambient theory.

The relative center has nine orthonormal coordinates for the metric
\(\sum_sn_s|dc_s|^2\), subject to \(\sum_sn_sc_s=0\).
Its kinetic coefficient is \(1/(2N)\), and its mass coefficient is \(Nm^2/2\), so the center oscillator frequency is \(m\). Consequently,

\[
\int_{\mathcal C_R} k_{C,m}^{D}(C,C)\,dC
\le[2\sinh(\beta m/2)]^{-9}.
\tag{17}
\]

## Full local heat bound

Combining (4), (8), (13), and (15)–(17) gives

\[
\boxed{
\begin{aligned}
Z_{\Omega_{\rm tube},N,m}^{D,\rm singlet}(\beta)
\le{}&
\exp\!\left(\frac{802\beta d}{r^2}\right)
\frac{256}{[2\sinh(\beta m/2)]^9}
\left(
\frac{1+e^{-\beta r/\sqrt2}}
{1-e^{-\beta r/(4\sqrt2)}}
\right)^{16n_1n_2}
\prod_{s=1}^2 Z_{n_s,m}^{(N),\rm all}(\beta/4).
\end{aligned}
}
\tag{18}
\]

The separation condition and scalar cost are independent of \(m\). Internal amplitudes are still restricted by (2) in the physical domain, but no \(O(N^2M)\) scalar replacement of the internal fermionic Hamiltonians occurs. Instead (18) contains their complete canonical ordinary heat traces.

## Closure and limitation

For the trace argument, first exhaust the center and internal product domains by relatively compact Dirichlet subdomains and use the finite isotropic Hermite bundles described above. All coefficient matrices are then smooth on the compact parameter patches; the nonnegative comparison forms have the usual smooth-section cores. The center connection preserves the Hermite projections exactly, and the internal canonical derivative commutes with them.

As the Hermite cutoff increases, finite Hermite sections with compact smooth base coefficients form a core for the sum of the center connection form, the canonical internal form, and the positive quadratic fast form. This follows locally from the Hermite expansion and then from a smooth partition of unity; on compact base sets all coefficients and their derivatives are bounded. Thus the Galerkin forms converge to the joint Friedrichs form. Strong semigroup convergence and lower semicontinuity of the positive trace pass the uniform estimate to the complete fast space. Increasing the base exhaustions gives the same conclusion on the product domain in (5).

The comparison form is a sum of nonnegative closed forms, including the positive mass and full canonical internal Hamiltonian. Its compact core and the bound (4) therefore also justify extending the actual compact-core inequality to the physical Dirichlet closure. In particular, no signed internal multiplication operator is closed after discarding its stabilizing internal kinetic energy.

The applications of Golden–Thompson are the same matrix heat principle used in [coherent block stability](coherent-block-stability.md#full-trace-proof); its primary source is [Golden's trace inequality](https://journals.aps.org/pr/abstract/10.1103/PhysRev.137.B1127). The additional center step is justified by the positive diagonal order (12), not by positivity of a time-ordered fermion trace. The [actual internal path obstruction](internal-fermion-path-obstruction.md) shows why that distinction matters even for an SU(2) internal block.

Equation (18) is an actual local two-block theorem. It does not compare the internal ordinary traces with internal singlet traces, supply a multiblock recurrence, construct an injective collision cover, prove a mass-uniform upper bound for the full physical energy, or establish any prescribed rank-first limit.

The complete eighteen-equation source passed the [independent heat audit](two-block-canonical-heat-review.md), including two further reviews of the complementary-variable kernel argument. The audit checked the actual form input, both positive sandwich traces, all multiplicities, product-domain enlargement, and the combined Hermite and Friedrichs limits. No mathematical correction to the heat argument was required.
