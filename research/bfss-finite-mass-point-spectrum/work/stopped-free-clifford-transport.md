# Total-coordinate transport and the remaining stopped marking

## Result and scope

The total-coordinate part of the actual free Clifford current is now uniformly bounded. A new physical estimate controls the total radial derivative after a smooth energy filter:
$\|\Omega_{\rm phys}^{-1}A_{\rm phys}b(H_{\rm phys})\|<\infty$.
It follows from the accepted weak quadratic-potential form bound and total-coordinate Clifford identities. It does not require a position moment or a bound for the full ordinary gradient.

Combining this estimate with the actual forest Euler defect closes the complete total-radius weighted Clifford commutator current. The free current of the preceding batch therefore has an exact remaining term: the stopped-coordinate marking, together with the difference between the total and free radial weights. Moreover, every fixed bounded stopped-coordinate portion of that term is uniformly bounded. A current comparable to a divergent weighted mass can only come from its stopped-coordinate tail.

The tail current has not been shown to be smaller than the weighted mass. Nor is a positive compact observation of the stopped factor proved. Thus the new result sharpens the outstanding actual-map estimate, but does not establish a position half-moment or exclude positive point spectrum. The complete inherited connection, original stopped projection and original angular neck order remain unchanged.

This is a sixty-second-batch forward derivation. The exact unit entry was reread in full. The [actual compatible escape current](stopped-compatible-escape-current.md), [weighted point-packet balance](stopped-weighted-charge-control.md), [physical weak virial domain](physical-virial-domain.md), and [actual Euler transport](physical-squeeze-current.md) are used at their stated scope. No new independent review of those interfaces is undertaken.

## Actual column and weighted convention

Use the same physical analysis and point multiplet:

$$
\begin{aligned}
\eta&=F\Psi,\qquad F=HA,\qquad
Q_\alpha\Psi=q\Psi\Gamma_\alpha,\qquad q>0,\\
\mathcal S_\alpha&=T_\alpha+B_\alpha,\qquad
\mathcal S_\alpha F-FQ_\alpha=E_\alpha,\\
B_\alpha&=B_{{\rm aux},\alpha}+HB_{0,\alpha}H^*,\\
\Pi&=Fa^2F^*,\qquad K=I-\Pi,\qquad
a=a(H_{\rm phys}),\qquad b(H_{\rm phys})\Psi=\Psi .
\end{aligned}
\tag{1}
$$

The real smooth filters are compactly supported in energy, and $a=1$ on the support of $b$. The same positive contraction $\Pi$ is used for all sixteen charges. It is not a projection. Every pairing below includes the Hilbert–Schmidt pairing with the finite right multiplet, with the inner product linear in the second argument. Set $M_\Psi=\|\Psi\|$.

For an operator between the indicated canonical or physical spaces, write $J\in\mathcal R_s$ when
$\Omega_{\rm out}^{p+s}J\Omega_{\rm in}^{-p}$ is bounded for every fixed radial exponent used in the argument. Constants can depend on the fixed rank, filters, forest and proof floor. They do not depend on the radial weight truncation $L$. The accepted smooth-filter estimates give

$$
\begin{gathered}
F,\Pi\in\mathcal R_0,\qquad B_\alpha\in\mathcal R_1,\\
\mathcal L_\alpha:=[\mathcal S_\alpha,\Pi]
=E_\alpha a^2F^*-Fa^2E_\alpha^*
\in\mathcal R_{5/2},\\
[T_\alpha,\Pi]=\mathcal L_\alpha-[B_\alpha,\Pi]
\in\mathcal R_1,\\
\|\eta\|+\|T\eta\|_{\rm rms}
+\|\nabla_{\rm free}\eta\|\le C M_\Psi .
\end{gathered}
\tag{2}
$$

The adjoint in the second line means the already established ordered smooth-filter estimate. No claim that the unfiltered source has an everywhere-defined bounded adjoint is needed.

On each actual product, write $x=(y,z)$ for all retained bosonic coordinates, where $y$ contains every stopped internal coordinate and $z$ every free center, including newly released centers. Put

$$
\begin{aligned}
\Omega&=(R^2+|y|^2+|z|^2)^{1/2},\qquad
\zeta=(R^2+|z|^2)^{1/2},\\
C_\alpha&=c_\alpha(x)
=C_{{\rm stop},\alpha}+C_{{\rm free},\alpha},\\
A&=-i\left(x\cdot\nabla_x+\frac{\dim x}{2}\right).
\end{aligned}
\tag{3}
$$

These are the total-coordinate operators on the actual direct sum. They do not identify the free marking of different products with one common physical free marking.

## A physical radial graph estimate

On the physical space let $C_{{\rm phys},\alpha}=c_\alpha(X)$ and let $A_{\rm phys}$ be ordinary total dilation. The canonical normalization is $\nu=1/2$. On the physical compact smooth core, the radial Clifford identity and its Hamiltonian consequence are

$$
\begin{aligned}
\{Q_\alpha,C_{{\rm phys},\alpha}\}&=2\nu A_{\rm phys},\\
[H_{\rm phys},C_{{\rm phys},\alpha}]
&=2\nu[Q_\alpha,A_{\rm phys}]
=-2i\nu(Q_\alpha-3M_\alpha).
\end{aligned}
\tag{4}
$$

Here $M_\alpha$ denotes the quadratic potential term of the physical supercharge. The first identity uses the BFSS radial cancellation of that potential. The same identity for each stopped factor, with its grading and spectator factors retained, gives $\{T_\alpha,C_\alpha\}=2\nu A$ on the output products. These are the total radial identities already used in the [geometric current](stopped-geometric-current.md).

The accepted physical weak-curvature result makes the last expression in (4) a bounded form on $D(Q_\alpha)$. For nonreal $z$, the resolvent sandwich is therefore bounded:

$$
[C_{{\rm phys},\alpha},(H_{\rm phys}-z)^{-1}]
=(H_{\rm phys}-z)^{-1}
[H_{\rm phys},C_{{\rm phys},\alpha}]
(H_{\rm phys}-z)^{-1}.
\tag{5}
$$

Equation (5) is first justified on compact smooth input. The nonreal charge resolvents used in the accepted domain proof have sufficient radial decay on such input; writing the Hamiltonian resolvent in terms of the two nonreal charge resolvents permits the coordinate multiplier. The bounded form sandwich then extends the commutator. Smooth compactly supported functional calculus gives
$[C_{{\rm phys},\alpha},d(H_{\rm phys})]$ bounded for every such real filter $d$.
The already accepted $H_{\rm phys}\in C^1(A_{\rm phys})$ likewise gives $[A_{\rm phys},d]$ bounded.

Choose $d=1$ on the support of $b$ and write $J_\alpha=[C_{{\rm phys},\alpha},d]$. Since $Q_\alpha$ commutes with the filters, compact-core algebra and (4) give

$$
\begin{aligned}
\{Q_\alpha,J_\alpha\}&=2\nu[A_{\rm phys},d],\\
Q_\alpha J_\alpha b
&=2\nu[A_{\rm phys},d]b-J_\alpha Q_\alpha b.
\end{aligned}
\tag{6}
$$

Thus $J_\alpha b$ has a bounded full charge graph. There is no ordinary-gradient estimate in (6).

The exact nested-filter decomposition is

$$
\begin{aligned}
C_{{\rm phys},\alpha}b
&=dC_{{\rm phys},\alpha}b+J_\alpha b,\\
\Omega_{\rm phys}^{-1}Q_\alpha C_{{\rm phys},\alpha}b
&=(\Omega_{\rm phys}^{-1}Q_\alpha d\,\Omega_{\rm phys})
  (\Omega_{\rm phys}^{-1}C_{{\rm phys},\alpha}b)
  +\Omega_{\rm phys}^{-1}Q_\alpha J_\alpha b.
\end{aligned}
\tag{7}
$$

Every factor on the last line is bounded. The weighted bound on $Q_\alpha d$ is the usual accepted smooth-filter radial locality estimate, obtained from finite propagation of the physical charge. The coordinate multiplier divided by $\Omega_{\rm phys}$ is bounded. Equation (6) controls the last term. Applying (4) and also bounding $\Omega_{\rm phys}^{-1}C_{{\rm phys},\alpha}Q_\alpha b$ proves

$$
\boxed{
\|\Omega_{\rm phys}^{-1}A_{\rm phys}b\|\le C_{N,b}.
}
\tag{8}
$$

The expression in (8) is the extension of a weighted distributional radial derivative. To obtain it, one can first take compact smooth input, use the radial decay of its smooth energy filter, and pass to general input with the uniform bound. Equation (8) does not assert $bL^2\subset D(A_{\rm phys})$, an unweighted dilation bound, or control of all physical first derivatives.

## Actual Euler transport

The actual one-step Euler row and its finite-forest telescoping give the bounded operator

$$
X_A=AF-FA_{\rm phys},\qquad \|X_A\|\le C_N.
\tag{9}
$$

This is the actual row with the original section, gate, scalar partition, relative integral and phases. Its domain statement on ordinary dilation cores is part of the accepted Euler transport. The bounds below only require (9) without a radial weight on $X_A$.

Combining (8), radial boundedness of $F$, and (9) yields

$$
\boxed{
\|\Omega^{-1}AFb\|\le C,
\qquad \|\Omega^{-1}A\eta\|\le C M_\Psi .
}
\tag{10}
$$

The actual compatible cutoff has a bounded total-dilation commutator:

$$
\boxed{
[A,\Pi]
=X_Aa^2F^*-Fa^2X_A^*
 +F[A_{\rm phys},a^2]F^*.
}
\tag{11}
$$

All terms on the right are bounded. The physical filter commutator follows from $H_{\rm phys}\in C^1(A_{\rm phys})$. The adjoint signs in (11) use $X_A^*=F^*A-A_{\rm phys}F^*$. Neither $F^*F=I$ nor an exact coordinate-Clifford intertwining of $F$ is used.

## Uniform total-radius Clifford current

Set $h=h_L(\Omega)=L\Omega/(L+\Omega)$ and define

$$
\begin{aligned}
C_{h,\alpha}&=hC_\alpha,\\
A_h&=\tfrac12\{h,A\}
=hA-\frac i2\operatorname{Eul}(h),\\
\operatorname{Eul}(h)&=x\cdot\nabla h
=h_L'(\Omega)\frac{|x|^2}{\Omega}.
\end{aligned}
\tag{12}
$$

Uniformly in $L$, $0\le h\le\Omega$, $|\operatorname{Eul}(h)|\le\Omega$ and $|\nabla h|\le1$. The vector field $hx$ is a gradient, and the radial potential cancellation is unchanged. Hence
$\{T_\alpha,C_{h,\alpha}\}=2\nu A_h$ exactly.

The accepted [actual radial covariance](stopped-physical-range-coercivity.md) with exponent one gives
$[h,\Pi]\in\mathcal R_0$, uniformly in $L$. In particular $\Omega^{-1}[h,\Pi]\Omega$ is bounded. Now

$$
[A_h,\Pi]
=h[A,\Pi]+[h,\Pi]A
-\frac i2[\operatorname{Eul}(h),\Pi].
\tag{13}
$$

The first term is controlled after left multiplication by $\Omega^{-1}$ using (11) and $h\le\Omega$. For the second, use the weighted commutator bound and (10). For the last, use $|\operatorname{Eul}(h)|\le\Omega$ and $\Pi\in\mathcal R_0$. Therefore

$$
\boxed{
\|\Omega^{-1}[A_h,\Pi]\eta\|
\le C M_\Psi
}
\tag{14}
$$

uniformly in $L$.

The precise Ward commutator identity is

$$
\begin{aligned}
\{T_\alpha,[C_{h,\alpha},\Pi]\}
&=2\nu[A_h,\Pi]
-\{[T_\alpha,\Pi],C_{h,\alpha}\}\\
&=2\nu[A_h,\Pi]
-\{\mathcal L_\alpha-[B_\alpha,\Pi],C_{h,\alpha}\}.
\end{aligned}
\tag{15}
$$

The coordinate multiplier $C_{h,\alpha}$ has growth at most $C\Omega^2$. Equation (2) therefore makes the second line after $2\nu[A_h,\Pi]$ an operator of weighted order at least $-1$. Together with (14), this proves the actual-column graph estimate

$$
\boxed{
\left\|\Omega^{-1}
\{T,[C_h,\Pi]\}\eta\right\|_{\rm rms}
\le C M_\Psi .
}
\tag{16}
$$

For any specified tuple of Clifford multipliers $D=(D_\alpha)$, retain the preceding batch's principal-current convention

$$
\mathcal P_L(D)
=\frac q{16\nu}\sum_\alpha
\operatorname{Im}
\left\langle B_\alpha\eta\Gamma_\alpha,
\{T_\alpha,[D_\alpha,\Pi]\}\eta\right\rangle.
\qquad
\boxed{|\mathcal P_L(C_h)|\le C M_\Psi^2.}
\tag{17}
$$

The subscript records the dependence of $D$ on $L$. The bound follows by pairing (16) with $\Omega B_\alpha\eta$. It includes the full $B_{{\rm aux},\alpha}+HB_{0,\alpha}H^*$ in its first slot and in (15).

The identities are first compact-core identities. To pass to the actual column, use a total radial cutoff of $h_Lx$, which remains a gradient, then remove that cutoff with $L$ fixed. Equations (10), (13)--(16) give the weighted limits and bounds independent of $L$. Formula (17) is an absolutely defined pairing of $\Omega B_\alpha\eta$ with the weighted extension in (16). No derivative of $B_\alpha\eta$ or second-order Hamiltonian residual is imposed. In particular there is no need to prove a full weighted graph estimate for the fast-position Clifford extraction defect.

## Exact remaining free marking

The free multiplier used in the positive free virial is
$C_{{\rm f},L,\alpha}=h_L(\zeta)C_{{\rm free},\alpha}$.
Its relation to the now controlled total multiplier is exact:

$$
\begin{aligned}
C_{{\rm f},L,\alpha}&=C_{h,\alpha}-Y_{L,\alpha},\\
Y_{L,\alpha}
&=h_L(\Omega)C_{{\rm stop},\alpha}
 +\bigl(h_L(\Omega)-h_L(\zeta)\bigr)C_{{\rm free},\alpha},\\
\mathcal P_L(C_{{\rm f},L})
&=-\mathcal P_L(Y_L)+O(M_\Psi^2).
\end{aligned}
\tag{18}
$$

Thus the new free-center marking is retained in an explicit multiplier on each actual product. Both terms of $Y_L$ are needed: replacing the free radius by the total radius alone leaves the second term. Since $h_L$ is increasing and one-Lipschitz,

$$
\begin{aligned}
0\le h_L(\Omega)-h_L(\zeta)
&\le\Omega-\zeta
=\frac{|y|^2}{\Omega+\zeta},\\
|Y_{L,\alpha}|
&\le C\bigl(\Omega|y|+|y|^2\bigr).
\end{aligned}
\tag{19}
$$

These bounds are uniform in $L$. They are not a graph estimate for the untruncated stopped marking. In particular $[\mathcal S_\alpha,\Pi]\in\mathcal R_{5/2}$ controls the corrected total charge; it does not make the stopped or free Clifford markings commute with $\Pi$ separately.

## A bounded stopped-coordinate portion

Fix $J>R$ and choose a smooth real cutoff $\chi_J(y)$ supported in $|y|\le2J$ and equal to one on $|y|\le J$, on every output product. Define

$$
Y_{L,J}^{\rm in}=\chi_JY_L,
\qquad Y_{L,J}^{\rm out}=(1-\chi_J)Y_L.
\tag{20}
$$

The cutoff is only a decomposition of the actual multiplier. It is not inserted into $F$ or $\Pi$, and it is not asserted to commute with either operator.

For fixed $J$, the multiplier and its first derivatives satisfy
$|Y_{L,J}^{\rm in}|+|\nabla Y_{L,J}^{\rm in}|\le C_J\Omega$.
All stopped potential coefficients are bounded on its support. The canonical form identity controls the stopped charge and every free derivative by the total charge graph. Applying the stopped first-order elliptic estimate after a slightly larger stopped cutoff therefore gives, for every canonical graph vector $v$,

$$
\boxed{
\|\Omega^{-1}Y_{L,J}^{\rm in}v\|
+\|\Omega^{-1}T_\alpha(Y_{L,J}^{\rm in}v)\|
\le C_J\bigl(\|v\|+\|Tv\|_{\rm rms}\bigr).
}
\tag{21}
$$

To see the derivative assertion directly, write the stopped charge as its constant-coefficient Dirac part plus its potential. On $|y|\le3J$ that potential is bounded. The Dirac square controls the stopped ordinary derivatives there, with the derivative of the auxiliary cutoff bounded by $C_J$. Free derivatives are already controlled globally by the canonical form. Expanding $T_\alpha(Y_{L,J}^{\rm in}v)$ uses only these local derivatives, the displayed first-derivative bound of the multiplier and a potential bounded on its support. This proves (21) with no global stopped-gradient assumption.

By (2), $\Pi\eta$ is a canonical charge-graph vector of norm at most $CM_\Psi$. Expand the remaining anticommutator as

$$
\begin{aligned}
\{T_\alpha,[Y_{L,J,\alpha}^{\rm in},\Pi]\}\eta
={}&T_\alpha(Y_{L,J,\alpha}^{\rm in}\Pi\eta)
-\Pi T_\alpha(Y_{L,J,\alpha}^{\rm in}\eta)\\
&-[T_\alpha,\Pi]Y_{L,J,\alpha}^{\rm in}\eta
+Y_{L,J,\alpha}^{\rm in}\Pi T_\alpha\eta
-\Pi Y_{L,J,\alpha}^{\rm in}T_\alpha\eta.
\end{aligned}
\tag{22}
$$

Equation (21) controls the first two terms after multiplication by $\Omega^{-1}$. Weighted boundedness of $\Pi$ controls the last two. The middle term is bounded using $[T_\alpha,\Pi]\in\mathcal R_1$ and the one-power growth of $Y_{L,J}^{\rm in}$. Hence

$$
\boxed{
\left\|\Omega^{-1}
\{T,[Y_{L,J}^{\rm in},\Pi]\}\eta\right\|_{\rm rms}
\le C_JM_\Psi,
\qquad
|\mathcal P_L(Y_{L,J}^{\rm in})|\le C_JM_\Psi^2.
}
\tag{23}
$$

The constants can grow with $J$. No limit $J\to\infty$ is taken in this bound. Combining (18), (20) and (23) gives the more precise remaining-current identity

$$
\boxed{
\mathcal P_L(C_{{\rm f},L})
=-\mathcal P_L(Y_{L,J}^{\rm out})
+O(C_JM_\Psi^2),
\qquad J\text{ fixed}.
}
\tag{24}
$$

For the tail, the principal pairing has the weak meaning inherited from the preceding free-current identity and subtraction of the bounded terms in (17) and (23). No absolute graph bound for that tail is claimed. Equation (24) localizes the outstanding current without changing any actual analysis map.

## Consequence for the compatible escape

The preceding batch proved
$\mathcal V_L/2-\mathcal P_L(C_{{\rm f},L})=O(M_\Psi^2)$,
where $\mathcal V_L$ is the positive free virial up to its bounded lower-order term. Equation (24) therefore yields

$$
\frac12\mathcal V_L
+\mathcal P_L(Y_{L,J}^{\rm out})
=O(C_JM_\Psi^2).
\tag{25}
$$

Suppose the actual total-radius weighted mass diverges, and retain the actual normalized packets

$$
X_L=\|\sqrt{h_L(\Omega)}\eta\|^2\longrightarrow\infty,
\qquad
\xi_L=\frac{\sqrt{h_L(\Omega)}\eta}{\sqrt{X_L}}.
\tag{26}
$$

All sixteen charge residuals and the compatible-range residual of $\xi_L$ tend to zero by the accepted weighted point-packet balance. An additional stopped-tail current estimate

$$
\lim_{J\to\infty}\limsup_{L\to\infty}
\frac{|\mathcal P_L(Y_{L,J}^{\rm out})|}{X_L}=0
\tag{27}
$$

would imply $\mathcal P_L(C_{{\rm f},L})=o(X_L)$ by (24). The preceding batch's actual-cone comparison and free product rule would then give

$$
\mathfrak q_{\rm free}[\xi_L]\longrightarrow0,
\qquad
\| (\sqrt{H_{\rm leaf}}-q)\xi_L\|\longrightarrow0.
\tag{28}
$$

Condition (27) has not been proved. Hilbert-space tightness alone would not establish it: the remaining expression is a current with a charge derivative. Conversely, the present result shows that no fixed bounded stopped-coordinate portion can supply a nonzero current divided by $X_L$.

Even after (28), passage to a stopped eigenvalue requires a compact observation of an actual stopped internal factor. The previous compact-observation lemma applies if, on a fixed retained product and along a subsequence, a compact internal operator $J_s$ satisfies $\liminf\|(J_s\otimes I)\xi_L\|>0$. The bounded spatial multiplier used in (20) is not itself such a compact operator, and (23) supplies no lower bound for that observation. Escape of the stopped internal coordinates remains allowed.

## Retained obstruction

The full inherited source remains present. In the old polar notation the source still contains

$$
M_I^{1/2}P(s-B_0\chi)
+[T_I,M_I^{1/2}]P\chi,
\tag{29}
$$

with the complete $\chi$. The actual inherited connection is still $U^*HB_0H^*U$ where that representation is used. It is not replaced by $PB_0P$. The original angular orders $P\kappa_{\rm ang}F_c^*$ and $F_c\kappa_{\rm ang}P$ are unchanged.

The new unconditional result is the physical radial graph bound (8), the uniform total-coordinate current bound (17), and the fixed stopped-radius current bound (23). The remaining task is the actual stopped-tail current estimate (27), or a different mechanism that supplies the missing stopped compact observation together with the required current control. Neither the full weighted half-moment nor the finite-mass accumulation problem is settled here.

## Internal continuation

The [internal atomic-observation theorem](stopped-internal-tail-current.md) identifies what genuinely compact stopped observations can retain and implements finite internal escape descent at the canonical charge level. Its exact inherited source retains the distinction between internal-radius decay and the total-radius current; the latter estimate remains open.
