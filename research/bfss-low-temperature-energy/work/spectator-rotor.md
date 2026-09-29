# Spectator rotor

This note realizes \(L^2(PU(q))\), including its representation multiplicities, as an equivariant subspace of the **actual nine-boson \(q\times q\) spectator block**. The construction uses a bounded quantum-expander orbit and a normal tube with a fixed operator-norm width. Its kinetic cost is bounded by
\[
C\left(C_2/M+q^2+q^3/M\right),
\]
where \(1/(2M)\) is the actual rank-\(M\) kinetic coefficient. The spectator mass and self-quartic cost are \(O_m(Mq)\). This supplies a physical carrier for the residual \(SU(q)\) charge of [radial-screen-control.md](radial-screen-control.md).

It does not impose the remaining full \(SU(M)\) Gauss constraint. No equality between the spectator Hamiltonian and an abstract rotor Hamiltonian is asserted. Instead, the note constructs an isometry into the original matrix-coordinate Hilbert space and proves bounds on its actual quadratic forms.

The [entry](../ENTRY.md) was read in full. Hamiltonian and trace conventions are those of the [complete problem](../input/problem.md). All fermion spaces remain present; the internal spectator fermions may be placed in their invariant vacuum.

## Statement

Let
\[
\mathcal E_q=(\operatorname{Herm}_0(q))^9,\qquad
\langle X,Y\rangle=\sum_{I=1}^9\operatorname{Tr}(X_IY_I),
\qquad G_q=PU(q).
\]
Lebesgue measure on \(\mathcal E_q\) is the one determined by this Euclidean structure. Put
\[
T_Y=-\frac{\Delta_Y}{2M},\quad
V_Y=\frac M4\sum_{I,J}\|[Y_I,Y_J]\|_{\rm HS}^2,\quad
\mathsf M_Y=\frac{Mm^2}{2}\sum_I\operatorname{Tr}Y_I^2.
\tag{1}
\]
The \(SU(q)\) action is simultaneous conjugation. On \(G_q\), normalized Haar measure and the trace-normalized Lie algebra metric define the positive Casimir \(C_2\); the \(SU(q)\) adjoint eigenvalue is \(2q\).

There are absolute constants \(K_*,B_*,C_*>0\), independent of \(q,M,m\), such that for every integer \(q\ge2\) and \(M\ge K_*q\), there is an equivariant isometry
\[
\mathcal V_{q,M}:L^2(G_q)\longrightarrow L^2(\mathcal E_q)
\tag{2}
\]
with the following properties:

* Its image has position support \(\max_I\|Y_I\|_{\rm op}\le B_*\).
* It maps the Casimir form domain into the Euclidean kinetic form domain and satisfies
  \[
  \langle\mathcal Vf,T_Y\mathcal Vf\rangle
  \le C_*\left[
  \frac{\langle f,C_2f\rangle}{M}
  +\left(q^2+\frac{q^3}{M}\right)\|f\|^2
  \right].
  \tag{3}
  \]
* On this support,
  \[
  V_Y+\mathsf M_Y\le
  \left(81B_*^4+\frac92m^2B_*^2\right)Mq.
  \tag{4}
  \]

Thus the spectator bosonic energy \(T_Y+V_Y+\mathsf M_Y\) on a center-neutral carrier of Casimir \(c_\mu\) is at most
\[
C_m\left(c_\mu/M+q^2+q^3/M+Mq\right).
\tag{5}
\]
The regime \(q=o(M)\) eventually satisfies the theorem's hypothesis. In that regime \(q^3/M\le q^2\) eventually. The case \(q=1\) is the trivial group and zero-dimensional internal traceless block.

## Expander background

There are traceless Hermitian tuples \(A^{(q)}\in\mathcal E_q\) and fixed \(B_0,\gamma>0\) such that
\[
\max_I\|A_I\|_{\rm op}\le B_0,\qquad
\sum_I\|[K,A_I]\|_{\rm HS}^2
\ge\gamma\|K\|_{\rm HS}^2
\quad(\operatorname{Tr}K=0).
\tag{6}
\]
The last inequality holds for complex matrices as well as Hermitian ones.

For existence, use the Hermitian \(D=4\) theorem of Hastings, [*Random Unitaries Give Quantum Expanders*, p. 2, equation (3) and the following main-result paragraph](https://arxiv.org/pdf/0706.0556). Two independent unitary matrices, together with their adjoints, define a self-adjoint averaging channel whose nontrivial spectral radius is, with probability tending to one, at most a fixed number less than one. Their real and imaginary parts give four Hermitian matrices satisfying (6). Subtract scalar traces and pad with five zeros. The operator norms are at most two. This proves existence for each sufficiently large \(q\). For the finitely many smaller \(q\ge2\), choose two unitaries with scalar joint commutant; compactness in each finite-dimensional traceless unit sphere gives a positive gap. Taking the minimum over these finitely many gaps yields uniform constants.

More explicitly, if
\[
\Phi(K)=\frac14\sum_{a=1}^2
(U_aKU_a^*+U_a^*KU_a),
\]
then the four Hermitian parts obey
\[
\sum_{a=1}^2\left(
\|[\operatorname{Re}U_a,K]\|_{\rm HS}^2+
\|[\operatorname{Im}U_a,K]\|_{\rm HS}^2\right)
=4\langle K,(1-\Phi)K\rangle_{\rm HS}.
\]
Scalar subtraction changes no commutator. The Hermitian extension implies the complex version of (6) by writing \(K\) as Hermitian plus \(i\) times Hermitian.

Fix one such tuple at each rank. Write \(\mathfrak g_q=\operatorname{Herm}_0(q)\), identifying \(K\in\mathfrak g_q\) with the tangent direction \(iK\). Define
\[
L_AK=(i[K,A_I])_I,\qquad I_A=L_A^*L_A.
\]
Then
\[
\gamma1\le I_A\le4\cdot9B_0^2\,1.
\tag{7}
\]
The stabilizer of \(A\) in \(SU(q)\) is its center, so its orbit is \(G_q\).

## Normal tube

Let
\[
\mathcal N_q=(\operatorname{Ran}L_A)^\perp=\ker L_A^*,
\qquad \dim\mathcal N_q=8(q^2-1).
\]
Normality is equivalent to
\[
\sum_I[A_I,E_I]=0.
\tag{8}
\]
Choose a fixed positive \(\delta\) small enough that
\[
\delta<\min\left\{
1,\frac{\sqrt\gamma}{8\sqrt9},
\frac{\gamma}{16\cdot9B_0}
\right\}.
\tag{9}
\]
Put \(\mathcal D_q=\{E\in\mathcal N_q:\max_I\|E_I\|_{\rm op}<\delta\}\), and define
\[
F:G_q\times\mathcal D_q\longrightarrow\mathcal E_q,
\qquad F(U,E)=U(A+E)U^*.
\tag{10}
\]

### Global injectivity

For any unitary \(U\), write
\[
d(U)=\min_{|\zeta|=1}\|U-\zeta1\|_{\rm HS}.
\]
The expander gap applied to \(U-(\operatorname{Tr}U/q)1\) gives
\[
\begin{aligned}
\sum_I\|UA_IU^*-A_I\|_{\rm HS}^2
&\ge\gamma\left(q-\frac{|\operatorname{Tr}U|^2}{q}\right)\\
&\ge\frac\gamma2\,d(U)^2.
\end{aligned}
\tag{11}
\]
For normal \(E\), cyclicity and (8) give
\(\sum_I\operatorname{Tr}E_I[U,A_I]=0\).
If \(\zeta\) minimizes \(d(U)\), this yields the exact cancellation
\[
\sum_I\operatorname{Tr}E_I(UA_IU^*-A_I)
=\sum_I\operatorname{Tr}E_I[U,A_I](U^*-\bar\zeta1).
\]
Consequently
\[
\left|\sum_I\operatorname{Tr}E_I(UA_IU^*-A_I)\right|
\le2\cdot9B_0\delta\,d(U)^2.
\tag{12}
\]
Combining (11)--(12) proves
\[
\|A+E-UAU^*\|_{\rm HS}^2-\|E\|_{\rm HS}^2
\ge\left(\frac\gamma2-4\cdot9B_0\delta\right)d(U)^2.
\tag{13}
\]
The coefficient is positive by (9). Thus \(A\) is the unique closest point on its orbit to \(A+E\), modulo the scalar stabilizer. Conjugation gives the corresponding statement at every \(F(U,E)\). If two pairs have the same image, their unique closest orbit points agree, and then their normal coordinates agree. This proves global injectivity.

### Metric and Jacobian

Use left-translated Lie algebra coordinates at \(U\), so the tangent vector \(K\) is \(Ue^{itK}\). Up to conjugation, the differential is
\[
DF_{(U,E)}(K,V)=(L_A+L_E)K+V,\qquad V\in\mathcal N_q.
\tag{14}
\]
Let \(P_T,P_{\mathcal N}\) be the orthogonal projections at \(A\). Its tangent/normal block form is
\[
\begin{pmatrix}
L_A(1+I_A^{-1}L_A^*L_E)&0\\
P_{\mathcal N}L_E&1
\end{pmatrix}.
\tag{15}
\]
For normal \(E\), the Jacobi identity and (8) show that \(L_A^*L_E\) is self-adjoint. Also
\[
\|L_E\|\le2\sqrt9\,\delta,\qquad
\|I_A^{-1/2}L_A^*L_EI_A^{-1/2}\|
\le\frac{2\sqrt9\,\delta}{\sqrt\gamma}<\frac14.
\tag{16}
\]
It follows from (7), (15), and (16) that \(DF\) and \(DF^{-1}\) have operator norms bounded by constants independent of \(q,U,E\), when the domain uses the trace Lie algebra metric and the Euclidean normal metric. In particular \(F\) is a local diffeomorphism. Its globally injective image is open, and (10) is a diffeomorphism onto that image.

Let \(dU\) be normalized Haar measure and \(dE\) Euclidean normal measure. The Euclidean volume pullback is
\[
dY=J(E)\,dU\,dE,\qquad
J(E)=J_0\det(1+I_A^{-1}L_A^*L_E)>0.
\tag{17}
\]
Precisely, \(J_0=\operatorname{Vol}(G_q,g_{\rm tr})\sqrt{\det I_A}\), where \(g_{\rm tr}\) is the bi-invariant trace metric and the volume is its Riemannian volume. This factor converts normalized Haar measure to the orbit measure. Its size need not be bounded uniformly. The determinant in (17) is positive by (16), fixing the orientation continuously from \(E=0\). The normal-connection block in (15) does not change the determinant.

### Logarithmic derivative

The uniform estimate needed for the kinetic form is
\[
\boxed{\quad
\|\nabla_{\mathcal N}\log J(E)\|_{\rm HS}^2\le Cq^3.
\quad}
\tag{18}
\]
To prove it, set
\[
T_E=(I_A+L_A^*L_E)^{-1}.
\]
Equations (7), (16) imply \(0<T_E\le C1\). For a normal variation \(V\),
\[
D\log J(E)[V]=\operatorname{Tr}_{\mathfrak g_q}
(T_E L_A^*L_V).
\tag{19}
\]
Choose an orthonormal Hermitian traceless basis \(t_a\), and put
\(K_a=T_E^{1/2}t_a\). Formula (19) represents the gradient as the normal projection of
\[
\left(\sum_a[K_a,[K_a,A_I]]\right)_{I=1}^9.
\tag{20}
\]
The frame bound \(T_E\le C1\) gives
\[
\sum_aK_a^2\le C\sum_at_a^2
=C(q-q^{-1})1\le Cq1.
\tag{21}
\]
The completely positive self-adjoint map
\(\Psi(X)=\sum_aK_aXK_a\)
therefore has Hilbert--Schmidt operator norm at most \(Cq\). For example, its operator norm on matrices and the operator norm of its trace-dual are both bounded by \(\|\Psi(1)\|_{\rm op}\le Cq\); interpolation gives the Hilbert--Schmidt bound. Equivalently one may use the Schwarz inequality for a subunital completely positive map and then take the trace.

Expanding the double commutator in (20) and using (21) consequently gives
\[
\left\|\sum_a[K_a,[K_a,A_I]]\right\|_{\rm HS}
\le Cq\|A_I\|_{\rm HS}.
\]
Since \(\sum_I\|A_I\|_{\rm HS}^2\le9B_0^2q\), this proves (18). This \(q^3\) bound replaces the larger estimate obtained by bounding each coordinate derivative separately.

## Normal state

Let \(\gamma_{q,M}\) be the centered Gaussian probability measure on \(\mathcal N_q\) with density proportional to \(e^{-M\|E\|_{\rm HS}^2}\). For a unit vector \(v\in\mathbb C^q\), the real Gaussian variable \(v^*E_Iv\) has variance at most \(1/(2M)\): its defining linear functional has Euclidean norm at most one, and orthogonal projection onto \(\mathcal N_q\) cannot increase that norm.

A \(1/4\)-net of the complex unit sphere has cardinality at most \(9^{2q}\), and the Hermitian operator norm is at most twice the maximum absolute quadratic form over that net. A union bound therefore gives fixed positive constants \(c,C\) with
\[
\gamma_{q,M}\!\left\{\max_I\|E_I\|_{\rm op}>a\right\}
\le18\exp(Cq-cMa^2).
\tag{22}
\]
No independence among the nine projected matrices is required.

Choose a fixed Lipschitz function \(\chi(E)\) that equals one when
\(\max_I\|E_I\|_{\rm op}\le\delta/3\), vanishes when that maximum is at least \(\delta/2\), and obeys
\(\|\nabla_{\mathcal N}\chi\|\le C/\delta\) almost everywhere. The maximum of these operator norms is one-Lipschitz in the product Hilbert--Schmidt norm, so such a cutoff exists. Define
\[
\phi_{q,M}(E)=
\frac{\chi(E)\,\gamma_{q,M}(E)^{1/2}}
{\left(\int\chi^2\,d\gamma_{q,M}\right)^{1/2}}.
\tag{23}
\]
By increasing the fixed \(K_*\), (22) ensures the denominator squared is at least \(1/2\) whenever \(M\ge K_*q\), \(q\ge2\). The discarded Gaussian probability is at most \(18e^{Cq-cM\delta^2}\).

Since \(\dim\mathcal N_q=8(q^2-1)\),
\[
\int\|\nabla\phi_{q,M}\|^2\,dE
\le C\left(M^2\int\|E\|^2\,d\gamma_{q,M}+1\right)
\le CMq^2.
\tag{24}
\]
The constants absorb the fixed cutoff slope and the normalization lower bound. The support lies strictly inside \(\mathcal D_q\).

## Physical embedding

Define
\[
(\mathcal V f)(F(U,E))
=J(E)^{-1/2}f(U)\phi_{q,M}(E),
\tag{25}
\]
and extend by zero outside the tube. Equations (17), (23) prove
\[
\|\mathcal Vf\|_{L^2(\mathcal E_q)}=\|f\|_{L^2(G_q)}.
\]
Thus (25) is an exact isometry; no approximation of the measure or the representation inner product is involved.

Under physical conjugation by \(g\in SU(q)\), the coordinate \(U\) changes to \(g^{-1}U\), while \(E\), \(J(E)\), and \(\phi(E)\) are unchanged. Consequently (25) intertwines the left regular action with the physical gauge action. The center acts trivially, precisely as required for \(PU(q)\).

For smooth \(f\), the inverse-metric bound after (16) gives
\[
\begin{aligned}
\int_{\mathcal E_q}\|\nabla(\mathcal Vf)\|^2\,dY
\le C\int_{G_q\times\mathcal N_q}
\bigg[
&\phi^2\|\nabla_G f\|^2\\
&+|f|^2\left\|\nabla\phi-\frac12\phi\nabla\log J\right\|^2
\bigg]\,dU\,dE.
\end{aligned}
\tag{26}
\]
The group gradient uses the trace-normalized left-invariant frame; its squared norm integrates to \(\langle f,C_2f\rangle\). The bi-invariant Casimir is the same for the left- and right-invariant frames. Equations (18), (24), and the elementary two-term square bound imply
\[
\int\|\nabla(\mathcal Vf)\|^2\,dY
\le C\left[
\langle f,C_2f\rangle+(Mq^2+q^3)\|f\|^2
\right].
\tag{27}
\]
Dividing by \(2M\) proves (3).

For domain control, the normal cutoff has compact support inside \(\mathcal D_q\), and \(G_q\) is compact. At each fixed rank the resulting physical support is compactly contained in the open tube. The cutoff is Lipschitz, \(J\) is smooth and positive there, and the coordinate map is a smooth diffeomorphism. Thus the right side of (25), first for smooth \(f\), has an \(H^1\) zero extension. One may approximate the normal cutoff by smooth cutoffs with the same interior support and bounded Sobolev norm. Finally smooth group functions are dense in the Casimir form domain; (27) gives completion in the Euclidean kinetic form norm. No second derivatives of the cutoff and no rank-uniform lower bound on \(J_0\) are needed.

## Actual energy

Every point in the image support obeys
\[
\|Y_I\|_{\rm op}\le B_0+\delta/2=:B_*.
\tag{28}
\]
Hence \(\sum_I\operatorname{Tr}Y_I^2\le9B_*^2q\) and
\(\|[Y_I,Y_J]\|_{\rm HS}^2\le4B_*^4q\).
These pointwise estimates prove (4), independently of the rotor representation.

### Cross interaction

Let \(A_I^{\rm c}\) be arbitrary \(n\times n\) corner matrices and let \(Z_I\) be the actual \(n\times q\) cross coordinates, with \(M=n+q\). Write
\[
X_I^0=\begin{pmatrix}A_I^{\rm c}&Z_I\\Z_I^*&0\end{pmatrix},
\qquad
X_I=X_I^0+\begin{pmatrix}0&0\\0&Y_I\end{pmatrix},
\qquad
\mathcal R_Z=\sum_I\|Z_I\|_{\rm HS}^2.
\]
The new off-diagonal commutator is
\[
D^Y_{IJ}=
\begin{pmatrix}
0&Z_IY_J-Z_JY_I\\
-(Z_IY_J-Z_JY_I)^*&0
\end{pmatrix},
\]
so
\[
\frac M4\sum_{I,J}\|D^Y_{IJ}\|_{\rm HS}^2
\le18MB_*^2\mathcal R_Z.
\tag{29}
\]
The bottom diagonal commutator changes by \([Y_I,Y_J]\). Its interference with
\(Z_I^*Z_J-Z_J^*Z_I\)
has absolute value at most a numerical constant times
\(MB_*^2\mathcal R_Z\), using
\(\|Z_I^*Z_J\|_1\le\|Z_I\|_{\rm HS}\|Z_J\|_{\rm HS}\).
There is no interference with the upper-left corner commutator.

Let \(D^A_{IJ}\) denote the existing off-diagonal commutator of \(X_I^0,X_J^0\), and define
\[
V_{\mathrm{off},A}=\frac M4\sum_{I,J}\|D^A_{IJ}\|_{\rm HS}^2.
\]
For every \(\eta>0\), the square inequality gives the full potential comparison
\[
\boxed{\quad
V_M(X)\le V_M(X^0)+V_Y
+\eta V_{\mathrm{off},A}
+C(1+\eta^{-1})MB_*^2\mathcal R_Z.
\quad}
\tag{30}
\]
The term \(\eta V_{\mathrm{off},A}\) is necessary: adding \(Y\) also changes its interference with the pre-existing corner-cross commutator. In particular, (29) alone is not an additive bound for that full change.

These estimates allow arbitrary quantum correlations with \(Y\), because (28)--(30) hold pointwise. For the adaptive screen in the preceding source, \(\langle\mathcal R_Z\rangle=O(q+\langle L\rangle/M)\), so the last term at fixed \(\eta\) is \(O(Mq+\langle L\rangle)\).

The mass addition is exactly \(\mathsf M_Y\). The full BFSS Yukawa addition linear in \(Y\) admits a sharper bound using its matrix trace norm. Write \(h(X)\) for the real antisymmetric one-particle coefficient of the Clifford quadratic. In the normalization of [operator-audit.md](operator-audit.md#confinement-estimate), skew-block diagonalization gives
\[
\|F_M(X)\|=\frac14\|h(X)\|_1
\le4\sum_I\|\operatorname{ad}_{X_I}\|_1
\le8M\sum_I\|X_I\|_1.
\]
For the first inequality, each of the sixteen-dimensional gamma matrices has trace norm sixteen. For the second, diagonalize \(X_I\): the adjoint eigenvalues are differences of its eigenvalues, whose absolute values sum to at most \(2M\|X_I\|_1\). The zero scalar direction does not change this sum. Applying this to the rank-\(q\) block \(Y\) gives
\[
\boxed{\quad \|F_M(Y)\|\le72B_*Mq.\quad}
\tag{31}
\]
Thus its worst-case cost is \(O(Mq)\), including arbitrary correlations with all other fermions. No cancellation or fermionic twist positivity is used. All internal spectator fermions can be put in their invariant vacuum while retaining the full fermionic Hilbert space of the model.

## Charge neutralization

Peter--Weyl decomposition gives
\[
L^2(PU(q))=
\bigoplus_{\mu\ {\rm center\ neutral}}
V_{\bar\mu}^{\rm left}\otimes V_\mu^{\rm right}.
\tag{32}
\]
Equation (25) therefore supplies every center-neutral carrier with its full right multiplicity inside the actual spectator bosons. Right translations need not be symmetries of the compressed physical Hamiltonian: (3)--(5) give a uniform form bound on each entire Casimir block, which is all that is required here.

Suppose the remaining degrees of freedom carry an invariant state
\[
\sigma=\bigoplus_\mu p_\mu\,1_{V_\mu}/d_\mu\otimes\sigma_\mu.
\]
For each block, pair \(V_\mu\) with the left carrier in (32) into its normalized singlet, keep the right carrier maximally mixed, and apply the physical isometry (25). The resulting state is an exact \(SU(q)\) singlet. Its reduced state on the pre-existing degrees of freedom remains \(\sigma\), and its entropy is exactly \(S(\sigma)\). Its spectator kinetic energy obeys
\[
\langle T_Y\rangle
\le C\left[
\frac{\sum_\mu p_\mu C_2^{SU(q)}(\mu)}M+q^2+\frac{q^3}{M}
\right].
\tag{33}
\]
The construction is first defined on finite representation sums; the isometry and the nonnegative Casimir bound extend it to any state with finite mean Casimir and finite entropy.

If necessary one can first twirl the pre-existing state under \(SU(q)\). This preserves expectation values of invariant operators, preserves its mean Casimir, and does not decrease entropy. In the adaptive-screen application, the total fundamental and antifundamental degrees agree, so the added-color center acts trivially. The charge estimate proved there is
\[
\sum_\mu p_\mu C_2^{SU(q)}(\mu)\le144\,\mathbb E C_\lambda.
\tag{34}
\]
The adaptive dilation commutes with this \(SU(q)\) action. Thus \(\mathbb E C_\lambda=O(kn^2)\) gives angular spectator cost \(O(kn)\) when \(M\) and \(n\) are comparable.

The auxiliary group variable in (25) is only a coordinate used to construct physical wavefunctions. Equations (2), (25), and (33) place the carrier in the actual \(q\times q\) matrix block and use its prescribed kinetic coefficient. The construction commutes with the separate corner \(SU(n)\) action and carries zero relative block \(U(1)\) charge. Consequently it completes the added \(SU(q)\) constraint for the partial screen. Projection or recovery for the full enlarged group \(SU(M)\) remains a separate problem.

## Scaled background

The background amplitude can be increased without losing the explicit kinetic estimate. Let \(L\ge1\), and assume \(ML^2\ge K_*q\). The preceding construction is valid for every positive real kinetic parameter, not only integer parameters, so it can be applied with \(M'=ML^2\). Put \(D_q=9(q^2-1)\), and let
\[
(\mathcal D_L\psi)(Y)=L^{-D_q/2}\psi(Y/L),
\qquad
\mathcal V^{(L)}_{q,M}=\mathcal D_L\mathcal V_{q,ML^2}.
\tag{35}
\]
This is again an exact equivariant isometry into the same physical bosonic space. It uses background \(LA\) and normal operator-norm cutoff of width \(\delta L\). In the physical normal coordinate \(E=LE'\), the Gaussian factor is \(e^{-M\|E\|^2/2}\); its variance is unchanged by the background scaling.

Conjugation by \(\mathcal D_L\) gives the exact kinetic identity
\(\mathcal D_L^*T_M\mathcal D_L=T_{ML^2}\).
Thus
\[
\boxed{\quad
\langle\mathcal V^{(L)}f,T_Y\mathcal V^{(L)}f\rangle
\le C\left[
\frac{\langle f,C_2f\rangle}{ML^2}
+\left(q^2+\frac{q^3}{ML^2}\right)\|f\|^2
\right].
\quad}
\tag{36}
\]
In particular the Gaussian kinetic term remains \(O(q^2)\). The discarded Gaussian probability is at most
\[
18\exp(Cq-cML^2\delta^2).
\tag{37}
\]
The image support satisfies \(\|Y_I\|_{\rm op}\le B_*L\), so the separate actual energy costs are
\[
\mathsf M_Y\le\frac92m^2B_*^2MqL^2,\qquad
V_Y\le81B_*^4MqL^4,\qquad
\|F_M(Y)\|\le72B_*MqL.
\tag{38}
\]
The cross comparison (30) remains valid with \(B_*^2\) replaced by \(B_*^2L^2\). Averaging a carrier distribution, the resulting spectator bound is therefore
\[
C\left[
\frac{\mathbb EC_2}{ML^2}
+q^2+\frac{q^3}{ML^2}
+Mq\bigl(L^4+m^2L^2+L\bigr)
\right],
\tag{39}
\]
in addition to the explicitly stated mixed-cross term. This corollary is a change of physical coordinates with the prescribed rank-\(M\) kinetic operator; it introduces no extra degrees of freedom.

## Review

The [independent review](spectator-rotor-review.md) passes equations (1)--(39). Separate reviewers checked the global tube geometry and Jacobian derivative, and the Gaussian cutoff, kinetic form domain, equivariance, entropy, interaction comparison, and scaled-background corollary. The only correction during review was the left-invariant frame terminology; it changed no formula. No full-rank pressure convergence statement is made.
