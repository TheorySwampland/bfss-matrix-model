# Balance-constrained joint heat reference

Batch-96 update: the [balanced polynomial theorem](core-balanced-pauli-polynomial.md) constructs exact $B=0$ Pauli pair fibers with concentrated color and explicitly pays $PB^2P$ after a proper color cut. Every fixed penalty still leaves an uncompressed harmonic comparison floor, while its direct compressed polynomial budget does not produce a positive balanced radius-two floor. The [physical tube-domain theorem](core-actual-heat-source-bridge.md) gives a separate actual source-avoidance and heat restriction on the relevant thin neighborhoods.

Batch 83 continuation: [physical balance uncertainty](core-balance-graph-uncertainty.md) gives a genuine $h$-scale gap for the actual penalized physical operator and requires balance variance coefficient at least $8\sqrt6$ for a normalized $q_L=o(h)$ source in the scalar-well limit. The [conditional Gaussian defect](core-balance-gaussian-defect.md) also gives the energy floor $(7-2\sqrt6+o(1))h$ for arbitrary quasifree conditional sections with local balance mean-square $o(h)$; general low-energy sections must retain a conditional mean-square or connected fourth-moment contribution. The actual source's balance upper coefficient, captured mass and conditional-moment control have not been shown to satisfy the required exclusion criteria. Neither an extensive heat-trace bound nor actual source avoidance follows from these new physical constraints alone.

Batch 82 continuation: the [exact auxiliary-noise representation](core-balance-noise-representation.md) retains the scalar balance phase and the full chronological propagator. Its [noise-memory estimate](core-joint-noise-memory-limit.md) identifies the loss from taking absolute values before averaging at $\kappa=o(d)$. A separate [clipped quadratic dual](core-joint-clipped-dual-heat.md) gives a valid bounded-domain upper heat comparison that combines frozen balance gain with chronological entropy loss while keeping the original kinetic operator. The [dual instability and scalar-well analysis](core-linear-dual-instability.md#bounded-variable-dual-on-the-scalar-well) quantifies its remaining limitation: every bounded variable dual preserves the scalar well, and at least one two-temperature branch has scalar energy $-5/4+o(1)$ against the explicit threshold $\epsilon_*/\tau\le1/(20000r_0^2)$. Thus this combined certificate remains insufficient there, with the frozen gain already counted in its scalar reference. Neither a true matrix-heat lower bound nor actual source capture follows.

Batch 81 continuation: the [two-temperature cover](core-balance-temperature-cover.md) covers the capped annulus, including thermal matching, by two scalar observations with an extensive finite-Fock penalty gain. The [actual source construction](core-balance-temperature-source.md) retains the complete Gram and covariance with only $O(h^2)$ scalar form cost. The [scalar-balance well](core-scalar-balance-well.md) nevertheless survives every $\kappa_N=o(d^2)$ in the scalar upper reference, including the source-compatible $\kappa_N=o(d)$ range; the remaining heat target is the genuine joint operator.

The actual small-balance condition supplies a selective joint boson–fermion reference with no extensive source-energy debit. Add the nonnegative matrix potential $\kappa B^2$ to the complete native Hamiltonian. At time $t=\tau d$, the established actual bound $\langle B^2\rangle=O(d^{-1})$ costs only order one in the Gibbs inequality. The reference keeps the kinetic operator and the full fermion field together; no projected source is assigned an energy.

Its exact finite-Fock normalization creates a positive scalar free-energy barrier on every sufficiently negative ground-offset region. This barrier follows from a thermal excitation bound with all soft and zero modes retained. The remaining full spatial heat, near-offset region and environment are explicit. Neither a global heat bound nor massive-window exclusion is claimed.

This is a batch-80 derivation. The own-unit entry was reread in full. The actual balance and offset identities come from [the sea-offset theorem](core-sea-offset-occupation.md). The generic matrix-field entropy comparison is proved in [the observed Yukawa Gibbs theorem](core-observed-yukawa-gibbs.md), and the unpenalized moving-field trace interface is developed in [the moving fermion heat calculation](core-moving-fermion-heat.md). No other unit, forum, `AGENTS2.md`, metadata, or prior certificate was used or changed.

## Actual input and joint penalty

On a bounded native domain $D$, retain the complete Clifford factor and the genuine doubled native Dirichlet operator

$$
d=N^2-1,\qquad h=d^{-1},\qquad
\mathscr H=H_B+2\Phi\ge0,\qquad
H_B=-h^2\Delta_D+2U,\qquad B=\Phi+2U.
\tag{1}
$$

The cap and bounded domain make $U$, $\Phi$ and $B$ bounded multiplication fields at each rank. A physical or charged source may be embedded in the full ambient boson–fermion space. Let $\rho$ be its actual normalized density, possibly correlated with an arbitrary environment $\mathcal R$, and put

$$
e=\operatorname{Tr}(\rho\mathscr H),\qquad
b^2=\operatorname{Tr}(\rho B^2),\qquad
\rho_{\mathcal R}=\operatorname{Tr}_{B,\mathcal F}\rho.
\tag{2}
$$

The available actual core-packet condition is $b^2\le C_Bh$. It is an additional proved observation in that core interface; a general returned child with only a low complete-energy estimate has not thereby acquired it. The following inequalities keep $b^2$ explicit when the stronger condition is unavailable.

For $\kappa\ge0$, define the genuine operator

$$
\boxed{\qquad
\mathscr H_\kappa=\mathscr H+\kappa B^2\ge0,
\qquad Z_\kappa(t)=\operatorname{Tr}_{B,\mathcal F}e^{-t\mathscr H_\kappa}.
\qquad}
\tag{3}
$$

This is a bounded potential perturbation on the same native form domain. No derivative of a spectral projection is needed. Standard Gibbs relative entropy with reference $e^{-t\mathscr H_\kappa}/Z_\kappa(t)\otimes\rho_{\mathcal R}$ gives

$$
\boxed{\quad
S(\rho)-S(\rho_{\mathcal R})
\le\log Z_\kappa(t)+t e+t\kappa b^2.
\quad}
\tag{4}
$$

Every original covariance block remains in $\rho$. At $t=\tau d$ and $b^2\le C_B/d$,

$$
\boxed{\qquad t\kappa b^2\le\tau\kappa C_B.\qquad}
\tag{5}
$$

For fixed $\tau,\kappa$, this is order one rather than order $d$. If also $e=o(1)$, both source debits divided by $d$ vanish. The order of choices is fixed parameters first, then increasing rank; (5) does not authorize arbitrarily growing $\kappa_N$ without checking its new cost.

## Exact scalar upper comparison

Let $D_F=2^{8d}$ and use the complete pointwise traces

$$
F_0(t;y)=\log\operatorname{tr}_{\mathcal F}e^{-2t\Phi(y)},\qquad
F_\kappa(t;y)=\log\operatorname{tr}_{\mathcal F}
 e^{-2t\Phi(y)-t\kappa B(y)^2}.
\tag{6}
$$

Since $B=\Phi+2U$ and $U$ is scalar, $B$ commutes pointwise with $\Phi$. Define the actual unpenalized finite-Fock Gibbs expectation $\mathbb E_{t,y}$ and its penalty factor by

$$
q_\kappa(t;y)=\mathbb E_{t,y}e^{-t\kappa B^2},\qquad
v_\kappa(t;y)=-\frac1t\log q_\kappa(t;y)\ge0.
\tag{7}
$$

Then $F_\kappa=F_0+\log q_\kappa$ exactly. The generic matrix-field trace inequality gives

$$
\boxed{\begin{aligned}
Z_\kappa(t)
&\le\mathcal Z_\kappa(t):=
\operatorname{Tr}_B\exp[-tH_B+F_\kappa(t;y)]\\
&=\operatorname{Tr}_B
 e^{-t[L_0(t)+v_\kappa(t;y)]},
\qquad
L_0(t)=H_B-\frac1tF_0(t;y).
\end{aligned}}
\tag{8}
$$

The full scalar field remains inside the scalar heat exponential with the original kinetic operator and boundary. For completeness, the inequality in (8) follows from (3)–(5) of the observed Yukawa note with $K=-2t\Phi-t\kappa B^2$, taking the variational supremum over the unchanged boson–fermion density. It is not obtained by reversing Golden–Thompson.

The first reference in (3) retains the genuine matrix kinetics. The optional scalar upper bound (8) can lose information. In particular $2\Phi+\kappa B^2$ is generally quartic in fermionic creation and annihilation operators. It is not a quadratic fermion Hamiltonian, even though its pointwise trace can be evaluated in the eigenbasis of $\Phi$. One-particle Gaussian determinant or covariance formulas for the penalized evolution require a separate argument and are not used here.

## Offset and thermal excitation

Keep the sea normalization of the actual offset theorem:

$$
\Phi=h\sum_{j=1}^{8d}\lambda_j(n_j-\tfrac12),\qquad
G=\frac h2\sum_j\lambda_j,\qquad
E=\Phi+G=h\sum_j\lambda_jn_j\ge0,
\qquad n_j\in\{0,1\}.
\tag{9}
$$

All zero slots remain. Define

$$
b_0=2U-G,\qquad b_+=(b_0)_+,\qquad b_-=(b_0)_-,
\qquad B=b_0+E.
\tag{10}
$$

The thermal expectation in (7) is the product law with excitation weights $e^{-2tE}$. For every $a>0$ and $0<\theta\le1$,

$$
\mathbb P_{t,y}(E\ge a)
\le e^{-2\theta ta}
\prod_{j=1}^{8d}
\frac{1+e^{-2(1-\theta)th\lambda_j}}
{1+e^{-2th\lambda_j}}.
\tag{11}
$$

This is scalar Markov inequality inside the finite-Fock trace. At $\theta=1$, the numerator is interpreted as two, including at a zero slot; a zero slot then gives ratio one. No spectral gap or restriction on the number of soft modes is assumed.

The choice $\theta=1/2$ has the uniform slot bound

$$
\frac{1+q}{1+q^2}\le\frac{1+\sqrt2}{2},\qquad
c_F:=8\log\frac{1+\sqrt2}{2},
\qquad
\boxed{\mathbb P_{t,y}(E\ge a)\le
\min\{1,e^{-ta+c_Fd}\}.}
\tag{12}
$$

The product in (11) is stronger and can be kept if actual frequency information is available. The entire estimate is in the unpenalized quadratic Gibbs law; no quasifree assertion is made about the penalized state.

## Positive free-energy barrier

If $b_0(y)\ge0$, then $B\ge b_0$ pointwise, hence

$$
q_\kappa(t;y)\le e^{-t\kappa b_+(y)^2},\qquad
v_\kappa(t;y)\ge\kappa b_+(y)^2.
\tag{13}
$$

Suppose instead that $b_-(y)\ge a>0$. Split the thermal trace into $E<a-\delta$ and its complement, where $0<\delta<a$. On the first part $|B|\ge\delta$, while on the second part the penalty is at most one. Thus

$$
\boxed{\quad
q_\kappa(t;y)\le
e^{-t\kappa\delta^2}
+\mathbb P_{t,y}(E\ge a-\delta)
\le e^{-t\kappa\delta^2}+e^{-t(a-\delta)+c_Fd}.
\quad}
\tag{14}
$$

At $t=\tau d$, assume $a>c_F/\tau$ and $\kappa>0$. The two exponents match at

$$
\delta_*=
\frac{\sqrt{1+4\kappa(a-c_F/\tau)}-1}{2\kappa},
\qquad
r_{\tau,\kappa}(a)=\tau\kappa\delta_*^2
=\frac\tau{4\kappa}
\left(\sqrt{1+4\kappa(a-c_F/\tau)}-1\right)^2.
\tag{15}
$$

The defining equation is $\kappa\delta_*^2+\delta_*=a-c_F/\tau$, so $0<\delta_*<a$. Equations (7) and (14) imply

$$
\boxed{\quad
q_\kappa(\tau d;y)\le2e^{-d r_{\tau,\kappa}(a)},\qquad
v_\kappa(\tau d;y)
\ge\left[\frac{r_{\tau,\kappa}(a)}\tau
-\frac{\log2}{\tau d}\right]_+,
\quad b_-(y)\ge a.
\quad}
\tag{16}
$$

Set $r_{\tau,\kappa}(a)=0$ for $0\le a\le c_F/\tau$. A pointwise version of the complete barrier is

$$
\boxed{\quad
v_\kappa(\tau d;y)\ge
\kappa b_+(y)^2+
\frac1\tau\left[r_{\tau,\kappa}(b_-(y))-\frac{\log2}{d}\right]_+.
\quad}
\tag{17}
$$

The two summands have disjoint positive and negative offset supports. They are inside the true scalar spatial heat in (8); an expectation of this field in the source has not been substituted for a heat-trace bound.

For fixed $\tau$ and $a>c_F/\tau$, one has $r_{\tau,\kappa}(a)\uparrow\tau a-c_F$ as $\kappa\to\infty$. One may choose a large fixed $\kappa$ to approach that rate, but its order-one source debit (5) grows at the same time. Optimizing (11) before the split can improve (14)–(17); the present explicit rate uses only the universal half-temperature bound.

## Actual branch and full source

The existing balance estimate already gives

$$
\|b_+\psi\|^2+\|(E-b_-)\psi\|^2\le\|B\psi\|^2.
\tag{18}
$$

Thus the positive-offset region has small actual mass, and on negative offset the actual excitation follows $b_-$. The penalty construction uses this balance without projecting that source onto a changing fermion subspace.

On the existing radius-two branch, the independently derived actual scalar observation satisfies

$$
\|[e_*(Z)-b_-]_+\psi_N\|\longrightarrow0.
\tag{19}
$$

Consequently, for $z<z_*$ and $0<a<e_*(z)$,

$$
\|\mathbf1_{\{Z\le z,\ b_-\le a\}}\psi_N\|\longrightarrow0.
\tag{20}
$$

Any nonvanishing mass with $Z\le z$ must therefore enter the negative-offset barrier (16) for fixed $\tau>c_F/a$. Smooth scalar buffered observations in $Z,b_-$ have their accepted native product-rule bound, and commute with $B$. If such an observation is normalized, both its energy and $B^2$ estimate must be divided by its actual retained mass. No positive lower bound on that mass is inferred from (20); the high-anisotropy and near-offset branches remain.

For clarity, the original-source entropy statement is also operator-valued. Let a finite-dimensional input space $V$ have an actual row $G$ into the boson–fermion factor and its full environment, with

$$
gI_V\le G^*G\le I_V,\qquad
G^*\mathscr HG\le\mathsf e I_V,\qquad
G^*B^2G\le\mathsf b^2 I_V.
\tag{21}
$$

Normalize the complete covariance $\rho=GG^*/\operatorname{Tr}(G^*G)$. Its entropy is at least $\log(g\dim V)$, its energy at most $\mathsf e/g$, and its balance moment at most $\mathsf b^2/g$. Equation (4) therefore gives

$$
\boxed{\quad
\log\dim V\le S(\rho_{\mathcal R})-\log g
+\log Z_\kappa(t)
+\frac t g(\mathsf e+\kappa\mathsf b^2).
\quad}
\tag{22}
$$

The scalar upper reference (8) may replace $Z_\kappa$ if useful. The sibling, continuous label, and spectator correlations remain in the actual environment marginal. As in the earlier finite rank-type Gibbs embedding, a finite auxiliary mixture can accommodate different child ranks; fallback stays in the environment. Equation (21), especially its balance bound, must be proved for each component to which this new reference is applied. The earlier arbitrary charged-child low-energy estimate alone does not prove it.

A sufficient norm-closeness estimate for the heated source follows from nonnegativity:

$$
\left\|(I-e^{-t\mathscr H_\kappa/2})G\right\|^2
\le\frac t2(\mathsf e+\kappa\mathsf b^2).
\tag{23}
$$

If $\mathsf b^2\le C_B/d$ and $t=\tau d$, the penalty contribution in this norm-closeness estimate is $\tau\kappa C_B/2$, not a vanishing error. It is nevertheless unnecessary to require closeness to the identity. The [penalized wave bridge](core-penalized-source-wave-bridge.md) uses scalar spectral Jensen to retain Gram at least $g\exp[-t(\mathsf e+\kappa\mathsf b^2)/g]$, then compares the heated row directly with local penalized heat. Every fixed $\kappa$ retains a fixed positive factor, and $\kappa_N=o(d)$ retains $e^{-o(d)}$ under the displayed actual balance estimate. Full local heat, propagation, overlap and any depletion error still have to beat that retained scale.

## Remaining estimate

The new reference incorporates an actual matrix balance constraint and retains joint supersymmetric dynamics. It is not the unconditioned bosonic reference whose $d\log L$ cost was proved unavoidable. The observable penalty has an order-one source cost and an extensive finite-Fock normalization effect on the negative-offset region, with all central and soft slots retained.

A spectral conclusion still requires control of the genuine $Z_\kappa$ or its corrected scalar upper heat in (8), together with the near-offset region, actual branch capture, and environment/fallback entropy. The pointwise barrier in (17) is not itself such a global heat estimate. If $\rho$ is a pure native packet with no environment, (4) would exclude it once $\log Z_\kappa(\tau d)$ were bounded above by a negative order-$d$ quantity while $e=o(1)$ and $b^2=O(d^{-1})$. That missing estimate remains the concrete target. The increasing-rank finite-mass point-spectrum problem remains unresolved.
