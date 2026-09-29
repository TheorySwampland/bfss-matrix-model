# Operator review

This is an independent adversarial review of [the operator audit](operator-audit.md), against the complete [entry](../ENTRY.md) and [problem](../input/problem.md). The algebra below was rederived from the stated canonical commutators. The finite-\(N\) conclusions survive the review: the Hamiltonian normalization, full-space positivity, positive-mass confinement, and fixed-\(N\) ground-energy removal argument are consistent. There is no operator-level counterexample to the proposed thermal limit here.

The additional domain detail needed to make the audit fully explicit is why its core confinement estimate extends to the specified form sum. A common-form-core argument is supplied below. This is an omitted justification that can be supplied, not a failure of the estimate.

## Clifford check

Use the audit's notation \(B_{IJ}^a=f^{abc}x_I^bx_J^c\), \(d=N^2-1\), and \(\Gamma^{IJ}=\tfrac12[\Gamma^I,\Gamma^J]\). All spatial double sums below are ordered.

The Hermitian basis normalization gives

\[
\sum_{a,c} f^{abc}f^{aec}=2N\delta_{be}.
\]

For example, completeness gives \(\sum_a[t^a,[t^a,Y]]=2NY\) for traceless \(Y\). Thus importing the more common half-normalized generators without rescaling would introduce a wrong factor of two.

The stated matrix Yukawa term expands to

\[
F=-\frac i2f^{abc}x_I^b\Gamma^I_{\alpha\beta}
\psi_\alpha^a\psi_\beta^c
=\frac i2f^{abc}x_I^c\Gamma^I_{\alpha\beta}
\psi_\alpha^a\psi_\beta^b.
\]

No ordering constant appears: the coefficient in the two combined fermion indices is antisymmetric. The coefficient \(i\) multiplies an anti-Hermitian Clifford bilinear, giving a Hermitian multiplication operator.

The gamma identities needed for the traced supercharge square follow directly from the Clifford relations:

\[
\operatorname{tr}(\Gamma^I\Gamma^J)=16\delta_{IJ},
\qquad
\operatorname{tr}((\Gamma^{IJ})^T\Gamma^{KL})
=16(\delta_{IK}\delta_{JL}-\delta_{IL}\delta_{JK}),
\]

\[
\operatorname{tr}(\Gamma^K\Gamma^{IJ})=0,
\qquad
\sum_I\Gamma^I\Gamma^{IJ}=8\Gamma^J.
\]

The odd traces vanish by conjugating with a gamma matrix whose index is absent from the product. In the last identity, the term \(I=J\) vanishes and each of the other eight terms is \(\Gamma^J\). No Fierz identity is used.

Let

\[
K_\alpha=N^{-1/2}p_I^a\Gamma^I_{\alpha\beta}\psi_\beta^a,
\qquad
W_\alpha=\frac{\sqrt N}{2}B_{IJ}^a\Gamma^{IJ}_{\alpha\beta}\psi_\beta^a.
\]

These are symmetric on the common smooth compact core. For any linear Clifford expression with commuting coefficients, the square is one half the sum of squared coefficients because \(\{\psi_u,\psi_v\}=\delta_{uv}\). Consequently,

\[
\sum_\alpha K_\alpha^2=\frac8N p^2=16T,
\qquad
\sum_\alpha W_\alpha^2=4N\sum_{I,J,a}(B_{IJ}^a)^2=16V.
\]

For the mixed term, first place every momentum to the right. The coefficient of a remaining momentum is a trace \(\operatorname{tr}(\Gamma^K\Gamma^{IJ})\), so it vanishes. The remaining term is exactly

\[
\begin{aligned}
\sum_\alpha\{K_\alpha,W_\alpha\}
&=\frac12[p_K^a,B_{IJ}^b]
(\Gamma^K\Gamma^{IJ})_{\beta\gamma}
\psi_\beta^a\psi_\gamma^b\\
&=-8i f^{bac}x_J^c\Gamma^J_{\beta\gamma}
\psi_\beta^a\psi_\gamma^b\\
&=8i f^{abc}x_J^c\Gamma^J_{\beta\gamma}
\psi_\beta^a\psi_\gamma^b=16F.
\end{aligned}
\]

Here

\[
[p_K^a,B_{IJ}^b]
=-if^{bac}(\delta_{KI}x_J^c-\delta_{KJ}x_I^c),
\]

and antisymmetry in \(I,J\) supplies the factor of two in the contraction. This explicitly verifies the sign most susceptible to an error.

It follows on the full compact smooth core that

\[
\sum_{\alpha=1}^{16}(K_\alpha+W_\alpha)^2=16H_N,
\qquad
\langle u,H_Nu\rangle=\frac1{16}\sum_\alpha\|Q_\alpha u\|^2\ge0.
\]

The traced identity is therefore valid before imposing Gauss' law. It does not assert that one fixed \(Q_\alpha^2\) equals \(H_N\) on the full space. The untraced supersymmetry algebra has the gauge term displayed in the audit; its spinor trace vanishes. [Lin and Zheng, equations (3)–(6)](https://arxiv.org/html/2410.14647v2#S1.SS1), provide a matching convention check. Their matrix-component canonical relation omits the traceless projector, so their displayed relation is not a substitute for the exact finite-\(N\) completeness calculation above.

The sign of the optional gauge term can also be checked without relying on that reference. In the untraced anticommutator, the mixed term containing a momentum is

\[
\frac12 B_{IJ}^a p_K^a[\Gamma^{IJ},\Gamma^K]_{\alpha\beta}
=2\Gamma^I_{\alpha\beta}B_{IJ}^ap_J^a
=2\Gamma^I_{\alpha\beta}x_I^af^{abc}x_J^bp_J^c.
\]

It is the positive sign for the displayed bosonic gauge generator. The fermion coefficient is fixed by the Fierz identity used in the full supersymmetry algebra. Explicitly, define

\[
\mathcal F^J_{\alpha\beta;uv}
=\frac12\sum_I
\left(
\Gamma^I_{\alpha u}\Gamma^{IJ}_{\beta v}
+\Gamma^I_{\beta u}\Gamma^{IJ}_{\alpha v}
+\Gamma^I_{\alpha v}\Gamma^{IJ}_{\beta u}
+\Gamma^I_{\beta v}\Gamma^{IJ}_{\alpha u}
\right).
\]

The \(d=9\) identity is

\[
\mathcal F^J_{\alpha\beta;uv}
=\delta_{\alpha\beta}\Gamma^J_{uv}
-\delta_{uv}\Gamma^J_{\alpha\beta}.
\]

This is equation (3.6) in [Lundholm's thesis](https://kth.diva-portal.org/smash/get/diva2%3A319330/FULLTEXT01.pdf). The differentiated mixed term is \(if^{abc}x_J^c\mathcal F^J_{\alpha\beta;uv}\psi_u^a\psi_v^b\). Its first term is \(2\delta_{\alpha\beta}F\); its second is \(2\Gamma^J_{\alpha\beta}x_J^cG_F^c\) with \(G_F^c=-if^{cab}\psi_u^a\psi_u^b/2\). Thus the fermionic and bosonic contributions have the same positive gauge-term sign. This use of Fierz checks the gauge-term sign in the optional untraced formula, while the positivity proof above remains independent of it.

## Domain check

Nonnegativity on the core passes to the self-adjoint closure specified in the problem. No inference from an unbounded formal sum of operators to a common operator domain is needed for that step: approximate in the graph norm of \(H_N\) and take expectations.

The positivity identity also identifies the closed quadratic form of \(H_N\) with the completion of the core in

\[
\|u\|^2+\frac1{16}\sum_\alpha\|Q_\alpha u\|^2.
\]

This statement concerns the form closure of the joint core expression, rather than an unproved assertion that the operator domain is an intersection of second-order domains.

For the scalar regulator, \(q_m=q_H+Nm^2\|ru\|^2/2\) is closed on the intersection of the two nonnegative form domains. That intersection is dense because it contains the invariant compact smooth core.

To justify extending the core confinement estimate, choose smooth radial cutoffs \(\chi_R\) equal to one on a ball of radius \(R\), zero outside a ball of radius \(2R\), and with \(\|\nabla\chi_R\|_\infty=O(R^{-1})\). Multiplication by these cutoffs preserves gauge invariance, and

\[
Q_\alpha(\chi_Ru)=\chi_RQ_\alpha u
-\frac i{\sqrt N}(\partial_I^a\chi_R)
\Gamma^I_{\alpha\beta}\psi_\beta^a u.
\]

For fixed \(N\), the commutator has operator norm \(O(R^{-1})\). Core approximation first extends this formula to the form domain; dominated convergence then gives \(\chi_Ru\to u\) in the \(q_H\) norm and, if \(ru\in L^2\), in the regulator norm as well.

On each compact support, the matrix-valued Yukawa potential is bounded and the quartic potential is nonnegative. Thus the form norm controls the local first Sobolev norm. Conversely, smooth mollification on a fixed compact set converges in the form norm, because all potential coefficients there are bounded. Haar averaging the mollified vectors preserves that convergence and restores invariance. Hence the invariant compact smooth core is a form core for the specified \(q_m\). The audit's core inequalities therefore extend to precisely the Friedrichs form sum in the problem.

This argument also explains why gauge projection does not create a boundary condition: the projection is bounded, commutes with the operator and the radial cutoffs, and preserves compact smooth support.

## Estimate check

Writing \(F=(i/2)\psi^TA\psi\) with \(A\) real antisymmetric, a skew block of singular value \(\sigma\) has Clifford eigenvalues \(\pm\sigma/2\). The full fermion space in the problem contains both occupations of every block, so

\[
\|F(x)\|=\frac14\operatorname{tr}|iA(x)|,
\qquad
\|A(x)\|_{\rm HS}^2=32Nr^2,
\qquad
\|F(x)\|\le\sqrt{32N(N^2-1)}\,r.
\]

The audit's factor \(1/4\), rather than \(1/2\), is correct for the specified Clifford normalization. Completing the scalar square yields

\[
H_{N,m}\ge\frac{p^2}{2N}+\frac{Nm^2}{4}r^2-\frac{32(N^2-1)}{m^2}.
\]

The comparison oscillator has frequency \(m/\sqrt2\). Its eigenvalue ordering, including the finite fermion multiplicity, proves compact resolvent and finite heat trace. Restriction to singlets can only reduce the counting function. Thus the estimate uses min–max comparison correctly and does not rely on the false general assertion that the operator exponential is monotone.

The invariant fermion vacuum used for the Gaussian trial vector exists in the exterior-algebra realization with eight complex adjoint species. Its center action is trivial. With covariance \(1/(2N\omega)\), the independent check gives

\[
\langle T\rangle=\frac{9d\omega}{4},
\quad
\langle V\rangle=\frac{9d}{\omega^2},
\quad
\langle F\rangle=0,
\quad
\left\langle\frac{Nm^2r^2}{2}\right\rangle=\frac{9dm^2}{4\omega}.
\]

In particular, the quartic coefficient uses \(72\) ordered spatial pairs and the Casimir \(2N\). All confinement and trial-energy constants in the audit agree with these independent computations.

## Regulator check

For \(m>0\), a zero eigenvector of the regulated operator would have both \(q_H[u]=0\) and \(ru=0\). The second condition forces the square-integrable vector to vanish. Compact resolvent then implies \(E_0(N,m)>0\); without compact resolvent, excluding a zero eigenvector alone would not suffice.

Assuming the singlet spectral statement \(\inf\sigma(H_N)=0\), the mass-removal argument is rigorous. The operator core is also a form core, so for any \(\varepsilon>0\) it contains a normalized invariant vector \(u\) with \(q_H[u]<\varepsilon\). Compact support ensures \(ru\in L^2\). Consequently,

\[
0\le E_0(N,m)\le\varepsilon+\frac{Nm^2}{2}\|ru\|^2,
\]

and \(E_0(N,m)\downarrow0\) as \(m\downarrow0\) at each fixed \(N\). A normalizable zero-energy state is unnecessary. The trial vector depends on both \(N\) and \(\varepsilon\), so this proves no uniform bound on \(E_0(N,m)/N^2\) after the large-\(N\) limit.

The audit also correctly distinguishes perturbation order from internal-energy order: adding a positive operator decreases the partition function but can either increase or decrease the canonical mean energy. Its two-level counterexample verifies this distinction directly.

## Source check

[Lundholm's doctoral thesis](https://kth.diva-portal.org/smash/get/diva2%3A319330/FULLTEXT01.pdf), printed pages 26–29 and 37–40, was downloaded and inspected. Theorem 3.1 covers both the full Hilbert space and the invariant subspace on their compact smooth cores. Theorem 3.3 gives the singlet essential spectrum \([0,\infty)\). The thesis uses the same orthonormal matrix basis, Clifford generators \(\theta=\sqrt2\psi\), and unit kinetic coefficient. Its reference to Hasler's Theorem 8 supports essential self-adjointness; Hasler's thesis was not independently retrieved because the repository returned HTTP 429.

The precise normalization transfer is \(y=N^{1/3}x\) and

\[
(U_Nu)(y)=N^{-n/6}u(N^{-1/3}y),
\qquad
U_NH_NU_N^{-1}=\frac{1}{2N^{1/3}}H_{\rm Lundholm},
\qquad n=9(N^2-1).
\]

This unitary dilation preserves the invariant compact smooth core. Direct substitution checks the kinetic, quartic, and Yukawa coefficients separately.

A delegated independent source check also retrieved the primary [de Wit–Lüscher–Nicolai paper](https://pure.mpg.de/rest/items/item_153382_1/component/file_153381/content), *Nuclear Physics B* **320** (1989), 135–159. The theorem on printed page 141 constructs gauge-invariant approximate eigenvectors for every nonnegative energy; the detailed proof treats \(SU(N)\), and page 143 specifies the physical Hilbert space. Thus singlet applicability is explicit. The result does not exclude embedded eigenvalues or a threshold eigenstate and should not be described as purely absolutely continuous spectrum.

These sources supply the finite-\(N\) operator input used above. They do not supply the finite-temperature planar limit, pressure differentiability, scalar mass removal after that limit, or identification with the black-D0 equation of state.

## Review verdict

The finite-\(N\) results in [the operator audit](operator-audit.md) pass independent review, with the common-form-core argument above making an implicit analytic step explicit. No normalization defect, gauge-sector positivity failure, or scalar-regulator contradiction has been found. The review supplies no proof or disproof of the candidate's full-sequence large-\(N\) and mass-removal limits, or of the exponent and exact coefficient.
