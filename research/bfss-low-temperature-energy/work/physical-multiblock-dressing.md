# Physical multiblock dressing

The specified slow Gaussian family in [physical block dressing](physical-block-dressing.md) extends directly to one spectral chart with several blocks. The actual singlet interface remainder is \(O(K^2N^2R^{-3})\) at fixed Gaussian frequency, uniformly in the block ranks. This construction does not apply the two-block theorem recursively. The new terms are a fast-fast triangle Yukawa correction and the cross-cross part of the orbital derivative. Their leading coefficients cancel together with the triangle quartic and fermion orbital terms.

The complete source passed an [independent physical review](physical-multiblock-dressing-review.md). The [triangle contraction](multiblock-triangle-audit.md) has an independent derivation and an exact symbolic check. The [rotation estimate](multiblock-rotation-bound.md) has a separate complete proof.

The complete [entry](../ENTRY.md) and [problem](../input/problem.md) were read. The exact coordinate geometry is the multiple-block extension of [the geometry review](dilute-geometry-review.md); the earlier undressed construction is [multi-block entropy](multi-block-entropy.md).

## Statement

Let \(K\ge2\), let \(n_1,\ldots,n_K\ge1\), and put \(N=\sum_a n_a\), \(d=N^2-1\), and \(d_{\rm s}=\sum_a n_a^2-1\). Set

\[
q=\operatorname{diag}(q_a1_{n_a})_{a=1}^K,\qquad
q_a=R\left(a-\frac1N\sum_b n_b b\right),\qquad
r_{ab}=R|a-b|.
\tag{1}
\]

The block-diagonal traceless Hermitian space is \(\mathfrak s\), its orthogonal complement is \(\mathfrak m\), and \(G_{\rm s}=S(\prod_aU(n_a))\). For \(w>0\) and sufficiently large \(R\ge R_0(w)\), the construction below is an exact singlet isometry from the full invariant slow fermion space \(\mathcal F_{\rm s}^{G_{\rm s}}\). Its form compression satisfies

\[
\left\|\mathcal I^*H_N\mathcal I-E_{\rm G}(N,\boldsymbol n,w)1\right\|
\le \frac{C K^2N^2}{R^3}(1+w^2+w^{-4})
+o_{K,R,w}(N^2),
\tag{2}
\]

where the remainder divided by \(N^2\) tends to zero uniformly in the positive block ranks at fixed \(K,R,w\), and

\[
E_{\rm G}(N,\boldsymbol n,w)
=\frac{9d_{\rm s}w}{4}
+\frac9{Nw^2}\sum_a n_a(n_a^2-1).
\tag{3}
\]

The constant \(C\) is numerical. The deliberately conservative \(K^2\) in (2) arises from comparing conditional cross-cross orbital metrics; there is no product of \(K\) gluing constants. The scalar regulator has the separate bound

\[
N^{-2}\left\|\mathcal I^*\frac{Nm^2|X|^2}{2}\mathcal I\right\|
\le C m^2(K^2R^2+w^{-1}+R^{-1})+o_{K,R,w,m}(1).
\tag{4}
\]

No thermal limit or improved low-energy entropy exponent follows merely from (2). In particular the slow Gaussian internal energy (3) is the same internal energy used by the existing \(u^{3/4}\) entropy lower bound.

## Coordinate and scalar amplitude

Use \(X_1=D=q+A_1\), with \(A_1\in\mathfrak s\), and \(X_I=A_I+Y_I\), with \(A_I\in\mathfrak s\), \(Y_I\in\mathfrak m\), for \(2\le I\le9\). All nine block-diagonal matrices and all relative scalar coordinates remain dynamical. On the pair space \(W_{ab}=\operatorname{Hom}(\mathbb C^{n_a},\mathbb C^{n_b})\), \(a<b\), define

\[
\Omega_{ab}Z=D_bZ-ZD_a=r_{ab}Z+\Lambda_{ab}(A_1)Z.
\tag{5}
\]

Write \(\omega\) for the positive operator equal to \(r_{ab}\) on each real pair space, and \(\Omega=\bigoplus_{a<b}\Omega_{ab}\) for its realification. If \(a_1=\|A_1\|_{\rm op}\le R/8\), then

\[
\|\Omega-\omega\|\le2a_1,\qquad
\frac34\omega\le\Omega\le\frac54\omega,\qquad
\Omega\ge\frac34R,\qquad
\|\omega\|\le(K-1)R.
\tag{6}
\]

Let \(b_w(A)\) be the normalized real Gaussian on \(\mathfrak s^9\) with covariance \((2Nw)^{-1}\), and let \(\phi_\Omega(Y)\) be the normalized conditional Gaussian with precision \(N\Omega\) in each of the eight cross matrices. Multiply by an even invariant cutoff \(\eta_R(A_1)\), supported on \(a_1<R/8\), equal to one on \(a_1\le R/16\), and satisfying \(|\nabla\eta_R|\le C/R\), and normalize this scalar factor once. Denote the resulting real normalized amplitude by \(b(A,Y)\).

The exact partial Vandermonde is harmonic for the full flat block-diagonal Laplacian, including the relative scalar metric. Its inverse gives an exact associated-bundle isometry into the physical singlet space. After that inverse is inserted, the kinetic form is the flat slice form plus

\[
T_{\rm orb}=\frac1{2N}\int
\left\|\Omega^{-1}(Q-\mathcal L)F\right\|^2\,dA\,dY,
\qquad
\mathcal L_t=-iV_t,\quad
V_t=\sum_{I=2}^9 i[t,A_I+Y_I]\cdot\nabla_{A_I,Y_I}.
\tag{7}
\]

In (7), the commutator vector is projected to each slice coordinate before differentiation. The ordered spectral intervals make the chart global on the cutoff support. No transverse operator-norm cutoff is required.

For \(a=\max_I\|A_I\|_{\rm op}\) and \(y=\max_{I\ge2}\|Y_I\|_{\rm op}\), Gaussian sphere nets give

\[
\mathbb E a^p\le C_p w^{-p/2},\qquad
\mathbb E(y^p\mid A_1)\le C_p R^{-p/2}
\tag{8}
\]

for every fixed \(p\), uniformly in \(K,N,\boldsymbol n\). The cutoff changes these bounds by a numerical factor once \(R_0(w)\) is sufficiently large. Its omitted Gaussian mass and all fixed polynomial moments on the omitted set decay exponentially in \(N\). Every cutoff derivative contributes \(o_{K,R,w}(N^2)\), uniformly in the ranks.

## Fermion rotation

Let \(F_0=q(k_0)\) be the center fermion Hamiltonian at \(q\), in the convention \(q(k)=c^{\mathsf T}kc/4\), \(\{c_i,c_j\}=2\delta_{ij}\). The one-particle matrix is \(k_0=\Gamma^1\operatorname{ad}_q\), up to the fixed equivalent real-color convention. Its kernel is the complete slow color-spin space. The fixed fast sea \(\Omega_F\) fills its negative spectrum. Each pair sea has trivial \(G_{\rm s}\)-character.

Write \(F_{A,{\rm f}}\) for the fast-fast Yukawa term from \(A_2,\ldots,A_9\), and \(F_Y(Y)=\sum_jY_jB_j\) for the complete term from the cross matrices. Unlike the two-block case, \(F_Y\) contains both slow-fast and fast-fast terms. Define the blockwise anti-Hermitian rotation \(T=q(t)\) by

\[
T=-\sum_{a<b}\frac{[F_{0,ab},F_{A,{\rm f},ab}]}{4r_{ab}^2},
\qquad [F_0,T]=-F_{A,{\rm f}}.
\tag{9}
\]

The second rotation is determined by the full first resolvent on the fast sea. If the coordinate \(Y_j\) lies in pair \(ab\), put \(r_j=r_{ab}\). Require

\[
S(Y)P_F=-\sum_jY_j(F_0-E_F+r_j)^{-1}B_jP_F,
\qquad S(Y)^*=-S(Y),
\tag{10}
\]

where the inverse acts only on the excited fast subspace, retaining every slow fermion label. A quadratic realization of (10) is possible because \(B_j\) is quadratic and its sea-active terms create either one fast excitation and one slow Majorana, or two fast excitations.

More explicitly, let \(C=\operatorname{sign}(k_0)\), with value zero on the slow space, and let \(\Pi_\ell\) be the spectral projection onto the \(\ell\)-eigenspace of \(\operatorname{ad}_C\) on one-particle matrices. Put

\[
\mathcal J=\Pi_1+\Pi_2-\Pi_{-1}-\Pi_{-2},\quad
A_t=e^{-t|k_0|},\quad
\mathcal D_tY=e^{-t|\operatorname{ad}_q|}Y,\quad
s(Y)=-\int_0^\infty A_t\mathcal J(k_{\mathcal D_tY})A_t\,dt.
\tag{11}
\]

Then \(S=q(s)\). On a sea-active coefficient with fermion excitation energy \(e>0\), the integral denominator is \(r_j+e\), with the sign needed for (10). The negative grade supplies the adjoint term. Grade zero terms kill the fast sea and are not dressed.

For collinear real centers, \(\mathcal D_t\) is a unital completely positive Schur multiplier: \(e^{-t|x-y|}\) is the Fourier transform of the centered Cauchy probability measure. Hence \(\|\mathcal D_tY\|_{\rm op}\le\|Y\|_{\rm op}\). Every active grade has at least one fast leg. This gives the numerical bounds

\[
\|t\|\le 9a/R,\qquad \|s\|\le27y/R,\qquad
\|(\partial T)_j\|_{\rm c}^2\le60Nd/R^2,\qquad
\|(\partial S)_j\|_{\rm c}^2\le\frac{500Nd}{3R^2},
\tag{12}
\]

where \(\|(B_j)_j\|_{\rm c}^2=\|\sum_jB_j^*B_j\|\). The constants in (12) are independent of \(K\). The complete [rotation proof](multiblock-rotation-bound.md) constructs the unital Clifford channel \(q(b)\mapsto q(AbA)\) for every real symmetric contraction \(A\), and represents the active grade maps as differences or averages of common unitary conjugations. Its \(S\) integral has one or two fast legs, giving the factors \(e^{-Rt}\) and \(e^{-2Rt}\); the coordinate coefficient damping gives another \(e^{-Rt}\) in the derivative column. Their integral is \(5/(6R)\). For \(T\), the fast-fast coefficient family is obtained by the channel for the fast orthogonal projector, has only grades \(\pm2\), and its undamped integral gives \(1/(2R)\). Applied to the full Yukawa coefficient bound \(240Nd\), these yield (12). No extensive Fock-space generator norm enters.

The reduced vector is

\[
F_\chi(A,Y)=b(A,Y)e^{T(A)}e^{S(Y)}(\Omega_F\otimes\chi),
\qquad \chi\in\mathcal F_{\rm s}^{G_{\rm s}}.
\tag{13}
\]

Pointwise unitarity and conditional scalar normalization make (13) exactly isometric. Both rotations are \(G_{\rm s}\)-equivariant.

## Pair cancellation

Put

\[
p_{ab}=\frac{n_an_b(n_a+n_b)}N,\qquad
\mathcal M_{ab}(A)=\sum_{I=2}^9
\operatorname{Tr}_{\mathfrak m_{ab}}C_{A_I}^*C_{A_I}.
\tag{14}
\]

The fast oscillator zero point \(8\sum_{a<b}\operatorname{Tr}_{W_{ab}}\Omega_{ab}\) cancels the unrotated center sea energy exactly. The internal Gaussian compression is (3), up to cutoff errors.

At constant covariance \(\Omega=\omega\), the mixed quartic and the part of the scalar orbital square linear in \(Y\) have total leading radius term \(2\sum_{a<b}\mathcal M_{ab}/r_{ab}\). Equation (9) gives the opposite term in the fermion energy. First-order covariance changes in \(A_1\) integrate to zero by the even cutoff; the second-order remainder is bounded by \(Cd\,\mathbb E(a_1^2a^2)/R^3\).

The remaining pair contributions at order \(r_{ab}^{-2}\) are

\[
\begin{array}{c|r}
\text{contribution}&\text{coefficient of }p_{ab}/r_{ab}^2\\ \hline
\text{pure-cross quartic, repeated pair}&7\\
\text{conditional Gaussian derivative}&1\\
\text{flat derivative of }T&8\\
\text{scalar orbital interference}&-4\\
\text{fermion orbital, slow-fast color}&4\\
\text{slow-fast }S\text{ correction, including its flat derivative}&-16
\end{array}
\qquad
7+1+8-4+4-16=0.
\tag{15}
\]

These coefficients use the pairwise restricted adjoint identity
\(\sum_{e\in\mathfrak s}C_e^*C_e=(n_a+n_b)1_{\mathfrak m_{ab}}\), not the two-block value \(N\) on every pair. The corresponding real trace is \(2n_an_b(n_a+n_b)\). The pair contraction is scalar on the full slow fermion module; the antisymmetric residual term is a trace of a representation commutator and vanishes.

The combined first-resolvent energy used in (15) is exact to quadratic order in \(Y\). Fix a normalized vector \(\xi=\Omega_F\otimes\chi\). For a coefficient \(B_j\) whose sea image has fast excitation energy \(e\), its covariance is \((2Nr_j)^{-1}\), and the flat derivative, center fermion increment, and linear Yukawa increment sum to

\[
\frac1{2Nr_j}
\left[(r_j+e)\left\|\frac{B_j\xi}{r_j+e}\right\|^2
-\frac{2\|B_j\xi\|^2}{r_j+e}\right]
=-\frac{\|B_j\xi\|^2}{2Nr_j(r_j+e)}.
\tag{16}
\]

For a coefficient with several excitation energies, apply (16) to its mutually orthogonal energy components and sum. Thus the bosonic excitation energy belongs in the denominator. Using only the fermion gap gives an incorrect coefficient.

## Triangle cancellation

For \(a<b<c\), write

\[
\alpha=r_{ab},\qquad\beta=r_{bc},\qquad
\gamma=r_{ac}=\alpha+\beta,\qquad
\tau_{abc}=\frac{n_an_bn_c}{N}.
\tag{17}
\]

The independently derived triangle coefficients are

\[
\begin{array}{c|l}
\text{contribution}&\text{coefficient divided by }\tau_{abc}\\ \hline
\text{pure-cross quartic}&28/(\alpha\beta)\\
\text{fast-fast }S\text{ correction, including flat derivative}&-32/(\alpha\beta)\\
\text{cross-cross scalar orbital square}&4/(\alpha\beta)-8/\gamma^2\\
\text{fast-fast fermion orbital square}&8/\gamma^2
\end{array}
\qquad
\sum=0.
\tag{18}
\]

The selection rule is important. The transverse gamma matrix reverses the \(\Gamma^1\) eigenvalue. A sea-active fast-fast transition therefore connects two signed roots with the same sign. For an ordered triple, the short-edge bosons \(Y_{ab}\) and \(Y_{bc}\) create pairs of fast excitations; the long-edge boson \(Y_{ac}\) does not. Both active total excitation energies, including the boson, equal \(2\gamma\).

The cross-cross scalar derivative omitted in a two-block decomposition is

\[
iN\sum_{I=2}^9
\langle\Omega Y_I,P_{\mathfrak m}C_tY_I\rangle\,b.
\tag{19}
\]

Its cross term with the part linear in \(Y\) vanishes by centered Gaussian parity. At \(\Omega=\omega\), a fixed triangle contributes

\[
2\tau_{abc}
\left[
\frac{(\beta-\gamma)^2}{\alpha^2\beta\gamma}
+\frac{(\alpha-\gamma)^2}{\beta^2\alpha\gamma}
+\frac{(\alpha-\beta)^2}{\gamma^2\alpha\beta}
\right]
=\tau_{abc}\left[\frac4{\alpha\beta}-\frac8{\gamma^2}\right].
\tag{20}
\]

The fast-fast fermion charge is sea-active only for the long-edge generator, giving the last row of (18). Every triangle color contraction is a closed three-block path and supplies \(n_an_bn_c\). The [independent triangle audit](multiblock-triangle-audit.md) derives every row of (18), proves the absence of a non-scalar slow-label residue, and checks the coefficients directly with normalized \(SU(3)\) color matrices in [an exact symbolic script](check-multiblock-triangle.py).

## Remainder route

The following bounds control the complete physical remainder in (2).

The full transverse potential is retained. In its expansion into \([A_I,A_J]\), \([A_I,Y_J]+[Y_I,A_J]\), and \([Y_I,Y_J]\), terms with odd total cross degree have zero centered conditional \(Y\) mean. The pairing of the internal commutator with the pure-cross commutator also has zero mean, because \(Y_I\) and \(Y_J\) are independent centered Gaussians for \(I\ne J\). These facts apply to arbitrary block number and leave exactly the mixed quartic and pure-cross quartic already included above.

For the pair radius terms, the same resolvent subtraction as in the two-block proof works separately on each \(\Omega_{ab}\). The first-order terms in \(\Lambda_{ab}(A_1)\) vanish by evenness. Summing the second-order terms uses \(\sum_{a<b}\mathcal M_{ab}\le Cd a^2\), with no block-count loss.

The conditional Gaussian derivative and pure-cross quartic have constant-covariance values in (15) and (18). Replacing their covariance by \(\Omega^{-1}\) produces \(Cd\,a_1/R^3\): the relative covariance difference is at most \(Ca_1/R\), and the total constant-covariance energy is at most \(Cd/R^2\). For the pure-cross quartic this also follows directly from

\[
E_{\rm cross}(\omega)
=\frac7N\sum_a n_a
\left(\sum_{b\ne a}\frac{n_b}{r_{ab}}\right)^2
\le\frac{7N^2}{R^2}.
\tag{21}
\]

The scalar orbital linear part is the pair formula of the two-block proof. For the quadratic cross-cross part, put \(C_t^{\mathfrak m}=P_{\mathfrak m}C_tP_{\mathfrak m}\). Its one-species Gaussian derivative metric is

\[
\frac18\operatorname{Tr}\left(
\Omega^{-1}[C_t^{\mathfrak m},\Omega]
\Omega^{-1}[C_t^{\mathfrak m},\Omega]\right).
\tag{22}
\]

The comparison \(\Omega\ge3R/4\), \(\omega\le KR\), and \(\|\Omega-\omega\|\le2a_1\) gives a difference bounded by \(CK^2(a_1/R)\|C_t^{\mathfrak m}\|_{\rm HS}^2\) between the normalized expressions in (22). To see the block-count dependence, factor each trace through \(\Omega^{-1/2}[C_t^{\mathfrak m},\Omega]\Omega^{-1/2}\); replacing either inverse square root costs \(Ca_1/R^{3/2}\), and the unweighted commutator costs at most \(2KR\|C_t^{\mathfrak m}\|_{\rm HS}\). The inverse orbital metric changes by at most \(Ca_1/R^3\). This last difference is paired against the complete positive conditional generator covariance matrix \(\mathsf K_{tt'}(A_1)=\int\overline{\mathcal L_t^{YY}\phi_\Omega}\,\mathcal L_{t'}^{YY}\phi_\Omega\,dY\), so its absolute contribution is at most \(\|\Omega^{-2}-\omega^{-2}\|\operatorname{Tr}\mathsf K\); no diagonal approximation to the metric is used. The trace satisfies \(\operatorname{Tr}\mathsf K\le CKNd\). Summing the eight species and using \(\sum_t\|C_t\|_{\rm HS}^2\le2Nd\), then the prefactor \(1/(2N)\), gives an error at most

\[
\frac{CK^2d}{R^3}\,\mathbb E a_1.
\tag{23}
\]

The two rotations have the quadratic-family commutator estimate \(\|([q(s),B_j])_j\|_{\rm c}\le4\|s\|\|(B_j)_j\|_{\rm c}\). Together with (12), unitary Duhamel gives flat derivative errors at most

\[
\frac{Cd}{R^3}\mathbb E(a+y)
+\frac{Cd}{R^4}\mathbb E(a+y)^2.
\tag{24}
\]

For the \(S\)-fermion Taylor expansion, keep the quadratic term (16). Its conditional covariance change must also be included. The boson covariance difference has operator norm at most \(Ca_1/(NR^2)\). The coefficient families obey \(\|(B_j)_j\|_{\rm c}\le\sqrt{240Nd}\), \(\|(S_j)_j\|_{\rm c}\le C\sqrt{Nd}/R\), and \(\|([F_0,S_j])_j\|_{\rm c}\le CK\sqrt{Nd}\), the last inequality following from the quadratic-family estimate and \(\|k_0\|\le KR\). The row-column inequality therefore bounds the covariance change in the quadratic Yukawa and center terms by \(CKd\,a_1/R^3\).

Every odd total degree in \(Y\) averages to zero. The remaining center term has bound \(CKd\,\mathbb Ey^4/R^3\), since \(\|k_0\|\le KR\); the Yukawa term has bound \(Cd\,\mathbb Ey^4/R^3\). These are \(CKd/R^5\). The \(T\)-expansion has fourth-order bound \(Cd\,\mathbb Ea^4/R^3\); the identity \([k_0,t]=-k_{A,{\rm f}}\) removes any dependence on the largest center gap at this step. Mixed \(T,S\), longitudinal \(A_1\), and slow internal Yukawa terms have bounds \(Cd\,\mathbb E[(a+a_1)y^2]/R^2+Cd\,\mathbb E[a^2y^2]/R^3\).

For clarity, the first \(S\) commutator of the \(T\)-rotated fast operator is linear in \(Y\) and vanishes after the centered conditional Gaussian integral. No pointwise zero sea compression is asserted for that commutator in the multiblock setting. The \(T\)-rotated correction has one-particle norm \(Ca^2/R\), so its second \(S\) difference has bound \(Cd\,a^2y^2/R^3\). The \(T\)-change of \(k_Y\) has norm \(Cay/R\); its undressed mean is zero by the same parity, and its first \(S\) difference costs \(Cd\,ay^2/R^2\). The longitudinal \(A_1\) term has zero mean after \(T\) because the \(A_1\) law is even and conditional \(Y\) normalization is exact; after \(S\), its first commutator again averages to zero by \(Y\) parity.

For the dressed orbital form, the exact reality argument from the two-block proof remains valid. If \(U=e^Te^S\) and \(\xi=\Omega_F\otimes\chi\), set \(H_t=U^*Q_tU+iU^*V_tU\). Then

\[
T_{\rm orb}=E_{\rm orb,scalar}
+\frac1{2N}\mathbb E_b
\langle\xi,H^*\Omega^{-2}H\xi\rangle.
\tag{25}
\]

The scalar-operator cross term vanishes because \(b\) is real and \(H_t\) is Hermitian. The full adjoint fermion Casimir bound, (12), and the coordinate-map estimate \(\|t\mapsto(C_t(A_I+Y_I))_I\|\le C(a+y)\) give

\[
\|(H_t-Q_t)_t\|_{\rm c}
\le \frac{CN^{3/2}}R(a+y).
\tag{26}
\]

Consequently the difference from the undressed constant-metric fermion orbital form is \(Cd\,\mathbb E(a+a_1+y)/R^3+Cd\,\mathbb E(a+y)^2/R^4\). Its leading part is precisely the fermion orbital row in (15) and (18).

The moments (8) bound all the listed errors by the right side of (2). At fixed rank, positive conditional covariance, the spectral gap cutoff, Gaussian tails, and unitary derivative bounds give finite complete physical form energy. Smooth invariant approximations and compact transverse cutoffs then place the constructed state in the stated physical form domain.

The radius in (4) follows from \(\operatorname{Tr}q^2\le NK^2R^2\), the slow Gaussian radius \(O(N/w)\), and the fast radius \(O(N/R)\). The cutoff is even, so the \(q,A_1\) radius cross term vanishes.

## Scope

The pair and triangle cancellations, the complete column estimates, and the physical metric and domain have passed independent review. The result retains all invariant slow fermion labels but fixes the slow bosonic scalar amplitude to the specified Gaussian. Arbitrary correlated internal states require a different derivative and orbital analysis.

For equal limiting block fractions, minimizing (3) over \(w\) still gives \(w=2K^{-1/3}\) and normalized internal energy \(27K^{-4/3}/4\). The leading retained entropy is proportional to \(K^{-1}\), as in the existing multiblock entropy construction. Thus the improved interface remainder alone does not change its \(u^{3/4}\) entropy exponent. No complete thermal limit, mass-uniform upper bound, or \(14/5\) equation of state is inferred.
