# Integrated kinetic transfer from a gapped Yukawa sea

Batch 78 continuation: [the actual sea-offset constraint](core-sea-offset-occupation.md) separates low-excitation anisotropic mass from isotropic mass with extensive hard occupation, without a gap assumption. It supplies a legitimate near-offset low-density observation but does not prove capture or the smooth-band hypotheses below.

## Result

An integrated moving-number identity avoids the number inverse in the preceding [spatial reconstruction](core-yukawa-sea-spatial-cost.md). The complete Yukawa force column controls its square term on the entire fermion module. A fast-pair version also removes the central-sector Hessian obstruction identically, and gives a strictly positive kinetic cost while allowing $O(h^{-1/2})$ fast excitations.

The transfer is conditional on a spatially defined gapped fast band and an integrated low-excitation estimate for that band. It does not require an exact vacuum section, a Gaussian fermion state, or a derivative bound for the annihilator residual. A complete-color identity gives an intrinsic sufficient condition for a positive pair cost on general gapped configurations; no localization near a particular Pauli representative is needed for that criterion.

These hypotheses have not all been established for the original actual packet. In particular its $B$ estimate alone does not identify such a band on an order-one neighborhood. Moreover, [the actual width bound](core-pauli-packet-width.md) rules out putting that packet in a shrinking neighborhood of the two-direction Pauli family. Thus the integrated mechanism is established, but the original packet transfer and point-spectrum question remain open. These seventy-seventh-batch derivations are pending independent review.

## Setting

Use the original coordinate and fermion spaces, with

$$
d=N^2-1,\qquad h=d^{-1},\qquad
\delta=(Nd)^{-1/2},\qquad
A(y)=\mathcal A_y,\qquad D_a=\partial_aA.
\tag{1}
$$

The real skew matrix $A$ is linear in the $9d$ coordinates. Its complete derivative family satisfies

$$
\sum_aD_a^*D_a=18NI,\qquad
\|A(y)\|_{\rm HS}^2=32N|y|^2.
\tag{2}
$$

Write $J(M)=-\frac i4\sum M_{rs}c_rc_s$ for the spin lift, with $\{c_r,c_s\}=2\delta_{rs}$. Then $F_a=J(D_a)$ is the original Yukawa force coefficient. The accepted complete force estimate is

$$
\boxed{\delta^2\sum_aF_a^2\le240I.}
\tag{3}
$$

It holds on the full fermion module, as recorded in [covariant transport](core-vacuum-covariant-transport.md). A sum of separate component norms is not substituted for (3).

On an open region, suppose that $A$ has smoothly separated positive fast, negative fast, and central clusters. The central cluster is retained in full and may contain nonzero frequencies. Let $K$ be the partial complex structure with eigenvalues $+i,-i,0$ on those clusters, choosing the orientation in which its fast vacuum has zero excitation number. If there are $m$ complex fast modes, set

$$
\mathcal N=\frac m2+J(K).
\tag{4}
$$

The cluster rank is locally constant. Every state of the central Fock factor belongs to the zero eigenspace of $\mathcal N$.

All integrated identities below first concern compact sections in this region, and then the original native form closure. A localized section includes the kinetic cost of its localization. No Hamiltonian spectral domain is assumed invariant under a supercharge or a fermion multiplier.

## Exact moving-number completion

Let $\psi$ be a compact section and $t\in\mathbb R$. Since $\partial_a\mathcal N$ is Hermitian, integration by parts gives

$$
\begin{aligned}
0&\le\sum_a\|h\partial_a\psi+t h(\partial_a\mathcal N)\psi\|^2\\
&=\|h\nabla\psi\|^2
-t h^2\langle\psi,(\Delta\mathcal N)\psi\rangle
+t^2h^2\sum_a\|(\partial_a\mathcal N)\psi\|^2.
\end{aligned}
\tag{5}
$$

Thus

$$
\boxed{
\|h\nabla\psi\|^2
\ge t L_N-t^2S_N,
\quad
L_N=h^2\langle\Delta\mathcal N\rangle,
\quad
S_N=h^2\sum_a\|(\partial_a\mathcal N)\psi\|^2.
}
\tag{6}
$$

The derivative of $b\psi$ has disappeared through integration by parts. There is no factor $(\mathcal N+2)^{-1}$. This is an exact kinetic inequality, rather than an assertion that the residual $C_f\mathcal R_a$ in the previous note is small.

More generally, (5)--(6) hold with any smooth Hermitian vector field $X_a$ in place of $\partial_a\mathcal N$, and $\sum_a\partial_aX_a$ in place of $\Delta\mathcal N$.

## Complete force control of the square

At a flat-band point with spectrum $\{+i\nu,-i\nu,0\}$, divided differences give

$$
\partial_aK=\frac1\nu\bigl(D_a-\mathcal E_K(D_a)\bigr),
\qquad
\mathcal E_K(M)=\frac1{2\pi}\int_0^{2\pi}e^{tK}Me^{-tK}\,dt.
\tag{7}
$$

The average removes every off-diagonal spectral block. Orthogonal conjugation lifts to unitary conjugation on the full Fock module. Hence the same average is a contraction of the complete operator column $(J(D_a))_a$. Equations (3) and (7) imply

$$
\boxed{
\left\|(\partial_a\mathcal N)_a\right\|_{\rm col}
\le\frac2\nu\|F\|_{\rm col},
\qquad
h^2\sum_a(\partial_a\mathcal N)^2
\le\frac{960h^2Nd}{\nu^2}I.
}
\tag{8}
$$

This includes the mixed fast-central terms and arbitrary central occupations. An estimate based only on the Hilbert--Schmidt norms of separate coefficient matrices would lose precisely this full-column structure.

For the Pauli frequency $\nu=2x/\sqrt N$, (8) becomes

$$
h^2x^2\sum_a(\partial_a\mathcal N)^2
\le\frac{240N^2}{d}I.
\tag{9}
$$

Uniform bounds of the same order hold on a gapped region with spectral gaps comparable to $N^{-1/2}$ and all frequencies bounded by $CN^{-1/2}$. To see this without summing individual modes, differentiate $[A,K]=0$:

$$
\operatorname{ad}_A(\partial_aK)
=\operatorname{ad}_K(D_a).
\tag{10}
$$

The derivative has only cross-cluster blocks. A smooth inverse of the nonzero commutator frequencies in (10) has a Fourier representation with $L^1$ norm at most $C\sqrt N$. Its conjugations lift to Fock unitaries and preserve the complete column norm. The $\operatorname{ad}_K$ factor has only the fixed frequencies $0,\pm1,\pm2$ and is another bounded finite-frequency multiplier. Therefore

$$
\boxed{
h^2\sum_a(\partial_a\mathcal N)^2\le C I
}
\tag{11}
$$

uniformly on such a region. No spectral gap within the retained central cluster is used. Equation (11) is a dimension-uniform bound, not a claim that its constant equals the flat-band constant in (9).

## The Pauli Laplacian and low excitation density

The scalar divergence in (6) can be determined at the balanced Pauli seed. Put

$$
\mathscr S(Z)=\sum_aD_aZD_a,\qquad T=A/\nu.
$$

The complete color sandwich and nine-gamma identities give

$$
\mathscr S(T)=7NT,\qquad
\|\mathscr S(Z)\|\le18N\|Z\|.
\tag{12}
$$

Riesz differentiation of the three-band function defining $K$ gives, for $M=\Delta K$,

$$
\|M\|\le CN/\nu^2=O(d),\qquad
P_cMP_c=0,\qquad P_+MP_-=0.
\tag{13}
$$

For example, the central block is proportional to $P_c\mathscr S(T)P_c/\nu^2$, and the last block to $P_+\mathscr S(T)P_-/\nu^2$; both vanish by (12).

Consequently $\Delta\mathcal N$ consists of a vacuum scalar, a fast number-preserving quadratic, and a mixed fast-central quadratic. If $\psi$ is normalized and $n=\langle\mathcal N\rangle$, the generalized CAR density bounds give

$$
\left|\langle\Delta\mathcal N\rangle-\lambda_0\right|
\le\|M\|\bigl(n+4N\sqrt n\bigr).
\tag{14}
$$

Indeed the fast density has trace $n$, and every fast-central covariance block has squared Hilbert--Schmidt norm at most a constant times $n$. This argument applies to arbitrary states, not only quasifree ones. Under the allowed bound

$$
\|\mathcal N\psi\|=O(\sqrt d),
\tag{15}
$$

the $h^2$-scaled error in (14) is $O(h^{1/4})$. Its number-preserving part is already $O(\sqrt h)$.

The exact vacuum scalar is four times the two-fast Born metric plus twice the mixed Born metric. Using the already computed trace data, with $r=u^2v^2$,

$$
h^2x^2\lambda_0
=\frac{(52-15r)N^4-108rN^2}{4d^2}.
\tag{16}
$$

At the balanced $x=2$ seed this tends to $401/32$, or $401/128$ in the Cartesian kinetic normalization. The central sector has not been discarded to obtain this positive divergence.

Equations (8), (14), and (16) illustrate why integration avoids the number-denominator loss. They do not by themselves give a spatial packet theorem from data at one point. Their uniform extension requires a region with the stated coefficient controls. An operator-relative perturbation $\epsilon$ of the seed changes the scaled Hessian by $O(\epsilon)$, including its formerly zero central block; shrinking such a neighborhood is excluded for the actual packet by the width theorem.

## Pair divergence with no central block

There is a version that does not rely on the special cancellation in (13). The derivative $\partial_a\mathcal N$ has excitation grades $\pm1$ and $\pm2$: the mixed fast-central terms have grade one, and pair creation or annihilation has grade two. Define

$$
X_a=\frac13\left(\operatorname{ad}_{\mathcal N}^{\,2}-1\right)
(\partial_a\mathcal N).
\tag{17}
$$

This is its Hermitian fast-pair part. If $\beta_a$ is the skew pair coefficient and

$$
K_a^*=\frac12\sum_{r,s}(\beta_a)_{rs}b_r^*b_s^*,
\qquad
c(y)=\frac12\operatorname{Tr}\sum_a\beta_a\beta_a^*,
\tag{18}
$$

then $X_a=2(K_a+K_a^*)$, with a simultaneous harmless sign change allowed by the annihilator convention.

The one-particle coefficient $Y_a$ of $X_a$ is supported entirely on the fast subspace. Differentiating $P_cY_a=Y_aP_c=0$ proves

$$
P_c\left(\sum_a\partial_aY_a\right)P_c=0.
\tag{19}
$$

This holds throughout any smooth gapped region, including where the central cluster splits. Moreover, differentiation of $\langle\Omega,X_a\Omega\rangle=0$ for an exact fast-vacuum section gives

$$
\mathcal P_f\left(\sum_a\partial_aX_a\right)\mathcal P_f
=4c(y)\mathcal P_f.
\tag{20}
$$

Both statements are uniform over the entire central Fock factor.

On a region with gaps comparable to $N^{-1/2}$, Riesz differentiation and (2) give a one-particle bound $\|\sum_a\partial_aY_a\|\le Cd$. The same CAR argument as in (14), now also allowing fast anomalous blocks, yields the integrated relation

$$
\boxed{
h^2\left\langle\sum_a\partial_aX_a\right\rangle
=4h^2\langle c(y)\rangle+O(h^{1/4})
}
\tag{21}
$$

for normalized sections satisfying (15). Integrating the pointwise CAR estimate uses $\int n\le\|\mathcal N\psi\|$ and Cauchy--Schwarz for the mixed term. The grade-two extraction in (17) is a fixed Fourier multiplier under $e^{it\mathcal N}$, so the complete force argument also gives

$$
h^2\sum_aX_a^2\le C I.
\tag{22}
$$

Combining (5), (21), and (22) proves a positive order-one kinetic floor whenever

$$
\liminf h^2\langle c(y)\rangle>0.
\tag{23}
$$

The constants depend on the spectral gap bounds; the conclusion does not lose a factor $h$ from reconstructing with $\mathcal N^{-1}$. No smallness of $C_f\mathcal R_a$ is asserted or needed in this integrated argument.

## Intrinsic criterion for a positive pair cost

Condition (23) can be checked without a Pauli-neighborhood assumption. Let

$$
H=iA,\qquad E_a=iD_a,
$$

which are Hermitian one-particle matrices. The exact complete-color identity is

$$
\boxed{\sum_aE_aHE_a=-7NH.}
\tag{24}
$$

The color sandwich contributes $-N$, and $\sum_{j=1}^9\gamma_j\gamma_i\gamma_j=-7\gamma_i$ supplies the other factor; inserting the three factors of $i$ gives the sign in (24).

Suppose the positive and negative fast spectra lie in $[g,\Lambda]$ and $[-\Lambda,-g]$, while the entire retained central spectrum satisfies $|\lambda_c|\le\epsilon\Lambda$, with $0\le\epsilon\le1$. Let $r_c=\operatorname{rank}P_c$ and

$$
\mathcal T=\sum_a\|P_+E_aP_-\|_{\rm HS}^2.
$$

Tracing (24) against $H$ gives

$$
\sum_{a,r,s}\lambda_r\lambda_s|(E_a)_{rs}|^2
=-7N\operatorname{Tr}(H^2).
\tag{25}
$$

The fast same-sign contribution is nonnegative. Every term with at least one central index has total absolute value at most

$$
2\epsilon\Lambda^2\sum_{a,r\in c,s}|(E_a)_{rs}|^2
=36\epsilon N\Lambda^2r_c,
$$

by $\sum_aE_a^2=18NI$. The opposite fast contribution has absolute value at most $2\Lambda^2\mathcal T$. Hence

$$
2\Lambda^2\mathcal T
\ge7N\operatorname{Tr}(H^2)-36\epsilon N\Lambda^2r_c.
\tag{26}
$$

The pair derivative divides each opposite-sign matrix entry by a gap at most $2\Lambda$. Thus

$$
\boxed{
c(y)\ge\frac{\mathcal T}{8\Lambda^2}
\ge\frac{N}{16\Lambda^2}
\left(7\frac{\operatorname{Tr}(H^2)}{\Lambda^2}-36\epsilon r_c\right).
}
\tag{27}
$$

Here $\operatorname{Tr}(H^2)=32N|y|^2$ exactly. If $|y|$ is bounded below, $\Lambda\asymp N^{-1/2}$, and the central band is sufficiently narrow for the bracket to be at least $c_0d$, (27) gives $c(y)\ge c_1d^2$. Together with the cluster separation $g-\epsilon\Lambda\ge c_2N^{-1/2}$ and (15), this supplies the hypothesis in (23) on an entire region.

For an exact central kernel, $\epsilon=0$ and

$$
c(y)\ge\frac{7N\operatorname{Tr}(H^2)}{16\Lambda^4}.
\tag{28}
$$

At a flat Pauli frequency this implies $h^2x^2c\ge7N^4/(8d^2)$; the previously computed exact pair value is larger. Equation (27) is a general coefficient criterion, rather than a repetition or an assumption of that special trace calculation.

## A density-sensitive pair estimate

One can also retain the excitation dependence in the square term. The complete pair coefficient frame gives

$$
\sum_a\|K_a\psi\|^2
\le\frac\lambda2\|\mathcal N\psi\|^2,
\qquad \lambda\le Cd
\tag{29}
$$

on a uniformly gapped region. At the Pauli point one may take $\lambda=N^2/x^2$. This follows by viewing the coefficient matrices as a frame in the antisymmetric two-particle space; the original complete $D_a$ frame has norm $O(N)$ and the spectral division contributes $O(N)$.

Put

$$
a_N=\frac{h^2\lambda}{2}\|\mathcal N\psi\|^2,
\qquad b_N=h^2\langle c(y)\rangle.
$$

The exact CAR pair commutator and Cauchy--Schwarz imply

$$
h^2\sum_a\|X_a\psi\|^2
\le4\bigl(\sqrt{a_N+b_N}+\sqrt{a_N}\bigr)^2.
\tag{30}
$$

Optimizing the completed square with (21) therefore gives, when $a_N$ is bounded and $b_N$ stays positive,

$$
\boxed{
\|h\nabla\psi\|^2
\ge\bigl(\sqrt{a_N+b_N}-\sqrt{a_N}\bigr)^2-o(1).
}
\tag{31}
$$

At the balanced Pauli seed, the coefficient values are $b_N\to133/512$ and $a_N\le M^2/8+o(1)$ if $\|\mathcal N\psi\|\le M\sqrt d$. These are coefficient values to be used only after establishing the required spatial hypotheses. If $a_N\to0$, (31) recovers the pair part of the exact-vacuum cost. For bounded nonzero $a_N$ it remains strictly positive. The full-column bound (22) gives a different, coarser constant uniform over all fixed bounds in (15).

## Remaining actual step

The original pointwise relation $B=g_N\mathcal N_f$ at a balanced flat seed explains the allowed $O(\sqrt d)$ excitation count there. It does not extend that count automatically to a broad region where the one-particle frequencies, central band, and ground-energy offset vary. The integrated theorem therefore requires a genuine spectral and occupation estimate on the support of the actual packet.

If such an estimate supplies a uniformly gapped fast sea with a narrow enough central band, (21)--(27) transfer a nonzero part of its spatial cost without estimating the annihilator-residual derivative. This is weaker than transferring the entire $669/128$ angular metric and does not itself exceed the available kinetic budget. The width theorem further shows that checking these hypotheses solely in a vanishing relative neighborhood of the Pauli family cannot settle the actual problem.

The next useful target is a broad-region spectral occupation estimate compatible with the order-one spatial width, or an identity transferring the remaining mixed metric without imposing a small central band. No controlled native packet or eigenstate has been constructed here.

## Provenance

The inputs are the original force-column estimate, the full Pauli metric and central cancellation, and the actual normalization in the linked local notes. The new results are the integrated number completion, the full-column Fourier transfer, the low-density Hessian estimate, the pair-divergence mechanism, and the intrinsic Fierz lower bound (27). A reused helper developed the pair completion and its density estimate; a separate helper derived the Pauli spectral Hessian. Their estimates are used with every central mode retained.

The unit ENTRY was reread in full. No external source, other research unit, forum, partner material, shared metadata edit, or git action was used. This note does not assert that the actual packet satisfies the additional gapped-band hypotheses.
