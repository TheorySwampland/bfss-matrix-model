# Temperature ratio

Status: proved auxiliary reduction for the exact observable, conditional on explicitly stated trace-ratio estimates. The BFSS estimates themselves are not proved. This note does not establish or refute the proposition. It improves the formulation of the thermal target by allowing an infrared-divergent, temperature-independent pressure constant, without subtracting any energy from the Hamiltonian.

The predecessor [pressure analysis](../../bfss-low-temperature-energy/work/pressure-limit.md) establishes uniform fixed-mass pressure bounds and convex compactness. Its [relative heat analysis](../../bfss-low-temperature-energy/work/relative-heat-control.md) already distinguishes heat ratios from absolute heat traces. The new points here are the signed mass-response criterion, uniqueness modulo a constant from one fixed temperature ratio, and a one-ratio formulation of the exact coefficient.

## Exact quantity

For the Hamiltonian and all-singlet trace in the [problem](../input/21-bfss-low-temperature-energy.md), write

\[
p_{N,m}(\beta)=N^{-2}\log Z_{N,m}(\beta),\qquad
u_{N,m}(\beta)=E_{N,m}(1/\beta)=-p'_{N,m}(\beta).
\]

The finite-mass operator is nonnegative, and therefore

\[
u_{N,m}\ge0,\qquad
u'_{N,m}=-N^{-2}\operatorname{Var}(H_{N,m})\le0.
\tag{1}
\]

Fix a reference inverse temperature \(\beta_*\). The anchored pressure and the ratio at a fixed \(r>1\) are

\[
\begin{aligned}
q_{N,m}(\beta)&=p_{N,m}(\beta)-p_{N,m}(\beta_*),\\
D_{N,m}^{(r)}(\beta)&=p_{N,m}(\beta)-p_{N,m}(r\beta)
=\int_\beta^{r\beta}u_{N,m}(b)\,db\ge0.
\end{aligned}
\tag{2}
\]

The subtraction in \(q\) is independent of the variable \(\beta\), and \(-q'=u\) is exactly the original, unsubtracted energy. An additive shift of the Hamiltonian by \(N^2c\), in contrast, changes \(q\) by \(-c(\beta-\beta_*)\) and is detected by (2).

Monotonicity in (1) gives two useful exact bounds:

\[
\frac{D_{N,m}^{(r)}(\beta)}{(r-1)\beta}
\le u_{N,m}(\beta)
\le\frac{D_{N,m}^{(r)}(\beta/r)}{(1-r^{-1})\beta}.
\tag{3}
\]

Thus a rank- and mass-uniform bound on a pair of such ratios gives local energy bounds even if the individual pressures diverge. The coefficients from (3) alone are not sharp enough to identify the black-D0 coefficient at a fixed \(r\); the telescoping argument below recovers the exact coefficient.

## Signed mass response

Set \(s=m^2\), \(W_N=N\sum_I\operatorname{Tr}X_I^2/2\), and

\[
\mathcal R_{N,s}(\beta)=N^{-2}\langle W_N\rangle_{\beta,\sqrt s}.
\]

At every finite \(N\) and positive \(s,\beta\), form perturbation and cyclicity of the heat trace give

\[
\begin{aligned}
\partial_s p_{N,\sqrt s}(\beta)&=-\beta\mathcal R_{N,s}(\beta),\\
\partial_s q_{N,\sqrt s}(\beta)
&=-\bigl[\beta\mathcal R_{N,s}(\beta)-\beta_*\mathcal R_{N,s}(\beta_*)\bigr],\\
\partial_s u_{N,\sqrt s}(\beta)
&=\partial_\beta[\beta\mathcal R_{N,s}(\beta)]
=\mathcal R_{N,s}(\beta)-\frac\beta{N^2}\operatorname{Cov}_{\beta,s}(H_{N,\sqrt s},W_N).
\end{aligned}
\tag{4}
\]

Here the covariance with \(H\) is the real diagonal thermal expression \(\langle HW\rangle-\langle H\rangle\langle W\rangle\); cyclicity makes it equal to the corresponding Duhamel covariance. There is no assertion that its sign is fixed. On a compact positive-mass interval, \(0\le W_N\le H_{N,\sqrt s}/s\) as forms, and the heat traces with higher energy moments are finite, which justifies these derivatives and their mixed version.

For a compact inverse-temperature interval \(I\) containing \(\beta_*\), a concrete sufficient estimate is

\[
\left|\beta\mathcal R_{N,s}(\beta)-\beta_*\mathcal R_{N,s}(\beta_*)\right|
\le F_I(s)+\frac{a_{N,I}}s,
\quad
F_I\in L^1((0,s_*)),\quad a_{N,I}\longrightarrow0.
\tag{5}
\]

The estimate must hold uniformly in \(\beta\in I\), \(0<s<s_*\), and \(N\). Integration at two fixed positive masses gives

\[
|q_{N,\sqrt{s_1}}(\beta)-q_{N,\sqrt{s_2}}(\beta)|
\le\int_{s_1}^{s_2}F_I(s)\,ds+a_{N,I}\log(s_2/s_1),
\quad s_1<s_2.
\tag{6}
\]

If the anchored full-rank limits exist at each fixed mass, take \(N\to\infty\) first. The last term vanishes, proving locally uniform, finite removal of the mass from \(q_m\), with the modulus supplied by the integral. Convexity then passes energies at differentiability points of the limiting \(q_0\). The bound (5) has not been established for BFSS.

The distinction from an absolute radius bound is substantive: the \(s^{-1}\) divergence may have a nonzero planar coefficient if it is independent of temperature after multiplication by \(\beta\). Bounding the two positive terms in (5) separately would discard precisely this possible cancellation.

### Solvable illustration

Take \(d_N\) independent harmonic oscillators with kinetic mass one, frequency \(m\), no zero-point subtraction, and \(d_N/N^2\to c>0\). This is an illustration, not a BFSS comparison. Exact formulas give

\[
\begin{aligned}
p_m(\beta)&=-c\log[2\sinh(\beta m/2)]\longrightarrow+\infty,\\
q_m(\beta)&\longrightarrow-c\log(\beta/\beta_*),\\
u_m(\beta)&=\frac{cm}{2}\coth(\beta m/2)\longrightarrow\frac c\beta,\\
\beta\mathcal R_s(\beta)
&=\frac{c\beta}{4\sqrt s}\coth(\beta\sqrt s/2)
=\frac c{2s}+\frac{c\beta^2}{24}+O_I(s).
\end{aligned}
\tag{7}
\]

The nonintegrable radius term cancels in (5), so energy removal is finite even though pressure removal is infinite. Moreover the regulator energy itself tends to \(c/(2\beta)\); an argument that requires it to vanish would impose a stronger condition than energy convergence. This example proves only the logical distinction. It does not assert a planar oscillator density or a residual regulator energy in BFSS.

## One ratio determines pressure modulo a constant

**Theorem 1 (fixed mass).** Fix \(m>0\), \(r>1\), and \(b_0>0\). Suppose the full-sequence limits

\[
D_m^{(r)}(\beta)=\lim_{N\to\infty}D_{N,m}^{(r)}(\beta)
\tag{8}
\]

exist finitely for every \(\beta>b_0\). Then \(q_{N,m}\), anchored at any \(\beta_*>b_0\), converges locally uniformly on \((b_0,\infty)\) to a unique finite convex decreasing function \(q_m\). At every differentiability point of \(q_m\), the original full-sequence energy limit exists and equals \(-q_m'\). The theorem does not assert differentiability everywhere.

**Proof.** The established fixed-mass pressure bounds give locally uniform subsequential compactness of \(p_{N,m}\). Let

\[
g_{N,m}=N^{-2}\inf\sigma(H_{N,m}).
\]

These numbers are uniformly bounded and nonnegative by the singlet Gaussian trial state. Along any pressure-convergent subsequence, pass to a further subsequence on which \(g_{N,m}\to g\). For a fixed \(b>b_0\) and every \(\beta\ge b\), the ground-state term and the spectral lower bound imply

\[
-\beta g_{N,m}\le p_{N,m}(\beta)
\le p_{N,m}(b)-(\beta-b)g_{N,m}.
\tag{9}
\]

Consequently a limiting pressure \(p\) obeys \(0\le p(\beta)+\beta g\le p(b)+bg\). The function \(p(\beta)+\beta g\) is nonincreasing: the same property holds before taking the limit, since the thermal energy is at least the ground energy. Hence

\[
p(\beta)=-g\beta+s_p+o(1),\qquad \beta\to\infty,
\quad s_p\in[0,\infty).
\tag{10}
\]

Consider two limiting pressures \(p,\widetilde p\). By (8), their difference \(f=p-\widetilde p\) satisfies \(f(r\beta)=f(\beta)\). Formula (10) first forces their ground slopes to agree: otherwise \(f(r^k\beta)\) would grow linearly with \(r^k\). The same formula then gives \(f(r^k\beta)\to s_p-s_{\widetilde p}\), so \(f\) is constant. All subsequential anchored pressures are therefore the same. Compactness proves full convergence. The convex secant inequalities pass derivatives at every differentiability point. ∎

The unanchored pressures could still have different constants \(s_p\). No proof that these constants agree is needed for the energy conclusion. The endpoint estimate (9) is essential to this proof; the functional equation \(f(r\beta)=f(\beta)\) by itself permits nonconstant functions periodic in \(\log\beta\).

## Mass removal from one ratio

**Theorem 2.** Choose the anchor \(\beta_*>rb_0\). Suppose the anchored limits in Theorem 1 exist for all sufficiently small positive masses on \((b_0,\infty)\), and that

\[
D_m^{(r)}(\beta)\longrightarrow D_0^{(r)}(\beta)\in\mathbb R
\quad(m\downarrow0)
\tag{11}
\]

for every \(\beta>b_0\). Assume also that, for every sufficiently large \(\beta\),

\[
\sum_{k=0}^{\infty}D_0^{(r)}(r^k\beta)<\infty.
\tag{12}
\]

Then the anchored pressures converge locally uniformly to a unique finite convex decreasing \(q_0\) on \((rb_0,\infty)\). At every point where the fixed-mass rank energy limits exist and \(q_0\) is differentiable, their mass limit exists and is \(-q_0'\).

**Proof.** On every compact subinterval of \((rb_0,\infty)\), the upper bound in (3), first passed to convex subgradients of \(q_m\), is uniformly bounded as \(m\downarrow0\). A bound at one point to the left controls all later slopes by convexity. Anchoring inside this domain therefore gives compactness of \(q_m\). Each subsequential limit \(q\) satisfies

\[
q(\beta)-q(r\beta)=D_0^{(r)}(\beta).
\tag{13}
\]

Telescoping along \(r^k\beta\) and (12) show that \(q(r^k\beta)\) has a finite limit. Since \(q\) is nonincreasing, its full limit \(q(\infty)\) is finite. Two possible limits differ by a function invariant under \(\beta\mapsto r\beta\) and with a finite endpoint limit, so they differ only by a constant. The common anchor makes that constant zero. Convex secants give the claimed energy limit. ∎

Shrinking the low-temperature interval from \(\beta>b_0\) to \(\beta>rb_0\) is permitted by the problem's existential \(t_0\). If the available mass range depends on temperature, these statements can instead be imposed on each compact inverse-temperature interval with a common positive mass range there. Mere pointwise choices of \(m_0(t)\) do not automatically supply that local uniformity; it is an explicit sufficient hypothesis, not a consequence of the problem statement.

## Exact coefficient from a single ratio

Write

\[
A=\frac9{14}4^{13/5}15^{2/5}\left(\frac\pi7\right)^{14/5},
\qquad \gamma=\frac95,\qquad K=\frac A\gamma=\frac{5A}{9}.
\]

For any one fixed \(r>1\), the sufficient asymptotic target for (11) is

\[
D_0^{(r)}(\beta)
=K(1-r^{-\gamma})\beta^{-\gamma}+o(\beta^{-\gamma}).
\tag{14}
\]

This implies (12). Telescoping (13) to infinity gives

\[
q_0(\beta)-q_0(\infty)
=\sum_{k=0}^{\infty}D_0^{(r)}(r^k\beta)
=K\beta^{-\gamma}+o(\beta^{-\gamma}).
\tag{15}
\]

For the error, the definition of little-o supplies a uniform bound \(\varepsilon(\beta)(r^k\beta)^{-\gamma}\) for all \(k\ge0\), where \(\varepsilon(\beta)\to0\). The geometric sum bounds the total error by \(\varepsilon(\beta)\beta^{-\gamma}/(1-r^{-\gamma})\).

Finally, for any convex subgradient \(v(\beta)\in\partial q_0(\beta)\), secants at \((1-h)\beta,\beta,(1+h)\beta\), followed by \(\beta\to\infty\) and then \(h\downarrow0\), give

\[
-v(\beta)\sim\gamma K\beta^{-\gamma-1}
=A\beta^{-14/5}.
\tag{16}
\]

This controls the leading coefficient of every limiting thermal slope, including at possible corners. It does not remove such corners or guarantee the full energy limit at a fixed corner. Thus the original requirement at every sufficiently low temperature still requires a proof of energy convergence there, for example differentiability of \(q_m\) and \(q_0\) throughout the required range.

Conversely, if the ordered energy limits exist, are locally bounded so that the ratios pass to integrals, and obey \(e(1/\beta)\sim A\beta^{-14/5}\), integration from \(\beta\) to \(r\beta\) gives (14). The exact ratio coefficient at \(r=2\) is therefore

\[
\frac{5A}{9}(1-2^{-9/5}),
\]

not \(A\), and a ratio estimate only up to unspecified constant factors cannot identify the desired value.

## Research consequence

A sufficient research route can target three concrete objects: a full-rank limit of one fixed temperature ratio, its ordered mass-removal limit with (14), and pointwise control of the possible thermal corners. Alternatively, (5) controls the mass-removal step directly and uses the temperature cancellation in the radius response. These targets retain the original Hamiltonian, all singlets, positive scalar mass, absence of energy subtraction, and rank-before-mass order.

No BFSS bound proving (5), (8), (11), or (14) has been obtained in this note. The reductions do not turn a free-energy conjecture into an established energy law; they isolate estimates that are sufficient while avoiding an unnecessary demand for a finite unanchored pressure.
