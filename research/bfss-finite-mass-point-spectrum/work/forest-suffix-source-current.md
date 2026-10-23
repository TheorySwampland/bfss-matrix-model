# Suffix exchange in the actual forest source current

## Result

The complete inherited source in the original physical stopping-forest current admits an exact exchange of its two finite sums. Each local canonical source then pairs with the bounded correction of the remaining original forest. The [gated forest squeeze budget](gated-forest-squeeze-budget.md) controls that suffix by its remaining pair rank, without an inverse Gram operator or any replacement of the original gates. This reduces the source-current cost from $N^3$ to $N^2$:

$$
\boxed{
|\mathcal I_{{\rm src},\alpha}[u]|_{\rm rms}
\le C N^2(\kappa \mathfrak a_0+aM)M,
\qquad \mathfrak a_0=q_{H_N}[u]^{1/2},\quad M=\|u\|.
}
\tag{1}
$$

Here $\kappa$ and $a$ are the existing actual canonical one-step source coefficients, retained explicitly below. The complete common connection, its mixed blocks, inherited correction and nonisometric feedback remain in the identity. No source derivative is taken.

Combining (1) with the unchanged local current estimates lowers the sufficient floor for the full fast-and-source error on the original physical $1/N$ massive band to

$$
\boxed{\ R=C_0N^{227/14}.\ }
\tag{2}
$$

The previous sufficient exponent in [Physical current of the full stopping forest](forest-physical-current.md) was $235/14$. At (2), the complete source error is bounded by $C C_0^{-7/4}N^{-1/2}$ plus lower powers, while the summed local fast error is bounded by $C C_0^{-1/2}N^{-31/28}$. A fixed large $C_0$ gives a small coefficient at the charge scale; an $o(N^{-1/2})$ statement requires $R/N^{227/14}\to\infty$. The signed stopped-child current is unchanged and remains unresolved.

This is an eighty-second-batch derivation. Its new input is the original-gate contraction theorem in the sibling squeeze-budget note. All charge, source and local-current estimates below are the actual canonical estimates of the existing physical-forest note. The result awaits independent review.

## Actual prefix and suffix

Use the original finite sequence of canonical product spaces and contractions

$$
G_j:\mathcal K_j\longrightarrow\mathcal K_{j+1},\qquad
F_0=I,\quad F_{j+1}=G_jF_j,\quad 0\le j<m\le N-1.
\tag{3}
$$

The maps contain the complete scalar partition, core branch, fast band, collar, original fast gate and physical coordinate implementation. The bounded even self-adjoint chart correction is $C_j$ on $\mathcal K_j$, and the physical observable is exactly

$$
A_{\rm for}=A_0+\sum_{j<m}F_j^*C_jF_j.
\tag{4}
$$

No observable or analysis map is changed here. Write $T_{j,\alpha}$ for the complete canonical charge at stage $j$ and define its actual one-step defect and prefix source by

$$
e_{j,\alpha}=T_{j+1,\alpha}G_j-G_jT_{j,\alpha},
\qquad
\mathcal S_{j,\alpha}=T_{j,\alpha}F_j-F_jQ_{N,\alpha}.
\tag{5}
$$

For $k\le j$, put

$$
H_{j,k}=G_{j-1}\cdots G_k,\qquad H_{k,k}=I,
\qquad
K_k=\sum_{j=k}^{m-1}H_{j,k}^*C_jH_{j,k},\qquad K_m=0.
\tag{6}
$$

$K_k$ is the entire bounded correction of the original suffix beginning at stage $k$. Let $L_k$ be the branchwise rank potential $\sum_\ell n_\ell(n_\ell-1)$ over the physical leaves present at that stage. Refinement only decreases this potential, so $0\le L_k\le N(N-1)$. The original-gate contraction theorem applies starting from every intermediate product and gives

$$
\boxed{
\|K_k\|\le6\sqrt{N(N-1)}.
}
\tag{7}
$$

More precisely, on an initial canonical pattern with rank potential $\lambda$, its suffix norm is at most $6\sqrt\lambda$. Distinct initial patterns are never merged by the suffix, so $K_k$ is block diagonal with respect to $L_k$. Thus

$$
|\langle x,K_ky\rangle|
\le6\|L_k^{1/4}x\|\,\|L_k^{1/4}y\|,
\qquad
|\langle x,K_ky\rangle|
\le6\|x\|\,\|L_k^{1/2}y\|.
\tag{8}
$$

The zero-potential block has $K_k=0$. Equation (8) follows separately on each initial pattern from (7) with its own $\lambda$, then by Cauchy--Schwarz across the orthogonal pattern sum. It does not require a weighted commutator estimate.

## Exact exchange of the source sum

For an actual input $u$ set $\eta_j=F_ju$. The product rule gives

$$
\mathcal S_{j+1,\alpha}u
=G_j\mathcal S_{j,\alpha}u+e_{j,\alpha}\eta_j,
\qquad
\mathcal S_{j,\alpha}u
=\sum_{\ell<j}H_{j,\ell+1}e_{\ell,\alpha}\eta_\ell.
\tag{9}
$$

The complete source contribution to the physical current is

$$
\mathcal I_{{\rm src},\alpha}[u]
=i\sum_{j<m}
\left(
\langle\eta_j,C_j\mathcal S_{j,\alpha}u\rangle
-\langle\mathcal S_{j,\alpha}u,C_j\eta_j\rangle
\right).
\tag{10}
$$

Use $\eta_j=H_{j,\ell+1}\eta_{\ell+1}$ before estimating either sum. The exact finite identity is

$$
\boxed{
\sum_{j<m}\langle\eta_j,C_j\mathcal S_{j,\alpha}u\rangle
=\sum_{\ell=0}^{m-2}
\langle\eta_{\ell+1},K_{\ell+1}e_{\ell,\alpha}\eta_\ell\rangle.
}
\tag{11}
$$

This is an exchange of bounded pairings with actual local source vectors. It does not commute a source through a contraction or replace it by a final-source norm. In particular the last local source $e_{m-1,\alpha}\eta_{m-1}$ has no subsequent correction with which to pair and does not occur in (11).

Taking the imaginary part, then applying (8), gives the rank-resolved estimate

$$
\boxed{
\begin{aligned}
|\mathcal I_{{\rm src},\alpha}[u]|
&\le12\sum_{\ell<m-1}
\|L_{\ell+1}^{1/4}\eta_{\ell+1}\|\,
\|L_{\ell+1}^{1/4}e_{\ell,\alpha}\eta_\ell\|,\\
|\mathcal I_{{\rm src},\alpha}[u]|
&\le12M\sum_{\ell<m-1}
\|L_{\ell+1}^{1/2}e_{\ell,\alpha}\eta_\ell\|\\
&\le12\sqrt{N(N-1)}M
\sum_{\ell<m-1}\|e_{\ell,\alpha}\eta_\ell\|.
\end{aligned}
}
\tag{12}
$$

The same inequalities hold for the root-mean-square norm over the sixteen charge labels, by Minkowski. They also hold for a finite physical column multiplet, with Hilbert--Schmidt norms on the columns. The first two lines retain the actual distribution of local sources among remaining-rank patterns. Only the last line replaces it by the worst remaining rank.

## Complete corrected source

The canonical source in (5) retains the full corrected bookkeeping. In the notation of the recursive eigenstate source construction, write

$$
D_{j,\alpha}=T_{j,\alpha}+B_{j,\alpha},\qquad
B_{j+1,\alpha}=U_{j,\alpha}+G_jB_{j,\alpha}G_j^*,
\qquad \Delta_j=I-G_j^*G_j.
\tag{13}
$$

$U_j$ includes the actual common diagonal and every mixed geometric-connection block. Define

$$
r_{j,\alpha}=(T_{j+1,\alpha}+U_{j,\alpha})G_j-G_jT_{j,\alpha},
\qquad e_{j,\alpha}=r_{j,\alpha}-U_{j,\alpha}G_j.
\tag{14}
$$

For an eigenmultiplet $\Psi$ with charge scale $q$, let

$$
D_{j,\alpha}\eta_j=q\eta_j\Gamma_\alpha+s_{j,\alpha},
\qquad \eta_j=F_j\Psi.
\tag{15}
$$

The complete recurrence is

$$
s_{j+1,\alpha}
=G_js_{j,\alpha}+r_{j,\alpha}\eta_j
-G_jB_{j,\alpha}\Delta_j\eta_j,
\qquad
\mathcal S_{j,\alpha}\Psi=s_{j,\alpha}-B_{j,\alpha}\eta_j.
\tag{16}
$$

Indeed, subtracting $B_{j+1,\alpha}\eta_{j+1}$ from the first expression uses $\Delta_j+G_j^*G_j=I$ and gives exactly

$$
s_{j+1,\alpha}-B_{j+1,\alpha}\eta_{j+1}
=G_j(s_{j,\alpha}-B_{j,\alpha}\eta_j)
+e_{j,\alpha}\eta_j.
\tag{17}
$$

Thus (9)--(12) include the inherited correction, the entire corrected source and its discarded-vector feedback. No estimate for $s_j$ alone is assigned to $s_j-B_j\eta_j$, and no stronger source weight is inferred for that difference. In particular the gain does not come from deleting $U_jG_j$ or any mixed connection.

## All-form rank budget

The established actual canonical one-step estimate, valid at $R\ge C_0N^{27/2}$, is

$$
\|e_{j,\alpha}v\|_{\rm rms}
\le\kappa\,q_{T_j}[v]^{1/2}+a\|v\|,
\tag{18}
$$

$$
\kappa=CN^{77/4}R^{-3/2},\qquad
a=C\left(N^{65/4}R^{-3/2}
+N^{207/8}R^{-7/4}+N^{13/2}R^{-1}\right).
\tag{19}
$$

All moving-floor derivatives and original gate sources are included in (18). If $\mathfrak a_j=q_{T_j}[\eta_j]^{1/2}$, contractivity implies

$$
\mathfrak a_{j+1}\le(1+\kappa)\mathfrak a_j+aM,
\qquad
\mathfrak a_j\le C(\mathfrak a_0+NaM),
\tag{20}
$$

as soon as $N\kappa$ is bounded. Therefore

$$
\|e_{j,\alpha}\eta_j\|_{\rm rms}
\le C(\kappa \mathfrak a_0+aM).
\tag{21}
$$

Insert (21) into the final line of (12), and use $m\le N-1$, to obtain (1). The historical $N^3$ bound estimated each already accumulated prefix source separately and then summed the local correction norms. Equation (11) replaces that repeated accumulation by one suffix correction for each local source. The suffix is controlled on arbitrary source vectors by the original-gate contraction theorem, so no source-capture hypothesis is required for this step.

## Original massive band

Keep the original physical projector

$$
P_N=\mathbf1_{[a_*/(2N),b_*/(2N)]}(H_N),\qquad
0<a_*<b_*<\infty.
\tag{22}
$$

For $u\in\operatorname{Ran}P_N$, $\mathfrak a_0\le C_{b_*}N^{-1/2}M$. At (2), the terms of $Na$ are bounded by $CN^{-3/2}$, and (20) gives $\sup_j\mathfrak a_j\le C_{b_*}N^{-1/2}M$. The full source-current bound is consequently

$$
\begin{aligned}
|\mathcal I_{{\rm src},\alpha}[u]|_{\rm rms}
\le C_{b_*}\bigl[
&N^{83/4}R^{-3/2}+N^{73/4}R^{-3/2}\\
&+N^{223/8}R^{-7/4}+N^{17/2}R^{-1}
\bigr]M^2.
\end{aligned}
\tag{23}
$$

The four resulting powers at (2) are respectively

$$
C_0^{-3/2}N^{-25/7},\qquad
C_0^{-3/2}N^{-85/14},\qquad
C_0^{-7/4}N^{-1/2},\qquad
C_0^{-1}N^{-54/7}.
\tag{24}
$$

The actual complete canonical prefix residual also reaches the corresponding source scale. Summing (9) through contractions and using (21), before pairing it with any correction, gives

$$
\boxed{
\sup_{j\le m}\|\mathcal S_{j,\alpha}P_N\|_{\rm rms}
\le C_{b_*}\left(C_0^{-7/4}N^{-3/2}
+C_0^{-1}N^{-32/7}\right).
}
\tag{24a}
$$

Thus $R/N^{227/14}\to\infty$ gives $o(N^{-3/2})$ for the complete canonical source itself. This statement retains the core on the output side and every fixed or mixed connection in the canonical residual (16)--(17). It does not imply that the analyzed state is supported on fully broken exterior labels.

For the unchanged local current bound, its established control quantity is

$$
\mathcal F_j=C\left[\mathfrak a_j^2+
\left(N^{24}R^{-2}+N^{15/2}R^{-1}\right)M^2\right]
\le C_{b_*}N^{-1}M^2.
\tag{25}
$$

Substitution into the actual one-step estimate (26) of the physical-forest note and summation over at most $N$ stages again leaves $N^7R^{-1/2}M^2$ as its largest term. Hence

$$
\sum_{j<m}|\mathcal E_{j,\alpha}[F_ju]|_{\rm rms}
\le C_{b_*}C_0^{-1/2}N^{-31/28}M^2.
\tag{26}
$$

This includes the original discarded spectator quadratic form, fast tail, scalar patch and moving cutoff current. None of those estimates is reassigned to a canonical child spectral window. Combining (23)--(26) and polarizing the continuous Hermitian form on the physical band proves

$$
\boxed{
\|P_N\mathcal E_{{\rm for},\alpha}P_N\|
\le C_{b_*}
\left(C_0^{-7/4}+C_0^{-1/2}N^{-17/28}\right)N^{-1/2},
}
\tag{27}
$$

for each of the sixteen charge directions. The lower powers in (24) and (26) are absorbed into the displayed bound for $C_0\ge1$ and $N\ge2$.

## Retained physical current

The observable (4) is unchanged, and the fixed-rank weak-form and virial-domain argument of [Physical weak curvature and virial domain](physical-virial-domain.md) still applies. The exact current remains

$$
i[Q_{N,\alpha},A_{\rm for}]-Q_{N,\alpha}
=-3\mathfrak F^*M_{{\rm stop},\alpha}\mathfrak F
+\mathcal E_{{\rm for},\alpha},\qquad \mathfrak F=F_m.
\tag{28}
$$

At the smaller floor (2), an actual physical eigenstate in (22) therefore still must place essentially its full virial energy in the signed stopped-child multiplier. More precisely, with $\epsilon_N$ equal to a constant times the bracket in (27),

$$
\left|
3\operatorname{Re}M_{{\rm stop},\alpha}
[\mathfrak FQ_{N,\alpha}\psi,\mathfrak F\psi]
-\varepsilon\|\psi\|^2
\right|
\le C_{a_*}\epsilon_N\varepsilon\|\psi\|^2.
\tag{29}
$$

Both arguments are the original analyzed physical vectors. The exchanged sum supplies a new full-source rank gain and a lower sufficient current floor. It supplies no sign or spectral restriction for the stopped child, no coverage theorem at the natural radius, and no resolution of finite-mass positive point-spectrum accumulation.

## Provenance

The unit entry was read in full, and the Markdown style skill is applied. The sibling original-gate forest contraction result is a stated new input; the exact exchange (11), corrected-source check (17), rank budget and new floor are derived here. A helper independently checked the rational exponents in (24)--(27). No external source, other research unit, forum or AGENTS2.md was used. Only this new note was created; historical proofs and shared metadata were left unchanged.
