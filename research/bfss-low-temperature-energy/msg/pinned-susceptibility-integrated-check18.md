# Integrated pinned susceptibility check

Status: complete.

The complete [entry](../ENTRY.md), [problem](../input/problem.md), [susceptibility task](pinned-susceptibility-task18.md), [Yukawa deletion result](pinned-cross-operator-response18.md), and [fluctuation input](pinned-yukawa-fluctuation-subcheck18.md) were read. The result is a uniform integrated \(O(c^2d)\) relative-entropy remainder, a corresponding exceptional-parameter bound, and a summable-remainder theorem for a single common coefficient along a square-summable rank chain. They apply to the actual full physical pinned Gibbs families with the original actual Gaussian label law fixed at coupling \(1\). They do not give the same estimate at the prescribed coefficient \(1\).

## Compact coefficient control

Fix \(m,\kappa>0\), \(\beta\in I=[\beta_-,\beta_+]\Subset(0,\infty)\), \(N>n\ge2\), \(d=N^2-1\), and \(d_n=n^2-1\). Use the actual physical coupling-\(1\) Gaussian ensemble \(p_j,\rho_j\), with fixed centers \(C_j\), pins \(U_j=\kappa N^2\|Q-C_j\|_F^2\), and either completed resolution \(\epsilon=1/N\) or \(\epsilon=1/n\). The arguments below also apply at another resolution when its actual mean \(E+e_\epsilon+\overline U\) is \(O(d)\).

Throughout the coefficient variation the probabilities \(p_j\), centers \(C_j\), and original branches \(\rho_j\) are fixed. Define
\[
H_{j,\lambda}=T+V+M+\lambda F+U_j,\qquad
f_j(\lambda)=\log\operatorname{Tr}_{\rm phys}e^{-\beta H_{j,\lambda}},
\qquad
\Gamma_{j,\lambda}=e^{-\beta H_{j,\lambda}-f_j(\lambda)}.
\tag{1}
\]
All fermions and the complete rank-\(N\) Gauss constraint remain.

Let \(L\ge1\) be a fixed compact-coefficient bound. The CAR and Young inequalities give, for \(|\lambda|\le L\),
\[
H_{j,\lambda}\ge T+V+\frac12M+U_j-B_L,
\qquad B_L:=\frac{32L^2d}{m^2}.
\tag{2}
\]
This extends the argument beyond \(|\lambda|\le1\), where physical positivity \(H_{j,\lambda}\ge M+U_j\) is unavailable. Define
\[
C_{Z,L}=8\log2+\frac{16\beta_+L^2}{m^2}
+9\left[-\log\left(2\sinh\frac{\beta_-m}{4\sqrt2}\right)\right]_+.
\tag{3}
\]
The ambient oscillator comparison and pin min–max imply
\[
f_j(\lambda;\beta/2)\le C_{Z,L}d.
\]
Use the fixed actual branch as a Gibbs trial at coefficient \(\lambda\). With
\[
E_j^{\rm pin}:=\langle H_{j,1}\rangle_{\rho_j},\qquad
Y_j:=\langle|F|\rangle_{\rho_j},\qquad
V_{j,L}:=E_j^{\rm pin}+(L+1)Y_j\ge0,
\]
one has \(f_j(\lambda;\beta)\ge-\beta V_{j,L}\). Temperature convexity therefore gives
\[
\left\langle T+V+\frac12M+U_j\right\rangle_{\Gamma_{j,\lambda}}
\le\langle H_{j,\lambda}\rangle_{\Gamma_{j,\lambda}}+B_L
\le A_{j,L}:=\frac{2C_{Z,L}d}{\beta}+2V_{j,L}+B_L.
\tag{4}
\]
No positivity of \(H_{j,\lambda}\) itself was used.

The envelope is summable under the fixed actual labels:
\[
\begin{aligned}
A_L:=\sum_jp_jA_{j,L}
&=\frac{2C_{Z,L}d}{\beta}
+2\left[E+e_\epsilon+\overline U+(L+1)\langle|F|\rangle_\rho\right]
+\frac{32L^2d}{m^2}\\
&=O_{m,I,\kappa,L}(d).
\end{aligned}
\tag{5}
\]
Here \(\sum_jp_jY_j=\langle|F|\rangle_\rho\) uses the original multiplication-moment identity. The actual bounds make both specified resolutions admissible.

The original CAR estimate also gives the pointwise bounds
\[
|F|\le\frac12M+\frac{32d}{m^2},\qquad
F^2\le32NdR^2=\frac{64d}{m^2}M.
\]
Consequently (4) implies, uniformly for \(|\lambda|\le L\),
\[
\langle|F|\rangle_{\Gamma_{j,\lambda}}
\le A_{j,L}+\frac{32d}{m^2},\qquad
\langle F^2\rangle_{\Gamma_{j,\lambda}}
\le\frac{128d}{m^2}A_{j,L}.
\tag{6}
\]

## Countable pressure and derivative

The completed common-form-domain and Duhamel argument applies at each fixed rank and on every finite coefficient compact set. The linear Yukawa perturbation is infinitesimally form bounded by the mass term, and (2) supplies local uniform heat-trace control. Thus
\[
f_j'(\lambda)=-\beta\langle F\rangle_{\Gamma_{j,\lambda}},\qquad
f_j''(\lambda)=\beta^2\operatorname{Cov}_{{\rm KM},\Gamma_{j,\lambda}}(F,F)\ge0.
\tag{7}
\]
For clarity, the use of this fixed-rank differentiability does not assert a rank-uniform susceptibility bound of order \(d\).

The logarithms themselves have a compact-uniform summable absolute envelope. Their lower bound is \(-\beta V_{j,L}\); an upper bound follows from the ambient oscillator trace at \(\beta\), or from (2) and the trace at \(\beta/2\). Equations (6) give compact-uniform summable envelopes for both derivatives, since
\[
0\le f_j''(\lambda)\le\beta^2\langle F^2\rangle_{\Gamma_{j,\lambda}}.
\]
It follows by dominated differentiation that the actual weighted pressure
\[
\Phi(\lambda):=\sum_jp_jf_j(\lambda)
\tag{8}
\]
is finite and \(C^2\) on every coefficient compact set, with derivatives equal to the corresponding countable sums.

Define the dimensionless constants
\[
S_L:=\beta\left(\frac{A_L}{d}+\frac{32}{m^2}\right),
\qquad
K_L:=\frac{128\beta^2A_L}{m^2d}.
\tag{9}
\]
They are uniformly bounded at the fixed parameters. Equations (6)–(8) imply
\[
|\Phi'(\lambda)|\le S_Ld,\qquad
0\le\Phi''(\lambda)\le K_Ld^2.
\tag{10}
\]
Bosonic inversion makes every \(f_j\), hence \(\Phi\), even. Therefore \(0\le\Phi'(\lambda)\le S_Ld\) for \(0\le\lambda\le L\).

All relative entropies used next are finite before their weighted identities are subtracted. Each reference has finite energy and entropy by the heat trace at \(\beta/2\); (4) and (6) make the absolute Yukawa expectation and energy summable. Each \(\Gamma_{j,\lambda}\) has finite form energy for every other coefficient in the compact interval. The weighted log-partition differences and their first derivatives are absolutely summable by the preceding envelopes.

## Remainder and integral

For any \(c>0\) with \(\lambda,\lambda-c\in[-L,L]\), put
\[
\begin{aligned}
B_c(\lambda)
&:=\sum_jp_jD(\Gamma_{j,\lambda}\Vert\Gamma_{j,\lambda-c})\\
&=\Phi(\lambda-c)-\Phi(\lambda)+c\Phi'(\lambda)\\
&=\int_{\lambda-c}^{\lambda}(s-\lambda+c)\Phi''(s)\,ds.
\end{aligned}
\tag{11}
\]
For the actual fixed-cut deletion, \(c\le4/9\). This orientation is the one required by that deletion. The label law is \(p_j\) in both reference records, so \(B_c\) is also their exact recorded relative entropy. No coefficient-dependent partition law is silently substituted.

For a positive deletion interval, \(0\le\lambda-c\le\lambda\le L\), convexity and evenness give the pointwise bound
\[
\boxed{
0\le B_c(\lambda)\le
\min\left\{cS_Ld,\;\frac12c^2K_Ld^2\right\}.
}
\tag{12}
\]
The first term retains the known first-order scale; the second is the valid, weaker-rank \(F^2\) susceptibility estimate. At general signed endpoints, \(2cS_Ld\) replaces the first term.

The more useful bound is integrated. If \(a-c,b\in[-L,L]\), Fubini gives
\[
\begin{aligned}
\int_a^bB_c(\lambda)\,d\lambda
&=\int_0^c(c-u)
\left[\Phi'(b-u)-\Phi'(a-u)\right]du\\
&\le\frac{c^2}{2}
\left[\Phi'(b)-\Phi'(a-c)\right].
\end{aligned}
\tag{13}
\]
This exact endpoint variation is preferable to an unspecified pressure constant. It yields
\[
\boxed{
\int_a^bB_c(\lambda)\,d\lambda
\le\frac12S_Lc^2d
}
\tag{14}
\]
when \(0\le a-c<b\le L\), and \(S_Lc^2d\) for a general signed compact interval. In particular the integrated remainder is \(O(c^2N^2)\), with no assumption of pointwise upper susceptibility \(O(N^2)\).

For any \(t>0\), Markov's inequality gives the precise exceptional-parameter statement
\[
\left|\left\{\lambda\in[a,b]:
\frac{B_c(\lambda)}{d_n}>t\right\}\right|
\le\frac{S_L}{2t}\frac{c^2d}{d_n}
\tag{15}
\]
in the positive interval case. Lebesgue measure is intended. There is at least one \(\lambda\) in every such interval of length \(r>0\) with
\[
\frac{B_c(\lambda)}{d_n}
\le\frac{S_L}{2r}\frac{c^2d}{d_n}.
\tag{16}
\]
No selected parameter is identified with the prescribed value \(1\).

## Common coefficient along a rank chain

A substantive consequence uses a single coefficient for an entire countable rank comparison. Let \((N_\ell,n_\ell)\) be any countable sequence of admissible rank pairs, with the same fixed \(m,\beta,\kappa\), admissible resolution at each pair, and
\[
c_\ell=3\frac{(N_\ell-n_\ell)(n_\ell^2-1)}
{N_\ell(N_\ell^2-1)}.
\]
For each \(\ell\), the label law \(p_j^{(\ell)}\) is the original actual physical coupling-\(1\) law and stays fixed throughout the coefficient variation.

Choose once and for all a compact interval \(J=[a,b]\) containing \(1\) in its interior and satisfying \(a>4/9\); for example \(J=[3/4,5/4]\), with \(L=2\). The constant in (14) is uniform in \(\ell\). Let \(d_\ell=N_\ell^2-1\), \(d_{n_\ell}=n_\ell^2-1\), and
\[
a_\ell:=\frac{c_\ell^2d_\ell}{d_{n_\ell}}
=9\frac{n_\ell^2-1}{N_\ell^2-1}
\left(\frac{N_\ell-n_\ell}{N_\ell}\right)^2.
\tag{17}
\]
If \(\sum_\ell a_\ell<\infty\), nonnegativity and Tonelli prove
\[
\boxed{
\sum_\ell\frac{B^{(\ell)}_{c_\ell}(\lambda)}{d_{n_\ell}}
<\infty
\quad\text{for Lebesgue almost every single common }\lambda\in J.
}
\tag{18}
\]
This chooses one coefficient for the whole chain, not a different favorable coefficient at every rank.

More quantitatively, with \(T_M(\lambda)=\sum_{\ell\ge M}B^{(\ell)}_{c_\ell}(\lambda)/d_{n_\ell}\),
\[
\int_JT_M(\lambda)\,d\lambda
\le C_{m,I,\kappa,J}\sum_{\ell\ge M}a_\ell,
\qquad
|\{\lambda\in J:T_M(\lambda)>t\}|
\le\frac{C_{m,I,\kappa,J}}t\sum_{\ell\ge M}a_\ell.
\tag{19}
\]
Thus the tails converge to zero in \(L^1(J)\) and almost everywhere where the total sum is finite.

For adjacent ranks \(N_\ell=\ell+1\), \(n_\ell=\ell\), \(\ell\ge2\), the criterion is satisfied by \(\sum_\ell O(\ell^{-2})\). The known first-order normalized scale is instead exactly
\[
\frac{c_\ell d_\ell}{d_{n_\ell}}
=3\frac{N_\ell-n_\ell}{N_\ell},
\]
whose adjacent-rank sum diverges. Equations (18)–(19) therefore improve the relative-entropy component at almost every common coefficient. They do not sum the separate, necessary first-order free-energy changes.

## Return to the physical coefficient

The integrated theorem does not control \(B_c(1)\) by \(O(c^2d)\). The available pointwise estimate at \(1\) is (12). Fixed-rank continuity or analyticity cannot turn the integral into a bound at that specific point uniformly in rank.

There is a direct comparison that quantifies the limitation without using a false relative-entropy triangle inequality. For \(r>0\), \(0\le\lambda-1\le r\), and all endpoints in the chosen compact interval, the nonnegative kernels in (11) give
\[
\boxed{
B_c(1)\le B_{c+r}(\lambda).
}
\tag{20}
\]
Indeed \([1-c,1]\subset[\lambda-c-r,\lambda]\), and on the former interval
\[
s-\lambda+c+r=(s-1+c)+(r-\lambda+1)\ge s-1+c.
\]
The step length \(c+r\) in (20) need not correspond to a fixed-cut deletion; it is a legitimate Gibbs coefficient comparison.

Averaging (20) over \([1,1+r]\), and applying (13) to the enlarged step, gives
\[
B_c(1)\le
\frac{(c+r)^2}{2r}
\left[\Phi'(1+r)-\Phi'(1-c-r)\right].
\tag{21}
\]
For \(r=c\le4/9\), every endpoint lies in \([1/9,13/9]\), so \(L=2\) suffices. The positive-interval slope bound yields only \(O(cd)\). Optimizing the scalar \((c+r)^2/r\) over \(r>0\) gives \(r=c\), again the first-order scale. The existing direct bound \(B_c(1)\le cS_Ld\) is at least as good in constant.

For completeness, returning a selected coefficient \(\lambda=1+\delta\), \(0\le\delta\le r\), in either relative-entropy direction has the valid bounds
\[
\begin{aligned}
\sum_jp_jD(\Gamma_{j,1}\Vert\Gamma_{j,\lambda})
&=\Phi(\lambda)-\Phi(1)-\delta\Phi'(1),\\
\sum_jp_jD(\Gamma_{j,\lambda}\Vert\Gamma_{j,1})
&=\Phi(1)-\Phi(\lambda)+\delta\Phi'(\lambda),\\
0\le\text{each}&\le r\,[\Phi'(1+r)-\Phi'(1)]
\le rS_Ld.
\end{aligned}
\tag{22}
\]
They cannot be added to the selected deletion divergence by a relative-entropy triangle inequality. Equation (20) is a valid replacement comparison and shows exactly where the first-order scale reappears.

Similarly, (18) supplies favorable common coefficients arbitrarily close to \(1\), but neither their total chain sum nor its tails are bounded uniformly as that coefficient approaches \(1\). A shrinking interval of width \(r\) in (19) loses a factor \(1/r\) under averaging. Finite values at almost every nearby coefficient, or continuity of each finite-rank summand, therefore do not imply finiteness of the chain sum at \(1\).

## Scope

The derivation gives a real quantitative improvement after coefficient integration and along square-summable chains at almost every common coefficient. It gives explicit actual-label countable control on coefficient compacts beyond \(|\lambda|\le1\), and the only pointwise upper susceptibility obtained here is \(O(d^2)\). It supplies no rank-uniform \(O(d)\) susceptibility at the physical coefficient, no \(O(c^2d)\) deletion remainder at that specified coefficient, no summation of the first-order free-energy change, and no comparison to independent lower-rank thermal states. All constants remain at fixed positive mass and a compact positive inverse-temperature interval.

This is an independent derivation for the parent to check and integrate. No frozen or canonical source was edited.

## Decisive whole-message review

**PASS.** Lacia read the entire [authored target](pinned-susceptibility-integrated18.md), all 24 numbered equations and all unnumbered nearby-model, reverse-chain, and hypothetical pressure-extension paragraphs. No mathematical correction is required. This review concerns the current message, not promotion of a frozen theorem or completion of the original thermal problem.

### Compact family

Target (1)–(8) pass. The raw-center estimate in (2) correctly uses the sharper original label moment
\[
\epsilon^2\mathbb E|J|^2\le2C_Q+\frac{225}{2}\epsilon^2.
\]
The use of \(|F_j|\) rather than \(\langle|F|\rangle_{\rho_j}\) in the trial-energy envelope is valid because
\[
\langle H_{j,\lambda}\rangle_{\rho_j}
=E_j^{\rm pin}+(\lambda-1)F_j
\le E_j^{\rm pin}+(L+1)|F_j|.
\]
The latter has the required fixed-\(p_j\) summability.

The oscillator constant \(Z_L\) bounds both inverse temperatures \(\beta\) and \(\beta/2\): the negative energy shift is bounded by \(\beta_+C_Ld\), while the smallest oscillator argument occurs at \(\beta_-/2\). Temperature convexity and the physical form lower bound give \(a_j\) with exactly the coefficients shown. Reference energies and entropies are finite and have summable compact-uniform envelopes.

The actual pin fourth-radial moment has been established at every coefficient used, including \(|\lambda|>1\):
\[
\sum_jp_j\langle\|Q\|_F^2\rangle_{\Gamma_{j,\lambda}}
\le\frac{2\mathcal A_L}{\kappa N^2}+2c_2,
\qquad
\sum_jp_j\frac{\langle R^4\rangle_{\Gamma_{j,\lambda}}}{N^2}
\le\frac{18\mathcal A_L}{\kappa N^2}+18c_2.
\]
The second inequality follows from \(R^2=N\operatorname{tr}Q\) and \((\operatorname{tr}Q)^2\le9\|Q\|_F^2\). Thus this estimate includes rare actual labels and gives the stated uniform normalized moment.

The \(F^2\) coefficient is correct:
\[
F^2\le64dM/m^2,\qquad
\sum_jp_j\langle F^2\rangle\le128d\mathcal A_L/m^2.
\]
Together with the completed fixed-rank Duhamel formula, these per-label envelopes justify countable \(C^2\) differentiation. They prove only the displayed \(O(d^2)\) pointwise curvature bound. The statement does not obtain a rank-uniform \(O(d)\) Hessian merely from analyticity.

### Integral and exceptional parameter

Target (9)–(12) pass with the stated orientation and constants. For fixed curvature point \(t\), its forward kernel as a function of the starting coefficient is \(c-(\lambda-t)\) on \([t,t+c]\). Its largest integral over a window of length \(r\) is attained by taking the first \(\min(c,r)\) units:
\[
\omega(c,r)=c\min(c,r)-\frac12\min(c,r)^2.
\]
At \(t=a\), the interval \([a,b]\) realizes this area, so the sharpness assertion under a total-curvature-mass bound is correct. Positivity of the endpoints bounds the slope span by \(S_Ld\); crossing zero requires the stated factor \(2\). Markov, compact continuity, and averaging give both lines of (12) and the \(\eta\)-exception formulation.

### Common chain and nearby model

Target (13)–(15) pass without any comparable-rank assumption. The exact normalized weight is
\[
c_\ell^2d_\ell/d_{n_\ell}
=9\alpha_\ell((N_\ell-n_\ell)/N_\ell)^2.
\]
Nonnegative Tonelli applies to the same fixed interval and to the original coupling-\(1\) law at each rank pair. It gives one full-measure set of common coefficients for the whole countable family. The tail bounds imply both \(L^1\) convergence and almost-everywhere tail convergence because the total series is finite almost everywhere. The adjacent-rank formula \(c=3(N-2)/(N^2-1)\) is exact.

The reverse divergence has kernel \(\lambda-t\), and the same triangular-window maximum. The symmetric sum has constant kernel \(c\) on the deletion interval, so its window integral is bounded by \(c\min(c,|J|)\) times the curvature mass. The simultaneous forward/reverse common-coefficient conclusion therefore follows from Tonelli on their nonnegative sum.

The unnumbered nearby-model section correctly distinguishes deleting the unit-coefficient cross operator from deleting the nearby model's own operator. The latter changes \(\lambda\) to \((1-c)\lambda\). Convexity makes \(B_u(\lambda)\) nondecreasing in \(u\), so \(B_{c\lambda}(\lambda)\le B_{bc}(\lambda)\). The interval \([a-bc,b]\) remains inside \([-L,L]\) when \(L>b>0\) and \(c\le4/9\); the signed-interval factor is therefore legitimate. For \(J=[3/4,5/4]\), \(a-bc>0\), and the sharper \(S_Lb^2/2\) constant is valid. This provides actual deletion within each nearby pinned model, while explicitly retaining the original fixed \(p_j\).

### Return and pressure extension

Target (16)–(22) pass. The three-point Bregman correction has exactly the sign
\[
(v-w)[\Phi'(u)-\Phi'(v)].
\]
It cannot be discarded as a relative-entropy triangle term. The two-sided return bound (18) follows by its own nonnegative curvature integral. Differentiating \(B_c\) and integrating the result gives (19), including its negative integral term.

For a selected point below \(1\), (20) retains the uncontrolled slope increase. For selection above \(1\), (19) gives the first inequality of (21); averaging adds \(rS_Ld/2\). The optimization is correct:
\[
\omega(c,r)/r+r/2=c\quad(0<r\le c),
\]
and it is \((c^2/r+r)/2\ge c\) for \(r\ge c\). Thus the sharp short-window version also fails to improve the known physical-point first-order allowance. The enlarged-step kernel comparison is valid under its explicitly stated domain condition.

Equation (22) correctly describes the limitation of the coarser available window and return budgets in the comparable-rank case. For \(r_\ell<c_\ell\), the sharp version (21) already has first-order size; using the coarser \(c_\ell^2/r_\ell\) bound remains valid. Neither formulation is a lower bound on actual BFSS return divergences.

The hypothetical dense-good-pressure paragraph is also correct and is logically distinct from returning at every step. Given the additional, presently unproved hypotheses of convergence on a dense good set and a uniform Lipschitz constant for the relevant normalized physical pressures, two endpoint errors imply the Cauchy property at \(1\). The current divergence summability result supplies neither the good-set pressure convergence nor the complete rank comparison. The paragraph correctly leaves that possible future route open and does not claim an energy or mass-removal conclusion.

### Analytic example and final scope

Target (23)–(24) pass. The four affine energies are nonnegative for \(|\lambda|\le1\) because \(|\lambda-1|+|\lambda+1|=2\) there. The pressure is even and analytic, has \(|\phi_d'|\le2d\) and \(0\le\phi_d''\le2d^2\), and obeys the stated compact pressure and energy bounds. For \(0<c<1\), \(dc\to\infty\),
\[
\phi_d(1-c)=o(1),\qquad
\phi_d(1)=\log2+o(1),\qquad
c\phi_d'(1)=cd+o(1),
\]
which gives (24). The adjacent-rank normalized remainder is harmonic at \(1\), although its coefficient-integrated scale is summable. The example is properly restricted to refuting a generic inference and is not presented as a BFSS counterexample.

The target therefore establishes exactly the integrated, exceptional-parameter, and common-coefficient summability claims stated, with fixed actual labels, genuine full physical references, and finite countable accounting. The prescribed-point quadratic remainder and the original thermal objective remain unresolved.
