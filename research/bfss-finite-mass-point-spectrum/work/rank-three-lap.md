# Rank-three reduced limiting absorption

## Result

This note combines the actual [positive commutator](rank-three-positive-commutator.md), the repaired [commutator regularity](rank-three-commutator.md), and the preceding [point decay](rank-three-point-decay.md). It records the finite-point reduction and abstract-theorem application separately from those physical estimates. The derivation is new in the twenty-first batch and remains pending independent review.

Let $H=H_3$ be the original physical SU(3) Hamiltonian, let $R=\langle|X|\rangle$, and put

$$
\mathcal T_2=\sigma_{\rm pp}(H_2)\cap(0,\infty).
\tag{1}
$$

Choose a compact interval $I\Subset(0,\infty)\setminus\mathcal T_2$ and a slightly larger positive nonthreshold buffer $I_0$. Let $P$ be the true finite point projection of $H$ on $I_0$, and let $\Pi=1-P$. Then, for every $s>1/2$,

$$
\boxed{
\sup_{\lambda\in I,\ 0<|\eta|\le1}
\left\|R^{-s}\Pi(H-\lambda-i\eta)^{-1}\Pi R^{-s}\right\|<\infty.
}
\tag{2}
$$

The two boundary values exist in operator norm and are locally norm-continuous on $I$, including energies of the removed parent atoms. The same statement holds with the full continuous spectral projection $P_c(H)$ in place of $\Pi$, without assuming that $P_c(H)$ preserves a weighted space. The operator has no singular continuous spectrum at positive energy, including at the countable child threshold set. All Spin(9) types and both fermion parities are included.

This is a fixed-rank result. It supplies no uniform constant at $\mathcal T_2$, at zero energy, or as rank increases; it excludes neither positive atoms nor the sequence asked for in Physics Atlas #70.

## Physical input

The repaired observable is $A=A_\kappa$, with a broad physical construction filter $\Phi_0$, compact center filter $\kappa(K_c)$, and a separate narrow nonthreshold test filter. Its self-adjoint closure has a bounded first commutator $C=i[H,A]$. The physical calculations give

$$
H\in C^1(A),\qquad
\|e^{itA}Ce^{-itA}-C\|\le C_\delta|t|^\delta,
\qquad 0<\delta<\tfrac12,
\tag{3}
$$

and a Mourre estimate modulo compact on the prescribed nonthreshold window. They also give the position mapping

$$
A:L^2_q\longrightarrow L^2_{q-1},\qquad q=1,2,
\qquad
L^2_2\subset D(A^2),\quad
\|A^2u\|\le C\|R^2u\|.
\tag{4}
$$

Here $L^2_q=D(R^q)$ with its weighted norm. The bounded child escape correction in (4) does not require a child-position moment. Its near cutoff is on both sides of $\kappa B\kappa$; on that cutoff the parent radius is comparable to the center radius. The child operator $B$ commutes with center weights, while $\kappa$ preserves them. The actual frame and outer physical filter retain the position bounds.

The preceding point theorem gives $P:L^2\to L^2_2$, since $2<5/2$. Thus

$$
P\mathcal H\subset D(A^2),\qquad AP,A^2P\in\mathcal B(\mathcal H),
\tag{5}
$$

with finite-rank ranges. These are estimates on actual parent eigenspaces, not on a product-model point projection.

## Finite-point reduction

Define on $D(A)$

$$
A^\sharp=\Pi A\Pi+PAP=A+F,
\qquad F=-PA-AP+2PAP.
\tag{6}
$$

The bounded finite-rank symmetric perturbation makes $A^\sharp$ self-adjoint on $D(A)$, and $P$ reduces it. From (5), both $P\in C^2(A)$ and $F\in C^1(A)$ follow by expanding the finite-rank commutators. For example,

$$
[A,F]=PA^2-A^2P+2APAP-2PAPA
\tag{7}
$$

has a bounded extension. Since $[H,P]=0$, the first commutator can be calculated on resolvents without asking that $HAP$ have an $A$-domain:

$$
\boxed{
C^\sharp=i[H,A^\sharp]
=C-PC-CP+2PCP=\Pi C\Pi+PCP.
}
\tag{8}
$$

Equations (3) and (5) give $C^\sharp\in C^\delta(A)$. A bounded perturbation of a self-adjoint generator obeys, for every bounded $B$,

$$
\|e^{itA^\sharp}Be^{-itA^\sharp}-e^{itA}Be^{-itA}\|
\le2|t|\|F\|\|B\|.
\tag{9}
$$

Consequently $C^\sharp\in C^\delta(A^\sharp)$. The resolvent commutator is $-R_zC^\sharp R_z$, with $R_z=(H-z)^{-1}$; it is also $C^\delta(A^\sharp)$. This proves

$$
H\in C^{1+\delta}(A^\sharp)\subset C^{1,1}(A^\sharp).
\tag{10}
$$

The last inclusion follows by integrating the $O(|t|^{1+\delta})$ second difference against $dt/t^2$. Restricting the two reducing operators to $\Pi\mathcal H$ gives a self-adjoint pair

$$
H_{\rm red}=H|_{\Pi\mathcal H},\qquad
A_{\rm red}=(\Pi A\Pi)|_{\Pi\mathcal H},\qquad
H_{\rm red}\in C^{1+\delta}(A_{\rm red}).
\tag{11}
$$

The physical positive-commutator proof gives a local strict estimate for this pair at each energy of $I$. In detail, $E_J(H)\Pi$ shrinks strongly to zero as $J$ shrinks to any fixed energy in the buffer. The compact remainder therefore becomes norm-small after compression, while the positive coefficient persists. This remains true when the energy was an atom of the original operator, because its full point eigenspace was removed. A finite cover gives finitely many local strict estimates; no strict estimate for a union of intervals is inferred by adding them.

## Abstract theorem and physical weight

The external input is Sahbani, [*The conjugate operator method for locally regular hamiltonians*, J. Operator Theory 38 (1997), 297–322](https://jot.theta.ro/jot/archive/1997-038-002/1997-038-002-005.html), Theorems 0.1 and 0.2, p. 299, with the definitions on pp. 298 and 300–301. The original scanned pages were inspected. The first theorem gives the local Besov limiting-absorption bound under strict conjugacy and $C^{1+0}$ regularity. The second gives norm-Hölder boundary values between the conjugate-operator Sobolev spaces when the stronger $C^{1+\alpha}$ regularity is available. No $C^2$ assumption is imported.

For any $s>1/2$, choose $1/2<t<\min\{s,1/2+\delta\}$, so that $\alpha=t-1/2<\delta$. Equations (10)–(11) meet both theorem hypotheses. The Sobolev/Besov embeddings and a finite local cover yield

$$
\sup_{\lambda\in I,\ 0<|\eta|\le1}
\|\langle A_{\rm red}\rangle^{-s}
(H_{\rm red}-\lambda-i\eta)^{-1}
\langle A_{\rm red}\rangle^{-s}\|<\infty,
\tag{12}
$$

with norm-continuous boundary values.

For $0\le s\le1$, (4), the boundedness of $F$, and interpolation give

$$
\langle A^\sharp\rangle^sR^{-s}\in\mathcal B(\mathcal H).
\tag{13}
$$

The restriction of $\langle A^\sharp\rangle$ to $\Pi\mathcal H$ is $\langle A_{\rm red}\rangle$. Insert (13) on both sides of (12) to obtain (2) for $1/2<s\le1$. Larger position exponents follow by bounded additional position multipliers. This argument never commutes $R$ through $P$.

To replace $\Pi$ by $P_c(H)$, take $I_0$ with a positive distance from $I$ to its complement. The difference $\Pi-P_c(H)$ is a spectral projection supported outside $I_0$. Its resolvent is uniformly bounded and norm-continuous near $I$ on the unweighted Hilbert space, so it has the same elementary property after the bounded position weights are added. No weighted mapping theorem for that projection is needed.

## Spectral consequence and limit

The strict local theorem excludes singular continuous spectrum on $(0,\infty)\setminus\mathcal T_2$. The child point spectrum has finite total multiplicity on every compact positive interval by the preceding rank-two theorem, hence $\mathcal T_2$ is countable and locally finite in $(0,\infty)$. A continuous spectral measure gives zero mass to a countable set. Therefore

$$
\boxed{\sigma_{\rm sc}(H_3)\cap(0,\infty)=\varnothing.}
\tag{14}
$$

This last step supplies no limiting-absorption estimate at a child threshold. The existing positive-atom moment and finite-multiplicity results remain compatible with (2) and (14). For the SU(4) $3+1$ induction, child energies range through zero and through the SU(2) point thresholds; constants controlled only on the compact nonthreshold sets used here do not yet cover that range. A complete higher-rank first moment and uniform exclusion in the shrinking $N^{-1}$ energy window remain open.
