# SU(3) continuous division

Date: 2026-10-12. Status: new spectral cancellation lemma, cutoff-source admission, and overlap matching criterion. The existing SU(2) reduced limiting absorption estimate is used as an input. The subsequent local matching result is described below; a global assembled channel operator and a new low-superspin SU(3) moment theorem remain unproved. These deductions have not been independently reviewed.

Subsequent result: [regular chart graph comparison](regular-chart-graph-comparison.md), together with [SU(3) overlap transition](su3-overlap-transition.md), now proves the actual local extraction comparison

$$
\|(L_{(12)3}-L_{111})u\|
\le C R^{-3/2}\|u\|+C R^{-2}q_3[u]^{1/2}.
$$

After transport into the common fully scalar output, the remaining cutoff source is bounded by $CR^{-5/2}\|u\|+CR^{-3}q_3[u]^{1/2}$. The localized eigenfunction equation therefore supplies the required local source weight $5/2$. The outstanding issue is a global comparison space and closed reference operator on which these cancellations, the product-channel equations, and the discarded internal component are all simultaneously defined. Local matching itself is no longer the missing input.

## Result

Let

$$
A=H_2,
\qquad K=A-\frac12\Delta_y,
\qquad P_{\mathrm c}=1-P_{\mathrm{pp}}(A),
\qquad r=\langle y\rangle,
\qquad \rho_B=\langle B\rangle.
\tag{1}
$$

The child projection acts only in the internal variable. All reduced resolvents below are extended by zero on its complement before applying position weights; those weights need not preserve the child continuous subspace.

For an $L^2$ coefficient $f$, define its bounded residual by

$$
g=\bigl[I-(1+E)(1+K)^{-1}\bigr]f,
\qquad E>0.
\tag{2}
$$

There are three distinct conclusions.

* The $L^2$ equation forces exact incoming/outgoing cancellation for $g$, including on the continuous child channel. This follows from spectral calculus and requires no differentiability of a distorted Fourier transform.
* The actual internal-tube cutoff source, of size $r^{-1}$ on $\rho_B\asymp r$, belongs to the singly weighted source spaces in the energy-split proof of the [SU(2) continuous-channel estimate](su2-continuous-channel.md#two-position-proper-cluster-estimate). Failure of the stronger product source norm is not an obstruction to applying that proof.
* These facts give a radiation prescription and negative-weight resolvent control, not a positive moment. Matching of the proper-cluster and three-singleton extractions cancels the critical $r^{-1}$ cutoff term locally in a common fully scalar target. The sufficient criterion below is now realized in the graph form of the subsequent local comparison, while global assembly remains separate.

The existing uniform division theorem already gives, for any nonnegative self-adjoint child $A$, including its full continuous spectrum,

$$
\boxed{
\|r^{1/2}f\|
\le C_9(1+E)\|r^{5/2}g\|.
}
\tag{3}
$$

See [division uniform through every threshold](threshold-channel-decay.md#division-uniform-through-every-threshold). Its proof is a direct integral of the nine-dimensional scalar division estimate, and imposes neither an internal angular restriction nor compact internal resolvent. Thus the continuous child does not obstruct the center-moment step once the actual residual has weight $5/2$. The unresolved issue is producing this source, or replacing it with a correctly glued full free-channel source.

## Exact cancellation

The following statement applies to every nonnegative self-adjoint $K$. Let $P_E=\mathbf1_{\{E\}}(K)$ and let $g$ be defined by (2). Spectral calculus gives

$$
\begin{aligned}
(K-E-i\epsilon)^{-1}g
&=\frac{K-E}{K-E-i\epsilon}(1+K)^{-1}f,\\
\|(K-E-i\epsilon)^{-1}g\|&\le\|f\|,\\
\lim_{\epsilon\downarrow0}(K-E\mp i\epsilon)^{-1}g
&=(1+K)^{-1}(1-P_E)f
\quad\text{strongly in }L^2.
\end{aligned}
\tag{4}
$$

Indeed, the scalar factor $(\lambda-E)/(\lambda-E\mp i\epsilon)$ has modulus at most one and converges to one off $\lambda=E$, and to zero there. Dominated convergence proves (4). This argument uses no operator-domain assumption on $f$.

For (1), the full operator $K$ has no point spectrum, even if $A$ does. In an internal spectral representation, its multiplier is $a+|p|^2/2$. For each fixed $a$, the set where this equals $E$ has Lebesgue measure zero in $p$. Fubini therefore gives $P_E=0$.

Writing

$$
R_{\mathrm c}(z)=(K-z)^{-1}P_{\mathrm c},
$$

we consequently have the exact reduced reconstruction

$$
\boxed{
P_{\mathrm c}f
=P_{\mathrm c}g+(1+E)R_{\mathrm c}(E\pm i0)g,
}
\tag{5}
$$

where both boundary values on this source exist strongly in unweighted $L^2$ and agree. This is stronger convergence for this particular source than a general limiting absorption estimate asserts. It is not a bound of a positive-weight norm of $f$.

To express cancellation without a spectral multiplicity bundle, let $W$ be one of the bounded positive position weights for which

$$
B_E^+=\lim_{\epsilon\downarrow0}W R_{\mathrm c}(E+i\epsilon)W
\tag{6}
$$

exists weakly and is bounded, and suppose $g=Wq$ with $q\in L^2$. For $\epsilon>0$,

$$
\operatorname{Im}\langle g,R_{\mathrm c}(E+i\epsilon)g\rangle
=\epsilon\|R_{\mathrm c}(E+i\epsilon)g\|^2
\le\epsilon\|f\|^2.
\tag{7}
$$

The imaginary part of $B_E^+$ is a nonnegative bounded operator. Passing to the limit in (7) gives

$$
\boxed{
(\operatorname{Im}B_E^+)^{1/2}q=0,
\qquad B_E^+q=B_E^-q.
}
\tag{8}
$$

Thus any shell operator obtained by factoring the spectral density annihilates this source. No regularity of a chosen distorted spectral transform is presupposed. Equivalently, the spectral measure of $P_{\mathrm c}g$ satisfies

$$
d\mu_{P_{\mathrm c}g}(\lambda)
=\frac{(\lambda-E)^2}{(1+\lambda)^2}
d\mu_{P_{\mathrm c}f}(\lambda),
\qquad
\mu_{P_{\mathrm c}g}((E-\delta,E+\delta))=o(\delta^2).
\tag{9}
$$

For a raw source $h=(K-E)u\in L^2$ with $u\in D(K)$, the same argument gives $R_{\mathrm c}(E\pm i0)h=P_{\mathrm c}u$ and the analogous cancellation. The bounded formulation (2) is preferable for an extracted coefficient whose operator domain has not been established.

## Cutoff source admission

Fix $I=[E_{\min},E_{\max}]\Subset(0,\infty)$ and $1/2<s<1$. Use the internal low/high cutoffs $\chi_\ell(A)+\chi_h(A)=1$ from the [two-position proof](su2-continuous-channel.md#two-position-proper-cluster-estimate), with the low spectrum below $E_{\min}/2$. That proof supplies the stronger split information

$$
\begin{aligned}
\|r^{-s}\chi_\ell(A)R_{\mathrm c}(E+i\epsilon)h\|
&\le C_I\|r^s h\|,\\
\|\rho_B^{-s}\chi_h(A)R_{\mathrm c}(E+i\epsilon)h\|
&\le C_I\|\rho_B^s h\|,
\end{aligned}
\tag{10}
$$

uniformly for $E\in I$ and $0<|\epsilon|\le1$. The low estimate uses the outer free resolvent away from its zero energy. The high estimate uses the child positive-energy reduced LAP, together with the spectral gap where the shifted internal energy is small or negative. Weighted conjugation of $\chi_h(A)$ is part of that proof. No internal position support is assigned after applying these spectral cutoffs.

The actual proper-cluster cutoff has a charge commutator source of the form

$$
F_{\mathrm{cut}}\zeta
=T[Q_\alpha,\tau]\zeta,
\qquad
\|[Q_\alpha,\tau](X)\|\le Cr^{-1},
\qquad
\operatorname{supp}d\tau\subset\{\rho_B\asymp r\},
\tag{11}
$$

apart from the separately controlled inner and fast boundaries. Here $T$ denotes the bounded fast contraction. On an exterior overlap $r\ge R_0$, (11) implies

$$
\boxed{
\|r^sF_{\mathrm{cut}}\zeta\|
+\|\rho_B^sF_{\mathrm{cut}}\zeta\|
\le C R_0^{s-1}\|\zeta\|.
}
\tag{12}
$$

This needs only the unweighted norm of the actual input. It does not use high-type internal coercivity or a positive moment of $\zeta$.

The regularization in the two-charge identity does not spoil (12). For a slow physical charge $S$ with $S^2=K$, set

$$
J_0=(1+K)^{-1},\qquad J_1=S(1+K)^{-1}.
$$

For either $w=r$ or $w=\rho_B$, its bounded-gradient property gives $[S,w]\in\mathcal B(L^2)$. Resolvent identities then give bounded $[J_\nu,w]$. Hence $wJ_\nu w^{-1}$ is bounded, and interpolation proves that $J_\nu$ preserves $L^2(w^{2s})$ for $0\le s\le1$. Thus a cutoff contribution

$$
g_{\mathrm{cut}}
=J_1F_{\mathrm{cut}}\psi
+J_0F_{\mathrm{cut}}(Q_\alpha\psi)
\tag{13}
$$

belongs to both source spaces in (10), with the energy factor supplied by $\|Q_\alpha\psi\|=\sqrt E\|\psi\|$. Internal continuous projections remain inside the resolvent; weighted boundedness of the entire point-spectrum projection is not assumed.

By contrast, a direct use of the single product weight would ask for

$$
\rho_B^{s_B}r^{s_y}F_{\mathrm{cut}}\zeta\in L^2,
\qquad s_B,s_y>1/2.
\tag{14}
$$

On the overlap this costs $r^{s_B+s_y-1}\zeta$, which does not follow from $\zeta\in L^2$. For example, disjoint normalized packets $u_j$ on overlap annuli $r\asymp2^j$, with coefficients $1/j$, define an $L^2$ vector but make (14) diverge whenever the cutoff coefficient is nonzero on their support. Equation (10) bypasses this failure. It is therefore only a failure of the product-norm packaging, not a failure of source admission to the split LAP.

## Moment obstruction

The right side of (10) controls a negative-weight output. Even though (5) identifies that output with the actual $L^2$ solution, neither statement places it in a positive-weight space.

The overlap coefficient is also critical if treated as a perturbation of a limiting absorption inverse. On $\rho_B\asymp r$, multiplication by $r^{-1}$ would have to map $L^2_{-s}$ to $L^2_s$ to act between the usual output and source spaces. Its conjugated multiplier is

$$
r^s r^{-1}r^s=r^{2s-1},
\tag{15}
$$

which is unbounded for every admissible $s>1/2$. Sending the inner radius to infinity does not make this map small. The small factor in (12) is relative to an unweighted input norm; it does not supply a small endomorphism of the negative-weight space.

For a direct moment bootstrap, a generic cutoff charge source maps an existing input weight $a$ only to source weight $a+1$. A nonzero-energy free division loses one weight, so this term returns the same moment rather than a higher one. The uniform child-independent estimate (3) asks for still more source weight. Better bulk retained and complementary estimates alone do not improve this cutoff transport term.

A separate abstract counterexample shows that this is a real limitation of LAP information, rather than merely a gap in a particular proof. Let $A_0=-\Delta$ on $L^2(\mathbb R^9)$ and fix $E=1$. Choose a normalized vector $u$ whose Fourier transform has compact support in a small ball around $p_0$ with $|p_0|^2>1$, and which has no positive position moment. Such a vector is obtained, in one local momentum coordinate $t>0$, from

$$
\widehat u(p_0+(t,p'))
=c\,\frac{\chi(t)t^{-1/2}}{\log(e/t)}\,\zeta(p'),
\tag{16}
$$

with small compact supports and smooth cutoffs. Its $L^2$ integral at $t=0$ converges. On dyadic $t$-intervals, every positive Sobolev seminorm has contributions bounded below by a multiple of $2^{2\varepsilon j}/j^2$, so $u$ has no positive position moment. Nevertheless $u\in D(A_0^m)$ for every $m$ because its momentum support is compact.

Set

$$
U=I-2|u\rangle\langle u|,
\qquad \widetilde K=UA_0U^*.
\tag{17}
$$

This is a nonnegative purely absolutely continuous operator. Its resolvent is $UR_0(z)U^*$, differing from $R_0(z)$ by a finite sum of rank-one terms involving $u$ and $R_0(z)u$. Because $u$ is spectrally supported a fixed distance from $1$, those terms are uniformly bounded even without weights for $z$ near $1$. Thus $\widetilde K$ inherits every ordinary free position-weight LAP near $1$.

Choose a Schwartz vector $h_0$ with momentum support in that same spectral region and

$$
\langle u,h_0\rangle=0,
\qquad
\langle u,(A_0-1)^{-1}h_0\rangle\ne0.
\tag{18}
$$

Such a choice exists because the two continuous linear functionals on this test space are not proportional: $(|p|^2-1)^{-1}$ is not constant on the support of $\widehat u$. Then

$$
f=U(A_0-1)^{-1}h_0,
\qquad
(\widetilde K-1)f=h_0.
\tag{19}
$$

The source has every position moment and exact shell cancellation, while $f$ is a Schwartz vector minus a nonzero multiple of $u$, and therefore has no positive moment. Moreover, $\widetilde K-A_0$ is bounded and finite rank. This is not a BFSS counterexample: it isolates the missing implication from LAP alone to distorted position division. The actual local or charge-commutator structure must do additional work.

## Overlap matching criterion

The internal boundary in (11),

$$
\delta_1\le |B|/|y|\le\delta_2,
\qquad 0<\delta_1<\delta_2\ll1,
\tag{20}
$$

meets the normalized commuting locus in a regular three-singleton region. Its two child centers are separated by order $\delta_1r$ and each is separated from the outer singleton by order $r$. The geometric argument is recorded in [rapid decay on the tube boundary](threshold-complement-reconstruction.md#rapid-decay-on-the-tube-boundary).

In the high-superspin proof, the common scalar three-singleton coefficient vanishes. The remaining growing fast gap then proves rapid boundary decay. At low superspin this coefficient can survive, so that argument supplies no boundary moment. The surviving coefficient should instead be transported consistently between the two descriptions.

Here is a precise sufficient algebraic criterion. Suppose, on a common slow target space, the aligned extractions $T_i$ have the same first-order principal charge $S_*$, and choose scalar cutoffs $\eta_i$ with $\sum_i\eta_i=1$. Set

$$
T=\sum_i\eta_iT_i.
$$

The exact charge defect is

$$
S_*T-TQ
=\sum_i\eta_i(S_*T_i-T_iQ)
+\sum_i[S_*,\eta_i]T_i.
\tag{21}
$$

For any reference extraction $T_*$ on the overlaps, the cutoff part equals

$$
\boxed{
F_{\mathrm{cut,glued}}
=\sum_i[S_*,\eta_i](T_i-T_*).
}
\tag{22}
$$

This follows from $\sum_i[S_*,\eta_i]=0$. It is cancellation in one identified target space, not cancellation between unrelated channel coefficients.

If $[S_*,\eta_i]=O(r^{-1})$ and

$$
\|r^\beta(T_i-T_*)v\|\le C\|v\|
\quad\text{on }\operatorname{supp}d\eta_i,
\tag{23}
$$

then

$$
\boxed{
\|r^{1+\beta}F_{\mathrm{cut,glued}}v\|
\le C\|v\|.
}
\tag{24}
$$

Matching at $\beta=3/2$ therefore supplies the source weight $5/2$ needed by (3). If a genuinely global free eighteen-dimensional retained equation at positive energy has separately been established, its ordinary one-weight division needs source weight $3/2$ for the first spatial moment; the corresponding sufficient matching order is only $\beta=1/2$. These are sufficient targets, not claims of necessity. Bulk defects and reconstruction remain separate estimates.

The subsequent [regular chart graph comparison](regular-chart-graph-comparison.md) and [overlap transition](su3-overlap-transition.md) supply these local identifications with compatible density, fermion, Weyl, and principal-symbol conventions. Their actual extraction estimate is a graph version of (23), with the additional term $CR^{-2}q_3[u]^{1/2}$; the resulting cutoff remainder has the additional term $CR^{-3}q_3[u]^{1/2}$. On localized actual eigenvectors, the charge localization identity controls that form norm by the nearby unweighted mass, and dyadic summation closes the local source weight $5/2$.

These outputs have all three root planes extracted. An individual singly extracted $2+1$ coefficient still lives in a full internal SU(2) space and retains its own product operator. Consequently the local cancellation cannot be inserted into division for one fixed product operator without constructing a global assembled comparison operator or an equivalent resolvent gluing argument. A spectral continuous projection by itself supplies neither that construction nor control of the component discarded by the second extraction.

## Scope

The continuous-child LAP gives an exact incoming/outgoing cancellation statement and admits the existing cutoff source after the low/high energy split. The subsequent local graph comparison now cancels the overlap source at the required order in the common fully scalar channel. The remaining task is a global assembled reference operator and domain, or an equivalent resolvent gluing theorem, that incorporates the proper-cluster ends, their common scalar overlap, and the internal complement. Neither LAP nor local matching alone proves a global first moment. Once an actual product-channel residual with center weight $5/2$ is available, (3) already handles every child spectral type without a distorted division theorem.
