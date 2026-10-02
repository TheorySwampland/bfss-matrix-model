# Multiblock fermion rotation bound

The first fast fermion correction for an arbitrary number of separated collinear blocks admits a real antisymmetric one-particle generator. Its one-particle norm and full fermion derivative column norm have bounds depending on the minimum separation, with no factor depending on the number of blocks or the diameter of the center configuration. The construction retains every slow fermion label.

The complete [entry](../ENTRY.md), [problem](../input/problem.md), and reviewed [two-block construction](unitary-fast-correction.md) were read. All twenty-five equations passed an [independent review](multiblock-rotation-bound-review.md). This note supplies the rotation lemma for the developing [physical multiblock construction](physical-multiblock-dressing.md); that application has its own physical metric and remainder obligations. No physical energy estimate or thermal limit follows from the rotation lemma alone.

## Convention

Let \(c_u=\sqrt2\psi_u\), so \(\{c_u,c_v\}=2\delta_{uv}\), and put

\[
q(b)=\frac14c^{\mathsf T}bc,
\qquad
b^{\mathsf T}=-b.
\tag{1}
\]

The one-particle matrices for Hermitian quadratic fermion operators are Hermitian and skew under transpose. They are therefore purely imaginary. Direct use of the CAR gives

\[
[q(b),q(e)]=q([b,e]),
\qquad
q(b)^*=q(b^*).
\tag{2}
\]

Fix such a Hermitian matrix \(k_0\), whose nonzero eigenvalues have absolute value at least \(R>0\). Define

\[
F_0=q(k_0),\qquad
H=|k_0|,\qquad
C=\operatorname{sign}(k_0),\qquad
P_0=1_{\{0\}}(k_0).
\tag{3}
\]

Here \(C^{\mathsf T}=-C\), whereas \(H\) and \(P_0\) are real symmetric. The eigenvalues of \(C\) lie in \(\{-1,0,1\}\). Let \(P\) be the fast sea projection, tensored with the identity on all slow fermions. Its energy is \(E_{\rm sea}=-\operatorname{Tr}H/4\).

Write the Hermitian perturbation as \(F_1(Y)=\sum_jY_jB_j=q(b(Y))\), with \(B_j=q(b_j)\). The real normal coordinate \(Y_j\) has positive oscillator frequency \(r_j\ge R\). Assume

\[
P_0b_jP_0=0,
\qquad
\operatorname{Tr}(Cb_j)=0.
\tag{4}
\]

These assumptions remove respectively a slow-to-slow quadratic operator and a sea scalar. They are used for the exact sea action; the norm bounds below do not require them.

## Quadratic contraction channel

For every real symmetric contraction \(A\), there is a unital completely positive map \(\Phi_A\) on the represented fermion matrix algebra such that

\[
\Phi_A(q(b))=q(AbA).
\tag{5}
\]

An elementary mixed-unitary construction proves this without a tensor-product convention. Diagonalize \(A=O\operatorname{diag}(\lambda_i)O^{\mathsf T}\), \(|\lambda_i|\le1\), and use the rotated Majoranas \(d_i=\sum_jO_{ji}c_j\). Set

\[
\Phi_i(T)=\frac{1+\lambda_i}{2}T+
\frac{1-\lambda_i}{2}d_iTd_i,
\qquad
\Phi_A=\prod_i\Phi_i.
\tag{6}
\]

The inner automorphisms in (6) commute. Conjugation by \(d_i\) negates a quadratic monomial \(d_jd_k\), \(j\ne k\), exactly when \(i\in\{j,k\}\). Consequently the composition multiplies that monomial by \(\lambda_j\lambda_k\), proving (5). The skew-transpose condition makes all diagonal coefficients vanish, so there is no scalar correction. This construction also works in an odd-dimensional Majorana representation.

For a finite operator family define \(\|(T_j)_j\|_{\rm c}=\|\sum_jT_j^*T_j\|^{1/2}\). Kadison's inequality gives

\[
\|(\Phi_A(T_j))_j\|_{\rm c}
\le\|(T_j)_j\|_{\rm c}.
\tag{7}
\]

The same conclusion holds for any linear combination or integral of common unitary conjugations whose coefficient total variation is at most one.

## Active grade

Let \(\Pi_l\) be the spectral projection of \(\operatorname{ad}_C\) on eigenvalue \(l\), restricted to the quadratic one-particle space. Its possible grades are \(l=0,\pm1,\pm2\). Define

\[
\begin{aligned}
\mathcal J_1&=\Pi_1-\Pi_{-1}
=\sin\!\left(\frac\pi2\operatorname{ad}_C\right),\\
\mathcal J_2&=\Pi_2-\Pi_{-2}
=\sin\!\left(\frac\pi4\operatorname{ad}_C\right)
\,\frac{1+\operatorname{Ad}_{e^{i\pi C}}}{2},\\
\mathcal J&=\mathcal J_1+\mathcal J_2.
\end{aligned}
\tag{8}
\]

Both identities are checked on the five possible integer grades. Each sine is the difference of two unitary conjugations divided by \(2i\), and the final factor in the second line is the average of two unitary conjugations. Thus each \(\mathcal J_p\), \(p=1,2\), contracts the one-particle operator norm. Through (2), the corresponding fermion map is obtained by replacing \(C\) with \(q(C)\), so it contracts the derivative column norm as well:

\[
\|\mathcal J_pb\|\le\|b\|,
\qquad
\|(q(\mathcal J_pb_j))_j\|_{\rm c}
\le\|(q(b_j))_j\|_{\rm c}.
\tag{9}
\]

The maps in (8) are only being identified on the quadratic Clifford space. No assertion about the much larger full operator-space spectrum of \(\operatorname{ad}_{q(C)}\) is needed.

For Hermitian skew-transpose \(b\), one has \((\Pi_lb)^*=\Pi_{-l}b\) and \((\Pi_lb)^{\mathsf T}=-\Pi_lb\). Hence \(\mathcal Jb\) is anti-Hermitian, real, and antisymmetric.

## Integral construction

Define \(b_t(Y)=\sum_je^{-tr_j}Y_jb_j\) and \(A_t=e^{-tH}\), and put

\[
s(Y)=-\int_0^\infty
A_t\mathcal J(b_t(Y))A_t\,dt,
\qquad
S(Y)=q(s(Y)).
\tag{10}
\]

The integral converges at fixed finite rank. Every integrand is real antisymmetric. Thus \(s(Y)\) is real antisymmetric and \(S(Y)\) is anti-Hermitian, so \(e^{S(Y)}\) is exactly unitary.

The fast part of \(A_t\) has norm at most \(e^{-Rt}\). The real symmetric matrix

\[
\widetilde A_t=P_0+e^{Rt}A_t(1-P_0)
\tag{11}
\]

is a contraction. A grade of absolute value one joins a slow space to a fast space; a grade of absolute value two joins two fast spaces. Therefore

\[
A_t\mathcal J_p(b)A_t
=e^{-pRt}\widetilde A_t\mathcal J_p(b)\widetilde A_t,
\qquad p=1,2.
\tag{12}
\]

Combining (5), (7), (9), and (12), and using \(r_j\ge R\), gives

\[
\begin{aligned}
\|(\partial_jS)_j\|_{\rm c}
&\le
\int_0^\infty
(e^{-Rt}+e^{-2Rt})
\|(e^{-tr_j}B_j)_j\|_{\rm c}\,dt\\
&\le
\frac{5}{6R}\|(B_j)_j\|_{\rm c}.
\end{aligned}
\tag{13}
\]

In particular, the reviewed [complete Yukawa coefficient bound](normal-fiber-completion.md#complete-fermion-comparison), \(\sum_jB_j^2\le240Nd\), \(d=N^2-1\), implies

\[
\boxed{
\sum_j(\partial_jS)^*(\partial_jS)
\le\frac{500}{3}\frac{Nd}{R^2}\,1.
}
\tag{14}
\]

This is a bound on the complete fermion space, not only on the fast sea.

## Exact sea action

Positive grades of \(q(C)\) create one or two fast excitations from the sea, whereas negative grades annihilate it. The zero-grade sea action is

\[
q(\Pi_0b)P=
\left[q(P_0bP_0)-\frac14\operatorname{Tr}(Cb)\right]P.
\tag{15}
\]

For example, one positive/negative eigenvalue pair of \(k_0\) contributes the elementary Hamiltonian \(\varepsilon(a^*a-\tfrac12)\); this fixes both the sign and the factor \(1/4\) in (15). Assumption (4) makes (15) vanish. On a positive grade, the sum of the absolute endpoint one-particle energies equals the excitation energy. It follows, by diagonalizing \(k_0\), that

\[
q(A_t\mathcal J(b_j)A_t)P
=e^{-t(F_0-E_{\rm sea})}B_jP.
\tag{16}
\]

Integrating (16) gives the required exact correction:

\[
\boxed{
(\partial_jS)P
=-(F_0-E_{\rm sea}+r_j)^{-1}B_jP.
}
\tag{17}
\]

The inverse in (17) is the full finite-dimensional fermion resolvent. In particular, no fixed transition energy is substituted when a quadratic coefficient can create two fast fermions with different frequencies. The identity holds for every slow fermion label.

## Collinear BFSS application

Let \(Q=\bigoplus_{a=1}^Kq_a1_{n_a}\) be a traceless block center, with \(|q_a-q_b|\ge R\) for \(a\ne b\), and let \(Y\) be a tuple of Hermitian matrices off diagonal in this block decomposition. The transverse normal tuple has \(Y_1=0\). Its coordinate frequencies are \(r_{ab}=|q_a-q_b|\). Take \(k_0\) and \(b(Y)=k_Y\) from the physical center and transverse Yukawa terms, consistently with (1). The slow color space is block diagonal, so \(P_0k_YP_0=0\). Also \(\operatorname{Tr}(Ck_Y)=0\): for the transverse components the spin trace contains \(\operatorname{Tr}(\Gamma^1\Gamma^I)=0\). Thus (4) holds.

The coordinate damping is the Schur multiplier

\[
D_t(Y_I)_{ab}=e^{-t|q_a-q_b|}(Y_I)_{ab}.
\tag{18}
\]

For \(t>0\), the identity

\[
D_t(Y_I)=
\frac1\pi\int_{\mathbb R}
\frac{t}{t^2+u^2}
e^{iuQ}Y_Ie^{-iuQ}\,du
\tag{19}
\]

shows that it is unital completely positive and contracts the matrix operator norm. The damping preserves the off-diagonal block space. Consequently, with \(a(Y)=\max_I\|Y_I\|_{\rm op}\), the usual adjoint norm estimate gives \(\|b_t(Y)\|\le18a(Y)\). Equations (9)–(12) now imply

\[
\boxed{
\|s(Y)\|
\le\frac{3}{2R}\sup_{t\ge0}\|b_t(Y)\|
\le\frac{27a(Y)}R.
}
\tag{20}
\]

No estimate of the form \(\|D_tY\|\le e^{-Rt}\|Y\|\) on the off-diagonal operator-norm space is used. The extra exponential in (13) is instead a diagonal bound on the coordinate-index weights, where it is immediate.

For two blocks of gap \(r\), every transverse \(k_Y\) has only grades \(\pm1\), and \(A_t\mathcal J(k_Y)A_t=e^{-rt}\mathcal J(k_Y)\). Equation (10) reduces exactly to

\[
s(Y)=-\frac{\mathcal J(k_Y)}{2r}
=-\frac{[k_0,k_Y]}{2r^2},
\tag{21}
\]

which is the reviewed two-block sign and normalization.

The construction commutes with the residual block group: the center functional calculus, coordinate damping, grade maps, and Yukawa linear map are all equivariant. It therefore preserves residual singlet conditions on the slow labels.

## Block-diagonal transverse rotation

There is a second useful application of the same channel. Let \(A=(A_2,\ldots,A_9)\) be block diagonal in the center decomposition, and write \(k_A\) for its complete transverse Yukawa matrix. Put \(P_{\rm f}=1-P_0\) and \(k_{A,{\rm f}}=P_{\rm f}k_AP_{\rm f}\). The fast coefficient family is obtained from the complete coefficient family by the unital completely positive map \(\Phi_{P_{\rm f}}\) of (5); it therefore satisfies the same \(240Nd\) column-square bound after an orthogonal restriction to the chosen real coordinates of \(A\).

Since \([Q,A_I]=0\), the color adjoints commute, \([\operatorname{ad}_Q,\operatorname{ad}_{A_I}]=0\). Since \(I\ne1\), the spin matrices anticommute, \(\{\Gamma^1,\Gamma^I\}=0\). Thus

\[
\{k_0,k_{A,{\rm f}}\}=0,\qquad
[H,k_{A,{\rm f}}]=0,
\qquad
k_{A,{\rm f}}=(\Pi_2+\Pi_{-2})k_{A,{\rm f}}.
\tag{22}
\]

Define the real antisymmetric matrix and its quadratic lift by

\[
t(A)=-\int_0^\infty
A_u\mathcal J_2(k_{A,{\rm f}})A_u\,du,
\qquad
T(A)=q(t(A)).
\tag{23}
\]

There is no oscillator-coordinate damping in (23). Using (12) with \(p=2\), and then (5), (7), and (9), proves

\[
\boxed{
\|t(A)\|\le\frac{9a(A)}R,
\qquad
\sum_j(\partial_{A_j}T)^*(\partial_{A_j}T)
\le\frac{60Nd}{R^2}\,1.
}
\tag{24}
\]

Here \(a(A)=\max_{2\le I\le9}\|A_I\|_{\rm op}\), and the convenient bound \(\|k_A\|\le18a(A)\) is used again. On a fixed fast color block of frequency \(r_{ab}\), relation (22) gives

\[
\mathcal J_2(k_{A,{\rm f}})
=\frac{[k_0,k_{A,{\rm f}}]}{2r_{ab}},
\qquad
t(A)\big|_{ab}
=-\frac{[k_0,k_{A,{\rm f}}]}{4r_{ab}^2}\bigg|_{ab}.
\tag{25}
\]

In particular, the sea action there is \(T(A)P=-q(k_{A,{\rm f}})P/(2r_{ab})\), with the right side understood block by block and summed. The slow-only quadratic term \(q(P_0k_AP_0)\) is excluded from this rotation and remains the original internal fermion operator. Equations (23)–(25) are equivariant under the residual block group.

## Scope

Equations (14), (17), and (20) prove respectively a complete derivative column bound, the exact first correction on the fast sea, and a one-particle rotation bound. Equation (24) supplies the corresponding block-diagonal transverse rotation estimate. They supply ingredients for a unitary dressed trial state without an extensive normalization denominator. They do not by themselves estimate derivatives in changing center coordinates or any gauge-orbit kinetic term.

In particular, a Taylor remainder involving \(F_0\) must keep its actual one-particle diameter: \(\|k_0\|=\max_{a,b}|q_a-q_b|\). Replacing it by the minimum gap \(R\) is unjustified. Equally spaced centers with adjacent spacing \(R\) give \(\|k_0\|\le KR\), allowing an explicit factor of \(K\); obtaining a bound independent of the diameter for commutators with \(k_0\) is a separate question.
