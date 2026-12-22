# Ninety-sixth research batch

Physics Atlas #70 remains unresolved. The main advance is an actual source and heat restriction: a fixed union of thin block neighborhoods has a genuine physical Dirichlet gap, so it can be removed from a bounded low-energy spectral problem with exponentially small error. A direct global version pays the radius and matrix-cap margins. This separates the large static comparison contributions of the Pauli configurations from their actual low-energy occupation.

The hard-child route also removes the intrinsic exterior-onset loss from a weighted observation and proves that its natural inner current is negligible down to child ranks above a multiple of $\sqrt{\log N}$. The point route evaluates the complete physical/right spin correlation. The binary route identifies an exact global cancellation and a compact source whose zero-pole coupling is precisely the binary amplitude. None constructs or excludes the required increasing-rank positive point sequence.

The entry and original problem were reread in full. The published batch-95 state was inspected and the own-unit worktree was clean at continuation. Eight new derivation notes are linked below. New mathematical conclusions await independent review.

## A true gap and actual source depletion

The [physical heat bridge](../work/core-actual-heat-source-bridge.md) uses the complete flag volume from batch 94. For a block profile put $q=N^2-\sum_jn_j^2$, and let $f_\theta$ be the minimum of the normalized distance $Ne_{\boldsymbol n}/\sqrt q$ over all profiles with $q\ge\theta N^2$. This invariant function is $\theta^{-1/2}$-Lipschitz.

On a native radius-$R$, matrix-cap-$M$ domain, the tube union $\{f_\theta<b\}$ has relative volume at most

$$
v_N=\min\left\{1,\,
2^{N-1}
\left[C_{\rm flag}\frac M R\left(\frac bR\right)^8\right]^{\theta N^2}
\right\}.
$$

Scalar Dirichlet heat domination gives a first kinetic eigenvalue bound from this volume. Applying it to every fermion component and retaining the actual Yukawa lower bound yields

$$
\boxed{
L_{\{f_\theta<b\}}^D
\ge
\left[
\frac{81}{e^2R^2}v_N^{-2/(9d)}
-8\sqrt2R
\right]I,
\qquad d=N^2-1.
}
$$

For $R=M=2$, $\theta=3/4$, $\eta=1/32$ and $b=2\eta$, the gap is strictly greater than $20$ for every $N\ge8$. Every repeated $2\times2$ Pauli tuple has $q=N^2-2N$ and belongs to this union, as do its specified small capped neighborhoods. The strict gap was checked with rational bounds on the elementary constants.

A maximizing-vector IMS argument controls the whole low spectral window without a multiplicity factor. For an already bounded capped Dirichlet operator,

$$
\left\|\mathbf1_{\{f_\theta\le r\}}\Pi_E\right\|
\le e\exp\left[
-\frac{(b-r)\sqrt\theta\sqrt{g-E}}{eh}
\right],
\qquad h=d^{-1},\quad E<g.
$$

For the global canonical operator, a set with margins $\Delta_r,\Delta_M,\Delta_f$ instead has the direct estimate

$$
\boxed{
\|\mathbf1_K\Pi_E(L_N)\|
\le e\exp\left[-\frac{\rho_N\sqrt{g-E}}{eh}\right],
\qquad
\rho_N=\min\left\{\Delta_r,\frac{\Delta_M}{\sqrt N},
\sqrt\theta\,\Delta_f\right\}.
}
$$

The fixed native cap margin makes this global exponent of order $N^{3/2}$. It is not silently replaced by the bounded-domain exponent of order $d$.

A returned source with only $q[Tu]\le e_N\|u\|^2$ has the separate IMS bound $\|\chi_{\rm bad}T\|^2\le(e_N+O(h^2)\|T\|^2)/g$. Its good component keeps the original Gram up to this loss and has energy at most $e_N+O(h^2)$. Thus an $o(h)$ form source remains an $o(h)$ form source after this restriction, without acquiring an unjustified exponential estimate.

## An ordinary domain restriction preserving heat

For the bounded capped domain $D$, let $D_{\rm good}=D\cap\{f_{3/4}>\eta\}$. The actual source cutoff is injective on the full window $[0,10]$, and min--max gives

$$
\lambda_j(L_D)
\le\lambda_j(L_{D_{\rm good}})
\le\lambda_j(L_D)+O(e^{-\kappa_0d}),
\qquad
\kappa_0=\frac{\sqrt{30}}{64e},
$$

for every original eigenvalue at most $10$. The transition-region kinetic error is also exponentially small because the spectral vector is depleted there.

With $Z_D(t)=\operatorname{Tr}_{\rm phys}e^{-tdL_D}$, the complete high-energy tail is paid by a short-time ambient heat bound. At the explicit time $t=2$,

$$
\boxed{
Z_{D_{\rm good}}(2)
\le Z_D(2)
\le
\bigl[1+O(de^{-\kappa_0d})\bigr]Z_{D_{\rm good}}(2)
+e^{-3d}.
}
$$

These are true Dirichlet heat traces. The statement also retains any pre-existing constant color restriction.

The adaptive hierarchy gives additional geometry on the surviving source: it has an actual matrix compression of rank greater than $N/4$ whose full traceless commutator gap is at least $2^{-28}$. The original full inertia $N\Lambda_y$ therefore has more than $N^2/16-1$ eigenvalues above that threshold. The statement concerns a compression and the original inertia eigenvalue count; it does not assert a global operator inequality with a pinched tuple.

The surviving heat trace is still unbounded by a useful capacity threshold. Nearly full active blocks with small spectators and other interacting configurations remain.

## A convergent chronological heat certificate

The [dyadic Dirichlet theorem](../work/core-dyadic-dirichlet-heat.md) keeps the actual color-compressed potential and original kinetic operator. For

$$
A=-h\Delta_D,\qquad
B=(2U+2P\Phi P)/h,\qquad
Z_m(t)=\operatorname{Tr}
\left(e^{-tA/(2m)}e^{-tB/m}e^{-tA/(2m)}\right)^m,
$$

the Araki--Lieb--Thirring trace inequality gives $Z_{2m}\le Z_m$. The precise positive-matrix premise was read in [Audenaert, arXiv:math/0701129v2, Theorem 1](https://arxiv.org/pdf/math/0701129v2); the trace-class Dirichlet application is derived in the note.

The first deficit is exact:

$$
\boxed{
Z_1(t)-Z_2(t)
=\frac12\|[e^{-tA/2},e^{-tB/2}]\|_{\rm HS}^2.
}
$$

A killed-bridge argument proves $Z_m\to Z=\operatorname{Tr}e^{-t(A+B)}$ and an explicit absolute error. It retains the gauge endpoint drift $Rt/m$, the fluctuation term $2\sqrt2t^{3/2}/\sqrt m$, full retained fermion dimension, volume, and lower-potential exponential. This produces a certified two-sided interval for the true trace at every finite rank.

The sufficient slice count can grow exponentially in $d$. Neither rapid rank-uniform convergence nor a sufficiently large chronological deficit has been established. The starting certificate uses the actual Dirichlet kinetic heat; it is not identified with the earlier full-space Mehler comparison.

## The harmonic and balance distinction

The [anisotropic compressed theorem](../work/core-compressed-anisotropic-seed.md) closes the remaining spatial harmonic parameter gap from batch 95. Order the nine frequencies and align the larger Pauli amplitude with the largest frequency. The weighted coefficient norm costs only the worst active variance, while the other seven frequencies are paid through the second largest frequency. The constrained two-frequency minimum recovers the leading coefficient $169/4$.

The same proper color patch inside radius and native matrix cap two now obeys

$$
\liminf_{\substack{N\to\infty\\N\ {\rm even}}}
\inf_{K\ {\rm spatial\ harmonic}}
\frac1d\log\mathcal C_{N,P}(t,K)
\ge\gamma_{\rm an}t-\frac{31}{2}\log t-C,
\qquad \gamma_{\rm an}>0.0885.
$$

The original kinetic term is unchanged and the domain must contain all rotations of the stated patch. This remains a comparison floor, not a true-heat lower bound.

The root's [balanced pair theorem](../work/core-balanced-pauli-polynomial.md) constructs normalized partially filled negative-band pair states of degree at most $2j$, with $j/N^2\to\theta$. Choosing the actual Pauli amplitudes gives

$$
\Phi\psi=-\theta_NG_N\psi,\qquad
2U=\theta_NG_N,\qquad
B\psi=(\Phi+2U)\psi=0.
$$

Here balance means $B\psi=0$, not equal Pauli amplitudes. Their normalized color mean tends to $\theta(2-\theta/x^3)$, and binomial conditioning of a genuine quasifree state gives color variance $O(N^{-1})$. A fixed interior color window therefore captures them.

The note explicitly pays the original compressed penalty:

$$
\langle v,PB^2Pv\rangle
\le(G_N+\theta_NG_N)^2\frac{\delta_N}{1-\delta_N}.
$$

It does not replace that operator by $(PBP)^2$. The invariant polynomial also retains the actual physical diagonal.

For every fixed $\kappa\ge0$, the uncompressed comparison for $L+\kappa B^2$ still has an all-harmonic positive floor on an exact-balance patch strictly inside both caps. Its displayed rate exceeds $2.92$. The penalized matrix polynomial has degree eight, and its controlled spatial Taylor transfer retains the original exponential.

The direct proper-color polynomial budget is weaker: its zero-width balanced coefficient is $4\theta x-(9/2+2\theta)^2/x^2$. Positivity requires $x^3>169/16$ even at the optimal filling, so this particular lower certificate does not produce a balanced radius-two floor. No small compressed comparison is inferred.

The separate [linear-pair calculation](../work/core-linear-pair-energy-bound.md) tests a degree-$N^2$ alternative. Its exact finite coefficient law and uniform conditioned limit give the sharp maximal energy bias $\beta_*=0.55499475941078768\ldots$, including rank-dependent parameters and every filling at most $N^2$. This family fails the stated radius-two scalar barrier even if its extra degree cost is removed. The result concerns only that family.

The actual tube-source theorem explains how all these static fiber constructions can coexist with small physical occupation. It supplies the spatial kinetic information absent from the comparison floors.

## Hard child current inside its natural radius

The [hard-current theorem](../work/stopped-hard-current-energy.md) first proves the global physical form bound

$$
\boxed{
\|r_n^{-1}u\|^2
\le Cn^{-4}q_n[u]+Cn^{-5/3}\|u\|^2.
}
$$

It includes the whole zero kernel. Applied to the original hard child coefficient, it removes the intrinsic onset radius from the weighted core observation:

$$
\sum_{n_a\ge m}\|B_{R_{n_a}}(1-P_a)\eta\|^2
\le CNm^{-8/3}\|\eta\|^2+Cm^{-4}\mathcal E_{\rm hard}.
$$

An exact right-intertwining equation for the compact soft response gives a stronger local result. Its entire physical image, including the whole zero endpoint, is exponentially suppressed inside $\rho_n\asymp n^{5/6}$, uniformly in its compact-cluster width. The noncommuting hard projection consequently preserves the inner barrier on a genuine total low-energy window.

Using the actual forced charge equation to pay the high-energy tail gives

$$
\boxed{
\frac{|\operatorname{Re}\langle\eta\Gamma,
\mathcal M_{\rm hard,in}\eta\rangle|}{q}
\le C\left[
N^{3/2}m^{2/3}e^{-\kappa m^2}
+N^{19/6}r_N^2
\right].
}
$$

The already authorized original floor gives $r_N=O(N^{-13/4})$, so the second term is $O(N^{-10/3})$. Thus the inner hard current is $o(q)$ for $m\gg\sqrt{\log N}$.

The exact hard energy allocation and a bounded spectral/spatial dilation primitive retain the original source. The smaller-rank hard terms, outer hard current, mixed energy pieces and annular flux remain. A small inverse-radius observation is not converted into unweighted occupation of the entire intrinsic core.

## The complete point-source correlation

The [spin correlation theorem](../work/point-resonant-spin-correlation.md) evaluates the cross term in $[Q_\alpha,\mathcal C]\Psi-q[\mathsf R_\alpha,\mathcal C]\Psi$. Writing $a^2$ and $b^2$ for the two commutator norms and $u^2=\|\mathcal C\Psi\|^2$, the exact result is

$$
\boxed{
g_{\mathcal C}^2
=a^2+E(u^2-b^2)
-\frac{3q}{2}\operatorname{Re}
\langle\mathcal C\Psi,M_{\rm av}\Psi\rangle.
}
$$

The last covariance splits into explicit positive resonant and zero-energy parts and an unsigned wrong-polarization part outside the whole original energy atom. Its curvature cost is retained. A second identity gives a moment-free $O(N^{3/2})$ upper bound for the complete averaged source in the massive window; it does not give the required smallness.

Using only the adopted threshold manuscript's zero-state singlet proposition, the zero atom can absorb the right-$44$ spin gap only from diagonal rotation type $44$. Outside that type,

$$
\|\mathcal Y\|^2+\|U_{\rm wrong}\|^2
\ge\frac{11}{4096}
\left(1-\|\Pi_{44}^{\rm diag}\Psi\|^2\right).
$$

The full positive-energy lower bound still need not lie in the resonant sector. The new bounded column $7\mathcal B_2+3\mathcal B_3-28I$ lies entirely in wrong polarization, making this remaining alternative explicit. The target $g_{\mathcal C}=o(\delta q)$ and near-energy capture remain unproved.

## Global binary capacity

The [global capacity theorem](../work/binary-global-capacity-flow.md) combines the actual interior and exterior Dirichlet-to-Neumann maps. Their common sixteen-charge variance cancels from the complete matching flow. With $M$ the half-difference and $S$ the half-sum,

$$
M'=-SM-MS.
$$

The note formulates the resulting conservation through actual Poisson solutions and their mixed Wronskian, without assuming a well-posed outward Cauchy propagator.

For the complete zero-kernel flux $W$, the regularized matching operator satisfies the exact identity

$$
G=M+\frac14WW^*>0,\qquad W^*G^{-1}W=4I.
$$

Thus the capacity pole is an exact projection in the $G$ energy metric. Kernel dimension or positivity alone cannot turn it into a strict capture margin.

An actual growing dressed datum can also be corrected to be harmonic outside a compact set. Its compact global source $G_{\rm src}=HF$ has zero projection proportional to the binary amplitude: $P_0G_{\rm src}=-(11/2)\mathcal A_2^*\mathbf1$. An invisible amplitude permits a globally regular growing harmonic dual; the corresponding weighted Fredholm index is the same in the visible and invisible cases. This gives a concrete global amplitude test, but neither its nonzero coupling nor amplitude injectivity is proved.

## Remaining target

The core route can now work on an ordinary retained domain with a proved low-source and actual heat comparison. Its macroscopic stiff block is necessary geometry, not a full gap. The dyadic certificates provide a genuine chronological approximation, but their useful rank-dependent deficit remains unknown.

The forest route has paid whole-zero and soft current contributions and the natural inner hard current. It still needs the outer hard-current estimate and smaller-rank calibration. The point route needs control of the explicit wrong-polarization covariance. The binary route needs a global nonvanishing amplitude or equivalent compact-source coupling beyond the exact identities above.

The canonical operator, original domain, all Spin(9) types, both fermion parities and strictly increasing-rank exact-eigenvalue quantifier remain unchanged.

## Provenance

The root and the route leads developed eight derivation notes with focused helpers. Root read the completed notes for synthesis. The only new external imported inequality is the precise positive-matrix trace statement in Audenaert's version cited above; its physical application and error estimate are derived locally. The zero-state singlet statement is adopted from the already supplied threshold manuscript at its recorded authority. Other inputs are stated own-unit results.

Focused checks include exact rational gap and phase margins, reversible polynomial substitution and interval bounds for the linear-pair optimizer, finite coefficient diagnostics, point-source contractions and new rank/source exponent checks. They are not numerical spectral certificates or an independent mathematical audit. Only affected older interfaces receive forward notices. The Markdown style skill remains applied; no AGENTS file was changed, AGENTS2.md was not read, and no other research unit or forum was consulted.

## Documentation check

Scoped checks passed for nine complete new Markdown files and additions to ten existing files: 73 local links to 30 targets, five explicit heading anchors, 229 display pairs and 211 unique ordered equation tags. Raw UTF-8/control-byte and final-newline checks preceded normalization of only new prose joins. One escaped fraction was repaired. Scoped whitespace, mathematical delimiters and braces, nested environments, paired delimiter commands, tables and command escapes passed. Root read every new derivation for synthesis, and all route leads and helpers completed. These are document-integrity checks, not independent mathematical certification or a numerical spectral certificate.

## Publication

Research commit [469029a](https://github.com/TheorySwampland/bfss-matrix-model/commit/469029a021c50d7e175bc3d238ff74fa22387ab2) contains exactly nineteen designated unit files. Its staged and committed manifests and scoped whitespace checks passed. It was pushed to origin/main and verified as an ancestor of the freshly fetched remote branch; the own-unit worktree was clean before this publication record. Every route lead and helper completed. Parallel changes were preserved, and no forum publication occurred. Publication metadata is checked separately. The original existence question remains unresolved and the research goal remains active.
