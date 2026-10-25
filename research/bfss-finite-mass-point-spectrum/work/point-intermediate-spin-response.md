# Intermediate spin response and the surviving correlation

Batch-99 update: the [exact grade-eight residual](point-grade-eight-residual.md) uses the whole-atom Ward identity to close the additional weighted coefficient as $\mathcal H_8=\mathcal B_8/4$. The physical and right grade-eight components have opposite coefficients and add in the full residual, yielding an exact orthogonal norm decomposition. The amplitude $\mathcal B_8$ itself and complementary response remain uncontrolled.

## Result and scope

The actual point multiplet supplies a closed grade-eight channel at its whole energy atom, but the overlap of the original symmetric spin source with that channel is a separate weighted physical covariance. The established mean identities do not evaluate that overlap. A quantitative source restriction nevertheless holds: at least $1/512$ of the squared symmetric-source norm lies outside this entire grade-eight channel. The remaining part need not be resonant.

There is also a concrete obstruction to eliminating the physical spin correlation using only scalar energy, Clifford balance and the Gauss constraint. Its genuine horizontal kinetic symbol depends on the shape of the bosonic momentum Gram matrix. Two regular physical configurations with equal scalar kinetic and potential energy give different coefficients. This is a statement about the actual physical principal symbol, not a counterexample made from a claimed point eigenstate.

Retain the actual complete primitive point multiplet and [symmetric spin representative](point-wrong-spin-energy.md):

$$
\begin{gathered}
H\Psi=E\Psi,\qquad E=q^2>0,\qquad
Q_\alpha\Psi=q\Psi\Gamma_\alpha,\qquad
\|\Psi\|_{\rm col}=1,\\
\mathcal C_*=\frac14I+\frac3{16}(\mathcal B_2+\mathcal B_3),
\qquad U_*=\mathcal C_*\Psi,
\qquad
\mathcal Y=\mathscr PU_*,\qquad U_0=P_0U_*,\\
K_AU=\sum_\alpha\theta_\alpha^A U\Gamma_\alpha,
\qquad K^2=\sum_AK_A^2,
\qquad
\mathcal C_*=\frac3{32}
\left[K^2-\left(8d-\frac83\right)I\right],
\quad d=N^2-1.
\end{gathered}
\tag{1}
$$

The preceding note proves the ambient gap $|\mathcal C_*|\ge1/16$ and the actual mean $\langle\mathcal C_*\rangle_\Psi=0$. It also proves $\|U_*\|^2\ge1/128$, with its resonant, zero and wrong components retained. No positive near-energy resonant capture is proved below. The original existence question remains unresolved; these batch-98 conclusions await separate review.

## An actual grade-eight point channel

On the right Clifford factor, let $P_{44},P_{84},P_{128}$ be the Spin(9) projections and choose right chirality $\Gamma_*$ to be $+1$ on $44\oplus84$ and $-1$ on $128$. Define

$$
\Omega_8=21P_{44}-11P_{84},
\qquad
\operatorname{tr}_{\rm Cl}\Omega_8=0,
\qquad
\operatorname{tr}_{\rm Cl}\Omega_8^2=\frac{231}{2}=:n_8,
\qquad \Omega_8P_{128}=0.
\tag{2}
$$

This is a pure Clifford degree-eight matrix. To see this without a choice of gamma basis, the multiplicity-free decomposition $44\oplus84\oplus128$ makes the right Spin(9)-invariant endomorphism space three-dimensional. Its degree-zero and degree-sixteen lines are $I$ and $\Gamma_*$. The displayed $\Omega_8$ is orthogonal to both and satisfies $\Gamma_*\Omega_8=\Omega_8$. Clifford degree projections are Spin(9) equivariant, while multiplication by $\Gamma_*$ exchanges degrees $k$ and $16-k$. The one remaining invariant line must therefore have degree eight. Two different complementary degrees would produce two additional invariant lines.

For every actual complete point column, Clifford balance gives

$$
\boxed{
\langle\Psi,\Psi\Omega_8\rangle=0,
\qquad
\|\Psi\Omega_8\|^2=n_8,
\qquad
P_E\Pi_8(\Psi\Omega_8)=\Psi\Omega_8.
}
\tag{3}
$$

Indeed, each degree-eight Clifford monomial has exactly eight negative joint charge signs when placed to the right of an intertwiner. Right multiplication commutes with $H$, so the resulting vector remains at the same whole physical atom. It is physical and Schwartz for the starting primitive column. This construction requires no diagonal-singlet premise. Because $\Omega_8$ commutes with right Spin(9) rotations, it also preserves the diagonal rotation type of the column. In particular, imposing $J_{ij}\Psi=\Psi R_{ij}$ does not remove this intermediate channel.

The construction extends to all multiplicities of the whole atom. Let $\mathscr I_E=\operatorname{Ran}(P_E\mathscr P)$ be its complete intertwiner space in column Hilbert space. For any $\Phi,\Xi\in\mathscr I_E$, self-adjointness of $Q_\alpha$ gives $[\Phi^*\Xi,\Gamma_\alpha]=0$. Hence

$$
\langle\Phi\Omega_8,\Xi\Omega_8\rangle
=n_8\langle\Phi,\Xi\rangle.
\tag{4}
$$

Thus $\Phi\mapsto\Phi\Omega_8/\sqrt{n_8}$ is an isometry with closed range, even if the whole atom has additional multiplicity. Writing $\mathsf R_{\Omega_8}U=U\Omega_8$, its range projection is

$$
\boxed{
\mathcal Q_8
=\frac2{231}\mathsf R_{\Omega_8}P_E\mathscr P\mathsf R_{\Omega_8},
\qquad
\mathcal Q_8\le P_E\Pi_8,
\qquad
(\mathcal Q_8U)P_{128}=0.
}
\tag{5}
$$

This is an actual subspace of the point atom, not a replacement spectral measure. Its vectors lie in the charge and Hamiltonian graphs because their energy is exactly $E$.

## The original source overlap remains a weighted covariance

The complete coefficient of the original symmetric source in this channel is the actual intertwiner

$$
\mathcal B_8=P_E\mathscr P(U_*\Omega_8),
\qquad
\boxed{
\|\mathcal Q_8U_*\|^2=\frac2{231}\|\mathcal B_8\|^2.
}
\tag{6}
$$

The coefficient along the particular column $\Psi\Omega_8$ is

$$
\boxed{
\begin{aligned}
\beta_{8,*}
&:=\langle\Psi\Omega_8,U_*\rangle
=\langle\Psi,\mathcal B_8\rangle\\
&=\frac3{16}\sum_{|I|=2,3}
\langle\Psi\Omega_8,S_I\Psi R_I\rangle
=\frac3{32}\langle\Psi\Omega_8,K^2\Psi\rangle.
\end{aligned}
}
\tag{7}
$$

The scalar terms in (1) vanish from this pairing by (3). The established point means fix

$$
\langle\mathcal B_2\rangle_\Psi=8,
\qquad
\langle\mathcal B_3\rangle_\Psi=-\frac{28}{3},
\qquad
\langle K^2\rangle_\Psi=8d-\frac83.
\tag{8}
$$

They do not evaluate the weighted covariance (7). More explicitly, in the compressed matrices $X_I=\Psi^*S_I\Psi$, the means in (8) test right Clifford degree two. The matrices $R_I\Omega_8$ in (7) have only degrees six, eight and ten. These are different Clifford trace components, and parity permits them. Thus those mean identities alone imply neither $\beta_{8,*}=0$ nor $\beta_{8,*}\ne0$. No construction here claims that arbitrary values of the compressed matrices are realized by an interacting point state.

Let $P_{\Psi\Omega_8}$ project onto the single displayed column. Its actual source contribution obeys

$$
\begin{gathered}
\|P_{\Psi\Omega_8}U_*\|^2
=\frac2{231}|\beta_{8,*}|^2,\\
(H-E)\mathcal Q_8U_*=0,
\qquad
\left\langle\mathcal Q_8U_*,m-\frac q3\Psi\right\rangle=0,
\qquad m=\operatorname{av}_\alpha M_\alpha\Psi\Gamma_\alpha,\\
\langle\mathcal Q_8U_*,\mathcal N_q\mathcal Q_8U_*\rangle
=2E\|\mathcal Q_8U_*\|^2,
\qquad
\mathcal N_q=\operatorname{av}_\alpha(Q_\alpha-q\mathsf R_\alpha)^2.
\end{gathered}
\tag{9}
$$

The middle equality uses the actual whole-atom identity $P_Em=q\Psi/3$. The last follows from $n_8(q)=2E$. Therefore centered Hamiltonian moments and the averaged curvature pairing do not see this component, whereas the charge-normal energy does see it. Its amplitude is still precisely the unknown physical coefficient in (6), not an assumed occupation.

There is a genuine restriction on how much of the source can be assigned to this channel. The operator $\mathcal C_*$ is even in the right Clifford generators, so it commutes with $P_{128}=(I-\Gamma_*)/2$. Complete-multiplet balance gives $\|\Psi P_{128}\|^2=1/2$. Since the whole range of $\mathcal Q_8$ has no such right component, the global spin gap proves

$$
\boxed{
\|(I-\mathcal Q_8)U_*\|^2
\ge\|U_*P_{128}\|^2
\ge\frac1{256}\|\Psi P_{128}\|^2
=\frac1{512}.
}
\tag{10}
$$

Thus the original symmetric source cannot concentrate entirely in this actual grade-eight point channel. The remainder in (10) can still occupy other wrong polarizations or atoms. This is not a lower bound for its resonant part.

For a diagonal-singlet input, there is a further useful scope distinction. If an output supersymmetry multiplet also has trivial Spin(9) rotation multiplicity, its invariant Clifford maps have exactly the three lines $I,\Omega_8,\Gamma_*$, corresponding to $\Pi_0,\Pi_8,\Pi_{16}$. A diagonal-singlet input does not prove this additional restriction on every output multiplet. No intermediate sector outside that restricted block is discarded here.

## Mandatory physical and right components cancel

There is an exact actual-point cancellation before any energy estimate. In the averaged row Hilbert space put

$$
\Xi_\alpha=\Psi\Gamma_\alpha,
\quad
A_\alpha=[Q_\alpha,\mathcal C_*]\Psi,
\quad B_\alpha=[\mathsf R_\alpha,\mathcal C_*]\Psi,
\quad Z_\alpha=A_\alpha-qB_\alpha,
\qquad \|\Xi\|_{\rm rms}=1.
\tag{11}
$$

Right Clifford conjugation satisfies $\mathcal T_R(\mathcal C_*)=3\mathcal C_*/4+I/16$. Together with $\langle\mathcal C_*\rangle=0$ and $Q_\alpha\Xi_\alpha=q\Psi$, self-adjointness gives

$$
\boxed{
\operatorname{av}_\alpha\langle\Xi_\alpha,A_\alpha\rangle=-\frac q{16},
\qquad
\operatorname{av}_\alpha\langle\Xi_\alpha,B_\alpha\rangle=-\frac1{16}.
}
\tag{12}
$$

Consequently the exact row decompositions are

$$
\begin{gathered}
A=-\frac q{16}\Xi+A^\perp,
\qquad B=-\frac1{16}\Xi+B^\perp,
\qquad Z=A^\perp-qB^\perp,\\
\|A\|_{\rm rms}^2=\frac E{256}+\|A^\perp\|_{\rm rms}^2,
\qquad
\|B\|_{\rm rms}^2=\frac1{256}+\|B^\perp\|_{\rm rms}^2.
\end{gathered}
\tag{13}
$$

The mandatory scalar components disappear from the full residual exactly. In particular, the positive lower bound $\|A\|^2\ge E/256$ cannot be substituted for a lower bound on $\|Z\|^2$. The transverse physical--right correlation remains essential.

## The surviving physical principal coefficient

The remaining physical commutator is not determined by scalar kinetic energy and the Clifford Gram, even after the Gauss constraint is imposed at principal order. This can be checked within the actual BFSS kinetic symbol.

At a nonzero bosonic momentum write $p_A\in\mathbb R^9$ for its spatial vector in color direction $A$, and define

$$
B_A=\gamma\cdot p_A,
\qquad G_{AB}=p_A\cdot p_B,
\qquad T=\operatorname{tr}G=|p|^2,
\qquad K=\frac T2>0,
\qquad
Q_\alpha^D(p)=\sum_{A,a}\theta_a^A B_{A,a\alpha}.
\tag{14}
$$

Here $K$ is the scalar kinetic energy of this symbol, not the operator $K^2$ in (1). Let $\Phi$ be any normalized complete kinetic Clifford intertwiner,

$$
Q_\alpha^D(p)\Phi=\sqrt K\,\Phi\Gamma_\alpha.
\tag{15}
$$

Such a finite-fermion column exists because $\{Q_\alpha^D,Q_\beta^D\}=2K\delta_{\alpha\beta}$. It is not asserted to be an interacting point state. The exact principal coefficient is

$$
\boxed{
\operatorname{av}_\alpha
\|[Q_\alpha^D(p),\mathcal C_*]\Phi\|^2
=\frac{9K}{256}
\left(15-14\frac{\operatorname{tr}(G^2)}{T^2}\right).
}
\tag{16}
$$

The following derivation retains arbitrary spectator multiplicity and both fermion parities. Define active CAR generators $\eta_\alpha=Q_\alpha^D/\sqrt T$. Orthogonal projection in the real fermion coefficient space gives

$$
\begin{gathered}
\{\eta_\alpha,\eta_\beta\}=\delta_{\alpha\beta},
\qquad \eta_\alpha\Phi=\Phi\Gamma_\alpha/\sqrt2,\\
\theta_a^A=\frac1{\sqrt T}\sum_xB_{A,ax}\eta_x+\xi_a^A,
\qquad \{\xi_a^A,\eta_x\}=0.
\end{gathered}
\tag{17}
$$

The complete intertwiner makes the active factor's trace the normalized Clifford trace. In a pairing with right $\Gamma_a\Gamma_c$, $a\ne c$, two spectator fermions compress to a Clifford scalar, while an active--spectator term contains Clifford volume times an odd matrix. Both have zero trace in this pairing. Thus, writing $i=(A,b)$ for a physical fermion index,

$$
\left\langle\theta_i\theta_j(\cdot)\Gamma_a\Gamma_c\right\rangle_\Phi
=\frac{-B_{i,a}B_{j,c}+B_{i,c}B_{j,a}}{4K},
\qquad a\ne c.
\tag{18}
$$

This proves that no spectator covariance is inserted into the coefficient in (16).

Put $\mathcal B=\mathcal B_2+\mathcal B_3$. Completeness of the 120 skew spatial gamma matrices gives

$$
\begin{gathered}
[Q_\alpha^D,\mathcal B]
=\sum_{a<b}L_{\alpha;ab}(\cdot)\Gamma_a\Gamma_b,\\
L_{\alpha;ab}=\sum_A
(\theta_a^AB_{A,b\alpha}-\theta_b^AB_{A,a\alpha}),
\qquad L_{\alpha;ba}=-L_{\alpha;ab}.
\end{gathered}
\tag{19}
$$

Because the momentum coefficients commute, disjoint index pairs have zero fermionic anticommutator. The right degree-four part of the squared row therefore vanishes. Its scalar part is $15K$, and the right degree-two remainder is

$$
\mathcal R_2^{(2)}
=\operatorname{av}_\alpha\sum_{a<c}\sum_{b\ne a,c}
[L_{\alpha;ab},L_{\alpha;bc}](\cdot)\Gamma_a\Gamma_c.
\tag{20}
$$

For completeness, set

$$
J_{ab;\alpha x}=\sum_A
(B_{A,b\alpha}B_{A,ax}-B_{A,a\alpha}B_{A,bx}).
\tag{21}
$$

Equation (18) then gives a finite trace contraction,

$$
\langle\mathcal R_2^{(2)}\rangle_\Phi
=\frac1{32K}\sum_{\alpha,a<c}\sum_{b\ne a,c}
\left[-J_{ab;\alpha a}J_{bc;\alpha c}
+J_{ab;\alpha c}J_{bc;\alpha a}\right]
=-7\frac{\operatorname{tr}(G^2)}T.
\tag{22}
$$

The last equality uses $\operatorname{tr}(B_AB_B)=16G_{AB}$ and $\operatorname{tr}(B_AB_BB_AB_B)=16(2G_{AB}^2-|p_A|^2|p_B|^2)$. In the unrestricted $a,b,c$ sum, the first $JJ$ contraction is $-16T^2$, and the second is $-224\operatorname{tr}(G^2)-16T^2$; restriction to $a<c$ gives $-112\operatorname{tr}(G^2)$ for the numerator in (22). Multiplying $15K+\langle\mathcal R_2^{(2)}\rangle$ by $9/256$ proves (16).

## Horizontal realization and its precise limitation

Choose trace-orthonormal $SU(2)$ color generators $T_1,T_2,T_3$ and the regular physical configuration $X_1=T_1$, $X_2=T_2$, with the other $X_i$ zero. Its joint centralizer is the center. Consider the two covectors

$$
\begin{array}{c|cc|c|c}
&p_1&p_2&T&\operatorname{tr}(G^2)/T^2\\ \hline
\text{first}&T_1&0&1&1\\
\text{second}&T_1/\sqrt2&T_2/\sqrt2&1&1/2.
\end{array}
\tag{23}
$$

Both satisfy the genuine principal Gauss condition $\sum_i[X_i,p_i]=0$. They have the same $K=1/2$ and the same scalar $V_B(X)$ at the same configuration. Their complete kinetic Clifford Grams obey (15), but the factors in parentheses in (16) are respectively $1$ and $8$.

These are symbols of actual physical-core columns. Choose a smooth local slice at the regular orbit, prescribe the displayed covector as the derivative of a scalar phase on that slice, and extend the phase gauge invariantly. A local complete kinetic Clifford frame can be chosen smoothly near either nonzero covector. Multiply it by a compact slice bump and extend the fermion column gauge equivariantly along the compact orbit. This produces physical smooth compact columns, and a large phase parameter realizes the displayed kinetic principal coefficients. Connection and potential terms have lower differential order and do not change that coefficient.

Thus the right degree-two correlation cannot be removed by an operator identity that uses only the scalar principal kinetic energy, the Clifford Gram and a Gauss multiplier. This conclusion does not exclude an additional identity that uses the full interacting point equations and their global correlations. The columns used for the symbol test are not claimed to be point eigenstates.

## Remaining response and provenance

The actual grade-eight source coefficient is the weighted intertwiner $\mathcal B_8$ in (6), not merely the existence of an allowed state. Its value is not determined by the established mean identities. The source restriction (10) rules out concentration in that whole channel but leaves other intermediate wrong responses. The mandatory physical and right row components cancel exactly in (13), and the horizontal coefficient law (16) shows why a scalar or Gauss-only replacement of the remaining physical correlation fails. All intermediate wrong sectors and whole energy atoms remain in the problem; near-energy resonant capture and exterior occupation are still unproved.

The unit entry was reread in full. The Markdown style skill remains applied. Accepted own-unit inputs are the complete physical point intertwiner, primitive regularity, right Spin(9) decomposition, whole-atom Ward identity, and the proved symmetric spin gap. Two focused helpers derived the invariant grade-eight coefficient and the horizontal kinetic contraction. The route lead extended the grade-eight construction to a closed whole-atom channel and retained its exact source projection. Only this new own-unit note is written. No unchanged proof is broadly re-audited, and no external search, other research unit, forum, AGENTS2.md, shared metadata or commit is used.
