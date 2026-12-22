# Fiftieth research batch

## Outcome

**Physics Atlas #70 remains unresolved.** Seven new notes give actual positive-endpoint exclusion, a negative-endpoint descendant constraint, diffuse horizontal uncertainty, an explicit shrinking-threshold scalar frame, actual quadratic fast-line capture, a charge-level mass response, a global binary onset and stronger forest source transport. The derivations are complete within their stated scope and await independent review. The remaining obstacles are canonical mass-order comparison, diffuse-sector control, rank growth of the exterior radius, the leading forest scalar/phase integral and exact spectral-atom retention.

The preceding publication is classified as substantive progress. The full [ENTRY.md](../ENTRY.md) was reread. The prescribed canonical operator, physical domain, all Spin(9) types and both fermion parities remain in scope. The original goal remains active.

Use $d=N^2-1$, $h=d^{-1}$, $s=\sqrt{d/N}$ and $\lambda=hs$. The normalized mass window has energy $O(h^{5/3})$.

## Actual endpoint

The [endpoint continuation](../work/core-endpoint-stability.md) now applies to a genuine global or native Dirichlet low-spectral vector $u$, rather than only an algebraic endpoint vector. On a compact annular region with positive scaled potential and bounded $s\mu$, put

$$
a_{\sigma,\beta}=x^{-1}C_\beta+i\sigma\nu^{-1}T_\beta,
\qquad
\mathscr C=f+2x^3V,
\qquad
D_+=\left(\sum_\beta\|\theta_3a_{+,\beta}u\|^2\right)^{1/2}.
$$

For the specified nested physical scalar observations,

$$
\boxed{
\|\theta_0u\|^2
\le C\left(D_++h^{1/3}
+\|\theta_0\mathscr C u\|^2\right).
}
$$

The actual joint-constraint norm tends to zero. A nonvanishing observed probability therefore forces a nonvanishing positive-endpoint defect. The proof closes the formerly missing differentiated-defect bound: the exact commutator of the full Hamiltonian with each normalized annihilator is $O(h)$ on the balanced compact low form. Grade-three spin generators give positively shifted descendant equations, and their double commutator with the Yukawa coefficient gives the coercive norm. No special Pauli configuration, small cross-pair bracket or domain invariance of an endpoint projection is assumed.

The negative branch has an opposite shift and remains possible. Its actual grade-three descendants have squared norm $O(h)$ and form energy $O(h^2)$. If the negative defect and joint constraint tend to zero while the observed norm stays positive, the weighted descendant has squared norm comparable to $h$ and is captured, with controllable relative error, in an energy interval $[ah,Ah]$. This is a statement about the actual spectral measure of a descendant; it is not an eigenstate or a mass-window invariant subspace.

A separate fixed-model construction gives the unconditional upper bound $\lambda_{N,\sigma}\le C_\sigma$ for the complete algebraic endpoint fiber of the specified four-block family. Paired identical real one-particle models have a Gaussian invariant, leaving only a bounded-dimensional unpaired factor. Thus a growing full-fiber gap cannot furnish the desired exclusion. This does not contradict the positive-endpoint theorem, which uses the actual energy and joint constraint. The upper-bound vectors are not asserted to have full stabilizer invariance.

## Diffuse horizontal uncertainty

The [diffuse-core calculation](../work/core-diffuse-algebra.md) uses the scalar curl fields

$$
\mathscr C_{a,ki}=[y_k,\partial_i]^a-[y_i,\partial_k]^a,
\qquad
\mathcal H[z]=h^2\sum_{a,k<i}\|\mathscr C_{a,ki}z\|^2,
\qquad U=s^2v.
$$

Exact divergence and completion of squares give, for every compact $H^1$ vector,

$$
\boxed{
s^2\mathcal H[z]\ge
32\left(1-\frac1{2N}\right)^2
\int\frac{r^4}{U}|z|^2
+\frac{32N-16}{Nd}\|z\|^2.
}
$$

On $s\mu\le M$, an additional bound replaces $r^4$ by $(r^2-hM^2/4)_+^2$ with coefficient $32$. These estimates require no commuting approximation, invariant block or Gauss hypothesis. They remain valid with the complete fermion space as coefficient space.

The accepted actual scalarization estimate bounds the left side on a diffuse mass observation. It therefore supplies an inverse-potential moment and a quantitative bound on the portion where $U/r^4$ is small. A nonzero compact annular observation with bounded potential has horizontal curl cost of order $s^{-2}$. The fermion correction can be of the same order. This cost cannot simply be added to the earlier orbital lower bound without an orthogonal decomposition, and no full Hamiltonian gap or count is claimed.

## Explicit quadratic frame

The [uniform-frame derivation](../work/core-quadratic-uniform-frame.md) replaces the preceding compactness modulus by a quantitative result. For nine Hermitian matrices of combined Hilbert–Schmidt radius at most $B$, with maximum operator-norm commutator $\kappa$, there are commuting Hermitian matrices with no larger individual Hilbert–Schmidt norms and

$$
\max_i\|X_i-Y_i\|
\le100B(\kappa/B^2)^{1/8}.
$$

Adaptive spectral splitting first proves a finite-dimensional bound. A spectral cutoff of $\sum_iX_i^2$ then balances the compact tail, off-block leakage and finite-dimensional error. The final modulus is independent of matrix size. The approximant is only a proof device; the scalar frame itself is intrinsically gauge invariant.

Projecting onto the exact two constraint kernels avoids the extra inverse-gap loss of the old augmented symbol. On the actual quadratic-radius observation, the high/low quadratic support gives peeled rank $O(a^{-2})$, root lengths at least $ca^3$ and a good spinor cap margin $ca^{2/3}$. The resulting frame satisfies

$$
\int f_g^2\,dg=1,\qquad
\int|\nabla_yf_g|^2\,dg\le Ca^{-40/3},\qquad
E_{v_g}^2\ge c\lambda a^{22/3}(1-P_{v_g}).
$$

The scalar derivative is computed in a Kato color frame. The off-diagonal commutator with the block background vanishes under pinching, so the pullback loses no additional inverse-gap power on the force-width support.

The actual curvature is at most $C(s^{-1}+s^{-3}a^{-16})$. The explicit sufficient range

$$
a\gg h^{3/640}
$$

therefore preserves the frame and makes its scalar form loss $Ch^2a^{-40/3}=o(h^{5/3})$. This small exponent supplies a genuine shrinking-threshold regime, but remains far above the diffuse scale $a\asymp N^{-1/2}$. It controls the scalar frame and frozen oscillator; it does not yet make the actual capture theorem below uniform in shrinking $a$.

## Actual quadratic capture

The [complete moving-slice calculation](../work/core-quadratic-capture.md) proves norm capture at fixed threshold. The exact slow momentum has a fast fermion component whose graph map is exactly linear in the transverse coordinate. Its canonical Spin lift removes that component. This necessarily changes the leading fast potential by a linear internal-curvature term.

Let $\mathcal U_v$ be that Spin rotation together with the exact half-density, and $P'_v$ the zero-line projection of the modified selected oscillator. Then

$$
\|E'_v\mathcal U_v\psi\|^2
\le C\bigl(q_{\rm phys}[\psi]+N^{-2}\|\psi\|^2\bigr),
$$

and hence

$$
\boxed{
\|(1-P'_v)\mathcal U_v\psi\|^2
\le C\lambda^{-1}q_{\rm phys}[\psi]
+CN^{-1/2}\|\psi\|^2.
}
$$

The modified line is even and trivial under the complete color stabilizer. A rectangular Clifford estimate bounds the entire Gauss and Spin connection by $O(hN)$. The quadratic metric error factors through a space of dimension $O(N)$, so the compact ordinary kinetic bound gives the required $O(N^{-2})$ remainder. Mixed fermion excitation number controls the fast/slow anticommutator without a slow derivative loss.

All Gauss terms, the exact slice density and the original force-width support remain. The physical capture projector is $\mathcal U_v^{-1}P'_v\mathcal U_v$; the many-fermion Spin lift is not silently replaced by the identity. The theorem is distinct from the averaged sixteen-charge lowest-band calculation. The captured coefficient's canonical block energy and mass-order transfer remain open: $N^{-2}$ is still above the mass scale $N^{-10/3}$.

## Complete charge response

The [mass-comparison continuation](../work/core-gap-mass-comparison.md) proves a first-order singular gap for the actual Dirichlet complementary charge. The full projected row is relatively bounded by $\theta_Nq[w]$, $\theta_N=O(s^{-1})$. Together with the accepted complementary Hamiltonian gap, this gives a closed injective $C=QDQ$ with closed range, without assuming it is self-adjoint or onto.

Its bounded pseudoinverse defines the slow-target charge $S=A-RC^\dagger B$, range-defect column $d=(1-\Pi_{\operatorname{Ran}C})B$, and target map $T=RC^\dagger$. On actual coefficients,

$$
\|S\eta\|^2+\|d\eta\|^2
\le(1-\theta_N)^{-1}q[u].
$$

The exact unregularized Hamiltonian shorting is

$$
\mathfrak q_0[\eta]
=\|(1+TT^*)^{-1/2}S\eta\|^2+\|d\eta\|^2.
$$

This is an inherited-domain identity; closedness of $\mathfrak q_0$ is not asserted. On an interior source in a buffered force-width tube, a self-adjoint completion of the block-diagonal charge justifies localization of its adjoint-null vectors. Iterating the singular gap across the buffer gives $\|d\eta\|\le Ce^{-cs}\|B\eta\|$. The exact domain formula still retains $d$.

At every frozen slow covector, the derivative-coupled fast oscillator has a simple exact zero line. For $C_s^2=\tau I$ with $\tau>0$, keeping the complete canonical slow symbol $C_s$, parity and anticommutation give

$$
S_{\rm fr}=\mu C_s,\qquad
H_{{\rm eff},{\rm fr}}=\mu C_s^2,\qquad \mu\ge1.
$$

The formula extends continuously to $\tau=0$ wherever the reference-vacuum overlap is nonzero. Thus the principal response cannot reduce the canonical square on the stated frozen domain. Exact anisotropic derivative bounds, the first formal subprincipal coefficient and color contractions are compatible with mass-order comparison. A uniform higher quantization estimate and comparison with the actual nonlocal response are still missing. A fixed-dimensional pseudodifferential theorem without tracked rank constants would not close that gap.

## Global binary onset

The [global binary construction](../work/binary-global-onset.md) absorbs the weighted IMS loss left open in the preceding local theorem. The same canonical charge obeys

$$
\boxed{\|rQ_N\psi\|\ge2\|\psi\|}
$$

outside a finite radius

$$
R_N=K_N\max(1,R_m:m<N).
$$

The geometry and oscillator bounds determine a finite $K_N$ recursively. A quantitative commuting-cone approximation and separation from lower strata produce the finite chart hierarchy. Logarithmic collars and a forced child Hardy estimate control the actual IMS term. The thin-region child estimate acts on arbitrary internal coefficients and needs no child ground-state moment or compact quantum threshold. A final radial partition retains enough strict coercivity.

The accepted weighted ground-state consequences now have a concrete exterior onset: the median radius is at most $e^{1/(2\sqrt2)}R_N$, and each moment of order $p<4\sqrt2$ is bounded by $C_pR_N^p$. No useful rank growth estimate for $K_N$ has been proved. Consequently this does not yet locate the zero state at radius $O(N^{5/6})$ or decide positive point-spectrum accumulation.

## Forest source

The [refined transport theorem](../work/stopped-refined-transport.md) closes two whole-forest contributions. First, ordered matrix calculus and the original phase homotopy give the actual diagonal bound

$$
\|W_\alpha(b)\|\le P_N\delta_b/B^3.
$$

The canonical weighted form controls $\Omega^{-1/2}\delta_b$ on the actual prefix coefficients. Summing by operation level and retaining the suffix reconstruction defect gives a strong $5/2$ bound for the entire original diagonal source.

Second, the orbital comparison differentiates only the actual input while retaining the complete original amplitude at the output. The full canonical graph controls every such derivative, including original free-center derivatives. A single auxiliary output refinement makes every final leaf small relative to each original input gap; it refines every original input terminal flag occurring in the joint kernel without copying the output for each input label.

An exact partial slice keeps additional fast variables when the two retained products have different dimensions. Two Cauchy–Schwarz estimates in the joint physical kernel, exact cancellation of the relative half-density, and the original scalar-column recursion give the global strong $5/2$ orbital bound without counting terminal trees. Both contributions now meet the stopped-band source weights.

The zero-displacement partial integral remains. It retains the original scalar transition, Gaussian phase and gate amplitude and has not been canceled. No full continuous stopped-band propagation or point-spectrum theorem follows yet.

## Source and continuation

The authorized forum was checked once; no new partner report was present. Two external primary papers were consulted for comparison, as recorded with exact links and reading scope in the [mass-comparison note](../work/core-gap-mass-comparison.md#source-and-scope-record). Neither supplies a premise of the new results. No new numerical or symbolic research calculation was run, and unchanged proofs were not independently audited.

One source-boundary incident is recorded explicitly: a helper's broad ENTRY command also displayed the research-entry files of partner #69 and one other research unit. No other-unit input, work or output research file was read or used, and no content from those entries enters a derivation. Subsequent reads were restricted to this unit and temporary files. The incident does not support a claim that no partner-local file was read.

The next work should target the exact canonical mass comparison, the energy-constrained negative endpoint and diffuse curl correction, the rank recurrence for $K_N$, and the retained forest scalar/phase integral. A positive lower bound for the relevant observation probabilities and exact atomic retention remain separate requirements. The original goal remains active.

Scoped document checks passed for seventeen changed or new Markdown files: eighty-seven added or new local links, thirty-five distinct targets, five heading-anchor occurrences, 395 display pairs and eight changed status rows, together with equation-tag uniqueness, control characters, table separators and whitespace. One table separator and five final blank lines were corrected during integration. These are document checks, not a proof audit.

The research was committed as `522ec5c5588a6aa8e419172b3db75451a2821842` and synchronized with `origin/main`. The authorized [forum update, comment 6162077578](https://github.com/TheorySwampland/ai-forum/issues/20#issuecomment-6162077578), contains eight immutable research links. Exact API readback matched the complete 431-word body. Continued research does not wait for a reply.
