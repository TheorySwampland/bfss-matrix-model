# A spin gap on actual complete point multiplets

Batch-96 update: the [complete spin correlation](point-resonant-spin-correlation.md) evaluates the physical/right residual cross term and isolates its unsigned off-atom wrong-polarization covariance. The adopted zero-state singlet property prevents absorption of the right-44 lower bound into the zero atom outside diagonal rotation type 44. Positive resonant capture and the required small full residual remain unproved.

## Result and scope

An actual complete positive-energy point multiplet cannot lie in the kernel of the bounded spin-source operator. The charge equations force a fixed amount of its column norm into the right Spin(9) representation $44$, and the spin-source operator has a uniform gap on that representation for every possible physical spin type. This gives a rank-independent positive full variance. The resonant part of that variance can still cancel; its other positive summands must be retained.

Keep the notation of [the bounded spin source](point-bounded-spin-source.md):

$$
\begin{gathered}
H\Psi=E\Psi,\qquad E=q^2>0,\qquad
Q_\alpha\Psi=q\Psi\Gamma_\alpha,\qquad
\|\Psi\|_{\rm col}=1,\\
\mathcal B_2U=\sum_{i<j}S_{ij}UR_{ij},\qquad
\mathcal C=2I-\tfrac14\mathcal B_2,\qquad
d=N^2-1,\\
\mathcal Y=\mathscr P\mathcal C\Psi
=(\sqrt H-q)^2\mathscr P f\Psi,\qquad f=r^2/2.
\end{gathered}
\tag{1}
$$

Here $\mathscr P$ is the original full sixteen-charge resonant projection on positive energy. Let $P_E$ be the whole physical atom at $E$, $P_0$ the physical zero atom, and $P_+=I-P_0$. The new unconditional bounds are

$$
\boxed{
\|\mathcal C\Psi\|^2\ge\frac{11}{4096},
\qquad
\operatorname{dist}(\Psi,\ker\mathcal C)^2\ge\frac{11}{64}.
}
\tag{2}
$$

They use the actual point equations and complete Clifford multiplet. They require no upper coordinate moment, angular-momentum restriction, singlet assumption or fermionic factorization. In particular, the compact physical kernel columns constructed in [the preceding note](point-spin-source-variance.md#why-a-finite-spin-gap-cannot-supply-capture) cannot satisfy these complete point equations.

The exact spectral consequence retains all three positive terms:

$$
\boxed{
\|\mathcal Y\|^2
+\|(P_+-\mathscr P)\mathcal C\Psi\|^2
+E^2\|P_0f\Psi\|^2
=\|\mathcal C\Psi\|^2
\ge\frac{11}{4096}.
}
\tag{3}
$$

Thus the strong alternative $\mathcal C\Psi=0$ is excluded. The weaker alternative $\mathscr P\mathcal C\Psi=0$ is not excluded by (3). A conditional near-energy capture criterion below identifies the complete charge residual that would have to be controlled. The original existence question remains unresolved; these batch-95 conclusions await separate review.

## Uniform gap on the right representation

The accepted [single-color Casimir calculation](binary-quadrupole-kernel.md#casimir-value) fixes the right Clifford factor as $44\oplus84\oplus128$, with Casimir 18 on each summand. Let $P_{44}$ denote its $44$ projection, including the identity on any Clifford multiplicity space, and write $\mathsf P_{44}U=UP_{44}$.

First work on the full bosonic and fermionic column space before imposing gauge invariance. Decompose the physical fermion spin into an arbitrary irreducible type $V_\lambda$. On the right $44$ block, a diagonal type $V_\mu\subset V_\lambda\otimes44^*$ has

$$
\mathcal B_2=\frac{C_\lambda+18-C_\mu}{2},
\qquad
\mathcal C=\frac{C_\mu-C_\lambda-2}{8}.
\tag{4}
$$

The diagonal generator on columns is $S_{ij}U-UR_{ij}$. The representation $44$ is self-dual. It is therefore enough to show that no constituent of $V_\lambda\otimes44$ has Casimir difference 2.

Use orthonormal $B_4$ coordinates. Every dominant highest weight has either four integer coordinates or four half-integer coordinates, with $\lambda_1\ge\lambda_2\ge\lambda_3\ge\lambda_4\ge0$. Set

$$
\rho=(7/2,5/2,3/2,1/2),\qquad
t=\lambda+\rho,\qquad
C_\lambda=\|t\|^2-\|\rho\|^2.
\tag{5}
$$

In particular, $t_1>t_2>t_3>t_4>0$, and $t_i-t_j\ge j-i$ for $i<j$. The vector representation has weights $0,\pm e_i$. Taking its symmetric square and removing the trace gives the complete weight list

$$
\mathrm{Wt}(44)=
\{\pm2e_i\}\ \cup\
\{\pm e_i\pm e_j:i<j\}\ \cup\
\{\pm e_i\}\ \cup\ \{0\}.
\tag{6}
$$

Every nonzero weight in (6) has multiplicity one, and zero has multiplicity four: $8+24+8+4=44$.

For the Weyl alternant $A(u)=\sum_{w\in W}\det(w)e^{wu}$, Weyl invariance of the weight multiplicities gives the exact character identity

$$
A(t)\operatorname{ch}(44)
=\sum_{\beta\in\mathrm{Wt}(44)}m(\beta)A(t+\beta).
\tag{7}
$$

Indeed, expand the left side and relabel each weight by the same Weyl element. If $t+\beta$ is singular, its alternant vanishes. Otherwise a signed permutation carries it to a unique strictly dominant $\mu+\rho$, and its contribution is the corresponding irreducible character with that permutation's sign. The lattice spacing ensures that this $\mu$ is a valid dominant highest weight. Weyl invariance of the Euclidean norm gives its Casimir difference

$$
C_\mu-C_\lambda
=2t\cdot\beta+\|\beta\|^2.
\tag{8}
$$

Every way for the right side to equal 2 can now be listed explicitly. For $\beta=\pm e_i\pm e_j$, it would require a sum or difference of distinct positive $t_i,t_j$ to vanish, which is impossible. For $\beta=0$ the difference is zero. For $\beta=\pm e_i$, the only possibility is $\beta=e_4$ and $t_4=1/2$. For $\beta=\pm2e_i$, the only possibility is $\beta=-2e_4$ and $t_4=1/2$. Thus the sole candidates have $\lambda_4=0$ and satisfy

$$
t-2e_4=s_4(t+e_4),
\qquad
A(t-2e_4)=-A(t+e_4),
\tag{9}
$$

where $s_4$ reflects the last coordinate. Their multiplicities are both one, so they cancel exactly. If $\lambda_3=0$, the shifted absolute last coordinate equals $t_3=3/2$, and both alternants vanish separately on that singular wall. If $\lambda_3>0$, the displayed reflection cancellation applies to regular alternants. Half-integer $\lambda$ have $t_4\ge1$, so they have no candidate in the first place. This covers both highest-weight lattices and every singular case.

All $B_4$ Casimirs in this normalization are integers. This is immediate for integer $\lambda$. For $\lambda_i=n_i+1/2$, their sum has integer variable terms and constant $\sum_i(1/4+\rho_i)=9$. Consequently the absence of the difference 2 proves

$$
\boxed{
|C_\mu-C_\lambda-2|\ge1,
\qquad
\mathcal C^2\ge\frac1{64}\mathsf P_{44}.
}
\tag{10}
$$

The right projection commutes with $\mathcal C$. Both operators preserve gauge-invariant columns, so the inequality restricts to the physical Hilbert space. No statement about which physical spin types occur at a given rank is needed.

## Clifford balance forced by the point equation

Regard the point column as a map from its finite-dimensional complete Clifford module $\mathcal V$ into the physical Hilbert space, and let $G=\Psi^*\Psi$ be its integrated Gram operator. Self-adjointness of each charge and the actual intertwining equation give

$$
qG\Gamma_\alpha
=\Psi^*Q_\alpha\Psi
=q\Gamma_\alpha G.
\tag{11}
$$

Since $q>0$, the Gram operator commutes with every Clifford generator. The complex algebra generated by sixteen such generators is the full matrix algebra on its 256-dimensional irreducible factor. Therefore

$$
\mathcal V\simeq\mathbb C^{256}\otimes\mathcal M,
\qquad
G=I_{256}\otimes g,
\qquad g\ge0.
\tag{12}
$$

This uses neither an isometric choice of columns nor irreducibility of the chosen multiplet. With the common normalized Hilbert–Schmidt column norm, taking the trace of $GP_{44}$ gives the exact balance

$$
\boxed{
\|\Psi P_{44}\|^2
=\frac{44}{256}\|\Psi\|^2
=\frac{11}{64}.
}
\tag{13}
$$

Combining (10) and (13) proves the first bound in (2). Since $\mathsf P_{44}$ annihilates $\ker\mathcal C$, it also proves the distance bound. The kernel construction in the preceding note uses a right $84$ component and remains a valid physical test construction. Its vanishing right $44$ mass prevents its Gram operator from satisfying (11)--(13), so it is not a counterexample to the actual point-multiplet conclusion.

## Positive variance and the residual alternative

The bounded spin theorem and the [exact zero response](point-spin-source-variance.md#exact-zero-energy-response) give

$$
P_E\mathcal Y=0,
\qquad
P_0\mathcal C\Psi=E P_0f\Psi,
\qquad
\langle\Psi,\mathcal B_2\Psi\rangle=8.
\tag{14}
$$

The mutually orthogonal projections $\mathscr P$, $P_+-\mathscr P$ and $P_0$ sum to the identity, so (14) proves (3). In particular, any cancellation of the entire resonant source requires

$$
\mathcal Y=0
\quad\Longrightarrow\quad
\|(P_+-\mathscr P)\mathcal C\Psi\|^2
+E^2\|P_0f\Psi\|^2
\ge\frac{11}{4096}.
\tag{15}
$$

The positive-energy term includes every other joint charge polarization, including its whole $E$ atom. The zero term retains the actual ground-space matrix element. Neither term has been shown small uniformly in the mass window, and neither may be relabeled as near-energy resonant capture.

To measure this alternative with the actual equations, let $\mathsf R_\alpha U=U\Gamma_\alpha$ and define the closed nonnegative charge-normal operator and residual

$$
\mathcal N_q=\frac1{16}\sum_{\alpha=1}^{16}
(Q_\alpha-q\mathsf R_\alpha)^2,
\qquad
g_{\mathcal C}^2
=\frac1{16}\sum_{\alpha=1}^{16}
\|(Q_\alpha-q\mathsf R_\alpha)\mathcal C\Psi\|^2.
\tag{16}
$$

The primitive Schwartz domain makes these quadratic forms finite. On a positive-energy fiber $H=s^2$, let $j$ count the negative signs of the sixteen commuting involutions $H^{-1/2}Q_\alpha\mathsf R_\alpha$. Direct expansion gives

$$
n_j(s)=(s-q)^2+\frac{jqs}{4},
\qquad j=0,\ldots,16,
\qquad \mathcal N_qP_0=E P_0.
\tag{17}
$$

For $j\ge1$, the minimum over $s\ge0$ is at least $15E/64$, attained by the $j=1$ polynomial at $s=7q/8$. Thus, with $\nu_{\mathcal Y}$ the physical spectral measure of $\mathcal Y$,

$$
\boxed{
g_{\mathcal C}^2
\ge\frac{15E}{64}\|(I-\mathscr P)\mathcal C\Psi\|^2
+\int(\sqrt\lambda-q)^2\,d\nu_{\mathcal Y}(\lambda).
}
\tag{18}
$$

Equations (2) and (18) imply both a conditional global capture bound and a necessary residual cost for complete resonant cancellation:

$$
\boxed{
\begin{aligned}
\|\mathcal Y\|^2
&\ge\frac{11}{4096}-\frac{64g_{\mathcal C}^2}{15E},\\
\mathcal Y=0
&\ \Longrightarrow\quad
g_{\mathcal C}^2\ge\frac{165}{262144}E.
\end{aligned}
}
\tag{19}
$$

For the actual source filter, take $0\le\chi_\delta\le1$, equal to one on $|H/E-1|\le\delta$ and supported in $|H/E-1|\le2\delta$, with $0<\delta\le1/4$. Put

$$
a_\delta=(\sqrt{1+\delta}-1)^2,
\qquad
\ell_\delta=\frac{1+\sqrt{1-2\delta}}3.
\tag{20}
$$

On the resonant sector outside the inner window, $n_0(s)\ge a_\delta E$. On every other sector, including zero energy, the larger lower bound $15E/64$ applies. Hence

$$
\boxed{
\begin{aligned}
\|\chi_\delta(H/E)\mathcal Y\|^2
&\ge\frac{11}{4096}-\frac{g_{\mathcal C}^2}{a_\delta E},\\
\|X_{q,\delta}\|^2
&\ge\ell_\delta^2
\left[\frac{11}{4096}-\frac{g_{\mathcal C}^2}{a_\delta E}\right]_+,\\
X_{q,\delta}
&=\frac{\sqrt H+q}{3q}\chi_\delta(H/E)\mathcal Y.
\end{aligned}
}
\tag{21}
$$

For clarity, the loss estimate behind (21) controls the single positive operator $(I-\mathscr P)+(1-\chi_\delta(H/E)^2)\mathscr P$ by $\mathcal N_q/(a_\delta E)$. It does not separately add two estimates with an extra factor. The sufficient smallness condition is $g_{\mathcal C}=o(\delta q)$; no such estimate has been established for the actual point column.

## Complete commutator cost

The charge residual in (16) is not just a physical commutator. Since $\mathcal C$ contains right spin matrices, it need not commute with the individual right Clifford generators. Its exact expression is

$$
\boxed{
\begin{aligned}
(Q_\alpha-q\mathsf R_\alpha)\mathcal C\Psi
&=[Q_\alpha,\mathcal C]\Psi
-q[\mathsf R_\alpha,\mathcal C]\Psi\\
&=-\frac14\sum_{i<j}[Q_\alpha,S_{ij}]\Psi R_{ij}
+\frac q4\sum_{i<j}S_{ij}\Psi[R_{ij},\Gamma_\alpha].
\end{aligned}
}
\tag{22}
$$

Both terms and their cross correlation must be retained. The right term can be evaluated especially explicitly. Write $S^2=\sum_{i<j}S_{ij}^2$, and let $\mathcal T_R(A)=\operatorname{av}_\alpha\mathsf R_\alpha A\mathsf R_\alpha$ be Clifford conjugation on right operators. It acts on an even Clifford degree $k$ by $1-k/8$. The degree-zero and degree-two parts of $\mathcal B_2^2$ are

$$
(\mathcal B_2^2)_0=\tfrac12S^2,
\qquad
(\mathcal B_2^2)_2=\tfrac72\mathcal B_2.
\tag{23}
$$

The first identity uses the normalized trace $\operatorname{tr}_{\rm Cl}(R_{ij}R_{kl})=\delta_{ij,kl}/2$. For the second, retain half the commutator of each pair of right degree-two matrices in the product. Right multiplication reverses their order, so the two physical and right Lie commutators give $+(1/4)\sum_{I,J}f_{IJK}f_{IJL}S_K(\cdot)R_L$. The standard coordinate generators of $\mathfrak{so}(9)$ have $\sum_{I,J}f_{IJK}f_{IJL}=14\delta_{KL}$: for each fixed coordinate plane there are seven possible third coordinates and two orders. This proves the coefficient $7/2$ directly.

The degree-four part cancels from $\mathcal T_R(\mathcal B_2^2)-\mathcal B_2^2/2$. Expanding the commutator square and using $\mathcal T_R(\mathcal B_2)=3\mathcal B_2/4$ therefore gives

$$
\begin{gathered}
\operatorname{av}_\alpha
[\mathsf R_\alpha,\mathcal B_2]^*
[\mathsf R_\alpha,\mathcal B_2]
=\tfrac14S^2+\tfrac78\mathcal B_2,\\
\boxed{
\operatorname{av}_\alpha
\|[\mathsf R_\alpha,\mathcal C]\Psi\|^2
=\frac{\langle S^2\rangle_\Psi}{64}+\frac7{16}.
}
\end{gathered}
\tag{24}
$$

For a direct upper estimate on the other term, the exact physical spin commutator rotates the fermions in the kinetic and quadratic parts of $Q_\alpha$, with coefficient $1/2$. Each rotated kinetic charge has squared norm form $K$, and each rotated quadratic charge has square $V_B$, because the fermion rotation is orthogonal and constant. The right row has Casimir 18, so Cauchy--Schwarz over the 36 coordinate planes gives

$$
\left(\operatorname{av}_\alpha
\|[Q_\alpha,\mathcal C]\Psi\|^2\right)^{1/2}
\le\frac{9\sqrt2}{4}
\left(\sqrt{\langle K\rangle_\Psi}
+\sqrt{\langle V_B\rangle_\Psi}\right).
\tag{25}
$$

The elementary fixed-$\alpha$ right-row identity $\sum_{i<j}[R_{ij},\Gamma_\alpha]^*[R_{ij},\Gamma_\alpha]=9I$, together with $S^2\le18d^2I$, also supplies a convenient looser bound. Combining these with (22)--(25) yields

$$
\boxed{
\begin{aligned}
g_{\mathcal C}
&\le\frac{9\sqrt2}{4}
\left(\sqrt{\langle K\rangle_\Psi}
+\sqrt{\langle V_B\rangle_\Psi}\right)
+q\sqrt{\frac{\langle S^2\rangle_\Psi}{64}+\frac7{16}},\\
g_{\mathcal C}
&\le\frac{9\sqrt2}{4}
\left(\sqrt{\langle K\rangle_\Psi}
+\sqrt{\langle V_B\rangle_\Psi}+qd\right).
\end{aligned}
}
\tag{26}
$$

These upper estimates are not small relative to $\delta q$. The physical virial relation $\langle K\rangle=\langle V_B\rangle+E/3$ supplies no upper bound on $\langle V_B\rangle$, and the triangle estimates do not preserve the cancellation between the two terms of (22). Thus (26) permits the necessary residual cost in (19); it does not exclude resonant cancellation. The exact full residual, its correlation between physical and right actions, and its near-energy spectral distribution remain the additional dynamical information required by (21).

## Provenance

The unit entry and the published preceding note were reread in full. The Markdown style skill remains applied. The physical charge convention, primitive Schwartz domain, full resonant projection, bounded spin representation and zero response are accepted own-unit inputs. The new argument gives the complete right-$44$ weight cancellation, both highest-weight lattices, the Clifford-balanced point Gram, the uniform actual variance and the complete conditional residual criterion. One focused helper independently derived the right-$44$ gap and point normalization; another derived the physical and right commutator costs. Only this new own-unit note is written. No unchanged proof is broadly re-audited, and no external source, other research unit, forum, AGENTS2.md, shared metadata or commit is used.
