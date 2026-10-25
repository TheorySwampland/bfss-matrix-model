# Physical energy control of wrong spin polarization

Batch-98 update: the [intermediate response theorem](point-intermediate-spin-response.md) constructs a genuine grade-eight whole-atom channel across every intertwiner multiplicity and retains its actual weighted source coefficient. At least $1/512$ of squared symmetric-source norm lies outside that channel, but may remain in other wrong responses. Mandatory row components cancel from the full residual; the surviving physical principal coefficient depends on momentum Gram shape even on the Gauss constraint.

## Result and scope

The complete all-minus charge sector has a genuine near-energy width gain and a moment-free graph bound for its quadratic-position response. The bounded pure wrong-polarization column has no off-atom response in that sector. The other fifteen wrong sectors remain present in an explicit matrix of physical energy measures. That matrix gives a quantitative conditional capture bound after optimizing one bounded spin representative; no unconditional resonant capture is obtained.

Use the actual primitive point multiplet and notation of [the complete spin correlation](point-resonant-spin-correlation.md):

$$
\begin{gathered}
H\Psi=E\Psi,\qquad E=q^2>0,\qquad
Q_\alpha\Psi=q\Psi\Gamma_\alpha,\qquad
\|\Psi\|_{\rm col}=1,\\
\mathcal C=2I-\tfrac14\mathcal B_2,
\qquad
\mathcal D=7\mathcal B_2+3\mathcal B_3-28I,
\qquad U_C=\mathcal C\Psi,\quad U_D=\mathcal D\Psi,\\
\mathcal Y=\mathscr PU_C,
\qquad U_0=P_0U_C,
\qquad
m=\operatorname{av}_\alpha M_\alpha\Psi\Gamma_\alpha,
\qquad s=\sqrt H.
\end{gathered}
\tag{1}
$$

The projection $\Pi_j$ selects all positive-energy joint charge sectors with $j$ negative signs; $\Pi_0=\mathscr P$ and $\Pi_-:=\Pi_{16}$. The physical zero atom is separate. Let $P_E$ be the whole atom at $E$, $f=r^2/2$, $d=N^2-1$, and

$$
U_-=\Pi_-U_C,\qquad
m_-=\Pi_-m,\qquad
F_-=(I-P_E)\Pi_-f\Psi,
\qquad
M_N^2=\frac{81}{4}d^2-4.
\tag{2}
$$

The main new spectral identities and graph bounds are

$$
\boxed{
\begin{gathered}
m_-=-\frac{s-q}{3}U_-,
\qquad
\Pi_-U_D=P_E\Pi_-U_D,\\
F_-=(s+q)^{-2}(I-P_E)U_-,\\
\|F_-\|\le\frac{M_N}{E},\qquad
\|\sqrt H F_-\|\le\frac{M_N}{4q},\qquad
\|HF_-\|\le M_N.
\end{gathered}
}
\tag{3}
$$

These concern the actual physical energy calculus and retain the entire $E$ atom. No parity or Spin(9) type is excluded. In the mass window $E\in[a_0/(2N),b_0/(2N)]$, the three graph bounds are respectively $O(N^3)$, $O(N^{5/2})$ and $O(N^2)$, without any upper position moment. The original existence question remains unresolved; these batch-97 conclusions await separate review.

## The all-minus energy law

The projected spin commutator used for the resonant bounded source can also be evaluated on $\Pi_-$. Its defining charge identity is $\Pi_-Q_\alpha=-s\Pi_-\mathsf R_\alpha$, with $\mathsf R_\alpha T=T\Gamma_\alpha$. For $\alpha\ne\beta$, the actual point equation gives

$$
\Pi_-[Q_\alpha,S_I]\Psi\Gamma_\beta
=(s-q)\Pi_-S_I\Psi\Gamma_\alpha\Gamma_\beta.
\tag{4}
$$

The same complete two-form and three-form gamma sums as in the bounded spin theorem therefore yield

$$
\begin{aligned}
(q-s)\Pi_-\mathcal B_2\Psi
&=\Pi_-(20D_{\rm av}+8m)=-12m_-,\\
(q-s)\Pi_-\mathcal B_3\Psi
&=-28\Pi_-D_{\rm av}=28m_-.
\end{aligned}
\tag{5}
$$

Here $D_{\rm av}=q\Psi-m$ and $\Pi_-\Psi=0$. Since $\Pi_-\mathcal B_2\Psi=-4U_-$, the first line proves the first identity of (3), including its zero prefactor on the whole $E$ atom. Combining both lines gives $(s-q)\Pi_-U_D=0$. The kernel of $s-q$ is exactly $P_E$, proving the second identity of (3). No division by $s-q$ is used on the atom.

For the smooth relative-energy filter, assume $0\le\chi_\delta\le1$ and support in $|H/E-1|\le2\delta$, with $0<\delta\le1/4$. Set

$$
c_\delta=\frac{2\delta}{3(1+\sqrt{1-2\delta})}.
\tag{6}
$$

The lower endpoint of this window gives the larger value of $|s-q|$. Consequently

$$
\boxed{
\begin{aligned}
\|\chi_\delta(H/E)m_-\|
&\le c_\delta q\|\chi_\delta(H/E)U_-\|
\le c_\delta qM_N,\\
\operatorname{Re}\langle\chi_\delta U_-,\chi_\delta m_-\rangle
&=-\frac13\int\chi_\delta(\lambda/E)^2
(\sqrt\lambda-q)\,d\nu_{U_-}(\lambda).
\end{aligned}
}
\tag{7}
$$

This is an $O(\delta qd)$ bound for the actual averaged curvature in the complete all-minus sector. Its signed covariance is nonpositive above $E$, nonnegative below $E$, and zero at the atom. Its absolute size in the displayed window is at most $c_\delta qM_N^2=O(\delta qd^2)$. The spin column $U_-$ itself has not been shown small in that window.

The [quadratic Ward primitive](point-quadratic-ward-resonance.md#physical-joint-polarization) gives the independent full-sector identity

$$
m_-=-\frac{(s-q)(s+q)^2}{3}\Pi_-f\Psi.
\tag{8}
$$

Combining (8) with (3) identifies the off-atom vectors. The cancellation of $s-q$ uses its exact kernel; it is not an estimate on the unbounded inverse $(s-q)^{-1}$. The resulting multiplier $(s+q)^{-2}$ is bounded by $E^{-1}$, and

$$
\sup_{s\ge0}\frac{s}{(s+q)^2}=\frac1{4q},
\qquad
\sup_{s\ge0}\frac{s^2}{(s+q)^2}=1.
\tag{9}
$$

These prove all three graph estimates in (3). They also directly put this bounded inverse response in $D(H)$. Primitive Schwartz regularity already justifies the preceding polynomial products, and all the energy projections preserve the required closed graphs.

The remaining atom is explicit:

$$
\Pi_-\bigl(U_C-(s+q)^2f\Psi\bigr)
=P_E\Pi_-\bigl(U_C-4Ef\Psi\bigr),
\qquad
A_D:=P_E\Pi_-U_D.
\tag{10}
$$

Neither vector on the right is asserted to vanish. In particular, the result does not delete the all-minus atom from any source norm or normal-energy estimate.

## The remaining covariance

The earlier complete residual identity involves $h=\operatorname{Re}\langle U_C,m\rangle$. The new energy law evaluates one entire wrong-polarization contribution. Its exact full decomposition is now

$$
\boxed{
\begin{aligned}
h={}&\frac13\int(s+q)\,d\nu_{\mathcal Y}
-\frac13\int(s-q)\,d\nu_{U_-}
+\frac q3\|U_0\|^2+h_{\rm mid},\\
h_{\rm mid}
={}&\operatorname{Re}\sum_{j=1}^{15}
\left\langle(I-P_E)\Pi_jU_C,\Pi_jm\right\rangle.
\end{aligned}
}
\tag{11}
$$

Here an integral written with $s$ means $s=\sqrt\lambda$ in the physical spectral measure. The whole $E$ atom makes no contribution to the last line because $P_Em=q\Psi/3$. Its spin-column norm remains in the other estimates. Equation (7) controls the all-minus part of (11) in a shrinking window; the fifteen intermediate sectors retain the unsigned covariance $h_{\rm mid}$.

## Physical energy of the pure wrong column

The bounded column $U_D$ is entirely in positive wrong polarization. Its nested spin commutators have an additional cancellation:

$$
\begin{gathered}
\operatorname{av}_\alpha
[Q_\alpha,[\mathsf R_\alpha,\mathcal D]]\Psi=14q\Psi,
\qquad
\operatorname{av}_\alpha
[\mathsf R_\alpha,[\mathsf R_\alpha,\mathcal D]]
=\tfrac12\mathcal D+14I,\\
\boxed{
\operatorname{av}_\alpha
(Q_\alpha-q\mathsf R_\alpha)
[\mathsf R_\alpha,\mathcal D]\Psi
=-\tfrac q2U_D.
}
\end{gathered}
\tag{12}
$$

The first line follows from $7(5D_{\rm av}+2m)+3(-7D_{\rm av})=14q\Psi$. The curvature covariance cancels in this vector identity. For any bounded energy filter $\chi$, let $Z_{C,\alpha}=(Q_\alpha-q\mathsf R_\alpha)U_C$. Moving the self-adjoint charge difference in the actual graph pairing gives

$$
\operatorname{av}_\alpha
\left\langle\chi Z_{C,\alpha},
\chi[\mathsf R_\alpha,\mathcal D]\Psi\right\rangle
=-\frac q2\langle\chi U_C,\chi U_D\rangle.
\tag{13}
$$

Thus even the energy-resolved covariance with this one wrong column has a specified normal-residual cost. The identity does not say that $U_D$ spans the entire wrong response.

Define the actual normal operator and its scalar coefficients by

$$
\mathcal N_q=\operatorname{av}_\alpha
(Q_\alpha-q\mathsf R_\alpha)^2,
\qquad
n_j(s)=(s-q)^2+\frac{jqs}{4}.
\tag{14}
$$

For every $j\ge1$ and $s\ge0$, $n_j(s)\ge(s^2+q^2)/8$: the worst case is $j=1$, and $qs/(s^2+q^2)\le1/2$. Therefore the complete wrong column obeys the physical energy comparison

$$
\boxed{
g_D^2:=\operatorname{av}_\alpha
\|(Q_\alpha-q\mathsf R_\alpha)U_D\|^2
\ge\frac18\left(\|H^{1/2}U_D\|^2+E\|U_D\|^2\right).
}
\tag{15}
$$

All intermediate sectors and the whole $E$ atom are included. The separate zero contribution is exactly absent. This is stronger than retaining only a scalar gap times $\|U_D\|^2$ when its actual energy moment is large.

## The full energy Gram and a conditional capture bound

For $a,b\in\{C,D\}$, define finite matrix-valued physical measures, including their cross entries, by

$$
\nu_{j,ab}(B)
=\langle\Pi_jU_a,\mathbf1_B(H)\Pi_jU_b\rangle,
\qquad B\subset(0,\infty).
\tag{16}
$$

Each $2\times2$ matrix $\nu_j(B)$ is positive semidefinite. The three actual Gram matrices used below are

$$
\boxed{
\begin{aligned}
S_{ab}&=\langle U_a,U_b\rangle
=\sum_{j=0}^{16}\int d\nu_{j,ab}
+\delta_{aC}\delta_{bC}\|U_0\|^2,\\
T_{ab}&=\langle H^{1/2}U_a,H^{1/2}U_b\rangle
=\sum_{j=0}^{16}\int\lambda\,d\nu_{j,ab},\\
G_{ab}&=\operatorname{av}_\alpha
\langle(Q_\alpha-q\mathsf R_\alpha)U_a,
(Q_\alpha-q\mathsf R_\alpha)U_b\rangle\\
&=\sum_{j=0}^{16}\int n_j(\sqrt\lambda)\,d\nu_{j,ab}
+E\delta_{aC}\delta_{bC}\|U_0\|^2.
\end{aligned}
}
\tag{17}
$$

These formulas state the full physical energy moments; no unspecified “paid” norm replaces them. The $j=0$ row and column involving $D$ vanish. The $j=16$ entries involving $D$ have only their whole-$E$ atom by (3). More explicitly,

$$
\begin{aligned}
S_{DD}&=\sum_{j=1}^{15}\int d\nu_{j,DD}+\|A_D\|^2,\\
T_{DD}&=\sum_{j=1}^{15}\int\lambda\,d\nu_{j,DD}+E\|A_D\|^2,\\
G_{DD}&=\sum_{j=1}^{15}\int n_j(\sqrt\lambda)\,d\nu_{j,DD}
+4E\|A_D\|^2,\\
G_{CD}&=\sum_{j=1}^{15}\int n_j(\sqrt\lambda)\,d\nu_{j,CD}
+4E\langle P_EU_-,A_D\rangle.
\end{aligned}
\tag{18}
$$

Every intermediate atom is still part of its integral. In particular, the $j$th sector at $E$ has normal weight $jE/4$, not zero.

Assume in addition that $\chi_\delta=1$ on $|H/E-1|\le\delta$, and set $a_\delta=(\sqrt{1+\delta}-1)^2$. Since $\mathscr PU_D=P_0U_D=0$, every actual vector $U_C+tU_D$, $t\in\mathbb C$, has the same filtered resonant source. The normal-operator comparison gives

$$
\|\chi_\delta(H/E)\mathcal Y\|^2
\ge\|U_C+tU_D\|^2
-\frac{\langle U_C+tU_D,\mathcal N_q(U_C+tU_D)\rangle}
{a_\delta E}.
\tag{19}
$$

If $U_D\ne0$, define $A_\delta=G_{DD}/(a_\delta E)-S_{DD}$. Equation (15) proves the strictly positive lower bound

$$
A_\delta
\ge\frac{T_{DD}}{8a_\delta E}
+\left(\frac1{8a_\delta}-1\right)S_{DD}>0.
\tag{20}
$$

Optimizing the finite quadratic expression in (19) therefore yields the explicit improvement

$$
\boxed{
\|\chi_\delta(H/E)\mathcal Y\|^2
\ge S_{CC}-\frac{G_{CC}}{a_\delta E}
+\frac{|S_{CD}-G_{CD}/(a_\delta E)|^2}
{G_{DD}/(a_\delta E)-S_{DD}}.
}
\tag{21}
$$

If $U_D=0$, omit the last term; its cross entries then vanish. Equation (21) controls one actual wrong direction using its complete energy moment. Its entries have not been shown to give a positive right side uniformly in the mass window. In particular, it does not eliminate the intermediate covariance in (11).

## A symmetric spin representative with a spectral gap

There is an additional bounded representative with the same resonant and zero response:

$$
\mathcal C_*:=\mathcal C+\frac1{16}\mathcal D
=\frac14I+\frac3{16}(\mathcal B_2+\mathcal B_3),
\qquad
\mathscr P\mathcal C_*\Psi=\mathcal Y,
\quad P_0\mathcal C_*\Psi=U_0.
\tag{22}
$$

Its finite spin spectrum can be controlled before the physical energy projection. Retain the bounded operators $K_A=\sum_\alpha\theta_\alpha^A\mathsf R_\alpha$ from the preceding note and put $K^2=\sum_AK_A^2$. Their exact completeness identity is

$$
K^2=8dI+2(\mathcal B_2+\mathcal B_3).
\tag{23}
$$

To determine its spectrum, let $F_{\rm par}$ be physical fermion parity and introduce auxiliary Majorana operators on the ambient fermion/right column space:

$$
\chi_{A\alpha}=\theta_\alpha^A,\qquad
\chi_{0\alpha}=\frac1{\sqrt2}F_{\rm par}\mathsf R_\alpha,
\qquad
\{\chi_{a\alpha},\chi_{b\beta}\}
=\delta_{ab}\delta_{\alpha\beta}I.
\tag{24}
$$

The CAR follow because physical parity anticommutes with every physical fermion and commutes with right multiplication. This is a finite-dimensional auxiliary realization, tensored with the bosonic identity; it does not change the Hamiltonian or its physical domain. Set

$$
L_{ab}=i\sum_{\alpha=1}^{16}\chi_{a\alpha}\chi_{b\alpha}
\quad(a\ne b),
\qquad
L_{A0}=\frac i{\sqrt2}K_AF_{\rm par},
\qquad
K^2=2\left(C_{\mathfrak{so}(d+1)}-C_{\mathfrak{so}(d)}\right).
\tag{25}
$$

Here the Casimirs are sums of squares of the standard coordinate-plane generators. The last identity is their exact chain difference, since $L_{A0}^2=K_A^2/2$.

The color representation in (25) is tensorial, which is essential for its arithmetic. Pair the sixteen real flavors into eight complex modes:

$$
\begin{gathered}
c_{ak}=\frac{\chi_{a,2k-1}+i\chi_{a,2k}}{\sqrt2},
\qquad k=1,\ldots,8,\\
L_{ab}=i\sum_{k=1}^8
(c_{ak}^*c_{bk}-c_{bk}^*c_{ak}),
\qquad
\mathcal F_{\rm aux}\simeq
\Lambda(\mathbb C^{d+1}\otimes\mathbb C^8).
\end{gathered}
\tag{26}
$$

The vacuum is fixed and the action descends to $SO(d+1)$. Arbitrary spectator Clifford multiplicity is allowed. Thus no spinorial color highest weights occur. In the standard coordinate normalization, an integral orthogonal highest weight has Casimir $\sum_i\lambda_i(\lambda_i+n-2i)\in\mathbb Z$. The two chain Casimirs commute and decompose simultaneously. Their difference is nonnegative by (25), proving

$$
\boxed{
\sigma(K^2)\subset2\mathbb Z_{\ge0}.
}
\tag{27}
$$

Now set $A=16\mathcal C_*=\mathcal D+16\mathcal C$. Equations (23) and (27) give the ambient operator inequality

$$
\begin{gathered}
A=\tfrac32K^2-12dI+4I,
\qquad \sigma(A)\subset3\mathbb Z+1,\\
\boxed{A^2+A-2I\ge0,\qquad
\sigma(\mathcal C_*)\cap(-1/8,1/16)=\varnothing.}
\end{gathered}
\tag{28}
$$

Although the individual auxiliary color generators need not preserve the original Gauss constraint, $K^2$, $A$ and $\mathcal C_*$ do preserve it. The ambient inequality therefore restricts to the physical Hilbert space. All these constant operators also preserve primitive Schwartz regularity.

The actual point identities $\langle\mathcal B_2\rangle=8$ and $\langle\mathcal B_3\rangle=-28/3$ imply $\langle A\rangle=0$. Applying (28) to the normalized point column yields the improved full-response baseline

$$
\boxed{
\begin{aligned}
\|\mathcal C_*\Psi\|^2&\ge\frac1{128},\\
\|\mathcal Y\|^2+\|U_0\|^2
+\left\|(P_+-\mathscr P)U_C+\frac1{16}U_D\right\|^2
&=\|\mathcal C_*\Psi\|^2\ge\frac1{128}.
\end{aligned}
}
\tag{29}
$$

This inequality keeps the wrong-polarization combination explicitly. It can be used as the baseline for the same normal-energy comparison, but it does not put the variance into the resonant source. In particular, the spectral gap in (28) is a finite spin gap, while (3), (15), and (17)--(21) concern physical energy; these roles are distinct.

## Remaining question and provenance

The all-minus sector now has the actual width gain (7), graph control (3), and a pure-wrong response supported only at the whole $E$ atom. The energy Gram (17)--(18) retains the fifteen intermediate wrong sectors and every atom, and (21) gives an explicit conditional improvement for the two bounded spin observables. The symmetric representative supplies the full-variance lower bound (29). The missing control is still the intermediate wrong-polarization covariance and the size of the actual normal-energy Gram relative to $\delta^2E$. No positive near-energy resonant capture, exterior occupation, or answer to the original existence question is claimed.

The unit entry was reread in full and the current status consulted. The Markdown style skill remains applied. Accepted own-unit inputs are the full physical charge representation, primitive Schwartz domain, quadratic Ward primitive, spin commutator coefficients, and complete pure-wrong column. Three focused helpers derived the all-minus law, normal-energy Gram comparison, and auxiliary color-Casimir spectrum. The route lead assembled the energy-measure statement and its scope. Only this new own-unit note is written. No unchanged proof is broadly re-audited, and no external search, other research unit, forum, AGENTS2.md, shared metadata or commit is used.
