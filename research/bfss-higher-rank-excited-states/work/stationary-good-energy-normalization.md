# Stationary good energy normalization

Date: 2026-10-16. Batch: 052. Status: a common energy set of relative measure tending to one on which the entire original incoming coefficient matrix is uniformly invertible, and the normalized detector on the original fixed input differs from the selected local detector by $O(h^{35/8})=o(h^{13/3})$. The defining leading-image continuation of the original detector has a uniform nonzero local signal on the same energy window. Every atomic and singular spectral contribution is retained in the exceptional-set estimate. This proves a local normalized observation statement, not nonzero outgoing radiation. The unit [entry](../ENTRY.md) was reread in full. No unchanged certificate was rerun. Focused mathematical review is complete; the note is frozen for this batch.

## Same preparation

Use the common real parameter family from [the stationary diagonal source limit](stationary-diagonal-source-limit.md). Write $H=\mathbb H_h$, fix $E_*>0$, and take the central window

$$
J_h=[E_*-h,E_*+h].
\tag{1}
$$

Its fixed source space is the exact published coefficient space $\mathscr B_h$, with its original ordinary type, physical sign, odd profile, reflected supports, fast reconstruction, and endpoint map. The [source rank bound](stationary-source-channel-dimension.md#local-source-rank) gives

$$
n_h=\dim\mathscr B_h\le Ch^{-2}.
\tag{2}
$$

This is the original finite-rank phase projector, transported by its fixed shape and flux identification. No new source compression is made. The ambient boundary space and the high-fast target remain infinite dimensional.

Keep the full original extractor and reference normalization

$$
G(e)=\Gamma_{2,h}(e)\mathcal C_-,\qquad
f_0(e)=f(e)B(e)^{-1},\qquad G(e)f_0(e)=I_{\mathscr B_h}.
\tag{3}
$$

For $e\in J_h$, the same actual residual $a(e)=r(e)B(e)^{-1}$ has the accepted exact division

$$
a(e)=(H-e)u(e)+\vartheta((H-e)/h)b,
\qquad \|u(e)\|\le Ch^5,\qquad \|b\|\le Ch^6.
\tag{4}
$$

Here $b:\mathscr B_h\to\mathscr H$ is the physical spectral diagonal of that parameter family, and $\vartheta=1$ on $[-1,1]$. The vector-column $b$ is spectrally supported in $|\lambda-E_*|<2h$. All its atom fibers remain present. Its original-coordinate spatial weights are finite with the scaling factors recorded in the cited note; the quantitative argument below needs only its Hilbert norm.

Set

$$
R_\eta(e)=(H-e-i\eta)^{-1},\qquad
U_\eta(e)=f_0(e)-R_\eta(e)a(e),\qquad
A_\eta(e)=G(e)U_\eta(e).
\tag{5}
$$

The original input is one fixed unit vector $v\in\mathscr B_h$. In particular it may be the published captured odd source with its fixed Clifford datum. The operator $A_\eta$ is always inverted on the entire original coefficient space; it is never replaced by its scalar entry on $v$.

## Complete observation

Let $d(e)$ be the chosen scalar detector on the complete physical pair space at the observation section. Retain its actual backward propagation, density, and both value and conormal rows. The argument applies to the same finite-order physical detector family whenever

$$
\|d(e)\|+h\|d'(e)\|\le C
\tag{6}
$$

on a slightly enlarged parameter window. Its extension in $e$ uses the same common positive-root cover as the source, with the fixed phase plateaux and exact endpoint conventions. Differentiating the finite source and detector propagation uses Duhamel once and costs $h^{-1}$. The complete slice graphs, including the on-shell conormal row, have this bound directly. Thus the actual finite constructions give

$$
\begin{aligned}
\|\mathcal C_\Sigma f_0\|+h\|\partial_e(\mathcal C_\Sigma f_0)\|&\le C,\\
\|\Gamma_{2,h}\|+h\|\Gamma_{2,h}'\|&\le C.
\end{aligned}
\tag{7}
$$

The second line follows by differentiating the full reference Gram and its inverse. These are the source-specific complete slice estimates. A generic bulk trace bound on an energy derivative would lose an unnecessary factor $h^{-1/2}$ and is not used for (7). The outgoing detector used below is defined by its finite leading-image construction. Its energy regularity is not inferred by differentiating a nonunique exact duality correction; that correction is needed only to prove its pairing with the local solution.

Choose a fixed smooth compact energy cutoff $\phi(H)$ equal to one on the spectral support of $b$, for all small $h$. The [full Cartesian graph and trace estimate](stationary-normalized-height-comparison.md#global-inverse-and-local-pair) gives a bounded map $\mathcal C_\Sigma\phi(H):\mathscr H\to\mathscr P_\Sigma$ of norm $Ch^{-1/2}$, simultaneously at the incoming and observation sections. Define the two actual left observations

$$
\begin{aligned}
C(e)&=G(e)\phi(H),\\
L(e)&=\bigl[d(e)\mathcal C_\Sigma
      -d(e)\mathcal C_\Sigma f_0(e)G(e)\bigr]\phi(H).
\end{aligned}
\tag{8}
$$

Thus $L$ is precisely the detector applied to $Q_f=I-f_0G$. Its second term retains the full incoming drift, including off-occupation coefficients. No assumption that $d\mathcal C_\Sigma f_0$ is small on every source direction is made. Equations (6)--(7) imply

$$
\|C(e)\|+h\|C'(e)\|\le Ch^{-1/2},\qquad
\|L(e)\|+h\|L'(e)\|\le Ch^{-1/2}.
\tag{9}
$$

The codomain of $C$ is the full $n_h$-dimensional coefficient space; the codomain of $L$ is scalar.

## Hilbert valued Cauchy estimate

For a finite-variation measure $\mu$ with values in any complex Hilbert space $\mathscr Y$, define

$$
\mathcal T_\eta\mu(e)=\int\frac{d\mu(\lambda)}{\lambda-e-i\eta},
\qquad
\mathcal T_*\mu(e)=\sup_{\eta>0}\|\mathcal T_\eta\mu(e)\|_{\mathscr Y}.
\tag{10}
$$

There is a universal constant, independent of the dimension of $\mathscr Y$, such that

$$
\boxed{\bigl|\{e:\mathcal T_*\mu(e)>t\}\bigr|
\le \frac{C\|\mu\|_{\rm TV}}{t}.}
\tag{11}
$$

For completeness, apply the dyadic Calderón--Zygmund decomposition to the scalar variation measure at height $t$. The disjoint maximal intervals $I$ have total length at most $\|\mu\|_{\rm TV}/t$. Write $\mu=g\,de+\sum_I\beta_I$, where $\|g\|_\infty\le Ct$, $\|g\|_1\le C\|\mu\|_{\rm TV}$, each $\beta_I$ is supported in $I$ with zero vector mass, and $\sum_I\|\beta_I\|_{\rm TV}\le C\|\mu\|_{\rm TV}$. The singular part of the original measure is included in these bad intervals. For the good part, the Poisson maximal operator is bounded on Hilbert-valued $L^2$ by the scalar maximal inequality. Its conjugate Poisson operator is the Poisson operator applied to the Hilbert transform, whose Hilbert-valued $L^2$ norm is bounded by Plancherel. Thus

$$
\|\mathcal T_*g\|_2^2\le C\|g\|_2^2
\le Ct\|\mu\|_{\rm TV}.
\tag{12}
$$

For $e\notin 3I$, cancellation and the derivative of the Cauchy kernel give

$$
\sup_{\eta>0}\|\mathcal T_\eta\beta_I(e)\|
\le C\frac{|I|}{|e-c_I|^2}\|\beta_I\|_{\rm TV}.
\tag{13}
$$

Its integral outside $3I$ is at most $C\|\beta_I\|_{\rm TV}$. Chebyshev, (12), and the measure of the enlarged intervals prove (11). This proof retains atoms and arbitrary singular measures.

The same bound also supplies the boundary limit almost everywhere. Approximate the absolutely continuous density in $L^1(\mathscr Y)$ by smooth densities. For the singular part, choose compact Lebesgue-null carriers containing all but an arbitrarily small variation mass. The Cauchy integral of the restricted measure converges at every point outside its compact carrier. Estimate (11) makes the remaining oscillation set arbitrarily small. Hence $\mathcal T_\eta\mu$ has a limit in $\mathscr Y$ for almost every real $e$.

At a Lebesgue point of the absolutely continuous density and of the zero density of the singular variation, comparison of the conjugate Poisson kernel with the truncated kernel $\mathbf1_{|\lambda-e|>\eta}/(\lambda-e)$ gives the principal value as well. On $|\lambda-e|\le\eta$ the difference is bounded by the local variation divided by $\eta$; on dyadic outer annuli it is bounded by a summable $2^{-2k}$ multiple of their variation density. Subtracting the local constant density makes these terms tend to zero. Consequently the boundary formula is

$$
\mathcal T_0\mu(e)
=\operatorname{pv}\int\frac{d\mu(\lambda)}{\lambda-e}
+i\pi\frac{d\mu_{\rm ac}}{de}(e)
\quad\text{for almost every }e.
\tag{14}
$$

Only the boundary density in (14) is absolutely continuous. No absolutely continuous support assumption is made about $\mu$ itself, and its atoms have already contributed to (11).

## Varying energy observation

The observations in (8) must not be frozen. Put $e=E_*+h\tau$, and regard them as functions of $\tau$ on one fixed enlarged interval $J$. Point evaluation is bounded on $H^1(J)$ uniformly for $\tau\in[-1,1]$.

Let $P(d\lambda)$ be the full spectral measure of $H$. For a left observation $T(\tau)$ define the measure

$$
d\mu_T(\lambda)(\tau)=T(\tau)P(d\lambda)b,
\tag{15}
$$

with values in the Hilbert space $H^1_\tau(\operatorname{HS}(\mathscr B_h,\mathscr Z))$, where $\mathscr Z$ is the left codomain. For any finite disjoint spectral partition $P_j$, set

$$
a_j=\|T(\tau)P_j\|_{H^1_\tau\operatorname{HS}},\qquad
b_j=\|P_jb\|_{\operatorname{HS}}.
\tag{16}
$$

The norm of the $j$th measure increment is at most $a_jb_j$. Orthogonality and the same calculation for $\partial_\tau T$ give

$$
\sum_j a_j^2\le\|T\|_{H^1_\tau\operatorname{HS}}^2,
\qquad \sum_jb_j^2\le\|b\|_{\operatorname{HS}}^2.
\tag{17}
$$

Therefore

$$
\|\mu_T\|_{\rm TV}
\le\|T\|_{H^1_\tau\operatorname{HS}}\|b\|_{\operatorname{HS}}.
\tag{18}
$$

Evaluation at $\tau=(e-E_*)/h$ after the Cauchy transform recovers $T(e)R_\eta(e)b$. The bounded point-evaluation map and (11) thus control its maximal norm without changing its actual energy dependence.

For $T=C$, the finite codomain and (9) give $\|C\|_{H^1_\tau\operatorname{HS}}\le C\sqrt{n_h}h^{-1/2}$. Also $\|b\|_{\operatorname{HS}}\le C\sqrt{n_h}h^6$. For $T=L$, the left codomain is scalar, so its Hilbert--Schmidt norm equals its operator norm. Finally, for the fixed input $v$, replace the right factor by the one vector $bv$, of norm $Ch^6$. The resulting bounds are

$$
\begin{array}{c|c|c}
\text{response}&\text{variation bound}&\text{bound using }n_h\le Ch^{-2}\\ \hline
G(e)R_\eta(e)b& Cn_hh^{11/2}&Ch^{7/2}\\
L(e)R_\eta(e)b& C\sqrt{n_h}h^{11/2}&Ch^{9/2}\\
L(e)R_\eta(e)bv& Ch^{11/2}&Ch^{11/2}
\end{array}
\tag{19}
$$

The first line controls the full matrix, the second its full detector row, and the third the original fixed input. The estimates include every spectral atom regardless of multiplicity or spacing. They use no local resolvent estimate and no assumption of absolutely continuous spectral support.

## Uniform regular part

Division (4) gives the exact representation

$$
U_\eta=f_0-R_\eta b-w_\eta,
\qquad
w_\eta=R_\eta(H-e)u
+R_\eta\bigl[\vartheta((H-e)/h)-1\bigr]b.
\tag{20}
$$

The first spectral multiplier $(\lambda-e)/(\lambda-e-i\eta)$ is bounded by one. In the second term, the numerator vanishes for $|\lambda-e|\le h$, so the remaining multiplier is bounded by $C/h$. Consequently $\|w_\eta\|\le Ch^5$. Its resolvent forcing has norm $Ch^6$. The complete local trace estimate therefore gives, simultaneously at the incoming and observation sections,

$$
\boxed{\|\mathcal C_\Sigma w_\eta\|
+\|\mathcal C_-w_\eta\|\le Ch^{9/2},
\qquad 0<\eta\le h.}
\tag{21}
$$

This is uniform even when a spectral atom lies at $e$. The regular part has its graph boundary limit with the atom convention already recorded in the diagonal-source note. No atom is silently removed from the remaining $R_\eta b$.

## One common good set

Apply (11), (19), and the bounded $H^1$ evaluation map with thresholds

$$
h^{3/2}\quad\text{for the full matrix},\qquad
h^3\quad\text{for the full detector row},\qquad
h^{35/8}\quad\text{for its fixed input}.
\tag{22}
$$

There is one measurable set $\mathcal B_h\subset J_h$, independent of $\eta$, satisfying

$$
\boxed{|\mathcal B_h|\le C\bigl(h^2+h^{3/2}+h^{9/8}\bigr)
\le Ch^{9/8}=o(h),}
\tag{23}
$$

such that for every $e\in J_h\setminus\mathcal B_h$ and every $0<\eta\le h$,

$$
\begin{aligned}
\|G(e)R_\eta(e)b\|&\le h^{3/2},\\
\|q_\eta(e)\|&\le h^3,\\
|q_\eta(e)v|&\le h^{35/8},\qquad
q_\eta(e)=L(e)R_\eta(e)b.
\end{aligned}
\tag{24}
$$

The first two conditions do not depend on the prepared vector $v$. The third does. The set may be chosen for any fixed finite family of original inputs and detectors by a finite union, with constants depending on that fixed family. No rank-free assertion for an arbitrary energy-varying input is made.

Equations (3), (20), and (21) give

$$
A_\eta=I-GR_\eta b-Gw_\eta,
\qquad
\|A_\eta-I\|\le2h^{3/2}
\tag{25}
$$

on this same set, for small $h$. Thus the entire original matrix has the genuine inverse

$$
\boxed{\|A_\eta^{-1}\|\le2,\qquad
\|A_\eta^{-1}-I\|\le4h^{3/2}.}
\tag{26}
$$

All off-occupation entries and every retained source direction are included. In particular the normalized input $A_\eta^{-1}v$ is allowed to rotate with energy and spectral height.

## Normalized prepared detector

Put $\widehat U_\eta=U_\eta A_\eta^{-1}$. The exact normalization identity is

$$
\widehat U_\eta-f_0
=-(I-f_0G)(R_\eta b+w_\eta)A_\eta^{-1}.
\tag{27}
$$

After applying the complete physical detector and the fixed input, its singular term is $-q_\eta A_\eta^{-1}v$. Split this term before estimating:

$$
q_\eta A_\eta^{-1}v
=q_\eta v+q_\eta(A_\eta^{-1}-I)v.
\tag{28}
$$

The first term uses the rank-free fixed-input estimate; the second uses the full row and full matrix estimates. Equations (21), (24), and (26) give

$$
\boxed{
\left|d(e)\mathcal C_\Sigma
  [\widehat U_\eta(e)-f_0(e)]v\right|
\le Ch^{35/8}+Ch^3h^{3/2}+Ch^{9/2}
\le Ch^{35/8}.
}
\tag{29}
$$

This holds on the one set (23), uniformly for $0<\eta\le h$. In particular $h^{35/8}=h^{13/3}h^{1/24}=o(h^{13/3})$.

The [selected connected exact local realization](stationary-connected-source-realization.md#exact-original-coefficient) has the same original coefficient and differs from $f_0$ in complete pair norm by $O(h^{9/2})$. Denote it by $\widehat Z(e)$. It can replace $f_0$ in (29):

$$
\left|d(e)\mathcal C_\Sigma
  [\widehat U_\eta(e)-\widehat Z(e)]v\right|
\le Ch^{35/8}.
\tag{30}
$$

This is a scalar complete-pair detector estimate with the full original coefficient normalization. It is not an $O(h^{35/8})$ operator bound for the whole physical Cauchy pair.

## Real boundary and atom

The Hilbert-valued construction gives real boundary values of the full incoming matrix and detector row for almost every $e$. The regular term (20) has a strong local graph boundary limit; at an atom the range multiplier tends to $I-P_e$, as in the diagonal-source note. Equations (25)--(26) therefore give an invertible limiting matrix $A_0(e)$ for almost every $e\in J_h\setminus\mathcal B_h$, and $A_\eta^{-1}\to A_0^{-1}$ there.

To identify these values with an actual local field, use the [fixed positive nonthreshold pole-subtracted limiting absorption theorem](su3-nonthreshold-continuous-resolvent.md) at each such energy separately. The diagonal vector has every fixed spatial weight, and the regular terms already have their graph limits. The positive child threshold set is locally finite below each fixed physical energy ceiling, and the parent eigenprojection on a compact positive nonthreshold interval has finite rank. After the fixed-$h$ dilation these statements remain local finiteness statements. Thus threshold and genuine eigenvalue points can be excluded for this field identification as a Lebesgue-null set; no one common quantitative LAP interval is required across $J_h$.

The LAP constants may depend on $h$. They enter only the identification and existence of the local boundary field, not (19), (23), or (29). Enlarge $\mathcal B_h$ by the null set where the stated boundary values fail and by the actual threshold and eigenvalue points in $J_h$; its measure bound (23) is unchanged. For every remaining energy define $\widehat U_0$ using the actual outgoing boundary resolvent and $A_0^{-1}$. It has the original incoming coefficient exactly, and (29)--(30) pass to $\eta=0$. All later occurrences of $J_h\setminus\mathcal B_h$ use this enlarged set.

All atom residues were included in the variation and maximal-transform bounds before this final exclusion. An atom with a nonzero observed residue makes the corresponding maximal response infinite at its own energy. Compatibility at that particular energy is not inferred from its zero Lebesgue measure. No assertion is made here about the full normalized field at a threshold or eigenvalue.

## Uniform local image

For the particular original input and detector in [the original higher-pair observation](stationary-original-higher-pair-observation.md#local-observation-theorem), the lower bound can be continued over all of $J_h$. Keep the already selected fixed large speed, fixed nonzero lobe width, and fixed captured coefficient $v$, represented by the original $i_Tg_\varepsilon J$ profile in the common source identification. Its established phase-space capture is kept fixed; no energy-dependent projection is inserted. Only the physical normal root and propagated field change with $e$. The energy-dependent scalar action, half-density, and exact endpoint map stay in the corresponding source and detector columns; they are not frozen at $E_*$. Thus the coefficient $v$ in (24), (28) remains fixed.

Let $\mathcal M_h(e)v$ be the complete leading contact image followed by the leading two-switch graph, after factoring out $h^{13/3}$. It includes the full same-phase Clifford contraction and both reflected lobes. The original detector is its normalized physical positive-flux image. Continue that same defining formula in $e$.

Every root, switch location, and classical coefficient in this finite construction is smooth on a sufficiently small fixed interval $I_0$ about $E_*$. The root lower bounds, chronological switch separation on each fixed lobe, nonzero switch slopes, and phase-separation margins persist after shrinking $I_0$. The explicit full contraction has the nonzero central factor $40\sqrt6-48+O(w^{-2})$ at the fixed large speed. Its nonvanishing on the compact chosen lobes therefore persists on $I_0$. The same physical reflection convention preserves the coherent two-lobe image.

The scalar canonical transport with its half-density is uniformly invertible on these compact phase boxes. The leading image consequently has a uniform lower norm bound. Equivalently the leading-image proof of the cited local observation, with its constants taken over this compact parameter interval, gives

$$
\inf_{e\in I_0}\|\mathcal M_h(e)v\|\ge d_0>0
\quad\text{for all sufficiently small }h.
\tag{31}
$$

This uses the nonvanishing transported symbol, not a crude $O(h^{-1})$ derivative estimate for the final oscillatory pairing. In particular the scalar action may vary by order one in phase over $J_h$; it is retained in the normalized image detector. Its norm lower bound is unaffected. The finite propagation has $\|\partial_e\mathcal M_h(e)v\|\le Ch^{-1}$, so division by the lower bound in (31) proves (6) for this actual detector continuation.

All source, exact-correction, complementary-history, and contact-remainder estimates used by the local observation theorem depend on fixed compact symbol bounds, positive gaps, and the same phase margins. Those quantities are uniform on $I_0$. No derivative of the exact correction is required. Hence for $J_h\subset I_0$ the selected exact local field satisfies

$$
\boxed{
d(e)\mathcal C_\Sigma\widehat Z(e)v
=h^{13/3}d_h(e)+O(h^{35/8}),\qquad
\inf_{e\in J_h}d_h(e)\ge d_0>0.
}
\tag{32}
$$

The detector agrees with the original leading-image choice at $E_*$. This is a continuation of that preparation, rather than a claim for an arbitrary energy-independent output test or for a previously unspecified exact backward extension.

Combining (23), (30), and (32) proves, after the null threshold and atom exclusions, the actual nonzero local observation

$$
\boxed{
|d(e)\mathcal C_\Sigma\widehat U_0(e)v|
\ge \tfrac12d_0h^{13/3},\qquad
e\in J_h\setminus\mathcal B_h,
}
\tag{33}
$$

for sufficiently small $h$. The good set has measure $2h-O(h^{9/8})$.

## Observation and radiation

More generally, if an already identified normalized prepared spectral profile has density bounded by $C/h$, the squared mass removed by (23) is at most $Ch^{1/8}$. For a normalized projection whose original squared mass is $p_h^2$, the bound becomes $Ch^{1/8}/p_h^2$. This mass statement requires that profile to be the same prepared object used in the stationary comparison; it supplies no identification with a time-dependent Cook source by itself.

Finally, the exterior of the compact reference $f_0$ contains only the resolved residual field. Its actual outgoing amplitudes depend on the absolutely continuous on-shell component of $b$. The present estimates neither prove that component nonzero nor convert the local observation (33) into radiation. If $b=0$, the regular local comparison and its nonzero local detector can still hold while the outgoing residue vanishes. The complete collar source is retained throughout; $U_0$ is source-free only where that collar source vanishes.

The new conclusions are the common good-energy full incoming inverse (26), the normalized original-input detector comparison (30), and the nonzero real local observation (33). Nonzero outgoing radiation, a stationary/time-dependent preparation bridge, and compatibility at an individual discrete energy remain separate questions.
