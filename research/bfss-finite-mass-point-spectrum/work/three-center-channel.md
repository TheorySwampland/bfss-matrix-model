# Three-center channel

## Result

The fully separated $SU(3)$ valley admits a direct simultaneous extraction whose compressed physical charge is exactly the free Cartan charge. Its compact normal complement has an actual Hamiltonian gap of order the total radius. Applying the eigenstate multiplier argument gives a normal discard with radius weight $3/2$ and a projected source with weight $5/2$.

There is also a stronger comparison for coefficients extracted from the same physical vector. On a regular overlap, a direct simultaneous coefficient and a nested binary coefficient differ by a vector with radius weight $3/2$. The slow-coordinate displacement is paid by the weighted physical gradient, which is finite on the physical form domain. Consequently, multiplying this difference by a chart derivative of order $1/\rho$ produces a source of weight $5/2$. This cancels the auxiliary angular chart interfaces without assuming that the fully broken forest subframe is Parseval.

The resulting free equation retains one explicit interface term on the genuine $2+1$ neck. It is expressed using the actual nested coefficient there. A first-moment estimate for that neck would imply the first moment throughout the three-center region. The present argument does not supply the neck estimate: its child radius grows proportionally to the total radius, so a fixed-child-radius propagation theorem is insufficient. Written 2026-10-12, seventeenth batch.

The eighteenth-batch [Coupled channel propagation](coupled-channel-propagation.md) proves that actual neck estimate through a common convex Graf field, the weighted direct/nested graph comparison, and normalized local-current matching. Together with the physical reconstruction here, it gives the full SU(3) first moment and finite total point multiplicity on compact positive energy intervals. No zero-energy or rank uniformity is asserted.

The local charge calculation below was developed with the `three_center_normal` subagent. The analytic multiplier input is [Eigenstate fast source](eigenstate-fast-source.md); the commuting vacuum and exact slice-transition input are [Forest ground overlap](forest-ground-overlap.md).

## Regular cone

Work on the labeled Cartan cover, with the fixed Cartan Clifford module and honest Weyl action from [Forest ground overlap](forest-ground-overlap.md#weyl-convention-and-hierarchy). Write

$$
b=(b^1,b^2,b^3),\qquad \sum_a b^a=0,\qquad
\rho^2=\sum_a|b^a|^2,\qquad r_{ab}=|b^a-b^b|.
\tag{1}
$$

For fixed $0<\kappa<1/10$, use the regular cone

$$
\mathcal R_\kappa=\{\rho>R,\ \min_{a<b}r_{ab}>\kappa\rho\}.
\tag{2}
$$

All constants in this note may depend on $\kappa$ and fixed tube widths. No rank-uniform assertion is made.

Choose finitely many fixed spatial axes so that on each angular chart one axis $e$ satisfies

$$
|(b^a-b^b)_e|\ge c\kappa\rho\qquad(a<b).
\tag{3}
$$

To construct the cover, the measure of $\{e\in S^8:|e\cdot n|<a\}$ is at most $C_9a$ for every unit $n$. Three such strips cannot cover the sphere when $a$ is sufficiently small. A finite net, followed by enlargement of the resulting collars, gives (3) with fixed axes. There is no requirement that these axes be the original nine coordinate axes.

Diagonalize $X_e$ and write $X=b+t$, where $b$ is Cartan and $t_e=0$. Flatten the exact density

$$
j_e(b)=\prod_{a<b}|(b^a-b^b)_e|^2.
\tag{4}
$$

The exact slice unitary, including its fermionic gauge action and positive half-density, is denoted $U_e$. Fix a fast gate equal to one for $|t|\le1$ and zero for $|t|\ge2$; an additional hard tube has radius $h>4$.

Whenever a physical cutoff is needed outside the fixed fast tube, extend the angular chart with a smooth factor imposing $\rho\asymp r=|X|$. Such a factor can equal one on the fixed tube for all sufficiently large $R$. Together with (3), this gives bounded physical chart differentials and physical cutoff derivatives $O(1/r)$ on their supports. It also gives the exact potential lower bound

$$
V(X)\ge c_\kappa r^2|t|^2,
\tag{5}
$$

because the terms $[X_e,X_i]$ alone have this lower bound. The extension matters for a tail argument: comparability between $\rho$ and $r$ must not be assumed on an unrestricted axial fast fiber.

## Simultaneous normal line

The frozen fast charge is the graded sum of the three exact pair charges. Its normalized common vacuum is the product of the pair vacua at the actual differences $b^a-b^b$, pulled to the axial slice with the positive normal half-density. Let $J\eta=\chi_b\eta$ and $P=JJ^*$. Then

$$
E_\alpha(b)\chi_b=0,\qquad
H_f=\frac1{16}\sum_\alpha E_\alpha^2\ge c_\kappa\rho(1-P),
\tag{6}
$$

and

$$
\||t|^m\chi_b\|_f\le C_m\rho^{-m/2},\qquad
\|\partial_b\chi_b\|_f\le C_\kappa\rho^{-1},\qquad
\||t|\partial_b\chi_b\|_f\le C_\kappa\rho^{-3/2}.
\tag{7}
$$

The vacuum is torus neutral and fast even. The real pair determinant section and positive Gaussian have zero Berry form. Associativity of the three pair factors is exact at the commuting tuple; it is not an approximation by three oscillators at binary block-mean frequencies.

Here is the extra charge calculation needed beyond a binary split. Let $\mathfrak h$ and $\mathfrak n$ be the Cartan and off-diagonal color spaces, respectively. If $n_A$ is an orthonormal basis of $\mathfrak n$, put $w_A=-K_e^{-1}n_A$, with $K_e$ the gauge derivative in the selected axis, and $\lambda_A=\theta_f^A(\gamma^ev)$. The exact reduced charge for a real unit spinor $v$ has the form

$$
Q_v=E_v+D_{C,v}+\mathcal B_{2,h}+\mathcal B_{2,n}
+\mathcal T_n+\sum_\mu C_\mu p_{b_\mu}+\mathcal C_3,
\tag{8}
$$

where

$$
\begin{aligned}
\mathcal B_{2,h}+\mathcal B_{2,n}
&=-\sum_{i<j}\theta(\gamma^{ij}v)\cdot[t_i,t_j],\\
\mathcal T_n
&=-\sum_{A,i\ne e}\lambda_A
\langle\pi_{\mathfrak n}[w_A,t_i],p_{t_i}\rangle,\\
\sum_\mu C_\mu p_{b_\mu}
&=-\sum_{A,i\ne e}\lambda_A
\langle\pi_{\mathfrak h}[w_A,t_i],p_{b_i}\rangle,\\
\mathcal C_3&=\frac12\sum_A\{\lambda_A,G(w_A)\}.
\end{aligned}
\tag{9}
$$

Here $G(w_A)$ is the fermion gauge generator in the exact reduced-charge convention; the final expression includes the spin–density cancellation. The normal component of $[t,t]$, the normal derivative $\mathcal T_n$, and the pure-fast cubic component are present for $SU(3)$ and must be retained.

All their diagonal contributions vanish. The normal quadratic term, $\mathcal T_n$, the pure-fast cubic term, and the slow-derivative coefficient have odd fast fermion parity. For the Cartan quadratic term, each pair position covariance is a symmetric spatial matrix times the identity in its real color plane, so its bracket expectation vanishes. For the mixed cubic term, the commuting pair covariance and $K_e^{-1}$ contract their color complex structures to a scalar; the remaining Cartan action is skew and has zero trace. The Berry term vanishes by the stated real normalized phase. Thus

$$
\boxed{J^*Q_\alpha J=D_{C,\alpha}.}
\tag{10}
$$

The normalized compact line $\chi_h=\zeta_h\chi/\|\zeta_h\chi\|_f$, with a real radial fast cutoff equal to one on the original gate, has the same diagonal cancellation. Its frozen-charge column is a Gaussian tail error. Indeed, the cutoff preserves fast parity, the pair color covariance symmetry, and the real normalized Berry identity. Write $J_h,P_h,Q_h$ for its lift and complementary projections.

For the new normal derivative term,

$$
\operatorname{div}_{t_i}\pi_{\mathfrak n}[w_A,t_i]
=\operatorname{Tr}(\pi_{\mathfrak n}\operatorname{ad}(w_A)|_{\mathfrak n})=0.
\tag{11}
$$

Consequently, its adjoint Gaussian row has the same bound as its column. Since $\|w_A\|=O_\kappa(\rho^{-1})$ and $t\,p_t\chi$ has bounded norm, this bound is $O_\kappa(\rho^{-1})$. Gaussian moments give the same bound for the remaining static terms, while the slow derivative column is $O_\kappa(\rho^{-3/2})$. The complete estimates are

$$
\boxed{
\begin{aligned}
\|Q_hQ_\alpha J_h\eta\|_{\rm rms}
&\le C_\kappa\left(\|\rho^{-1}\eta\|+
\|\rho^{-3/2}\nabla_b\eta\|\right),\\
\|J_h^*Q_\alpha w\|_{\rm rms}
&\le C_\kappa\left(\|\rho^{-1}w\|+
\|\rho^{-3/2}\nabla_bw\|\right),\qquad Q_hw=w.
\end{aligned}}
\tag{12}
$$

There is no internal-curvature feedback term: the entire slow tuple is commuting.

## Physical complement

On $|t|\le h$, write $L_bt=[b,t]+[t,b]$. Equation (3) gives $|L_bt|\ge c_\kappa\rho|t|$, while $|[t,t]|\le C h|t|$. Hence

$$
V(b+t)\ge(1-C_\kappa h/\rho)V_2(b,t).
\tag{13}
$$

The exact eliminated momentum differs from its frozen value by $O_\kappa(t/\rho)(p_b,p_t)+O_\kappa(\rho^{-1})$, including the spin and density terms. Quadratic comparison controls the corresponding kinetic form. Finally, $F(b+t)=F(b)+O(h)$ and $\|F(b)\|\le C\rho$. Combining these statements before estimating the frozen zero-point energy gives

$$
q_H[u]\ge(1-C_\kappa h/\rho)
\left(\frac12\|\nabla_bu\|^2+q_f[u]\right)
-C_{\kappa,h}\|u\|^2.
\tag{14}
$$

For clarity, replacing the kinetic plus quadratic potential by $(1-C h/\rho)$ times their frozen values leaves the error $-(C h/\rho)\|F(b)\|$, which is bounded independently of $\rho$. It does not leave an uncancelled positive zero-point energy of order $\rho$.

The compact projection differs from $P$ by Gaussian tails. On the hard tube with slow chart zero boundary values, both projections preserve the form domain by the compact-line argument of [Ordered block Schur form](block-schur.md). Thus, after enlarging $R$, the restricted physical complement form satisfies

$$
\boxed{
Q_hH_{\rm tube}Q_h\ge c_\kappa\rho,\qquad
\|\rho^{1/2}w\|^2+\|\nabla_bw\|^2\le C_\kappa q_H[w].
}
\tag{15}
$$

The physical kinetic form is controlled as well: the Yukawa lower bound, (15), and $V\ge0$ bound it by $C_\kappa q_H[w]$. This is an estimate of the actual Hamiltonian restricted form, not an inverse of a compressed first-order charge.

Let $H\Psi=\varepsilon\Psi$, and take its physical charge multiplet, $Q_\alpha\Psi=\sqrt\varepsilon\Psi\Gamma_\alpha$. The physical form input is

$$
\int\frac{|\nabla_X\Psi|^2+V|\Psi|^2}{1+r}<\infty.
\tag{16}
$$

For a localized vector $u=U_e(a\zeta\Psi)=J_h\eta+v$, where $a$ is supported in an enlarged regular chart, the full weak localization source has the representation

$$
[H,a\zeta]\Psi=f_0+\operatorname{div}_X F_1,
\qquad
\|\rho^{1/2}f_0\|+\|\rho F_1\|<\infty.
\tag{17}
$$

For the angular and radial factors this follows directly from their derivative bound and (16). For the fast-gate derivative, apply scalar eigenstate IMS with the multiplier $r_T^{1/2}a\vartheta(t)$, where $\vartheta$ covers the gate shell. Equation (5) absorbs the Yukawa term and gives

$$
\|r^{3/2}a\mathbf1_{|t|\ge1/2}\Psi\|<\infty,
\qquad
\|r^{1/2}a\mathbf1_{\operatorname{supp}d\zeta}\nabla_X\Psi\|<\infty.
\tag{18}
$$

This is the tail and weak-source proof of [Eigenstate fast source](eigenstate-fast-source.md#eigenstate-tail-estimate), now using (5). In particular, the derivative of a Lipschitz cutoff is used in the divergence pairing; no second cutoff derivative is assumed.

The extracted coefficient first satisfies $\rho^{-1/2}\nabla_b\eta\in L^2$ by differentiation of its Gaussian kernel and (16). In the projected charge equation, (12) therefore makes the normal row an $L^2$ vector. The physical charge equation then gives $D_{C,\alpha}\eta\in L^2$. The free Cartan charge form implies $\nabla_b\eta\in L^2$. This justifies the finite slow form used below without assuming a radius moment. In particular,

$$
\|\rho Q_hQ_\alpha J_h\eta\|_{\rm rms}
\le C_\kappa\left(\|\eta\|+\|\rho^{-1/2}\nabla_b\eta\|\right)<\infty.
\tag{19}
$$

Use $w_T(\rho)^2v$ as a restricted-form test, with $w_T\uparrow\rho$ and $|dw_T|\le C$. The proof in [Eigenstate fast source](eigenstate-fast-source.md#complement-multiplier-lemma) applies to (12), (15), (17), and (19), with $A_\alpha=D_{C,\alpha}$ and no curvature term. It proves

$$
\boxed{\rho v\in D(q_H),\qquad
\rho^{3/2}v\in L^2,\qquad \rho\nabla_bv\in L^2.}
\tag{20}
$$

The row in (12) now gives

$$
\|\rho^{5/2}J_h^*Q_\alpha v\|_{\rm rms}
\le C_\kappa\left(\|\rho^{3/2}v\|+\|\rho\nabla_bv\|\right)<\infty.
\tag{21}
$$

Projected fast-gate commutators and the change back from $J_h$ to $J$ have arbitrarily high inverse radial powers, because their Gaussian kernels are supported away from $t=0$. Together, (18), (20), and (21) control the complete local discarded vector and source. The exact free diagonal (10) means there is no $W$ term to move into that source.

## Actual coefficient overlap

Take two extraction germs on an overlap of enlarged regular collars. They may be simultaneous all-pair extractions in different axes, or one may be a nested root extraction followed by the actual rank-two pair extraction. Strip only their scalar chart multipliers, and retain their actual fast gates, slice unitaries, common sections, and phases. Both are bounded analysis maps applied to the same physical vector; the nested germ is not a projection onto a rank-two bound state. Denote the coefficients by $u_S$ and $u_T$, with the constant Jacobi and Weyl identifications understood.

For any physical form vector $\Phi$, on this overlap,

$$
\boxed{
\|\rho^{3/2}(u_S-u_T)\|
\le C_\kappa\left(\|\Phi\|+
\|(1+r)^{-1/2}\nabla_X\Phi\|\right).
}
\tag{22}
$$

This bound is specific to actual coefficients of a common physical input. It is stronger than the earlier comparison on arbitrary ambient coefficient vectors, because it uses the physical weighted gradient.

Here are the details of the additional weight. The exact slice transition on a fixed tube has

$$
b'=b+\Delta(b,t),\qquad
t'=L(b)t+T(b,t),\qquad
|\Delta|+|T|\le C_\kappa|t|^2/\rho,
\quad |\partial_b\Delta|\le C_\kappa|t|^2/\rho^2.
\tag{23}
$$

The linear map $L$ is the ordinary pairwise normal-coordinate transition. Exact pair-vacuum associativity makes the leading extraction kernels identical, including the fermionic phase and positive half-density. The gauge implementer and half-density variation are $O(|t|/\rho)$. For a nested extraction, replacing an ancestor section at its actual descendant-fast background by its commuting value costs the same scale: its parameter derivative is $O(1/\rho)$, and that background displacement is $O(|t|)$. The nonlinear normal displacement costs $O(|t|^3)$ in the Gaussian exponent. At $t=\rho^{-1/2}z$, every one of these amplitude errors is bounded by

$$
C_\kappa\rho^{-3/2}(1+|z|)^M e^{-a|z|^2}
\tag{24}
$$

times the normalized Gaussian scale. Compact fast-gate differences have higher decay. The common-band cutoff of the nested root equals one on these fixed tubes at large radius, by its actual curvature estimate.

To align the integration variables, solve the transition for the fast variable at fixed output $b$. Its fast derivative is $L+O(|t|/\rho)$ and is invertible on an enlarged collar. Thus the two extraction kernels can be written in one fast variable with inputs $U_S\Phi(b,t)$ and $U_S\Phi(b+\widetilde\Delta(b,t),t)$, where $\widetilde\Delta$ obeys the same bounds as (23). The amplitude difference (24), Cauchy--Schwarz in the fast variable, and a bounded-Jacobian change of slow variables give the first term on the right of (22).

For the input displacement, use

$$
U_S\Phi(b+\widetilde\Delta,t)-U_S\Phi(b,t)
=\int_0^1\widetilde\Delta\cdot\partial_b
U_S\Phi(b+s\widetilde\Delta,t)\,ds.
\tag{25}
$$

The squared Gaussian kernel has uniformly bounded integral and

$$
\int p_\rho(t)\rho^3|\widetilde\Delta(b,t)|^2\,dt
\le C_\kappa\rho^{-1}.
\tag{26}
$$

For each fixed gated $t$, the interpolated slow map has uniformly bounded Jacobian and comparable radii. The exact slice derivative obeys

$$
|\partial_bU_S\Phi|
\le C_\kappa U_S|\nabla_X\Phi|+C_\kappa\rho^{-1}U_S|\Phi|
\tag{27}
$$

in the associated quadratic integral estimate on the fixed tube. The second term includes the half-density and fermionic gauge derivatives. Equations (25)--(27) give the weighted-gradient term of (22). Smooth form approximation proves the assertion for the full form domain. No derivative of a coefficient with an assumed first moment is used.

## Angular gluing

Choose a quadratic scalar angular partition $\sum_i a_i^2=1$ on an enlarged regular cone, with $|da_i|\le C_\kappa/\rho$. Define each local coefficient germ $u_i$ using a physical chart cutoff equal to one on a neighborhood of $\operatorname{supp}a_i$. Its local projected equation on that neighborhood is

$$
(D_{C,\alpha}-\sqrt\varepsilon\,\Gamma_\alpha)u_i=s_{i,\alpha},
\qquad \rho^{5/2}a_i s_{i,\alpha}\in L^2.
\tag{28}
$$

The right action in this notation is understood. The auxiliary chart cutoff contributes no leading term on this smaller neighborhood. All normal and fast-gate terms are those already controlled in (21).

Let $\bar u=\sum_i a_i^2u_i$. In the regular cone the exact product rule gives

$$
\begin{aligned}
(D_{C,\alpha}-\sqrt\varepsilon\,\Gamma_\alpha)\bar u
&=s_\alpha^{\rm reg},\\
s_\alpha^{\rm reg}
&=\sum_i a_i^2s_{i,\alpha}
+\sum_{i,j}a_j^2[D_{C,\alpha},a_i^2](u_i-u_j).
\end{aligned}
\tag{29}
$$

The second line follows from $\sum_i[D_C,a_i^2]=0$. Equation (22) and $[D_C,a_i^2]=O(1/\rho)$ imply

$$
\rho^{5/2}s_\alpha^{\rm reg}\in L^2.
\tag{30}
$$

This is a gluing identity for compatible actual germs. It neither sets a frame Gram operator equal to the identity nor deletes virtual stopped labels from a full scalar frame.

## Retained interface

Let $\chi_3(b)$ be a Weyl-invariant cutoff, zero for $\min r_{ab}\le\kappa\rho$ and one for $\min r_{ab}\ge2\kappa\rho$. For example, use the product of the same smooth scalar gate in each $r_{ab}/\rho$. Include an exterior radial gate; its fixed-radius derivative has every required weight. On the angular transition, only one pair can be close. Indeed, two distances at most $2\kappa\rho$ would force the third to be at most $4\kappa\rho$, contradicting

$$
\sum_{a<b}r_{ab}^2=3\rho^2
\tag{31}
$$

when $\kappa<1/10$. Write $\mathcal N_{ab}$ for this pair's transition collar. Its other two pair distances are bounded below by a fixed positive multiple of $\rho$.

On $\mathcal N_{ab}$ choose the nested physical analysis germ $u_{21,ab}$: first extract the two cross-pair fast modes in the split $(ab)|c$, then the actual rank-two fast pair. Its slow coordinates are the orthogonal Jacobi variables

$$
x=\frac{b^a-b^b}{\sqrt2},\qquad
c=\sqrt{\frac23}\left(\frac{b^a+b^b}{2}-b^c\right),
\qquad \rho^2=|x|^2+|c|^2.
\tag{32}
$$

Here $|x|\asymp_\kappa\rho$ and $|c|\asymp\rho$. These are actual nested Gaussian maps on the physical input, regardless of whether a particular adaptive forest convention would stop or split its child at that ratio. On this collar all gaps required for the nested comparison remain at least $c_\kappa\rho$, so (22) applies to $\bar u-u_{21,ab}$.

Set $u_3=\chi_3^2\bar u$, extended by zero to the whole Cartan space. Replacing the coefficient in its boundary term by the nested germ costs only a source of weight $5/2$. The exact global equation is therefore

$$
\boxed{
(D_{C,\alpha}-\sqrt\varepsilon\,\Gamma_\alpha)u_3
=s_{3,\alpha}
+\sum_{a<b}\mathbf1_{\mathcal N_{ab}}
[D_{C,\alpha},\chi_3^2]u_{21,ab},
\qquad \langle\rho\rangle^{5/2}s_{3,\alpha}\in L^2.
}
\tag{33}
$$

The indicators only identify the disjoint derivative supports; they are not differentiated. Smooth subordinate factors give the same identity. The whole expression descends to the physical Weyl-equivariant coefficient space.

For a fixed positive charge value $q$, the free Cartan division estimate in dimension eighteen is

$$
\|\langle\rho\rangle^{1/2}u\|
\le C_q\|\langle\rho\rangle^{3/2}(D_C-q)u\|,
\qquad u\in L^2,
\tag{34}
$$

whenever the source on the right has the stated weight. One proof uses the fixed Fourier shell $|\xi|^2/2=q^2$. The regularized normal division there maps $H^1$ to $L^2$ and $H^2$ to $H^1$; interpolation gives $H^{3/2}$ to $H^{1/2}$. Away from that fixed shell the Dirac inverse is a smooth order-minus-one multiplier. The numerator's total shell trace vanishes because the given solution is $L^2$. This is the nonthreshold case of the division method in [Uniform division through an internal threshold](threshold-uniform-charge.md); here there is no internal spectral parameter. Diagonalizing the multiplet's right involution applies it at $q$ and $-q$.

Applying (34) to (33) gives the conditional implication

$$
\sum_{a<b}\|\mathbf1_{\mathcal N_{ab}}\rho^{1/2}u_{21,ab}\|<\infty
\quad\Longrightarrow\quad
\|\rho^{1/2}u_3\|<\infty.
\tag{35}
$$

The first-moment norm of the physical normal discard is already finite by (20). Thus (35) controls the full three-center contribution once its genuine neck input is controlled.

The factor in the remaining term of (33) is $O(1/\rho)$ times the nested coefficient itself. It cannot be replaced by a coefficient difference: only one side of the three-center cutoff is present in $u_3$. Treating it as a source of weight $5/2$ would require a $3/2$ moment of that coefficient, which has not been proved. Even the weaker free estimate (34) requires its first moment on a growing child annulus. A propagation bound at every fixed child radius does not imply this condition.

The unresolved step is consequently a coupled $2+1$/three-center propagation estimate for the explicit flux in (33), or an independent first-moment estimate on those growing necks. The local normal analysis and all auxiliary chart gluing terms no longer account for that gap.

## Normal column scale

Exact diagonal cancellation does not improve the normal static column below $1/\rho$. On a collinear ray $b_9=RH$, with $H$ a unit Cartan element having three distinct eigenvalues, the 48 real normal bosons have vacuum

$$
\chi_R=C R^{12}
\exp\left(-\frac R2\sum_{a<b}\omega_{ab}|t_{ab}|^2\right)\Omega_f,
\qquad \|\partial_R\chi_R\|=\frac{\sqrt6}{R}.
\tag{36}
$$

The radial breathing component lies in the slow Clifford direction $\theta_h(H)(\gamma^9v)$. The Cartan quadratic term has orthogonal spin directions $\gamma^{ij}v$, $i,j\ne9$; the cubic term has no bosonic quadratic excitation; the new nonbinary terms are fast odd. Hence this component survives in the complete column. The improvement used here is the Hamiltonian complement estimate and exact free diagonal, not an absent normal coupling.
