# The selected core response

Nineteenth-batch continuation: [Ground polarization Ward identity](ground-polarization-ward.md) uses the actual zero state to improve the two-form response conditionally and extracts the remaining signed Yukawa combination. [Actual kernel transport](selected-kernel-transport.md) shows that the pure algebraic witness below cannot be an exact nonzero actual row field on an open region. The pointwise examples and algebraic kernel remain valid; neither continuation proves the required quantitative selected-energy bound.

Status: the rank-dependent part of the degree-six selected response is reduced to explicit bilinears between the radial Clifford factor and the total fermion polarization. All remaining contractions have a rank-independent inverse-square bound. The coefficient has both signs of order $(N^2-1)/r^2$, including where the cubic scalar invariant vanishes. A separate exact algebraic construction shows that the selected leading cancellation map can vanish with a nonzero common radial diagonal. Neither result determines the signed expectation on the actual BFSS zero state. This is a new derivation recorded on 2026-10-12, without a separate independent review.

## Convention

Retain the actual BFSS normalization and selected Cartan multipliers from [the selected charge cancellation](selected-charge-cancellation.md) and [the selected response transfer](selected-response-transfer.md). In particular,

$$
d=N^2-1,\qquad
C_\alpha=\frac{\sqrt2}{r}c_\alpha,\qquad
\{C_\alpha,C_\beta\}=2\delta_{\alpha\beta}.
\tag{1}
$$

The radial Clifford module is $S_{256}=44\oplus84\oplus128$, with projectors $\Pi_j$. The selected Cartan spaces have dimensions $n_j=450,1980,3900$, respectively. Their Hilbert--Schmidt orthonormal bases are denoted by $A_{j,a}$. Every selected multiplier has pure Clifford degree eight. Define

$$
\mathcal T_j(B)=\frac1{n_j}\sum_a A_{j,a}^*BA_{j,a},
\qquad
\mathcal P(B)=\sum_jj\,\mathcal T_j(B).
\tag{2}
$$

The letter $\mathcal P$ here denotes a matrix channel, not the coefficient-space projection $P_X$ of the preceding note. Since $\sum_aA_{j,a}^*A_{j,a}=(n_j/j)\Pi_j$, the map $\mathcal P$ is unital and completely positive. In particular, it is contractive in operator norm.

For an increasing spatial multi-index $I$ of length two or three, put

$$
Z_I=C^t\gamma^IC,\qquad
F_I=\sum_{A=1}^{d}(\theta^A)^t\gamma^I\theta^A.
\tag{3}
$$

Both matrices are anti-Hermitian. The $F_I$ are the total fermion bilinears and should not be confused with the Yukawa multiplier $F$ or its radial part $F_2$. Write $Z_{I,a,b}=\Pi_aZ_I\Pi_b$ and $\operatorname{Herm}T=(T+T^*)/2$.

The positive weighted degree-six response is

$$
\mathscr G_6=\sum_jj\,\mathscr O_j^{(6)}.
\tag{4}
$$

## Exact core coefficient

There is an exact decomposition

$$
\boxed{
\begin{aligned}
\mathscr G_6
={}&\frac1{64r^2}\operatorname{Herm}\left[
9\sum_{i<j}\bigl(Z_{ij}+\mathcal P(Z_{ij})\bigr)F_{ij}
-3\sum_{i<j<k}\bigl(Z_{ijk}+\mathcal P(Z_{ijk})\bigr)F_{ijk}
\right]+\mathscr E_6,\\
\|\mathscr E_6(X)\|
&\leq\frac{4200\sqrt{855}}{r^2}.
\end{aligned}
}
\tag{5}
$$

The displayed product order is part of the formula. For its anti-Hermitian factors, the Hermitian part of a product equals half their anticommutator. Thus the result remains valid when the radial and total bilinears do not commute.

Here is the contraction proof, including the rank-independent remainder. Let $\iota_\alpha$ denote exterior contraction in the normalized $C$ generators, and set

$$
S_I=\sum_{j,a}\frac{j}{n_j}A_{j,a}^*\iota_I A_{j,a},
\qquad
\iota_I=\iota_{\alpha_k}\cdots\iota_{\alpha_1}
\quad(I=\{\alpha_1<\cdots<\alpha_k\}).
\tag{6}
$$

For distinct $\alpha,\beta$, expansion of the two contractions gives

$$
S_{\alpha\beta}
=-\frac14\left[\mathcal P(C_\alpha C_\beta)+C_\alpha C_\beta\right].
\tag{7}
$$

The two intervening terms vanish because $A_{j,a}$ is supported in one Clifford chirality, so $A_{j,a}^*C_\gamma A_{j,a}=0$. The polynomial normalization $P_{j,a}=r^8A_{j,a}$ gives

$$
r^{-8}(P_{j,a})_{\alpha_1\cdots\alpha_k}
=\left(\frac{\sqrt2}{r}\right)^k\iota_I A_{j,a}.
\tag{8}
$$

Substitute (7)--(8) and the exact coefficient

$$
F^0_{\alpha\beta}
=-\frac{9i}{16}\sum_{i<j}(\gamma^{ij})_{\alpha\beta}F_{ij}
+\frac{3i}{16}\sum_{i<j<k}(\gamma^{ijk})_{\alpha\beta}F_{ijk}
\tag{9}
$$

into the first term of [the polynomial response, equation (16)](selected-charge-cancellation.md). This gives the explicit term in (5).

For $k\geq1$, expansion of $\iota_I$ has $2^k$ terms, each with coefficient of modulus $2^{-k}$. Exactly half have an odd number of $C$ generators between $A_{j,a}^*$ and $A_{j,a}$ and vanish after the sum. Each remaining term is, up to sign, $\mathcal P(C_J)C_{I\setminus J}/2^k$. Channel contractivity therefore gives

$$
\|S_I\|\leq\frac12.
\tag{10}
$$

With the actual distinct-index multipliers $K_I,L_I$ from the same polynomial response, the remainder is

$$
\mathscr E_6
=\operatorname{Herm}\left[
i\left(\frac{\sqrt2}{r}\right)^3\sum_{|I|=3}S_IK_I
-i\left(\frac{\sqrt2}{r}\right)^4\sum_{|I|=4}S_IL_I
\right].
\tag{11}
$$

These sums are over increasing charge-index sets. The already derived actual BFSS estimates are $\|K_I\|\leq\sqrt{855}\,r/\sqrt2$ and $|L_I|\leq\sqrt{855}\,r^2$. Equations (10)--(11) yield

$$
\|\mathscr E_6\|
\leq
\left[\binom{16}{3}+2\binom{16}{4}\right]\frac{\sqrt{855}}{r^2}
=\frac{4200\sqrt{855}}{r^2}.
\tag{12}
$$

No sum over color occurs in this remainder. At $r\asymp\sqrt{N^2-1}\,N^{-1/6}$ it is $O(N^{-5/3})$. Thus the previously coarse factor $d$ is isolated entirely in the displayed total fermion bilinears of (5).

## Exact branch coefficient

For spatial two-forms, the channel in (5) is

$$
\boxed{
Z_I+\mathcal P(Z_I)
=\frac79Z_{I,44,44}
+\frac56Z_{I,84,84}
+\frac56Z_{I,128,128}
-\frac1{6\sqrt{231}}\widetilde Z_{I,36}.
}
\tag{13}
$$

The last term is a second adjoint operator family in $\operatorname{End}(128)$. It is not a branchwise rescaling of the physical Spin(9) generator.

To define it, realize $128$ as the gamma-traceless vector-spinor and write

$$
P_{ij}=\delta_{ij}-\frac19\gamma^i\gamma^j.
\tag{14}
$$

For $q=(a,b)$ with $a<b$, define Hermitian operators

$$
\begin{aligned}
X_q&=P\bigl[i\delta_{ij}\gamma^{ab}\bigr]P,\\
Y_q&=P\bigl[i(\delta_{ia}\delta_{jb}-\delta_{ib}\delta_{ja})I_{16}\bigr]P,\\
J_q&=\frac12X_q+Y_q,\\
B_q&=\frac{J_q}{\sqrt2}=\frac{X_q+2Y_q}{\sqrt8},\\
W_q&=\frac{38Y_q-17X_q}{\sqrt{1848}}.
\end{aligned}
\tag{15}
$$

Here $J_q$ is the physical Spin(9) generator. The trace normalization is

$$
\operatorname{Tr}(B_qB_{q'})
=\operatorname{Tr}(W_qW_{q'})
=32\delta_{qq'},\qquad
\operatorname{Tr}(B_qW_{q'})=0.
\tag{16}
$$

In this convention $Z_{q,128,128}=-8\sqrt2\,iB_q$; define $\widetilde Z_{q,36}=-8\sqrt2\,iW_q$, extended by zero on $44\oplus84$.

For completeness, the two-form Gram matrix and highest-weight moment matrix in the $(X,Y)$ basis are

$$
H=\frac1{81}
\begin{pmatrix}
9472&736\\736&2080
\end{pmatrix},
\qquad
G=\frac1{36}
\begin{pmatrix}
4&1\\1&1
\end{pmatrix}.
\tag{17}
$$

For a unit highest-weight vector, the moments at $q=12,34,56,78$ are $(1,1,1,1)$ for $X$ and $(1,0,0,0)$ for $Y$. Both adjoint families are antisymmetric in a real realization. Averaging the selected highest-weight rank-one operator gives the Cartan-channel matrix $-H^{-1}G$. In the normalized $(B,W)$ basis it is

$$
\left.\mathcal T_{128}\right|_{36\oplus36}
=-\frac1{177408}
\begin{pmatrix}
231&\sqrt{231}\\
\sqrt{231}&109
\end{pmatrix}.
\tag{18}
$$

The adjoint multiplicities in $\operatorname{End}(44)$, $\operatorname{End}(84)$, and $\operatorname{End}(128)$ are $1,1,2$. They follow from the characters $\operatorname{Sym}^2(9)-1$, $\Lambda^3(9)$, and $9\otimes16-16$. On the first two branches the unique adjoint channel is fixed by the Casimir identity

$$
j\,\mathcal T_j(J)
=\left(1-\frac{C_{\mathrm{Cartan}(j)}}{2C_j}\right)J,
\qquad
C_j=18,\quad C_{\mathrm{Cartan}(44)}=44,\quad
C_{\mathrm{Cartan}(84)}=42.
\tag{19}
$$

Equations (18)--(19) prove (13).

For spatial three-forms, [the preceding channel calculation](selected-response-transfer.md#exact-cartan-channel) gives

$$
\boxed{
\begin{aligned}
Z_I+\mathcal P(Z_I)
={}&Z_{I,44,84}+Z_{I,84,44}
+\frac{19}{20}Z_{I,84,84}
+\frac{41}{42}Z_{I,128,128}\\
&-\frac{\sqrt{55}}{770}\widetilde Z_{I,84}.
\end{aligned}
}
\tag{20}
$$

The companion $\widetilde Z_{I,84}$ is defined using the normalized three-form $W_q$ in equations (14)--(16) of that note, with the same proportionality to $W_q$ as the actual $Z_{I,128,128}$ has to $B_q$. The second two-form and three-form copies in (13) and (20) must both be retained.

## Sharp coefficient growth

The explicit core in (5) has unavoidable pointwise coefficient size proportional to $d/r^2$. To see both signs, choose a nonzero configuration with only $X_9$ present and with $X_9$ in one color direction. Choose that direction as color one. Then

$$
C=\sqrt2\,\gamma^9\theta^1,\qquad
V=0,\qquad
\tau_{ijk}=0,\qquad
F_2=F_{\rm mix}=\mathcal Z=\mathcal W=0.
\tag{21}
$$

The Yukawa coefficient matrix annihilates the radial coefficient subspace here, because $\operatorname{ad}(X_9)X_9=0$; this also verifies $F_2=F_{\rm mix}=0$ in (21). The fermion module factors into one radial $256$-dimensional module and $d-1$ spectator color modules. Place the radial factor in a unit $44$ highest-weight vector, with $J_{12}=2$. Its only nonzero two-form moment is

$$
\langle Z_{12}\rangle=-16i.
\tag{22}
$$

Put every spectator color module in a $44$ highest-weight vector with the same orientation. Its only nonzero two-form moment is $\langle F_{12}\rangle=-8i$. Every three-form diagonal moment of the radial $44$ vanishes. The spectator contribution to (5) is consequently

$$
\frac{9}{64r^2}\frac79(-16i)(-8i)(d-1)
=-\frac{14(d-1)}{r^2}.
\tag{23}
$$

Reversing all spectator highest weights changes this sign. The one-color contribution and $\mathscr E_6$ are bounded by a universal constant times $r^{-2}$. Hence there are unit fermion vectors $\xi_\pm$ such that

$$
\boxed{
\langle\xi_\pm,\mathscr G_6(X)\xi_\pm\rangle
=\pm\frac{14(d-1)}{r^2}+O(r^{-2}),
}
\tag{24}
$$

with a remainder constant independent of $d$. At natural radius the leading term is of order $N^{1/3}$.

This is a statement about the actual BFSS multiplication coefficient on its full fermion fiber. The exhibited vectors are not claimed to be values of the physical zero state. In particular, a nongeneric configuration has stabilizers that can constrain the values of invariant sections. The calculation nevertheless rules out a rank-independent bound for the full coefficient matrix. Such a bound cannot replace the needed information about the actual zero-state expectation.

A direct upper bound, useful for comparison, follows from $\|Z_I\|\leq16$, $\|F_I\|\leq8d$, and channel contractivity:

$$
\|\mathscr G_6(X)\|
\leq\frac{2304d+4200\sqrt{855}}{r^2}.
\tag{25}
$$

Thus its linear dependence on $d$ is sharp up to constants. No extra rank factor is hidden in the contraction remainder.

## Square and its limitation

The scalar and signed polarization terms in [the projected potential Ward identity](selected-response-transfer.md#projected-potential-ward-identity) are

$$
\mathcal W=\frac{144}{r^2}\sum_{i<j<k}\tau_{ijk}^2,\qquad
\mathcal Z=\frac{i}{r^2}\sum_{i<j<k}\tau_{ijk}F_{ijk}.
\tag{26}
$$

They admit the exact square completion

$$
\boxed{
\mathcal W+9\mathcal Z
=\frac{144}{r^2}\sum_{i<j<k}
\left(\tau_{ijk}+\frac{i}{32}F_{ijk}\right)^2
+\frac9{64r^2}\sum_{i<j<k}F_{ijk}^2.
}
\tag{27}
$$

Each first square is nonnegative because $iF_{ijk}$ is Hermitian. The second sum is nonpositive. At a configuration with all $\tau_{ijk}=0$, these two sums cancel exactly. Keeping only one of them changes the identity and supplies no upper estimate for $\mathcal W+9\mathcal Z$.

More specifically, the combined multiplication coefficient from the positive weighted trial is

$$
\mathscr B
=\mathscr G_6+\frac57F_2
-\frac1{20}F_{84,84}
-\frac1{42}F_{128,128}
-\frac{\sqrt{55}}{770}\widetilde F_{2,128}
+\frac97\mathcal Z+\frac17\mathcal W.
\tag{28}
$$

At the configurations in (21), every term in (28) except $\mathscr G_6$ vanishes. Thus (24) applies to $\mathscr B$ itself. No pointwise upper bound of order $r^{-2}$ for this full coefficient can follow from completing only the scalar cubic-invariant square. A successful estimate at order $N^{-1}$ must use the state equation, correlations, or further Ward identities.

## Exact leading cancellation

There is also a useful distinction between the unresolved selected energy and the radial derivative. In [the selected Clifford trial](selected-clifford-trial.md#actual-clifford-twirl), the leading map is

$$
\mathcal L_\alpha(A)
=\sum_{\beta=1}^{16}[C_\beta,A]v_{\alpha\beta},
\qquad
v_{\alpha\beta}=D_{\alpha\beta}\Phi,
\qquad
v_{\alpha\alpha}=-\frac{i}{\sqrt2}\Phi',
\tag{29}
$$

with $v_{\alpha\beta}=-v_{\beta\alpha}$ for distinct labels. There is no algebraic estimate of the common diagonal by the collection of all selected maps based just on these row constraints.

Indeed, define the central pure degree-eight matrix

$$
K_8=21\Pi_{44}-11\Pi_{84}.
\tag{30}
$$

For any nonzero $u\in44\oplus84$, set

$$
v_{\alpha\beta}=K_8C_\beta C_\alpha u.
\tag{31}
$$

Then the off-diagonal rows are antisymmetric and every diagonal equals the same nonzero vector $K_8u$. For any pure Clifford degree-eight matrix $B$,

$$
\sum_{\beta=1}^{16}C_\beta B C_\beta=0.
\tag{32}
$$

This is the standard homogeneous-degree identity $\sum_\beta C_\beta B C_\beta=(-1)^\ell(16-2\ell)B$ at $\ell=8$. If $A=A_{j,a}$, then $AK_8=\rho_jA$, with $\rho_{44}=21$, $\rho_{84}=-11$, and $\rho_{128}=0$. Therefore

$$
\begin{aligned}
\sum_\beta C_\beta v_{\alpha\beta}
&=\left(\sum_\beta C_\beta K_8C_\beta\right)C_\alpha u=0,\\
\sum_\beta C_\beta A v_{\alpha\beta}
&=\rho_j\left(\sum_\beta C_\beta AC_\beta\right)C_\alpha u=0,
\end{aligned}
\qquad
\boxed{\mathcal L_\alpha(A_{j,a})=0.}
\tag{33}
$$

Thus the joint algebraic kernel includes a nonzero common diagonal, even when all three selected families are used simultaneously. This is a construction of allowed algebraic row data, not of actual BFSS commutant coefficients or an actual zero state. It proves that the known antisymmetry and common-diagonal identities alone cannot force a small radial derivative from small selected leading norms. Conversely, the selected route retains a real algebraic possibility of cancellation that a separate radial-derivative estimate would discard.

## Remaining ground-state premise

For the actual zero state and a real compact annular cutoff, the exact identity remains

$$
\sum_jj\,\mathfrak e_j
=\frac12\|(\chi'-8\chi/r)\Omega\|^2
+\langle\chi^2\mathscr B\rangle_\Omega
+\frac27\langle r\chi\chi'F_2\rangle_\Omega.
\tag{34}
$$

The scalar Gram denominator is $m=\|\chi\Omega\|^2=\sum_jjm_j$, and every energy on the left is nonnegative. Equations (5) and (12) now show that the contribution $\langle\chi^2\mathscr E_6\rangle_\Omega/m$ is already $O(N^{-5/3})$ on a fixed natural annulus. The terms still requiring control are the explicit total-fermion correlations in (5), the cubic-invariant response in (28), and the displayed cutoff source.

The coefficient witnesses (24) and (33) settle two distinct algebraic possibilities: the full response cannot be bounded at the desired scale uniformly over its fermion fiber, while its selected leading map can have exact cancellation of a nonzero radial diagonal. Neither witness fixes the actual signed expectation in (34). An $O(N^{-1})$ selected Dirichlet energy bound, and the separate exact positive-atom conclusion required by Physics Atlas #70, remain unproved.
