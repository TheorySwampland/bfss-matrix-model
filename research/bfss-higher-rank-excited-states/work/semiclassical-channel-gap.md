# Semiclassical channel gap

Date: 2026-10-12. The unit [ENTRY.md](../ENTRY.md) and [STATUS.md](../STATUS.md) were read in full. This note separates the completed quantum consequences of the classical SU(3) inequality from the operator comparison still needed for a global spectral-bottom asymptotic. The discussion below records the gap as it stood in batch 006.

Batch-007 update: [global-high-spin-bottom.md](global-high-spin-bottom.md) now closes this gap for ordinary sectors and exact positive superspin sectors with either conjugation sign. The proof estimates the unprojected principal charge squares first and applies the occupation projection only inside the nonnegative ungauged internal form. It avoids the full-charge projection commutator described below. The new theorem remains pending independent review; the unresolved issue is now the subleading binding sign and eigenstate existence.

## Prior comparison

For ordinary weights $\lambda^{(k)}/k\to\Lambda$ with $\Lambda_3>0$, the actual essential threshold satisfies

$$
\frac{\tau_{\lambda^{(k)}}}{k^{4/3}}
\longrightarrow F(\Lambda_2,\Lambda_3,\Lambda_4)
=:F_\Lambda.
$$

The [localized coherent-state bound](localized-coherent-bound.md) now supplies an explicit lower remainder for vectors in the actual rotation sector supported in $|X|\le k^{1/3+\beta}$, $\beta<1/2$:

$$
q_3(\Psi)\ge
k^{4/3}F(\lambda_2/k,\lambda_3/k,\lambda_4/k)
-Ck^{5/6+\beta}.
\tag{1}
$$

It also applies under the corresponding second-moment hypothesis. The [eigenstate escape theorem](high-spin-eigenstate-escape.md) separately proves that exact eigenvectors with $\limsup E_k/k^{4/3}\le F_\Lambda$ have $O(k^{-\infty})$ norm in every fixed ball $|X|\le Rk^{1/3}$. Neither result covers the full separating region by itself.

The tempting global conclusion

$$
\frac{\inf\sigma(h_{3,\lambda^{(k)}})}{k^{4/3}}
\longrightarrow F_\Lambda
\tag{2}
$$

has not been proved here. Its upper limit is at most $F_\Lambda$ because the full spectral bottom is no greater than the essential threshold. The remaining issue is the lower limit for states escaping on scales that depend on $k$.

## Vacuum projection scale

Let $L$ denote a physical annular radius and $E=q_3(\Psi)$ for an annular vector of norm one in the scalar $2+1$ tube. The established [positive-energy projection](positive-energy-projection.md) gives

$$
\|(1-P_{\rm fast})\Psi\|^2
\le C\frac{E+1}{L},
\tag{3}
$$

up to the additional small tube-width error when the common scalar-center vacuum is used. For $E=O(k^{4/3})$, a small norm loss based on (3) alone requires $L\gg k^{4/3}$. The natural internal scale is only $k^{1/3}$, and (1) remains asymptotically sharp on growing cores with radius smaller than $k^{5/6}$. Thus the existing estimates do not overlap uniformly.

This is not fixed by treating the Yukawa term as globally subleading. In scaled coordinates $X=k^{1/3}Y$, it is $hV_F(Y)$ with $h=1/k$, and its norm grows like $h|Y|$. Along the channel, the negative fast fermionic energy and positive transverse oscillator zero-point energy cancel at order $L$. A scalar lower symbol can lose that cancellation even at fixed total angular spectrum, as the explicit family in [localized-coherent-bound.md](localized-coherent-bound.md) shows.

## Occupation instead of vacuum

The raw oscillator estimate established before vacuum extraction controls the bosonic number operator $\mathcal N_b$:

$$
\langle\mathcal N_b\rangle\le C(1+E/L).
\tag{4}
$$

Indeed, the raw bounds on $t$ and $p_t$ are $O(1+L^{-1/2}\sqrt E)$, and the oscillator number is quadratic in these variables. A spectral cutoff at

$$
M=A(1+E/L),\qquad A\gg1,
\tag{5}
$$

therefore loses only $O(A^{-1})$ norm squared by Markov's inequality. For $L=rk^{1/3}$ and $E\le C_0k^{4/3}$,

$$
\frac Mk\le\frac Ak+\frac{C_0A}{r}.
\tag{6}
$$

Thus a finite-occupation bundle can retain almost all probability while its representation weights are small compared with $k$, in the sequential limit with $A$ fixed and then $r\to\infty$. The condition needed is $A/r\to0$, not merely smallness of a formal remainder proportional to $A/r^2$.

Equations (4)–(6) are norm and representation controls. They do not by themselves control the quadratic form of the occupation-cutoff vector: derivatives of its covariant spectral projection and its commutators with the full charge still have to be estimated uniformly in $M$.

## Charged internal coefficient

An occupied fast oscillator transforms nontrivially under the residual block SU(2). Consequently its internal coefficient need not be a physical SU(2) singlet. Applying the ordinary physical SU(2) threshold directly to that coefficient would be incorrect.

The [charged SU(2) semiclassical bound](charged-su2-semiclassical-lower.md) resolves this internal representation issue. For a total internal color type $\tau$, let $H_2^{\rm ung}$ denote the Schrödinger expression before imposing Gauss law. If

$$
\mu^{(k)}/k\to u,
\qquad u_2>0,
\qquad C_{\rm col}(\tau^{(k)})/k^2\to0,
$$

then its high-rotation Friedrichs restriction obeys

$$
\liminf_k k^{-4/3}\inf\sigma(H_{2,\mu^{(k)},\tau^{(k)}}^{\rm ung})
\ge F(u_1,u_2,u_3).
\tag{7}
$$

The confinement estimate gives position and momentum tightness uniformly in $\tau$, and the scaled color Casimir forces the classical Gauss moment to vanish in the limit. A fast fiber with occupation at most $M$ has color weight $O(M+1)$ and angular weight $O(M+1)$. Branching gives the necessary internal inequalities

$$
\mu_i\ge\lambda_{i+1}-C(M+1),\qquad i=1,2,3.
\tag{8}
$$

Together with (7), these prove that the internal coefficient retains the lower limit $F_\Lambda$ whenever $M=o(k)$. The charged note includes the corresponding uniform sequential-limit statement.

There is also an operator-square distinction. A single slow charge squared contains an internal Gauss term on this coefficient. The trace-free spinor gamma matrices cancel that term only after averaging all sixteen charges:

$$
\frac1{16}\sum_{\alpha=1}^{16}(Q_\alpha^s)^2
=H_2^{\rm ung}+H_{\rm center}.
\tag{9}
$$

This exact ungauged identity supplies the appropriate slow form for an occupation-resolved comparison. It cannot be replaced by a physical single-charge square identity on a color-charged coefficient.

## Former missing estimate

To turn these pieces into (2), a proof still needs a uniform comparison of the actual physical form with the slow charged form on the retained occupation bundle. It must include the covariant fast projection, its derivative and cutoff terms, the exact slice density and longitudinal gauge substitution, and control in the regular three-singleton region. The scalar vacuum proof establishes none of these bounds uniformly over a number of oscillator levels growing like (5).

A plausible scale split is to use the existing vacuum estimate for $L\ge A(E+1)$ and the occupied bundle for $rk^{1/3}\le L\le A(E+1)$. One would then take $A$ large, the scalar-tube width small, and $r$ large with $A/r\to0$, before combining annuli with invariant IMS localization. This specifies a feasible parameter regime, but the required uniform slice estimate is still missing. No proposed remainder at this step is used as an established bound.

The missing estimate is consequential. If it were proved, the growing-core lower bound and channel upper bound would establish (2), implying that any subthreshold high-spin binding energy is $o(k^{4/3})$. Until then, only the localized lower bound and the exact-eigenstate escape result are claimed for the full SU(3) operator. Neither a favorable subleading sign nor an unbounded sequence of positive point eigenvalues has been obtained.
