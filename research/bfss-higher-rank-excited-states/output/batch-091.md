# Research batch 091

Date: 2026-10-23. This batch continues [batch 090](batch-090.md), published at 908da72. The unit [ENTRY](../ENTRY.md) was read fully on continuation and after context recovery. The preceding goal turn made concrete progress through its published results; the unit tree was initially clean. The forum remains closed and there is no partner unit. **The assertion of unbounded positive point spectrum at every fixed rank remains unresolved.** No new BFSS eigenvalue or upper spectral endpoint is established here.

## Actual high boundary inverse

The [new boundary estimate](../work/su3-high-boundary-inverse.md) supplies an actual inverse component of the complete physical matching problem. Let $\mathcal M(z)=\Lambda_\Omega(z)+\Lambda_{\mathrm{ext}}(z)$ on the unit sphere, with both conormals outward. The exterior is the complete physical exterior; all unknown child and parent point branches remain.

For $p=1+M$, $z=E+i\zeta$, $0\le E\le M$, and $0<\zeta\le1$, the negative-energy Poisson extension satisfies uniform bounds

$$
\langle h,\mathcal M(-p)h\rangle\ge c\|h\|_{H^{1/2}}^2,
\qquad
\|\mathcal P_p h\|\le C_P\|h\|_{H^{-1/2}}.
$$

These follow from the actual nonnegative charge form and a fixed physical collar estimate. The constants are independent of $M$, ordinary label and child multiplicity, but have not been numerically evaluated. The exact energy-change formula is

$$
\mathcal M(z)-\mathcal M(-p)
=-(z+p)\mathcal P_p^*\mathcal P_p
-(z+p)^2\mathcal P_p^*(H_D-z)^{-1}\mathcal P_p,
$$

where $H_D$ includes the full exterior Dirichlet operator. Its genuine nonreal inverse has norm at most $1/\zeta$ without any assumption of point-spectrum absence.

Put $A_\Sigma=(1-\Delta_{S^{71}})^{1/2}$ and $Q_L=\mathbf1_{[L,\infty)}(A_\Sigma)$. Then

$$
\boxed{
L\ge C_0\frac{1+M}{\sqrt\zeta}
\quad\Longrightarrow\quad
\|(Q_L\mathcal M(z)Q_L)^{-1}\|_{L^2\to L^2}
\le\frac2{cL},}
$$

with $C_0=\max\{1,\sqrt{24}\,C_P/\sqrt c\}$. The form-dual inverse also has norm at most $2/c$ from $H^{-1/2}$ to $H^{1/2}$. At the active physical height $\zeta_M=2^{-19500}\sqrt M(1+M)^{-5}$, one may take

$$
L_M=C_0\,2^{9750}M^{-1/4}(1+M)^{7/2}\asymp M^{13/4}.
$$

This permits exact elimination of high boundary frequencies. The inverse is that of the compressed operator, not the high-frequency compression of the full inverse. A large return through the remaining low-frequency block is still possible. That block is finite-dimensional at each fixed $M,\zeta$, but no lower singular-value bound has been obtained. The cutoff diverges as $\zeta\downarrow0$.

The [explicit invariant harmonic construction](../work/su3-invariant-boundary-frequency.md) shows why the previous ordinary angular cutoff cannot replace this estimate. A physical constant fermion carrier has highest weight $(16,0,0,0)$. The actual invariant quartic harmonic is

$$
H_4(X)=V(X)-\frac6{37}\rho^4,
\qquad \Delta V=48\rho^2.
$$

The top harmonic of $H_4^k$ is nonzero for every $k$. Multiplying it by the carrier gives physical boundary vectors with fixed ordinary Casimir $368$ and full-sphere eigenvalue $4k(4k+70)\to\infty$. These are actual domain-compatible data, not claimed fixed-energy solutions. Thus the complete low ordinary-label range still contains arbitrarily high shape frequencies; the new elliptic elimination is additional information.

## Completed child stress

The [true-normal magnetic calculation](../work/true-normal-magnetic-coefficient.md) determines the homogeneous fourth-degree child multiplier of the actual normal Hessian plus the filled fast Dirac energy. With $e$ the center direction and $m$ the fast frequency, it is

$$
\frac1{m^3}\left(
\frac12\sum_{\alpha\perp e}\|[B_e,B_\alpha]\|^2
-\sum_{\alpha<\beta,\ \alpha,\beta\perp e}\|[B_\alpha,B_\beta]\|^2\right).
$$

The normal projector and its metric are retained. A new exact symbolic calculation evaluates the longitudinal-curvature coefficient; transverse curvature and invariant-polynomial classification then give the full bounded-child coefficient. The earlier fixed-affine calculation was not rerun.

The [normalized chart transfer](../work/binary-normal-chart-transfer.md) supplies the remaining neutral-fermion partner. The complete actual affine dressed graph, whose coefficient was already determined in batch 043, is transported by the physical chart unitary and put in the matched true-normal coefficient frame. Its normalized retained map is

$$
M=I-i m^{-3}D_\perp+O_K(m^{-4}),
\qquad D_\perp=-i(B_\perp\cdot\partial_{B_\perp}+12).
$$

The leading base displacement is $-m^{-3}B_\perp$. The full gauge-frame rotation has no neutral Clifford generator at this order; its cross with the leading Yukawa graph starts one order later. Positive normalization removes the common Hermitian graph metric. Transporting the complete graph is essential, because the complementary error of a bare-vacuum chart comparison can carry fast energy and contribute at order $m^{-3}$.

The full child-only coefficient in this specified frame is therefore

$$
\boxed{
E_{\mathrm{true}}=
\frac{-p_e^2+\tfrac12p_\perp^2+V_{4,e}-2V_{4,\perp}
+V_{F,e}-\tfrac12V_{F,\perp}}{m^3}
=\frac1{2m^3}S_{I-3ee^T}.}
$$

It includes every neutral Clifford component. This closes the coefficient identification on the accepted fixed child-window, annular center-profile class, where $p_C=O(R^{-1})$. It does not complete the arbitrary-center-momentum mixed symbol. The chart change has its own center commutator $\tfrac12\{\partial_CA,p_C\}$ and, when time-dependent, its connection $i\dot M M^*$; both remain.

## Quantized center removal

The [stationary stress identity](../work/quantized-center-stress-removal.md) extends the previous prescribed-time removal to the quantum center. For $L=H_2+T_C$, $T_C=p_C^2/(2\mu)$, and $Q_A=\sum A_{ij}(C)\operatorname{Tr}(B_iB_j)$, set

$$
S_A=-\tfrac12[H_2,[H_2,Q_A]],
\qquad
G_A=\tfrac i2\bigl([H_2,Q_A]-[T_C,Q_A]\bigr).
$$

The mixed commutators cancel exactly:

$$
\boxed{
S_A+i[G_A,L]
=-\tfrac12[T_C,[T_C,Q_A]]
=\frac1{2\mu^2}\operatorname{Op}^{\mathrm W}_C
\bigl(p_{C,\alpha}p_{C,\beta}\partial_{C,\alpha\beta}Q_A\bigr).}
$$

This keeps the center ordering terms and complete child output, without division by a child energy gap. On the accepted fixed high-row child window, when $\partial^jA=O(R^{-3-j})$, the remainder is bounded by

$$
C_\Lambda\left(R^{-5}\|\nabla_C^2f\|
+R^{-6}\|\nabla_Cf\|+R^{-7}\|f\|\right).
$$

The exact linear intertwiner $W_\varepsilon=I-i\varepsilon G_A$ has defect $\varepsilon\mathcal R_A-i\varepsilon^2S_AG_A$, with the quadratic term of order $R^{-6}$ on bounded center graphs. Annular slow-center profiles improve the linear term to $R^{-7}$; they do not remove the quadratic term. A complete cutoff coordinate flow is also available, with its omitted child-tail source explicitly bounded by every inverse power of $R$.

This identity applies to the completed stress coefficient once its physical chart has been identified. It does not compute the arbitrary-center-momentum mixed symbol of the physical compression, an unknown next radial coefficient, or the growth of its evolution on exponentially long survivor windows.

## Additional angular source

The [binary angular construction](../work/binary-angular-tower-incidence.md) gives concrete physical radiation in new ordinary types. A low-energy physical child singlet is obtained from the accepted SU(2) scalar scattering channel and a spectral filter; no child point eigenvalue is assumed. Tensor it with the outer Clifford $44$ highest vector and a degree-$L$ outer momentum harmonic. The result has exact ordinary type

$$
\lambda_L=(L+2,0,0,0).
$$

The full child operator remains in the actual binary propagation. A sufficiently late physical starting radius supplies the existing Cook construction at $h=1$, with constants depending on the preparation. It yields a unit physical radiation vector $w_L$ in a narrow energy interval around $3/4$.

Invariant cutoffs of its actual binary approximation give a compact physical source $g_L$ with $\|g_L-w_L\|<1/16$ and form energy below one. At some finite observation radius $S_L$, its complete physical Dirichlet projection and the unchanged filter $F(E)=Ee^{-(E-3/4)^2}$ obey

$$
\boxed{\operatorname{Re}\langle w_L,F(H)P_{S_L}g_L\rangle>31/64.}
$$

This is nonzero physical source incidence, beyond representation occurrence. In particular $(15,0,0,0)$, obtained with $L=13$, lies outside both the old $(6,6,6,0)$ contact sector and its finite full charge orbit, while remaining below the new point-state first-row cutoff.

The radius $S_L$ has not been bounded by the unchanged test radius $2^{6019}+2^{14}$. Therefore this family does not yet improve that test's aggregate filtered deficit, nor does it establish complete angular coverage. The missing input is a quantitative preparation and propagation onset for the actual physical source. The separate infinite original-source graph problem also remains open.

## Old fast phase

The [fast-clock untwist](../work/bfss-axial-fast-clock-untwist.md) addresses the original shrinking germ. The full homogeneous return map has fast-angle derivative of size $\delta^{-1}$ with respect to relative launch amplitude, even though its normalized slow shape contracts. Thus the slow contraction does not supply uniform derivatives for the complete map.

This phase winding is not itself a quantum obstruction. In the augmented quartic product model $H_{\mathrm{aug}}=h_0(I)+H_4$, the accepted remaining clock obeys $\{\tau,H_4\}=-1$. Put $E_f=h_0(I)-h_0(I_0)$. The time-one flow generated by $G=\tau E_f$ gives exactly

$$
\Theta=\theta+\omega(I)\tau,
\qquad H_{4,\mathrm{new}}=H_{4,\mathrm{old}}+E_f,
\qquad H_{\mathrm{aug,new}}=h_0(I_0)+H_{4,\mathrm{new}}.
$$

The slow coordinates are unchanged on $I=I_0$. Away from that hypersurface, their normalized change is $O(|E_f|/\delta^4)$; the full transformation is singular as the entrance scale shrinks.

In the stated flux-normalized first-order product model, the unitary $U_h(\tau)=\exp(i\tau\widehat E_f/h)$ exactly removes $\widehat E_f$. It commutes with the complete slow/Clifford operator, even when the latter's values at different times do not commute. It acts as the identity on the original leading fast-kernel datum. No new source preparation or Clifford projection is needed for that model identity.

The [same-source bridge calculation](../work/bfss-old-source-clock-bridge.md) retains the actual BFSS remainder $\delta^6+h\delta^2+h^2$. A fixed-ratio annulus has reference time $O(\delta^{-1})$, and its comparison source divided by its actual terminal current is at most

$$
C\left(\frac{\delta^5}{h}+\delta+\frac h\delta\right).
$$

For geometrically increasing scales from $\delta_h$ to $\Delta_h$, their sum is at most $C(\Delta_h^5/h+\Delta_h+h/\delta_h)$. The same old Poisson datum and transfer map can append pieces within this range: the previous terminal-cut commutator cancels on the common collar, while all comparison, rest and new terminal sources remain. The established sufficient terminal comparison is still $L_{\max}=o(h^{-2/15})$, or physical scale $\Delta_h=o(h^{1/5})$.

At fixed $\Delta>0$ the available upper bound grows like $h^{-1}$. This shows the limit of that comparison argument, not impossibility of the dynamics or an error lower bound. The complete BFSS remainder after the singular change is still uncontrolled across the required time $O(\delta_h^{-1})$. Hence the exact untwist removes a possible false phase-winding obstruction but does not bridge the old source to a fixed physical aperture.

## On-shell old current

The [new on-shell estimate](../work/su4-on-shell-old-fast-current.md) concerns the genuine inner-fast part of the independent old regular field $u_0=G_Kr_0$. It works on a fixed compact admitted outer-momentum chart, including on-shell child energies. Its input norm includes the already supplied old field graph as well as the original proper/probe coefficients; it is not a new source-only limiting absorption estimate.

The actual normalized regular source gains mixed child/outer weight $(q,-1)$ for $1<q<3/2$. On the literal comparable neck this becomes positive total weight $q-1$. The full original penalty satisfies $C_{\mathrm p}C_{\mathrm p}^*=\gamma II^*+K_4$, with $K_4$ gaining four inner powers. The genuine normal complement kills the matching retained column after the padded localization; other proper columns, their tails and the probe remain. This puts the projected penalty forcing in positive weight without assigning that weight to the whole old residual.

For the actual localized fast component $g=Q\tau m(T_y)u_0$, the original equation and its normal gap give

$$
\|g\|_{\mathcal V_0}+\|g\|_{\mathcal H_{1/2}}
\le C\mathfrak N.
$$

The literal physical current then satisfies

$$
\boxed{J_{\mathrm o}[L,\chi]g\in\mathcal Y_{4,3/2},}
$$

bounded by the supplied old graph and compact into $\mathcal Y_{4,1}$. Slow cutoffs justify the gap estimate from the initial negative graph. The complete retained $H_2+T_{18}$ field, including its ground and continuous spectrum, has not been called fast and remains in the principal current. The original finite-point subtraction stays in its exact order.

The companion [source-moment identity](../work/su4-on-shell-source-moment-current.md) records the limitation of a characteristic cancellation on that remaining field. For the complete original regular response operator $\mathcal W(z)$,

$$
\mathcal W(z)(y_\ell\theta)
=(y_\ell+i p_\ell\partial_z)\mathcal W(z)\theta.
$$

It cancels both the double resolvent and the derivative of the original dressing, but its bounded selected meaning requires the first outer moment of both original source coordinates. The critical negative source graph does not provide that moment. Passing the identity through the literal neck leaves a first-derivative cutoff term, a second-derivative current acting on $\partial_z u_0$, and the original cap derivative. None has been silently discarded. The whole retained continuous current and positive coupled old/global source placement remain unresolved.

## Record

This batch adds ten research notes, two new symbolic sources and their records, and two summary updates. The true-normal longitudinal magnetic calculation has exact residual zero. The separate new clock calculation checks the canonical signs, product unitary identity, fixed fast-kernel action and source-budget algebra. Neither run evaluates an old trajectory or recomputes an accepted coefficient.

The authors checked their new artifacts. The root read all new notes, both new sources and records, checked its own stationary-stress derivation and checked the report and changed status scope. Two omitted addition signs in the new stationary differential formula were corrected before publication. These scoped source checks do not replace independent mathematical review. The earlier complete affine charge jet was reused with explicit provenance and transported through the actual chart; it was not independently audited or rerun.

No other unit's research was used or staged, and no forum or partner communication occurred. All delegated work for the batch finished. The deductions await independent review.

The next work is the remaining low-frequency matching return; the physical mixed-center and higher-order band expansion; the same old germ's full BFSS propagation beyond its existing comparison scale; quantitative additional-sector incidence within the unchanged observation; and the retained on-shell old/global current with positive coupled source placement. These are still substantive missing estimates. The full assertion remains unresolved and the exploration goal remains active.
