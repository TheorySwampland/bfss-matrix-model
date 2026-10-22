# Thermal bound and spectral criterion

This note uses the exact scalar-regulated ordinary singlet trace in the [problem](../input/21-bfss-low-temperature-energy.md). Its new result is an unconditional consequence of the accepted positive-eigenvalue theorem. It also carries forward the old unit's conditional spectral-counting criterion, with a direct concentration formulation. Neither establishes the planar thermal limit. The [entry](../ENTRY.md), [input authority](../input/README.md), and problem were read in full. The Markdown style skill was applied.

## Confined rotation sector

The accepted source is OpenAI, *Positive eigenvalues of the relative SU(2) BFSS Hamiltonian*, 2026-10-05, repository commit `1581d4c`, [Proposition “Confinement in a rotation sector”](../input/openai/positive-eigenvalues/positive-eigenvalues-relative-su2-bfss.tex). Use its constants \(C,M\), and fix an integer \(k\ge0\) such that

\[
c=\frac{k+9}{3}-C>0.
\tag{1}
\]

Let \(P_>\) project onto the complete direct sum of physical \(\operatorname{Spin}(9)\) isotypic spaces with \(\lambda_2>k+M\). This includes all multiplicities in all these sectors, not only a selected sequence of the positive eigenvectors supplied by the theorem.

The source proves, in its coupling-one coordinate \(y\), the inequality

\[
H^{\rm ref}\big|_{\lambda}\ge -\tfrac14\Delta_y+c|y|
\qquad(\lambda_2>k+M).
\tag{2}
\]

Both the reference Hamiltonian and the comparison operator commute with the full rotation action. Their closed forms therefore decompose orthogonally over rotation isotypes. Summing (2) on finite sums of isotypes, and then taking the form limit, gives the same inequality on the entire range of \(P_>\). In particular, the argument does not require summing a separate heat bound once for each representation.

For the prescribed \(N=2\) Hamiltonian, the coordinate change is \(x=2^{-1/3}y\) and \(H_2=2^{-1/3}H^{\rm ref}\) under the corresponding unitary map. Thus (2) becomes

\[
H_{2,m}\big|_{\operatorname{ran}P_>}
\ge -\tfrac18\Delta_x+c|x|
\qquad(m\ge0).
\tag{3}
\]

Here the positive mass term was retained on the left and merely dropped on the right. The scalar mass commutes with \(P_>\).

**Proposition.** For every \(\beta>0\), the entire confined rotation sector has the mass-independent heat bound

\[
\begin{aligned}
Z_>(\beta,m)
&:=\operatorname{Tr}_{\rm singlet}
\left(P_>e^{-\beta H_{2,m}}\right)\\
&\le K_c\,\beta^{-81/2},\\
K_c
&=2^{24}(\pi/2)^{-27/2}
|S^{26}|\,\Gamma(27)c^{-27}.
\end{aligned}
\tag{4}
\]

The inequality also holds at zero mass for the restricted Hamiltonian. Consequently the full direct sum has compact resolvent, and its counting function satisfies

\[
\operatorname{Tr}\left(P_>\mathbf1_{[0,E]}(H_{2,m})\right)
\le K_c\left(\frac{eE}{81/2}\right)^{81/2}
\qquad(E>0),
\tag{5}
\]

uniformly for \(m\ge0\). The exponent in this estimate is not claimed sharp.

**Proof.** Min–max applied to (3) bounds the restricted trace by that of the comparison operator on the same subspace; enlarging to \(L^2(\mathbb R^{27})\otimes\mathbb C^{2^{24}}\) increases the trace. For \(A=-a\Delta+c|x|\), the scalar heat bound is

\[
\operatorname{Tr}e^{-\beta A}
\le(4\pi a\beta)^{-27/2}
\int_{\mathbb R^{27}}e^{-\beta c|x|}\,dx.
\tag{6}
\]

For completeness, in the Brownian-bridge heat formula, convexity of the scalar exponential bounds the bridge factor by

\[
\exp\left[-c\int_0^\beta|x+B_s|\,ds\right]
\le\frac1\beta\int_0^\beta
e^{-\beta c|x+B_s|}\,ds.
\]

After integrating over \(x\), translation invariance removes every bridge displacement, giving (6). The radial integral is

\[
\int_{\mathbb R^{27}}e^{-\beta c|x|}\,dx
=|S^{26}|\Gamma(27)(\beta c)^{-27}.
\]

Set \(a=1/8\) and include the fermion dimension to prove (4). Finally, \(\mathbf1_{[0,E]}(H)\le e^{\beta E}e^{-\beta H}\) in spectral calculus; optimize \(e^{\beta E}\beta^{-81/2}\) at \(\beta=(81/2)/E\). This proves (5). No exponential operator-monotonicity assertion is needed.

### Canonical weight after fixed-rank mass removal

The old unit's [fixed-rank Cartan lower theorem](../../bfss-low-temperature-energy/work/fixed-rank-cartesian-infrared.md) gives, at \(N=2\) with the physical mass used here,

\[
\liminf_{m\downarrow0}m^9Z_{2,m}(\beta)
\ge128\beta^{-9}.
\tag{7}
\]

Only this lower bound is needed, not the stronger complete rank-two trace asymptotic. Combining (4) and (7) gives

\[
\limsup_{m\downarrow0}m^{-9}
\frac{Z_>(\beta,m)}{Z_{2,m}(\beta)}
\le\frac{K_c}{128}\beta^{-63/2}.
\tag{8}
\]

There is also an energy-numerator estimate. Since \(H_{2,m}\ge0\), spectral calculus gives

\[
\operatorname{Tr}\left(P_>H_{2,m}e^{-\beta H_{2,m}}\right)
\le\frac2{e\beta} Z_>(\beta/2,m).
\tag{9}
\]

The contribution of these sectors to the normalized \(N=2\) canonical energy therefore tends to zero at rate \(O_\beta(m^9)\). The same is true of their total Gibbs probability. This treats an infinite direct sum containing the normalizable positive eigenstates constructed in the accepted paper. It is stronger than the statement that any fixed finite collection of eigenstates has vanishing probability.

The confined-sector trace itself has a finite limit. Compactly supported sector cores and min–max imply that every ordered eigenvalue of the restricted \(H_{2,m}\) decreases to the corresponding eigenvalue of the restricted \(H_2\). The same argument is recorded for individual isotypes in the [normalization note](normalization.md); compactness from (3) lets it apply to their whole direct sum. Dominated convergence, using (4) at \(\beta\) and \(\beta/2\), then proves

\[
\begin{aligned}
Z_>(\beta,m)&\longrightarrow Z_>(\beta,0),\\
\operatorname{Tr}(P_>H_{2,m}e^{-\beta H_{2,m}})
&\longrightarrow \operatorname{Tr}(P_>H_2e^{-\beta H_2}).
\end{aligned}
\tag{9a}
\]

For the first limit, termwise domination is \(e^{-\beta E_j(m)}\le e^{-\beta E_j(0)}\). For the energy trace use \(E_j(m)e^{-\beta E_j(m)}\le[2/(e\beta)]e^{-\beta E_j(0)/2}\). Thus the limits involve the full infinite sector, not only finitely many eigenvalues. If the old unit's stronger [complete rank-two asymptotic](../../bfss-low-temperature-energy/work/relative-spectral-bound.md), \(m^9Z_{2,m}(\beta)\to128\beta^{-9}\), is also used, (8) sharpens to the exact subleading weight

\[
\lim_{m\downarrow0}m^{-9}
\frac{Z_>(\beta,m)}{Z_{2,m}(\beta)}
=\frac{\beta^9}{128}Z_>(\beta,0).
\tag{9b}
\]

Likewise, the confined-sector contribution to the normalized energy, divided by \(m^9\), converges to \(\beta^9\operatorname{Tr}(P_>H_2e^{-\beta H_2})/512\). This latter use of the full old rank-two theorem is logically separate from the new uniform bound (4) and from the \(O(m^9)\) conclusion that only needs (7).

The estimate has fixed rank throughout. Its constants, dimension and angular threshold give no bound on the \(N\to\infty\) density of positive states. In particular, infinitely many normalizable excited states at \(N=2\) are compatible with continuum-dominated fixed-rank infrared thermodynamics and do not establish or refute the requested planar energy coefficient.

## Carried-forward spectral criterion

The old [spectral route](../../bfss-low-temperature-energy/work/spectral-route.md) already proves the fixed-mass Laplace principle, identifies the \(9/14\) entropy exponent, and gives the uniqueness condition for canonical energy. The following is a reformulation of that existing criterion, not a new BFSS theorem. The right-regularized counting formulation and direct concentration argument make explicit which full-sequence input would suffice.

Write \(n=N^2\), \(u=E/n\), and use the actual regulated counting function

\[
\mathcal N_{N,m}(u)
=\operatorname{Tr}_{\rm singlet}
\mathbf1_{[0,nu]}(H_{N,m}).
\tag{10}
\]

No vacuum-energy shift is made in this definition. The finite-mass oscillator comparison in the old [pressure estimate](../../bfss-low-temperature-energy/work/pressure-limit.md) supplies, for every fixed \(m,\beta>0\),

\[
\sup_N\frac1{N^2}\log Z_{N,m}(\beta)<\infty.
\tag{11}
\]

It also supplies a finite lower pressure bound from a singlet trial vector. These two bounds automatically control high-energy tails once \(m\) is fixed; a new independent spectral-tail hypothesis is unnecessary at this first stage.

Here is a concrete sufficient spectral condition. Suppose, at a fixed \(m>0\), there is an extended-real, nondecreasing, upper-semicontinuous function \(s_m:[0,\infty)\to[-\infty,\infty)\) such that the following local counting limits agree at every \(u\ge0\):

\[
\begin{aligned}
s_m(u)
&=\lim_{\delta\downarrow0}\limsup_{N\to\infty}
\frac1{N^2}\log\mathcal N_{N,m}(u+\delta)\\
&=\lim_{\delta\downarrow0}\liminf_{N\to\infty}
\frac1{N^2}\log\mathcal N_{N,m}(u+\delta).
\end{aligned}
\tag{12}
\]

Take \(\log0=-\infty\). The right regularization allows the limiting ground-energy density to be approached from above without demanding that a finite-rank eigenvalue sit exactly at its limiting endpoint.

Then (11), finite energy grids and (12) imply the full-sequence Laplace principle

\[
\lim_{N\to\infty}\frac1{N^2}\log Z_{N,m}(\beta)
=\sup_{u\ge0}\{s_m(u)-\beta u\}.
\tag{13}
\]

If the maximizer \(u_m(\beta)\) on the right is unique, the full-sequence canonical energy converges:

\[
\lim_{N\to\infty}E_{N,m}(1/\beta)=u_m(\beta).
\tag{14}
\]

In particular this criterion avoids assuming differentiability of an already constructed pressure. Uniqueness of the spectral variational maximizer is a direct replacement. It is still a genuine missing hypothesis for BFSS.

**Reason for (13)–(14).** The lower bound \(Z_{N,m}(\beta)\ge e^{-\beta nu}\mathcal N_{N,m}(u)\) and the right limits in (12) give the lower Laplace bound. On \([0,L]\), partition into intervals of width \(\delta\); each weighted interval count is bounded by \(e^{-\beta n u_j}\mathcal N_{N,m}(u_j+\delta)\). There are finitely many intervals, so their logarithmic sum has the same leading exponent as the largest term. Upper semicontinuity and monotonicity of \(s_m\) allow \(\delta\downarrow0\). For the remaining tail,

\[
\operatorname{Tr}\left(\mathbf1_{\{H_{N,m}\ge nL\}}
e^{-\beta H_{N,m}}\right)
\le e^{-\beta nL/2}Z_{N,m}(\beta/2).
\tag{15}
\]

Equation (11) makes this negligible as \(L\to\infty\). The same argument with \(H_{N,m}/n\) inserted controls the first moment. If the maximizer is unique, upper semicontinuity on a sufficiently large compact interval gives a strictly smaller exponent outside every neighborhood of \(u_m(\beta)\). The normalized Gibbs spectral measure therefore concentrates there and its first moment converges, proving (14).

### Required low-energy exponent

Let \(A\) denote the coefficient in the problem and set

\[
\alpha=\frac9{14},\qquad
b=\frac{14}{9}A^{5/14}.
\tag{16}
\]

If a finite mass-removed counting entropy \(s_0\) is obtained with sufficient tail and convergence control, the needed local law is

\[
s_0(u)=s_*+b u^{9/14}+o(u^{9/14}),
\qquad u\downarrow0.
\tag{17}
\]

Indeed, maximizing \(b u^\alpha-\beta u\) gives

\[
u_*(\beta)=(\alpha b/\beta)^{1/(1-\alpha)}
=A\beta^{-14/5},
\tag{18}
\]

and the maximum equals

\[
\frac59A\beta^{-9/5}.
\tag{19}
\]

The constant \(s_*\) is a possible planar residual entropy. It contributes no canonical energy; no finite-rank ground-state degeneracy claim determines it. In particular the accepted unique finite-\(N\) threshold state does not imply \(s_*=0\).

A useful quantitative distinction is that (17) alone is only a local counting statement. To identify the actual canonical saddle, one must also exclude a remote competing spectral band with larger \(s_0(u)-\beta u\). A finite exponential bound at one warmer inverse temperature, uniform through mass removal, would do this: it gives a uniform affine upper envelope for \(s_0\), after which large \(\beta\) suppresses every fixed \(u\ge u_0>0\). The root analysis treats this separate temperature-ratio problem.

If both local upper and lower versions of (17) are available, their error at the saddle scale must be \(o(\beta^{-9/5})\). For any fixed \(\varepsilon>0\), the function \(v^\alpha-\alpha v\) has a strict maximum at \(v=1\); hence these error bounds give a positive exponent gap of order \(N^2\beta^{-9/5}\) outside \(u/u_*\in(1-\varepsilon,1+\varepsilon)\). This would establish the coefficient directly by spectral concentration. The fixed-\(m\) uniqueness required in (14), regulator passage, and the counting law (17) remain unproved for the BFSS operator.

## Status

The unconditional new conclusion is the mass-independent heat bound for the entire high-\(\lambda_2\) SU(2) sector and its \(O_\beta(m^9)\) canonical disappearance when the mass is removed at fixed rank. The accepted positive-eigenvalue theorem is used under its stated hypotheses, not reproved. The spectral criterion isolates a different missing input for the original task: an \(N^2\)-scale low-energy counting entropy, with coefficient \(b\) in (16) and a unique canonical maximizer at every required positive mass and temperature. The finite-rank input supplies none of those uniform estimates.
