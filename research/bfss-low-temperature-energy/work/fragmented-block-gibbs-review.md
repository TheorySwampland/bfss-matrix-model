# Fragmented block Gibbs review

This independent audit read [fragmented block Gibbs reduction](fragmented-block-gibbs.md) in full, against the complete [entry](../ENTRY.md), [problem](../input/problem.md), and [block normal heat theorem](block-normal-heat.md). The inherited pressure floor and binary entropy passage were checked against [weighted tube Gibbs localization](weighted-tube-gibbs-localization.md). A separate reviewer independently checked the cutoff domain, entropy, and direct heat comparison.

**Result: pass under the stated admissible-family hypotheses.** The source proves a probability statement in the original full-singlet Gibbs state and an actual Dirichlet complement heat reduction. Neither conclusion assumes a heat estimate for the overlapping union. The supplied embedded branches, injective normal parametrizations, bounded internal amplitudes, finite label count, and fixed ordinary Hilbert–Schmidt collar remain explicit hypotheses.

## Rank bound

The refinement must precede the two uniform enlargements in the displayed block heat bound. Its proof retains the internal Yukawa cost \(72M\sum_p n_p^2\) and the internal scalar-volume factor

\[
\exp\!\left[\frac92\sum_p(n_p^2-1)\log(N/n_p)\right]
\left(4\sqrt{\frac e3}\frac M{\sqrt\beta}\right)^{9d_A}.
\]

This factor follows directly from the ball volume, \(\Gamma(1+x)\ge(x/e)^x\), and \(n_p^2-1\ge3n_p^2/4\) for \(n_p\ge2\). Rank-one blocks contribute exponent zero. No scalar cost is subtracted from a previously enlarged final inequality.

For \(x_p=n_p/N\le\eta\le e^{-1}\),

\[
\sum_p x_p^2\le\eta,
\qquad
\sum_p x_p^2\log(1/x_p)
\le\eta\log(1/\eta),
\]

because \(\sum_p x_p=1\) and \(x\log(1/x)\) is increasing on the stated interval. Also \(d_A,d_0\le\eta N^2\). Replacing a possibly negative logarithm of the internal volume constant by its positive part is a favorable upper bound. These observations give exactly source equation (5), with

\[
\mathsf A_\beta(r)=\frac{2076\beta}{r^2}
+8\log\coth(5\beta r/64)
\]

and the stated \(\mathsf B_{\beta,M}\). The center oscillator contributes at most \(N b_{\beta,m}\). All internal fermions and fast excitations remain counted. The rank refinement introduces no \(N^2\log N\) term.

## Cutoff and domain

Distance to the complement of an invariant open region is globally invariant and 1-Lipschitz in the physical ambient metric. Thus the source's \(f_j\) and \(\sigma=\max_j f_j\) need neither branch compatibility on overlaps nor a differentiable nearest-block projection.

For \(\ell=\max\{1,\lceil\log K/2\rceil\}\), one has \(K^{1/\ell}\le e^2\). Differentiating the normalized vector \(v_j=f_j^\ell/(\sum_i f_i^{2\ell})^{1/2}\) gives an orthogonal projection of its unnormalized derivative. Hölder therefore yields, on \(\sigma>1/2\),

\[
\sum_j|\nabla v_j|^2
\le\frac{\ell^2}{a^2}
\frac{\sum_j f_j^{2\ell-2}}{\sum_j f_j^{2\ell}}
\le\frac{4e^2\ell^2}{a^2}.
\]

For \(\ell=1\), bounding every numerator term by one handles zero entries. The identity \(\sum_jv_j\nabla v_j=0\) cancels all mixed derivatives in the square partition. With \(|\nabla\theta|\le\pi/a\), the physical kinetic coefficient \(1/(2N)\) gives exactly

\[
W\le\delta_{N,K,a}
=\frac{\pi^2+4e^2\ell^2}{2Na^2}.
\]

The extension through \(\sigma=1/2\) is continuous and Lipschitz because \(\sin\theta\) vanishes there. No overlap multiplicity appears. For \(\log K_N\le LN\log(eN)\), the error is \(O_{L,a}(N\log^2(eN))=o(N^2)\).

Each cutoff vanishes on the complement of its claimed open region. Its topological support may touch the boundary; the source correctly uses a Dirichlet-domain argument instead of asserting strict support inclusion. On a compact full-core vector, \((\chi_j-\epsilon)_+\) has compact support inside that open region. Local Sobolev approximation, followed by gauge averaging, gives the Dirichlet property. Letting \(\epsilon\downarrow0\) is justified by the weak gradient vanishing on a Lipschitz function's zero set. This applies also to \(\chi_0\) on \(\Omega^{\rm comp}=\{\sigma<1\}\).

All physical multiplication potentials commute with the cutoffs. Positivity of every actual Dirichlet restriction and the summed compact-core IMS identity bound the localization map in the full form norm. Closedness then extends both the domain statement and the identity to every regulated form vector. A separate coercive estimate on the bare kinetic energy is unnecessary.

## Entropy and heat reduction

The map \(V\psi=(\chi_0\psi,\chi_1\psi,\ldots,\chi_K\psi)\) is a Hilbert-space isometry. Binary pinching between its zeroth and remaining summands preserves all coherences within the latter. The latter's Hamiltonian is \(\bigoplus_jH_j\), with exact heat trace \(Z_+=\sum_jZ_j^D\). Gibbs variational and IMS give

\[
p(\log Z-\log Z_+)\le h(p)+\beta\delta_{N,K,a},
\qquad
p\ge\operatorname{Tr}(\varrho\mathbf1_{\mathcal A_N}).
\]

Consequently there is no additional label entropy after \(\log Z_+\) has been included. Finite normalized spectral Gibbs truncations justify the passage without any exchange of divergent entropy terms. The two-point identity \(\sup_p[h(p)-Gp/2]=\log(1+e^{-G/2})\) gives the source's finite-rank probability estimate and its equation (21), including the displayed constants.

For the heat reduction, the same Hilbert-space isometry maps the physical form domain into the direct sum using the actual complement Dirichlet operator in the zeroth summand. The direct-sum form of its image equals \(q_H[\psi]+\langle\psi,W\psi\rangle\); it is bounded above by \(q_H[\psi]+\delta\|\psi\|^2\). Min–max therefore gives

\[
Z\le e^{\beta\delta}(Z^{\rm comp}+Z_+).
\]

All restrictions inherit compact resolvent and finite heat trace from the positive-mass physical operator. Dirichlet inclusion gives the opposite comparison \(Z^{\rm comp}\le Z\). When \(G=\log Z-\log Z_+>\beta\delta\), rearrangement gives exactly

\[
0\le\log Z-\log Z^{\rm comp}
\le\beta\delta-\log(1-e^{\beta\delta-G}).
\]

No operator monotonicity of the exponential and no Dirichlet heat bound for the overlapping union are used.

## Ordered limit and scope

The positive lower pressure envelope supplies \(\log Z\ge c_\beta N^2\) eventually at each sufficiently small fixed positive mass. First choosing fixed \(r\) with \(\mathsf A_\beta(r)\le c_\beta/8\), then fixed positive \(\eta\) satisfying the source's equation (10), is valid independently of rank and mass. The terms \(Nb_{\beta,m}\) and \(\log K_N\) are subplanar at each fixed mass, so eventually \(G\ge c_\beta N^2/2\).

The probability is therefore \(O_{\beta,L,a}(\log^2(eN)/N)\), with a mass-independent rate constant and a possibly mass-dependent rank threshold. The logarithmic full/complement heat difference is \(o(N^2)\). These estimates give the stated ordered probability limit and equality of rank upper and lower pressure envelopes, then of their outer mass envelopes. They neither assume nor establish a full-sequence pressure limit.

The source correctly retains every geometric qualification. An admissible family need not cover all fragmented configurations, and its complement is not identified with a large-block phase. The collar uses ordinary, not normalized, Hilbert–Schmidt distance. A pressure comparison at one temperature also supplies no energy comparison or low-temperature law.

## Finite check

An exhaustive check of all integer partitions through \(N=30\) with maximal fraction at most \(e^{-1}\) verified both rank inequalities in 18,384 cases; the largest sharp-bound ratio was \(1+2.2\times10^{-16}\). Separately, 210 random local derivative checks, with \(K\in\{1,2,3,10,100,1000,5000\}\) and the source's exact integer \(\ell\), verified the square-gradient identity to relative error below \(5.2\times10^{-16}\). The largest ratio to its stated gradient bound was below \(0.305\). These finite checks support the explicit proofs above.
