# SU(4) quantum internal lower bound

Date: 2026-10-12. Status: new complete lower comparison for every decoupled physical proper channel, pending independent review. The unit [ENTRY.md](../ENTRY.md) was read in full. The argument uses a fixed downward angular-label shift to convert the established SU(2) and physical SU(3) quantum lower estimates into classical comparisons. It does not establish the actual SU(4) essential threshold or a global full-Hamiltonian lower bound.

Subsequent result: [the all-color SU(3) direct-form theorem](su3-all-color-angular-lower-gap.md) extends the shifted comparator (7) below to every internal SU(3) color representation and proves the occupied $3+1$ estimate $e^{\rm enl}_{3,\lambda,N}\ge F_4-C\Omega_4(N+1)$. Thus the physical-only limitation in the original derivation below and its occupied-internal gap are superseded. The actual SU(4) exterior comparison and spectral conclusion remain separate tasks.

## Result

Subsequent result: [qualitative channel extraction](su4-qualitative-channel-extraction.md) proves the full-operator ordinary essential lower premise that is kept conditional in the original derivation below. Combined with this note and the signed upper construction, it gives $|\tau^A_{4,\lambda,\chi}-F_4(\lambda)|\le C\Omega_4(\lambda)$ for $A=J,W$. This fixed-energy extraction does not supply uniform spectral-bottom gluing at growing angular energy.

For a dominant ordinary Spin(9) label $\lambda$, set

$$
F_4(\lambda)=F(\lambda_3,\lambda_4,0)
=3\left(\frac{\lambda_3\lambda_4}{2}\right)^{2/3},
\qquad
\Omega_4(\lambda)=\frac{(1+\lambda_3)^{2/3}}{(1+\lambda_4)^{1/3}}.
\tag{1}
$$

There are absolute constants $D,C$ such that the ordinary-$\lambda$ restriction of each decoupled physical proper SU(4) channel satisfies

$$
\boxed{
q_{\mathcal P}[u]\ge
F\bigl((\lambda_3-D)_+,(\lambda_4-D)_+,0\bigr)\|u\|^2
\ge\bigl(F_4(\lambda)-C\Omega_4(\lambda)\bigr)\|u\|^2,
}
\tag{2}
$$

where $\mathcal P$ is $3+1$, $2+2$, $2+1+1$, or $1+1+1+1$. The last channel is absent when $\lambda_4>6$; when it is present the first comparator can be taken to be zero. Any block-exchange or color-conjugation restriction preserves these lower bounds because it only reduces the channel space.

The SU(2) internal comparison is uniform over every internal color representation. The original $3+1$ derivation below uses the SU(3) comparison only on its physical color-singlet space. The subsequent all-color theorem stated above removes that limitation for occupied fast channels.

## Downward shift of the internal label

Write

$$
\Omega_+(a,b,c)=\frac{(1+a)^{2/3}}{(1+b+c)^{1/3}},
\qquad a\ge b\ge c\ge0.
$$

The [fully anisotropic SU(2) theorem](full-anisotropic-su2-remainder.md#result) gives, for every total color type $\tau$,

$$
e_2(a,b,c,d;\tau)\ge F(a,b,c)-C_2\Omega_+(a,b,c),
\qquad e_2(a,b,c,d;\tau)\ge0.
\tag{3}
$$

Its allowed fourth ordinary row obeys $0\le d\le6$, independently of color. There is a fixed $M$ such that the stronger, error-free shifted comparator is

$$
\boxed{
e_2(a,b,c,d;\tau)\ge F\bigl(a,(b-M)_+,(c-M)_+\bigr).
}
\tag{4}
$$

Here the right side is a classical function evaluated at shifted charges, not a claim that the shifted quantum sector occurs.

To prove (4), assume $b>M$ and put $B=b+c$. The frequency estimates in [the same theorem](full-anisotropic-su2-remainder.md#frequency-scale-and-finite-shift) imply

$$
\partial_bF(a,b,c)=\omega_2(a,b,c)
\ge2^{1/3}a^{2/3}B^{-1/3}.
\tag{5}
$$

Indeed $\omega_2\ge\sqrt{2q_1}$ and $q_1\ge2^{-1/3}a^{4/3}B^{-2/3}$. Follow the decreasing path $(a,b-t,(c-t)_+)$ for $0\le t\le M$. Along this path its second argument stays positive, its last-two-row sum is at most $B$, and its derivative in the direction of decreasing $t$ includes the positive $\partial_bF$ term. Therefore

$$
F(a,b,c)-F\bigl(a,b-M,(c-M)_+\bigr)
\ge2^{1/3}M a^{2/3}B^{-1/3}.
\tag{6}
$$

For $b>M\ge1$, the last scale is comparable to $\Omega_+(a,b,c)$ with absolute constants. Choose $M$ large enough that (6) dominates the error in (3). When $b\le M$, both shifted smaller rows vanish, and the right side of (4) is $F(a,0,0)=0$. Nonnegativity then proves (4), including this entire boundary regime.

There is an analogous physical SU(3) statement:

$$
\boxed{
e_3^{\rm phys}(\mu)\ge
F\bigl(\mu_2,(\mu_3-M)_+,(\mu_4-M)_+\bigr).
}
\tag{7}
$$

Increase $M$ to exceed the fixed third-row cutoff in [fixed third-row threshold gluing](fixed-third-row-threshold-gluing.md). Above that cutoff, the bottom is the sector's actual threshold, and the [two-sided internal remainder](full-anisotropic-su2-remainder.md#yukawa-absorption-and-occupied-channel) gives

$$
e_3^{\rm phys}(\mu)\ge
F(\mu_2,\mu_3,\mu_4)-C_3\Omega_+(\mu_2,\mu_3,\mu_4).
$$

The same proof as (6), with $(a,b,c)=(\mu_2,\mu_3,\mu_4)$, absorbs this error whenever $\mu_3>M$. When $\mu_3\le M$, the comparator in (7) is zero, and physical supersymmetric nonnegativity suffices. Both color-conjugation signs are covered by the existing SU(3) theorem. No nonsinglet SU(3) assertion is used here.

The utility of (4) and (7) is that the discarded amount is a fixed angular charge. There is no error depending on an arbitrarily large internal first row.

## Representation-to-orbit implication

We use only the following necessary implication: if $V_\gamma$ occurs in $V_{\alpha^{(1)}}\otimes\cdots\otimes V_{\alpha^{(s)}}$, there are real skew matrices $A_j\in\mathfrak{so}(9)$ of ordered skew spectrum $\alpha^{(j)}$ such that $\sum_jA_j$ has skew spectrum $\gamma$. This is the diagonal-subgroup case of the occurrence-to-coadjoint-projection implication stated by Berenstein and Sjamaar, [*Coadjoint orbits, moment polytopes, and the Hilbert–Mumford criterion*](https://arxiv.org/pdf/math/9810125), printed page 2. Only that implication is used; no converse or saturation statement is assumed.

A relative scalar orbital type for $r$ clusters has at most $r-1$ rows: it occurs in functions of $r-1$ Jacobi vectors. The corresponding skew orbit therefore has rank at most $2(r-1)$. The relative fermion module is $F_{16}^{\otimes(r-1)}$, and its highest-weight coordinates are bounded by $2(r-1)$. Removing this fixed tensor factor changes an admitted total ordinary label by at most $2(r-1)$ in each ordered coordinate. This finite-shift assertion also follows from the same orbit implication and the operator-norm eigenvalue perturbation bound, applied to each irreducible constituent of the fixed module.

For a rank-$2k$ skew summand $C$, the Hermitian matrix $iC$ has at most $k$ positive eigenvalues. The min–max principle therefore gives

$$
l_{j+k}(A+C)\le l_j(A)
\tag{8}
$$

in the positive ordered range. This is the dropped-row estimate used below; treating $iC$ as an arbitrary rank-$2k$ Hermitian perturbation would lose twice as many rows and would be insufficient.

## Partition comparison

For $3+1$, remove the relative $F_{16}$ factor and write the resulting angular orbit as $L=A+C$, with $A$ of spectrum $\mu$ and $C$ rank at most two. Equation (8) implies

$$
\mu_2\ge(\lambda_3-2)_+,
\qquad
\mu_3\ge(\lambda_4-2)_+.
$$

The free relative kinetic energy is nonnegative. Applying (7) and monotonicity of $F$ gives

$$
e_3^{\rm phys}(\mu)
\ge F\bigl((\lambda_3-2)_+,(\lambda_4-2-M)_+,0\bigr).
\tag{9}
$$

This retains the full SU(3) internal Hamiltonian, including its continuum; it does not require an SU(3) bound-state factor.

For $2+1+1$, the relative scalar orbit has rank at most four, and the two relative fermion factors cost a shift of at most four. Thus its internal SU(2) label satisfies

$$
\mu_1\ge(\lambda_3-4)_+,
\qquad
\mu_2\ge(\lambda_4-4)_+.
$$

Equation (4) gives

$$
e_2(\mu;\tau)
\ge F\bigl((\lambda_3-4)_+,(\lambda_4-4-M)_+,0\bigr).
\tag{10}
$$

This estimate remains valid for an arbitrary internal SU(2) color type, although the vacuum physical channel uses the singlet.

For $2+2$, let $\mu,\nu$ be the internal ordinary types. After removing the relative fermion factor, the orbit implication supplies

$$
L=A+B+C,\qquad
\operatorname{spec}_{\rm skew}(A)=\mu,\quad
\operatorname{spec}_{\rm skew}(B)=\nu,\quad
\operatorname{rank}C\le2,
\qquad |l_i(L)-\lambda_i|\le2.
$$

Within the respective orthogonal eigenframes replace $A,B$ by $A^\flat,B^\flat$ having spectra

$$
\mu^\flat=\bigl(\mu_1,(\mu_2-M)_+,(\mu_3-M)_+,0\bigr),
\qquad
\nu^\flat=\bigl(\nu_1,(\nu_2-M)_+,(\nu_3-M)_+,0\bigr).
$$

With $M_*:=\max\{M,6\}$,

$$
\|i(A-A^\flat)\|_{\rm op}\le M_*,\qquad
\|i(B-B^\flat)\|_{\rm op}\le M_*.
$$

Consequently $L^\flat=A^\flat+B^\flat+C$ satisfies

$$
l_i(L^\flat)\ge(\lambda_i-2-2M_*)_+.
\tag{11}
$$

The [classical $2+2$ channel inequality](su4-classical-channel-envelope.md#proper-breakup) implies

$$
F(\mu_1^\flat,\mu_2^\flat,\mu_3^\flat)
+F(\nu_1^\flat,\nu_2^\flat,\nu_3^\flat)
\ge F\bigl(l_3(L^\flat),l_4(L^\flat),0\bigr).
\tag{12}
$$

For clarity, (12) applies to arbitrary orientations. Realize each prescribed internal skew form by the corresponding classical SU(2) minimizing sequence, and realize $C$ by a free relative column whose energy tends to zero. The established classical channel inequality holds along this sequence and yields (12) on taking the infimum. Neither alignment of the two internal frames nor a rule assigning individual target rows to one block is required.

Apply (4) to each quantum block and then (11)–(12). This proves

$$
e_2(\mu;\tau_1)+e_2(\nu;\tau_2)
\ge F\bigl((\lambda_3-2-2M_*)_+,(\lambda_4-2-2M_*)_+,0\bigr),
\tag{13}
$$

uniformly in both internal color types and all internal row ratios.

For $1+1+1+1$, three relative vectors have scalar fourth row zero. The three relative fermion factors therefore force $\lambda_4\le6$. For $D\ge6$ the first comparator in (2) vanishes, and the free channel is nonnegative.

Taking a single $D$ larger than all displayed shifts proves the first inequality in (2). Orthogonal decomposition into internal and relative angular types extends the individual comparisons to the complete coefficient form. Finite block-exchange projections can only increase its infimum.

For the second inequality in (2), when $\lambda_4>2D$, integrate the explicit derivatives of $F(a,b,0)=3(ab/2)^{2/3}$ along the two downward shifts. They are bounded by a constant times $a^{2/3}b^{-1/3}\asymp\Omega_4$. When $\lambda_4\le2D$, the whole classical value is at most $C_D\Omega_4$. This proves the claimed uniform remainder through zero fourth row and all ties.

## Actual operator and remaining gap

Equation (2) is a statement about the decoupled channel Hamiltonians. If the actual ordinary SU(4) essential bottom is bounded below by the infimum of those physical vacuum channel bottoms, then it follows that

$$
\inf\sigma_{\rm ess}(H_{4,\lambda})\ge F_4(\lambda)-C\Omega_4(\lambda).
\tag{14}
$$

The required premise is a full-operator channel extraction or a sector HVZ lower theorem at SU(4). The SU(3) extraction proof does not by itself establish it across the SU(4) $3+1$ and $2+2$ strata and their nested degenerations. Thus (14) is conditional here, and (2) is the unconditional new deduction from the recorded internal theorems.

A global estimate $H_4\ge c\lambda_4|X|$ cannot supply the missing step: a physical $2+1+1$ channel can keep a finite-energy internal SU(2) state carrying the required last two rows while the relative separations tend to infinity. Its energy stays bounded as $|X|\to\infty$. The same obstruction rules out $H_3\ge c\mu_3|X|$ in sectors admitting a finite $2+1$ threshold. Consequently a bosonic lower estimate followed by the crude Yukawa bound $V_F\ge-C|X|$ cannot be repaired by the SU(2) radial-confinement absorption argument at these higher ranks.

For an occupied $3+1$ fast channel, residual gauge equivariance couples the internal SU(3) coefficient to a generally nonsinglet color representation. The physical theorem used in (7) alone is insufficient there. The subsequent [all-color SU(3) theorem](su3-all-color-angular-lower-gap.md#consequence-for-su4) now supplies the required analogue of (7) and the uniform occupied-channel internal estimate. The all-color SU(2) estimates control the corresponding internal factors of $2+2$ and $2+1+1$. The remaining rank-four exterior problem still requires its own actual compression and retained-channel estimates; the new internal lower bound does not supply a nonexistent SU(3) radial confinement inequality.

No conclusion about SU(4) binding, threshold eigenvectors, or embedded point eigenvalues follows from this channel comparison alone.
