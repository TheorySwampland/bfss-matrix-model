# Shrinking third-gap charge comparison review

Lacia read every paragraph, all 25 numbered displays, and the additional inline formulas of the final [shrinking third-gap charge comparison](shrinking-third-gap-charge-heat35.md). The verdict is **PASS**. The one-weak retuning, explicit three-block gap dependence, full connection and interaction estimates, canonical union, ordinary Dirichlet domains, global heat assembly, and actual-charge-law consequence are correct for every fixed \(0<b<1\). No mathematical correction was required.

This is the sole consolidated full-source review. The reviewer independently tracked the gap factors and parameter powers during development, then read the complete assembled source. The author, root, and an existing collaborator also read the complete source. This is shared development followed by complete verification. The [entry](../ENTRY.md) and [problem](../input/problem.md) were reread. The audit checked the complete [growing three-block source](growing-three-block-charge-heat33.md), the explicit geometry and form estimates of the [shrinking second-gap source](shrinking-gap-charge-heat31.md), the [two-cut rounding, (16)–(26)](two-weak-charge-heat33.md), the [uniform normal-tube theorem, (31)](three-block-inertia-rounding26.md#general-block-count), and the statement and soft angular estimate of the [rank-free weak-plane Hardy source](rank-free-weak-plane-hardy34.md). These established inputs retain the meanings and scopes of their original complete reviews.

The reviewer requested two notation clarifications: explicit definitions of \(\Omega_{\rm in},\Omega_{\rm out}\), and the shell range \(j\ge0\). Both were incorporated without changing a formula. Those changes and the final provenance paragraph were read. The frozen source SHA256 is

    2a696f90ecd66f2bc7e6ef16b3a37f1e10329c421c9d8d33438024e050c1084c

## Display audit

| Display | Verification | Verdict |
| --- | --- | --- |
| (1) | The theorem retains the original charged multiplicity numerator, unrestricted singlet denominator, full fermion space, mass, and final temperature. The resulting exponent is strictly below two for each fixed allowed \(b\). | Pass |
| (2) | The three exponents give all later separation, concentration, radius, and heat margins with positive powers. The factor \(2^{-8}\) makes the rounded rank cap fit the stated canonical union. | Pass |
| (3) | The coercivity is componentwise and extends through the external carrier. The dimension bound follows from occurrence in the stated tensor power. No positivity of the signed charged Hamiltonian is assumed. | Pass |
| (4) | The uniform one-weak statement follows from the explicit retuning and assembly below for every fixed \(0<c<1\), at sufficiently large rank. | Pass |
| (5) | Both actual first-gap powers, the radial ratio, and the two frame Young parameters are correct. The radial displacement is small compared with the strong tube radius. | Pass |
| (6) | The retained two-block radial estimate exposes every inverse-gap term. The full-carrier inequality includes the physical derivative coefficient, coercivity shift, complete label energy, and ancillary heat sum. | Pass |
| (7) | All displayed powers and the factors \(2^{40}\), \(64\), and \(\sqrt{L_N}\) agree with (5). The bad floor is superquadratic, while each good-branch error is subquadratic. | Pass |
| (8) | Variational min–max, the label heat sum, and the nearby-temperature singlet energy bound restore the same denominator and temperature. The bad branch is suppressed against its ambient oscillator and carrier cost. | Pass |
| (9) | The entire unordered rank union lies inside the uniform normal-tube construction. Its radius is proportional to \(\sqrt G\), and its unique nearest base has no rank enumeration label. | Pass |
| (10) | The component shifts, uniform radius, Young parameters, and common target gap have exactly the stated powers. Local constancy of the rank makes their horizontal derivatives vanish. | Pass |
| (11) | The complete shape, cycle block, cap-free determinant drift, and normal potential give \(N^2k/G\) and \(Nk/G\) with no additional rank or inverse-gap factor. | Pass |
| (12) | Edgewise radial half-densities contract the vertical kinetic form. Both the full moving-connection derivative and its amplitude term give the row \(Ca_k^2/G\), with the uniform edge Hardy constant. | Pass |
| (13) | Young's inequality retains the connection factor \(a_k^2/(G\eta)\). Substitution of \(\eta=a_k/\sqrt G\) gives the displayed relative error and scalar allowance. | Pass |
| (14) | True normality gives the weak Schur estimate, the second-eigenvalue bound on the outer source, and the actual smallest-inertia floor on the translated inner target. | Pass |
| (15) | The cutoff thresholds give the strict outer inclusion. The original kinetic coefficient and angle derivative give exactly \(1/(2Na_k^2)\). | Pass |
| (16) | The displacement-only quartic, mass, and full-Fock Yukawa bounds introduce no \(G\)-dependence. The exact radius change and all scalar remainders are accounted for. | Pass |
| (17) | The uniform relative and drift powers are respectively \(2-(1-b)/12\) and \(2-5(1-b)/12\). Passing to the union increases only the coefficient of the nonnegative shifted form. | Pass |
| (18) | The common actual gap gives the complete carrier derivative row. Polynomial inverse gaps enter the label dimensions only logarithmically; the shell heat sum and mean energy remain controlled. | Pass |
| (19) | Composition retains the frame Young cost and radial allowance. The two stated powers dominate the interaction, radius, label, and uniform-coefficient shifts. | Pass |
| (20) | The inner image has the original ambient form domain, the whole outer union extends into the one-weak Dirichlet region, and the two-cutoff assembly has no rank-count factor. | Pass |
| (21) | Both smallness ratios tend to zero with the displayed powers. They meet the quantitative two-cut rounding hypotheses and place the concentrated branch in the canonical tube. | Pass |
| (22) | The rank-free Hardy estimate applies at low-cluster dimension two and strong gap \(g\). Its subtraction is lower order, and the retained half floor gives the stated bad-branch heat bound. | Pass |
| (23) | The spectral derivative and weak-plane minimum bounds give the physical IMS allowance. The partition remains valid across low eigenvalue crossings and zero weak eigenvalues. | Pass |
| (24) | The three original Dirichlet branches cover the entire third-gap region. Their isometric heat assembly gives the claimed rate at unchanged mass and temperature. | Pass |
| (25) | The degree-second-moment split gives exactly the \(B^{-2}\) and \((BN)^{-1}\log d\) tails. Taking rank first and then the degree budget proves the full stated averaged limit. | Pass |

## One-weak retuning

For \(v=1-c\), the actual high and transported gaps have inverse powers \(1-v/3\) and \(1-v/6\). The radial metric ratio and its Young parameter both have power \(-v/12\). The scalar radial drift has power \(2-v/4\), and the optimized transported-frame allowance has power \(2-v/12\), with the displayed logarithm. Meanwhile the bad kinetic floor has power \(2+v/3\). These inequalities are strict for every fixed \(c<1\), so their use requires a sufficiently large rank but no uniformity as \(c\uparrow1\).

The one-weak input is obtained from the gap-explicit inequalities of the earlier proof. The audit did not substitute a shrinking gap into its fixed numerical conclusion or an unspecified gap-dependent constant. The shell parameter still has logarithm bounded by a constant times \(L_N+j\). The radial radius change is \(O(g_1)\), and the original mass coercivity pays the transported label energy. The bad-branch ambient enlargement contributes the original full fermion dimension and \(s\log d\), both covered by its stated quadratic allowance.

## Three-block gap audit

The geometric trace bound is \(\mathcal R\le2Nk/G\). The cap-free determinant contraction and complete moving-normal derivative therefore give a horizontal drift squared row of order \(N^2k/G\). The complete shape trace-square bound gives normal potential of order \(D/G+N\rho^2/G^2\), which is at most \(CNk/G\) because the entire tube has \(\rho^2=O(G)\). The orbit-cycle contribution is retained in these identities.

The translated inverse metric differs by \(O(a_k/\sqrt G)\). The connection calculation uses a single generator row of norm at most \(G^{-1/2}\); neither its derivative part nor its half-density amplitude acquires an orbit-dimension factor. The singular amplitude factors are controlled edgewise by the ordinary Hardy inequality, whose quoted constant is uniform for every \(D_e\ge16\). There are exactly three edges. This yields the explicit \(a_k^2/G\) connection row in (12), including its amplitude contribution.

Conversion of the nonnegative flattened source squares costs \(CNk/G\). Applying Young's inequality before fixing its parameter gives exactly the first line of (13). The choice \(\eta_k=a_k/\sqrt G\) then gives scalar cost \(CNk/(a_k\sqrt G)\), rather than an unspecified fixed-gap remainder. This is the key uniform estimate needed for the growing ranks and shrinking base gap.

The radial transformation moves all three edge radii, so the two edges incident to the largest block already give a positive form on the full two-dimensional block-scalar space. The strong block remains larger than this floor. Thus the common frame is evaluated at the actual translated inertia, with smallest eigenvalue strictly above \(h\). On the outer source, the trace estimate yields only the second-eigenvalue floor needed there; no first-eigenvalue conclusion is inferred from a single nonzero edge.

For \(0<b<1\), the two principal margins are \(c-\kappa-b=(1-b)/6\) and \(1-c=(1-b)/3\). They make the translated radius small compared with \(\sqrt G\) and make the carrier frame cost subquadratic. The heat allowance from the inner-tube relative form error is \(N^{2-(1-b)/12}\); the one-weak comparison of the outer tube and high branch controls the final larger error \(N^{2-(1-b)/36}\sqrt{L_N}\).

## Physical form and heat audit

The original quartic and signed Yukawa operators remain in the comparison. Their displacement estimates depend on the actual displacement norm and introduce no strong-gap factor. The original scalar mass and the full original fermion fiber are retained. Passing to uniform coefficients on the canonical union is done on \(H_E+B_N\), which is nonnegative, and includes the corresponding scalar shift. The proof does not require \(H_E\ge0\).

At every fixed rank, the edge origins have zero \(H^1\) capacity and the translated half-density has zero boundary trace. Compact source approximation, compact-base exhaustion, and gauge averaging therefore justify ordinary Dirichlet closure and ambient zero extension. Shrinking the tube with rank does not require a uniform capacity or boundary regularity theorem. The weak-plane scalar cutoffs use their weak gradients and positive truncations; they do not remove weak zeros, internal crossings, or nonsmooth minimizing directions.

The unordered rank types are locally constant on the regular gapped base, and the nearest-base map is globally unique on the whole tube. Its uniform theorem allows radius \(\sqrt G/100\), while the source uses the smaller radius \(\sqrt G/512\) for its enlarged tube. Distinct rank components remain disjoint after the radial map, so their physical maps form one isometry. The common frame depends on the actual tuple and gap, with no additional rank label or sum of separately estimated rank-type heat traces.

The auxiliary weak sphere proves a kinetic inequality only. It contributes no heat multiplicity. The shell labels retain their full mean energy and have heat sum at most one. In every heat comparison, variational min–max is used on an exact isometry; no operator monotonicity of the exponential is invoked. The singlet energy bound is used at the enlarged temperature interval to restore the original final temperature.

## Global parameter and scope

The rounded small-rank total is at most \(132K<N^\kappa\). The ratio \(K\varepsilon/g\) tends to zero, making the rounded normal displacement fit the same canonical tube. The soft Hardy floor has positive order \(N^{2+(1-b)/6}\) and subtraction of order \(N^{(1+b)/2}L_N^2\); the latter cannot cancel the former at large rank. The physical IMS allowance has the same smaller polynomial order without the square logarithm. These facts justify the complete three-branch assembly.

The actual charge-law consequence retains the tail rather than imposing a hard cutoff. Its ambient tail estimate is independent of the Dirichlet region. The moment hypothesis, the rank-first order of limits, and the uniformity on the temperature interval are stated correctly. The fixed-color-deletion law supplies only the charge weights and their moment; no conditional corner state is replaced by a charged Gibbs state.

At \(b=2/3\), the final exponent is exactly \(215/108\). The theorem gives no estimate at \(b=1\), no uniformity as \(b\uparrow1\), and no probability bound on the omitted configuration region. Its scope leaves the full rank defect and all prescribed planar, mass-removal, and low-temperature conclusions unresolved.

The frozen source needs no further correction. Only this review file was added by the reviewer; no canonical result, status record, or commit was changed.
