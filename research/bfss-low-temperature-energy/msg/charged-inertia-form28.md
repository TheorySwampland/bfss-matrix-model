# Charged inertia form

The exact Gauss-law identity cancels part of the Lie derivative in a covariant charged-to-singlet frame, but it does not give a uniform subquadratic energy cost for representations of degree proportional to the rank. This note constructs even physical charged states with kinetic, quartic, mass, and absolute Yukawa expectations of order at most \(n^2\), for which every pointwise covariant isometry acting only on the external carrier increases the original Hamiltonian by at least \(c n^2\). The carrier has degree \(n-1\), Casimir \(2n(n-1)\), and logarithmic dimension \(O(n)\). The example does not estimate its weight in the actual Gibbs corner law.

The complete [entry](../ENTRY.md), [problem](../input/problem.md), and actual joint-state interface in [the complete defect comparison](../work/complete-defect-rank-comparison.md) were read. The exact Gauss decomposition and polarized test were developed by Lacia with root and the existing projected-color reviewer. Root and the rank-pressure branch independently identified the single-matrix spectral slice; the rank-pressure branch supplied the complete normalized scalar packet below, with root and Lacia checking its constants and geometry. This is shared development, not blind independent discovery. Root read and checked the entire final derivation, and the rank-pressure branch read the complete packet and its domain argument. The same existing focused reviewer completed the sole [full-file review](charged-inertia-form-review28.md), covering all 25 displays and all prose, including the packet, original-coordinate constants, form domain, and scope of the actual boundary representation. No mathematical correction was required.

## Exact form

Let \(n\ge3\), \(d=n^2-1\), and let \(E\) be a finite-dimensional unitary \(SU(n)\) representation. Write \(\mathscr F_n=\Lambda^*(\mathbb C^8\otimes\mathfrak{sl}_n(\mathbb C))\) for the complete fermion fiber. Its Hermitian gauge generators are \(F_a\), and those of \(E\) are \(R_a\). They act on separate tensor factors. The charged physical space consists of sections satisfying

\[
\psi(gXg^*)=(\Gamma_F(g)\otimes\rho_E(g))\psi(X),\qquad
T_n[\psi]=\frac1{2n}\int|\nabla\psi|^2\,dX,\qquad
\mathcal I_X=\sum_{I=1}^9\operatorname{ad}_{X_I}^2.
\tag{1}
\]

On the open set where \(\mathcal I_X>0\), let \(W(X):E\to\mathcal K\) be a smooth pointwise isometry into a fixed Hilbert space on which gauge transformations act trivially. Finite or countable labels are allowed. It obeys

\[
W(X)^*W(X)=I_E,\qquad
W(gXg^*)\rho_E(g)=W(X),\qquad
A=W^*dW,\qquad D=(I-WW^*)dW.
\tag{2}
\]

The map on sections is \(I_{\mathscr F_n}\otimes W\), so the complete fermion fiber is retained. Put \(L_Xt=(i[t,X_I])_I\). The orbit tangent metric is \(\langle L_Xt,L_Xu\rangle=\langle t,\mathcal I_Xu\rangle\). Let \(H_X=(\operatorname{ran}L_X)^\perp\). Differentiating both covariance identities gives

\[
\partial_{L_Xt}\psi=i(F(t)+R(t))\psi,\qquad
A(L_Xt)=-iR(t),\qquad D(L_Xt)=0,\qquad
\partial_{L_Xt}(W\psi)=iF(t)W\psi.
\tag{3}
\]

In any orthonormal horizontal tangent basis, the exact kinetic difference is

\[
\begin{aligned}
2n\bigl(T_n[W\psi]-T_n[\psi]\bigr)
={}&-\int (\mathcal I_X^{-1})_{ab}
 \left(\langle R_a\psi,R_b\psi\rangle
       +2\operatorname{Re}\langle F_a\psi,R_b\psi\rangle\right)dX\\
&+\int\sum_{h\in H_X}
 \left(2\operatorname{Re}\langle\partial_h\psi,A_h\psi\rangle
       +\|A_h\psi\|^2+\|D_h\psi\|^2\right)dX.
\end{aligned}
\tag{4}
\]

The repeated \(a,b\) are summed; the symmetric real contraction makes the first integral real. Formula (4) first holds on a compactly supported regular form core and extends whenever the displayed forms are finite. It is a signed identity. The normal derivative \(D\) is horizontal, and Gauss law does not cancel its nonnegative square. The fermion–carrier cross term cannot be discarded merely because an actual corner marginal is globally invariant: that invariance rotates the inertia and the charge fiber together.

For the actual branch and charge law, (4) can be integrated with their actual weights whenever the relevant forms are finite. No replacement by a conditionally isotropic color distribution is justified by that averaging. Conversely, (4) alone is not a lower bound on the full transfer cost, because the horizontal mixed term has a sign. The construction below keeps that complete term.

## Polarized carrier

For the remainder take sufficiently large odd \(n\), put \(q=n-1\), and choose

\[
E=\operatorname{Sym}^n\mathbb C^n,\qquad
\lambda_E=(n-1,-1,\ldots,-1),\qquad
s(E)=n-1,\qquad C_E=2nq,\qquad
\dim E=\binom{2n-1}{n}\le4^n.
\tag{5}
\]

Here \(s(E)\) is its minimum tensor degree in the adjoint representation. The upper bound \(s(E)\le q\) follows from the highest-weight vector \(\bigwedge_{j=2}^n E_{1j}\) in \(\Lambda^q\mathfrak{sl}_n\); every tensor product of fewer than \(q\) adjoints has first highest-weight coordinate less than \(q\). The same highest-weight computation gives the displayed Casimir in the trace-orthonormal normalization. The conjugate wedge \(\bigwedge_{j=2}^n E_{j1}\) generates a copy of \(\overline E\) in one fermion flavor. Fix an equivariant isometric inclusion \(\iota:\overline E\hookrightarrow\mathscr F_n\). Since \(q\) is even, this entire copy has even fermion parity.

For a rank-one orthogonal projector \(P=pp^*\), with \(p^*p=1\), define

\[
v(P)=\iota(\overline p^{\otimes n})\otimes p^{\otimes n}
 \in\mathscr F_n\otimes E,\qquad
\|v(P)\|=1,\qquad
\langle v,dv\rangle=0,\qquad
\|dv\|^2=n\|dP\|_{\mathrm{HS}}^2.
\tag{6}
\]

The phase of \(p\) cancels exactly, so \(v\) is a globally smooth section on \(\mathbb{CP}^{n-1}\). It is equivariant under the product representation. To check its metric, use a horizontal lift \(p^*dp=0\): each tensor power contributes \(n\|dp\|^2\), while \(\|dP\|_{\mathrm{HS}}^2=2\|dp\|^2\). The two line Berry phases cancel in every gauge. In particular, the fermion line and external line are conjugate. Using the same highest-weight line in both factors would not have these properties.

Suppose \(X_9\) has a unique largest eigenvalue \(a\), with rank-one projector \(P=P(X_9)\), and all other eigenvalues \(\lambda_j\) lie below it by a positive gap. In the original trace-orthonormal traceless Hermitian coordinates,

\[
\sum_\alpha\|\partial_\alpha P\|_{\mathrm{HS}}^2
 =2\sum_{j=1}^q\frac1{(a-\lambda_j)^2},\qquad
\frac1{2n}\sum_\alpha\|\partial_\alpha v(P)\|^2
 =\sum_{j=1}^q\frac1{(a-\lambda_j)^2}.
\tag{7}
\]

Indeed, each of the two real normalized off-diagonal directions connecting the selected eigenvector to a complement eigenvector contributes \((a-\lambda_j)^{-2}\); all diagonal and complement directions contribute zero. These directions are already traceless, so the trace constraint introduces no correction. No collective inertia gap is used here.

## Scalar packet

We give a normalized invariant real function \(\phi_n\in C_c^\infty\) with a uniformly bounded scalar kinetic energy per \(n^2\). Use the associated bundle over \(\mathbb{CP}^{n-1}\) with structure group \(S(U(1)\times U(q))\). At a local representative \(P=e_1e_1^*\), write

\[
\begin{aligned}
X_9&=\begin{pmatrix}a&0\\0&C_9-aI_q/q\end{pmatrix},
 &4<a<5,\\
X_I&=\begin{pmatrix}b_I&y_I^*/\sqrt2\\y_I/\sqrt2&C_I-b_I I_q/q\end{pmatrix},
 &I&=1,\ldots,8,\\
\operatorname{Tr}C_I&=0,
 &\rho^2&=\sum_{I=1}^8|y_I|^2,
 &\mathsf D&=\frac nq aI_q-C_9.
\end{aligned}
\tag{8}
\]

Restrict \(|b_I|<1\), \(\|C_I\|_{\rm op}<1\), and \(2<n\rho^2<16\). Thus \(\mathsf D>3I_q\), \(P\) is the unique top eigenprojector, and every \(\|X_I\|_{\rm op}\) is bounded by an absolute constant. The \(y_I\) variables comprise \(8q\) complex, or \(16q\) real, coordinates. They are the eight cross blocks in this spectral slice, not a collective orthogonal normal space. All factors constructed below are invariant under the residual structure group.

With normalized invariant measure \(d\nu(P)\) on \(\mathbb{CP}^{n-1}\), the exact ambient volume is

\[
\begin{aligned}
dX&=c_n J(a,C_9)\,da\,\prod_{I=1}^8db_I
 \prod_{I=1}^9dC_I\,dy\,d\nu(P),\qquad
J(a,C_9)=\det_{\mathbb C}(\mathsf D)^2,\\
\left\|\operatorname{diag}\left(db,dC-dbI_q/q\right)\right\|_{\mathrm{HS}}^2
 &=\frac nq\,db^2+\|dC\|_{\mathrm{HS}}^2.
\end{aligned}
\tag{9}
\]

Here \(c_n>0\) depends only on rank and the fixed measure conventions. The off-diagonal orbit differential for \(X_9\) is complex multiplication by \(\mathsf D\), so its real determinant is \(\det_{\mathbb C}(\mathsf D)^2\). Order \(X_9\) before the remaining matrices: changes of the moving frame in \(X_1,\ldots,X_8\) are below the diagonal of this coordinate differential and do not alter its determinant. The scalar trace-metric constants \(n/q\), the fixed cross-coordinate normalization, and the normalization of \(d\nu\) are included in \(c_n\). Complement eigenvalues may coincide; no ordering or diagonalization of \(C_9\) is being performed.

Here is a smooth operator-norm cap with a dimension-independent gradient. For \(q\ge2\), set

\[
\begin{gathered}
t_q=8\log(2q),\qquad
f_q(C)=t_q^{-1}\log\bigl(\operatorname{Tr}e^{t_q C}
                         +\operatorname{Tr}e^{-t_q C}\bigr),\\
\|C\|_{\rm op}\le f_q(C)\le\|C\|_{\rm op}+\frac18,
\qquad \|\nabla f_q(C)\|_{\mathrm{HS}}\le1.
\end{gathered}
\tag{10}
\]

The gradient is a signed convex combination of rank-one spectral projectors. Projection to traceless matrices contracts its Hilbert–Schmidt norm. Choose a fixed smooth \(\chi\) with \(0\le\chi\le1\), \(\chi=1\) on \((-\infty,5/8]\), and support in \((-\infty,1)\). Fix the absolute constant \(\alpha=128\), and normalize

\[
g_n(C)=c_{g,n}\exp\left(-\frac{\alpha n}{2}
                 \sum_{I=1}^9\|C_I\|_{\mathrm{HS}}^2\right)
                 \prod_{I=1}^9\chi(f_q(C_I)),\qquad
\int g_n^2\,dC=1,\qquad
\int|\nabla g_n|^2\,dC\le Cn^3.
\tag{11}
\]

For completeness, its normalization is uniform in rank. Under the uncut squared Gaussian, each real coordinate of each traceless \(C_I\) has variance \(1/(2\alpha n)\), and \(u^*C_Iu\) has no larger variance for any unit complex vector \(u\). A \(1/4\)-net of the complex unit sphere has size at most \(9^{2q}\), and the Hermitian net inequality gives \(\|C_I\|_{\rm op}\le2\max_{u\text{ in net}}|u^*C_Iu|\). Therefore

\[
\mathbb P\left(\max_{1\le I\le9}\|C_I\|_{\rm op}>\frac12\right)
 \le18\,9^{2q}e^{-\alpha n/16}\le\frac12
\tag{12}
\]

for all \(n\ge2\) with this choice of \(\alpha\). On the complementary event every cutoff equals one by (10). The squared cutoff normalization thus costs at most a factor two. The Gaussian derivative has mean square \(\alpha^2n^2\mathbb E\sum_I\|C_I\|^2=O(n^3)\). The nine bounded cutoff gradients add \(O(1)\); the elementary two-term square inequality proves (11). No exponentially small normalization is hidden in this estimate.

Choose fixed \(0\le\theta\le1\), smooth and compactly supported in \((2,16)\), equal to one on \([4,12]\). Normalize the cross packet

\[
\begin{gathered}
h_n(y)=c_{h,n}e^{-n^2\rho^2/2}\theta(n\rho^2),\qquad
\int h_n^2\,dy=1,\qquad
\int|\nabla h_n|^2\,dy\le Cn^3,\\
\mathbb E_0(n\rho^2)=\frac{8q}{n},\qquad
\operatorname{Var}_0(n\rho^2)=\frac{8q}{n^2}.
\end{gathered}
\tag{13}
\]

The subscript zero denotes the uncut squared Gaussian in \(16q\) real coordinates. Chebyshev's inequality shows that \([4,12]\) retains probability at least \(1/2\) for sufficiently large \(n\). The Gaussian derivative costs \(n^4\mathbb E_0\rho^2=O(n^3)\); the cutoff derivative has square at most \(C n^2\rho^2=O(n)\) on its support. The normalized estimate follows with uniform constants.

Let \(f_a\in C_c^\infty((4,5))\) and \(f_b\in C_c^\infty((-1,1))\) be fixed real functions of squared integral one. Put

\[
\begin{gathered}
u_n(a,b,C,y)=f_a(a)\prod_{I=1}^8 f_b(b_I)\,g_n(C)h_n(y),\qquad
\int u_n^2\,da\,db\,dC\,dy=1,\qquad
\int|\nabla u_n|^2\le Cn^3,\\
\phi_n(X)=c_n^{-1/2}J(a,C_9)^{-1/2}u_n(a,b,C,y).
\end{gathered}
\tag{14}
\]

Every factor in (14) is residual invariant, so \(\phi_n\) is globally defined without choosing a global frame over projective space. Equation (9) gives \(\int\phi_n^2dX=1\) exactly. Its extension by zero is smooth and compactly supported: every coefficient cutoff has support strictly inside its stated interval, while the selected spectral gap stays above three. The construction remains smooth at degeneracies inside the complement.

We spell out uniform control of the coordinate differential. At any point choose a local moving frame horizontal for \(P\). For an ambient variation \(\delta X\), its off-diagonal anti-Hermitian frame velocity \(K\) is determined by \([K,X_9]_{\rm cross}=(\delta X_9)_{\rm cross}\). Then

\[
\|K\|_{\mathrm{HS}}\le\frac13\|(\delta X_9)_{\rm cross}\|_{\mathrm{HS}},\qquad
\|d(a,b,C,y)\|^2\le C\sum_{I=1}^9\|\delta X_I\|_{\mathrm{HS}}^2.
\tag{15}
\]

For \(X_9\), the block-diagonal differential has \(da^2+\|dC_9\|^2\le\|\delta X_9\|^2\), by (9). For each \(I\le8\), the coefficient differential is the block decomposition of \(\delta X_I-[K,X_I]\). This decomposition contracts into the flat metric used in (14), while \(\|[K,X_I]\|_{\mathrm{HS}}\le2\|X_I\|_{\rm op}\|K\|_{\mathrm{HS}}\). The number of matrices is fixed and their operator norms are uniformly bounded, proving (15). This is one operator-norm estimate for the full differential, not a sum over a growing collection of flag coordinates. Residual invariance makes the horizontal representative legitimate when differentiating \(u_n\).

The Jacobian compensation also has a uniform derivative estimate:

\[
\begin{aligned}
\partial_a\log J&=2\frac nq\operatorname{Tr}\mathsf D^{-1}=O(n),\qquad
\nabla_{C_9}\log J=-2P_0(\mathsf D^{-1}),\qquad
\|\nabla_{C_9}\log J\|_{\mathrm{HS}}\le\frac{2\sqrt q}{3},\\
\int|\nabla_X\phi_n|^2dX&\le C\int
 \bigl(|\nabla u_n|^2+n^2u_n^2\bigr)\,da\,db\,dC\,dy
 \le Cn^3,\qquad T_n[\phi_n]\le Cn^2.
\end{aligned}
\tag{16}
\]

Here \(P_0\) denotes orthogonal projection to traceless matrices. Apply (15) to \(J^{-1/2}u_n\), and then cancel \(c_nJ\) using (9), to obtain the second line. All constants in (10)–(16) are independent of \(n\). No bound on \(c_n\) or on the size of \(J\) is needed.

## Physical test

Define the normalized even physical charged section

\[
\psi_n(X)=\phi_n(X)v(P(X_9)),\qquad
\|\psi_n\|=1,\qquad
T_n[\psi_n]=T_n[\phi_n]
 +\int\phi_n^2\sum_{j=1}^q(a-\lambda_j)^{-2}dX\le Cn^2.
\tag{17}
\]

Normalization of \(v\) and reality of \(\phi_n\) cancel the scalar-amplitude derivative cross term; (7) gives the equality and the gap gives an \(O(n)\) orientation term. The gauge equivariance of \(v\) and invariance of \(\phi_n\) prove physicality. Throughout its support, \(\max_I\|X_I\|_{\rm op}\le C\) and \(r^2=\sum_I\|X_I\|_{\mathrm{HS}}^2\le Cn\). Consequently the original multiplication terms satisfy

\[
\begin{gathered}
V_n(X)=\frac n4\sum_{I,J}\|[X_I,X_J]\|_{\mathrm{HS}}^2\le Cn^2,
\qquad M_{n,m}(X)=\frac{nm^2}{2}r^2\le C_m n^2,\\
\|F_n(X)\|\le\sqrt{32n(n^2-1)}\,r\le Cn^2,\qquad
T_n[\psi_n]+\langle V_n+M_{n,m}+|F_n|\rangle_{\psi_n}\le C_m n^2.
\end{gathered}
\tag{18}
\]

The full-Fock Yukawa norm is the [operator audit](../work/operator-audit.md) bound. No fermion vacuum restriction, occupation truncation, or change of Hamiltonian is used. The particular even vector occupies one flavor, but the operators and the target retain the entire prescribed Fock space.

Let

\[
t(P)=\sqrt{\frac nq}\left(P-\frac1nI_n\right),\qquad
\|t(P)\|_{\mathrm{HS}}=1,\qquad
\ell=\sqrt{nq}.
\tag{19}
\]

It commutes with \(X_9\), fixes \(P\), and rotates all eight cross blocks by the same relative phase. Its external and fermion eigenvalues on \(v(P)\) are respectively \(\ell\) and \(-\ell\). Thus

\[
\begin{gathered}
\|L_Xt(P)\|^2=\frac nq\rho^2,\qquad
\partial_{L_Xt(P)}v(P)=0,\qquad
\partial_{L_Xt(P)}(Wv)=-iW R(t(P))v,\\
\sum_\alpha\|\partial_\alpha(Wv)\|^2
 \ge\frac{\ell^2}{\|L_Xt(P)\|^2}
 =\frac{q^2}{\rho^2}.
\end{gathered}
\tag{20}
\]

This uses an actual gauge-orbit tangent vector, not an eigenvector of the perturbed inertia. The derivative of \(v\) vanishes because its projector is fixed; covariance (2) gives the target derivative. No Schur-complement estimate, weak-eigenvector approximation, or positive lower bound on the other inertia eigenvalues is needed.

Since both \(v\) and \(Wv\) are normalized, the scalar-amplitude terms cancel exactly between their full kinetic forms. Thus every \(W\) in (2), with finite output form, obeys

\[
\begin{aligned}
T_n[W\psi_n]-T_n[\psi_n]
&=\frac1{2n}\int\phi_n^2
 \left(|\nabla(Wv)|^2-|\nabla v|^2\right)dX\\
&\ge\frac{q^2}{2n}\int\frac{\phi_n^2}{\rho^2}dX
 -\int\phi_n^2\sum_{j=1}^q(a-\lambda_j)^{-2}dX\\
&\ge\frac{q^2}{32}-\frac q9
 \ge c n^2
\end{aligned}
\tag{21}
\]

for all sufficiently large odd \(n\), with an absolute \(c>0\). The last line uses \(n\rho^2<16\) and the spectral gap greater than three. Formula (21) controls the complete signed derivative cost, including all horizontal cross terms; it is stronger than a lower bound on the absolute derivative row.

Every multiplication operator in the original Hamiltonian acts on bosons and the complete fermion fiber, whereas \(W\) acts only on the external carrier. Their forms are therefore preserved exactly:

\[
\langle W\psi_n,(V_n+M_{n,m}+F_n)W\psi_n\rangle
 =\langle\psi_n,(V_n+M_{n,m}+F_n)\psi_n\rangle,
\qquad
H_{n,m}[W\psi_n]-H_{n,m}[\psi_n]\ge c n^2.
\tag{22}
\]

If \(W\psi_n\) is not in the target kinetic form domain, its kinetic cost is infinite and the obstruction is stronger. The target is an ordinary singlet with a trivial label multiplicity. No assertion about a trace over those labels is needed.

## Domain and actual charge

The scalar packet is not claimed to have strictly positive inertia at every point. Positive inertia holds almost everywhere: the exceptional common-commutant set is algebraic of measure zero, and tuples with trivial traceless commutant exist in the spectral support. For example, choose \(C_9\) with distinct eigenvalues and a complement block in another matrix with all off-diagonal entries nonzero, then choose cross blocks connecting the selected line to the complement. The universal full-inertia Hardy inequality in [the full log-determinant proof](full-inertia-logdet-hardy27.md) gives, at every fixed rank,

\[
\int\operatorname{Tr}\mathcal I_X^{-1}|f(X)|^2dX
 \le\frac1{11-6\sqrt2}\,T_n[f],\qquad
\int\lambda_1(X)^{-1}|f(X)|^2dX<\infty.
\tag{23}
\]

This applies to \(\phi_n\) and to the finite-dimensional vector section \(\psi_n\). To obtain tests supported strictly in the positive-inertia region, multiply \(\phi_n\) by an invariant cutoff \(\kappa_\varepsilon=\eta(\lambda_1/\varepsilon^2)\), where \(\eta=0\) below one and \(\eta=1\) above four. The standard eigenvalue gradient bound \(|\nabla\lambda_1|^2\le8\lambda_1\) gives

\[
|\nabla\kappa_\varepsilon|^2
 \le\frac{C}{\lambda_1}
 \mathbf1_{\{\varepsilon^2<\lambda_1<4\varepsilon^2\}},\qquad
\phi_n\kappa_\varepsilon\longrightarrow\phi_n
 \quad\hbox{in the scalar kinetic form at fixed }n.
\tag{24}
\]

Dominated convergence and (23) prove the last assertion, including the cutoff derivative. Normalize after cutting off. The spectral gap and radial annulus remain unchanged, so the lower bound (21) remains valid. Choose \(\varepsilon_n\) separately for each rank so that the source kinetic bound increases by at most \(n^2\); no uniform cutoff rate is required. If desired, invariant smooth approximation on the positive-inertia open set gives the same bound with fixed slack, because the original supports have interior margins. Compact support makes all multiplication forms continuous under this approximation. This supplies ordinary regular form-core tests for any locally smooth \(W\); it is not an assumption of full inertia positivity on the uncut packet.

The carrier in (5) is compatible with the actual one-row deleted-boundary representation, not merely an abstract tensor degree. One bosonic fundamental species supplies \(\operatorname{Sym}^n\mathbb C^n\); filling one antifundamental fermion species supplies \(\Lambda^n\overline{\mathbb C^n}=\det^{-1}\). Hence

\[
\operatorname{Sym}^n\mathbb C^n\otimes\det^{-1}
 \quad\hbox{has }U(n)\hbox{ highest weight }(n-1,-1,\ldots,-1)
 \quad\hbox{and boson occupation }n.
\tag{25}
\]

The determinant factor cancels the relative central \(U(1)\) charge. Both species occur in the actual deleted one-row boundary: it has nine fundamental and antifundamental bosonic species and eight of each fermionic species. A deleted diagonal fermion, which is neutral under this corner \(U(n)\), can flip the total parity if needed. The first highest-weight entry is the only positive outlier, and all negative entries equal \(-1\), so the representation obeys the actual clipped-shape restriction as well. This establishes representation support and degree \(O(n)\); it gives no lower bound on its probability in the actual thermal state.

The odd subsequence is enough to exclude a uniform estimate over all ranks. The conclusion is a uniform obstruction for pointwise covariant carrier isometries: source moment bounds of order \(n^2\), degree \(O(n)\), complete Gauss equivariance, and logarithmic carrier dimension \(O(n)\) do not force their physical transfer cost to be \(o(n^2)\). It does not exclude a bound for the actual joint corner mixture, a construction using that state's conditional charge distribution, a nonlocal state-dependent map, or cancellation with another term in the complete defect. No charged heat comparison, planar limit, low-temperature exponent, or prescribed coefficient is proved or disproved here.
