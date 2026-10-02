# Recovery chain cost

Optimizing the intermediate ranks in the existing actual-Gibbs recovery comparison does not give a vanishing accumulated pressure allowance over a fixed rank ratio. The least asymptotic unit-coefficient allowance for doubling the rank is positive, and forcing every local allowance to vanish makes their sum diverge. Optimizing the geometric parameters before their published specialization has the same obstruction. This is a statement about the certified upper allowances in the current estimates, not a lower bound on the actual pressure drop or on the energy of an optimal recovery state.

The complete [entry](../ENTRY.md) and [problem](../input/problem.md) were read. The actual-Gibbs comparison is [Gibbs mesoscopic recovery](gibbs-mesoscopic-recovery.md), its unspecialized construction is [Moment screen recovery](moment-screen-recovery.md), and the explicit multiplication allowance is [Mesoscopic screen potential](mesoscopic-screen-potential.md). The cutoff comparison below uses [Planar variational route](planar-variational-route.md) and [Cutoff rank comparison](cutoff-rank-comparison.md). This note keeps the prescribed full physical singlet partition function, all fermions, and fixed \(m>0\), \(\beta>0\).

All seventeen equations and the stated certificate scope pass the [independent review](recovery-chain-cost-review.md).

## Admissible chain

For a single recovery step, write
\[
N=n+k,\qquad M=n+q,\qquad
k\ge1,\quad q\ge\lceil9k/4\rceil,\quad 9q\le n,
\]
\[
B=1+k+\frac{kn}{q^2}+\frac{k^2}{q},\qquad
z=\frac qnB^2\le1,\qquad
e=\frac kn+\frac qn+z^{1/7}.
\tag{1}
\]
These are exactly the integer and scale conditions in the actual-Gibbs recovery theorem. In particular \(M>N\), \(n\ge N/2\), and \(B\ge2\). For sufficiently large \(N\), the theorem and the uniform fixed-mass pressure bound give
\[
p_{M,m}(\beta)\ge p_{N,m}(\beta)
-C_{m,\beta}\left[
e+\frac{\log(256n/q)}{n^2}+e^{-\gamma n^2}
\right],
\qquad
p_{r,m}(\beta)=r^{-2}\log Z^s_{r,m}(\beta).
\tag{2}
\]
The \(q/n\) term accounts for the change of pressure normalization, including when the pressure is negative. All constants are uniform over the admissible integers. The quantity \(e\) is a unit-coefficient proxy for this displayed allowance; its numerical constants below are not physical pressure-error constants.

Let \(N_0<N_1<\cdots<N_J\) be any finite chain of such steps, with \(N_i=n_i+k_i\), \(N_{i+1}=n_i+q_i\). Parameters may depend arbitrarily on the preceding ranks. Put
\[
y_i=\frac{q_i}{n_i},\qquad
\Delta_i=\log\frac{N_{i+1}}{N_i},\qquad
L=\log(10/9).
\]
Then
\[
0<\Delta_i<\log(1+y_i)\le L,\qquad
z_i\ge4y_i,\qquad
\sum_i\Delta_i=\log\frac{N_J}{N_0}.
\tag{3}
\]
Thus the same bounds apply to any adaptive selection of intermediate ranks; no fixed choice such as \(q=\lceil\sqrt n\rceil\) is imposed.

## Sharp proxy bound

Define
\[
h(s)=e^s-1+\left[4(e^s-1)\right]^{1/7},
\qquad 0\le s\le L.
\tag{4}
\]
Equation (3) gives \(e_i>h(\Delta_i)\). The function is strictly concave on \((0,L]\), is continuous at zero, and has \(h(0)=0\). Indeed, with \(b=e^s-1\in(0,1/9]\),
\[
h''(s)=(1+b)\left[
1-\frac{4^{1/7}}{49}(6-b)b^{-13/7}
\right]<0.
\tag{5}
\]
For the sign, \((6-b)b^{-13/7}\ge(6-b)/b\ge53>49\). Concavity implies that \(h(s)/s\) decreases, so every chain obeys
\[
\sum_i e_i>
c_*\log\frac{N_J}{N_0},
\qquad
c_*=\frac{h(L)}{L}=9.5075695724\ldots.
\tag{6}
\]
The constant is the infimum of the one-step ratio \(e/\Delta\): take \(k=1\) and \(q=\lfloor n/9\rfloor\), then let \(n\to\infty\). All admissibility conditions hold eventually and \(z\to4/9\).

There is a sharper bound at a prescribed total logarithmic rank change. If \(S=\log(N_J/N_0)=aL+r\), with \(a=\lfloor S/L\rfloor\) and \(0\le r<L\), then
\[
\sum_i e_i>a\,h(L)+h(r).
\tag{7}
\]
To prove it, minimize the sum of the concave function \(h\) at fixed total increment and with each increment in \([0,L]\). Moving mass between two nonendpoint increments until one reaches \(0\) or \(L\) cannot increase the sum. Iteration leaves \(a\) increments equal to \(L\) and one equal to \(r\). This also applies if the original chain has arbitrarily many steps.

For doubling, \(a=6\), \(r=\log2-6L=0.0609840866\ldots\), and
\[
\lim_{N_0\to\infty}
\inf_{\substack{\text{admissible chains}\\N_J=2N_0}}
\sum_i e_i
=6h(L)+h(\log2-6L)
=6.8942663536\ldots.
\tag{8}
\]
The upper construction uses seven steps, all with \(k_i=1\). For the first six take \(n_i=N_i-1\), \(q_i=\lfloor n_i/9\rfloor\); in the last take \(q_6=2N_0-(N_6-1)\). Then \(N_7=2N_0\) exactly. As \(N_0\to\infty\), the final \(q_6/n_6\) tends to \(2(9/10)^6-1=0.062882\ldots\), while the first six ratios tend to \(1/9\). Thus the integer, shape, and \(z\le1\) conditions all hold eventually, and the costs approach the right side of (8).

If instead the individual local scales are required to be small, the failure is stronger. Whenever \(\max_i z_i^{1/7}\le\varepsilon\),
\[
y_i\le\frac{\varepsilon^7}{4},
\qquad
e_i\ge(4y_i)^{1/7}
\ge4\varepsilon^{-6}\Delta_i,
\qquad
\sum_i e_i\ge4\varepsilon^{-6}\log\frac{N_J}{N_0}.
\tag{9}
\]
Consequently a chain with vanishing local allowance and a fixed endpoint ratio greater than one has diverging accumulated proxy allowance. The nonnegative logarithmic and exponential terms in (2) cannot improve these conclusions.

Keeping rank-square factors in a different telescoping arrangement can change the numerical constants in (6)–(8). On a fixed-ratio interval the resulting weights are uniformly bounded below: for example \(n_i^2/N_J^2\ge(81/85)^2(N_0/N_J)^2\). Thus such weighting preserves the nonvanishing and divergent orders for the retained positive allowances.

## Unspecialized geometry

The obstruction is not caused solely by the particular choice of \(\kappa,\delta_{\rm geom},\eta,\Lambda\) made in the actual-Gibbs theorem. Consider the displayed energy allowance in equation (6) of the moment-recovery theorem, before that specialization. For its invariant ambient input \(\tau\), write
\[
\begin{aligned}
\mathfrak B
&=1+\frac{\overline L}{n}
+\frac{\overline C}{nq^2}
+\frac{\overline{L^2}}{n^2q}\ge1,\\
g_{\rm kin}
&=\frac{(1+\delta_{\rm geom})(1+\eta)}{(1-\kappa)^2},
\qquad
\mathcal C\ge\kappa^{-2}.
\end{aligned}
\tag{10}
\]
Here \(0<\kappa,\delta_{\rm geom},\eta<1/2\), \(\Lambda\ge1\), and all input, shape, support, and moment hypotheses of that theorem remain required. The actual-Gibbs estimate \(\mathfrak B\le C B\) is an upper bound; it cannot be reversed in the following argument.

First establish a uniform kinetic baseline without fixing a radial cutoff level. Suppose the inputs under consideration are useful for a pressure lower bound in the minimal sense
\(\mathcal F_{n,\beta}(\tau)=S(\tau)-\beta E_\tau\ge-A n^2\), with one rank-independent \(A\). They have finite entropy and energy by the recovery hypotheses. The ambient Gibbs variational principle at \(\beta/2\), and the ambient oscillator heat bound, imply
\[
S(\tau)-\frac\beta2E_\tau
\le\log Z^{\rm amb}_{n,m}(\beta/2)\le C_{m,\beta}n^2,
\qquad
E_\tau\le\frac{2(A+C_{m,\beta})}{\beta}n^2.
\tag{11}
\]
The [operator coercivity bound](operator-audit.md#confinement-estimate) is valid on the ambient space and gives
\[
H_{n,m}\ge T_n+\frac{nm^2}{4}R_A^2-\frac{32(n^2-1)}{m^2},
\qquad
\langle R_A^2\rangle_\tau\le C_Rn.
\tag{12}
\]
The constant \(C_R\) depends on \(m,\beta,A\), not on the support radius or the cutoff implementation. In \(D=9(n^2-1)\) real bosonic coordinates, the uncertainty inequality
\(\langle R_A^2\rangle_\tau\langle P_A^2\rangle_\tau\ge D^2/4\) holds also for a mixed state with the full fermionic factor. Hence, for \(n\ge2\),
\[
\frac{\langle T_n\rangle_\tau}{n^2}
\ge\frac{D^2}{8n^3\langle R_A^2\rangle_\tau}
\ge t_0:=\frac{729}{128C_R}>0.
\tag{13}
\]
One may prove the mixed-state uncertainty inequality by the Hilbert–Schmidt Cauchy inequality applied to the position and momentum operators times \(\tau^{1/2}\), followed by the canonical commutation relation, or by finite-energy approximation. No bosonic purity is assumed.

Now fix the positive constants supplied by the current recovery estimates. Their normalized numerical energy allowance is
\[
\mathcal A_{\rm rec}
=(g_{\rm kin}-1)\frac{\langle T_n\rangle_\tau}{n^2}
+C_{\rm norm}\frac{\mathfrak B\mathcal C}{\Lambda^2}
+C_{\rm mult}\Lambda^4\frac qn.
\tag{14}
\]
The multiplication coefficient has a positive lower baseline independent of the radial cutoff and \(E_\tau/n^2\). Specifically, equations (15)–(16) of the multiplication source include the numerical term \(72Mq b^4\), with \(b=(B_0+T_0)\Lambda+a\). The fixed spectator and translation family has \(B_0+T_0>0\). Thus this explicit allowance contains at least \(72(B_0+T_0)^4nq\Lambda^4\). The coefficient \(C_{\rm mult}\) obtained by dominating that explicit allowance may therefore be fixed with
\(C_{\rm mult}\ge c_0:=72(B_0+T_0)^4>0\).
This is a lower bound on the numerical upper allowance, not on the multiplication energy.

Since \(g_{\rm kin}-1\ge2\kappa\), equations (10), (13), and (14) give, with fixed \(a_0=2t_0>0\), \(b_0=C_{\rm norm}>0\), and \(y=q/n\),
\[
\begin{aligned}
\mathcal A_{\rm rec}
&\ge a_0\kappa+
\frac{b_0\mathfrak B}{\kappa^2\Lambda^2}
+c_0\Lambda^4y\\
&\ge7\,2^{-10/7}
\left(a_0^4b_0^2c_0\,\mathfrak B^2y\right)^{1/7}
\ge c\,y^{1/7}.
\end{aligned}
\tag{15}
\]
The second line is weighted arithmetic–geometric mean with multiplicities \(4,2,1\). It holds for every admissible geometric parameter, even if they depend on all previous steps, cutoffs, and actual moments. Restrictions on their ranges can only increase the infimum. Taking \(\kappa,\delta_{\rm geom},\eta\) of order \((y\mathfrak B^2)^{1/7}\) and \(\Lambda^2\) of order \(\mathfrak B(y\mathfrak B^2)^{-3/7}\) gives the matching power when \(y\mathfrak B^2\le1\), with fixed input constants. Thus the \(1/7\) power is the balance within these displayed terms.

After division by the output rank squared, the energy allowance is multiplied by \(\beta n^2/M^2\ge81\beta/100\). Consequently (3) and (15) again force a positive accumulated allowance over every fixed rank ratio: \(y_i^{1/7}\ge9^{6/7}\Delta_i\). If each raw allowance tends uniformly to zero, the same argument as (9), with constants depending on \(c\), forces their sum to diverge. Even fictitiously setting every charge and degree moment to zero leaves \(\mathfrak B=1\), so charge truncation alone cannot remove this baseline.

## Cutoff scope

The kinetic argument (11)–(13) applies to every cutoff input that preserves a uniform lower bound on its normalized free entropy and satisfies the recovery theorem's hypotheses. It does not require the probability of the retained event to have a uniform positive lower bound. In particular, if actual-Gibbs preprocessing or corner conditioning has a certified \(o(n^2)\) free-entropy loss, the required lower bound follows from the uniform fixed-mass pressure bound and the bounded rank ratio. Allowing the radial support coefficient to grow therefore does not make \(t_0\) vanish. An input whose normalized free entropy tends to \(-\infty\) cannot supply a pressure comparison with vanishing error through the existing recovery lower bound.

For a hard Casimir cutoff, equation (23) of the actual-Gibbs recovery source gives the normalized conditioning allowance
\[
\frac{C\delta}{1-\delta}
+\frac{h_{\rm bin}(\delta)}{(1-\delta)n^2},
\qquad
\delta=\Pr(\text{discarded charge}).
\tag{16}
\]
Here \(h_{\rm bin}\) is binary entropy. This is an additional nonnegative allowance, while even complete elimination of the charge moments would leave (15). General spectral or spatial cutoffs must separately verify the theorem's support, representation-shape, moment, and domain hypotheses; this note does not assert that an arbitrary cutoff preserves them.

The established pressure approximation by the oscillator cutoff \(Q_N\le KN^2\) has uniform error at most \(C(1+\log K)/K\) for \(K\ge K_0\). Sending this certified error to zero requires \(K\to\infty\), not a disappearing geometry baseline. At the other extreme, let \(p_{N,m}^{[L_N]}\) denote the singlet Galerkin pressure at \(Q_N\le L_N\), retaining every fermion, and let \(s_F\) be the limiting fermion-singlet entropy density. The reviewed small-window theorem for \(L_N=o(\sqrt N)\) proves
\[
\lim_{N\to\infty}p_{N,m}^{[L_N]}(\beta)
=s_F-\beta\frac{45+9m^2}{4},
\qquad
\liminf_{N\to\infty}
\left[p_{N,m}(\beta)-p_{N,m}^{[L_N]}(\beta)\right]
\ge\beta\left(\frac92+\frac{9m^2}{8}\right)>0.
\tag{17}
\]
Thus that small spectral window cannot replace a full-pressure comparison. No such gap is claimed for all subquadratic cutoffs or for the extensive window \(KN^2\).

## Consequence

The current certificates do not yield a vanishing total allowance by optimizing intermediate ranks, geometric parameters, or pressure-useful cutoffs within the stated theorem. This covers all adaptive \(k,q,\kappa,\delta_{\rm geom},\eta,\Lambda\) choices in those estimates, rather than one prescribed local rank scale.

The limitation is precise: the unspecialized argument concerns equation (6) of moment recovery, which already discarded the favorable \(n/M\) kinetic factor, and the positive deterministic multiplication allowance quoted above. It does not rule out retaining that factor in a new comparison, exploiting cancellations or actual multiplication expectations, choosing a different spectator construction, or proving new charge-dependent geometric estimates before averaging. Nor does any lower bound here concern the actual Gibbs pressure change. The full fixed-mass pressure limit and its further energy, mass-removal, and low-temperature consequences remain open.
