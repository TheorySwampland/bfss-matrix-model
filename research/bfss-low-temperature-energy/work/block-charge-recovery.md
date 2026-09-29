# Block charge recovery

This note combines the [adaptive partial screen](radial-screen-control.md) and the [physical spectator rotor](spectator-rotor.md) inside the actual rank-\(M=n+q\) BFSS Hilbert space. It enforces the complete block subgroup \(S(U(n)\times U(q))\), controls the complete enlarged Hamiltonian including every Yukawa term, and loses at most the original corner carrier entropy. The construction retains the full fermion space and uses the prescribed rank-\(M\) kinetic, quartic, and mass coefficients.

The resulting state is invariant under the block subgroup. It has not been made a full \(SU(M)\) singlet. Consequently the theorem below is a physical block-subgroup recovery result, not a comparison of the full-singlet partition functions or a planar-limit proof.

The [entry](../ENTRY.md) and [complete problem](../input/problem.md) were read. All constants below are independent of matrix rank.

## Statement

Let \(\rho_A\) be an invariant state on the complete ambient rank-\(n\) corner Hilbert space, with all corner fermions present. Assume
\[
R_A^2:=\sum_I\operatorname{Tr}A_I^2\le Kn
\quad\text{on its position support},\qquad
\operatorname{Tr}\rho_AH_{n,m}\le E_0n^2,\qquad S(\rho_A)<\infty.
\tag{1}
\]
Write its charge decomposition as
\[
\rho_A=\bigoplus_\lambda p_\lambda\,1_{V_\lambda}/d_\lambda
\otimes\sigma_\lambda,\qquad
\bar C=\sum_\lambda p_\lambda C_\lambda,\qquad
D_{\mathrm{car}}=\sum_\lambda p_\lambda\log d_\lambda.
\tag{2}
\]
Assume its charge support is \(C_\lambda\le R\), and choose
\[
9q\le n,\qquad
q\ge\left\lceil\sqrt{R/(32n)}\right\rceil,\qquad M=n+q.
\tag{3}
\]
Let \(L\ge1\) be an optional spectator amplitude. Require
\[
ML^2\ge K_*q,
\tag{4}
\]
where \(K_*\) is the absolute constant of the scaled spectator-rotor construction.

There is a state \(\widehat\rho\) in the actual ambient rank-\(M\) Hilbert space, supported in the invariant subspace of
\[
H_{n,q}=S(U(n)\times U(q))\subset SU(M),
\]
such that
\[
\boxed{\qquad
S(\widehat\rho)\ge S(\rho_A)-D_{\mathrm{car}},
\qquad}
\tag{5}
\]
and, for every \(0<\eta\le1\),
\[
\boxed{\quad
\operatorname{Tr}\widehat\rho H_{M,m}
\le\operatorname{Tr}\rho_AH_{n,m}
+C_{m,K,E_0}\left[
\eta n^2+
\frac{1+\eta^{-1}}{L^2}\left(qn+\frac{\bar C}{n}\right)
+L\sqrt{n\bar C}
+MqL^4
\right].
\quad}
\tag{6}
\]
For \(q=1\), the internal spectator group and its rotor are trivial; the same estimates apply whenever the representation condition (3) holds. No charge or spatial cutoff is inserted into the target Hamiltonian.

At \(L=1\), if \(q/n\to0\) and \(\bar C/n^3\to0\), choosing \(\eta\) tending to zero with \((q/n+\bar C/n^3)/\eta\to0\) makes the added energy \(o(n^2)\). If also \(D_{\mathrm{car}}=o(n^2)\), the Gibbs variational value loses at most \(o(n^2)\) on every fixed compact interval of positive inverse temperatures. This conclusion concerns the block-subgroup state just constructed.

## Physical mode and state

Use the orthogonal traceless decomposition
\[
X_I=
\begin{pmatrix}
A_I+a v_I1_n&Z_I\\
Z_I^*&B_I+b v_I1_q
\end{pmatrix},\qquad
a=\sqrt{\frac{q}{nM}},\qquad
b=-\sqrt{\frac{n}{qM}},\qquad
a-b=\sqrt{\frac{M}{nq}}.
\tag{7}
\]
Here \(A_I\) and \(B_I\) are traceless, \(v_I\in\mathbb R\), and \(Z_I\in M_{n,q}(\mathbb C)\). Thus
\[
\sum_I\operatorname{Tr}X_I^2
=R_A^2+R_B^2+2\mathcal R_Z+|v|^2,\qquad
\mathcal R_Z=\sum_I\|Z_I\|_{\rm HS}^2.
\tag{8}
\]
The kinetic operators are the rank-\(M\) corner kinetic, the spectator kinetic, \(-\Delta_Z/(4M)\), and \(-\Delta_v/(2M)\). The fermion decomposition has eight complex copies of each color summand:
\[
(n^2-1)+2nq+(q^2-1)+1=M^2-1.
\]
No fermion mode is removed from the model.

Apply the partial-screen construction to (2), using the conjugate actual cross-mode carrier in each charge sector. Its boson degree obeys \(\ell_{\mathrm b,\lambda}\le2C_\lambda/n\). Take its adaptive frequency to be
\[
W(A)=\left(\omega_0^2 1+16\sum_I A_I^2\right)^{1/2},
\qquad \omega_0=c_m L,
\tag{9}
\]
where the fixed \(c_m\ge1\) will be chosen below. The partial-screen state \(\tau\) is an exact embedded \(SU(n)\) and relative \(U(1)\) singlet and satisfies
\[
S(\tau)=S(\rho_A)-D_{\mathrm{car}}.
\tag{10}
\]
Its corner multiplication observables, including the corner Yukawa term, have their original expectations. Its corner kinetic energy is controlled by the derivative estimate in the partial-screen source.

Twirl \(\tau\) under the added \(SU(q)\). This commutes with the already imposed constraints, preserves every \(SU(q)\)-invariant energy term used below, and does not decrease entropy. The screen's equal total fundamental and antifundamental degrees imply that the added center acts trivially. Its mean added-color Casimir obeys
\[
\langle C_2^{SU(q)}\rangle\le144\bar C.
\tag{11}
\]

Apply the spectator rotor singlet-pair construction to this twirled state, using the actual \(q\times q\) bosonic block and retaining its right representation multiplicity. This preserves the entire twirled \(A\)-plus-cross marginal and its entropy. It supplies an exact added \(SU(q)\) singlet, with support
\[
\max_I\|B_I\|_{\rm op}\le B_*L,
\]
and kinetic cost
\[
\langle T_B^{(M)}\rangle
\le C\left[
\frac{\bar C}{ML^2}+q^2+\frac{q^3}{ML^2}
\right].
\tag{12}
\]
Place the internal spectator fermions and relative-color fermions in their invariant Fock vacua. Put the nine relative coordinates in the independent mass-\(M\), frequency-one Gaussian. In particular
\[
\mathbb E|v|^2=\frac9{2M},\qquad
\langle T_v+\mathsf M_v\rangle=\frac94(1+m^2).
\tag{13}
\]
These additional factors are pure and invariant under the block subgroup.

The product of the corner \(SU(n)\), added \(SU(q)\), and relative \(U(1)\) actions covers \(H_{n,q}\). Their singlet conditions therefore give the asserted block-subgroup support. Equations (10)--(12) prove (5). This argument uses the rotor as physical wavefunctions in the \(B\) coordinates, not as an extra Hilbert-space factor in the target theory.

The optional scale \(L\) follows exactly by dilating the rotor coordinates. If its unit-amplitude construction has kinetic mass parameter \(M'=ML^2\), the physical dilation \(B=LY\) sends \(-\Delta_B/(2M)\) to \(-\Delta_Y/(2M')\). Therefore its Casimir and logarithmic-Jacobian costs are divided by \(ML^2\), while its Gaussian vacuum contribution remains \(O(q^2)\). Its mass and quartic support bounds become \(O_m(MqL^2)\) and \(O(MqL^4)\).

## Complete quartic

Put \(D_I=\operatorname{diag}(A_I+av_I,B_I+bv_I)\), and let \(Y_I\) be the off-diagonal matrix in (7). Diagonal and off-diagonal commutators are orthogonal. Thus the exact expansion is
\[
\begin{aligned}
V_M(D+Y)={}&V_M(A)+V_M(B)+V_M(Y)\\
&+\frac M2\sum_{I,J}\operatorname{Re}
\langle[D_I,D_J],[Y_I,Y_J]\rangle_{\rm HS}\\
&+\frac M4\sum_{I,J}
\|[D_I,Y_J]+[Y_I,D_J]\|_{\rm HS}^2 .
\end{aligned}
\tag{14}
\]
There is coefficient one on the original corner quartic.

Define
\[
U_A=\sum_{I,J}\|A_IZ_J\|_{\rm HS}^2,\qquad
U_B=\sum_{I,J}\|Z_IB_J\|_{\rm HS}^2.
\]
For the upper diagonal interference in (14), the summed trace equals
\[
2\left\|\sum_I A_IZ_I\right\|_{\rm HS}^2
-2\sum_{I,J}\operatorname{Re}
\langle A_IZ_J,A_JZ_I\rangle_{\rm HS}.
\]
Its absolute value is at most \(20U_A\), by Cauchy--Schwarz over nine species. The lower-block calculation similarly gives \(20U_B\). The off-diagonal matrix in the last line of (14) has upper-right block
\[
A_IZ_J-A_JZ_I+Z_IB_J-Z_JB_I
+(a-b)(v_IZ_J-v_JZ_I).
\]
The sums of squared norms of the first two groups are at most \(4U_A\), \(4U_B\), while that of the last group is at most \(2(a-b)^2|v|^2\mathcal R_Z\). Applying the three-term square inequality gives
\[
\boxed{\quad
V_M(X)\le
V_M(A)+V_M(B)+V_M(Y)
+16M(U_A+U_B)
+3M(a-b)^2|v|^2\mathcal R_Z.
\quad}
\tag{15}
\]

The spectator support implies \(U_B\le9B_*^2L^2\mathcal R_Z\). Since the relative Gaussian is an independent factor, the last term has expectation
\[
\frac{27M}{2nq}\langle\mathcal R_Z\rangle
\le\frac{27M}{2}\langle\mathcal R_Z\rangle.
\tag{16}
\]
This is the only independence needed in the quartic estimate; arbitrary spectator-screen correlations are allowed.

The cross mass is \(Mm^2\mathcal R_Z\). Choose
\[
c_m^2\ge1+m^2+144B_*^2+27/2.
\tag{17}
\]
Then (9), (15), and (16) show that the adaptive oscillator expectation bounds the cross kinetic, cross mass, and every mixed quartic term above. The partial-screen estimates give
\[
\begin{aligned}
\langle h_{\mathrm{sc}}(A)\rangle
&\le C_{m,K}L(qn+\sqrt{n\bar C}),\\
\langle V_M(Y)\rangle
&\le \frac{C_m}{L^2}(qn+\bar C/n),\\
\langle\mathcal R_Z\rangle
&\le\frac{9qn+\bar\ell_{\mathrm b}}{2M\omega_0},
\qquad \bar\ell_{\mathrm b}\le2\bar C/n .
\end{aligned}
\tag{18}
\]
The square-root bound uses concavity after averaging the charge-dependent oscillator estimate. Twirling and rotor recovery preserve these \(SU(q)\)-invariant expectations. The spectator mass and quartic themselves are at most \(C_mMqL^4\).

## Complete Yukawa

For a real antisymmetric one-body matrix \(h\) and Majorana generators satisfying \(\{\gamma_a,\gamma_b\}=2\delta_{ab}\), the quadratic operator
\[
F(h)=\frac i4\sum_{a,b}h_{ab}\gamma_a\gamma_b
\]
has norm \(\frac14\operatorname{tr}|ih|\). This follows by orthogonally reducing \(h\) to two-dimensional antisymmetric blocks. In the BFSS normalization,
\[
F_M(X)=F\!\left(\sum_I\Gamma^I\otimes D(X_I)\right),
\]
where \(D(X_I)\) is the real antisymmetric adjoint action on Hermitian color coordinates, with an irrelevant sign convention. The spin dimension is sixteen. For Hermitian \(X\), the absolute adjoint eigenvalues are the pair differences of its eigenvalues, so
\[
\operatorname{tr}|D(X)|
=\sum_{a,b}|x_a-x_b|
\le2M\|X\|_1.
\]
Consequently
\[
\boxed{\qquad
\|F_M(X)\|\le8M\sum_I\|X_I\|_1.
\qquad}
\tag{19}
\]
This is a pointwise operator bound on the full fermion Fock space.

The contribution from \(\operatorname{diag}(A_I,0)\) splits into the original corner Yukawa \(F_n(A)\) and a cross-fermion operator. The latter has real one-body dimension \(32nq\) and squared Hilbert--Schmidt norm \(32qR_A^2\), since \(\operatorname{Tr}(\Gamma^I\Gamma^J)=16\delta_{IJ}\). Hence
\[
\|F_{\mathrm{cross}}(A)\|
\le8q\sqrt n\,R_A
\le8\sqrt K\,qn.
\tag{20}
\]
The corner \(F_n(A)\) retains its original expectation through the construction.

For the spectator block, (19) and its support give
\[
\|F_M(\operatorname{diag}(0,B))\|
\le72B_*LMq.
\tag{21}
\]
This includes both the spectator and cross fermions, independently of their correlations with \(B\).

For the cross tuple \(Y\), \(\|Y_I\|_1=2\|Z_I\|_1\le2\sqrt q\|Z_I\|_{\rm HS}\). Jensen and (18) therefore give
\[
\begin{aligned}
\langle|F_M(Y)|\rangle
&\le48M\sqrt{q\langle\mathcal R_Z\rangle}\\
&\le\frac{48}{\sqrt{2\omega_0}}
\sqrt{Mq(9nq+\bar\ell_{\mathrm b})}\\
&\le C L^{-1/2}(nq+\sqrt{n\bar C}).
\end{aligned}
\tag{22}
\]
Here \(M\le2n\) and \(q\le n\). The estimate uses no bosonic parity assertion and no factorization of the spectator-screen state.

Finally the normalized relative color matrix \(t_0=\operatorname{diag}(a1_n,b1_q)\) has trace norm \(2\sqrt{nq/M}\). Equations (13) and (19) yield
\[
\langle|F_M(vt_0)|\rangle\le C\sqrt{nq}.
\tag{23}
\]
The four pieces exhaust the Yukawa term because it is linear in the bosonic coordinates. Every fermion mode remains in the target Hamiltonian, and none of these estimates uses a positive fermion path weight.

## Kinetic and rank coefficient

The adaptive derivative bound has constant \(C/\omega_0\le C_m/L\). Therefore
\[
\langle T_A^{(M)}\rangle_{\widehat\rho}
\le(1+\eta)\frac nM\operatorname{Tr}\rho_AT_n
+\frac{C_m(1+\eta^{-1})}{L^2}
\left(qn+\frac{\bar C}{n}\right).
\tag{24}
\]
The scaled rotor adds (12), and the center adds (13). The corner quartic and mass inherit the coefficient \(M/n\), while its fermionic term is unchanged. Their sum is thus at most
\[
\operatorname{Tr}\rho_AH_{n,m}
+\eta\operatorname{Tr}\rho_AT_n
+\frac qn\operatorname{Tr}\rho_A(V_n+\mathsf M_n)
+\frac{C_m(1+\eta^{-1})}{L^2}
\left(qn+\frac{\bar C}{n}\right).
\tag{25}
\]

On the input core, the established fermion bound gives \(\|F_n(A)\|\le C_Kn^2\). Since \(T_n,V_n,\mathsf M_n\ge0\), (1) implies
\[
\operatorname{Tr}\rho_A(T_n+V_n+\mathsf M_n)
\le(E_0+C_K)n^2.
\tag{26}
\]
This controls the two coefficient errors in (25) by \(C_{K,E_0}(\eta n^2+qn)\).

Combining (12)--(26) proves (6). Terms \(qn\), \(q^2\), \(q^3/(ML^2)\), \(Lqn\), \(LMq\), and \(\sqrt{nq}\) are absorbed by \(MqL^4\), using \(L\ge1\) and \(q\le n\). The rotor Casimir term is absorbed by \(L^{-2}\bar C/n\). The remaining cross excitation and Yukawa terms are at most \(CL\sqrt{n\bar C}\).

At fixed ranks and charge cutoff the representation carriers are finite dimensional. The partial-screen and rotor sources justify both isometries in their kinetic form domains. Twirling preserves their invariant quadratic-form expectations, and rotor recovery preserves the pre-existing marginal. The finite kinetic, coordinate second and fourth moments proved above control all terms of the polynomial BFSS form. Smooth form-core approximation followed by spectral approximation of the input state therefore justifies the density-matrix construction and (6). These arguments do not require differentiating a charge eigenvector as a function of \(A\).

## Actual Gibbs input

The radial IMS localization and charge conditioning already constructed in the partial-screen source produce inputs satisfying (1)--(3) from the actual full-singlet Gibbs state at rank \(N\), after removing \(1\le k=N-n\) colors. The case \(k=0\) requires no recovery. Uniformly at fixed positive mass and compact inverse-temperature interval,
\[
\bar C=O(kn^2),\qquad D_{\mathrm{car}}=O(kn),\qquad
R=n^3\sqrt{k/n},\qquad q/n=O((k/n)^{1/4}+n^{-1}).
\tag{27}
\]
Their conditioning cost in the corner Gibbs variational value is \(O(n^2\sqrt{k/n}\log(e n/k))\). In particular, for \(k/n\to0\), the choices in (27), \(L=1\), and \(\eta\) of order \(\sqrt{(q+k)/n}\) give an actual block-subgroup state with subplanar recovery cost and carrier entropy loss.

The same theorem retains quantitative amplitude dependence. If \(\zeta=q/n\to0\), \(\bar C/n^3=O(\zeta^4)\), and \(L=\zeta^{-1/6}\), then choosing \(\eta=L^{-1}\sqrt{\zeta+\bar C/n^3}\) makes the normalized energy overhead in (6) \(O(\zeta^{1/3})\). This is solely an estimate for the already constructed block-subgroup recovery; it does not include a later full-group gauge extension or its derivatives.

For relation to the original Gibbs variational value, the radial localized state remains a full rank-\(N\) singlet. The exact Haar corner formulas in [interacting-rank-control.md](interacting-rank-control.md#haar-corner) apply to it as well. Its radial fourth moment and total kinetic and potential expectations have the established \(O(N^2)\) scales, so deleting \(k\) colors costs \(O(kN)\) in energy and boundary entropy. Araki--Lieb, the charge-conditioning bound, and (5)--(6) then give the corresponding lower variational bound in the actual rank-\(M\) block-subgroup space. No full-\(SU(M)\) trace is substituted for that space.

## Translated center

The same theorem permits a fixed spectator translation \(t\in\mathbb R^9\) with \(|t|\le T_0L\), where \(T_0\) is fixed. Replace the relative Gaussian by the translate with mean
\[
v_0=-\sqrt{\frac{nq}{M}}\,t.
\tag{28}
\]
Then its diagonal scalar shifts are exactly \(-qt/M\) in the corner and \(nt/M\) in the spectator, keeping the full matrices traceless. The corresponding off-block intertwiner is \(AZ-Z(B+t)\). This is a fixed coordinate translation and introduces no derivative of the corner variable.

The relative kinetic and entropy are unchanged. Its extra mass cost is \(m^2nq|t|^2/2=O_{m,T_0}(nqL^2)\), and (23) is replaced by \(C(nq|t|+\sqrt{nq})\). The averaged final term of (15) becomes
\[
3M|t|^2\langle\mathcal R_Z\rangle
+\frac{27M}{2nq}\langle\mathcal R_Z\rangle.
\]
Increasing \(c_m^2\) in (17) by \(3T_0^2\) absorbs it in the same adaptive oscillator. Therefore (5)--(6) continue to hold with constants also depending on \(T_0\). All three block-subgroup constraints are unchanged. The assertion applies separately to each fixed translation; it makes no claim about an unlocalized position-dependent choice of translation.

## Remaining constraint

This completes the missing added-color \(SU(q)\) neutrality and the complete block Hamiltonian estimate using actual BFSS degrees of freedom. The remaining step is a physical recovery or induction from \(H_{n,q}\)-invariant states to full \(SU(M)\) singlets, with controlled energy and entropy. A group average that merely produces an invariant density is insufficient: full-singlet support is required. Neither that recovery nor uniqueness of the normalized rank pressure has been proved here.

## Review

The [independent complete review](block-charge-recovery-review.md) passes equations (1)–(28), including every Hamiltonian mode, amplitude scaling, translated center, the actual Gibbs input, and the full-group scope limitation. A second focused audit checked the entropy, exact marginal preservation, subgroup support, and form-domain passage. The root independently rederived the closed Hamiltonian and entropy estimates.
