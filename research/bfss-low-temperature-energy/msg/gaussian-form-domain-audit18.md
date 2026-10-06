# Gaussian form domain audit

This message is owned by the Yukawa-support reviewer. The complete [entry](../ENTRY.md), [problem](../input/problem.md), [review assignment](gaussian-instrument-response18.md), and [parent working construction](rank-response18.md) were read. The audit concerns the new Gaussian instrument, its physical form domain, exact kinetic cost, countable branches, and signed multiplication expectations. It does not promote a work source or reopen the completed continuation-17 proof pairs.

## Verdict

The proposed instrument and its stated integrated energy identity pass. The cost is exactly

\[
e_\epsilon=\frac{5}{2N^3\epsilon^2}
\operatorname{Tr}(\rho R^2).
\]

Finite positive-mass form energy is sufficient for the entire domain and energy argument. An input fourth-radius moment is unnecessary here. It supplies the parent's separate bound on \(\langle\|Q\|_{\mathrm F}^2\rangle\) and the quadratic pointer-energy estimate, which are outside this assigned subcheck. The alias-free localization error itself is controlled by the Gaussian noise and bin width and does not require that extra input moment.

The countable bins must retain the actual mixtures \(\omega_j=\int_{C_j}K_y\rho K_y\,dy\). Replacing one by a single square-root Kraus output is a different instrument and is not justified by this proof.

## Physical form

Write \(d=N^2-1\), \(D=9d\), \(r^2=R^2=\sum_I\operatorname{Tr}X_I^2\), and

\[
\mathsf A=T+V+\mathsf M,\qquad
T=-\frac{\Delta}{2N},\qquad
\mathsf M=\frac{Nm^2}{2}r^2.
\]

The previously verified pointwise bound gives

\[
\|F(X)\|\le\sqrt{32Nd}\,r,\qquad
|F|\le\frac12\mathsf M+\frac{32d}{m^2}.
\]

Consequently, on the specified physical closed form,

\[
\frac12\mathsf A-\frac{32d}{m^2}
\le H_{N,m}
\le\frac32\mathsf A+\frac{32d}{m^2}.
\]

The positive-mass form domain is therefore

\[
\mathcal Q
=\left[
H^1(\mathbb R^D;\mathcal F_N)
\cap D(V^{1/2})
\cap D(r)
\right]^{SU(N)},
\]

with the equivalent graph norm from \(1+\mathsf A\). The identification with the problem's Friedrichs form sum uses the established invariant compact smooth form core; the required core statement is in [operator-review.md](../work/operator-review.md#domain-check). The bound above also shows that finite physical \(H_{N,m}\) form expectation entails finite separate expectations of \(T,V,\mathsf M\), and \(|F|\).

## Fixed multiplier

Let \(q=45\), let \(Q(X)=N^{-1}(\operatorname{Tr}X_IX_J)_{IJ}\), and use its coordinates in the stated orthonormal basis of \(\operatorname{Sym}_9\). For fixed \(y\),

\[
K_y(X)=c_\epsilon
\exp\!\left[-\frac{|y-Q(X)|^2}{4\epsilon^2}\right],
\qquad c_\epsilon=(2\pi\epsilon^2)^{-q/4}.
\]

This is a smooth scalar multiplier, bounded by \(c_\epsilon\). Its derivative is

\[
\nabla K_y
=\frac{K_y}{2\epsilon^2}
\sum_a(y_a-Q_a)\nabla Q_a.
\]

The normalization \(\sum_aE_a^2=5I_9\) gives

\[
\sum_a|\nabla Q_a|^2=\frac{20r^2}{N^2}.
\]

In particular, \(\nabla K_y\) is globally bounded for each fixed \(y\). To verify this rather than assume bounded Gram derivatives, use positivity of the Gram matrix:

\[
r^2=N\operatorname{tr}Q\le3N|Q|.
\]

Writing \(z=y-Q(X)\), Cauchy–Schwarz gives

\[
|\nabla K_y|^2
\le\frac{15c_\epsilon^2}{N\epsilon^4}
(|y|+|z|)|z|^2e^{-|z|^2/(2\epsilon^2)}.
\]

The right side has finite supremum in \(z\) for each \(y,\epsilon,N\). Thus \(K_y\in W^{1,\infty}\). Multiplication by \(K_y\) preserves \(H^1\), and its boundedness preserves the \(V^{1/2}\) and \(r\) domains. It is fully gauge invariant and acts as the identity on the complete fermion space, so it preserves \(\mathcal Q\) and physical singlet support. It also maps the invariant compact smooth core into itself.

No pointwise boundedness of \(\nabla Q\), fourth-radius assumption, or restriction of the fermion sector is needed.

There is also a form bound uniform in the pointer value, even without proving a global bound for \(\nabla K_y\):

\[
|\nabla K_y(X)|
\le\frac{\sqrt{20}}N\|\nabla g_\epsilon\|_\infty r.
\]

The weak product rule therefore bounds \(\|(\nabla K_y)\psi\|\) by a fixed multiple of \(\|r\psi\|\), uniformly in \(y\). This gives another direct proof of form preservation and agrees with the independent subcheck.

## Integrated kinetic identity

Since \(K_y(X)^2\) is the normalized Gaussian density in \(y\), with mean \(Q(X)\) and covariance \(\epsilon^2I_q\),

\[
\int K_y^2\,dy=1,\qquad
\int K_y\nabla K_y\,dy=0,
\qquad
\int|\nabla K_y|^2\,dy
=\frac1{4\epsilon^2}\sum_a|\nabla Q_a|^2
=\frac{5r^2}{N^2\epsilon^2}.
\]

For a physical compact smooth vector \(\psi\), expanding the square and using these three identities yields

\[
\int\mathfrak t[K_y\psi]\,dy
=\mathfrak t[\psi]
+\frac{5}{2N^3\epsilon^2}\|r\psi\|^2.
\]

The cross term vanishes exactly after integration; it is not bounded away or discarded. The coefficient \(1/(2N)\) of the prescribed kinetic energy is included.

This identity extends to every \(\psi\in\mathcal Q\) by a graph-norm argument. On the core, \(J\psi:y\mapsto K_y\psi\) satisfies

\[
\int\|K_y\psi\|_{\mathcal Q}^2\,dy
=\|\psi\|_{\mathcal Q}^2
+\frac{5}{2N^3\epsilon^2}\|r\psi\|^2.
\]

The last term is controlled by the positive mass part of the form norm. Thus core approximation is Cauchy in \(L^2(dy;\mathcal Q)\). In the underlying Hilbert space, \(J\) is already an isometry because \(\int K_y^2dy=I\); therefore the graph-norm limit is the actual multiplication map \(y\mapsto K_y\psi\). The kinetic equality and the multiplication equalities pass to that limit. This provides the required form-core passage without an unbounded commutator calculation.

## Trace-class instrument

The map \(y\mapsto K_y\) is operator-norm continuous: the Gaussian is globally Lipschitz in its pointer argument, so

\[
\|K_y-K_{y'}\|
\le\|\nabla g_\epsilon\|_\infty|y-y'|.
\]

For positive trace-class \(\rho\), it follows that \(y\mapsto K_y\rho K_y\) is trace-norm continuous. Its trace norm is its trace, and

\[
\int\|K_y\rho K_y\|_1\,dy
=\int\operatorname{Tr}(\rho K_y^2)\,dy
=\operatorname{Tr}\rho=1.
\]

Hence every bin integral and the global integral exist as Bochner integrals in trace class. Each \(\omega_j\) is positive, \(p_j=\operatorname{Tr}\omega_j\), and \(\sum_jp_j=1\). Moreover

\[
\sum_j\omega_j=\bar\rho
\]

converges in trace norm. These assertions do not use an entropy or a higher moment.

For any nonnegative self-adjoint operator or closed positive form \(A\), finite spectral truncation followed by monotone convergence gives the extended positive identity

\[
\operatorname{Tr}(A\omega_j)
=\int_{C_j}\operatorname{Tr}(A K_y\rho K_y)\,dy.
\]

The notation denotes the positive form expectation when necessary. Thus there is no unsupported passage of an unbounded \(A\) through a trace-class integral.

## Signed energy and countable branch

For a positive matrix-valued multiplication expression \(W(X)\), the scalar \(K_y\) commutes with \(W\). Tonelli and \(\int K_y^2dy=1\) imply

\[
\int\operatorname{Tr}(W K_y\rho K_y)\,dy
=\operatorname{Tr}(W\rho),
\]

including the extended value \(+\infty\). Apply this first to \(V,\mathsf M,|F|,F_+\), and \(F_-\). Positive-mass finite input form energy makes the last three expectations finite. In particular,

\[
\int\left|\operatorname{Tr}(F K_y\rho K_y)\right|\,dy
\le\operatorname{Tr}(|F|\rho)<\infty,
\]

and consequently both the signed Yukawa expectation and its absolute-value expectation are preserved on average:

\[
\sum_jp_j\langle F\rangle_j=\langle F\rangle_\rho,
\qquad
\sum_jp_j\langle|F|\rangle_j=\langle|F|\rangle_\rho.
\]

For the kinetic term, take a spectral decomposition of \(\rho\). Every eigenvector with positive weight lies in \(\mathcal Q\) when the input form expectation is finite. The pure-state kinetic identity and Tonelli give

\[
\sum_jp_jT_j=T_\rho+e_\epsilon,\qquad
\sum_jp_jV_j=V_\rho,\qquad
\sum_jp_jM_j=M_\rho.
\]

All sums of positive terms are finite. Therefore each positive-probability branch has finite \(T_j,V_j,M_j,\langle|F|\rangle_j\), and finite physical form energy; rare branches need no uniform individual bound. Combining the finite signed and positive terms proves

\[
\sum_jp_j\langle H_{N,m}\rangle_j
=\langle H_{N,m}\rangle_\rho+e_\epsilon.
\]

Equivalently, one may first use the nonnegative shifted form \(H_{N,m}+32d/m^2\), then subtract its finite normalization constant. No positive-operator monotonicity assertion for the heat exponential is used.

For fixed \(y\), the multiplier also suppresses every polynomial radial weight. Uniformity over a fixed bounded bin gives finite radial moments of every fixed order in that individual bin, even without the corresponding input moment. Their sum on average equals the original positive multiplication moment and may be infinite if that input moment is infinite. This observation is not needed for the integrated energy theorem and must not be confused with an averaged higher-moment estimate.

## Subsequent branch operation

The domain requirements for the parent's branchwise dilation and inversion steps also pass.

For every nonzero normalized physical branch, \(T_j>0\) and \(M_j>0\). A zero kinetic form would require an \(L^2\) vector constant on the whole Euclidean configuration space, and zero radius expectation would require support on its measure-zero origin. These are impossible for a normalized density. Thus

\[
q_j(s)=T_js^{-2}+V_js^4+F_js+M_js^2
\]

has

\[
q_j''(s)=6T_js^{-4}+12V_js^2+2M_j>0,
\]

and tends to \(+\infty\) at both endpoints of \(s>0\). It has a unique finite positive minimizer. A coordinate dilation preserves the physical common form domain. Since the minimizing energy is at most \(q_j(1)\), the common coercive bound gives integrable separate positive moments after these branch-dependent dilations:

\[
\sum_jp_j\langle\mathsf A\rangle_{\widehat\rho_j}
\le2\sum_jp_j\left(q_j(s_j)+\frac{32d}{m^2}\right)
\le2\left(\langle H_{N,m}\rangle_\rho
+e_\epsilon+\frac{32d}{m^2}\right).
\]

The countable optimized remix therefore exists in trace norm, is physical, and has finite positive-mass form energy. This proves the domain and integrability input to the parent's entropy-based variational argument; it does not independently replace the entropy review.

Bosonic inversion likewise preserves the form domain and the separate \(T,V,\mathsf M,|F|\) expectations, while changing \(F\) to \(-F\). Applying it only in branches with \(F_j>0\) gives a legitimate physical countable remix with energy decrease \(2\sum_jp_j(F_j)_+\). The sum is finite by the established average \(|F|\) bound. The conditional sign estimate therefore has no additional domain or signed-integrability obstruction; its entropy step is separate.

## Moment boundary

For this audit, the sufficient input hypothesis is finite positive-mass physical form energy. It supplies the only extra term in the integrated IMS formula, \(\langle R^2\rangle\). Finite \(\langle R^4\rangle\) is not needed for the continuum instrument, trace-norm integrals, physical form preservation, exact kinetic increase, finite-energy countable branches, average signed Yukawa preservation, or the domain passage for optimized branch remixes.

The parent's stronger actual Gibbs moment assumption may be retained where it is genuinely used to control \(\langle\|Q\|_{\mathrm F}^2\rangle\), every-cut pointer energy, and countable label entropy. This audit does not assert those entropy conclusions from form energy alone and does not identify any selected branch with an exact Gibbs state.

## Independent subcheck

The completed [independent trace-instrument subcheck](gaussian-trace-instrument-subcheck18.md) was read in full. Its Bochner integral, positive-form Tonelli identity, weak product rule, exact kinetic coefficient, countable branch finiteness, and signed \(F_\pm\) argument agree with the derivation here. It also establishes the uniform-in-\(y\) form bound recorded above.

The amended [integrated Gaussian response](gaussian-instrument-response18.md), specifically its State and notation and Instrument and form domain sections, was separately cross-checked. Its direct Fubini argument is valid: the absolute integrated kinetic cross term is bounded by

\[
\frac{2\sqrt5}{N\epsilon}\,\|r\psi\|\,\|\nabla\psi\|,
\]

before multiplying by \(1/(2N)\). Both factors are finite on the positive-mass form domain. Thus its direct proof and the graph-core proof here reach the same exact identity. Under its actual Gibbs fourth-radius hypothesis, its additional average preservation of \(R^4\) and finite fourth moments in every positive-probability bin are also valid. These stronger moments are not being used circularly to establish the instrument.

With the actual bound \(\langle R^2\rangle\le C_RN\) and \(\epsilon=1/n\), the exact cost obeys

\[
e_{1/n}
\le\frac{5C_R}{2}\frac{n^2}{N^2}
\le\frac{5C_R}{2},
\qquad N>n.
\]

There is no correction to the parent's form-domain or signed-energy conclusion. No work or canonical file has been edited, and no commit has been made.
