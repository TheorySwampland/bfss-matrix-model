# SU(3) numerical projection transition current

Date: 2026-10-23. Batch: 079. Status: a numerical whole-current comparison through the actual binary, nested scalar, and direct scalar rows. The actual inner complement, compact state correction, physical cutoff placement, and exceptional and core source columns remain present. The research [entry](../ENTRY.md) was read fully. These deductions await independent review. A final capture inequality is a separate assembly.

The current identity is the [retained projection current](su4-projection-switch-current.md), specialized to one active SU(2) child. Numerical inputs are the [SU(2) charge coefficient](su2-numerical-charge-coefficient.md), [local lift](su2-numerical-local-charge-lift.md), [macro derivative lift](su2-macro-derivative-charge-lift.md), [dyadic extension](su2-numerical-dyadic-extension.md), [binary physical graph](su3-numerical-retained-graph.md), [actual binary eigenstate bulk](su3-numerical-eigenstate-bulk.md), [regular charge graph](su3-numerical-regular-charge-graph.md), [overlap extraction](su3-numerical-overlap-extraction.md), and [physical cover](su3-numerical-physical-cover.md). None of those notes is modified.

## Scale and statement

Use the actual trace Jacobi coordinates $x,y\in\mathbb R^9$, with inner principal radius $\ell=|x|$ and outer binary radius $r=|y|$. Put

$$
\epsilon=2^{-12},\qquad
\eta=10^{-11}e^{-8},\qquad
\delta=2^{-54},\qquad
c=16/\eta,\quad c+1<2^{53}.
\tag{1}
$$

On a protected refinement collar $\ell/\langle y\rangle\in[\eta/4,\eta/2]$, use an outer annulus $R<r<5R$ and the active SU(2) annulus $L<\ell<5L$, with the inner input supported in $2L\le\ell\le4L$. The chosen padding satisfies

$$
L\ge2^{-56}R,\qquad
|y|\le cL,
\qquad
R\ge R_{\rm tr}(M):=\max\{2^{708},2^{62}M\}.
\tag{2}
$$

This onset dominates the actual overlap onset $2^{60}\delta^{-12}$, the regular graph onset $2C_\delta$ with $C_\delta=2^{40}\delta^{-12}=2^{688}$, its shifted-inverse onset $64M/\delta$, and the active onset $L\ge\max\{32768,32M\}$. At a common fine overlap the regular radius and the binary radius differ by less than a factor two; the padding in (2) allows that conversion. Complete fine centers are bounded by $6R$ on original inputs. The output multiplier and compact extension below use the weaker bound $32R$.

Let $n_R$ be the Euclidean sum of the physical form norms and local physical masses of the fixed padded inputs in this comparison. In particular the binary coefficient has graph norm at most $2n_R$. An enlargement of this packet is made once, before the estimates. Let $K_R$ be the Euclidean sum of the already formed exceptional and core charge-column norms on those inputs. The two types may instead be kept as separate summands.

For $0<\nu\le1$, the whole coarse-to-nested ordinary current on one active annulus obeys

$$
|\mathfrak L_o-\mathfrak L_n|
\le\nu\mathfrak C_n
+\frac{2^{386}(4M+1)}{\nu L}\,n_R^2
+\frac{2^{4300}(4M+1)}\nu R^2K_R^2.
\tag{3}
$$

The actual nested and direct scalar outputs, with their original physical multipliers, have the graph comparison

$$
\boxed{
\|f_n-f_d\|_{\mathcal V_f}
\le2^{1775}(1+\sqrt M)R^{-3/2}n_R+2^{10}K_R.
}
\tag{4}
$$

Their whole ordinary fine-current comparison satisfies

$$
\boxed{
|\mathfrak L_n-\mathfrak L_d|
\le\nu\mathfrak C_d
+\frac{2^{4220}(4M+1)}{\nu R}\,n_R^2
+\frac{2^{4300}(4M+1)}\nu R^2K_R^2.
}
\tag{5}
$$

Here $\mathfrak C$ is the nonnegative complete degree-four current form itself. The numerical dual estimate is valid with this form because its usual weighted positive energy is bounded above by $\mathfrak C$. Thus a small multiple in (3) or (5) is absorbed directly into the sum of positive current identities. These formulas concern complete ordinary current expressions, including their partner source. The separately displayed $K_R$ term prevents an ordinary decay rate from being assigned to an exceptional or core column.

## Actual inner gate

The global physical binary shape weight is one on the protected collar outside its exceptional set. A separate inner fast gate is nevertheless necessary: the outer coefficient retains the full child and is not supported in the inner fast tube.

Use the literal smooth switch $H$ fixed in [physical cover](su3-numerical-physical-cover.md), equation (3), with $|H'|\le3$ and $|H''|\le12$. This is an admissible instance of the switches in the numerical lift and dyadic construction, whose first-derivative allowance was five. No earlier constant changes. On the binary slow tuple put

$$
w=H\!\left(\frac{4|B|}{\eta\langle C\rangle}-1\right),\quad
c_w=\cos(\pi w/2),\quad s_w=\sin(\pi w/2),
\quad
\beta_2=\cos\!\left(\frac\pi2H(4d_2-3)\right),\quad
\xi_2=\sin\!\left(\frac\pi2H(4d_2-3)\right).
\tag{6}
$$

Here $d_2$ is the distance of the child from its principal rank-one commuting cone. The three physical weights are

$$
c_w,\qquad s_w\beta_2,\qquad s_w\xi_2,
\qquad c_w^2+(s_w\beta_2)^2+(s_w\xi_2)^2=1.
\tag{7}
$$

The gate $\beta_2$ equals one through $d_2=3/4$ and vanishes at $d_2=1$. Its paired gradient has norm below 20 in the child coordinates. Composing with the binary foot costs at most $2^{15}$ in physical coordinates. The distance is smooth on this gate transition when the child radius is large: the largest principal singular value is then separated from the remaining singular values. Both functions are constant off this transition and have their indicated zero or one extensions. Where the child is small, $s_w=0$, so only the coarse weight is used.

For all source-norm splits in this note use the larger exceptional coefficient set

$$
\Omega_*:=\{V_3\ge2^{-200}\bar\rho^2\}.
\tag{8}
$$

This enlarges the already specified exceptional set; it introduces no new physical multiplier. Outside (8), $\kappa_X<2^{-99}\bar\rho$. On the active protected region, $\ell\ge\eta\bar\rho/10>2^{-52}\bar\rho$. The exact binary block equation gives $\kappa_B\le\kappa_X+2$ for outer fast width below one, and the SU(2) principal-axis identity gives $\kappa_B^2\ge2\ell^2d_2^2$. At $\bar\rho\ge2^{800}$ these imply $d_2<2^{-45}$. Thus the good gate is exactly one there. Conversely the discarded branch and every inner fast-gate derivative on an active refinement have physical support in $\Omega_*$. Their mass and derivative columns are paid by the existing transverse estimate with $c_*=2^{-200}$. No characteristic function of $\Omega_*$ is inserted into a form-domain input.

The gate is a literal physical multiplier through the binary foot. Since $B$ is the slow coordinate of that foot, $\beta_2J_3^*u=J_3^*(\beta_2(B(X))u)$ exactly. Inside the coarse product space it also satisfies

$$
\beta_2T=T,\quad \xi_2T=0,\quad [\beta_2,P]=[\xi_2,P]=0,
\qquad [S_o,\beta_2]T=[S_o,\xi_2]T=0,
\tag{9}
$$

because the original inner vacuum is supported through $d_2=3/4$. The discarded branch in (7) is therefore not silently included in the inner retained coefficient.

On the good tube $|B|=(\ell^2+d_2^2)^{1/2}$. Replacing this norm by $\ell$ in $c_w,s_w$ produces a multiplier difference $a$ satisfying

$$
|a|\le8\ell^{-2},\qquad |D_{B,y}a|\le2^{10}\ell^{-2},\qquad
\|a\beta_2 f_o\|_{\mathcal V_o}\le2^{12}L^{-2}\|f_o\|_{\mathcal V_o}.
\tag{10}
$$

To check the first two constants, write $u=4\ell/(\eta\langle y\rangle)$ and $v=4\sqrt{\ell^2+d_2^2}/(\eta\langle y\rangle)$. On their transition, $0\le v-u\le3d_2^2/(2\ell^2)$, $|Du|\le6/\ell$, and $|D(v-u)|\le3d_2/\ell^2+3d_2^2/\ell^3$. The sine and cosine compositions have first and second derivative bounds 5 and 64. Their difference has gradient at most $606/\ell^2$. The charge product rule and $|D\beta_2|<20$ give the last bound. This is a full coarse graph estimate, not just a Hilbert placement estimate. Its current cost fits far below (3) after $L\ge2^{-56}R$.

## Complete inner extraction graph

Let $T=J_2\otimes I_y$, $P=TT^*$, $Q=1-P$, and retain

$$
S_o^2=H_2^{\rm phys}+T_y,\qquad S_f^2=T_x+T_y,
\qquad
\mathcal V_o:\|v\|^2+\|S_ov\|^2,
\quad
\mathcal V_f:\|v\|^2+\|S_fv\|^2.
\tag{11}
$$

No child, angular, or macro-momentum projection occurs. Write $B=QS_oT$, $U=T^*S_oQ$, and $\Delta=T^*S_oT-S_f$. The numerical input gives

$$
\|Bf\|\le145L^{-1}\|f\|_{\mathcal V_f},\quad
\|Ug\|\le210L^{-3/2}\|S_og\|,\quad
\|\Delta f\|\le3L^{-5/2}\|f\|_{\mathcal V_f}.
\tag{12}
$$

For $f=T^*v$, $g=Qv$, the identities $S_ff=T^*S_ov-\Delta f-Ug$ and $S_og=S_ov-TS_ff-T\Delta f-Bf$ imply

$$
\|S_ff\|\le\frac{17}{16}\|S_ov\|+\frac1{32}\|v\|,
\qquad
\boxed{\|T^*v\|_{\mathcal V_f}\le2\|v\|_{\mathcal V_o}.}
\tag{13}
$$

Indeed all three coefficients in (12) are at most $1/64$ at the active onset. If $a=\|S_ff\|$, $t=\|S_ov\|$, and $n=\|v\|$, the two identities give $(1-2/64-2/64^2)a\le(1+1/64)t+(1/64+2/64^2)n$, which implies (13). The proof starts on the compact physical core; it then proves the extraction's graph continuity and extends by closure. Combined with the binary graph coefficient four, the nested extraction has graph-square coefficient sixteen on the actual physical input.

## Actual complement and macro derivative

For an actual charge-sign coefficient, let $(S_o-q)f_o=F_o$, $q^2=E\le M$, and write $f_o=Tf_n+g$. On the padded minimal complementary domain,

$$
Dg=QF_o-Bf_n,\qquad D=QS_oQ-q,\qquad
g=G_\infty(QF_o-Bf_n).
\tag{14}
$$

The whole-macro inverse acts on the same minimal active domain and is extended by zero on its cokernel. Its established bounds are $\|G_\infty\|\le\sqrt{8/L}$, $\|S_oG_\infty\|\le2$, and $\|p_yG_\infty\|\le\sqrt8$. The actual compact $g$ belongs to this domain; (14) is the left-inverse identity on that vector. It is not an assertion that an arbitrary inverse output preserves macro support. The derivative/multiplier split of $B$ in the macro-derivative note gives

$$
\|p_yg\|
\le\sqrt8\,\|QF_o\|+584L^{-3/2}\|f_n\|_{\mathcal V_f}.
\tag{15}
$$

An ordinary $O(L^{-1})$ bound for $QF_o$ would not suffice here. Its actual placement is essential. Outside (8), the physical binary weight on the protected collar is one. The remaining outer ordinary multiplier is the radial annular factor $\beta_R(r)$, with $|\beta_R'|\le64/R$. The extra principal row from the binary graph calculation gives the literal identity

$$
J_3^*[Q_3,\beta_R]\psi_q
=c_y(d\beta_R)J_3^*\psi_q+E_R\psi_q,
\qquad \|E_R\psi_q\|\le320R^{-5/2}n_R.
\tag{16}
$$

The macro Clifford symbol commutes with $P$. The actual binary bulk note gives $\|B_o\|\le2^{39}R^{-5/2}n_R$ on this collar. On the enlarged inner pad, (13), the complete minimal inverse, and the total ordinary source bound $2^{43}L^{-1}n_R$ give

$$
\|f_n\|_{\mathcal V_f}\le4n_R,\qquad
\|g\|\le2^{46}L^{-3/2}n_R,
\qquad \|g\|_{\mathcal V_o}\le2^{46}L^{-1}n_R.
\tag{17}
$$

Exceptional and core additions are recorded below. The enlarged pad is part of $n_R$. Ordinary inner pads have commutator at most $32/L$; the ideal radial refinement switch has gradient at most $12/L$. Their symbols commute with $P$. Therefore the projected source in (15), after these pads, is bounded by $2^{54}L^{-5/2}n_R$. For example the leading outer ordinary term is at most $64R^{-1}\,2^{46}L^{-3/2}n_R$, not $64R^{-1}\|f_o\|$. At $L\ge2^{15}$, (15) gives $\|p_yg\|\le2^{42}L^{-3/2}n_R$. After the shared transition multiplier $\theta$ one may use

$$
\|\theta g\|\le2^{46}L^{-3/2}n_R,\qquad
\|p_y(\theta g)\|\le2^{43}L^{-3/2}n_R.
\tag{18}
$$

These are estimates for the actual complementary coefficient. The constructed correction $Z$ is not substituted for $g$.

## Whole projection current

On the exact protected plateau let $A_N=\tfrac12\{\nabla_yU_N,p_y\}$ and $D_N=i[S_o,A_N]$. The complete child commutes with $A_N$. Since $T$ is even and independent of $y$,

$$
[P,A_N]=[P,D_N]=0,
\qquad
\mathfrak C_N[\theta f_o]
=\mathfrak C_N[\theta f_n]+\mathfrak C_N[\theta g].
\tag{19}
$$

Use the actual plateau coefficients $\|\operatorname{Hess}U_N\|\le6|y|^2$ and $|\Delta_y^2U_N|\le588$. Equation (18) gives

$$
|\mathfrak C_N[\theta g]|
\le6(c+1)^2L^2\|p_y(\theta g)\|^2+147\|\theta g\|^2
\le\frac{2^{90}(c+1)^2}{L}n_R^2.
\tag{20}
$$

For the ideal scalar representatives $\theta=\theta(|x|,y)$, extended identically over the full inner vacuum support,

$$
L_\theta:=[S_o,\theta]T-T[S_f,\theta]=0.
\tag{21}
$$

The extra SU(2) principal coefficient annihilates radial covectors; unchanged macro symbols intertwine exactly. The physical representative differs by the explicitly paid term (10). An ordinary retained source $[S_f,\theta]f_n$ is still present even though (21) holds.

Let $r_f=\Delta f_n+Ug$. Equations (12) and (17) give $\|r_f\|\le2^{54}L^{-5/2}n_R$. With both charge columns present, the localized discrepancy is $\kappa_f=\theta r_f-L_\theta^*f_o=\theta r_f$, and its partner is $q\kappa_f$. Define the exact source current

$$
\mathfrak J(F,G;u,v)
=2\operatorname{Re}i\bigl(\langle G,A_Nu\rangle-\langle A_Nv,F\rangle\bigr)
+2\operatorname{Re}\langle F,D_Nu\rangle.
\tag{22}
$$

The complete complementary source identity is

$$
\mathfrak J_o(QF_{o,\theta},QG_{o,\theta};\theta g,q\theta g)
=\mathfrak C_N[\theta g]
-\mathfrak J_f(\kappa_f,q\kappa_f;\theta f_n,q\theta f_n).
\tag{23}
$$

In particular no false independent equation $(S_o-q)g=QF_o$ has been used. For a matched source pair the numerical dual norm gives

$$
|\mathfrak J(F,qF;u,qu)|
\le a\mathfrak C_N[u]
+\frac{4\cdot10^{18}(4M+1)}a\|\langle y\rangle^2F\|^2.
\tag{24}
$$

To include every inherited ordinary column, write each complete source as bulk plus ordinary and define $\mathfrak L$ using the entire ordinary part. Subtracting the two exact source identities gives

$$
\mathfrak L_o-\mathfrak L_n
=\mathfrak C_N[\theta g]-(\mathfrak B_o-\mathfrak B_n).
\tag{25}
$$

The two bulk coefficients are $B_o$ and $T^*B_o-r_f$. Their squared norm sum is below $2^{110}L^{-5}n_R^2$. Use (24) with $a=\nu/2$ and (19). Equations (20) and (25) give a coefficient at most $2^{174}(c+1)^4(4M+1)/(\nu L)$, which is at most the ordinary coefficient in (3). The same bound controls the complete complementary ordinary source current obtained by subtracting its bulk term from (23). This is a joint current estimate; an isolated Hamiltonian cutoff term is not estimated separately.

## Compact correction and state change

The dyadic extension is the actual $\mathcal L_q=T+\mathcal Z_q$, with its existing compact trims and cokernel construction. Its published constants, for $v=t_{\rm ref}f$, are

$$
\begin{aligned}
\|\langle y\rangle^2\mathcal D_qv\|^2
&\le3\cdot10^{79}L_*^{-1}\|v\|_{\mathcal V_f}^2,\\
|\mathfrak C_N[\mathcal Z_qv]|
&\le9\cdot10^{38}L_*^{-1}\|v\|_{\mathcal V_f}^2,\qquad
T^*\mathcal Z_q=0.
\end{aligned}
\tag{26}
$$

Here $L_*$ is the active onset of that dyadic sum. With $\|t_{\rm ref}f\|_{\mathcal V_f}^2\le3\|f\|_{\mathcal V_f}^2$, the matched defect current is bounded by $4\cdot10^{98}(4M+1)(\nu L_*)^{-1}\|f\|_{\mathcal V_f}^2$, and the state-current cost by $3\cdot10^{39}L_*^{-1}\|f\|_{\mathcal V_f}^2$. The exact macro-current orthogonality gives $\mathfrak C_N[(T+\mathcal Z_q)v]=\mathfrak C_N[v]+\mathfrak C_N[\mathcal Z_qv]$. Any remaining complementary cross term is bounded by polarization of the positive current, using (20) and (26).

The dyadic output has $|y|<(c+1/2)L_j$. On a protected outer collar its active scales satisfy $L_j\le5\eta R/4$, so this output radius is below $32R$. The inverse has not been assigned this support: it is the support of the actual final compact cutoff. These state and source costs are smaller than the displayed ordinary allowances after $L_*\ge2^{-56}R$ and (13).

## Actual nested and direct charge comparison

Use the original physical nested and direct maps, transported to the same Cartan Clifford space. The nested scalar row includes the good inner gate above. Its ordinary retained bulk is at most $2^{194}R^{-5/2}n_R$ under the padded scale comparison; using the larger bound $2^{300}R^{-5/2}n_R$ also covers the additional explicit physical cutoff factors below.

For the direct row the regular coefficient $C_\delta$ gives the exact actual-state bulk bound

$$
\|r_d\|
\le(C_\delta+3C_\delta^2)R^{-5/2}\|f_d\|_{\mathcal V_f}
+3C_\delta R^{-3/2}\|k\|.
\tag{27}
$$

The physical gradient of every ordinary common cutoff used here is at most $G/R$ with $G\le C_\delta^2$. Together with $\|f_d\|_{\mathcal V_f}\le2n_R$, this gives

$$
\|r_d\|\le2^{124}\delta^{-36}R^{-5/2}n_R
=2^{2068}R^{-5/2}n_R,
\tag{28}
$$

before adding the explicitly retained $3C_\delta R^{-3/2}k_{\rm extra}$ term. Equation (27) follows by the same actual range-inverse identity as (14); it is not the defect of a trial vacuum state.

Here is a concrete ordinary cutoff allowance. Take at most eight base factors, using the explicit profile in (6), outer radial pad widths at least $R/64$, active radial widths at least $\delta R/16$, the protected switch, and the actual base shape factors of the physical cover. The product obeys

$$
|D\vartheta|\le2^{64}/R,\qquad
\|D^2\vartheta\|\le2^{128}/R^2.
\tag{29}
$$

For an active radial factor its bounds are $48\delta^{-1}/R$ and $2^{12}\delta^{-2}/R^2$. The protected switch is smaller. The product rule for eight factors gives (29). The direct foot has first derivative at most two, so its physical gradient is far below $C_\delta^2/R$. The actual normalized physical weights keep their first-jet agreement and quadratic normal-placement remainder from the physical-cover note; they are not commuted through a fast projection.

The original overlap estimate has Hilbert constant $2^{150}\delta^{-30}=2^{1770}$. With (29), its two individual symbol estimates give, for the original physical source columns of two matched rows,

$$
\|f_n-f_d\|\le2^{1773}R^{-3/2}n_R,
\qquad
\|N_n-N_d\|\le2^{1912}R^{-5/2}n_R,
\tag{30}
$$

on the ordinary part. The second estimate can be checked before any signed sum: subtract each physical symbol from the common symbol $c_s(D\vartheta)$, then apply that common symbol to the Hilbert difference. The first error has coefficient $2^{140}\delta^{-24}(G_1+G_2)$; the second has coefficient $G_1\,2^{150}\delta^{-30}$. With $G_1=2^{64}$, $G_2=2^{128}$, both are below (30), even after the eight factors and the actual physical placement remainders are included. The undifferentiated placement coefficient is at most $2^{140}\delta^{-24}G_1R^{-3}$ and likewise fits the first estimate. Thus (30) is not inferred merely from the signed assembled source sum.

For $e=f_n-f_d$, the two actual charge equations give

$$
S_fe=q e+(N_n-N_d)-(r_n-r_d).
\tag{31}
$$

Equations (28)–(31), and $R\ge2^{708}$, prove the ordinary part of (4): the residual coefficient $2^{2071}R^{-5/2}$ is bounded by $2^{1363}R^{-3/2}$. For an exceptional or core input column no graph norm of that column is assumed. Its two extraction contractions cost at most twice its Hilbert norm; its retained feedback is estimated by (27) and its binary and SU(2) analogues. At the stated onset these give the extra $2^{10}K_R$ in (4). This is the actual-state graph improvement. No derivative of a translated unknown state, or of an unknown source, is taken.

## Whole fine-form current

The actual quintic degree-four potential has $\|D^2U_N\|\le45\rho_c^2$. The [fourth-derivative table](quintic-floor-incompatible-tree-bound.md), equation (17), gives $\|D^4U_N\|/h\le2900/t^2$ on the untrimmed part and $10000+805000B$ on the flat start, where $B=10^{-6}$. Since $t\ge\eta$ on the former and $\eta^{-2}<2^{98}$, it follows that

$$
\|D^4U_N\|<2^{110},\qquad
|\Delta^2U_N|<2^{119}.
\tag{32}
$$

The isotropic exterior and exact plateau have smaller fourth derivatives. These bounds are uniform in the bounded-current parameter $N$. With $\rho_c\le6R$ and $\|\nabla e\|^2\le2\|e\|_{\mathcal V_f}^2$, the full fine form therefore obeys

$$
0\le\mathfrak C_N[e]
\le2^{123}R^2\|e\|_{\mathcal V_f}^2.
\tag{33}
$$

Its positivity is the complete three-tree current identity, not positivity of the separate scalar fourth-derivative term. Polarization of this positive form gives

$$
|\mathfrak C_N[f_n]-\mathfrak C_N[f_d]|
\le a\mathfrak C_N[f_d]+(1+a^{-1})\mathfrak C_N[e].
\tag{34}
$$

This avoids estimating an unabsorbed cross term of size $R^{1/2}n_R^2$. The ordinary part of (4), inserted in (33), costs at most $2^{3675}(1+M)R^{-1}n_R^2$ before the harmless Young factor.

For complete ordinary currents, subtract the exact two-source identities once more:

$$
\mathfrak L_n-\mathfrak L_d
=\mathfrak C_N[f_n]-\mathfrak C_N[f_d]
-(\mathfrak B_n-\mathfrak B_d).
\tag{35}
$$

Both bulk terms are bounded by (24), now with the complete center radius. Their ordinary norm coefficients are below $2^{2069}R^{-5/2}n_R$, and $\langle\rho_c\rangle^4<(7R)^4<2^{12}R^4$. Use (34) with $a=\nu/4$, and (24) with $a=\nu/8$ for each bulk current; the elementary bound $\mathfrak C_N[f_n]\le2\mathfrak C_N[f_d]+2\mathfrak C_N[e]$ controls the first bulk's energy. The resulting coefficient is below $2^{4220}(4M+1)/(\nu R)$. This proves the ordinary part of (5).

## Exceptional and core transfer

The precise maps of an extra physical source column $k$ are the contraction $J^*k$, the retained feedback $\vartheta U GQk$, and the complementary state $\vartheta GQk$. Choose the smooth output multiplier $\vartheta$ to be one on the original padded $g$ and $Ug$ supports, supported in the padded outer annulus with center radius at most $32R$, and $|D\vartheta|\le64/R$. Then

$$
Ug=\vartheta UG(-Bf+Qk),\qquad
p_y(\vartheta GQk)
=\vartheta p_yGQk+(p_y\vartheta)GQk,
\tag{36}
$$

and, for the active complementary charge,

$$
(C-q)\vartheta GQk
=\vartheta(1-\Pi)Qk+[C,\vartheta]GQk.
\tag{37}
$$

The maximal-domain cokernel $\Pi$ is retained. The commutator in (37) is a literal term. A macro Dirichlet inverse is not substituted for the translation-invariant inverse used in (15). The output multiplier makes the weights of each separately split source response legitimate without claiming support preservation by $G$.

For the actual inner complementary state, the extra Hilbert and macro-derivative bounds are at most $12L^{-1/2}K_R$ and $16K_R$, respectively, after the finite padded columns and the derivative of $\vartheta$ are included. The inner retained feedback is bounded by $2^{12}L^{-3/2}K_R$. The binary feedback has coefficient $2^{16}R^{-3/2}$, and the regular feedback has coefficient $3C_\delta R^{-3/2}$. These follow from $\|G_2\|\le\sqrt{8/L}$, $\|S_oG_2\|\le2$, $\|p_yG_2\|\le\sqrt8$, and the displayed $U$ coefficients; the larger rounded numbers allow all fixed pads.

Consequently (20) gains at most a numerical multiple of $R^2K_R^2$. Equations (4) and (33) gain the same type of term. For a feedback source in (24), the largest coefficient is bounded by

$$
(32R)^4(3C_\delta R^{-3/2})^2K_R^2
\le2^{1400}R^2K_R^2,
\tag{38}
$$

using $C_\delta=2^{688}$ and $R\ge1$. The analogous inner coefficient uses $L^{-3}\le2^{168}R^{-3}$ and is smaller. The dual coefficient, both partner columns, the output commutator, the compact correction, and the finitely many gate-placement terms fit the deliberately much larger common allowance

$$
\boxed{
\text{extra whole-current cost}
\le\nu\mathfrak C_{\rm main}
+\frac{2^{4300}(4M+1)}\nu R_{\rm outer}^2 K_R^2.
}
\tag{39}
$$

The radius in (39) is the outer annulus scale, not the active inner scale $L$. Original outputs have complete center radius at most $6R_{\rm outer}$; the compact multiplier and correction use $32R_{\rm outer}$. If a later assembly uses only the weaker comparison “output radius at most $2^{60}$ times its local scale,” adding 120 to the power in (39) is sufficient. On a physical core packet, $K_R$ is supported at the original physical cutoff input, even though the inverse response need not be. On the exceptional packet it is supported in (8). The physical fourth-tail theorem with $c_*=2^{-200}$ therefore pays the latter term. The core term is paid by the separate local physical graph and core-column packet.

## Scope and finite sum

The source maps present in this calculation are the two physical extraction contractions, the binary and regular retained feedbacks, the single inner retained feedback and complementary state, the shared radial-symbol remainder, the common-cut placement remainder, and the compact dyadic defect and state correction. The three binary incidences, two charge columns, two outer dyadic overlaps, fixed padded neighbors, and inner dyadic overlaps form a finite list; a bound of $2^{20}$ for its scalar multiplicity is sufficient. Charge words are summed by their exact orbit identity, not by multiplying each coefficient by an additional orbit count.

The whole projection current, the actual nested/direct graph difference, the complete fine-form polarization, and the extra source responses are now numerical. The original complete SU(2) operator and every macro momentum remain in the proof. The current estimate applies to the stated physical packets and does not assert a small graph norm for an arbitrary coordinate pullback. Final choices of the global exterior onset, core radius, absorption fractions, and capture coefficient belong to the remaining numerical assembly.
