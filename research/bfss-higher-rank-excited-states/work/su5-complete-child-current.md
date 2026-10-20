# SU(5) complete child current

Date: 2026-10-20. Batch: 058. Status: a complete-band SU(4) child current obtained without a threshold-eigenvector generator-domain assumption, followed by actual compact-error Mourre positivity and a physical reduced LAP at rank five away from its finite cluster threshold set. The new mechanism averages the entire bounded child current and transfers regularity through explicitly energy-filtered Gaussian embeddings. The lower-rank continua and all center spectators are retained. These deductions await independent review. The unit [ENTRY](../ENTRY.md) was read in full; the forum is closed and there is no partner unit.

## Result

Fix a finite energy ceiling, with larger finite bands reserved for all smooth factors below. Let \(\mathcal P_m\) be the actual positive point energies of \(H_m\) in those bands, for \(m=2,3,4\). Their total multiplicities are finite by the established lower-rank first-moment results; the zero eigenspaces are also finite. Put

$$
\Theta_2=\{0\}\cup\mathcal P_2,\qquad
\Theta_4=\{0\}\cup\mathcal P_3\cup(\Theta_2+\Theta_2),
\qquad
\boxed{\Theta_5=\mathcal P_4\cup(\mathcal P_3+\Theta_2)
\cup(\Theta_2+\Theta_2).}
\tag{1}
$$

Only values below the chosen ceiling are relevant. In particular \(0\in\Theta_5\). The inherited \(2+2+1\) openings are present even when they arise inside a continuous SU(4) child.

Let \(I\Subset J\Subset U\Subset(0,\infty)\), where \(I\) is compact, \(J,U\) are open neighborhoods and \(\overline U\cap\Theta_5=\varnothing\). There is an actual self-adjoint current

$$
A_5=A_{5,0}+D_5,\qquad
A_{5,0}=\overline{F_5(H_5)G_5F_5(H_5)},\qquad D_5=D_5^*\in\mathcal B,
\tag{2}
$$

using the same fixed balanced geometric field as [refinement flow compatibility](su5-refinement-flow-compatibility.md). Its first Hamiltonian commutator is bounded and has the compact-error estimate

$$
\boxed{
B_5=i[H_5,A_5]\in\mathcal B,\qquad
f(H_5)B_5f(H_5)\ge c_Uf(H_5)^2+K_f,
\quad c_U>0,\quad K_f=K_f^*\in\mathcal K.
}
\tag{3}
$$

Here \(f\) is supported in the fixed nonthreshold plateau. The doubly localized current satisfies the Dini condition under \(A_5\), and

$$
\langle A_5\rangle^r\langle X\rangle^{-r}\in\mathcal B,
\qquad 0\le r\le1.
\tag{4}
$$

The complete parent point projection \(\Pi_5\) on \(J\) is finite rank. Every eigenvector there belongs to \(D(G_5)\subset D(A_5)\). Consequently, for every \(s>1/2\),

$$
\boxed{
\sup_{\lambda\in I,\ 0<|\mu|\le1}
\left\|
\langle X\rangle^{-s}(1-\Pi_5)
(H_5-\lambda-i\mu)^{-1}
(1-\Pi_5)\langle X\rangle^{-s}
\right\|<\infty.
}
\tag{5}
$$

The reduced boundary values exist and are norm continuous through the true parent atoms in \(I\). This also excludes positive singular-continuous spectrum at rank five. The result gives no LAP at \(\Theta_5\), no total point-multiplicity bound across those thresholds, and no control as the energy ceiling grows.

## Fixed input and energy order

The geometric input is the actual all-rank common-form construction together with its complete flow and cut-embedding comparison. In particular, for every proper rank-five channel \(a\),

$$
K_a=\sum_jH_{n_j}+T_C,\qquad
g_a=\sum_jG_{n_j}+a_C,\qquad
I_a:\mathcal V_a\longrightarrow\mathcal Q_5,
\qquad
G_5I_a-I_ag_a\in\mathcal B(\mathcal V_a,\mathscr H_5),
\tag{6}
$$

where \(\mathcal V_a=D((K_a+1)^{1/2})\). The geometric Hamiltonians satisfy \(H_m\in C^2(G_m)\) for \(m\le5\). Every physical output cutoff in \(I_a\) remains present.

The actual lower-rank corrections from [nonthreshold product current](su4-nonthreshold-product-current.md) give complete-band currents

$$
\begin{aligned}
i[H_2,A_{2,*}]&\ge2H_2q_2-\epsilon_2,\\
i[H_3,A_{3,*}]&\ge g_3(H_3)q_3-\epsilon_3.
\end{aligned}
\tag{7}
$$

The projections \(q_m\) remove the complete actual point spaces in the larger admitted bands. The smooth \(g_3\ge0\) is fixed independently of the averaging errors, vanishes precisely on \(\Theta_2\), and obeys the complete SU(3) product lower bound. The finite errors in (7) can be prescribed arbitrarily small. Both currents have the common filtered geometric principal part and bounded corrections \(d_2,d_3\).

The [double-spectator regularity](su4-double-spectator-regularity.md) proof supplies norm-Hölder orbits under the unfiltered geometric fields for these bounded corrections and for the energy-localized current of their actual SU(4) lift. This regularity proof uses finite energy support, power tails and the embedding comparison; it does not require the energy to avoid a threshold. Threshold exclusion enters its later strict positivity argument, not this regularity assertion.

Choose all spectral supports before the time averages. Start with a band containing \(\operatorname{supp}F_5\), then choose larger child-current plateaux and larger compact supports. Subsequent Hamiltonian time averages preserve those supports. The model factors inserted in the final lifts are chosen to equal one both on the admitted incoming total-energy band and on the energy support reachable by the bounded child correction. That latter support is still finite: a correction has fixed compact child-energy support, while each untouched child and center energy is bounded by the incoming total energy. Thus no energy-support choice depends on a later averaging time.

## Complete SU(4) preliminary speed

Retain the SU(4) current

$$
A_{4,\mathrm{pre}}=A_{4,0}+D_{4,\mathrm{pre}},
\qquad
D_{4,\mathrm{pre}}
=F_4(H_4)\sum_a I_a d_a I_a^*F_4(H_4),
\tag{8}
$$

where \(d_a=d_3\) in \(31\), \(d_a=d_2^{(1)}+d_2^{(2)}\) in \(22\), \(d_a=d_2\) in \(211\), and \(d_a=0\) in the regular chart. This is the existing actual bounded lift. Write \(B_{\mathrm{pre}}=i[H_4,A_{4,\mathrm{pre}}]\).

Before taking a strict energy minimum, its complete product lower parts are

$$
\begin{array}{c|c}
31&g_3(H_3)q_3+2T_9\\
22&2H_2^{(1)}q_2^{(1)}+2H_2^{(2)}q_2^{(2)}+2T_9\\
211&2H_2q_2+2T_{18}\\
1111&2T_{27}.
\end{array}
\tag{9}
$$

They are nonnegative and have zero speed only at the energies in \(\Theta_4\). This includes continuous SU(3) fibers at their inherited thresholds.

Choose a smooth \(g_4\ge0\) on the entire admitted band, independent of \(\epsilon_2,\epsilon_3\), with zeros precisely \(\Theta_4\) and small enough that every expression in (9) dominates \(g_4(K_a)\). For example a sufficiently small multiple of a compact plateau times
\(\prod_{\tau\in\Theta_4}(e-\tau)^2\) works. Here is the required estimate near a continuous \(31\) zero: on a fixed compact band,

$$
g_3(\lambda)\ge c\,\operatorname{dist}(\lambda,\Theta_2)^2,
\qquad
g_3(\lambda)+2(e-\lambda)
\ge c'\operatorname{dist}(e,\Theta_2)^2,\quad 0\le\lambda\le e.
\tag{10}
$$

For the second inequality use
\(\operatorname{dist}(e,\Theta_2)\le\operatorname{dist}(\lambda,\Theta_2)+(e-\lambda)\)
and the boundedness of \(e-\lambda\). On a point fiber \(H_3=\tau\), the available speed is \(2(e-\tau)\); the squared \((e-\tau)\) factor is bounded by a constant times that speed. The \(22\) and \(211\) arguments are the same finite point/continuous decomposition as in (7). These observations justify one common smooth \(g_4\).

Actual current compression and smooth energy insertion therefore give, for a compact smooth \(\eta=1\) on the required SU(4) model band and supported in a larger plateau,

$$
B_\eta:=\eta(H_4)B_{\mathrm{pre}}\eta(H_4)
\ge \eta(H_4)^2g_4(H_4)+K_\eta-\delta\,\eta(H_4)^2,
\qquad K_\eta=K_\eta^*\in\mathcal K.
\tag{11}
$$

The error \(\delta>0\) can be made arbitrarily small using (7). Both \(D_{4,\mathrm{pre}}\) and \(B_\eta\) have norm-Hölder orbits under \(G_4\), by the complete regularity input above. Equation (11) is a complete-band estimate; it does not say \(B_{\mathrm{pre}}=2H_4+\text{compact}\).

## Full-current average without point-domain compression

The following elementary operator step avoids imposing \(D(G_4)\) on threshold eigenvectors. State it for a nonnegative self-adjoint \(H\), a self-adjoint \(A\) with \(H\in C^1(A)\) and bounded \(B=i[H,A]\), and a compactly energy-supported current \(B_\eta=\eta(H)B\eta(H)\) satisfying (11), with \(g\) in place of \(g_4\).

Let \(P=\sum_\lambda P_\lambda\) contain every complete eigenspace in \(\operatorname{supp}\eta\), and assume it is finite rank. Put \(q=1-P\). The abstract \(C^1\) virial theorem gives

$$
P_\lambda B_\eta P_\lambda=0.
\tag{12}
$$

No inclusion \(\operatorname{Ran}P\subset D(A)\) is required. The exact hypothesis and this implication are recorded in Golénia–Jecko, [*A New Look at Mourre's Commutator Theory*, Remark 1.1](https://arxiv.org/pdf/math/0607275). Polarization gives the whole same-eigenvalue block in (12), not only its diagonal matrix elements in one basis.

For finite \(T>0\), define

$$
\begin{aligned}
\overline B_{\eta,T}
&=\frac1T\int_0^T e^{itH}B_\eta e^{-itH}\,dt,\\
d_T
&=\int_0^T\left(1-\frac tT\right)
e^{itH}B_\eta e^{-itH}\,dt.
\end{aligned}
\tag{13}
$$

These are bounded self-adjoint operators, with the same compact energy support as \(B_\eta\), and

$$
\|d_T\|\le\frac T2\|B_\eta\|,
\qquad
i[H,d_T]=\overline B_{\eta,T}-B_\eta.
\tag{14}
$$

The commutator identity follows by integration by parts; compact energy support makes it a bounded operator identity.

The continuous block satisfies

$$
q\overline B_{\eta,T}q
\ge \eta^2g(H)q-\delta\eta^2q+q\overline K_{\eta,T}q,
\qquad
\|q\overline K_{\eta,T}q\|\longrightarrow0.
\tag{15}
$$

For the norm convergence, approximate the compact operator by finite-rank operators. The average of a rank-one continuous spectral kernel tends to zero in Hilbert–Schmidt norm: its squared norm is an integral of \(|k_T(\lambda-\mu)|^2\) against the product of two nonatomic finite spectral measures, where
\(k_T(r)=T^{-1}\int_0^T e^{itr}\,dt\). Dominated convergence applies because that product measure gives zero mass to the diagonal. Atoms outside \(\operatorname{supp}\eta\) do not enter the compact kernel.

The remaining blocks are also norm small:

$$
\|P\overline B_{\eta,T}q\|\longrightarrow0,
\qquad
\|P\overline B_{\eta,T}P\|\longrightarrow0.
\tag{16}
$$

For the first assertion, \(k_T(H-\lambda)q\to0\) strongly, uniformly on the finite-dimensional range of \(qB_\eta P_\lambda\). For the second, distinct eigenvalue blocks acquire the scalar factor \(k_T(\lambda-\mu)\to0\); the equal-eigenvalue block is already zero by (12). The complete point rank is finite, so these blockwise statements give operator-norm convergence.

Combining (15)–(16) yields

$$
\boxed{
\overline B_{\eta,T}
\ge \eta(H)^2g(H)q-\delta-o_T(1).
}
\tag{17}
$$

On the \(\eta=1\) plateau, \(A+d_T\) therefore has the desired complete-band lower bound. It is a bounded perturbation of \(A\) on exactly the same domain. We do not assert \((A+d_T)P=0\), nor form \(qAq\).

The correction \(d_T\) need not be compact. This causes no problem below, where its actual geometric regularity is transferred directly. In particular no point-eigenvector tail is used to assign it a compact approximation.

## Actual SU(4) child correction

Apply (13) to \(H_4,A_{4,\mathrm{pre}}\). Its point projection includes the full zero eigenspace and every positive point space in the larger support. Their finite total dimension is already known. The argument therefore applies also when an SU(4) point energy lies in \(\Theta_4\).

For any prescribed \(\epsilon_4>0\), first choose the preliminary error in (11), then choose a finite \(T\), and set

$$
A_{4,*}=A_{4,0}+d_4,\qquad
d_4=D_{4,\mathrm{pre}}+d_T.
\tag{18}
$$

On the admitted band,

$$
i[H_4,A_{4,*}]\ge g_4(H_4)q_4-\epsilon_4.
\tag{19}
$$

To express the result without a discontinuous point/continuous label, choose smooth nonnegative speeds \(h_m\), \(m=2,3,4\), with

$$
\begin{array}{c|c|c}
m&\text{zero set }Z_m&\text{operator upper bound}\\ \hline
2&\Theta_2&h_2(H_2)\le2H_2q_2\\
3&\Theta_2\cup\mathcal P_3&h_3(H_3)\le g_3(H_3)q_3\\
4&\Theta_4\cup\mathcal P_4&h_4(H_4)\le g_4(H_4)q_4.
\end{array}
\tag{20}
$$

One explicit choice for the last line is

$$
h_4(e)=g_4(e)
\prod_{\lambda\in\mathcal P_4\cap\operatorname{supp}\eta}
\frac{(e-\lambda)^2}{1+(e-\lambda)^2}.
\tag{21}
$$

The zero level is already in \(\Theta_4\). The other lines use the same bounded product construction. Thus, simultaneously on the complete admitted bands,

$$
\boxed{i[H_m,A_{m,*}]\ge h_m(H_m)-\epsilon_m,\qquad m=2,3,4.}
\tag{22}
$$

All child continua remain present, including continuous fibers exactly at inherited thresholds.

The new \(d_4\) retains a norm-Hölder orbit under \(G_4\). Indeed \(B_\eta\) has that property, and
\(e^{itH_4}\eta_1(H_4)\in C^1(G_4)\) for a smooth \(\eta_1=1\) on its support, uniformly for \(t\in[0,T]\). The product rule transfers the same positive Hölder exponent to the finite integral (13). Its constant may depend on the finite averaging time. Its Hamiltonian commutator has the same property by (14). No regularity of \(q_4\) is used in this step.

## Every rank-five product

The proper channel types are \(41,32,311,221,2111,11111\). Use

$$
a_a=\sum_j A_{n_j,*}+a_C
\tag{23}
$$

on the admitted product band, with singleton currents omitted. The principal unbounded part is the same geometric product \(g_a\) on this band; all added terms are bounded. Equation (22) gives

$$
i[K_a,a_a]
\ge\sum_jh_{n_j}(H_{n_j})+2T_C-\sum_j\epsilon_{n_j}.
\tag{24}
$$

For total energy \(e\), its scalar lower speed is the minimum of

$$
\sum_jh_{n_j}(\lambda_j)+2t,
\qquad
\lambda_j,t\ge0,\quad \sum_j\lambda_j+t=e.
\tag{25}
$$

The joint spectral simplex is compact. A zero requires \(t=0\) and every \(\lambda_j\in Z_{n_j}\). The union of these zero-energy sums over the six partitions is exactly the set in (1): the \(41\) contribution is \(Z_4\), the \(32\) contribution is \(Z_3+Z_2\), and the four finer contributions are subsets of their union. In particular the \(32\) product can inherit a \(\Theta_2+\Theta_2\) zero from a continuous SU(3) fiber and an SU(2) point or zero fiber.

Consequently the minimum of (25), also over \(e\in\overline U\) and over all six channel types, is a positive number \(\gamma_U\). Choose the errors in (7), (11) and (19) sufficiently small compared with this fixed number. The profiles and their zero sets were chosen before those errors and averaging times, so this selection is noncircular. Every complete product satisfies

$$
f_a(K_a)i[K_a,a_a]f_a(K_a)
\ge c_U f_a(K_a)^2
\tag{26}
$$

when \(f_a\) is supported in the selected nonthreshold neighborhood. The estimates restrict to the actual equal-child exchange subspace, because identical children use identical corrections and their sum is permutation invariant.

## Actual rank-five compression

The arbitrary-vector comparison in [SU(4) resolvent current compression](su4-resolvent-current-compression.md) extends here using the already proved fixed-rank local inputs, rather than an assumed whole-cone comparison of a distorted global map. For completeness, the required estimates and their use are explicit.

On every selected rank-five annulus the [fixed-rank vacuum reduction](fixed-rank-vacuum-reduction.md) gives

$$
\begin{aligned}
q_Q[w]&\ge cR\|w\|^2,\\
|q_0[w,Jf]|+|q_0[Jf,w]|
&\le CR^{-1}\|w\|_{\mathcal V_Q}\|f\|_{\mathcal V_K},\\
J:\mathcal V_K\to\mathcal Q_5,\qquad
J^*:\mathcal Q_5\to\mathcal V_K
&\quad\text{bounded}.
\end{aligned}
\tag{27}
$$

These are actual Hamiltonian mixed forms. They include every child, triangle, metric, density and Gauss term. The [fixed-rank complement comparison](fixed-rank-complement-schur.md) supplies the actual global retained holomorphic comparison on padded low-potential base tubes. Coercive regions are retained separately.

For \(u=(H_5+1)^{-1}\xi\), write \(\chi_{a,R}u=J_af_{a,R}+g_{a,R}\). The exact complementary weak equation and the physical cutoff estimate \(O(R^{-1/2})\) give, after testing by \(Rg_{a,R}\),

$$
\sum_{a,R}\left(
\|f_{a,R}\|_{\mathcal V_a}^2+
R\|g_{a,R}\|_{\mathcal V_{Q_a}}^2+
R^2\|g_{a,R}\|^2
\right)\le C\|\xi\|^2.
\tag{28}
$$

The mixed term uses \(R\cdot R^{-1}\) from (27) and Young's inequality; the source term uses the complementary gap. On a fixed fast-cutoff transition, the parent vector has the coercive \(R^{-1}\) Hilbert-norm gain and the complementary test vector has its \(R^{-1/2}\) gain. This gives the same commutator bound without an eigenstate premise. The analogous coercive test yields
\(\sum_RR\|\chi_{\mathrm c,R}(H_5+1)^{-1}\xi\|_{\mathcal Q_5}^2\le C\|\xi\|^2\).

On the low-potential part, the real retained comparison is \(O(R^{-1/2})\) uniformly on a real deformation interval, and bounded holomorphic on a fixed disk. The two-constants estimate and Cauchy's formula therefore give a retained-current error \(O(R^{-\gamma})\) for some \(\gamma>0\). The global blended map uses the selected finest reference there; all proper child maps are the fixed ones. The remaining mixed and complementary current terms have norm tails \(O(R^{-1/2})\) and \(O(R^{-1})\) after energy factors, by (28). The signed partition remainder has bounded principal coefficient and is controlled by the same coercive and slow-cutoff estimates.

At finite physical radius, local elliptic regularity of smooth spectral factors and the cut fast kernels make the errors compact. Thus the actual geometric current, mass and smooth energy insertion have the comparisons

$$
\begin{aligned}
F(H_5)i[H_5,G_5]F(H_5)
&\equiv\sum_a(L_aF(H_5))^*i[K_a,g_a](L_aF(H_5)),\\
\sum_a(L_aF(H_5))^*(L_aF(H_5))
&\equiv F(H_5)^2,\\
f(K_a)L_aF(H_5)-L_af(H_5)F(H_5)
&\in\mathcal K,
\end{aligned}
\qquad \pmod{\mathcal K},
\tag{29}
$$

with power-decaying exterior norm tails. The insertion identity follows from the real retained and mixed form resolvent equation and the almost-analytic formula, with the physical cutoff in its original slot. No child continuum is removed.

A useful additional consequence is the actual compact Hamiltonian intertwining defect. For smooth compact \(F,f\), put \(T_a=F(H_5)I_af(K_a)\). Then

$$
E_a:=H_5T_a-T_aK_a\in\mathcal K.
\tag{30}
$$

Both displayed products are bounded. To see compactness directly, test the weak defect \(H_5I_a-I_aK_a\) between the two smooth factors. The real retained and mixed errors in (27) tend to zero; the cutoff derivative has the same \(R^{-1/2}\) bound used in (28). Fixed fast and potential transitions use the separate coercive parent graph. Finite-radius truncation is compact by the same local regularity argument. This proves (30) without commuting a nonlocal spectral factor through a physical support.

The full-cone obstruction for a nonzero globally distorted retained form is unaffected. Equations (27)–(30) use the actual real Hamiltonian, its low-potential current comparison, and a separate coercive tail.

## Bounded lift with explicit model factors

For each channel let \(d_a\) be the sum of its bounded child corrections. Choose a smooth compact \(f_a(K_a)\) equal to one on both the admitted incoming model band and the finite output band reachable under \(d_a\). Define

$$
T_a=F_5(H_5)I_af_a(K_a),\qquad
D_5=\sum_aT_ad_aT_a^*.
\tag{31}
$$

This is a bounded self-adjoint operator. The energy factors are part of its definition. Their insertion changes the desired child-current comparison only by the compact errors in (29).

Equation (30) gives the exact bounded identity

$$
i[H_5,T_ad_aT_a^*]
=T_ai[K_a,d_a]T_a^*
+i(E_ad_aT_a^*-T_ad_aE_a^*).
\tag{32}
$$

The second line is compact. The model commutator is bounded because each child correction has compact child-energy support; center and untouched-child energies commute with it. Combining (29), (32), the product positivity (26), and the mass comparison proves (3).

Self-adjointness and the physical comparison in (2)–(4) follow from the dimension-independent sixteen-supercharge identity used in [complete current domain](su4-complete-current-domain.md). Its Clifford trace cancellation and the Nelson comparison use only the equivariant field bounds \(V_5=X+O(1)\), \(DV_5=O(1)\), and the physical charge functional calculus. The same proof therefore realizes \(A_{5,0}\), gives \(A_{5,0}\langle X\rangle^{-1}\in\mathcal B\), and proves \(H_5\in C^1(A_{5,0})\) with bounded first current. The bounded correction (31), with its parent energy endpoints, preserves these assertions.

## Direct regularity transfer

The energy factors in (31) also permit a simple regularity argument for the noncompact full-current average. By (6) and \(H_5\in C^2(G_5)\),

$$
T_aD(g_a)\subset D(G_5),\qquad
G_5T_a-T_ag_a\in\mathcal B.
\tag{33}
$$

Indeed, the difference is the sum of \([G_5,F_5(H_5)]I_af_a\), the form-graph defect in (6) followed by \(f_a(K_a)\), and \(F_5I_a[g_a,f_a(K_a)]\). All three are bounded. Exactly the same assertion holds with \(H_5T_a\) in place of \(T_a\), because \(\lambda F_5(\lambda)\) is another smooth compact factor.

Duhamel's formula on the actual generator domains yields

$$
\|e^{itG_5}T_a-T_ae^{itg_a}\|\le C|t|,
\qquad
\|e^{itG_5}H_5T_a-H_5T_ae^{itg_a}\|\le C|t|.
\tag{34}
$$

For a bounded child sum \(d_a\) whose orbit under \(g_a\) is Hölder, insert (34) at both endpoints. It proves Hölder continuity under \(G_5\) of \(T_ad_aT_a^*\), and also of

$$
i\bigl((H_5T_a)d_aT_a^*-T_ad_a(H_5T_a)^*\bigr).
\tag{35}
$$

The latter is the actual added Hamiltonian current, rather than a formal model commutator. Thus both \(D_5\) and \(i[H_5,D_5]\) have a norm-Hölder orbit under \(G_5\). The entire finite-time SU(4) correction in (13) is included, although it is not compact. No spectator cutoff or new point-projection regularity assumption enters (33)–(35).

The localized base current has a Lipschitz orbit under \(G_5\) by its \(C^2\) theorem. Hence
\[
M_\zeta=\zeta(H_5)B_5\zeta(H_5)
\]
has a Hölder, and therefore Dini, orbit under \(G_5\), when \(\zeta\) is supported inside the plateau of \(F_5\). The local identity
\(A_{5,0}\chi(H_5)-\chi(H_5)G_5=F_5(H_5)[G_5,\chi(H_5)]\)
transfers this modulus to \(A_{5,0}\), using a slightly larger \(\chi=1\) on \(\operatorname{supp}\zeta\). The bounded perturbation \(D_5\) changes the unitary group by \(O(|t|)\), transferring the same modulus to \(A_5\).

This proves the actual localized Dini condition required by the [local Mourre criterion](local-mourre-dini-criterion.md). It does not assert \(H_5\in C^2(A_5)\).

## Parent atom and reduced LAP

The compact-error estimate and the \(C^1\) virial theorem imply finite total parent point multiplicity on \(J\). For example, an infinite orthonormal family of eigenvectors there would have zero current by virial, while the compact remainder tends to zero and the positive term in (3) stays bounded below.

To put those true parent atoms in the generator domain, use the rank-independent auxiliary smoothing from [nonthreshold point removal](su4-nonthreshold-point-removal.md). Convolve \(D_5\) along the unfiltered \(G_5\)-flow and restore compact Hamiltonian energy endpoints:

$$
D_{5,\varepsilon}
=F_5(H_5)\left[
\int\varphi(t)e^{i\varepsilon tG_5}D_5e^{-i\varepsilon tG_5}\,dt
\right]F_5(H_5).
\tag{36}
$$

Its middle factor converges to \(D_5\) in norm by the Hölder modulus just proved. The compact-energy-localized current error on \(U\) is at most \(2M\) times that norm error. Fix a sufficiently small positive \(\varepsilon\). Then
\(\widetilde A=G_5+D_{5,\varepsilon}\) has the same compact-error positivity, and \(H_5\in C^2(\widetilde A)\), because \(D_{5,\varepsilon}\in C^2(G_5)\) and the resolvent commutator product rule applies.

The \(k=1\) eigenstate regularity theorem used in the cited point-removal note now gives
\(\operatorname{Ran}\Pi_5\subset D(\widetilde A)=D(G_5)\).
Smooth spectral filtering then gives \(D(G_5)\subset D(A_5)\). This conclusion concerns nonthreshold parent atoms only; it was not assumed for the SU(4) threshold atoms in the complete-band averaging step.

Thus \(A_5\Pi_5\) is bounded finite rank, and

$$
A_{5,\mathrm{red}}
=(1-\Pi_5)A_5(1-\Pi_5)
\tag{37}
$$

is a bounded finite-rank perturbation of \(A_5\) on its domain. Its exact resolvent commutator is the compression of the old one. The projection has a Lipschitz orbit under \(A_5\), so two-sided projection preserves the already established Dini modulus; bounded perturbation transfers it to \(A_{5,\mathrm{red}}\).

On the reduced space, shrinking spectral neighborhoods absorb the compact remainder in (3), since all parent atoms in \(J\) have been removed. A finite cover of \(I\) gives strict local Mourre estimates. The local Dini criterion supplies the reduced LAP with conjugate-operator weights. Equation (4), preserved by the bounded finite-rank perturbation, converts those weights to \(\langle X\rangle^{-s}\) for every \(s>1/2\), proving (5) and norm-continuous boundary values.

The resulting continuous spectrum is absolutely continuous away from \(\Theta_5\). On each finite energy range that exceptional set is finite; a singular-continuous measure cannot be supported on its countable union over energy ceilings. Hence there is no positive singular-continuous spectrum.

## Scope

The complete SU(4) child estimate uses finite rank of the entire bounded-energy SU(4) point space, abstract virial, and time averaging of the actual bounded current. It does not use a threshold LAP, assume threshold eigenvectors lie in \(D(G_4)\), discard continuous threshold fibers, or replace their current by \(2H_4\).

At rank five this closes the complete-band child-product and persistent-lift regularity obligations on fixed nonthreshold neighborhoods. The all-rank geometric flow theorem is an input, but the present spectral conclusion is rank five: an automatic next-rank iteration would additionally need control of the full bounded-energy rank-five point collection, including possible accumulation at the exceptional thresholds. Neither that input nor a threshold LAP or increasing-energy bound is proved here. The original positive-point-spectrum question remains unresolved.
