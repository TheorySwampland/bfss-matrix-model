# Exploration batch 001

Date: 2026-10-12. Original question: [Physics Atlas #69](../input/69-bfss-higher-rank-excited-states.md). **The requested all-rank assertion is not resolved.** The results in this batch have derivations or retained computational evidence as specified below; new mathematical deductions remain subject to review.

## Main finding

The reducing-rotation-sector mechanism of the accepted SU(2) paper does not extend directly to higher rank. Every Spin(9) sector of the actual physical operator has noncompact resolvent for $N\ge3$. At $N\ge5$, every such sector already has essential spectrum reaching zero. Even the exact refinement by superspin and either outer color-conjugation sign has essential spectrum $[0,\infty)$. These conclusions leave the possibility of embedded positive eigenvalues open, but force a different all-rank proof mechanism.

The new arguments use the exact charge and neutral fast-vacuum estimates in the supplied threshold paper, pinned at OpenAI/math commit `adc7f1241b42e322a6451854ab7e4b4c146bf78a`. They do not require an audit of either supplied paper. The zero-threshold construction itself does not use the all-rank threshold eigenvector theorem.

## Representation mechanism

For SU(3), write the $2+1$ channel as an internal SU(2) state, a relative direction in $S^8$, and sixteen slow relative fermions. With $G=\operatorname{Spin}(9)$ and $K=\operatorname{Spin}(8)$, its angular criterion is

$$
\operatorname{Hom}_G\left(V_\lambda,
V_\mu\otimes L^2(S^8)\otimes F_{16}\right)
\cong
\operatorname{Hom}_K\left(V_\lambda|_K,
(V_\mu\otimes F_{16})|_K\right).
$$

An explicit gauge-invariant polynomial produces every internal family $\mu=(a,b,b,0)$ with $a\ge b\ge0$ and $a\equiv b\pmod2$. Choose three isotropic highest vectors $w_i$, put $z_i^a=w_i\cdot x^a$, and define

$$
Q=\sum_a(z_1^a)^2,\qquad D=\det(z_i^a).
$$

Then a radial cutoff times $Q^{(a-b)/2}D^b$ times a known coordinate-independent fermion singlet has exact type $\mu$. Interlacing and the scalar/chiral-spinor constituents of $F_{16}|_K$ show that every target $\lambda$ occurs in a channel of this form. In particular, $(k,k,k,k)$ couples to an internal $(k,k,k,0)$ type. For sufficiently large $k$, the supplied SU(2) theorem gives exact positive-energy internal eigenstates in that type.

The full construction, including both fermion parities and the source of the algebraic singlet, is in [sector-extension.md](../work/sector-extension.md). Large fourth angular weight does not exclude these channels.

## Actual operator consequence

An exact internal eigenvector is unnecessary to prove failure of compact resolvent. A generic internal SU(2) bosonic triple together with a separation vector has stabilizer Spin(5), after gauge reduction. Every integral Spin(9) representation contains a Spin(5) scalar, and every half-integral representation contains its spinor. Both occur in the slow Clifford fiber. Hence every type admits a smooth finite-energy internal test state in this channel.

Separate the centers by $R$, keep the internal test state at fixed scale, and put the off-block variables in the fast vacuum of width $R^{-1/2}$. The source's exact scaled charge shows that the energy stays bounded while the support escapes. The same construction with one SU(2) block and additional singletons works at every $N\ge3$. It yields a bounded sequence in the sector form domain with no strongly convergent subsequence. See [channel-analysis.md](../work/channel-analysis.md) for the scaling, normalization, gauge symmetry, and charge error estimates.

For $N\ge5$, the singleton center space has at least four independent relative vectors. Its generic rotational stabilizer is Spin(5) or smaller, so every rotation type occurs before exciting any transverse oscillator. Dilation gives

$$
U_R^{-1}Q_vU_R=R^{-1}D_v(R^3,0).
$$

The fast term annihilates the common vacuum, and the other scaled charge terms are bounded on a fixed smooth slow test. Thus a normalized escaping sequence of any prescribed type satisfies

$$
q_N(\Psi_{R,\lambda})=O_{N,\lambda}(R^{-2}).
$$

Nonnegativity implies $\inf\sigma_{\rm ess}(h_{N,\lambda})=0$. The complete argument is in [singleton-threshold.md](../work/singleton-threshold.md). The statement concerns the bottom of essential spectrum; this form estimate is not represented as a proof of a whole essential-spectrum interval at positive energy.

## Remaining SU(3) opportunity

Let $e_2(\mu)=\inf\sigma(h_{2,\mu})$, and let $\mathcal A_\lambda$ be the internal rotation types allowed by the displayed channel criterion. Define

$$
\tau^{2+1}_\lambda=\inf_{\mu\in\mathcal A_\lambda}e_2(\mu).
$$

Finite relative fermion weights and orthogonal branching give $\mu_2\ge\lambda_3-2$ for every allowed internal type. Combining the supplied SU(2) linear-confinement bound with the angular Casimir estimate gives

$$
e_2(\mu)\ge c(\mu_2-C)_+^{4/3},
\qquad
\tau^{2+1}_\lambda\ge c(\lambda_3-C-2)_+^{4/3}.
$$

The $1+1+1$ singleton channel is absent when $\lambda_3>4$. The bounded-form construction also proves the full-operator upper bound

$$
\inf\sigma_{\rm ess}(h_{3,\lambda})\le\tau^{2+1}_\lambda.
$$

The reverse inequality is unproved here. It requires controlling all exterior cluster scales rather than only constructing one escape channel. Even equality would leave the need for a trial state strictly below the threshold. These two missing steps are recorded explicitly in [channel-analysis.md](../work/channel-analysis.md).

## Variational experiment

The classical rotating-matrix reduction respects the problem's normalization and the Gauss constraint. At four prescribed plane angular momenta, a flexible trial family uses four pairwise trace-orthogonal traceless Hermitian SU(3) matrices:

$$
\mathcal E(A;\ell)=
\sum_{a=1}^{4}\frac{\ell_a^2}{2\operatorname{Tr}A_a^2}
+\frac12\sum_{a<b}\|[A_a,A_b]\|_{\rm HS}^2.
$$

The optimization varies all 32 real color coefficients and all four radii, subject to six orthogonality conditions. Nine charge ratios and six starts per ratio give 54 retained runs. For equal charges, finite local minima have energy approximately $3.779763$, whereas an SU(2)+1 channel approaches $9\,2^{-4/3}\approx3.571652$. Channel-seeded runs escape to large radius. No run found energy below its corresponding classical channel comparator; unsuccessful optimizer terminations remain in the data.

This is evidence against the selected variational family, not a global classical inequality, a quantum threshold formula, or an absence theorem. The source, exact replay command, package versions, failures, and raw data are linked from [variational-route.md](../work/variational-route.md). That note also proves restricted algebraic obstructions: supersymmetry supplies no energy ladder, dilation of a zero mode cannot be a positive eigenstate, and a scalar first-order constant energy-raising operator cannot exist on the full coordinate core.

## Finer symmetry

On the positive-energy spectral space, the bounded normalized charges $c_\alpha=D_\alpha H^{-1/2}$ generate $\mathrm{Cl}_{16}$. Let $V_c(g)$ implement their Spin(9) spinor rotation. Then

$$
W(g)=V_c(g)^{-1}U(g)
$$

is an exact compact-group action commuting with $H$ and the normalized charges. It defines superspin reducing subspaces without assuming that a positive eigenvector exists.

In a singleton channel with $r=N-1$ relative vectors, the free normalized charge uses one sixteen-dimensional fermion subspace. The remaining fiber contains $r-1$ Clifford factors. For $N\ge5$, its generic stabilizer is Spin(5) or smaller, and the remaining fiber still supplies the scalar and spinor that admit every superspin type. The outer color-conjugation symmetry does not remove them: both required stabilizer constituents occur with both involution signs.

An oscillatory radial phase at any prescribed $E>0$ gives a form Weyl sequence. First-order charge estimates and bounded functional calculus transfer this sequence through the exact, nonlocal superspin projector. Consequently

$$
\sigma_{\rm ess}\left(h_N\big|_{\mathcal H^+_{N,\lambda,\chi}}\right)
=[0,\infty),\qquad N\ge5,\quad\chi=\pm1,
$$

where $\lambda$ now labels superspin and $\mathcal H^+$ excludes the zero eigenspace. This strengthens the zero-threshold obstruction and rules out this natural extra symmetry as an all-rank confinement mechanism. At $N=3,4$, some singleton superspin types remain absent, but excited internal-cluster channels must still be included. The complete derivation and its fixed-positive-energy scope are in [superspin-route.md](../work/superspin-route.md).

## Absence route

The opposite strategy also has concrete limitations. The exact dilation commutator is $2T-4V_4-V_F$; physical core states concentrated at large noncommuting configurations rule out a global lower bound by a positive multiple of the Hamiltonian. High-energy scaling makes the fermionic term subprincipal, but the principal bosonic flow has periodic Gauss-law-compatible trajectories from an SU(2) embedding at every positive energy. Therefore a global classical nontrapping estimate is unavailable.

The primary absence theorems inspected require potential decay, smallness, repulsivity, a strict Mourre estimate, or a proved radiation condition that has not been established for this operator. A compact-error Mourre estimate would permit locally finite embedded point spectrum; it would not settle unboundedness. Moreover, the accepted SU(2) positive eigenvalues yield channel-model thresholds unbounded above, obstructing an induction that assumes no positive cluster thresholds.

For an exact two-channel model, absence requires ruling out the intersection of the real effective eigenvalue equation with the kernel of the on-shell radiation operator. Open-channel occurrence does not establish that condition. Local coupling can itself have infinitely many nonradiating source vectors, without those vectors satisfying the remaining eigenvalue equation. These distinctions and the checked primary theorem hypotheses are recorded in [absence-route.md](../work/absence-route.md).

## Research decision

Do not continue searching for compact ordinary rotation sectors at higher rank, and do not treat classical rotating minima as exact excited states. The most concrete low-rank task is the SU(3) exterior lower bound, followed by a genuinely different binding trial. The universal assertion additionally requires a mechanism for exact embedded eigenvalues at ranks with zero sector threshold, or a rigorous negative resolution at one rank. Neither has been supplied in this batch.

See [STATUS.md](../STATUS.md) for the current continuation point. The task and the all-rank quantifier remain unchanged.
