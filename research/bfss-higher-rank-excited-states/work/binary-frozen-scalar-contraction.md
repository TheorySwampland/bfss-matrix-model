# Binary frozen scalar contraction

Date: 2026-10-25. Batch: 100. The [entry](../ENTRY.md) was read in full and the current batch-099 status inspected. The complete Clifford-scalar coefficient of the frozen Yukawa/gauge core is $-936/m^5$. Adding the accepted entire pure-quartic frozen increment gives $-1665/(4m^5)$ for the frozen $W+G+\mathcal U$ core. This completes that specified scalar sector; it is not the complete physical constant $c_0$.

The new [exact script](binary-frozen-scalar-contraction.py) and [output](binary-frozen-scalar-contraction.json) contract every neutral scalar and pair component. Only the existing color, gamma and one/two-fast-particle definitions are loaded from [the earlier quartic script](binary-neutral-quartic-contraction.py). Its pair-source calculation, quartic coefficient function and invariant solve are not executed. The pure-quartic arithmetic is also not rerun.

## Normalized frozen formula

Use the globally plus-Yukawa convention, the full 64-generator neutral Clifford fiber, and the unit-mass frozen notation of [the source ledger](binary-fifth-order-neutral-quartic-ledger.md):

$$
P=|\Omega\rangle\langle\Omega|,
\quad Q=1-P,
\quad R=Qh_0^{-1}Q,
\quad Z_G=QGP,
\quad Z_W=-\frac12QW^2P,
\quad Z=Z_G+Z_W.
\tag{1}
$$

The accepted relation $RWP=WP/2$ gives the exact normalized fourth coefficient

$$
K_{5,WG}=m^{-5}\left[-Z^*RZ+\frac14PWGWP
-\frac12\{M_2,K_2\}\right],
\qquad M_2=48I,\quad K_2=-72I.
\tag{2}
$$

The fold in (2) is therefore $3456I$. It survives in scalar grade even though it was absent from the previous Clifford-degree-four contraction. The four-Yukawa word is $-Z_W^*RZ_W$, the gauge-square word is $-Z_G^*RZ_G$, and the two outer mixed words are $-2\operatorname{Re}Z_G^*RZ_W$. The third mixed placement is the central term in (2). No frozen word is omitted.

## Scalar Clifford extraction

Normalize the neutral trace by the Clifford-module dimension. With $\{\eta_p,\eta_q\}=\delta_{pq}$, the scalar and degree-two monomials satisfy

$$
[I^*I]_0=1,\qquad
[(\eta_p\eta_q)^*(\eta_r\eta_s)]_0
=\frac14\delta_{pr}\delta_{qs}
\quad(p<q,\ r<s),
\tag{3}
$$

and the scalar–pair cross vanishes. Both $Z$ and $g_aWP$ have only these neutral degrees. Their scalar norms therefore require all 2016 pairs, together with their neutral-scalar components. Restricting to distinct four-external-index coefficients, as appropriate for the earlier quartic calculation, would miss the present contraction.

The new calculation represents two-boson states by ordered creation pairs; a repeated boson index has norm squared two. Two-fast-fermion states use the usual exterior ordering and norm one. The $Z$ support consists of $(N_b,N_f)=(2,0),(0,2),(2,2)$, with inverse energies $1/2,1/2,1/4$. The integer source inner product consequently uses weights $2,2,1$, equal to four times $R$, and includes the boson factorial.

For a neutral pair, the stored $Z_G$ and $Z_W$ amplitudes are sixteen times the physical amplitudes. The stored $g_aWP$ amplitudes are $4\sqrt2$ times the physical amplitudes. Factoring $\sqrt3$ out of each external center-color Majorana leaves Gaussian-integer entries; its squared factor is restored in each pair norm. Thus the scalar pair denominators for the four rows of (2) are respectively

$$
4096,\qquad 2048,\qquad 4096,\qquad 1024,
\tag{4}
$$

where the second includes the two outer words. For the neutral-scalar source the corresponding denominators are $1024,512,1024,256$, because (3) supplies no factor $1/4$.

The central norm is positive with its physical normalization:

$$
\frac14PWGWP=\frac18\sum_{a=1}^4(g_aWP)^*(g_aWP),
\qquad G=\frac12\sum_ag_a^2.
\tag{5}
$$

This identity fixes both the sign and the extra factor in the last row.

## Complete contraction

The neutral-scalar connected gauge source is zero. The corresponding Yukawa source is exactly

$$
[Z_W]_0=-6(|z|^2-16)P,
\qquad [Z_G]_0=0.
\tag{6}
$$

Its weighted norm contributes $-288$ to the four-Yukawa row. The scalar component of $g_aWP$ contributes another $24$ to the central row. These terms are included alongside every neutral-pair component in the new exact result:

| Word | Neutral-scalar source | Neutral-pair source | Total |
| --- | ---: | ---: | ---: |
| Four Yukawa vertices | $-288$ | $-5016$ | $-5304$ |
| Two outer gauge/Yukawa placements | $0$ | $-96$ | $-96$ |
| Gauge square | $0$ | $-144$ | $-144$ |
| Central gauge/Yukawa placement | $24$ | $1128$ | $1152$ |
| Accepted positive-Gram fold |  |  | $3456$ |

Consequently

$$
\boxed{[K_{5,WG}]_0
=\frac{-5304-96-144+1152+3456}{m^5}I
=-\frac{936}{m^5}I.}
\tag{7}
$$

The recorded integer pair numerators are $20545536$, $196608$, $589824$ and $1155072$ in the order of the first four rows. Each pair source has at most 1008 nonzero entries and Gaussian-integer components of magnitude at most eight. The accumulated values lie below $2^{45}$, and the code checks exact integral real and imaginary parts. Final divisions use exact rationals. The computation uses small excitation dictionaries and no full Fock matrix.

## Quartic and scalar shift

The [accepted complete quartic frozen increment](binary-quartic-mixed-scalar.md#frozen-quartic-increment) is $2079/(4m^5)$, including its self-return, all three mixed placements and the change in the fold. Adding it once to (7) gives

$$
\boxed{[K_{5,WG\mathcal U}]_0
=\frac1{m^5}\left(-936+\frac{2079}{4}\right)I
=-\frac{1665}{4m^5}I.}
\tag{8}
$$

This addition does not include the ordinary quartic Born–Huang cross $-315/(2m^5)$ or the separate canonical force-frame scalar $66/m^5$. Those belong to the differential/normalization assembly and remain separately located.

A scalar order-two fast operator $S=sI$ has zero normalized frozen fourth increment. Indeed $QSP=0$, its central insertion is $sPW^2P/4=48sI$, and its fold is $-48sI$. Its cross with $Q\mathcal UP$ is zero as well. Thus if the actual leading scalar geometric operator is identified as $S=-24I$, its central value $-1152$ and fold $+1152$ cancel, leaving (8) unchanged. This identity does not replace the independent derivation of the actual geometric operator or of its next jet.

The remaining physical scalar consists of the explicitly separate geometric/density operator and direct higher jet, differential and Born–Huang return, gauge-momentum contribution, canonical graph comparison and Weyl lower terms. Equation (8) completes the frozen core with its proper fold; it does not assign any of those remaining pieces or infer a value of $c_0$ from compatibility. The new contraction awaits independent review.
