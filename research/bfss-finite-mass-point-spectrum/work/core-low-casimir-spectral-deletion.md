# Low-energy spectral deletion of the color band

**Batch 89 continuation.** The [fixed-window Sylvester argument](core-fixed-window-color-deletion.md) improves the low spectral comparison below to an exponentially small eigenvalue error on a fixed positive window and gives fixed-threshold source Gram loss $O(e_N)+O(e^{-\eta N})$. At sufficiently large fixed native time it compares the two full heat traces. A [physical upper color barrier](core-physical-color-heat.md) additionally permits two-sided color deletion on a genuine well domain; strict capacity and well capture remain open.

**Batch 88 continuation.** The [surviving joint well](core-surviving-joint-well.md) keeps the tested optimized joint multiplication potential negative after sufficiently small color deletion, including an explicit larger interval of cuts. The [soft-component example](core-component-surviving-soft-current.md) independently retains a divergent current counterterm. These fiber witnesses do not negate the spectral/source comparison below or estimate the actual compressed heat; its kinetic contribution remains essential.

## Result and scope

The low color-Casimir band can be deleted directly from the actual native Hamiltonian with a quadratic low-energy error. The exact Schur correction need not be replaced by a favorable local potential: on the true low-energy spectral space, both its incident color band and its adjacent output shell already have small norm. This improves the preceding form-only deletion to a relative energy error tending to zero after a controlled physical spectral observation.

On the bounded physical Dirichlet domain and fixed color buffers specified below, let $D=QLQ$ be the ordinary compressed Hamiltonian on the complement of the deleted band. For low eigenvalues, with constants independent of rank,

$$
\boxed{
\lambda_j(L)\le\lambda_j(D)
\le\lambda_j(L)+C\lambda_j(L)^2+Ce^{-\eta N}.
}
\tag{1}
$$

Consequently the low-window heat of $L$ is bounded by the full heat of $D$ with factor tending to one whenever the window is $o(\sqrt h)$ at native time $t/h$. The original form-only source of energy $e_N=o(h)$ admits a corresponding actual observation into $D$, losing vanishing Gram mass and retaining $(1+o(1))e_N$ plus an exponentially small error. These statements do not estimate the heat of $D$ or exclude the remaining finite-Casimir well. The new derivation awaits independent review.

## Fixed buffer and physical domain

Use the setting of [the buffered observation](core-low-casimir-buffered-observation.md):

$$
\begin{gathered}
d=N^2-1,\qquad h=d^{-1},\qquad
L=H_0+2\Phi\ge0,\qquad H_0=-h^2\Delta_D+2U\ge a_0I,\\
P(c)=\mathbf1_{\{C_G\le cNd\}},
\qquad \mathsf K=\sqrt{C_G/(2N)},
\qquad K_N(c)=\sqrt{cd/2}.
\end{gathered}
\tag{2}
$$

The domain is bounded and gauge invariant, with fixed native radius and matrix cap. Positivity is the physical Dirichlet form assertion. Every $P(c)$ commutes with $H_0$, preserves the physical space and the Dirichlet domain, and the actual Yukawa field has propagation at most one in $\mathsf K$. Its norm on this cap is bounded uniformly in rank. The same is true of the relevant outgoing color columns, by the preceding result.

Choose fixed cuts

$$
0<c_1<c_3<c_2<\frac{a_0^2}{960a_\star},
\qquad
t=\frac{2\sqrt{240a_\star c_2}}{a_0}<1,
\qquad P_i=P(c_i).
\tag{3}
$$

Here $a_\star$ is the same fixed inertia cap as in the preceding note. Set $P=P_1$, $Q=I-P$, and

$$
\begin{gathered}
A=PLP,\qquad D=QLQ,\qquad B=QLP=2Q\Phi P,\\
\Sigma=\mathbf1_{(K_N(c_1),K_N(c_1)+1]}(\mathsf K),
\qquad B=\Sigma BP.
\end{gathered}
\tag{4}
$$

The symbols $A,D$ denote their closed compressed Dirichlet forms and associated operators. The off-diagonal $B$ is bounded. For all sufficiently large $N$, $P+\Sigma\le P_3$. The fixed starting rank may be increased once to ensure this inclusion. Both compressed forms are nonnegative because they are restrictions of the physical form of $L$.

At each fixed rank these operators have compact resolvent: the original bounded-domain scalar Dirichlet embedding is compact, the Fock factor is finite, and the physical and color-restricted spaces are closed subspaces. No uniform regularity of the boundary beyond the preceding Dirichlet setup is required. In particular the eigenvalue comparison below concerns actual discrete native spectra, not an artificial truncation of the original full-space BFSS operator.

## Strong buffered form estimate

Let $A_2=P_2LP_2$ and $B_2=(I-P_2)LP_2$. For $u\in D(L)$ the exact block equation gives

$$
P_2u=A_2^{-1}P_2Lu-A_2^{-1}B_2^*(I-P_2)u.
\tag{5}
$$

The first term has a uniform $H_0^{1/2}$ bound, since the positive-block factorization gives

$$
\|H_0^{1/2}A_2^{-1}\|
\le\frac{1}{\sqrt{a_0}(1-t)}.
\tag{6}
$$

The second term crosses the fixed buffer from $c_2$ to $c_3$. The exact finite propagation and Neumann argument of the preceding note give constants $C,\eta>0$ such that

$$
\boxed{
\|H_0^{1/2}P_3u\|
\le C\|Lu\|+Ce^{-\eta N}\|u\|.
}
\tag{7}
$$

This is the form-norm version of the previous strong spectral estimate. It follows directly from (5), without applying a charge to a projected source. Because $H_0$ commutes with the cuts, $P$ and $\Sigma$ inherit (7). In particular,

$$
\|Pu\|^2+\|\Sigma Qu\|^2
\le C\|Lu\|^2+Ce^{-2\eta N}\|u\|^2,
\qquad
q_A[Pu]\le C\|Lu\|^2+Ce^{-2\eta N}\|u\|^2.
\tag{8}
$$

For the final bound use $A\le(1+t)PH_0P$ in the form sense. It is essential to estimate the form of the removed vector; norm smallness alone would not prove the next step.

The exact decomposition is

$$
q_L[u]=q_A[Pu]+q_D[Qu]
+2\operatorname{Re}\langle\Sigma Qu,BPu\rangle.
\tag{9}
$$

The whole cross term is supported in the observed shell $\Sigma$. Boundedness of $B$, (8), and $2ab\le a^2+b^2$ imply

$$
\boxed{
\begin{aligned}
\bigl|q_D[Qu]-q_L[u]\bigr|
&\le C\|Lu\|^2+\tau_N\|u\|^2,\\
\|u\|^2-\|Qu\|^2
&\le C\|Lu\|^2+\tau_N\|u\|^2,
\qquad \tau_N\le Ce^{-\eta N}.
\end{aligned}
}
\tag{10}
$$

Constants and the positive exponent have been enlarged or decreased once to absorb the squared exponential. The exact correction $BA^{-1}B^*$ is not being bounded by a small global operator here. Its incident shell is small only for the actual strong low-energy input.

## Low-energy form and Gram comparison

Let $\Pi_E=\mathbf1_{[0,E]}(L)$. For $u\in\operatorname{Ran}\Pi_E$, the spectral theorem gives $\|Lu\|^2\le E q_L[u]$. Therefore (10) becomes

$$
\boxed{
\begin{aligned}
(1-CE)q_L[u]-\tau_N\|u\|^2
&\le q_D[Qu]
\le(1+CE)q_L[u]+\tau_N\|u\|^2,\\
0\le\|u\|^2-\|Qu\|^2
&\le CEq_L[u]+\tau_N\|u\|^2.
\end{aligned}
}
\tag{11}
$$

This retains the actual spectral projection and the unchanged color compression. It is not an assertion that $Q$ commutes with $L$, or that $Qu$ belongs to a spectral interval of $D$.

Fix $E_*>0$ sufficiently small and increase the starting rank so that

$$
CE_*^2+\tau_N\le\frac12.
\tag{12}
$$

Then $Q$ is injective on every $\operatorname{Ran}\Pi_E$ with $E\le E_*$. Its Rayleigh quotients obey

$$
\sup_{0\ne u\in\operatorname{Ran}\Pi_E}
\frac{q_D[Qu]}{\|Qu\|^2}
\le\frac{E+CE^2+\tau_N}{1-CE^2-\tau_N}
\le E+C'E^2+C'\tau_N.
\tag{13}
$$

All constants are independent of $N$. The last estimate only uses the fixed small upper bound $E_*$.

## Min--max and heat comparison

Enumerate the physical eigenvalues of $L$ and $D$, with multiplicity, in increasing order. Restricting the form domain gives $\lambda_j(L)\le\lambda_j(D)$. For any index with $\lambda_j(L)\le E_*$, apply (13) to the span of the first $j$ eigenvectors. Injectivity preserves its dimension. Min--max yields

$$
\boxed{
\lambda_j(L)\le\lambda_j(D)
\le\lambda_j(L)+C'\lambda_j(L)^2+C'\tau_N.
}
\tag{14}
$$

This proves (1). The argument includes degeneracy and any genuine zero eigenspace. No inverse of $L$ is used.

Write $n_L(E)=\operatorname{Tr}\Pi_E$, $Z_D(\beta)=\operatorname{Tr}_{Q\mathcal H_{\rm ph}}e^{-\beta D}$ and $Z_L^{\le E}(\beta)=\operatorname{Tr}(\Pi_Ee^{-\beta L})$. For $0<E\le E_*$ and $\beta>0$, termwise use of (14) gives

$$
\boxed{
Z_L^{\le E}(\beta)
\le e^{\beta(C'E^2+C'\tau_N)}
\sum_{j\le n_L(E)}e^{-\beta\lambda_j(D)}
\le e^{\beta(C'E^2+C'\tau_N)}Z_D(\beta).
}
\tag{15}
$$

The first sum uses the same number of low eigenvalues; no equality between the two spectral cutoffs is assumed. The converse full-trace inequality $Z_D(\beta)\le Z_L(\beta)$ is the ordinary domain-restriction comparison and has a different cutoff scope.

At native heat time $\beta=t/h$ with fixed $t>0$, a window $E_N=o(\sqrt h)$ gives

$$
\boxed{
Z_L^{\le E_N}(t/h)\le(1+o(1))Z_D(t/h).
}
\tag{16}
$$

For example $E_N=h^{3/4}$ has exponential debit $O_t(\sqrt h)+O_t(\tau_N/h)$. If the native time grows, the explicit condition is $t_N(E_N^2+\tau_N)/h\to0$. This is a low-energy heat comparison. It does not assert a factor tending to one for the full heat of $L$, whose higher energy states have not been observed.

## Original form-only source

Let $\mathcal T_N$ be an actual bounded physical source map with

$$
q_L[\mathcal T_Nv]\le e_N\|v\|^2,
\qquad \|\mathcal T_N\|\le M,
\qquad e_N=o(h).
\tag{17}
$$

No strong Hamiltonian bound is required for its unfiltered output. Define the actual observation into the compressed physical space by

$$
\mathcal O_{N,E}=Q\Pi_E\mathcal T_N.
\tag{18}
$$

Since $0\le\Pi_EQ\Pi_E\le\Pi_E\le I$, the lost Gram matrix is positive. The spectral energy bound outside $[0,E]$, followed by (11) inside it, gives

$$
\boxed{
0\le\mathcal T_N^*\mathcal T_N
-\mathcal O_{N,E}^*\mathcal O_{N,E}
\le\left(\frac{e_N}{E}+CEe_N+\tau_NM^2\right)I.
}
\tag{19}
$$

The compressed energy has the simultaneous uniform bound

$$
\boxed{
q_D[\mathcal O_{N,E}v]
\le\left((1+CE)e_N+\tau_NM^2\right)\|v\|^2.
}
\tag{20}
$$

These estimates retain every cross column of the original source covariance. They apply to a vector, a finite multiplet or a source map without selecting a favored conditional density. The spectral observation is physical and precedes the noncommuting color cut.

Choose again $E_N=h^{3/4}$. Since $e_N=o(h)$, (19) loses $o(h^{1/4})+O(\tau_N)$ in operator norm and (20) retains $(1+o(1))e_N+O(\tau_N)$. The added exponential is negligible relative to any prescribed polynomial source-energy scale. No additive term of order $h$ is spent. This same choice lies in the heat regime (16), so both uses concern the same actual compressed operator.

## Component version and remaining gap

The proof only needs a fixed spectral coordinate commuting with $H_0$, finite propagation of the bounded interaction, a positive outer compressed block, and a buffer containing the adjacent output shell. The [component Casimir buffer](core-component-casimir-buffer.md) supplies these properties for the actual component-current variance $V_v$. With fixed $0<\ell_1<\ell_3<\ell_2$ in its positive range, its propagation width is $O(N^{-1})$, so the one-step shell lies below $\ell_3$ for large rank. Equations (5)–(20) therefore hold with

$$
P=\mathbf1_{\{V_v\le\ell_1\}},
\qquad Q=I-P,
\qquad D=QLQ,
\tag{21}
$$

using the constants of that fixed component buffer. This is an application of its actual propagation and positivity theorem, not a comparison between noncommuting spectral projections inferred from a scalar inequality. The spatial direction $v$ is fixed in each such observation; a position-dependent choice would introduce derivatives and is not used.

The surviving compressed Hamiltonian still contains the full physical kinetic form and compressed interacting potential. The present theorem makes that concrete operator sufficient for the actual low-energy count or heat target. It does not provide a heat upper bound for it, discard its matrix interaction, or turn a low-band deletion into full well avoidance. In particular the small permitted color/component thresholds do not reach the main finite-Casimir region near the scalar well.

## Capacity consequence

There is a direct finite-column consequence without a strong assumption on the original source. Suppose additionally that its input space has dimension $m<\infty$ and $\mathcal T_N^*\mathcal T_N\ge aI$ for a fixed $a>0$. Write $\delta_{N,E}=e_N/E+CEe_N+\tau_NM^2$ and $e'_{N,E}=(1+CE)e_N+\tau_NM^2$. Whenever $\delta_{N,E}<a$, normalize the observed map by its own Gram square root. Equations (19)–(20) give an isometry into the actual compressed physical form domain with form matrix at most $e'_{N,E}/(a-\delta_{N,E})$. Scalar spectral Jensen on its $m$ orthonormal columns therefore gives

$$
\boxed{
Z_D(\beta)\ge
m\exp\!\left[-\frac{\beta e'_{N,E}}{a-\delta_{N,E}}\right].
}
\tag{22}
$$

With $E_N=h^{3/4}$ and $\beta=t/h$, the right side is $m(1-o(1))$. Thus a strict heat capacity below the original captured column count would contradict that source, using the ordinary compressed Hamiltonian $D$. The conclusion is conditional on the stated full Gram lower bound; a trace observation or capture of only part of a multiplet does not supply it. In an application with $m=256$, the sufficient target is a strict limiting capacity below $256$, not merely finiteness of the compressed heat. No such upper capacity is proved here.

## Provenance

The own-unit entry was reread in full for batch 87. Accepted inputs are the physical native Dirichlet setting and the preceding buffered observation. The strong form estimate, simultaneous depletion of the incident and adjacent shell, quadratic eigenvalue comparison, native low-window heat comparison and source-Gram observation are derived here. The component application uses the simultaneous new component-buffer theorem at its stated fixed-direction scope. The Markdown style skill is applied. No external source, other research unit, forum or AGENTS2.md is used. No unchanged proof is broadly re-audited, and no metadata or commit is part of this derivation. The original finite-mass positive point-spectrum question remains unresolved.
