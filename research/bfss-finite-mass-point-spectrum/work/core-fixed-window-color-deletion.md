# Exponential color deletion on a fixed physical spectral window

**Batch 90 continuation.** The [actual patch-row reconstruction](core-joint-color-potential-observation.md#physical-reconstruction-of-a-finite-patch-row) combines this spectral comparison with scalar IMS localization and the upper kinetic color barrier. It preserves the complete original source covariance and energy with only an additional $O(h^2)$ localization cost, without requiring one favored patch to capture every column.

## Result and scope

The positive outer color block gives more than the earlier quadratic low-energy comparison. Its entire physical spectral subspace below a fixed positive threshold has exponentially small mass and scalar form energy in a smaller color band. The proof solves an operator Sylvester equation on the actual spectral subspace; it does not pay a global Hamiltonian residual of order the spectral energy.

Consequently, ordinary deletion of the smaller band changes every eigenvalue in that fixed window by at most $Ce^{-\eta N}$. A fixed physical spectral observation of the original form-only source loses Gram mass $O(e_N)+O(e^{-\eta N})$ and retains energy $e_N+O(e^{-\eta N})$. At sufficiently large fixed native heat time, the full physical and compressed heat traces differ only by a vanishing additive term and an exponentially small multiplicative error. No strict heat capacity or source capture is proved. These batch-89 conclusions await independent review.

## Accepted physical buffer

Use the bounded physical Dirichlet setting of [buffered color observation](core-low-casimir-buffered-observation.md) and [low-energy spectral deletion](core-low-casimir-spectral-deletion.md):

$$
\begin{gathered}
d=N^2-1,\qquad h=d^{-1},\qquad
L=H_0+2\Phi\ge0,\qquad H_0=-h^2\Delta_D+2U\ge a_0I,\\
\mathsf K=\sqrt{C_G/(2N)},\qquad
P(c)=\mathbf1_{\{C_G\le cNd\}},\qquad
K_N(c)=\sqrt{cd/2}.
\end{gathered}
\tag{1}
$$

The domain is gauge invariant and lies in a fixed native radius and matrix cap. The field is bounded uniformly in rank, say $\|\Phi\|\le b_\star$. Every color projection commutes with $H_0$, preserves the physical form domain, and the actual field has propagation at most one in $\mathsf K$. All constants below concern this fixed domain family and its fixed cuts.

Choose

$$
0<c_1<c_3<c_2<\frac{a_0^2}{960a_\star},\qquad
P_i=P(c_i),\qquad
t_0=\frac{2\sqrt{240a_\star c_2}}{a_0}<1.
\tag{2}
$$

The symbol $t_0$ is a block contraction, not heat time. On $P_2\mathcal H_{\rm ph}$ put

$$
H_{02}=P_2H_0P_2,\qquad
V_2=2P_2\Phi P_2,\qquad
A_2=H_{02}+V_2,\qquad
B_2=(I-P_2)LP_2.
\tag{3}
$$

The accepted outgoing bound gives

$$
\|H_{02}^{-1/2}V_2H_{02}^{-1/2}\|\le t_0,
\qquad H_{02}\ge a_0,
\qquad A_2\ge a_0(1-t_0).
\tag{4}
$$

Fix once and for all an energy threshold

$$
0<E_0<a_0(1-t_0),\qquad
q_0=t_0+E_0/a_0<1.
\tag{5}
$$

It is independent of $N$ and need not tend to zero. This threshold is for the bounded native Dirichlet operator, not the original full-space BFSS point spectrum.

## Spectral Sylvester equation

For $0\le E\le E_0$, let $\mathcal H_E=\operatorname{Ran}\Pi_E$, where $\Pi_E=\mathbf1_{[0,E]}(L)$, let $J_E:\mathcal H_E\to\mathcal H_{\rm ph}$ be its inclusion, and let $L_E=J_E^*LJ_E$. The bounded-domain operator has compact resolvent; all these columns belong to the strong operator domain. Set

$$
S_E=P_2J_E,\qquad
X_E=H_{02}^{1/2}S_E.
\tag{6}
$$

The column $X_E$ is bounded: $H_0=L-2\Phi$ gives $\|X_E\|^2\le E+2b_\star$. Compression of $LJ_E=J_EL_E$ yields the exact equation

$$
A_2S_E-S_EL_E=-B_2^*(I-P_2)J_E.
\tag{7}
$$

Multiplying on the left by $H_{02}^{-1/2}$ gives an equation in the Banach space of bounded columns from $\mathcal H_E$ to $P_2\mathcal H_{\rm ph}$:

$$
\begin{aligned}
X_E&=\mathcal T_E(X_E)+Y_E,\\
\mathcal T_E(X)
&=-H_{02}^{-1/2}V_2H_{02}^{-1/2}X
H_{02}^{-1}XL_E,\\
Y_E&=-H_{02}^{-1/2}B_2^*(I-P_2)J_E,
\qquad \|\mathcal T_E\|\le q_0.
\end{aligned}
\tag{8}
$$

The right spectral operator remains inside $\mathcal T_E$. Replacing it by the global residual $LJ_E$ before inversion would lose the improvement below. Since $\|Y_E\|\le2b_\star/\sqrt{a_0}$, the norm-convergent solution is

$$
X_E=\sum_{j=0}^{\infty}\mathcal T_E^j(Y_E).
\tag{9}
$$

The two summands in $\mathcal T_E$ need not commute. The first changes the output $\mathsf K$ support by at most one; the second does not change it. Both scalar powers of $H_{02}$ commute with the color cuts. The boundary column $Y_E$ has output supported in $[K_N(c_2)-1,K_N(c_2)]$. Therefore, with

$$
m_N=\max\{0,\lfloor K_N(c_2)-K_N(c_3)\rfloor-2\},
\tag{10}
$$

every term with $j<m_N$ vanishes after multiplication by $P_3$. This follows term by term in the noncommuting expansion, without a spectral-multiplicity factor. Thus

$$
\boxed{
\|H_0^{1/2}P_3\Pi_E\|
\le\frac{2b_\star}{\sqrt{a_0}(1-q_0)}q_0^{m_N}
\le C e^{-\eta N},\qquad 0\le E\le E_0.
}
\tag{11}
$$

Here $K_N(c_2)-K_N(c_3)=\sqrt{d/2}(\sqrt{c_2}-\sqrt{c_3})$ grows linearly with rank. Constants and the exponent may be decreased uniformly after increasing the fixed starting rank. Equation (11) includes a possible genuine zero eigenspace. It is an operator-norm statement on the whole spectral subspace, not an eigenvector-by-eigenvector estimate summed over its dimension.

## Exponential form and eigenvalue comparison

Now put $P=P_1$, $Q=I-P$, $A=PLP$, $D=QLQ$, and $B=QLP$. The exact boundary shell is

$$
\Sigma=\mathbf1_{(K_N(c_1),K_N(c_1)+1]}(\mathsf K),
\qquad B=\Sigma BP.
\tag{12}
$$

For sufficiently large $N$, $P+\Sigma\le P_3$. Equation (11) controls the scalar form norms of both $Pu$ and $\Sigma Qu$ for every $u\in\operatorname{Ran}\Pi_{E_0}$. The exact form identity

$$
q_L[u]=q_A[Pu]+q_D[Qu]
+2\operatorname{Re}\langle\Sigma Qu,BPu\rangle
\tag{13}
$$

then gives, for one sequence $\tau_N\le Ce^{-\eta N}$,

$$
\boxed{
\begin{aligned}
0\le\|u\|^2-\|Qu\|^2&\le\tau_N\|u\|^2,\\
|q_D[Qu]-q_L[u]|&\le\tau_N\|u\|^2,
\qquad u\in\operatorname{Ran}\Pi_{E_0}.
\end{aligned}
}
\tag{14}
$$

Indeed $q_A[Pu]\le(1+t_0)\|H_0^{1/2}Pu\|^2$, while boundedness of $B$ controls the cross term by the product of the two exponentially small norms. The symbol $\tau_N$ absorbs constants and a harmless change of exponent. No nonlocal Schur correction is replaced by a local potential.

For $\tau_N<1/2$, the map $Q$ is injective on this whole spectral subspace. Min--max, with multiplicities, gives

$$
\boxed{
\lambda_j(L)\le\lambda_j(D)
\le\lambda_j(L)+\delta_N,
\qquad
\lambda_j(L)\le E_0,\qquad
\delta_N\le Ce^{-\eta N}.
}
\tag{15}
$$

The upper Rayleigh quotient is $(\lambda_j(L)+\tau_N)/(1-\tau_N)$; the fixed bound $\lambda_j(L)\le E_0$ makes its excess uniformly exponential. The first inequality is the ordinary physical form restriction. This improves the earlier $C\lambda_j(L)^2$ error on the stated fixed window. In particular, writing $n_L(E)$ and $n_D(E)$ for the physical eigenvalue counts,

$$
n_L(E-\delta_N)\le n_D(E)\le n_L(E),
\qquad \delta_N\le E\le E_0.
\tag{16}
$$

## Source observation at a fixed threshold

Let $\mathcal T_N$ be the actual bounded physical source, with its complete column covariance, satisfying

$$
q_L[\mathcal T_Nv]\le e_N\|v\|^2,
\qquad \|\mathcal T_N\|\le M,
\qquad \mathcal O_N=Q\Pi_{E_0}\mathcal T_N.
\tag{17}
$$

The original source need only belong to the form domain. Its high spectral part has squared norm at most $e_N/E_0$. Applying (14) to the retained part proves

$$
\boxed{
\begin{aligned}
0\le\mathcal T_N^*\mathcal T_N-\mathcal O_N^*\mathcal O_N
&\le(e_N/E_0+\tau_NM^2)I,\\
q_D[\mathcal O_Nv]
&\le(e_N+\tau_NM^2)\|v\|^2.
\end{aligned}
}
\tag{18}
$$

The observation retains the full original Gram matrix up to $O(e_N)+O(e^{-\eta N})$, rather than the previous $o(h^{1/4})$ loss from a shrinking cutoff. If $e_N=o(h)$, the new Gram loss and compressed energy are both $o(h)$. No additive energy of order $h$ is spent. When $e_N$ is smaller than the exponential error, a relative error $o(e_N)$ is not asserted.

If the input dimension is $m$ and $\mathcal T_N^*\mathcal T_N\ge aI$ for fixed $a>0$, normalize $\mathcal O_N$ by its actual Gram square root as in the preceding spectral-deletion proof. Spectral Jensen gives

$$
\operatorname{Tr}e^{-\beta D}
\ge m\exp\!\left[
-\frac{\beta(e_N+\tau_NM^2)}
{a-e_N/E_0-\tau_NM^2}\right]
\tag{19}
$$

whenever the denominator is positive. At $\beta=t/h$ and fixed $t>0$, this is $m(1-o(1))$ for $e_N=o(h)$. The sufficient strict capacity remains below the original captured column count, in particular below $256$ when all those columns have the required Gram lower bound.

## Low-window and full heat

Termwise use of (15) gives, at every $\beta>0$,

$$
Z_L^{\le E_0}(\beta)
\le e^{\beta\delta_N}Z_D(\beta),
\qquad Z_D(\beta)\le Z_L(\beta).
\tag{20}
$$

The first factor tends to one whenever $\beta\delta_N\to0$, with no shrinking-window condition. In particular this holds at every fixed native time $\beta=t/h$.

There is also a full-trace consequence at sufficiently large fixed native time. The elementary ambient Dirichlet heat bound used in [core separation](core-separation.md#what-the-direct-heat-bound-supplies) supplies the required coarse high-energy control. If $D_N\subset B_R\subset\mathbb R^{9d}$ and $U\ge0$, then for every fixed $s>0$,

$$
\begin{aligned}
Z_L(s/h)
&\le2^{8d}\operatorname{vol}(B_R)
(4\pi s/d)^{-9d/2}e^{2sb_\star d}\\
&\le\exp(C_s d),\qquad
C_s=8\log2+\frac92\log\!\left(\frac{\mathrm e R^2}{18s}\right)
+2sb_\star.
\end{aligned}
\tag{21}
$$

The second line uses $\operatorname{vol}(B_R)\le(2\pi\mathrm e R^2/(9d))^{9d/2}$. Physical restriction can only decrease the ambient comparison trace. This bound is deliberately coarse and does not give the desired capacity at its own time.

For any fixed $t>s$ with $\kappa=(t-s)E_0-C_s>0$, the spectral theorem gives

$$
Z_L^{>E_0}(t/h)
\le e^{-(t-s)E_0/h}Z_L(s/h)
\le e^{-\kappa/h}.
\tag{22}
$$

Combining (20)--(22) proves the full comparison

$$
\boxed{
Z_D(t/h)\le Z_L(t/h)
\le e^{t\delta_N/h}Z_D(t/h)+e^{-\kappa/h}.
}
\tag{23}
$$

Thus a strict limiting capacity below $256$ for either full trace at such a time is equivalent to that capacity for the other. No bound on either surviving trace is manufactured by the comparison. In particular the actual negative fiber witnesses in [the surviving joint well](core-surviving-joint-well.md) remain compatible with (23); spatial kinetic energy and the interacting physical density are still decisive.

## Scope of the mechanism

The proof uses the same fixed physical Hamiltonian and its true spectral subspace. It neither differentiates a spectral cutoff nor replaces that subspace by independent channels. The crucial refinement is retaining the right action of $L_E$ in the contraction (8), so propagation across the forbidden color buffer remains necessary even for a nonzero energy eigenstate.

The [fixed-direction component buffer](core-component-casimir-buffer.md) has the same commuting scalar part, positive compressed field bound and interaction propagation of order $N^{-1}$. With a fixed positive buffer and a fixed threshold below its scalar block gap, the same Sylvester proof gives (11)--(23) for that actual component compression, with its own constants. Position-dependent component projections are not covered.

The original increasing-rank finite-mass point-spectrum question remains unresolved. This note sharpens an existing reduction; it does not infer physical source occupation of a bounded well, a uniform full-space positive point gap, or an increasing-rank eigenstate sequence.

## Provenance

The own-unit entry was reread in full on resumption for batch 89. Accepted inputs are the physical native Dirichlet setup, exact color propagation, positive outer buffer, and elementary scalar heat comparison already used in the unit. The spectral Sylvester contraction, dimension-free forbidden-band bound, exponential eigenvalue comparison, fixed-threshold source observation and large-native-time full heat comparison are derived here. The Markdown and LaTeX style skills are applied. No external source, other-unit research, forum or AGENTS2.md is used, and unchanged proofs are not broadly re-audited. New conclusions await independent review.
