# Recovery chain cost review

**PASS.** All seventeen numbered equations and the intervening arguments in [Recovery chain cost](recovery-chain-cost.md) were independently checked. The result concerns the numerical upper allowances retained by the stated recovery estimates. It is not a lower bound on a physical pressure difference, an optimal recovery energy, or an error shared by every possible comparison.

The complete [entry](../ENTRY.md), prescribed [problem](../input/problem.md), [Gibbs mesoscopic recovery](gibbs-mesoscopic-recovery.md), [Moment screen recovery](moment-screen-recovery.md), and new source were read. The ambient coercivity, explicit multiplication allowance, Galerkin approximation, and small-window formulas were checked against the relevant statements in [Operator audit](operator-audit.md#confinement-estimate), [Mesoscopic screen potential](mesoscopic-screen-potential.md#physical-spectator-and-scale), [Planar variational route](planar-variational-route.md#finite-compression), and [Cutoff rank comparison](cutoff-rank-comparison.md#exact-result). This review checks the use of those established inputs; it does not replace their earlier independent reviews.

## Admissibility and pressure

Equations (1)–(3) pass. The conditions imply

\[
1\le k\le\frac{4q}{9}\le\frac{4n}{81},
\qquad
N\le\frac{85n}{81},
\qquad
1<\frac MN<\frac{n+q}{n}\le\frac{10}{9}.
\]

Thus \(n\ge N/2\), all rank ratios used by the actual-Gibbs theorem are controlled, and every logarithmic increment is positive and strictly smaller than \(L=\log(10/9)\), including when \(q=n/9\).

For sufficiently large \(N\), the pressure comparison follows by dividing the actual-Gibbs free-entropy bound by \(M^2\). The difference between \((N/M)^2p_N\) and \(p_N\) is bounded using \(|p_N|\le C_{m,\beta}\). This works for either sign of the pressure. The source retains the necessary normalization allowance in \(e\), and its additional logarithmic and exponential allowances are nonnegative.

The exact-rank-factor caveat is valid: since \(n_i\ge81N_i/85\) and \(N_i\ge N_0\),

\[
\frac{n_i^2}{N_J^2}
\ge\left(\frac{81}{85}\right)^2
\left(\frac{N_0}{N_J}\right)^2.
\]

Consequently exact rank-square weights can change the sharp numerical proxy constants, but cannot make a sum of these retained positive allowances vanish on an interval with fixed endpoint ratio.

## Proxy optimization

Equations (4)–(6) pass. Put \(x=k/n\), \(y=q/n\), and \(s=\log(M/N)\). Then

\[
b=e^s-1=\frac{y-x}{1+x}<y,
\qquad B\ge2,
\qquad
e=x+y+(yB^2)^{1/7}>b+(4b)^{1/7}=h(s).
\]

Independent differentiation gives precisely

\[
h''(s)=(1+b)\left[1-\frac{4^{1/7}}{49}(6-b)b^{-13/7}\right].
\]

For \(0<b\le1/9\), \((6-b)b^{-13/7}\ge(6-b)/b\ge53\), proving strict concavity. Continuity at zero and \(h(0)=0\) imply that \(h(s)/s\) decreases. Therefore \(e>c_*s\), with \(c_*=h(L)/L\). Taking \(k=1\) and \(q=\lfloor n/9\rfloor\) gives \(B\to2\), \(z\to4/9\), and \(s\to L\), so the coefficient is sharp as an infimum over admissible integer steps.

Equations (7)–(8) also pass. At fixed total increment, transferring mass from the smaller of two nonendpoint increments to the larger cannot increase the sum of a concave function. Repeating this operation leaves increments \(L,\ldots,L,r\), with zero entries discarded. The original chain is finite but its length is unrestricted; the lower bound is therefore uniform over every allowed chain length. The strict comparison \(e_i>h(\Delta_i)\) yields the strict finite-chain inequality even when the total increment is an integer multiple of \(L\).

For doubling, the seven-step integer construction reaches \(2N_0\) exactly. Its first six steps satisfy

\[
\frac{N_6}{N_0}\longrightarrow(10/9)^6,
\qquad
\frac{q_6}{n_6}\longrightarrow2(9/10)^6-1=0.062882.
\]

The last limit lies strictly between zero and \(1/9\). Hence the last integer step has \(q_6\ge3\), \(9q_6\le n_6\), and \(z_6\le1\) for all sufficiently large \(N_0\). The first six steps satisfy the same requirements eventually, with \(z_i\to4/9\). This provides the upper sequence needed to establish the limit of infima in (8), rather than only a subsequential upper bound.

The constants were independently recomputed:

| Quantity | Value |
| --- | ---: |
| \(L\) | \(0.10536051565782635\) |
| \(h(L)\) | \(1.0017224328014005\) |
| \(c_*\) | \(9.507569572406425\) |
| \(\log2-6L\) | \(0.060984086612987154\) |
| \(6h(L)+h(\log2-6L)\) | \(6.894266353622658\) |

As an arithmetic check, the specified integer construction has costs approximately \(6.9034763706\), \(6.8943587804\), and \(6.8942672811\) at initial ranks \(10^4\), \(10^6\), and \(10^8\), respectively. Every endpoint is exactly twice its initial rank. The proof of sharpness is the preceding analytic argument, not this numerical check.

Equation (9) passes, including its coefficient four. From \(z_i\ge4y_i\) and \(z_i^{1/7}\le\varepsilon\),

\[
\frac{(4y_i)^{1/7}}{y_i}
=4^{1/7}y_i^{-6/7}\ge4\varepsilon^{-6},
\qquad \Delta_i<y_i.
\]

Summation proves the stated divergence when the local allowances vanish uniformly and the endpoint ratio stays fixed above one. The sharp numerical constants concern the unit-coefficient proxy, not the unknown constants in the pressure theorem.

## Cutoff-independent kinetic bound

Equations (10)–(13) pass on the ambient corner space. The free-entropy hypothesis and the ambient Gibbs variational principle at \(\beta/2\) give

\[
-An^2\le S(\tau)-\beta E_\tau
\le C_{m,\beta}n^2-\frac\beta2E_\tau.
\]

This proves the energy bound in (11) without assuming positivity of the ambient Hamiltonian. Its established coercivity yields the radius estimate with, for example,

\[
C_R=\frac4{m^2}
\left[\frac{2(A+C_{m,\beta})}{\beta}+\frac{32}{m^2}\right].
\]

The bound is independent of radial support and postselection probability, provided the same free-entropy lower bound holds. Its constants retain the prescribed dependence on fixed positive mass and inverse temperature.

A direct mixed-state proof of the uncertainty inequality uses the oscillator form inequality

\[
P_A^2+a^2R_A^2\ge aD,
\qquad a>0,\qquad D=9(n^2-1),
\]

tensored with the identity on all fermions. Taking the expectation and optimizing \(a\) gives \(\langle P_A^2\rangle\langle R_A^2\rangle\ge D^2/4\). Finite-energy form approximation justifies the argument for the density matrices in question. Therefore

\[
\frac{\langle T_n\rangle}{n^2}
\ge\frac{81}{8C_R}\left(1-\frac1{n^2}\right)^2
\ge\frac{729}{128C_R}
\]

for \(n\ge2\), exactly as stated. No purity, singlet support of the corner, or positive lower bound on a retained event probability is needed.

## Geometric allowance

Equations (14)–(15) pass. The current coefficient satisfies \(g_{\rm kin}-1\ge(1-\kappa)^{-2}-1\ge2\kappa\), and \(\mathcal C\ge\kappa^{-2}\). The explicit multiplication source contains the positive numerical term

\[
72Mq\,[(B_0+T_0)\Lambda+a]^4
\ge72(B_0+T_0)^4nq\Lambda^4.
\]

For the fixed nonzero spectator and translation family this supplies the claimed uniform baseline for its dominating numerical allowance. It does not assert any corresponding lower bound on a physical multiplication expectation.

Weighted arithmetic–geometric mean, with weights \(4/7,2/7,1/7\), gives

\[
A\kappa+\frac{B\mathfrak B}{\kappa^2\Lambda^2}+Cy\Lambda^4
\ge
7\,2^{-10/7}(A^4B^2C\mathfrak B^2y)^{1/7}.
\]

Both the exponent and the numerical factor in (15) are correct. The parameter ranges can only raise this unconstrained lower bound. The matching upper power follows from the parameter choice in equation (22) of the moment-recovery source when \(y\mathfrak B^2\le1\), with fixed input constants.

The distinction between \(\mathfrak B\) and \(B\) is essential and is correctly preserved. The lower bound uses only the actual moment parameter \(\mathfrak B\ge1\). The estimate \(\mathfrak B\le CB\) cannot establish a lower bound proportional to \((yB^2)^{1/7}\) for the actual-moment allowance.

Pressure normalization contributes the positive factor \(\beta n^2/M^2\ge81\beta/100\). Moreover \(y^{1/7}\ge9^{6/7}y>9^{6/7}\Delta\), establishing a nonvanishing accumulated allowance at any fixed endpoint ratio. If \(\max_i\mathcal A_{{\rm rec},i}\le\varepsilon\) and \(\mathcal A_{{\rm rec},i}\ge c y_i^{1/7}\), then \(y_i\le(\varepsilon/c)^7\) and

\[
\sum_i\mathcal A_{{\rm rec},i}
\ge c^7\varepsilon^{-6}\sum_i\Delta_i.
\]

This verifies the raw-allowance divergence claim with explicit dependence on the fixed lower-bound coefficient.

## Cutoff and scope

Equations (16)–(17) match their cited statements. The Casimir conditioning allowance remains nonnegative and retains binary entropy explicitly. The oscillator Galerkin approximation has the stated \(C(1+\log K)/K\) certified error. The quoted small-window pressure and positive gap apply to \(L_N=o(\sqrt N)\), retaining every fermion; no extension to every subquadratic window is licensed.

The source appropriately requires all support, representation, moment, and form-domain hypotheses after any cutoff. Its free-entropy argument covers cutoffs that preserve a uniform lower bound on normalized free entropy, including certified \(o(n^2)\) preprocessing losses. It makes no claim that every spectral or spatial cutoff does so.

The exact scope restriction is necessary: the argument uses the displayed moment-recovery allowance after the favorable \(n/M\) kinetic factor was discarded, together with the retained positive deterministic multiplication allowance. New cancellations, exact expectation estimates, a different spectator family, or a comparison retaining the discarded factor are not excluded. The results do not disprove a fixed-mass rank limit, the prescribed BFSS claim, or the existence of a more efficient physical recovery.

During review, the source's coercivity link was corrected to the existing `confinement-estimate` anchor. The source also distinguishes binary entropy from the proxy function and states the exact-rank-weight caveat. No mathematical defect remains in the reviewed claims.
