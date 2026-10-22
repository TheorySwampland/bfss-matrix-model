# Cluster thermodynamics

The rank-fraction scaling of the prescribed Hamiltonian gives a sharp threshold for fragmentation: an isolated-block pressure exponent smaller than \(3\), or a microcanonical entropy exponent smaller than \(3/4\), survives arbitrary rank partitions in an ideal independent-cluster model. The target exponents \(9/5\) and \(9/14\) lie strictly on that stable side. At the threshold, however, a finite effective-temperature block can change the leading coefficient. This supplies an all-partition extension of the older macroscopic-fragmentation check and explains the \(u^{3/4}\) scale of dilute-block variational constructions.

The statements below are proved for an explicitly defined independent-cluster functional. They do not identify this functional with the full BFSS singlet trace. The missing comparison is stated at the end. No new claim about the accepted input papers is needed.

## Scope and source

The [entry](../ENTRY.md), [input authority](../input/README.md), and [problem](../input/21-bfss-low-temperature-energy.md) fix the coupling \(g_N^2=1/N\), the positive scalar mass, the ordinary full-singlet trace, the absence of a vacuum subtraction, and the iterated limit. The prior unit's [infrared note](../../bfss-low-temperature-energy/work/infrared-limit.md) already derives exact block scaling and the conditional factor \(\sum_a x_a^{7/5}\) for finitely many macroscopic black-D0 blocks. It also proves that the ideal center oscillator contribution is subextensive and warns that this is not a BFSS trace factorization. Those results are used as research records, not silently upgraded to full-trace estimates.

The new point is a variational formula controlling every finite rank-fraction partition, including a number of blocks that grows as temperature decreases and arbitrarily small block fractions. It also locates the precise fragmentation threshold rather than assuming the target exponent throughout.

## Exact internal scaling

For a block of rank \(n\ge2\) inside rank \(N\), put \(x=n/N\). Its internal Hamiltonian inherits the coefficient \(1/N\) in the kinetic term and \(N\) in the quartic term. The unitary dilation \(X=x^{1/3}Y\), \(P=x^{-1/3}P_Y\), with the canonical fermions unchanged, gives

\[
H^{\mathrm{int}}_{n;N,m}\simeq x^{1/3}H_{n,m/x^{1/3}}.
\tag{1}
\]

Thus an internal temperature \(t\) becomes \(s=t/x^{1/3}\), and the internal scalar mass becomes \(m/x^{1/3}\). Both transformations are necessary; keeping the block at coupling one without this dilation changes the fragmentation comparison.

Write \(p_n(s,\mu)=n^{-2}\log Z_n(s,\mu)\). For an actually independent collection of internal blocks its normalized log partition function is

\[
\sum_a x_a^2 p_{n_a}\!\left(t/x_a^{1/3},m/x_a^{1/3}\right).
\tag{2}
\]

Equation (2) is an identity for the product of the isolated internal traces, not for the full rank-\(N\) trace. A rank-one block has no internal relative degree of freedom. Relative center oscillators and their fermions contribute at most \(O(N[1+|\log(m/t)|])\) to the unprojected log partition function at fixed \(m,t>0\), hence disappear after division by \(N^2\) and taking \(N\to\infty\) first. Counting integer partitions or even all assignments of \(N\) labels costs at most \(O(N\log N)\), also subextensive. These observations do not bound transverse or gauge-orbit contributions.

## Fixed-rank internal limit

There is one unconditional statement about microscopic isolated blocks in the prescribed limit. Fix \(n\ge2\), \(m>0\), and \(t>0\), and let only the ambient rank \(N\to\infty\). Under \(Y=\sqrt N X\), the isolated internal Hamiltonian becomes

\[
K_{n;N,m}=H^{\mathrm{osc}}_{n,m}+N^{-1}V_n+N^{-1/2}F_n,
\tag{2a}
\]

where \(H^{\mathrm{osc}}_{n,m}=\frac12(-\Delta_Y+m^2|Y|^2)\otimes1\), \(V_n\ge0\) is the fixed quartic potential, and \(F_n\) is a finite fermion matrix linear in \(Y\). The Hilbert space remains the full \(SU(n)\)-singlet subspace. Thus \(\|F_n(Y)\|\le D_n|Y|\) for a finite fixed-rank constant \(D_n\).

For \(0<\delta<1\), Young's inequality gives

\[
K_{n;N,m}\ge
(1-\delta)H^{\mathrm{osc}}_{n,m}
-\frac{D_n^2}{2\delta m^2N}.
\tag{2b}
\]

Let \(\lambda_j(N)\) and \(\lambda_j^{\mathrm{osc}}\) be the increasing eigenvalue lists on the singlet space, with multiplicity. Choosing \(\delta=N^{-1/2}\) in (2b) proves the lower spectral limit. For the upper limit, use the finite-dimensional span of the first \(j\) singlet oscillator eigenfunctions in min–max. These are polynomial Gaussian vectors, have all quartic moments, and the perturbation matrix in (2a) tends to zero. Consequently \(\lambda_j(N)\to\lambda_j^{\mathrm{osc}}\) for every \(j\).

Taking \(\delta=1/2\) in (2b) supplies a summable oscillator bound for the heat eigenvalues. Dominated convergence therefore proves

\[
\lim_{N\to\infty}
\operatorname{Tr}_{\mathrm{singlet}}e^{-K_{n;N,m}/t}
=\operatorname{Tr}_{\mathrm{singlet}}e^{-H^{\mathrm{osc}}_{n,m}/t}.
\tag{2c}
\]

The energy traces converge as well: positivity of the inherited BFSS-plus-mass Hamiltonian and \(z e^{-\beta z}\le C_\beta e^{-\beta z/2}\) give a second summable majorant. No zero-point energy is subtracted. In particular, the oscillator ground energy is \(9(n^2-1)m/2\); an invariant bosonic vacuum and invariant fermion vacuum realize it.

Because only finitely many ranks are involved, the convergence is uniform over \(2\le n\le n_*\) for each fixed \(n_*\). An independent product of blocks with all \(n_a\le n_*\) therefore has log partition function and mean energy of order \(N\), at fixed \(m,t\), even if the number of such blocks is of order \(N\). Both quantities vanish after division by \(N^2\). This is an actual isolated-Hamiltonian statement; it still does not embed the product as a BFSS invariant subspace or control the omitted interblock modes. The assertion need not remain uniform when \(n_*\) grows or \(m\) tends to zero with \(N\).

## All-partition pressure envelope

Let \(\phi:(0,\infty)\to[0,\infty)\) be an isolated-block pressure law, and define the ideal fragmentation functional

\[
\mathcal F_\phi(t)
=\sup\left\{\sum_{a=1}^k x_a^2\phi(t/x_a^{1/3}):
k\in\mathbb N,\ x_a>0,\ \sum_{a=1}^k x_a=1\right\}.
\tag{3}
\]

No bound on \(k\) is imposed. This formulation is natural after taking rank to infinity: every fixed real partition can be approximated by integer ranks, provided the relevant block limits and continuity are available. Those are assumptions for an application, not results established here.

Set \(\psi(s)=\phi(s)/s^3\). The identity

\[
x^2\phi(t/x^{1/3})=t^3x\psi(t/x^{1/3})
\tag{4}
\]

turns every partition into a weighted average of \(\psi\). Consequently

\[
\phi(t)\le\mathcal F_\phi(t)
\le t^3\sup_{s\ge t}\psi(s).
\tag{5}
\]

There is also a constructive lower estimate for every \(s>t\). Put \(x=(t/s)^3\), take \(k=\lfloor1/x\rfloor\) blocks of fraction \(x\), and add the residual fraction \(1-kx\) if it is nonzero. Since \(\phi\ge0\), dropping the residual contribution gives

\[
\mathcal F_\phi(t)
\ge t^3\left[1-(t/s)^3\right]\psi(s).
\tag{6}
\]

The exact coefficient is \(kx\ge1-x\); no assumption about equal blocks dividing rank exactly is used.

Suppose now that \(\phi(s)\sim a s^\gamma\) as \(s\downarrow0\), where \(a>0\), \(\gamma>0\), and that \(\psi\) is bounded on every interval \([\delta,\infty)\), \(\delta>0\). The latter is a global high-effective-temperature condition. The conclusions are:

* If \(0<\gamma<3\), then \(\mathcal F_\phi(t)\sim a t^\gamma\).
* If \(\gamma\ge3\), then

    \[
    \lim_{t\downarrow0}\frac{\mathcal F_\phi(t)}{t^3}
    =M:=\sup_{s>0}\frac{\phi(s)}{s^3}<\infty.
    \tag{7}
    \]

For \(\gamma<3\), fix \(\varepsilon>0\), choose \(\delta>0\) with \(\phi(s)\le(a+\varepsilon)s^\gamma\) for \(s\le\delta\), and split a partition according to whether \(s_a=t/x_a^{1/3}\le\delta\). In the first part,

\[
\sum_{s_a\le\delta}x_a^2\phi(s_a)
\le(a+\varepsilon)t^\gamma\sum_a x_a^{2-\gamma/3}
\le(a+\varepsilon)t^\gamma,
\tag{8}
\]

because \(2-\gamma/3>1\). In the second part, (4) gives

\[
\sum_{s_a>\delta}x_a^2\phi(s_a)
\le t^3\sup_{s\ge\delta}\psi(s).
\tag{9}
\]

This estimate is uniform in the number and size of the blocks. Equations (8)–(9), the one-block lower bound, and then \(\varepsilon\downarrow0\) prove the first claim. For \(\gamma\ge3\), \(\psi\) is bounded also near zero. Equation (5) gives the upper bound \(M\); equation (6), first at fixed \(s\) and then taking the supremum over \(s\), gives the matching lower bound. No existence of a maximizing temperature is required.

For the target \(\gamma=9/5\), \(a=5C/9\), and \(C\simeq7.407166\), this proves

\[
\mathcal F_\phi(t)\sim\frac{5C}{9}t^{9/5}
\tag{10}
\]

provided the stated assumptions hold. Blocks whose effective temperatures leave a fixed low-temperature interval contribute only \(O(t^3)\). This closes the small-fraction gap in the older conditional macroscopic check at the level of the ideal model.

The exponent \(3\) is genuinely marginal. If \(\phi(s)\sim a s^3\), then the fragmented coefficient is \(M\ge a\), and it can be strictly larger when \(\phi(s)/s^3>a\) at a finite effective temperature. If \(\gamma>3\), fragmentation produces a \(t^3\) law even though the single block has a smaller \(t^\gamma\) pressure. Thus the bounded-envelope hypothesis alone does not imply preservation of arbitrary isolated-block equations of state.

## Quantitative macroscopic fragmentation cost

For \(0<\gamma<3\), put \(q=2-\gamma/3>1\). If every fraction in a partition obeys \(x_a\le1-\eta\), with fixed \(0<\eta<1\), then

\[
\sum_a x_a^q\le(1-\eta)^{q-1}\sum_a x_a=(1-\eta)^{q-1}.
\tag{11}
\]

Repeating (8)–(9) therefore shows that the pressure of this constrained class is at most

\[
(a+\varepsilon)(1-\eta)^{1-\gamma/3}t^\gamma+C_\delta t^3.
\tag{12}
\]

For the target law the leading loss relative to a single block is at least

\[
\frac{5C}{9}\left[1-(1-\eta)^{2/5}\right]t^{9/5},
\tag{13}
\]

up to \(o(t^{9/5})\). This quantifies conditional suppression of partitions without a nearly full-rank block. It remains a comparison of ideal partition weights, not a probability bound for the BFSS Gibbs state.

## Microcanonical threshold

The same threshold is visible directly from energy scaling. Suppose an isolated block has entropy density \(s(v)=A v^\alpha\), with \(0<\alpha<1\), in an energy interval where this law is valid. If \(u_a\) is its energy divided by \(N^2\), then (1) gives the block's intrinsic energy density \(v_a=u_a/x_a^{7/3}\). Its entropy divided by \(N^2\) is

\[
A x_a^{2-7\alpha/3}u_a^\alpha.
\tag{14}
\]

At fixed total \(\sum_a u_a=u\), maximizing the sum of (14) by Hölder's inequality gives

\[
A u^\alpha\left(\sum_a x_a^{p}\right)^{1-\alpha},
\qquad
p=\frac{2-7\alpha/3}{1-\alpha},
\tag{15}
\]

whenever the optimizing intrinsic energies lie in the assumed interval. Equality allocates \(u_a\) proportionally to \(x_a^p\). The relation \(p>1\iff\alpha<3/4\) recovers the pressure threshold \(\gamma=\alpha/(1-\alpha)<3\). At the target \(\alpha=9/14\), \(p=7/5\), and the entropy multiplier is \((\sum_a x_a^{7/5})^{5/14}\le1\).

For \(k\) equal blocks, (15) is

\[
A u^\alpha k^{4\alpha/3-1},
\qquad v_a=u k^{4/3}.
\tag{16}
\]

One must not take \(k\to\infty\) at fixed \(u\) while retaining a low-energy power law: the intrinsic energies then leave its domain. Instead, choosing \(k\) of order \(u^{-3/4}\) keeps \(v_a\) of order one and gives total entropy of order \(u^{3/4}\). More precisely, if some finite intrinsic energy density \(v_0>0\) has positive entropy density \(s(v_0)>0\), equal blocks with \(k\sim(v_0/u)^{3/4}\) give

\[
\frac{S}{N^2}\sim s(v_0)(u/v_0)^{3/4}
\tag{17}
\]

in the ideal additive model. This explains why block dilution naturally produces the threshold exponent \(3/4\). Since \(9/14<3/4\), the target entropy is parametrically larger at small \(u\), and that dilution mechanism does not challenge its leading coefficient.

## Required full-trace input

The argument does not prove the problem. A useful sufficient bridge would have two logically separate parts.

* A uniform internal estimate, valid for all ranks and for the transformed temperature and mass, of the schematic form

    \[
    \log Z_n(s,\mu)
    \le n^2\phi(s)+C n\left[1+\log^+(s/\mu)\right],
    \tag{18}
    \]

    together with matching low-temperature information and the global bound on \(\phi(s)/s^3\). The linear-rank remainder is convenient because \(s/\mu=t/m\) for every block, so summing it gives \(O(N[1+\log^+(t/m)])\) uniformly over every rank partition. It disappears in the specified order. Equation (18) has not been established here; it contains substantial infrared information.

* A comparison of the actual full-singlet trace with a sum or supremum of such block products, with at most \(o(N^2)\) error in the unnormalized logarithm after all transverse modes, gauge constraints, interblock interactions, overlaps, and collision regions are included. Merely restricting coordinates to a block-diagonal locus cannot supply it, because that locus has measure zero. A large-distance asymptotic at each fixed rank also does not give this uniform estimate.

Even both pressure statements would leave the conversion to the specified energy limits to be justified. If pressure convergence were established locally uniformly in inverse temperature and the limiting pressure were differentiable, convexity would supply derivative convergence; no such BFSS hypothesis is proved by the independent-cluster calculation.

The accepted unique threshold state controls neither (18) nor the comparison, and infinitely many positive \(SU(2)\) eigenvalues do not provide an extensive block entropy law or a uniform-rank count. Their conclusions are therefore compatible with this analysis but do not close its missing step.

## Assessment

Fragmentation alone supplies no refutation of the proposed exponent or coefficient. The all-partition calculation strengthens the conditional evidence for stability: once the target local pressure law and a modest high-effective-temperature envelope are granted, arbitrarily small block fractions cannot alter the leading term. The mathematical obstruction lies in obtaining the needed full-trace comparison and uniform internal infrared estimate from the Hamiltonian, without already assuming the desired thermodynamics.
