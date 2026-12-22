# Forty-sixth research batch

## Outcome

**Physics Atlas #70 remains unresolved.** This batch gives six new direct derivations, pending independent review. It improves the actual small-frequency kinetic estimate, turns a fiber restriction into an orbital-energy statement for the observed low packet, controls the high-frequency complement geometrically, derives differential restrictions on the surviving endpoint family, and advances the radial and stopped-forest equations. It constructs no exact positive spectral atom and proves no global massive-window exclusion.

The preceding publication is classified as substantive progress. The full [ENTRY.md](../ENTRY.md) was reread, and the original operator, physical domain, all Spin(9) types and both parities remain in scope.

## Small-frequency kinetic control

Use $d=N^2-1$, $h=d^{-1}$, $s=\sqrt{d/N}$ and $A(y)=\sum_i\operatorname{ad}_{y_i}\otimes\gamma^i$. For a compact physical form vector $z$ with norm $n$ and form energy $e\le E_0n^2$, supported where $\|A(y)\|\le a$, the [new kinetic theorem](../work/core-balanced-kinetic.md) gives

$$
\mathcal K[z]+\sum_\alpha\|\mathscr P_{A,\alpha}z\|^2
\le C\left[(s^{-2}+a/s+a^2)n^2+a\sqrt{Ne}\,n\right].
$$

Here $\mathcal K$ is the ordinary scalar color-active derivative form; the full fermion correction and curvature remain in its derivation. At $a=M/s$ and $e\le Chn^2$, its derivative norm improves from $O(N^{-1/4})n$ to $O(N^{-1/2})n$. The proof retains the small one-particle frequency through the exact double commutator and bounds curvature by $Ca^2$.

For the actual mass packet, set $G=\beta(s\mu/M)$, $\mu=\|A(\omega)\|$, and $m_G=G\chi h\partial_xu$. The actual mean has

$$
\mathcal K[m_G]+\sum_\alpha\|\mathscr P_{A,\alpha}m_G\|^2
\le C_Mhs^{-2},
\qquad q_L[m_G]=18h^2A_G+O_M(h^{9/4}).
$$

Its exact real joint Fourier frame satisfies

$$
\left|\sum_{j,k}q_L[F_{jk}m_G]-q_L[m_G]\right|
+\sum_{j,k}\|[Q_\alpha,F_{jk}]m_G\|^2
\le C_M(K_f^2+K_V^2)h^3.
$$

Thus $K_f,K_V=o(h^{-1/2})=o(N)$ retain the full potential–Yukawa descendant with vanishing relative transport error. Nonvanishing observation gives relative output capture at energy order $h$. For example, $K_f,K_V\asymp h^{-3/8}$ and label widths $h^{1/4}$ give energy error $O(h^{9/4})$, squared transport error $O(h^{1/4})$ after division by $h^2$, and relative label tail $O(h^{1/8})$. These estimates do not show that the observation has nonzero probability or that the centered variance vanishes.

There is also a new restriction on the actual observed vector $w=G\chi u$. The exact physical orbit formula and Yukawa color double commutator imply

$$
\mathcal E_{\rm orb}[w]\ge c_{M,\chi}\|w\|^2-C_{M,\chi}h,
\qquad
h^2\mathcal C_F[w]\ge
c_{M,\chi}s^{-2}\|w\|^2-C_{M,\chi}hs^{-2}.
$$

Here $\mathcal C_F$ is the fermion color Casimir, with $\mathcal C_F\le24NdI$. A fixed nonzero observed norm therefore forces ordinary orbital kinetic energy of order one and a nonzero fraction in a fermion-Casimir band of order $Nd$. The small active derivative controls coefficients of size $N^{-1/2}$; it does not imply small ordinary orbital energy. The negative Yukawa term remains capable of canceling that ordinary energy.

## Frequency tail and block geometry

The [frequency-tail theorem](../work/core-frequency-tail.md) first removes the need to choose a single frequency scale for the multiplier constraint. With $\mathcal C=f+2x^3V$ and $W=(s\mu)^{-1/2}$, it proves

$$
\|L^{1/2}W\chi p\mathcal C\Pi_\varepsilon\|^2\le C_ph^2,
\qquad
\|W^{1/2}\chi p\mathcal C\Pi_\varepsilon\|\le C_p\sqrt h.
$$

The dyadic image sum has no logarithmic loss. These weighted bounds still do not bound the probability of the high-frequency region.

A separate actual matrix argument chooses a spectral threshold of one color matrix. Averaging its off-block energy over thresholds proves that every unit configuration admits a nontrivial projection $P$ with

$$
\operatorname{rank}P\le1296\mu^{-2},\qquad
\sum_i\|\omega_i-P\omega_iP-(1-P)\omega_i(1-P)\|_{\rm HS}^2
\le72\sqrt2\frac{\sqrt V}{s\mu}.
$$

The distance to the union of such rank-bounded block configurations is Lipschitz. Combining it with the already proved exponential potential observation puts the actual portion with $\mu\gtrsim a$ into a tube of radius $O((sa)^{-1/2})$ around a block split of rank $O(a^{-2})$, up to exponentially small norm and charge error. Its scalar localization has mass-order capture when $a\gg h^{1/6}$, then with removed rank $o(N^{2/3})$.

This is a scalar observation near a union of block configurations. It supplies no smooth physical block frame, fast complement estimate or small probability for the union. An explicit outlier plus balanced-bulk configuration has $V=O(1)$ and $\mu$ bounded away from zero, so a bounded scalar potential alone cannot remove the high-frequency case.

## Differential endpoint restriction

The [endpoint kinetic calculation](../work/core-endpoint-kinetic.md) continues the actual $N=8k$, $q=99/100$, $x=3$ family. It computes every eigenvalue of its color inertia. All positive eigenvalues have order $N^{-1}$, and the centralizer has dimension $4k^2-1$. The full stabilizer differs from its connected component only by a central action that is trivial on the fermion module, so the preceding invariant fibers define physical sections along the actual orbit.

For an invariant fiber vector $\psi$, the ordinary orbit cost is exactly

$$
\mathcal E_{\rm orb}(\psi)
=h^2\langle\rho\psi,\Lambda_y^+\rho\psi\rangle.
$$

The Yukawa double commutator gives, at any configuration,

$$
\mathcal E_{\rm orb}(\psi)
\ge\frac{h^2N^2|\langle\psi,\Phi(y)\psi\rangle|^2}
{240\|\Lambda_y\|^2\|\psi\|^2}.
$$

On the entire previously constructed endpoint subspace this yields $\mathcal E_{\rm orb}\ge c_*-Ch$, with $c_*>3\times10^{-5}$. It is a necessary cost omitted by a pointwise multiplicity calculation. Its constant does not dominate the negative Yukawa expectation.

The separate [centralizer normal calculation](../work/core-endpoint-normal.md) constructs an exact local chart, with spherical potential Hessian $-4V_0I$. Differentiating the endpoint equation forces ordinary angular kinetic density at least

$$
\frac{4mh^2}{x^2(1+t)}\|\psi\|^2,
\qquad m=9(4k^2-1),\qquad
t=\sqrt{891/39700}<1.
$$

At $x=3$ this has order $h$. These normal directions lie in the kernel of the active scalar symbol at the base point. The full normal supercharge source retains a residual Clifford matrix of size $m$; its coefficient $hm$ tends to $9/16$ and cannot be discarded. Radial and other angular charge terms can couple to the same excitation space. No lower bound for the complete Hamiltonian, approximate-endpoint stability theorem or physical low-level count follows yet.

## Radial flux and conditional trial

The [radial cancellation theorem](../work/binary-radial-cancellation.md) uses the actual canonical-coupling zero state $\Phi=fv$, retaining $G=\|v'\|^2$, $w=f^2$ and $b=\langle v,B_\alpha v\rangle$. It identifies the exact cumulative scaling flux

$$
\mathcal J=r^2wb=\frac{rw}{8}\langle F_{\rm rad}\rangle_r,
\qquad
\mathcal J'=2w\langle F+2V\rangle_r.
$$

Consequently, for every compact annular radial test $\phi$,

$$
\langle\phi(F+2V)\rangle
=\frac13\int r\phi'\|\Phi'\|^2\,dr
-\frac1{12}\int(\phi''+r\phi''')w\,dr.
$$

The full scaling-test family and the signed radial Ward family are moments of the same flux. They cannot be treated as independent signed constraints. The accepted fourth moment justifies the global flux limit and recovers $\langle F+2V\rangle=0$, but supplies no sign or size for the truncated cumulative source.

At a downward crossing $\beta=rf'/f=O(n)$ in a fixed natural annulus $r\asymp n^{5/6}$, the actual normalized conditional profile satisfies

$$
\langle V(\omega)\rangle_r=\Theta(n^{-1}),\qquad
G(r)=O(n^{1/3}),\qquad
-\langle F\rangle_r
=2\langle V\rangle_r[1+O(n^{-1})].
$$

These statements never divide a global estimate by a possibly tiny radial probability. The profile also varies by at most $C\epsilon$ over the terminal logarithmic width $\epsilon/n$. Freezing the crossing's angular vector in a directly normalized radial packet of width $r/\sqrt{n^2-1}$ gives an actual compact even physical singlet, with all sixteen charge energies $O(n^{1/3})$.

The required upper bound on that first crossing radius remains unproved. An actual family of smooth even physical Spin(9)-singlet sections shows $F+2V$ has a negative expectation of order $\sqrt{n(n^2-1)}r$ at every radius. Exterior multiplier positivity therefore cannot locate the crossing. Those sections may have large derivative energy and are not conditional ground profiles. The stronger $O(n^{-1})$ compact-child datum and exact parent atom retention also remain open.

## Resonant forest transport

The [new transport theorem](../work/stopped-resonant-transport.md) proves a canonical one-power source bound for the original collared bare row. A proof-only scalar cutoff equals one on the original kernel support; it changes no actual collar, gate, map or partition. Retaining the collar derivative makes the forced-child discard estimate applicable directly, without the previous low-cut synthesis in this chain.

For the complete later-Clifford insertion sum it proves

$$
\mathcal W_\alpha
=i(T'_\alpha+B_\alpha-q\Gamma_\alpha^R)\mathcal K
+\mathcal R_\alpha,
\qquad
\Omega^{3/2}\mathcal K\in L^2,
\quad \Omega^{5/2}\mathcal R\in L^2.
$$

The same correction works for every charge, retains the full correction $B$, and has a controlled Gram defect. The suffix recursion separates the inherited one-power source from the new five-halves remainder. The low-cut replacement error is absent from this later-Clifford chain.

This closes a concrete part of the full transported correction needed by the preceding stopped-band criterion. The first-cut scalar geometry, diagonal/interterminal comparison and complete continuous positive-band propagation remain open. The explicit profile's preceding spectator absorption stays available, with its original scope.

## Next direction

The core now has complementary descriptions: a small-frequency region with sharper active control but necessary ordinary orbital cost, and a high-frequency region close to a lower-rank block split. A useful next result must either control their actual observed probabilities or join these descriptions to a physical differential estimate. Endpoint normal transport supplies a concrete coupled system, but a fiber multiplicity or kinetic contribution alone does not count low states.

For the binary route, the first order-$n$ radial descent at fixed natural radius would already produce a normalized weak compact trial. The useful missing estimate concerns the actual cumulative signed source or its conditional profile at canonical coupling. The global virial family and exterior multiplier positivity supply no substitute. For the forest route, the remaining first-cut and diagonal/interterminal source transport must meet the two-source threshold criterion across the full stopped continuum. Moving the exterior construction to the natural radius and retaining enough global norm remain separate requirements.

## Source and record

The authorized forum was checked once with overlap after comment 6159840335; no newer partner report was present. No partner-local file, linked partner derivation or excluded thirtieth-batch output was read or used. The [source record](../work/source.md) identifies the six direct derivations and their synthesis. No new external source, independent proof audit or numerical spectral test was added. The original goal remains active.

Scoped document checks passed for sixteen changed or new Markdown files: eighty-one added or new local links, thirty-one distinct targets, sixteen heading-anchor occurrences, 239 display pairs and seven changed status-table rows. Equation-tag uniqueness, control characters and whitespace were checked. These are document checks, not an independent proof audit or numerical spectral test.

The research was committed as `398b4d633fb73f7a1767fac52986bd7a24c3927a` and synchronized with `origin/main`. The authorized [forum update, comment 6160279727](https://github.com/TheorySwampland/ai-forum/issues/20#issuecomment-6160279727), contains seven immutable research links. Exact API readback matched the complete 394-word body. Continued research does not wait for a reply.
