# Binary two-column radiation

Date: 2026-10-20. Batch: 064. Status: a physical two-copy rank bound for the accepted complete late-triangle coefficient and a local fixed-energy left parametrix on the corresponding two scalar-envelope input family. The proof uses the already accepted batch-061 matrices; no coefficient certificate was rerun. It does not identify these inputs with a subspace of the global Hermitian matching kernel, or eliminate cancellation from other incoming decorations. The deductions await independent review. The unit [ENTRY](../ENTRY.md) was reread in full; no forum, partner unit, or unchanged certificate was used.

## Statement

Keep the ordinary type \(\Lambda=(6,6,6,0)\), physical conjugation sign \(-1\), full Cartan Clifford module, canonical reconstruction convention, and symmetric late crossing \(r_{12}=r_{23}=3s/2\) of [principal radiation](binary-principal-radiation-tensor.md). Let \(b_{3,PT}\) be the complete order-three coefficient from \(T111\) to \(P004\).

There are isometric physical source and detector inclusions

$$
J_T:\mathbb C^2\longrightarrow\mathcal M_{T,\Lambda,-},
\qquad
J_Z:\mathbb C^2\longrightarrow\mathcal M_{P,\Lambda,-},
$$

where \(\mathcal M\) denotes the normalized ordinary-type multiplicity coefficient, with the disconnected shape condition retained. Their two columns are the physical completions of \(S_{RC}\) and \(S_{RE}\) in [the bright-column calculation](late-triangle-bright-column.md). With compatible detector phases,

$$
\boxed{
J_Z^*b_{3,PT}J_T
=-\frac43s^{-7/2}I_2.
}
\tag{1}
$$

Consequently

$$
\|b_{3,PT}J_Ta\|
\ge\frac43s^{-7/2}\|a\|,
\qquad a\in\mathbb C^2.
\tag{2}
$$

The two dimensions in (1) are two ordinary-type multiplicities. They are not the eight components of an arbitrary ordered fast spinor and not the \(714\) polarizations of one \(\operatorname{Spin}(7)\) representation.

At the symmetric shape, the physical sections use the same odd asymmetry profile as the established preparation. Their pointwise value at zero asymmetry is zero. Equation (1) is the coefficient identity on the compatible body module before multiplying by that odd scalar; it is not a claim of a nonzero physical section value on the fixed stratum. The induced estimate on normalized odd envelopes has no additional small-\(h\) loss.

## Cartan distinction

Use the two normalized Jacobi Cartan colors

$$
E=\eta_{12}+\eta_{23},
\qquad
C=\frac{\eta_{12}-\eta_{23}}{\sqrt3},
\tag{3}
$$

as in [actual double-short overlap](actual-double-short-overlap.md#exact-contraction). Each color carries sixteen real Clifford generators and its full \(256\)-dimensional graded spin module. Write \(\epsilon_E,\epsilon_C\) for the two fermion-parity operators. These are the Clifford volume operators of the respective sixteen-generator modules, with the original bosonic highest vectors assigned sign \(+1\).

Spatial \(\operatorname{Spin}(9)\) acts separately on the two colors and preserves their parity. Physical conjugation negates the Cartan generators and also preserves each parity, since each color has sixteen generators. The residual long-pair transposition satisfies

$$
W_{13}:E\longmapsto-E,\qquad C\longmapsto C.
\tag{4}
$$

It therefore preserves both parities. The compensating spatial rotations in the physical conjugation and disconnected Weyl conditions preserve them as well. No operation in this local stabilizer interchanges the two colors.

The factors denoted \(C_+,C_-\) are the two half-Clifford factors of the \(C\)-color module; \(E_+,E_-\) have the corresponding meaning for \(E\). A change to the odd vector \(c_{C_+,\nu}\), together with its reflected \(C_-\) companion, lies in

$$
(\epsilon_C,\epsilon_E)=(-1,+1).
$$

A change to \(c_{E_-,\nu}\), together with its reflected \(E_+\) companion, lies in

$$
(\epsilon_C,\epsilon_E)=(+1,-1).
\tag{5}
$$

Thus the physical completions of the two displayed ordered columns cannot be identified by their disconnected companions.

The designated pair \(13\) is the unique shortest pair in a sufficiently small box around this late crossing. Its other Weyl translates lie in three disjoint chart choices. Transport (3) by the actual color permutation on each chart. This defines the parity distinction equivariantly; a permutation relating two charts does not require the \(E,C\) frame in one chart to remain fixed. The full Weyl saturation is a unitary direct sum with the established fixed normalization.

## Physical source

There is a useful construction which avoids assuming that an arbitrary ordered vector survives physical projection. Let \(N_{F,\mathrm{short}}\) and \(N_{F,\mathrm{long}}\) count the fast fermions on the two designated short roots and on the designated long root, including both orientations. On the triangle fiber define the mutually orthogonal projectors

$$
\begin{aligned}
\mathsf P_C
&=\frac{1-\epsilon_C}{2}\frac{1+\epsilon_E}{2}
\,\mathbf1_{\{N_{F,\mathrm{short}}=1,\,
N_{F,\mathrm{long}}=0\}},\\
\mathsf P_E
&=\frac{1+\epsilon_C}{2}\frac{1-\epsilon_E}{2}
\,\mathbf1_{\{N_{F,\mathrm{short}}=1,\,
N_{F,\mathrm{long}}=0\}}.
\end{aligned}
\tag{6}
$$

Rootwise fast-fermion counts are preserved by spatial covariance, conjugation, and root relabeling. Consequently (6), with the chart transport just described, commutes with the physical type, sign, and Weyl conditions. Commutation with the Hamiltonian is neither asserted nor needed.

Apply (6) to the complete transported physical triangle coefficient \(u_{T,v}\) in [late triangle transfer](binary-late-triangle-transfer.md#exact-transported-source). Its exact four-family expansion has active systems \((R,C_+,E_-,L)\) and \((R,C_-,E_+,L)\). The first projector retains precisely the \(RC\) terms in the two orientations; the second retains precisely the \(RE\) terms. The \(CL,EL\) terms have one long fast fermion and are removed. The \(CC,EE,CE,RL,RR,LL\) terms fail either the color parity or the fast-count condition.

Both projections are nonzero for sufficiently large fixed \(v\), because

$$
-x_Rx_C=\frac{2\sqrt{3a_0}}v+O(v^{-3}),
\qquad
-x_Rx_E=\frac{2\sqrt{a_0}(\sqrt2-1)}v+O(v^{-3}).
\tag{7}
$$

Normalize each projected coefficient. This constructs the two columns of \(J_T\) as physical coefficients and proves their orthogonality by (5). It also proves that both inherit the original compensated-conjugation sign and disconnected character, including the odd asymmetry factor. The argument does not try to infer physical nonvanishing from ordered Cartan orthogonality alone.

More explicitly, in one positive-orientation chart their unit highest vectors are

$$
\begin{aligned}
S_C^+
&=-\frac14\sum_{\mu,\nu}J_{\mu\nu}
R_\mu^\dagger B_{31,z}^\dagger\Omega
\otimes c_{C_+,\nu},\\
S_E^+
&=-\frac14\sum_{\mu,\nu}L_{\mu\nu}
R_\mu^\dagger B_{31,z}^\dagger\Omega
\otimes c_{E_-,\nu},
\end{aligned}
\tag{8}
$$

where

$$
R_\mu^\dagger
=F_{12,\mu}^\dagger B_{23,z}^\dagger
-B_{12,z}^\dagger F_{23,\mu}^\dagger,
\qquad
J=\gamma(u)\gamma(z)|_{S_-},
\qquad
L=\gamma(z):S_+\to S_-.
\tag{9}
$$

The three unchanged Cartan factors remain in their original highest vectors. Each source has norm one since \(\|J\|_{\mathrm F}^2=\|L\|_{\mathrm F}^2=8\) and the fast factor in (8) has squared norm two for each \(\mu\).

Each source and its compensated-conjugation companion have distinct triangle orientation and distinct changed Cartan half-factor. They are orthogonal. Their normalized physical completion consequently uses the factor \(1/\sqrt2\). The remaining disconnected operation maps this same pair to itself. Its character is already fixed by the construction (6); it does not create an additional independent projection loss.

## Detector and coefficient

Define the unit ordered detector vectors

$$
t_C^+=\frac1{\sqrt8}\mathcal Z_{C_+}(\gamma(u)J),
\qquad
t_E^+=\frac1{\sqrt8}\mathcal Z_{E_-}(\gamma(u)L),
\tag{10}
$$

using the full decorated target

$$
\mathcal Z_A(T)
=\sum_{\lambda,\nu}T_{\lambda\nu}
B_{13,u}^\dagger B_{13,z}^\dagger
F_{31,\lambda}^\dagger B_{31,z}^\dagger
\Omega\otimes c_{A,\nu}.
\tag{11}
$$

The accepted complete short-source matrix is

$$
M_{12}-M_{23}
=\sqrt2\,\gamma(u)\left(I-\frac i3K\right),
\qquad KJ=iJ,\quad KL=iL.
\tag{12}
$$

Equations (8)–(12) give

$$
\langle t_C^+,b_{3,PT}S_C^+\rangle
=\langle t_E^+,b_{3,PT}S_E^+\rangle
=-\frac43s^{-7/2}.
\tag{13}
$$

This is the complete coefficient, not just its static part. The accepted geometric exclusion applies separately to both inputs: the necessary extra long bosonic pair is killed by \(u\cdot z=z\cdot z=0\), and a long fermionic pair would introduce an unwanted \(F_{13}\). The target lies in the kernels of all three excluded pair annihilators \(Q_u,Q_W,Q_F\).

At the minimal external fast degree five, the complete coefficient has no uncontracted Cartan generator. Terms with one would have insufficient fast degree for \(T111\to P004\). Cartan contractions have already been included in (12). Hence the tested coefficient preserves the full Cartan state, and

$$
\langle t_C^+,b_{3,PT}S_E^+\rangle
=\langle t_E^+,b_{3,PT}S_C^+\rangle=0.
\tag{14}
$$

This also prevents the negative-orientation source companion, whose changed Cartan half-factor is \(C_-\) or \(E_+\), from contributing to the displayed positive-orientation detector. It is the reason that completing the source cannot cancel (13).

The two-vector companion space generated by each detector and its compensated-conjugation image is stable under the disconnected operation. Indeed that operation exchanges the two long orientations, reflects the same Cartan half-factor, and transports the displayed vector tensor \(\gamma(z)\) covariantly. Equivariance of \(b_{3,PT}\), the physical source construction (6), and the nonzero coefficient (13) force its nonzero projected detector component to have the same disconnected character as the source. Otherwise the pairing would vanish. Thus each normalized physical detector is the corresponding two-companion completion, again with factor \(1/\sqrt2\), and not a vector requiring a further shrinking projection.

The two equal-magnitude diagonal coefficients in its two orientations combine to the same coefficient (13) between normalized physical completions. The two color sectors remain orthogonal. Finite Weyl saturation multiplies both source and detector by the same fixed normalization and preserves that coefficient.

For the angular normalization, the spinor-Cartan contraction in each column is the \(\operatorname{Spin}(7)\) vector tensor \(\gamma(z)\), up to the constant equivariant unitary \(\gamma(u)\). Together with the two fast highest bosons and three unchanged Cartan highest vectors it gives a highest vector of \(\sigma=(6,0,0)\). The source has the same type. Let \(j_{T,A},j_{Z,A}:V_\sigma\to\mathcal F\) be the isometric embeddings defined by these unit highest vectors, and let \(I:V_\sigma\to V_\Lambda\) be the original angular embedding. In the direct multiplicity convention the body maps are

$$
d_\sigma^{-1/2}j_{T,A}I^*,
\qquad
d_\sigma^{-1/2}j_{Z,A}I^*,
\qquad d_\sigma=714.
\tag{15}
$$

Schur's lemma turns (13) into the same scalar on \(V_\sigma\). The Hilbert–Schmidt pairing of the two maps in (15) cancels the factor \(d_\sigma\) against their normalization. The physical lift has the exact Gram stated in [fixed-type preparation](fixed-type-crossing-packet.md#normalized-multiplicity). There is no factor \(714^{-1/2}\), and no \(h\)-dependent angular loss. This proves (1).

## Uniform local bound

Choose a sufficiently small fixed phase box around the crossing and extend the two source and detector copies smoothly with an equivariant metric connection. Keep the moving physical type, sign and disconnected condition. The canonical coefficient is smooth on this regular box, including on the crossing hypersurface. Define

$$
B(z)=J_Z(z)^*b_{3,PT}(z)J_T(z).
$$

At its central point \(z_0\),

$$
B(z_0)=-\frac43s_0^{-7/2}I_2.
$$

After shrinking the box, continuity gives the uniform estimate

$$
\boxed{
\sigma_{\min}(B(z))
\ge \frac23s_0^{-7/2}=:c_B>0.
}
\tag{16}
$$

Away from the central symmetric geometry, the chosen extensions need not keep the tested matrix exactly diagonal. Equation (16) requires only continuity of the full coefficient. The fixed speed is chosen first; the box and constants are independent of \(h\).

## Local stationary left parametrix

Take a regular energy \(E\) and small incoming and outgoing sections immediately before and after this one crossing. Use the actual positive normal roots and unit-flux Poisson normalization. Pull \(J_T\) back from the crossing by the actual incoming internal transport, and transport \(J_Z\) forward by the actual outgoing internal transport. The inputs are two arbitrary compatible transverse scalar envelopes multiplying those incoming columns; every other incoming occupation coefficient is set to zero in this local problem. This is the local one-way Cauchy freedom described in [stationary contact Cauchy freedom](stationary-contact-cauchy-freedom.md#flux-relation), applied away from the contact focus.

Let \(\kappa_E\) be the exact switched canonical map between these sections, and let \(U_{\kappa_E,h}\) include its exact action and unitary half-density. Project the outgoing coefficient onto the two transported detector rows. To obtain the stationary operator directly, conjugate the retained local equation by the incoming and outgoing one-way Poisson maps. Its one-switch term has factor \(-ih^2\), with an oscillatory integral over the switch time. The phase is stationary precisely where \(V_P=V_T\); its second derivative there is the nonzero crossing slope \(\beta_\ell\), in the convention of [principal radiation](binary-principal-radiation-tensor.md#late-passage-and-capture). The matrix amplitude is \(B\), with the exact incoming and outgoing internal transport just specified. The stationary-phase expansion on a fixed box is uniform in the transverse variables and in \(E\) on a small regular interval. It gives

$$
\mathsf S_{\mathrm{br},h}(E)
=h^{5/2}U_{\kappa_E,h}
\operatorname{Op}_h(a_0(E,\cdot))
+O_{2\to2}(h^{7/2}),
\tag{17}
$$

with central symbol

$$
a_0(E,z_0)
=-i e^{-i\pi/4}
\sqrt{\frac{2\pi}{|\beta_\ell|}}\,
\left(-\frac43s_0^{-7/2}\right)I_2.
\tag{18}
$$

The corresponding symbol throughout the box is the same nonzero one-switch scalar multiplying the transported matrix \(B\), in the chosen unitary frames. The factor \(h^{5/2}\) comes from \(h^3/(ih)\) in the transport equation and \(h^{1/2}\) from the nondegenerate switch integral. The next symbol and stationary-phase terms are \(O(h^{7/2})\); the existing higher-order matched local reconstruction has smaller error on this fixed finite-graph family. At fixed energy the transverse amplitude remains free; the stationary Poisson construction fixes the longitudinal dependence. No time-packet spectral-density estimate is used to obtain (17).

The crossing slope \(\beta_\ell\) is bounded away from zero on a sufficiently small regular energy and phase neighborhood. Equation (16) therefore makes \(a_0\) a uniformly invertible \(2\times2\) symbol. If \(Q_h\) is supported in the inner phase box, the local operator

$$
\mathsf L_{\mathrm{br},h}(E)
=h^{-5/2}\operatorname{Op}_h(a_0(E,\cdot)^{-1})
U_{\kappa_E,h}^*
\tag{19}
$$

with an outer cutoff satisfies

$$
\boxed{
\mathsf L_{\mathrm{br},h}(E)
\mathsf S_{\mathrm{br},h}(E)Q_h
=Q_h+O_{2\to2}(h),
\qquad
\|\mathsf L_{\mathrm{br},h}(E)\|
\le Ch^{-5/2}.
}
\tag{20}
$$

The error in (20) is relative on the microlocal input space; cutoff leakage outside the nested boxes is \(O(h^\infty)\). It can be absorbed for small \(h\), giving

$$
\|\mathsf S_{\mathrm{br},h}(E)Q_ha\|
\ge c h^{5/2}\|Q_ha\|
-O(h^\infty)\|a\|.
\tag{21}
$$

Higher symbol corrections would improve the left parametrix when a higher-order local reconstruction is retained; they are not required for (21). Equivariant cutoffs and symbol inversion preserve the physical companion and odd-envelope conditions. This is a local fixed-energy estimate on the two-column envelope family. It is not a lower bound at every energy for the original synthesized packet, and it does not identify the local input map with the exact global core lift.

## Kernel scope

Let \(\mathcal B_{\mathrm{br}}=\operatorname{ran}J_T\). Equation (1) proves

$$
\ker b_{3,PT}\cap\mathcal B_{\mathrm{br}}=\{0\},
\qquad
\operatorname{rank}b_{3,PT}\ge2
\tag{22}
$$

on the physical ordinary-type multiplicity coefficient. Equivalently, the complete finite-fiber kernel has codimension at least two. The local stationary statement has the corresponding restricted-family injectivity expressed by (21).

These facts do not prove that the \(RC\) or \(RE\) coordinate of every vector in the full kernel vanishes. For an arbitrary input \(d=J_Ta+d_\perp\), the two observed equations at the central point are

$$
J_Z^*b_{3,PT}d
=-\frac43s^{-7/2}a
+J_Z^*b_{3,PT}d_\perp.
\tag{23}
$$

The second term is not known to vanish. In particular \(CL\) and \(EL\) have the same respective color parities as the two bright columns; their existing long fermion may remain a spectator in exactly these targets. Their small coefficient in the single original transported source does not make them small for arbitrary incoming data.

Thus (23) gives two independent row constraints, not an identification of their full common kernel. The Hermitian matching kernel, its exact lift to this local section, and the rest of the full radiation map remain outside the present theorem. The original source and its source-exhaustive cap are unchanged.
