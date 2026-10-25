# Batch 106

Date: 2026-10-25. The unit [entry](../ENTRY.md) was reread in full on continuation and recovery. The preceding batch was classified as substantive progress. The objective remains to determine whether the positive point spectrum is unbounded at every fixed rank $N\ge3$. **The assertion is unresolved.** No new higher-rank positive eigenvalue or complete high-energy exclusion is established.

This batch constructs coherent exterior physical columns for finite positive and ground child windows and controls their literal center cutoff current. The resulting actual parent channels have isometric wave operators and all-time outgoing comparison. The local weak observation source and the remaining collision source are further resolved at the scopes below. None of these channel constructions proves physical asymptotic completeness.

## Quantum center and physical channel

The [outgoing center theorem](../work/binary-outgoing-center-collar.md) uses the actual finite reference

$$
h_R=T_C+E+V_R(C),\qquad
T_C=-\tfrac12\Delta_C,\qquad
V_R=a_R(C)M,
$$

where $E,M$ are finite Hermitian matrices, $a_R=m(C)^{-5}$ in the exterior, and the coefficient has only an inner smoothing. No commutation, force sign or channel gap is imposed. Put

$$
w_R=\langle C/R\rangle^{-2},\qquad
\mathfrak F_{R,J}(f)=\sum_{|\beta|\le J}
\|w_R^{-1}p_C^\beta f\|.
$$

The free nine-dimensional dispersive kernel and interpolation give

$$
\|w_Re^{-it(T_C+E)}w_R\|
\le C\min\{1,(R^2/t)^{9/5}\},\qquad t>0.
$$

This kernel has time integral $O(R^2)$. The exact Volterra equation has coefficient $\|w_R^{-1}V_Rw_R^{-1}\|=O(R^{-5})$, so its convolution series converges for large $R$. Commuting every fixed center derivative gives

$$
\boxed{
\sum_{|\beta|\le J}\int_0^\infty
\|w_Rp_C^\beta e^{-ith_R}f\|\,dt
\le C_JR^2\mathfrak F_{R,J}(f).
}
$$

The corresponding difference from free propagation has weighted derivative time integral $O(R^{-1})\mathfrak F_{R,J}(f)$. The same kernel argument proves local decay and pure absolute continuity of $h_R$.

Choose a fixed smooth profile with $\operatorname{supp}F\Subset\{x_1>4\}$ and a bounded carrier satisfying $k_1\ge k_0>0$. For

$$
f_R(C)=R^{-9/2}e^{ik\cdot C}F(C/R),
$$

the free phase has no stationary point in the inner center ball. Integration by parts gives an arbitrarily small inverse-power free inner current. The exact perturbation difference then pays both terms of the actual current:

$$
[T_C,\chi_R]
=-\nabla\chi_R\cdot\nabla-\tfrac12\Delta\chi_R,
\qquad
\boxed{\int_0^\infty
\|[T_C,\chi_R]e^{-ith_R}f_R\|\,dt\le C_FR^{-2}.}
$$

Here $\chi_R=0$ for $|C|\le R$ and $\chi_R=1$ for $|C|\ge2R$. A general weighted Sobolev input has a finite current integral; the small $R^{-2}$ estimate is for the specified outgoing class.

Suppose an actual exterior isometry $\mathcal I_R$ has the full-output source estimate

$$
\|(H_{\rm phys}\mathcal I_R-\mathcal I_Rh_R)u\|
\le C\sum_{|\beta|\le J}\||C|^{-\gamma}p_C^\beta u\|,
\qquad \gamma>2,
$$

on the genuine physical domain. Its bulk time integral is $O(R^{2-\gamma})\mathfrak F_{R,J}(f)$. The literal current and bulk bound give

$$
\boxed{
\Omega_R^+=\operatorname*{s-lim}_{t\to\infty}
e^{itH_{\rm phys}}\mathcal I_R\chi_Re^{-ith_R},
\qquad (\Omega_R^+)^*\Omega_R^+=I.
}
$$

It intertwines the full reference evolution and has absolutely continuous parent range. On the outgoing preparations,

$$
\begin{aligned}
\sup_{t\ge0}\|e^{-itH_{\rm phys}}\mathcal I_Rf_R
-\mathcal I_R\chi_Re^{-ith_R}f_R\|
&\le C_F(R^{-2}+R^{2-\gamma}),\\
\|\Omega_R^+f_R-\mathcal I_Rf_R\|
&\le C_F(R^{-2}+R^{2-\gamma}).
\end{aligned}
$$

Both columns below satisfy this hypothesis with $\gamma>5$. In particular their actual preparations have entire parent point projection bounded by $C_FR^{-2}$. This is a statement about these preparations, not absence of every parent eigenstate.

## Positive exterior column

The [positive radial response](../work/binary-positive-radial-response.md) supplies all fixed parameter derivatives of the actual regularized positive-energy response. On a resolvent disk of radius proportional to $\delta$, weighted graph holomorphy gives one additional factor $\delta^{-1}$ per parameter derivative. With $\delta(C)=|C|^{-q}$, each center derivative of $\delta$ cancels that loss and leaves one inverse center radius.

The [positive exterior column](../work/binary-positive-exterior-column.md) uses that actual radius in the response, proper child cutoff, momentum cap, bounded fast graph and normal-form transformation. For a fixed complete positive point window $P$, take

$$
\delta=r^{-q},\qquad K=r^{1/4},\qquad \Lambda=r^{1/2},
\qquad q=\frac1{2(3N+1)},\quad \epsilon=q/2,
$$

where $N\ge4$ is the fixed finite source index. The exact response connection retains its two distinct derivatives:

$$
\mathcal A_j=\int_0^1e^{-isG}(\partial_jG)e^{isG}\,ds,
\qquad G=a_RB_{\delta(C)},
\qquad
\partial_jG=(\partial_ja_R)B+a_R(\partial_j\delta)\partial_\delta B.
$$

Its divergence and square are retained without commuting matrices. The resulting single exterior map satisfies

$$
\boxed{
\|(H_{\rm phys}\mathbb W_R^{\rm ext}
-\mathbb W_R^{\rm ext}H_{W,R})u\|
\le C_W\sum_{|\beta|\le J}
\|r^{-5-\epsilon}p_C^\beta u\|.
}
$$

The physical binary normal foot is globally injective on the stated cone, and the fast vacuum and canonical tensor graph are covariant on angular overlaps. Proper kernels and weighted Schur bounds make one global operator; independent annular choices are unnecessary. Both sides of every nontrivial correction have an inner buffer. The exact positive Gram retains that buffer, giving zero trace in an open neighborhood of the chart boundary. A small nonlocal tail is not substituted for this domain property.

The map is exactly isometric, has complete child and fast output, and supplies the preceding actual wave operator and all-time $O(R^{-2})$ outgoing comparison. The constants depend on the fixed child window and are not uniform in growing child energy.

## Ground exterior column

The [moving response symbol](../work/binary-moving-response-symbol.md) controls every fixed center derivative of

$$
Y(C)=(1-G)\chi_{K(C)/4}(H_2+\kappa(C))^{-1}(1-G)\mathcal MG,
\qquad \kappa=m^{-1}.
$$

The proof extends the actual weighted source estimate to a right-half-plane resolvent disk and uses Cauchy estimates in its closed weighted graph. It retains the derivative of the spatial cutoff, the momentum cap and the finite ground subtraction. The cutoff response is smooth into both $D(H_2)$ and $D(\mathcal M)$; no uncut multiplier-domain assertion is needed.

The [global ground column](../work/binary-global-ground-column.md) identifies an additional leading source: the actual proper ground cutoff now moves with the center. Its current has coefficient

$$
\|\nabla_C(T(C)G)\|\le C_sm^{-1}K^{-s},\qquad s<9/2.
$$

The old choice $K=m^{7/8}$ only reaches a strict exponent below $79/16<5$ for this source. The global construction instead uses

$$
\frac89<\alpha<1,\qquad K=m^\alpha,
\qquad\Lambda=m^{(3\alpha+1)/2}.
$$

It gives every fixed $5<\gamma<1+(9/2)\alpha$, and hence every strict $5<\gamma<11/2$. For example $\alpha=17/18$, $\Lambda=m^{23/12}$ gives $5<\gamma<21/4$.

The graph depth must be increased with this fixed choice: a sufficient depth is $\lceil32/(1-\alpha)\rceil$, equal to $576$ in that example. The complete quantum-center identity remains

$$
(T_C+H_2+a\mathcal M)(G-aY)
-(G-aY)(T_C+aG\mathcal MG)
=a(S-H_2Y)-[T_C,aY]+a^2(YG\mathcal MG-\mathcal MY).
$$

The moving reconstruction and finite Gram contribute their separate full commutators. The intrinsic physical map, operator Gram and finite pointwise Gram together give an exact exterior isometry with

$$
\boxed{
\|(H_{\rm phys}\mathcal I_R-\mathcal I_Rh_R)u\|
\le C_\gamma\sum_{|\beta|\le J}\|r^{-\gamma}p_C^\beta u\|,
\qquad 5<\gamma<11/2.
}
$$

Angular overlaps agree as full physical maps. Artificial radial partition currents cancel because all restrictions come from this one map; the genuine scale derivatives above remain. The inner buffer supplies the physical domain even for the exact nonlocal normalization. This column also yields the actual isometric ground channel and all-time outgoing comparison. Neither result establishes asymptotic completeness.

## Exact exterior stable singlet

The [exponential scalar inverse](../work/su2-exponential-zero-channel.md) removes both homogeneous scalar branches. For the actual singlet radial kinetic operator

$$
K_2=-\tfrac12\left(\partial_r^2+\frac8r\partial_r-\frac{18}{r^2}\right),
$$

its inverse from infinity is

$$
T_\infty h=\frac2{11}\left[
r^2\int_r^\infty s^{-1}h(s)\,ds
-r^{-9}\int_r^\infty s^{10}h(s)\,ds\right].
$$

It has a bounded exponential first-graph extension to divergence sources. Its inner trace is selected by the source. Replacing it with the zero-Dirichlet inverse would generally add a nonzero $r^{-9}$ tail, even for exponential forcing.

The [exact exterior stable singlet](../work/su2-exact-exterior-stable-singlet.md) combines that inverse with the actual full complementary tower. The complete minimal complement has asymptotic linear gap coefficient $2\sqrt2$, with quartic coercivity away from the principal cone. Thus its Agmon inverse exists for every fixed phase $ar_{\rm ext}^{3/2}$ with

$$
0<a<a_*=\frac23\sqrt{4\sqrt2}.
$$

The actual charge couplings have exponential graph norm $O(R^{-3/2})$ and the scalar diagonal remainder has norm $O(R^{-3})$. The scalar inverse from infinity and the complementary Dirichlet inverse therefore give a convergent full block construction of an exact Hamiltonian-harmonic field, with prescribed complementary boundary trace and source-selected scalar trace. It is defined on the whole physical exterior, including the region outside the scalar tube.

Choose the physical CAR top state on the first neutral excited level as complementary boundary data. On the natural collar scale $x=\sqrt R(r-R)$, $t=\sqrt R Z$, full weighted graph estimates give a nonzero frozen top-state limit. Applying the actual ordered product $Q_1\cdots Q_{16}$ to the exact Hamiltonian solution gives a common-charge solution. A strict exponential margin pays all derivative domains. Moving the scaled derivatives onto compact tests proves the product is nonzero without assuming convergence of sixteen derivatives of the original field.

For every $0<a'<a_*$, this yields, on a sufficiently large whole physical exterior,

$$
\boxed{
\Psi_R\ne0,\qquad Q_\alpha\Psi_R=0\ (\alpha=1,\ldots,16),
\qquad e^{a'r_{\rm ext}^{3/2}}\Psi_R\in L^2.
}
$$

The field is even, Spin(9)-invariant and obeys the physical gauge and Weyl rules. It has no algebraic scalar tail. Its inner trace is unrestricted, and the charge product need not preserve the intermediate Hamiltonian boundary data. No artificial conic side wall or minimal-domain zero mode is asserted. The precise critical-phase prefactor from the preceding formal transport is not promoted to an exact infinity asymptotic.

This exact solution rules out the proposed fixed-onset polynomial-weight charge estimate with constants growing at most exponentially in the weight. Any such constants must satisfy $\log C_\tau/\tau\to\infty$ along an unbounded valid weight sequence. The obstruction now concerns an actual physical exterior field. Matching its Cauchy data through the compact core remains necessary; no global ground vector or value of the global tail map is obtained.

## Weak local observation

The [weak source localization](../work/su3-weak-source-localization.md) keeps the existing SU(3) filter, physical band, height and local Gram. Write its exact weak column as

$$
c_{\rm weak}=\pi_{\rm weak}F\mathcal R
=F\mathcal R-KF\mathcal R Z_s\mathcal C,
\qquad \|Z_s\|\le16\sqrt s.
$$

Neither weak projection nor local source Gram is commuted through $K$. The literal Gaussian satisfies $F\le2e^{-3sK^2/2}$, which gives

$$
\|Kc_{\rm weak}\|\le10/\sqrt s,\qquad
\|\mathbf1_{\{|K|>\delta\}}c_{\rm weak}\|
\le(2+36\sqrt r)e^{-r},\quad r=\tfrac32s\delta^2\ge\tfrac12.
$$

With $r_M=2^{14}+5\log(2p)$, the remaining central halfwidth can be taken as

$$
\Delta_M=4\sqrt{2sr_M/3}\,\frac{\sqrt M}{L},
$$

and the farther source tail has norm at most $2^{-23628}p^{-4}$. Its complete positive-observation error, including mixed terms, is less than $\kappa_*/4096$.

The conormal estimate also survives the noncommuting weak projection. The offset-source wave kernel is $-(k_t''+Ek_t)/w_M$; its leading $Eg_t$ term cancels exactly. Its conormal gains $s^{-1/2}$, paying the $\sqrt s$ in the actual source inverse. Consequently

$$
\|\zeta(H-z)^{-1}\tau_\Sigma^*B_\Omega c_{\rm weak}\|
\le2^{-7398}\zeta,
$$

and the exact weak source equation retains both a volume residual of norm at most $10w_M/\sqrt s$ and that boundary source. This is a column estimate on original source inputs, not a uniform relative estimate on every weak-band vector. The conormal assertion concerns the whole weak column, not its two sharp energy pieces separately.

The full response of the remaining central source is still uncontrolled. Exact central local levels, complete multiplicity, admission correlations and the literal coherent source $r_{\rm v}(b\mathcal C_{\rm weak}+N(z)\mathcal C_{\rm weak})$ remain. A moment-only finite algebra example explains why weak source moments cannot supply a missing lower admission bound.

## Positive-point current transport

The [positive-point transport](../work/su4-positive-point-current-transport.md) treats the complete $22$ current before discarding any other-child factor. If $P_i$ is the fixed complete positive point space below $M$, $v_1=P_1a$ obeys its actual shifted product equation, and

$$
P_1\mathcal Ja=[\Lambda_1+h_2+T_9,\theta_2]v_1+T_1.
$$

Every positive outer source weight is available for $T_1$, including all mixed outer derivatives. The first term is a genuine reduced current whose spectral parameter is shifted by each child eigenvalue; its positive, zero and negative thresholds all remain.

The full double-point source $P_1P_2\mathcal Ja$ has arbitrary positive Hilbert source weight and a regular selected response through all sum thresholds. A mixed point/continuous entry becomes the corresponding shifted continuous moving-shell current plus a controlled error. This is an exact reduction, not closure of that remaining current.

The proper cut point frame is also reconstructed with its finite Gram. Its child source contains both $[h,\theta]\Phi N$ and $\theta\Phi[\Lambda,N]$; its full product source retains both center derivatives. The exact core Gram and normalization transition remain. These sources have arbitrary positive Hilbert weight, while the principal original forcing is preserved.

The six previously closed complete sectors remain closed. The genuine reduced bounded continuous shell and pure continuous bounded $CC$ source, together with the full $31$ equation and coherent assembly, remain to be controlled.

## Continuous product-row obstruction

The [continuous current obstruction](../work/su4-continuous-current-row-obstruction.md) proves that the two raw product-row norms alone cannot control that last isolated return. It uses both actual physical SU(2) children, child-only zero-energy fast dressing, the proper physical interior cut, and the original bounded continuous source caps.

For $\alpha_i>1/2$, $\nu_i>\alpha_i$, $L_i=R^{\alpha_i}$ and $z_R=E+i/R$, an explicit amplitude-$R$ family satisfies

$$
\|a_R\|_{\mathcal V_{-1}^{\rm out}}
+\|(K-z_R)a_R\|_{\mathcal Y_0}\le C,
$$

while its actual bounded-energy purely continuous source has

$$
\boxed{
\|(K-z_R)^{-1}\mathcal B_{CC}[K,\Theta]a_R\|
_{\mathcal V_{-t}^{\rm out}}
\ge cR^{1-t},\qquad \tfrac12<t<1.
}
$$

The leading current is the outer derivative of the moving child cutoff. Both child currents, every outer second derivative and the full dressing error tend to zero relative to it. A fixed transport response and the actual product resolvent at height $1/R$ give the lower bound. Removing the ultralow, ground, finite positive-point and fixed high-child source pieces changes the leading source by $o(1)$, so the obstruction survives the actual remaining continuous caps.

The complete forcing is retained and has positive outer source norm $\asymp R^\sigma$ for each $\sigma>0$. The family has nonlocal child tails and is not asserted to be a literal coarse extraction of one global $H_4$ field. The original source metric, incidence, old residual, upper-cone support and global extraction constraints have not been imposed. Therefore this disproves only the attempted isolated-current bound from those two raw norms. It directs the next join toward additional global constraints or the complete correlated current sum. The two opposite currents still cancel with their original signs when the full assembly requires it.

## Next direction

The stated finite binary columns now have actual all-time outgoing propagation and isometric continuous channels. The next useful spectral step must connect an arbitrary candidate eigenstate or the untouched observation to those ranges, or obtain the needed growing-window uniformity. Repeating another finite prepared packet or its already controlled collar does not establish completeness.

For the ground tail, the exact exterior common-charge solution makes unrestricted exterior rapid-decay uniqueness unavailable. The remaining issue is compact-core Cauchy matching and its incidence with the global tail map. The critical infinity asymptotic is separate and is not needed to establish this obstruction.

For the SU(3) observation, the actual weak source is now localized in energy after its noncommuting projection, and its complete conormal source is paid. Its central physical response remains open. Exact central local levels and original admission correlations require a new mechanism; neither another filter nor an upper conormal estimate supplies it.

For the collision join, full positive-point entries have either regular response or exact transport into a reduced continuous current. The actual continuous product counterfamily excludes reliance on the two raw row norms alone. The next estimate must use the original global extraction and correlated forcing, while retaining the complete bounded continuous shell and the full $31$ row.

## Record

Ten new research notes and the report/status updates form this analytic batch. No new numerical calculation was needed. New-source and changed-summary checks passed. All delegated work finished. Unchanged calculations and certificates were not rerun. No independent review or partner/forum consultation was commissioned, and no other unit's research was used or staged. The deductions await independent review. The original assertion remains unresolved and the exploration goal remains active.
