# Gibbs corner interpolation review

The complete [Gibbs corner interpolation](gibbs-corner-interpolation.md), including all eighteen numbered equations and the unnumbered domain arguments, passes this independent review. The interpolation is stable on the stated interval, its relative entropy identity has the displayed sign, and data processing supplies no upper bound for the retained interaction defect. The finite Gibbs example also passes a separate independent calculation. The pressure formula is an exact identity; estimating its complete remainder is additional work, not a consequence of the identity.

The complete [entry](../ENTRY.md), [problem](../input/problem.md), [degree weighted rank comparison](degree-weighted-rank-comparison.md), and [corner coupling flow](corner-coupling-flow.md) were read. The prior [coupling-flow review](corner-coupling-flow-review.md) independently established the exact corner energy, the physical singlet test, the negative-\(W\) instability, and the actual Gibbs virial identity.

## Coverage

| Source equation | Check | Result |
| --- | --- | --- |
| (1)–(3) | Physical normalization, affine perturbation, and nonnegative stable coefficients | Pass |
| (4)–(5) | Trace finiteness, common support, changing form domain, and relative entropy identity | Pass |
| (6)–(8) | Direction of the secant bound and failure of the negative-parameter form | Pass |
| (9)–(11) | Actual corner channel, finite ambient relative entropy, data processing, and reference change | Pass |
| (12) | Exact endpoint residual, including the factor \(\alpha^{-1}-1\) | Pass |
| (13)–(14) | Gauge projection cost, signed entropy difference, and complete pressure identity | Pass |
| (15)–(18) | Exact finite Gibbs state, universal channel entropy bound, positive compensated residual, and independent-copy extension | Pass |

The larger rank obeys \(N\ge3\), even when the corner rank is two. The interpolation uses only \(W_N\); it does not require an undefined \(W_2\). The actual corner state can be charged throughout.

## Stable form

Put \(s=\sqrt{x}\), and denote the coefficients of \(V_N,F_N,W_N\) in the source by

\[
v_t=1-t(1-x),\qquad
\xi_t=1-t(1-s),\qquad
u_t=t(1-x).
\]

On \(0\le t\le1\), one has \(v_t\ge x>0\) and \(u_t\ge0\). The exact difference from the physical Hamiltonian is

\[
H_t-H_0
=t\bigl[(1-x)(W_N-V_N)+(s-1)F_N\bigr]
=t(1-x)\left(W_N-V_N-\frac{F_N}{1+s}\right).
\]

This checks source (1)–(3), including the Yukawa sign and the factor relating \(K_x\) to the earlier defect.

The source's stronger physical positivity assertion also passes. Direct expansion gives

\[
v_t-\xi_t^2=t(1-t)(1-s)^2\ge0.
\]

The prescribed supercharge form gives \(T_N+\xi_tF_N+\xi_t^2V_N\ge0\) on full singlets. This is the same weighted positivity checked in the [thermal review](thermal-review.md). Consequently

\[
H_t=
\bigl(T_N+\xi_tF_N+\xi_t^2V_N\bigr)
+t(1-t)(1-s)^2V_N+u_tW_N+M_N
\ge M_N
\]

on the original singlet space. This identity is stronger than the generic lower-bound argument and verifies that no negative vacuum-energy shift is introduced along the interpolation.

For heat-trace finiteness, the source's separate oscillator argument is appropriate. At fixed rank, \(\|F_N(X)\|\le c_N|X|\), and the positive mass absorbs this linear bound while retaining a positive fraction of the oscillator. The remaining quartics are nonnegative. A common lower oscillator bound holds for the entire compact interval of coefficients, and gives a finite heat trace at every positive inverse temperature.

The form at \(t>0\) requires the additional integrability of \(W_N\). It need not have the same form domain as \(H_0\). Smooth invariant compactly supported vectors nevertheless lie in every form domain and are dense. The source correctly avoids assuming common full form or operator domains.

## Relative entropy

Every \(H_t\) is self-adjoint and lower bounded on the same full-singlet Hilbert space, with finite heat trace. Its Gibbs density is therefore faithful on that Hilbert space. The physical state \(\rho_0\) has finite entropy and has finite expectations of all components of \(H_t\), including \(W_N\), by the inherited fourth radial moment.

Thus the cross-entropy expectation of \(-\log\rho_t=\beta H_t+f(t)\) in \(\rho_0\) is finite. The source's form interpretation is sufficient: a trace of a semibounded operator against a density matrix is defined by its spectral form expectation, and does not require every vector in the density matrix to belong to the operator domain. Subtraction of the finite entropy gives

\[
\begin{aligned}
D(\rho_0\Vert\rho_t)
&=-S(\rho_0)+\beta\operatorname{Tr}(\rho_0H_t)+f(t)\\
&=\beta t\langle K_x\rangle_{\rho_0}+f(t)-f(0).
\end{aligned}
\]

This proves source (4)–(5). No derivative under a trace and no second moment of \(W_N\) is used.

Convexity of \(f(t)\) does not require overlooking the change in form domain at zero. The Gibbs variational formula may be evaluated as a supremum over finite-rank trial densities supported on the common invariant compact core. Their entropies are finite and their energy expectations are affine in \(t\). This gives the stated convexity on the closed stable interval. The relative entropy formula itself already proves the required secant inequality, without invoking any endpoint derivative.

## Secant direction

Nonnegativity of the preceding relative entropy gives

\[
\beta\langle K_x\rangle_{\rho_0}
\ge\frac{f(0)-f(t)}t.
\]

At \(t=1\), the exact remainder is \(+D(\rho_0\Vert\rho_1)\). Source (6)–(7) therefore have the correct direction. Discarding this positive term can supply a lower bound for the interaction defect; it cannot supply the upper bound required in the pressure comparison.

For \(t<0\), the new quartic coefficient is \(u_t=t(1-x)<0\). To verify the source's instability without invoking a singular commuting state, use the reviewed smooth physical singlets at fixed rank. They satisfy

\[
\langle F_N\rangle=0,\qquad
\langle W_N\rangle=\langle V_N\rangle+d,\qquad
\langle V_N\rangle\longrightarrow0
\]

as their strictly positive Gaussian noise width tends to zero. Since \(v_t+u_t=1\), their quartic expectation in \(H_t\) is exactly

\[
v_t\langle V_N\rangle+u_t\langle W_N\rangle
=\langle V_N\rangle+t(1-x)d.
\]

Fixing a sufficiently small positive width makes this negative. A subsequent common coordinate dilation gives kinetic, mass, and quartic factors \(R^{-2},R^2,R^4\), while the Yukawa expectation remains zero. The expectation tends to \(-\infty\). Each vector can be approximated in the relevant expectation by invariant compactly supported vectors, so the instability is already present on the prescribed smooth core.

This proves source (8). In particular, no lower-bounded Gibbs trace on the negative side of zero is available for an opposite secant argument. This statement concerns the comparison family, not the original physical operator.

## Channel and reference

Partial trace followed by the coordinate dilation is a trace-preserving quantum channel from the original singlet space into the ambient corner space. A fixed ordering of the complex color fermion factors realizes the indicated corner partial trace, and the dilation acts only on its bosons.

The original corner has finite entropy by the occupation estimate. Its dilated physical energy is finite by the exact corner formula and the fourth radial moment. Since the ambient rank-\(n\) Hamiltonian is lower bounded with finite heat trace, its faithful Gibbs density \(\tau_n\) consequently satisfies

\[
D_A
=\beta\operatorname{Tr}(\eta_0H^{\mathrm{amb}}_{n,m})
-S(\eta_0)+\log Z^{\mathrm{amb}}_{n,m}<\infty.
\]

Data processing gives

\[
0\le D(\eta_0\Vert\eta_t)
\le D(\rho_0\Vert\rho_t)<\infty.
\]

Therefore both \(L_t\) and \(J_t\) in source (10)–(11) are well-defined finite real numbers, and \(L_t\ge0\). The reference-change quantity \(J_t\), being a difference of two finite relative entropies, has no sign implied by these facts. Defining it through that difference is sufficient and avoids any need to manipulate unbounded logarithm differences.

The transformed reference is \(\eta_t=\mathcal C_{N,n}(\rho_t)\), not the isolated corner Gibbs state \(\tau_n\). Even an independently established equality of these two references would only remove \(J_t\); it would leave the data-processing loss to be controlled. This is a separate issue from whether the corner charge probabilities agree with a particular thermal mixture.

At the endpoint,

\[
D(\rho_0\Vert\rho_1)
=L_1+D(\eta_0\Vert\eta_1)
=L_1+D_A-J_1.
\]

Substitution in source (7), followed by subtraction of \(\alpha^{-1}D_A\), gives

\[
\beta\langle K_x\rangle_{\rho_0}-\alpha^{-1}D_A
=f(0)-f(1)+L_1-J_1-(\alpha^{-1}-1)D_A.
\]

This verifies source (12), including the scale factor. Ordinary data processing gives the nonnegative sign of \(L_1\), which is the opposite of an upper control on this residual.

## Pressure identity

The projection cost \(C_n\) is nonnegative because the ambient Gibbs trace contains the singlet trace as one invariant block. The entropy difference \(g_{N,n}=\alpha^{-1}S_A-S_N\) is signed; only the established lower estimate is being invoked.

Let \(E_A=\operatorname{Tr}(\eta_0H^{\mathrm{amb}}_{n,m})\) and \(E_N=\operatorname{Tr}(\rho_0H_0)\). The exact channel identity says \(\alpha^{-1}E_A-E_N=\langle K_x\rangle_{\rho_0}\). Hence

\[
\begin{aligned}
&\alpha^{-1}(C_n-D_A)
+\beta\langle K_x\rangle_{\rho_0}-g_{N,n}\\
&\quad=
\alpha^{-1}\bigl[-\log Z^s_{n,m}-\beta E_A+S_A\bigr]
+\beta(\alpha^{-1}E_A-E_N)
-\alpha^{-1}S_A+S_N\\
&\quad=
\log Z^s_{N,m}-\alpha^{-1}\log Z^s_{n,m}
=d(\Pi_N-\Pi_n).
\end{aligned}
\]

This checks source (13) and the first line of (14) directly, without an inequality or a discarded charged term. Inserting the independently verified endpoint residual proves the second line.

The entropy comparison bounds \(-g_{N,n}/d\) from above by its known remainder, at most \(\Lambda/n\). It does not assign a useful upper bound to the new data-processing or reference-change combination. If every term of the exact identity is retained in a proposed uniform small-remainder condition, that condition is a reformulation of near-monotonic normalized pressure. An independent correlation, reference, or entropy estimate is still needed to turn it into a proof.

## Information inequality test

The two-qubit example is an independent test of the abstract inference, with no assertion that its Hamiltonians are BFSS operators. Its partition functions and Gibbs matrices are exactly

\[
Z_h=\frac43,\qquad
Z_0=\frac{32}{17},\qquad
Z_1=\frac{16}{9},
\qquad
\rho_0=\frac1{32}\operatorname{diag}(17,7,7,1),
\qquad
\rho_1=\frac1{16}\operatorname{diag}(9,3,3,1).
\]

Every diagonal energy in source (15) is nonnegative, and the minimum is zero. Thus the positive effect is not obtained by an arbitrary additive energy shift. Partial trace of either Gibbs state gives the same \(\gamma=\operatorname{diag}(3/4,1/4)\), with \(\rho_1=\gamma\otimes\gamma\).

For an arbitrary two-qubit density matrix, the adjoint of the channel sends \(h\) to \((h\otimes1+1\otimes h)/2\). Bipartite subadditivity followed by concavity of the one-qubit entropy gives source (16) for every input, including entangled inputs. This verifies both exact energy normalization and the dimension-weighted entropy inequality.

The common output reference implies \(D_A=0\) and \(D(\mathcal C\rho_0\Vert\mathcal C\rho_1)=0\), so \(J_1=0\). Because \(\rho_0\) has marginals \(\gamma\),

\[
L_1=D(\rho_0\Vert\gamma\otimes\gamma)
=2S(\gamma)-S(\rho_0)
=g.
\]

The diagonal energy difference has entries

\[
K=\operatorname{diag}\left(
0,\log\frac{21}{17},\log\frac{21}{17},\log\frac9{17}
\right).
\]

Its expectation in \(\rho_0\) is therefore

\[
\langle K\rangle_{\rho_0}
=\frac{14\log(21/17)+\log(9/17)}{32}
=\frac{16\log3+14\log7-15\log17}{32}.
\]

The Gibbs relative entropy identity gives

\[
g=D(\rho_0\Vert\rho_1)
=\langle K\rangle_{\rho_0}+\log\frac{Z_1}{Z_0},
\]

and hence

\[
\langle K\rangle_{\rho_0}-g
=\log\frac{Z_0}{Z_1}
=\log\frac{18}{17}>0.
\]

For a numerical check, the energy defect, entropy gap, and compensated residual are respectively approximately \(0.07257307952\), \(0.01541466568\), and \(0.05715841384\). This proves every coefficient and sign in source (17), while explicitly retaining the entire entropy gap.

For the independent-copy statement, group all first qubits into \(A^{(r)}\) and all second qubits into \(B^{(r)}\). The source uses the single channel

\[
\mathcal C_r(\rho)
=\frac12\left[
\operatorname{Tr}_{A^{(r)}}\rho+
\operatorname{Tr}_{B^{(r)}}\rho
\right],
\]

identifying the two complete \(r\)-qubit output spaces. This is not a choice of one qubit independently in each pair. The same bipartite subadditivity and entropy concavity prove \(S(\rho)\le2S(\mathcal C_r\rho)\) for every input, including states correlated across copies. For \(h^{(r)}=\sum_{j=1}^r h_j\), the adjoint still gives \(\mathcal C_r^*h^{(r)}=H_1^{(r)}/2\).

The sum Hamiltonians have product Gibbs states, and each complete marginal is \(\gamma^{\otimes r}\). Entropy, the energy defect, and the input relative entropy consequently add over copies. The coefficient remains \(\alpha=1/2\), and the exact residual is \(r\log(18/17)\), as in source (18).

Thus the source's narrow conclusion is correct: actual Gibbs optimality, the exact channel energy relation, the universal entropy bound, and ordinary data processing permit an extensive positive compensated residual. This example does not satisfy the BFSS Hamiltonian or its gauge constraint and makes no claim about their pressure.

## Scope

The source establishes valid finite-rank identities for actual Gibbs states and excludes two specific shortcuts: dropping the positive interpolation relative entropy in an upper bound, and using an unavailable negative-parameter Gibbs trace. It does not prove a reverse data-processing bound or identify an interacting marginal with a prescribed corner Gibbs state.

The positivity calculation strengthens stability along the interpolation but does not alter the direction of the secant or data-processing bounds. The actual virial identity also retains the independent \(W_N\) expectation. The finite Gibbs example confirms that the listed abstract inequalities alone do not supply the missing compensation. None of these statements is a physical pressure counterexample.
