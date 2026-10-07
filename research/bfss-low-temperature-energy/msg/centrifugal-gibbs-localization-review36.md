# Centrifugal Gibbs localization review

The [centrifugal localization proof](centrifugal-gibbs-localization36.md) passes the full-source review. Lacia read every paragraph and all sixteen numbered displays, including the ordinary Dirichlet, entropy, representation, parameter, and final-scope statements. The exact final normal-distance estimate and the positive actual-Gibbs moment input were checked against their original sources.

This is shared development followed by a complete assembled-source audit. The reviewer independently checked the proposed radial decrease, rank weighting, cutoff normalization, and entropy mechanism during development, then reread the complete source. It is not a claim of discovery without prior knowledge of the construction. No substantive mathematical correction was required.

## Display check

| Display | Check |
| --- | --- |
| (1) | The Hilbert space, original kinetic coefficient, scalar mass, complete fermion fiber, external representation, and ordinary multiplicity trace remain fixed. No extra carrier dimension enters. |
| (2) | The stated scope is \(e_N\to\infty\), \(e_N,F_N=N^{o(1)}\), and \(F_N/e_N^3\to\infty\). The proof's large-rank thresholds may depend on the sequences and on fixed \(A\). No broader scale theorem is asserted. |
| (3) | The probability uses the original unrestricted interacting Gibbs state. The uniformity in inverse temperature and in representations of degree at most \(BN\) comes from the same actual-state moment bound. |
| (4) | Every displayed rate follows from (9) and (16). Its constant is independent of \(A\); the explicit \(A\) term and the threshold dependence are retained. The iterated choice of \(N\), then \(A\), proves (3). |
| (5) | The cited actual charged-Gibbs energy estimate and coercivity bound all three positive quantities \(T,V,NR_X^2\) by \(C_{m,I,B}N^2\). No conditioned density is substituted for this Gibbs state. |
| (6) | These scales give \(K\varepsilon/g=2Ae^2/F_*\to0\), \(\varepsilon/g=2e/F_*\to0\), and \(K=o(N)\), at each fixed \(A\). |
| (7) | The four squared cutoffs sum to one. On the target event the first two vanish and \(\chi_b^2+\chi_t^2=1\). The lowest eigenvector is needed only on a separated spectral region; its operator norm is independent of its local sign. |
| (8) | The physical IMS factor is \(1/(2N)\). The low, strong, and eigenvector cutoffs contribute \(C/e\), \(C/F_*\), and \(CNK/F_*\), respectively. The strong-gap cutoff has not been omitted. |
| (9) | The existing Hardy integrand has coefficient \(81NK/(128\lambda_1)\). On \(\lambda_1<2\varepsilon\), its floor is exactly \(81NK/(256\varepsilon)=(81A/256)N^2\). |
| (10) | The canonical nearest base retains \(r^2\le4pq\,\lambda_1/N\). With \(pq=k(N-k)\), this gives \(r^2<8k\varepsilon=a_k^2\) and \(D=16pq\ge8Nk\). |
| (11) | Radial half-density translation leaves the radial derivative norm unchanged and decreases both inverse-square terms. The stated \(3/16\) coefficient follows from \(r<a_k\), \(c_D\ge D^2/16\), \(D\ge8Nk\), and \(a_k^2=8ke/N\). |
| (12) | Retaining \(pq\), rather than replacing it by \(NK\), in the existing geometry gives the stated relative coefficient and both additive allowances. Replacing the horizontal source form by \(T+|V_J|\) preserves the negative vertical term. |
| (13) | The geometric scalar allowances consume at most half the gain, leaving \(c=3/32\). The original quartic, scalar-mass, and full-Fock Yukawa comparisons have the correct signs and powers of \(N\). |
| (14) | The trial density is normalized and remains on \(\mathcal H_E\). Cutoff pinching and mixture concavity give the stated entropy lower bound even when transported images overlap. Rank splitting introduces no new gradient. |
| (15) | The identities \(w_k\sqrt{ke/F_*}=\sqrt{e/F_*}\), \(w_ka_k=\sqrt{8e/N}\), and \(w_kk\ge1\) remove rank dependence from the positive allowances while retaining a probability-weighted negative gain. Full Hamiltonian IMS adds only the displayed cutoff cost. |
| (16) | Gibbs minimality has the correct sign. The inverse-temperature lower endpoint pays the entropy term. The IMS estimate reduces to \(C[N^{-2}+Ae^2/(NF_*)]\), since \(F_*/e\to\infty\). |

## Normal endpoint

The stronger distance in (10) is established at the actual nearest normal base. In [the rank-adapted source, (12)](high-charge-one-weak-heat30.md), the initial projection \(B_0\) has cross spectral gap at least \(\kappa/2\), so

\[
|X-B_0|^2\le\frac{4pq}{N}\lambda_1.
\]

The next paragraph and (13) minimize over the complete reducible locus, prove that the unordered ranks are preserved, and retain this inequality for \(B\). Thus the proof does not assign the initial projection's distance or ranks to an unrelated nearest base.

The scale conditions also put the full selected branch and its image in the existing injective cone:

\[
\max_{k\le32K}a_k^2\le\frac{256Ae^2}{N}\longrightarrow0,
\qquad
\frac{\max_k a_k^2}{g}\le\frac{512Ae^2}{F_*}\longrightarrow0.
\]

The cutoff transition shells are included in \(r<a_k\). No additional hard radial boundary or chart label is introduced.

## Energy and entropy

The exact flat decrease is

\[
-\frac1{2N}\int
\left[r^{-2}-(r+a_k)^{-2}\right]
\left(|\nabla_\omega v|^2+c_D|v|^2\right).
\]

The two scalar geometric errors in (12), relative to \(N^2k/e\), are bounded by

\[
C\left[\frac e{F_*}+\sqrt{\frac e{kF_*}}\right]
\le C\left[\frac e{F_*}+\sqrt{\frac e{F_*}}\right].
\]

They are absorbed before introducing the weights, uniformly in \(k\) and \(A\). For fixed \(A\), the remaining interaction bound uses only \(a_k\le1\) and the positive actual moments in (5). The weighted Yukawa allowance is \(O(N\sqrt e)\), which is smaller than the displayed \(O(N^2\sqrt{e/N})\) allowance. Its sign has not been replaced by an assumed cancellation.

For entropy, the cutoff isometry preserves the original spectrum. Pinching into \(L\le\lfloor N/2\rfloor+3\le2N\) branches gives

\[
\sum_a p_aS(\tau_a)\ge S(\rho_E)-H(p_a).
\]

Each rank branch is replaced by \((1-w_k)\tau_{t,k}+w_kU_k\tau_{t,k}U_k^*\), whose entropy is at least \(S(\tau_{t,k})\). Concavity for the final mixture gives (14). This argument applies to the actual cutoff branches of \(\rho_E\); it neither assumes that a branch is Gibbs nor changes the external representation. Randomization inside each branch requires no additional entropy label.

## Domain

The ordinary Dirichlet argument uses positive cutoff truncation inside the relevant open set, followed by invariant approximation and form closure. The eigenvalue cutoffs are locally Lipschitz: \(\sqrt{\lambda_j}\) is a singular value of \(L_X\), and \(\|L_{\Delta X}\|\le2|\Delta X|\) gives \(|\nabla\lambda_j|^2\le16\lambda_j\) almost everywhere. The eigenvector cutoff is used only where the first eigenvalue is separated.

The canonical rank is locally constant on the larger tube. After Dirichlet approximation, restricting a compactly supported tube vector to its rank components adds neither a derivative nor a new boundary term. The normal origin has codimension \(D>2\); local capacity approximation and the existing full kinetic estimate extend the radial map to the source form domain. Its translated half-density has zero trace at the new inner boundary. The original target form domain follows by the same compact-base exhaustion and ambient zero extension used in the source radial theorem.

Kinetic IMS and (5) give finite positive form means for the actual branches. The transport estimate gives finite image means. Fixed positive mass supplies the confining heat comparison needed for finite entropies. Consequently the pinching, concavity, and Gibbs variational steps are within their finite-energy, finite-entropy domain.

## Parameter and scope

The constants in the local geometry, interaction, and cutoff bounds do not depend on \(A\). Increasing \(A\) changes the admissible rank range and the rank threshold at which rounding, cone inclusion, and \(a_k\le1\) hold. The only surviving explicit cost is the displayed \(Ae^2/(NF_*)\), in addition to the favorable \(C/A\) Hardy bound. The smaller bad-branch IMS term is absorbed into the same displayed rates.

The theorem is uniform for the original charged Gibbs states at fixed positive mass and on the stated compact inverse-temperature interval. It proves the separated event in (3) has vanishing probability. The final scope correctly leaves its complement, higher inertia-gap localization, an unrestricted charged heat comparison, the prescribed rank and mass limits, and the low-temperature coefficient unresolved.

## Reviewed source

The final source was reread after the prose clarifications, explicit singular-value argument, and completed-read verification paragraph were incorporated. The substantive proof was unchanged.

After the parent reported its completed, passing read, the source's final provenance sentence was updated to record that result. Reverting exactly that sentence reproduced the previously reviewed SHA-256, verifying that no other source content changed. This final provenance-only update was checked, and the reviewed source and this sole review were then frozen. The final source SHA-256 is:

```
3dc297237815d16e6f18097bd572d308ce727acaa36c28025f13550af76bba64
```
