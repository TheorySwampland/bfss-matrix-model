# Physical block dressing

A conditional Gaussian and two fermion rotations cancel the first two interface orders in the actual two-block singlet form. The remaining interface error is \(O_w(N^2/R^3)\), uniformly in the block ranks. All block-diagonal bosons remain dynamical. The exact spectral-coordinate metric, its orbital derivative, and its harmonic Jacobian are included. This is a physical gluing estimate for a specified Gaussian slow family; it does not improve the established vacuum or entropy exponent.

The complete [entry](../ENTRY.md) and [problem](../input/problem.md) were read. The input is the exact [block-coordinate geometry](dilute-geometry-review.md), the [first-correction identity](fast-first-correction.md), and the [unitary remainder method](unitary-fast-correction.md). The complete source passed an [independent review](physical-block-dressing-review.md), with a second complete mathematical check.

## Statement

Let \(N=n_1+n_2\), \(h=n_1n_2\), \(d=N^2-1\), and \(d_{\mathrm s}=n_1^2+n_2^2-1\). Both block ranks are positive. Write \(\mathfrak s\) and \(\mathfrak m\) for the block-diagonal and off-block real Hermitian color spaces. The relative scalar color belongs to \(\mathfrak s\). Let \(K=S(U(n_1)\times U(n_2))\), and let \(\mathcal F_{\mathrm s}^K\) be the invariant subspace of the complete slow fermion module.

For every \(w>0\), there is \(R_0(w)<\infty\) such that, for \(R\ge R_0(w)\), actual singlet isometries \(\mathcal I_{N,R,w}\) from \(\mathcal F_{\mathrm s}^K\) into the physical form domain satisfy

\[
\boxed{
\left\|\mathcal I_{N,R,w}^*H_N\mathcal I_{N,R,w}
-E_{\mathrm G}(N,w)1\right\|
\le {C N^2\over R^3}(1+w^2+w^{-4})
+o_{R,w}(N^2),
}
\tag{1}
\]

where \(C\) is numerical, the compression is a quadratic-form compression, and

\[
E_{\mathrm G}(N,w)
={9d_{\mathrm s}w\over4}
+{9\over Nw^2}
\left[n_1(n_1^2-1)+n_2(n_2^2-1)\right].
\tag{2}
\]

The last term in (1), divided by \(N^2\), tends to zero uniformly over all partitions \(n_1+n_2=N\) at fixed \(R,w\). No order of limits involving \(R\) has been interchanged with rank. The statement retains every invariant slow fermion label, so the estimate is uniform on the entire isometric image.

The scalar mass adds its own positive expectation. In particular,

\[
{1\over N^2}
\left\|\mathcal I^*{Nm^2|X|^2\over2}\mathcal I\right\|
\le C m^2(R^2+w^{-1}+R^{-1})+o_{R,w,m}(1).
\tag{3}
\]

The estimate (1) concerns an interface between two specified slow Gaussian blocks. Applying it recursively to correlated slow states would require an additional theorem.

## Actual coordinate and trial

Set

\[
q_R=\operatorname{diag}
\left(-{n_2R\over N}1_{n_1},{n_1R\over N}1_{n_2}\right).
\]

Use \(X_1=D=q_R+A_1\), where \(A_1\in\mathfrak s\), and \(X_I=A_I+Y_I\), where \(A_I\in\mathfrak s\), \(Y_I\in\mathfrak m\), \(2\le I\le9\). Every \(A_I\) is retained, including all nine relative-center variables. On the complex cross space \(W=\operatorname{Hom}(\mathbb C^{n_1},\mathbb C^{n_2})\), let

\[
\Omega Z=D_2Z-ZD_1=RZ+\Lambda(A_1)Z.
\tag{4}
\]

We use the same letter for the realification on \(\mathfrak m\). Put \(a_1=\|A_1\|_{\rm op}\). On \(a_1\le R/8\),

\[
{3R\over4}\le\Omega\le{5R\over4},
\qquad
\|\Omega-R\|\le2a_1.
\tag{5}
\]

The exact inverse orbital metric is \(\Omega^{-2}\), after identifying the real cross generators with the cross coordinates by the fixed complex structure.

Let \(b_w(A)\) be the normalized real Gaussian on \(\mathfrak s^9\), with covariance \((2Nw)^{-1}\). At fixed \(A_1\), let \(\phi_\Omega(Y)\) be the normalized real product Gaussian on \(\mathfrak m^8\), with precision \(N\Omega\) in each spatial direction. Let \(\Omega_F\) be the fixed half-filled \(\Gamma^1\) sea. Let \(F_{0,R}\) be its center Hamiltonian, let \(F_{\perp,\mathrm f}(A)\) be the fast-fast fermion term from \(A_2,\ldots,A_9\), and let \(F_Y(Y)\) be the slow-fast Yukawa term from the eight cross bosons. Define

\[
T(A)=-{[F_{0,R},F_{\perp,\mathrm f}(A)]\over4R^2},
\qquad
S(Y)=-{[F_{0,R},F_Y(Y)]\over2R^2},
\qquad
U(A,Y)=e^{T(A)}e^{S(Y)}.
\tag{6}
\]

Both generators are anti-Hermitian quadratic Clifford operators. The denominators differ because \(F_{\perp,\mathrm f}\) mixes fast one-particle energies \(\pm R\), whereas \(F_Y\) mixes a slow zero energy with \(\pm R\).

Choose a fixed even invariant Lipschitz cutoff \(\eta_R(A_1)\), equal to one on \(a_1\le R/16\), supported on \(a_1<R/8\), with gradient bounded by \(C/R\). Normalize its scalar Gaussian norm by \(c_{N,R,w}\). The reduced vector is

\[
F_\chi(A,Y)
=c_{N,R,w}\eta_R(A_1)b_w(A)\phi_\Omega(Y)
U(A,Y)(\Omega_F\otimes\chi).
\tag{7}
\]

Conditional normalization and pointwise unitarity make (7) exactly isometric in \(\chi\). The sea is \(K\)-fixed, and both rotations are \(K\)-equivariant. Multiplying (7) by the inverse partial Vandermonde and using the associated-bundle construction gives a global \(SU(N)\) singlet.

The exact geometry states that the distinguished-matrix Jacobian factor is harmonic for the full flat block-diagonal Laplacian, including the relative scalar. After its inverse is inserted, the kinetic form is exactly the flat slice kinetic form plus

\[
T_{\rm orb}
={1\over2N}\int
\left\|\Omega^{-1}(Q-\mathcal L)F_\chi\right\|^2\,dA\,dY,
\qquad
\mathcal L_t=-iV_t,\quad
V_t=\sum_{I=2}^9(C_t(A_I+Y_I))\cdot\nabla_{A_I,Y_I},
\tag{8}
\]

where \(C_tZ=i[t,Z]\). There is no omitted scalar Jacobian potential. The spectral gap support in (5) is sufficient for the global chart; no bound on the transverse matrices is required for injectivity.

## Uniform estimate convention

In the following estimates \(C\) may change between lines but is independent of \(N,n_1,n_2,R,w\). Write

\[
a=\max_I\|A_I\|_{\rm op},\qquad
y=\max_{I\ge2}\|Y_I\|_{\rm op}.
\]

Gaussian sphere nets, also after orthogonal color restriction, give for each fixed \(p\)

\[
\mathbb E a^p\le C_p w^{-p/2},
\qquad
\mathbb E(y^p\mid A_1)\le C_p R^{-p/2}.
\tag{9}
\]

Here and below a bounded change in the constants allows the normalized cutoff. Before cutoff, the first tail is at most \(18\exp[N(2\log9-wu^2/4)]\); the second follows with frequency \(3R/4\). Choose \(R_0(w)\ge C\max(1,w^{-1/2})\) so the cutoff tail is exponentially small in \(N\). Fixed-degree polynomial moments on the discarded set have the same property. All terms involving a cutoff derivative are therefore \(o_{R,w}(N^2)\), uniformly in the block ranks. The derivatives have fixed polynomial growth in \(N\), and neither rotation contributes an exponential Fock-space norm.

Write \(q(k)=c^{\mathsf T}kc/4\), with \(\{c_i,c_j\}=2\delta_{ij}\). For Hermitian or anti-Hermitian one-particle matrices,

\[
\|q(k)\|\le4d\|k\|,
\qquad
\|([q(s),B_j])_j\|_{\rm c}
\le4\|s\|\|(B_j)_j\|_{\rm c},
\quad
\|(B_j)_j\|_{\rm c}^2=\left\|\sum_jB_j^*B_j\right\|.
\tag{10}
\]

The second estimate is the reviewed Fourier bound on quadratic Clifford families. It applies to all conjugations below and avoids the extensive Fock norm of a generator. With \(T=q(t)\), \(S=q(s)\),

\[
\|t\|\le {9a\over R},\qquad
\|s\|\le {18y\over R},\qquad
\sum_j(\partial_jT)^*(\partial_jT)\le{60Nd\over R^2},
\quad
\sum_j(\partial_jS)^*(\partial_jS)\le{60Nd\over R^2}.
\tag{11}
\]

The derivative families occupy respectively the transverse slow and cross coordinates. The fast-fast coefficient family inherits the full Yukawa square bound \(240Nd\): the normalized partial trace over the slow fermion module is a unital completely positive map extracting that family, so the column norm cannot increase. The quarter-period center rotation then gives (11).

All conditional expectations below are uniform quadratic-form compressions in the normalized vector \(\chi\). Errors bounded by \(CN^2R^{-3}\) times fixed moments in (9) will be denoted \(\mathcal E\). The estimates below use at most fourth moments of \(a\), second products such as \(a_1^2a^2\), and the term \(w\); they are bounded by the right side of (1).

## Scalar form

Let \(C_A=i[A,\cdot]|_{\mathfrak m}\), and put

\[
\mathcal M(A)=\sum_{I=2}^9\operatorname{Tr}_{\mathfrak m}C_{A_I}^*C_{A_I}.
\tag{12}
\]

The internal kinetic and quartic Gaussian expectations are exactly (2), up to cutoff errors. The fast kinetic and the \(X_1\)-cross quadratic potential have sum \(8\operatorname{Tr}_W\Omega\), canceled exactly by the unrotated center sea energy, including \(A_1\).

Differentiating the normalized conditional Gaussian in all slow \(A_1\) directions adds

\[
E_{\partial\phi}
={1\over2N}\sum_{e\ {\rm slow}}
\mathbb E\operatorname{Tr}_{\mathfrak m}
\left(\Omega^{-1}\Lambda(e)\Omega^{-1}\Lambda(e)\right)
={h\over R^2}+\mathcal E.
\tag{13}
\]

Indeed \(\sum_e\operatorname{Tr}_{\mathfrak m}\Lambda(e)^2=2Nh\). Resolvent subtraction and (5) bound the error by \(Ch\,\mathbb Ea_1/R^3\). The cross term with the slow real Gaussian derivative vanishes because \(\langle\phi_\Omega,\partial\phi_\Omega\rangle=0\).

The mixed transverse quartic and pure-cross quartic are respectively

\[
E_{\rm mixed}
={7\over4}\mathbb E\sum_{I=2}^9
\operatorname{Tr}_{\mathfrak m}
\left(\Omega^{-1}C_{A_I}^*C_{A_I}\right),
\qquad
E_{\rm cross}={7h\over R^2}+\mathcal E.
\tag{14}
\]

There are seven appearances of each slow transverse matrix in the mixed term. Distinct cross spatial Gaussians are independent, so the term pairing an internal commutator with a cross commutator has zero expectation. The color grading makes the other cubic terms vanish. The pure-cross assertion follows from its exact value at \(\Omega=R\), covariance monotonicity for a squared bilinear form, and (5).

For the scalar product \(b_w\phi_\Omega\), the transverse orbital derivative is

\[
\mathcal L_t(b_w\phi_\Omega)
=iN\sum_{I=2}^9
\langle C_tA_I,(\Omega-w)Y_I\rangle\,b_w\phi_\Omega
\tag{15}
\]

up to a simultaneous irrelevant sign convention. Hence its exact angular expectation is

\[
E_{\rm orb,scalar}
={1\over4}\mathbb E\sum_{I=2}^9
\operatorname{Tr}_{\mathfrak m}
\left[\Omega^{-2}C_{A_I}^*
(\Omega-2w+w^2\Omega^{-1})C_{A_I}\right].
\tag{16}
\]

Expand the two radius terms in (14) and (16) around \(\Omega=R\). Their constant part is \(2\mathcal M(A)/R\). Their terms linear in \(\Lambda(A_1)\) integrate to zero: the cutoff and \(A_1\) density are even, and the other slow matrices are independent of \(A_1\). The second remainder is bounded by \(C a_1^2\mathcal M(A)/R^3\), whose expectation is \(O(N^2w^{-2}/R^3)\).

The \(-2w\) term in (16) equals \(-2\mathbb E\operatorname{Tr}_{\mathfrak m}\Omega^{-2}\). To check this, use

\[
\mathbb E_{A_\perp}
\sum_{I=2}^9C_{A_I}^*C_{A_I}={4\over w}1_{\mathfrak m},
\qquad
\sum_{e\ {\rm slow}}C_e^*C_e=N1_{\mathfrak m}.
\]

Thus its leading value is \(-4h/R^2\), with error \(\mathcal E\). The \(w^2\) term in (16) is bounded by \(Chw/R^3\). Altogether,

\[
\boxed{
E_{\rm mixed}+E_{\rm orb,scalar}
={2\over R}\mathbb E\mathcal M(A)
-{4h\over R^2}+\mathcal E.
}
\tag{17}
\]

The negative constant is the interference between \(A\cdot\partial_Y\) and \(Y\cdot\partial_A\). Setting the slow coordinate to zero before differentiating would discard it.

## Fermion rotation and flat derivative

The fast transverse coefficient obeys

\[
[F_{0,R},T]=-F_{\perp,\mathrm f},\qquad
TP_F=-{F_{\perp,\mathrm f}P_F\over2R},
\qquad
P_FF_{\perp,\mathrm f}^2P_F=4\mathcal M(A)P_F.
\tag{18}
\]

The last equality is the Slater-sea contraction: each spatial coefficient has spin trace eight on the occupied complex subspace, and the real color trace is twice the complex one. Mixed spatial contractions vanish.

Consequently the fermion energy change from \(e^T\), before \(e^S\), is

\[
\langle e^{-T}(F_{0,R}+F_{\perp,\mathrm f})e^T-F_{0,R}\rangle
=-{2\over R}\mathcal M(A)
+O\!\left({d a^4\over R^3}\right).
\tag{19}
\]

For the remainder, expand the center term through three commutators and the perturbation through two. Conjugation by the fast spin transformation \(\Gamma^1\) fixes the center and its sea and reverses all transverse matrices; therefore every odd total degree has zero sea expectation. Unitary one-particle Taylor remainders and (10) give the displayed fourth-order bound, without a small Fock-norm assumption.

The \(S\) rotation changes the fermion expectation by

\[
-{24h\over R^2}+\mathcal E.
\tag{20}
\]

Here are bounds for all terms involved in this assertion. Applied to \(F_{0,R}+F_Y\) with covariance \(1/(2NR)\), the exact first-correction calculation gives \(-24h/R^2\). Replacing that covariance by \((2N\Omega)^{-1}\) changes each coefficient-square contraction by at most \(Cd a_1/R^3\), using \(\sum B_j^2\le240Nd\). Unitary Taylor remainders are bounded by \(Cd/R^3\) after the conditional moments (9).

At one-particle level, \(e^{-t}(k_0+k_\perp)e^t-k_0\) has norm at most \(Ca^2/R\), because its linear term cancels. It remains fast-fast. Its first \(S\) commutator has zero sea compression, and the second remainder is bounded by \(Cd a^2y^2/R^3\). Also \(\|e^{-t}k_Ye^t-k_Y\|\le Ca y/R\); its undressed sea compression is zero, and its first \(S\) difference is bounded by \(Cd ay^2/R^2\). These give errors of the required order after (9).

The longitudinal fast term from \(A_1\) has unchanged mean under \(e^T\): its expectation is linear in \(A_1\), whose cutoff law is even. Its subsequent \(S\) difference has zero first compression and is bounded by \(Cd a_1y^2/R^2\). The slow internal Yukawa term commutes with \(T\), has zero Gaussian mean before \(S\), and has the analogous bound \(Cd ay^2/R^2\). This retains the complete internal and cross Yukawa operators.

The scalar bosonic amplitude in (7) is real. Its derivative has zero real cross term with \(U^*\partial U\). Thus the flat kinetic cost of the two rotations is a sum of squared logarithmic derivatives. Their leading values are

\[
{1\over2N}\sum_{j\ {\rm slow,\perp}}
\|(\partial_jT)(\Omega_F\otimes\chi)\|^2={8h\over R^2},
\qquad
{1\over2N}\sum_{j\ {\rm cross}}
\|(\partial_jS)(\Omega_F\otimes\chi)\|^2={8h\over R^2}.
\tag{21}
\]

For the first identity the sea metric is \(\|\partial_{e,I}T\,\Omega_F\|^2=\operatorname{Tr}_{\mathfrak m}\Lambda(e)^2/R^2\); sum eight spatial directions and use the trace in (13). The second is the exact compressed Yukawa square from the first-correction note.

The full logarithmic derivative differs from these constant derivative families in column norm by at most \(C(\|t\|+\|s\|)\sqrt{Nd}/R\), by Duhamel and (10). The difference of the squared norms, divided by \(2N\), is therefore bounded by

\[
{Cd\over R^3}(a+y)+{Cd\over R^4}(a+y)^2.
\]
This is \(\mathcal E\) after averaging. All these estimates are uniform in \(\chi\).

## Dressed angular form

The scalar orbital expectation (16) remains one exact summand after dressing. Indeed write \(\xi=\Omega_F\otimes\chi\), \(b=c\eta_Rb_w\phi_\Omega\), and

\[
H_t=U^*Q_tU+iU^*V_tU.
\]

Each \(H_t\) is Hermitian. The scalar orbital derivative of the real function \(b\) is purely imaginary, whereas \(\langle\xi,H_t\xi\rangle\) is real. The inverse orbital metric is real symmetric. The entire scalar-operator cross term in (8) consequently vanishes, giving the exact identity

\[
T_{\rm orb}
=E_{\rm orb,scalar}
+{1\over2N}\mathbb E_b
\langle\xi,H^*\Omega^{-2}H\xi\rangle.
\tag{22}
\]

The fermion Casimir family has column norm at most \(\sqrt{72N^3}\). The coordinate map \(t\mapsto(C_t(A_I+Y_I))_{I=2}^9\) has operator norm at most \(6(a+y)\). The combined logarithmic derivative family of \(U\) has column norm at most \(\sqrt{120Nd}/R\), by (11) and unitary Duhamel. Combining these facts with (10) gives

\[
\|(H_t-Q_t)_t\|_{\rm c}
\le {700N^{3/2}\over R}(a+y).
\tag{23}
\]

Further, \(\|\Omega^{-2}-R^{-2}\|\le(256/27)a_1/R^3\) on (5). The exact undressed compressed cross Casimir is \(P_F\sum_tQ_t^2P_F=8NhP_F\). The elementary difference-of-squares inequality, (23), and (9) therefore prove

\[
{1\over2N}\mathbb E_b
\langle\xi,H^*\Omega^{-2}H\xi\rangle
={4h\over R^2}+\mathcal E.
\tag{24}
\]

No boson–fermion interference of an arbitrary correlated state has been discarded: the exact split uses the particular real scalar amplitude times a pointwise unitary in (7).

## Cancellation and domain

The radius terms in (17) and (19) cancel. The remaining static terms are

\[
\boxed{
{h\over R^2}
\left(
7_{\rm quartic}
+1_{\partial\phi}
+8_{\partial T}
+8_{\partial S}
-24_{\rm fermion}
-4_{\rm scalar\ orbit}
+4_{\rm fermion\ orbit}
\right)=0.
}
\tag{25}
\]

Every remainder has been bounded by \(\mathcal E\), and all scalar cutoff errors are \(o_{R,w}(N^2)\). This proves the two-sided form estimate (1), hence its compression operator norm statement on the finite-dimensional label space.

At fixed rank the conditional covariance is smooth and bounded above and below on the cutoff support. Successive unitary derivatives are bounded by fixed matrix insertions, and the remaining variables have Gaussian decay. The reduced state has finite flat and angular form energy, while its distinguished-matrix support stays a positive distance from the spectral-cluster boundary. Lipschitz cutoffs can be approximated by invariant smooth cutoffs inside that gap. Compact cutoffs in the remaining variables then converge in the complete displayed form. The exact associated-bundle isometry therefore places (7) in the physical singlet form domain, without an assumption that a formal frozen vector is physical.

Finally, \(\operatorname{Tr}q_R^2=hR^2/N\), the even cutoff kills the \(q_R,A_1\) radius cross term, and the scalar bosonic density is unchanged by both fermion rotations. The slow radius is \(O(N/w)\) and the fast radius is \(O(h/(NR))\). These prove (3).

This construction closes the two leading interface orders for the stated slow Gaussian family. It neither subtracts a vacuum constant nor replaces the positive regulator by a supersymmetric mass. Its uniformity permits the prescribed rank-first limit at fixed \(R,w,m\). It does not supply a many-block estimate with controlled dependence on the number of blocks, or a gluing theorem for arbitrary correlated internal states. The separate [physical \(SU(2)\) correction](physical-two-block-correction.md) allows arbitrary dilated slow envelopes and has an \(O(L^{-5})\) remainder at that fixed rank; neither result implies the other's uniformity.
