# Twenty-ninth exploration batch

Date: 2026-10-14. The root [ENTRY](../ENTRY.md) was read in full on continuing the active exploration, and the committed worktree was checked. The preceding batch made concrete progress. The objective remains to determine whether positive point spectrum is unbounded at every fixed rank $N\ge3$. **The assertion remains unresolved.** This batch obtains actual nonzero finite-ray passage coefficients, extends a normalized local packet law, reaches the relevant high angular type, and sharpens the stationary coverage/transmission distinction. The new deductions await independent review.

## Canonical next passage

The [symmetric next-passage calculation](../work/symmetric-next-passage.md) evaluates a complete source/output compression of the previously uncomputed coefficient. With the canonical divided endpoints and zero order-$h$ source correction, the full boson-pair coefficient is

$$
P_{BB}D_PP_{BB}
=-\frac{i}{\sqrt8}I_{64}\otimes\mathcal S_u,
\qquad
\mathcal S_u=(\theta_{11}-\theta_{33})^t
\gamma_u(\theta_{11}-2\theta_{22}+\theta_{33}).
$$

The decorated input is $JP_{BB}$, including its two-short-fermion terms; only its coefficient and output are restricted to bosonic long pairs. The calculation retains the evolving slow momentum, the full second-order derivative, both internal transport terms, and the fourth transported first-order jet. The derivative term vanishes by support and reflection. The fourth-jet and internal-second-order contributions each equal $-i\mathcal S_u/(2\sqrt8)$. Reversing the root orientation changes the internal Yukawa sign and is accounted for explicitly.

The Hermitian Cartan coefficient $-i\mathcal S_u/\sqrt8$ has eigenvalues $\sqrt{3/2}(k-8)$, with multiplicity $\binom{16}{k}$. A specified unit Fock vacuum gives coefficient $-4\sqrt6$ for every unit bosonic polarization tensor. Thus the canonical finite-ray passage has nonzero amplitude of order $h^{5/3}$, with $O(h^{7/4})$ remainder. For that source its selected probability is

$$
96\,3^{1/3}\Gamma(2/3)^2|\nu|^{-8/3}h^{10/3}
+O(h^{41/12}).
$$

Other source/output decorations remain uncomputed. This is a finite-ray result; no wavepacket or stationary radiation conclusion is inferred.

## Short-sector passage

The [protected-source calculation](../work/short-sector-coherent-passage.md) obtains a different nonzero long-pair passage already at order $h^{4/3}$. Its unit source consists of the null-spinor tensor in the old $294$ factor, a bosonic opposite long spectator, and specified Cartan states. Its unit target has complete invariant coefficient

$$
\langle\Phi,\mathcal R_P\Psi\rangle=-\frac{3i\sqrt2}{4}.
$$

The canonical second coefficient contributes $-i\sqrt2$, including the virtual support calculation at nonzero physical crossing momentum. The transported cubic contact jet contributes $+i\sqrt2/4$. The phase of the actual internal bend derivative is computed before combining them.

The source is bright toward the double-short occupation. The proof therefore dresses the entire protected subspace containing both triangle and double-short components. Its remaining first-order evolution preserves that subspace exactly; its effect on the first second-order escape enters the controlled remainder. With the stated unitary endpoints and $\rho=h^{3/10}$,

$$
\mathcal A_h=
-\frac{3i\sqrt2}{4}\,3^{-1/6}\Gamma(1/3)
|\nu|^{-2/3}h^{4/3}+O(h^{7/5}).
$$

This is a single physical zero-angular-momentum history, rather than the earlier aggregate of independent bend words. A matrix-PDE extension and a connection to an escaping channel are still required.

## Exact preparation freedom

The [exact dark-preparation theorem](../work/exact-dark-preparation.md) gives a precise limitation on such local observations. In the divided finite evolution, the bright derivative $L$ is onto, with right inverse $B=L^*(LL^*)^{-1}$. Its selected passage map satisfies

$$
\mathcal F_hB=c_\kappa h^{2/3}I+O(h^{3/4}),
\qquad
\mathcal F_hJ=c_\kappa h^{5/3}D+O(h^{7/4}).
$$

Consequently the exact graph

$$
\eta_h=-B(\mathcal F_hB)^{-1}\mathcal F_hJ,
\qquad
\mathcal J_h=(J+\eta_h)(I+\eta_h^*\eta_h)^{-1/2}
$$

is isometric and obeys $\mathcal F_h\mathcal J_h=0$, with $\eta_h=-hBD+O(h^{13/12})$. This uses the exact finite propagator, without assuming convergence of a formal expansion.

It changes the physical incoming preparation and cancels only the selected long-pair output. Other occupations can remain nonzero, and a stationary solution cannot choose these corrections independently at successive contacts. Global transmission must therefore use additional observations or the compatibility of the incoming data along the full history.

## Angular preparation and kernel

The [angular seed construction](../work/angular-crossing-seed.md) reaches the actual fixed ordinary type $\lambda_0=(6,6,6,0)$ used by the trapped-core construction. The old dark coefficient domain contains a unique phase-point stabilizer type $\sigma_0=(6,0,0)$ of Spin(7), dimension $714$. An explicit highest tensor uses a null vector $z$ in all six vector factors: two long fast factors and all four physical Cartan factors. Applying $J_u$ gives a unit dark polarization. A harmonic Young projection of $(e\wedge u\wedge z)^{\otimes6}$ supplies its exact embedding in $V_{\lambda_0}$.

For generic unequal-spacing zero-angular phase data, the physical Gaussian seed has

$$
\|P_{\lambda_0}f_h\|^2
\sim
\frac{2\,143\,272\,960}
{\sqrt\pi R_0^7K_0^7\sqrt{R_0^2+K_0^2}}h^{15/2}.
$$

The group average also gives an exactly normalized full multiplet. The protected $294$ reaches this type in double-short occupation through stabilizer type $(6,2,2)$, but its triangle part cannot reach it.

The main finite band has sharp integral third-row limit eight, the old $J_u$ family limit six, and the protected triangle limit five. These phase-point statements coexist with zero pointwise collinear trace at $\lambda_0$. The sharp first normal harmonic degrees in the long-pair, triangle and double-short occupations are respectively six, five and four; the protected double-short family requires degree six.

There is a further cancellation at the extremal dark row. In the Cartan polarization $\Lambda^*(\mathbf8\oplus\mathbf8)$, the operator $i\mathcal S_u$ is proportional to exterior degree minus eight. The maximal Cartan Spin(7) type $(4,0,0)$ occurs only at degree eight. The source type $(6,0,0)$ saturates this Cartan type and two bosonic fast vector factors, so the displayed next coefficient kills it. No other long-pair decoration can carry that maximal first weight. Equivariance therefore gives the **complete** equal-spacing coefficient zero

$$
D_P\big|_{\sigma_0}=0.
$$

Thus the newly nonzero unprojected coefficient still misses this high-row dark source. The generic projection norm and the equal-spacing coefficient zero have their separate stated geometries. Neither proves normalized fixed-type evolution.

## Actual squeezed packet

The [actual radial-packet theorem](../work/actual-radial-crossing-packet.md) extends the normalized quadratic-model result to a specified local BFSS family. At equal unit spacing, retain the normalized Spin(8)-invariant normal momentum shell and squeeze all ten tangential Cartesian directions to position width $h^{2/3}$, with momentum width $h^{1/3}$. The incoming and outgoing states include the actual fiber frame, actual inverse-gap endpoint unitary, exact filters and second-order physical reconstruction.

In Cartesian Jacobi variables the exact short-length deficit is radial in the normal coordinate to first order in tangential deviation. Its first nonradial force is quadratic in that deviation. An annihilator evolution estimate controls this force without the $h^{-1}$ loss of a full-state comparison. After the internal Yukawa factor is retained, the weighted principal comparison costs $O(h^{3/2})$; the actual vertex and connection variations cost $O(h^{5/4})$. Both lie below the existing $O(h^{19/16})$ error.

The measured reconstructed double-short amplitude therefore remains

$$
i\sqrt{\frac32}\,3^{1/6}\Gamma(2/3)
\left(\frac32\nu^2\right)^{-2/3}h^{2/3}
g_{h^{2/3}}L_{D,q}Y_TF_h+O(h^{19/16}),
$$

with positive probability of order $h^{7/3}$. The complete proof keeps the actual principal quartic term and shape dependence. General width-$\sqrt h$ tangential envelopes can contribute at the same order and are excluded from this theorem. Full Spin(9) normalization and propagation also remain separate. Double-short conversion itself is not asymptotic escape.

## Stationary coverage

The [stationary transmission analysis](../work/stationary-core-transmission.md) proves a quantitative coverage estimate for genuine matching reconstructions. If the entire interface and interior lie in $B_R$, $R\ge1$, set $N_E(x)=\|\Psi_Ex\|_{L^2(B_{4R})}$ and let $\mathcal O_E$ be the complete bounded exterior collar inside that ball. On the exact Hermitian kernel,

$$
N_E(x)\le C_{\mathrm{cov}}(E,R)
\left[\|\mathbf1_{\mathcal O_E}\Psi_Ex\|_2+
R^2d_E\|T_Ex\|\right],
$$

where $d_E=\|J_E^*T_E^*\|$ into the physical $H^{-1}$ source space and

$$
C_{\mathrm{cov}}(E,R)
\le C(1+\sqrt E\,R^{-7/2})e^{C(1+R^3)}.
$$

The proof uses the actual quartic scalar and linear Hermitian matrix potentials. Keeping the potential in the symmetric part of a quadratic-weight Carleman identity removes the constant spectral shift from its commutator. A coercive auxiliary equation handles the actual interface delta and retained interior-pole residual. No exclusion of a core Dirichlet pole is needed.

For zero radiation, the reconstruction must therefore have quantitatively nonzero mass in this collar. This proves coverage by the full collar; it does not prove coverage by a regular triangle subset or transmission from collar mass to an outgoing amplitude.

The latter distinction has an actual-operator obstruction. At fixed type and energy, the physical boundary space is infinite-dimensional whereas radiation has finite rank. Infinitely many nonzero smooth boundary data therefore give actual square-integrable exterior Poisson fields with zero radiation and nonzero collar mass. Even after finitely many additional boundary constraints are imposed, such fields remain. Pure high-boundary examples are excluded from global matching by the coercive real conormal form, so they are not eigenstates.

The remaining estimate must exploit the low-coordinate core matching condition: collar norm bounded by radiation on $\ker A_E$. The new exponentially large coverage bound does not justify absorbing an algebraically small exterior error. No actual joint-kernel vector or absence theorem follows.

## Record and continuation

The batch concentrates on new derivations and their integration. Earlier unchanged certificates and proofs were not independently rechecked. The exact new angular dimensions and projection constants were evaluated with rational arithmetic. Thirteen changed Markdown artifacts passed source publication checks after repairing aligned-math row delimiters and a control character in a new formula. These checks and targeted integration of source, endpoint and angular conventions do not replace independent mathematical review. Research writes remain inside this unit and temporary locations; partner-unit content is not an input.

The two finite-ray long-pair coefficients supply actual local mechanisms that were previously missing. They still require a normalized angular matrix-PDE passage and outgoing transmission. The high-type seed is now available, but the next canonical coefficient vanishes on its extremal dark component. The actual squeezed packet theorem treats a different specified local family. None of these results turns a core quasimode into an exact joint-kernel vector, or rules out every such vector. The original assertion remains unresolved and the exploration goal remains active.
