# Ninety-fourth research batch

Physics Atlas #70 remains unresolved. This batch retains the full gauge displacement and actual thermal orientation in new finite-rank bounds, controls the geometry and volume of adaptive block neighborhoods, and separates soft calibration directions from the true massive physical band. The point and binary routes acquire additional exact response and leakage estimates. No exact positive point sequence is constructed or excluded. The unit entry and original problem were reread in full, the published batch-93 state was inspected, and the own-unit worktree was clean at continuation. New mathematical conclusions await independent review.

## A direct joint orbital Ward bound

The [orbital Ward theorem](../work/core-orbit-ward-character.md) associates a positive commutator operator to every positive color matrix:

$$
B=\sum_\alpha|v_\alpha\rangle\langle v_\alpha|,
\qquad
\mathfrak L(B)=\sum_\alpha
\operatorname{ad}_{v_\alpha}^*\operatorname{ad}_{v_\alpha}.
$$

For $H_B(g)=\operatorname{Tr}B-\operatorname{Tr}(B\operatorname{Ad}_g)$, the exact adjoint Casimir and a row-commutator estimate give

$$
\Delta H_B=2N(\operatorname{Tr}B-H_B),
\qquad
|\nabla H_B|^2\le2\|\mathfrak L(B)\|H_B.
$$

Integration of the tilted identity yields the finite-rank estimate

$$
\boxed{
\int e^{-H_B(g)}\,dg
\le
\left(1+\frac{\|\mathfrak L(B)\|}{N}\right)^{
-N\operatorname{Tr}B/\|\mathfrak L(B)\|}.
}
$$

There is no additional exponential normalization constant. For the actual spatial tuple, put $A_y=\sum_i|y_i\rangle\langle y_i|$, and for the actual thermal covariance put $M_y=\operatorname{Tr}_{\rm spin}(I+K_y^2)$. Then

$$
e^{-q|y-\operatorname{Ad}_g y|^2}|\chi_y(g)|^p
\le e^{-H_{2qA_y+C}(g)},
\qquad 0\preceq C\preceq pM_y/8.
$$

The resulting joint estimate keeps the orientation of $C$ through $2q\Lambda_y+\mathfrak L(C)$, where $\Lambda_y$ is the original full inertia. No least positive inertia or changed Yukawa time enters it.

For pure displacement the bound becomes

$$
\int e^{-q|y-\operatorname{Ad}_g y|^2}\,dg
\le
\left(1+\frac{2qL_y}{N}\right)^{-N|y|^2/L_y},
\qquad L_y=\|\Lambda_y\|.
$$

A native matrix cap supplies a positive extensive rate when the radius is bounded below. A radius bound alone does not: the note evaluates an actual rank-one fundamental spike whose orbital saving is only of order $N\log N$. Its thermal contribution remains separate from that displacement-only limitation.

The note also proves positive moment monotonicity in an arbitrary positive displacement background. This gives an exact clipped thermal reduction that retains the entire spatial orbit integral. Finally, it calculates every eigenvalue and multiplicity of the joint commutator matrix on the actual Pauli tuple, including its scalar directions and the identity zero mode.

## The complete inertia spectrum

The [full-inertia determinant theorem](../work/core-full-inertia-determinant.md) supplies a complementary estimate. For any Hermitian commutator family $\mathscr L=\sum_\alpha\operatorname{ad}_{Y_\alpha}^*\operatorname{ad}_{Y_\alpha}$, set $T=\mathscr L/N$. One explicit parameter choice gives

$$
\boxed{
\int e^{-\langle U,\mathscr LU\rangle_{\rm HS}}\,dU
\le
\min\left\{1,\quad
C_N(96)
\frac{\det(I+T/288)^{1/2}}{\det(I+T/3)}
\right\},
\qquad
\frac{\log C_N(96)}{N^2}
\longrightarrow\frac14+\frac12\log192.
}
$$

The exact finite-rank constant and a variational parameter family are displayed in the note. Zero eigenvalues contribute one, and an inertia of rank $r$ scaled by a large factor has the correct $r/2$ upper-decay power. The bound therefore retains stiff directions even when other directions are soft or vanish.

The proof writes a square Gaussian matrix as $G=UP$ and keeps the actual radial commutator cost. The square radial matrix has an explicitly normalized positive-Hermitian density. On a neighborhood of the identity, symmetry removes its linear trace term; an anisotropic Gaussian integral then produces the numerator determinant. A covariance-net estimate pays a fixed fraction of that integral. Replacing this weighted radial integral by a scalar norm error would lose the spectral information needed here.

For the physical joint factor use

$$
\mathscr L=q\Lambda_y+\frac12\mathfrak L(C),
\qquad 0\preceq C\preceq M_y/8.
$$

This keeps the actual covariance orientation at the original time. The determinant constant costs about $2.87875N^2$ in this explicit version and is never discarded. Taking the minimum with the Ward and prior moment bounds is allowed; their independently averaged savings are not multiplied.

## A sharper two-level orbit comparison

The [two-level theorem](../work/core-two-level-orbit-heat.md) uses the actual projector geometry. For $z=c(P-kI/N)$, with $\operatorname{rank}P=k\le N/2$, it proves

$$
\boxed{
\int e^{-q|z-\operatorname{Ad}_g z|^2}\,dg
\le
{}_1F_1\!\left(k(N-k);kN;-2qkc^2\right).
}
$$

The hypergeometric expression is a positive beta integral. A second-order differential inequality and a regular integrating-factor comparison at zero prove the upper bound; it is exact for $k=1$. It is not asserted to equal the general orbital integral.

For balanced two-level matrices, and by a paid Hölder step for the actual two-component Pauli tuple, the explicit consequence is

$$
\int e^{-q|y-\operatorname{Ad}_g y|^2}\,dg
\le
\exp\!\left[-\frac{N^2}{4}
G\!\left(\frac{8q|y|^2}{N^2}\right)\right],
$$

where

$$
G(u)=1+u-\sqrt{1+u^2}
+\log\frac{1+\sqrt{1+u^2}}2
>\log(1+u)\quad(u>0).
$$

This strictly improves the corresponding simple Ward comparison. A separate thermal Hölder formula retains the same covariance and explicitly displays its loss. These are group estimates; the original spatial phase still has to be integrated.

## Adaptive block geometry with paid volume

The [adaptive block theorem](../work/core-adaptive-block-inertia.md) supplies actual geometric input for the full-spectrum determinant. On the native matrix cap, write $Y_i=\sqrt N\,y_i$. A small commutator gap in a block produces a cut with a controlled off-block norm. Repeating the cut gives a profile $(n_j)$ and

$$
q_{\rm br}=N^2-\sum_jn_j^2,
\qquad
|y-z|^2\le
2M\sqrt\varepsilon\,\frac{q_{\rm br}}{N^2}.
$$

Each retained block has internal gap at least $\varepsilon(n_j/N)^2$ in the $Y$ normalization. The estimate applies to a compression of the inertia of the original tuple: retained and removed commutators are orthogonal on block-diagonal traceless generators. No replacement of the original mixed fermions or scalar block centers is made.

The companion [flag-volume theorem](../work/core-flag-tube-volume.md) pays the complete orbit cover. A profile with $q_{\rm br}$ broken color directions has flag dimension $q_{\rm br}$ and $9q_{\rm br}$ fixed-flag normal dimensions. At width $\eta\sqrt{q_{\rm br}}/N$, $0<\eta\le M$, its capped tube has normalized Euclidean or isotropic-Gaussian volume at most

$$
\min\left\{1,\quad
\left[
C_{\rm flag}\frac M R\left(\frac\eta R\right)^8
\right]^{q_{\rm br}}\right\},
\qquad
C_{\rm flag}=64\pi(9/8)^9e^{9/2}.
$$

Every profile is included with a total count at most $2^{N-1}$. The cover uses the actual flag diameter, avoiding an additional $N^2\log N$ debit. Gauge-invariant distance cutoffs also give a stated IMS cost without turning the covering net into an operator partition.

Together, the hierarchy and volume theorem control the integrated determinant. For fixed cap and reference radius, with $\mu$ either normalized ball volume or the stated isotropic Gaussian, they imply

$$
\limsup_{N\to\infty}
\frac1{N^2\log a_N}
\log\int_{\rm cap}
\det(I+a_NN\Lambda_y)^{-1/2}\,d\mu(y)
\le-\frac29
\qquad(a_N\to\infty).
$$

The finite inequality underlying this limit retains every constant and profile. It is uniform enough to permit the displayed rank-dependent sequence. This gain can overcome the fixed determinant prefactor at a sufficiently strong spectral parameter. It does not pay the remaining spatial heat normalization, quartic and fermion phase, or prove a strict source capacity.

There is also an actual two-component source row. Invariant distance cutoffs preserve its Gram exactly and cost at most $\pi^2/(4d^2\eta^2\theta)$ in the native IMS formula. The outer target uses doubled tube width, so its volume factor is $256B$ rather than the inner factor $B$. The displayed premise $\varepsilon\le M^2/64$ and the condition $\eta^2\theta\gg h$ are retained when an $o(h)$ localization defect is needed. No source occupation of the favorable component follows from this partition.

## Soft calibration and the true massive band

The [soft-cluster separation theorem](../work/core-soft-calibration-separation.md) removes an unnecessary inverse-gap loss from a genuine massive-band observation. Retain the whole zero kernel and the actual augmented operator $W=H+V$, with $V=\beta R^{-2}\zeta_R^2$, $U=W^{-1}\sqrt V$, and $K=\sqrt VU$.

For the compact spectral cluster $K\in[1-\tau,1)$, its positive physical image $\mathcal S_\tau=\operatorname{Ran}(P_+U\mathbf1_{[1-\tau,1)}(K))$ satisfies a uniform estimate on the entire image:

$$
\|Hv\|\le C\frac{\tau}{R^2}\|v\|.
$$

The whole-zero angle is paid explicitly. On the true physical massive band $P_n=\mathbf1_{[a/(2n),b/(2n)]}(H_n)$, the already proved necessary exterior-onset scale $R\gtrsim n^{5/6}$ then gives

$$
\boxed{
\|P_n\Pi_{\mathcal S_\tau}\|
\le C_a\tau\,\frac n{R^2}
=O_a(\tau n^{-2/3}).
}
$$

No cluster multiplicity enters this bound.

The inverse comparison has an exact cancellation. After the whole zero channel is removed,

$$
PH^{-1}P=PW^{-1}P+PU(1-K)^\dagger U^*P,
\qquad
PU=H^{-1}P\sqrt V(1-K).
$$

The small denominator cancels before estimation, yielding

$$
0\le PH^{-1}P-PW^{-1}P
\le\frac{\beta}{E_-R^2}PH^{-1}P
$$

for a true positive band with lower endpoint $E_-$. This is a relative $O(n^{-2/3})$ error in the massive band, and the existing inverse-radius observation makes its absolute error $O(n^{-4/3})$.

A near-unit compact eigenvalue still forces genuine soft physical spectral weight: an explicit positive interval at scale $(1-\lambda)/R^2$ has a fixed lower core observation, and the full-window transfer forces 256 actual Dirichlet levels on its wavelength scale. This is neither a positive point atom nor a massive state.

These statements do not bound the intrinsic gap or the exterior onset from above. Soft proper children can coexist with parent energy of order $1/N$, so the near-unit sector cannot simply be deleted from the stopped current.

## Spin-source variance and kinetic polarization

The [spin-source variance theorem](../work/point-spin-source-variance.md) gives the explicit torque

$$
\mathcal T=[H,\mathcal C],
\qquad
\|\mathcal T(X)\|\le3\kappa_Nr,
\qquad
\kappa_N=4\sqrt{2N(N^2-1)}.
$$

For the actual resonant response $\mathcal Y=\mathscr P\mathcal C\Psi$, its spectral second moment is bounded by $9\kappa_N^2\|r\Psi\|^2$. On the near-energy shell there is a different, moment-free estimate:

$$
\|\chi_\delta(H/E)\mathscr P\mathcal T\Psi\|
\le2\delta E
\sqrt{\frac{81}{4}(N^2-1)^2-4}.
$$

The extra factor $H-E$ prevents reversing this inequality into source capture.

The zero block is exact:

$$
P_0\mathcal C\Psi=E P_0(r^2/2)\Psi,
\qquad
\|\mathcal Y\|^2+E^2\|P_0(r^2/2)\Psi\|^2
\le\frac{81}{4}(N^2-1)^2-4.
$$

The complete nonresonant measure remains in the first-moment and variance decompositions. The free kinetic polarization satisfies $\Pi_D\mathcal B_2\Pi_D=10\Pi_D$, whereas an actual point multiplet has mean $\langle\mathcal B_2\rangle=8$. Hence

$$
\|(I-\Pi_D)\Psi\|^2\ge[18(N^2-1)+10]^{-2}.
$$

This is an actual point-state polarization defect, not exterior mass. Conversely, a finite Spin(9) representation construction realizes an exact kernel of $\mathcal C$ on genuine compact physical columns. Those are not point states, but they rule out a capture argument based only on a positive finite-spin gap.

## Quantitative binary leakage

The [binary angular-leakage theorem](../work/binary-capacity-angular-leakage.md) works in the authorized alternative of an invisible unique zero mode. It retains the actual datum complement, full interior matching cost and exact capacity pole.

The derivative of the normalized datum has a computed norm $\sqrt{1305}/(8R)+O(R^{-5/2})$ on the fixed sphere. A complete inward lift includes its fast-ground component. A physical Rellich estimate controls the normal trace of the regular inverse, and exact pole subtraction retains the raw/intrinsic lift term.

These payments yield, on $I_R^L=[R,R+L/\sqrt R]$,

$$
\boxed{
\inf_{s\in I_R^L}\theta_s\ge\theta_0>0
\quad\Longrightarrow\quad
\int_{I_R^L}
\left(\nu_s+\mathcal B_{{\rm int},s}[f_s]\right)\,ds
\ge c_{L,\theta_0}R^{-3}.
}
$$

Thus sustained leading cancellation together with actual matching cost $o(R^{-5/2})$ forces a transverse-leakage integral at least $c_LR^{-3}$. The proof handles narrow leakage peaks through an integrating factor and needs no pointwise upper bound on them.

This subleading lower bound is compatible with the earlier necessary limit that the same leakage integral tends to zero. It does not give the strict leading capacity coefficient. It identifies the quantitative scale at which angular motion must appear in either leakage or matching cost.

## Remaining target

The core route now has global group estimates and a paid adaptive spatial decomposition. The remaining task is to integrate the complete interacting phase on the actual retained source row and sum its capacities. The strong-parameter determinant gain alone is not the needed heat theorem.

The rank route can avoid the intrinsic compact gap in true massive-band inverses, but the stopped current still includes soft child sectors with no positive lower energy endpoint. The point route still requires interacting near-energy response and exterior occupation. The binary route still requires a strict leading coefficient or a matching contradiction beyond the compatible subleading leakage scale.

The original exact positive point-spectrum target, increasing-rank quantifier, canonical domain, all Spin(9) sectors and both fermion parities remain unchanged.

## Provenance

The root and four route leads developed eight derivation notes with focused helpers. Root read all completed notes for synthesis. Only affected earlier interfaces receive forward notices.

The new external geometric inputs are nonnegative curvature of the normal homogeneous quotient, as stated in [Schwachhöfer, *Nonnegative curvature on disk bundles*, §2](https://wwwold.mathematik.tu-dortmund.de/~lschwach/papers/Leeds/NonnegDisk.pdf), and global Bishop--Gromov volume-ratio monotonicity in [Donaldson's differential geometry notes, page 11](https://www.ma.ic.ac.uk/~skdona/differentialgeometrynotes.pdf). Their exact author-hosted statements were read. The flag diameter, normalized covering constant, tube volume, adaptive matrix cuts and physical consequences are derived in the linked notes.

The remaining new estimates use accepted own-unit inputs and the displayed derivations. The Markdown style skill remains applied. No AGENTS file was changed, AGENTS2.md was not read, and no other research unit or forum was consulted. Focused algebraic and document checks are not independent mathematical certification or numerical spectral certificates.

## Documentation check

Scoped checks passed for nine complete new Markdown files and additions to eight existing files: 79 local links to 29 targets, fifteen explicit heading anchors, 234 display pairs and 212 unique ordered equation tags. Raw UTF-8/control-byte and final-newline checks preceded normalization of only new prose joins. Scoped whitespace, math delimiters and braces, nested environments, paired delimiter commands, tables and command escapes passed. Two command escapes and a cross-note heading anchor were corrected before the pass. The link check excludes mathematical commutator notation from Markdown-link parsing. Every route lead and helper completed; unchanged proofs were not broadly re-audited. These are document-integrity checks, not independent mathematical certification.

## Publication

Research commit [a6a8d83](https://github.com/TheorySwampland/bfss-matrix-model/commit/a6a8d83dac1670131840e5adfffecffe92f94d7d) contains exactly seventeen designated unit files. Its staged and committed manifests and scoped whitespace checks passed. It was pushed to origin/main and verified as an ancestor of the freshly fetched remote branch; the own-unit worktree was clean before this publication record. Every route lead and helper completed. Parallel changes were preserved, and no forum publication occurred. Publication metadata is checked separately. The original existence question remains unresolved and the research goal remains active.
