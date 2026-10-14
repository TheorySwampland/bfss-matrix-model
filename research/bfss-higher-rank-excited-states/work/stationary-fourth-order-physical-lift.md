# Stationary fourth-order physical lift

Date: 2026-10-14. Batch: 044. Status: an actual local stationary source and detector construction and a quantitative lifting lemma for a retained transfer estimate. The retained secondary-crossing estimate is an input to this lemma, not proved here. The unit [ENTRY](../ENTRY.md) was read in full. No old coefficient certificate was rerun.

## Fixed regular handoff

The fourth-order construction starts at a fixed regular section before the secondary crossing and ends at a fixed regular section after it. Both sections and the intervening tube are independent of $h$, with all root lengths bounded below and a common positive normal-velocity margin. The full neutral occupation-four cluster, every decoration and the Cartan Clifford factor remain retained. The prescribed fixed ordinary type, physical sign, and Weyl action are included in the equivariant body coefficient.

This construction is not applied uniformly down to the earlier contact sphere $r=\rho=h^{5/16}$. First transport the isolated $D=(2,2,0)$ coefficient from that sphere to the fixed incoming section using the existing actual scalar and complete within-$D$ transport. Keep that transport in the leading coefficient. If its correction from an angular $h^2/r^2$ term is estimated by $h/\rho=h^{11/16}$, that is a separate first-leg estimate; it is not part of the uniform regular-tube constants below.

At the fixed handoff write the isolated coefficient as

$$
a_h=h^{4/3}a_{0,h}+e_h,
\qquad \|a_{0,h}\|\le C,\qquad \|e_h\|\le Ch^{11/8}.
\tag{1}
$$

An exact unitary within-$D$ transport preserves the displayed error norm. Every comparison used instead must supply its own error. Equation (1) does not identify the entire old physical state, with all its complementary and other retained components, with this isolated new preparation.

## Uniform source graph

Use fixed compact input phase filters inside the common propagating window. Their larger supports contain every retained branch-switched path on the short slab. After such a filter, every fixed semiclassical slow derivative is bounded from boundary $L^2$, uniformly in $h$. Fixed finite oscillator input also has all required fast moments. Consequently the finite collection of source graphs needed for fourth-order Taylor and Weyl remainders is bounded by the input Hilbert norm.

An exact finite-rank source realization is supplied by the spectral projector in [incoming coefficient normalization](incoming-coefficient-schur-normalization.md#hilbert-source); its rank may grow with $h^{-1}$. Alternatively all statements below can be read after the fixed bounded input filter. The whole error in (1) must pass through that filter, or its complementary part must be bounded separately by the reverse detector estimate. Spatial support of the odd profile $g_\varepsilon(C)$ alone is not a phase-localization estimate for an arbitrary inherited $L^2$ error.

The source graph estimates require finitely many symbol derivatives, uniformly on the fixed phase set. They do not introduce a dimension-dependent power of $h$: a compact-momentum operator-valued symbol has kernel bound $C_Nh^{-d}\langle(y-z)/h\rangle^{-N}$ for $N>d$, so the Schur bound is uniform. No numerical minimum for the construction's derivative count is needed here.

## Physical reconstruction

Use the complete fourth-order regular-band recursion of [higher-pair local comparison](higher-pair-local-comparison.md#interior-reconstruction), in its fixed off-energy-only retained convention. Let $J_4$ be the actual compact fast reconstruction and $B_4$ a Hermitian finite retained realization. On the filtered class,

$$
\|[(\mathbb H_h-E)J_4-J_4(B_4-E)]f\|
\le Ch^5\|f\|_{\mathcal G_4}.
\tag{2}
$$

This is an operator defect against the physical Hamiltonian, with actual smooth compact fast output; it is not a comparison with an unfiltered harmonic complement. The exact-local correction later uses the larger finite band and its actual coercive high-fast Dirichlet complement from [the local Schur construction](local-stationary-schur-correction.md).

The stationary positive-root construction is performed to order four. In normal half-density coordinates the principal pencil is

$$
p_0=\tfrac12\sigma^2+K_0-E,
\qquad r=[2(E-K_0)]^{1/2}\ge\nu_0I.
\tag{3}
$$

Seek $p=E_+\#(\sigma-A_+)+O(h^5)$. If $R_j$ is the remaining coefficient at order $h^j$, normal right evaluation gives the Sylvester equation

$$
r a_j+a_jr=-2R_j^R(r),\qquad
a_j=-2\int_0^\infty e^{-tr}R_j^R(r)e^{-tr}\,dt,
\quad j=1,\ldots,4.
\tag{4}
$$

Only sums of positive roots are divided. No difference of retained occupation energies is inverted at a crossing. Complete tangential Weyl, normal-ordering, density and internal-connection terms remain in $R_j$.

Flux normalization and a Hermitian extension give a genuine finite tangential evolution $U_h(s,t)$ for the chosen positive branch. The finite-order factorization error remains $O(h^5)$; an all-order factorization of a chosen Hermitian extension of $B_4$ is also possible, without improving the physical order in (2).

## Both physical rows

The physical boundary column is the actual pair

$$
E_s a=\mathcal C_s[J_4K_s a],
\qquad
\mathcal C_su=(\gamma_su,\gamma_s\Pi_\nu u),
\tag{5}
$$

where $K_s$ is the same positive Poisson family anchored at section $s$. The conormal $\Pi_\nu$ is the one from the full physical Green formula. It includes the density, gauge and moving-frame terms and acts on all fast components. The unscaled physical Green row is obtained from the semiclassical conormal by its stated factor of $h/2$ and the momentum convention.

For a direct finite calculation, put $p_s=hD_s$ and write $J_4$ in normal-left order. On $p_su=A_+u$, define

$$
A^{[0]}=I,\qquad
A^{[m+1]}=A^{[m]}\#_\perp A_+-ih\partial_sA^{[m]}.
\tag{6}
$$

If $J_4=\sum_mJ_m p_s^m$ to the required order, its value row is $Z_4=\sum_mJ_m\#_\perp A^{[m]}$. Applying the actual conormal gives its second row. In a normal-quadratic form that row contains

$$
W_4=a_h\bigl(Z_4\#_\perp A_+-ih\partial_sZ_4\bigr)+b_hZ_4,
\tag{7}
$$

with all coefficients understood as the actual physical operators on the finite-source fast graph. Equations (6)--(7) specify the derivative terms that would be lost by setting the second row equal to a scalar times the first. Both rows are uniformly bounded on the filtered source class.

## Retained endpoint convention

At the fixed end sections use the canonical off-group preparation through order three,

$$
W_\pm=\exp(h^2S_{2,\pm}+h^3S_{3,\pm}),
\tag{8}
$$

with smooth extension in endpoint collars where the corresponding group gaps are bounded below. Gaps inside each retained group remain uninverted. The order-three generator includes the divided direct coefficient from [the resonance-surface calculation](stationary-equilateral-transfer-bound.md#resonance-cancellation), its Weyl terms and its full internal transport.

The physical lift is obtained from the complete product $J_4W_\pm$, with its positive-root reduction, rather than appending $W_\pm$ to a scalar endpoint amplitude. In particular,

$$
-ih\partial_sW_\pm
=-ih^3\partial_sS_{2,\pm}
-ih^4\partial_sS_{3,\pm}+O(h^5),
\tag{9}
$$

and the $\tfrac12h^4S_2^2$ term of the exponential is retained. At leading order the induced positive-flux off-block entry of $S_2$ has the factor $(r_j+r_k)/(2\sqrt{r_jr_k})$. Thus the time-frame matrix alone is not its Cauchy flux transformation. The retained transfer law used below must be in precisely this restored endpoint convention.

## Exact local field

Let $\mathcal P_{4,h}$ denote the resulting actual physical Poisson jet on the fixed slab. Equations (2)--(7) and the uniform source graph give

$$
\|\chi(\mathbb H_h-E)\mathcal P_{4,h}\|_{L^2\to L^2}\le Ch^5.
\tag{10}
$$

The cutoff $\chi$ equals one on the smaller neighborhood containing both chosen sections; its exterior source is kept outside that neighborhood. The actual local Schur right inverse gives

$$
\mathcal Z_h=\mathcal P_{4,h}
-\mathcal R_{E,h}\chi(\mathbb H_h-E)\mathcal P_{4,h},
\qquad (\mathbb H_h-E)\mathcal Z_h=0
\tag{11}
$$

there, with operator estimates

$$
\|\mathcal Z_h-\mathcal P_{4,h}\|_{L^2\to L^2}\le Ch^4,
\qquad
\|\mathcal C_\pm(\mathcal Z_h-\mathcal P_{4,h})\|
\le Ch^{7/2}.
\tag{12}
$$

The complete high-fast sector and both trace rows are included. This construction is linear in the actual input amplitude. It supplies exact local stationary fields with nearby full Cauchy pairs; it does not preserve a previously prescribed full pair exactly or impose an exterior outgoing condition.

## Physical source and detector

The canonical columns (5) avoid an unnecessary whole-cluster Gram change. Let $J$ denote the physical Green-pairing matrix and put

$$
G_s=E_s^*JE_s,\qquad \Gamma_s=G_s^{-1}E_s^*J.
\tag{13}
$$

On the common positive phase family, $G_s$ is uniformly positive and $\Gamma_sE_s=I$. Bounded positive extensions outside the working phase set can define these operators globally; their differences on the nested filtered family are $O(h^N)$ for any prescribed $N$ and are retained below the order in (10). Since both endpoint columns use the same anchored Poisson family,

$$
\mathcal C_+[J_4K_-]=E_+U_h
\tag{14}
$$

on that family, modulo those arbitrarily small localization terms. Equation (14) includes both rows, not only the retained value.

Let $i_D$ include the full $D$ coefficient source and let $V_{P,h}$ embed the chosen normalized outgoing detector packet and its entire fixed-type multiplet into the retained $P004$ coefficient. Define

$$
Q_D=i_D^*G_-i_D,\qquad
Q_P=V_{P,h}^*G_+^{-1}V_{P,h},
\tag{15}
$$

$$
S_D=E_-i_DQ_D^{-1/2},\qquad
D_P=E_+G_+^{-1}V_{P,h}Q_P^{-1/2}.
\tag{16}
$$

Both columns have exactly unit Green Gram in their respective source or detector spaces. The detector is the full Green dual; its value row alone is not the detector. Crucially, these normalizations act only inside the selected $D$ source and detector spaces. They do not mix in a new incoming occupation via whole-cluster Gram conjugation.

Their jet amplitude is exactly

$$
D_P^*J E_+U_hi_DQ_D^{-1/2}
=Q_P^{-1/2}V_{P,h}^*U_hi_DQ_D^{-1/2}.
\tag{17}
$$

The principal root-flux convention gives $Q_D,Q_P=I+O(h)$. Such blockwise factors multiply the selected row; they do not add a bare off-occupation endpoint amplitude.

Construct the corresponding forward source and backward detector jets and correct each by (11). Their full anchor columns differ from (16) by $O(h^{7/2})$. Their separate exact physical Green Grams are $I+O(h^{7/2})$, so separate inverse-square-root normalizations define exact local stationary, unit-flux source and detector families with the same error. The resulting physical amplitude operator at the outgoing section obeys

$$
\boxed{
\mathscr T_h^{\rm phys}
=Q_P^{-1/2}V_{P,h}^*U_hi_DQ_D^{-1/2}
+O_{L^2\to L^2}(h^{7/2}).
}
\tag{18}
$$

This comparison is obtained at the same section and requires no assertion that the local correction defines a globally unitary scattering map. If Green reciprocity is used to move the pairing to the incoming section, its lateral-boundary contribution must also be included.

If exact normalization of a specified reference coefficient is wanted instead, its anchor map is $I+O(h^{7/2})$ and has the Neumann inverse on the actual bounded source Hilbert space. It still leaves the complete perpendicular Cauchy defect of that order, as in [incoming coefficient normalization](incoming-coefficient-schur-normalization.md#remaining-column). Exact coefficient normalization and exact unit-flux normalization are distinct choices unless the reference Gram already agrees; the displayed near-identity conversion is retained.

## Conditional transfer gain

Assume the actual retained positive-root analysis, in the endpoint convention above, proves

$$
V_{P,h}^*U_hi_D=h^3\mathscr L_h+O(h^{7/2}),
\qquad \|\mathscr L_h\|\le C,
\tag{19}
$$

or proves the corresponding bounded reverse-detector row. Then (18) preserves that $O(h^3)$ bound and its leading coefficient. Applied linearly to the small isolated source (1), it gives

$$
\boxed{
\mathscr T_h^{\rm phys}a_h
=h^{13/3}\mathscr L_h a_{0,h}
+O(h^{35/8})+O(h^{29/6}).
}
\tag{20}
$$

The old $D$ error supplies $h^{3+11/8}=h^{35/8}$. Each order-four physical source or detector correction costs $h^{7/2}\|a_h\|=h^{29/6}$. If the retained remainder is only $o(h^3)$, replace its part of the latter error by $o(h^{13/3})$; the $h^{35/8}$ estimate for the old error remains valid.

The small factor $\|a_h\|=O(h^{4/3})$ is essential. An unsuppressed correction of size $h^{7/2}$ to a unit-sized full background would be larger than the desired $h^{13/3}$ signal. Equation (20) applies to the isolated $D$ preparation, or to a full source only after its other background pairings have been controlled separately.

## Remaining scope

This note establishes the physical lifting step (18), conditional on the retained transfer estimate and the stated phase localization at a fixed regular handoff. It does not prove that off-zero initial $C$ support separates the two actual crossings. That geometry must include the rotating zero-angular-momentum body axis and the true force; it is addressed separately. No separated-switch Fourier integral theorem is assumed here.

Nonvanishing of the two-transfer tensor, the retained reverse-detector estimate, and its contraction with the transported leading coefficient are separate inputs to (20). Even after those inputs are supplied, the conclusion is a local stationary amplitude for the defined isolated source and detector. It is not a continuation of the entire old full Cauchy pair, a global radiation map, or a point-spectrum result.
