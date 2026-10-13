# Extremal angular selection

Date: 2026-10-14. Batch: 030. Status: a new exact symmetry selection rule, its physical color-conjugation interpretation, and a regular-tube occupation exclusion. The unit [ENTRY](../ENTRY.md) was read in full. The deductions await independent review. They establish neither a closed invariant excited band nor a positive point eigenvalue.

## Result

Let $H=\operatorname{Spin}(7)$ fix the plane $\Pi=\operatorname{span}(e,u)$ pointwise, and put $W=\Pi^\perp$. Retain the full Cartan Clifford module. The [angular seed](angular-crossing-seed.md) supplies the unique long-pair embedding

$$
i:V_\sigma\longrightarrow\mathcal F_P,
\qquad \sigma=(6,0,0),
\qquad j=J_ui:V_\sigma\longrightarrow\mathcal F_T.
\tag{1}
$$

For any passage along a fixed planar ray that preserves its exact $H$ and transpose–perpendicular-reflection symmetries,

$$
\boxed{P(t)\,\mathsf U(t,s)\,j_s=0.}
\tag{2}
$$

Here $j_s$ may be the contact source transported to the incoming endpoint by symmetry-equivariant internal transport and source dressing. The target is the entire long-pair occupation, including all fermionic decorations and the full Cartan module. The identity holds at finite time, for every value of the semiclassical parameter, in any such ray evolution model. In particular, every coefficient in its canonical long-pair passage expansion vanishes on this source. No truncation at the next scalar-ray coefficient is involved.

There is also an exact full-space representation statement. Let $\Pi_P$ be the genuine geometric occupation projector onto the specified opposite-root long pair in a regular Cartan tube, made rotation-, color-conjugation-, and Weyl-equivariant by the actual slice construction and, when needed, its Weyl translates. With $C$ denoting canonical physical color conjugation and $P_{\lambda_0}$ the ordinary Spin$(9)$ projector,

$$
\lambda_0=(6,6,6,0),\qquad
\boxed{\Pi_P P_{\lambda_0}\frac{1-C}{2}=0.}
\tag{3}
$$

Thus an exact $(\lambda_0,C=-1)$ state has no such long-pair component, including after evolution by the full BFSS Hamiltonian. This is an occupation exclusion in the stated regular tube. Other retained occupations, off-band excitations, and other asymptotic channels are not excluded.

## Planar symmetry

Choose $f\in W$ with $|f|=1$. Write $S_f=I-2ff^t$ and $R_f=-S_f\in SO(9)$. The [exact unitary symmetry](generic-dark-contact-coefficient.md#physical-symmetry) is

$$
\mathcal T:X\mapsto S_fX^t,
\qquad P_X\mapsto S_fP_X^t,
\qquad\theta\mapsto\gamma_f\theta^t.
\tag{4}
$$

It is complex linear, preserves the physical Gauss space, and fixes every slow phase point whose position and momentum vectors lie in $\Pi$. It preserves the occupation projectors and the exact Hamiltonian symmetry. The established decorated inclusion identity is

$$
\mathcal T_TJ_u=-J_u\mathcal T_P.
\tag{5}
$$

The sign in (5) includes the orientation exchange, all fermionic decorations, and the graded factor order. It is not a statement that $\mathcal T$ is scalar on the full coefficient space.

The automorphism of $H$ induced by $\mathcal T$ is inner. Indeed, on $W$ put

$$
r_H=-S_f|_W\in SO(7).
\tag{6}
$$

Conjugation by $S_f|_W$ equals conjugation by $r_H$, since the scalar $-I_W$ cancels in conjugation. Choose a Spin$(7)$ lift $\widetilde r_H$. Then $U(\widetilde r_H)^{-1}\mathcal T$ commutes with $H$. Its restriction to each multiplicity-one integral $H$ type is scalar. The central lift ambiguity acts trivially on $\sigma$.

For a more useful canonical form, let $g_\pi$ rotate the plane $\Pi$ by $\pi$ and fix $W$. Then

$$
R_f=g_\pi r_H,
\qquad
\mathcal A:=C\,U(g_\pi),
\qquad
\mathcal T=U(\widetilde r_H)\mathcal A
\tag{7}
$$

on the integral, even sector used here. Color conjugation is $X\mapsto-X^t$ and $\theta\mapsto-\theta^t$, with the canonical Clifford lift. The spin lift in (7) can be chosen to agree with (4); an opposite choice differs by the central fermion-parity action, which is $+1$ on this sector. The operator $\mathcal A$ commutes with $H$, fixes the planar ray, and is an involution on every integral ordinary angular sector.

## Unique target

Under the pointwise plane stabilizer, each one-quantum factor is

$$
U=\mathbf1\oplus\mathbf7\oplus\mathbf8,
\qquad \mathcal F_P\simeq U^{\otimes6}.
\tag{8}
$$

Every factor has first weight coordinate at most one. Equality six requires all six factors to be their highest vector weight. The entire face $\nu_1=6$ therefore consists of the single $H$ type $\sigma=(6,0,0)$, with multiplicity one. Its two fast factors are bosonic. Its four Cartan factors form the unique Cartan $(4,0,0)$. This is a uniqueness statement about the complete decorated target, not only its bosonic compression.

The canonical sign of $\mathcal A$ on this target is positive:

$$
\boxed{\mathcal A_Pi=i.}
\tag{9}
$$

To calculate it, use a highest null vector $z\in W_{\mathbb C}$. The two long bosonic creators are exchanged by $C$, each with a minus sign; $g_\pi$ fixes their $W$ polarizations. Their highest symmetric tensor consequently has sign $+1$. The canonical fast-vacuum convention contributes no further sign, as fixed in [Cartan fast cost](su3-cartan-fast-cost.md#conjugation-sign).

There is an equally short calculation of the Cartan sign without choosing a Clifford matrix. A physical Cartan factor is $F=44\oplus84\oplus128$. Its unique $H$ type $(2,0,0)$ is the $27_0\subset44$, where the subscript is the Spin$(2)$ plane weight. Thus the unique $(4,0,0)$ in $F\widehat\otimes F$ lies in $27_0\otimes27_0$. Both factors are fermion-even and have plane weight zero. Canonical $C$ acts on the Cartan generators by their total fermion parity, so $C U(g_\pi)$ is $+1$ on this Cartan product. This proves (9) on a highest vector; $H$ covariance proves it on the irreducible space.

Combining (5), (7), and $H$ equivariance of $J_u$ gives

$$
\boxed{\mathcal A_Tj=-j.}
\tag{10}
$$

Now let $\mathsf U(t,s)$ be any symmetry-equivariant passage operator on a symmetry-closed retained cluster, or on a larger fast fiber. Its output from $j_s$ has type $\sigma$ by $H$ covariance. Its $P$ component can therefore lie only in the unique target (9). But (10) and equivariance give it $\mathcal A$ sign $-1$, while (9) gives every possible target sign $+1$. Hence it is zero, proving (2).

Equivalently, in an $H$-equivariant trivialization the map $P\mathsf UJ_ui$ is $a(t,s)i$ by Schur's lemma. The exact $\mathcal T$ relation forces this scalar map to anticommute with the invertible $\mathcal T_P$ action, so $a=-a=0$. The multiplicity-one step is the ingredient that was absent from the coefficient-level statement on the unrestricted coefficient space.

## All-order scope

The preceding proof is insensitive to how many intermediate occupations are retained. Extra resonant states can carry the same $H$ type and the negative $\mathcal A$ sign; they may be populated, but they cannot change the sign of a subsequent long-pair output. Nonresonant elimination also preserves the rule: invariant projections, resolvents on invariant complements, and their products are equivariant. No resonant denominator is inverted in this argument.

Canonical diagonal transport, endpoint dressing, and normal-form changes can be chosen equivariantly. Therefore their complete dressed passage obeys (2), and every asymptotic coefficient vanishes separately. An independently added source correction with positive $\mathcal A$ sign would describe a different preparation and is outside this conclusion.

An exact ray-model identity does not by itself prove a spatial wavepacket identity: transverse derivatives can change the relation between a pointwise $H$ coefficient and an entire state. Equation (3) is the separate representation argument that supplies the full-space conclusion for an exact angular and conjugation sector.

The nonzero general coefficient in [the symmetric next passage](symmetric-next-passage.md) is compatible with the rule. Its Cartan multiplier $E^t\gamma_u\zeta$ changes the compensated symmetry sign and annihilates the extremal Cartan $(4,0,0)$. The earlier vanishing of that one slope is thus a consequence of a selection rule applying to every order; it is not an accidental cancellation tied to equal spacing.

## Angular and conjugation type

At any rank-two ordered Cartan configuration, evaluation identifies an ordinary angular multiplicity coefficient with

$$
F\in\operatorname{Hom}_H(V_\lambda,\mathcal F_P).
\tag{11}
$$

Because $C$ sends the center configuration to its negative and $g_\pi$ does the same, its induced action on this body coefficient is

$$
F\longmapsto\mathcal A_P F D_\lambda(g_\pi)^{-1}.
\tag{12}
$$

For $\lambda_0=(6,6,6,0)$ the [angular-seed branching](angular-crossing-seed.md#third-row-range) says that only $\sigma$ overlaps the long-pair fiber, once. On its unique embedding $I:V_\sigma\to V_{\lambda_0}$, the plane rotation has sign $+1$. The explicit tensor makes this immediate:

$$
I(z^{\otimes6})\propto
Q_{\lambda_0}(e\wedge u\wedge z)^{\otimes6},
\qquad D_{\lambda_0}(g_\pi)I=I.
\tag{13}
$$

Both $e$ and $u$ change sign, and $z$ does not. Equations (9), (12), and (13) show that the entire one-dimensional long-pair multiplicity fiber has physical conjugation sign $+1$. The dark coefficient $jI^*$ has sign $-1$ by (10). This proves the local fiber version of (3).

The same calculation gives an extremal-row extension. An integral ordinary type reaching this long-pair face must be

$$
\lambda=(n,b,6,0),\qquad n\ge b\ge6.
\tag{14}
$$

The multiplicity of $\sigma$ in its restriction is $n-b+1$: the intermediate Spin$(8)$ weights are exactly $(a,6,0,0)$, $b\le a\le n$. On every such copy,

$$
D_\lambda(g_\pi)=(-1)^{n+b}.
\tag{15}
$$

For completeness, the orthogonal tensor realization has total degree $n+b+6$. The canonical transverse harmonic type $(6,0,0)$ has transverse degree six modulo two. Its determinant-associated $O(7)$ extension would require a column of height six and is absent from a tensor representation with at most three rows. Thus the number of plane indices has parity $n+b$ on every restriction copy. Metric contractions remove two indices and do not alter this parity. This proves (15), including the multiplicity space, rather than only one highest vector.

Consequently

$$
\boxed{\chi_P=(-1)^{n+b},\qquad
\chi_{J\sigma}=-(-1)^{n+b}.}
\tag{16}
$$

Equation (3) now follows by applying the fiber statement throughout the regular rank-two Cartan chart and taking the actual equivariant slice embedding. The rank-one subset has zero base measure; inherited smoothness and closure do not create a missing $L^2$ summand supported there. The argument applies to each selected opposite-root pair. Weyl saturation and an invariant spatial cutoff preserve the zero because the physical Weyl action commutes with rotations and canonical conjugation.

For an exact physical state $\psi$ with $(\lambda_0,C=-1)$, the full Hamiltonian commutes with these two projectors. Therefore, wherever the genuine regular-tube projector is defined,

$$
\Pi_P e^{-itH_{\rm BFSS}}\psi=0.
\tag{17}
$$

No reduction to a finite-dimensional dynamics is used in (17). Conversely, a formal corrected occupation symbol is not automatically the projector in (3). An analogous exact statement for a corrected projector requires an actual equivariant range identification with this occupation bundle. Formal covariance of a truncated symbol alone is not such an identification.

## Preparation and disconnected stabilizer

At the generic unequal-spacing phase point used by [the angular seed](angular-crossing-seed.md#exact-preparation), the coherent construction can be made to have the required conjugation sign. Average its local isometric extension also under $\mathcal A$, with source character $-1$, and apply polar normalization. This preserves its contact value $j$, its $H$ covariance, and its leading coherent normalization. The scalar cutoff and Gaussian can be chosen invariant under the same compact symmetry.

The resulting exact $H$-equivariant seed has $\mathcal A=-1$. Its $\lambda_0$ projection has $U(g_\pi)=+1$ on the unique $\sigma$ row by (13), hence $C=-1$. Rotation induction preserves this sign because $C$ commutes with Spin$(9)$. Thus the nonzero normalized multiplet and leading projection norm already computed at generic unequal spacing can be realized in the exact sign required by (3). An arbitrary unsymmetrized extension from the earlier construction was not automatically asserted to have this sign.

Equal spacing has a further issue that does not affect the selection rule but does affect preparation. At the phase point with centers proportional to $(-e,0,e)$ and bend velocities proportional to $(-u,2u,-u)$, let $w=(13)$ and let $Q$ rotate the $(e,f)$ plane by $\pi$, fixing $u$. Then

$$
\delta=U(Q)W_w
\tag{18}
$$

is an additional physical stabilizer component. The restriction of $Q$ to $W$ is $S_f|_W$. The canonical action on the unique long-pair type and on the angular embedding is

$$
\delta_Pi=i\,\operatorname{Sym}^6(S_f|_W),
\qquad
D_{\lambda_0}(Q)I=I\,\operatorname{Sym}^6(S_f|_W).
\tag{19}
$$

The first identity retains its vacuum and Cartan factors. The Weyl permutation acts by parity on the Cartan color proportional to $(1,0,-1)$ and trivially on the orthogonal color proportional to $(1,-2,1)$. Both $27$ factors of the extremal Cartan product are even. The fast vacuum has positive canonical lift; it can be checked in an exterior polarization preserved by $Q$ and by the color Weyl representative. Two fast vector factors then supply the remaining two powers of $S_f$. The second identity follows directly from (13): $e$ changes sign, $u$ is fixed, and the sixth power removes the sign of the six $e$ factors.

The short-edge reversal in $w$ must also be included. At equal spacing the [complete decorated vertex](decorated-yukawa-vertex.md#complete-vertex) satisfies

$$
\tau_{\rm gr}K_\pm=K_\pm.
\tag{20}
$$

Its $BB$ tensor is symmetric; its $FF$ tensor is skew because the coefficient $d$ vanishes and $\gamma_u\gamma_{w_\perp}$ is skew, which gives graded symmetry; its $BF$ and $FB$ tensors exchange with the same coefficient. Hence the extra short-edge reversal has positive graded sign and does not cancel the orientation-dark minus. With the same chirality covariance as in (5),

$$
\delta_TJ_u=-J_u\delta_P.
\tag{21}
$$

Equations (19)–(21) show that the nonzero leading value $jI^*$ fails the disconnected stabilizer matching condition at this exact symmetric phase point. A seed equivariant under the full disconnected stabilizer in the odd extension carried by $j$ has zero $\lambda_0$ projection. An arbitrary local extension can have higher-order projected contributions; their scale is not determined here. The generic unequal-spacing projection constant must therefore not be imported into the symmetric phase point. None of these extra restrictions can invalidate the zero in (2) or create the forbidden band in (3).

There is a direct physical repair when a packet is allowed a tangential shape zero. In long-root Jacobi coordinates write $q=Re$ and $y=C_{\rm sh}e+z$, $z\perp e$. The combined symmetry (18) acts by

$$
(R,C_{\rm sh},z)\longmapsto(R,-C_{\rm sh},S_fz).
\tag{22}
$$

The $H$-equivariant lift of $jI^*$ carries the same minus sign over $z\mapsto S_fz$. Multiplying it by an odd scalar function of $C_{\rm sh}$, such as a normalized first Hermite function, therefore restores physical Weyl invariance. The scalar $C_{\rm sh}=q\cdot y/|q|$ is rotation invariant, so this changes neither the exact angular type nor its physical conjugation sign. Such a packet has the required zero at the symmetric shape; it does not furnish the forbidden nonzero value there.

## Core sign

The [trapped-core construction](stationary-high-energy-observation.md) originally retained one conjugation sign by subsequence selection. Its stated result alone did not identify that sign with the negative sign in (3). A new stabilizer-fiber construction supplies the missing comparison.

Choose the principal SU$(2)$ generators $T_i$ to be imaginary antisymmetric Hermitian matrices. Canonical $C:X\mapsto-X^t$ fixes the principal breathing configuration $x_i=qT_i$ pointwise. Under its principal Spin$(3)$,

$$
\mathfrak{su}(3)=V_1^+\oplus V_2^-,
\tag{23}
$$

where $V_j$ denotes spin $j$, and the superscript is the sign of the color automorphism. The connected effective gauge-and-spatial stabilizer at a nonzero turning point is

$$
K=\operatorname{Spin}(3)_{\rm diagonal}\times\operatorname{Spin}(6)
\tag{24}
$$

with its inherited central quotient. There is no additional effective disconnected component: restriction to the principal Lie algebra is an automorphism of $\mathfrak{su}(2)$, hence an inner rotation; its centralizer in SU$(3)$ is only the gauge center. The remaining spatial transformation is a proper rotation in the unused six dimensions.

The sixteen-component spatial spinor restricts to $(\mathbf2,\mathbf4)\oplus(\mathbf2,\overline{\mathbf4})$. Choose the first summand as the complex fermion creation polarization. The full fermion module is then

$$
\mathscr F\simeq\Lambda^\bullet(E\otimes\mathbf4),
\qquad
E=A_+\oplus B_+\oplus D_-\oplus Q_-,
\qquad
(A,B,D,Q)=(V_{1/2},V_{3/2},V_{3/2},V_{5/2}).
\tag{25}
$$

This follows from $\mathbf2\otimes(V_1^+\oplus V_2^-)$. The polarization vacuum is $K$ invariant. Its conjugation sign need not be chosen in order to prove the following two-sign statement.

There are nonzero Spin$(3)$ invariant vectors in the two degree-twelve subspaces

$$
\begin{aligned}
\alpha_{\rm even}&\in
(\Lambda^2B)^{\operatorname{Spin}(3)}
\otimes\Lambda^4D\otimes\Lambda^6Q,\\
\alpha_{\rm odd}&\in
(\Lambda^3B\otimes\Lambda^3D)^{\operatorname{Spin}(3)}
\otimes\Lambda^6Q.
\end{aligned}
\tag{26}
$$

Indeed $\Lambda^2V_{3/2}$ contains its symplectic invariant line, while $\Lambda^3V_{3/2}\simeq V_{3/2}$, whose tensor square contains a scalar. All determinant lines of Spin$(3)$ representations are trivial. The two vectors have respectively ten and nine creators from the negative color summand, so their conjugation eigenvalues are opposite.

For a highest vector $v\in\mathbf4$, inject $\Lambda^{12}E$ into $\Lambda^{12}(E\otimes\mathbf4)$ by replacing every factor $a$ by $a\otimes v$. The images $z_{\rm even},z_{\rm odd}$ of (26) are nonzero highest vectors of common $K$ type

$$
\mathbf1\boxtimes V_{(6,6,6)}.
\tag{27}
$$

The Spin$(6)$ weight is twelve times $(1/2,1/2,1/2)$, and each Spin$(6)$ raising operator kills every factor. This type also occurs in $V_{\lambda_0}|_K$: realize its highest tensor using the three isotropic directions in the unused six-dimensional spatial space. The tensor $(z_1\wedge z_2\wedge z_3)^{\otimes6}$ is a highest vector of $\lambda_0$, is fixed by the active Spin$(3)$, and has Spin$(6)$ weight $(6,6,6)$.

Regardless of the vacuum phase, the vector

$$
z_-:=\frac{1-C_{\mathscr F}}2
(z_{\rm even}+z_{\rm odd})
\ne0
\tag{28}
$$

therefore gives a nonzero stabilizer intertwiner

$$
\operatorname{Hom}_K(V_{\lambda_0},\mathscr F_{C=-1})\ne0.
\tag{29}
$$

All twelve-creator vectors are fermion-even, as required by the integral ordinary type. Gauge and Spin central compatibility is inherited from the actual modules in (25).

Use this intertwiner with a $K$- and $C$-invariant scalar Gaussian on the normal slice at the nonzero turning point. The induced orbit-tube section is exactly gauge invariant, has ordinary type $\lambda_0$, and has prescribed $C=-1$. Its compact-core energy residual is the same $O(\sqrt h)$ seed estimate as in the existing construction: the orbit potential is one, normal displacement and momentum are $O(\sqrt h)$, and the fixed group derivatives contribute at higher order. The exact propagation and diagonal time average commute with $C$, so that construction can retain the negative sign throughout.

Thus the core obstruction can be placed in the same exact sector whose regular long-pair detector is absent in (3). This is a sign-specific extension of a quasimode construction; it does not produce an eigenstate or a matching-kernel vector.

## Adjacent row

The extremal-row exclusion does not remove the known nonzero next coefficient from every positive-third-row type. The coefficient already reaches $\lambda_1=(5,5,5,0)$ in both conjugation signs, as a finite coefficient statement.

Use the equal-spacing Cartan Fock polarization in [the symmetric next passage](symmetric-next-passage.md#nonzero-coefficient), with one-particle $H$ module $\mathbf8\oplus\mathbf8$. At exterior degree six the maximal first weight is three. The positive-first-weight subspace is $\mathbf4\oplus\mathbf4$ under the residual Spin$(5)$. Its degree-six exterior power satisfies

$$
\Lambda^6(\mathbf4\oplus\mathbf4)
\simeq\Lambda^2(\mathbf4\oplus\mathbf4)^*,
\qquad
\dim\bigl[\Lambda^6(\mathbf4\oplus\mathbf4)\bigr]^{\operatorname{Spin}(5)}=3.
\tag{30}
$$

There is one scalar in each $\Lambda^2\mathbf4$ and one in the cross product $\mathbf4\otimes\mathbf4$. Such residual scalar vectors are $H$ highest vectors of type $(3,0,0)$: every remaining positive root would increase the first weight beyond its maximum. Tensor one with the fast bosonic highest type $(2,0,0)$. The resulting unit coefficient $c_6$ has $H$ type $(5,0,0)$, which occurs once in $V_{\lambda_1}|_H$ and has $g_\pi$ sign $+1$.

Write $D_{BB}$ for the complete next coefficient's bosonic compression. Its Cartan number formula gives

$$
D_{BB}c_6=\mu c_6,\qquad |\mu|=\sqrt6.
\tag{31}
$$

The sign of $\mu$ follows the chosen creation convention; exchanging creation and annihilation exchanges degrees six and ten and reverses it. No sign convention is needed for the following nonvanishing statement. The exact symmetry sends the degree-six space to degree ten and anticommutes with $D_{BB}$. Thus $\mathcal A_Pc_6$ is orthogonal to $c_6$ and has eigenvalue $-\mu$. Define

$$
c_\pm=\frac{c_6\pm\mathcal A_Pc_6}{\sqrt2}.
\quad
\mathcal A_Pc_\pm=\pm c_\pm,
\qquad
D_{BB}c_\pm=\mu c_\mp.
\tag{32}
$$

The source $J_uc_\pm$ has compensated sign $\mp$, which agrees with the target $c_\mp$. Since the angular embedding has plane sign $+1$, these are the two physical conjugation signs. Each normalized source has selected squared coefficient norm six. Consequently the already established $h^{5/3}$ scalar-ray coefficient has nonzero algebra in the adjacent ordinary row five. The disconnected Weyl preparation condition and normalized spatial propagation are separate; neither is inferred from (30)–(32).

## Scope

The new mechanism is the combination of target multiplicity one with an exact complex-linear symmetry. It proves the complete planar-ray long-pair zero and, after angular reduction, an exact conjugation exclusion for the genuine regular-tube long-pair projector. It does not prove invariance of the triangle source, absence of double-short output, a radiation estimate, or a global BFSS eigenstate.

## Batch 031 continuation

The [higher-pair mechanism](higher-pair-crossing.md) respects this two-quantum selection rule and instead exhibits a nonzero canonical two-transfer tensor into the four-quantum single-root occupation in the negative-sign angular witness. It retains the equal-shape disconnected obstruction; a physical packet and its overlap with the existing double-short output remain open. The [half-integral passage](half-integral-crossing-packet.md) supplies a nonzero actual two-quantum output in a different ordinary type, in both signs.
