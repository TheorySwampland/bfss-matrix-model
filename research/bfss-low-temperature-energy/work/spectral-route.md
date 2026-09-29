# Spectral route

Status: a conditional route for the exact regulated full-singlet Hamiltonian in [the problem](../input/problem.md). The high-energy estimate below is established by the unit's operator and pressure bounds. The required full-sequence entropy convergence and the small-energy entropy law are not established. All counting functions include every singlet and count multiplicity; there is no sector restriction or vacuum-energy subtraction.

## Counting function

Write \(a_N=N^2\) and

\[
n_{N,m}(u)=\operatorname{Tr}_{\rm singlet}
\mathbf1_{[0,a_Nu]}(H_{N,m}),
\qquad
S_{N,m}(u)=a_N^{-1}\log n_{N,m}(u),
\qquad u\ge0,
\]

with \(\log0=-\infty\). Positivity and compact resolvent, established in the [operator audit](operator-audit.md), imply that this count is finite for finite \(u\). It is nondecreasing and right-continuous in \(u\). Every finite value of \(S_{N,m}\) is nonnegative. The finite-rank ground energy is strictly positive, so \(S_{N,m}(0)=-\infty\); this says nothing about an entropy density obtained by sending \(u\downarrow0\) after the other limits.

For the discrete counting measure \(\nu_{N,m}=\sum_j\delta_{E_j(N,m)/a_N}\),

\[
Z_{N,m}(\beta)=\int_{[0,\infty)}e^{-a_N\beta u}\,d\nu_{N,m}(u).
\tag{1}
\]

The quantity \(S\) is a cumulative entropy, not a shell entropy. Using it avoids a choice of shrinking spectral windows. No concavity in \(u\) is assumed.

## Established high-energy control

Let \(U_m(\gamma)=\max\{0,B_m(\gamma)\}\) and \(c_m=27/4+9m^2/8\), using the [pressure estimate](pressure-limit.md#bound-at-fixed-mass). For every fixed \(m,\gamma>0\),

\[
-\gamma c_m\le p_{N,m}(\gamma)\le U_m(\gamma)
\]

uniformly in \(N\). Consequently,

\[
S_{N,m}(u)\le\gamma u+p_{N,m}(\gamma)
\le\gamma u+U_m(\gamma).
\tag{2}
\]

For \(0<\gamma<\beta\), the unnormalized tilted tail obeys the exact bound

\[
\begin{aligned}
\operatorname{Tr}\left(
\mathbf1_{(a_NR,\infty)}(H_{N,m})e^{-\beta H_{N,m}}\right)
&\le e^{-a_N(\beta-\gamma)R}Z_{N,m}(\gamma),\\
\limsup_{N\to\infty}a_N^{-1}\log
\operatorname{Tr}\left(
\mathbf1_{(a_NR,\infty)}(H_{N,m})e^{-\beta H_{N,m}}\right)
&\le U_m(\gamma)-(\beta-\gamma)R.
\end{aligned}
\tag{3}
\]

Taking \(\gamma=\beta/2\) and then \(R\to\infty\) makes the right side tend to \(-\infty\). This is the required rank-uniform exponential tightness of the tilted counting measure. Dividing by the partition function gives the Gibbs-probability bound with right side \(U_m(\gamma)+\beta c_m-(\beta-\gamma)R\). All constants here depend on fixed positive mass. The estimate does not give uniformity as \(m\downarrow0\).

The trial-state bound also ensures \(\inf\sigma(H_{N,m})/a_N\le c_m\), so \(n_{N,m}(u)\ge1\) whenever \(u>c_m\). Thus a candidate limiting entropy is not identically \(-\infty\).

## Fixed-mass Laplace principle

**Sufficient spectral hypothesis.** At a fixed positive mass, suppose there is a nondecreasing right-continuous function \(s_m:(0,\infty)\to[-\infty,\infty)\), finite somewhere and bounded above on compact intervals, such that

\[
S_{N,m}(u)\longrightarrow s_m(u)
\tag{4}
\]

along the full rank sequence at every positive continuity point of \(s_m\). Continuity and convergence at \(-\infty\) are interpreted in the extended real line. A jump may represent a limiting spectral threshold. Define \(s_m(0)=\lim_{u\downarrow0}s_m(u)\); this is a harmless endpoint extension, not the finite-rank zero-energy count.

**Proposition.** Under (4), the pressure converges along the full sequence for every \(\beta>0\), and

\[
p_m(\beta)=\lim_{N\to\infty}p_{N,m}(\beta)
=\sup_{u\ge0}\{s_m(u)-\beta u\}\in\mathbb R.
\tag{5}
\]

**Proof.** For every continuity point \(u>0\),

\[
Z_{N,m}(\beta)\ge n_{N,m}(u)e^{-a_N\beta u},
\]

so the lower limit of pressure is at least \(s_m(u)-\beta u\). Right-continuity and approximation from above by continuity points show that the supremum over these points equals the supremum in (5).

For the upper bound, fix a large continuity point \(R\) and choose a finite partition \(0=r_0<r_1<\cdots<r_k=R\) of mesh at most \(\delta\), with all positive endpoints continuity points. The contribution of energies with \(E/a_N\in(r_{i-1},r_i]\), including the first interval's left endpoint, is at most

\[
\exp\{a_N[S_{N,m}(r_i)-\beta r_{i-1}]\}.
\]

After taking \(N\to\infty\), the normalized logarithm of their sum is bounded above by \(\sup_u(s_m(u)-\beta u)+\beta\delta\); the finite number of bins contributes \(a_N^{-1}\log k\to0\). The remaining tail is controlled by (3). Equation (2) with \(\gamma<\beta\) makes the variational supremum finite, and the trial-state lower bound makes it greater than \(-\infty\). Send \(R\to\infty\), then \(\delta\downarrow0\). This proves (5). ∎

This proves that high energy is not the missing ingredient at fixed mass. The missing ingredient is uniqueness of the full-rank entropy limit, or another argument identifying the pressure limit. The monotonicity of \(S_{N,m}\) and compact upper bound (2) permit Helly-type subsequence extraction, using a bounded monotone transform to include \(-\infty\). Such extraction does not identify a unique limit.

Fixing a positive mass confines the spectrum, but does not establish (4). Conversely, even pressure convergence does not generally imply cumulative entropy convergence. For example, the two nondecreasing functions

\[
s_1(u)=\min\{u,1\},\qquad
s_2(u)=\begin{cases}0,&0\le u<1,\\1,&u\ge1\end{cases}
\]

have the same pressure \(\max\{0,1-\beta\}\), but differ on \((0,1)\). Abstract discrete spectra can approximate either at exponential rank scale; alternating them illustrates a common pressure limit without a common cumulative entropy limit. This is a logical example, not a BFSS counterexample.

## Ordered mass removal

For \(0<m'<m\), form ordering and min-max give

\[
E_j(N,m')\le E_j(N,m),
\qquad n_{N,m'}(u)\ge n_{N,m}(u).
\]

Suppose hypothesis (4) holds at every sufficiently small positive mass. It follows, first at common continuity points and then by right-continuity, that \(s_{m'}(u)\ge s_m(u)\). Define the ordered entropy limit

\[
s_0(u)=\lim_{m\downarrow0}s_m(u)=\sup_{0<m<m_*}s_m(u).
\tag{6}
\]

Its values may initially be extended real. Monotone suprema commute, so (5) gives the exact extended-real identity

\[
\begin{aligned}
p_0(\beta)
:=\lim_{m\downarrow0}p_m(\beta)
&=\sup_{0<m<m_*}\sup_{u\ge0}\{s_m(u)-\beta u\}\\
&=\sup_{u\ge0}\{s_0(u)-\beta u\}.
\end{aligned}
\tag{7}
\]

No uniform-in-mass version of (3) is needed for this monotone interchange. It does not prove that the result is finite. A finite \(p_0(\beta_*)\) at one \(\beta_*>0\) is a useful sufficient bound for all \(\beta\ge\beta_*\), and gives

\[
s_0(u)\le p_0(\beta_*)+\beta_*u.
\tag{8}
\]

The pointwise supremum in (6) need not be right-continuous. Replacing its values by right limits leaves the variational supremum (7) unchanged. The entropy asymptotic below is stated for the actual monotone function in (6); it does not need this replacement.

At an energy density \(u\) where \(S_{N,m}(u)\to s_m(u)\) for every sufficiently small fixed mass, in particular at common continuity points, (6) means precisely

\[
s_0(u)=\lim_{m\downarrow0}\lim_{N\to\infty}
\frac1{N^2}\log\operatorname{Tr}_{\rm singlet}
\mathbf1_{H_{N,m}\le N^2u}.
\tag{9}
\]

At jump points, (4) supplies only the one-sided limiting version; that version can differ even from an existing pointwise limit at the jump itself. To demand (9) literally at every positive \(u\), strengthen (4) to full pointwise convergence to the specified \(s_m\) there. Either the one-sided version or this stronger hypothesis gives a sufficient spectral route. One must not silently reverse the limits or require \(u\downarrow0\) at fixed mass. In particular, a residual \(s_*\) below is a limit of positive-energy cumulative entropy, not \(N^{-2}\log\dim\ker H_{N,m}\).

## Exact small-energy target

Let

\[
A=\frac9{14}4^{13/5}15^{2/5}
\left(\frac\pi7\right)^{14/5},
\qquad K=\frac{5A}{9},
\qquad \alpha=\frac9{14},
\qquad C=\frac{14}{9}A^{5/14}.
\]

Numerically \(K=4.11509230487122\ldots\) and \(C=3.18035468683752\ldots\). A concrete sufficient spectral estimate is

\[
s_0(u)=s_*+C u^{9/14}+o(u^{9/14}),
\qquad u\downarrow0,
\tag{10}
\]

with finite \(s_*\), together with finite \(p_0(\beta_*)\). Equivalently, for each \(\varepsilon>0\), the ordered entropy must lie between \(s_*+(C-\varepsilon)u^{9/14}\) and \(s_*+(C+\varepsilon)u^{9/14}\) for all sufficiently small positive \(u\). The order of accuracy is substantive: an unspecified \(O(u^{9/14})\) establishes neither \(C\) nor \(A\).

This is an exponential spectral-counting problem at scale \(N^2\). It replaces matching an assumed power law at a single rank-dependent energy scale by a quantitative requirement across an interval of fixed positive energy densities, after the regulator is removed in the prescribed order. It is substantially stronger than the currently proved confinement estimates.

## Entropy-pressure equivalence

The following elementary variational result makes the coefficient target exact. It requires monotonicity of cumulative entropy, but not entropy concavity, differentiability, or attainment of the variational supremum.

**Theorem.** Let \(s:(0,\infty)\to[-\infty,\infty)\) be nondecreasing, and let

\[
p(\beta)=\sup_{u>0}\{s(u)-\beta u\}
\]

be finite for all sufficiently large \(\beta\). For \(q,K>0\), set

\[
\alpha=\frac q{q+1},\qquad
C=(q+1)q^{-q/(q+1)}K^{1/(q+1)}.
\]

Then, for finite \(s_*\),

\[
p(\beta)=s_*+K\beta^{-q}+o(\beta^{-q})
\quad\Longleftrightarrow\quad
s(u)=s_*+C u^\alpha+o(u^\alpha).
\tag{11}
\]

**Forward direction from entropy to pressure.** On a sufficiently small interval, bound \(s(u)-s_*\) between \((C-\varepsilon)u^\alpha\) and \((C+\varepsilon)u^\alpha\). The maximum of \(D u^\alpha-\beta u\), for \(D>0\), is

\[
(1-\alpha)\alpha^{\alpha/(1-\alpha)}
D^{1/(1-\alpha)}\beta^{-\alpha/(1-\alpha)},
\]

at \(u=(\alpha D/\beta)^{1/(1-\alpha)}\). This point enters the small interval as \(\beta\to\infty\). For \(u\ge\delta>0\), finiteness at \(\beta_*\) gives

\[
s(u)-\beta u\le p(\beta_*)-(\beta-\beta_*)\delta,
\]

which tends to \(-\infty\); large energies cannot determine the supremum. Optimize the local bounds and send \(\varepsilon\downarrow0\). The coefficient is

\[
K=(1-\alpha)\alpha^{\alpha/(1-\alpha)}C^{1/(1-\alpha)}.
\tag{12}
\]

**Converse direction from pressure to entropy.** Choose a near-maximizer \(u_\beta>0\) with defect \(0\le\varepsilon_\beta=o(\beta^{-q})\):

\[
s(u_\beta)-\beta u_\beta=p(\beta)-\varepsilon_\beta.
\]

For each fixed \(0<h<1\), evaluating the other two pressures on the same \(u_\beta\) gives

\[
\frac{p(\beta)-p((1+h)\beta)-\varepsilon_\beta}{h\beta}
\le u_\beta\le
\frac{p((1-h)\beta)-p(\beta)+\varepsilon_\beta}{h\beta}.
\]

Take \(\beta\to\infty\), then \(h\downarrow0\). The assumed pressure asymptotic implies

\[
u_\beta\sim qK\beta^{-q-1},
\qquad
s(u_\beta)-s_*\sim(q+1)K\beta^{-q}.
\tag{13}
\]

For arbitrary small \(u\), the inequality \(s(u)\le p(\beta)+\beta u\), with \(\beta=(qK/u)^{1/(q+1)}\), gives the upper coefficient \(C\). For a lower bound fix \(\eta>0\) and instead take \(\beta=[qK(1+\eta)/u]^{1/(q+1)}\). Equation (13) gives \(u_\beta/u\to(1+\eta)^{-1}<1\). Monotonicity then yields

\[
\liminf_{u\downarrow0}\frac{s(u)-s_*}{u^\alpha}
\ge C(1+\eta)^{-\alpha}.
\]

Let \(\eta\downarrow0\). This proves (11). ∎

For \(q=9/5\), the theorem makes (10) equivalent to

\[
p_0(\beta)=s_*+\frac{5A}{9}\beta^{-9/5}
+o(\beta^{-9/5}).
\tag{14}
\]

The canonical maximizing energy scale is

\[
u_\beta\sim \frac95K\beta^{-14/5}=A\beta^{-14/5}.
\]

In particular, entropy concavity need not be postulated merely to obtain this leading asymptotic equivalence. General inversion of the entire pressure to the entire entropy would still fail, as the example above shows.

## Energy-limit requirement

Equations (4), (7), and (10) are not by themselves a proof of the full proposition. Pressure limits identify energy limits only at differentiability points, as proved in the [pressure derivative criterion](pressure-limit.md#derivative-criterion). The original statement requires every sufficiently low fixed positive temperature, with all sufficiently small positive masses.

One sufficient spectral addition is uniqueness of the maximizing energy density in (5), for each required \((m,\beta)\), and uniqueness after right regularization in (7), for every required \(\beta\). Specifically, set \(\widehat s_0(u)=\lim_{v\downarrow u,\,v>u}s_0(v)\), including at \(u=0\), and require the maximizer of \(\widehat s_0(u)-\beta u\) to be unique. This regularization is necessary for the criterion: uniqueness among attained maximizers of a non-upper-semicontinuous raw entropy would overlook a different energy approached by near-maximizers. The fixed-mass \(s_m\) is already right-continuous. Equation (2), or (8) after mass removal, makes maximizers lie in a compact interval at fixed \(\beta>\beta_*\). A unique maximizer of the upper-semicontinuous function then gives differentiability of the supremum with derivative equal to minus that energy density: this follows by testing neighboring pressures on a maximizer and extracting a convergent maximizing subsequence for the reverse inequality. The convex derivative criterion passes the successive energy limits.

Alternatively, differentiability of \(p_m\) and \(p_0\) can be proved directly without an entropy-maximizer theorem. The asymptotic (14) controls the leading size of every pressure subgradient, but does not rule out isolated or accumulating finite-temperature corners. It therefore does not alone establish the requested energy limits at every temperature.

Under the pressure identifications and these differentiability conditions, the convex secant argument in the pressure note yields

\[
e(t)\sim A t^{14/5}.
\]

There has been no shift of the energy zero. The entropy hypothesis (10) demands states down to vanishing planar energy density. A surviving positive planar ground-energy density would instead create a threshold and a term linear in \(-\beta\), invalidating (10) and (14).

## Remaining estimate

The route reduces the target to three concrete spectral tasks: prove the full-rank entropy limit at fixed mass, prove finite ordered regulator removal, and establish (10) with its exact coefficient, together with the all-temperature uniqueness or differentiability needed for energy convergence. High-energy tails at fixed mass are already controlled by (3). The original [singlet trial construction](gibbs-trial.md#exponential-singlet-count) establishes at least \(\exp[(7/4-o(1))N^2]\) eigenstates below \((N^2-1)(27/4+9m^2/8)\).

The newer [fermion dressing construction](smooth-multiplicity.md#explicit-small-energy-bound) supplies exponentially many actual singlet eigenstates at every positive energy density for sufficiently small mass. Explicitly, for \(0<u\le e^{-2}\) and \(0<m<u/[512\log(1/u)]\), its full-rank lower entropy envelope is at least \((7/16384)u^{3/2}/\log(1/u)\). This removes the previous positive-threshold obstruction.

The independently reviewed [multi-block construction](multi-block-entropy.md) strengthens the ordered lower envelopes to

\[
\begin{aligned}
\liminf_{m\downarrow0}\liminf_{N\to\infty}S_{N,m}(u)
&\ge\frac7{4[1+(27/(4u))^{3/4}]},\\
\liminf_{m\downarrow0}\liminf_{N\to\infty}p_{N,m}(\beta)
&\ge\frac7{16[1+(36\beta/7)^3]}.
\end{aligned}
\]

It preserves the product of internal fermion-singlet dimensions through an exact isometry and bounds the entire trial-subspace compression uniformly. Each finite partition is fixed before taking rank to infinity; its optimization is performed only after establishing those bounds. These \(u^{3/4}\) and \(\beta^{-3}\) lower estimates remain weaker than the target rates. They supply neither the sharp \(u^{9/14}\) entropy in (10), a matching upper bound, nor full-sequence entropy convergence. They do show that a finite ordered BFSS pressure, if it exists, is strictly positive at every positive temperature; the vanishing pressure density of the auxiliary Cartan model cannot be the entire answer.

This note is a direct mathematical deduction from the regulated operator estimates and elementary variational inequalities. The entropy-pressure equivalence was independently re-derived by a subagent, including the fact that monotonicity suffices for its converse. It uses no assertion that the matrix-model equation of state has already been proved.
