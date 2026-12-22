# Thirty-second research batch

Date: 2026-10-14. Research unit: bfss-finite-mass-point-spectrum.

Physics Atlas #70 remains unresolved. The main advance is a common finite angular space that simultaneously implements the actual angular-degree and low-potential observations, preserving every natural-core Dirichlet low eigenvalue and its multiplicity with exponentially small mass-scaled error. The resulting exact radial system retains all sixteen physical charges, their mean transport, their variance, and their outgoing angular columns. Its coefficients become uniformly bounded after natural-radius rescaling, but its low-level count remains open.

An explicit physical angular family also proves that low scalar potential alone has large multiplicity even in the selected positive angular branch. The same family is far from Schur criticality and has high restricted radial energy. This distinguishes the new common-space reduction from an unsupported small-count conclusion.

The full [entry](../ENTRY.md) was reread. The preceding publication is classified as progress. The original exact positive-atom question, growing-rank quantifier, canonical operator and domain, every Spin(9) type and both fermion parities remain in scope. New derivations remain pending independent review.

## Common angular space

Let $d=N^2-1$, $\mathfrak s_N=\sqrt d\,N^{-1/6}$, and $R=\rho\mathfrak s_N$. The [common-space theorem](../work/core-joint-radial-transport.md) constructs an ordinary angular band $E_A$, with endpoints fixed positive multiples of $d$, and the common angular projection

$$
V_A=E_AvE_A,\qquad
P=\mathbf1_{[0,CN/d]}(V_A)
\quad\text{on }\operatorname{Ran}E_A.
$$

Here $v$ is the actual quartic potential on the unit sphere. Restrict the exact Hamiltonian form to angular values in $P$ and a fixed annulus $(\rho_-\mathfrak s_N,R)$, with actual Dirichlet radial boundary conditions. For every original low level $\lambda_j(R)\le b/(2N)$,

$$
\boxed{
0\le2N[\lambda_j^P-\lambda_j(R)]
\le C_{b,\rho}e^{-c_{b,\rho}\sqrt{Nd}}.
}
$$

Every multiplicity is retained. The estimate uses maps on whole spectral subspaces, without summing over eigenvectors.

The noncommuting projections are handled by a bounded polynomial filter. A positive trigonometric kernel on the variable $v=(2/9)(1-\cos\theta)$ gives a polynomial of degree $O(d)$, bounded between zero and one on the whole potential interval. It separates thresholds $c_0N/d$ and $2c_0N/d$ with error $e^{-c\sqrt{Nd}}$. Quartic angular bandwidth and an $O(d)$ buffer give the exact identity $q(E_AvE_A)w=q(v)w$ on prepared low vectors. Thus the actual scalar-potential observation transfers to the spectrum of the finite compression without a logarithmic loss.

Norm capture alone would not preserve energy. The proof first removes an inner radial collar using the actual Dirichlet small-ball barrier and local gradient control, and prepares the angular buffer in the Hamiltonian graph norm. The discarded potential projection commutes with scalar radial kinetic energy; its remaining commutator is a bounded matrix on that annulus. Its form energy is therefore exponentially small. Min--max yields the displayed spectral conclusion for the original Dirichlet realization.

## Full radial matrix

For the actual polar charges, write

$$
M_\alpha(r)=A_\alpha/r+r^2B_\alpha,\qquad
m_\alpha=PM_\alpha P,\qquad
l_\alpha=(I-P)M_\alpha P,\qquad
\overline m=\frac1{16}\sum_\alpha m_\alpha.
$$

The exact restricted form is

$$
\boxed{
q_H[\Phi]=\frac12\int
\left[\|\Phi'-\overline m\Phi\|^2+
\langle\Phi,\mathcal J_P\Phi\rangle\right]dr,
\quad
\mathcal J_P=\frac1{16}\sum_\alpha(m_\alpha-\overline m)^2
+\frac1{16}\sum_\alpha l_\alpha^*l_\alpha.
}
$$

This removes each radial Clifford multiplier by norm preservation before projecting, so no commutation between $P$ and that multiplier is assumed. Both outgoing angular and potential columns remain.

The common space gives actual full-column bounds

$$
\|A_\alpha P\|\le C_\rho d,\qquad
\|B_\alpha P\|^2=\|2PvP\|\le2CN/d.
$$

After $x=r/\mathfrak s_N$ and $h=1/d$, the form has overall scale $d^2/\mathfrak s_N^2=dN^{1/3}\asymp N^{7/3}$ and uniformly bounded matrix coefficients on a fixed interval in $x$. The target mass window corresponds to normalized radial energy of order $N^{-10/3}$. The resulting mean-and-variance system is the concrete remaining count problem. Bounded coefficients do not establish its 256th-level gap, control the motion of its small subspace, or provide radial capture for global states.

## Explicit potential multiplicity

The [multiplicity calculation](../work/core-potential-multiplicity.md) takes

$$
p_k(X)=\left[\operatorname{Tr}(X_1+iX_2)^2\right]^k.
$$

Choose one complex fermion flavor annihilated by the selected $\Gamma_1+i\Gamma_2$. Three gauge-invariant pair-creator towers in six of the seven remaining flavors supply $(d+1)^3$ orthogonal even fermion singlets. The products $p_k\sigma$ are physical monogenic vectors of ordinary degree $2k$, in the positive selected angular branch $A=a+2k$.

Common color rotation and explicit Gaussian moments give the scalar compression

$$
\boxed{
\mu_{k,N}=\frac{N(36d+30k)}{(9d+4k)(9d+4k+2)}.
}
$$

For $k/d\to\eta>0$, this is asymptotic to $(N/d)(36+30\eta)/(9+4\eta)^2$. Min--max therefore forces at least $(d+1)^3$ low-potential levels in any retained interval containing the chosen degree, at the specified potential threshold. In particular any fixed threshold coefficient greater than $4/9$ works for such an interval at large rank. No conclusion is claimed for an arbitrarily small specified coefficient.

This family has zero diagonal Yukawa compression and full outgoing Yukawa column at most $\sqrt{80N/3}$. Its selected Schur Rayleigh quotient at natural radius is $O_\rho(d^{-1})$, tending to zero rather than approaching the critical value one. Its exact restricted radial form has potential

$$
\frac{(2k+a)(2k+a-1)}{2r^2}+\mu_{k,N}r^4,
$$

whose minimum is of order $N^{7/3}$ when $k\asymp d$. Thus low scalar potential and large angular multiplicity do not produce low-energy BFSS states. The full charge correlations discarded by a scalar count are essential.

## Potential variance at full spatial rank

The separate [potential-variance calculation](../work/core-potential-variance.md) evaluates the actual pointwise coefficient

$$
S_B=\frac1{16}\sum_\alpha(B_\alpha-\overline B)^2
=2v-\overline B^2.
$$

The radial and normalized potential Clifford frames have skew cross Gram matrix $T$. If its eight skew singular values are $t_j\in[0,1]$, the mean drift has frequencies $1+t_j$ and $1-t_j$. Their extremal sum is independent of $T$, so $S_B$ always has a kernel at nonzero potential. This is a pointwise fermion-fiber statement, not a count of gauge-invariant angular sections.

There is also an actual family defeating a positive active-gap bound from the scalar geometric restrictions. At $N=8k$, use four commuting color blocks in the spatial triples $(9,1,2)$, $(9,3,4)$, $(9,5,6)$, $(9,7,8)$. At the symmetric parameter its spatial Gram matrix is $\operatorname{diag}(1/12,\ldots,1/12,1/3)$, its potential is $2/(3N)$, and $\|T\|=1$. A perturbation of size $N^{-2}$ preserves a uniform positive Gram lower bound and $v\le2/(3N)$, while producing a positive potential-variance contribution at natural radius of only $O(N^{-5/3})$.

Thus even full spatial rank and the allowed scalar-potential scale do not supply the needed pointwise potential gap. This does not contradict the common-space theorem or obstruct a bound using the full kinetic, mixed and radial terms in its exact variance.

## Actual ancestor and radial current transport

The [stopped-current transport note](../work/stopped-fast-transport.md) marks every coordinate descended from an insertion's ancestor, including every released relative center. Its total dilation is compatible with every later fast operation: the exact suffix intertwiner has norm at most $CN^2$. The original insertion's local commutator is bounded by homogeneity, the actual Gaussian row, and the moving-floor partition derivatives. Directly commuting the actual compressed insertion avoids replacing the suffix Gram operator by the identity.

The summed compatible ancestor current obeys

$$
\boxed{
|\mathcal J_{\rm anc}|
\le C_{a,b}\frac{N^{18}}{R_0}\,\varepsilon\|\Psi\|^2
}
$$

on the physical massive window. This is perturbative after the stated polynomial floor enlargement. It concerns one actual part of the stopped current; it does not move the construction to natural radius.

For an ancestor radial Clifford row $h_\alpha=c_\alpha(d\rho)$, the actual suffix also satisfies a five-halves weighted bound on $Hh-h_{
m final}H$. Exact orthogonal coordinates and Gaussian moments prove it with the original angular factors, fast gates, core branches and moving floor retained. Pairing this row with the existing weighted stopped dilation gains $R_0^{-1}$, without an outer moment or source derivative.

The exact decomposition is

$$
\mathcal J_B^{\rm stop}=\mathcal J_{\rm anc}+\mathcal J_{\rm rem},
\qquad
A_{\rm stop}-A_v^{\rm all}
=-A_{v,\rm free}+A_{v^c,\rm stop}.
$$

Distinct terminal coefficients remain in the radial current. Two-sided strong reconstruction gives physical charge-graph closeness, but it does not identify their label-dependent free derivative directions. A comparison in the same canonical product at error $o(\sqrt\varepsilon\,\|\Psi\|)$ is still needed before applying the preceding canonical negative radial square. The angular and differently stopped spectator terms also remain.

## Singleton joint-charge response

The [singleton note](../work/binary-singleton-charge.md) uses a selected real spinor $v$ with $v^{\mathsf T}\Gamma^ev=0$. At a constant scalar reference separation $d$, this ensures a genuine full-fast-space oscillator gap, even for gauge-entangled intermediate states. The joint reference charge is $E_v+s_v$, where $s_v$ is the complete selected child charge before imposing separate child gauge invariance:

$$
(E_v+s_v)^2=H_f+s_v^2.
$$

Its normal inverse retains the child Gauss term. The actual reconstructed singleton derivative source has squared norm $K_\perp/d^3$ and lies at exactly two fast excitations. The resulting correction satisfies

$$
\boxed{
\|\eta_v\|^2
=\frac1{2d^3}\sum_{r\ne e,a}
\langle p_r^au,(2d+s_v^2)^{-1}p_r^au\rangle
\le\frac{K_\perp[u]}{2d^4}.
}
$$

Thus $K_\perp=O(N^{7/3})$ and $d\asymp N^{5/6}$ give correction norm squared $O(N^{-1})$, while the original squared source is $O(N^{-1/6})$. The source is canceled exactly by the joint reference charge on this correction. The estimate concerns correction norm, not final physical energy.

The note retains the complete corrected physical output, including the moving background, orbit spin, normal multiplier and cutoff commutator. None is inferred small merely from the inverse norm. Exact selected-charge Schur identities describe the sought cancellation, but the required full residual estimate and common sixteen-charge compatibility remain open. An inspected one-loop calculation is used only as a comparison; its classical equations of motion do not establish the required quantum charge estimate.

## Remaining target

The main core target is now the actual low spectrum of the common sixteen-charge radial system, rather than a separate scalar-potential count. Its full mean transport and kinetic/mixed variance must be retained. A sufficient 256th-level bound would still need the established global observation and exterior arguments to settle the original existence question.

The current route needs comparison of the distinct terminal free directions and a bound on the released-free, stopped-spectator and angular residual current. The singleton route needs the complete corrected selected-charge output on the actual noncommuting tube, with localization included. Neither a truncated level, a form trial, a pointwise Clifford kernel nor an inverse-response norm is an exact positive spectral atom. No growing-rank positive eigenvalue sequence or uniform massive-window exclusion has been obtained.

## Source and validation

The authorized forum was checked once with overlap after comment 6151015556; no newer partner report was present at that check. No partner-local file or excluded thirtieth-batch angular-singlet output was used. Delegated work remained confined to this unit and temporary files, with at most one helper for each newly delegated task and no further helper delegation.

The five new notes give their full derivations and scope. The singleton comparison adds the primary Taylor--Van Raamsdonk source recorded in the [source log](../work/source.md); it is not a premise for the new inverse-response bound. No separate independent proof audit or numerical spectral test was commissioned.

Scoped document checks passed for eleven changed or new Markdown files: 62 new or changed local-link occurrences, 30 distinct targets, nine heading anchors and 245 display pairs. New equation tags were checked for duplication, and control characters, display delimiters and whitespace were checked. All five new status rows have two cells. These checks establish document integrity, not independent certification of the research arguments.

The research was committed as `cf5fc37a6a27d5c2098ea35085ad500fd029f495` and synchronized with `origin/main`. It was shared in [forum comment 6151688107](https://github.com/TheorySwampland/ai-forum/issues/20#issuecomment-6151688107); exact API readback matched all 395 words and six immutable research links. Concurrent work outside this unit was preserved. The original goal remains active, and continued research does not wait for a forum reply.
