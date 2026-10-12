# SU(4) uniform 2+2 channel

Date: 2026-10-12. Status: new tensor occupation estimate, low-orbit gap, endpoint rigidity, and actual ordinary-sector local Schur comparison, pending independent review. The unit [ENTRY.md](../ENTRY.md) and current [STATUS.md](../STATUS.md) were read. The argument uses the established SU(2) all-color comparison and the actual SU(4) threshold estimate. It proves the $2+2$ exterior contribution; it does not perform the global SU(4) gluing or assert absence of positive point spectrum.

## Result

Subsequent result: [uniform exterior gluing](su4-uniform-exterior-gluing.md) now uses this component, the other partitions, and the core to prove global ordinary and exact positive-superspin nonbinding and threshold-eigenvector absence above a fixed sufficiently large fourth-row cutoff. The local result here retains its stated independent scope.

Write

$$
D_*=3\,2^{-2/3},\qquad
G(a,b)=D_*(ab)^{2/3},\qquad
F_4(\lambda)=G(\lambda_3,\lambda_4),\qquad
\Omega_4(\lambda)=\frac{(1+\lambda_3)^{2/3}}{(1+\lambda_4)^{1/3}}.
\tag{1}
$$

Let $m=\lambda_4$ and $s=\lambda_1+\lambda_2$. Let $\tau=\tau^J_{4,\lambda,\chi}$ be the actual signed ordinary SU(4) essential threshold. The existing [actual threshold theorem](su4-qualitative-channel-extraction.md#sharp-essential-asymptotic) gives $|\tau-F_4|\le C\Omega_4$ on both weight lattices and for both signs.

There is a fixed sufficiently small intrinsic $2+2$ tube, with slow center annuli $r\asymp R$, on which the following holds. For every fixed $\delta>0$, there are $K_\delta,c_\delta>0$ such that

$$
\boxed{
q_4[u]-\tau\|u\|^2
\ge c_\delta\min\{R,m^2/R^2\}\|u\|^2,
\qquad
m\ge K_\delta,\quad R\ge\delta s^{2/3}.
}
\tag{2}
$$

Here $u$ belongs to the actual physical Dirichlet form domain of that tube and ordinary/sign sector. Internal block radii may range throughout the tube; neither internal factor is restricted to an eigenbasis, a bounded spectral window, or a high-second-row subspace. Thus (2) includes the nearly broken internal block at the lowest $2+2$ endpoint. The constants are independent of all row ratios. On a compact positive-fourth cone $ak\le\lambda_4\le\lambda_1\le Mk$, it includes the requested regime $E=\tau\asymp k^{4/3}$ and $R\ge\delta'k^{2/3}$.

The two main spectral inputs are

$$
\boxed{
H_2^{(1)}+H_2^{(2)}\ge\tau-C\Omega_4 N
}
\tag{3}
$$

on the scalar fast-occupation decomposition, with a lossless vacuum, and

$$
\boxed{
q_{22}[f]\ge\left(\tau+b\frac{m^2}{R^2}\right)\|f\|^2,
\qquad R\ge C m^{1/3},
}
\tag{4}
$$

on the full physical retained $2+2$ channel. Equation (3) is uniform in both internal color representations, every occupation, and both internal first rows. No new independent tensor-product spectral theorem is required.

There is also endpoint rigidity on compact positive-fourth cones: for every $\varepsilon>0$, an admitted $2+2$ channel with both internal spectral energies at least $\varepsilon k^{4/3}$ has total internal energy at least $\tau+g_\varepsilon k^{4/3}$ for large $k$. Hence a channel approaching the lowest leading threshold has

$$
\min(E_1,E_2)=o(k^{4/3}).
\tag{5}
$$

The full $2+2$ channel has no uniform leading gap above $F_4$: its lowest endpoint uses one internal block with vanishing leading energy. The orbital barrier in (4), rather than a nonexistent gap on the entire channel, covers that endpoint.

## Shifted tensor comparison

The [SU(4) internal lower note](su4-quantum-internal-lower.md#downward-shift-of-the-internal-label) proves that there is an absolute $M$ such that, in every internal color type,

$$
e_2(\mu;\zeta)
\ge F\bigl(\mu_1,(\mu_2-M)_+,(\mu_3-M)_+\bigr).
\tag{6}
$$

Every allowed internal fourth row obeys $\mu_4\le6$. Set $M_* =\max\{M,6\}$ and

$$
\mu^\flat=(\mu_1,(\mu_2-M)_+,(\mu_3-M)_+,0).
\tag{7}
$$

Replacing an internal skew matrix of spectrum $\mu$ by the matrix with spectrum $\mu^\flat$ in its own eigenframe changes its operator norm by at most $M_*$. Apply this replacement separately to the two internal blocks. It retains their arbitrarily large first rows exactly.

For the scalar $2+2$ fast oscillator, the stabilizer of the center direction is $\operatorname{Spin}(8)$. Ignoring finite color multiplicities, each bosonic creator has type $8_v$, and each fermionic creator has one of $8_s,8_c$. These embed in the restrictions of $9$ and $16$ of Spin(9). Thus level $n$ embeds in the restriction of

$$
U_n=(9\oplus16)^{\otimes n}.
\tag{8}
$$

The relative center Clifford module has orthogonal weights of absolute value at most two. The compact-group induction identity $\operatorname{Ind}_{\operatorname{Spin}(8)}^{\operatorname{Spin}(9)}\operatorname{Res}V\simeq V\otimes L^2(S^8)$ therefore implies that an admitted ordinary target has an occurrence

$$
V_\lambda\subset V_\mu\otimes V_\nu\otimes\mathcal H_\ell\otimes V_\sigma,
\qquad \sigma_1\le n+2.
\tag{9}
$$

This is only a necessary occurrence; color, graded exchange, and conjugation conditions may remove terms. The [occurrence-to-orbit implication](su4-quantum-internal-lower.md#representation-to-orbit-implication) gives skew matrices

$$
L=A+B+C+S,
\qquad \operatorname{spec}_{\rm skew}L=\lambda,
\quad \operatorname{rank}C\le2,
\quad \|iS\|_{\rm op}\le n+2.
\tag{10}
$$

Replace $A,B$ by $A^\flat,B^\flat$ as in (7), and discard $S$. The classical $2+2$ channel inequality, applied to these arbitrary orientations, gives

$$
\begin{aligned}
e_2(\mu;\zeta_1)+e_2(\nu;\zeta_2)
&\ge F(\mu^\flat)+F(\nu^\flat)\\
&\ge G\bigl((\lambda_3-h_n)_+,(\lambda_4-h_n)_+\bigr),
\qquad h_n=n+2+2M_*.
\end{aligned}
\tag{11}
$$

The notation $F(\mu^\flat)$ uses its first three entries. This step has no dependence on the sizes of $\mu_1,\nu_1$, and does not separately sum two errors that could grow with those rows.

For every $a\ge b\ge0$ and $h\ge1$,

$$
0\le G(a,b)-G((a-h)_+,(b-h)_+)
\le Ch\frac{(1+a)^{2/3}}{(1+b)^{1/3}}.
\tag{12}
$$

When $b\ge2h$, integrate the two explicit derivatives of $G$ along the downward segment. When $b<2h$, bound the whole $G$ by the right side, using $G/\Omega\le C(1+b)\le C'h$. Combining (11), (12), and the actual threshold upper gives

$$
e_2(\mu;\zeta_1)+e_2(\nu;\zeta_2)
\ge\tau-C(n+1)\Omega_4.
\tag{13}
$$

It holds for every $n$, including $n$ comparable with or greater than $m$. For a superspin target, passage to an ordinary constituent costs at most two additional units in (10); consequently the same statement with $h_n=n+4+2M_*$ holds relative to the actual signed superspin threshold. This statement does not assert that an occupation projection preserves superspin.

## Lossless physical vacuum

On the fast vacuum, both internal blocks are physical color singlets. Every admitted physical $2+2$ internal spectral energy $I=E_1+E_2$ satisfies

$$
I\ge\tau.
\tag{14}
$$

Here is the required upper insertion, which avoids assuming an unproved equality of different channel thresholds. Approximate the two internal spectral packets in the common charge graph norm by smooth compactly supported packets, retaining their finite symmetry and Clifford orbits. At fixed total energy above $I$, prepare the center harmonic and free radial phase in the prescribed physical channel. Impose the actual graded equal-block exchange before lifting. The $2+2$ normal bundle has four connecting root pairs. On a fixed compact internal support their common scalar-center vacuum, exact positive density, and smooth gauge reconstruction give the same $O_K(R^{-1/2})$ charge defect as the five-pair [explicit SU(4) upper lift](su4-quantum-channel-upper.md#positive-energy-lift). Both internal Hamiltonians remain in the slow charge. Sending the separation to infinity, and then removing the internal packet approximation, yields an escaping form Weyl sequence. Ordinary rotation and conjugation covariance are exact. Thus the actual essential threshold is at most every such $I$, proving (14). The [exact superspin insertion below](#exact-superspin-insertion-for-every-partition) proves the stronger statement needed in (22), for every proper partition and full continuous internal spectral support.

Normalize the relative center by

$$
Z=\tfrac12\operatorname{diag}(1,1,-1,-1),\qquad
c_i=a_iZ,\qquad r=|a|.
$$

The scalar fast frequency is $r$. Four complex connecting root planes supply sixty-four real transverse bosons, with total zero-point energy $32r$, cancelled by the fast fermion ground. With $N=N_b+N_f$ counted above that neutral vacuum,

$$
H_f^0=rN,\qquad
T_f+V_0=r(N_b+32),\qquad
N\ge2(1-P_0).
\tag{15}
$$

The final assertion follows from central $U(1)$ neutrality: every creator has charge $+1$ or $-1$, so total occupation is even. The scalar occupation projections commute with the internal Hamiltonian sum. Equation (14) handles $n=0$ exactly, and (13), with $n+1\le\tfrac32 n$ on $n\ge2$, proves (3). This is the occupation input needed for an actual complementary gap.

## Low relative orbital degree

The [exact classical internal envelope](su4-classical-channel-envelope.md#internal-envelope) is

$$
\mathcal M(a,b,c,d)
=\min\left\{F(b,c,d),\ D_*\bigl[(ad)^{2/3}+(bc)^{2/3}\bigr]\right\}.
\tag{16}
$$

It is coordinatewise nondecreasing. Collapsing the last two SU(2) coordinate radii into their sum and using Cauchy–Schwarz gives $F(b,c,d)\ge G(b,c+d)$. Thus

$$
\mathcal M(a,b,c,d)\ge2^{2/3}G(c,d).
\tag{17}
$$

Indeed $b(c+d)\ge2cd$, while the second branch in (16) is at least $2G(c,d)$.

In a physical vacuum channel of scalar relative degree $\ell$, remove the relative Clifford module and apply the downward internal shifts. The combined internal skew form differs from the target by operator norm at most $\ell+D_0$, where $D_0=2+2M_*$. Equations (6) and (16) imply

$$
I\ge\mathcal M\bigl((\lambda_1-\ell-D_0)_+,\ldots,(\lambda_4-\ell-D_0)_+\bigr).
\tag{18}
$$

If $m\ge16D_0$ and $\ell\le m/16$, each shifted row is at least $7/8$ of its original value. Hence

$$
I\ge A_*F_4,
\qquad A_*=(49/32)^{2/3}>1.
\tag{19}
$$

Since $\Omega_4/F_4\le C/m$ uniformly in all row ratios, increasing the fixed lower cutoff on $m$ gives

$$
I-\tau\ge gF_4\ge gD_*m^{4/3}
\qquad(\ell\le m/16).
\tag{20}
$$

For $\ell>m/16$, the canonical relative kinetic energy is at least $m^2/(512r^2)$. Combining this with (14), and using $r\asymp R$, proves (4) by orthogonal internal spectral and angular decomposition. It covers arbitrary mixtures of admitted energies and multiplicities, and the graded exchange condition only narrows that decomposition.

A useful stronger allocation retains almost all the internal form. For ordinary support in a fixed bounded-weight neighborhood, let $\tau_0$ be the minimum of its actual signed ordinary thresholds. Set $B_R=bm^2/R^2$ and $\theta_R=B_R/(gF_4)\le C m^{2/3}/R^2$. The same low/high-$\ell$ split gives

$$
q_{22}[f]\ge(1-\theta_R)q_{\rm int}[f]
+\theta_R\tau_0\|f\|^2+B_R\|f\|^2+T_{\rm radial}[f].
\tag{21}
$$

For a raw coefficient to be restored to exact superspin $(\kappa,\chi)$, the reducing slow projector $\Pi$ commutes with $H_2^{(1)}+H_2^{(2)}$. Put $\Delta=\tau^W_{4,\kappa,\chi}-\tau_0=O(\Omega_4)$. The physical channel insertion gives

$$
q_{\rm int}[f]\ge\tau^W_{4,\kappa,\chi}\|f\|^2-\Delta\|(1-\Pi)f\|^2.
\tag{22}
$$

Substitution into (21) loses $\theta_R\Delta=O(B_R/m)$, in addition to the usual leakage term. This supplies the retained barrier for the label-uniform Clifford transfer; it does not replace that transfer by a spatially local superspin projection.

## Endpoint rigidity

The entire $2+2$ channel cannot have a positive leading gap: allocate $\lambda_1$ to the relative simple form, $\lambda_2$ to one rank-one internal angular form with zero classical cost, and $(\lambda_3,\lambda_4)$ to the other block. This is the nested $2+1+1$ endpoint.

There is nevertheless strictness whenever both classical block costs are positive. Each block then has at least two nonzero angular charges, and its SU(2) angular minimum is attained with finite active coordinate radii. In the disjoint-triangle permutahedron argument from the classical envelope note, every active internal parameter $u_i=y_i/q_i$ is finite and positive. Give the isolated relative column zero energy. At every vertex carrying the four positive target charges, a $2+1+1$ allocation has pair cost at least $F_4$ plus a strictly positive internal singleton kinetic cost $u_i y_i/2$. A $3+1$ allocation has triple cost at least $F(\lambda_2,\lambda_3,\lambda_4)>F_4$. A $2+2$ allocation has cost at least $2F_4$. These exhaust the possibilities, including an unused isolated column. Exchange concavity therefore gives

$$
F(A)+F(B)>F_4(L)
\quad\text{if }L=A+B+C,\quad\operatorname{rank}C\le2,\quad F(A),F(B)>0.
\tag{23}
$$

On a compact normalized positive-fourth cone, this becomes a uniform gap if both actual internal energies are at least $\varepsilon k^{4/3}$. To see the needed compactness, suppose otherwise and divide all angular forms by $k$ and energies by $k^{4/3}$. Apply (6) first, so the two normalized energies dominate the exact classical costs of downward-shifted forms; the total target displacement is $O(k^{-1})$.

If both internal first singular values diverge, bounded energy and $F(a,b,c)\ge G(a,b+c)$ force both smaller-row sums to zero. The target then approaches a sum of three simple forms, of rank at most six, contradicting its fourth row bounded below. If only the first row of $A$ diverges, its smaller rows again vanish. Deleting the leading simple part of $A$ and the relative simple form forces the other block's first two rows to be at least $\lambda_3-o(1),\lambda_4-o(1)$. That block already costs $F_4-o(1)$, contradicting a positive lower energy $\varepsilon$ in the first block. The internal forms, and hence the relative form, are therefore bounded. Passing to a subsequential limit gives total energy $F_4$. Since the classical costs already sum to at least $F_4$, each equals its corresponding limiting energy and is positive. This contradicts (23).

Thus the gap and (5) hold for actual quantum spectral channels, including arbitrary allowed internal colors. The gap depends on the compact target cone and $\varepsilon$; simply saying that both energies are positive, without a uniform positive fraction, gives no uniform margin.

## Covariant fast line on two internal blocks

The $2+2$ decomposition is a symmetric pair:

$$
\mathfrak{su}(4)=\mathfrak k_0\oplus\mathfrak n,
\qquad
\mathfrak k_0=\mathfrak{su}(2)\oplus\mathfrak{su}(2)\oplus\mathfrak u(1),
\qquad [\mathfrak n,\mathfrak n]\subset\mathfrak k_0.
\tag{24}
$$

Use the intrinsic scalar-stratum projection from [SU(4) qualitative extraction](su4-qualitative-channel-extraction.md#covariant-scalar-stratum), with the two equal blocks locally labeled. Write $X=c+B_1+B_2+Y$, impose $e\cdot Y=0$ with $e=a/r$, and take $|B_1|+|B_2|,|Y|<\eta r$ for a sufficiently small fixed $\eta$. Equal-block exchange sends $a$ to $-a$ and swaps the two internal factors with their actual graded action. Every construction below is equivariant under this exchange.

The accepted one-charge fast projections $P_v$ exist with uniform finite oscillator moments and parameter derivatives on this small tube. Average them over the unit real spinor sphere and take the spectral projection near one, as in [covariant fast-line moment](covariant-fast-moment.md#covariant-spectral-average). This defines a smooth even, rotation- and gauge-covariant rank-one projection $P_{\rm cov}$.

The needed commutator control extends to the pair of SU(2) blocks by an elementary product lemma. Let $f(W_1,W_2)$ be a Banach-valued $C^2$ map with bounded Hessian, vanishing when both matrices have rank at most one. Write the singular-value decompositions as $W_j=Y_j+Z_j$, with $Y_j$ rank one, $|Y_j|=s_j$, and $|Z_j|\le\sqrt2s_j$. Rank-one directions span the ambient matrix space, so $D_1f(0,Y_2)=D_2f(Y_1,0)=0$. Therefore the first derivatives at $(Y_1,Y_2)$ are bounded by $Cs_1,Cs_2$ in the respective directions. Joint Taylor expansion gives

$$
\|f(W_1,W_2)\|
\le C\sum_{j=1}^2 s_j|Z_j|
\le C\sum_{j=1}^2\|\Lambda^2W_j\|_{\rm HS}.
\tag{25}
$$

Apply (25) to differences of one-charge projections, using the common product root vacuum whenever both blocks commute. With

$$
\mathcal C_{\rm int}^2
=\sum_{j=1}^2\sum_{a<b}|[B_{j,a},B_{j,b}]|^2,
$$

one obtains the smoothing estimate $\|P_{\rm cov}-P_v\|\le CR^{-2}\mathcal C_{\rm int}$, in every prescribed finite oscillator norm.

The retained diagonal has the same stronger vanishing. At a commuting pair of internal tuples, diagonalize each block. There are four root planes, each with its own separation vector. Their positive Gaussian and even fermionic ground factors have positive overlap with the scalar reference and zero Berry form. Changes of either internal diagonalizing frame have zero expectation; normal directions have no invariant covector under the corresponding internal Cartan stabilizer. If either tuple is zero, its full SU(2) stabilizer gives the same vanishing. The orbit-spin expectation cancels the derivative of $\log|\det K_e|$ root by root. In a moving transverse frame, the additional Gaussian vector-field divergence cancels the moving-frame derivative of that same density, now summed over four roots. The quadratic-fast bracket has zero expectation. These are the contractions in [covariant channel diagonal form](covariant-channel-diagonal-form.md#fixed-slice-cancellation), with four root factors instead of two; no new cross-root expectation survives in their product state.

Consequently the complete leading diagonal coefficient vanishes whenever both internal blocks commute. Apply (25) to that coefficient. After a normalized compact fast cutoff, let $J$ be the resulting exact isometry and $P=JJ^*$. On the physical slow core,

$$
\begin{aligned}
\|J^*Q_\alpha Jf-S_\alpha f\|
&\le CR^{-3}\bigl(\|\mathcal C_{\rm int}f\|+\|\nabla_{B_1,B_2,a}f\|\bigr)
+CR^{-5/2}\|f\|,\\
\|(1-P)Q_\alpha Jf\|^2
&\le CR^{-3}\bigl(\|\mathcal C_{\rm int}f\|^2+\|\nabla_{B_1,B_2,a}f\|^2\bigr)
+CR^{-2}\|f\|^2.
\end{aligned}
\tag{26}
$$

The fixed tube gives $\|V_{F,1}+V_{F,2}\|\le CR$. Hence the raw bound

$$
\|\mathcal C_{\rm int}f\|^2+\|\nabla f\|^2
\le C\bigl(q_{22}[f]+R\|f\|^2\bigr)
\tag{27}
$$

suffices. This replaces the high-internal-type coercivity used in the SU(3) application. Its additional $CR$ becomes exactly an allowed $CR^{-2}$ scalar error in the off-diagonal square. Equations (26)–(27) imply

$$
\|J^*Q_\alpha Jf\|^2\ge(1-CR^{-3})q_{22}[f]-CR^{-2}\|f\|^2,
\qquad
\|(1-P)Q_\alpha Jf\|^2\le CR^{-3}q_{22}[f]+CR^{-2}\|f\|^2.
\tag{28}
$$

The first formula uses physical slow coefficients, for which each $S_\alpha^2=H_{22}$. The corresponding averaged formula is equivalent.

## Actual complementary gap

The intrinsic orbit–slice differential has exactly the block form used in [intrinsic tube kinetic comparison](intrinsic-tube-kinetic-comparison.md), now with $\dim_{\mathbb R}\mathfrak n=8$. The moving transverse frame depends only on $a$, so both internal derivatives retain coefficient one. On $|Y|\le2L$, with $\eta_L=CL^2/(\epsilon R^2)$, the exact density-flattened kinetic inequality is

$$
T_X\ge T_{B_1}+T_{B_2}+(1-\epsilon)T_a+(1-\eta_L)T_f-CR^{-2}.
\tag{29}
$$

Here the gauge matrix has inverse norm $O(R^{-1})$, and the exact density is $|\det(K-C_\ell\mathcal A)|$. Its first and second logarithmic derivatives have the same $O(R^{-1})$ and $O(R^{-2})$ bounds. The longitudinal gauge-spin term stays in the positive ambient square. In particular, no fixed tube-width loss multiplies the internal energy.

By (24), the quartic potential splits exactly into its block-diagonal and off-block squares. Young's inequality gives

$$
V_4\ge(1-\epsilon)(V_1+V_2)+(1-C\eta-C\eta_L)V_0.
\tag{30}
$$

The internal Yukawa terms are kept inside $q_{\rm int}$, while the remaining background-fast and linear-fast terms have norms at most $C\eta R$ and $C|Y|$. Combining (29), (30), and (15) gives the actual local form bound

$$
\begin{aligned}
q_4[v]\ge{}&(1-\epsilon)q_{\rm int}[v]+(1-\epsilon)T_a[v]+c_0R\langle N\rangle_v\\
&-C(\eta+\eta_L)R(\langle N\rangle_v+\|v\|^2)
-C(\epsilon\eta R+L+R^{-2})\|v\|^2.
\end{aligned}
\tag{31}
$$

This is the physical Hamiltonian form, including arbitrary internal colors before vacuum extraction. Both ungauged SU(2) forms are nonnegative.

Apply (3) and repeat the invariant fast localization from [actual complementary gap](actual-threshold-complement-gap.md#projection-and-localization), with

$$
\epsilon=\frac{aR}{\tau+R},\qquad
L=\frac{A\sqrt{\tau+R}}R.
\tag{32}
$$

Choose the fixed tube width $\eta$ and $a$ small, then $A$ large. The scalar Gaussian tail and $\|P-P_0\|\le C\eta+O(R^{-j})$ ensure that a vector in $\ker P$ retains positive scalar occupation after localization. The fast IMS loss is $O(L^{-2})\le CR/A^2$. On the complementary fast region, $V_4\ge cR^2|Y|^2$ dominates $\tau+CR$. Finally choose the constants in

$$
R\ge K\Omega_4,\qquad R\ge R_0,\qquad R^5\ge K(\tau+R)^2
\tag{33}
$$

sufficiently large. The $C\Omega_4N$ occupation loss, the relative loss $\epsilon\tau\le aR$, and $\eta_L\le CA^2(\tau+R)^2/(aR^5)$ are then absorbed by the fast gap. This proves the actual compression bound

$$
\boxed{(1-P)H_{4,\lambda,\chi}(1-P)\ge\tau+cR.}
\tag{34}
$$

The Dirichlet base is a slow-center annulus with internal cutoffs $|B_1|+|B_2|<\eta r$ and a fast boundary $|Y|<\eta r$. The compact fast section vanishes before that boundary. Its smooth finite-rank fiber kernel preserves the equivariant $H^1_0$ domain at each fixed $R$, retains slow support, and respects the ordinary and conjugation labels and equal-block exchange. Thus (34) is a bound on an actual closed form compression. No claim about preservation of a sharp ambient-radius annulus is used.

## Schur comparison and uniform scale

For complementary input $g$, contraction of the exact charge against the covariant section gives the raw defect

$$
\|P Q_\alpha g\|
\le C\left(R^{-3/2}q_4[g]^{1/2}+R^{-1}\|g\|\right).
\tag{35}
$$

To obtain it, the leading frozen defect is $R^{-3/2}\|\mathcal C_{\rm int}g\|$. On the tube, $V_4\ge cR^2|Y|^2$ and the exact block commutator identity imply $\mathcal C_{\rm int}^2\le CV_4$. Ambient kinetic nonnegativity and $\|V_F\|\le CR$ therefore bound it by $C(q_4[g]+R\|g\|^2)$. The projected derivative remainder has the same bound; all remaining vacuum-bra terms cost $CR^{-1}\|g\|$. This proves (35) without internal spectral truncation.

Use one full physical charge restricted only on its ordinary/sign input. Its output is unrestricted. Equations (28), (34), (35) are precisely the hypotheses of the [restricted-input charge-map Schur identity](supersymmetric-schur-identity.md#restricted-input-and-unrestricted-output), with the graph form $q_{22}+1$. At $E=\tau$, put $h=1+\tau/(cR)$. The resulting Schur form obeys

$$
\mathfrak f_{\lambda,\tau}[f]
\ge(1-CR^{-3}h)q_{22}[f]-\tau\|f\|^2-ChR^{-2}\|f\|^2.
\tag{36}
$$

There is no inverse on a neighboring ordinary sector. The scalar loss after subtracting the threshold is at most

$$
C\bigl(R^{-2}+\tau R^{-3}+\tau^2R^{-4}\bigr).
\tag{37}
$$

For $m\ge1$, the established threshold estimate gives $\tau\le C\lambda_3^{2/3}m^{2/3}$. If $R\ge\delta s^{2/3}$, with $s\ge\lambda_3\ge m$, then

$$
\frac{\Omega_4}{R}\le C_\delta m^{-1/3},\qquad
\frac{(\tau+R)^2}{R^5}\le C_\delta m^{-2/3},
\qquad
\frac{1+\tau/R+\tau^2/R^2}{m^2}
\le C_\delta(m^{-2}+m^{-4/3}+m^{-2/3}).
\tag{38}
$$

Thus (33) holds once $m$ exceeds a fixed $K_\delta$, and (37) is a vanishing fraction of the barrier (4), uniformly in every larger radius and all row ratios. Writing $d[f]=q_{22}[f]-\tau\|f\|^2$, one obtains $\mathfrak f_{\lambda,\tau}[f]\ge\tfrac12d[f]$.

Exact square completion also gives the minimizing complementary vector $g_*(f)$ with

$$
\|g_*(f)\|^2
\le Ch\bigl(R^{-4}q_{22}[f]+R^{-3}\|f\|^2\bigr).
\tag{39}
$$

Let $\omega(R)=\min\{R,m^2/R^2\}$. Equations (4), (38), and (39) imply $\omega(R)\|g_*(f)\|^2=o(1)d[f]$; the additional coefficient is bounded by $C(R^{-3}+\tau R^{-4}+\tau^2R^{-5})=o(1)$. The exact complementary square controls $cR\|g-g_*\|^2$. Recovering the full norm of $u=Jf+g$ now proves (2).

## Exact superspin insertion for every partition

Let $\mathcal P$ be any physical proper partition of four, with its full internal spaces and actual graded equal-block permutation condition. Put

$$
I_{\mathcal P}=\sum_{a:n_a>1}H_{n_a}^{\rm phys},\qquad
T_{\mathcal P}=-\tfrac12\Delta_{\rm Jacobi},\qquad
K_{\mathcal P}=I_{\mathcal P}+T_{\mathcal P},
\qquad
\Pi=\Pi^{W_{\mathcal P}}_{\kappa,\chi}.
$$

All internal domains are retained. There is at least one free Jacobi vector, so $\ker K_{\mathcal P}=0$ even when an internal factor has a kernel. The total internal operator strongly commutes with the slow charges, physical rotations, and conjugation, hence with the exact normalized-charge superspin projector $\Pi$. The precise insertion assertion is

$$
\boxed{
I_{\mathcal P}\Pi\ge\tau^W_{4,\kappa,\chi}\Pi.
}
\tag{40}
$$

Equivalently, every spectral value $e$ of $I_{\mathcal P}$ on the nonzero joint channel subspace has $\tau^W_{4,\kappa,\chi}\le e$. This is an upper construction into the actual full superspin sector, rather than an inference from its ordinary constituents.

First, the joint superspin occurrence survives changing the positive center kinetic energy. On $I_{\mathcal P}>0$ and $T_{\mathcal P}>0$, write the normalized internal and free charges as $a_\alpha,b_\alpha$, with their graded convention. They form two mutually anticommuting Clifford families. The total normalized charge is

$$
c_\alpha
=\sqrt{\frac{I_{\mathcal P}}{I_{\mathcal P}+T_{\mathcal P}}}\,a_\alpha
+\sqrt{\frac{T_{\mathcal P}}{I_{\mathcal P}+T_{\mathcal P}}}\,b_\alpha.
\tag{41}
$$

A center momentum dilation $p\mapsto tp$, followed by the finite Spin(32) rotation of these two Clifford families, identifies (41) before and after the replacement $T_{\mathcal P}\mapsto t^2T_{\mathcal P}$. Its angle is the difference of $\arctan\sqrt{T/I}$ before and after scaling; its generator is a fixed multiple of $\sum_\alpha a_\alpha b_\alpha$. This rotation commutes with ordinary rotations, conjugation, and the physical permutation action, and preserves $I_{\mathcal P}$. Bounded spectral calculus defines it on continuous internal support. On $I_{\mathcal P}=0$, only the free active charge is present and its normalization is unchanged by the dilation. Consequently any nonzero joint internal band near $e$ supplies exact channel superspin packets in arbitrarily narrow total-energy bands near each fixed $E>e$. No internal eigenvector is assumed.

Choose such packets and their complete finite normalized-Clifford orbits. In center momentum variables, invariant smooth cutoffs may restrict to a compact region with nonzero momentum and distinct cluster velocities; the excluded collision sets have measure zero. The cutoff commutes with the exact channel superspin and can be made permutation- and conjugation-invariant. Smooth approximation in the remaining shape variables preserves a nonzero occurrence. Free-center propagation $e^{-itT_{\mathcal P}}$ commutes with $I_{\mathcal P}$, $K_{\mathcal P}$, and every joint symmetry. It therefore sends these exact channel packets to infinity without changing their spectral windows or labels. On compact regular momentum support, stationary phase localizes every finite orbit vector in a separated-center cone at radius comparable with $t$; inserting its smooth annular cutoff has vanishing norm and charge-graph error. Narrowing the source spectral window then makes this a channel form-Weyl construction at $E$.

For each fixed source approximation, approximate its finite internal charge orbit by a common compact smooth graph core, and only then let the center radius tend to infinity. The fixed-core lift is available for each partition directly from the arbitrary-rank exact slice formula: there are respectively three, four, five, and six connecting root pairs for $3+1$, $2+2$, $2+1+1$, and $1+1+1+1$. Their scalar-center product vacuum is neutral and cancels the bosonic and fermionic oscillator energies. With $X=Rc+B+R^{-1/2}t$ and compact $B$, the frozen-charge difference from the scalar center is $R^{1/2}O(B/R)=O_K(R^{-1/2})$; all other density, gauge, and oscillator terms have vanishing graph-core bounds as in the [explicit upper lift](su4-quantum-channel-upper.md#positive-energy-lift). For partitions with at least three blocks, the additional fast $tp_t$ term is $O(R^{-1})$ in physical units and causes no change. Finite equivariant patching and the actual permutation projection preserve these estimates. Thus every member of the finite slow charge orbit lifts to an actual form-Weyl packet at $E$, up to the errors from the chosen narrow source band and graph approximation.

To impose exact full superspin without an unjustified graph estimate on a nonscalar band, first apply the actual spectral cutoff

$$
P_{E,\delta}=\mathbf1_{[E-\delta,E+\delta]}(H_4),\qquad 0<\delta<E/2,
$$

to every lifted orbit vector. The form-Weyl residual makes the removed part tend to zero in form norm at fixed $\delta$: outside this window, $(x+1)/|x-E|$ is bounded. On the remaining positive window, $H_4^{-1/2}=E^{-1/2}+O_E(\delta)$ in operator norm. The first-order charge lift, and the source window about $E$, therefore give normalized-charge intertwining errors $o_R(1)+O_E(\delta)$ on the whole finite orbit. This uses bounded positive-window functional calculus, not the eigenstate-only graph estimate.

Let $L_{R,\delta}$ denote the bounded covariant lift including the internal cutoff and this actual spectral cutoff. If $s_I$ and $c_I$ are the channel and full normalized Clifford words, form the exact average

$$
\mathcal A(L_{R,\delta})
=2^{-16}\sum_{I\subset\{1,\ldots,16\}}
c_I L_{R,\delta}s_I^*.
\tag{42}
$$

The [finite Clifford identity](uniform-clifford-transfer.md#exact-average) makes (42) intertwine the exact superspin and conjugation actions. It differs from the unaveraged lift by $o_R(1)+O_E(\delta)$ on the chosen orbit, so its output is nonzero. Every term remains in the same bounded target energy window because the $c_I$ commute with $H_4$. Norm closeness there also gives form-norm closeness. The outputs remain weakly null, since the unaveraged finite orbit escapes and the full Clifford words are fixed bounded operators. Sending the source and graph errors to zero, then choosing $R$ large, and finally taking a diagonal sequence $\delta\downarrow0$, yields an exact full-operator $(\kappa,\chi)$ form-Weyl sequence at $E$.

Thus

$$
[e,\infty)\subset
\sigma_{\rm ess}\left(H_4|_{\mathscr H^{W,+}_{4,\kappa,\chi}}\right)
\tag{43}
$$

for every contributing internal spectral value $e$, with the endpoint obtained by closedness. Each individual construction uses a fixed $E>e\ge0$; no estimate uniform at total energy zero is required. Formula (43) proves (40), including continuous internal bands and actual internal kernels. In particular, (22) and the corresponding threshold-restoration inequality for $3+1$ or $2+1+1$ use the exact actual superspin threshold with the prescribed sign.

## Scope

The new $2+2$ input is complete at the local ordinary/sign form level and is uniform at the growing-energy joining scale. The block with vanishing leading internal energy is retained throughout. The two-block color issue is resolved by the shifted comparison (11); the lack of individual internal coercivity is resolved by the raw tube bound (27).

Equation (21), the actual-threshold restoration (22), and the same occupied estimate supply the corresponding algebraic inputs for exact superspin. A full superspin conclusion still uses the label-uniform Clifford transfer on the localized eigencharge orbit, rather than assuming that spatial cutoffs preserve superspin. Global SU(4) nonbinding additionally requires the other partition estimates and their invariant overlap construction. None of those global conclusions, or any statement about spectrum above the exact threshold, is asserted by (2).
