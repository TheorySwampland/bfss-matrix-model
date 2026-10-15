# Stationary higher-pair global channel row

Date: 2026-10-16. Batch: 046. Status: an exact child spectral capture estimate and an exact full-Cauchy decomposition of the actual exterior radiation row. These identify the remaining continuation data for the [original stationary higher-pair observation](stationary-original-higher-pair-observation.md). They do not prove nonzero global radiation for that local field. The deductions await independent review. The unit [ENTRY](../ENTRY.md) was read in full.

## Result

Keep the actual ordinary sector $\Lambda=(6,6,6,0)$, physical conjugation sign $-1$, fixed sufficiently large bend speed, fixed nonzero shape lobes, and the exact connected field $u_h$ of batch 045. Its selected positive-flux observation is

$$
d_h^{\mathrm{loc}}=h^{13/3}d_h+O(h^{35/8}),
\qquad d_h\ge d>0.
\tag{1}
$$

Two concrete statements apply to a proposed binary continuation of this field.

First, all admitted SU(2) child sectors are in the actual compact-resolvent child sum. A normalized captured child coefficient with uniformly bounded exact child energy has a nonzero projection onto a strict open child spectral window once the fixed total energy is sufficiently large. This uses the complete child Hamiltonian and requires no individually computed child eigenfunction.

Second, on a complete sufficiently distant exterior cut, write the prospective full Cauchy pair as $(f,g)$ and its outgoing conormal defect as

$$
j=g-\Lambda_{\mathrm{ext},h}^{+}(E)f.
\tag{2}
$$

There are rows made from the actual distorted homogeneous channel tests for which

$$
\boxed{
\mathcal A_h(E)f
=\mathcal L_{\mathrm{patch},h}(f,g)
+\mathcal L_{\mathrm{rest},h}(f,g)
-\mathcal B_{\Sigma,h}(E)j.
}
\tag{3}
$$

Here $\mathcal A_h(E)f$ is the radiation of the actual outgoing exterior solution with Dirichlet value $f$. The patch and rest are a partition of the whole cut, with every physical occupation and Clifford component retained in both terms. Formula (3) gives an actual global row to estimate. Equation (1) does not yet evaluate its patch term, control its other-cut term, or set $j=0$.

## Discrete child spectrum

The established ordinary channel rule gives

$$
\mu_2\ge\Lambda_3-2=4
\tag{4}
$$

for every admitted child type. These types are absent from the scalar SU(2) channel. The compactness argument in [the zero-threshold criterion](su3-zero-threshold-channel-criterion.md#child-scalar-complement) therefore applies to their complete reducing sum, including all multiplicities. Write $A_h\ge0$ for the exact scaled SU(2) Hamiltonian on that sum. At each fixed $h>0$ its resolvent is compact and its spectrum is positive and discrete. No assertion of a uniform bound on the number of child levels as $h\downarrow0$ is needed.

The relative Clifford and outer angular factors are retained. Their ordinary coupling projector commutes with $A_h$, so the following estimate also holds for arbitrarily correlated child, outer-angular, and Clifford coefficients. If

$$
\|f_h\|=1,
\qquad
\langle f_h,A_h f_h\rangle\le L,
\qquad E-\delta>L,
\tag{5}
$$

then the spectral theorem gives

$$
\boxed{
\left\|\mathbf1_{[0,E-\delta]}(A_h)f_h\right\|^2
\ge1-\frac{L}{E-\delta}>0.
}
\tag{6}
$$

Indeed $A_h\ge(E-\delta)\mathbf1_{(E-\delta,\infty)}(A_h)$ as forms. Applying this to $f_h$ proves (6). Every child level retained in (6) has asymptotic outer radial momentum $k_j=\sqrt{2(E-e_j)}\ge\sqrt{2\delta}$. Fixed outer harmonic centrifugal terms decay and do not change this strict threshold condition.

The finite regular $P004$ column and its finitely many interface jets lie in a fixed compact child phase box. The existing [binary interface construction](prepared-higher-pair-interface.md#actual-interface-jet), with the enlarged plateaux of [the fifth-order comparison](binary-fifth-order-comparison.md#local-interface), gives captured candidate coefficients with an exact smooth child-energy cutoff and a bound of the form (5), independent of sufficiently small $h$. The large central outer boost is removed before selecting those child windows. Thus one may choose the child ceiling first and the fixed total energy and bend speed afterward. A smooth child filter supported strictly below $E-\delta$ can alternatively be placed on this candidate before using the binary theorem.

This proves that the child spectral input need not be obtained by a continuous SU(2) scattering transform or by solving for a particular child eigenfunction. It does not identify the captured candidate with the full boundary coefficient of $u_h$. Applying the filter to one selected local column is a preparation unless the complete continuation and its error are also controlled.

## Full Cauchy row

Use a smooth closed physical exterior cut $\Sigma$ sufficiently far out for the actual exterior inverse of [global exterior Feshbach reduction](global-exterior-feshbach.md). The physical radius, all channel columns and all projections preserve the stated ordinary type and conjugation sign. Let

$$
P_{\Sigma,h}^{+}(E)f,
\qquad
\Lambda_{\Sigma,h}^{+}(E)f,
\qquad
\mathcal A_{\Sigma,h}(E)f
\tag{7}
$$

be respectively its outgoing Poisson solution, full exterior outward conormal, and open radiation vector. They are the actual maps of [the finite core construction](finite-core-radiation-matrix.md#physical-boundary-map), with semiclassical units restored. For a scalar principal part $-h^2\Delta/2$, the conormal is $d_{\nu,h}=h^2\partial_\nu/2$. In a physical coordinate chart it includes the metric, density and connection terms in the corresponding Green formula. The exterior outward normal on its inner boundary points toward the core.

For homogeneous fields $v,u$ near $\Sigma$, define the physical Green row

$$
W_\Sigma(v,u)
=\langle\gamma v,d_{\nu,h}u\rangle_\Sigma
-\langle d_{\nu,h}v,\gamma u\rangle_\Sigma,
\tag{8}
$$

with inner products conjugate-linear in their first argument. The full differential expression gives

$$
\langle v,(\mathbb H_h-E)u\rangle_\Omega
-\langle(\mathbb H_h-E)v,u\rangle_\Omega
=-W_{\partial\Omega}(v,u).
\tag{9}
$$

To obtain nontrivial conormal-defect rows, fix the actual incoming adjoint channel tests on a strictly deeper exterior cut and evaluate them on $\Sigma$. Their traces on $\Sigma$ need not vanish. The distorted-channel construction supplies their physical complementary reconstruction as well as their retained part. Normalize their finite open-channel basis at infinity, allowing an invertible change of channel basis, so that their Green rows obey

$$
\mathcal L_{\Sigma,h}
\bigl(f,\Lambda_{\Sigma,h}^{+}(E)f\bigr)
=\mathcal A_{\Sigma,h}(E)f.
\tag{10}
$$

Equivalently, if $\Xi_a$ denotes the resulting test for row $a$, its fixed nonzero flux normalization is absorbed into that row. The incoming/outgoing radial Wronskian gives (10); the complementary reconstruction has no extra open radiation. No frozen oscillator channel is used as a substitute for $\Xi_a$.

For an arbitrary complete Cauchy pair $(f,g)$ on this same cut, linearity in the second Cauchy entry now gives the exact decomposition

$$
\boxed{
\mathcal L_{\Sigma,h}(f,g)
=\mathcal A_{\Sigma,h}(E)f
+\mathcal B_{\Sigma,h}(E)
\bigl(g-\Lambda_{\Sigma,h}^{+}(E)f\bigr),
}
\tag{11}
$$

where the $a$th row of $\mathcal B_{\Sigma,h}j$ is the same flux-normalized pairing $\langle\gamma\Xi_a,j\rangle_\Sigma$. Formula (11) is well-defined for $f\in H^{1/2}$, $g,j\in H^{-1/2}$ on the compact cut; the tests are locally smooth. If the adjoint tests instead satisfy Dirichlet conditions on $\Sigma$ itself, this particular $\mathcal B$ is zero and the corresponding row sees only $f$. That harmless alternative does not establish that a given local field has the outgoing conormal in (2).

Take a smooth partition $\chi+(1-\chi)=1$ of the whole cut, with $\chi$ supported in the proposed observed patch, and set

$$
\mathcal L_{\mathrm{patch},h}(f,g)
=\mathcal L_{\Sigma,h}(\chi f,\chi g),
\qquad
\mathcal L_{\mathrm{rest},h}(f,g)
=\mathcal L_{\Sigma,h}((1-\chi)f,(1-\chi)g).
\tag{12}
$$

These are boundary row decompositions, not assertions that the cut-off data solve a homogeneous equation. Substitution into (11) proves (3). In particular,

$$
\|\mathcal A_{\Sigma,h}(E)f\|
\ge\|\mathcal L_{\mathrm{patch},h}(f,g)\|
-\|\mathcal L_{\mathrm{rest},h}(f,g)\|
-\|\mathcal B_{\Sigma,h}(E)j\|.
\tag{13}
$$

This inequality indicates the needed estimates without imposing them. The known detector in (1) is a local positive-flux Cauchy row. Its replacement by the restriction of an actual normalized sharp-energy channel test in (12) requires a further comparison. An estimate for a separately prepared local detector does not supply that replacement for free.

If an actual outgoing continuation of the same field exists, then $j=0$ and its radiation is the left side of (3). If both full Cauchy entries agree with the outgoing Poisson solution on an open interface patch, homogeneous Cauchy uniqueness identifies the fields on their common connected neighborhood. Equality of a single $P004$ component has no such consequence. Nor does (11) assert existence of a global continuation from the local corridor.

## Cutoff and sharp-energy distinction

For a bounded corridor on which both actual fields solve the homogeneous equation, (9) says that the Green rows on its incoming cap, outgoing cap and entire lateral boundary sum to zero. The fast and Clifford components are part of those rows. Hence a nonzero selected outgoing row is compatible with an exactly canceling row elsewhere on the same closed boundary.

The equivalent source statement is exact. For a compact physical cutoff $\vartheta$ of a local homogeneous field,

$$
s=(\mathbb H_h-E)(\vartheta u_h),
\qquad
\mathscr A_h(E)s=0,
\tag{14}
$$

whenever the cutoff field is compactly supported in the actual exterior Dirichlet problem. This is the source annihilator of [local BFSS radiation observability](local-bfss-radiation-observability.md#actual-radiation-functional). All cutoff caps and lateral terms occur in $s$. Extracting the contribution from only the observed patch changes this exact source identity.

There is already sufficient norm precision for a prepared asymptotic detector: [binary fifth-order comparison](binary-fifth-order-comparison.md) gives an actual $O(h^6)$ generator defect and an $O(h^5)$ Cook and local-range error. Since $h^5=o(h^{13/3})$, an $O(h^4)$ precision floor is not the remaining issue. That comparison is an $L^2$ spectral-packet statement. Its norm estimate does not bound the value of a spectral disintegration at one prescribed energy, and it does not identify the complete Cauchy pair of the local stationary field with an outgoing Poisson pair.

## Remaining implication

The actual child spectrum supplies open target channels through (6). It does not make the finite-occupation observation cyclic. The companion [differential closure obstruction](higher-pair-differential-closure-obstruction.md) exhibits an admitted physical child sector invisible to every child occupation $N\le4$ in the binary limit, and an explicit unbounded radial derivative chain in the target sector. The former is not a finite-separation BFSS invisible solution; the latter does not rule out an eventual infinite differential observability theorem.

For the same batch-045 stationary field, a positive global conclusion still requires an actual sharp-energy continuation or comparison controlling the full quantities in (3), including their complementary histories. The present calculation identifies those quantities and removes the need to guess an individual open child eigenfunction. It proves neither that they cancel nor that they are nonzero.
