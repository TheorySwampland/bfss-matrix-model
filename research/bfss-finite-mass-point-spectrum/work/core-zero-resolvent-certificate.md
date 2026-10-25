# A finite-core certificate for the zero resolvent

Batch-94 update: [soft calibration separation](core-soft-calibration-separation.md) identifies the actual physical image of a near-unit compact cluster and proves that it has small overlap with the true massive band. In that band, the exact Green identity cancels inverse-gap poles and gives a rank-decaying augmented-inverse error. Bad compact eigenvalues still force genuine softer spectral capacity. The full gap and exterior onset bounds below remain open, and soft proper-child sectors cannot be removed by the band result.

## Result

The augmented core operator from [the preceding calibration bridge](core-resolvent-calibration.md) admits an explicit approximation by the genuine physical Dirichlet operator on one bounded ball. The error is positive and at most $2^{14}(R/L)^4$. This replaces the unknown all-time boundary contribution in the Birman--Schwinger route by a finite-core spectral certificate with a quantitative remainder.

The whole global zero kernel is retained exactly. Its dimension identifies the next compact eigenvalue, and its actual image supplies an alternative projected certificate. Neither a model channel nor a Dirichlet supercharge replaces the physical Hamiltonian.

The new approximation uses only the certified exterior coefficient, its onset radius $R$, and the actual scalar charge symbol. Its error constant has no additional rank factor. A quantitative finite-core level and an upper rank bound for the onset remain unproved. The finite-mass positive point-spectrum question is unresolved.

This is a batch-93 derivation, pending independent review. The new ingredient is a compact-source exterior moment estimate followed by an exact energy-projection identity. The published fixed-rank domain, whole-zero and source results are used at their stated scope.

## Actual augmented operator

Fix physical rank $n$, the canonical global charge $Q$, and $H=Q^2$ on the full gauge-physical Hilbert space. Let $P_0$ be the complete global zero-kernel projection and $d_0=\dim\ker H$. Use the certified exterior radius and coefficients of the preceding note:

$$
\|rQv\|\ge\frac{13}{4\sqrt2}\|v\|,
\qquad
q_H[v]\ge\gamma\|r^{-1}v\|^2,
\qquad
\gamma=\frac{81}{32},
\quad \operatorname{supp}v\subset\{r>R\},
\quad R\ge1.
\tag{1}
$$

This is an intrinsic physical onset, not the original stopping-forest floor. It is supplied by the accepted [exterior profile theorem](binary-global-selection.md); no useful rank bound for it is asserted.

Choose $0\le\zeta_R\le1$ equal to one on $r\le2R$ and zero on $r\ge3R$, and set

$$
V=\frac{\beta}{R^2}\zeta_R^2,\qquad
W=H+V,\qquad
\beta=\gamma+\frac{\pi^2}{8},\qquad
w_R=(R^2+r^2)^{-1/2}.
\tag{2}
$$

The already established IMS estimate gives

$$
q_W[u]\ge\gamma\|w_Ru\|^2.
\tag{3}
$$

Let $\mathcal E_W$ be the completion of physical compactly supported form vectors in the $q_W^{1/2}$ norm. This is an energy space embedded in the weighted physical space by (3). For $f$ in the physical Hilbert space, define

$$
u=W^{-1}V^{1/2}f
\quad\text{by}\quad
q_W[u,v]=\langle V^{1/2}f,v\rangle
\quad(v\in\mathcal E_W).
\tag{4}
$$

The notation denotes the energy-space inverse, not a bounded unweighted inverse of $W$. The functional is bounded because $\|V^{1/2}v\|^2\le q_W[v]$. Testing with $u$ yields

$$
\boxed{
q_W[u]\le\|f\|^2,\qquad
\|w_Ru\|^2\le\gamma^{-1}\|f\|^2.
}
\tag{5}
$$

Outside $r=3R$, the actual equation is $Hu=0$ in the weak physical sense. Every matrix and fermion component of that equation is retained.

## A quantitative exterior moment of the response

The exterior zero-energy equation improves (5) enough to make a fixed-boundary approximation quantitative. Let $\chi$ be the radial Lipschitz function equal to zero below $3R$, linear on $[3R,4R]$, and equal to one above $4R$. Let

$$
f_T(r)=\min(r^2,T^2),\qquad m_T=\chi f_T,\qquad T\ge4R.
\tag{6}
$$

The weak equation and the exact scalar-symbol localization identity give

$$
q_H[m_Tu]=\frac12\|(\nabla m_T)u\|^2.
\tag{7}
$$

This identity is legitimate before knowing that $u\in L^2$. At fixed $T$, $m_T$ is bounded and its derivative is supported in a bounded annulus. Multiplication preserves the energy completion. An outer cutoff has derivative bounded by $C/r$ on its transition, so its error tends to zero using $r^{-1}u\in L^2$ and $Qu\in L^2$. Thus the source-free test $m_T^2u$ is obtained as an energy limit. Physical gauge averaging and form closure preserve these operations.

Use $|f_T'|\le2f_T/r$ and Young's inequality with parameter $1/8$. Equations (1) and (7) imply

$$
\left(\gamma-\frac94\right)
\|r^{-1}\chi f_Tu\|^2
\le\frac92\,\frac{(4R)^4}{R^2}
\|\mathbf1_{\{3R<r<4R\}}u\|^2.
\tag{8}
$$

On this inner annulus, (5) bounds the final norm squared by $17R^2\|f\|^2/\gamma$. Since $\gamma-9/4=9/32$, Fatou's lemma gives the explicit estimate

$$
\boxed{
\|\mathbf1_{\{r\ge4R\}}ru\|^2
\le C_{\rm mom}R^4\|f\|^2,
\qquad
C_{\rm mom}=\frac{69632}{\gamma}
=\frac{2228224}{81}.
}
\tag{9}
$$

In particular $u$ is now globally square integrable. Its finite charge energy and the outer-cutoff argument put it in the ordinary global charge domain. No reduced Hardy constant, unknown core heat tail or positive-energy radiation estimate was used.

The same argument with a truncated power $r^s$ works for $0<s<\sqrt{2\gamma}=9/4$, with a constant depending on the strict absorption margin. The integer choice $s=2$ gives the explicit fourth-power boundary error below without an endpoint limit.

## Exact Dirichlet energy projection

For $L\ge4R$, let $H_{2L}^D$ be the ordinary physical Dirichlet form realization on $B_{2L}$, let $J_{2L}$ be zero extension, and write

$$
\begin{aligned}
\mathcal K_R&=V^{1/2}W^{-1}V^{1/2},\\
\mathcal K_{R,L}^D
&=V^{1/2}J_{2L}(H_{2L}^D+V)^{-1}J_{2L}^*V^{1/2}.
\end{aligned}
\tag{10}
$$

The first operator is the compact energy-space realization from the preceding note. The second is a genuine bounded-core physical operator. Its finite-dimensional fermion fiber is kept in full before imposing the actual Gauss constraint.

Let $u_L$ be the zero extension of $(H_{2L}^D+V)^{-1}J_{2L}^*V^{1/2}f$. It is the $W$-energy orthogonal projection of $u$ onto the zero-Dirichlet form subspace. Consequently

$$
\boxed{
\langle f,(\mathcal K_R-\mathcal K_{R,L}^D)f\rangle
=q_W[u-u_L]
=\inf_{v\in J_{2L}D(q_{H_{2L}^D})}q_W[u-v].
}
\tag{11}
$$

This proves positivity of the difference. It also identifies the exact boundary response that must be estimated, with no replacement boundary condition.

Choose a radial Lipschitz $\eta_L$ equal to one below $L$, linear on $[L,2L]$, and zero above $2L$. The vector $\eta_Lu$ belongs to the actual Dirichlet form domain. Both the source and $V$ vanish where $1-\eta_L$ is nonzero, so the same weak localization identity yields

$$
\begin{aligned}
q_W[u-u_L]
&\le q_W[(1-\eta_L)u]\\
&=\frac12\|(\nabla\eta_L)u\|^2\\
&\le\frac1{2L^4}\|\mathbf1_{\{r\ge L\}}ru\|^2.
\end{aligned}
\tag{12}
$$

Combining (9)--(12) gives the main paid comparison:

$$
\boxed{
0\le\mathcal K_R-\mathcal K_{R,L}^D
\le\delta_L I,
\qquad
\delta_L=2^{14}\left(\frac RL\right)^4,
\quad L\ge4R.
}
\tag{13}
$$

The sharper displayed derivation has coefficient $C_{\rm mom}/2=1114112/81<2^{14}$. The simpler constant in (13) is convenient. For a requested error $\varepsilon>0$, it is enough to take $L\ge\max\{4R,(2^{14}/\varepsilon)^{1/4}R\}$.

All limits in this proof occur in the actual energy or ordinary form domain. The infinite kernel of a maximal charge on a ball is irrelevant: the bounded operator in (10) uses the positive ordinary Dirichlet Hamiltonian, not its supersymmetric boundary partner.

## Whole-zero subtraction and the finite spectral certificate

The preceding note proves $0\le\mathcal K_R\le1$ and

$$
\mathcal Z_R:=\ker(1-\mathcal K_R)=V^{1/2}\ker H,
\qquad
\dim\mathcal Z_R=d_0.
\tag{14}
$$

Let $P_{\mathcal Z}$ be the orthogonal projection onto this entire subspace and $\Pi_{\mathcal Z}=1-P_{\mathcal Z}$. The finite-core operator need not commute with it. Nevertheless (13) gives

$$
\|(I-\mathcal K_{R,L}^D)P_{\mathcal Z}\|\le\delta_L,
\qquad
\|\Pi_{\mathcal Z}\mathcal K_{R,L}^DP_{\mathcal Z}\|\le\delta_L.
\tag{15}
$$

Thus the ground directions and their mixing are paid explicitly rather than treated as exact finite-core eigenvectors. Define

$$
\begin{aligned}
g_R&=1-\|\Pi_{\mathcal Z}\mathcal K_R\Pi_{\mathcal Z}\|,\\
g_L^{\rm obs}
&=1-\|\Pi_{\mathcal Z}\mathcal K_{R,L}^D\Pi_{\mathcal Z}\|,\\
g_L^{\rm eig}
&=1-\lambda_{d_0+1}(\mathcal K_{R,L}^D).
\end{aligned}
\tag{16}
$$

Compact eigenvalues are ordered decreasingly and missing eigenvalues are assigned value zero. Operator order and the norm perturbation bound imply, for either $j={\rm obs}$ or $j={\rm eig}$,

$$
\boxed{
g_L^j-\delta_L\le g_R\le g_L^j.
}
\tag{17}
$$

The eigenvalue version uses that the first $d_0$ global eigenvalues are exactly one, by (14). It is not an unproved subtraction of $d_0$ local Dirichlet states. The projected version retains the actual whole-zero operator throughout.

The [whole-zero angle correction](core-resolvent-calibration.md#a-bounded-compact-spectral-alternative) already gives $a_n^{-1}\le C R^2/g_R$ for the ordinary reduced Hardy constant. Hence either strictly positive finite-core certificate in (17) proves

$$
\boxed{
a_n^{-1}\le
\frac{C R^2}{g_L^j-\delta_L},
\qquad g_L^j>\delta_L.
}
\tag{18}
$$

The constant $C$ depends only on the fixed exterior coefficient and profiles. The required whole-ground moments retain their established bounds $\|\langle r\rangle^sP_0\|\le C_sR^s$ for $s<13/4$.

This controls the actual reduced local Green operator through the preceding note's IMS equivalence. It bypasses the stronger sufficient integral of spectral operator norms; it does not claim that this norm integral, or the corresponding trace-tail integral, is finite merely because (18) holds.

## An ordinary physical Dirichlet level is sufficient

A sufficient certificate can use familiar finite-core eigenvalues. Let $\lambda_j(H_{2L}^D)>0$ be the actual physical Dirichlet levels and put $v_{\max}=\beta/R^2$. On that bounded space set

$$
T_L=(H_{2L}^D)^{-1/2}V(H_{2L}^D)^{-1/2}.
\tag{19}
$$

The nonzero eigenvalues of $\mathcal K_{R,L}^D$ are $t_j/(1+t_j)$, where $t_j$ are those of $T_L$. Since $0\le T_L\le v_{\max}(H_{2L}^D)^{-1}$, min--max gives

$$
\lambda_j(\mathcal K_{R,L}^D)
\le\frac{\beta/R^2}{\lambda_j(H_{2L}^D)+\beta/R^2}.
\tag{20}
$$

Thus

$$
\boxed{
g_R\ge
\frac{\lambda_{d_0+1}(H_{2L}^D)}
{\lambda_{d_0+1}(H_{2L}^D)+\beta/R^2}
-2^{14}\left(\frac RL\right)^4.
}
\tag{21}
$$

In the stipulated one-dimensional whole-kernel case, this uses the second physical Dirichlet level. A 256th-level estimate by itself does not imply this stronger all-complement statement.

For clarity, write $L=\rho R$ and $x=R^2\lambda_{d_0+1}(H_{2\rho R}^D)$. The sufficient denominator in (18) is the explicitly evaluable finite-core quantity $x/(x+\beta)-2^{14}\rho^{-4}$. The boundary error has no hidden rank constant. The rank dependence remains in the certified onset and the genuine physical core spectrum. No positive lower bound for that denominator is asserted here.

## Retaining the actual forest source

This certificate changes only the estimates available for intrinsic physical constants. It does not replace the analyzed physical coefficient, remove a stopped child, or assign a spectral window to an unfiltered core.

For external rank $N$ and original forest floor $\mathcal R$, the complete source comparison from [the preceding note](core-resolvent-calibration.md#the-explicit-original-forest-source-at-resolvent-scale) remains

$$
\begin{aligned}
\mathcal E_N(\sigma)
&=\bar\kappa_N+\alpha_N/\sigma,\\
\bar\kappa_N
&=C N^{81/4}\mathcal R^{-3/2},\\
\alpha_N
&=C\left(
N^{69/4}\mathcal R^{-3/2}
+N^{215/8}\mathcal R^{-7/4}
+N^{15/2}\mathcal R^{-1}\right).
\end{aligned}
\tag{22}
$$

This is the charge-resolvent debit and the scaled Hamiltonian-resolvent debit on the actual whole-zero-subtracted input. Every canonical target zero sector, inherited correction and discarded-vector feedback remains. The present comparison (13) is intrinsic to the global physical $W$ and needs no forest replacement at zero energy, so it does not incur an unproved $\sigma\downarrow0$ passage in (22).

When the improved intrinsic constant is inserted into the calibrated current argument, the original floor and complete source must still be chosen and paid there. A polynomial admissible forest floor does not certify the intrinsic radius $R$ in (1).

## Remaining task

The new result is a single-core certificate with a fourth-power boundary error, rather than a new one-time heat estimate. It follows from the genuine exterior equation and the ordinary Dirichlet energy projection. It allows a finite-core computation or analytic level estimate to bound the exact zero-resolvent calibration, while retaining the global zero kernel and explicit onset cost.

No useful rank estimate for the finite-core level in (21) or the onset in (1) has been proved. The complete current calibration also retains its stated coherent normal-form constants. The new certificate therefore advances the common core-capacity target but does not yet exclude or construct a massive positive eigenstate sequence.

## Provenance

The unit entry was reread in full, and the current batch-92 bridge was used at its stated scope. One focused helper checked the new energy-completion test, positive energy-projection comparison and explicit constants. The route lead derived the compact-source moment, finite-core spectral certificate, ordinary Dirichlet-level implication and retained-source interface. The Markdown style skill is applied. Only this new own-unit note is written; no older file, shared metadata, commit, other research unit, forum or AGENTS2.md is changed or consulted. The mathematical conclusions await independent review.
