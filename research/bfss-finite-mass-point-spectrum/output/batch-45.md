# Forty-fifth research batch

## Outcome

Physics Atlas #70 remains unresolved. This batch proves a sharper actual constraint on configurations with small one-particle Yukawa frequency, strengthens the polar source and spectral transition, constructs large potential-endpoint fibers even after connected-stabilizer invariance, derives a radial descent criterion for compact binary data, and absorbs the weighted forest spectator current for an explicit admissible radial profile. A new source criterion isolates the remaining positive stopped-band propagation problem.

The preceding publication is classified as substantive progress. The eight new notes contain direct derivations, pending independent review. No exact positive eigenvalue, sufficient coupled count, compact-child existence theorem, or global massive-window exclusion is claimed.

## Configuration frequency and actual constraint

Write $d=N^2-1$, $h=d^{-1}$, $s=\sqrt{d/N}$, $\varepsilon=O(h^{5/3})$, and $\mathcal C=f+2x^3V$. Let

$$
\mu(\omega)=\left\|\sum_i\operatorname{ad}_{\omega_i}\otimes\gamma^i\right\|,
\qquad G_a=\beta(\mu/a),
\qquad 2/s\le a\le6,
$$

where $\beta=1$ up to one and vanishes from two onward. This configuration frequency is gauge and Spin(9) invariant, with $\sqrt2/s\le\mu\le6$. Its cutoff is Lipschitz and radially constant. It measures the one-particle coefficient, rather than the smallness of a many-fermion Yukawa eigenvalue.

The [refined force theorem](../work/core-balanced-force.md) retains $m(y)=(\sum_i\|y_i\|_{\rm op}^2)^{1/2}$ in the exact force pairing. If $m\le m_0$ and $|y|\le\rho$,

$$
\|\nabla(s^2v)z\|^2
\le C_\rho\left[s^2m_0^2q_L[z]+(sm_0+1)\|z\|^2\right].
$$

Scalar localization retains the transition norm. Its derivative cost is multiplied by $s^2m_0^2$, so the apparent inverse-cutoff loss cancels. Fixed polynomial versions hold on the actual packet.

Using $m(\omega)\le3\mu(\omega)$ and the actual correlated Yukawa derivative row, the [configuration-frequency theorem](../work/core-configuration-frequency.md) proves

$$
\boxed{
\|L^{1/2}G_a\chi p\mathcal C\Pi_\varepsilon\|^2
\le C_ph^2(1+sa),
\qquad
\|G_a\chi p\mathcal C\Pi_\varepsilon\|
\le C_p\sqrt h(1+sa)^{1/4}.
}
$$

Here $\chi$ is a fixed compact interior annular cutoff and $p(V,f)$ is any fixed polynomial, with bounded smooth radial coefficients allowed. The conclusion holds for the actual global and native full Dirichlet packets. Only first derivatives of $G_a$ enter. For $a=M/s$ with fixed $M\ge2$, the constraint norm is $O(\sqrt h)$ and its form energy is $O(h^2)$.

For $G=G_{M/s}$, $m_G=G\chi h\partial_xu$ and $z_{G,\alpha}=xG\chi t_\alpha u$ satisfy

$$
Q_\alpha m_G=-3hz_{G,\alpha}+O(h^{5/4}),
\qquad
q_L[m_G]=18h^2\|x\sqrt V G\chi u\|^2+O(h^{9/4}).
$$

The exact radial uncertainty identity gives $\|m_G\|\ge c_M\sqrt h\,\|G\chi u\|^2-Ch-Ce^{-c\sqrt{Nd}}$. Thus if $\|G\chi u\|\ge b_0>0$, its norm squared is of order $h$ and its normalized energy is of order $h$. The potential-charge image has absolute capture

$$
\|\mathbf1_{[0,\ell h]}(L)z_{G,\alpha}\|^2
+\|\mathbf1_{(Ah,\infty)}(L)z_{G,\alpha}\|^2
\le C_M(\ell+A^{-1}+h^{1/2}).
$$

Under the same observation premise this becomes relative capture in an interval of order $h$. Its averaged polar contraction also has a fixed gap from maximal variance. Neither the required observation probability nor a variance tending to zero is proved.

## Strong polar source

For the unrestricted compact observation, put $m=\chi h\partial_xu$, $w=\chi\mathcal C u$, $z_\alpha=x\chi t_\alpha u$, and $k_\alpha=C_\alpha\chi u$. The [strong polar-source calculation](../work/core-polar-variance.md) proves

$$
\boxed{
\|Lm+6hw\|\le Ch^2,\qquad
\|Lk_\alpha-6ihz_\alpha\|\le Ch^{3/2}.
}
$$

The previously small remainder $e_\alpha=Q_\alpha m+3hz_\alpha$ now has the actual form bound $q_L[e_\alpha]^{1/2}\le Ch^{11/6}$. This gives every mixed outgoing charge image without differentiating an uncontrolled norm error:

$$
\left\|Q_\beta z_\alpha+\frac1{3h}Q_\beta Q_\alpha m\right\|
\le Ch^{5/6}.
$$

Native spectral duality improves the transition estimates to

$$
\|\Pi_\lambda z_\alpha\|\le C\lambda/h+Ch^{1/2},
\qquad
\|\Pi_\lambda w\|\le C\lambda/\sqrt h+Ch.
$$

At every fixed mass-window enlargement the corresponding norms are $O(h^{1/2})$ and $O(h)$. Globally the common polar vector has a second relation with the constraint image. No self-adjoint Dirichlet charge or invariance of a Dirichlet spectral interval is assumed.

The exact radial identity additionally yields

$$
\Pi_\varepsilon\chi xb_\alpha\chi\Pi_\varepsilon
=-\frac2{3h}(h\partial_x\chi\Pi_\varepsilon)^*
 (h\partial_x\chi\Pi_\varepsilon)+O(h^{1/3}).
$$

This common leading negative operator gives a quantitative gap from maximal centered variance, not small variance. The main task also records the exact position commutator

$$
[L,xC_\alpha]=-2ihQ_\alpha+6ihx^2t_\alpha.
$$

On a native Dirichlet ball or annulus of outer radius $\rho$, it gives

$$
\|\Pi_\lambda x^2t_\alpha\Pi_\varepsilon\|
\le\frac{\rho(\lambda+\varepsilon)}{6h}+\frac13\sqrt\varepsilon.
$$

This is $O(h^{2/3})$ at a fixed mass-window enlargement. The corresponding uncut global statement would require a radius-domain bound and is not asserted.

## Potential endpoint and invariant residual energy

The [endpoint calculation](../work/core-polar-endpoint.md) retains the nonorthogonal cross Gram matrix of the actual coordinate and potential Clifford frames. Their common endpoint fixes a vacuum on an active real space of dimension between sixteen and thirty-two. The remaining Clifford space supports a full residual quadratic Yukawa Hamiltonian. Its coupling to the active space is $O((Nd)^{-1/2})$ uniformly, without a small-angle denominator; at an angular critical configuration the decomposition is exact.

For an explicit four-block configuration with $N=8k$, $q=99/100$ and $x=3$, there is a pointwise subspace of dimension at least $2^{N^2/2-8}$ with

$$
S_bu=0,\qquad
\|(f+2x^3V)u\|\le Ch\|u\|,
\qquad x^6V>81/8+4.
$$

Thus it is compatible with the known necessary lower-potential condition. The residual energy is tuned through an interval of fixed width in steps of order $h$; centralizer Clifford zero modes give the multiplicity.

The separate [stabilizer calculation](../work/core-stabilizer-endpoint.md) keeps the actual action of the connected stabilizer $H=S(U(k)^4)$. Its off-diagonal fermion representation is $\Lambda^*(R_{ab}\otimes\mathbb C^{64})\otimes(\det R_{ab})^{-32}$. Matched positive and negative frequencies make the half-filled ground vector neutral. Invariant particle-hole operators tune the energy in $O(h)$ steps. The available residual interval contains the required target near $-1.0719$.

Invariant pair creation on the centralizer zero modes then supplies an $H$-invariant subspace of dimension at least $2^{24}k^{32}$ obeying the same uniform constraint and zero-variance conditions. This is a pointwise fiber result. The derivative cost of extending these vectors to physical angular sections and their radial spectral behavior remain unproved. The result identifies the differential information a successful coupled count must use.

## Radial descent and compact binary availability

The [actual radial calculation](../work/binary-radial-availability.md) writes the accepted child zero state in half-density coordinates as $\Phi(r)=f(r)v(r)$, with $\|v(r)\|=1$, $\beta=rf'/f$, and $G=\|v'\|^2$. Retaining the full angular profile and its Yukawa anticommutator gives

$$
\boxed{
\frac{d\beta}{d\log r}\ge-\frac98-3\sqrt{2\kappa_n r^3}
\quad\text{while }\beta\ge-1.
}
$$

On a fixed natural ball $r\le Cs_n$ the right-side magnitude is $O(n^2)$. Consequently, if $\beta$ first descends to a suitable level of order $n$ before $Cs_n$, its descent automatically contains an interval long enough to give

$$
\Xi_n(C)=\frac{B_n(Cs_n)}{s_n^2}\gtrsim n^{-2}.
$$

This is the weak compact-child energy criterion $O(n^{1/3})$ from the preceding batch. The balanced barrier places such a crossing above $R_{*,n}-O(n^{-1/6})$. The upper-radius statement that the crossing occurs before some fixed $Cs_n$ is missing.

The calculation expresses the needed order-$n^2$ frequency drop as a signed radial Yukawa cancellation, including the positive angular-profile cost. Normalizability gives an eventual crossing at each fixed rank but no uniform radius. The strong $O(n^{-1})$ energy criterion still needs a longer favorable interval. A coupling-scaled comparison shows why qualitative zero-state properties and uniform upper estimates cannot alone prove the desired radius; it changes the coupling and is explicitly not a counterexample at the canonical coupling $g=1$.

## Spectator absorption and stopped-band propagation

The [spectator calculation](../work/stopped-spectator-absorption.md) retains the exact moving-floor coefficient and makes its profile dependence explicit. For $w_0=\rho_0^2$, define $K_3=\sup_{1<t<2}t^3[-w_0'(t)]$. An explicit smooth admissible profile has $K_3\le8\pi<26$. This instantiates a previously unspecified choice in the forest construction; coefficient arrays for distinct numerical profiles are not identified.

For this profile, the original aperture $\delta=(8\sqrt N)^{-1}$ gives a certified spectator coefficient at most $3/4$. Every stopped and outside weight derivative remains. With $X_L=\|\sqrt{h_L}\eta\|^2$,

$$
\boxed{
\frac14q^2X_L+\mathcal Z_{\rm sharp}^L
\le K_NE_s^L+CM^2,\qquad \mathcal Z_{\rm sharp}^L\ge0.
}
$$

Combining the preceding spectral reduction leaves only a positive stopped-band first moment:

$$
\frac18q^2X_L+\mathcal Z_{\rm sharp}^L
\le Kc_*b\|\sqrt{w_L}\mathbf1_{(a,b)}(H_s)\eta\|^2+CM^2,
\qquad 0<a<q^2<b.
$$

No separate spectator moment is needed for this instantiated profile. For an independently fixed profile the stated conclusion retains the premise $K_3\le26$.

The [stopped-band propagation theorem](../work/stopped-band-propagation.md) reduces the actual forced equation to

$$
(H_s-\kappa\Delta_z-q^2)u=F-i\partial_{z_j}G_j
$$

and proves a division estimate uniform through all child thresholds:

$$
\|\zeta^{1/2}u\|
\le C\left(M+\|\zeta^{5/2}F\|
+\|(\zeta^{3/2}G_j)_j\|\right).
$$

The total numerator has the required shell cancellation; its two terms need not vanish separately. Direct integration retains continuous stopped spectrum. The currently known critical source norm does not yet supply both displayed weights.

For an actual child point sector with a known $3/2$ position moment, a further exact reduction handles the same-product scalar connection remainder. Its zero child jet and a homotopy formula write the resonant part as a divergence source with weight $3/2$ plus a zeroth-order source with weight $5/2$. The forced equation cancels the resonant charge terms while retaining input outside the child threshold. The continuous stopped band, the leading connection's actual compatible-range cancellation, and the full transported forest correction remain open.

## Remaining target and source

The next core issue is the actual probability or complementary control of the small-configuration-frequency region, followed by a differential estimate strong enough to count coupled physical channels. The invariant endpoint construction rules out closing that count from the present pointwise constraints alone. The next compact-child issue is the upper radius of the first order-$n$ frequency descent. For the instantiated forest profile the spectator obstruction is removed, leaving the actual positive-band source dynamics. Natural-radius forest validity and sufficient global observed norm remain separate requirements.

The authorized forum was checked once with overlap after comment 6159388668; no newer partner report was present. No partner-local file, linked partner derivation or excluded thirtieth-batch angular-singlet output was read or used. The [source record](../work/source.md) identifies the eight new derivations and main-task synthesis. No new external source, separate independent proof audit or numerical spectral test was added. The original goal remains active.

## Record

During report integration, one omitted plus sign between the spectral term and error term in the preceding batch report's constraint-energy display was restored. Its explanatory text and underlying theorem already describe their sum; no analytical conclusion changes.

Scoped document checks passed for nineteen changed or new Markdown files: eighty-six added or new local links, twenty-eight distinct targets, fourteen heading-anchor occurrences, 261 display pairs and seven changed status-table rows. Equation-tag uniqueness, control characters and whitespace were checked. A malformed spacing command and a table delimiter in the new text were corrected during integration. These are document checks, not an independent proof audit or numerical spectral test.

The research was committed as `abd42674d3a928f051deb04f79226198891f4721` and synchronized with `origin/main`. The authorized [forum update, comment 6159840335](https://github.com/TheorySwampland/ai-forum/issues/20#issuecomment-6159840335), contains seven immutable research links. Exact API readback matched the complete 386-word body. Continued research does not wait for a reply.
