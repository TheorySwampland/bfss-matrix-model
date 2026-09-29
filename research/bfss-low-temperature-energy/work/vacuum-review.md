# Vacuum review

This independent adversarial review checks [the vacuum floor](vacuum-floor.md) and [the deformation bound](deformation-bound.md) against the full [entry](../ENTRY.md), [problem](../input/problem.md), [operator audit](operator-audit.md), and [operator review](operator-review.md). The weighted-supercharge lower bound passes: its constants, uniformity in the rank, form-domain extension, and restriction to the prescribed singlet space are valid. The BMN trial-state reduction also passes as a conditional statement. Neither result establishes or disproves the required iterated thermal limit.

Review prompted two minor clarifications, now incorporated in the source notes. The absolute-value fermion expectation bound uses both signs of the weighted square, whereas the lower-floor argument needs only the positive sign. Equation (6) of the deformation note is a convenient radius estimate implied by its exact trial expression, rather than a logically equivalent reformulation of every inequality in equation (5). Neither clarification changes a conclusion.

## Weighted square

Write \(d=N^2-1\), \(n=9d\), and \(H_N=T+V+F\) in the conventions of the operator audit. On the invariant compact smooth core, the identities

\[
\sum_\alpha K_\alpha^2=16T,
\qquad
\sum_\alpha W_\alpha^2=16V,
\qquad
\sum_\alpha\{K_\alpha,W_\alpha\}=16F
\]

give, for either \(\varepsilon=+1\) or \(\varepsilon=-1\),

\[
AT+BV+\varepsilon\sqrt{AB}F
=\frac1{16}\sum_\alpha
(\sqrt A K_\alpha+\varepsilon\sqrt B W_\alpha)^2
\geq0,
\qquad A,B\geq0.
\tag{1}
\]

No new gauge term appears after inserting the weights. The three traced identities are valid on the full space, before taking gauge invariants; the nontrivial gauge term in an individual supercharge anticommutator is irrelevant to their sum. Each component is symmetric on the core, so its square has nonnegative expectation without assuming its separate essential self-adjointness.

For completeness, the fermion bound used in the vacuum note is consistent with the canonical anticommutator. If \(F=(i/2)\psi^TA(x)\psi\), a real skew block of singular value \(\sigma\) contributes eigenvalues \(\pm\sigma/2\). Thus

\[
\|F(x)\|=\frac14\operatorname{tr}|iA(x)|
\leq\frac14\sqrt{16d}\,\|A(x)\|_{\mathrm{HS}}.
\]

The orthonormal color basis gives the adjoint Casimir \(2N\), and the spinor trace gives \(16\), hence \(\|A(x)\|_{\mathrm{HS}}^2=32Nr^2\). Consequently \(\|F(x)\|\leq\sqrt{32Nd}\,r\), including the stated factor of \(32\).

Set \(\eta=1-\sqrt{1-a}\) and \(M_m=Nm^2r^2/2\). Subtracting the nonnegative expression in (1) with \(A=1-a\), \(B=1\), and positive sign gives

\[
H_{N,m}\geq aT+\eta F+M_m.
\]

For \(0<\theta<1\), completion of the scalar square gives

\[
\frac{(1-\theta)Nm^2}{2}r^2
-\eta\sqrt{32Nd}\,r
\geq-\frac{16d\eta^2}{(1-\theta)m^2}.
\]

The remaining oscillator is

\[
\frac{a}{2N}p^2+\frac{\theta Nm^2}{2}r^2.
\]

Its mass is \(N/a\), its frequency is \(m\sqrt{a\theta}\), and its ground energy in \(9d\) coordinates is \((9d/2)m\sqrt{a\theta}\). Therefore

\[
H_{N,m}\geq d\left[
\frac92m\sqrt{a\theta}
-\frac{16\eta^2}{(1-\theta)m^2}
\right]\mathbf1.
\tag{2}
\]

The oscillator comparison keeps its zero-point energy. Restricting the inequality to singlets is legitimate regardless of whether one constructs a singlet oscillator ground state.

## Form extension

The core-to-form argument in the operator review is sufficient. More explicitly, the nonnegative self-adjoint closure specified in the problem has form norm determined on its core by

\[
\|u\|^2+\frac1{16}\sum_\alpha\|Q_\alpha u\|^2.
\]

Radial cutoffs preserve the invariant subspace, and their commutators with the first-order \(Q_\alpha\) are bounded by a constant times \(R^{-1}\) for each fixed \(N\). Thus cutoff approximations converge in this form norm and in \(\|ru\|\) whenever the latter is finite. On fixed compact support, the potential matrices are bounded, so the resulting form norm is equivalent to a first Sobolev norm up to a bounded zeroth-order term. Mollification followed by Haar averaging then supplies invariant compact smooth approximations in the sum-form norm.

This proves the needed common form core for \(q_H+Nm^2\|ru\|^2/2\). The constant lower bound (2) passes directly through those approximations. The stronger oscillator comparison also passes by lower semicontinuity of its closed quadratic form. No uniformity in \(N\) of the approximation constants is needed: the inequality is proved separately for each \(N\), with its explicit final constant already independent of \(N\). There is no interchange of a domain limit with the large-rank limit.

## Constant check

For \(0<m\leq1\), choose \(a=m^2/6\) and \(\theta=2/3\). Then

\[
\eta(a)=\frac{a}{1+\sqrt{1-a}}
\leq\frac{a}{1+\sqrt{5/6}}
=(6-\sqrt{30})a.
\]

The positive oscillator term in (2) becomes \((3/2)dm^2\), while the magnitude of its negative term is at most \((4/3)(6-\sqrt{30})^2dm^2\). Thus

\[
H_{N,m}\geq c_*dm^2\mathbf1,
\qquad
c_*=\frac32-\frac43(6-\sqrt{30})^2
=16\sqrt{30}-\frac{173}{2}
=1.135609200826579\ldots>0.
\tag{3}
\]

This is a valid operator lower bound simultaneously for every \(N\geq2\) and \(0<m\leq1\). Taking a ground-state infimum or the mean of the discrete spectrum with positive canonical weights proves both energy inequalities in the vacuum note. The argument uses only the already established finite positive-mass traces, and assumes no planar limit.

The quoted Gaussian upper bound also checks: inserting \(\omega=2\) in the audit's trial expectation gives

\[
\frac{\langle H_{N,m}\rangle}{N^2}
=\left(1-\frac1{N^2}\right)
\left(\frac{27}{4}+\frac{9m^2}{8}\right).
\]

It supplies no mass-vanishing upper bound.

## Small-mass optimization

Put \(a=A_0m^2\) in (2). Using \(\eta(a)=a/2+O(a^2)\), the coefficient after division by \(dm^2\) tends to

\[
f(A_0,\theta)=\frac92\sqrt{A_0\theta}
-\frac{4A_0^2}{1-\theta}.
\]

For fixed \(\theta\), differentiation gives the unique maximum at

\[
A_0^{3/2}=\frac9{32}\sqrt\theta(1-\theta).
\]

At this point the negative term has one quarter of the positive term's magnitude. Maximizing the resulting value over \(\theta\) amounts to maximizing \(\theta^2(1-\theta)\); its unique maximum is at \(\theta=2/3\). It follows that

\[
A_0^3=\frac3{512},
\qquad
\max f=\left(\frac{6561}{4096}\right)^{1/3}
=1.170047150466696\ldots.
\tag{4}
\]

The coefficient in (2), including its error as \(m\downarrow0\), is independent of \(N\). Therefore taking the infimum over \(N\geq2\) before the lower limit in \(m\) is valid and gives precisely equation (7) of the vacuum note. This does not assert an upper bound or an asymptotic equality for the actual ground energy. Numerical evaluation with `uv run --no-project python` independently checked the displayed decimal constants and approach to (4); the analytic calculation above proves them.

## Radius check

The uncertainty estimate follows by applying \(\operatorname{Re}\langle u,x\cdot\nabla u\rangle=-n/2\) and Cauchy–Schwarz to a normalized state, then extending from the core:

\[
\langle p^2\rangle\langle r^2\rangle\geq\frac{n^2}{4},
\qquad
\langle T\rangle\langle r^2\rangle\geq\frac{81d^2}{8N}.
\]

For finite \(\langle T\rangle\) and \(\langle V\rangle\), (1) with both signs implies \(|\langle F\rangle|\leq2\sqrt{\langle T\rangle\langle V\rangle}\). The positive sign alone is enough for the next deduction: a state with \(\langle H_N\rangle=0\) must saturate

\[
0=\langle T+V+F\rangle
\geq\big(\sqrt{\langle T\rangle}-\sqrt{\langle V\rangle}\big)^2,
\]

so \(\langle T\rangle=\langle V\rangle\) and \(\langle F\rangle=-2\langle T\rangle\). If \(u_2=\langle r^2\rangle<\infty\), the pointwise norm bound gives

\[
\frac{81d^2}{4Nu_2}
\leq2\langle T\rangle
\leq\sqrt{32Nd}\sqrt{u_2}.
\]

Cubing after rearrangement yields

\[
\left(\frac{Nu_2}{2d}\right)^3\geq\frac{6561}{4096}.
\]

Thus the conditional radius statement and its coincidence with (4) are correct. It remains a lower radius bound and supplies no existence or uniform upper-moment input.

## Limit-order check

Since \(1-1/N^2\geq3/4\), equation (3) gives, for arbitrary positive sequences with \(m_j\downarrow0\) and \(t_j\downarrow0\), eventually

\[
\frac{E_{N_j,m_j}(t_j)}{t_j^{14/5}}
\geq\frac34c_*\left(\frac{m_j}{t_j^{7/5}}\right)^2.
\]

Hence \(m_j/t_j^{7/5}\to\infty\) forces divergence to positive infinity. Boundedness of the energy ratio requires \(m_j=O(t_j^{7/5})\), with no assertion of sufficiency. If a planar energy exists, its analogous lower bound has no factor \(3/4\). For \(m=qt\) with fixed \(q>0\), the lower bound grows as \(q^2t^{-4/5}\), as stated.

At each fixed \(t>0\), however, the lower bound tends to zero when \(m\downarrow0\). It is therefore entirely compatible with the prescribed order \(N\to\infty\), then \(m\downarrow0\), then \(t\downarrow0\). It neither constrains the problem's existence threshold \(m_0(t)\) nor disproves the target coefficient. The review's conclusion concerns the unshifted Hamiltonian energy in the problem.

## Deformation check

Let \(C=\Gamma^{123}\) and write \(c_I=1/3\) for \(I=1,2,3\), \(c_I=1/6\) otherwise, so that the deformation note uses \(S_\alpha=\sqrt N\sum_Ic_Ix_I^b(\Gamma^IC)_{\alpha\beta}\psi_\beta^b\). The trace identity

\[
\operatorname{tr}((\Gamma^IC)^T\Gamma^JC)=16\delta_{IJ}
\]

gives

\[
\frac1{16}\sum_\alpha S_\alpha^2
=\frac N2\sum_Ic_I^2\operatorname{Tr}X_I^2
=\frac N{72}(4r_3^2+r_6^2)=M.
\]

Since the coefficient of \(r_3^2\) in \(M\) is \(N/18\), and that of \(r_6^2\) is \(N/72\), the inequalities \(9M\leq W\leq36M\) follow exactly.

The trace multiplying a surviving momentum in \(\sum_\alpha\{K_\alpha,S_\alpha\}\) vanishes. Differentiating the coordinate instead gives

\[
\sum_\alpha\{K_\alpha,S_\alpha\}
=-i\left(\sum_Ic_I\right)\sum_b\psi^b C\psi^b
=-2i\sum_b\psi^bC\psi^b.
\]

For the other mixed term, the relevant spinor trace is

\[
\operatorname{tr}((\Gamma^{IJ})^T\Gamma^KC)
=16\epsilon_{IJK}
\]

when \(I,J,K\) are the three distinguished indices, and is zero otherwise. The ordered index sum includes all six permutations, and \(c_K=1/3\) for each. Consequently

\[
\sum_\alpha\{W_\alpha,S_\alpha\}
=16Nf^{abc}x_1^ax_2^bx_3^c
=16\big(-iN\operatorname{Tr}X_1[X_2,X_3]\big).
\]

These calculations independently confirm both signs and all coefficients in equations (1)–(3) of the deformation note. In particular, the fermion mass is \(-i\psi C\psi/8\). A skew block contributes \(\pm1/8\), and there are \(8d\) blocks, giving \(\|S_0\|=d\).

The auxiliary Hamiltonian also matches [Kim and Park, equation (3.2)](https://arxiv.org/html/hep-th/0607005#S3), after relabeling their distinguished indices, restoring the overall coupling, canonically rescaling the fermions, and reversing the bosonic coordinates. This transformation reverses their Hamiltonian Yukawa and cubic signs while preserving the fermion mass. Their equation (3.4) is a transformation law for the spinor, so its matrix coefficients should not be identified with the displayed supercharge coefficients without transposition.

## Trial-state check

For a normalized invariant vector in the common form domain satisfying \((Q_\alpha+\mu S_\alpha)\Psi=0\), one has directly

\[
q_H[\Psi]
=\frac1{16}\sum_\alpha\|Q_\alpha\Psi\|^2
=\mu^2\langle M\rangle.
\]

This is a norm identity. It uses neither a derivative of a vacuum branch nor a massless ground-state theorem. The variational principle and \(W\leq36M\) then yield equation (5) of the deformation note. Independently using \(M\leq Nr^2/18\) and \(W=Nr^2/2\) gives its radius version

\[
\frac{E_0(N,m)}{N^2}
\leq\left(\frac{\mu^2}{18}+\frac{m^2}{2}\right)
\frac{\langle r^2\rangle}{N}.
\]

Under the stated uniform radius hypothesis \(\langle r^2\rangle/N\leq C\mu^{-b}\), choosing \(\mu=m\) gives \((5C/9)m^{2-b}\). Thus the bridge is valid and is not circular as written: the moment estimate is explicitly an independent unproved assumption, and no later step claims to derive it. Zero-energy BMN states alone do not supply it. Domain hypotheses and Hilbert-space existence of the chosen states remain part of that conditional input.

## Virial check

From zero deformed energy and \(\langle H_N\rangle=\langle M_\mu\rangle\), one gets \(\langle B_\mu+S_\mu\rangle=-2\langle M_\mu\rangle\). The derivative of a zero-energy branch, if justified, gives the same equation. Dilation has degrees \(-2,4,1,3,2,0\) for \(T,V,F,B_\mu,M_\mu,S_\mu\), respectively, so the quoted virial equation and its reduction to equation (12) check term by term. The additional coupling derivative is likewise a linear combination of these equations.

For \(X_i=-\mu L_i/3\), \([L_i,L_j]=i\epsilon_{ijk}L_k\), and \(\sum_iL_i^2=d\mathbf1/4\), direct substitution gives

\[
r^2=\frac{\mu^2Nd}{36},
\qquad
V=M_\mu=\frac{\mu^4N^2d}{648},
\qquad
B_\mu=-\frac{\mu^4N^2d}{324}.
\]

These satisfy the displayed zero-potential and classical virial relations while their mass term per \(N^2\) grows with \(d\). They correctly demonstrate the inadequacy of those algebraic cancellations for an upper-radius estimate. They are not normalized quantum states and do not rule out a carefully selected family satisfying the moment hypothesis.

The localization warning is also supported by [Asano, Ishiki, Shimasaki, and Terashima, equations (4.1), (4.2), and (4.12)](https://arxiv.org/html/1711.07681#S4): at time zero the protected square controls a difference of two ordinary scalar moments. The discussion following (4.12) distinguishes this observable from the full scalar radius, and the paragraph before §4.2 records omitted possible instanton corrections. A difference of nonnegative moments cannot by itself bound their sum from above.

Finally, the alternative deformation criterion is correct under its stated hypotheses. The form inequality \(\widehat M\geq cW\), a bounded perturbation with norm at most \(CN^2\), and a normalized zero vector imply the trial bound \(C\mu N^2\) when \(m\leq\sqrt c\,\mu\). The choice \(\mu=m/\sqrt c\) gives the claimed linear upper bound. Its existence assumptions are substantive. The five-boson deformation in [Kim and Park, §4.5](https://arxiv.org/html/hep-th/0607005#S4.SS5) does not itself meet the required nine-boson BFSS Hilbert-space condition.

## Verdict

The extensive positive vacuum floor and its optimized small-mass lower coefficient are established by the reviewed argument. The simultaneous mass-temperature path consequence is valid and explicitly compatible with the problem's iterated limit. The deformation argument supplies a correct conditional reduction to a uniform scalar moment estimate, with verified signs, constants, and stated analytic qualifications. No rank-uniform vanishing vacuum upper bound, full-sequence thermal limit, or derivation or refutation of the \(14/5\) coefficient follows from these results.
