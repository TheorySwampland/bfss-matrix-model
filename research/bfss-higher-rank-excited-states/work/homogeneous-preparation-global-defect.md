# Homogeneous preparation global defect

Date: 2026-10-16. Batch: 046. Status: an exact obstruction to determining global reach from the original coefficient and local asymptotic expansion. A new homogeneous preparation has exactly the original coefficient, differs from the selected batch-045 preparation by $O(h^\infty)$ in every fixed local graph and complete Cauchy norm, and has zero globally admissible reach. This does not evaluate reach for the particular preparation already selected in batch 045. The unit [ENTRY](../ENTRY.md) was read in full.

The construction uses actual homogeneous bounded-core Poisson fields, the full Dirichlet pole compatibility row, and the actual global scattering/eigenfield range. No freely chosen compact forcing column is used. Its purpose is to identify the additional datum required before the local $h^{13/3}$ observation can become a statement about a global homogeneous solution.

## Fixed-energy setting

Work at fixed $h>0$ and real nonthreshold energy in the range of [the actual global Cauchy handoff](stationary-global-cauchy-handoff.md). The physical sector is the original ordinary type $\Lambda=(6,6,6,0)$ and conjugation sign $-1$; the same argument applies to the allowed finite sums for which the established exterior construction has finitely many open channels. All closed and high-fast responses remain in that construction. The admissible exterior class excludes independently added growing closed solutions. No completeness assertion at a threshold is made here.

The original coefficient Hilbert space is exactly finite dimensional at each $h$. In [incoming coefficient normalization](incoming-coefficient-schur-normalization.md#hilbert-source),

$$
B_h=\chi_x\chi_\xi(hD)\chi_x,
\qquad T_h=B_h^*B_h,
\qquad \mathscr B_h=\operatorname{Ran}\mathbf1_{[c,1]}(T_h),
\qquad n_h=\dim\mathscr B_h<\infty.
\tag{1}
$$

Its dimension may grow as $h\downarrow0$. The reference extractor is the original current-Gram map

$$
\Gamma_{2,h}=G_{2,h}^{-1}S_{2,h}^*J_c:
\mathscr Y_-\longrightarrow\mathscr B_h.
\tag{2}
$$

In particular (2) imposes finitely many exact linear conditions at fixed $h$, even on complete physical Cauchy pairs. This argument does not replace it by an uncompressed raw coefficient extractor with infinite-dimensional target.

Let $U_h=\widehat{\mathcal P}_{5,h}$ be the particular exact family selected by [the connected construction](stationary-connected-source-realization.md). Retain its entire physical neighborhood containing the contact, both ordered transfer events, the original incoming trace and the detector. Then

$$
P_hU_h=0,
\qquad \Gamma_{2,h}\mathcal C_-U_h=I_{\mathscr B_h}.
\tag{3}
$$

Choose a closed smooth inner cut $\Gamma$ inside that neighborhood and an actual bounded core $\Omega_i$ containing the neighborhood, with outer boundary $\Sigma$. Both rows of $\mathcal C_\Gamma$ are retained. The cut encloses a nonempty open region where the local field is defined; equality there determines its germ throughout the connected local neighborhood. The original incoming and detector traces need not coincide with $\Gamma$. They remain inside $\Omega_i$ and are included separately in the norm estimates below.

Use a positive Hilbert norm on the full trace space $\mathscr Y_\Gamma$, for example $H^{1/2}(\Gamma)\oplus H^{-1/2}(\Gamma)$ with the actual conormal. This is not the indefinite current form.

## Actual global range

The global handoff constructs genuine homogeneous scattering columns $\Psi_{\rm sc}$ for every incoming open-channel amplitude and genuine eigenfields $\Psi_K$ from $K=\ker M$. At this fixed nonthreshold energy, every admissible global homogeneous field has the form

$$
\Psi_{\rm sc}\alpha+\Psi_K k,
\qquad (\alpha,k)\in\mathbb C^m\oplus K.
\tag{4}
$$

The complete trace column

$$
L_\Gamma=\mathcal C_\Gamma(\Psi_{\rm sc},\Psi_K)
\tag{5}
$$

is injective by elliptic Cauchy uniqueness, so its positive Gram is invertible. Define

$$
\mathscr G_h=\operatorname{Ran}L_\Gamma,
\qquad
\Pi_{\rm gl}=L_\Gamma(L_\Gamma^*L_\Gamma)^{-1}L_\Gamma^*.
\tag{6}
$$

Thus $\mathscr G_h$ is finite dimensional and is the actual globally admissible trace range. Every pole column and every inhomogeneous high-boundary response used to construct (4) is present in (5). The possible global eigenvalue is not excluded: its full space $K$ is included.

Set $S_h=\mathcal C_\Gamma U_h$. The exact remaining test for the published preparation is the finite positive matrix

$$
\boxed{D_{0,h}=S_h^*(I-\Pi_{\rm gl})S_h.}
\tag{7}
$$

For $a\in\mathscr B_h$, the local field $U_ha$ has an admissible global homogeneous extension if and only if $D_{0,h}a=0$. Indeed the quadratic form is $\|(I-\Pi_{\rm gl})S_ha\|^2$, and complete Cauchy uniqueness turns range membership into equality with the local field. Thus its exact reachable coefficient space is $\ker D_{0,h}$. No entry or nullity of this particular matrix is evaluated below.

## Homogeneous coefficient-null freedom

Let $Z_i=\ker P_{i,D}$ be the full bounded-core Dirichlet pole space. The established regular Poisson map and compatibility row obey

$$
\gamma_\Sigma P_i^{\rm reg}b=b,
\qquad
P_hP_i^{\rm reg}b=C_i b,
\qquad
\dim Z_i<\infty.
\tag{8}
$$

Here $C_ib$ is a vector in $Z_i$, identified with its interior pole field. Restrict smooth physical boundary data to

$$
\mathscr V_h=
\left\{b\in C^\infty_{\rm phys}(\Sigma):
C_ib=0,\quad
\Gamma_{2,h}\mathcal C_-P_i^{\rm reg}b=0
\right\}.
\tag{9}
$$

Both conditions are retained exactly. For every $b\in\mathscr V_h$, the field $w_b=P_i^{\rm reg}b$ is genuinely homogeneous on the whole core and has zero original coefficient. Taking its independent pole amplitude to be zero is a choice of field, not deletion of the pole equation $C_ib=0$.

The smooth boundary-data space in this fixed physical sector is infinite dimensional. The sector restriction leaves continuous shape variables on a regular part of the boundary; multiplying a nonzero admissible smooth section by arbitrarily many independent invariant scalar profiles in those variables preserves the sector and sign. The two maps in (9) have finite-dimensional targets $Z_i$ and $\mathscr B_h$. Hence $\mathscr V_h$ remains infinite dimensional.

The complete inner trace map on this space is injective:

$$
\mathscr V_h\ni b\longmapsto
\mathcal C_\Gamma P_i^{\rm reg}b.
\tag{10}
$$

A zero complete pair gives zero homogeneous field near $\Gamma$, and interior unique continuation gives zero throughout the connected core. Its outer boundary value is then $b=0$. This is actual elliptic uniqueness, without a quantitative continuation bound. Consequently the range in (10) is infinite dimensional.

## Exact zero reach construction

Introduce the finite-dimensional subspace and its orthogonal complement projection

$$
\mathscr F_h=\operatorname{Ran}S_h+\mathscr G_h,
\qquad Q_{F,h}=I-\Pi_{\mathscr F_h}.
\tag{11}
$$

The image of (10) modulo $\mathscr F_h$ remains infinite dimensional. Choose $n_h$ smooth data $b_1,\ldots,b_{n_h}\in\mathscr V_h$ whose projected traces under $Q_{F,h}$ are linearly independent. Let $W_h^0:\mathscr B_h\to C^\infty(\Omega_i)$ send an orthonormal coefficient basis to their actual Poisson fields. Its finite Gram

$$
H_h=(\mathcal C_\Gamma W_h^0)^*Q_{F,h}
\mathcal C_\Gamma W_h^0
\tag{12}
$$

is strictly positive by the selection. Set $W_h=W_h^0H_h^{-1/2}$ and $V_h=\mathcal C_\Gamma W_h$. Then

$$
P_hW_h=0,
\qquad \Gamma_{2,h}\mathcal C_-W_h=0,
\qquad V_h^*Q_{F,h}V_h=I_{\mathscr B_h}.
\tag{13}
$$

This establishes the required Gram positivity by construction inside the actual homogeneous core solution space. It is not an assumption about an unknown radiation Gram.

For any real $\varepsilon>0$, define a new exact local preparation

$$
U_{h,\varepsilon}=U_h+\varepsilon W_h,
\qquad S_{h,\varepsilon}=S_h+\varepsilon V_h.
\tag{14}
$$

It is homogeneous and has exactly the same reference coefficient as (3). Since $Q_{F,h}S_h=0$, $Q_{F,h}\Pi_{\rm gl}=0$, and $Q_{F,h}\le I-\Pi_{\rm gl}$, its full global defect Gram satisfies

$$
\begin{aligned}
D_{h,\varepsilon}
&=S_{h,\varepsilon}^*(I-\Pi_{\rm gl})S_{h,\varepsilon}\\
&\ge S_{h,\varepsilon}^*Q_{F,h}S_{h,\varepsilon}
=\varepsilon^2I_{\mathscr B_h}.
\end{aligned}
\tag{15}
$$

In particular,

$$
\boxed{
\ker D_{h,\varepsilon}=\{0\},
\qquad
\operatorname{Ran}S_{h,\varepsilon}\cap\mathscr G_h=\{0\}.
}
\tag{16}
$$

The new preparation has exactly zero globally admissible reach at this energy. This obstruction concerns its whole closed Cauchy trace, including every cap and both rows. It does not arise from extending one cap by zero, and the field remains exactly homogeneous on the original two-ended corridor. The original coefficient condition also makes $U_{h,\varepsilon}$ and $S_{h,\varepsilon}$ injective; for the latter, use Cauchy uniqueness back to the incoming trace.

## Preservation of every local order

The selection and normalization in (12) can have arbitrarily large costs as $h$ varies. No polynomial bound for them is needed to make the perturbation smaller than every local asymptotic order.

Choose an increasing countable list $\mathscr X_h^1,\mathscr X_h^2,\ldots$ of local graph norms sufficient to control each fixed physical Sobolev order, retained fast moment, complete incoming and outgoing Cauchy pair, the closed $\Gamma$ pair and the selected detector pairing. One may use a compact exhaustion of the original exact neighborhood for interior norms. All $W_h$ columns are smooth homogeneous core fields; each listed operator norm is finite at each fixed $h$. Put

$$
N(h)=\lceil h^{-1}\rceil,
\qquad
C_h=\max_{1\le j\le N(h)}
\|W_h\|_{\mathscr B_h\to\mathscr X_h^j},
\qquad
\varepsilon_h=\frac{e^{-1/h}}{1+C_h}>0.
\tag{17}
$$

For every fixed $j$ and every $N$, as $h\downarrow0$,

$$
\|U_{h,\varepsilon_h}-U_h\|_{
\mathscr B_h\to\mathscr X_h^j}
\le e^{-1/h}=O(h^N).
\tag{18}
$$

The estimate is in operator norm on the whole $\mathscr B_h$, so the growing source rank introduces no extra factor. No differentiability in $h$ is asserted or needed; the original exact source projector itself need not be differentiable in $h$.

The original source-supported $O(h^3)$ defect can therefore be left unchanged, and the new $O(h^\infty)$ complete pair can be absorbed into its already unrestricted $O(h^{9/2})$ remainder. For the normalized source and fixed physical detector of [the original observation](stationary-original-higher-pair-observation.md),

$$
\boxed{
\left\langle v_h,\mathcal C_+U_{h,\varepsilon_h}a_h\right\rangle_{\rm fl}
=h^{13/3}d_h+O(h^{35/8}),
\qquad d_h\ge d>0.
}
\tag{19}
$$

The same leading coefficient and every previously established finite-order local expansion are preserved. Nevertheless (16) holds at every allowed $h$. The positive lower bound in (15) is $\varepsilon_h^2$, which can be much smaller than any algebraic power; no uniform quantitative separation is claimed.

## Remaining global datum

Equations (15)--(19) prove that the original exact coefficient, exact local homogeneity, complete local asymptotic expansion, and the nonzero local higher-pair observation do not imply globally admissible homogeneous reach. All those properties coexist with a preparation whose exact global reach is zero. The obstruction is produced with homogeneous solutions of the actual core equation, rather than a compact-source identity.

This does not prove zero reach for the published batch-045 preparation $U_h$: changing its beyond-all-orders branch changes the exact global question. Its outstanding test remains (7). If $a\in\ker D_{0,h}$, then

$$
\binom{\alpha}{k}=L_\Gamma^\dagger S_ha,
\qquad
\operatorname{Out}(U_ha\text{ extended})=S_{\rm gl}\alpha.
\tag{20}
$$

The scattering matrix $S_{\rm gl}$ is unitary in the actual optical normalization. Thus nonzero radiation of a genuine homogeneous extension additionally requires $\alpha\ne0$. The case $\alpha=0$ is an actual eigenfield candidate, compatible with a nonzero local observation. Requiring a purely outgoing homogeneous extension gives this zero-radiation case by the optical identity.

The exact matrix (7), followed by the incoming component in (20), is the remaining global datum for the selected realization. Neither the new zero-reach preparation nor any of the local asymptotic information evaluates it. The original point-spectrum question remains open.
