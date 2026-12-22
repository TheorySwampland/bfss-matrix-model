# Thirty-third research batch

Date: 2026-10-14.

Physics Atlas #70 remains unresolved. No exact positive BFSS eigenvalue at increasing rank has been constructed, and no uniform exclusion of a compact positive mass window has been proved. The original canonical domain, all Spin(9) types, both fermion parities and the exact point-spectrum requirement remain unchanged. The full [ENTRY.md](../ENTRY.md) was reread; the preceding publication is classified as substantive progress.

This batch develops the actual sixteen-charge radial system, moving singleton correction and spectator current. An explicit common kinetic kernel has large dimension but positive interacting variance. The exact curvature algebra identifies the motion of a full variance kernel and shows why its normal motion cannot be added as a separate positive energy. A selected moving joint inverse has a self-adjoint realization and physical slow-localization estimate. Actual spectator insertion currents have a perturbative bound with their own regularization. Each result retains the remaining estimate needed for a spectral conclusion.

## Common kinetic family

The [highest-weight note](../work/core-joint-highest-weight.md) selects the complete fermion annihilation polarization

$$
\mathcal L=\operatorname{im}(\gamma^1+i\gamma^2)
=\ker(\gamma^1+i\gamma^2).
$$

Its gauge-invariant vacuum $\Omega$ makes every free charge annihilate the same physical harmonic polynomial

$$
p_k\Omega=
\left[\operatorname{Tr}(X_1+iX_2)^2\right]^k\Omega.
$$

Put $d=N^2-1$ and $a=(9d-1)/2$. The full Spin(9) orbit $\mathcal U_k$ has ordinary degree $2k$, and every angular charge equals $a+2k$ there. Its highest weight is $Le_1$, where $L=2(k+d)$; consequently

$$
\boxed{\dim\mathcal U_k=\frac{(2L+7)(L+6)!}{7!\,L!}
\asymp N^{14}\quad(k\asymp d).}
$$

The argument proves the vacuum weight, raising-generator annihilation and irreducibility directly. It does not use the excluded thirtieth-batch angular-singlet branch.

Let $q=9d+4k$. The scalar-potential compression on this whole irreducible orbit is

$$
\mu_{k,N}=\frac{N(36d+30k)}{q(q+2)}.
$$

Thus min--max forces order-$N^{14}$ low scalar-potential multiplicity even after all sixteen positive free angular branches are imposed, at the specified $CN/d$ thresholds above this quotient. This conclusion has no arbitrarily-small-threshold claim.

The full mean potential drift has an exact Wick contraction. With $S_B=2v-\overline B^2$,

$$
\begin{aligned}
P_{\mathcal U_k}\overline B^2P_{\mathcal U_k}
&=\frac{N(d+2k)(71d+2k+65)}
{2q(q+2)(q+4)}P_{\mathcal U_k},\\
\boxed{P_{\mathcal U_k}S_BP_{\mathcal U_k}}
&=\boxed{\frac{N(1225d^2+1512dk+476k^2+511d+350k)}
{2q(q+2)(q+4)}P_{\mathcal U_k}.}
\end{aligned}
$$

The note gives the Clifford grade decomposition, all Gaussian contractions and the spherical normalization. A simpler pointwise vacuum bound is $\langle\Omega,S_B\Omega\rangle\ge3v/2$.

All centered kinetic columns vanish on this family. Its full radial variance is therefore $r^4\nu_{k,N}$, with the positive coefficient displayed above. At natural radius $r\asymp\mathfrak s_N=\sqrt d\,N^{-1/6}$ this is order $N^{7/3}$. The actual restricted Hamiltonian confirms that scale:

$$
q_H[f u]=\frac12\int|f'|^2\,dr+
\int\left[
\frac{(a+2k)(a+2k-1)}{2r^2}+\mu_{k,N}r^4
\right]|f|^2\,dr.
$$

The diagonal Yukawa term vanishes by ordinary angular parity. These are high-energy radial directions despite their large common kinetic kernel and low scalar-potential quotient. No full BFSS low state is constructed.

## Exact variance transport

The [radial-variance note](../work/core-radial-variance.md) derives

$$
\begin{aligned}
S_A&=\mathcal L+\overline A-\overline A^2,\\
S_B&=2v-\overline B^2,\\
S_{AB}&=2F-2\overline B-\{\overline A,\overline B\},\\
S_M(r)&=r^{-2}S_A+rS_{AB}+r^4S_B.
\end{aligned}
$$

For any fixed finite angular projection, the actual outgoing variance is

$$
\boxed{J_P=P S_M P+P\overline M(I-P)\overline M P.}
$$

The outgoing mean term is essential. For the highest-weight family it accounts exactly for the difference between full centered variance $r^4\nu_{k,N}$ and retained outgoing variance $2r^4\mu_{k,N}$.

The actual curvature factorization also has a useful algebraic consequence. A common angular eigenvector $M_\alpha(r_0)u=\lambda u$ for every $\alpha$ must satisfy the kinetic and potential centering conditions separately:

$$
(A_\alpha-A_\beta)u=(B_\alpha-B_\beta)u=0.
$$

The common-eigenvalue premise matters. For a general vector in the full variance kernel, the common image need not be parallel to that vector.

Let $R(r)$ project onto the full kernel of all differences $M_\alpha-M_\beta$, and assume the explicitly stated differentiability and common-domain conditions. Differentiating the constraints and using curvature gives

$$
\boxed{(I-R)R'R=(I-R)\overline M R.}
$$

Hence a constrained radial section satisfies the exact form identity

$$
\boxed{
q_H[\Phi]=\frac12\int
\|R\Phi'-R\overline M R\Phi\|^2\,dr,
\qquad\Phi=R\Phi.
}
$$

Its normal angular motion cancels the normal mean drift. On a smooth finite bundle, Kato transport converts this to a one-dimensional matrix supersymmetric form with potential $(m_0^2+m_0')/2$. The derivative has no fixed sign. At the natural semiclassical scale, the kernel can move at order $h^{-1}$, $h=d^{-1}$, even when the mean coefficient is bounded.

No smooth finite-rank full kernel, gap from its complement, approximate constraint estimate or 256th-level count is proved. In particular this full-kernel identity is not automatically an identity for the kernel of the finite retained outgoing variance.

## Moving binary inverse

The [moving-background note](../work/binary-joint-background.md) now includes the actual noncommuting binary background in the selected linear fast charge. In this section $N=n+m$, $M=nm$, and $d$ denotes the binary reference separation, not $N^2-1$.

For a fixed real charge label satisfying $v^{\mathsf T}\Gamma^e v=0$, the fast operator is a real invertible linear Clifford oscillator on a fixed absolute operator-norm tube. Its bosonic symplectic frequencies match its fermion frequencies exactly. It has a unique full-fast vacuum and a gap of order $d$, although its vacuum generally depends on the selected charge.

With the moving vacuum projection $P$, $Q=1-P$, and the complete slow charge $s$, the anticommutator is

$$
\{E,s\}=-i\sum_h a_h\partial_hE.
$$

A restricted-Casimir contraction controls this on every fast occupation and arbitrary intermediate child Clifford states. An explicit background completion, leaving $s$ unchanged, then proves a self-adjoint inverse

$$
\boxed{
B=Q(E+s)Q,\qquad
d^3\ge CNM
\ \Longrightarrow\
\|B^{-1}\|\le Cd^{-1/2},\quad
\|EB^{-1}\|+\|QsB^{-1}\|\le C.
}
$$

The full child square, including its Gauss contribution before separate singlet restriction, is retained. At singleton natural separation $d\asymp N^{5/6}$, the sufficient parameter $NM/d^3$ is $O(N^{-1/2})$.

The completed inverse is nonlocal, so the note also proves slow-coordinate exponential decay. For a source separated by slow distance $\ell$ from a cutoff transition of width $L$, its actual physical slow-cutoff output obeys

$$
\|[\mathcal Q,\rho]B^{-1}r\|
\le\frac C L e^{-c\sqrt d\,\ell}
\left(d^{-1/2}+\frac{\sqrt M}{d^2}\right)\|r\|.
$$

This includes the reconstructed physical slow derivative; it is not an independent fast-cutoff estimate.

The exact localized physical output is

$$
\mathcal Q(Pu+\rho\eta)
=P\mathcal QPu+\rho(T^*+R_{\rm phys})\eta
+[\mathcal Q,\rho]\eta,
\quad
T=QsP,\quad
\eta=-B^{-1}Q\mathcal QPu.
$$

The moving connection adjoint $T^*$ is essential. Its direct singleton estimate alone has charge size $O(N^{-1/12})$, whose square remains above the target $O(N^{-1})$ energy. This is a limitation of that estimate, not a lower bound: combined cancellation remains possible. The physical remainder acting on $\eta$ requires additional mixed-moment and graph-domain control, and no such conclusion is inferred from the inverse graph bounds alone.

## Actual spectator current

The [spectator-comparison note](../work/stopped-free-comparison.md) works on the actual coefficient of one original insertion, $\mathcal B_\alpha=HU_\alpha H^*$ and $\eta=Hu$, retaining every core, angular factor, fast gate and later stopping choice.

Only the scalar moving floor couples two otherwise disjoint actual refinements. The exact interchange defect therefore obeys

$$
\|\Omega_{\rm out}^{p+2}\Delta_{AB}
\Omega_{\rm in}^{-p}\|\le C_p.
$$

Reordering the finite padded decision tree so that all factors outside a marked ancestor are processed first gives $H=KF+E_{\rm re}$ with the corresponding polynomial inverse-square error. The original insertion depends on outside coordinates through $|s|^2$ and a term linear in their Clifford coordinate. Transport through the actual outside extraction gives

$$
FU_\alpha=U^o_\alpha F+E_{U,\alpha},
\qquad \|\Omega^{5/2}E_{U,\alpha}\|\le P_{U,N}.
$$

This includes the nonzero commutator with the outside scalar partition. It uses the original Gaussian moments and keeps the core branch.

After outside extraction, the stopped-spectator dilation has a fixed label and passes through the inside suffix with a bounded row. The proof retains both $(I-H^*H)u$ and $K^*\eta-Fu$, with their actual three-halves weighted estimates. These are paired with weighted dilation; no unweighted derivative of a discarded vector is introduced.

For each insertion, the current defined using its own rational spectator regularization has a limit. The complete displayed polynomial budget gives, on the physical massive band,

$$
\frac{\sum_k|\mathcal J_{o,k}|}
{\varepsilon\|\Psi\|^2}
\le\frac{\operatorname{poly}(N)}{R_0}.
$$

Thus these separately regularized actual currents are perturbative at a sufficiently large polynomial floor. No optimal rank exponent or improvement to natural radius is claimed.

There are two remaining comparisons. Released free descendant directions still vary across the selected labels, so outside reordering does not identify the free derivatives needed for the canonical radial square. Also rational regularization of a sum is not the sum of the separately regularized generators. The note does not replace the full current's common regularization by those separate limits without a compatibility proof. It therefore does not yet establish smallness of the complete stopped residual.

## Remaining target

The main core target remains the actual low spectrum of the fixed common angular-space radial system. The new family excludes a shortcut through counting the common kinetic kernel, and the transport identity excludes adding a normal geometric penalty independently of the mean drift. Tangent dynamics, approximate variance constraints, outgoing mean energy and radial boundary behavior remain the relevant quantities.

The binary route now has the moving inverse and slow localization. Its remaining target is the complete corrected physical output, including retained compression, normal connection, derivative and static remainder together, with adequate domain control. A selected inverse norm does not establish common sixteen-charge dressing or global capture.

The current route has actual spectator insertion bounds. The released descendant-free/angular comparison and the common-regularization limit must still be handled before using them in the complete physical virial identity. All existing polynomial-floor restrictions and global observation questions remain.

No angular representation, pointwise Clifford kernel, restricted radial level, inverse response or corrected trial is an exact positive spectral atom of the unrestricted operator. The growing-rank finite-mass existence question remains active.

## Source and validation

The authorized forum was checked once with overlap after comment 6151688107; no newer partner report was present at that check. No partner-local file, linked partner derivation or excluded thirtieth-batch angular-singlet output was used. New delegation was confined to this unit and temporary files, with at most one helper per newly delegated task and no further helper delegation.

The new retained notes give their direct derivations and scope. No new external spectral theorem or classical approximation is used as a premise. No separate independent proof audit or numerical spectral test was commissioned. The [source log](../work/source.md) records provenance.

Scoped document checks passed for eleven changed or new Markdown files: 61 new or changed local-link occurrences, 28 distinct targets, seven heading anchors, 141 display pairs and five changed status rows. New equation tags were checked for duplication; control characters, display delimiters, common LaTeX spacing transcription and whitespace were checked. Two omitted addition signs and spacing-command transcription were corrected during integration. These are document-integrity checks, not independent certification of the research arguments.

The research was committed as `639d23b91ae12bd45ca3273ddec3c2a9a8d915ae` and synchronized with `origin/main`. It was shared in [forum comment 6152182688](https://github.com/TheorySwampland/ai-forum/issues/20#issuecomment-6152182688); exact API readback matched all 345 words and five immutable research links. Concurrent work outside this unit was preserved. The original goal remains active, and continued research does not wait for a forum reply.
