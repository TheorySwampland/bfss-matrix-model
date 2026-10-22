# Returned source conditional entropy

Batch 78 continuation: [joint quartic Gibbs entropy](core-child-quartic-gibbs.md) keeps complete child energy and the bosonic partition in one comparison, preserving actual covariance and fallback. Its quartic branch halves the logL coefficient with normalized classical free-energy constants explicit; a separate partition bound is fully rank uniform.

The actual returned source has a fermionic conditional-entropy deficit of order $N^2/L^2$ on its covered macro part. This statement uses almost all of the source after a small scalar inner cutoff; it does not first discard the fixed fraction lost by the sharp Yukawa projection. The environment marginal retains every sibling, center, spectator and source-label correlation. A common finite Fock embedding handles continuous analysis labels without dephasing their covariance.

The resulting original-source dimension inequality separates this negative entropy term from the entropy of the remaining Hilbert factors. A direct oscillator-moment bound makes the latter explicit for one completely returned two-child branch. Its positive order-$N^2\log L$ term is still larger than the proven negative term at the mass-safe collar. Thus the result is a quantitative correlation-preserving constraint, not a point-spectrum exclusion.

This is a batch-77 forward derivation. The unit entry was reread in full. The accepted input is [the returned Yukawa observation](core-child-yukawa-capacity.md), particularly (Y10)–(Y20) and (Y26), together with the exact support and mass scale of [the ordinary return](core-macro-normal-reference-return.md). No forum, partner unit, other research unit, or `AGENTS2.md` was accessed.

## Actual normalized source

Let $V$ be any finite-dimensional original input space, $M_V=\dim V$, and let $G=KT|_V$ be the full actual returned row, including its failed-geometry component. Write

$$
G^*G\ge gI_V,\qquad
G^*H_{\rm ret}G\le EI_V,\qquad
\|KT\|\le1,\qquad E\le C\mathfrak m_N,
\qquad \mathfrak m_N=d_N^{-1}N^{-4/3}.
\tag{E1}
$$

On each good label $j$, choose one largest child $k_j\ge N/2$. The child's own coordinates obey

$$
r_j\le L/\lambda_{N,k_j},\qquad
\tau_j\le ML/(\lambda_{N,k_j}\sqrt N),\qquad
\lambda_{N,k}=(N/k)^{1/6}\sqrt{d_k/d_N}.
\tag{E2}
$$

Here $M$ is the fixed operator-radius constant, distinct from $M_V$. Choose the fixed radial cutoff $\chi_j$ of the preceding note, zero for $r_j\le\rho_-$ and one for $r_j\ge\rho_+$, with both radii below the known inner-ball barrier. Let $A$ be multiplication by $\chi_j$ on good labels and the identity on the fallback. The actual inner observation, summed with its component norm weights, gives

$$
X=AG,\qquad X^*X\ge\gamma I_V,\qquad
\gamma=g-\varepsilon_{\rm in},\qquad
\varepsilon_{\rm in}\le C(E+h_{\lfloor N/2\rfloor}^2).
\tag{E3}
$$

Assume $\gamma>0$. Define the actual density operator

$$
s=\operatorname{Tr}_V(X^*X),\qquad
\rho=XX^*/s,\qquad
\gamma M_V\le s\le M_V.
\tag{E4}
$$

It has rank at most $M_V$, and $\|\rho\|\le s^{-1}$. Consequently

$$
S(\rho)\ge\log s\ge\log(\gamma M_V).
\tag{E5}
$$

All entropies use natural logarithms. The actual cross-label covariance of $X$ is present in $\rho$. No depleted reference source has been assigned the energy bound (E1).

## Weighted Yukawa expectation

For the selected child write

$$
B_j=2\sqrt2\,(k_jd_{k_j})^{-1/2}\overline S_j,
\qquad Z_j=Y_{k_j}/B_j,\qquad \|Z_j\|\le4\sqrt2.
\tag{E6}
$$

The preceding scalar weighted-form estimate, with $a_j=\chi_j/\sqrt{B_j}$, gives the original-input inequality

$$
\sum_{j\ {\rm good}}G_j^*\chi_j^2(1+Z_j)G_j
\le\eta_a I_V,
\qquad
\eta_a\le C\left(\sqrt N E+
N^{3/2}h_{\lfloor N/2\rfloor}^2\right).
\tag{E7}
$$

The sum also denotes an actual analysis-label integral. There is no label-count factor: the commutator error is multiplied by each component norm, while the selected child energies sum to at most $CE$ because their inherited coefficients are uniformly positive.

Let $\Pi_{\rm good}$ be the good-label multiplication projection, and extend $Z=\bigoplus_jZ_j$ by zero on the fallback. Set

$$
w=\operatorname{Tr}(\rho\Pi_{\rm good}),\qquad
a=-\operatorname{Tr}(\rho Z),\qquad
\delta=\eta_a/\gamma.
\tag{E8}
$$

Taking the trace of (E7), dividing by $s$, and using (E4) proves

$$
\boxed{\qquad a\ge w-\delta,\qquad
\delta=O(N^{-5/2})\quad\hbox{if }\gamma\ge\gamma_0>0.
\qquad}
\tag{E9}
$$

This is an expectation constraint on the actual joint density. It does not assert a pointwise negative conditional expectation at every configuration.

For the normalized uniform trace on the child Fock fiber, the exact frequency calculation gives, for every real $t$,

$$
\frac1{D_j}\operatorname{Tr}_{\mathcal F_j}e^{-tZ_j(y)}
\le e^{t^2v_j(y)/2},\qquad
D_j=2^{8d_{k_j}},\qquad
v_j(y)=\frac{16r_j^2}{d_{k_j}B_j(y)^2}.
\tag{E10}
$$

The actual operator-radius cut and $r_j\ge\rho_-$ imply

$$
v_j(y)\le\frac{8\tau_j^2}{k_jr_j^2}
\le\frac{8M^2L^2}{k_j\lambda_{N,k_j}^2N\rho_-^2}
\le v_N,\qquad v_N\le C_{M,\rho_-}\frac{L^2}{N^2}.
\tag{E11}
$$

The field $v_j$ is the uniform Fock variance of $Z_j$, not a variance computed in the actual source state. Its smallness is useful through (E10), without a uniform-state assumption on $\rho$.

## Conditional entropy with continuous label

Choose $D_*\ge\max_jD_j$. Embed every selected child Fock space into a fixed $\mathcal F_*\cong\mathbb C^{D_*}$, and place all remaining variables in $\mathcal R$. The rest factor includes the actual analysis label, the selected child's bosonic coordinate, all sibling and center factors, and every spectator. Embed the fallback with a one-dimensional Fock factor, so $D_0=1$ and all its original Hilbert space lies in $\mathcal R$.

These are Hilbert-space identifications, not tensor-product assumptions on the state. They can be chosen measurably on the already supplied canonical return charts. Thus the entire direct-integral output embeds in $\mathcal F_*\otimes\mathcal R$, with a decomposable projection onto the valid Fock subspace at each label. The embedded $\rho$ is supported in that subspace. Set

$$
\rho_{\mathcal R}=\operatorname{Tr}_{\mathcal F_*}\rho,
\qquad
\sigma=\frac{I_{\mathcal F_*}}{D_*}\otimes\rho_{\mathcal R}.
\tag{E12}
$$

The actual environment marginal $\rho_{\mathcal R}$ retains its cross-label coherences. In particular, (E12) does not replace it by a diagonal integral over labels. Both $\rho$ and $\rho_{\mathcal R}$ have finite rank, since partial trace over $\mathcal F_*$ increases rank by at most $D_*$. Their entropies are therefore finite even for continuous labels and infinite-dimensional spectators.

The measured variational bound for relative entropy, as in [Berta–Fawzi–Tomamichel, Lemma 1 and Proposition 5](https://arxiv.org/pdf/1512.02615), is

$$
D(\rho\|\sigma)\ge
\operatorname{Tr}(\rho L)-\log\operatorname{Tr}(\sigma e^L)
\tag{E13}
$$

for every bounded self-adjoint $L$. To obtain it, apply nonnegativity of relative entropy to the normalized Gibbs state proportional to $e^{\log\sigma+L}$, then use the [Golden trace inequality](https://journals.aps.org/pr/abstract/10.1103/PhysRev.137.B1127), $\operatorname{Tr}e^{\log\sigma+L}\le\operatorname{Tr}(\sigma e^L)$. The right side of (E13) is a lower bound, not a claimed equality with the unrestricted quantum variational formula. Nonfaithful finite-rank $\sigma$ is handled by regularization. For a bounded $L$ not preserving its support, approximate $L$ in operator norm by finite-spectrum operators; the span of their spectral projections applied to $\operatorname{supp}\sigma$ is finite dimensional. This permits the finite-dimensional argument without incorrectly compressing $e^L$ to $e^{P L P}$.

For $t\ge0$ and $R>0$, define a bounded decomposable test operator $L_{t,R}$. On the valid good-label subspace it is

$$
\log(D_*/D_j)-tZ_j-\tfrac12v_Nt^2.
\tag{E14}
$$

On the valid fallback subspace it is $\log D_*$. On invalid padding, and outside the actual coordinate support if needed, set it to $-R$. The fiber moment bound (E10) gives, on the rest support of $\rho_{\mathcal R}$,

$$
\frac1{D_*}\operatorname{Tr}_{\mathcal F_*}e^{L_{t,R}}
\le(1+e^{-R})I_{\mathcal R},
\qquad
\operatorname{Tr}(\sigma e^{L_{t,R}})\le1+e^{-R}.
\tag{E15}
$$

This is an operator inequality for a decomposable multiplication field. It does not require the environment density to commute with the coordinate or label multipliers. The good valid contribution is $D_j^{-1}\operatorname{Tr}e^{-tZ_j-v_Nt^2/2}\le1$; the fallback valid contribution is exactly one.

The actual state has no padding mass. Therefore

$$
\operatorname{Tr}(\rho L_{t,R})
=\log D_*-\mathbb E_\rho[\log D_j]
+ta-\tfrac12v_Nt^2w.
\tag{E16}
$$

Use the exact identity

$$
D(\rho\|\sigma)=\log D_*+S(\rho_{\mathcal R})-S(\rho),
\tag{E17}
$$

let $R\to\infty$ in (E13), and optimize in $t$. For $w>0$ this proves

$$
\boxed{\quad
S(\rho)\le S(\rho_{\mathcal R})
+\mathbb E_\rho[\log D_j]-\mathcal D_N,
\qquad
\mathcal D_N=\frac{(w-\delta)_+^2}{2v_Nw}.
\quad}
\tag{E18}
$$

Set $\mathcal D_N=0$ when $w=0$. The padding dimension cancels completely. Since $D_0=1$,

$$
\mathbb E_\rho[\log D_j]
=8\log2\,\mathbb E_\rho[\mathbf1_{\rm good}d_{k_j}].
\tag{E19}
$$

If $w\ge2\delta$, then $\mathcal D_N\ge w/(8v_N)\ge c wN^2/L^2$. At a fixed positive good mass it has the same order as the earlier pointwise rank decrement, with no constant-fraction sharp-projection loss. If most mass is in the fallback, the inequality correctly leaves its entropy in $S(\rho_{\mathcal R})$ and weakens the decrement.

Combining (E5) and (E18) gives the original-source dimension inequality

$$
\boxed{\quad
\log\dim V\le
S(\rho_{\mathcal R})
+8\log2\,\mathbb E_\rho[\mathbf1_{\rm good}d_{k_j}]
-\mathcal D_N-\log\gamma.
\quad}
\tag{E20}
$$

The auxiliary $\sigma$ is used only to prove an entropy inequality. Neither $\sigma$ nor a product of marginals is substituted for the actual source covariance in any spectral count. The original depleted covariance and its bounded-row comparison remain exactly as in the preceding note.

## Original mass-time covariance

The same entropy mechanism applies directly to the actual finite-rank subcovariance inside the restored heat-capacity operator. Keep the original depletion data $0\le\mathcal B\le I$, $\Pi_V\mathcal B\Pi_V\le\varepsilon_{\rm crit}I_V$ and $C_{\rm ret}=KT(1-\mathcal B)T^*K^*$. Let $R$ be the scalar restoration row: $R_j=\chi_jW_j$ on good labels, where $W_jG_j=G_j$ is the actual compact support mask, and $R_0=I$ on the fallback. Then $RKT|_V=X$. Define

$$
S_\beta=R e^{-\beta H_{\rm ret}/2}KT\sqrt{1-\mathcal B}\,\Pi_V,
\qquad
\Gamma_\beta=S_\beta S_\beta^*,\qquad
\mathcal C_\beta^R=R e^{-\beta H_{\rm ret}/2}C_{\rm ret}e^{-\beta H_{\rm ret}/2}R^*.
\tag{E21}
$$

All covariance blocks remain present, and $0\le\Gamma_\beta\le\mathcal C_\beta^R$. The actual form bound (E1), followed by the bounded depletion comparison, gives

$$
\|S_\beta-X\|\le d_\beta:=\sqrt{\beta E/2}+\sqrt{\varepsilon_{\rm crit}},
\qquad
S_\beta^*S_\beta\ge g_\beta I_V,
\qquad
g_\beta=(\sqrt\gamma-d_\beta)^2,
\tag{E22}
$$

provided $d_\beta<\sqrt\gamma$. Let $T_{\rm good}$ be $1+Z_j$ on good labels and zero on the fallback. Its norm is at most $1+C_0$, $C_0=4\sqrt2$. Since $X$ and $S_\beta$ are contractions, the original weighted observation (E7) transfers as the bounded estimate

$$
S_\beta^*T_{\rm good}S_\beta
\le\left[\eta_a+2(1+C_0)d_\beta\right]I_V.
\tag{E23}
$$

No form energy of $S_\beta$, of its scalar restoration, or of a sharply selected vector is inferred in this step. Normalize $\rho_\beta=\Gamma_\beta/\operatorname{Tr}\Gamma_\beta$ and define its actual good mass $w_\beta=\operatorname{Tr}(\rho_\beta\Pi_{\rm good})$. Equations (E22)–(E23) yield

$$
-\operatorname{Tr}(\rho_\beta Z)\ge w_\beta-\delta_\beta,
\qquad
\delta_\beta=\frac{\eta_a+2(1+C_0)d_\beta}{g_\beta}.
\tag{E24}
$$

The restoration $R$ makes the same geometric variance bound (E11) valid on this heat-spread source. Repeating the padded entropy argument proves the original-input inequality

$$
\boxed{\quad
\log\dim V\le
S((\rho_\beta)_{\mathcal R})
+\mathbb E_{\rho_\beta}[\log D_j]
-\frac{(w_\beta-\delta_\beta)_+^2}{2v_Nw_\beta}
-\log g_\beta.
\quad}
\tag{E25}
$$

The fraction is zero when $w_\beta=0$. This is a constraint on an actual subcovariance of $\mathcal C_\beta^R$, rather than on a substituted product reference. In particular it is compatible with the exact retained-rank comparison $\dim V\le N_{[g_\beta,\infty)}(\mathcal C_\beta^R)$.

At the original mass time,

$$
\beta=b\mathfrak m_N^{-1},\qquad
d_\beta\le\sqrt{bC/2}+\sqrt{\varepsilon_{\rm crit}},\qquad
w_\beta\ge(\sqrt{w\gamma}-d_\beta)_+^2.
\tag{E26}
$$

The good-mass bound follows from the Hilbert–Schmidt triangle inequality, $\|\Pi_{\rm good}X\|_{\rm HS}^2=ws\ge w\gamma M_V$, $\|S_\beta-X\|_{\rm HS}\le\sqrt{M_V}d_\beta$, and $\operatorname{Tr}\Gamma_\beta\le M_V$. For a fixed positive original good-mass lower bound, choose the fixed constant $b>0$ and critical loss sufficiently small that $g_\beta$ stays positive and $\delta_\beta$ is less than half the resulting good-mass lower bound. Then (E25) retains an order-$N^2/L^2$ deficit at the original inverse-mass scale. This condition is quantitative; the entropy deficit is not claimed at an arbitrarily large heat-time constant. The remaining unknown is the entropy of the actual correlated environment marginal.

## Explicit remaining entropy on one branch

A useful benchmark follows when the actual source is covered by one fixed two-child branch and has no additional unthermalized spectator. This is a separate coverage hypothesis, not a consequence of (E1). Let its complete ordinary Hamiltonian be

$$
H_{\rm prod}=\widetilde H_m+\widetilde H_n-h_N^2\Delta_r,
\qquad m+n=N,
\tag{E27}
$$

with $|z^m|^2+|z^n|^2\le L^2$ and $X<|r|<2X$. After the scalar inner cutoff, its normalized density still has total form energy

$$
\operatorname{Tr}(\rho H_{\rm prod})\le e,
\qquad e\le C(E+h_N^2)/\gamma.
\tag{E28}
$$

The selected child has $\lambda_{N,k}\asymp1$, so the cutoff's derivative in parent coordinates costs only $Ch_N^2$. This assertion concerns the scalar cutoff alone; no sharp matrix projection has been differentiated.

From the exact Yukawa frequency sum, $\|Y_k(y)\|\le C_Y|y|$ with $C_Y=8\sqrt2$. In parent coordinates,

$$
\frac{s_{N,k}}{\lambda_{N,k}}
=\sqrt{\frac{k d_k}{N d_N}},\qquad
\sum_{k\in\{m,n\}}\left(\frac{s_{N,k}}{\lambda_{N,k}}\right)^2\le1.
\tag{E29}
$$

Consequently the sum of the two child Yukawa norms is at most $C_YL$. Since the quartic part is nonnegative and both complete children are nonnegative,

$$
\operatorname{Tr}(\rho K_z)\le e+C_YL,
\qquad
\operatorname{Tr}(\rho K_r)\le e,
\tag{E30}
$$

where both kinetic forms have coefficient $h_N^2$. The first ordinary-moment statement is legitimate on this compact coordinate support: the Yukawa multiplication is bounded there, so the closed form equals the nonnegative ordinary kinetic-plus-quartic form plus a bounded perturbation. It does not assume a global finite moment for the original state.

For a density operator in $D$ Euclidean coordinates with $\operatorname{Tr}(\rho|x|^2)\le Q$ and $\operatorname{Tr}(\rho(-h^2\Delta))\le P$, the oscillator Gibbs variational bound is

$$
S(\rho)\le D\,\mathfrak s\left(\frac{\sqrt{QP}}{Dh}-\frac12\right),
\qquad
\mathfrak s(u)=(u+1)\log(u+1)-u\log u.
\tag{E31}
$$

The argument of $\mathfrak s$ is nonnegative by uncertainty. To prove the estimate, choose oscillator length $\ell$ and bound the total number expectation by $\tfrac12(Q/\ell^2+\ell^2P/h^2)-D/2$. Minimize in $\ell$, then use the product oscillator Gibbs state with that mean occupation. Correlations between coordinates do not increase the maximum entropy at fixed total occupation.

Put

$$
D_z=9(d_m+d_n),\qquad
n_z=\max\left\{0,\frac{L\sqrt{e+C_YL}}{D_zh_N}-\frac12\right\},
\qquad
n_r=\max\left\{0,\frac{2X\sqrt e}{9h_N}-\frac12\right\}.
\tag{E32}
$$

Subadditivity applied only as an entropy upper bound, followed by (E30)–(E31), bounds the rest entropy. Adding the selected Fock term in (E18) gives

$$
\boxed{\quad
\log\dim V\le
D_z\mathfrak s(n_z)+9\mathfrak s(n_r)
+8(d_m+d_n+1)\log2
-\mathcal D_N-\log\gamma.
\quad}
\tag{E33}
$$

The extra one in the fermion count is the relative-center Clifford factor. No independent-child density is used. An additional finite spectator contributes its entropy bound; an arbitrary unthermalized spectator cannot be discarded.

For the mass-safe scales $L=N^{1/6+\eta}$ and polynomial $X$, $D_zh_N$ stays bounded above and below by positive constants, while $e=O(\mathfrak m_N)$. Thus the positive terms in (E33) have the explicit size

$$
\frac32D_z\log L+O(N^2)+O(\log X+\log N),
\tag{E34}
$$

whereas the proven deficit at $w=1$ is of order $N^2/L^2=N^{5/3-2\eta}$. The bound is finite but does not have a negative asymptotic exponent. This calculation identifies the unresolved task as reducing the joint bosonic/environment entropy, not merely improving an ambient Fock-rank count.

## Consequence and limit

The new conditional-entropy theorem uses the actual low-form source and the exact inherited operator support. It pays only the scalar inner observation loss, allows continuous labels, keeps the full environment marginal, and treats fallback mass explicitly. It is stronger than a statement about a small subspace of the uniform Fock fiber: it constrains the quantum entropy of the actual correlated state.

The explicit count (E33) also shows why this constraint does not yet resolve the source capacity. The current elementary control of the bosonic remainder costs order $N^2\log L$, and no global bound on the fallback environment entropy has been established. Physics Atlas #70 remains unresolved.
