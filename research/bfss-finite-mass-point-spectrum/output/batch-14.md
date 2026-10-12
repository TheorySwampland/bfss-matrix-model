# Fourteenth research batch

Date: 2026-10-12. Status: **PROGRESS; Physics Atlas #70 remains unresolved.** No exact positive spectral atom at increasing rank has been constructed, and no uniform massive-window exclusion has been proved. The full entry was reread during this continuation. The new deductions are recorded with complete derivations and their hypotheses; no separate independent review was commissioned.

The main advance is a complete recursive coefficient equation with the required source weight. A child cutoff following every spectator radius repairs the failure of fixed-radius tensor iteration. The resulting finite forest has ordinary self-adjoint charge domains, a polynomially controlled retained connection, and an exact equivalence between the physical first-radius-moment question and the free-center moment of its actual coefficients. The latter moment still requires a propagation theorem. At the core, an exact local response identity replaces the radial spinor derivative target by a specific truncated Yukawa expectation; an alternative transported trial shows why normalizing the full Clifford orbit does not remove that target.

## Adaptive stopping forest

Start with the even common-band map for all sixteen charges. A fixed-radius tensor iteration already gives an ordinary-domain stopping forest, with every physical stopped core and relative center retained. However, its discarded child vector can be tensored with a center function having infinite first moment. The note constructs such a vector using the actual rank-two map, at arbitrarily small canonical product form energy. Thus a child's own-radius estimate cannot alone pay an ancestor-center weight. This is a product-domain example, not an asserted parent eigenstate.

The repair is geometric. At each stage, choose one active nontrivial child per coefficient component, and let $z$ contain every other canonical bosonic coordinate, including active siblings, stopped cores, and free centers. Use

$$
R_{\rm child}(z)=\sqrt{R_0^2+\delta^2|z|^2},
\qquad \delta=\frac1{8\sqrt N},
\qquad R_0\ge C_0N^{27/2}.
$$

All derivatives of this moving cutoff enter the exact scalar-frame connection. Its fast extraction collar has vanishing spectator derivative on the scalar-frame image. Hence the same ordinary graph estimates hold on the full canonical product form domain, including when the spectators are interacting physical blocks.

A local output either stops that child in its moving core or splits it into two active children and a free center. A branch has at most $N-1$ nonidentity operations: if $s$ is its number of splits, $c$ its stopped nontrivial leaves, and $l$ its rank-one leaves, then $s=c+l-1$ and $N\ge l+2c$. Sequential processing avoids mutually dependent simultaneous tensor cutoffs.

Write $G_j$ for a stage map, $T^{(j)}_\alpha$ for its canonical charge, and $B_{j,\alpha}$ for the full inherited connection. Retain that connection by

$$
B_{j+1,\alpha}=K^{\rm loc}_{j,\alpha}+G_jB_{j,\alpha}G_j^*,
\qquad D^{(j)}_\alpha=T^{(j)}_\alpha-B_{j,\alpha}.
$$

Every charge is self-adjoint on the ordinary canonical forest domain, and $\|B_{j,\alpha}\|\le CjN^2/R_0$. The exact analysis error is

$$
D^{(j+1)}_\alpha G_j-G_jD^{(j)}_\alpha
=\mathcal R_{j,\alpha}
+G_jB_{j,\alpha}(I-G_j^*G_j).
$$

Thus the nonisometric contraction defect is retained, rather than silently discarded. The final map $\mathfrak F$ and its adjoint have strong charge errors

$$
\bar\kappa=CN^{81/4}R_0^{-3/2},
\qquad \bar\alpha=CN^{18}/R_0,
$$

and norm capture

$$
\|u\|^2-\|\mathfrak Fu\|^2
\le\bar a q_N[u]+\bar b\|u\|^2,
\quad
\begin{aligned}
\bar a&=CN^{11/2}/R_0,\\
\bar b&=C(N^{11/2}/R_0+N^{11}/R_0^2+N^{83/2}/R_0^3).
\end{aligned}
$$

The bounded compatibility-penalty comparison therefore applies to the entire forest. At reference energy $N^{-1}$, its two normalized resolvent errors tend to zero if $R_0/N^{37/2}\to\infty$. No count of tree labels or root charts enters these bounds. This comparison retains the cores, full connection, and Gram kernel; it does not preserve embedded atoms automatically.

Construction and fixed-radius limitation: [Recursive common frame](../work/recursive-common-frame.md). Local moving cutoff and full product domain: [Ancestor-adapted frame](../work/ancestor-adapted-frame.md).

## Complete weighted recursion

Let $\rho_j$ be the total canonical bosonic radius at stage $j$, and set $\Omega_j=(R_0^2+\rho_j^2)^{1/2}$. A split removes only a gated fast variable of norm at most two, so its kernel has

$$
\rho_j^2=\rho_{j+1}^2+|t_j|^2,
\qquad |t_j|^2\le4.
$$

Analysis contracts every positive radius weight. Synthesis through $k$ stages costs at most $(1+4k/R_0^2)^{p/2}$ at weight $\Omega^p$. The squared-radius losses add, so no fixed constant is raised to the forest depth.

Before fast extraction, the scalar connection commutes with the common physical radius and obeys $\|\Omega\mathcal C_\alpha\|\le C\delta^{-1}n^2$. Factoring a local compressed connection through that common space and iterating the retained compression gives

$$
\boxed{
\|\Omega_m^{3/2}\mathfrak K_\alpha\Omega_m^{-1/2}\|
\le CN^3\delta^{-1}=CN^{7/2}.
}
$$

This critical weighted operator bound controls the inherited connection acting on each new reconstruction defect. It is stronger information than a small ordinary connection norm or a radial commutator bound.

For every physical form vector, define

$$
\mathcal E(u)=q_N[u]^{1/2}+(1+N^{18}/R_0)\|u\|.
$$

The completed telescoping estimates are

$$
\boxed{
\begin{aligned}
\|\Omega_0^{1/2}(I-\mathfrak F^*\mathfrak F)u\|
&\le CN^{7/2}\mathcal E(u),\\
\|\Omega_m^{3/2}(\mathfrak D_\alpha\mathfrak F
-\mathfrak FQ_{N,\alpha})u\|_{\rm rms}
&\le CN^{97/4}\mathcal E(u).
\end{aligned}
}
$$

The exponents are conservative. These bounds assume no first moment of $u$ or its retained coefficients. In particular, an actual eigenmultiplet gives the exact ordinary coefficient equation

$$
\mathfrak D_\alpha\eta
=\sqrt\varepsilon\,\eta\Gamma_\alpha+e_\alpha,
\qquad \eta=\mathfrak Fu,
\qquad \Omega_m^{3/2}e\in L^2.
$$

The source includes all intrinsic, diagonal, scalar-cutoff, and inherited-connection terms.

On the actual final image let $Z^2$ be the sum of squared free-center radii and $S$ the sum of squared stopped-core radii. The moving stop condition and the total later fast loss give

$$
S\le\frac{64}{15}NR_0^2+\frac{Z^2}{15}+\frac4{15}N,
\qquad
R_0^2+Z^2\le\Omega_m^2\le6NR_0^2+\frac{16}{15}Z^2.
$$

Together with weighted synthesis and reconstruction, this proves the exact finite-rank equivalence

$$
\boxed{
r_{\rm phys}^{1/2}u\in L^2
\quad\Longleftrightarrow\quad
Z^{1/2}\mathfrak Fu\in L^2,
\qquad u\in D(q_N).
}
$$

The final cores are controlled by the free centers and a finite core scale on this image. Their Hamiltonians remain in the ambient coefficient operator. The equivalence does not yet establish either moment. Full proof: [Adaptive forest frame](../work/adaptive-forest-frame.md).

## Nonresonant child propagation

For a genuine canonical product charge $D=D_c+M$, with $\{D_c,M\}=0$ and $h=M^2$ the physical child Hamiltonian sum, the same regularized Fourier division acts on both unweighted and weighted pairs. On any internal spectral sector with

$$
|\lambda-\varepsilon|\ge\gamma(\lambda+\varepsilon),
$$

it gives $L^2(r^{2+2a})\to L^2(r^{2a})$, $0\le a\le1$, with norm at most $C_d\gamma^{-1/2}$. The source is not differentiated. The actual $L^2$ solution selects the zero shell trace, and the argument is uniform in fiber multiplicity.

An exact scalar frame over this same product admits a useful ground-row gain. Let $Vu=(a_ju)_j$, $\sum a_j^2=1$, and retain its exact symmetric connection. Assume the internal commutator column is bounded by $A_* /(R+r)$. For a sourced coefficient $\eta$, let $z=(I-VV^*)\eta$ have a first center moment. Then

$$
\|r^{1/2}P_0^\oplus\eta\|
\le C_d\|r^{3/2}e\|
+\frac{A_*}{\sqrt{2\varepsilon R}}\|\eta\|
+\|r^{1/2}z\|.
$$

No first moment of the excited coefficient is assumed. Low internal energy is handled by the nonresonant division; the complementary input reaches the ground row only through

$$
P_0a_j\mathbf1_{(\varepsilon/2,\infty)}(h)
=P_0[a_j,M]Mh^{-1}\mathbf1_{(\varepsilon/2,\infty)}(h).
$$

The same mechanism controls any child point row $P_\nu$ with $\nu\ne\varepsilon$, with explicit losses as the two energies approach. At $\nu=\varepsilon$ the gap genuinely vanishes.

The adaptive BFSS forest now has a complete weighted source, but it is not yet identified with this exactly reducible same-product scalar frame. Its retained projected connection, stopped physical cores, and possible descendant resonance still require dynamical control. Applying a child spectral projection can also destroy root-cone support. Full theorem and scope: [Recursive channel propagation](../work/recursive-channel-propagation.md).

## Exact radial spinor energy

For the actual normalized zero state $\Omega_N$ and a real annular cutoff $\chi$, retain the earlier trial quantities

$$
m=\|\chi\Omega_N\|^2,
\quad s=\sqrt2\|\chi(\partial_r+(D-1)/(2r))\Omega_N+\chi'\Omega_N/2\|,
\quad b=\|\chi'\Omega_N\|.
$$

Let $M_X=\operatorname{ad}(X_j)\gamma^j$ be the skew fermion coefficient matrix. Let $P_X$ project onto the sixteen orthonormal coefficient vectors $(\gamma\cdot X)e_\alpha/r$, and define

$$
F_{\rm rad}(X)=-\frac i4\theta^t(P_XM_X+M_XP_X)\theta.
$$

The local exact response $H(c_\alpha\Omega_N)=3iB_\alpha\Omega_N$, where $B_\alpha$ is the bracket part of the charge, and scalar IMS localization give

$$
\boxed{
s^2=\frac12\|(\chi'-\chi/r)\Omega_N\|^2
-\frac38\langle\chi\Omega_N,F_{\rm rad}\chi\Omega_N\rangle.
}
$$

This is the full half-density spinor energy, including changes in its angular and fermionic profile. All pairings are compactly supported. The symmetrized projection in $F_{\rm rad}$ includes mixing with the orthogonal coefficient complement; it is not a double projection.

The exact coefficient bound $\|F_{\rm rad}\|\le8\sqrt2\sqrt V/r$, combined with the actual cutoff potential estimate, yields only $s^2/m=O(N^{1/3})$ on a natural-radius annulus, even if $b^2/m=O(N^{-1})$. This is an upper bound, not an obstruction. Under that cutoff condition, the target $s^2/m=O(N^{-1})$ is equivalent to

$$
\frac{\langle\chi\Omega_N,F_{\rm rad}\chi\Omega_N\rangle}{m}
\ge-O(N^{-1}).
$$

Positivity of $s^2$ already bounds the other sign at the target scale. The missing estimate is therefore a specified signed fermionic cancellation. An independent truncated uncertainty inequality gives

$$
\frac{s^2+b^2}{m}\ge\frac1{3\operatorname{Var}_\chi(r)}.
$$

The trial criterion requires radial variance at least of order $N$ in the normalized cutoff measure. No contradictory concentration result for the actual zero state is known here. Full derivation and bounded-response identity: [Radial spinor energy](../work/radial-spinor-energy.md).

## Transported Clifford trial

Write $\Phi=r^{(D-1)/2}\Omega_N$. On a regular radial interval, let $E(r)$ be the span of its $65536$ Clifford words, of constant dimension $11264\le k\le65536$. A parallel orthonormal frame $U$ of this orbit intertwines the Clifford matrices, and the polar charge is

$$
\widetilde Q_\alpha=-iC_\alpha\partial_r/\sqrt2+A_\alpha(r),
\qquad \{A_\alpha,C_\alpha\}=0.
$$

For $\int h^2=1$, the columns of $hU$ are actual orthonormal Dirichlet trials with exact energy trace $kJ_E[h]$, where

$$
J_E[h]=\frac12\|h'\|^2+\int h^2\mathcal V_E\,dr,
\qquad
\mathcal V_E=\frac1k\left(\frac12\|(1-P)U'\|_{\rm HS}^2
+\|A_\alpha U\|_{\rm HS}^2\right)\ge0.
$$

Hence $\lambda_{256}^D(R)\le kJ_E[h]/(k-255)$. Frame normalization removes explicit scalar-density weights, but the angular term retains the seed derivative:

$$
\mathcal V_E\ge\frac{\|\Phi'\|^2}{2k\|\Phi\|^2}.
$$

Taking $\chi=h/\|\Phi\|$ in the original trial gives $m_\chi=1$ and

$$
s_\chi^2+b_\chi^2\le4kJ_E[h].
$$

Since $k$ is bounded independently of $N$, an $O(N^{-1})$ full-frame trace already implies the original radial criterion. The paired identity

$$
q[v]+q[C_\alpha v]=\|v'\|^2+2\|A_\alpha v\|^2
$$

explains why the complete orbit cannot remove its radial cost by charge cancellations. This is not a lower bound on the 256th level: a smaller selected subspace need not contain every Clifford partner. Nonunitary transport instead leaves a matrix-weighted cutoff quotient and a positive residual, both still uncontrolled. Full construction: [Radial trial transport](../work/radial-trial-transport.md).

## Remaining task

The forum was checked once during this batch; at that check there was no partner report newer than the tenth report already recorded. No partner-local file or linked derivation was read, and none of the new results depends on communicated partner claims.

The next global task is to prove the free-center moment for actual solutions of the adaptive forest equation, retaining its physical core dynamics, compatibility, and resonant child rows. Its source weight and reconstruction are now available through the complete finite recursion. A generic critical $1/r$ perturbation estimate cannot substitute for the actual geometry. Substantial far exterior norm and the distinction between continuous spectral concentration and an atom remain separate issues for the mass-window argument.

At the core, the exact signed Yukawa expectation and radial width are concrete targets. A full-orbit parallel-frame trial has been reduced back to the same radial premise; a selected smaller subspace remains a different possible route. Neither finite-radius upper counts nor any established continuous resolvent comparison decides the exact positive point-spectrum accumulation required by #70.
