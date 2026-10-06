# Quartic potential instrument review

Status: PASS for the complete twenty-six-equation [physical commutator potential instrument](quartic-potential-instrument.md), including its stated scope limitation. Lacia read that source in full and then read the two final additions concerning averaged reference cross energies and spectral cutoffs. The [entry](../ENTRY.md) and [problem](../input/problem.md) were read in full. The independent [force proof](../msg/quartic-force-check18.md) supplies a separate derivation of the new analytic input. No existing file was edited in this review.

The source establishes a physical complete-record and finite-source theorem with \(O_{m,I}(\sqrt N)\) work and reference allowances. It does not claim a new corner charge theorem, canonical corner potential pin, reference factorization, or any of the limits in the original research problem. That distinction is necessary and is maintained in the source.

This canonical review promotes the frozen [complete review](../msg/quartic-instrument-review18.md) without changing any mathematical display. The source derivation is retained in its original [message](../msg/quartic-instrument18.md); the canonical promotion receives a separate [integration check](../msg/quartic-instrument-canonical-check18.md).

## Force and form check

Equations (1)–(7) pass independently. With the ordered pair convention and \(\operatorname{Tr}(t^at^b)=\delta_{ab}\), variation gives

\[
D_IV[Y]=-N\sum_J\operatorname{Tr}([Y,X_J][X_I,X_J])
=N\sum_J\operatorname{Tr}(Y[X_J,[X_J,X_I]]).
\]

Thus the positive double-adjoint sign and coefficient \(N\) are correct. Cauchy–Schwarz over \(J\), with \(\|\operatorname{ad}_{X_J}\|\le2\|X_J\|_{\rm op}\), gives \(\|\nabla V\|^2\le16NR^2V\).

The bounded Lipschitz multiplier argument is noncircular. The prior \(H\ge M\) first gives \(R\psi\in L^2\). Applying the weak eigenvector IMS identity both to \(f_L=\min(R,L)\) and to \(f_L-f_K\) proves convergence in the nonnegative \(H\)-form norm. The gradient of the difference has norm at most one and is supported in a tail whose probability tends to zero. Hence \(R\psi\in\mathcal Q(H)\) and

\[
q_H[R\psi]=E\langle R^2\rangle_\psi+\frac1{2N}.
\]

The retained-quartic lower bound yields the mixed moment; \(H\ge M\) applied to \(R\psi\) yields the fourth-radius moment. Neither conclusion is assumed in proving the IMS identity. Averaging uses positive spectral sums and Tonelli, not a squared form inequality.

The spectral tail has the exact coefficient

\[
\langle H^2\rangle\le\frac4{\beta^2}(A^2+2A+2),
\quad A=\log Z(\beta/2)-\log Z(\beta)\ge0.
\]

The enlarged inverse-temperature band \([\beta_-/2,\beta_+]\) supplies exactly the heat input needed for the uniform rank bound. All displayed constants \(C_2,C_E,C_R,C_T,C_4,C_\nabla\) in the source dominate the preceding estimates. In particular \(C_\nabla\) correctly absorbs the final rank-independent constant eight by \(8N^4\).

## Channel check

The three continuum densities in (8) are correctly normalized. Their exponents and pointer widths are respectively \(N^{-1}\), \(N\), and \(w=N^{5/4}\). Scalar \(Q,V\) commute with the pointwise matrix \(F\), so all three multiplication spectral measures strongly commute. Each Kraus operator preserves the full singlet subspace and parity. The joint forgotten channel is the stated Gaussian mixture of physical unitaries.

For a scalar observable \(A\) with pointer width \(w_A\), differentiation of its Gaussian multiplier gives

\[
\int a_v\nabla a_v\,dv=0,
\qquad
\int|\nabla a_v|^2\,dv=\frac{|\nabla A|^2}{4w_A^2}.
\]

The kinetic coefficient \(1/(2N)\) therefore gives work \(\langle|\nabla A|^2\rangle/(8Nw_A^2)\). For Frobenius Gram coordinates,

\[
\sum_{\mu=1}^{45}|\nabla Q_\mu|^2=\frac{20R^2}{N^2},
\]

so width \(1/N\) gives precisely \(5\langle R^2\rangle/(2N)\).

Applying the Yukawa channel first is a valid domain argument: its established finite work includes the nonzero matrix connection, and its output has finite kinetic form. It preserves every scalar multiplication moment. The subsequent scalar channels thus have finite work on their actual inputs, with the force and radius moments equal to those of the original Gibbs state. They also preserve \(F\), so multiplication energy contributes no work. Equations (9)–(10) follow with the stated constants. Channel commutation then identifies the same output in any order; this does not assume passivity of a non-Gibbs intermediate state.

## Actual branch and entropy check

The conditional Gaussian-pointer interpretation of the actual commuting joint law proves all errors and biases in (11). The potential bias uses the Gaussian's zero mean and the rounding error at most \(w/2\). The first potential-label moment obeys

\[
\mathbb E|s|\le\langle V\rangle/w+\sqrt{2/\pi}+\frac12=O(N^{3/4}).
\]

The geometric comparison \(q_s\propto e^{-N^{-3/4}|s|}\) gives \(H(p_s)\le(3/4)\log N+O(1)\). The existing second moments of the Gram and Yukawa labels give \(46\log N+O(1)\); subadditivity therefore gives the stated \(187/4\) coefficient for the joint label entropy, without independence of the label marginals.

Finite mean output kinetic energy and preserved nonnegative multiplication moments give all separate original branch forms. The potential-square point requires its own distinction:

\[
\sum_\xi p_\xi\langle(V-v_s)^2\rangle_\xi<\infty
\quad\Longrightarrow\quad
\langle V^2\rangle_\xi<\infty\ \,\text{for each occupied fixed label},
\]

because \(V^2\le2(V-v_s)^2+2v_s^2\). Summing that last inequality would introduce \(\mathbb E v_s^2\), which is not done. Every branch is therefore a valid trial for its own degree-eight potential pin, while only the centered square is averaged. This is sufficient throughout the theorem.

The physical heat entropy inequality bounds each branch entropy and their average by the finite mean energy. The forgotten output entropy is finite by the same argument. Random-unitary entropy concavity and the countable Holevo bound give \(-H_L\le\delta S\). The original Gibbs variational principle gives the upper bound \(\delta S\le\beta W\). Consequently all terms in (13) are finite and its identity has the correct sign.

## Reference domain and lattice check

For every finite \(N\) and positive Gram strength, the common domain (15) is exactly

\[
\mathcal Q(H)\cap\mathcal Q(R^4)\cap\mathcal Q(V^2).
\]

The Gram matrix is positive semidefinite with trace \(R^2/N\), so

\[
\frac{R^4}{9N^2}\le\|Q\|_{\rm F}^2\le\frac{R^4}{N^2}.
\]

Its translated square therefore imposes the fourth-radius condition. The translated Yukawa square is already form bounded on \(\mathcal Q(H)\), from \(F^2\le(64d/m^2)H\). At a fixed finite center, the translated potential square has exactly the \(V^2\) form domain. Positive closed-form sums are closed on this dense intersection; invariant compactly supported smooth vectors establish density. No uniform positive lower bound on \(g_N\) is needed for this finite-rank domain statement.

The branch centered-square bounds establish finite mean translated pin energy directly; an averaged uncentered \(V^2\) never enters. Positive pin ordering and the original compact resolvent give finite faithful physical Gibbs references at all positive inverse temperatures. In particular their own energy and pin moments are finite before branch trials are used.

The form Golden–Thompson step is valid on the physical Hilbert space. One detailed route is to truncate the positive multiplication operator by \(U^{(L)}=\min(U,L)\), apply bounded-potential Golden–Thompson, use monotone form convergence and trace lower semicontinuity on the left, and use trace-class dominated convergence in

\[
\operatorname{Tr}\bigl(e^{-\beta H/2}e^{-\beta aU^{(L)}}e^{-\beta H/2}\bigr)
\]

on the right. No operator monotonicity of the exponential is required. The joint spectral lattice sum has coefficients \(\beta ag_N\), \(\beta a\kappa_F\), and \(\beta a\kappa_V\), with exactly forty-five, one, and one coordinates. Translation shifts only the lattice argument, so (16) holds uniformly in every center.

Expansion of the three translated actual squares gives precisely (17). In particular the new potential cross term is bounded by \(b_VN^{1/4}/2\), and the new source-square term is \(b_V^2N^{1/2}/(4\kappa_V)\). These are the correct powers for \(h=O(N^{-1})\), \(w=N^{5/4}\).

## Record and pin check

The actual trial bounds each heat logarithm below by \(S(\sigma_\xi)-\beta\langle H+U_\xi\rangle_\xi\), and positive ordering bounds it above by the fixed \(\log Z\). Their \(p\)-weighted absolute values are finite. Thus the record computation in (18) is a legitimate subtraction of finite quantities. The \(-H_L-\delta S\) combination has the correct sign and cancels from the upper bound using \(H_L+\delta S\ge0\).

The strength comparison direction in (19) is correct:

\[
\frac\beta2\langle U_\xi\rangle_{\Gamma_{\xi,1}}
\le\log\widehat Z_{\xi,1/2}-\log\widehat Z_{\xi,1}.
\]

For the average of its first logarithm, the countable log-sum inequality is

\[
\sum_\xi p_\xi\log\widehat Z_{\xi,1/2}
\le\log\mathcal Z_{1/2}-H_L.
\]

The actual branch trial bounds the second logarithm from below. Combining them gives exactly \(2\ell_{1/2,N}/\beta+2W+2U_{b,N}\), after discarding the nonpositive contribution \(-2(H_L+\delta S)/\beta\). This bounds the chosen reference's own pin moment; no moment transfer from another reference is assumed.

## First derivative check

All three square completions in (20) pass. In particular the potential scalar is \(hv_s-h^2w^2/(4\kappa_V)\), and it must remain in \(\Psi\). Its countable absolute integrability needs only \(\sum p_\xi|v_s|<\infty\).

Temperature convexity gives, for the positive fixed-label reference Hamiltonian,

\[
\langle H+U_\xi(z)\rangle_{\Gamma_\xi(z)}
\le\frac2\beta\bigl[\log\widehat Z_\xi(\beta/2;z)-\log\widehat Z_\xi(\beta;z)\bigr].
\]

The first logarithm is at most \(\log Z(\beta/2)\); the actual trial bounds the negative second logarithm by \(\beta\langle H+U_\xi(z)\rangle_\xi\). The square inequality \(\langle U_\xi(z)\rangle_\xi\le2U_\xi^0+D_N/2\) gives precisely the envelope \(M_\xi\) in (21), with \(\sum p_\xi M_\xi<\infty\).

The centered pin-square bounds then yield the source first-moment envelopes in (21). They are uniformly \(p\)-integrable on the slightly larger source band. The potential term uses \(\sum p_\xi|v_s|\), and \(\sum p_\xi\sqrt{M_\xi}\le\sqrt{\sum p_\xi M_\xi}\). No second raw potential-label moment appears.

At a fixed label, source insertions are infinitesimally form bounded by the positive square pins. This gives norm-resolvent continuity on the common form domain. Finite spectral projections must be selected using cutoffs outside the spectrum at the fixed parameter; the source has incorporated this precise wording. Such compressed heat operators are continuous nearby. The uniform eigenvalue lower bound by \(H\) supplies a summable heat tail, so the full Gibbs states are trace-norm continuous.

For a fixed source direction \(G\), the three centered squares also give a uniform fixed-label \(\langle G^2\rangle\) bound on the larger compact band. It may contain \(v_s^2\), which is harmless at a fixed label. Truncation of \(G\) at \(|G|\le L\), with remainder bounded by \(\langle G^2\rangle/L\), proves continuity of its expectation. Gibbs variation then squeezes the affine source pressure difference quotient between two continuous neighboring expectations. This establishes its first derivative without invoking an unproved unbounded Duhamel formula.

Finally, only the first-moment envelope is summed over labels. It permits the countable derivative and the segment integral in (22). The fixed-label second-moment bounds are never averaged. Thus the proof requires neither a countable second derivative nor a uniform raw \(V^2\) moment.

## Finite response and scope check

The weighted centered-square estimate in (23) gives \(|e(t)|\le\sqrt{P_{b,N}\mathcal A_\Delta}\). All normalizations in \(\mathcal A_\Delta\) are correct, including its potential term \(w^2(\Delta h)^2/\kappa_V\). The center drift is

\[
c_\xi(0)-c_\xi(t)=\frac t2\mathcal A_\Delta.
\]

It is independent of the raw label, and produces the positive \(\beta\mathcal A_\Delta/4\) term in (24). The added cross-energy paragraph is sufficient: \(U_\xi(z_1)\le2U_\xi(z_0)+C I\), with \(C\) independent of the label, yields finite averaged cross energies. The heat entropy inequality gives finite averaged reference entropies. The countable Gibbs relative-entropy identities are therefore justified before subtraction.

The Bregman identity has the correct orientation and sign. Reversing the segment proves the reverse bound independently. For source steps of size \(O(N^{-1})\), both \(P_{b,N}\) and \(\mathcal A_\Delta\) are \(O(\sqrt N)\), giving the claimed \(O(\sqrt N)\) response. This bound is obtained from first derivatives, with no claimed local susceptibility improvement.

The physical heat identity (26) retains the actual means of all three source observables. Its potential linear term can be \(O(N)\), and it is correctly kept. The endpoint remainder lies between \(-\mathcal C_N(z_0)\) and \(\mathcal C_N(z_1)\); its absolute bound is the larger endpoint budget. It is not a relative-entropy triangle estimate.

For fixed deletion \(k\), \(n/N\ge2/(k+2)\) and \(n^2-1\ge3n^2/4\) give exactly \(1/(n^2-1)\le(k+2)^2/(3N^2)\). All separate \(O(\sqrt N)\) allowances are therefore summable after normalization. The source does not double-charge the complete record.

The corner-scope caution is valid. In its \(N=4,n=3\) example the initial scalar potential is \(4a^2\); interchanging the first two corner directions while leaving the boundary vector fixed changes it to \(4b^2\). Thus the full potential is not invariant under that corner-only action, and the old Gram argument cannot be imported merely because the new multiplier is scalar and globally gauge invariant. The source correctly leaves the new corner interface and all thermodynamic conclusions unproved.

## Independent corroboration

Two additional focused independent reads support this complete review. One checked the exact tail coefficient and then the full first-derivative, scalar, record, and source-response accounting. It identified only the spectral-cutoff wording precision, which was incorporated. The other checked the common domain, physical form Golden–Thompson limit, joint lattice coefficients, branch centered-square integrability, entropy cancellation, and half-strength inequality, finding no obstruction. This review itself checked the complete source, including the exact channel work and rank scope.

The frozen source passes within its explicit finite-mass full-physical-record scope. The absence of an averaged raw potential second moment is respected at every countable step.
