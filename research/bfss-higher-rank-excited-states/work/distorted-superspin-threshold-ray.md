# Distorted superspin threshold ray

Date: 2026-10-16. Batch: 045. Status: a new exact deformed-block realization and charge transfer for the selected compact-core superspins, pending independent review. The unit [ENTRY](../ENTRY.md) was read in full. The physical branching and threshold mesh from batch 044 are used without repeating their finite calculation.

## Result

Let

$$
\mathcal K_{10}=
\{\kappa:V_{(10,10,10,0)}\subset F\otimes V_\kappa\},
\qquad F=44\oplus84\oplus128.
\tag{1}
$$

For each $\kappa\in\mathcal K_{10}$ there is a bounded holomorphic family of exact reducing projections $\mathsf P_\kappa(s)$ for the actual balanced deformed SU(3) Hamiltonian. For real $s$ it is the unitary transport of the physical exact superspin projector. It commutes with canonical conjugation and all sixteen continued charges on their actual common domain. Its construction uses only even charge words and integer inverse powers on a gapped finite ordinary envelope; it never applies a formal $H(s)^{-1/2}$ across the full zero threshold.

Fix either conjugation sign $\chi$, and let $e_a$ be any of the genuine child eigenvalues admitted in batch 044. For one sufficiently small angle range, common to the finite set (1),

$$
\boxed{
e_a+e^{-2i\theta}[0,\infty)
\subset\sigma_{\mathrm{ess,F}}
\left(H_3(i\theta)\big|_{\operatorname{Ran}\mathsf P_\kappa(i\theta)P^C_\chi}\right).
}
\tag{2}
$$

The same statement holds for the compactly modified deformation which is the identity around the complete compact core. That modification preserves the uniform permitted angle range, although the norm of its superspin projector need not be uniform in the semiclassical parameter. Its compact core and coupling vectors belong exactly to the deformed block.

Consequently the admitted rays in this same exact block give the normalized circular clearance bound $r_h=O(h^2)$ and the background inverse lower bound $\|(B_{h,\theta}-z)^{-1}\|\gtrsim h^{-2}$ in the stated outgoing wedge. A norm-majorant argument therefore needs an actual coupling of order at most $h^2$. The companion [completed leakage floor](completed-core-leakage-floor.md) proves $\delta_h\asymp h^{4/3}$ for the actual selected frame, so this norm argument fails as quantified below. Its source-specific pairing remains unevaluated.

## Input and exact block

The new operator construction is detailed in [even charge holomorphic projector](even-charge-holomorphic-projector.md). Its inputs are the [actual common-domain charges](holomorphic-physical-supercharge.md), the [ordinary exterior threshold](su3-exterior-threshold.md), and the high-row property of the [compact core](high-angular-compact-core.md). The following summary fixes the operator being used in (2).

Let $\mathscr S_\kappa$ be the sum of all ordinary isotypic spaces with labels in $F\otimes V_\kappa$, and let $S_\kappa$ denote its orthogonal projector. Since $\kappa_3\ge8$, every such ordinary label has third row at least six. Each of these finitely many ordinary restrictions has a positive essential threshold, and its kernel is zero because the physical zero kernel is a rotation singlet. Thus

$$
H_3|_{\mathscr S_\kappa}\ge g_\kappa>0.
\tag{3}
$$

The common-form estimate preserves a positive real part on this finite envelope for sufficiently small complex $s$. No invariance of $\mathscr S_\kappa$ under an individual charge is assumed.

Choose a sufficiently large fixed $L$, put $a_0=L^2$, and use the actual charge resolvents to define global bounded holomorphic operators

$$
\begin{aligned}
\mathsf C_{\alpha\beta}(s)
&=Q_\alpha(s)Q_\beta(s)(H_3(s)+a_0)^{-1}\\
&=\tfrac12Q_\alpha(s)
\bigl[(Q_\beta(s)-iL)^{-1}+(Q_\beta(s)+iL)^{-1}\bigr].
\end{aligned}
\tag{4}
$$

The second line is the definition with controlled domains: each charge resolvent maps the Hilbert space into the common charge domain. For an even word $I=(\alpha_1,\ldots,\alpha_{2m})$, first form the **global** product of the $m$ operators (4), and only then multiply on the right by

$$
\bigl[I+a_0(H_3(s)|_{\mathscr S_\kappa})^{-1}\bigr]^mS_\kappa.
\tag{5}
$$

This is a bounded holomorphic realization of the normalized even word on the source envelope. Intermediate charge images need not stay in that envelope.

The active Spin(9) lift has a finite expansion in even Clifford words. Insert (4)–(5) in its character-weighted Haar formula, with $S_\kappa$ on the outside. On the real axis the result equals $U_sP^W_\kappa U_s^{-1}$. Holomorphic uniqueness therefore proves

$$
\mathsf P_\kappa(s)^2=\mathsf P_\kappa(s),\qquad
\mathsf P_\kappa(s)^*=\mathsf P_\kappa(\bar s),
\qquad
[\mathsf P_\kappa(s),(H_3(s)+a_0)^{-1}]=0.
\tag{6}
$$

The same construction is bounded holomorphic on the common form domain, so the actual operator domain and form realization reduce. Charge and conjugation commutation also follow by continuation of their real-axis identities. This defines the exact deformed block in (2), rather than a spectral-parameter-dependent approximate label.

## Channel block with a uniform gap

On the full physical binary model, let

$$
K_s=H_2(s)+e^{-2s}T_y,
\qquad T_y=-\tfrac12\Delta_y,
$$

$$
\mathcal V=L^2_y(\mathcal Q_2)\cap H^1_y(\mathcal H_2),
\qquad
S_\alpha(s)=Q_{2,\alpha}(s)+e^{-s}Q^{\rm rel}_\alpha.
\tag{7}
$$

The relative charge includes the usual child-parity factor, so the internal and relative summands anticommute. Consequently $S_\alpha(s)^2=K_s$ on the actual model operator domain, and $D(S_\alpha(s))=\mathcal V$. The child charge estimate and the free-center estimate make (7) a common-domain holomorphic first-order family.

Use the same finite ordinary envelope $\mathscr S_\kappa$, now in the binary model. An ordinary parent label $\rho$ can couple only to child labels with $\mu_2\ge\rho_3-2$. Here $\rho_3\ge6$, so all contributing children belong to the entire physical SU(2) sum $\mu_2>2$. That sum has compact resolvent and a strictly positive gap $\gamma_2$. Therefore

$$
K_0|_{\mathscr S_\kappa}\ge\gamma_2>0.
\tag{8}
$$

The channel version of (4)–(6) gives a bounded holomorphic exact projector $\mathsf P^{\rm ch}_\kappa(s)$, on both the model Hilbert space and $\mathcal V$. The allowed parameter disk depends on the gaps (3), (8) and the existing form/charge constants. It does not depend on a selected child energy or its first row.

## Complex first-order lift

Let $J$ be the normalized real covariant fast embedding used in [deformed binary Schur reduction](deformed-binary-schur.md). Include the exact density and gauge reconstruction. Choose invariant slow cutoffs supported in a strict binary cone, an outer annulus of size $R$, and a fixed fast collar. Use a larger collar for all estimates. Denote the resulting bounded global physical embedding by $L_R$.

The outer and child-ratio cutoff derivatives are $O(R^{-1})$. The fast cutoff error has arbitrarily high inverse-power decay by the established finite oscillator moment bounds. These choices give, uniformly in $R$,

$$
L_R:\mathcal H_{\rm ch}\to\mathcal H_3,
\qquad L_R:\mathcal V\to\mathcal Q_3,
\tag{9}
$$

and exact ordinary rotation and conjugation covariance. The physical extension over the pair tubes is included in $L_R$.

Define the first-order defect on the full model form domain by

$$
\mathcal F_{\alpha,R}(s)
=Q_{3,\alpha}(s)L_R-L_RS_\alpha(s)
:\mathcal V\to\mathcal H_3.
\tag{10}
$$

It is bounded holomorphic on a fixed complex disk, with a bound independent of $R$, by (9) and the actual common-domain charge estimates. The following real-axis decay is stronger than merely having small mixed Hamiltonian forms:

$$
\sup_{|t|\le a}\|\mathcal F_{\alpha,R}(t)\|_{\mathcal V\to\mathcal H_3}
\le C R^{-1/2}.
\tag{11}
$$

Here is its first-order justification. At zero deformation the retained and complementary charge defects in the [unrestricted-child estimate](deformed-binary-schur.md#real-form-coefficient) are bounded by

$$
\begin{aligned}
\|\Delta_\alpha f\|&\le CR^{-3}
(\|\kappa(B)f\|+\|\nabla f\|)+CR^{-5/2}\|f\|,\\
\|B_\alpha f\|&\le CR^{-3/2}
(\|\kappa(B)f\|+\|\nabla f\|)+CR^{-1}\|f\|.
\end{aligned}
$$

The actual child bound on $|B|<\epsilon R$ is

$$
\|\kappa(B)f\|^2+\|\nabla f\|^2
\le C\bigl(\|f\|_{\mathcal V}^2+R\|f\|^2\bigr).
$$

Thus the full first-order defect is $O(R^{-1})$ from $\mathcal V$ to the Hilbert space. This estimate retains the child charge and uses no independent physical bound on its cancelling bosonic kinetic energy.

For real $t$, exact unitary transport gives the same estimate for the transported embedding $J_t$. Its difference $D_t=J_t-J$ obeys the established bounds

$$
\|D_t\|_{\mathcal H_{\rm ch}\to\mathcal H_3}\le CR^{-1},
\qquad
\|D_t\|_{\mathcal V\to\mathcal Q_3}\le CR^{-1/2}.
$$

Replacing $J_t$ by $J$ in the charge identity costs at most $O(R^{-1/2})$: use the second bound for $Q_3(t)D_t$ and the first for $D_tS_\alpha(t)$. Cutoffs add their first-order commutators of size $O(R^{-1})$. Moving real supports are handled in the larger collar; no invariance of an artificial Dirichlet boundary under dilation is assumed. This proves (11).

Apply the two-constants argument to scalar pairings of (10), then take the operator norm. For every fixed $0<|\theta|<a$,

$$
\boxed{
\|\mathcal F_{\alpha,R}(i\theta)\|_{\mathcal V\to\mathcal H_3}
\le C_\theta R^{-\beta_\theta},\qquad
\beta_\theta=\frac12\left(1-\frac4\pi\arctan\frac{|\theta|}{a}\right)>0.
}
\tag{12}
$$

The constants use the fixed first-order families, not a continuation of a real scalar spectral gap. The same argument applies for the conjugate parameter. The slow support and all sixteen charge defects are retained.

## Transfer of the actual projector

Fix $s=i\theta$ in the preceding disk, and write $\varepsilon_R=CR^{-\beta_\theta}$. Let

$$
R_{\beta,3}^{\pm}=(Q_{3,\beta}(s)\pm iL)^{-1},
\qquad
R_{\beta,\rm ch}^{\pm}=(S_\beta(s)\pm iL)^{-1}.
$$

The exact first-order resolvent identity is

$$
R_{\beta,3}^{\pm}L_R-L_RR_{\beta,\rm ch}^{\pm}
=-R_{\beta,3}^{\pm}\mathcal F_{\beta,R}(s)
R_{\beta,\rm ch}^{\pm}.
\tag{13}
$$

Every factor has its actual domain: the rightmost resolvent maps the channel Hilbert space to $\mathcal V$, and the leftmost maps the full Hilbert space to $\mathcal Q_3$. Thus (13) is $O(\varepsilon_R)$ even as a map into $\mathcal Q_3$.

Insert (13) in (4). The remaining term is $\mathcal F_{\alpha,R}(s)R_{\beta,\rm ch}^{\pm}$. It follows that the global shifted pair operators satisfy

$$
\|\mathsf C_{\alpha\beta,3}(s)L_R
-L_R\mathsf C_{\alpha\beta,\rm ch}(s)\|
\le C\varepsilon_R.
\tag{14}
$$

The difference of the two first-order resolvents also represents $(H+a_0)^{-1}$, so the shifted Hamiltonian resolvents intertwine with the same vanishing error. On the source ordinary envelope, $L_R$ intertwines its ordinary projector exactly, and both unshifted Hamiltonians are invertible. The bounded rational identity

$$
H^{-1}=(H+a_0)^{-1}
\bigl[I-a_0(H+a_0)^{-1}\bigr]^{-1}
\tag{15}
$$

therefore transfers their unshifted inverses and the factors (5). The inverse in brackets is used only on this gapped ordinary envelope. Formula (14) is global and is used before any such restriction, so no intermediate charge image is required to remain in the envelope.

Telescoping the finitely many pair products and using exact ordinary covariance in the Haar integral now gives

$$
\boxed{
\|\mathsf P_\kappa(s)L_R
-L_R\mathsf P^{\rm ch}_\kappa(s)\|
\le C_{\kappa,s}\varepsilon_R.
}
\tag{16}
$$

The norm is between Hilbert spaces. Conjugation can be included exactly. Equation (16) is the transfer of a bounded actual full-operator projector, not a replacement of the charges by their principal symbols.

## Actual deformed channel amplitude

Fix one admitted physical child eigenvalue $e=e_a>0$. The [SU(2) real-pole correspondence](su2-real-distorted-pole.md) gives a finite semisimple eigenspace of $H_2(s)$ at the same $e$. It has the same ordinary Spin(9) representation as the physical eigenspace: apply the equivariant residue identity to each ordinary projector. No entire continuation of a physical eigenfunction is required.

The [continued charge algebra](holomorphic-physical-supercharge.md#isolated-spectral-space) makes this deformed eigenspace a complete complex Clifford module, with generators $Q_{2,\alpha}(s)/\sqrt e$. Its Spin(9)-equivariant Clifford multiplicity is also unchanged. Indeed its ordinary character is $\chi_F\chi_W$, and multiplication by the nonzero character $\chi_F$ is injective in the Spin(9) representation ring. Thus the physical and deformed child modules are isomorphic as Clifford/rotation modules. This is a finite-dimensional assertion for each fixed $e$; no norm bound uniform in $a$ is needed.

Fix $t>0$ and put

$$
z=e+e^{-2s}t.
$$

On the child eigenspace and a relative momentum direction $n$, the normalized total charge matrices are

$$
c_\alpha(s,n)=
\frac{\sqrt e\,a_\alpha(s)+e^{-s}\sqrt t\,b_\alpha(n)}{\sqrt z}.
\tag{17}
$$

The two generator families anticommute, and $z\ne0$ for the small angle under consideration. The Spin(32,$\mathbb C$) rotation of the two families is invertible and converts (17) to the free relative family. It commutes with physical rotations and canonical conjugation. The free Spin(16) direction lift then gives the same scalar-harmonic multiplicity representation as at physical energy. Consequently every batch-044 admitted $(\kappa,\chi)$ occurs in this deformed channel, including the canonical sign. This uses the actual deformed child module; it does not project an unsigned ordinary channel and assume that something survives.

Choose a smooth angular amplitude in that finite-type channel occurrence, including its full finite Clifford orbit. Let $f_R$ be its outgoing radial packet, of width $\ell_R\to\infty$ with $\ell_R/R\to0$, and phase $\exp(i\sqrt{2t}\,|y|)$. It has exact ordinary support in $\mathscr S_\kappa$ and exact sign $\chi$. The child equation is exact and the free radial and angular errors give

$$
\|f_R\|=1,\qquad
\|(K_s-z)f_R\|\longrightarrow0,
\qquad \sup_R\|f_R\|_{D(K_s)}<\infty.
\tag{18}
$$

All smooth angular derivatives are bounded for this fixed child energy and amplitude. The same prepared estimates hold for the finite Clifford orbit. Applying the first-order resolvent identities to this family, and then the bounded inverse identity (15), transfers the even-word expression to its on-shell matrices (17). Therefore

$$
g_R:=\mathsf P^{\rm ch}_\kappa(s)P^C_\chi f_R,
\qquad \|g_R-f_R\|\longrightarrow0.
\tag{19}
$$

For example, each first-order resolvent is compared to $(\sqrt z\,c_\alpha(s,n)\pm iL)^{-1}$ by its exact resolvent equation; its derivatives cost $O(R^{-1})$. These finite matrices are invertible because $z\ne-a_0$. This proves (19) without a nonself-adjoint spectral measure or a global square-root calculus. Since the exact projector reduces $K_s$, (18) and its bounded graph norm also hold for $g_R$.

## Full restricted singular sequence

The child tail of a fixed finite eigenspace tends to zero in Hilbert norm. Choose the slow cutoff in $L_R$ to equal one on the outer packet and on an increasing child ball. Then

$$
\|L_Rf_R\|\longrightarrow1,
\qquad \|L_Rg_R\|\longrightarrow1.
\tag{20}
$$

No internal moment is needed. The unrestricted-child estimate (12) handles the child-ratio cutoff on its full charge domain.

Put $\psi_R=L_Rg_R$. Its physical form norm is bounded by (9). The first-order identity (10), applied twice in the weak sense, gives

$$
(H_3(s)-z)L_Rg_R
=L_R(K_s-z)g_R
+\mathcal F_{\alpha,R}(s)S_\alpha(s)g_R
+Q_{3,\alpha}(s)\mathcal F_{\alpha,R}(s)g_R.
\tag{21}
$$

The last term is interpreted from the Hilbert space into $\mathcal Q_3^*$, using the adjoint charge on the test vector. Because $g_R$ has bounded $D(K_s)$ norm, $S_\alpha(s)g_R$ has bounded $\mathcal V$ norm by the actual square-domain identity. Equations (12), (18) and (21) therefore give a vanishing physical form residual. The sequence is weakly null, because the outer radius escapes.

Finally set

$$
u_R=\mathsf P_\kappa(s)P^C_\chi\psi_R.
$$

Equations (16), (19)–(20) imply $\|u_R-\psi_R\|\to0$ and $\|u_R\|\to1$. The projector is bounded on the common form domain, and its adjoint is the conjugate-parameter projector. Its exact reducing identity therefore preserves the vanishing form residual. It also preserves weak convergence to zero. The actual form-space Fredholm criterion now proves (2) for $t>0$. Closedness gives $t=0$.

The order of limits is material: fix the permitted angle, child energy and ray parameter, then send $R$ to infinity. No uniform singular-sequence estimate over the child mesh is required.

## Deformation fixed on the compact core

The [compact-core deformation](core-deformed-resonance-obstruction.md#deformation-fixed-on-the-core) is the identity near the core and its coupling, and agrees with the accepted deformation at infinity. Its allowed near-identity parameter disk is uniform in $h$. However, applying a naive form-smallness argument to the scaled gap $g_\kappa h^{4/3}$ would unnecessarily shrink the projector disk with $h$.

The final section of [even charge holomorphic projector](even-charge-holomorphic-projector.md) supplies the correct replacement. In unscaled variables the base deformed ordinary envelope has real part at least $g_\kappa/2$ on a fixed disk. The compactly modified operator has the same Fredholm essential set on that envelope. This uses compactness of the **resolvent difference**, proved by local elliptic regularity and Rellich; compact support of a principal form coefficient is not itself asserted to make a form perturbation compact.

Hence the modified operator is Fredholm of index zero on the half-plane $\operatorname{Re}z<g_\kappa/2$. Its exact Gaussian resolvent pairing and the totality of both transformed physical test families remove every possible Laurent principal part there, since the physical envelope resolvent is analytic on that half-plane. In particular zero is in the modified resolvent set throughout the uniform parameter disk. The inverse norm may depend on $h$.

The continued charges for the compact modification have the same actual common first-order domain. On the compact transition, the first-order relative coefficient is uniformly $O(|s|)$; only its bounded additive graph constant may depend on the physical transition radius. This follows from the local estimate $T+V\le H+C_R$ and the uniform derivative bound of the map. The square-domain argument therefore applies, with a sufficiently large shift allowed to depend on $h$. Formulas (4)–(6) construct its exact projector on the same parameter disk.

At infinity the lift estimate and channel operators are unchanged. The preceding ray proof therefore applies to the modified block as well, with constants in the projector transfer allowed to depend on fixed $h$ before the outer-radius limit.

Let $J_h$ be the exact finite compact frame in one selected physical superspin and sign. Real pullback fixes every column of $J_h$, as well as every compact charge and Hamiltonian image used in its coupling. Therefore, for real $s$,

$$
\widehat{\mathsf P}_{\kappa,h}(s)J_h=J_h.
$$

Holomorphy extends this identity to complex $s$ and, using the conjugate parameter, also gives

$$
\boxed{
\widehat{\mathsf P}_{\kappa,h}(s)J_h=J_h,
\qquad J_h^*\widehat{\mathsf P}_{\kappa,h}(s)=J_h^*.
}
\tag{22}
$$

Thus the orthogonal finite core projection commutes with the deformed superspin projector. The physical compact coupling lies in its range, and both core rows and columns retain their original values. This identifies the ray obstruction with the same selected compact-core block, rather than with an unrelated ordinary enlargement.

## Circular consequence in the selected block

Use $E=h^{-4/3}$ and normalized energy $P_h=E^{-1}H_3$. Batch 044 gives, uniformly over the finite set (1),

$$
\operatorname{dist}(T,\mathcal T^W_{\kappa,\chi})\le CT^{-1/2}
\qquad(T\text{ sufficiently large}).
\tag{23}
$$

Together with (2), the exact selected deformed block therefore contains the essential rays

$$
E^{-1}\mathcal T^W_{\kappa,\chi}+e^{-2i\theta}[0,\infty).
$$

Write $\alpha=2\theta$, and take $z=x+iy$ with $y\le0$ and $x+y\cot\alpha\ge c>0$. Choosing the ray with nearest real intercept gives

$$
\boxed{\operatorname{dist}(z,\Sigma_{h,\kappa,\chi})\le C_c h^2.}
\tag{24}
$$

In particular a real-centered circle near normalized energy one can lie in the actual Fredholm set only if its radius is $O(h^2)$. This does not assert that such a circle exists.

Remove the finite compact core inside this exact block, retaining its physical row and column as in (22). The resulting background $B_{h,\theta}$ has the same Fredholm essential set: the decoupling is a bounded finite-rank perturbation and the discarded core summand is finite dimensional. For every background resolvent point in the wedge of (24),

$$
\boxed{
\|(B_{h,\theta}-z)^{-1}\|
\ge\frac1{\operatorname{dist}(z,\sigma(B_{h,\theta}))}
\ge c_c h^{-2}.
}
\tag{25}
$$

The norm is the inherited Hilbert norm of the exact deformed block. Neither (24) nor (25) requires a uniform bound on the oblique superspin projector. They also persist under any bounded change of realization; one can instead keep the inherited norm throughout.

For a scalar compact core of coupling norm $\delta_h$, the circular norm-majorant condition

$$
\delta_h^2\sup_{|z-x_h|=r_h}\|(B_{h,\theta}-z)^{-1}\|<r_h
\tag{26}
$$

therefore requires $\delta_h=O(h^2)$, with an additional small constant still necessary. The same necessary scale follows for the corresponding operator-norm majorant of a finite core. If an independently established lower estimate $\delta_h\ge c h^{4/3}$ holds for the selected coupling, the ratio in (26) is at least $c'h^{-4/3}$ and diverges, exactly as in [the earlier ordinary-sector obstruction](core-resolvent-norm-obstruction.md).

The companion [completed core leakage floor](completed-core-leakage-floor.md) now proves the missing lower estimate for the actual completed frame: $\delta_h\asymp h^{4/3}$. Its leading selection preserves compact normal support, and quotient symmetry transfers a hypothetical zero variance to a forbidden compact normal eigenfunction. The exact compressed Hamiltonian formula puts the odd-column variance outside the whole completed frame. Consequently the norm-majorant ratio above diverges at least as $h^{-4/3}$ for this frame. A source-specific self-energy estimate can still be smaller than the inverse norm, and no resonance or positive normalizable excited state is proved here.

## Fixed-rank scope

The even-charge projector mechanism is algebraically independent of the gauge rank. For any fixed $N$, it applies once an actual common-domain holomorphic family of all sixteen physical charges, its exact square algebra, Spin(9) covariance, and a strictly positive ordinary-envelope gap are supplied. The [fixed-rank deformation induction](fixed-rank-balanced-deformation-induction.md) supplies the actual charge-family input. This observation does not supply the positive envelope gap at another rank, a higher-rank Fredholm theorem, or the channel transfer proved above specifically for the SU(3) binary model. No all-rank spectral conclusion is inferred.
