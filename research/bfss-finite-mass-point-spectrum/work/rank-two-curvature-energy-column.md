# Rank-two curvature with an inverse-energy input

**Batch 87 continuation.** The [proper-child zero-channel theorem](rank-three-channel-zero-column.md) proves that a nonzero low rank-two ground-to-continuum transition makes the pure rank-three inverse column unbounded on every input interval $(0,h]$. Such nonvanishing near zero is unproved. The rank-two theorem below divides only positive input; a bounded channel-zero correction remains a viable higher-rank target.

## Result

The actual rank-two curvature has a vanishing positive-input energy column. The new ingredient is an ordered normal estimate obtained from the weak Hamiltonian equation with $Hu$ as its source. This supplies the missing orientation of the bounded squeeze pairing without a positive position weight on $Qu$, an inverse normal operator, or a point-spectrum premise.

Fix one sufficiently large original rank-two floor $R$, and retain its original physical maps, gates, scalar frame and bounded squeeze correction $\mathcal C_R$. Write

$$
H=H_2,\qquad Q_\alpha^2=H,\qquad
P_0=\mathbf1_{\{0\}}(H),\qquad P_+=I-P_0,\qquad
P_e^+=\mathbf1_{(0,e]}(H),\qquad P_e=P_0+P_e^+.
\tag{1}
$$

The projection $P_0$ is the entire zero eigenspace. There are fixed constants $e_*>0$ and $C_R<\infty$ such that, uniformly over the sixteen charges and $0<h\le e\le e_*\le1$,

$$
\boxed{
\|P_eM_\alpha P_h^+H^{-1/2}\|
\le C_R\sqrt e.
}
\tag{2}
$$

Every inverse-input expression denotes its bounded extension from input intervals $[\delta,h]$, $\delta\downarrow0$. The estimate includes all positive continuous spectrum. In particular,

$$
\boxed{
\|P_eM_\alpha P_e\|\le C_R e,
\qquad
B_\alpha(e)^2\le 2C_R^2eH+2C_0^2e^3P_0
\quad\hbox{on }\operatorname{Ran}P_e,
}
\tag{3}
$$

where $B_\alpha(e)=P_eM_\alpha P_e$ and $C_0=\|fP_0\|/3$, $f=r^2/2$. Increasing $C_R$ absorbs the fixed whole-kernel term in the first inequality.

This is a batch-86 derivation, pending independent review. The fixed-rank inputs are the [whole-kernel reduced Hardy hierarchy](binary-improved-threshold-inverse.md#reduced-hardy-estimate), the actual forced complement calculation in [child resolvent regularity](child-resolvent-regularity.md#forced-complement-gain), its established $s=1$ extension in [the child zero resolvent](child-zero-resolvent.md#critical-zero-bound), and the complete current algebra in [the normal-curvature theorem](normal-curvature-threshold-error.md). The deduction is specific to rank two: its retained slow charge is free, its interacting child curvature is zero, and its fast ground line is an exact common kernel.

## Ordered physical input

Put $\rho=(1+r^2)^{1/2}$. The accepted reduced estimates imply

$$
\begin{aligned}
\|\rho^{-s}P_e^+\|&\le C_s e^{s/2},
&&0<s<7/2,\\
\|\rho^{-1}P_h^+H^{-1/2}\|&\le C,
\\
\|\rho^{-s}P_h^+H^{-1/2}\|&\le C_s h^{(s-1)/2},
&&1<s<7/2.
\end{aligned}
\tag{4}
$$

For the last line, apply the reduced Hardy inequality with exponent $s$ to a lower-truncated inverse-input vector. Its right side is $\|\rho^{1-s}Q_\alpha P_h^+H^{-1/2}v\|$. The charge sign is a norm-one operator commuting with the positive spectral interval, so the first line at exponent $s-1$ bounds it. No spatial weight is commuted through a spectral projection.

In an original chart use the notation

$$
v_j=U_j\zeta_ja_ju,\qquad
\eta_j=\sigma_jJ_j^*v_j,\qquad
w_j=\sigma_j(1-J_jJ_j^*)v_j,\qquad
s_j=A_{t_j}J_j.
\tag{5}
$$

Here $B_j$ is the actual slow radius. Both endpoints of the physical squeeze kernel retain the original fast gate. Its exact Gaussian identity is $J_j^*s_j=0$, and $\|s_j\|\le C_R$. The rank-two exterior has no removed common-band transition; fixed compact collars are kept throughout.

The accepted forced charge calculation at $s=1$, applied to the actual equation $Q_\alpha u=g$ with $g=Q_\alpha u$, gives

$$
\begin{aligned}
\sum_j\bigl(
\|B_j^{1/2}w_j\|^2+\|\nabla_bw_j\|^2
+\|B_j^{-1}\eta_j\|^2+\|B_j^{-1}\nabla_b\eta_j\|^2
\bigr)
&\le C_R\|H^{1/2}u\|^2,\\
\|\rho_\oplus^{1/2}d[u]\|
&\le C_R\|H^{1/2}u\|,
\qquad u\perp\operatorname{Ran}P_0.
\end{aligned}
\tag{6}
$$

The vector $d[u]$ is the complete original discard. To obtain (6), the forced right side is $\|\rho^{-1}u\|+\|Q_\alpha u\|$, and reduced Hardy bounds it by $C\|H^{1/2}u\|$. The proof uses the actual weak Hamiltonian equation with form-dual forcing $Q_\alpha g$; it requires no derivative of $g$. The compact-line normal form also controls its full ordinary gradient and bosonic potential. Its transfer to the original Gaussian line retains exponentially small Gaussian columns and their derivatives. Their fixed weighted norms are bounded by $\|\rho^{-1}u\|$.

This use of the $s=1$ forced estimate is legitimate for every reduced form vector. It is stronger than substituting the generic higher-rank quantity $\mathcal J_0$, which contains an unnecessary inverse-half-radius mass term at rank two.

## Direct Hamiltonian normal estimate

For $u\in D(H)$ define

$$
\begin{aligned}
K(u)&=\|\rho^{-1/2}u\|
+\left(\frac1{16}\sum_{\beta=1}^{16}
\|\rho^{-1/2}Q_\beta u\|^2\right)^{1/2},\\
A(u)&=K(u)+\|Hu\|.
\end{aligned}
\tag{7}
$$

The actual normal coefficients obey

$$
\boxed{
\sum_j\left(
\|B_jw_j\|^2+
\|B_j^{1/2}\nabla_bw_j\|^2
\right)\le C_R A(u)^2.
}
\tag{8}
$$

This is the new weighted mapping. It does not assert a weighted norm of $Hu$ or of a positive-weighted $Q_\alpha u$.

Here are the complete changes needed in the existing forced complement argument. The charge product rule, followed by the physical Yukawa lower bound, gives

$$
\int \rho^{-2}\left(|\nabla_Xu|^2+V_B|u|^2\right)
\le C_R K(u)^2,\qquad
\sum_j\left(
\|B_j^{-1/2}\eta_j\|^2+
\|B_j^{-1/2}\nabla_b\eta_j\|^2
\right)\le C_RK(u)^2.
\tag{9}
$$

For the first estimate apply the physical form identity to $\rho^{-1}u$. The negative Yukawa term costs $\|\rho^{-1/2}u\|^2$; the weighted charge and scalar commutator terms are bounded by $K(u)^2$. The second is the original weighted extraction estimate, including its frame and gate terms. The free rank-two slow charge controls the indicated full slow gradient. The sum over charges in (7) avoids an inference from one weighted charge norm to another.

Put $f=Hu$. For a localized scalar multiplier $a$, retain the exact divergence equation

$$
H(au)=af+f_0+\operatorname{div}_X F_1,\qquad
f_0=-\tfrac12\nabla_Xa\cdot\nabla_Xu,\qquad
F_1=-\tfrac12u\nabla_Xa.
\tag{10}
$$

No derivative of $f$ appears. To pay the original fast-gate derivatives, choose the same slightly enlarged tail cutoffs $\theta_j$ as in the forced complement proof, with plateaux covering the actual gate derivative supports. On those tails $V_B\ge c r^2$ at the fixed exterior floor. Scalar IMS applied to $\theta_ja_ju$ has direct source bounded by

$$
|\langle\theta_ja_ju,\theta_ja_jf\rangle|
\le\|r\theta_ja_ju\|\,
\|r^{-1}\theta_ja_jf\|.
\tag{11}
$$

The first factor is absorbed by the tail potential. The root derivative costs $\|\rho^{-1}u\|^2$. The fast derivative-shell mass is bounded by $\int\rho^{-2}V_B|u|^2$, already in (9). The linear Yukawa loss is absorbed at the same fixed floor. Consequently the actual tail test retains both

$$
\sum_j\left(
\|r\theta_ja_ju\|^2+
\|\mathbf1_{\operatorname{supp}d\zeta_j}\nabla_X(a_ju)\|^2
\right)\le C_R A(u)^2.
\tag{12}
$$

This is the old tail test at $s=1/2$, whose radial multiplier is one. Equations (9) and (12) pay the complete root and fast-gate divergence terms in (10):

$$
\sum_j\left(\|f_{0,j}\|^2+\|B_j^{1/2}F_{1,j}\|^2\right)
\le C_R A(u)^2.
\tag{13}
$$

Use the original compact fast line $J_{\rm c}$ temporarily and write its complement as $v=(1-J_{\rm c}J_{\rm c}^*)u_j$. Its restricted physical Hamiltonian form satisfies $q_H[v]\ge c\|B^{1/2}v\|^2$ and controls the ordinary gradient and bosonic potential. Test its actual equation with $m_T(B)^2v$, where $m_T\uparrow B^{1/2}$ and $|dm_T|\le CB^{-1/2}$. Set $X_T=q_H[m_Tv]^{1/2}$. The direct source now has the crucial estimate

$$
|\langle m_T^2v,f_j\rangle|
\le\|B^{1/2}m_Tv\|\,
\|m_TB^{-1/2}f_j\|
\le C X_T\|f_j\|.
\tag{14}
$$

The divergence sources are bounded by (13) times $X_T$. The scalar derivative of $m_T$ is paid by (9). The mixed retained-normal terms use exactly the old two ordered column and row estimates at $s=1/2$:

$$
\begin{aligned}
\|B^{1/2}\mathfrak B_\beta\eta\|_{\rm rms}
&\le C\left(\|B^{-1/2}\eta\|
+\|B^{-1}\nabla_b\eta\|\right),\\
\|B^{1/2}J_{\rm c}^*D_\beta(m_T^2v)\|_{\rm rms}
&\le C R^{-1/2}X_T.
\end{aligned}
\tag{15}
$$

The diagonal slow term is free and uses (9). There is no interacting-child curvature column at rank two. Thus the same complement form expansion gives $X_T^2\le C_RA(u)X_T+C_RA(u)^2$. Closure and Fatou prove (8) for the compact line.

The compact-to-Gaussian difference and its first derivatives have arbitrarily high inverse-radius Gaussian bounds. Multiplication by $B$ in the normal norm and by $B^{1/2}$ in its slow gradient therefore leaves an error bounded by $C_R\|\rho^{-1/2}u\|$, after taking a sufficiently high fixed Gaussian power. This proves (8) for the original $w_j$ in (5). Every fixed root collar has an ordinary local graph bound from (7). The original normal vector need not remain hard supported, and no such support is assigned to it.

For $u=P_e^+a$, all sixteen charges preserve the same physical interval. Equation (4) therefore gives

$$
A(P_e^+a)
\le C_R(e^{1/4}+e^{3/4}+e)\|a\|,
\qquad
\boxed{\left(\sum_j\|B_jw_j[P_e^+a]\|^2\right)^{1/2}
\le C_Re^{1/4}\|a\|.}
\tag{16}
$$

## Actual squeeze column

The exact polarized version of the physical normal-leg identity is

$$
\langle u,\mathcal C_Rv\rangle
=-\frac32\sum_j\left(
\langle s_j\eta_j[u],w_j[v]\rangle+
\langle w_j[u],s_j\eta_j[v]\rangle
\right).
\tag{17}
$$

Its gate factors are precisely those in (5). In particular no retained-retained term is introduced by replacing the actual gated kernel with an ungated model. If the compact line is used in proving estimates, its Gaussian transfer is paid before (17) is evaluated.

Take $u=P_e^+a$ and $v=P_{[\delta,h]}H^{-1/2}b$. Weighted contraction, (4), (6) and (16) give the four ordered bounds

$$
\begin{aligned}
\|(B_j^{-1/2}\eta_j[u])_j\|&\le C_Re^{1/4}\|a\|,&
\|(B_j^{1/2}w_j[v])_j\|&\le C_R\|b\|,\\
\|(B_jw_j[u])_j\|&\le C_Re^{1/4}\|a\|,&
\|(B_j^{-1}\eta_j[v])_j\|&\le C_R\|b\|.
\end{aligned}
\tag{18}
$$

Each orientation in (17) now has its own valid weight split. Letting $\delta\downarrow0$ proves

$$
\boxed{
\|P_e^+\mathcal C_RP_h^+H^{-1/2}\|\le C_Re^{1/4},
\qquad
\|P_e^+\mathcal C_RP_h^+\|\le C_Re^{1/4}\sqrt h.
}
\tag{19}
$$

The limits are bounded extensions: the weighted input rows in (18) are Cauchy because their differences are bounded by the norm of the corresponding input spectral slice. There is no assertion that $H^{-1/2}P_h^+$ itself is bounded.

The weak charge commutator is now an actual bounded ordered compression. Commuting the physical charge only with its own spectral projections gives

$$
\boxed{
\|P_e^+\,i[Q_\alpha,\mathcal C_R]\,P_h^+H^{-1/2}\|
\le C_Re^{1/4}(\sqrt e+\sqrt h)
\le 2C_Re^{3/4}.
}
\tag{20}
$$

No charge-domain invariance under $\mathcal C_R$ is needed: both terms are defined by the original weak current pairing. In the second term $Q_\alpha H^{-1/2}$ is the bounded charge sign, and the second estimate of (19) is used. Ground vectors are not included in (19); $P_0\mathcal C_R=0$ is not assumed.

## Complete current remainder

The original rank-two current identity, with its zero interacting-child sum, is

$$
M_\alpha[u,u]
=\tfrac13\mathfrak c_{\mathcal C_R,\alpha}[u,u]
+M_\alpha[a_{0,R}u,a_{0,R}u]
-\tfrac13\mathcal E_{2,R,\alpha}[u].
\tag{21}
$$

The complete reduced remainder is actually bounded by the physical energy:

$$
\boxed{
|\mathcal E_{2,R,\alpha}[u]|
+|M_\alpha[a_{0,R}u,a_{0,R}u]|
\le C_R\|H^{1/2}u\|^2,
\qquad u\perp\operatorname{Ran}P_0.
}
\tag{22}
$$

This follows by applying the stronger $s=1$ budget (6) to the actual terms, rather than polarizing the generic $\mathcal J_0$ estimate. The relevant term-by-term bounds are as follows.

* The compact-line normal form at $s=1$ controls its full gradient, bosonic potential and half-radius norm by $\|H^{1/2}u\|$. Gaussian transfer preserves this bound for the original normal coefficient. Hence its physical quadratic multiplier pairing is $O(q_H[u])$. In the exact finite-rank feedback, the fast row costs $B^{1/2}$, the static row $B^{-1}$ and the derivative row $B^{-3/2}\nabla_b$; all pairings with the bounded squeeze row are $O(q_H[u])$ by (6). The rank-two exterior has no nonzero removed common-band term.
* The exact retained-normal Euler column has no slow curvature. Its remaining norm is at most $C_R(\|B^{-1}\eta\|+\|B^{-3/2}\nabla_b\eta\|)$. Equation (6) bounds this and the matching normal coefficient by $C_R\|H^{1/2}u\|$.
* On the original fast tail, retain the potential term in the $s=1$ multiplier test. It gives both $\|\rho^{1/2}y_f\|$ and $\|\rho^{-1/2}M_\alpha y_f\|$ at most $C_R\|H^{1/2}u\|$. Their pairing bounds the full actual tail curvature. This uses $M_\alpha^2=V_BI$ and the physical tail coercivity, with every original gate term retained.
* The complete scalar patch and cutoff current have the established order-four retained term and the row factorization through the same $d[u]$. Their bound is $C_R(\|\rho^{-2}u\|^2+\|\rho^{-3/2}u\|\,\|\rho_\oplus^{1/2}d[u]\|)$, which is $O(q_H[u])$ by Hardy and (6).
* The retained core has bounded radius and multiplier $O(r^2)$. Its quadratic form is bounded by $C_R\|\rho^{-1}u\|^2$.

These are all terms of the complete error in (21), including its original physical patch. The weighted normal-tail assertion in the third item follows from the same forced test that proves (6): its nonnegative potential term is retained instead of only its weaker gap mass. No signed physical term is removed.

By scaled polarization, (22) is a two-charge bilinear bound. Consequently the reduced Hermitian form $\mathcal R_\alpha=P_+a_{0,R}M_\alpha a_{0,R}P_+-P_+\mathcal E_{2,R,\alpha}P_+/3$ has the energy-space representation

$$
\mathcal R_\alpha=H^{1/2}K_\alpha H^{1/2},\qquad
\|K_\alpha\|\le C_R,\qquad
\|P_e^+\mathcal R_\alpha P_h^+H^{-1/2}\|
\le C_R\sqrt e.
\tag{23}
$$

This is a statement about the remainder, not an all-form energy bound for $M_\alpha$. The bounded squeeze current in (21) remains present on arbitrary reduced form vectors, consistently with the known positive-child saturation packets.

Combining (20), (21) and (23) proves the positive-output part of (2):

$$
\|P_e^+M_\alpha P_h^+H^{-1/2}\|
\le C_R(\sqrt e+e^{3/4})\le C'_R\sqrt e.
\tag{24}
$$

## Whole zero kernel

The actual quadratic Ward identity and whole-kernel moment give

$$
M_\alpha P_0=\tfrac13Q_\alpha HfP_0,\qquad
P_0M_\alpha P_0=0,\qquad \|fP_0\|<\infty.
\tag{25}
$$

Taking the adjoint before inserting the inverse input is essential. With the bounded positive charge sign $S_\alpha=Q_\alpha H^{-1/2}P_+$, the two different ground estimates are

$$
\begin{aligned}
\|P_0M_\alpha P_h^+H^{-1/2}\|
&=\tfrac13\|P_0fH S_\alpha P_h^+\|
\le C_0h,\\
\|P_eM_\alpha P_0\|&\le C_0e^{3/2}.
\end{aligned}
\tag{26}
$$

Equations (24) and (26) prove (2) on the full output interval, without a parity restriction or a chosen zero vector. For $z\in\operatorname{Ran}P_e$, split its positive and zero inputs. Equation (2), followed by $(a+b)^2\le2a^2+2b^2$, gives the second assertion of (3).

The new result supplies the rank-two instance of the missing positive-energy column target in [bounded-child massive current](bounded-child-mass-current.md#a-sufficient-missing-bfss-column-estimate). Tensor anticommutation can therefore use the total child energy in place of a bare number of dimers. Applying this to an increasing-rank physical state still requires its actual terminal row, complete source/current estimates, and signed-current control of any omitted high-rank labels. No such capture is proved here.

## Provenance

The unit entry was reread in full. A focused helper developed the direct Hamiltonian complement test and its original-gate bookkeeping; the route lead assembled the complete current remainder and whole-kernel column. The existing fixed-rank source and normal algebra were used at their stated scope without a broad independent audit. Only this research unit and temporary resources were used. The Markdown style skill is applied. This new exploration remains pending independent review; no older proof, shared metadata or commit was changed.
