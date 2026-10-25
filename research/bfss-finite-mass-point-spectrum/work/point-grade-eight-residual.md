# Exact interacting residual of the grade-eight source

## Result and scope

The actual grade-eight point response has an exact physical--right charge correlation. Its physical and right commutator components have opposite coefficients, so they add in the complete residual. The decisive step uses the whole-atom Ward identity and closes a weighted spin coefficient that is not determined by scalar means alone. The amplitude of the grade-eight source and the complementary residual remain uncontrolled.

Keep the actual complete primitive point multiplet, symmetric source and whole-atom channel from [the intermediate spin response](point-intermediate-spin-response.md):

$$
\begin{gathered}
H\Psi=E\Psi,\qquad E=q^2>0,\qquad
Q_\alpha\Psi=q\Psi\Gamma_\alpha,\qquad
\|\Psi\|_{\rm col}=1,\\
\mathcal C_*=\frac14I+\frac3{16}(\mathcal B_2+\mathcal B_3),
\qquad U_*=\mathcal C_*\Psi,\qquad
I_E=P_E\mathscr P,\qquad I_EU_*=0,\\
\Omega_8=21P_{44}-11P_{84},\qquad
\mathcal B_8=I_E(U_*\Omega_8),\qquad
u_8=\mathcal Q_8U_*,
\qquad
\|u_8\|^2=\frac2{231}\|\mathcal B_8\|^2.
\end{gathered}
\tag{1}
$$

Here $P_E$ is the whole physical energy atom, $\mathscr P$ the full sixteen-charge resonant projection, and $\mathcal Q_8$ the closed grade-eight channel with every point multiplicity retained. No diagonal-singlet or parity restriction is imposed.

Use averaged sixteen-charge row norms and define

$$
\begin{gathered}
T_\alpha=Q_\alpha-q\mathsf R_\alpha,\qquad
\mathsf R_\alpha V=V\Gamma_\alpha,\\
A_\alpha=[Q_\alpha,\mathcal C_*]\Psi,\qquad
B_\alpha=[\mathsf R_\alpha,\mathcal C_*]\Psi,\qquad
Z_\alpha=A_\alpha-qB_\alpha=T_\alpha U_*,\\
a_*^2=\operatorname{av}_\alpha\|A_\alpha\|^2,\qquad
b_*^2=\operatorname{av}_\alpha\|B_\alpha\|^2,\qquad
g_*^2=\operatorname{av}_\alpha\|Z_\alpha\|^2.
\end{gathered}
\tag{2}
$$

There are orthogonal row isometries $J_0,J_8$ from the entire space $\operatorname{Ran}I_E$ such that the new exact coefficient table is

$$
\boxed{
\begin{array}{c|ccc}
&A&B&Z\\ \hline
J_0^*&-q\Psi/16&-\Psi/16&0\\
J_8^*&3q\mathcal B_8/(2\sqrt{231})
&-\mathcal B_8/(2\sqrt{231})
&2q\mathcal B_8/\sqrt{231}.
\end{array}}
\tag{3}
$$

In particular, the grade-eight physical and right pieces have ratio $-3q$. This determines their actual cross correlation, without asserting that $\mathcal B_8$ is zero or nonzero. The original existence question remains unresolved; these batch-99 conclusions await separate review.

## Two row isometries on the whole atom

For $\Phi\in\operatorname{Ran}I_E$, define

$$
\begin{aligned}
(J_0\Phi)_\alpha&=\Phi\Gamma_\alpha,\\
(J_8\Phi)_\alpha
&=\frac{T_\alpha(\Phi\Omega_8)}{\sqrt{231E}}
=\frac{\Phi[\Gamma_\alpha,\Omega_8]}{\sqrt{231}}.
\end{aligned}
\tag{4}
$$

Every such $\Phi$ obeys the exact point intertwining equations. The mixed integrated Gram of any two such columns commutes with every right Clifford generator. The preceding note therefore gives $\|\Phi\Omega_8\|^2=(231/2)\|\Phi\|^2$ and $\Phi\Omega_8\in\operatorname{Ran}(P_E\Pi_8)$. The charge-normal operator is $2E$ on this entire sector. Consequently

$$
J_0^*J_0=J_8^*J_8=I_{\operatorname{Ran}I_E},
\qquad J_0^*J_8=0,
\qquad
J_8^*V=\frac1{\sqrt{231}}\,
I_E\operatorname{av}_\alpha V_\alpha[\Omega_8,\Gamma_\alpha].
\tag{5}
$$

For the orthogonality, the averaged right product in $J_0^*J_8$ reduces to $-\Phi\Omega_8$, whose resonant projection is zero. These constructions are bounded on the whole intertwiner space and require no finite-dimensionality premise for $P_E$. Only right multiplication is applied to its general vectors; their point energy supplies all required charge domains.

## The whole-atom Ward identity closes the weighted coefficient

Let $m=\operatorname{av}_\alpha M_\alpha\Psi\Gamma_\alpha$. The previously derived complete gamma contractions give, now for the symmetric representative,

$$
\begin{aligned}
\operatorname{av}_\alpha
[Q_\alpha,[\mathsf R_\alpha,\mathcal C_*]]\Psi
&=-\frac{3q}{8}\Psi+\frac34m,\\
\operatorname{av}_\alpha
[\mathsf R_\alpha,[\mathsf R_\alpha,\mathcal C_*]]
&=\frac12\mathcal C_*-\frac18I,\\
P_Em&=\frac q3\Psi.
\end{aligned}
\tag{6}
$$

The first line follows by combining the two-form contraction $5D_{\rm av}+2m$ with the three-form contraction $-7D_{\rm av}$ and using $D_{\rm av}=q\Psi-m$. The second follows from right Clifford conjugation of a degree-two spin operator. The last line is the actual Ward identity on the whole physical atom.

Since $T_\alpha\Psi=0$, subtracting $q$ times the second line of (6) from the first gives the decisive closed vector identity

$$
\boxed{
P_E\operatorname{av}_\alpha T_\alpha B_\alpha
=-\frac q2P_EU_*.
}
\tag{7}
$$

The scalar terms cancel only after the whole-atom relation for $m$ is inserted. No physical or right term has been omitted.

Multiply (7) on the right by $\Omega_8$ and apply $I_E$. On this output atom, $I_EQ_\alpha=qI_E\mathsf R_\alpha$, so the left side can also be evaluated through the commutator in (5):

$$
q\sqrt{231}\,J_8^*B
=I_E\left[\left(\operatorname{av}_\alpha T_\alpha B_\alpha\right)\Omega_8\right]
=-\frac q2\mathcal B_8.
\tag{8}
$$

This proves the $B$ entry in the second row of (3). In particular, an apparently additional weighted finite spin coefficient closes exactly. Define right conjugation on column operators by $\mathcal T_R(D)=\operatorname{av}_\alpha\mathsf R_\alpha D\mathsf R_\alpha$ and set

$$
\mathcal H_8
=I_E\mathcal T_R(\mathsf R_{\Omega_8}\mathcal C_*)\Psi,
\qquad
\boxed{\mathcal H_8=\frac14\mathcal B_8.}
\tag{9}
$$

To check the last identity directly, expand the adjoint formula in (5). The facts $\mathcal T_R(\mathsf R_{\Omega_8})=0$ and $\mathcal T_R(\mathcal C_*)=3\mathcal C_*/4+I/16$ give $\sqrt{231}J_8^*B=-\mathcal B_8/4-\mathcal H_8$. Equation (8) then proves (9). This is an interacting weighted identity, not an inference from the unweighted mean of $K^2$.

## Exact residual extraction

Write $\mathcal N_q=\operatorname{av}_\alpha T_\alpha^2$. Its value on the range of $\mathcal Q_8$ is exactly $2E$. The isometry (4), or equivalently its adjoint tested against the charge graph of $U_*$, yields

$$
J_8^*Z
=\frac1{\sqrt{231E}}I_E\mathsf R_{\Omega_8}\mathcal N_qU_*
=\frac{2q}{\sqrt{231}}\mathcal B_8.
\tag{10}
$$

Primitive Schwartz regularity justifies the strong products in this formula; its pairing proof requires only the corresponding charge forms. Combining (8), (10) and $A=Z+qB$ proves the remaining grade-eight entry in (3).

For the ordinary row, $J_0^*V=I_E\operatorname{av}_\alpha V_\alpha\Gamma_\alpha$. Apply this to (2), use $I_EU_*=0$, and use the same right conjugation formula for $\mathcal C_*$. This proves the first row of (3), including its cancellation in $Z$.

Let $\mathcal R_8=J_8J_8^*$. The grade-eight coefficients can also be written directly in terms of the original physical source:

$$
\boxed{
\mathcal R_8A=\frac34(T_\alpha u_8)_\alpha,
\qquad
\mathcal R_8B=-\frac1{4q}(T_\alpha u_8)_\alpha,
\qquad
\mathcal R_8Z=(T_\alpha u_8)_\alpha.
}
\tag{11}
$$

Thus the physical and right contributions add in this channel of the full residual. The ordinary row contributions instead cancel. These two statements refer to orthogonal, explicitly specified row subspaces.

## Orthogonal norm identity and source inequality

Remove both orthogonal row projections and denote the resulting rows by $A_{\rm rest},B_{\rm rest}$. Equation (3) gives the exact decompositions

$$
\begin{aligned}
A&=-\frac q{16}J_0\Psi
+\frac{3q}{2\sqrt{231}}J_8\mathcal B_8+A_{\rm rest},\\
B&=-\frac1{16}J_0\Psi
-\frac1{2\sqrt{231}}J_8\mathcal B_8+B_{\rm rest},\\
Z&=\frac{2q}{\sqrt{231}}J_8\mathcal B_8
+A_{\rm rest}-qB_{\rm rest}.
\end{aligned}
\tag{12}
$$

All complementary physical energies, polarizations and atom multiplicities remain in the last rows. Orthogonality gives

$$
\boxed{
\begin{aligned}
a_*^2&=\frac E{256}+\frac{9E}{8}\|u_8\|^2
+\|A_{\rm rest}\|_{\rm rms}^2,\\
b_*^2&=\frac1{256}+\frac18\|u_8\|^2
+\|B_{\rm rest}\|_{\rm rms}^2,\\
\operatorname{Re}\langle A,B\rangle_{\rm rms}
&=\frac q{256}-\frac{3q}{8}\|u_8\|^2
+\operatorname{Re}\langle A_{\rm rest},B_{\rm rest}\rangle_{\rm rms},\\
g_*^2&=2E\|u_8\|^2
+\|A_{\rm rest}-qB_{\rm rest}\|_{\rm rms}^2.
\end{aligned}}
\tag{13}
$$

The coefficient of the grade-eight cross term is negative and exact. In particular, the original source satisfies the simultaneous quantitative bounds

$$
\boxed{
\|\mathcal Q_8\mathcal C_*\Psi\|^2
\le\min\left\{
\frac8{9E}\left(a_*^2-\frac E{256}\right),
\ 8\left(b_*^2-\frac1{256}\right),
\ \frac{g_*^2}{2E}
\right\}.
}
\tag{14}
$$

Each quantity on the right is an actual complete physical or right charge norm. Equation (13) supplies its nonnegative remainder and retains the full original source; no auxiliary response replaces it.

## Remaining response and provenance

The whole-atom identity fixes the previously extra weighted coefficient (9) and the physical--right correlation of the actual grade-eight source. It does not evaluate $\mathcal B_8$ itself or make the bounds (14) small uniformly in rank. The amplitude of this channel and the complementary row correlation remain necessary inputs. Other intermediate wrong polarizations, the zero response and all whole-energy-atom components remain present, so no near-energy resonant capture or resolution of the original existence question is claimed.

The unit entry was reread in full. The Markdown style skill remains applied. Accepted own-unit inputs are the complete physical point intertwiner, primitive charge domain, whole-atom Ward identity, gamma contractions, and the closed grade-eight source channel. One focused helper derived the row extraction; the route lead closed its weighted coefficient using (6)--(8), and both obtained the orthogonal decomposition. Only this bounded new derivation note is written. No unchanged proof is broadly re-audited, and no external search, other research unit, forum, AGENTS2.md, shared metadata or commit is used.
