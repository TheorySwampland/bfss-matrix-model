# Block charge recovery review

This independent review passes equations (1)–(28) of [block-charge-recovery.md](block-charge-recovery.md), including the spectator amplitude and fixed translated-center variants. The result constructs a state supported in the exact \(S(U(n)\times U(q))\)-invariant subspace of the actual rank-\(M=n+q\) BFSS Hilbert space. It controls the complete Hamiltonian and loses at most the original corner carrier entropy. It does not construct full \(SU(M)\)-singlet support or prove convergence of the full-singlet rank pressure.

The [entry](../ENTRY.md) and [complete problem](../input/problem.md) were read in full. This review uses the independently checked [adaptive screen](radial-screen-review.md) and [physical spectator rotor](spectator-rotor-review.md). The rotor geometry has a separate independent audit; the present audit checks its use, normalization, scaling, entropy, and form-domain consequences in the combined construction. A second reviewer independently checked the twirl, rotor recovery, subgroup support, entropy, and domain passage.

During review, three missing plus signs in source equation (6) were restored. The asymptotic variational conclusion was also stated in its proved one-sided form: the value loses at most \(o(n^2)\). The actual-input passage now separates \(k=0\), where no recovery is required. These corrections are included in this pass.

## Mode and symmetry

The relative generator

\[
t_0=\operatorname{diag}\!\left(
\sqrt{\frac{q}{nM}}1_n,-\sqrt{\frac{n}{qM}}1_q
\right)
\]

is traceless, has Hilbert–Schmidt norm one, and is orthogonal to both traceless internal blocks. An off-diagonal Hermitian matrix with upper-right block \(Z\) has squared norm \(2\|Z\|_{\rm HS}^2\). Thus source (7)–(8), the cross kinetic coefficient \(1/(4M)\), and the relative kinetic coefficient \(1/(2M)\) have the correct physical normalization. The color dimensions sum to \(M^2-1\), with sixteen real fermions per color direction. Occupying invariant vacua in the spectator and relative fermion factors does not remove these modes from the Hamiltonian.

The partial screen uses genuine cross-mode carriers, has equal total fundamental and antifundamental degrees, and imposes both the corner \(SU(n)\) and relative \(U(1)\) singlet conditions. The added-color center acts trivially on these carriers. The adaptive left dilation commutes with the right \(SU(q)\) action, so this remains true after dilation.

The \(SU(q)\) twirl commutes with the two existing constraints. It preserves the invariant expectations needed in the energy estimate and preserves the residual mean Casimir bound \(144\bar C\). It need not preserve an arbitrary noninvariant observable, and the proof does not require that assertion.

The product of the embedded \(SU(n)\), \(SU(q)\), and relative \(U(1)\) subgroups covers \(S(U(n)\times U(q))\), including its finite central identifications. A vector fixed by all three actions is therefore fixed by the entire block subgroup.

## Entropy and rotor recovery

Before dilation, replacing the corner carrier \(1_{V_\lambda}/d_\lambda\) by its normalized singlet pair with one screen carrier loses exactly \(\log d_\lambda\) in each orthogonal charge block. The controlled dilation is a unitary on the joint corner-plus-screen space. Therefore source (10) is an exact entropy identity.

For clarity, write the state after the \(SU(q)\) twirl as

\[
\sigma=\bigoplus_\mu p_\mu
\frac{1_{V_\mu}}{d_\mu}\otimes\sigma_\mu.
\]

The physical rotor supplies both the left carrier \(V_{\bar\mu}\) and a right carrier of dimension \(d_\mu\). The recovered density in this representation block is

\[
p_\mu|\Omega_\mu\rangle\langle\Omega_\mu|_{V_\mu\otimes V_{\bar\mu}^{\rm left}}
\otimes\sigma_\mu
\otimes\frac{1_{V_\mu^{\rm right}}}{d_\mu}.
\]

It is supported on the added-color singlet subspace. Its old marginal is exactly the corresponding block of \(\sigma\), and its nonzero eigenvalues equal those of that block. Consequently the rotor step preserves \(S(\sigma)\) exactly. Keeping the right multiplicity is essential to this equality. The physical isometry places both rotor indices in actual spectator bosonic wavefunctions.

The earlier singlet constraints survive the recovery: the old marginal is supported in their joint kernel, and the spectator bosonic factor carries neither the corner action nor relative charge. Positivity then places the joint state in that same old constraint subspace. The independent pure spectator-fermion, relative-fermion, and relative-coordinate factors add no entropy.

At fixed rank and charge cutoff, there are finitely many input charge types, and the selected oscillator carriers generate only finitely many added-color representation types. Dilation commutes with the added-color action and does not change this fact. Thus the twirl has only a finite representation-sector entropy cost and its entropy remains finite. Concavity gives \(S(\sigma)\ge S(\tau)\). These observations prove source (5), rather than merely a formal inequality involving infinite entropies.

## Spectator scale

Apply the reviewed unit-amplitude rotor at kinetic parameter \(M'=ML^2\), then dilate its physical coordinate by \(B=LY\). The condition \(ML^2\ge K_*q\) is exactly the hypothesis required for that construction. The kinetic identity is

\[
\mathcal D_L^*\left(-\frac{\Delta_B}{2M}\right)\mathcal D_L
=-\frac{\Delta_Y}{2ML^2}.
\]

It gives the Casimir and Jacobian costs \(\bar C/(ML^2)\) and \(q^3/(ML^2)\). The normal Gaussian contribution remains \(O(q^2)\); it must not acquire an additional factor \(L^{-2}\). The support bound is \(\|B_I\|_{\rm op}\le B_*L\), so mass, self-quartic, and Yukawa costs have the respective scales \(MqL^2\), \(MqL^4\), and \(MqL\). This verifies source (12) and its scaling explanation. For \(q=1\), the internal traceless block and its rotor are absent, and the stated upper bounds remain valid.

## Quartic

The block-diagonal commutators and off-diagonal commutators are orthogonal in Hilbert–Schmidt inner product. This proves the exact decomposition (14). Scalar relative shifts disappear from the diagonal commutators, leaving coefficient one on \(V_M(A)\).

For the upper diagonal interference, direct cyclic trace expansion gives

\[
\sum_{I,J}\operatorname{Re}
\langle[A_I,A_J],Z_IZ_J^*-Z_JZ_I^*\rangle
=2\left\|\sum_I A_IZ_I\right\|_{\rm HS}^2
-2\sum_{I,J}\operatorname{Re}
\langle A_IZ_J,A_JZ_I\rangle.
\]

The absolute value is at most \(2\cdot9\,U_A+2U_A=20U_A\). Applying the same calculation to \(Z_I^*\) gives \(20U_B\) for the lower block. Their combined contribution to (14) is at most \(10M(U_A+U_B)\).

The upper-right block of the remaining commutator is the sum of the three groups

\[
A_IZ_J-A_JZ_I,\qquad
Z_IB_J-Z_JB_I,\qquad
(a-b)(v_IZ_J-v_JZ_I).
\]

Their summed squared norms are at most \(4U_A\), \(4U_B\), and \(2(a-b)^2|v|^2\mathcal R_Z\), respectively. The full off-diagonal Hermitian-color norm contributes another factor two. The three-term square inequality consequently bounds this part by

\[
6M(U_A+U_B)+3M(a-b)^2|v|^2\mathcal R_Z.
\]

Adding both estimates proves exactly source (15), including the coefficient \(16\).

The spectator support bounds \(U_B\) pointwise by \(9B_*^2L^2\mathcal R_Z\), even in a correlated spectator-screen state. Independence is used only for the relative Gaussian:

\[
3M(a-b)^2\mathbb E(|v|^2\mathcal R_Z)
=\frac{27M}{2nq}\mathbb E\mathcal R_Z.
\]

The cross mass is \(Mm^2\mathcal R_Z\). Since \(L\ge1\), the choice of \(c_m\) in (17) makes \(M\omega_0^2\mathcal R_Z\) dominate all scalar mixed and cross-mass terms. The coefficient \(16\) in \(K(A)\) dominates the remaining \(16MU_A\). Thus the adaptive oscillator accounts for the cross kinetic and all mixed quartic contributions without increasing the coefficient on the corner quartic.

The reviewed oscillator and moment bounds with \(\omega_0=c_mL\) give precisely the factors \(L\), \(L^{-2}\), and \(L^{-1}\) in source (18). For the excitation term, \(\operatorname{Tr}W^2\le C_{m,K}L^2n\), followed by Jensen's inequality over the charge weights, gives \(CL\sqrt{n\bar C}\). Twirling and recovery preserve these invariant old-system expectations.

## Yukawa

For \(\{\gamma_a,\gamma_b\}=2\delta_{ab}\), one skew block of \(h\) with singular value \(s\) contributes eigenvalues \(\pm s/2\) to \(i\gamma^{\mathsf T}h\gamma/4\). Different skew blocks commute. Therefore its norm is exactly \(\operatorname{tr}|ih|/4\), with the factor used in the source.

For Hermitian \(X\), the adjoint trace norm is

\[
\|\operatorname{ad}_X\|_1
=\sum_{a,b}|x_a-x_b|
\le2M\|X\|_1.
\]

Each gamma matrix has trace norm sixteen. The tensor-product trace norm and triangle inequalities give

\[
\|F_M(X)\|\le8M\sum_I\|X_I\|_1.
\]

This is an operator inequality on the complete fermion Fock space. It permits arbitrary boson–fermion correlations.

For embedded corner coordinates, the adjoint action splits into the original corner action and its action on the cross colors. The latter has one-body dimension \(32nq\), and gamma orthogonality gives squared Hilbert–Schmidt norm \(32qR_A^2\). The trace norm is at most the Hilbert–Schmidt norm times the square root of this dimension. Hence

\[
\|F_{\rm cross}(A)\|
\le8q\sqrt n\,R_A
\le8\sqrt K\,nq.
\]

The original \(F_n(A)\) expectation is retained: the controlled dilation preserves the diagonal corner position/fermion density, the twirl acts only on the other color factor, and the rotor preserves the entire old marginal.

For the spectator, \(\|B_I\|_1\le qB_*L\) proves the constant \(72\) in (21), including both internal and cross fermions. For the cross tuple, the singular values occur twice in the Hermitian off-diagonal matrix, so

\[
\|Y_I\|_1=2\|Z_I\|_1\le2\sqrt q\,\|Z_I\|_{\rm HS}.
\]

Cauchy–Schwarz over nine species and Jensen's inequality give \(48M\sqrt{q\mathbb E\mathcal R_Z}\). Inserting (18), \(M\le2n\), \(q\le n\), and \(\bar\ell_{\rm b}\le2\bar C/n\) gives source (22). No parity assertion or factorization of the spectator-screen state is needed.

Finally, \(\|t_0\|_1=2\sqrt{nq/M}\) and \(\mathbb E|v|^2=9/(2M)\) give, for example, the explicit upper bound \(72\sqrt2\sqrt{nq}\) in (23). Linearity in all bosonic coordinates makes these four contributions exhaustive.

## Kinetic and assembly

The adaptive derivative constant is \(O(\omega_0^{-1})=O(L^{-1})\), so the added corner kinetic term is quadratic in \(L^{-1}\). Its inherited physical coefficient is \(n/M\) times the rank-\(n\) kinetic coefficient. This proves (24).

The corner quartic and mass coefficients instead increase by \(M/n\), and the corner Yukawa coefficient stays unchanged. Thus

\[
\left((1+\eta)\frac nM-1\right)T_n
\le\eta T_n,
\]

and the other positive coefficient error is exactly \((q/n)(V_n+\mathsf M_n)\). This verifies (25).

The bounded corner radius makes the fermionic multiplication operator uniformly bounded by \(C_Kn^2\). Finite input Hamiltonian expectation then implies (26), since the remaining three forms are nonnegative. Their rank-coefficient errors are at most \(C_{K,E_0}(\eta n^2+qn)\).

Combining all modes therefore gives the corrected source (6):

\[
\begin{aligned}
\operatorname{Tr}\widehat\rho H_{M,m}
\le{}&\operatorname{Tr}\rho_AH_{n,m}\\
&+C_{m,K,E_0}\left[
\eta n^2+\frac{1+\eta^{-1}}{L^2}
\left(qn+\frac{\bar C}{n}\right)
+L\sqrt{n\bar C}+MqL^4
\right].
\end{aligned}
\]

The rotor Casimir term is bounded by \(C\bar C/(nL^2)\). All remaining \(qn\), \(q^2\), \(q^3/(ML^2)\), \(Lqn\), \(LMq\), center-energy, and \(\sqrt{nq}\) terms are absorbed by \(CMqL^4\), since \(L\ge1\), \(q\le n\), and \(q\ge1\). No positive fixed multiple of the original corner energy is hidden in this assembly.

## Domain

Finite input charge support makes the representation constructions finite at each fixed rank. The controlled dilation acts pointwise in the corner coordinate and has the reviewed uniform first-derivative bound. The rotor isometry maps the Casimir form domain into the physical spectator kinetic form domain. Its normal cutoff is supported inside its smooth tube, so zero extension causes no boundary singularity in the kinetic form.

The twirl preserves invariant quadratic-form expectations. Exact marginal preservation by rotor recovery also preserves expectations of nonnegative unbounded old-system forms, by spectral truncation and monotone convergence. It introduces no derivative of a position-dependent representation basis.

The input radius bound, spectator support, cross second and fourth moments, and relative Gaussian give finite coordinate moments sufficient for every polynomial potential term. The displayed kinetic estimates control every derivative term, and the pointwise Yukawa bound controls its absolute form expectation. Smooth form-core approximation and finite spectral approximation of the input density therefore justify the stated construction and estimates for the assumed finite-energy density matrices. Subgroup averaging can preserve the subgroup constraints during approximation.

## Actual input and limit

The cited radial localization produces a full rank-\(N\) singlet with the stated small Gibbs variational loss. The localized state retains full color isotropy, bounded radial support, and the established kinetic, radial-fourth-moment, and positive-potential bounds. Hence the exact Haar corner formulas apply to this state. Together with the boundary oscillator entropy estimate and Araki–Lieb, they give an \(O(kN)\) lower variational loss on deleting \(k\) colors.

The corner charge cutoff commutes with the corner Hamiltonian, oscillator occupation, and radial support. The reviewed conditioning argument then gives the one-sided energy and entropy estimates used in source (27), with loss \(O(n^2\sqrt{k/n}\log(e n/k))\). The retained means satisfy \(\bar C=O(kn^2)\) and \(D_{\rm car}=O(kn)\). Choosing the prescribed \(q\) makes \(q/n=O((k/n)^{1/4}+n^{-1})\), so both \(9q\le n\) and the rotor hypothesis at \(L=1\) hold eventually when \(k/n\to0\).

For \(L=1\), put \(a=q/n+\bar C/n^3\). Any \(\eta\to0\) with \(a/\eta\to0\) makes the normalized energy overhead vanish; the additional term \(\sqrt{\bar C/n^3}\) also vanishes. Combined with \(D_{\rm car}=o(n^2)\), this proves a lower variational bound with loss \(o(n^2)\), uniformly on the stated compact inverse-temperature intervals.

For the optional scaling, put \(\zeta=q/n\) and \(c=\bar C/n^3=O(\zeta^4)\). With \(L=\zeta^{-1/6}\) and \(\eta=L^{-1}\sqrt{\zeta+c}\), the derivative and adjustable kinetic terms are \(O(\zeta^{2/3})\), the cross excitation is \(O(\zeta^{11/6})\), and the spectator quartic is \(O(\zeta^{1/3})\). This verifies the claimed overall \(O(\zeta^{1/3})\) upper bound.

All these conclusions concern the actual block-subgroup space. A variational state there cannot be substituted into the full-singlet Gibbs principle without a further map giving full \(SU(M)\)-singlet support. The source keeps this remaining requirement explicit.

## Translated center

For the fixed vector \(t\) in source (28), the mean relative coordinate gives exactly the scalar shifts \(-qt/M\) and \(nt/M\). Their difference is \(-t\), so the off-block intertwiner is \(AZ-Z(B+t)\).

Translation preserves the relative kinetic expectation and entropy. Its extra mass energy is \(m^2nq|t|^2/2\). The deterministic Yukawa addition is bounded by \(16nq\sum_I|t_I|\le48nq|t|\). Since the translated Gaussian is still an independent factor, the additional mixed quartic expectation is exactly \(3M|t|^2\mathbb E\mathcal R_Z\).

For \(|t|\le T_0L\), increasing \(c_m^2\) by \(3T_0^2\) absorbs that mixed term, while the mass and Yukawa additions are bounded by \(C_{m,T_0}MqL^4\). The three subgroup actions and all domain arguments are unchanged. Thus (5)–(6) remain valid with constants depending also on \(T_0\). This conclusion requires a fixed translation; no derivative estimate for an adaptive, position-dependent translation is supplied or used.
