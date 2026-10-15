# A free current for the actual compatible escape

## Result and scope

The actual point origin gives a weighted free-center current identity that is stronger than the charge residual of a general Weyl sequence. The complete connection current can be reduced to one explicit principal term: a weak pairing containing the commutator of the actual compatible cutoff with the free-center Clifford multiplier. The tangential connection, the compatible-range complement, and the remaining normal connection terms all have bounds independent of the weight truncation.

The resulting free virial is positive up to a bounded error. If the remaining principal current is smaller than the divergent weighted mass, the compatible escaping packets of the preceding batch have vanishing free energy and their total stopped spectral measure concentrates at the physical energy $q^2$. This is a conditional threshold theorem for the actual point-origin family. The estimate of that principal current has not been proved.

A separate compact-observation lemma states precisely what would turn this spectral concentration into a stopped point eigenvalue. It requires actual compact observation of a stopped internal factor. Without that input, concentration in a continuous stopped band remains possible. No child zero-state existence or uniqueness is assumed.

The full inherited $B_0$, original sharp stopped projection and original angular neck order remain. In particular, the new current identity does not replace the source $PB_0\chi$ by a diagonal compression.

This is a sixty-first-batch forward derivation. The exact entry was reread in full. The accepted [weighted point-packet balance](stopped-weighted-charge-control.md), [physical compatible range](stopped-physical-range-current.md), and [actual polar transport](stopped-canonical-range-variation.md) are used without a new review.

## Actual input and the normal graph

Use the same complete physical analysis, corrected charges, and point multiplet as in the preceding batch:

$$
\begin{aligned}
\eta&=F\Psi,\qquad F=HA,\qquad
Q_\alpha\Psi=q\Psi\Gamma_\alpha,\qquad q>0,\\
\mathcal S_\alpha&=T_\alpha+B_\alpha,\qquad
\mathcal S_\alpha\eta=q\eta\Gamma_\alpha+e_\alpha,\qquad
e_\alpha=E_\alpha\Psi,\\
B_\alpha&=B_{{\rm aux},\alpha}+HB_{0,\alpha}H^*,\\
\Pi&=Fa(H_{\rm phys})^2F^*,\qquad K=I-\Pi,\qquad
W=I-K^2 .
\end{aligned}
\tag{1}
$$

All pairings include the Hilbert–Schmidt pairing on the finite right multiplet. The same $\Pi$ is used for all sixteen charges. It is a positive contraction, not a projection.

Write $M_\Psi=\|\Psi\|$, and retain the preceding batch's two-sided weighted order $\mathcal R_s$. The accepted inputs include

$$
\begin{gathered}
B_\alpha\in\mathcal R_1,\qquad
\|\Omega^{5/2}e\|_{\rm rms}\le C M_\Psi,\qquad
\|\Omega^{3/2}K\eta\|\le C M_\Psi,\\
\|\Omega^{5/2}\Pi B\eta\|_{\rm rms}\le C M_\Psi,\qquad
\mathcal L_\alpha:=[\mathcal S_\alpha,\Pi]\in\mathcal R_{5/2},\\
\|\eta\|+\|T\eta\|_{\rm rms}
+\|\nabla_{\rm free}\eta\|\le C M_\Psi .
\end{gathered}
\tag{2}
$$

The commutator in (2) is the actual smooth-filter identity
$\mathcal L_\alpha=E_\alpha a^2F^*-Fa^2E_\alpha^*$, with the ordered adjoint estimate included. No free-symbol commutation of $\Pi$ is an input.

There is a stronger graph estimate for the compatible complement than the unweighted normal charge bound alone suggests. The corrected equation gives exactly

$$
T_\alpha K\eta
=qK\eta\Gamma_\alpha+Ke_\alpha-\mathcal L_\alpha\eta
-B_\alpha K\eta .
\tag{3}
$$

Every term on the right has weight at least $3/2$. Apply the canonical form inequality to $\Omega^{3/2}K\eta$, using the ordinary scalar product rule. It follows that

$$
\boxed{
\|\Omega^{3/2}K\eta\|
+\|\Omega^{3/2}TK\eta\|_{\rm rms}
+\|\Omega^{3/2}\nabla_{\rm free}K\eta\|
\le C M_\Psi .
}
\tag{4}
$$

For the product rule, $[T_\alpha,\Omega^{3/2}]$ has size $C\Omega^{1/2}$, already controlled on $K\eta$. Thus (4) does not require a charge derivative of $B_\alpha\eta$.

## A purely free radial current

On each actual output product, let $z$ be its full retained free-center coordinate, including every newly released center, and set

$$
\begin{aligned}
\zeta&=(R^2+|z|^2)^{1/2},\qquad
h_L(\zeta)=\frac{L\zeta}{L+\zeta},\qquad v_L=h_L(\zeta)z,\\
A_L&=-i\left(v_L\cdot\nabla_z+\frac12\operatorname{div}_zv_L\right),\\
C_{\alpha,L}&=c_{{\rm free},\alpha}(v_L),\qquad
T_\alpha=S_\alpha+D_\alpha,\qquad H_{\rm free}=-\nu\Delta_z .
\end{aligned}
\tag{5}
$$

The canonical normalization is $\nu=1/2$. A row with no free coordinate contributes zero to $A_L$ and $C_{\alpha,L}$. All rows remain present.

The vector field $v_L$ is a gradient in the free variables and is independent of the stopped variables. The stopped charge anticommutes with every free Clifford coefficient. Consequently

$$
\boxed{\{T_\alpha,C_{\alpha,L}\}=2\nu A_L .}
\tag{6}
$$

To verify (6), expand the free derivative. The symmetric Clifford product gives
$-2i\nu v_L\cdot\nabla_z-i\nu\operatorname{div}v_L$.
The antisymmetric Clifford product is paired with the curl of $v_L$, which is zero. No stopped derivative or potential term remains.

Uniformly in $L$,
$|v_L|\le C\Omega^2$, $|\nabla_zv_L|\le C\Omega$, and
$|\nabla_z^2v_L|\le C$.
For each fixed $L$, the stronger bound $|v_L|\le L|z|$ ensures that the original one-power connection source can be paired with $A_L\eta$.

## The point-origin test and its domain

Choose a smooth radial cutoff and first replace $v_L$ by
$v_{L,R'}=\chi(\zeta/R')v_L$. This remains a free gradient, so (6) still holds with the cutoff current and Clifford multiplier. For fixed $L,R'$, its coefficients are bounded and $A_{L,R'}Fb$ is bounded by the canonical free graph estimate, where $b$ is a smooth physical filter equal to one near $q^2$.

Thus the actual physical test

$$
\mathcal A_{L,R'}=bF^*A_{L,R'}Fb
\tag{7}
$$

is bounded and self-adjoint. The physical point equation makes the Hilbert–Schmidt expectation of $i[Q_\alpha,\mathcal A_{L,R'}]$, contracted with the right $\Gamma_\alpha$, exactly zero. Its weak expansion is

$$
[Q_\alpha,bF^*A_{L,R'}Fb]
=bF^*[\mathcal S_\alpha,A_{L,R'}]Fb
-bE_\alpha^*A_{L,R'}Fb
+bF^*A_{L,R'}E_\alpha b .
\tag{8}
$$

This uses the true physical return. No inverse of $F^*F$ or replacement of an angular neck enters the test.

The same identity follows directly from the forced equation in (1). With the convention that the inner product is linear in its second argument, define

$$
\begin{aligned}
\mathcal C_T(A_L)
&=\frac q{16}\sum_\alpha
\operatorname{Re}\langle\eta\Gamma_\alpha,i[T_\alpha,A_L]\eta\rangle,\\
\mathcal J_B(A_L)
&=-\frac{2q}{16}\sum_\alpha
\operatorname{Im}\langle B_\alpha\eta\Gamma_\alpha,A_L\eta\rangle .
\end{aligned}
\tag{9}
$$

For fixed $L$, the second expression is an absolutely defined weighted pairing: $\Omega B_\alpha\eta\in L^2$ and
$\Omega^{-1}A_L\eta\in L^2$. Let $R'\to\infty$ first, with $L$ fixed. The free graph and these weighted pairings control the cutoff tails. Equation (8) then gives

$$
\boxed{
\mathcal C_T(A_L)+\mathcal J_B(A_L)
=-\frac{2q}{16}\sum_\alpha
\operatorname{Im}\langle e_\alpha\Gamma_\alpha,A_L\eta\rangle .
}
\tag{10}
$$

The right side is bounded by $CM_\Psi^2$, uniformly in $L$, because
$\|\Omega^{-5/2}A_L\eta\|\le CM_\Psi$.
The exact point source with weight $5/2$ is used here. A small unweighted charge residual of an arbitrary Weyl sequence would not justify testing by this growing current.

## Positive free virial with the complete connection

The operator $i[T_\alpha,A_L]$ contains only free derivatives. Its coefficients have size $C\Omega$, so
$\|\Omega^{-1}i[T_\alpha,A_L]\eta\|\le CM_\Psi$.
Use
$q\eta\Gamma_\alpha=T_\alpha\eta+B_\alpha\eta-e_\alpha$
in the first line of (9). Since $A_L$ commutes with the stopped Hamiltonian, canonical anticommutation gives

$$
\mathcal C_T(A_L)
=\frac12\mathcal V_L+\mathcal R_{1,L},
\qquad
\mathcal V_L=\langle\eta,i[H_{\rm free},A_L]\eta\rangle,
\qquad |\mathcal R_{1,L}|\le CM_\Psi^2 .
\tag{11}
$$

The $B_\alpha\eta$ cross term is controlled using its one-power norm and the displayed bound for $i[T_\alpha,A_L]\eta$. The $e_\alpha$ term is stronger. No stopped ordinary-gradient estimate is used.

The free commutator has the explicit form

$$
\begin{aligned}
\mathcal V_L
={}&2\nu\int h_L|\nabla_z\eta|^2
+2\nu\int\frac{h_L'}{\zeta}|z\cdot\nabla_z\eta|^2\\
&-\frac{\nu}{2}\int
\Delta_z(\operatorname{div}_zv_L)|\eta|^2 .
\end{aligned}
\tag{12}
$$

The notation includes the original direct-sum or direct-integral output measure. Since $h_L'\ge0$ and
$|\Delta_z\operatorname{div}_zv_L|\le C/\zeta$ uniformly in $L$, equations (10)–(12) prove

$$
\boxed{
\frac12\mathcal V_L+\mathcal J_B(A_L)=O(M_\Psi^2),
\qquad
\frac12\mathcal V_L
\ge \nu\|\sqrt{h_L}\nabla_z\eta\|^2-CM_\Psi^2 .
}
\tag{13}
$$

The notation $O(M_\Psi^2)$ always means a real quantity bounded in absolute value by a constant independent of $L$. The complete $B$, including its inherited mixed entries, is still in (13).

## Reduction to the variation of the actual range

Insert $I=\Pi+K$ only in the first slot of the connection pairing. The exact algebra is

$$
\begin{aligned}
\langle B_\alpha\eta\Gamma_\alpha,A_L\eta\rangle
={}&\langle\Pi B_\alpha\eta\Gamma_\alpha,A_L\eta\rangle\\
&+\langle B_\alpha\eta\Gamma_\alpha,A_LK\eta\rangle\\
&+\langle B_\alpha\eta\Gamma_\alpha,[A_L,\Pi]\eta\rangle .
\end{aligned}
\tag{14}
$$

No projection identity is used: $KA_L=A_LK+[A_L,\Pi]$ is enough.

The first term has a uniform bound by (2) and
$\Omega^{-5/2}A_L\eta\in L^2$.
The second does too, by (4):
$\|\Omega^{-1}A_LK\eta\|\le CM_\Psi$.
Therefore

$$
\boxed{
\mathcal J_B(A_L)
=-\frac{2q}{16}\sum_\alpha
\operatorname{Im}
\langle B_\alpha\eta\Gamma_\alpha,[A_L,\Pi]\eta\rangle
+O(M_\Psi^2).
}
\tag{15}
$$

The term left in (15) is the variation of the actual physical compatible range under the free dilation. Its estimate is not supplied by the normal connection-square cancellation in the preceding energy argument.

## A single principal Clifford defect

Set $\mathcal D_{\alpha,L}=[C_{\alpha,L},\Pi]$. Commuting (6) with $\Pi$ gives

$$
\boxed{
2\nu[A_L,\Pi]
=\{T_\alpha,\mathcal D_{\alpha,L}\}
+\{\mathcal L_\alpha-[B_\alpha,\Pi],C_{\alpha,L}\}.
}
\tag{16}
$$

The second anticommutator in (16) has a uniformly bounded pairing with $B_\alpha\eta$. Indeed $C_{\alpha,L}$ has weighted order $-2$;
$\mathcal L_\alpha$ has order $5/2$;
and $[B_\alpha,\Pi]$ has order one.
The weakest combined order in that pairing is $1+1-2=0$. Both ordered products are retained. Thus define the remaining principal current by

$$
\mathcal P_L
=\frac q{16\nu}\sum_\alpha
\operatorname{Im}
\langle B_\alpha\eta\Gamma_\alpha,
\{T_\alpha,[C_{\alpha,L},\Pi]\}\eta\rangle_{\rm weak}.
\tag{17}
$$

Its precise meaning is the limit of the corresponding cutoff expression in (7)–(8), with $R'\to\infty$ at fixed $L$. Existence follows from (14)–(16) and the weighted limits of their other terms. This definition does not move $T_\alpha$ onto $B_\alpha\eta$ or assert a charge graph for that vector.

Equations (13), (15), (16) prove the new actual-current identity

$$
\boxed{
\frac12\mathcal V_L-\mathcal P_L=O(M_\Psi^2),
\qquad
\nu\|\sqrt{h_L(\zeta)}\nabla_z\eta\|^2
\le\mathcal P_L+CM_\Psi^2 .
}
\tag{18}
$$

This identifies the exact remaining principal term. A sufficient operator-level estimate would be a uniform bound for the weighted graph expression
$\Omega^{-1}\{T_\alpha,[C_{\alpha,L},\Pi]\}Fb$.
No such bound is asserted. The existing boundedness of $\Pi$, and its strong commutator with $T+B$, do not give it.

The symbol issue is specific to the actual free marking. Old spectator Clifford coefficients intertwine through their auxiliary map, but a newly released center was internal to the preceding stopped factor. Moreover the physical return retains all original mixed kernels. Those facts prevent replacing the commutator in (17) by zero using the old polar identity.

## Why a second range cutoff does not finish the current

It is possible to make the connection current small by using $A_L^W=WA_LW$, understood first with the spatial cutoff above. Since $WB_\alpha\eta$ is strong and
$W\eta=\eta-K^2\eta$ has the required weighted free graph, one obtains the following bounds. For the graph assertion, apply
$[T_\alpha,K]=-\mathcal L_\alpha+[B_\alpha,\Pi]$ to $K\eta$ and use (4); this gives the same three-halves graph for $K^2\eta$.

$$
\mathcal J_B(A_L^W)=O(M_\Psi^2),
\qquad
\mathcal C_T(A_L^W)=O(M_\Psi^2).
\tag{19}
$$

These are first-order weak point-current statements. They do not assert that the Hamiltonian virial of $A_L^W$ has the positivity in (12). In fact, the two point-current identities give

$$
\mathcal C_T(A_L^W)-\mathcal C_T(A_L)
=\mathcal J_B(A_L)+O(M_\Psi^2),
\qquad
[T_\alpha,W]=-[B_\alpha,W]+\mathcal R_{5/2}.
\tag{20}
$$

Expanding the cutoff comparison retains this same normal variation through $[T_\alpha,W]$. A second-order expansion could additionally demand a free graph for that commutator applied to $\eta$, which has not been assumed. Thus (19) does not establish a positive free-current margin.

## Conditional threshold concentration of the actual escape

The free radius in (5) can be compared with the total output radius on the actual coefficient. The accepted original stopped support gives
$|y_{\rm old}|^2\le A_0^2+|z_{\rm old}|^2/15$.
An auxiliary refinement fixes the old free coordinates, adds new free coordinates, and removes fast coordinates orthogonally from a stopped factor. Hence its retained stopped norm cannot increase, while its total free norm cannot decrease. The same support inequality therefore persists on every retained kernel row. Bounded core rows can be included by increasing $A_0$.

Consequently, on the support of $\eta$ and of its local canonical free derivatives,

$$
\zeta\le\Omega\le c_*\zeta+A_0,
\qquad
h_L(\Omega)\le c_*h_L(\zeta)+A_0,
\qquad c_*=\sqrt{16/15}.
\tag{21}
$$

This uses the [original stopping support](stopped-weighted-energy.md#actual-radius-replacement) before any sharp stopped projection. It does not assert support preservation by that projection or by $\Pi$.

Suppose now that the total half-position norm diverges and put

$$
X_L=\|\sqrt{h_L(\Omega)}\,\eta\|^2\longrightarrow\infty,
\qquad
\xi_L=\frac{\sqrt{h_L(\Omega)}\,\eta}{\sqrt{X_L}}.
\tag{22}
$$

This is exactly an allowed truncation family of the preceding batch. It has all sixteen small canonical charge residuals and strong compatible-range residual. If, in addition, the actual principal current satisfies

$$
\boxed{\mathcal P_L=o(X_L),}
\tag{23}
$$

then (18), (21) imply

$$
\boxed{\mathfrak q_{\rm free}[\xi_L]\longrightarrow0.}
\tag{24}
$$

Indeed the main weighted-gradient term is bounded by
$c_*\mathcal P_L+CM_\Psi^2$.
The cross term from differentiating $\sqrt{h_L(\Omega)}$ is uniformly bounded, because $|\nabla h_L(\Omega)|\le1$, $\nabla_{\rm free}\eta\in L^2$, and $\eta\in L^2$. Its square term is bounded as well.

Since $D_\alpha^2=H_{\rm free}$, (24) and the actual common charge residual imply

$$
\begin{aligned}
\|(S_\alpha-q\Gamma_\alpha^R)\xi_L\|
&\le\|(T_\alpha-q\Gamma_\alpha^R)\xi_L\|
+\|D_\alpha\xi_L\|\longrightarrow0,\\
\|(\sqrt{H_{\rm leaf}}-q)\xi_L\|&\longrightarrow0.
\end{aligned}
\tag{25}
$$

For the second line, use the joint spectral calculus of $S_\alpha$ and the commuting right $\Gamma_\alpha$:
$\bigl||s|-q\bigr|\le|s-q\gamma|$ for $\gamma=\pm1$.
In particular,

$$
\boxed{
\|\mathbf1_{\{|H_{\rm leaf}-q^2|\ge\delta\}}\xi_L\|
\longrightarrow0\quad(\delta>0).
}
\tag{26}
$$

Thus a proved subleading principal current would exclude any escaping portion with a strict stopped-energy separation from $q^2$. It would also exclude escape entirely in the full zero-leaf sector when $q>0$. These are statements about a coefficient for which (18) applies; selecting an arbitrary label or band does not preserve that compatibility automatically.

Equation (26) concerns the sum of stopped Hamiltonians on the actual retained product. It does not identify $q^2$ with a point eigenvalue of that sum or of an individual child.

## The additional compact observation needed for an atom

Here is a precise sufficient condition for that last step. Fix one retained rank pattern; keep its actual scalar labels and free variables as spectators. Let $H_s$ be its stopped internal Hamiltonian. Suppose the corresponding escaping portion has nonzero mass and, after normalization, obeys (25). If a compact operator $J_s$ on its stopped internal Hilbert space satisfies

$$
\liminf_L\|(J_s\otimes I_{\rm spectator})\xi_L\|>0,
\tag{27}
$$

then $q^2$ is a point eigenvalue of $H_s$.

To prove this, let
$P_\epsilon=\mathbf1_{[q-\epsilon,q+\epsilon]}(\sqrt{H_s})$.
Equation (25) gives
$\|(I-P_\epsilon)\xi_L\|\to0$ at fixed $\epsilon>0$.
If $\mathbf1_{\{q^2\}}(H_s)=0$, then $P_\epsilon\to0$ strongly as $\epsilon\downarrow0$. Compactness implies
$\|J_sP_\epsilon\|\to0$. Hence

$$
\limsup_L\|(J_s\otimes I)\xi_L\|
\le\|J_sP_\epsilon\|
\longrightarrow0,
\tag{28}
$$

contrary to (27). The spectator identity causes no problem: the tensor operator has the same norm as $J_sP_\epsilon$. No compactness of the full free-center space is claimed.

For finitely many proper stopped factors, a positive atom of their tensor-sum Hamiltonian requires child point atoms whose energies sum to it. One way to see this is to decompose each factor's spectral measure into its countable atomic and non-atomic parts; the sum-energy diagonal has zero product measure whenever one factor is non-atomic. Since every child energy is nonnegative and $q^2>0$, at least one proper child point energy must be positive.

This is a conditional reduction to a proper-child positive point energy. The actual compact observation (27) is not provided by the stopping cone: the stopped coordinates may still tend to infinity along that cone. A fixed-child theorem at a window of order $R_{\rm child}^{-2}$ near zero also does not supply compact observation at the fixed positive energy $q^2$. No assumption that a child zero sector is one-dimensional is involved in this distinction.

## Original band and inherited source

All current calculations above take place on the full actual column. The original stopped-band equation remains

$$
(T_{I,\alpha}-q\Gamma_\alpha^R)\widehat v
=M_I^{1/2}P(s_\alpha-B_{0,\alpha}\chi)
+[T_{I,\alpha},M_I^{1/2}]P\chi,
\qquad
\widehat v=M_I^{1/2}P\chi .
\tag{29}
$$

The full coefficient $\chi$, including its complementary bands and original terminal components, remains inside $B_0\chi$. Its polar inherited operator is $U^*HB_0H^*U$, not $PB_0P$.

Likewise $P\kappa_{\rm ang}F_c^*$ and $F_c\kappa_{\rm ang}P$ retain their original orders. Nothing in (16), (23), or (27) authorizes commuting an old sharp projection or an angular neck through the physical compatible cutoff.

## Remaining estimate

The new identity (18) uses the point origin to reduce the growing free current to a single specified actual Clifford defect. It supplies a positive free virial and a precise sufficient condition for eliminating its escaping free energy. It does not prove the subleading bound (23).

If that bound is obtained, the remaining possible escape is concentrated at the total stopped energy $q^2$, as in (25)–(26). Turning that concentration into a child atom additionally requires an actual compact observation such as (27), or another argument excluding the continuous threshold concentration. Neither a larger exterior radius nor the inverse-square normal energy estimate supplies these two missing inputs.

No unconditional half-position moment or finite-mass point-spectrum conclusion follows in this batch.

## Source use

The proof uses this unit's accepted [weighted point-packet theorem](stopped-weighted-charge-control.md), [physical range identity](stopped-physical-range-current.md), [polar range theorem](stopped-canonical-range-variation.md), and stated [stopping support](stopped-weighted-energy.md). The existing [multiplet current](multiplet-current.md), [physical virial domain](physical-virial-domain.md), and stated [native threshold theorem](core-frequency-native-count.md) were consulted only to fix the scope of already available current and compactness inputs. One existing helper contributed the current reduction and its domain accounting. No additional helper, external source, forum, numerical or symbolic research calculation was used. Only this new note was written.

## Sixty-second-batch continuation

The sixty-second-batch [total-coordinate transport](stopped-free-clifford-transport.md) controls the total-radius principal current and every fixed stopped-radius portion of the marking difference. The free principal term is reduced to an explicit weak stopped-coordinate tail. Tail control and a positive compact stopped observation remain unproved.
