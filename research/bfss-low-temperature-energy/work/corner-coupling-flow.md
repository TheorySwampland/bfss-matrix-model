# Corner coupling flow

Macroscopic corner compression closes exactly after adding one nonnegative quartic observable to the BFSS Hamiltonian. A dilation preserving the oscillator normalization sends its three interaction coefficients through an explicit semigroup. The physical Hamiltonian lies on the boundary of this family: reversing the flow to match it requires a negative new quartic coefficient, which makes the singlet form unbounded below. A smooth physical singlet family also shows that the unmodified compression has a strictly extensive energy defect.

The complete [entry](../ENTRY.md), [problem](../input/problem.md), [Planar existence](planar-existence.md), [Interacting rank control](interacting-rank-control.md), [Conditional rank recovery](conditional-rank-recovery.md), and [Mesoscopic normal recovery](mesoscopic-normal-recovery.md) were read. The exact Haar coefficients below are those independently established in the interacting rank source. The companion [degree-weighted comparison](degree-weighted-rank-comparison.md) retains the entropy and charged-sector terms. The [independent review](corner-coupling-flow-review.md) checks the complete argument and every numbered equation. This note supplies a global interaction family and a concrete test of its physical endpoint; it does not assert a rank limit or a counterexample to the prescribed BFSS pressure.

## Dilation

Let \(N>n\ge2\), and write

\[
d=N^2-1,\qquad d_n=n^2-1,\qquad
\theta=\frac nN,\qquad \delta=\frac{d_n}{d},
\qquad H_{N,m}=T_N+V_N+F_N+M_N.
\tag{1}
\]

Here \(M_N\) denotes the scalar mass potential, and \(V_N\) includes the prescribed coefficient \(N/4\) and the ordered sum over spatial indices. Let \(\rho_N\) be an \(SU(N)\)-invariant density matrix with finite expectations of the displayed kinetic and potential forms and of \(r^4\). It may in particular be a genuine singlet state or the actual regulated singlet Gibbs state.

Take its partial trace to the embedded \(\mathfrak{su}(n)\) corner, retaining all nine corner bosons and all sixteen real corner fermions. Then apply the scalar bosonic coordinate dilation by \(s=\theta^{-1/2}\), acting as the identity on the fermions. Denote the resulting density matrix by \(\widehat\rho_n\). On a wavefunction in the \(9d_n\) real corner coordinates this unitary is

\[
(\mathcal S_s\psi)(Y)=s^{-9d_n/2}\psi(Y/s),
\qquad
\widehat\rho_n=\mathcal S_s(\operatorname{Tr}_{B}\rho_N)\mathcal S_s^*.
\tag{2}
\]

The dilation preserves the entropy, charge probabilities, and representation dimensions of the corner marginal. The output is generally charged; no rank-\(n\) singlet projection is included in this map.

Define the nonnegative ordered Gram determinant sum
\[
G_N(X)=\sum_{I,J}
\left[\operatorname{Tr}X_I^2\operatorname{Tr}X_J^2
-(\operatorname{Tr}X_IX_J)^2\right].
\]
The Haar corner identities followed by (2) give the exact expectations

\[
\begin{aligned}
\langle T_n\rangle_{\widehat\rho_n}&=\delta\langle T_N\rangle_{\rho_N},&
\langle M_n\rangle_{\widehat\rho_n}&=\delta\langle M_N\rangle_{\rho_N},\\
\langle F_n\rangle_{\widehat\rho_n}
&=\delta\sqrt\theta\,\langle F_N\rangle_{\rho_N},\\
\langle V_n\rangle_{\widehat\rho_n}
&=\delta\left\langle
\left[\theta-\frac{2(1-\theta)}{N^2-4}\right]V_N
+\frac{N^2(1-\theta)}{2(N^2-4)}G_N
\right\rangle_{\rho_N}.
\end{aligned}
\tag{3}
\]

Indeed the undilated coefficients of \(T,M,F\) are respectively \(\delta/\theta,\delta\theta,\delta\theta\), while their dilation factors are \(\theta,\theta^{-1},\theta^{-1/2}\). The quartic dilation factor is \(\theta^{-2}\). Substituting the exact \(a_{N,n},b_{N,n}\) from the Haar corner source gives the last line without taking a large-rank limit. No change of the prescribed mass or inverse temperature is made.

## Closed interaction

The closed-family identities (6)–(8) require \(N>n\ge3\).

For every rank \(r\ge3\), introduce

\[
W_r=\frac{r^2G_r-4V_r}{2(r^2-4)}.
\tag{4}
\]

Although this formula contains a subtraction, \(W_r\) is nonnegative. Let \(\mathfrak h_r\) be the real Hilbert space of traceless Hermitian matrices, put \(L_r(A\wedge B)=i[A,B]\), and use \(L_rL_r^*=rI\). The adjoint summand of \(\Lambda^2\mathfrak h_r\) has projection \(P_{\mathrm{ad},r}=L_r^*L_r/r\). Its orthogonal complement \(\mathcal W_r=\ker L_r\) has

\[
\dim\mathcal W_r=\frac{(r^2-1)(r^2-4)}2,
\qquad
W_r(X)=\frac{r^2}{2(r^2-4)}
\sum_{I,J}\left\|P_{\mathcal W_r}(X_I\wedge X_J)\right\|^2\ge0.
\tag{5}
\]

The coefficient follows from \(\sum_{I,J}\|P_{\mathrm{ad},r}(X_I\wedge X_J)\|^2=4V_r/r^2\). The rank-two bracket kernel is zero, and (4) would be \(0/0\); the closed family therefore explicitly uses \(n,N\ge3\).

Embedding a traceless corner preserves its bracket, so the embedded \(\mathcal W_n\) is a subspace of \(\mathcal W_N\). The latter is real irreducible under the adjoint action, as used in the reviewed Haar calculation. A self-adjoint invariant average is scalar on it even in the complex-type case. Hence the Haar average of the projection onto the embedded \(\mathcal W_n\) equals
\[
\frac{d_n(n^2-4)}{d(N^2-4)}P_{\mathcal W_N}.
\]
Multiplying this ratio by \(n^2/[2(n^2-4)]\) from (5) and the dilation factor \(N^2/n^2\) proves

\[
\boxed{\quad
\langle W_n\rangle_{\widehat\rho_n}
=\delta\langle W_N\rangle_{\rho_N},
\qquad
\langle V_n\rangle_{\widehat\rho_n}
=\delta\langle\theta V_N+(1-\theta)W_N\rangle_{\rho_N}.
\quad}
\tag{6}
\]

Consider the three-parameter differential form
\[
H_{r,m}(v,\xi,u)=T_r+M_r+vV_r+\xi F_r+uW_r.
\]
For \(v,u\ge0\) and finite real \(\xi\), its nonnegative bosonic quartics and positive scalar mass, together with the usual pointwise fermion bound, give a lower-bounded confining form. Equation (6) gives an exact comparison:

\[
\boxed{\quad
\langle H_{n,m}(v,\xi,u)\rangle_{\widehat\rho_n}
=\delta\langle H_{N,m}(\Phi_\theta(v,\xi,u))\rangle_{\rho_N},
\qquad
\Phi_\theta(v,\xi,u)
=\bigl(\theta v,\sqrt\theta\,\xi,u+(1-\theta)v\bigr).
\quad}
\tag{7}
\]

This is the direction of the observable flow: the adjoint of the corner channel sends the rank-\(n\) Hamiltonian to the displayed rank-\(N\) form in invariant expectations. It does not send a physical Gibbs state to a lower-rank Gibbs state. Direct substitution shows

\[
\Phi_\theta\Phi_\zeta=\Phi_{\theta\zeta},
\qquad
v+u\ \hbox{is invariant},\qquad
\xi^2/v\ \hbox{is invariant when }v>0.
\tag{8}
\]

Thus the physical point \((1,1,0)\) flows along \((\theta,\sqrt\theta,1-\theta)\), rather than remaining a physical point at the same coupling.

## Actual thermal identity

At the physical point, (3)–(4) yield the following identity for every \(N>n\ge2\):

\[
\begin{aligned}
\delta^{-1}\langle H_{n,m}\rangle_{\widehat\rho_n}
-\langle H_{N,m}\rangle_{\rho_N}
&=(1-\theta)\langle D_{N,\theta}\rangle_{\rho_N},\\
D_{N,\theta}
&=W_N-V_N-\frac{F_N}{1+\sqrt\theta}.
\end{aligned}
\tag{9}
\]

For the actual singlet Gibbs state at positive mass, all expectations of \(T,V,M,|F|\) are finite by the established interacting bounds. Apply the common coordinate dilation \(X\mapsto RX\) to that density matrix. It preserves its entropy and singlet support, while its energy is exactly \(R^{-2}\langle T\rangle+R^4\langle V\rangle+R\langle F\rangle+R^2\langle M\rangle\). The Gibbs variational principle makes this differentiable expression stationary at \(R=1\). Therefore

\[
2\langle T_N\rangle
=4\langle V_N\rangle+\langle F_N\rangle+2\langle M_N\rangle,
\qquad
\langle F_N\rangle
=\frac23\langle H_{N,m}\rangle
-2\langle V_N\rangle-\frac43\langle M_N\rangle.
\tag{10}
\]

This proof uses finite energy forms and a unitary variational family, rather than an unproved expectation of an unbounded dilation commutator. Substitution into (9) gives the exact thermal reformulation

\[
\boxed{\quad
\langle D_{N,\theta}\rangle
=\langle W_N\rangle
+\frac{1-\sqrt\theta}{1+\sqrt\theta}\langle V_N\rangle
-\frac{2}{3(1+\sqrt\theta)}\langle H_{N,m}\rangle
+\frac{4}{3(1+\sqrt\theta)}\langle M_N\rangle.
\quad}
\tag{11}
\]

The continuous \(\theta\uparrow1\) coefficient is \(\langle W_N-H_{N,m}/3+2M_N/3\rangle\). The known energy and radius estimates bound these terms extensively; they neither give a sign nor make this coefficient subextensive. Equation (11) preserves the new quartic term instead of discarding it through the virial identity.

## Physical test

There is an explicit family inside the prescribed singlet Hilbert space for which (9) is strictly positive on the matrix-degree scale. Let \(A,C_2,\ldots,C_9\) be independent centered traceless Hermitian Gaussians whose real orthonormal color coordinates have variance \(1/N\), and fix \(\varepsilon>0\). Set

\[
\mathcal P(A)=A^2-\frac{\operatorname{Tr}A^2}{N}I,\qquad
X_1=A,\qquad X_2=\mathcal P(A)+\varepsilon C_2,\qquad
X_I=\varepsilon C_I\quad(3\le I\le9).
\tag{12}
\]

Use the positive square root of this joint probability density as the bosonic wavefunction, and tensor the invariant vacuum of the complete eight-complex-species adjoint fermion Fock space:

\[
\Psi_{N,\varepsilon}(X)
=Z^{-1/2}
\exp\!\left[-\frac N4\left(
\operatorname{Tr}X_1^2+
\varepsilon^{-2}\operatorname{Tr}(X_2-\mathcal P(X_1))^2
+\varepsilon^{-2}\sum_{I=3}^9\operatorname{Tr}X_I^2
\right)\right]\otimes|0_{\mathrm F}\rangle.
\tag{13}
\]

The triangular polynomial change of coordinates has Jacobian one and polynomial inverse. Consequently this is a normalized Schwartz wavefunction, invariant under simultaneous \(SU(N)\) conjugation. It is a genuine singlet, retains every physical fermion mode, and has finite expectations of all polynomial position and momentum expressions. Invariant compact cutoffs place it in the prescribed operator and form domains by closure. The fermion vacuum gives \(\langle F_N\rangle=0\): its color contraction is proportional to the identity and annihilates the alternating color tensor of the Yukawa term.

For one unordered pair define \(g(A,B)=\operatorname{Tr}A^2\operatorname{Tr}B^2-(\operatorname{Tr}AB)^2\). The following exact Gaussian moments fix the needed coefficient:

\[
\begin{aligned}
\mathbb E\operatorname{Tr}A^4
&=2N-\frac5N+\frac3{N^3},\\
\mathbb E(\operatorname{Tr}A^3)^2
&=\frac{3d(N^2-4)}{N^4},\\
\mathbb E\!\left[\operatorname{Tr}A^2\operatorname{Tr}A^4\right]
&=\frac{N^2+3}{N}\mathbb E\operatorname{Tr}A^4,\\
\mathbb E(\operatorname{Tr}A^2)^3
&=\frac{d(d+2)(d+4)}{N^3},\\
\mathbb E g(A,\mathcal P(A))
&=\frac{d(N^2-4)}{N^2}.
\end{aligned}
\tag{14}
\]

For example, the third line is Gaussian integration by parts in \(d\) real coordinates, and the fourth is the third moment of \(N^{-1}\chi_d^2\). For the first two, split a full Hermitian Gaussian as \(A+hI\), where \(h\) is independent with variance \(N^{-2}\); the elementary full-matrix Wick moments give the displayed traceless values. Finally
\[
g(A,\mathcal P(A))
=\operatorname{Tr}A^2\operatorname{Tr}A^4
-N^{-1}(\operatorname{Tr}A^2)^3-(\operatorname{Tr}A^3)^2,
\]
which proves the last line of (14).

For a fixed traceless Hermitian \(B\) and an independent Gaussian \(C\) with the same variance \(1/N\),

\[
\mathbb E g(B,C)=\frac{N^2-2}{N}\operatorname{Tr}B^2,
\qquad
\mathbb E\|[B,C]\|_{\mathrm{HS}}^2=2\operatorname{Tr}B^2.
\tag{15}
\]

The contribution of an unordered pair to \(W_N-V_N\) is
\[
\frac{N^2g(B,C)-N(N^2-2)\|[B,C]\|_{\mathrm{HS}}^2/2}
{N^2-4}.
\]
Its conditional expectation is zero by (15). All noise contributions in (12) therefore cancel, including those paired with the nonlinear \(\mathcal P(A)\). The remaining pair \(A,\mathcal P(A)\) commutes and contributes twice to the ordered \(G_N\). Equation (14) gives exactly

\[
\boxed{\quad
\langle W_N-V_N\rangle_{\Psi_{N,\varepsilon}}=d,
\qquad
\langle H_{n,m}\rangle_{\widehat\rho_n}
-\delta\langle H_{N,m}\rangle_{\Psi_{N,\varepsilon}}
=(1-\theta)d_n.
\quad}
\tag{16}
\]

No large-rank approximation and no choice of \(\varepsilon\) depending on rank occurs here.

Every term of the input energy can also be computed:

\[
\begin{aligned}
\langle T_N\rangle
&=d\left[\frac18+
\frac{5/4-1/N^2}{\varepsilon^2}\right],\\
\langle M_N\rangle
&=\frac{m^2d}{2}\left[2+8\varepsilon^2-\frac4{N^2}\right],\\
\langle V_N\rangle
&=d\left[\left(15-\frac{28}{N^2}\right)\varepsilon^2
+28\varepsilon^4\right],&
\langle F_N\rangle&=0.
\end{aligned}
\tag{17}
\]

For the kinetic formula use
\[
D\mathcal P_A[H]=AH+HA-\frac{2\operatorname{Tr}AH}{N}I,\qquad
\operatorname{Tr}_{\mathfrak h_N}(D\mathcal P_A)^2
=\frac{2(N^2-4)}{N}\operatorname{Tr}A^2.
\]
The two terms in the \(A\) derivative have zero mean cross term, conditionally on \(A\). The remaining eight coordinate derivatives are Gaussian. The mass formula uses \(\mathbb E\operatorname{Tr}\mathcal P(A)^2=d(N^2-4)/N^3\). For the quartic, the eight pairs containing \(A\) contribute \(8\varepsilon^2d\); the seven additional pairs containing \(\mathcal P(A)\) contribute \(7(1-4/N^2)\varepsilon^2d\); the 28 pairs of noise matrices contribute \(28\varepsilon^4d\). Thus the full fixed-mass input energy is \(O_{\varepsilon,m}(N^2)\).

This physical family rules out a universal subextensive energy error for the natural macroscopic compression. It is not the interacting Gibbs family, and its corner entropy may compensate for part of the energy defect in a variational expression. No pressure counterexample follows from (16).

## Inverse endpoint

To make the right side of (7) equal the physical Hamiltonian, the unique inverse coefficient choice is

\[
\Phi_\theta(v,\xi,u)=(1,1,0)
\quad\Longrightarrow\quad
(v,\xi,u)=
\left(\theta^{-1},\theta^{-1/2},-\frac{1-\theta}{\theta}\right).
\tag{18}
\]

The negative \(u\) cannot be treated as a harmless comparison parameter. At any fixed rank \(r\ge3\), the same singlet family obeys \(\langle V_r\rangle\to0\) and \(\langle W_r\rangle\to r^2-1\) as \(\varepsilon\downarrow0\). For arbitrary fixed finite \(v,\xi\) and \(u<0\), first choose \(\varepsilon\) so that \(v\langle V_r\rangle+u\langle W_r\rangle<0\). Then dilate every coordinate by \(R\). Its exact expectation is

\[
R^{-2}\langle T_r\rangle+R^2\langle M_r\rangle
+R^4\bigl(v\langle V_r\rangle+u\langle W_r\rangle\bigr)
\longrightarrow-\infty\qquad(R\to\infty).
\tag{19}
\]

The Yukawa expectation remains zero. Every vector used here is a smooth physical singlet in the form domain. Thus a negative \(W_r\) coefficient makes this deformed form unbounded below on the actual singlet space, even with the prescribed positive scalar mass.

## Scope

Equations (6)–(8) supply an exact global rank flow for a larger stable interaction family. Equations (10)–(11) retain its new term in the actual Gibbs virial relation. Equations (16)–(19) show precisely why the natural inverse flow does not provide a physical endpoint comparison.

The corner output remains charged, and no entropy inequality has been substituted for its actual gauge constraint here. A global pressure comparison must control both the interaction defect and the charged entropy or multiplicity term. Neither the enlarged family nor the explicit test resolves full-sequence pressure uniqueness, energy convergence, mass removal, or the low-temperature coefficient.
