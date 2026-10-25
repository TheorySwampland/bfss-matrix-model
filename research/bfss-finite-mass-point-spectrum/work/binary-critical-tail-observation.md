# Critical observation of the true binary tail

Batch 92 continuation: the [global capacity theorem](binary-global-zero-capacity.md) replaces the remaining pole frame by the exact whole-zero constrained capacity $A_R=(J_R^*D_R^{-1}J_R)^{-1}$. Its leading boundary observation retains the complete source error. The positive extension excess is relatively $O(R^{-9})$ on the complete low-pole cluster and supplies no uniform strict contraction. The capacity coefficient remains unproved.

## Result

The boundary-to-tail comparison left in [the Cauchy-observation note](binary-zero-tail-cauchy-observation.md) can be proved on the actual evanescent trace direction at its critical scale. The error in the complete inward source can also be transferred through the true tail metric without bounding the full boundary-to-tail operator.

Keep its whole zero kernel $\mathcal Z$, actual trace map $\mathsf T_R$, physical evanescent datum $f_R$, complete source $g_R=H_2E_R$ and $\mathsf a_R=P_0g_R$. Its positive tail Gram is

$$
\begin{aligned}
\langle\Omega,\mathsf G_R\Omega\rangle
&=\|\mathbf1_{\{\varrho>R\}}
\sqrt{\varrho}\,\mathsf Q\Omega\|^2
+\|\mathbf1_{\{r>R\}}\rho^{-1}\Omega\|^2,\\
\rho&=\langle r\rangle,
\qquad \mathsf Q=1-JJ^*,
\qquad \varrho=\rho_\delta.
\end{aligned}
\tag{1}
$$

The adapted radius commutes with the original intrinsic Gaussian projection, equals the slow radius $s$ on its full gated support, and satisfies $\varrho\le r$. The native physical ball and its boundary remain unchanged. The new estimates are

$$
\boxed{
\|\mathsf G_R^{-1/2}\mathsf T_R^*f_R\|
\le CR^{-1/4},
\qquad
\left\|\mathsf G_R^{-1/2}
\bigl(\mathsf a_R+k\sqrt R\,\mathsf T_R^*f_R\bigr)\right\|
\le CR^{-1/2},
}
\tag{2}
$$

where $k=2\cdot2^{1/4}$. The full open component, ambient-sphere correction, physical gates and exact boundary repair are included. In particular $\|\mathsf G_R^{-1/2}\mathsf a_R\|=O(R^{1/4})$. These are estimates normalized by the true tail, not quotients inferred from two absolute exponential bounds.

For the actual invisible Dirichlet frame and energy matrix, define

$$
\zeta_R=R^{1/4}\mathsf G_R^{-1/2}\mathsf T_R^*f_R,
\qquad
\mathsf B_R=\mathsf L_R^{-1/2}\mathsf M_R^*\mathsf G_R^{1/2},
\qquad \mathsf M_R=P_0\Phi_R.
\tag{3}
$$

Both $\zeta_R$ and $\mathsf B_R$ are uniformly bounded. The complete raw invisible residue therefore has the concrete critical representation

$$
\boxed{
\frac{\|\mathsf L_R^{-1/2}\Phi_R^*g_R\|^2}{\sqrt R}
=k^2\|\mathsf B_R\zeta_R\|^2+O(R^{-3/4}).
}
\tag{4}
$$

The actual pole-energy matrix remains in $\mathsf B_R$. No vanishing of $\zeta_R$, strict upper coefficient, or exclusion of cancellation is proved. A physical flat-residual exterior section realizes a nonzero critical boundary-to-tail ratio below, so finite-order local common-charge compatibility alone does not supply the missing strict gain. This batch-91 derivation awaits independent review.

## Exterior first-charge observation

Fix any one original real physical row $Q_\alpha$. Every vector in the whole zero kernel is annihilated by this row. For a smooth physical exterior test $v_R$ of compact support with

$$
\operatorname{tr}v_R=-2i a_\alpha(\nu)h_R,
\tag{5}
$$

exterior Green's identity has boundary normal $-\nu$ and gives exactly

$$
\boxed{
\langle\operatorname{tr}\Omega,h_R\rangle_{\Sigma_R}
=\langle\Omega,Q_\alpha v_R\rangle_{\{r>R\}}.
}
\tag{6}
$$

The sign uses $a_\alpha(\nu)^2=1/2$. Selecting one row is a test of the complete physical datum; it does not replace the common-zero hypothesis by a selected-charge hypothesis on an unknown state.

Suppose the actual source of this test is split as $Q_\alpha v_R=N_R+W_R$, with

$$
PN_R=0,
\qquad \operatorname{supp}N_R\subset\{\varrho>R\},
\qquad \operatorname{supp}W_R\subset\{r>R\},
\qquad P=JJ^*.
\tag{7}
$$

Then Cauchy–Schwarz gives

$$
\begin{aligned}
|\langle\operatorname{tr}\Omega,h_R\rangle|
\le{}&
\|\mathbf1_{\{\varrho>R\}}\sqrt{\varrho}\,\mathsf Q\Omega\|
\|\varrho^{-1/2}N_R\|\\
&+\|\mathbf1_{\{r>R\}}\rho^{-1}\Omega\|
\|\rho W_R\|.
\end{aligned}
\tag{8}
$$

The two exterior sets in this inequality are different and are kept in that order. All estimates below concern the known test, so no derivative or unproved comparison of the unknown zero-mode tail is introduced.

## The native-sphere wedge

Use the exact intrinsic physical chart and its positive density unitary. With $z=(z_1,z_2)$, $C=se$ and $C\cdot z_A=0$,

$$
r^2=s^2+|z|^2,
\qquad x=\sqrt{\sqrt2\,s}\,z.
\tag{9}
$$

The original invariant fast gate lies inside $|z|\le\delta s$, where $\varrho=s$. On the part of this tube satisfying $s<R<r$, one has $s\ge c_\delta R$ and

$$
|x|^2\ge cR^2(R-s).
\tag{10}
$$

After the normalized fast scaling, a known Gaussian-polynomial profile of bounded fixed graph norm and unit surface scale consequently obeys

$$
\boxed{
\|\mathbf1_{\{s<R<r\}}\text{profile}\|\le CR^{-1}.
}
\tag{11}
$$

Indeed, for fixed $x$, (10) restricts the allowed $s$ interval to length at most $C|x|^2/R^2$. Integrating first in $s$ leaves a fixed fast second moment. The slow measure is $s^8ds$ and the unit boundary normalization contributes $R^{-8}$ in its square; their ratio is bounded on this gated interval. Higher polynomial factors are paid by the corresponding fixed Gaussian moments. Thus the wedge has effective squared-norm width $R^{-2}$, rather than the natural decay width $R^{-1/2}$.

This estimate is for a constructed profile. It is not a relative-mass assertion about an arbitrary zero mode in the wedge.

## A finite-profile observation

The following auxiliary estimate repairs the actual boundary trace. Let $h_R$ be a physical boundary family whose fixed scaled Gaussian graph norms are bounded by $\delta_R$. The graph includes the finite coordinate moments, fast first derivatives and angular derivatives used by the original charge coefficients; higher fixed norms are available for the actual constructed data. Then

$$
\boxed{
|\langle\operatorname{tr}\Omega,h_R\rangle|
\le C\delta_RR^{1/2}
\langle\Omega,\mathsf G_R\Omega\rangle^{1/2}.
}
\tag{12}
$$

To construct its test, first replace the ambient normal symbol by its central slow value $c_\alpha$ and pull the boundary profile to the exact slow/fast chart. Split that known profile into the fast ground line and its complement.

Extend the positive-fast part over slow width $O(R^{-1/2})$, with a cutoff constant below $s=R$ and zero above $R+L/\sqrt R$ for fixed $L$. Its leading charge has size $O(\sqrt R\,\delta_R)$ and stays in the positive fast space. On $s>R$ this source has normal weighted norm $O(\delta_RR^{-1/4})$. The actual coefficient remainder has the same or smaller cost using the full weak-tail weight. In the wedge, (11) and the weak-tail factor $\rho\asymp R$ give the bound

$$
R\,(\sqrt R\,\delta_R)R^{-1}
=\delta_RR^{1/2}.
\tag{13}
$$

Here the wedge source is deliberately paid by the full tail, since the normal observation does not start until $s>R$.

Extend the ground part using the actual $J_s$ and a slow cutoff of width $O(R)$. Its central fast charge vanishes. The slow radial and angular derivatives, density variation and actual outgoing column have size $O(\delta_R/s)$. On this macroscopic extension the weak-tail norm is therefore

$$
\|\rho Q_\alpha v_{R,0}\|
\le C\delta_RR^{1/2}.
\tag{14}
$$

The initial native-sphere and radial-symbol discrepancy has scaled graph size $O(\delta_RR^{-3/2})$. An exact ambient exterior collar extension of width $R^{-1/2}$ repairs that discrepancy with weak-tail cost $O(\delta_RR^{-1/4})$. This repair is a test extension of a known smooth profile and introduces no projection through the native sphere.

The gate projection defect is Gaussian-small and can be put into $W_R$. Higher fixed Gaussian repairs have the same estimates. For the ungated analytic datum, the additional flat correction is small in every required ordinary boundary Sobolev norm. A direct ambient extension in width $R^{-2}$ has only polynomial charge and potential costs on $r\asymp R$; it therefore gives an arbitrarily small inverse-power contribution to $\|\rho W_R\|$. Crucially, its error is relative to the actual weak tail in (8), not an absolute multiple of $\|\Omega\|$.

These constructions meet (5) exactly. Applying (8) proves (12), including the original ground component and boundary corrections.

## Growing dual for the leading evanescent trace

The special leading datum admits a better estimate than (12). Keep the actual finite positive-fast common vector $v_0(e)$ and its neutral energy from [the common-charge construction](binary-evanescent-common-charge.md):

$$
(\widehat E_\alpha+ikc_\alpha)v_0=0,
\qquad \{\widehat E_\alpha,c_\alpha\}=0,
\qquad c_\alpha^2=\tfrac12,
\qquad S(s)=\frac{2k}{3}s^{3/2}.
\tag{15}
$$

Choose a smooth cutoff $\chi$ equal to one for its argument at most zero and vanishing above a fixed $L>0$. In the complete intrinsic representation take the leading exterior test proportional to

$$
v_R^{(0)}
=-2i\,c_\alpha v_0(e)
e^{S(s)-S(R)}\chi\bigl(\sqrt R(s-R)\bigr).
\tag{16}
$$

It includes the original density unitary, normalized fast scaling, physical radial power and invariant gate. Its overall slow normalization is chosen to have unit surface scale near $R$; its logarithmic derivative is $O(s^{-1})$. The growing phase stays bounded by a fixed constant on its support above $R$, and is at most one in the wedge below $R$.

The selected leading charge cancels there because

$$
\boxed{
(\widehat E_\alpha-ikc_\alpha)c_\alpha v_0
=-c_\alpha(\widehat E_\alpha+ikc_\alpha)v_0=0.
}
\tag{17}
$$

The order-$\sqrt R$ source is now only the differentiated slow cutoff. It is supported at $s>R$, where the entire fast fiber lies outside the physical ball. Its leading vector is proportional to $c_\alpha^2v_0$ and therefore belongs to the positive fast level. Project this known cutoff column with $\mathsf Q$ to define $N_R$; the exponentially small gated ground leakage belongs to $W_R$. This uses the fast projection only on full exterior fibers, not through the native-sphere indicator.

The exact lower-order coefficients of the physical charge leave an $O(R^{-1})$ source in fixed Gaussian graph norms. Over the slow width $R^{-1/2}$, the two weighted costs are

$$
\begin{aligned}
\|\varrho^{-1/2}N_R\|
&\le CR^{-1/2}\sqrt R\,R^{-1/4}
=CR^{-1/4},\\
\|\rho W_R\|_{s>R}
&\le CR\,R^{-1}R^{-1/4}
=CR^{-1/4}.
\end{aligned}
\tag{18}
$$

In the native/adapted wedge, the leading row has already canceled. Equation (11) then gives the smaller weak-tail cost $R\cdot O(R^{-1})\cdot O(R^{-1})=O(R^{-1})$. This cancellation is essential; without it the wedge would have the larger cost (13).

The exact trace required in (5), with $h_R=f_R$, differs from the trace of (16) by $O(R^{-3/2})$ in scaled Gaussian graph norms. The difference contains the ambient normal, the curved-sphere phase, the first transport and its nonzero open component, and the normalization repair. The observation (12) repairs this difference with cost $O(R^{-1})$. Flat analytic changes are paid as described there. Hence the exact full datum has a test satisfying

$$
\boxed{
\|\varrho^{-1/2}N_R\|+\|\rho W_R\|
\le CR^{-1/4},
\qquad \operatorname{tr}v_R=-2i a_\alpha(\nu)f_R.
}
\tag{19}
$$

Applying (8) proves the first estimate in (2). The actual open feedback is contained in $W_R$ and the exact repair; it has not been projected out of the original source.

## Transferring the complete Cauchy error

The previous note gives the exact source identity and current expansion

$$
\mathsf a_R=\mathsf T_R^*b_R,
\qquad
b_R=-k\sqrt R\,f_R+\epsilon_R.
\tag{20}
$$

For the original inward lift, its complete first-jet coefficient calculation supplies the stronger information that $\epsilon_R$ has scaled Gaussian graph size $O(R^{-1})$, with flat repairs controlled in the preceding sense. Its mere $L^2$ norm would not suffice for the new test construction. Apply (12) to this actual error:

$$
\boxed{
|\langle\operatorname{tr}\Omega,\epsilon_R\rangle|
\le CR^{-1/2}\langle\Omega,\mathsf G_R\Omega\rangle^{1/2}.
}
\tag{21}
$$

The finite-dimensional Riesz characterization on the whole zero kernel proves the second estimate in (2). Thus the previously unpaid transfer of the boundary approximation error is controlled for the complete physical source. No estimate of the full operator $\mathsf G_R^{-1/2}\mathsf W_R^{1/2}$ is needed.

The previous normal-gap theorem gives $\|\mathsf B_R\|\le C$. Combining (2) with its exact relative-source decomposition yields

$$
\boxed{
\mathsf L_R^{-1/2}\Phi_R^*g_R
=-kR^{1/4}\mathsf B_R\zeta_R+O(R^{-1/2}).
}
\tag{22}
$$

The error is an actual norm bound, uniform in the small invisible eigenvalues. Since both factors in the leading term are bounded, squaring (22) proves (4). The ratio retains the true pole-energy matrix instead of replacing it by a presumed exterior decay rate.

## An exact tail-space interpretation

There is a useful bounded projection formulation of the remaining vector. Define the actual tail observation into a direct sum of physical exterior spaces by

$$
\mathcal A_R\Omega
=\left(
\mathbf1_{\{\varrho>R\}}\sqrt{\varrho}\,\mathsf Q\Omega,
\mathbf1_{\{r>R\}}\rho^{-1}\Omega
\right),
\qquad
\mathcal I_R=\mathcal A_R\mathsf G_R^{-1/2}.
\tag{23}
$$

Then $\mathcal I_R$ is an isometry. For the exact test in (19), let

$$
h_R=R^{1/4}
\left(\varrho^{-1/2}N_R,\rho W_R\right),
\qquad \|h_R\|\le C.
\tag{24}
$$

Equation (6) gives the exact identity $\zeta_R=\mathcal I_R^*h_R$. The remaining question is capture of this explicitly constructed bounded test profile by the normalized true zero-tail space, followed by the actual bounded pole-energy factor $\mathsf B_R$. The theorem proves boundedness of this observation, not its vanishing.

For example, $\zeta_R\to0$ would make the pole residue $o(\sqrt R)$ and leave the leading positive inward cost. More generally, a strict upper bound below $1/k$ for $\|\mathsf B_R\zeta_R\|^2$ would prevent leading cancellation. Neither result is established by (19) or by absolute exponential decay of the zero mode.

## Critical local mechanism and the remaining ratio

The [completed physical evanescent section](binary-evanescent-formal-completion.md) is a useful calibration at this exact scale. It has the leading intrinsic coefficient $e^{-S(s)}s^{-1/4}v_0(e)$ and an actual all-orders flat charge residual. Let $\tau_R$ be the norm of its native-sphere trace. The positive density and normalized fast scaling give a constant $C_0>0$ such that

$$
\begin{aligned}
\tau_R^2
&=(C_0+o(1))R^{15/2}e^{-2S(R)},\\
\langle\Phi_\infty,\mathsf G_R\Phi_\infty\rangle
&=\left(\frac{\sqrt R}{2k}+o(\sqrt R)\right)\tau_R^2.
\end{aligned}
\tag{25}
$$

In the second line the notation means the same exterior quadratic observation (1), extended to this physical section. It is not a statement that $\Phi_\infty$ belongs to $\mathcal Z$. The normal tail gives the leading term: integrate $s^{17/2}e^{-2S(s)}$ from $R$ to infinity, using $2S'(R)=2k\sqrt R$. The inverse-square tail is smaller by three powers of $R$, and the first open component is lower order. The ambient-sphere shift changes the leading normalization only by a relative term tending to zero.

Its normalized trace agrees with the leading $f_R$ direction. Consequently the same exterior section has the nonzero critical ratios

$$
\boxed{
R^{1/2}\frac{|\langle\operatorname{tr}\Phi_\infty,f_R\rangle|^2}
{\langle\Phi_\infty,\mathsf G_R\Phi_\infty\rangle}
\longrightarrow2k,
\qquad
\frac{|\langle\operatorname{tr}\Phi_\infty,b_R\rangle|^2}
{\sqrt R\,\langle\Phi_\infty,\mathsf G_R\Phi_\infty\rangle}
\longrightarrow2k^3.
}
\tag{26}
$$

This is an actual exterior flat-residual mechanism, not a global zero mode or a counterexample to a theorem about exact kernel vectors. It shows why the critical power reached here is compatible with every finite-order common-charge calculation. Additional information about the true global tail or its matching is still needed for a strict gain.

In the authorized single invisible-line specialization, retain the previous notation $m_R$, $\tau_R$, $\eta_R=\langle\operatorname{tr}\Omega/\tau_R,f_R\rangle$ and $\beta_R=\lambda_R/(k\sqrt R\,\tau_R^2)$. Equation (22) now pays the error before division by the pole, so (4) becomes

$$
\boxed{
\frac{\mathcal S_R}{\sqrt R}
=k\,\frac{m_R^2|\eta_R|^2}{\beta_R}+O(R^{-3/4}),
\qquad
\mathcal S_R=\|\mathsf L_R^{-1/2}\Phi_R^*g_R\|^2.
}
\tag{27}
$$

No lower bound on $\beta_R$ is assumed in this error estimate. Its possible decay remains inside the displayed leading ratio, so a vanishing unweighted trace angle alone is still insufficient. The raw-to-intrinsic flux identity retains its exact lift term from the preceding note; its superpolynomial error is smaller than the error in (27). The required matching precision $R^{-5/2}$ remains far below the present leading comparison. Amplitude injectivity and the original finite-mass positive point-spectrum question remain open.

## Provenance

The own-unit entry was reread in full for batch 91. One focused helper developed the physical exterior dual, growing-phase cancellation and general finite-profile repair. The route lead assembled the exact tail-metric estimate, transferred the complete Cauchy error, retained the pole-energy factor and computed the critical flat-residual calibration. The original fast gate, actual open feedback, native sphere, complete source and raw/intrinsic lift correction are retained. Only the affected interface was explored; unchanged proofs were not broadly audited. Only this unit and temporary resources were used; no other unit, forum or AGENTS2.md was consulted. The Markdown style skill is applied. Only this new note is written by this route; shared metadata and publication remain with the root.
