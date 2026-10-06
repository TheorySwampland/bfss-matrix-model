# Yukawa kinetic channel check

The complete entry, problem, [instrument task](pinned-yukawa-instrument-task18.md), [current Casimir check](pinned-yukawa-current-casimir-check18.md), assembled [kinetic source](pinned-yukawa-kinetic18.md), and its [Gram-band input](pinned-gram-source-band18.md) were read. All eighteen equations of the assembled kinetic source pass the complete independent audit below. This is the only file owned by this check. The Gaussian kinetic identity retains a nonzero connection. The current-square estimate and the parent's bounded-frequency refinement prove an actual Gibbs work bound \(O(\sqrt N)\), with an \(O(1)\) positive derivative contribution. A separate, independently checked finite-width estimate below reduces an \(O(1)\) total-work theorem to an initial Gibbs commutator bound, without requiring Gibbs identities along the dephasing interpolation. That conditional improvement is not part of the passed \(O(\sqrt N)\) theorem.

## Exact channel

Use a combined bosonic index \(a=(I,c)\), put \(J_a=\partial_aF\), and write \(p_a=-i\partial_a\). For raw width \(w>0\), define

\[
g_y=(2\pi w^2)^{-1/4}
\exp\!\left[-\frac{(F-y)^2}{4w^2}\right],
\qquad
\Phi_s(A)=\int_{\mathbb R}g_yAg_y\,dy
=e^{-s\operatorname{ad}_F^2}(A),
\qquad s=\frac1{8w^2}.
\tag{1}
\]

Completeness is \(\int g_y^2dy=I\). The last equality means the double operator integral, or equivalently the random-unitary channel with \(U_t=e^{itF}\) and \(t\) a centered real Gaussian of variance \(1/(4w^2)=2s\). These bounded functions preserve the full physical singlet space and fermion parity. The channel fixes every scalar bosonic multiplier and \(F\) itself.

Define the pointwise matrix fields

\[
\begin{gathered}
C_a=\int g_y(\partial_ag_y)\,dy,\qquad
A_a=-iC_a,\qquad
D_a=\int(\partial_ag_y)^2\,dy,\\
K_a(t)=\int_0^t e^{iuF}J_ae^{-iuF}\,du .
\end{gathered}
\tag{2}
\]

Completeness makes \(C_a^*=-C_a\), so \(A_a\) is Hermitian. Direct differentiation gives \(U_tp_aU_t^*=p_a-K_a(t)\). Fourier Plancherel, using the symmetric Gaussian law, yields

\[
\begin{aligned}
A_a&=-\mathbb E_tK_a(t)
=-i[F,B_a],\\
B_a&=\int_0^s\Phi_u(J_a)\,du,\qquad
D_a=\mathbb E_tK_a(t)^2,\qquad
C_a=[F,B_a].
\end{aligned}
\tag{3}
\]

For example, in an eigenbasis of \(F\), the \(mn\) entry of \(C_a\) is
\((1-e^{-s(f_m-f_n)^2})(J_a)_{mn}/(f_m-f_n)\), with value zero on the diagonal. This proves the connection formula including its sign, and exhibits why completeness alone does not set it to zero.

Expansion on the invariant smooth core, followed by form closure, gives the exact kinetic identity

\[
\boxed{\displaystyle
\Phi_s(T)-T
=\frac1{2N}\sum_a\bigl(\{p_a,A_a\}+D_a\bigr).
}
\tag{4}
\]

Here \(\Phi_s(T)\) denotes its nonnegative quadratic form. The Kraus-isometry Cauchy–Schwarz inequality gives \(\sum_aA_a^2\le\sum_aD_a\). The [independently checked current bound](pinned-yukawa-current-casimir-check18.md) is
\(\sum_aJ_a^2\le\Lambda_NI\), with \(\Lambda_N=240Nd\) and \(d=N^2-1\). Cauchy–Schwarz in the time integral in (2) therefore gives

\[
\sum_aD_a\le2s\Lambda_NI,\qquad
v:=\frac1{2N}\sum_a\langle D_a\rangle
\le\frac{s\Lambda_N}{N}.
\tag{5}
\]

At \(w=N\), this is \(v\le30d/N^2\le30\). The same bounds show that the instrument takes every finite-kinetic-energy state to another such state. It preserves all scalar positive potential expectations and the absolutely integrable Yukawa expectation. Hence the total work is exactly (4), and occupied coarse branches have finite energy almost surely.

For a finite-energy input, let \(\mathcal T=\langle T\rangle\). The direct connection estimate is

\[
\left|\frac1{2N}\sum_a\langle\{p_a,A_a\}\rangle\right|
\le2\sqrt{\mathcal T v}.
\tag{6}
\]

For the actual Gibbs input \(\rho\), passivity gives nonnegative total work \(W=\operatorname{Tr}H(\Phi_s(\rho)-\rho)\). Thus (5)–(6) alone prove \(0\le W\le30+2\sqrt{30\mathcal T}=O(N)\), not \(O(1)\).

## Bandwidth refinement

The parent's proposed bandwidth argument passes. At fixed \(X\), the row of currents \(J(t)=(e^{-itF}J_ae^{itF})_a\) has norm at most \(\sqrt{\Lambda_N}\). Its entries are quadratic Clifford operators. If \(\mathsf M_F\) is the real skew one-particle matrix of \(F\), their exponential frequencies have absolute value at most
\(\omega(X)=2\|\mathsf M_F(X)\|_{\rm op}\le12R\), where \(R^2=\sum_I\operatorname{Tr}X_I^2\).

For completeness, the scalar reproducing kernel

\[
k(t)=\frac{\cos t-\cos2t}{\pi t^2},
\qquad
\widehat k(\xi)=(2-|\xi|)_+-(1-|\xi|)_+
\tag{7}
\]

has Fourier transform one on \([-1,1]\), vanishing outside \([-2,2]\). Near zero,
\(|k'(t)|\le5|t|/(4\pi)\), because
\(k(t)=\pi^{-1}\int_1^2\sin(ut)/t\,du\) and
\(|z\cos z-\sin z|\le|z|^3/3\).
For \(|t|\ge1\), the direct derivative is bounded by
\(3/(\pi t^2)+4/(\pi|t|^3)\).
Consequently \(\|k'\|_1\le45/(4\pi)<4\), which in particular validates the parent's looser constant less than four.

Convolution with the rescaled kernel works for this finite-frequency operator-valued row. Iterating the derivative bound gives

\[
\|\operatorname{ad}_F^\ell J\|_{\rm row}
\le(4\omega)^\ell\sqrt{\Lambda_N},
\qquad \ell\ge1,
\tag{8}
\]

and in particular
\(\sum_a[F,J_a]^*[F,J_a]\le16\omega^2\Lambda_NI
\le2304\Lambda_NR^2I\).
The frequency bound is independent of the large many-body spectrum of \(F\): conjugation preserves Clifford degree two and therefore sees only sums or differences of two one-particle frequencies.

The heat channel is a contraction on operator rows. Applying its Kadison inequality to (3), and using that the scalar \(R^2\) is fixed under \(\Phi_u\), proves

\[
\boxed{\displaystyle
\sum_aA_a^2
\le16s^2\Lambda_N\omega^2I
\le\frac{8640d}{N^3}R^2I
\quad (w=N).
}
\tag{9}
\]

With the established actual Gibbs moment \(\langle R^2\rangle\le C_RN\), equations (4) and (9) yield the improved finite-work estimate

\[
\boxed{\displaystyle
0\le W
\le30+\sqrt{\frac{17280C_Rd\,\mathcal T}{N^3}}
=O_{m,I}(\sqrt N).
}
\tag{10}
\]

This is a genuine improvement over indiscriminate Cauchy–Schwarz. More specifically, the first inequality in (9) gives a cross-term bound
\(\sqrt{120d\,\mathcal T\,\langle\omega^2\rangle/N^4}\).
Thus an actual uniform bound \(\langle\omega^2\rangle=O(1)\), for example a uniform bound on \(\sum_I\langle\|X_I\|_{\rm op}^2\rangle\), would already imply \(O(1)\) work. The existing Hilbert–Schmidt radius bound gives only \(O(N)\) for this quantity.

## Finite-width reduction

There is a further useful consequence of the same bandwidth estimate. Define the Hermitian connection remainder
\(\mathcal R_a=A_a+is[F,J_a]\).
From (3),
\(\mathcal R=-i\int_0^s(\Phi_u-I)(\operatorname{ad}_FJ)\,du\).
Contractivity and (8) give two bounds for the same row:

\[
\|\mathcal R\|_{\rm row}
\le\min\{8s\omega,\ 32s^2\omega^3\}\sqrt{\Lambda_N},
\qquad
\sum_a\mathcal R_a^2
\le256s^3\Lambda_N\omega^4I.
\tag{11}
\]

For the second bound, use
\(\Phi_u-I=-\int_0^u\Phi_v\operatorname{ad}_F^2\,dv\);
the displayed squared estimate is the geometric mean of the squares of the two bounds. Only the established fourth radius moment is needed:
if \(\langle R^4\rangle\le C_4N^2\), then at width \(N\)

\[
\sum_a\langle\mathcal R_a^2\rangle
\le\frac{2488320C_4d}{N^3},\qquad
\left|\frac1{2N}\sum_a\langle\{p_a,\mathcal R_a\}\rangle\right|
\le\sqrt{\frac{4976640C_4d\,\mathcal T}{N^4}}
=O_{m,I}(1).
\tag{12}
\]

Because \(F\) is linear, \(\sum_a\partial_a[F,J_a]=0\). The leading connection cross term is therefore exactly
\(-isN^{-1}\sum_a\langle[F,J_a]p_a\rangle\).
Define its initial Gibbs curvature as the finite form expectation

\[
\mathcal K_F
=\left\langle[F,[H,F]]\right\rangle_{\rm form}
=\frac1N\left\langle
\sum_aJ_a^2-i\sum_a[F,J_a]p_a
\right\rangle.
\tag{13}
\]

Its finiteness follows from (8), the radius moment, and finite kinetic energy; no second-order operator domain is asserted. In (5), both \(v\) and \(sN^{-1}\langle\sum J_a^2\rangle\) lie between zero and 30. Subtracting \(s\mathcal K_F\) from (4) and using (12) proves the finite-channel bridge

\[
\boxed{\displaystyle
\left|W-\frac{\mathcal K_F}{8N^2}\right|
\le30+\sqrt{\frac{4976640C_4d\,\mathcal T}{N^4}}
=O_{m,I}(1).
}
\tag{14}
\]

Thus an actual \(O(N^2)\) upper bound on the initial Gibbs curvature would suffice for \(O(1)\) work at the full required width. No bound along nonthermal dephased states is needed for this implication. The proven curvature estimate from (8) remains \(O(N^{5/2})\), consistent with (10); equation (14) does not itself improve it.

## Complete source audit

The assembled source uses the sharper one-particle estimate \(\|\mathsf M_F\|_{\rm op}\le3\sqrt2R\), whereas equations (8)–(14) above retain the valid conservative estimate \(6R\). This explains the factor two improvement in its connection-square constants. The source's sharper estimate follows directly from the spectral-diameter inequality \(\|\operatorname{ad}_X\|_{\rm op}\le\sqrt2\|X\|_{\rm F}\).

| Source equation | Verdict | Independent check |
| --- | --- | --- |
| (1) | PASS | The complete companion Casimir proof retains all sixteen Majoranas and gives \(240Nd\). |
| (2) | PASS | Gaussian normalization, gauge-invariant spectral calculus, parity, and complete singlet support are correct. |
| (3) | PASS | The Fourier kernel has variance \(1/(4N^2)\), hence dephasing time \(1/(8N^2)\), including kernels at different configurations. |
| (4) | PASS | The unitary orientation gives the displayed positive momentum shift and its signed time integral. |
| (5) | PASS | Parseval and symmetric time integration give both the connection and derivative-square terms. |
| (6) | PASS | The odd divided difference, zero diagonal value, and factor \(-i\) match (3) above. |
| (7) | PASS | The kinetic identity is a quadratic-form identity with the connection cross term retained. |
| (8) | PASS | Time Cauchy–Schwarz gives the positive contribution \(30d/N^2\). |
| (9) | PASS | The Clifford normalization gives \([F,\psi]=-i\mathsf M\psi\). |
| (10) | PASS | Spectral diameter and the nine-term scalar Cauchy–Schwarz bound give \(3\sqrt2R\) and \(6\sqrt2R\). |
| (11) | PASS | Simultaneous unitary conjugation preserves the complete current-column norm; calling it a row does not affect the estimate. |
| (12) | PASS | The trapezoid transform is correct. Its first absolute frequency moment is \(7/6\), giving the displayed near-zero bound and \(37/(3\pi)<4\). |
| (13) | PASS | The operator-valued convolution bound gives \(16\omega_X^2\Lambda_N\le1152\Lambda_NR^2\). |
| (14) | PASS | Kadison, integration, and the fixed scalar radius give \(4320dR^2/N^3\). |
| (15) | PASS | The kinetic prefactor gives precisely \(8640d\langle T\rangle\langle R^2\rangle/N^4\) under the square root; Gibbs passivity supplies only nonnegativity. |
| (16) | PASS | The scalar spectral-pointer law gives pin moment \(5/2\); zero-mean Gaussian noise leaves the sharper mean rounding bias \(1/(2N)\). |
| (17) | PASS | The source translates the scalar normalized center by \(-h/(2\kappa)\). Its mean square costs \(5/2+b/(2\kappa)+b^2/(4\kappa^2)\), and the two-strength argument gives the stated \(B_b^F\). |
| (18) | PASS | Fixed-label Gibbs divergences are the two Bregman remainders, each bounded by half the uniform pressure curvature times the squared step. |

The branch and entropy argument also passes. The integrated kinetic form is finite by (7) of the source, and scalar potential moments are preserved. The Yukawa norm estimate gives absolute integrability. Each occupied branch therefore has finite physical energy and entropy; the Gibbs entropy bound makes the mean branch entropy finite. The exact pointer law gives \(\mathbb E j^2=O(N^2)\), hence finite \(O(\log N)\) label entropy. The forgotten state is a finite-energy random-unitary mixture, so its entropy does not decrease. Consequently the recorded entropy gain \(H(p)+\sum p_jS(\rho_j)-S(\rho)\) is nonnegative and finite, as required by the recorded pin identity.

The adaptation of the Gram-band domain proof has one structural difference that is harmless but should remain explicit. The new Yukawa pin is a matrix-valued quadratic multiplier, and it does not supply a radial quartic. At fixed rank, \(F^2\le32NdR^2I\) makes every translated Yukawa pin form bounded by the original mass form plus a label-dependent constant. Its common closed form domain is therefore that of \(T+V+M\). Positive-pin ordering and the heat trace at a smaller inverse temperature give finite Gibbs energy and pin moment. The source \(hF\) is locally infinitesimal relative to the mass form. The pin itself controls the centered squared \(F\) insertion, so the same two-insertion Duhamel argument applies without any new quartic claim.

The required summable dominator follows exactly as in the full Gram-band input, with its scalar coordinate replaced by \(F/N^2\). For a slightly larger source band, the translated dimensionless pin obeys \(W_j(h)\le2W_j(0)+(b')^2/(2\kappa^2)\). Inverse-temperature convexity and the original branch trial bound the positive-pin reference energy by
\(2[\log Z(\beta/2)]_+/\beta+2E_j+4\kappa W_j(0)+(b')^2/\kappa\).
Its actual-label mean is finite. Adding twice the squared translated scalar center bounds the absolute reference \(F^2\) moment, and the finite label second moment makes that bound summable. The source scalar is \(hNj-h^2N^2/(4\kappa)\); its absolute actual-label mean is finite and it must remain in the source heat logarithm before differentiation. No source-dependent reference label law is differentiated.

Thus the source's finite-step conclusion is valid for these new full physical pinned references: a coefficient step of size \(O(1/N)\) has actual-label averaged divergence \(O(\sqrt N)\), and division by \(d=N^2-1\) gives \(O(N^{-3/2})\). Summing these numerical allowances over ranks is legitimate; it is not a relative-entropy chain identity between different-rank states and does not identify the new pinned reference with the original Gibbs state.

The final source additions also pass. Its explicit form bound \(F^2\le(64d/m^2)H\) follows from \(H\ge M=Nm^2R^2/2\), and makes the common domain transparent. At zero source, the initial recorded divergence is bounded by \(\log(1+\sqrt{\pi/(\beta\kappa)})+\beta W+5\beta\kappa/2=O(\sqrt N)\); the finite recorded entropy gain has the required nonpositive sign in that identity. Its normalized allowance is therefore also summable. Full physical gauge invariance does not make this instrument a product across a corner cut or imply commutation with corner charge projectors. The source correctly excludes an automatic transfer of the earlier corner entropy and charge arguments.

## Connection boundary

The independent current calculation also provides a limited Gauss-law simplification of the initial curvature (13). In the stated normalization,
\([J_{Ia},J_{Ib}]=if^{abc}Q_F^c\),
where \(Q_F^c=-\tfrac i2f^{cab}\sum_\alpha\psi_\alpha^a\psi_\alpha^b\).
The equal-flavor contribution to \(-i\sum_a[F,J_a]p_a\) is \(G_B\cdot Q_F=-Q_F^2\) on full singlets. It is favorable for an upper bound. The mixed-flavor contribution contains the two-gamma spin–orbit term and remains. A time-reversal symmetry does not make that product odd, so it does not force its expectation to vanish. Neither observation is needed in the passed source.

## Check state

An independent checker passed equations (1)–(6), the connection sign, the Gaussian variance, the kinetic cross-term normalization, and the absence of a forced time-reversal cancellation. The complete current-square proof is a separate checked input. The same checker then read and passed the bounded-frequency argument and every constant in the finite-width bridge (7)–(14). In particular the remainder bound uses separate finite kinetic and fourth-radius moments, without a mixed kinetic-radius moment, and the difference of the two positive contributions costs 30 rather than 60.

All eighteen equations and every supporting paragraph of the assembled kinetic source were read and checked here. No correction to its \(O(\sqrt N)\) theorem, recorded source band, or stated scope is required. The optional bridge (14) is kept separate and does not claim an \(O(1)\) work bound. No further improvement is pursued in this check.
