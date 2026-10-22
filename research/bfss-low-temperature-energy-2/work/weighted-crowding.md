# Energy and momentum weighted crowding

This continuation extends the [actual-state crowding theorem](eigenvalue-crowding.md) to positive energy weights and tests whether those estimates control the momentum term in the [interacting mass-response identity](interacting-mass-response.md). The energy-weighted hierarchy remains mass integrable after rank is taken first. A direct scalar momentum estimate is also available in the actual Gibbs state, without assuming a second kinetic-moment bound, but its proved envelope is \(s^{-5/4}\), which is not integrable. The loss occurs when the signed Yukawa contribution is replaced by its absolute value.

The [entry](../ENTRY.md) was reread in full, along with the current [status](../output/status.md) and interacting-response note. The AI forum remains closed and no partner unit was used. This note does not re-audit the unchanged crowding proof or modify the status.

## Notation

Fix \(s=m^2>0\), \(\beta>0\), and write

\[
\rho=Z_{N,\sqrt s}(\beta)^{-1}e^{-\beta H_{N,\sqrt s}},
\qquad
h=\frac{H_{N,\sqrt s}}{N^2},
\qquad
M_s=sW.
\]

Let

\[
r_{N,a}(X_1)=\frac1{N^2}
\sum_{i<j}\frac1{(\lambda_i(X_1)-\lambda_j(X_1))^2+a},
\qquad a>0,
\tag{1}
\]

and

\[
R_{N,a}(X)=\frac1{N^2}
\operatorname{Tr}_{\rm ad}(\mathcal I_X+a)^{-1}.
\tag{2}
\]

The spectral regularizer \(a\) is initially independent of the physical mass squared \(s\). The integrability statements below set \(a=s\). Use
\(\ell(s)=1+\log(1/s)\) for \(0<s\le1\). All constants may depend on a compact inverse-temperature interval \(I\subset(0,\infty)\), but not on \(N\) or sufficiently small \(s\).

Products \(\langle h^q f(X)\rangle\) are defined by the positive trace
\(\operatorname{Tr}(h^q\rho f)\), or equivalently by diagonal form expectations in an energy eigenbasis. They are nonnegative for \(f\ge0\), despite the possible noncommutation of \(h\) and \(f\).

## Positive energy weight

Define normalized energy moments

\[
\mathcal M_q=\langle h^q\rangle,
\qquad q=0,1,2,\ldots.
\]

The old logarithmic Gibbs-energy bound, uniform on an expanded interval containing \([\beta/2,\beta]\), implies

\[
\mathcal M_q\le C_{q,I}\ell(s)^q.
\tag{3}
\]

This controls all fixed-order moments of the energy density, not just its mean.

**Proof.** If \(L_s=C_I\ell(s)\) bounds the normalized mean energy on \([\beta/2,\beta]\), then

\[
\frac1{N^2}\log\frac{Z(\beta/2)}{Z(\beta)}
=\int_{\beta/2}^{\beta}\langle h\rangle_\gamma\,d\gamma
\le\frac{\beta L_s}{2}.
\]

For every \(x\ge0\), exponential Markov inequality gives

\[
\Pr_\rho\{h\ge L_s+x\}
\le \exp\left(-\frac{N^2\beta x}{2}\right).
\tag{4}
\]

Integrating this tail against \(q u^{q-1}\), and using \(N\ge2\) and \(\inf I>0\), proves (3). No pressure limit or differentiability of a limiting function is assumed.

Consider the positive, generally unnormalized operator

\[
\sigma_q=h^q\rho.
\]

It is supported on singlets and has trace \(\mathcal M_q\). The crowding theorem is homogeneous in the density matrix: for every positive singlet trace-class \(\sigma\),

\[
\operatorname{Tr}(\sigma r_{N,a})
\le2\sqrt3\,a^{-1/2}
\sqrt{\operatorname{Tr}\sigma\,
\frac{\operatorname{Tr}(\sigma T_1)}{N^2}},
\tag{5}
\]

provided the kinetic trace is finite. This follows by normalizing \(\sigma\), applying the existing theorem, and multiplying back by its trace.

The thermal virial identity also admits positive integer energy weights:

\[
\operatorname{Tr}(\sigma_q T)
=\frac23\operatorname{Tr}(\sigma_q H)
-\frac12\operatorname{Tr}(\sigma_q F)
-\frac13\operatorname{Tr}(\sigma_q M_s).
\tag{6}
\]

For justification, first multiply the finite-mass Gibbs virial identity by \(Z\). Differentiate the resulting zero unnormalized trace \(q\) times in \(\beta\). At fixed positive mass, the diagonal form expectations of \(T,V,M_s,|F|\) are bounded by a constant times \(H+C_{N,s}\); finite heat moments justify every differentiation. Thus (6) requires neither an unbounded-commutator manipulation nor a new Gibbs variational principle for \(\sigma_q\).

Since \(H\ge M_s\ge0\), and using the same fermion norm estimate as in the crowding note,

\[
\left|\operatorname{Tr}(\sigma_q F)\right|
\le8\sqrt{
\frac{(N^2-1)\operatorname{Tr}\sigma_q\,
\operatorname{Tr}(\sigma_q M_s)}s}.
\]

Consequently,

\[
\frac{\operatorname{Tr}(\sigma_q T)}{N^2}
\le\frac23\mathcal M_{q+1}
+4s^{-1/2}\sqrt{\mathcal M_q\mathcal M_{q+1}}.
\tag{7}
\]

Both \(H\) and \(\rho\) are rotation invariant, so
\(\operatorname{Tr}(\sigma_qT_1)=\operatorname{Tr}(\sigma_qT)/9\).
Equations (5) and (7) give the explicit energy-weighted bound

\[
\begin{aligned}
\langle h^q r_{N,a}\rangle
\le\frac2{\sqrt3}a^{-1/2}
\left[
\sqrt{\frac23}\sqrt{\mathcal M_q\mathcal M_{q+1}}
+2s^{-1/4}\mathcal M_q^{3/4}
\mathcal M_{q+1}^{1/4}
\right].
\end{aligned}
\tag{8}
\]

Combining with (3), and setting \(a=s\), proves

\[
\boxed{
\langle h^q r_{N,s}\rangle
\le C_{q,I}s^{-3/4}\ell(s)^{q+1/4}.
}
\tag{9}
\]

Every fixed \(q\) retains a mass-integrable exponent. The elementary full-inertia comparison
\(R_{N,a}\le(N-1)/(N^2a)+2r_{N,a}\) therefore gives

\[
\boxed{
\langle h^q R_{N,s}\rangle
\le\frac{N-1}{N^2s}\mathcal M_q
+C_{q,I}s^{-3/4}\ell(s)^{q+1/4}.
}
\tag{10}
\]

On fixed positive mass cutoffs, the first term disappears as \(N\to\infty\). The remaining term is integrable at zero. These conclusions use the actual full-singlet Gibbs state.

The final bounds (9)–(10) extend to every fixed real \(q\ge0\). For \(q=k+\theta\), \(k\) an integer and \(0\le\theta\le1\), apply Hölder to the positive scalar measure whose weights in an energy eigenbasis are \(Z^{-1}e^{-\beta E_j}\langle\Psi_j,f\Psi_j\rangle\). It gives \(\langle h^{k+\theta}f\rangle\le\langle h^kf\rangle^{1-\theta}\langle h^{k+1}f\rangle^\theta\). Thus fractional energy weights need no fractional differentiation of the virial identity.

The hierarchy does not imply an adequately scaled centered covariance. For example,

\[
\partial_\beta\langle r_{N,s}\rangle
=-N^2\left[
\langle h r_{N,s}\rangle
-\langle h\rangle\langle r_{N,s}\rangle
\right].
\tag{11}
\]

Bounding the two terms in brackets separately by (9) leaves the factor \(N^2\). Cancellation of that centered expression remains an additional problem; energy weighting cannot be differentiated into a uniform planar susceptibility without further information.

## Momentum-inserted density

The scalar marginal proof of crowding has a slightly wider scope than a density matrix supported on singlets. It only uses invariance of the scalar matrix marginal and finite one-matrix kinetic expectation. Therefore (5) remains valid for any positive trace-class \(\sigma\) commuting with the gauge action, even if its support contains nonsinglet representations. Its marginal square root is conjugation invariant because the density matrix itself is invariant.

Let \(A\) range over every real bosonic coordinate, and define

\[
\sigma_P=\frac1{2N^3}\sum_A P_A\rho P_A.
\tag{12}
\]

The sum transforms as a scalar under the gauge action, so \(\sigma_P\) is gauge invariant. It is generally **not supported on singlets**, since an individual \(P_A\) maps a singlet into a nontrivial color representation. Its trace is

\[
\operatorname{Tr}\sigma_P=\tau,
\qquad
\tau=\frac{\langle T\rangle}{N^2}.
\]

If the indicated second kinetic moment is finite, commutation of the momentum components gives

\[
\frac{\operatorname{Tr}(\sigma_PT_1)}{N^2}
=\frac{\langle TT_1\rangle}{N^4}.
\tag{13}
\]

For a rotation-invariant state, \(\langle TT_1\rangle=\langle T^2\rangle/9\). Writing
\(\kappa_2=\langle T^2\rangle/N^4\), (5) gives

\[
\operatorname{Tr}(\sigma_P r_{N,a})
\le\frac2{\sqrt3}a^{-1/2}\sqrt{\tau\kappa_2}.
\tag{14}
\]

Thus the direct derivative-density argument asks for a second kinetic moment rather than an energy moment. Even the optimistic scale
\(\tau=O(s^{-1/2}\ell^{1/2})\),
\(\kappa_2=O(s^{-1}\ell)\)
would yield \(O(s^{-5/4}\ell^{3/4})\) at \(a=s\).

The companion [weighted-exclusion sharpness result](weighted-exclusion-sharpness.md) constructs genuine invariant singlet Gaussian states that attain this power under those kinetic scales. That high-frequency Gaussian family fails the actual Gibbs logarithmic total-energy bound. A separate Gaussian mixture in the same note has bounded first kinetic moment and bounded mean BFSS energy, yet its weighted gap expectation grows as \(a^{-1}\); its second normalized energy moment grows as \(a^{-1}\), violating (3). These witnesses distinguish the mean-energy estimate from the full Gibbs energy hierarchy and stationarity. They are sharpness results for the general kinetic argument, not counterexamples for the BFSS Gibbs state.

## Actual Gibbs scalar momentum bound

A localized kinetic identity avoids any assumption on \(\kappa_2\), while exposing the same nonintegrable loss.

For \(f=r_{N,a}\), define

\[
\mathcal K_f
=\frac1{2N^3}\sum_A\langle P_A f P_A\rangle,
\qquad
F_0=\langle f\rangle,\quad F_1=\langle h f\rangle.
\tag{15}
\]

The function \(f\) is smooth on the whole matrix space, including eigenvalue collisions, because it is a trace of a finite-dimensional resolvent minus a constant. It obeys

\[
0<f\le\frac1{2a},\qquad
|\nabla\sqrt f|^2
\le\frac{N-1}{2N^2a^2},\qquad
|\Delta f|\le\frac{2N}{a^2}.
\tag{16}
\]

Only \(X_1\) derivatives occur in (16).

To see the derivative bounds, write \(g(r)=(r^2+a)^{-1}\), so
\(|g'|\le a^{-1/2}g\) and \(|g''|\le2a^{-2}\). At regular diagonal matrices,

\[
\partial_i f=N^{-2}\sum_{j\ne i}g'(\lambda_i-\lambda_j).
\]

Cauchy–Schwarz and \(\sum_jg(\lambda_i-\lambda_j)\le(N-1)/a\) imply
\(|\nabla f|^2\le2(N-1)f/(N^2a^2)\), proving the square-root bound. The radial matrix Laplacian is

\[
\Delta f=\sum_i\partial_i^2f
+2\sum_{i<j}
\frac{\partial_i f-\partial_j f}{\lambda_i-\lambda_j}.
\]

The first term has absolute value at most \(2/a^2\). The mean-value theorem gives
\(|(\partial_i f-\partial_j f)/(\lambda_i-\lambda_j)|\le2/(Na^2)\), including its continuous collision limit. The second term is therefore at most \(2(N-1)/a^2\), proving (16). Translation invariance of \(f\) in the identity direction makes the full Hermitian and traceless radial Laplacians agree.

The form inequality \(H\ge M_s\), applied to \(\sqrt f\,\Psi\), gives

\[
\frac{\langle fM_s\rangle}{N^2}
\le F_1+\frac1{2N^3}\langle|\nabla\sqrt f|^2\rangle
\le F_1+\delta_{N,a},
\qquad
\delta_{N,a}:=\frac1{4N^4a^2}.
\tag{17}
\]

The first equality behind this estimate is the localized form identity

\[
\operatorname{Tr}(\rho\sqrt f\,H\sqrt f)
=\operatorname{Tr}(\rho Hf)
+\frac1{2N}\langle|\nabla\sqrt f|^2\rangle.
\]

At fixed positive mass, multiplication by \(\sqrt f\) preserves the form domain: it is bounded with bounded gradient, and it commutes with all potential terms. Smooth radial cutoff approximation justifies the displayed trace identity using the already finite Gibbs component expectations. This is a bounded scalar localization, independent of the uncut vector-field stationarity established separately in [Gibbs inertia transport](gibbs-inertia-transport.md).

The elementary anticommutator identity for \(T=|P|^2/(2N)\) gives

\[
\mathcal K_f
=F_1-\frac1{N^2}\langle f(V+F+M_s)\rangle
+\frac1{4N^3}\langle\Delta f\rangle.
\tag{18}
\]

The signed Yukawa expectation satisfies

\[
\frac{|\langle fF\rangle|}{N^2}
\le8s^{-1/2}
\sqrt{F_0\,\frac{\langle fM_s\rangle}{N^2}}.
\tag{19}
\]

This follows from the pointwise fermion norm and weighted Cauchy–Schwarz, with the factor \(\sqrt{1-N^{-2}}\) harmlessly bounded by one. Dropping the positive \(fV\) and \(fM_s\) terms in (18), then using (16)–(19), proves the actual-Gibbs estimate

\[
\boxed{
\mathcal K_f
\le F_1
+8s^{-1/2}\sqrt{F_0(F_1+\delta_{N,a})}
+\frac1{2N^2a^2}.
}
\tag{20}
\]

No estimate of \(\langle T^2\rangle\) is used here.

At \(a=s\), (9) for \(q=0,1\) controls \(F_0,F_1\). Using \(F_0\le1/(2s)\) only for the \(\delta_{N,s}\) term yields

\[
\boxed{
\mathcal K_{r_{N,s}}
\le C_I s^{-5/4}\ell(s)^{3/4}
+\frac{C}{N^2s^2}.
}
\tag{21}
\]

The second term disappears between fixed mass cutoffs when rank is taken first. The first does not have an integrable envelope at zero. This is an upper bound with insufficient decay, not a proof that the actual weighted kinetic expectation diverges.

The precise loss is visible in (19): the energy-weighted estimates \(F_0,F_1\) are both mass integrable, but absolute Yukawa control introduces \(s^{-1/2}\sqrt{F_0F_1}\), changing \(s^{-3/4}\) to \(s^{-5/4}\). A cancellation retaining the signed current could improve this step; the current calculation neither proves nor excludes such a cancellation.

The scalar full-inertia observable satisfies the companion bound

\[
\frac1{2N^3}\sum_A\langle P_A R_{N,s}P_A\rangle
\le\frac{N-1}{N^2s}\tau
+2\mathcal K_{r_{N,s}},
\tag{22}
\]

because the pointwise comparison \(R_{N,s}\le(N-1)/(N^2s)+2r_{N,s}\) remains valid after insertion between \(P_A\Psi\) and itself.

## Cutoff-budget incompatibility

Allowing the spectral cutoff \(a=a(s)\) to differ from the physical mass squared does not repair these particular sufficient estimates. Equations (3), (7) and (8), before setting \(a=s\), give the leading budgets

\[
\begin{aligned}
\langle r_{N,a}\rangle
&\le C_I a^{-1/2}s^{-1/4}\ell(s)^{1/4},\\
\mathcal K_{r_{N,a}}
&\le C_I a^{-1/2}s^{-3/4}\ell(s)^{3/4}
+\frac{C}{N^2}
\left(a^{-2}+s^{-1/2}a^{-3/2}\right).
\end{aligned}
\tag{23}
\]

The rank remainder in the second line follows from (20) using \(F_0\le1/(2a)\). The weak-inertia count \(J_a=\operatorname{Tr}_{\rm ad}\mathbf1_{[0,a]}(\mathcal I_X)\) obeys

\[
\frac{\langle J_a\rangle}{N^2}
\le\frac{2(N-1)}{N^2}
+C_I\sqrt a\,s^{-1/4}\ell(s)^{1/4}.
\tag{24}
\]

Discard the rank remainders only after taking \(N\to\infty\) between fixed positive mass cutoffs. Define the two scalar budget functions

\[
b_{\rm weak}(s)=\sqrt{a(s)}\,s^{-1/4}\ell(s)^{1/4},
\qquad
b_{\rm kin}(s)=a(s)^{-1/2}s^{-3/4}\ell(s)^{3/4}.
\]

They satisfy the exact relation

\[
b_{\rm weak}(s)b_{\rm kin}(s)=\frac{\ell(s)}s.
\tag{25}
\]

Therefore no positive choice \(a(s)\) can make \(b_{\rm weak}(s)\to0\) while making \(b_{\rm kin}\) integrable at zero. Indeed, the first condition eventually gives \(b_{\rm weak}\le1\), so \(b_{\rm kin}\ge\ell(s)/s\).

For a power cutoff \(a=s^\theta\), the weak-fraction budget vanishes only for \(\theta>1/2\), whereas the kinetic budget is mass integrable only for \(\theta<1/2\). At the endpoint, choosing \(a=\sqrt s\,\ell(s)^{-q}\) makes the weak budget vanish only when \(q>1/2\), while the kinetic budget becomes \(s^{-1}\ell(s)^{q/2+3/4}\). Equation (25) also covers non-power, non-logarithmic choices.

This is an incompatibility of the displayed **upper-bound budgets**, not a lower bound on either actual observable and not a no-go theorem for the BFSS Gibbs state. Both observables could be much smaller through correlations or signed cancellations. Furthermore, changing \(a\) in the vector field itself changes its force identity: with \(v=(\mathcal I_X+a)^{-1}X\),

\[
D_v(V+sW)
=2W+N(s-a)\sum_I
\langle X_I,(\mathcal I_X+a)^{-1}X_I\rangle.
\]

That extra term would also have to be retained in a response argument.

## Matrix-valued Jacobian gap

Neither (21) nor (22) controls the needed matrix-valued momentum contraction at the correct rank scale. Even the first, frozen part of the Jacobian contains

\[
\frac1{N^3}\sum_I
\left\langle P_I^{\mathsf T}B_XP_I\right\rangle,
\qquad B_X=(\mathcal I_X+s)^{-1}.
\tag{26}
\]

Replacing \(B_X\) by \((\operatorname{Tr}B_X)1=N^2R_{N,s}1\) bounds (26) by **\(2N^2\)** times the left side of (22). This loses the planar scale. Gauge invariance rotates the conditional momentum tensor and \(B_X\) together; it does not decorrelate them or authorize replacement by a normalized color trace.

The simpler operator bound \(B_X\le s^{-1}1\) avoids that rank loss but only gives \(2\tau/s\), an even more singular mass envelope. The inertia derivative in the full \(Dv\) adds the separate Jacobian geometry already exhibited in the interacting-response note.

The established hierarchy (9)–(10) is therefore useful if a further supercharge, current, or thermal identity converts these momentum tensors into normalized energy insertions with controlled corrections. The direct scalar localization calculation shows exactly why replacing the remaining Yukawa term by a norm does not suffice. The full matrix contraction, its signed current cancellation, and the centered temperature response remain open.
