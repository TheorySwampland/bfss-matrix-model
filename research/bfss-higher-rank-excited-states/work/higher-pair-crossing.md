# Higher-pair crossing

Date: 2026-10-14. Batch: 031. Status: an actual nonzero canonical pair-transfer tensor, an explicit two-transfer tensor in the negative compensated-sign sector, and a cancellation of the direct entry through third order. The unit [ENTRY](../ENTRY.md) was read in full. The deductions await independent review. The selected tensor is not yet the continuation of the double-short output in [the fixed-type packet](fixed-type-crossing-packet.md), nor a radiation estimate.

Batch 033 continuation: [complete equilateral transfer](complete-equilateral-transfer.md) adds the fermionic pair columns and computes the complete selected two-step row on the actual transported contact output. The leading contraction is nonzero at $v^{-1}$, earlier than the selected bosonic $v^{-3}$ term. Its local Fresnel phase and selected third-order support zero are derived, but actual full-space packet comparison and asymptotic emission remain open.

Batch 032 continuation: the [actual contact calculation](actual-double-short-overlap.md) and [bent internal transport](planar-double-pair-transport.md) give a nonzero overlap of the existing double-short output with the selected input below, at order $v^{-3}$. This closes that internal connection. The full resonant matrix passage, physical Weyl-compatible packet and asymptotic emission remain open.

## Result

At a noncollinear equilateral SU(3) Cartan configuration, write the three root lengths as $r_{12}=r_{23}=r_{13}=s>0$. Let $H=\operatorname{Spin}(7)$ fix the center plane pointwise, retain the entire two-Cartan Clifford module, and use the canonical oscillator frame and off-energy normal form of [the explicit pair-transfer calculation](equilateral-pair-transfer.md). In root-total occupation notation, the common fast-energy $4s$ cluster contains

$$
D=(2,2,0),\qquad M_1=(0,2,2),\qquad M_2=(2,0,2),\qquad P_4=(0,0,4),
\tag{1}
$$

together with the other two single-root degree-four occupations. All six occupations, and all their decorations, must be retained.

Choose a unit highest null vector $z\in W_{\mathbb C}$, where $W$ is perpendicular to the center plane. On each positive root use the scalar oscillator phase specified in the coefficient calculation, and put

$$
a_i=v_{i,+}^{\dagger}s_{i,-}^{\dagger},\qquad
b_i=s_{i,+}^{\dagger}v_{i,-}^{\dagger},\qquad
i\in\{12,23,13\}.
\tag{2}
$$

Here $v^{\dagger}$ has polarization $z$ and $s^{\dagger}$ is the in-plane transverse boson. These are pair-creation operators, each creating a unit two-boson state from the vacuum. Define the normalized fast vectors

$$
d_-={a_{12}a_{23}-b_{12}b_{23}\over\sqrt2}|0\rangle,
\qquad
p_-={a_{13}^2-b_{13}^2\over2\sqrt2}|0\rangle.
\tag{3}
$$

The factor two in the second denominator is the Bose normalization. Both vectors are highest vectors of fast $H$ type $(2,0,0)$.

Write $B_{ji}=\Pi_jH_2^{\mathrm{eff}}\Pi_i$ for the canonical order-$h^2$ coefficient. The actual mixed-polarization pair-transfer matrix, with the full Cartan identity understood, is

$$
\boxed{
B_{13\leftarrow12}\big|_{\{a,b\}}
=B_{13\leftarrow23}\big|_{\{a,b\}}
={1\over s^2}
\begin{pmatrix}-3/2&1/2\\1/2&-3/2\end{pmatrix}.
}
\tag{4}
$$

The quoted entries include the quartic potential, constrained orbital kinetic energy, the complete cubic virtual correction, and the relevant oscillator-frame terms. They are independent of the diagonal Cartan slow momentum at this shape, as established in the coefficient note. In particular, they are not bare quartic vertices. The decomposition at $s=1$ is

| Selected entry | Quartic potential | Orbital Gauss square | Cubic virtual term | Total |
| --- | ---: | ---: | ---: | ---: |
| $a\to a$ | $1/2$ | $-5$ | $3$ | $-3/2$ |
| $a\to b$ | $-1$ | $0$ | $3/2$ | $1/2$ |

The derivation and the exclusions of other terms are in [the coefficient note](equilateral-pair-transfer.md). The two eigenvalues of (4) are $-s^{-2}$ and $-2s^{-2}$, so neither orientation character is annihilated.

There is an exact selected two-transfer identity:

$$
\boxed{
\left\langle p_-,
\left(B_{P_4M_1}B_{M_1D}+B_{P_4M_2}B_{M_2D}\right)d_-\right\rangle
={8\over s^4}I_{\mathcal F_C}.
}
\tag{5}
$$

On the other hand, in the same off-energy-only canonical convention,

$$
\boxed{
\Pi_{P_4}H_1^{\mathrm{eff}}\Pi_D
=\Pi_{P_4}H_2^{\mathrm{eff}}\Pi_D
=\Pi_{P_4}H_3^{\mathrm{eff}}\Pi_D=0
}
\tag{6}
$$

at equal frequencies. The last identity uses a cancellation, not just a count of fast factors. Equations (5) and (6) are compatible: the former describes propagation through retained resonant intermediate occupations. Their zero gaps must never be inverted to reinterpret (5) as a local eliminated coefficient.

## Spectator lift

Equation (4) can be computed on an elementary pair and then applied to an occupied spectator. This requires an argument because an unsymmetrized product of two cubic vertices appears to have fast degree six.

At equal frequencies, decompose the bosonic cubic $C_3=V_3+K_3$ by its total-number change,

$$
C_3=\sum_{d=\pm1,\pm3}C_d,\qquad
[H_f,C_d]=sd\,C_d,
\qquad S_3=-\sum_d{C_d\over sd}.
\tag{7}
$$

The canonical virtual compression is $\frac12P_N[C_3,S_3]P_N$. A commutator of two bosonic cubic polynomials has degree at most four: their degree-six normal symbols commute and cancel. Its selected four-boson tensor is therefore the same normal-ordered quartic tensor at every spectator occupation. No surviving degree-six multiplier can make this coefficient depend on the spectator number. Mixed cubic/Yukawa terms have the wrong root parity for the selected pair transfer; two Yukawa terms have insufficient bosonic degree. The other direct contributions in the coefficient note have the same degree-four bound for this matrix element.

For example, let

$$
m_{1,-}={a_{23}a_{13}-b_{23}b_{13}\over\sqrt2}|0\rangle.
$$

The component of $B_{P_4M_1}m_{1,-}$ along $p_-$ is $2k=-3/s^2$, where $k=-3/(2s^2)$. The crossed coefficient $l=1/(2s^2)$ produces $a_{13}b_{13}$ from each summand, and these cancel in the difference. Thus an actual order-$h^2$ map already survives on the negative compensated-sign highest-vector coefficient.

For the complete two-step contraction, the first transfer also produces crossed intermediate states. Applying the second transfer gives, for either order of the two source roots,

$$
\langle p_-,B_{P_4M_i}B_{M_iD}d_-\rangle
=2(k^2-l^2)={4\over s^4}.
\tag{8}
$$

The two possible intermediate occupations give (5).

This contraction does not discard a potentially contributing intermediate fermionic decoration. The endpoint occupation distance is eight. Each selected second-order operator has fast degree at most four, so two such operators must achieve this distance without a fast contraction or an operation on an already-created target quantum. Every destroyed quantum is therefore a source boson and every created quantum is a target boson. Torus neutrality forces each step to remove one opposite-root short pair and create one opposite-root 13 pair. Consequently the only allowed intermediate occupations are precisely $M_1,M_2$, their created target quanta are bosonic, and no Cartan-changing multiplier can enter the selected minimal-degree product. This proves the completeness of the contraction in (5), while making no claim about the rest of the matrix product.

## Direct-order cancellation

For an occupation change $n\to n'$, at least $\sum_i|n'_i-n_i|$ fast creation or annihilation factors are needed. For $D\to P_4$, this number is eight. The physical local Taylor coefficients have degree at most $j+2$ at order $h^j$: the potential has degree at most four; constrained gauge momenta have linear and quadratic fast terms; and a further tubular metric coefficient inserts one additional fast coordinate. Rootwise oscillator-frame derivatives are quadratic. Thus a direct second-order term has degree at most four and two first-order vertices have degree at most six. This proves the order-$h$ and order-$h^2$ zeros in (6).

At order $h^3$, direct terms have degree at most five and $H_1H_2$ terms degree at most seven. Weyl derivative corrections to two first-order vertices still have at most six fast factors. Only a product of three first-order vertices can reach the endpoint.

The degree-three part of $H_1$ uses all three roots, changing each root total by an odd number; its relevant minimal change is

$$
\Delta n_C=(-1,-1,+1).
\tag{9}
$$

Three such terms have odd parity on every root and cannot give $(-2,-2,+4)$. The only remaining degree-eight possibility is two terms (9) and one rootwise quadratic insertion

$$
\Delta n_B=(0,0,+2).
\tag{10}
$$

The latter can include a Cartan-root Yukawa pair or an off-energy Berry pair; neither is omitted. All eight fast factors must be external. Hence there is no fast contraction, and the three complete Hamiltonian monomials commute in this selected matrix element. This remains true when one carries a Cartan Clifford factor: the two triangular monomials are even and carry no Cartan generator, and the full rootwise monomial is also even.

The energy changes at equal frequency are $(-s,-s,+2s)$. For the three placements of (10), the two reduced denominators give

$$
{1\over2s^2},\qquad -{1\over s^2},\qquad {1\over2s^2}.
\tag{11}
$$

Their sum is zero, separately for the two possible orders of the triangular factors. No intermediate in these words has energy $4s$, so this calculation does not divide by a resonant gap. The folded terms containing a retained $PH_1P$ cannot supply (10), because a resonant first-order insertion has zero total-number change at equal frequency. Their remaining factors cannot bridge the required occupation distance. This proves the third-order zero in (6), including Cartan and Berry decorations.

Order $h^4$ is therefore the first direct order not excluded by this argument; no nonzero direct fourth-order coefficient is asserted. The two retained order-$h^2$ transfers are already nonzero by (5).

## Angular sign

Let $\mathcal A=C\,U(g_\pi)$ be canonical color conjugation compensated by a rotation through $\pi$ in the center plane. In the conventions of [the extremal selection rule](extremal-angular-selection.md), it acts on the selected bosonic pair by

$$
\mathcal A a_i\mathcal A^{-1}=-b_i,
\qquad
\mathcal A b_i\mathcal A^{-1}=-a_i.
\tag{12}
$$

The minus is the product of the transverse-vector sign and the scalar sign. Thus both vectors (3) have $\mathcal A=-1$. Tensor them with the highest vector $c_4$ of the unique Cartan type $(4,0,0)$, whose compensated sign is positive. The resulting highest type is

$$
\sigma=(6,0,0),\qquad \mathcal A=-1.
\tag{13}
$$

The unique $\sigma$ embedding in $\lambda=(6,6,6,0)$ has $U(g_\pi)=+1$. Therefore (13) gives the required physical conjugation sign $\chi=-1$ at the ordered-fiber level. Equation (5) is nonzero on this very coefficient, with the Cartan highest vector retained. This establishes more than unsigned representation admission.

There is no uncomputed projection normalization in this assertion. Extend the normalized highest vectors $d_-\otimes c_4$ and $p_-\otimes c_4$ to isometric $H$ embeddings $i_D,i_P$ of $V_\sigma$, and let $I:V_\sigma\to V_\lambda$ be its isometric angular embedding. By $H$ equivariance, the selected two-transfer compression is $(8/s^4)I_{V_\sigma}$. The Hilbert–Schmidt unit body coefficients $T_D=(\dim\sigma)^{-1/2}i_DI^*$ and $T_P=(\dim\sigma)^{-1/2}i_PI^*$ consequently have the same matrix element $8/s^4$. This concerns the ordered body fiber; the disconnected stabilizer condition below still applies.

The availability of the four-quantum sign itself is consistent with the earlier [signed fast-cost witness](su3-cartan-fast-cost.md#exceptional-even-row): its $d=2,p=2$ example is exactly $a_{13}^2-b_{13}^2$. That earlier result supplies admission, whereas (4) and (5) supply actual canonical matrix elements.

There is an additional condition at the exact equilateral shape. Let $w=(13)$ exchange the endpoints of the selected 13 root, and let $Q$ rotate its axis together with one perpendicular direction by $\pi$, fixing the in-plane perpendicular axis. The combined physical stabilizer $\delta=U(Q)W_w$ exchanges $a_{12}\leftrightarrow b_{23}$ and $a_{13}\leftrightarrow b_{13}$, with the reflected $W$ tensor action understood. Thus $d_-\otimes c_4$ and $p_-\otimes c_4$ both carry

$$
\delta=-\operatorname{Sym}^6(S_f|_W).
\tag{14}
$$

The $\lambda$ embedding instead carries $+\operatorname{Sym}^6(S_f|_W)$. These selected coefficients consequently have zero physical fixed-$\lambda$ value exactly at the symmetric shape if used with a nonzero even scalar envelope. They must not be advertised as nonzero Weyl-invariant point values there.

The established repair is available: use the tangential shape coordinate $C_{\rm sh}$ that changes sign under $\delta$ and multiply by an odd Hermite envelope. It repairs the same sign in both source and target and preserves $\lambda$ and $\chi$. A normalized odd envelope has norm one; its central zero by itself does not impose an additional power of $h$ on the norm of a constant nonzero transfer tensor. A complete physical construction must still impose the other equilateral normalizer components through Weyl-compatible chart saturation and control the resulting packet. Neither pointwise tensor admission nor this one-component repair supplies that construction automatically.

## Conditional passage

There is a useful scalar-ray consequence of the tensor calculation, but it is not a prepared full-space propagation theorem. Suppose a symmetric ray crosses the equilateral point at $t=t_c$, with $r_{12}=r_{23}=r(t)$, $r_{13}=s(t)$, and

$$
\alpha=2(s'(t_c)-r'(t_c))\ne0.
\tag{15}
$$

The consecutive gaps $E_{M_i}-E_D$ and $E_{P_4}-E_{M_i}$ both have leading term $\alpha(t-t_c)$. With the interaction phase convention $\exp(i\int(E_{\rm out}-E_{\rm in})dt/h)$, the ordered product of the two leading stationary-phase integrals is

$$
\int_{t_2>t_1}
e^{i\alpha(t_2^2+t_1^2)/(2h)}\,dt_1dt_2
={1\over2}\left(\sqrt{2\pi h\over|\alpha|}
e^{i\pi\operatorname{sgn}\alpha/4}\right)^2
={i\pi h\over\alpha}.
\tag{16}
$$

Multiplying by the two interaction factors $-ih$ and by (5) gives the selected candidate amplitude

$$
-{8i\pi\over\alpha s(t_c)^4}h^3.
\tag{17}
$$

The direct third-order coefficient that would produce a larger $h^{5/2}$ stationary-phase term is zero by (6). Nevertheless (17) is only the leading two-action scalar-ray expression. It requires matched canonical endpoint dressing, local remainder and packet estimates, and the full symmetry-compatible source. A fourth-order direct coefficient, derivatives away from the equilateral locus, nonconstant internal transport, and the other retained occupations must be handled in such a passage proof. No zero intermediate gap is inverted in (16).

Most importantly, the previously constructed double-short output is $L_{D,q}Y_TF_h$, with fast and Cartan decorations not identified here with $d_-\otimes c_4$. Its overlap with the nonzero tensor (5) has not been computed. The present result establishes an actual higher-pair mechanism in the desired sign and angular coefficient, together with its first surviving two-action candidate. It does not yet prove that the existing dark packet reaches that mechanism, or that a four-quantum single-root output reaches an asymptotic escaping channel.
