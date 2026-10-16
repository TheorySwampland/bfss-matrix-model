# Closing the inherited current by a total-radius input weight

## Result and scope

The full inherited connection can be made arbitrarily cheap in the combined old and new free current. The needed physical test places the total-radius weight before the auxiliary internal analysis. This placement lets the inherited total Euler current return to the original physical column, where it is uniformly bounded. The remaining stopped part is small by the terminal geometry of the complete forest from the preceding batch.

Changing the weight produces an additional source. Its principal current has a favorable sign: it is a negative radial kinetic square, plus a stopped cross term that the same terminal geometry makes small. Thus the weight change is proved inside the point-origin current identity; it is not a comparison inferred from unweighted graph closeness.

For every fixed sufficiently small $\varepsilon,\delta>0$, use the complete internal forest $G=G_{\varepsilon,\delta}$ of [the preceding batch](stopped-tail-current-closure.md). With the notation below, its actual coefficient satisfies

$$
\boxed{
\begin{aligned}
\limsup_{L\to\infty}|j_{b,K,A_F,L}|&\le C\varepsilon,\\
\limsup_{L\to\infty}
\left(\nu\|\nabla_F\rho_L\|^2
+\nu\|\sqrt{a_L(\Omega')}A_F\rho_L\|^2\right)
&\le C(\varepsilon+\delta).
\end{aligned}
}
\tag{1}
$$

Here $F$ in the subscripts $\nabla_F,A_F$ means all free directions, both old and newly released; the physical analysis map remains denoted by $F$ without a subscript. The constant in (1) is independent of $\varepsilon,\delta$. Terms tending to zero at fixed parameters may have parameter-dependent constants. A diagonal choice therefore gives actual complete-forest packets with vanishing total free energy. Their canonical charge residuals then imply concentration of the remaining stopped energy at $q^2$.

This closes the inherited current for the new admissible physical test. It does not assert that the unchanged old-free-radius weighted commutator in equations (37)--(39) of the preceding note separately tends to zero. Every inherited kernel, including $HB_0H^*$, is retained. No initial inherited connection is set to zero.

This is a sixty-eighth-batch forward derivation, pending independent review. The exact entry was reread in full. The accepted inputs are the [complete stopped forest and new-connection bound](stopped-tail-current-closure.md), [total radial Euler estimate](stopped-free-clifford-transport.md), [actual compatible current](stopped-compatible-escape-current.md), [old free-current bridge](stopped-two-scale-current.md), and [new free physical test](stopped-new-free-current.md). This note proves the additional inherited and weight-source bridges. It does not independently re-audit those inputs or resolve the finite-mass accumulation question.

## Actual point column and the input weight

Retain the full physical column and all sixteen equations:

$$
\begin{aligned}
\eta&=F\Psi,\qquad Q_\alpha\Psi=q\Psi\Gamma_\alpha,\qquad q>0,\\
(T_\alpha+B_\alpha)\eta&=q\eta\Gamma_\alpha+e_\alpha,\qquad
T_\alpha=S_\alpha+D_{z,\alpha},\\
B_\alpha&=B_{{\rm aux},\alpha}+HB_{0,\alpha}H^*.
\end{aligned}
\tag{2}
$$

The inner product is linear in its second argument and includes the finite right multiplet. Put $M=\|\Psi\|$. The coordinates $y$ are the input stopped internal coordinates, and $z$ the old free coordinates. Write

$$
\begin{aligned}
r&=(R_0^2+|y|^2)^{1/2},\qquad
\Omega=(R^2+|y|^2+|z|^2)^{1/2},\\
h_L(t)&=\frac{Lt}{L+t},\qquad
W=\sqrt{h_L(\Omega)},\\
X_L&=\|W\eta\|^2\longrightarrow\infty,\qquad
\xi_L=\frac{W\eta}{\sqrt{X_L}}.
\end{aligned}
\tag{3}
$$

The old support cone compares $\Omega$ and the old free radius on $\eta$. Consequently (3) is comparable with the preceding batch's normalization, and its assumed internal escape persists:
$\|\mathbf1_{\{r\le J\}}\xi_L\|\to0$ for every fixed $J$.

Use the actual full source, with its order unchanged:

$$
\begin{aligned}
b_{\alpha,L}&=WB_\alpha W^{-1}\xi_L
             =\frac{WB_\alpha\eta}{\sqrt{X_L}},\\
e^W_{\alpha,L}&=\frac{We_\alpha}{\sqrt{X_L}},\\
g_{\alpha,L}&=[T_\alpha,W]W^{-1}\xi_L
             =-i\,a_L(\Omega)C_\alpha\xi_L,\\
C_\alpha&=c_\alpha(y,z),\qquad
a_L(t)=\frac{h_L'(t)}{2h_L(t)t}
       =\frac{L}{2t^2(L+t)}\ge0,\\
\Delta_{\alpha,L}&:=(T_\alpha-q\Gamma_\alpha^R)\xi_L
                  =e^W_{\alpha,L}-b_{\alpha,L}+g_{\alpha,L}.
\end{aligned}
\tag{4}
$$

The accepted total-radius bounds for $B,e$ give

$$
\begin{gathered}
\|\Omega b_L\|_{\rm rms}\le C,\qquad
\|b_L\|_{\rm rms}\le CM/\sqrt{X_L}\longrightarrow0,\\
\|\Omega e^W_L\|_{\rm rms}\le CM/\sqrt{X_L}\longrightarrow0,\qquad
\|\Omega g_L\|_{\rm rms}\le C,\\
\boxed{
\|\Omega\Delta_L\|_{\rm rms}\le C,
\qquad
\|\Omega^{1/2}\Delta_L\|_{\rm rms}
\le CM/\sqrt{X_L}\longrightarrow0 .}
\end{gathered}
\tag{5}
$$

For the last estimate, use $\Omega^{1/2}W\le\Omega$ in the $B\eta$ term and $|\Omega^{1/2}\nabla W|\le C$ in the commutator term. The first estimate uses the accepted bounded conjugation $\Omega WB_\alpha W^{-1}$. None of these statements makes $WB_\alpha W^{-1}$ Hermitian.

## The internal energy filter in a growing current

Fix $0\le f=f(H_s)\le1$, smooth and compactly supported, equal to one on $[0,E]$ for some $E>q^2$. The point-origin estimate (5) improves the usual unweighted off-band approximation. If
$v_L=(1-f^2)\xi_L$, then

$$
\boxed{
\|\Omega^{1/2}v_L\|
+\|\Omega^{1/2}T_\alpha v_L\|\longrightarrow0,
\qquad
\|\nabla_yv_L\|+\|\nabla_zv_L\|\longrightarrow0 .}
\tag{6}
$$

To prove the first assertion, choose a smooth total-energy cutoff $\chi(T_\alpha^2)$ supported strictly below $E$ and equal to one near $[0,q^2]$. The relation $H_s\le T_\alpha^2$ gives $(1-f^2)\chi(T_\alpha^2)=0$. On each right eigenspace $\Gamma_\alpha=\gamma$, use the smooth reduced inverse

$$
R_{\alpha,\gamma}
=\frac{1-\chi(T_\alpha^2)}{T_\alpha-q\gamma},\qquad
v_L=(1-f^2)R_{\alpha,\gamma}\Delta_{\alpha,L}.
\tag{7}
$$

Both $R_{\alpha,\gamma}$ and $T_\alpha R_{\alpha,\gamma}$ have bounded fixed radial conjugations. This is the usual finite-propagation smooth charge calculus; the denominator is separated from zero and its remaining symbol has order minus one. The internal smooth filter has the same fixed total-radius conjugations, uniformly in the old free spectator. Apply (5).

The canonical BFSS form then gives

$$
\nu\bigl(\|\nabla_yv_L\|^2+\|\nabla_zv_L\|^2\bigr)
\le\|T_\alpha v_L\|^2+C_N\|r^{1/2}v_L\|^2\longrightarrow0.
\tag{8}
$$

The quartic potential is nonnegative and the fermionic potential is bounded in magnitude by $C_Nr$. Radial truncation and form closure justify (8). No derivative of the point source is used. The same argument applies to $1-f$ and every fixed off-band filter used below.

In particular $\Omega^{-1}A_{\rm int}(1-f^2)\xi_L\to0$, where $A_{\rm int}$ is total input internal Euler. This is the extra estimate needed for a growing-current comparison.

## The complete output and its admitted bound

Use $G=G_{\varepsilon,\delta}$ from the preceding batch, and set

$$
\begin{aligned}
K&=Gf,\qquad D=I-G^*G,\qquad
D_K=I-K^*K=(1-f^2)+fDf,\qquad \rho_L=K\xi_L,\\
T'_\alpha&=S'_\alpha+D_{u,\alpha}+D_{z,\alpha},\qquad
E_{G,\alpha}=(T'_\alpha+U_\alpha)G-GT_\alpha,\\
A_F&=A_z+A_u,\qquad A'_{\rm int}=A_u+A_s,\qquad
A'_{\rm tot}=A_F+A_s,\\
\Omega'&=(R^2+|s|^2+|u|^2+|z|^2)^{1/2}.
\end{aligned}
\tag{9}
$$

The coordinate radii include the harmless fixed floor conventions. The maps are independent of $z$ and transport its Clifford grading exactly. In particular they commute with $A_z$ and its derivatives. Every history, original gate, scalar copy, fast section and mixed connection kernel remains.

The preceding batch applies to the present $\xi_L$: its proof uses internal escape, the fixed input energy band and the canonical Weyl property, all supplied by (3)--(6). We use its conclusions without re-proving the new-connection estimate:

$$
\begin{gathered}
\|\rho_L\|\to1,\qquad
\|(T'_\alpha-q\Gamma_\alpha^R)\rho_L\|\to0,\\
Df\in\mathcal R_{3/2}^{(r)},\qquad
E_{G,\alpha}f\in\mathcal R_{3/2}^{(r)},\qquad
U_\alpha Gf\in\mathcal R_1^{(r)},\\
\limsup_L\|r_s^{-1}A_s\rho_L\|\le C_{N,f},\qquad
\limsup_L|j_{U,u,L}|\le C_{N,q,f}(\varepsilon+\delta),\\
j_{U,u,L}=-2q\,\operatorname{av}_\alpha
\operatorname{Im}\langle U_\alpha\rho_L\Gamma_\alpha,A_u\rho_L\rangle .
\end{gathered}
\tag{10}
$$

The uniform constant in the stopped test bound is supplied by the separated output energy window proved there. Canonical graph closeness alone is not being used to bound a stopped ordinary gradient.

The raw terminal geometry also gives, with the actual level-by-level weighted analysis norm,

$$
\begin{aligned}
\|r_sGv\|&\le C_N\varepsilon\|rv\|+C_NR_0\|v\|,\\
r_s&\le C_N\varepsilon r_{\rm out}+C_NR_0
\quad\text{on every output kernel support}.
\end{aligned}
\tag{11}
$$

The second assertion follows from the initial recorded radius and the bounded total removed fast norm; bounded terminal cores are included in its last term. The estimate applies after any input filter because it is a statement about the raw output kernel. No filtered input support is assumed.

Together with (10), (11) implies

$$
\boxed{\limsup_L\|\Omega'^{-1}A_s\rho_L\|\le C_{N,f}\varepsilon.}
\tag{12}
$$

For precision, restrict first to $\Omega'>J$, where $r_s/\Omega'\le C_N\varepsilon+C_NR_0/J$. On each fixed total-radius ball the output norm and ordinary local derivatives tend to zero: use escape, the canonical Weyl equation, and local ellipticity with bounded potential. The derivative of a function is supported in its closed support, so (11) also applies to $A_s\rho_L$. Take $L\to\infty$, then $J\to\infty$. No stopped-tail tightness is invoked.

## The original total Euler connection current

The total-radius Euler estimate of the sixty-second batch implies a useful direct form:

$$
\boxed{
\left|
-2q\operatorname{av}_\alpha\operatorname{Im}
\langle B_\alpha\eta\Gamma_\alpha,A_{h,\rm tot}\eta\rangle
\right|\le CM^2,
\qquad
A_{h,\rm tot}=WA_{\rm tot}W=\tfrac12\{h_L(\Omega),A_{\rm tot}\}.
}
\tag{13}
$$

Here is the short extension from its displayed range estimate to (13). Use the original compatible contraction $\Pi=Fa(H_{\rm phys})^2F^*$ and $N_0=I-\Pi$. Its accepted bounds are

$$
\|\Omega^{5/2}\Pi B_\alpha\eta\|
+\|\Omega^{3/2}N_0\eta\|
+\|\Omega^{3/2}T_\alpha N_0\eta\|\le CM,
\quad
\|\Omega^{-1}[A_{h,\rm tot},\Pi]\eta\|\le CM.
\tag{14}
$$

The physical radial estimate gives $\|\Omega^{-1}A_{\rm tot}\eta\|\le CM$. Apply the BFSS kinetic form to $\Omega N_0\eta$. Equation (14) supplies its charge norm and the needed fermionic term $\|\Omega^{3/2}N_0\eta\|$, and hence $\|\Omega\nabla N_0\eta\|\le CM$. Now expand exactly

$$
\begin{aligned}
\langle B_\alpha\eta\Gamma_\alpha,A_{h,\rm tot}\eta\rangle
={}&\langle\Pi B_\alpha\eta\Gamma_\alpha,A_{h,\rm tot}\eta\rangle\\
&+\langle B_\alpha\eta\Gamma_\alpha,A_{h,\rm tot}N_0\eta\rangle\\
&+\langle B_\alpha\eta\Gamma_\alpha,[A_{h,\rm tot},\Pi]\eta\rangle .
\end{aligned}
\tag{15}
$$

The three terms are bounded respectively by the strong first term in (14), the weighted ordinary gradient just obtained, and the last bound in (14), paired with $\Omega B_\alpha\eta$. This proves (13) uniformly in $L$. It retains the complete inherited connection in every slot.

## Transport of the full inherited Euler current

For a tuple of sources $c_L$ define

$$
j_{c,K,A,L}=-2q\operatorname{av}_\alpha
\operatorname{Im}\langle Kc_{\alpha,L}\Gamma_\alpha,A\rho_L\rangle.
\tag{16}
$$

For the old free direction there is a general bridge whenever $\|\Omega c_L\|_{\rm rms}$ is bounded:

$$
j_{c,K,A_z,L}
=-2q\operatorname{av}_\alpha\operatorname{Im}
\langle c_{\alpha,L}\Gamma_\alpha,A_z\xi_L\rangle+o(1).
\tag{17}
$$

Indeed internality gives $K^*A_zK=(I-D_K)A_z$. The actual Weyl equation and internal escape imply that $\nabla_z\xi_L$ escapes every fixed internal ball, as in the old free-current bridge. The $Df$ module and the off-band free graph estimate then give

$$
\|D_K\xi_L\|+\|D_K\nabla_z\xi_L\|\longrightarrow0,
\qquad
\|\Omega^{-1}D_KA_z\xi_L\|\longrightarrow0.
\tag{18}
$$

This proves (17) without any internal derivative of the discard. It also gives
$\|\nabla_z\rho_L\|^2-\|\nabla_z\xi_L\|^2\to0$.

For the internal Euler current of the inherited source, use the actual bounded defect
$X_A=A'_{\rm int}G-GA_{\rm int}$ and $r^{-1}A_{\rm int}f$ bounded. With $b=b_{\alpha,L}$, the exact pairing is

$$
\begin{aligned}
\langle Kb,A'_{\rm int}K\xi_L\rangle
={}&\langle b,fA_{\rm int}f\xi_L\rangle
-\langle Dfb,A_{\rm int}f\xi_L\rangle\\
&+\langle Kb,X_Af\xi_L\rangle .
\end{aligned}
\tag{19}
$$

The discard is moved to the source side. Its contribution is bounded by
$\|rDfb\|\|r^{-1}A_{\rm int}f\xi_L\|\le C_{\varepsilon,\delta}\|b\|\to0$.
The last term also tends to zero. Boundedness of $[A_{\rm int},f]$, followed by (6) paired with $\Omega b$, replaces $fA_{\rm int}f\xi_L$ by $A_{\rm int}\xi_L$ at a cost $o(1)$. Thus (17), (19) and (13) give

$$
\boxed{
j_{b,K,A'_{\rm tot},L}
=-2q\operatorname{av}_\alpha\operatorname{Im}
\langle b_{\alpha,L}\Gamma_\alpha,A_{\rm tot}\xi_L\rangle+o(1)
=O(M^2/X_L)+o(1)\longrightarrow0 .}
\tag{20}
$$

The last equality is exact before estimation because
$\langle b\Gamma,A_{\rm tot}\xi_L\rangle
=X_L^{-1}\langle B\eta\Gamma,WA_{\rm tot}W\eta\rangle$.

For the remaining stopped part, apply (11) to $v=fb_{\alpha,L}$. Fixed radial bounds for $f$ and (5) imply

$$
\limsup_L\|r_sKb_L\|_{\rm rms}\le C\varepsilon.
\tag{21}
$$

The term $C_NR_0\|fb_L\|$ tends to zero. Pair (21) with the parameter-uniform stopped Euler bound in (10). Since $A_F=A'_{\rm tot}-A_s$, this proves the first line of (1):

$$
\boxed{\limsup_L|j_{b,K,A_F,L}|\le C\varepsilon.}
\tag{22}
$$

All mixed inherited kernels remain inside $b_L=WBW^{-1}\xi_L$. This argument never applies a Hermitian-current formula to that conjugated operator.

## Transport of the radial weight source

Let $C'_\alpha=c_\alpha(s,u,z)$ and define $v_L(x')=a_L(\Omega')x'$. The actual source transport is

$$
\boxed{
Kg_{\alpha,L}=-i\,c_\alpha(v_L)\rho_L+\epsilon_{\alpha,L},
\qquad \|\Omega'\epsilon_L\|_{\rm rms}\longrightarrow0 .}
\tag{23}
$$

Only a norm estimate for the total-coordinate Clifford defect is needed. In the notation of fixed total-radius conjugations,

$$
Z_{C,\alpha}:=C'_\alpha K-KC_\alpha\in\mathcal R_0^{(\Omega)},
\qquad
Ka_L(\Omega)-a_L(\Omega')K\in\mathcal R_3^{(\Omega)}.
\tag{24}
$$

For the first assertion, each raw extraction intertwines retained slow Clifford multiplication. Its omitted fast-position row is bounded by the original fast gate, or by the Gaussian first moment. Scalar columns commute with the total coordinate Clifford multiplier. The finite-level contraction proof and fixed radial weights therefore give a bounded raw defect. The remaining term is $G[C_\alpha,f]$, bounded with fixed radial conjugations by the radial Ward/smooth-filter argument of the sixty-second batch, applied internally; the old $z$ multiplier commutes with $f$. The same resolvent-form proof supplies those fixed conjugations: conjugating the charge by $\Omega^p$ inserts the bounded multiplier $[S_\alpha,\Omega^p]\Omega^{-p}$, while the potential commutes with $\Omega^p$, so the weak potential form estimate and the filtered resolvent sandwiches keep their stated bounds. No charge graph of the fast-position defect is claimed.

For the second assertion, all derivatives of $a_L(t)$ obey $|\partial_t^j a_L(t)|\le C_jt^{-2-j}$ uniformly in $L$. The raw extraction changes $\Omega^2$ by bounded removed fast norm, so its scalar difference has order four. The filter commutator has order three by finite propagation and $[S_\alpha,a_L]=-ic_\alpha(da_L)$. These estimates include the ordered fixed radial weights. Consequently

$$
Ka_L(\Omega)C_\alpha-a_L(\Omega')C'_\alpha K
=(Ka_L-a_L'K)C_\alpha-a_L'Z_{C,\alpha}
\in\mathcal R_2^{(\Omega)},
\tag{25}
$$

uniformly in $L$. Total-radius escape leaves one decaying power after multiplication by $\Omega'$, proving (23). Constants may depend on the fixed forest parameters.

## The sign of the weight-source current

Write $c(v)=c_\alpha(v_L)$ and let
$A_v=\tfrac12\{a_L(\Omega'),A'_{\rm tot}\}$ be the symmetric dilation for the radial vector field $v_L$. The total BFSS radial Ward identity is exact:

$$
\{T'_\alpha,c(v)\}=2\nu A_v,
\qquad
A_v=a_L(\Omega')(A_F+A_s)
-\frac i2\operatorname{Eul}(a_L(\Omega')).
\tag{26}
$$

The vector field is a gradient, and the total radial potential cancellation includes the remaining stopped factor. The canonical residual of $\rho_L$ tends to zero. Thus (23) and the bound $\|\Omega'^{-1}A_F\rho_L\|\le C$ reduce the weight-source current to

$$
j_{g,K,A_F,L}
=-2\operatorname{av}_\alpha\operatorname{Re}
\langle c(v)T'_\alpha\rho_L,A_F\rho_L\rangle+o(1).
\tag{27}
$$

For clarity, the sign follows directly from the second-slot-linear convention:
$\operatorname{Im}\langle-i c(v)\rho\Gamma,A_F\rho\rangle
=\operatorname{Re}\langle c(v)\rho\Gamma,A_F\rho\rangle$.

Apply (26), move the self-adjoint $T'_\alpha$ once, and use $[T'_\alpha,A_F]=-iD_{F,\alpha}$. The exact real-part identity is

$$
\begin{aligned}
2\operatorname{Re}\langle c(v)T'_\alpha\rho,A_F\rho\rangle
={}&2\nu\operatorname{Re}\langle A_v\rho,A_F\rho\rangle\\
&-\operatorname{Re}\langle[A_F,c(v)]\rho,T'_\alpha\rho\rangle
-\operatorname{Re}\langle c(v)\rho,[T'_\alpha,A_F]\rho\rangle .
\end{aligned}
\tag{28}
$$

The last two terms tend to zero: their multiplier coefficients have size $C/\Omega'$, and both canonical and free charge graphs are bounded. The zero-order term $\operatorname{Eul}(a_L)$ in (26) likewise costs $o(1)$ when paired with $A_F\rho_L$. Therefore

$$
\begin{aligned}
j_{g,K,A_F,L}
={}&-2\nu\|\sqrt{a_L(\Omega')}A_F\rho_L\|^2\\
&-2\nu\operatorname{Re}
\langle\sqrt{a_L(\Omega')}A_s\rho_L,
       \sqrt{a_L(\Omega')}A_F\rho_L\rangle+o(1),\\
\limsup_L\left(j_{g,K,A_F,L}
+\nu\|\sqrt{a_L(\Omega')}A_F\rho_L\|^2\right)
&\le C\varepsilon^2.
\end{aligned}
\tag{29}
$$

The last line uses $\sqrt{a_L(\Omega')}\le C/\Omega'$, (12), and Cauchy--Schwarz. These are weighted form identities, first with outer cutoffs; their removal uses the displayed radial derivative bounds. They require neither a global ordinary stopped-gradient bound on $\rho_L$ nor a derivative of the source.

## The actual physical test and free kinetic conclusion

Use the sum of the original old-free test and the refined new-free test. At fixed $L,\varepsilon,\delta$, start with bounded symmetric outer-cutoff versions of

$$
\boxed{
\mathcal A_L
=b_{\rm ph}F^*W\left(A_z+K^*A_uK\right)WFb_{\rm ph},
\qquad b_{\rm ph}\Psi=\Psi .}
\tag{30}
$$

The filter $f$ gives the required internal graph for the refined coefficient; physical energy filtering supplies the old free graph. Thus the cutoff tests are bounded and symmetric. The original point equation is used on these actual physical tests. The weight lies before $K$, and is not commuted through $B$ or a mixed return.

The two exact normalized forced equations are (4) and

$$
(T'_\alpha+U_\alpha)\rho_L
=q\rho_L\Gamma_\alpha
+E_{G,\alpha}f\xi_L+Ke^W_{\alpha,L}
-Kb_{\alpha,L}+Kg_{\alpha,L}.
\tag{31}
$$

Test (4) with $A_z$ and (31) with $A_u$, then add. Equation (17) applies to both $b_L$ and $g_L$, by (5), so the old input source currents become their old output currents at a cost $o(1)$. The old kinetic form also passes to $\rho_L$ by (18).

The point-source current vanishes because $\Omega e^W_L\to0$ and $K$ has fixed total-radius weights. The refinement error is paired only with the new direction:
$\|rE_{G,\alpha}f\xi_L\|\to0$ and $\|r^{-1}A_u\rho_L\|\le C$.
No total-radius estimate is imposed on this internal refinement error. The new connection current is exactly the admitted $j_{U,u,L}$ of (10). Its old-free current would be zero by internality and Hermiticity, but no old-free refinement source is needed in (30).

Finally $i[T_\alpha,A_z]=D_{z,\alpha}$ and $i[T'_\alpha,A_u]=D_{u,\alpha}$. The two canonical residuals tend to zero, and the stopped/free anticommutation gives

$$
q\operatorname{av}_\alpha\operatorname{Re}
\left(\langle\xi_L\Gamma_\alpha,D_{z,\alpha}\xi_L\rangle
+\langle\rho_L\Gamma_\alpha,D_{u,\alpha}\rho_L\rangle\right)
=\nu\|\nabla_F\rho_L\|^2+o(1).
\tag{32}
$$

The full current identity is consequently

$$
\boxed{
\nu\|\nabla_F\rho_L\|^2
+j_{b,K,A_F,L}+j_{U,u,L}
=j_{g,K,A_F,L}+o_{\varepsilon,\delta}(1).}
\tag{33}
$$

Equations (10), (22), and (29) prove the second line of (1). This argument avoids a charge-graph estimate for the copied discard and avoids assigning total-radius decay to $E_G$. Both were unnecessary stronger demands.

For the inherited term, (30) is also a genuine Hermitian commutator test on the original canonical coefficient: the source pairing is the current of $B_\alpha$ against the symmetric operator $W(A_z+K^*A_uK)W$. Thus the use of $WBW^{-1}$ in (4) is merely an exact source representation; no false Hermiticity or suppressed weight commutator enters the proof.

## Limit order and retained source

Fix the complete forest parameters, filters and proof necks first. Remove the outer physical-test cutoffs at fixed $L$ using the weighted pairings above. Then take $L\to\infty$. Finally choose $\varepsilon_n,\delta_n\to0$ and $L_n$ large enough to control every fixed-parameter error. The resulting actual packets satisfy

$$
\|\rho_{L_n}\|\to1,\qquad
\|D_{F,\alpha}\rho_{L_n}\|\to0,\qquad
\|(S'_\alpha-q\Gamma_\alpha^R)\rho_{L_n}\|\to0,
\qquad
\|(\sqrt{H'_s}-q)\rho_{L_n}\|\to0.
\tag{34}
$$

The last implication is the joint spectral inequality
$\bigl||s|-q\bigr|\le|s-q\gamma|$ for $\gamma=\pm1$.
It concerns the entire complete output. No fully free terminal row is selected from its coupled connection.

The original unfiltered physical composition remains exactly

$$
F'=GF,\qquad B'_\alpha=U_\alpha+GB_\alpha G^*,\qquad
e'_\alpha=E_{G,\alpha}\eta+Ge_\alpha-GB_\alpha(I-G^*G)\eta.
\tag{35}
$$

The full original compatibility source
$M_I^{1/2}P(s-B_0\chi)+[T_I,M_I^{1/2}]P\chi$
still contains the complete $\chi$. The angular orders
$P\kappa_{\rm ang}F_c^*$ and $F_c\kappa_{\rm ang}P$
are unchanged. The copied discard is retained explicitly in (19), (18), and (35), with only its original three-halves module.

The new conclusion is a proved cancellation of the complete inherited old-plus-new free current for a concrete total-radius input-weighted test, together with a favorable sign for its unavoidable weight source. It yields vanishing total free energy along the stated complete-forest diagonal. Converting this concentration into the required point-spectrum conclusion still requires a proper stopped compact observation or a further compatible descent argument; this note does not assert that step.

No external literature, forum source, numerical research calculation, or symbolic research calculation was used. Only this new note was written.

## Forward interface

The sixty-ninth batch strengthens this output to a remaining-radius weighted residual, proves its stability under complete refinement, and forces finite compact observation and an exact proper-child tensor point atom. This applies to the specified internally escaping fixed-rank moment-failure branch; the original compact-retention alternative is retained. See the [new derivation](stopped-energy-observation.md).
