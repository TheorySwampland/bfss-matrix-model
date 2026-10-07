# Unordered block charge heat comparison

A covariant word frame on the complete block-diagonal algebra gives an invariant orthonormal encoding of the unordered irreducible blocks. This encoding removes the labeling assumption from the anchored charge frame. Averaging over all largest blocks removes the anchor choice as well. The resulting exact isometry controls the original full adjoint kinetic form on a canonical normal tube, without a matrix norm cap or a global ordering of its blocks.

For a fixed number of blocks and a fixed positive inertia gap on the base commutant complement, the Dirichlet adjoint-multiplicity heat ratio against the original same-rank full-singlet partition function has logarithm at most \(C N^{3/2}\log N\). The three-block rounding theorem places an actual band with two small inertia eigenvalues inside such a tube. This does not yet cover the whole region where only the third inertia eigenvalue has a positive lower bound.

This source uses the complete [entry](../ENTRY.md), [problem](../input/problem.md), [three-block rounding and general tube theorem](three-block-inertia-rounding26.md), [anchored frame](anchored-block-charge-heat26.md), [one-weak-inertia construction](one-weak-inertia-heat25.md), and [polynomial child frame](polynomial-word-charge-heat25.md). The root derived the invariant label encoding and its global assembly. The anchored seed factorization and normal Hardy mechanism were developed jointly with the anchored-frame author. The existing geometric collaborator and its same focused reviewer checked the completed source, including all twenty-two displays, the exact label transitions, the full form domain, and the actual-band heat conclusion. Their [consolidated full-source review](unordered-block-charge-heat-review26.md) passes after the explicit relative-center derivative count and nonduplicating diagonal scalar channel were clarified. This records independent verification of shared development, not blind discovery.

## Statement

Fix \(k\ge2\), \(G,m>0\), and \(I=[\beta_-,\beta_+]\Subset(0,\infty)\). For \(N\ge k\), let \(\mathcal R_k\) be the set of tuples admitting \(k\) nonzero orthogonal commuting projectors with sum \(I_N\). Define

\[
\begin{aligned}
\Gamma_{k,G}&=\{B\in\mathcal R_k:\lambda_k(\mathcal I_B)>G\},\\
\mathcal U_{k,G}&=\{B+Y:B\in\Gamma_{k,G},\ Y\in N_B\Gamma_{k,G},\ \|Y\|<\sqrt G/100\}.
\end{aligned}
\tag{1}
\]

The general tube theorem proves that the normal representation in (1) is unique, smooth, and gauge equivariant. The base commutant is exactly \(\mathbb C^k\), with unordered minimal projectors \(P_i\) of ranks \(n_i\). The shape operator satisfies

\[
\|S_Y\|\le\theta:=0.84<1,\qquad
\rho^2:=\|Y\|^2<G/10^4,
\qquad \sum_i n_i=N.
\tag{2}
\]

Let \(H_{\rm adj}^{\mathcal U_{k,G}}\) be the original Dirichlet Hamiltonian on \([L^2(\mathcal U_{k,G})\otimes\mathcal F_N\otimes\mathcal M_N^0]^{SU(N)}\), and write \(Z_s\) for the original full-singlet partition function at the same rank and mass. There are finite constants depending only on \(k,G,m,I\) such that, for sufficiently large \(N\),

\[
\boxed{
\sup_{\beta\in I}
\log\frac{Z_{\rm adj}^{\mathcal U_{k,G}}(\beta)}{Z_s(\beta)}
\le C_{k,G,m,I}N^{3/2}\log N.
}
\tag{3}
\]

There is no extra adjoint dimension factor. All fermions and the original signed Yukawa interaction are retained. Empty sources use \(\log0=-\infty\).

## Invariant label frame

First impose \(\max_I\|B_I\|_{\rm op}<R\). Set

\[
\delta=\frac{\sin^2(1)G}{36R^2},\qquad
\tau=\frac1{4N^4},\qquad
L=1+\left\lceil\delta^{-1}\log(4N^4)\right\rceil.
\tag{4}
\]

On a nonempty cap, the full nineteen-letter lazy conjugation channel \(\Phi_B\) has fixed space \(\operatorname{Comm}(B)\), with conditional expectation

\[
\Pi_B(A)=\sum_{i=1}^k\frac{\operatorname{Tr}(P_iA)}{n_i}P_i,
\qquad
\|\Phi_B^L-\Pi_B\|_{2\to2}\le\tau,
\qquad
\|\Phi_B^{L-1}-\Pi_B\|_{2\to2}\le\tau.
\tag{5}
\]

Here each nonidentity letter is \(e^{\pm iB_I/R}\), with probability \(1/36\), and the identity has probability \(1/2\). The matrices include all child centers. Let \(U_w\) be a length-\(L\) word with probability \(a_w\), and define

\[
\begin{aligned}
\mathcal B e_w&=\sqrt{a_w}U_w,\qquad S=\mathcal B\mathcal B^*,\\
\mathcal D_B&=\bigoplus_i\operatorname{End}P_i,\qquad
S_\infty=\sum_i\frac1{n_i}P_{\operatorname{End}P_i},\\
\|S-S_\infty\|_{\rm op}&\le N\tau,
\qquad S\ge\frac1{2N}P_{\mathcal D_B}.
\end{aligned}
\tag{6}
\]

The Gram in (6) is the Choi matrix of \(\Phi_B^L\). It is supported on \(\mathcal D_B\), and the lower bound makes that support exact. Its inverse square root below is taken on this positive subspace and extended by zero elsewhere. Put

\[
W_{\rm d}=\mathcal B^*S^{-1/2},\qquad
f_i(B)=W_{\rm d}(B)\frac{P_i}{\sqrt{n_i}},\qquad
F_B e_i=f_i(B).
\tag{7}
\]

Then \(W_{\rm d}^*W_{\rm d}=P_{\mathcal D_B}\) and

\[
F_B^*F_B=I_{\mathbb C^k}.
\tag{8}
\]

The labels \(i\) in (7) are only local coordinates. If the projectors are relabeled, the columns \(f_i\) are relabeled by the same permutation. Under simultaneous gauge conjugation of the base and its projectors, every component of \(f_i\) is invariant: covariance of \(W_{\rm d}\) cancels conjugation of \(P_i\). Thus \(F_B\) encodes the local permutation fiber into a fixed scalar word-label space without choosing a global ordering.

For later use the operator row derivative satisfies

\[
\sum_H\|(D_HF_B)z\|^2
\le\frac{8NL^2}{R^2}\|z\|^2,
\qquad
D_{L_BK}F_B=0,
\qquad D_YF_B=0.
\tag{9}
\]

The first sum is over orthonormal block-diagonal base variations, including child centers and restricted to global trace zero. In those directions all \(P_i\), \(n_i\), and \(\Pi_B\) are fixed. The proof of the diagonal frame estimate in the one-weak-inertia source applies with any number of blocks: the raw row is at most \(L^2/R^2\), the squared Gram derivative sum is at most \(N^4L^2\tau^2/(9R^2)\), and the positive Gram eigenvalues lie between \(1/(2N)\) and \(3/(2\min_i n_i)\). Its inverse-root estimate therefore gives \(8NL^2/R^2\). Restriction to the normalized scalar vectors \(P_i/\sqrt{n_i}\) is an isometry and costs no factor \(k\). For the Gram derivative sum, choose an orthonormal block-diagonal basis separately in each tuple coordinate, including the relative center directions. There are at most \(9N^2\) such directions, and each obeys \(\|D_H\Phi_B\|_{2\to2}\le1/(9R)\). The derivative annihilates the fixed commutant and has output orthogonal to it, so every differentiated iterate still carries the factor \(L\tau\). Choi reshuffling costs at most \(N\), giving exactly the stated squared sum. Relative child centers can change the full cross-block channel and are included in this count. No monotonicity of squared operator norms under arbitrary basis changes is used. The other two identities in (9) follow from gauge invariance and independence of the normal variable.

The exact inverse tube metric and the three-term squared-norm inequality imply

\[
\sum_\alpha\|\partial_{x_\alpha}(F_B^{\otimes3})z\|^2
\le\frac{72NL^2}{R^2(1-\theta)^2}\|z\|^2.
\tag{10}
\]

This is a genuine operator row estimate and holds with arbitrary auxiliary fibers.

## Removing the anchor choice

On a local ordering let \(A=\{a:n_a=\max_i n_i\}\), and \(r=|A|\). Both are locally constant as rank data. For each \(a\in A\), use the anchored frame with that largest block as anchor. Its child frame for rank \(n\) is chosen once for that rank and cap, so equal-size children use the same word list and the same formulas. These are the center-subtracted child constructions of the anchored source. All child label spaces are padded into one fixed space of dimension \(K_0\).

Each anchored output can be organized by its source block pair \((i,j)\), anchor \(a\), a finite type flag, and word labels. A diagonal source block uses the child frame restricted to its traceless part, together with the single normalized scalar contraction \(\operatorname{Tr}(P_i\zeta)/\sqrt{n_i}\); the scalar is not counted twice. A cross block incident to the anchor uses one rectangular seed isometry and two child frames. A cross block between other children uses two such star frames and their normalized multiplication isometry. Thus a common remaining label space \(\mathbb C^{M_0}\) can be chosen with

\[
M_0\le128K_0^4,\qquad
\log K_0\le C_G\log P,
\qquad
P=100(4+N+2R+(2R)^{-1}+G+G^{-1}).
\tag{11}
\]

Let \(T^{(a)}_{ij}(B,Y)\) be the corresponding padded coefficient map on \(P_i\mathcal M_NP_j\). The labeled isometry into \((\mathbb C^k)^{\otimes3}\otimes\mathbb C^{M_0}\) is

\[
\mathcal W_{\rm lab}\zeta
=\frac1{\sqrt r}
\sum_{a\in A}\sum_{i,j=1}^k
e_i\otimes e_j\otimes e_a\otimes
T^{(a)}_{ij}(P_i\zeta P_j).
\tag{12}
\]

For each anchor the block source summands and output labels are orthogonal, and its complete frame is an isometry. The anchor summands in (12) are also orthogonal. Hence \(\mathcal W_{\rm lab}^*\mathcal W_{\rm lab}=I\) on the whole matrix space.

Define the final frame by

\[
\mathcal W=(F_B^{\otimes3}\otimes I_{M_0})\mathcal W_{\rm lab},
\qquad
\mathcal W^*\mathcal W=I,
\qquad
K=19^{3L}M_0.
\tag{13}
\]

Relabeling the blocks permutes all three slots of (12) and the columns of \(F_B\) in the compensating way. The sum defining (13) is consequently independent of that local ordering. Equal-size child frame consistency is essential here. Averaging over all largest blocks removes any choice at a tie. Internal block bases also cancel by covariance of the child frames and the matrix multiplication maps. Thus (13) is a single smooth gauge-covariant frame on the unordered tube away from the finitely many used star-zero subbundles. After restriction to \(\mathcal M_N^0\), every coefficient of a physical adjoint-multiplicity section is an original full singlet.

This construction uses one common target label space across all unordered rank types at fixed \(N,k,R\). The rank data are locally constant on the base, so no derivative or boundary term arises from their dependence. No extra sum over rank partitions or local charts is introduced.

## Complete capped form

The product derivative of (13), the two-term squared-norm inequality, and (10) give

\[
\sum_\alpha\|(\partial_\alpha\mathcal W)\zeta\|^2
\le2\sum_\alpha\|(\partial_\alpha\mathcal W_{\rm lab})\zeta\|^2
+\frac{144NL^2}{R^2(1-\theta)^2}\|\zeta\|^2.
\tag{14}
\]

The first row is the average of the anchored rows. Its inverse-radius terms involve only edges with a largest block as one endpoint. Each such edge has normal dimension \(16n_an_i\ge16N/k\). The weighted partial-normal Hardy inequality of the anchored source applies in the original tube Jacobian, including mixed normal directions. For a fixed anchor it gives a kinetic coefficient at most \(Ck/N\); averaging does not enlarge that uniform bound. Multiplying this row by two in (14) only changes the constant. The remaining Hardy allowance is bounded by \(C_{k,G}\|f\|^2\), since \(\rho^2<G/10^4\).

The regular anchored row is bounded by \(C_{k,G}N\log P\); the second row in (14) is at most \(C_GNL^2/R^2\). Consequently, for any \(e>0\) and compact equivariant tests in the capped tube away from all used star zeros,

\[
\begin{aligned}
T[\mathcal W f]
&\le(1+\alpha_N)T[f]
+C_{k,G}(1+e^{-1})
\left[1+\log P+\frac{L^2}{R^2}\right]\|f\|^2,\\
\alpha_N&=e+\frac{C_k}{N}(1+e^{-1}).
\end{aligned}
\tag{15}
\]

The kinetic coefficient remains the original \(1/(2N)\). Each used star-zero set has real codimension at least \(16\). In local normal coordinates, invariant cutoffs around the union of these finitely many sets have vanishing \(H^1\) error on compact supports. Such cutoffs can be chosen symmetrically over all maximal anchors. Thus the away-from-zero core is dense; these sets do not impose additional Dirichlet boundaries. The inequality extends by approximation, although no value of the frame is needed on the measure-zero exceptional set.

Every frame acts only on the external matrix coefficient. Its isometry therefore preserves all original multiplication expectations, including the full signed Yukawa form and both bosonic potentials.

## Radius removal

Use the invariant radial square partition on the physical radius \(r_X^2=\sum_I\operatorname{Tr}X_I^2\), with \(A_N=N+G\) and caps \(R_j^2=4\,2^j A_N\). Its properties are

\[
\sum_j\xi_j^2=1,\qquad
\sum_j|\nabla\xi_j|^2\le C/A_N,\qquad
\operatorname{supp}\xi_j\subset\{r_X^2<R_j^2/2\},\qquad
\xi_j\ne0\Longrightarrow R_j^2\le8(A_N+r_X^2).
\tag{16}
\]

Since \(B\perp Y\), \(\|B\|\le r_X\). Each shell has a strict base-cap margin; no margin from the tube's Dirichlet boundary is asserted. Take its fixed \(R_j,L_j,K_j\) from (4), (11), and (13), and put \(Vf=(\xi_j\mathcal W_jf)_j\). This is a countable exact isometry into original singlets.

As usual, the real cutoff/frame derivative mixed term vanishes by \(\mathcal W_j^*\mathcal W_j=I\). On the shell,
\(L_j\le C_G R_j^2\log N\), so the regular scalar allowance in (15) is at most \(C_{k,G}(1+e^{-1})(A_N+r_X^2)\log^2N\). Also \(\log K_j\le C_{k,G}R_j^2\log N\). Assign ancillary energy

\[
b_j=\frac2{\beta_-}[\log K_j+2\log(j+1)],
\qquad
\operatorname{Tr}_{\mathcal A}e^{-uA}<2
\quad(u\ge\beta_-/2).
\tag{17}
\]

The full label multiplicity is included in this trace. Its pointwise expected energy is absorbed into the same radial allowance, with
\(b_N=C_{k,G,I}(1+e^{-1})\log^2N\). Writing \(B_N=32(N^2-1)/m^2\) and \(\mathbb H=H_s^{\rm full}\otimes I+I\otimes A\), the original estimate \(H+B_N\ge T+Nm^2r_X^2/4\) proves

\[
\begin{aligned}
q_{\mathbb H+B_N}[Vf]
&\le(1+\eta_N)q_{H_{\rm adj}^{\mathcal U_{k,G}}+B_N}[f]
+d_N\|f\|^2,\\
\eta_N&=\alpha_N+\frac{4b_N}{Nm^2},\qquad
d_N=b_N A_N.
\end{aligned}
\tag{18}
\]

All preceding calculations initially use compact equivariant cores with only finitely many shells. The source shifted form controls the kinetic and radial forms, and the usual Yukawa bound controls the positive quartic part. Applying (18) to differences gives convergence in the closed countable target form. Zero extension from the tube and from each frame cap follows by the same core approximation, without a regularity assumption on the Dirichlet boundary.

Choose \(e=(\log N)/\sqrt N\). Then

\[
\eta_N=O_{k,G,m,I}(N^{-1/2}\log N),\qquad
c_N:=\eta_NB_N+d_N
=O_{k,G,m,I}(N^{3/2}\log N).
\tag{19}
\]

Compactness and heat finiteness follow from ambient confinement and the ancillary summability. For large \(N\), min–max with \(u=\beta/(1+\eta_N)\) and the original full-singlet energy bound give

\[
\begin{aligned}
Z_{\rm adj}^{\mathcal U_{k,G}}(\beta)&\le2e^{uc_N}Z_s(u),\\
\log\frac{Z_{\rm adj}^{\mathcal U_{k,G}}(\beta)}{Z_s(\beta)}
&\le\log2+u[c_N+\eta_N\mathcal E_{m,I}N^2]
\le C_{k,G,m,I}N^{3/2}\log N.
\end{aligned}
\tag{20}
\]

This proves (3) at the original mass and temperature. The comparison concerns actual Dirichlet heat and does not replace it by a position-restricted Gibbs trace.

## Actual three-block band

For fixed \(g>0\), define the invariant open set

\[
\mathcal D_{3,g}^{\rm low}
=\{X:\lambda_3(X)>g,\ \lambda_2(X)<g/(2^{20}N)\}.
\tag{21}
\]

The rounding theorem gives a strict inclusion \(\mathcal D_{3,g}^{\rm low}\subset\mathcal U_{3,g/2}\). Dirichlet zero extension and (3) therefore imply

\[
\boxed{
\sup_{\beta\in I}
\log\frac{Z_{\rm adj}^{\mathcal D_{3,g}^{\rm low}}(\beta)}{Z_s(\beta)}
\le C_{g,m,I}N^{3/2}\log N.
}
\tag{22}
\]

This is an actual region with two potentially vanishing inertia eigenvalues, not merely a labeled local patch. The cutoff at its upper second eigenvalue is a genuine Dirichlet boundary. The complementary band needed to cover all of \(\lambda_3>g\) is not controlled by (22). No unrestricted charged comparison, Gibbs localization, mass-uniform estimate, or required rank, regulator-removal, or low-temperature limit is inferred.
