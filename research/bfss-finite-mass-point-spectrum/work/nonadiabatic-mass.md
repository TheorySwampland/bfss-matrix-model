# Mass deformation at the finite-mass scale

Status: exact form inequality and a quantitative obstruction to a proposed regulator route; no decision of Physics Atlas #70. Written 2026-10-12. The result uses the existing [interior escape estimate](interior-escape.md), the canonical BMN supercharge identities derived in [supersymmetry note](susy-index-side.md), and no large-rank approximation.

## Question

A possible affirmative route starts with exact discrete eigenstates of a confining deformation, tunes its frequency to produce energies of order \(1/N\), and removes the deformation. This note tests the first transfer step. A normalized low-energy state of the deformed operator need not have low energy for the specified undeformed BFSS operator.

For both a positive harmonic trap and the supersymmetric BMN deformation, the naive choice of frequency proportional to \(1/N\) fails already at that step. Simultaneous form energies of order \(1/N\) require a frequency of order \(N^{-4/3}\) or smaller. This statement concerns the same vector in the two forms; it makes no spectral-convergence assertion and does not forbid a dressed construction.

## Interior estimate in a convenient normalization

Write

\[
 d=N^2-1,\qquad r^2=\sum_{I=1}^9\operatorname{Tr}X_I^2,
 \qquad R_N=\frac14\sqrt d\,N^{-1/6}.
\]

Let \(q=q_N(\psi)\) for a normalized BFSS form-domain vector. The interior escape proof gives

\[
 p_N:=\|\mathbf1_{\{r\le R_N\}}\psi\|^2
 \le\frac q{A_N}+\eta_N,
 \qquad
 A_N=\frac{57}{2}dN^{1/3},\qquad
 \eta_N=\frac{4\pi^2}{57d^2}.
 \tag{1}
\]

Indeed, its cutoff coefficient is \(A_N(R)=81d^2/(32R^2)-48\sqrt{Nd}R\), and \(R_N^2 A_N(R_N)=(57/32)d^2\). In particular,

\[
 \langle r^2\rangle_\psi
 \ge R_N^2\left(1-\eta_N-\frac q{A_N}\right)_+.
 \tag{2}
\]

This is also valid with an infinite left side. If \(q=O(N^{-1})\), the parenthesis is \(1-o(1)\). This use of the form estimate requires neither an eigenvector nor a global virial identity.

## Positive harmonic regulator

Consider the closed form sum

\[
 H_{N,m}^{\mathrm{trap}}=h_N+\frac{m^2}{2}r^2,
 \qquad m>0.
\]

Set \(B_N=m^2 R_N^2/2=m^2dN^{-1/3}/32\). Every normalized vector in its form domain satisfies

\[
 \langle H_{N,m}^{\mathrm{trap}}\rangle
 \ge q+B_N\left(1-\eta_N-\frac q{A_N}\right)_+.
\]

When \(B_N\le A_N\), the right side is minimized at \(q=0\). The exact consequence is

\[
 \boxed{\displaystyle
 \inf\sigma(H_{N,m}^{\mathrm{trap}})
 \ge\frac{m^2dN^{-1/3}}{32}
 \left(1-\frac{4\pi^2}{57d^2}\right),
 \qquad m^2\le912N^{2/3}.
 }
 \tag{3}
\]

To check the minimization when the positive part vanishes, one has \(q\ge A_N(1-\eta_N)\ge B_N(1-\eta_N)\), which gives the same bound.

Consequently a trapped eigenvalue, or just a normalized trapped form vector, with energy at most \(b/(2N)\) can exist only if

\[
 m\le4\sqrt b\,N^{-4/3}(1+o(1)).
 \tag{4}
\]

At \(m=c/N\) with fixed \(c>0\), the lower bound instead has order \(N^{-1/3}\), and its mass-squared value \(2N\inf\sigma(H_{N,m}^{\mathrm{trap}})\) grows at least as a positive multiple of \(N^{2/3}\). This excludes the entire regulated mass window at that frequency, rather than only an individual trial state.

Equation (3) does not apply directly to BMN: the BMN deformation includes a signed cubic Myers term and a fermionic mass. The next argument works at the supercharge level and keeps those terms.

## Supersymmetric regulator

At time zero, use the canonical real BMN supercharges

\[
 Q_\alpha(\mu)=Q_\alpha+\mu S_\alpha.
\]

Their gauge-invariant trace identities are

\[
 \frac1{16}\sum_{\alpha=1}^{16}\|Q_\alpha\psi\|^2=q_N(\psi),
 \qquad
 \frac1{16}\sum_{\alpha=1}^{16}\|Q_\alpha(\mu)\psi\|^2
 =q_{N,\mu}^{\mathrm{BMN}}(\psi).
 \tag{5}
\]

The rotation terms in the deformed superalgebra have zero spinor trace. The squared norm of the linear deformation is exactly

\[
 \frac1{16}\sum_\alpha\|S_\alpha\psi\|^2
 =w(\psi),
 \qquad
 w(\psi)=\left\langle
 \frac{r_3^2}{18}+\frac{r_6^2}{72}
 \right\rangle_\psi
 \ge\frac{\langle r^2\rangle_\psi}{72}.
 \tag{6}
\]

Here \(r_3^2=\sum_{I=1}^3\operatorname{Tr}X_I^2\) and \(r_6^2=\sum_{I=4}^9\operatorname{Tr}X_I^2\). These are the standard \(\mu/3\) and \(\mu/6\) oscillator-frequency conventions. The primary source is [Dasgupta, Sheikh-Jabbari and Van Raamsdonk, hep-th/0205185v3, Appendix B](https://arxiv.org/html/hep-th/0205185v3#A2). The [supersymmetry note](susy-index-side.md) supplies the normalization and Clifford-algebra derivation.

The direct-sum Hilbert-space triangle inequality applied to the sixteen charges gives

\[
 \boxed{\quad
 |\mu|\sqrt{w(\psi)}
 \le\sqrt{q_N(\psi)}+
 \sqrt{q_{N,\mu}^{\mathrm{BMN}}(\psi)}.
 \quad}
 \tag{7}
\]

It holds on the common charge form domain. No expansion in \(\mu\), no moment factorization, and no cancellation estimate for the Myers term appears. Finite values of both charge norms themselves imply finiteness of \(w\) through their difference.

Suppose now that the same normalized vector satisfies

\[
 q_N(\psi_N)\le\frac b{2N},\qquad
 q_{N,\mu_N}^{\mathrm{BMN}}(\psi_N)\le\frac{b'}{2N}
 \tag{8}
\]

with fixed finite \(b,b'\ge0\). Combining (1), (2), (6), and (7) yields

\[
 \boxed{\displaystyle
 |\mu_N|\le
 24(\sqrt b+\sqrt{b'})N^{-4/3}(1+o(1)).
 }
 \tag{9}
\]

For example, the left side of (7) is at least \(|\mu_N|R_N(1-o(1))/(6\sqrt2)\), while the right side is at most \((\sqrt b+\sqrt{b'})/\sqrt{2N}\). This proves (9).

Thus a low BMN eigenstate with \(\mu_N=c/N\) cannot simultaneously be a normalized BFSS quasimode at energy \(O(N^{-1})\) with residual \(o(N^{-1})\): such a quasimode has BFSS form energy \(O(N^{-1})\), contradicting (9). This applies to low non-BPS levels as well as protected levels.

## Quantitative energy mismatch

There is also an explicit lower bound, useful when the BMN form energy is known. Put

\[
 e=q_{N,\mu}^{\mathrm{BMN}}(\psi),\qquad
 \alpha_N=\frac{\mu^2R_N^2}{72}
 =\frac{\mu^2dN^{-1/3}}{1152}.
\]

Equations (2), (6), and (7) imply

\[
 \alpha_N\left(1-\eta_N-\frac q{A_N}\right)_+
 \le(\sqrt q+\sqrt e)^2.
 \tag{10}
\]

For \(\mu=c/N\), \(e=O(N^{-1})\), and fixed \(c>0\), this gives

\[
 \boxed{\displaystyle
 q_N(\psi)\ge\frac{c^2}{1152}N^{-1/3}(1-o(1)).
 }
 \tag{11}
\]

A direct proof avoids an implicit assumption on \(q\). If \(q\ge\alpha_N\), the conclusion is immediate. If \(q<\alpha_N\), then \(q/A_N\le\alpha_N/A_N=o(1)\) and \(e/\alpha_N=o(1)\); divide (10) by \(\alpha_N\) to obtain \(\sqrt{q/\alpha_N}\ge1-o(1)\). Therefore the conclusion holds in either case. The regulator error has an energy scale larger by \(N^{2/3}\) than the target, even though \(\mu\to0\).

For a BMN BPS vector annihilated by a real normalized charge \(Q_u(\mu)\), a stronger exact identity is available:

\[
 q_N(\psi)=\mu^2 w(\psi).
 \tag{12}
\]

Its proof uses \(Q_u^2=h_N\), \(Q_u\psi=-\mu S_u\psi\), and \(S_u^2=(r_3^2/18+r_6^2/72)\mathbf1\). Consequently

\[
 \boxed{\displaystyle
 q_N(\psi)\ge
 \frac{\alpha_N(1-\eta_N)}{1+\alpha_N/A_N}.
 }
 \tag{13}
\]

If the positive part in (2) is active, rearrange \(q\ge\alpha_N(1-\eta_N-q/A_N)\). If it is inactive, \(q\ge A_N(1-\eta_N)\), which is stronger than (13). No BMN energy bound is needed for this BPS statement.

## What survives as a research route

The inequalities identify a genuine two-scale issue. A mass deformation tending to zero is not automatically small in the BFSS finite-mass window because the wavefunctions must have raw matrix radius at least of order \(N^{5/6}\). At the supercharge level its effect has size at least \(|\mu|N^{5/6}\), whereas a BFSS state of energy \(1/N\) has supercharge norm of order \(N^{-1/2}\).

A putative regulated construction can still use \(\mu_N\ll N^{-4/3}\). Nothing here proves that useful regulated eigenstates exist at that frequency, that a dressed state has a small BFSS residual, or that an exact positive spectral atom survives removal. The [extraction note](eigenstate-extraction.md) shows why even a small residual would not suffice. The fixed-rank BPS limit in the [supersymmetry note](susy-index-side.md) has an additional restriction: every nonzero weak limit of BPS states as \(\mu\to0\) lies in the BFSS zero-mode space, so protected BPS continuation cannot produce a positive eigenvector by such a limit.

The form comparison does not bound the Hilbert-space overlap of the BFSS and BMN low-energy subspaces. A small norm correction can carry arbitrarily large form energy, so a claim excluding norm-close dressed states would require an additional estimate. The fixed-rank BPS weak-limit statement is independent of that caveat.

The missing theorem for an affirmative regulator route is therefore a positive-energy atom-retention result for a non-BPS branch, with deformation below the scale (9), followed by exact removal at each chosen finite rank. The current estimates eliminate the natural-frequency shortcut; they do not supply that theorem or exclude other BFSS states.
