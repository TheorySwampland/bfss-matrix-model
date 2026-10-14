# Incoming coefficient Schur normalization

Date: 2026-10-14. Batch: 043. Status: an exact local coefficient-normalization theorem on a growing Hilbert source space, with an explicit remaining full-Cauchy defect. Exact preservation of the original full physical pair is not established. The unit [ENTRY](../ENTRY.md) was read in full. This is a new boundary construction from [the exact local correction](local-stationary-schur-correction.md), rather than an audit of that construction.

## Result

The order-two physical Poisson jet can be corrected to an exact local stationary solution and then normalized so that its specified, bounded incoming coefficient is exactly the original datum. The operator inverse used for this normalization is a genuine norm-convergent Neumann inverse on an exact Hilbert subspace, whose dimension is allowed to grow with $h^{-1}$. It is not inferred from estimates for one fixed packet.

The result retains the complete physical value and conormal rows, including all fast components. It does not make their remaining components equal to the original jet. If $S_h$ is the original full Cauchy column and $\Gamma_hS_h=I$, the normalized exact column has the form

$$
\boxed{
\mathcal C_-\widehat{\mathcal P}_h=S_h+\mathcal E_h,
\qquad \Gamma_h\mathcal E_h=0,
\qquad \|\mathcal E_h\|\le Ch^{3/2}.
}
\tag{1}
$$

The defect $\mathcal E_h$ is explicit below. It includes unmeasured retained modes, the opposite normal sign when only one sign is normalized, and the full high-fast sector. Two-sign normalization can fix both selected retained coefficients exactly; the high-fast and out-of-window pair still remains.

This distinction cannot be removed using the $O(h^3)$ residual bound alone. [The Cauchy-pair obstruction](stationary-cauchy-pair-obstruction.md) gives a rank-one closed-channel counterexample and an actual boundary compatibility functional. In the literal full-trace interpretation that includes an open zero annulus from the compact fast cutoff, elliptic Cauchy uniqueness can rule out exact same-pair matching altogether. When matching is restricted to the cutoff-one interior, the specific BFSS compatibility defect remains undetermined.

## Hilbert source

Work on an incoming tangential coordinate chart in the common propagating window of [the physical Poisson construction](stationary-contact-poisson-map.md#physical-statement). The source fiber contains every decoration and Cartan Clifford factor in the chosen contact cluster. The larger finite band used by the exact correction and its entire high-fast complement are retained in the target. The fixed ordinary type and physical sign are imposed by the body-chart equivariance, as in the local correction.

Choose nested compact phase boxes whose outer member remains in that common window and contains the short characteristic segments of every retained source branch. A concrete exact source projector can be constructed on the actual boundary Hilbert space. In a flat tangential chart, choose smooth real cutoffs $0\le\chi_x,\chi_\xi\le1$ and put

$$
B_h=\chi_x\chi_\xi(hD_y)\chi_x,
\qquad T_h=B_h^*B_h,
\qquad \Pi_h=\mathbf1_{[c,1]}(T_h),\quad 0<c<1,
\qquad \mathscr B_h=\operatorname{Ran}\Pi_h.
\tag{2}
$$

The phase support of $B_h$ lies in the outer safe box. In a nontrivial coefficient bundle use a properly supported bundle operator with the same compact phase support. The cutoffs and fiber actions can be chosen invariant under the compact body stabilizer and the compatible finite sign action; then $T_h$ and its spectral projection preserve the exact equivariant subspace. No projection onto a single polarization is made.

For each fixed $h$, $T_h$ is a positive compact contraction, so $\Pi_h$ is an exact finite-rank orthogonal projection. Its rank need not stay bounded. It is not used as a smooth pseudodifferential symbol or differentiated in $h$. For $a\in\mathscr B_h$,

$$
a=T_h(T_h|_{\mathscr B_h})^{-1}a,
\qquad \|(T_h|_{\mathscr B_h})^{-1}\|\le c^{-1}.
\tag{3}
$$

Every fixed semiclassical derivative of $T_h$ is bounded on $L^2$ uniformly in $h$. Thus, for every fixed $N$,

$$
\|a\|_{H_h^N}\le C_N\|a\|,
\qquad
\|(1-\operatorname{Op}_h\chi_{\rm out})a\|_{H_h^N}
\le C_{N,K}h^K\|a\|
\quad\text{for every fixed }K,
\tag{4}
$$

where $\chi_{\rm out}=1$ on a neighborhood of the phase support in (2). These are uniform operator estimates over the entire unit ball of $\mathscr B_h$. They contain no factor depending on its rank. Moreover the elements of $\mathscr B_h$ are supported in the compact spatial support of $\chi_x$, since (3) places them in the range of $T_h$.

For inputs microlocalized in an inner region where $T_h=I+O(h^\infty)$, the spectral inequality

$$
\|(I-\Pi_h)a\|\le(1-c)^{-1}\|(I-T_h)a\|
\tag{5}
$$

shows that this exact source space captures those inputs to arbitrary algebraic accuracy. Formula (5) is not exact equality of the original unprojected datum with its projection; that distinction is preserved below.

## Uniform jet estimate

Let $\mathcal P_h$ be the original physical order-two Poisson jet, including its endpoint inverse-gap unitary, density and conormal convention, and fast reconstruction. Its source graph in [the physical construction](stationary-contact-poisson-map.md#physical-statement) is a fixed finite collection of semiclassical derivatives and fast polynomial moments.

Estimate (4) bounds every required tangential derivative on $\mathscr B_h$. The Hermitian extended one-way generator gives a uniformly bounded short-time evolution. Nested semiclassical commutators propagate the required graph estimates and the exterior $O(h^\infty)$ bounds throughout the fixed small slab. The phase box contains all branch-switched paths, so this statement does not require separated retained eigenlines. The fast input has a fixed finite occupation range, with bounded moments of every fixed order. Consequently the existing physical Taylor and Weyl remainder becomes the actual operator estimate

$$
\|F_h\|_{\mathscr B_h\to L^2}\le Ch^3,
\qquad
F_h=\chi(\mathbb H_h-E)\mathcal P_h,
\tag{6}
$$

where $\chi=1$ on the smaller incoming and outgoing neighborhood. Its differentiated outer source is kept outside that neighborhood. Uniformity comes from (3)--(4), rather than from checking individual prepared profiles.

Apply the actual local Schur correction, with its complete Dirichlet high-fast inverse, to obtain

$$
\mathcal P_h^{\rm loc}=\mathcal P_h-\mathcal R_{E,h}F_h,
\qquad
(\mathbb H_h-E)\mathcal P_h^{\rm loc}=0
\quad\text{on the smaller physical neighborhood}.
\tag{7}
$$

The input and output sections lie inside that neighborhood with the buffers required by the local trace estimate. In the complete scaled physical pair convention $\mathcal C_-u=(\gamma u,\gamma\Pi_\nu u)$,

$$
\begin{aligned}
\|\mathcal P_h^{\rm loc}-\mathcal P_h\|_{\mathscr B_h\to L^2}&\le Ch^2,\\
\|\Delta_h\|_{\mathscr B_h\to\mathscr Y_h}&\le Ch^{3/2},\qquad
\Delta_h=\mathcal C_-(\mathcal P_h^{\rm loc}-\mathcal P_h).
\end{aligned}
\tag{8}
$$

Here $\mathscr Y_h$ is the Hilbert space of both interior physical trace rows with all fast components. On moving spheres the complete trace convention includes the actual density, and the estimate uses the $h$-width annulus with $h/\rho\to0$. This is the conservative complete trace estimate; the sharper auxiliary nonglancing estimate is unnecessary.

## Exact coefficient

Write $S_h=\mathcal C_-\mathcal P_h|_{\mathscr B_h}$. Its physical positive-flux Gram is uniformly positive on the chosen source space. Let $J_h$ denote the bounded Green-pairing matrix in the exact density and conormal convention, and define

$$
G_h=S_h^*J_hS_h,
\qquad
\Gamma_h=G_h^{-1}S_h^*J_h:\mathscr Y_h\longrightarrow\mathscr B_h.
\tag{9}
$$

The original endpoint convention remains in $S_h$. No replacement of its two physical rows by scalar multiples is made. The bounds $G_h\ge c_0I$, $\|S_h\|\le C$ imply $\|\Gamma_h\|\le C$ and the exact identity $\Gamma_hS_h=I$. This is the reference flux coefficient on the chosen source space. An ordinary Euclidean least-squares left inverse would also prove the algebraic theorem, but need not be the positive flux coordinate: even the principal positive and negative scalar columns are generally not Euclidean-orthogonal.

Put

$$
A_h=\Gamma_h\mathcal C_-\mathcal P_h^{\rm loc}
=I+\Gamma_h\Delta_h.
\tag{10}
$$

Equations (8)--(9) prove $\|A_h-I\|\le Ch^{3/2}$ in the actual operator norm of $\mathscr B_h$. Therefore

$$
A_h^{-1}=\sum_{n\ge0}(-\Gamma_h\Delta_h)^n,
\qquad
\widehat{\mathcal P}_h=\mathcal P_h^{\rm loc}A_h^{-1}
\tag{11}
$$

are genuine bounded operators. The corrected map obeys both

$$
(\mathbb H_h-E)\widehat{\mathcal P}_h=0,
\qquad
\Gamma_h\mathcal C_-\widehat{\mathcal P}_h=I_{\mathscr B_h}
\tag{12}
$$

exactly. Neither the exact Schur term nor a microlocal cutoff is assumed to preserve a source class under its own iteration. The Schur inverse already converged on its full form space; only the bounded boundary operator (10) is inverted on $\mathscr B_h$.

## Remaining column

The complete trace identity is

$$
\boxed{
\begin{aligned}
\mathcal E_h
&=(I-S_h\Gamma_h)\mathcal C_-\mathcal P_h^{\rm loc}A_h^{-1}\\
&=(I-S_h\Gamma_h)\Delta_hA_h^{-1},\\
\mathcal C_-\widehat{\mathcal P}_h&=S_h+\mathcal E_h.
\end{aligned}
}
\tag{13}
$$

This proves (1). The projection $S_h\Gamma_h$ is a bounded projection for the Green pairing; it is not a projection onto all physical Cauchy data. Exact preservation of the full prescribed column is equivalent to $\mathcal E_h=0$, which is an additional range identity not implied by the estimates.

If an independently specified raw incoming extraction $\Gamma_+$ has values in the full tangential $L^2$ space, an inverse of $\Pi_h\Gamma_+\mathcal C_-\mathcal P_h^{\rm loc}$ only fixes that compressed coefficient. The remaining quantity

$$
(I-\Pi_h)\Gamma_+\mathcal C_-\mathcal P_h^{\rm loc}
\bigl(\Pi_h\Gamma_+\mathcal C_-\mathcal P_h^{\rm loc}\bigr)^{-1}
\tag{14}
$$

does not vanish merely because its norm is $O(h^{3/2})$. Any reference normalization in this formula must be restored exactly before identifying its compressed leading term with $I$.

There is an exact raw-coordinate interpretation on a nearby input space: the range of $\Gamma_+\mathcal C_-\mathcal P_h^{\rm loc}$ is a graph over $\mathscr B_h$ with graph operator of size $O(h^{3/2})$, once the compressed reference is normalized. Inverting onto that range gives exact raw matching there. It changes the admissible input space, so it does not preserve an originally prescribed $a\in\mathscr B_h$ as a vector of the full raw boundary space.

## Two-sign extension

Construct the positive and negative root Poisson jets on $\mathscr B_h\oplus\mathscr B_h$ using the same common propagating window and the complete physical reconstruction. Their principal value/conormal columns are

$$
S_{\pm,0}=\binom{r^{-1/2}}{\pm r^{1/2}},
\qquad r\ge\nu_0>0.
\tag{15}
$$

The joint Gram for the Green pairing is uniformly invertible, with principal signs $(+,-)$. The same proof with $S_h=(S_{+,h},S_{-,h})$ and the inverse of that Gram gives an exact two-coordinate normalization. Input $(a,0)$ then fixes the selected positive coefficient and makes the selected negative coefficient exactly zero. It still leaves (13) in the complementary physical trace directions, including the full high-fast pair and raw coefficients outside $\Pi_h$.

Thus even normalization of both selected signs is weaker than equality of the entire physical value and conormal rows.

## Actual boundary graph

The exact normalized range is the graph

$$
\widehat S_h=S_h+\mathcal E_h,
\qquad \Gamma_h\widehat S_h=I.
\tag{16}
$$

It consists of Cauchy data of actual local solutions selected by this construction. Declaring (16) to be the incoming boundary convention is consistent and quantitatively close to the original convention. It is not equivalent to prescribing $S_ha$ exactly. Nor does this local range by itself supply the distinguished exterior outgoing or polynomially admissible Calderón graph; those require the corresponding boundary realization.

The precise additional condition for an original full pair is that it belong to that actual admissible range. [The companion obstruction note](stationary-cauchy-pair-obstruction.md#boundary-compatibility) expresses the closed-channel condition through the actual Dirichlet-to-Neumann map. For a scalar closed channel $-h^2\partial_s^2/2+k^2/2$, it reads

$$
N+kD=\frac2h\int_0^\infty e^{-ks/h}r(s)\,ds.
\tag{17}
$$

The right side can be nonzero even when $\|r\|=O(h^3)$; it can force a pair change of order $h^{5/2}$. A growing exact solution can realize the original pair, but its size may be $h^3e^{k\rho/h}$ on a slab of length $\rho\gg h$. This is already a rank-one obstruction, independent of the Hilbert-space cutoff issue.

## Actual high-fast interface

[The stationary Schur interface construction](stationary-schur-interface-source.md) supplies an actual complementary boundary graph, beyond the scalar illustration (17). Split the tube at the incoming section. Let $R_D^\pm$ be the complementary Dirichlet inverses on the two sides, $K_\pm$ their Poisson maps, and $M_\pm$ their Dirichlet-to-Neumann operators in the physical real Green-conormal convention. Put $M=M_-+M_+$ and $K=(K_-,K_+)^t$. On the actual trace quotient, the coercive complementary inverse has the exact gluing formula

$$
R_D=(R_D^-\oplus R_D^+)+K M^{-1}K^*.
\tag{18}
$$

For retained fields $u_\pm$, the actual mixed boundary functional is

$$
\Lambda_\pm u_\pm
=K_\pm^*C_{{\rm int},\pm}u_\pm+N_{C,\pm}u_\pm.
\tag{19}
$$

The second term is the mixed conormal from the differential form; it cannot be dropped by treating $C$ as multiplication. The source-free high-fast interface value is

$$
\boxed{
\phi=-M^{-1}(\Lambda_-u_-+\Lambda_+u_+).
}
\tag{20}
$$

Equivalently, the future high-fast Cauchy pair obeys the exact condition

$$
N_{D,+}w_++N_{C,+}u_++M_-\phi=-\Lambda_-u_-.
\tag{21}
$$

Here $N_D=(h^2/2)\partial_n^D$ in physical real Green normalization. The corresponding momentum row is $2N_D/(ih)$, and its full physical version includes the mixed term in (21).

If the desired original future pair prescribes high-fast value $\phi_0$ and full high-fast Green row $g_{Q,0}$, the exact surface forcing required to retain it is

$$
\boxed{
j_Q=g_{Q,0}+M_-\phi_0+\Lambda_-u_-.
}
\tag{22}
$$

Thus a homogeneous exact realization of that particular pair requires $j_Q=0$. The retained row simultaneously includes $N_Au+N_{C^*}w$ and must satisfy its own interface equation. Formula (22) is the concrete minimal boundary compatibility datum missing from coefficient normalization. It retains the actual nonlocal high-fast response and its mixed conormal, rather than replacing the complement by a freely assigned zero trace.

The interface return has an $O(h^2)$ form bound from the exact mixed estimate. Statements that its individual high trace is $O(h)$ or that a specific retained reflection is $O(h^2)$ require the fixed WKB principal class identified in the interface note; they are not unrestricted boundary-Hilbert estimates. Equations (18)--(22) do not evaluate $j_Q$ for the original complete physical jet or prove it zero.

## Robin alternative

A different route is to prescribe an actual incoming impedance coordinate on a bounded slow domain, leaving the high-fast Dirichlet boundary in place. In the flattened Green boundary measure, choose a scalar positive impedance $Z=qI$. Its boundary form is diagonal under the exact $P,Q$ decomposition; using a literal constant in a different surface measure requires the corresponding metric conversion. The slow form domain is $H^1$, while the fast boundary remains Dirichlet.

The high-fast gap survives on this domain because its proof uses the fast confinement and discards the horizontal nonnegative square. The complementary Robin inverse is therefore uniformly bounded from its form dual to its form domain, and the exact Robin Schur correction is still $O(h^2)$. At each fixed $h$, a dissipative Robin problem on the complete physical boundary can have an exact incoming identity by Fredholm theory and boundary uniqueness.

The missing quantitative assertion for that route is the retained estimate

$$
\|(A_h^{\rm Robin}-E)^{-1}\|_{\mathcal V_A^*\to\mathcal V_A}
\le Ch^{-1}.
\tag{23}
$$

The interior shifted-escape proof does not establish (23): its commutator acquires boundary terms. A proof must control those terms using the chosen geometry and impedance, or replace them by an explicit absorbing realization with a uniform estimate. If (23) is supplied, the exact Schur Neumann series contracts by $O(h)$, and a residual correction with homogeneous incoming impedance preserves that impedance coordinate exactly. It still does not preserve two independently prescribed physical rows. The original high-fast incoming amplitude must also be retained; setting it to zero changes the source.

## Scope

The new exact theorem is (12), with the explicit complete defect (13), on the uniformly bounded Hilbert source class (2). It preserves the local passage coefficient to the available precision because its full Cauchy change is $O(h^{3/2})$, smaller than $h^{4/3}$ and the $h^{11/8}$ remainder. It does not establish the root task's stronger exact same-full-input condition. The actual high-fast interface condition is now explicit in (22); its value on the original pair remains to be determined, together with the retained-row compatibility and a uniform boundary realization.
