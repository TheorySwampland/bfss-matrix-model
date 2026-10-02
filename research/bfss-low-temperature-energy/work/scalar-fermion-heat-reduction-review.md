# Scalar fermion heat reduction review

The [scalar fermion heat reduction](scalar-fermion-heat-reduction.md) passes an independent audit of all thirty-two equations. The proof gives an exact scalar singlet heat majorant, a mass-independent lower bound for that exact scalar operator, an external-charge extension, and a mass-uniform Dirichlet heat estimate under a full adjoint gap. It does not give a global mass-uniform heat bound.

The complete [entry](../ENTRY.md), [problem](../input/problem.md), source, [bounded transverse comparison](bridge-trace-control.md), [global scalar obstruction](global-scalar-comparison-obstruction.md), [directional supercharge comparison](directional-supercharge-comparison.md), and [bosonic heat bound](bosonic-heat-bound.md) were read. The ambient positivity calculation in [operator audit](operator-audit.md#positivity), the complete [color Casimir calculation](gram-entropy.md#color-casimir-bound), and its [cross-coordinate application](cluster-trace-upper.md#cross-coordinate-yukawa-estimate) were also checked directly. The audit below keeps the original normalization, full fermion space, and physical singlet projection throughout.

## Exact scalar heat comparison

Source (1)–(5) use the correct adjoint Hilbert space and scalar operators. The adjoint commutator is self-adjoint on complex traceless matrices with the Hilbert–Schmidt inner product, and the prescribed color normalization gives

\[
\operatorname{Tr}_{\rm ad}\sum_I\operatorname{ad}_{X_I}^2
=2N\sum_I\operatorname{Tr}X_I^2.
\tag{1}
\]

The exact soft subtraction is \(u_\beta^F=\beta^{-1}\log\operatorname{Tr}_{\mathcal F}e^{-\beta F}\). Its scalar Hamiltonian retains the entire original \(T+V+M_m\). The inertia subtraction is a subsequent downward relaxation and is not needed for the exact comparison.

Source (6)–(7) retain the singlet projection correctly. On a bounded invariant Dirichlet domain, the bosonic kinetic kernel is nonnegative and every multiplication coefficient is bounded. In a product approximation, the complete fermion contribution includes the endpoint unitary \(U_{\mathcal F}(g)\). Schatten Hölder applies with exponent \(\infty\) to this unitary and exponents \(\beta/\tau_j\) to the fermion factors, since \(\sum_j\tau_j/\beta=1\). Thus

\[
\left|\operatorname{Tr}_{\mathcal F}
U_{\mathcal F}(g)\prod_j e^{-\tau_jF(X_j)}\right|
\le
\exp\left(\sum_j\tau_j u_\beta^F(X_j)\right).
\tag{2}
\]

No product positivity or commutativity is required. Taking the absolute value before the positive scalar path and Haar integrals is legitimate even when the twisted fermion trace is complex. Gauge invariance of \(u_\beta^F\) makes the remaining Haar integral exactly the scalar bosonic singlet trace. Replacing it by an unrestricted bosonic trace at this stage would lose part of the result, but the source does not do so.

The bounded-domain product limit is justified by bounded matrix potentials. At positive mass, the common oscillator lower comparison supplies finite complete heat traces. Dirichlet exhaustion then gives the first global inequality in source (5). The other heat inequalities follow from scalar form ordering and min–max; no operator-monotonicity claim for the exponential is used.

## Purification metric

Source (8)–(10) have the correct all-state coefficient and metric constants. For a fixed spatial direction, a gamma matrix has eight positive and eight negative eigenvalues. Each group consists of four complex adjoint fermion species. Their highest weights are bounded by \(8\rho\), so each gauge Casimir is at most

\[
C_2(8\rho)
=\frac{20}{3}N(N^2-1).
\]

Writing the Yukawa coefficient as the difference of the two gauge generators and using \((A-B)^2\le2A^2+2B^2\) gives \(80Nd/3\) after the color sum. Summing nine directions gives exactly \(\sum_\mu B_\mu^2\le240Nd\). The estimate does not restrict the fermion representation or select a sea.

The derivative estimate can be checked independently by a logarithmic-mean argument. Put \(W_s=\rho_s^{1/2}\), and work in an eigenbasis of \(F\), with Gibbs weights \(p_j\). For a Hermitian perturbation \(B\), its off-diagonal divided difference is

\[
\frac{\sqrt{p_j}-\sqrt{p_k}}{e_j-e_k}
=-\frac s2\int_0^1
p_j^{t/2}p_k^{(1-t)/2}\,dt.
\tag{3}
\]

Integral Cauchy and weighted arithmetic–geometric mean imply that the square of the integral is at most \((p_j+p_k)/2\). The diagonal term is \(-s\sqrt{p_j}(B_{jj}-\bar B)/2\), with \(\bar B=\operatorname{Tr}\rho_sB\). Consequently

\[
\begin{aligned}
\|\partial_BW_s\|_{\rm HS}^2
&\le\frac{s^2}{4}
\left(\operatorname{Tr}\rho_s B^2-\bar B^2\right),\\
\frac1{2N}\sum_\mu\|\partial_\mu W_s\|_{\rm HS}^2
&\le\frac1{2N}\frac{s^2}{4}(240Nd)
=30s^2d.
\end{aligned}
\tag{4}
\]

This independently verifies the hyperbolic-function proof in the source. Eigenvalue coincidences cause no problem because divided differences have continuous limits. No derivative of a chosen eigenbasis is required.

## Scalar stability

Source (11) uses positivity before the singlet restriction, which is essential. The ambient compact-core identity is \(\widehat H_{N,0}=\frac1{16}\sum_\alpha Q_\alpha^2\). For a scalar compact smooth function \(f\), each column \(fW_se_j\) lies in that core. These columns need not be singlets.

The column map is an isometry because \(\operatorname{Tr}W_s^2=1\). Also \(\operatorname{Tr}(W_s\partial W_s)=\frac12\partial\operatorname{Tr}W_s^2=0\), so the kinetic cross term vanishes even for complex \(f\). Summing the column energies therefore gives exactly the scalar kinetic form, the expectation \(V+\operatorname{Tr}\rho_sF\), and the nonnegative metric term in (4). Its upper bound implies

\[
T+V+\operatorname{Tr}(\rho_sF)\ge-30s^2d.
\tag{5}
\]

The finite-dimensional Gibbs identity gives \(0\le\operatorname{Tr}\rho_sF-\epsilon_F\le8d\log2/s\). Subtracting this upper error from (5) proves source (12). The optimization is exact:

\[
\min_{s>0}\left(30s^2+\frac{8\log2}s\right)
=90\left(\frac{2\log2}{15}\right)^{2/3}
=C_*.
\tag{6}
\]

Thus source (13) is a global bound \(\mathcal H^{\min}_{N,m}\ge-C_*d\), with no radius, gap, or regulator requirement.

The stronger exact-soft bound in source (14) also passes. At \(s=\beta\), the entropy identity gives the direct lower bound \(-d(30\beta^2+8\log2/\beta)\). In addition,

\[
\partial_\beta\left[-\frac1\beta
\log\operatorname{Tr}_{\mathcal F}e^{-\beta F}\right]
=\frac{S(\rho_\beta)}{\beta^2}\ge0.
\tag{7}
\]

The scalar potential therefore increases with \(\beta\). For \(\beta\ge s_*\), the direct bound at \(s_*\) gives \(\mathcal A_{\beta,N,m}\ge-C_*d\), without a further entropy allowance. For \(\beta\le s_*\), the displayed direct bound is the optimized bound obtainable by this monotonicity argument.

The potentials are locally bounded, and the compact-core differential operators are symmetric and semibounded. Their Friedrichs realizations consequently exist also at zero mass. Restricting to scalar singlets or a Dirichlet domain preserves the lower inequalities. This establishes stability; it does not establish a finite massless heat trace. It also provides no lower bound for the downward inertia relaxation \(\mathcal H^\star\).

## Fermion frequency relaxation

Source (15)–(20) have the correct Majorana and Clifford factors. With \(16d\) real Majoranas, the Hermitian one-particle matrix has \(8d\) spectral pairs \(\pm\nu_k\). Each pair contributes \(2\cosh(\beta\nu_k/2)\) to the Fock trace. Hence its logarithm is one half of the \(16d\)-dimensional trace of \(f_\beta(\mathscr D^2)\). At zero matrix configuration, the result is \(8d\log2\), as required by the original fermion dimension.

The Clifford square is \(1_{16}\otimes S\) plus the sum of Clifford two-forms tensored with adjoint commutators. Every two-form has zero spin trace. The derivatives in source (18), including \(f_\beta''(0)=-\beta^4/96\), are correct.

The trace tangent inequality in source (19) needs only scalar concavity. Diagonalizing its reference matrix and applying scalar spectral Jensen to each diagonal matrix element proves it. Thus the vanishing spin trace eliminates the tangent term without assuming operator concavity of \(f_\beta\). This proves \(u_\beta^F\le h_\beta\), including zero adjoint frequencies.

Source (21)–(23) then give the correct potential orderings and positive-mass closures. Both finite-fermion entropy errors are at most \(8d\log2/\beta\). The adjoint frequency trace obeys \(4\operatorname{Tr}\sqrt S\le\sqrt{32Nd}|X|\), whose absorption into half the mass costs \(32d/m^2\). That deteriorating constant is only a fixed-positive-mass existence and trace-class estimate for the relaxed operators. It does not replace the global, mass-independent exact-potential bounds already proved.

## Frozen commuting check

Source (24)–(26) count the normal modes correctly. Each positive root has two real color orientations and eight physical transverse spatial directions, hence sixteen real oscillators. Their ground energy is \(8R_{ab}\). The nonzero adjoint frequencies appear twice per root, and the Cartan kernel has dimension \(N-1\), giving exactly the stated scalar subtraction and Cartan fermion factor.

In the one-matrix chart, \(G=I+\mu\mu^{\mathsf T}/\delta^2\) and \(K=(\delta^2+|\mu|^2)I-\mu\mu^{\mathsf T}\) satisfy \(GK=(\delta^2+|\mu|^2)I\) by direct multiplication. Both the retained transverse quartic and the bosonic orbit term are necessary for that product. The distinguished gap need only be nonzero; no ratio bound between it and the full root distance is used.

The resulting frozen root factor is \(\coth(\beta R_{ab}/2)^{16}\). The source correctly confines this calculation to the frozen comparison: it does not discard the transverse variation of the actual scalar potential or the remaining nonlinear metric terms.

## External charge

Source (27)–(28) use the ambient operator rather than tensoring an operator already restricted to physical singlets. This distinction is necessary. An external representation inserts its character into the same gauge integral. The elementary bound \(|\chi_{\mathcal R}(g)|\le\dim\mathcal R\) leaves the positive scalar bosonic Haar kernel intact, giving one factor \(\dim\mathcal R\).

For irreducible \(\mathcal R=V_\lambda^*\), Schur orthogonality identifies the extended singlet trace with the multiplicity-space heat trace \(z_\lambda\). The full isotypic trace is \((\dim V_\lambda)z_\lambda\), so its bound contains \((\dim V_\lambda)^2\). The source states both conventions and does not misidentify the scalar comparison trace with the original BFSS singlet trace.

## Full adjoint gap

Source (29)–(31) prove a genuine mass-uniform Dirichlet heat bound. The exact quartic identity is

\[
V=\frac N4\sum_I\langle X_I,S(X)X_I\rangle.
\]

On the prescribed full-adjoint-gap domain, this is at least \(Nr^2|X|^2/4\). Combining half of this lower bound with the frequency trace estimate gives

\[
\frac V2-4\operatorname{Tr}_{\rm ad}\sqrt S
\ge\frac{Nr^2}{8}|X|^2-\sqrt{32Nd}|X|
\ge-\frac{64d}{r^2}.
\tag{8}
\]

Applying the first exact-soft comparison and its entropy allowance gives precisely one factor \(2^{8d}\), together with \(\exp(64\beta d/r^2)\). The scalar singlet restriction can then be forgotten, and Dirichlet form-domain inclusion enlarges the remaining scalar trace to the full bosonic one.

The dilation factor is \(2^{-1/3}\): under \(X=2^{1/6}Y\), both terms of \(T+V/2\) become \(2^{-1/3}\) times the corresponding terms of \(T+V\). Inserting the previously proved bosonic heat theorem gives exponent \(27(N^2+N-2)/4\), as displayed. No mass-dependent constant enters this comparison, and the nonnegative regulator can be omitted for every \(m\ge0\).

For zero mass on an unbounded domain, the bounded invariant-domain argument and positive trace lower semicontinuity are sufficient. The finite uniform right side proves trace class after exhaustion, rather than assuming it. The result is valid at arbitrary amplitude within the full-adjoint-gap domain; it gives no estimate for its low-inertia complement.

## Final scope

Source (32) is a sufficient condition, not an established bound. Its infrared factor has logarithm \(O_\beta(N)\) at every fixed positive mass, so it would disappear after division by \(N^2\) and taking the rank upper limit. Together with the proved scalar reduction it would therefore give a mass-uniform planar pressure upper envelope.

The present results establish global exact-potential stability and a heat bound on the indicated gap domain. They do not control the count of scalar states in the remaining valleys, prove any of the requested full-sequence limits, or identify the low-temperature coefficient. The comparison Hamiltonian depends on \(\beta\); the audit does not differentiate its trace inequality to infer the physical thermal energy.
