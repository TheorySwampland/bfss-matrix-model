# The complete spin residual and its curvature correlation

Batch-97 update: the [wrong-spin energy theorem](point-wrong-spin-energy.md) evaluates the entire all-minus curvature covariance and gives moment-free graph bounds for its actual off-atom quadratic response. The pure-wrong column has only the whole energy atom in that sector. An explicit physical-energy Gram and a stronger symmetric spin variance retain every intermediate wrong sector; near-energy resonant capture remains open.

## Result and scope

The physical and right-Clifford terms of the spin residual have an exact cross correlation. Its coefficient can be evaluated without a triangle inequality: the remaining observable is a specified spin--curvature covariance. Its resonant and zero-energy contributions are positive and explicit; only its off-atom wrong-polarization contribution has no known sign. A separate rotation selection rule shows exactly which point-multiplet component can send the right-$44$ spin gap into the physical zero atom.

Retain the actual complete primitive point multiplet and [bounded spin source](point-bounded-spin-source.md): $H\Psi=E\Psi$, $E=q^2>0$, $Q_\alpha\Psi=q\Psi\Gamma_\alpha$, and $\|\Psi\|_{\rm col}=1$. Write

$$
\begin{gathered}
\mathcal B_rU=\sum_{|I|=r}S_IUR_I\quad(r=2,3),
\qquad \mathcal C=2I-\tfrac14\mathcal B_2,
\qquad d=N^2-1,\\
U=\mathcal C\Psi,\qquad
\mathcal Y=\mathscr PU,\qquad
U_0=P_0U,\qquad U_{\rm wrong}=(P_+-\mathscr P)U,\\
m=\operatorname{av}_\alpha M_\alpha\Psi\Gamma_\alpha,
\qquad
W=\mathscr P(m-q\Psi/3)
=\frac{\sqrt H+q}{3}\mathcal Y.
\end{gathered}
\tag{1}
$$

Here $\mathscr P$ remains the full sixteen-charge resonant projection, $P_0$ is the actual zero atom, $P_+=I-P_0$, and $P_E$ is the whole physical atom at $E$. Define

$$
\begin{gathered}
A_\alpha=[Q_\alpha,\mathcal C]\Psi,
\qquad B_\alpha=[\mathsf R_\alpha,\mathcal C]\Psi,
\qquad \mathsf R_\alpha T=T\Gamma_\alpha,\\
a^2=\operatorname{av}_\alpha\|A_\alpha\|^2,
\quad b^2=\operatorname{av}_\alpha\|B_\alpha\|^2,
\quad u^2=\|U\|^2,
\quad h=\operatorname{Re}\langle U,m\rangle,\\
g_{\mathcal C}^2
=\operatorname{av}_\alpha\|A_\alpha-qB_\alpha\|^2.
\end{gathered}
\tag{2}
$$

The new exact correlation is

$$
\boxed{
\begin{aligned}
\operatorname{Re}\operatorname{av}_\alpha
\langle A_\alpha,B_\alpha\rangle
&=qb^2-\frac q2u^2+\frac34h,\\
g_{\mathcal C}^2
&=a^2+E(u^2-b^2)-\frac{3q}{2}h,
\qquad
b^2=\frac{\langle S_2^2\rangle_\Psi}{64}+\frac7{16},
\quad S_2^2=\sum_{i<j}S_{ij}^2.
\end{aligned}
}
\tag{3}
$$

This is an identity for the complete residual, including its right action. It is not a small bound for that residual. The positive [complete-multiplet variance](point-multiplet-spin-gap.md) is retained throughout; it is not assigned to the resonant part. Positive near-energy capture and the original existence question remain unresolved. These batch-96 conclusions await separate review.

## Evaluation of the cross term

Use the actual physical spin commutator and right Clifford relation

$$
\begin{gathered}
[Q_\alpha,S_{ij}]
=-\frac i2\sum_A(\theta^A)^t\gamma^{ij}B_Ae_\alpha,
\qquad
[R_{ij},\Gamma_\alpha]
=-\frac i2\sum_\beta\gamma^{ij}_{\alpha\beta}\Gamma_\beta,\\
B_A=\sum_i\gamma^ip_i^A
-\sum_{i<j}\gamma^{ij}[X_i,X_j]^A.
\end{gathered}
\tag{4}
$$

The complete two-form gamma sum has coefficients $-20$ on $\gamma^i$ and $-8$ on $\gamma^{ij}$, as derived in the bounded spin note. Substituting (4) into the nested commutator and keeping the normalized sixteen-charge average gives

$$
\boxed{
\operatorname{av}_\alpha
[Q_\alpha,[\mathsf R_\alpha,\mathcal C]]\Psi
=-\frac14\left(5(q\Psi-m)+2m\right)
=-\frac{5q}{4}\Psi+\frac34m.
}
\tag{5}
$$

In particular the quadratic charge part is not replaced by a scalar expectation. The factor on the left before the gamma sandwich is $1/256$: one $1/16$ comes from the charge average, and another from the two commutators and the coefficient of $\mathcal C$.

The right Clifford conjugation mean $\mathcal T_R$ acts on degree two by $3/4$. Since $\mathcal C=2I-\mathcal B_2/4$, this gives

$$
\mathcal T_R(\mathcal C)=\tfrac34\mathcal C+\tfrac12I,
\qquad
\operatorname{av}_\alpha
[\mathsf R_\alpha,[\mathsf R_\alpha,\mathcal C]]
=\tfrac12\mathcal C-I.
\tag{6}
$$

Put $T_\alpha=Q_\alpha-q\mathsf R_\alpha$. Then $T_\alpha\Psi=0$ and $T_\alpha U=A_\alpha-qB_\alpha$. Move this self-adjoint $T_\alpha$ in the cross pairing, using primitive Schwartz regularity for every displayed product:

$$
\begin{aligned}
\operatorname{Re}\operatorname{av}_\alpha
\langle A_\alpha,B_\alpha\rangle
={}&qb^2
+\operatorname{Re}\left\langle U,
\operatorname{av}_\alpha[Q_\alpha,[\mathsf R_\alpha,\mathcal C]]\Psi
\right\rangle\\
&-q\operatorname{Re}\left\langle U,
\operatorname{av}_\alpha[\mathsf R_\alpha,[\mathsf R_\alpha,\mathcal C]]\Psi
\right\rangle.
\end{aligned}
\tag{7}
$$

The actual spin Ward identity gives $\langle\Psi,\mathcal B_2\Psi\rangle=8$, hence $\langle U,\Psi\rangle=0$. Inserting (5)--(6) proves the first line of (3), and expanding $\|A-qB\|^2$ proves the second. The stated value of $b^2$ is the exact right-commutator contraction from the preceding note, rather than its operator-norm upper bound.

## The signed term and every spectral component

The physical Ward identity and the exact zero response give

$$
\mathscr Pm=W+\tfrac q3\Psi,
\qquad P_0m=\tfrac q3U_0,
\qquad P_Em=\tfrac q3\Psi,
\qquad P_E\mathcal Y=0.
\tag{8}
$$

The third equality concerns the entire physical energy atom. Let $\nu_{\mathcal Y}$ be the physical spectral measure of $\mathcal Y$, and define

$$
\begin{gathered}
U_{\rm wrong}^{\rm off}=(I-P_E)U_{\rm wrong},
\qquad m_{\rm wrong}=(P_+-\mathscr P)m,\\
h_{\rm wrong}
=\operatorname{Re}\langle U_{\rm wrong}^{\rm off},m_{\rm wrong}\rangle.
\end{gathered}
\tag{9}
$$

Orthogonality of the complete physical projections and (8) yield

$$
\boxed{
h=\frac13\int_{(0,\infty)}(\sqrt\lambda+q)\,d\nu_{\mathcal Y}(\lambda)
+\frac q3\|U_0\|^2+h_{\rm wrong}.
}
\tag{10}
$$

The first two terms are nonnegative. The wrong-polarization component of $U$ at the whole $E$ atom contributes nothing to $h_{\rm wrong}$, because $m_{\rm wrong}$ has no mass there. That component still contributes to $u^2$ and $g_{\mathcal C}^2$; it is not removed from either quantity.

There is an actual curvature cost for the remaining covariance. Write $R_\alpha=M_\alpha\Psi-q\Psi\Gamma_\alpha/3$, $R_{\rm av}=\operatorname{av}_\alpha R_\alpha\Gamma_\alpha=m-q\Psi/3$, and

$$
\ell=\operatorname{av}_\alpha\|R_\alpha\|^2
=\langle V_B\rangle_\Psi-\frac E9,
\qquad
\mathcal J_R=\operatorname{av}_\alpha
\|R_\alpha\Gamma_\alpha-R_{\rm av}\|^2\ge0.
\tag{11}
$$

The expression for $\ell$ uses $M_\alpha^2=V_B$ and the whole-atom Ward identity. The ordinary variance identity for the sixteen vectors, followed by the orthogonal spectral split, gives

$$
\boxed{
\begin{aligned}
\ell&=\|W\|^2+\frac E9\|U_0\|^2
+\|m_{\rm wrong}\|^2+\mathcal J_R,\\
|h_{\rm wrong}|
&\le\|U_{\rm wrong}^{\rm off}\|
\sqrt{\ell-\|W\|^2-\frac E9\|U_0\|^2-\mathcal J_R}.
\end{aligned}
}
\tag{12}
$$

Every quantity is evaluated on the actual point column. No auxiliary response measure is substituted. The square root is nonnegative by the first line. There is no uniform upper bound for $\ell$ in the mass window, so (12) supplies no small wrong-polarization covariance.

Combining (3) and (10) displays the complete unresolved balance:

$$
\boxed{
g_{\mathcal C}^2
=a^2+E(u^2-b^2)
-\frac q2\int(\sqrt\lambda+q)\,d\nu_{\mathcal Y}(\lambda)
-\frac E2\|U_0\|^2
-\frac{3q}{2}h_{\rm wrong}.
}
\tag{13}
$$

The scalar virial identity $\langle K\rangle=\langle V_B\rangle+E/3$ does not determine $a^2$ or $h_{\rm wrong}$. In particular, it does not permit either of the last two spectral sectors to be dropped. The sufficient near-energy capture condition from the preceding note remains $g_{\mathcal C}=o(\delta q)$, and (13) identifies the actual correlation needed to test it.

## A complete averaged source bound in the mass window

The nested commutator also gives an exact vector identity before any resonance projection. From (5)--(6),

$$
\boxed{
R_{\rm av}
=\frac43\operatorname{av}_\alpha
T_\alpha B_\alpha+\frac{2q}{3}U.
}
\tag{14}
$$

For its proof, $T_\alpha B_\alpha=[Q_\alpha,[\mathsf R_\alpha,\mathcal C]]\Psi-q[\mathsf R_\alpha,[\mathsf R_\alpha,\mathcal C]]\Psi$. The remaining scalar term is exactly $q\Psi/3$, which is subtracted in $R_{\rm av}$. Thus (14) retains the whole-atom cancellation rather than estimating its terms separately and forgetting it.

Let $0\le\chi_\delta\le1$ be supported in $|H/E-1|\le2\delta$, where $0<\delta\le1/4$. It commutes with each $T_\alpha$, and on its support $\|T_\alpha\|\le q(1+\sqrt{1+2\delta})$. Therefore

$$
\boxed{
\|\chi_\delta(H/E)R_{\rm av}\|
\le q\left[
\frac43(1+\sqrt{1+2\delta})b+\frac23u
\right].
}
\tag{15}
$$

The actual spin bounds give $b^2\le9d^2/32+7/16$ and $u^2\le81d^2/4-4$. Consequently, uniformly in the positive point energy and the displayed widths,

$$
\boxed{
\|\chi_\delta(H/E)R_{\rm av}\|\le Cqd,
\qquad
E\in[a_0/(2N),b_0/(2N)]
\ \Longrightarrow\quad
\|\chi_\delta R_{\rm av}\|=O(N^{3/2}).
}
\tag{16}
$$

This upper bound uses no position or potential moment. It applies to the complete signed sixteen-charge average, including every wrong polarization. It does not estimate the full sixteen-row norm by the norm of its average, and supplies no gain as $\delta$ shrinks. The resonant restriction of (14) is exactly $W=(\sqrt H+q)\mathcal Y/3$; the zero restriction is exactly $qU_0/3$.

## A bounded column entirely in the wrong polarization

The three-form spin contraction provides a concrete second representative of the same resonant and zero response. At the separate zero atom, its gamma sandwich gives $qP_0\mathcal B_3\Psi=-28P_0D_{\rm av}$, with $P_0D_{\rm av}=-P_0m$. Hence

$$
P_0\mathcal B_3\Psi=\frac{28E}{3}P_0f\Psi,
\qquad
P_0\mathcal B_2\Psi=-4E P_0f\Psi.
\tag{17}
$$

Together with the published resonant identities, these prove

$$
\boxed{
\begin{gathered}
\mathcal D=7\mathcal B_2+3\mathcal B_3-28I,
\qquad
\mathcal D\Psi=(P_+-\mathscr P)\mathcal D\Psi,\\
\mathcal C_3=I+\tfrac3{28}\mathcal B_3
=\mathcal C+\tfrac1{28}\mathcal D,
\qquad
(\mathscr P+P_0)\mathcal C_3\Psi=\mathcal Y+U_0.
\end{gathered}
}
\tag{18}
$$

This is an exact bounded wrong-polarization column, without an asserted small norm. Its pairing with $m$ is another off-atom wrong-polarization covariance and has no known sign; it does not determine $h_{\rm wrong}$.

There is also a positive finite-fermion reformulation. On the ambient column space define $K_AU=\sum_\alpha\theta_\alpha^A U\Gamma_\alpha$. The individual $K_A$ transform as a color vector, while their squared sum is gauge invariant. Completeness of the 120 skew matrices $\gamma^{ij},\gamma^{ijk}$ gives

$$
\sum_{|I|=2,3}\gamma^I_{\alpha\beta}\gamma^I_{\gamma\delta}
=8(\delta_{\alpha\gamma}\delta_{\beta\delta}
-\delta_{\alpha\delta}\delta_{\beta\gamma}),
\qquad
\mathcal B_2+\mathcal B_3
=\frac12\left(\sum_AK_A^2-8dI\right).
\tag{19}
$$

The right multiplication order reverses in $K_A^2$, fixing the plus sign of $2(\mathcal B_2+\mathcal B_3)$. Using (18), or directly the two projected spin identities, yields

$$
\boxed{
\begin{aligned}
(\mathscr P+P_0)\sum_AK_A^2\Psi
&=\left(8d-\frac83\right)\Psi
+\frac{32}{3}(\mathcal Y+U_0),\\
\sum_A\|K_A\Psi\|^2&=8d-\frac83.
\end{aligned}
}
\tag{20}
$$

The positive expectation in the second line does not put mass into $\mathcal Y$: the mean term in the first line remains on the original point multiplet. Formula (20) is an actual multiplet coefficient and retains the pure wrong-polarization remainder through (18).

## Rotation selection for the zero response

The adopted threshold manuscript proves that every physical zero state is a Spin(9) singlet, without a moment or finite-dimensional-kernel premise: see the proposition “Singlet property and parity” in [its algebra section](../input/openai/threshold-bound-state/sections/02-algebra.tex), version 2026-09-24, commit `adc7f12`. Direct adoption is authorized by [the input authority table](../input/README.md). Only its singlet assertion is used here.

On column space let diagonal rotations have generators

$$
\mathcal J_{ij}T=J_{ij}T-TR_{ij},
\qquad
\Pi_\tau^{\rm diag}
=\text{the corresponding Spin(9) isotypic projection of type }\tau.
\tag{21}
$$

These projections may be defined by compact-group character averaging, so no angular-momentum domain is assumed. Diagonal rotation preserves the actual point intertwining equations. The operators $\mathcal C$, $\mathscr P$, $P_0$ and right $P_{44}$ commute with this diagonal action.

On $P_0$ columns the left physical rotation acts trivially. Their diagonal types are therefore precisely the right types $44$, $84$, and $128$, with every zero-space and Clifford multiplicity retained. In particular,

$$
\boxed{
\begin{aligned}
P_0\mathcal C\Psi P_{44}
&=P_0\mathcal C\Pi_{44}^{\rm diag}\Psi P_{44},\\
P_0\mathcal C\Psi
&=P_0\mathcal C
(\Pi_{44}^{\rm diag}+\Pi_{84}^{\rm diag}+\Pi_{128}^{\rm diag})\Psi.
\end{aligned}
}
\tag{22}
$$

Put $\Phi=(I-\Pi_{44}^{\rm diag})\Psi$. It remains an actual, possibly unnormalized, complete point intertwiner. Thus its integrated Gram still commutes with all sixteen right Clifford generators, and the preceding spin-gap theorem gives

$$
\|\Phi P_{44}\|^2=\frac{11}{64}\|\Phi\|^2,
\qquad
\|\mathcal C\Phi P_{44}\|^2\ge\frac{11}{4096}\|\Phi\|^2,
\qquad
P_0\mathcal C\Phi P_{44}=0.
\tag{23}
$$

The last equality follows from (22). Since both projections commute with $\mathcal C$ and with the physical energy projections, this is an orthogonal positive-energy part of $U$. Therefore

$$
\boxed{
\|\mathcal Y\|^2+\|U_{\rm wrong}\|^2
\ge\frac{11}{4096}
\left(1-\|\Pi_{44}^{\rm diag}\Psi\|^2\right).
}
\tag{24}
$$

A normalized point intertwiner of diagonal type $\tau\ne44$ consequently retains the entire $11/4096$ lower bound at positive energy. If $\tau\notin\{44,84,128\}$, its complete zero response is zero by (22). In neither case does the result distinguish the resonant positive-energy part from the wrong-polarization part. The exceptional diagonal type $44$ is retained explicitly; no assertion about its absence in the actual point spectrum is made.

## Remaining correlation and provenance

Equation (3) evaluates the previously uncomputed physical--right cross term. Equations (10)--(13) isolate its exact positive resonant and zero contributions and its unsigned off-atom wrong-polarization covariance. Equation (16) adds a uniform mass-window bound for the complete averaged curvature source. Equations (18)--(20) identify an actual bounded pure wrong-polarization column and a positive finite-fermion coefficient. Equation (24) removes the zero-energy alternative outside the specified diagonal rotation component. None controls the remaining wrong-polarization covariance or the full normal residual by $o(\delta q)$, so near-energy resonant capture is still open.

The unit entry was reread in full. The Markdown style skill remains applied. Accepted own-unit inputs are used at their stated scopes, and the indicated threshold proposition is adopted with its recorded version and authority. Three focused helpers derived the residual contraction, the pure wrong-polarization spin combination, and the zero-sector rotation restriction. The route lead derived the spectral split and the complete averaged source estimate and assembled the proofs above. Only this new own-unit note is written. No unchanged proof is broadly re-audited, and no external search, other research unit, forum, AGENTS2.md, shared metadata or commit is used.
