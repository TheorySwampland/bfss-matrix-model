# Mesoscopic screen cutoff

The actual charged Gaussian carrier admits a compact cutoff with a uniformly invertible common Gram matrix whenever its maximal bosonic occupation is \(O(n)\). This holds, in particular, throughout the hard charge range \(C_\lambda\le32nq^2\) when \(q^2\le A_0n\), with \(A_0\) fixed. The normalized vertical kinetic cost is \(C_{A_0}nq/a^2\). The construction works for every complex Hilbert–Schmidt isometry into the physical normal cross space and does not require a flavor average.

The complete [entry](../ENTRY.md) and [problem](../input/problem.md) were read. The carrier is the one in [Adaptive partial screen](radial-screen-control.md); the actual normal frame is in [Normal screen frame](normal-screen-frame.md). This result supplies a compact charged carrier in a restricted rank regime. It neither proves the native determinant-weight estimate in [Native screen energy](native-screen-energy.md) nor controls a corner derivative or the complete BFSS energy.

The complete equations (1)–(25), their domain statements, the common full-normal construction, covariance, and entropy assertions pass the [independent review](mesoscopic-screen-cutoff-review.md).

## Occupation statement

Let \(1\le r\le s\le n\), \(M\ge n\), \(a>0\), and let
\[
V:M_{n,r}(\mathbb C)\longrightarrow M_{n,s}(\mathbb C),
\qquad V^*V=1,\qquad d=nr.
\tag{1}
\]
The real Euclidean structure is used on complex matrix entries. At frequency \(\omega>0\), put
\[
h_\omega=-\frac{\Delta_Y}{4M}+M\omega^2\|Y\|_{\rm HS}^2,
\qquad
\Omega_\omega(Y)=
\left(\frac{2M\omega}{\pi}\right)^{d/2}
e^{-M\omega\|Y\|_{\rm HS}^2}.
\tag{2}
\]
The spectrum is \(\omega(d+\ell)\), \(\ell=0,1,\ldots\), with \(\ell\) the total real oscillator occupation. Let \(\mathcal B_{\le L_*}\) be the spectral subspace with \(0\le\ell\le L_*\), where \(L_*\) is an integer. Let \(\mathcal F\) be any finite-dimensional Hilbert space, including the entire physical cross-fermion space, and let
\[
J:E\longrightarrow\mathcal B_{\le L_*}\otimes\mathcal F
\quad\hbox{be any isometry}.
\tag{3}
\]
Different degrees and their coherent superpositions are allowed in the same \(E\).

Choose a scalar Lipschitz function \(\vartheta:[0,\infty)\to[0,1]\) equal to one on \([0,1/2]\), zero on \([1,\infty)\), and satisfying \(|\vartheta'|\le3\) almost everywhere. Define
\[
\chi_V(Y)=\vartheta(\|VY\|_{\rm op}/a),\qquad
G_V=J^*\chi_V^2J,\qquad
\omega=\frac{16}{a^2}
\left(\frac{L_*}{n}\log3+2\log9+2\right),
\qquad \delta=e^{-2n}.
\tag{4}
\]
The same frequency is used for the whole occupation band. Then
\[
\boxed{\quad
(1-\delta)1_E\le G_V\le1_E,\qquad
\mathcal I_V=\chi_VJG_V^{-1/2},\qquad
\mathcal I_V^*\mathcal I_V=1_E.
\quad}
\tag{5}
\]
The image of \(\mathcal I_V\) is supported in \(\|VY\|_{\rm op}\le a\), belongs to \(H_0^1(\{\|VY\|_{\rm op}<a\})\otimes\mathcal F\), and obeys the operator form bound
\[
\boxed{\quad
\mathcal I_V^*
\left(-\frac{\Delta_Y}{4M}\right)\mathcal I_V
\le
\frac{\omega(d+L_*)+9\delta/(4Ma^2)}{1-\delta}\,1_E.
\quad}
\tag{6}
\]
All assertions apply after tensoring \(E\) with an arbitrary external Hilbert space. In particular they hold for arbitrary external correlations and conditional density matrices. The Gram normalization in (5) is one normalization on the whole \(E\); it is not a separate scalar normalization of each charge or degree.

## Gaussian tail

Under \(d\mu_\omega=|\Omega_\omega|^2dY\), every complex coordinate has variance \(1/(2M\omega)\), and every real coordinate has variance \(1/(4M\omega)\). For unit \(u\in\mathbb C^n\), \(v\in\mathbb C^s\), the complex variable \(u^*(VY)v\) is circular Gaussian with variance at most \(1/(2M\omega)\). Indeed, its coefficient vector in the input space is \(V^*(uv^*)\), of Hilbert–Schmidt norm at most one. Thus
\[
\Pr_{\mu_\omega}\{|u^*(VY)v|>t\}
\le e^{-2M\omega t^2}.
\tag{7}
\]

Take \(1/4\)-nets of the two complex unit spheres, viewed as real spheres. Their sizes are at most \(9^{2n}\) and \(9^{2s}\). The elementary approximation of both unit vectors gives
\(\|Z\|_{\rm op}\le2\max_{u,v\ {\rm in\ the\ nets}}|u^*Zv|\).
The union bound therefore proves
\[
\Pr_{\mu_\omega}\{\|VY\|_{\rm op}>a/2\}
\le
\exp\left(2(n+s)\log9-\frac{M\omega a^2}{8}\right).
\tag{8}
\]
This proof uses only the isometry in (1), with no color or flavor compatibility.

Every vector \(\psi\in\mathcal B_{\le L_*}\otimes\mathcal F\) is \(\psi=\Omega_\omega P\), where \(P\) is a Hilbert-valued polynomial of real degree at most \(L_*\). Gaussian hypercontractivity gives
\[
\|P\|_{L^4(\mu_\omega;\mathcal F)}
\le3^{L_*/2}
\|P\|_{L^2(\mu_\omega;\mathcal F)}.
\tag{9}
\]
For completeness, let \(P=\sum_{\ell=0}^{L_*}P_\ell\) be its orthogonal Hermite decomposition, and let \(T_t\) be the Ornstein–Uhlenbeck semigroup, with \(T_tP_\ell=e^{-\ell t}P_\ell\). At \(t=(\log3)/2\), its \(L^2\)-to-\(L^4\) norm is at most one. Apply this to \(\sum_\ell e^{\ell t}P_\ell\); its \(L^2\) norm is at most \(3^{L_*/2}\|P\|_2\). The Hilbert-valued extension follows from positivity and Jensen, \(\|T_tF\|_{\mathcal F}\le T_t\|F\|_{\mathcal F}\). These arguments also apply to an external Hilbert factor by finite-rank approximation. The classical scalar theorem is [Gross, “Logarithmic Sobolev Inequalities,” Corollaries 4.1–4.2](https://doi.org/10.2307/2373688); the original theorem and its finite-dimensional tensorization can also be checked in this [copy of the original paper](https://studylib.net/doc/27852139/gross-1975).

Applying Cauchy–Schwarz to the bad-set indicator, followed by (8)–(9), gives
\[
\begin{aligned}
\int_{\{\|VY\|_{\rm op}>a/2\}}|\psi(Y)|^2\,dY
&\le
\exp\left(L_*\log3+(n+s)\log9-\frac{M\omega a^2}{16}\right)
\|\psi\|_2^2\\
&\le\delta\|\psi\|_2^2.
\end{aligned}
\tag{10}
\]
The last step uses \(s\le n\), \(M\ge n\), and (4). Since \(1-\chi_V^2\) is bounded by that indicator, (10) proves the operator Gram bound in (5). No summation over the dimension of \(E\), over charge labels, or over fermion labels occurs.

## Cutoff energy

The operator norm is one-Lipschitz for the Hilbert–Schmidt norm, so
\[
|\nabla_Y\chi_V|\le\frac3a,
\qquad
\operatorname{supp}\nabla_Y\chi_V
\subset\{\|VY\|_{\rm op}>a/2\}
\quad\hbox{up to null sets}.
\tag{11}
\]
For every \(\psi\) in the occupation band, the ordinary multiplication form identity is
\[
q_{h_\omega}(\chi_V\psi)
=
\operatorname{Re}\langle\chi_V^2\psi,h_\omega\psi\rangle
+\frac1{4M}\int|\nabla_Y\chi_V|^2|\psi|^2\,dY.
\tag{12}
\]
The whole occupation band is invariant under \(h_\omega\), and its spectral norm there is
\(E_*=\omega(d+L_*)\).
Consequently
\[
\operatorname{Re}\langle\chi_V^2\psi,h_\omega\psi\rangle
\le\|\chi_V^2\psi\|\,\|h_\omega\psi\|
\le E_*\|\psi\|^2.
\tag{13}
\]
This estimate permits different occupations in the same vector. It does not assume that the cutoff commutes with the occupation operator. Equations (10)–(13) yield
\[
J^*\chi_V h_\omega\chi_VJ
\le
\left(E_*+\frac{9\delta}{4Ma^2}\right)1_E
\tag{14}
\]
as a quadratic-form statement. Conjugating by \(G_V^{-1/2}\), using (5), and discarding the positive oscillator potential proves (6). If \(E\) lies in one exact occupation \(\ell\), the first term in (12) is exactly \(\omega(d+\ell)\|\chi_V\psi\|^2\), giving the slightly stronger bound \(\omega(d+\ell)+9\delta/[4Ma^2(1-\delta)]\) after normalization.

The domain in (5) is bounded, because \(\|Y\|_{\rm HS}=\|VY\|_{\rm HS}\le\sqrt s\,a\) on its closure. It is a convex neighborhood of zero with Lipschitz boundary. Multiplication by \(\chi_V\) puts every polynomial Gaussian into \(H^1\), with zero boundary trace and compact support. Thus it belongs to the stated \(H_0^1\) space. The identities can first be obtained with smooth cutoffs at slightly separated radii and then passed to the Lipschitz cutoff in the form norm; alternatively they follow directly from the weak product rule. These observations justify (11)–(14) without differentiating the operator norm at a repeated singular value.

## Actual carrier

Use \(r=8q\), \(s=9q\le n\), and \(M=n+q\). Take the direct sum of all retained screen carriers with \(C_\lambda\le32nq^2\), including their prescribed physical cross-fermion factors. Here \(E\) contains only screen bosons and cross fermions. The original corner-fermion space \(\mathcal F_n\) is an untouched external factor. Every bosonic polynomial is harmonic and has degree
\[
L_\lambda\le\frac{2C_\lambda}{n}\le64q^2.
\tag{15}
\]
A homogeneous harmonic polynomial times \(\Omega_\omega\) is an exact oscillator eigenvector of occupation \(L_\lambda\). This follows directly by applying (2): the polynomial Laplacian vanishes, and \(Y\cdot\nabla P=L_\lambda P\). The usual scalar coordinate dilation to the common frequency in (4) is unitary and preserves the carrier and charge labels. The resulting direct sum is an isometry \(J\) as in (3), with \(L_*=64q^2\).

Combining (4), (6), and (15), and using \(q\le n/9\), gives an absolute constant \(C\) such that
\[
\boxed{\quad
T_{\rm cross}
\le
\frac{C\,nq}{a^2}
\left(1+\frac{q^2}{n}\right).
\quad}
\tag{16}
\]
Indeed \(\omega\le C(1+q^2/n)/a^2\), while \(d+L_*=8nq+64q^2\le16nq\); the exponentially small cutoff-gradient term is smaller than the displayed bound. In particular,
\[
q^2\le A_0n
\quad\Longrightarrow\quad
T_{\rm cross}\le\frac{C(1+A_0)nq}{a^2}.
\tag{17}
\]
The same statement holds at every actual positive-gap normal fiber \(V=\mathcal V(A)\), uniformly in the frame. Every one of the nine cross blocks has operator norm at most the concatenated norm used by the cutoff.

The permitted highest-weight sequence in [Normal screen cutoff obstruction](normal-screen-cutoff-obstruction.md) has bosonic degree much greater than \(n\). Its required scalar frequency grows with rank, consistently with the factor \(1+q^2/n\) in (16). The present theorem supplies no rank-independent frequency or \(Cnq/a^2\) estimate for fixed positive \(q/n\).

## Covariance and completion

Suppose the normal frame \(V_A\) is a measurable equivariant family on a fixed positive-gap corner region, and \(a\), \(L_*\), and \(\omega\) are fixed there. The cutoff is defined by the native output norm, so it has the covariance of that frame under the retained gauge action. If \(\rho_E(h)\) is the corresponding unitary action on \(E\), then
\[
G_{hA}=\rho_E(h)G_A\rho_E(h)^*,
\qquad
G_{hA}^{-1/2}=\rho_E(h)G_A^{-1/2}\rho_E(h)^*.
\tag{18}
\]
These identities follow by a change of input coordinates, the equivariance of \(J\) and \(V_A\), and the left/right unitary invariance of the output matrix norm. Thus \(\mathcal I_A\) is equivariant and carries retained singlet sections to retained singlet sections. It does not add a flavor label or mix over an auxiliary classical variable.

Continuity of \(V_A\) implies continuity of the finite matrix \(G_A\), by dominated convergence; measurability suffices for the corresponding measurable statement. The uniform positive bound (5) makes its inverse square root measurable too. Hence the controlled map
\[
(\mathcal I\Psi)(A)=\mathcal I_A\Psi(A)
\tag{19}
\]
is an exact isometry of the reference direct-integral Hilbert spaces. It preserves every inner product and every density-matrix spectrum, including entropy and external correlations. This is a norm and entropy statement. It asserts no Sobolev regularity in \(A\), and is not an estimate for the derivative of either \(V_A\), the cutoff, or \(G_A^{-1/2}\). Passing to the full physical tube still requires its established orbit and density construction and the missing energy estimates.

On the original corner-fermion factor the map is \(1_{\mathcal F_n}\otimes\mathcal I_A\). In particular, even when \(G_A\) mixes screen charge labels, it acts only on \(E\) and never on the original corner fermions. The same pointwise identity therefore preserves the diagonal corner position/fermion marginal after tracing out the screen. Thus every corner multiplication observable, including the corner Yukawa term, has exactly its original expectation. It does not assert preservation of off-diagonal corner matrix elements or of corner kinetic energy.

## Common precision

For subsequent normal-connection estimates, use one Gaussian precision on the entire physical normal space and one cutoff on that space. This supplies a more specific full normal state than a tensor product of separately cut factors.

Fix a spectator tuple \(B\) with a positive adjoint gap on traceless Hermitian \(q\times q\) matrices: \(\sum_I\|[B_I,K]\|_{\rm HS}^2\ge g\|K\|_{\rm HS}^2\) for some \(g>0\). This condition is vacuous for \(q=1\). Also assume the corner cross gap \(\sum_I L_I^2\ge c1\), \(c>0\), where \(L_IZ=A_IZ-ZB_I\). Both gap assumptions are used in the normal dimension below. At every such corner, let \(\mathscr V_A:\mathbb R^D\to(\operatorname{Herm}_0(M))^9\) be a real Hilbert–Schmidt isometry onto the actual normal space, with
\[
\begin{aligned}
D&=16nq+8(q^2-1)+9,\qquad M=n+q,\\
h_{\omega_{\rm f}}^{\rm full}
&=-\frac{\Delta_\eta}{2M}
+\frac{M\omega_{\rm f}^2}{2}|\eta|^2,\\
\Omega_{\omega_{\rm f}}^{\rm full}(\eta)
&=\left(\frac{M\omega_{\rm f}}{\pi}\right)^{D/4}
e^{-M\omega_{\rm f}|\eta|^2/2}.
\end{aligned}
\tag{20}
\]
The cross coordinates contribute \(2\|Y\|_{\rm HS}^2\) to \(|\eta|^2\); hence their factor in this Gaussian is exactly the cross Gaussian in (2) at frequency \(\omega_{\rm f}\). The spectator normal and relative scalar coordinates use the same physical precision \(M\omega_{\rm f}\). The isometry \(\mathscr V_A\) is the cross frame together with these remaining normal directions, with their physical metric normalization.

Tensor the retained cross carrier with the Gaussian vacua in the remaining coordinates. This gives a common isometry \(J_{\rm f}:E\to L^2(\mathbb R^D)\otimes\mathcal F\) in the full oscillator band of occupation at most \(L_*=64q^2\). Set
\[
\begin{aligned}
\omega_{\rm f}
&=\frac{32}{a^2}
\left(\frac{L_*}{n}\log3+2\log9+4\right),\\
\chi_A^{\rm f}(\eta)
&=\vartheta\left(
\frac{\max_{1\le I\le9}\|(\mathscr V_A\eta)_I\|_{\rm op}}a
\right),\\
G_A^{\rm f}&=J_{\rm f}^*(\chi_A^{\rm f})^2J_{\rm f},
\qquad
\mathcal I_A^{\rm f}
=\chi_A^{\rm f}J_{\rm f}(G_A^{\rm f})^{-1/2}.
\end{aligned}
\tag{21}
\]
There is only this single cutoff and this single common Gram matrix in the full normal construction.

Under the full Gaussian density, \(\eta\) has real covariance \((2M\omega_{\rm f})^{-1}1_D\). For each unit \(v\in\mathbb C^M\), \(v^*(\mathscr V_A\eta)_Iv\) is a centered real Gaussian of variance at most \((2M\omega_{\rm f})^{-1}\). This follows by projecting the Hermitian matrix \(vv^*\), whose Hilbert–Schmidt norm is one, onto the chosen species and then the normal subspace. A \(1/4\)-net of the complex \(M\)-sphere has at most \(9^{2M}\) points, and a Hermitian matrix satisfies \(\|H\|_{\rm op}\le2\max_v|v^*Hv|\) on that net. The real Gaussian tail and the union over all nine species therefore give
\[
\Pr_0\left\{
\max_I\|(\mathscr V_A\eta)_I\|_{\rm op}>a/2
\right\}
\le18\exp\left(
2M\log9-\frac{M\omega_{\rm f}a^2}{16}
\right).
\tag{22}
\]
The same Hilbert-valued polynomial argument as in (9)–(10) proves, for every \(\psi\) in the full occupation band,
\[
\begin{aligned}
\int_{\{\max_I\|(\mathscr V_A\eta)_I\|_{\rm op}>a/2\}}
|\psi(\eta)|^2\,d\eta
&\le
\sqrt{18}\exp\left(
L_*\log3+M\log9-\frac{M\omega_{\rm f}a^2}{32}
\right)\|\psi\|^2\\
&\le\delta\|\psi\|^2,\qquad \delta=e^{-2n}.
\end{aligned}
\tag{23}
\]
Indeed the logarithm of the prefactor after inserting (21) is at most \((\log18)/2-M(\log9+4)\), which is below \(-2n\) for \(M\ge n\ge1\). The function inside \(\vartheta\) is \(a^{-1}\)-Lipschitz for the physical Euclidean norm. Thus \(|\nabla_\eta\chi_A^{\rm f}|\le3/a\), with gradient supported in the bad set.

Repeating the proof of (5)–(6), now with kinetic coefficient \(1/(2M)\), gives
\[
\boxed{\quad
\begin{aligned}
(1-\delta)1_E&\le G_A^{\rm f}\le1_E,\qquad
(\mathcal I_A^{\rm f})^*\mathcal I_A^{\rm f}=1_E,\\
(\mathcal I_A^{\rm f})^*
\left(-\frac{\Delta_\eta}{2M}\right)\mathcal I_A^{\rm f}
&\le
\frac{\omega_{\rm f}(D/2+L_*)+
9\delta/(2Ma^2)}{1-\delta}\,1_E.
\end{aligned}
\quad}
\tag{24}
\]
Its support is \(\max_I\|Y_I^{\rm full}\|_{\rm op}\le a\). Choosing this radius strictly inside the guaranteed geometric tube puts the support inside that tube. The same bounded-convex-domain argument proves membership in the full normal \(H_0^1\) space. Since \(9q\le n\), one has \(D/2+64q^2=8nq+68q^2+1/2\le16nq\). Therefore
\[
\boxed{\qquad
T_{\rm normal}
\le
\frac{C\,nq}{a^2}\left(1+\frac{q^2}{n}\right)
\le\frac{C(1+A_0)nq}{a^2}
\quad\hbox{if }q^2\le A_0n.
\qquad}
\tag{25}
\]
The covariance, common-Gram normalization, diagonal corner marginal, and exact direct-integral isometry statements above apply verbatim to \(\mathcal I_A^{\rm f}\). On the original corner fermions the full map is explicitly \(1_{\mathcal F_n}\otimes\mathcal I_A^{\rm f}\); \(G_A^{\rm f}\) acts only on the screen carrier \(E\), even when it mixes its charge labels. This is a state on every actual normal coordinate, with the complete selected physical cross-fermion factors retained.

The common precision has one exact additional property. For any real skew-adjoint endomorphism \(\Omega\) of the full normal coordinate space, its infinitesimal rotation \((\Omega\eta)\cdot\nabla_\eta\) annihilates \(\Omega_{\omega_{\rm f}}^{\rm full}\), because \(\eta\cdot\Omega\eta=0\). Thus a normal-connection rotation creates no vacuum derivative from an artificial mismatch of precisions. This identity does not estimate the derivative of the polynomial, the full cutoff, or its Gram normalization.

The result establishes charged support, a common operator Gram lower bound, exact pointwise normalization, and vertical kinetic control. Corner derivatives, the orbit connection, the tube metric and Jacobian, and the complete interaction energy remain to be controlled in a single state. No full rank limit, mass limit, or low-temperature coefficient is inferred.
