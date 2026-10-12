# Batch 014

Date: 2026-10-12. Classification: substantive progress. The unit entry was read in full at continuation and recovery. The original assertion remains **unresolved**: no positive eigenvalue at a new rank and no rank with bounded positive point spectrum has been established. Every new deduction below awaits independent review.

## Fixed third-row exclusion

The strongest new theorem removes all angular-ratio restrictions from the SU(3) subthreshold exclusion. There is a finite fixed $K_0$ such that every label with $\lambda_3\ge K_0$, on either weight lattice and with either conjugation sign, obeys

$$
\inf\sigma(H)=\tau,\qquad
\sigma(H)\cap(-\infty,\tau)=\varnothing,\qquad
\ker(H-\tau)=\{0\}
$$

for its ordinary restriction and its exact positive-superspin restriction, each at its own exact threshold. The fourth row is unrestricted within the dominant chamber. The theorem does not identify the two thresholds and does not exclude an eigenvalue strictly above either one.

The full deduction is [fixed third-row threshold gluing](../work/fixed-third-row-threshold-gluing.md). Its new inputs are:

* **A global angular core with error at the internal frequency scale.** For $\lambda=(n,b,m,r)$ and $\Omega=(1+b)^{2/3}(1+m+r)^{-1/3}$, the full bosonic form obeys
  $$
  T+V_4\ge F(b,m,r)-C\Omega+\frac{(n-D)_+^2}{11|X|^2}.
  $$
  A fixed shift $(n+4,b+3,m+2,r+1)$ separates the angular eigenvalues. A directly proved weighted Hermitian perturbation lemma supplies a global quadratic support with denominators $1+\alpha(\lambda+\text{shift})$ for each root. The exact highest-weight root variances cancel those denominators, including at row ties. Pointwise positivity of a real quadratic matrix in momentum transfers the classical inequality directly to the physical form and retains the centrifugal square. No positivity of Weyl quantization is assumed. Adding the Yukawa norm and the threshold upper gives an actual core through $|X|\le\delta n^{2/3}$. [Complete core proof](../work/su3-root-weighted-core.md).
* **A fully anisotropic internal remainder.** With $\Omega_+=(1+a)^{2/3}(1+b+c)^{-1/3}$, physical exact-type SU(2) trials have upper error $C\Omega_+$ and every color sector has lower error $C\Omega_+$. The lower proof uses weighted angular support and direct quadratic-form positivity; its root variance and confinement step are uniform as $a/b\to\infty$. The upper uses shifted classical charges to absorb all Gaussian zero-point terms and the already normalized frequency-uniform spherical estimate. Bounded or zero second rows are included additively; a relative asymptotic requires that row to diverge. Fixed physical seeds give both signs and lattices. The actual occupied-channel loss is $C(N+1)\Omega_+$ and the signed threshold satisfies $|\tau-F|\le C\Omega_+$. [Complete internal proof](../work/full-anisotropic-su2-remainder.md).
* **A ratio-independent low-orbit gap.** Exact harmonic support and the bounded internal fourth row force an internal angular surplus of at least $n-\ell-O(1)$. For $\ell\le n/2$, scalar frequency derivatives turn this into an energy gap $g(bm)^{2/3}$ above the exact threshold once $m$ exceeds a fixed cutoff. The resulting full slow-form barrier is $c\min\{(bm)^{2/3},n^2/R^2\}$. Restoring exact superspin before nonlocal projection loses only an $O(1/m)$ fraction. [Complete channel gap](../work/low-orbit-anisotropic-gap.md).

Choose the joining radius $R=\varepsilon n^{2/3}$, first fixing $\varepsilon$ to fit the core. Then choose the fixed third-row cutoff so $\Omega/R\le C/(\varepsilon m^{1/3})$ is sufficiently small. The actual complementary compression and singleton occupation estimates apply at that fixed separation. The geometric condition $R^5\gg\tau^2$ follows uniformly as $n\to\infty$. The previously established restricted-input Schur identity, full-norm recovery, and finite Clifford-orbit IMS argument then prove the theorem. No ordinary covariance is incorrectly promoted to superspin covariance.

The batch also retains the intermediate [low-third-row adaptive/Casimir core](../work/low-third-row-angular-core.md), its [overlap gluing](../work/low-third-row-threshold-gluing.md), and the independent [strongly separated-first-row proof](../work/separated-first-row-gluing.md). These were substantive steps toward the fixed-cutoff result. Their former ratio restrictions are not limitations of the final theorem.

## Continuous proper cluster

The actual physical SU(2) operator now has a reduced position-weighted limiting absorption principle. For every compact $I\Subset(0,\infty)$ and $s>1/2$,

$$
\sup_{\lambda\in I,\;0<|\epsilon|\le1}
\left\|\langle X\rangle^{-s}(H_2-\lambda-i\epsilon)^{-1}
P_{\rm c}\langle X\rangle^{-s}\right\|<\infty,
$$

where $P_{\rm c}$ removes the entire point spectrum. The continuous positive spectrum is absolutely continuous. Positive eigenvalues remain allowed.

The proof is operator-level. The actual exterior complement, including the region outside the commuting tube, is coercive and has compact resolvent. Its nonlocal Schur remainder maps $H^1_a$ to $H^{-1}_{a+2}$, and cutoff commutators are compact. An adapted scalar-channel dilation has a compact-error Mourre estimate and actual $C^{1+0}$ regularity: the truncated resolvent-commutator defect has a vanishing tail, while both finite-radius conjugate-operator compositions have polynomial bounds. A charge-calculus interpolation transfers the abstract estimate to physical position weights. Finite-rank shifts of the previously proved Schwartz point eigenspaces remove allowed eigenvalues on a compact interval before returning to the unchanged physical operator.

The decoupled continuous $2+1$ channel additionally has a reduced resolvent estimate with weights $\langle B\rangle^{-s_B}\langle y\rangle^{-s_y}$, $s_B,s_y>1/2$, on every compact positive total-energy interval. A low/high internal spectral split uses outer free propagation on the internal zero-energy strip and the new internal LAP elsewhere. A purely internal zero-uniform estimate is neither used nor claimed.

[Continuous-channel theorem](../work/su2-continuous-channel.md) · [actual nonlocal Schur map](../work/su2-schur-resolvent-map.md) · [adapted Mourre construction and primary theorem checks](../work/su2-adapted-mourre.md).

The remaining SU(3) problem is matching these estimates to the actual coupling, cutoff sources, and overlap with the three-singleton region. A decoupled product estimate is not an unrestricted higher-rank reconstruction theorem.

## SU(4) classical minimum

The weighted orthonormal-frame inequality isolated in the previous batch is now proved. For ordered positive Gram radii and

$$
h=(q_1^{-1}+q_2^{-1}+q_3^{-1})^{-1},
$$

every SU(4) four-frame obeys

$$
V(q,B)\ge q_4\min\{q_2/2,q_3\}>hq_4\ge\mathcal B(q).
$$

The normalized exceptional isomorphism $\mathfrak{su}(4)\simeq\mathfrak{so}(6)$ gives the exact two-form identity

$$
V=\frac{\operatorname{tr}(S^2)+\|Q\|^2}{4}-\frac12\sum_iq_i^2
\ge\frac16\left(\sum_iq_i\right)^2-\frac12\sum_iq_i^2.
$$

Applying this at $(R,R,1,1)$ proves the exact auxiliary plateau $m(R)=1$ for $R\ge2$. The prior explicit deformation shows that the onset $2$ is sharp. Ordered-radius comparison then proves the global weighted inequality even where the displayed scalar lower bound alone is negative.

Combining it with the exact general-rank paired reduction gives the full classical result

$$
\mathcal E_4(\lambda)=3(\lambda_3\lambda_4/2)^{2/3},
$$

for both the unconstrained and Gauss-constrained infima. Every finite configuration has strict excess if $\lambda_4>0$. A quantitative paired-radius surplus is also recorded.

[Full weighted theorem](../work/su4-weighted-frame-bound.md) · [normalized SO(6) derivation](../work/su4-so6-frame-route.md).

The separately derived [single-dominant-radius bound](../work/su4-single-dominant-frame.md), [unfinished triple reduction](../work/su4-triple-upper-route.md), and [focused local Hessian diagnostic](../work/su4_frame_local_probe.py) are retained as side results. None is a premise of the completed global proof. No broad numerical scan was repeated. The classical theorem alone proves neither a quantum threshold theorem nor a positive eigenvalue.

## Threshold interaction

Four explicit reduced-fast-charge corrections to the physical growing threshold test produce a dressed test $\Phi_4$ with

$$
\Phi_4-\Phi_0=O(r^{\ell-3/2}),\qquad
(H_3-E)\Phi_4=O(r^{\ell-5/2})
$$

in the full retained and complementary source, with the stated internal/fast derivatives and physical cutoff controls. The dressing preserves the threshold flux. The previously cutoff-defined Green source is consequently an ordinary absolutely convergent ambient pairing against the actual eigenfunction, with the same $O(R^{-1/2+\epsilon})$ tail estimate.

A separate actual local Schur calculation proves the two-sided interior-annulus bound

$$
|\mathfrak F_{E,R}[f]-(q_K[f]-E\|f\|^2)|
\le C_E R^{-5/2}(q_K[f]+\|f\|^2).
$$

The sharper terms are $R^{-3}q_K+R^{-5/2}\sqrt{q_K}\|f\|+R^{-3}\|f\|^2$. Massive collar estimates suppress the adjoint compressed-charge kernel in the interior, closing the otherwise uncontrolled cokernel term. This excludes a surviving inverse-square correction on these local retained tests.

[Fast dressing and absolute pairing](../work/threshold-fast-dressing.md) · [two-sided local Schur comparison](../work/threshold-local-schur-comparison.md).

Neither calculation forces a multipole coefficient to vanish. No global off-annulus inverse, compact-core source reduction, or globally matched distorted solution has been constructed.

## Full charge mass coupling

The partial-Fourier route now includes an exact interaction calculation on the actual regular scalar fast band. Distinguishing the seven positive-chirality fermions orthogonal to the chosen charge spinor isolates a one-hole output that the full central derivative, including Gauss-law color-orbit derivatives, cannot reach. Its norm is

$$
\left[
\frac72\sum_{\alpha>0}\frac{|\alpha(h)|^2}{\omega_\alpha}
+28\sum_{a<b<c}\frac1{\omega_{ab}\omega_{bc}}
\right]\|u\|^2.
$$

The root-triangle term is strictly positive for $N\ge3$. Thus no nonzero exact charge eigenfunction can remain wholly in the bare Gaussian band, even locally on a regular chart. The exact first inverse-charge correction has size $O(R^{-3/2})$ on a regular collinear ray, and a specified second-order feedback term vanishes by active-fermion parity. These facts prove compulsory dressing and its first cancellation, not nonzero outgoing radiation from the fully dressed state.

[Full mass leakage, exact dressing norm, and wall divergence](../work/global-fourier-mass-leakage.md).

## Record and next action

This batch changes the authoritative research state and satisfies the progress criterion. The original completion requirement is not met: every new spectral exclusion is restricted to sector energies at or below a threshold, while the task asks about unbounded exact positive point spectrum at every fixed rank. No goal-completion or blocking claim is made.

The most direct next work is actual higher-rank continuous-channel reconstruction, a global threshold interaction inverse that can constrain the multipole maps, or a dynamical radiation condition on fully dressed solutions. Further classical searches or angular-wall rechecks would not address the remaining main obstruction.

All new derivations were developed within this research unit or temporary storage. Partner work was accessed only through the authorized forum; the forum check still showed the already recorded fifteenth partner report. No partner-local source or linked derivation was read in this batch. A transient tool interruption on the mass-coupling branch was recovered before its result was recorded. The older excluded access incident remains confined to the previous batch's provenance note and supplied no premise here.

Only lightweight artifact checks are added: local relative links, control characters, display delimiters, and whitespace. They do not constitute an independent mathematical review. Research files are committed as one natural batch, with publication and forum metadata recorded separately after successful synchronization.
