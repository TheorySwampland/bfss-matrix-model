# Thermal review

This is an independent audit of [Thermal scaling](thermal-scaling.md) against the complete [entry](../ENTRY.md) and [problem](../input/problem.md). The virial identity, Yukawa sign, weighted positivity, logarithmic pressure and energy estimates, and finite-dilation obstruction pass review. The argument below supplies a direct justification of the virial identity that avoids differentiation of an unbounded operator family. It also makes the covariance convention and the scope of the algebraic obstruction explicit. None of these results proves or disproves the requested planar and mass-removal limits.

## Form domain

Fix \(N\ge2\), \(m>0\), and \(\beta>0\). Write \(d=N^2-1\), \(M=Nm^2r^2/2\), \(H=T+V+F+M\), and

\[
Q=T+V+M,\qquad C_m=\frac{32d}{m^2}.
\]

The pointwise Yukawa estimate and scalar square completion give

\[
|F|\le\frac12M+C_m,
\qquad
\frac12Q-C_m\le H\le\frac32Q+C_m.
\tag{1}
\]

These are form inequalities. The [operator review](operator-review.md#domain-check) supplies the common-form-core argument for the specified Friedrichs form sum: radial cutoff approximation, local Sobolev approximation, then Haar averaging. Consequently the regulated form domain is exactly

\[
\mathcal D=D(T^{1/2})\cap D(V^{1/2})\cap D(M^{1/2})
\]

inside the singlet Hilbert space. Its norm is equivalent to the shifted \(H\)-form norm by (1). Coordinate dilation preserves this intersection: the three nonnegative forms scale by positive finite factors. Coordinate parity preserves it as well. Both operations commute with the gauge action.

The finite heat and energy traces imply finite Gibbs expectations of \(T,V,M,|F|\) using (1). The Gibbs state \(\rho=Z^{-1}e^{-\beta H}\) also has finite entropy,

\[
S(\rho)=\beta\langle H\rangle+\log Z<\infty.
\]

Thus dilation and parity applied to \(\rho\) produce admissible finite-energy, finite-entropy trial density matrices. No domain for the infinitesimal dilation generator is needed.

## Virial identity

For \((D_a\psi)(x)=e^{9da/2}\psi(e^ax)\), direct substitution gives

\[
D_a^*HD_a=e^{2a}T+e^{-4a}V+e^{-a}F+e^{-2a}M.
\tag{2}
\]

The signs in the note are correct. Apply the Gibbs variational principle to \(D_a\rho D_a^*\). Entropy is unchanged and, with \(y=e^{-a}\), its mean energy is

\[
g(y)=\frac{\tau}{y^2}+vy^4+fy+\mu y^2.
\]

Therefore \(g(y)\ge g(1)=u\) for every \(y>0\). Ordinary differentiation of this scalar function at its minimum yields

\[
2\tau=4v+f+2\mu.
\tag{3}
\]

This proves the thermal identity without differentiating \(\operatorname{Tr}e^{-\beta D_a^*HD_a}\), and therefore avoids any implicit unbounded-commutator trace argument. The initial draft's analytic form-derivative justification is compatible with (1), but unnecessary; the source note now uses this direct variational proof.

## Yukawa sign

Coordinate parity conjugates \(H_\eta=T+V+\eta F+M\) to \(H_{-\eta}\). For every finite real \(\eta\), square completion against a fixed positive fraction of \(M\) gives a lower oscillator bound and a finite heat trace. Hence

\[
q(\eta)=\log\operatorname{Tr}_{\rm singlet}e^{-\beta H_\eta}
\]

is finite, even, and convex; convexity follows from the Gibbs variational formula. The initial draft's derivative identity is valid on the common positive-mass form domain. The source note now uses the direct proof below.

There is also a proof of the needed sign without that derivative. Apply parity to the Gibbs state at \(\eta=1\). Its entropy and expectations of \(T,V,M\) are unchanged, while \(f\) changes to \(-f\). Variational minimality gives

\[
\tau+v+f+\mu\le\tau+v-f+\mu,
\qquad f\le0.
\tag{4}
\]

This is an expectation inequality, not a pointwise sign for \(F\).

## Weighted positivity

The independently checked identities \(\sum K_\alpha^2=16T\), \(\sum W_\alpha^2=16V\), and \(\sum\{K_\alpha,W_\alpha\}=16F\) imply

\[
AT+BV\pm\sqrt{AB}F\ge0,
\qquad A,B>0.
\]

The core identity extends to \(\mathcal D\) by the form-core approximation above. Taking thermal expectations and minimizing in \(A/B\) gives

\[
|f|\le2\sqrt{\tau v}.
\tag{5}
\]

Combining (3)–(5) independently reproduces

\[
(\sqrt\tau-\sqrt v)(\sqrt\tau+2\sqrt v)\ge\mu,
\qquad v\le\tau\le2v+\mu,
\]

\[
(u-2\mu)^2\le9v(u-\mu).
\tag{6}
\]

The last algebraic conversion uses \(\tau=v+(u+\mu)/3\) and \(f=2(u-3v-2\mu)/3\). Since \(\mu>0\) in the finite-mass Gibbs state, (6) rules out \(u=\mu\). All signs and coefficients in the note agree.

For the weighted variant, subtract the nonnegative form \((1-a)T+V+\sqrt{1-a}F\) from \(H\). Completing \((1-\theta)M\) against the remaining linear term gives exactly

\[
H\ge aT+\theta M-
\frac{16d(1-\sqrt{1-a})^2}{(1-\theta)m^2},
\qquad 0<a,\theta<1.
\]

## Trace estimate

For \(0<\delta\le1\), retain \((1-\delta)H_N\ge0\), complete half the scalar mass against \(\delta F\), and drop the surviving quartic term. The result is

\[
H\ge\delta T+\frac12M-\frac{32\delta^2d}{m^2}.
\]

The comparison oscillator has frequency \(m\sqrt{\delta/2}\). Min–max comparison on singlets, followed by the full-space trace bound including the fermion dimension \(2^{8d}\), gives the note's equation (11). This correctly avoids an assertion of operator monotonicity for the exponential.

After \(2\sinh(x/2)\ge x\), the expression to minimize is

\[
\frac{32\beta\delta^2}{m^2}
+\frac{25}{2}\log2-9\log\beta-9\log m-\frac92\log\delta.
\]

Its critical point is \(\delta=3m/\sqrt{128\beta}\), which is admissible exactly when \(m\le\sqrt{128\beta/9}\). At that point the first term is \(9/4\), giving

\[
p_{N,m}(\beta)\le\frac d{N^2}
\left[C-\frac{27}{4}\log\beta+\frac{27}{2}\log\frac1m\right],
\quad
C=\frac94+\frac{113}{4}\log2-\frac92\log3.
\tag{7}
\]

The energy secant is in the correct direction:

\[
-p'_{N,m}(\beta)\le
\frac2\beta[p_{N,m}(\beta/2)-p_{N,m}(\beta)].
\]

Using (7) at \(\beta/2\) requires \(m\le(8/3)\sqrt\beta\). Together with the Gaussian lower pressure bound, this gives exactly equation (13) in the note. The additional restriction \(m\le1\) is harmless and bounds \(2c_m\le63/4\). For example, an explicit version of its asymptotic consequence is

\[
\sup_{N\ge2}E_{N,m}(t)
\le27t\log\frac1m+
\frac{63}{4}+2t\left|C-\frac{27}{4}\log\frac1{2t}\right|,
\quad
0<m\le\min\left\{1,\frac8{3\sqrt t}\right\}.
\tag{8}
\]

The result is uniform in \(N\), with a constant depending on fixed \(t\). It is not uniform as \(m\downarrow0\), and an upper pressure estimate alone cannot be differentiated to eliminate its logarithm.

## Dilation obstruction

The finite-dilation variational family is indeed equivalent to the virial identity once the finite moments are fixed. In fact,

\[
g''(y)=\frac{6\tau}{y^4}+12vy^2+2\mu>0.
\]

Thus \(g'(1)=0\) makes \(y=1\) its global minimum. No additional constraint on these four first moments follows by taking \(y\) very large or very small. This is an obstruction to that particular variational family, not to every possible use of dilation or thermal information.

The initial draft's witness \((v,\tau,f,u)=(L,3L/2+\mu,-L,3L/2+2\mu)\) satisfies exactly the listed relations. It need not satisfy other true BFSS constraints. For example, the independent Yukawa-radius estimate gives

\[
|f|\le\sqrt{32Nd}\sqrt{\langle r^2\rangle}
=\frac{8\sqrt{d\mu}}m,
\]

which that witness violates for arbitrarily large \(L\) at fixed \(N,m,\mu\). The stated limited claim remains correct. A stronger algebraic witness, now used in the source note, also accommodates this radius constraint:

\[
v=L,\quad f=-c,\quad
\tau=2L+\mu-\frac c2,\quad
u=3L+2\mu-\frac{3c}{2},
\]

where \(0<c\le8\sqrt{d\mu}/m\) is fixed and \(L\) is sufficiently large. It obeys the virial identity, sign, weighted bound, \(u\ge\mu\), and every finite-dilation inequality while its energy is unbounded. Neither witness asserts existence of an actual Gibbs state with these moments; the trace estimate (8) is an additional constraint on actual Gibbs states.

## Scaling check

Equation (2) is the exact coordinate-conjugation identity at the fixed coupling of the problem. The distinct coupling-scaling identity in [Source audit](source-audit.md#coupling-normalization) also checks directly. With general coupling \(\lambda>0\) and physical mass \(\mu_{\rm phys}>0\), the unitary substitution \(x=\lambda^{1/3}y\) yields

\[
H_{N,\lambda,\mu_{\rm phys}}\simeq
\lambda^{1/3}H_{N,1,\mu_{\rm phys}/\lambda^{1/3}},
\]

\[
Z_{N,\lambda,\mu_{\rm phys}}(\beta)
=Z_{N,1,\mu_{\rm phys}/\lambda^{1/3}}(\beta\lambda^{1/3}).
\]

There is no extra coordinate-Jacobian contribution to a Hilbert-space trace under this unitary map. This scaling fixes parameter conversion; it does not imply the low-temperature exponent.

## Response check

For \(A=T,V,M,F\), the covariance in the note should be understood as a form expectation in an \(H\)-eigenbasis. If \(H\phi_j=E_j\phi_j\), write \(a_j=q_A[\phi_j]\). The bounds (1) imply \(|a_j|\le C(E_j+1)\), with \(C\) depending on fixed \(N,m\). Finiteness of all heat-trace energy moments then permits termwise differentiation of

\[
\langle A\rangle=Z^{-1}\sum_j e^{-\beta E_j}a_j.
\]

Consequently

\[
\partial_\beta\langle A\rangle
=-Z^{-1}\sum_j e^{-\beta E_j}E_ja_j
+\langle H\rangle\langle A\rangle.
\]

This proves the displayed covariance formula and the differentiated virial identity without requiring that the unweighted product \(AH\) be trace class or that \(A\) commute with \(H\). For \(\kappa=m^2\), \(r_N=2\mu/(N^2\kappa)\) gives exactly \(C_N=2K_M/(N^2\kappa)\). Differentiating a nonnegative function or an inequality does not give a derivative sign; the note correctly leaves the response estimate open.

## Verdict

The reviewed finite-mass identities and improved \(O_t(\log(1/m))\) energy bound are valid for the full singlet trace. The variational proof above removes the main analytic ambiguity concerning unbounded dilation. The claimed obstruction is valid for the listed first-moment and finite-dilation constraints, with the scope qualification above. The work still supplies neither a mass-uniform energy bound nor the full-sequence limits and exact coefficient in the problem.
