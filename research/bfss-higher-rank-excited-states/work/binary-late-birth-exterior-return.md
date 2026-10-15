# Binary late birth exterior return

Date: 2026-10-16. Batch: 051. Status: a real-axis, all-history exterior return estimate for the already captured outgoing birth class, after a polynomial enlargement of the auxiliary exterior cut. The proof keeps the actual complementary inverse, smooth energy elimination, source dressing, normal-form congruence and Dirichlet correction. It uses a finite resolvent identity, not additional physical reconstruction columns. The early birth interval and the nonlocal terminal wave-operator source remain outside this result. The unit [entry](../ENTRY.md) was reread in full. No independent review is claimed.

## Result

Use the scaled binary variable $y$, semiclassical parameter $h$, exact child operator $A_h$, and the actual fixed parent ordinary sum whose third row is greater than four. Keep the complete child window required by [growing energy smooth elimination](growing-energy-smooth-elimination.md). Write $R_0$ for the scaled auxiliary inner radius and $R$ for a captured birth radius. The corresponding physical radius and energy are

$$
R_{0,\mathrm{phys}}=h^{-2/3}R_0,
\qquad E_{\mathrm{phys}}=h^{-2/3}E.
\tag{1}
$$

Fix the already chosen positive radial momentum margin and bounded scaled total momentum window. For any prescribed finite $N$, one can choose a finite number of resolvent prefixes, a finite localization order, and then $R_0(h)$ bounded by a fixed power of $h^{-1}$, such that the following holds. Let $Q_Rg$ be a captured physical birth formed from the existing finite source maps and their fixed finite graph words, with $R\ge C_*R_0(h)$. The constant $C_*$ puts the birth beyond the normal-form and boundary collars. Its exact outgoing exterior conormal satisfies

$$
\boxed{
\sup_{E\in J}\left\|
(h\partial_E)^a N_e\mathscr R_e^+(E)Q_R
\right\|\le C_N h^N R^t,
\qquad a=0,1,\qquad t=\frac74.
}
\tag{2}
$$

The norm on the right is the existing seed graph norm of the finite captured source class. A source depending on the output energy also contributes its own $h\partial_E$ seed norm. The target is the actual boundary form-dual conormal space furnished by Green's formula; any fixed additional boundary graph already supplied by the source construction has its own polynomial budget. Every retained open, threshold and closed channel is included. The interval $J$ lies in the actual exterior inverse window; it is not required to avoid retained thresholds.

The deliberately weak growth $R^t$, with $t<2$, is useful for a represented birth amplitude $R^{-3}$. If a represented family has seed norm at most $Ch^6R_s^{-3}$, then its late part obeys

$$
\int_{R_s\ge C_*R_0}
\left\|(1+h\partial_E)N_e\mathscr R_e^+(E)Q_{R_s}g_s\right\|\,ds
\le C_N h^{N+6}R_0^{t-2},
\tag{3}
$$

with the fixed positive center speed included in the constant. Equation (3) applies to individually represented $E_i u_i$ terms with that seed grade. It differentiates the output energy of each frozen birth. If an additional Fourier time phase $e^{iEs/h}$ is inserted, its derivative contributes $is$ and needs its own time moment; that factor is not included in (3). The compact local residual also contains $F_4b_4$, whose available grade is $O(h^5R_s^{-2})$; multiplication by $R_s^t$ does not give an integrable estimate for that term. Nor does (3) identify the complete $F_h^\sharp$, in particular its $-W_hb_4$ term, with the finite captured class. These qualifications are separate.

## Exact response

Use the actual physical complementary inverse and normal-form congruence. After the exact smooth energy elimination, the retained equation is

$$
F_z=K_0-z+V_z,\qquad
G_z=F_z^{-1},\qquad
R_z=(K_0-z)^{-1},
\qquad
V_z=P W_z(I+E_zW_z)^{-1}P.
\tag{4}
$$

Here $K_0$ has its exact centrifugal term, its genuine inner Dirichlet boundary, and all retained child thresholds. For a physical source $q$, its transformed retained source is

$$
f_z=P D_{L,z}B_{\mathrm{nf}}^*
\left[\mathcal I^*q-b^*R_Q(z)Qq\right].
\tag{5}
$$

Thus the source tail, independently forced complementary term, and normal-form source correction are retained. Testing the physical conormal against boundary data and using a fixed collar extension gives the exact mixed response

$$
\langle b_\partial,N_e\mathscr R_e(z)q\rangle
=\mathcal E_z(b_\partial,q)+a_{\bar z}(b_\partial)^*G_zf_z.
\tag{6}
$$

The row $a_{\bar z}^*$ is the actual transformed collar source obtained from that extension, including its complementary and energy-elimination factors. It belongs to every prescribed finite weighted source space. The direct term $\mathcal E_z$ includes the complementary response and the elliptic response. This is the polarized compact-source identity of [the exact compact response](positive-threshold-compact-response-c1.md), with the collar extension used in [global exterior Feshbach](global-exterior-feshbach.md). It is independent of the chosen extension. Equation (6) does not replace the physical boundary space by the finite scattering-channel space.

For a far captured birth, separated-support estimates make $\mathcal E_z$ arbitrarily small in the finite localization scale, with all its energy derivatives retained. The same holds for the far tail of the collar row when it is separated from the birth. The remaining response in (6) is the subject of the argument below.

## Finite phase locality

Cartesian momentum or angular patch multipliers need not preserve the fixed parent ordinary sum. Use instead rotation-invariant outer phase cutoffs, properly supported away from the inner boundary, with symbols

$$
a_j(y,p)=q_j(|y|)\,\beta_j(p_r)\,\beta_{\mathrm{tot}}(|p|),
\qquad p_r=\frac{y\cdot p}{|y|}.
\tag{7}
$$

Their quantizations commute exactly with parent ordinary rotations. A right quantization can be used for the explicit free kernel, and Weyl quantization for exact free Egorov; changing quantization has a finite symbol expansion with the same retained remainder. Proper-support errors are also retained as arbitrary finite-order errors. Use finitely many nested plateaux: their radial gaps are $cR/(m+1)$, and their momentum gaps are $c\delta p/(m+1)$. All momentum plateaux stay strictly inside $p_r>0$. These cutoffs capture the original rotational family of outgoing patches before ordinary projection; the existing seed norm includes the normalization of that family.

Here is the finite-order locality input, including its radius dependence. In the radial half-density frame the invariant operators act on a finite channel matrix, and $p_r=-i\partial_r$ in physical units. For every fixed pair of nonnegative integers $a,b$, each of the actual factors $P,E_z,D_z,D_{L,z},V_z$, the source map in (5), and the reconstruction map has the local bound

$$
\left\|\chi_R\operatorname{ad}_r^a
\operatorname{ad}_{p_r}^b(T_z)\chi_R\right\|
\le C_{ab}(\mathcal W)R_{\mathrm{phys}}^{c_T-b},
\tag{8}
$$

on the required fixed form and smoothed graphs, modulo separated-collar errors $C_{abK}(\mathcal W)R_{\mathrm{phys}}^{-K}$. The fixed exponent $c_T$ accounts for form and weight conversion and is independent of $a,b$. The finite window budget $\mathcal W$ contains energy, child and angular cutoffs, designed complementary gap and its inverse, smooth-filter padding, and the needed child word norms. For each prescribed finite order its coefficient is a polynomial in those parameters. No bound on that polynomial's degree uniform in all orders is needed or asserted.

To obtain (8), external differentiation of an actual coefficient supplies one inverse radius; multiplication commutators lower the external differential order. For every inverse factor use the exact identity

$$
[X,T^{-1}]=-T^{-1}[X,T]T^{-1}.
\tag{9}
$$

Iterating (9) gives a finite sum of products of actual inverse factors and primitive coefficient derivatives. The complementary factors use the actual positive gap, and their energy derivative is $R_Q'=R_Q^2$. The smooth filters use their fixed functional-calculus margins, not a retained-level denominator. The child word bound is $M_k(\Lambda)\le C_k(1+\Lambda)^{2k}$. The normal-form child exponential is differentiated by its exact Duhamel formula; its radial coordinate change is the actual local displacement $r\mapsto r+O(r^{-2})$, which fits inside the reserved radial collars. In differentiating the physical source and reconstruction, retain derivatives of $Q$ unless a Kato trivialization has already removed them. The exact identities

$$
\delta D=-D[(\delta E)W+E\,\delta W]D,\qquad
\delta D_L=-D_L[(\delta W)E+W\,\delta E]D_L
$$

retain every auxiliary inverse. At derivation order $k$, expansion of the primitive Schur terms in $PWDP$ uses at most $k+1$ occurrences of $W$, $2k+1$ complementary inverse factors and $2k+2$ mixed factors; $j$ energy derivatives add at most $j$ complementary inverse factors. Thus a conservative explicit gap budget is $\Gamma^{2k+j+1}$, where $\Gamma=1+(E_{\mathrm{phys}}+1)/\delta_{\mathrm{phys}}$, multiplied by the fixed polynomial primitive word budgets. Ordered Leibniz partitions retain the order of different derivations. This argument uses absolute primitive graph bounds, not a differentiated four-gain cancellation: the four powers of weight conversion are paid by four additional locality operations. It does not require an inverse expansion on arbitrary fast vectors. The radial flow factor is treated by its exact canonical map, with relative momentum change $O(r^{-3})$ inside the larger plateau; its coordinate commutator is not claimed to carry a semiclassical factor. These are finite extensions of the factor estimates in [free core trace](binary-outgoing-free-core-trace.md) and [growing energy elimination](growing-energy-smooth-elimination.md).

For clarity, the fixed angular graph can be absorbed into the radial momentum plateaux after the additional polynomial onset

$$
R_{\mathrm{phys}}\delta p_{\mathrm{phys}}
\ge C_m\sqrt d,
\qquad d=\|D\|.
\tag{10}
$$

Alternatively retain $p_r^2+D/r^2$ in the invariant radial matrix calculus. Its commutator with a factor $T$ is

$$
[p_r^2+D/r^2,T]
=p_r[p_r,T]+[p_r,T]p_r+r^{-2}[D,T]+[r^{-2},T]D.
$$

The angular contribution costs $dR^{-2}$, and the last term is controlled by multiplication commutators. This supplies the invariant total-momentum cutoff without leaving the valid ordinary sector. The centrifugal term is never removed from $R_z$. Repeated separated-position and separated-momentum commutators in (8) give, for each chosen $L$,

$$
\|(1-A_{j+1})T_zA_j\|
\le C_{m,L}(\mathcal W)R^{c_T}
\left(\frac{h}{R\delta p}\right)^L
+C_{m,L,K}(\mathcal W)R^{-K},
\tag{11}
$$

with fixed graph weights paid explicitly. Radial separation uses $\operatorname{ad}_r$, and momentum separation uses $\operatorname{ad}_{p_r}$. The identity $R_{\mathrm{phys}}\delta p_{\mathrm{phys}}=R\delta p/h$ explains the scaled localization parameter. Each fixed finite product has a fixed positive radius cost, which can be overcome by choosing $L$ afterward. Any path through an inner collar is estimated by its actual gap or smooth-filter separated-support tail, whose order is chosen after the finite word. Thus no positive collar-radius power grows with the locality order. The genuine fixed collar cost in the global four-weight bound remains. This is not an assertion of one onset working simultaneously for all orders.

## Free outward prefix

For the full-space free binary flow the child is passive and exact. Its outer canonical flow is $(y,p)\mapsto(y+up,p)$, and

$$
\frac{d}{du}|y+up|=p_r(u)\ge v_0,
\qquad
\frac{d}{du}p_r(u)
=\frac{|p|^2-p_r(u)^2}{|y+up|}\ge0.
\tag{12}
$$

Thus the outward radial cone is invariant. For a source position $x$, an observation point $|y|\le R_0$, and an outward momentum at $x$, the explicit free phase obeys

$$
\widehat x\cdot\partial_p
\left[(y-x)\cdot p-\frac u2|p|^2\right]
\le-\bigl(|x|-R_0+v_0u\bigr).
\tag{13}
$$

Integration by parts differentiates the finite smooth amplitude, never the seed. It gives arbitrary finite-order decay into the core. This also works for noncompact inputs: for an $L^2_s$ seed supported beyond $R$, a weighted Hilbert--Schmidt bound for the value trace is

$$
\|\gamma e^{-iuK_h/h}A_j\|_{L^2_s\to L^2_\partial}
\le C_kh^{k-9}R_0^4(R+u)^{9/2-s-k}.
$$

Finite graph weights cost a fixed additional number of integrations. For leakage outside a wider outgoing phase cutoff, quadratic Weyl Egorov and the separated-symbol composition first give arbitrary-order smallness uniformly in $u$. That uniform bound alone is not integrated to infinity. Split the output into $r<c(R+v_0u)$, where the explicit phase is nonstationary, and its complement, where the output weight gives $(R+u)^{-s}$. Thus the bad part has bounds of both forms $\epsilon_k$ and $C_h(R+u)^{-s}$, with $\epsilon_k=C_{h,k}(h/R)^k$ after fixed graph costs. For $s>1$,

$$
\int_0^\infty\min\{\epsilon_k,C_h(R+u)^{-s}\}\,du
\le C_s C_h^{1/s}\epsilon_k^{1-1/s}.
$$

The loss of localization order is finite: with $s=9/8$, the exponent is $1/9$. Choosing a larger finite phase order restores any prescribed finite flatness. The Laplace formula

$$
R_{\mathrm{free}}(z)=\frac ih\int_0^\infty
e^{iuz/h}e^{-iuA_h/h}e^{-iup_y^2/(2h)}\,du
\tag{14}
$$

then gives the free-prefix locality at the physical real boundary, including its factor $h^{-1}$. Core trace nonstationarity permits any prescribed finite time moment. General bad-phase leakage uses the displayed weighted interpolation; it is not assigned arbitrary time decay from Egorov alone. The on-cone part is kept as the exact free inverse with its weighted norm. Its energy derivative will be handled by (22), not by differentiating an insufficiently integrable time bound.

The free exterior inverse is not replaced by (14). Its exact correction is

$$
R_z f=\left.R_{\mathrm{free}}(z)\widetilde f\right|_{\mathrm{ext}}
-P_D(z)\gamma R_{\mathrm{free}}(z)\widetilde f,
\qquad
P_D=\mathsf E-R_z(K_0-z)\mathsf E.
\tag{15}
$$

Here $\widetilde f$ is the actual full-space microlocal representative; any proper-support or interior tail difference remains in the finite-order error. The collar extension $\mathsf E$ and the accepted all-angular weighted bounds for $R_z$ give polynomial real-axis bounds for $P_D$. The derivative follows by differentiating the second identity in (15), using the stronger weighted free derivative below. Local elliptic regularity supplies the corresponding physical conormal graph. Consequently the exact Dirichlet correction is flat whenever the value trace in (13) is flat. This replaces the positive-height $\eta^{-2}$ budget of [free core trace](binary-outgoing-free-core-trace.md) by a polynomial real-axis budget, and retains every threshold and angular channel.

For a fixed $m$, combine (11) and (15) successively. Starting with $f_z=A_0g_z+\text{flat}$, each free inverse retains a slightly wider outward representative, and each actual $V_z$ retains the next representative. Flat errors are propagated with the actual weighted inverse bounds. Therefore every fixed response word

$$
B_j(z)=a_{\bar z}^*R_z(-V_zR_z)^j f_z,
\qquad 0\le j<m,
\tag{16}
$$

has arbitrary finite-order small value at a core collar. Only finitely many plateaux are consumed. Closed and high-child components remain in these words; their external free propagation has the same exact momentum variable and needs no child cone-speed assertion.

## Real-axis derivative

Set

$$
s=\frac98,\qquad q=4-s=\frac{23}{8},
\qquad t=\frac74,\qquad \alpha=\frac1{16}.
\tag{17}
$$

Use the form spaces $X_a=H^1_a$, $Y_a=(X_{-a})^*$, with the actual semiclassical graph convention. The all-angular free kernel estimate, with $h$ restored, gives

$$
|R'_{\nu,\lambda,h}(z;r,u)|
\le\frac4{\sqrt6}h^{-4}\min(r,u)^2\max(r,u).
\tag{18}
$$

For $a,b>3/2$, $a+b>4$, weighted Hilbert--Schmidt integration yields

$$
\|R'\|_{L^2_b\to L^2_{-a}}
\le\frac4{\sqrt6}h^{-4}R_0^{4-a-b}
\sqrt{\frac{(2a-3)^{-1}+(2b-3)^{-1}}{2(a+b-4)}}.
\tag{19}
$$

Massive-inverse regularization lifts this to

$$
D_{ab}:=\|R'\|_{Y_b\to X_{-a}}
\le P_h(\mathcal W)R_0^{4-a-b}.
\tag{20}
$$

The polynomial $P_h$ is fixed independently of the number of prefixes. There is no minimum threshold gap or channel-count factor. In particular $D_{qq}\le P_hR_0^{2s-4}$ and $D_{qt}\le P_hR_0^{s-t}$.

The same kernel proof gives the finite regularity needed for derivative flatness. Interpolate the uniform kernels $2h^{-2}\min(r,u)$ and (18) to obtain $R_z$ Hölder continuous on $Y_s\to X_{-s}$ for $\alpha<s-1$. Interpolate (18) with the all-angular second kernel bound $Ch^{-6}\min(r,u)^3\max(r,u)^2$ to obtain an $\alpha$-Hölder derivative on $Y_b\to X_{-a}$ when

$$
a,b>\frac32+\alpha,\qquad a+b>4+2\alpha.
\tag{21}
$$

The choices in (17) satisfy these inequalities for $(a,b)=(q,q),(q,t)$. Weighted massive-inverse regularization again preserves polynomial budgets. This is a kernel continuity argument, not a $C^2$ assertion for the interacting response on the weak symmetric scale.

Differentiate a finite word (16). Every leg containing at least one $V$ has the improved weight $Y_q$; the unsmoothed birth endpoint needs only $Y_t$. Equations (20)--(21), the weak Hölder bound for $R$, and holomorphy of $V$ and the actual endpoint maps show that each fixed $B_j$ is $C^{1,\alpha}$, with a polynomial window and radius budget. On a slightly larger real interval, the elementary finite-difference inequality

$$
\|B_j'\|\le C_J\left[
\|B_j\|+
\|B_j\|^{\alpha/(1+\alpha)}
[B_j']_\alpha^{1/(1+\alpha)}\right]
\tag{22}
$$

turns arbitrary-order value flatness into arbitrary-order first-derivative flatness. Choose the value localization order larger before applying (22). This step retains the source and reconstruction derivatives and avoids assuming that $R_z'$ preserves the weak outward source class.

## Exact remainder

Put

$$
M_0=\|R_z\|_{Y_s\to X_{-s}},\qquad
\varepsilon_h\ge\|V_zR_z\|_{Y_s\to Y_s},\qquad
L_4=C_4M_0,\qquad \rho=R_0^{2s-4}.
\tag{23}
$$

Here $C_4=\|V_z\|_{X_{-s}\to Y_q}$, and $C_4'$ is the corresponding norm of $V_z'$. The actual original $5/2$ gain gives

$$
\varepsilon_h\le
C_s K_s p_Q^2w_Q\mathfrak d\,R_{0,\mathrm{phys}}^{-1/2}.
\tag{24}
$$

All constants are the actual growing-window constants, including the polynomial dilation factors. Choose the radius so that $\varepsilon_h\le1/2$. The exact Neumann remainder in the mixed response is

$$
\mathcal R_m=a_{\bar z}^*G_zf_z-\sum_{j=0}^{m-1}B_j(z),
\qquad m\ge2.
\tag{25}
$$

For $k\ge1$,

$$
\|(-VR)^kf\|_{Y_s}\le\varepsilon_h^k f_s,
\qquad
\|(-VR)^kf\|_{Y_q}\le L_4\varepsilon_h^{k-1}f_s.
\tag{26}
$$

Thus an improved-weight leg costs $L_4$ only once. Denote endpoint norms by $a_b,f_b$, and their energy derivatives in $Y_s$ by $\dot a_s,\dot f_s$. Set

$$
\begin{aligned}
S_0&=\frac{\varepsilon_h^m}{1-\varepsilon_h},&
S_1&=\frac{\varepsilon_h^{m-1}}{1-\varepsilon_h},\\
S_2&=\frac{(m-1)\varepsilon_h^{m-2}}{1-\varepsilon_h}
+\frac{\varepsilon_h^{m-1}}{(1-\varepsilon_h)^2},&
S_3&=\frac{m\varepsilon_h^{m-1}}{1-\varepsilon_h}
+\frac{\varepsilon_h^m}{(1-\varepsilon_h)^2}.
\end{aligned}
\tag{27}
$$

Differentiating every finite word and summing its absolutely bounded derivative series gives

$$
\|\mathcal R_m\|\le M_0a_sf_sS_0,
\tag{28}
$$

$$
\boxed{\begin{aligned}
\|\mathcal R_m'\|\le{}&
M_0S_0(\dot a_sf_s+a_s\dot f_s)\\
&+L_4S_1(D_{qq}a_qf_s+D_{qt}a_sf_t)\\
&+D_{qq}L_4^2S_2a_sf_s
+\rho C_4'M_0^2S_3a_sf_s.
\end{aligned}}
\tag{29}
$$

The terms are respectively endpoint derivatives, endpoint $R'$ insertions, interior $R'$ insertions, and every $V'$ insertion. With the reflected left leg the exact identity behind the sum is

$$
a^*G'f=j_a^*R'j_f-u_a^*V'u_f,
\qquad u_f=Gf,\qquad j_f=f-Vu_f.
\tag{30}
$$

This is the polarized finite-difference identity from [compact response differentiability](positive-threshold-compact-response-c1.md). It justifies the boundary derivative through every threshold and never differentiates $G:Y_s\to X_{-s}$ in that topology. The power of $R_0$ outside $\varepsilon_h^{m-2}$ is independent of $m$: at most two improved-weight factors occur. The source endpoint weight $t<2$ in (29) is essential for (3).

## Polynomial onset

The order of choices matters. First fix the target $N$, the graph weights and source words. Keep all geometric, Gram, complementary-gap and filter onset conditions from [growing energy elimination](growing-energy-smooth-elimination.md), including

$$
R_{0,\mathrm{phys}}^{5/2}\ge2C_Qe_Qw_Q,
\qquad
R_{0,\mathrm{phys}}^{1/2}\ge4C_sK_sp_Q^2w_Q,
\tag{31}
$$

and the angular condition (10). The designed child buffer can be fixed or a fixed fraction of the physical energy; its actual gap factors remain in the budget. No spacing between retained eigenvalues is used.

After separating the endpoint birth factor $R^t$, collect the fixed prefactors in (28)--(29) as $C_hR_0^J$, and bound (24) by $C_hR_0^{-1/2}$, increasing the polynomial $C_h$ if needed. The integer $J$ is independent of $m$. Choose

$$
m\ge2J+6.
\tag{32}
$$

Then the remainder and its derivative are at most

$$
C_m C_h^{m-1}R_0^{J-(m-2)/2}R^t
\le C_m C_h^{m-1}R_0^{-2}R^t.
\tag{33}
$$

Consequently $R_0^2\ge C_mh^{-N}C_h^{m-1}$ is a concrete sufficient additional onset for this tail. This accounts for the number of prefix operations before choosing the radius; choosing merely $\varepsilon_h\ll1$ would not do so.

Next fix the finite effective locality order $L$ large enough to overcome the fixed radius degree of the $m$ prefix operations and the loss in (22). The primitive phase order is chosen at least nine times the desired free-prefix order, with four additional weight operations and the fixed graph losses; the scalar factor $h^{-1}$ in (14) is also included in its finite polynomial budget. For example, if the value estimate before interpolation is $A_{m,L}(h)R^{J_v-L}$ and the $C^{1,\alpha}$ budget is $A_m(h)R^{J_\alpha+t}$, choose

$$
L>J_v+\frac{J_\alpha+t+(1+\alpha)P}{\alpha}
\tag{34}
$$

for any desired finite decay power $P>0$. The coefficient after (22) is still a fixed polynomial in $h^{-1}$. Enlarge $R_0(h)$ once more so that its corresponding negative radius power dominates that coefficient times $h^{-N}$. The initial source and direct elliptic errors obey the same finite-order procedure. Every inequality now has a fixed positive power of $R_0$ on the left and a fixed polynomial in $h^{-1}$ on the right, so their maximum is a polynomial radius choice. This does not assume a linear growth law for the word degree as $L\to\infty$, or an onset uniform in all localization orders.

Equations (16), (22), (25), and (33) then prove (2), retaining the exact full exterior inverse in the remainder. A larger auxiliary radius moves the start of the late interval to $R_s\ge C_*R_0(h)$. Every earlier birth remains in the unresolved early part.

## Scope

The advance over [free core trace](binary-outgoing-free-core-trace.md) is the actual all-history exterior return on the physical real axis for the finite captured late birth class. Its first energy graph includes the derivatives of both dressed endpoints and of the nonlocal interaction. The complete retained channel window and exact Dirichlet correction remain throughout.

This statement does not control the early interval created by the enlarged cut, the time integral of the compact terminal $F_4b_4$ source with its $h^5R_s^{-2}$ grade, the complete nonlocal $W_hb_4$ source, or amplification by an interior matching inverse. In particular it does not prove the full wave-operator graph target in [radial graph matching](binary-radial-graph-matching.md), a sharp-energy detector comparison, or an eigenvalue exclusion. The finite resolvent prefixes used here are exact identities inside the existing physical construction and add no formal reconstruction column.
