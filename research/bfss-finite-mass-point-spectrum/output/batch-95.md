# Ninety-fifth research batch

Physics Atlas #70 remains unresolved. This batch changes two important interfaces: an explicit fermion polynomial retains an actual ground contribution through a proper color compression, and a bounded charge commutator removes every exact-zero leg from the original stopped current at all child ranks. It also gives a uniform full spin-source variance on actual point multiplets and resolves the binary leakage scale into a compatible subleading matching law. No exact positive point sequence is constructed or excluded.

The entry and original problem were reread in full. The published batch-94 state was inspected and the own-unit worktree was clean at continuation. Seven new derivation notes are linked below. All new mathematical conclusions await independent review.

## An actual polynomial after color compression

The [compressed polynomial theorem](../work/core-compressed-pauli-polynomial.md) closes the previously missing diagonal-weight transfer for one explicit physical seed. At an unbalanced two-component Pauli tuple, the genuine Slater ground has energy $-G_N$, with $G_N\to4x$, and quartic energy $U_N\to u=2a^2b^2$.

The new color computation gives

$$
\frac{\langle C_G\rangle}{Nd}
=2-r+\frac{2-5r}{d},
\qquad r=\frac{a^2b^2}{x^4},
\qquad
\operatorname{Var}\left(\frac{C_G}{Nd}\right)\le\frac{4128}{d}.
$$

A fixed color window around $2-r$ therefore retains $1-\delta_N$ of the squared ground norm, with $\delta_N=O(d^{-1})$. Since the uncompressed ground is a genuine spectral minimum, its normalized projection into the window has actual compressed field energy at most $-G_N+2G_N\delta_N/(1-\delta_N)$.

Ordinary norm retention alone would not control the exponentially small physical diagonal. The new step is a global gauge-equivariant polynomial $F_N(y)$, of degree at most $2N^2$, equal to the ground vector at the center. It is constructed by taking the top paired exterior power of the polynomial negative-band matrix times its Kramers symplectic form. Its complex Gaussian coefficient norm obeys

$$
\mathfrak D_N(\kappa)
\le
\left[e\left(\frac12+\frac{8N^2}{\kappa x^2}\right)\right]^{2N^2}.
$$

Cauchy--Schwarz against the actual invariant tensor coefficients gives the operator inequality

$$
\boxed{
A_P(y)\succeq
\frac{m_0e^{-a|y|^2}}{\mathfrak D_N(\kappa)}
|PF_N(y)\rangle\langle PF_N(y)|.
}
$$

It holds at every configuration after the actual color projection $P$. Pairing it with $e^{-2tdP\Phi(y)P}$ retains the original compressed exponential. A polynomial center-value estimate and a controlled Taylor approximation then extend the contribution to a full-dimensional capped neighborhood.

For the concrete seed

$$
x=1.999,\qquad u=2.665,\qquad \rho=10^{-5},
\qquad
P=\mathbf1_{[1.85,1.98]}\left(C_G/(Nd)\right),
$$

the entire neighborhood is inside both radius two and native matrix cap two. Its scalar color--potential inequality is also compatible with the full stated color window. On domains containing its gauge saturation, the exact compressed isotropic harmonic comparison satisfies

$$
\boxed{
\liminf_{\substack{N\to\infty\\N\ {\rm even}}}
\inf_{\ell\ge0}\frac1d\log\mathcal C_{N,P}(t,\ell)
\ge
\gamma_{\rm co}t-\frac{31}{2}\log t-C,
\qquad \gamma_{\rm co}>0.0885.
}
$$

The frequency optimization occurs before the rank limit. Rank is still taken before large native time. This is a lower bound on the actual Golden--Thompson majorant, not on physical heat. It covers a genuine two-sided color window, but neither arbitrary anisotropic references after compression nor an additional balance compression. No source occupation of the neighborhood is supplied.

## Every anisotropic harmonic reference before compression

The root's [anisotropic harmonic theorem](../work/core-anisotropic-harmonic-phase-floor.md) resolves the previous uncompressed $\ell\asymp t$ gap and permits all nine frequencies to vary separately. Rotate the actual Pauli two-plane so that every component has norm $x/3$. The same nonnegative ground coefficient and stabilizer packing work with unequal weighted displacements.

The positive coherent expansion has a uniform finite-degree transfer because every Mehler coefficient satisfies $c_i\le1/(2t)$. Completing nine separate harmonic squares then gives

$$
\liminf_{\substack{N\to\infty\\N\ {\rm even}}}
\inf_{\ell_1,\ldots,\ell_9\ge0}
\frac1d\log\mathcal C_N
\ge
\left[
8x-2(\sqrt u+2x\rho+16\rho^2)^2
-\frac{81}{4(x-3\rho)^2}
\right]t
-\frac{27}{2}\log t-C.
$$

The explicit choice $x=31/16$, $u=25/8$, $\rho=1/64$ gives a coefficient greater than $3.12$, with radius strictly below two and a fixed native cap. For domains containing the spin and gauge saturation of this neighborhood, the conclusion covers every positive gauge-invariant quadratic potential with the original kinetic term, including rank-dependent harmonic parameters.

Unbalancing is essential: the balanced Pauli seed used previously fails the all-frequency sufficient inequality. The actual unbalanced seed satisfies it. This rules out a small large-time upper certificate from this precise uncompressed harmonic comparison on the stated domains. Domain avoidance, source occupation and true chronological heat remain different questions.

## Physical heat parameters and a scalar certificate

The [chronological parameter theorem](../work/core-chronological-compressed-phase.md) first checks whether the preceding determinant gain is available at actual heat parameters. The parameters satisfy

$$
a_{\rm h}=\frac{\ell d}{12tN^2\sinh\ell},
\qquad
R_\omega^2=\frac{9t}{\ell\tanh(\ell/2)},
\qquad
a_{\rm h}R_\omega^2
=\frac{3d}{8N^2\sinh^2(\ell/2)}.
$$

At fixed positive $\ell$ and $t\downarrow0$, the Gaussian flag-volume condition forces $\epsilon=O(t^{9/4})$, so the relevant product $a_{\rm h}\epsilon$ tends to zero. At fixed $\omega$ and large $t$, $a_{\rm h}$ itself tends to zero. The formal fixed-radius strong-parameter determinant limit therefore does not automatically provide a physical heat gain.

There is also a finite-rank clipping theorem for the entire variational polar family, including every allowed mixedness clipping. With

$$
\mu=2+\frac{\ell R^2}{2t\sinh\ell},
$$

that family returns one whenever $\mu\le2[C_N(24)^{1/d}-1]$. In particular, for $t/R^2>0.036253$ and large rank, it is clipped for every $\ell$. This does not say the actual gauge integral is one: the Ward bound can remain exponentially small on the same data.

The same note derives a proper compressed heat certificate using the exact coherent Poisson tail, full ball volume, harmonic compensation, color representation dimension and actual worst compressed field value. It optimizes that complete scalar expression over both heat time and reference frequency. On the actual one-sided surviving well, its pressure remains greater than $1.59d$ even after the entire fermion rank entropy is subtracted. The finite Poisson estimate makes this obstruction uniform over rank-dependent times and frequencies.

This last statement evaluates an explicit scalar upper certificate. It is distinct from the actual compressed-comparison lower bound proved by the polynomial seed. Correlated spatial estimates, anisotropic compressed references, further source restrictions and true chronological heat are not ruled out by the scalar optimization.

## Mixedness, entropy and the full inertia

The [thermal inertia theorem](../work/core-thermal-inertia-correlation.md) supplies a new correlation at the original physical time. For $Q_y=\sum_i y_i^2$, $A_{\rm sp}=\sum_i|y_i\rangle\langle y_i|$, and $\Lambda_y=\mathfrak L(A_{\rm sp})$, it derives the exact double-map formula

$$
\mathfrak L(\Lambda_y)X
=N\{Q_y,X\}+2r^2X
-2\operatorname{Tr}(Q_yX)I
+4\sum_i\operatorname{Tr}(y_iX)y_i.
$$

Weighted scalar Jensen then controls the actual thermal commutator matrix:

$$
\mathfrak L(M_y)\succeq32N\eta_y I,
\qquad
\eta_y\ge
\operatorname{sech}^2\left(
t\sqrt{\frac dN\left[
\|Q_y\|+\frac{r^2+2\|A_{\rm sp}\|}{N}
\right]}
\right).
$$

On native cap $M_0$, this is at least $\operatorname{sech}^2(2tM_0)$. It implies a direct joint displacement/thermal comparison by $\mathcal J_y(q,2\eta_y)$, with no positive-part debit or change of Yukawa time. No corresponding Loewner lower bound for $M_y$ itself is asserted.

A sharp scalar concavity relation also gives

$$
\log Z_F
\le8\operatorname{Tr}\log(2\cosh(c\sqrt{\Lambda_y}))
-\frac{\Delta T_y}{16},
\qquad
\Delta T_y=
T_y-16\operatorname{Tr}\operatorname{sech}^2(c\sqrt{\Lambda_y})\ge0.
$$

Here $c=t\sqrt{d/N}$. The coefficient $1/16$ is sharp at small time on actual noncommuting tuples. An exact convergent resolvent expansion of the same free-energy gap retains each curvature entry and its two inertia eigenvalues. The actual entropy excess lies between zero and three times this gap. Alternative lower bounds for the same gap are combined by a maximum, not added.

These are valid configuration-dependent upper estimates for the full thermal density. They do not make the compressed exponential Gaussian or overcome the positive comparison floors by themselves.

## Whole-zero and soft legs in the original stopped current

The [stopped-current theorem](../work/stopped-soft-current-cancellation.md) works on the unchanged canonical forest coefficient $\eta=F_N\Psi$. For each child, let $P$ contain its entire zero kernel and the actual physical image of the compact cluster $K\in[1-\tau,1]$. The stronger compact-source moment estimate supplies the graph domain needed for

$$
B_\alpha=i[Q_\alpha,r^2/2],
\qquad
J_\alpha=PB_\alpha+B_\alpha P-PB_\alpha P.
$$

The actual Ward identity becomes

$$
\boxed{
3(PM_\alpha+M_\alpha P-PM_\alpha P)
=-i[H,J_\alpha]+L_\alpha,
\qquad
\|L_\alpha\|\le C\sqrt\tau/R.
}
$$

All terms involving $[H,P]$ are retained. At $\tau=0$, the remainder is exactly zero, including the ground-to-positive cross legs.

On the ordinary graded product, the complete child-plus-center charge satisfies $T_\alpha^2=H_{\rm tot}$. Its anticommutator with the summed odd primitive is a bounded even operator $D_\alpha$, and

$$
[H_{\rm tot},J_{{\rm sum},\alpha}]=[T_\alpha,D_\alpha].
$$

Testing this form on $T_\alpha\eta=q\eta\Gamma_\alpha+e_\alpha$ cancels the two $q$ terms by the normalized column trace. Only $2\|D_\alpha\|\|\eta\|\|e_\alpha\|$ remains. The complete source is paid by a deterministic enlargement of the original forest floor; no source derivative or replacement coefficient is introduced.

Consequently every stopped-current term touching an exact whole-child zero sector is $o(q)$ at all child ranks simultaneously. For the additional soft cluster on ranks at least $m$, graded square summation gives the relative bound

$$
C\sqrt\tau\,N m^{-4/3}+o(1).
$$

It vanishes for fixed $\tau$ when $m\gg N^{3/4}$. The states remain in the coefficient; the theorem removes their leading signed current contribution.

The hard complementary inputs inherit the total energy budget and have a weighted form gap proportional to $\tau$. Their core observation still costs $R_n^2/\tau$. The remaining obstacle is an actual hard-complement current or capacity estimate with its $R_n^2/N$ scale and energy distribution, rather than an unaccounted exact-zero or near-unit pole contribution.

## A gap on actual complete point multiplets

The [point spin-gap theorem](../work/point-multiplet-spin-gap.md) distinguishes the previous compact kernel test columns from actual complete positive-energy multiplets. In the right Spin(9) type $44$, the bounded spin-source operator $\mathcal C$ has no zero eigenvalue for any physical fermion spin type. A complete Weyl-weight calculation covers integral and half-integral highest weights and all singular walls, and yields $|\mathcal C|\ge1/8$ on that right block.

The actual charge equations force the integrated column Gram to commute with all sixteen Clifford generators. Its right $44$ mass is therefore exactly $44/256$. Hence

$$
\boxed{
\|\mathcal C\Psi\|^2\ge\frac{11}{4096},
\qquad
\operatorname{dist}(\Psi,\ker\mathcal C)^2\ge\frac{11}{64}.
}
$$

This is uniform in rank and energy and does not assume an isometric or irreducible choice of multiplet. The full response still splits into three positive terms: resonant response, other positive-energy polarizations and the exact zero-atom response. They cannot be discarded.

For the complete charge-normal residual

$$
g_{\mathcal C}^2
=\frac1{16}\sum_\alpha
\|(Q_\alpha-q\mathsf R_\alpha)\mathcal C\Psi\|^2,
$$

total resonant cancellation requires $g_{\mathcal C}^2\ge165E/262144$. A quantitative near-window capture bound would follow from $g_{\mathcal C}=o(\delta q)$, but that smallness is unproved. Its exact expression includes both the physical and right Clifford commutators. Their cross correlation remains the missing dynamical input.

## Binary matching at the leakage scale

The [subleading binary theorem](../work/binary-capacity-subleading-matching.md) retains the authorized alternative of one invisible zero mode. A macroscopic continuation of the open component, together with a second finite inner jet, improves the complete inward lift to $\|HE_R\|=O(R^{-3})$. The regular scalar resolvent correction is then $O(R^{-4})$, below the $R^{-5/2}$ matching scale. An actual fast-ground virial cancellation improves the normal return enough to identify the transverse regular coefficient.

The exact sixteen-row matching flow has the form

$$
\mathfrak b_R'+2\ell_R\mathfrak b_R
=-2\|\beta_Rf_R+\bar r_R/2\|^2
+\frac1{32}\sum_\alpha\|r_{\alpha,R}\|^2,
$$

with the common-row residuals flat. The angular derivative cancels from this identity.

Under sustained actual matching $\mathfrak b_R=o(R^{-5/2})$, the previously proved leakage lower bound sharpens to

$$
\int_R^{R+L/\sqrt R}\nu_s\,ds
=\left(\frac{2C_\chi L}{k}+o(1)\right)R^{-3},
\qquad
\frac{A_R}{\sqrt R\,\tau_R^2}
=a_\infty\left[1-\frac4kR^{-3/2}+o(R^{-3/2})\right].
$$

Here $C_\chi=36[1+289(\sqrt2-1)^2]/128$ and $a_\infty>0$; $\tau_R$ is the formal completed datum's trace norm. The angular coefficient cancels in the final scalar capacity correction. The correction is integrable and compatible with invisibility. This explains why the established leakage does not force a strict leading coefficient or matching-cost floor.

## Remaining target

The actual compressed polynomial seed now prevents a class of isotropic harmonic phase certificates from closing on a genuine interior color patch. The uncompressed result covers every gauge-invariant anisotropic harmonic potential. A true chronological estimate, a sufficient anisotropic compressed estimate, an additional valid balance restriction or actual source avoidance would need new information.

The rank route has paid all whole-zero current legs and a quantified large-child soft cluster. Its hard complementary current remains. The point route has a positive total variance, while resonant near-energy capture remains open. The binary route has sharp compatible saturation laws, while global prevention of pole cancellation remains open.

The original canonical domain, all Spin(9) types, both fermion parities and strictly increasing-rank exact positive-eigenvalue quantifier are unchanged.

## Provenance

The root, four route leads and two focused lead agents developed seven derivation notes, with narrow helpers where useful. Root read every completed note for synthesis. The new arguments use stated own-unit inputs; no new external theorem was imported. Only affected earlier interfaces receive forward notices, and unchanged proofs were not broadly re-audited.

Focused diagnostics support the written calculations: twelve small thermal matrix cases, 140 exact spin-weight cases and the SO(9) contraction, rational positive-margin checks for both harmonic patches and the scalar certificate, and new source/rank exponent checks. These are not numerical spectral certificates or independent mathematical certification. The Markdown style skill remains applied. No AGENTS file was changed, AGENTS2.md was not read, and no other research unit or forum was consulted.

## Documentation check

Scoped checks passed for eight complete new Markdown files and additions to nine existing files: 79 local links to 35 targets, ten explicit heading anchors, 222 display pairs and 203 unique ordered equation tags. Raw UTF-8/control-byte and final-newline checks preceded normalization of only new prose joins. Scoped whitespace, math delimiters and braces, nested environments, paired delimiter commands, tables and command escapes passed. Every new derivation was read by root for synthesis. These are document-integrity checks, not independent mathematical certification or a numerical spectral certificate.

## Publication

Research commit [265c371](https://github.com/TheorySwampland/bfss-matrix-model/commit/265c37133105f27c5da7ba01794768c995357602) contains exactly seventeen designated unit files. Its staged and committed manifests and scoped whitespace checks passed. It was pushed to origin/main and verified as an ancestor of the freshly fetched remote branch; the own-unit worktree was clean before this publication record. Every route lead and helper completed. Parallel changes were preserved, and no forum publication occurred. Publication metadata is checked separately. The original existence question remains unresolved and the research goal remains active.
