# Fixed weak-dimension Gibbs localization review

The [fixed weak-dimension Gibbs localization proof](multiweak-centrifugal-gibbs37.md) passes the complete-source audit. Lacia read every paragraph and all 23 numbered displays of the main source, the complete 26-display [coarse-rounding dependency](fixed-weak-coarse-rounding37.md), and the complete 34-display [coarse geometry and physical-transfer dependency](coarse-block-normal-transfer37.md). The explicit half-density formula, smaller physical cone, final rounding corollary, finite cascade, and ordinary domain passages were included.

This is shared development followed by a separate complete-source audit. The reviewer checked the proposed centrifugal decrease, actual-state entropy argument, relative-scalar identity, canonical grouping, and scale orders during development, then read the assembled proofs. It is not a claim of discovery without prior knowledge of the construction. No substantive correction was required.

## Display check

| Display | Check |
| --- | --- |
| (1) | The original charged multiplicity space, full fermion fiber, kinetic coefficient, scalar mass, and signed interaction are retained. The inertia acts on traceless Hermitian matrices, and the fixed index exists at sufficiently large rank. |
| (2) | The conclusion is uniform in the stated compact inverse-temperature interval and representations of adjoint degree at most \(BN\). The weak dimension is fixed. |
| (3) | The displayed probability estimate follows from the diffuse and tube branches with constants independent of \(A\). All five error rates vanish at fixed \(A\), after which \(A\) may tend to infinity. |
| (4) | The cited actual-Gibbs energy theorem and coercivity control \(T,V,NR_X^2\) in the original unrestricted charged state. No conditional state is substituted for it. |
| (5) | The spectral strong threshold is \(g=F/(2N)\), and the coarse base gap is \(G=g/2\). Their distinction is retained in every radius and form estimate. |
| (6) | The four cutoff squares sum to one. The weak-space concentration is defined only on the separated overlap, and the products extend by zero without a global eigenbasis or minimizing vector. |
| (7) | The weak-gradient rows give physical IMS costs \(C/e\), \(C/F\), and \(CNK/F\). The strong-eigenvalue cutoff is included. The last indicator inequality holds also at the stated closed thresholds. |
| (8) | The soft Hardy floor is \(NK/(10\varepsilon)-C_\ell K\log^2(2K)/g\). At each fixed \(A,\ell\), its subtraction is eventually at most half the \(AN^2/10\) term. Kinetic IMS gives the displayed actual branch probability. |
| (9) | The rounding theorem is applied with weak energy \(2\varepsilon\), explaining both its smallness condition and \(2A_\ell K\varepsilon\) displacement. Its attained endpoint is truly normal, with the required large and cross gaps. No internal small-block gap is assumed. |
| (10) | Jacobi and true coarse normality give \(\mathcal I_Xt_0=\mathcal I_Yt_0\). Splitting by the original tuple's actual low spectral projector gives the sharper rank-dependent radius without assuming alignment of \(t_0\) with that projector. |
| (11) | The source radius is at most \(a_k/\sqrt2\). Both source and image lie eventually inside \(\sqrt G/128\), the physical cone, which is strictly inside the canonical tube. No additional radial cutoff is used. |
| (12) | The explicit half-density has the correct source-to-target Jacobian ratio. The flat radial identity retains angular derivatives and gives the stated \(3/16\) gain with the original factor \(1/(2N)\). |
| (13) | The complete coarse metric and both density drifts use only the cross gap after the chart is constructed. Their bounds are \(Cnk/G\) and \(CNnk/G\), with every small-block tangent direction retained. |
| (14) | A scalar radial shift commutes with the full metric normal connection. Comparing only the horizontal square preserves coefficient one on the negative vertical contribution. |
| (15) | Choosing \(\eta=a_k/\sqrt G\) gives the stated rank-dependent relative and scalar allowances. The latter consume at most half the gain uniformly in \(k\ge1\). |
| (16) | The quartic, mass, and full-Fock Yukawa estimates retain the original signs and normalization. The displacement has norm \(a_k\). |
| (17) | After scalar geometric absorption, the gain is \(3/32\). The remaining positive errors use the actual kinetic and multiplication forms; they are not absorbed into a scalar estimate for arbitrary states. |
| (18) | The canonical coarse rank is locally constant, and its restriction adds no gradient. There are at most \(\lfloor N/2\rfloor+3\le2N\) branches. |
| (19) | Cutoff pinching and mixture concavity give the entropy lower bound. Each \(U_k\) is one isometry on its whole source union and preserves coherence there. No internal-type or flag multiplicity is introduced. |
| (20) | Exact IMS and unchanged multiplication give the two branch sums. The weights remove \(k\) from the relative kinetic coefficient and displacement while leaving \(w_kk=\sqrt k\ge1\). |
| (21) | The energy difference uses the original actual moments. The weighted Yukawa scalar is \(O(N\sqrt e)\), below the displayed interaction allowance. All cutoff costs remain included. |
| (22) | Gibbs minimality has the correct sign, and \(\beta_->0\) pays the entropy term. The physical IMS cost reduces to the displayed \(N^{-2}+Ae^2/(NF)\) bound. |
| (23) | The first crossing of the finite threshold chain gives the pointwise indicator union. A finite sum of uniform vanishing probabilities proves the cascade, without a growing-index claim or an assumption on the probability of its first condition. |

## Coarse dependency

The rounding proof recurses only on the large child's weak count. Its restricted mixed-form argument first transfers the entire weak spectrum and concentration to the initial two-block tuple. The child index is strictly smaller, its next eigenvalue exists, and the recurrences

\[
A_\ell=64+8A_{\ell-1},\qquad B_\ell=4+4B_{\ell-1}
\]

pay the orthogonal displacement and accumulated small rank. The rectangular square-root argument excludes every weak attachment to the retained large block without assuming a cross multiplicity. The final constrained minimum has inactive gap constraints; its first variations give true coarse normality. The relative-scalar argument is consequently applied to the final endpoint, not to an intermediate grouped competitor.

The added rounding corollary (26) also passes: the strong spectral projection error is at most \(\sqrt{2\varepsilon/g}\); concentration then gives \(\|t_0\|_{\rm op}>1/\sqrt{2K}\), hence \(k<2K\) and \(\ell<4K^2\). The main source deliberately retains the weaker \(B_\ell K\) cap, which is sufficient and remains valid.

The geometry proof establishes two different facts and keeps them separate. For fixed \(k\), projection rounding and the uniform conjugation remainder prove nearestness in all of \(\mathcal R_k\), including ungapped or singular competing tuples. For different permitted small ranks, rounding each large projector into the other base's coarse algebra gives both rank inequalities and hence equality whenever the bases are closer than \(\sqrt{G/2}\). Their smaller normal tubes are therefore disjoint. No nearest-point property in the unrestricted union of all rank loci is inferred.

The local associated-bundle chart retains every block-diagonal coefficient variation. The cross gap gives an injective differential, and nearby projection alignment proves embeddedness. Changes in the small block's internal commutant are ordinary points of this coarse chart. The physical appendix retains the full two-block shape, the exact normal determinant, both density drifts, and the original induced base measure. Its cone \(\sqrt G/128\) is correctly imposed in the main source.

## Radius and gain

For the main source's actual spectral thresholds,

\[
E_0=\frac{N}{(N-k)k}\rho^2,\qquad
E_0\le2\varepsilon+\frac{4\rho^2}{g}E_0.
\]

The preliminary rounding radius makes \(\rho^2\le g/8\), so \(\rho^2\le4k\varepsilon\). This step does not differentiate the weak projector or identify it with a commutant of the base.

With \(a_k^2=8ke/N\), \(D=16(N-k)k\ge8Nk\), and \(r<a_k\), the scalar centrifugal coefficient gives

\[
\frac{c_D}{2N}
\left[r^{-2}-(r+a_k)^{-2}\right]
\ge\frac{3D^2}{128Na_k^2}
\ge\frac3{16}\frac{N^2k}{e}.
\]

The angular contribution has the same favorable sign. The complete physical comparison preserves this negative term and adds only

\[
C\sqrt{\frac{ke}{F}}\,T
+CN^2\left[\frac{k}{F}+\frac{\sqrt k}{\sqrt{eF}}\right].
\]

The scalar terms divided by \(N^2k/e\) are at most \(C[e/F+\sqrt{e/F}]\), independently of \(k\). Absorbing them leaves \(3/32\); the remaining relative kinetic term is paid only after returning to the actual Gibbs state.

## Canonical map and entropy

At fixed \(k\), the radial map preserves the uniquely determined coarse base. Injectivity of the fiber map and the canonical tube therefore give one isometry on the entire permitted source, including all internal small-block degenerations. Different strong rank tubes have disjoint images. There is no sum over alternative flags or internal commutant descriptions of one configuration.

For the actual cutoff branches, the cutoff isometry and its finite pinching give

\[
\sum_a p_aS(\tau_a)\ge S(\rho_E)-H(p_a).
\]

The mixture \((1-w_k)\tau_{t,k}+w_kU_k\tau_{t,k}U_k^*\) has entropy at least \(S(\tau_{t,k})\). Final mixture concavity then loses at most \(\log(2N)\). Orthogonality between transported and unchanged densities is unnecessary. Every trial stays on the same original charged Hilbert space.

The weights obey \(w_ka_k=\sqrt{8e/N}\) and \(w_k\sqrt{ke/F}=\sqrt{e/F}\), while the negative coefficient is at least \(3N^2/(32e)\) times the total tube probability. Thus the moment bounds in (4), rather than a branchwise Gibbs replacement, give (21) and (22).

## Domain and parameter

Positive cutoff truncation places each product in its ordinary open Dirichlet domain. The spectral and concentration functions have the stated weak gradients on the separated overlap. Compactly supported tube vectors split by the locally constant coarse rank without an interface derivative; form closure gives the unrestricted cutoff statement.

At each fixed rank the normal origin has codimension \(16(N-k)k>2\). Capacity approximation and scalar Hardy control justify the flat identity and its retained inverse-square difference on the full source form domain. The translated half-density has zero trace on its new inner boundary. The full kinetic bound, compact-base exhaustion, gauge averaging, and ambient zero extension give the original target form domain. Every fermion and external-carrier direction remains present.

Kinetic IMS and the actual positive moments give finite branch form means; the transported bound gives finite image means. Fixed positive mass provides finite entropies through the confining heat comparison. The pinching, concavity, and Gibbs variational steps therefore involve finite-energy, finite-entropy states.

The parameter \(A\) enters explicitly through \(K=Ae\) and the IMS term. Its other effects change only the eventual rank at which rounding, cone inclusion, \(a_*\le1\), and the diffuse-floor absorption hold. The smaller bad-branch IMS term is covered by the rates in (3). Taking \(N\to\infty\) at fixed \(A,\ell\), followed by \(A\to\infty\), is justified. No uniform estimate for growing \(\ell\) is asserted.

## Scope

The conclusion is an actual position-probability estimate with the original unrestricted charged Gibbs denominator, at fixed positive mass and the stated inverse-temperature interval. The finite cascade is a valid additional consequence. The final scope correctly leaves growing weak dimension, conditioned corner states, high-gap-region occupancy, the unrestricted charged heat comparison, and the prescribed rank, mass, and low-temperature limits unresolved.

## Accepted source

The final source changes only its verification paragraph relative to the completely audited version with SHA-256 `cd3947d36717c7e970d239716e587a0d55ded3d744cca54350b8ad1428fc8fcf`; reconstructing that paragraph reproduces this hash exactly. Lacia checked the final paragraph against the completed reads and reread this entire review against the accepted source. Root separately reported a complete read and acceptance of the main proof, both dependencies, the physical-cone clarification, and this complete review. The final verification account therefore records completed work. No mathematical change followed the complete-source audit.

The accepted SHA-256 values are:

| File | SHA-256 |
| --- | --- |
| [Main proof](multiweak-centrifugal-gibbs37.md) | `346123a6ad0d6a01cbf655f4f985b9586da2333a577dc550faf892f0e7122bf3` |
| [Coarse rounding](fixed-weak-coarse-rounding37.md) | `c90dbb97a1002cce7877226c2a1e090694686a15f444abca18c7fb0c2b9cf439` |
| [Coarse geometry and physical transfer](coarse-block-normal-transfer37.md) | `ef38c1e0d674b0f7811bb0f77a186b8852547449e5faaa832a338ec782fd75d9` |
| [Coarse geometry and transfer review](coarse-block-normal-transfer-review37.md) | `6384d1bc7a1973ba0d89e87439971f32e007fa0ae92f06fd20ee347cb7d643dc` |

The main proof and this sole complete-source review are frozen after this verification record.
