# Source audit

Date: 2026-09-29. Scope: the exact Hamiltonian, ordinary full-singlet trace, positive scalar mass, energy origin, and sequential limit in [the problem](../input/problem.md). This audit read [ENTRY.md](../ENTRY.md), the complete problem, and [the supplied literature status](../input/current-status.md). It does not establish or refute the proposition.

## Finding

The specified coefficient is exactly the leading black-D0 coefficient in the supplied coupling convention. Catterall–Wiseman propose the same scalar regulator and the same order of large-rank and regulator limits. Their argument is a physical scaling argument supported by preliminary simulation, not a proof of these limits. The newer supplied BMN and localized-phase papers also do not prove or contradict the complete proposition: their deformation or limiting regime differs. This conclusion concerns inspected sources; it is not a claim that a theorem cannot exist elsewhere.

The most useful new analytical lead found here is Smilga's spectral matching argument. It explains the exponent under substantial spectral assumptions but leaves both an uncontrolled strong-coupling step and the coefficient undetermined. Thermal bootstrap developments supply useful constraints, although the recent inspected calculation is for one and two bosonic matrices.

## Coupling normalization

Restore a general 't Hooft coupling and physical scalar mass by writing

\[
H_{N,\lambda,\mu}
=\frac{\lambda}{2N}\operatorname{Tr}P^2
-\frac{N}{4\lambda}\operatorname{Tr}[X_I,X_J]^2
-\frac12\operatorname{Tr}\psi_\alpha\Gamma^I_{\alpha\beta}[X_I,\psi_\beta]
+\frac{N\mu^2}{2\lambda}\operatorname{Tr}X^2.
\]

All repeated matrix, spatial, and spinor indices are summed as in the problem. The canonical fermions keep the problem's anticommutation relation. The coordinate dilation

\[
X=\lambda^{1/3}\widetilde X,
\qquad P=\lambda^{-1/3}\widetilde P
\]

is implemented unitarily on the bosonic Hilbert space, respects singlets, and gives

\[
H_{N,\lambda,\mu}\simeq
\lambda^{1/3}H_{N,1,m},
\qquad m=\mu/\lambda^{1/3},
\qquad t=T/\lambda^{1/3}.
\]

Thus an energy coefficient multiplying \(E/(N^2\lambda^{1/3})\) as a function of \(t\) has precisely the problem's normalization. Equivalently,

\[
E/N^2=a\lambda^{-3/5}T^{14/5}
\]

reduces to \(a t^{14/5}\) at \(\lambda=1\). This dimensional statement fixes neither the exponent nor \(a\).

The ordinary trace corresponds to antiperiodic Euclidean fermions with gauge projection. It must not be replaced by the periodic-fermion supersymmetric index. A scalar mass added only to the bosons breaks supersymmetry at positive mass; the statement does not permit subtracting its vacuum energy.

## Coefficient derivation

A consistent set of intermediate formulas is present in the supplied [Dias–Santos source](../input/arxiv/2510.07379v1/source/LocalizedBFSS.tex), section 2, source lines 160–164 and 213–225, equation label `NHnonExtDpThermo`. The string/Yang–Mills dictionary is

\[
g_{\rm YM}^{2}=(2\pi)^{-2}g_s\ell_s^{-3},
\quad 16\pi G_{10}=(2\pi)^7g_s^2\ell_s^8,
\quad d_0=2^7\pi^{9/2}\Gamma(7/2)=240\pi^5.
\]

For D0-branes the zero-dimensional spatial volume is \(V_0=1\). In terms of the horizon energy coordinate \(U_0\), the energy above extremality and Hawking temperature are

\[
\frac{E}{N^2}
=\frac{9}{56\pi^2d_0}\frac{U_0^7}{\lambda^2},
\qquad
T=\frac{7}{4\pi\sqrt{d_0\lambda}}U_0^{5/2}.
\]

Set \(u=U_0/\lambda^{1/3}\). Direct elimination gives

\[
t=\frac7{4\pi\sqrt{d_0}}u^{5/2},
\quad
\frac{E}{N^2\lambda^{1/3}}
=\frac9{56\pi^2d_0}
\left(\frac{4\pi\sqrt{d_0}}7\right)^{14/5}t^{14/5}.
\]

The constant simplifies without approximation:

\[
\begin{aligned}
a
&=\frac9{56}\,4^{14/5}(240)^{2/5}
\left(\frac\pi7\right)^{14/5}\\
&=\frac9{14}\,4^{13/5}15^{2/5}
\left(\frac\pi7\right)^{14/5}\\
&=\left(\frac{2^{21}3^{12}5^2\pi^{14}}{7^{19}}\right)^{1/5}
=7.4071661487682\ldots.
\end{aligned}
\]

The first equality uses the cancellation of \(\pi^{-2}\) against \((\pi)^{14/5}d_0^{2/5}\); the second uses \(240=16\cdot15\). A direct numerical evaluation of the horizon expression and target expression with `uv run --no-project python` differed by \(9.8\times10^{-15}\), consistent with floating-point rounding.

This calculation is independently consistent with [Kadoh–Kamata](../input/arxiv/1503.08499v1/source/1dsym16Q.tex), section 5, source lines 1244–1261, equation `energy_nlo` and its following exact coefficient. It is also consistent with Catterall–Wiseman's final coefficient at source lines 154–157. It is a supergravity calculation, not a derivation from the matrix Hamiltonian.

With the zero-temperature integration constant fixed to zero, the same branch has

\[
\frac{S}{N^2}=\frac{14a}{9}t^{9/5},
\qquad
\frac{F}{N^2\lambda^{1/3}}=-\frac{5a}{9}t^{14/5},
\]

whose constants are \(11.5222584536394\ldots\) and \(-4.1150923048712\ldots\). Matching the extremal energy origin to the problem's unshifted Hamiltonian is part of the physical dictionary; a regulator-dependent vacuum subtraction would change the problem.

The gravitational approximation assumes small curvature and small string coupling at the horizon. The supplied Dias–Santos source lines 228–237 state the window \(N^{-10/21}\ll t\ll1\). At any fixed positive small \(t\), its lower bound is eventually satisfied as \(N\to\infty\). This consistency does not supply an error theorem for the matrix trace or identify which regulated canonical state dominates.

### Source transcription check

Some intermediate formulas in the supplied source snapshots should not be copied without checking. Catterall–Wiseman's source line 145 prints \(f(U)=1-U_0/U\), whereas the checked D0 solution uses \(1-(U_0/U)^7\). The same snapshot's displayed horizon energy/temperature formulas at line 150 do not algebraically reproduce its stated final coefficient when its printed \(b=240\pi^5\) is inserted. Pateloudis et al. print an \(H^{-1/2}\) area factor in their entropy formula, source line 317, whereas the usual Einstein-frame horizon area from their stated string-frame metric and dilaton contains \(H^{1/2}\). These are source-formula inconsistencies; they are not contradictions of the candidate matrix-model proposition. The derivation above uses the internally consistent Dias–Santos pair instead.

## Regulator and ensemble audit

| Source | Exact location inspected | What it supports | Remaining mismatch or gap |
| --- | --- | --- | --- |
| [Catterall–Wiseman, 0909.4947v1](https://arxiv.org/abs/0909.4947v1) | §3.3, local source lines 404–436; conclusion 701–707 | Positive scalar mass; large \(N\) first, mass removal second; expected \(O(N)\) flat-direction divergence versus \(O(N^2)\) black-hole contribution | Schematic separation of free energy is not a uniform estimate over all singlet states; simulations are preliminary and include phase quenching |
| [Kadoh–Kamata, 1503.08499v1](https://arxiv.org/abs/1503.08499v1) | §5, local source lines 1229–1292 | Exact target coefficient is a gravity prediction and the paper tests it numerically | No proof of complete regulated full-sequence limits; phase is quenched in this section |
| [Pateloudis et al., 2210.04881v2](https://arxiv.org/abs/2210.04881v2) | Deformation, local source lines 180–227; flat direction 343–361; chosen phase 363–367 | Canonical simulation and numerical agreement using the deconfined BMN phase | BMN has unequal bosonic masses, a cubic Myers term, and a fermion mass; equality to the positive-scalar-only full-trace limit is not shown |
| [Dias–Santos, 2510.07379v1](https://arxiv.org/abs/2510.07379v1) | Local source lines 306–310; thermodynamic map 681–707 | Uniform branch and localized/nonuniform phase at \(t\) of order \(N^{-5/9}\) | A different joint scaling; at fixed \(t>0\), \(N^{5/9}t\to\infty\), so this transition is not a counterexample to the nested limit |

Catterall–Wiseman's scalar mass parameter needs special care. Their physical mass is \(\mu\), Euclidean circle length is \(R=\beta\), and plotted dimensionless mass is \(m_{\rm CW}=R\mu\), source lines 425–433. The problem's mass at \(\lambda=1\) is \(m=\mu\), so \(m_{\rm CW}=m/t\). For each fixed positive \(t\), either parameter tending to zero describes the same positive-scalar Hamiltonian family. Comparing temperature derivatives along curves with fixed \(m_{\rm CW}\), however, would change the energy observable.

Indeed, for \(V_\mu=\mu^2B\) and \(a=\beta\mu\) held fixed,

\[
-\frac d{d\beta}\log\operatorname{Tr}e^{-\beta H_{a/\beta}}
=\langle H_\mu-2V_\mu\rangle.
\]

The problem instead uses \(-\partial_\beta\log Z\) at fixed physical \(\mu\), namely \(\langle H_\mu\rangle\). This identity is a convention check, not an assertion that every estimator in the cited paper is taken along the former curve. The difference vanishes in the nested limit if the scalar regulator energy per \(N^2\) vanishes, which must be proved rather than inferred from small mass alone.

A useful sufficient condition follows directly from convexity. Put \(q=m^2\), \(H(q)=H+qB\), and \(p_N(\beta,q)=N^{-2}\log Z_N(\beta,q)\). Positivity of \(B\), the trace derivative, and convexity in \(q\) give

\[
0\le\frac{\langle qB\rangle}{N^2}
=-\frac q\beta\partial_qp_N(\beta,q)
\le\frac2\beta\bigl[p_N(\beta,q/2)-p_N(\beta,q)\bigr].
\]

Consequently, full-sequence pressure convergence at positive \(q\) together with a finite \(p(\beta,0+)\) implies

\[
\lim_{q\downarrow0}\limsup_{N\to\infty}
\frac{\langle qB\rangle}{N^2}=0.
\]

This implication needs no differentiability of the limiting pressure in \(q\). It does not prove its pressure hypotheses. It separates a potentially manageable regulator-energy issue from the harder existence and black-hole identification issue.

## Analytical lead

### Spectral matching

[Smilga, 0812.4753v1](https://arxiv.org/abs/0812.4753v1), §2 equations (2.24)–(2.26), compares the moduli kinetic term with the one-loop quartic-velocity interaction and estimates a new scale \(t_*\sim N^{-5/9}\). The argument explicitly has higher loops of the same order at the estimated size. Assuming a power law \(E\sim N^2t^\gamma\) and matching it to continuum energy \(E\sim Nt\) at \(t_*\) yields

\[
N^{2-5\gamma/9}\sim N^{4/9},
\qquad \gamma=14/5.
\]

Section 3 conjectures the requisite large family of excited states. Neither that spectrum nor dominance in this regulated canonical ensemble is established. The comparison fixes an exponent under assumptions and leaves its prefactor free. The local extracted text records these steps at lines 473–522 and 555–562. A productive next question is whether the required spectral density or pressure can be bounded at rank-uniform precision without assuming gravity.

### Schwinger–Dyson truncation

[Lin–Shao–Wang–Yin, 1304.1593v2](https://arxiv.org/abs/1304.1593v2), equation (1.8), obtains \(\beta F\sim-N^2\beta^{-6/5}\) for a Wess–Zumino matter truncation, versus the expected BFSS \(\beta^{-9/5}\). The following discussion allows higher-loop corrections at the same order. Section 5 is an attempt toward the full gauged model, not a solution with controlled remainder. Local extracted text lines 335–352 contain the explicit exponent comparison. This route would require control of the omitted gauge multiplet and of the full hierarchy before it can establish the coefficient.

### Thermal bootstrap

[Adams, 2511.01209v2](https://arxiv.org/html/2511.01209v2), §2.2 and §3, gives thermal conic constraints and computations for one- and two-matrix bosonic models. The full BFSS system is explicitly distinguished as harder in §2.2. These constraints may be usable for bounds on the regulated singlet thermal state. Applying a planar bootstrap already assumes a suitable limiting state or factorization and therefore does not by itself prove convergence of the full finite-rank sequence.

## Proof target suggested by the audit

A proof must compare the whole regulated singlet trace with the state or sector whose thermodynamics is calculated gravitationally. Schematic counting of diagonal moduli is insufficient: all block decompositions, their interactions, their multiplicities, and the pressure error must be controlled at scale \(N^2\). A useful quantitative target is convergence of \(N^{-2}\log Z\), regulator removal with finite pressure, and local control in inverse temperature sufficient to pass to its derivative. The mass-energy inequality above then resolves one normalization issue automatically.

Neither finite-rank trace finiteness, metastable simulation, BMN continuity asserted on physical grounds, nor a transition at a shrinking temperature scale settles those targets. The inspected sources offer physical motivation for them, not the requested theorem or a strict counterexample.

## Retrieval record

Additional PDFs were fetched from arXiv on 2026-09-29 into [work/source](source). Text was extracted with `pdftotext -layout`. These are external source artifacts, not authored results. The PDF title pages identify the versions below; the download URL without a version returned those versions.

| Local file | Version and source | SHA-256 |
| --- | --- | --- |
| [itzhaki-9802042.pdf](source/itzhaki-9802042.pdf) | [hep-th/9802042v3](https://arxiv.org/pdf/hep-th/9802042v3), 2000-09-26 | `782412850ea1840c5f819dcc7f0528571f8e05fbd53bff7ff8ee7d32293aec48` |
| [smilga-0812.4753.pdf](source/smilga-0812.4753.pdf) | [0812.4753v1](https://arxiv.org/pdf/0812.4753v1), 2008-12-28 | `6d6a8d826a4e0985532c0a08e005e6c81b0954f99489d7e2032a29a0d4196582` |
| [lin-1304.1593.pdf](source/lin-1304.1593.pdf) | [1304.1593v2](https://arxiv.org/pdf/1304.1593v2), 2013-04-08 | `876e8b1dd69a8c7c102f91109563f5c51a4a6b1114c58352135c3a66c2dd2d4e` |

The thermal-bootstrap arXiv abstract and HTML were inspected online and identify version 2 dated 2026-02-15. Targeted searches included BFSS low-temperature rigorous proof, the large-rank thermodynamic limit, low-temperature Schwinger–Dyson expansion, and thermal bootstrap. Search coverage is finite, some later search requests failed with connection errors, and no global absence-of-proof conclusion is inferred.
