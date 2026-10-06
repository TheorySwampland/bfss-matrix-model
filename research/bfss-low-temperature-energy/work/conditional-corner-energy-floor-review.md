# Conditional corner energy floor review

The complete [conditional corner energy floor](conditional-corner-energy-floor.md), including all twenty-six numbered equations and its unnumbered domain, countable-ensemble, and scope arguments, passes this independent review. The optional inversion extension preserves the stated original-energy reference and spends one physical work allowance. The new finite-\(W\) domain argument is valid without a fourth radial moment assumption. The conclusion is an explicit sufficient condition for a positive optimized energy residual; it does not assign a sign to the complete pressure comparison.

The complete [entry](../ENTRY.md) and [problem](../input/problem.md) were read. The completed corner-channel and physical-positivity proofs are used as inputs. The new uncertainty, scalar optimization, and conditional averaging calculations were independently checked in the [floor audit](../msg/gram-quartic-floor-check18.md); the present review checks their entire assembled source, including the added inversion extension and normalization. The separate [inversion audit](../msg/gaussian-inversion-check18.md), equations (42)–(52), was read in full for that extension. The final source also imports the separately proved and reviewed matrix Gram Hardy theorem. Its citation, hypotheses, rank range, and substitution are checked below; its determinant proof is not re-audited.

## Equation check

| Source equation | Independent check | Result |
| --- | --- | --- |
| (1)–(3) | Ordered quartic normalization, complete corner energy, original-energy reference, and both optimization classes | Pass |
| (4)–(6) | Hermitian commutator estimate, eight transverse oscillators, vector-valued Hardy inequality, and scalar minimization | Pass |
| (7)–(8) | Normalized finite-rank constant, optimization in the auxiliary coupling, monotonicity in rank, and dilation invariance | Pass |
| Unnumbered corollary after (8) | Reviewed matrix Gram Hardy constant, small-rank fallback, maximum of valid constants, and unchanged branchwise hypotheses | Pass |
| (9)–(12) | Signed fermionic bound from full physical positivity, existence of both minimizers, exact starred virial, and mean kinetic bound | Pass |
| (13)–(18) | Exact virial rewrite, both scale ranges, and positive convex averaging function | Pass |
| (19)–(21) | Countable averaging, exact coefficient of extracted work, and conditional positive margin | Pass |
| (22)–(24) | Gaussian input identities, finite branch relative entropies, one combined inversion/dilation budget, and uniform rank error | Pass |
| (25)–(26) | Actual corner normalization and the sharper unconditioned Gibbs specialization | Pass |

## Domain and corner

The rank assumptions imply \(N\ge3\), so the operator \(W\) in source (1) is defined. The output rank may be two: no expression involving an undefined \(W_2\) is used. The source correctly retains the original full-singlet Hilbert space, all fermions, the fixed mass, and the signed Yukawa term.

The new domain paragraph after source (2) is valid. Let \(P\) be the orthogonal color projection onto the embedded traceless rank-\(n\) corner. Its exterior square is a contraction, so for each flavor pair

\[
|PX_I\wedge PX_J|^2
=|(\Lambda^2P)(X_I\wedge X_J)|^2
\le|X_I\wedge X_J|^2.
\]

The same holds for every gauge-rotated corner projection. Hence the corner Gram sum is bounded by the original \(G\), and the rank-\(n\) commutator estimate gives a fixed-rank bound on the corner quartic by \(nG/2\). Source (4) gives \(G\le2(N+2)W/N\), so finite \(W\) suffices. No estimate by \(R^4\) is needed.

The remaining terms are also controlled on the stated domain. Projected kinetic forms are bounded by a fixed multiple of the full kinetic form. The corner mass is bounded by the original radius form. At fixed rank, the Yukawa multiplication operator is bounded in norm by a constant times the radius, so finite mass controls its absolute expectation. Consequently the completed Haar formulas extend from the smooth core to the present states. The quartic extension can be justified directly by dominated integration of its pointwise polynomial identity; the kinetic extension uses the quadratic-form bound. Cutoff and smooth approximation in the form norm of \(T+G+M\), followed by gauge averaging, gives the same conclusion while preserving singlets.

These observations also justify the complete corner energy for each finite additional scale. They do not assert positivity of the charged rank-\(n\) Hamiltonian as an operator. Positivity of the particular corner polynomial follows instead from the original physical-state bound in source (9).

## Finite-rank uncertainty

Subtracting the component of \(B\) parallel to \(A\) leaves \([A,B]\) unchanged. Diagonalizing the Hermitian \(A\) then bounds every squared eigenvalue gap by \(2|A|^2\), proving the wedge estimate with the factor 2. Since both pair sums are ordered, it gives \(V\le NG/2\), and substitution into \(W\) gives the two coefficients in source (4) exactly.

For a fixed first flavor vector of length \(R\), the potential for each other flavor is \(2\lambda R^2|X_J^\perp|^2\). With kinetic coefficient \(1/(2N)\), its transverse frequency is \(2R\sqrt{\lambda/N}\). There are eight sets of \(d-1\) such directions, so their floor is \(8(d-1)R\sqrt{\lambda/N}\). This is a fiberwise inequality; the proof never differentiates a rotation depending on the first flavor.

Combining this with \(T_1\ge(d-2)^2/(8NR^2)\), and using

\[
\min_{R>0}(aR^{-2}+bR)
=3\,2^{-2/3}a^{1/3}b^{2/3},
\]

reproduces source (6). The dimension is \(d=N^2-1\), not the total nine-flavor dimension. The vector-valued Hardy proof applies with all other coordinates and the finite fermion space as its auxiliary Hilbert space. Its extension by positive-form approximation and then by mixed-state spectral decomposition is legitimate.

Replacing \(\lambda\) by \(\lambda N/[2(N+2)]\) gives precisely the cube of \(A_N\) in source (7). For \(w>0\), maximizing \(A_N\lambda^{1/3}-\lambda w\) gives

\[
t\ge\frac{2A_N^{3/2}}{3\sqrt{3w}},
\qquad t^2w\ge\frac{4A_N^3}{27}.
\]

Thus the stated \(c_N\), its minimum \(784/1215\), and its limit 4 are correct. The product is invariant under \(t\mapsto s^{-2}t\), \(w\mapsto s^4w\), and under bosonic inversion. This is a universal branchwise form bound; applying it in a rare selected branch does not require a branchwise version of the stronger Gaussian averaged Gram inequality.

## Imported constant

The final unnumbered corollary after source (8) accurately cites equation (13) of the [matrix Gram Hardy source](matrix-gram-hardy.md#bracket-quartic) and its completed [independent review](matrix-gram-hardy-review.md). That theorem has exactly the normalized kinetic and bracket expectations used here and asserts

\[
t^2w\ge\widehat c_N,
\qquad
\widehat c_N=\frac{729}{16}\frac{N}{N+2}
\left(1-\frac{11}{N^2}\right)^4,
\qquad N\ge4.
\]

It holds on the ambient kinetic form domain for normalized states with finite kinetic and bracket expectations, including arbitrary finite fermion factors and mixed states. The ensemble hypotheses imply these requirements separately in every occupied branch. Inversion and every finite selected dilation preserve them. No finite average of the optimized bracket expectation, conditional Gaussian hypothesis, radial bound, or additional regularity is imported.

The rank restriction matches: the source uses its directly proved \(c_3=784/1215\) at \(N=3\), and takes \(\max\{c_N,\widehat c_N\}\) only when \(N\ge4\), where both inputs hold. Thus \(t^2w\ge\widetilde c_N\), the rank-independent fallback remains valid, and \(\widetilde c_N\to\max\{4,729/16\}=729/16\).

Every subsequent scalar and ensemble estimate uses only a common positive branchwise constant in \(t^2w\ge c\). Replacing the permitted range by \(0<c\le\widetilde c_N\) therefore changes none of their derivations or numbered equations. The stronger asymptotic choice in the Gaussian criterion is valid. This is a narrow application check of an independently reviewed theorem, not a new audit of that theorem's regularized determinant argument.

## Physical optimization and inversion

Full physical massless positivity after dilation gives \(t+u^2v+uf\ge0\) for every \(u>0\). The inverted physical state gives the opposite sign. Therefore \(|f|\le2\sqrt{tv}\), and all three consequences in source (9) hold with the original signed \(f\). In particular \(e\ge\mu\ge0\). This proves nonnegativity of both selected corner polynomials by a square completion, without using a charged-sector positivity assertion.

Bosonic inversion is a physical unitary and factors across the complete color cut. At every positive scale, the sign minimizing either full or corner energy makes the scalar expectation \(f\) negative. Thus source (3) exactly describes the entire inversion-and-dilation family when that class is selected. It does not replace the operator \(F\) by \(-|F|\); the sign is chosen from the branch expectation.

The distinction between full inversion work \(2(f_j)_+\) and corner inversion work \(2\sqrt{x}(f_j)_+\) per \(\alpha N^2\) is correct. The source retains these factors before optimization. The later coefficient \(x\bar b\) arises from subtracting the optimized full energy, not from identifying these two inversion gains.

For every occupied branch, \(t_j,\mu_j>0\). The positive mass, kinetic divergence at zero scale, and strict second derivative give the unique finite full and corner minimizers in source (10). Dilation and inversion preserve the physical form domain and entropy. The full minimizing branch therefore satisfies exact virial, and direct substitution proves all of source (11), including

\[
q_{x,j}^*(r)=\widehat q_{x,j}(s_jr).
\]

The change of variable is a bijection of the positive scale axis. No bound on the selected scales \(s_j\) is needed.

The kinetic control also survives inversion with the original \(e_j\) on its right side. If \(s_j\ge1\), then \(t_j^*\le t_j\). Otherwise \(v_j^*\le v_j\), exact virial gives \(t_j^*=v_j^*+(e_j^*+\mu_j^*)/3\), and \(0\le\mu_j^*\le e_j^*\le e_j\). This proves the pointwise bound preceding source (12). Averaging its square-root term by Cauchy–Schwarz gives the exact displayed \(C_*\). In addition \(v_j^*\le t_j^*\), \(\mu_j^*\le e_j\), and \(|f_j^*|\le2t_j^*\), proving the claimed finite optimized physical means. No finite averaged \(w_j^*\) is inferred or needed.

## Scale and ensemble estimate

Solving exact virial gives \(t=v+(e+\mu)/3\) and \(f=2e/3-2v-4\mu/3\). Substitution proves source (13) with the signed Yukawa contribution fully retained. The stated polynomial identity proves the mass coefficient is nonnegative, and minimizing the energy coefficient gives \(x^{1/3}\).

All three elementary bounds in source (14) hold throughout \(0<r\le1/2\). Their combination is exactly \(t/(8r^2)\). With \(t^2w\ge c\), putting \(y=t/r^2\) reduces the remaining minimization to

\[
\min_{y>0}\left(\frac y8+\frac{hc}{y^2}\right)
=3\,2^{-8/3}(hc)^{1/3}.
\]

For \(r\ge1/2\), the energy coefficient and \(r^4\ge1/16\) prove source (16). The inequalities \(h^{1/3}\ge h\) and \(e\ge0\) then give the common bound (17). No optimization range is omitted.

The function \(\Phi_c\) is a valid positive decreasing convex minorant of \(\kappa_c\). At \(u=(c/4)^{1/3}\), both values equal \(u/4\) and both derivatives equal \(-1/2\). The left piece is the tangent to the convex inverse-square function and lies below the constant part of \(\kappa_c\). This establishes precisely the Jensen inequality needed for a first kinetic moment.

Every term in the countable average is legitimate. Each optimized corner minimum is nonnegative and is bounded above by its value at original scale 1, whose ensemble mean is finite. Also \(0\le b_j\le e_j\), and \(\Phi_c\) is bounded. Thus source (19) can be averaged without an indeterminate difference of infinities. Jensen, monotonicity, and \(\overline{e^*}=\bar e-\bar b\) give

\[
(1-x)[\Phi_c(C_*)-\overline{e^*}]-\bar b
=(1-x)[\Phi_c(C_*)-\bar e]-x\bar b,
\]

which verifies the coefficient in source (20) for both optimization classes. The sufficient condition in (21) follows immediately. The source correctly requires a positive energy-versus-kinetic margin rather than claiming positivity from bounded kinetic mean alone.

## Gaussian specialization

The [Gaussian conditioning source](gaussian-gram-conditioning.md) now exists and supplies the finite branch input and mean IMS identities used in (22). This review uses those construction statements as inputs; it independently checks their application here. Every occupied branch has finite energy and entropy, and its full physical optimized output has the same entropy and finite energy. The faithful fixed-rank Gibbs reference therefore gives two finite identities whose difference is

\[
D(\rho_j\Vert\rho)-D(\rho_j^*\Vert\rho)
=\beta N^2b_j.
\]

Both terms on the right side of the source's rearranged identity are nonnegative. Countable summation consequently yields (23) and pays for optional inversion followed by dilation together. There is no separate expenditure for the two operations.

At \(\epsilon=1/n\), division by \(1-x=(N-n)/N\) gives exactly the denominator \(N(N-n)\) in source (24). Since \(N-n\ge1\), the stated bound by \(C(1+\log n)/n\) is uniform over every \(N>n\), including ratios approaching zero or one. This is stronger than merely \(\bar b=o(1)\); it supplies the small error relative to the deleted-rank fraction needed in (21).

The actual corner energy carries the factor \(\alpha N^2\). Source (25) retains it correctly, so a small corner ratio is not silently treated as if \(\alpha\) were bounded below. For the original Gibbs state, inversion and dilation preserve entropy and cannot lower energy; hence \(b=0\), \(f\le0\), and exact virial. Source (26) then follows directly without the ensemble enlargement from \(t\) to \(C_*\).

## Verdict

The assembled finite-rank and countable-ensemble arguments pass. The energy criterion remains relative to \(\Phi_c(C_*)\); the actual fixed-mass bounds do not establish the required margin in the prescribed regulator-removal and low-temperature limits. A positive optimized energy residual also leaves the complete pressure sign undecided, since the retained charged relative entropy changes by the compensating amount when corner work is extracted. The stated boundary of the result is correct.
