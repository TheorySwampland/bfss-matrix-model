# Rank-free Hardy estimate on a weak spectral sphere

## Statement

Let \(N\ge2\), \(d=N^2-1\), and retain the original nine traceless Hermitian matrices, trace-orthonormal real coordinates, and physical kinetic form. Fix \(h>0\) and an integer \(1\le k<d\). Set

\[
\begin{gathered}
\mathcal I_X=\sum_{J=1}^9\operatorname{ad}_{X_J}^2,\qquad
0\le\lambda_1\le\cdots\le\lambda_d,\\
\mathcal U_{k,h}=\{X:\lambda_k<h/16,\ \lambda_{k+1}>h\},\qquad
T[f]=\frac1{2N}\int\|\nabla_Xf\|^2\,dX .
\end{gathered}
\tag{1}
\]

On this open set let \(P\) be the smooth spectral projection onto the lowest \(k\)-dimensional real eigenspace \(S_X\), and put \(Q=1-P\). In a local orthonormal frame \(V:\mathbb R^k\to S_X\), define

\[
\begin{gathered}
H=V^*\mathcal I_XV,\qquad
S=\mathcal I_X|_Q,\qquad
Z_\alpha=Q\partial_\alpha V,\\
C=\sum_\alpha Z_\alpha^*Z_\alpha,\qquad
D=\sum_\alpha Z_\alpha^*S Z_\alpha .
\end{gathered}
\tag{2}
\]

The sums run over all \(9d\) original coordinates. The new operator estimate is

\[
\boxed{\displaystyle
0\le D\le4N I_k,\qquad
0\le C\le\frac{4N}{h}I_k .
}
\tag{3}
\]

There is no factor \(k\) in (3). Its proof retains the mixed adjoint term for every vector in the low cluster, including vectors which are not inertia eigenvectors.

Equip the unit-sphere bundle of \(S_X\) with its induced metric connection and normalized fiber measure \(d\nu_X(v)\). For \(k=1\), this is the normalized counting measure on the two-point sphere. Define the nonnegative extended function

\[
E(X,v)=\langle v,\mathcal I_Xv\rangle,\qquad
\mathcal A_0(X)=\int\frac{d\nu_X(v)}{E(X,v)} .
\tag{4}
\]

For every \(f\in H_0^1(\mathcal U_{k,h})\), with arbitrary finite-dimensional Hilbert-space coefficients, the resulting ordinary Dirichlet Hardy inequality is

\[
\boxed{\displaystyle
T[f]\ge\frac{25N}{4}\int\mathcal A_0(X)\|f(X)\|^2\,dX
\ge\frac{25N}{4}\int\frac{\|f(X)\|^2}{\lambda_k(X)}\,dX .
}
\tag{5}
\]

The singular integrals are defined as monotone regularized limits. No zero eigenvalue or internal eigenvalue crossing is removed from the domain. The sphere is an auxiliary space for proving a form inequality; no sphere Hamiltonian or extra physical state multiplicity is introduced.

A refinement below amplifies the inverse-inertia coefficient by \(K\) where the weak sphere contains a vector of operator norm below \(2/\sqrt K\). A compact angular cutoff first gives an explicit cap-volume remainder. A positive exponential angular weight then improves that remainder to \(20s_{k,K}^2K/h\), with \(s_{k,K}\le2k\log(2K)\), in (37). The resulting dimension dependence is polynomial. Whether its kinetic floor gives useful thermal suppression still depends on the joint scales of \(k,K,h\), and the weak eigenvalues; no uniform suppression claim is made here.

## General adjoint identity

All adjoint operators in this section act on the complex Hilbert–Schmidt space of traceless matrices. Let \(\operatorname{Tr}_{\rm ad}\) denote its operator trace. Fix an arbitrary Hermitian \(w\in S_X\), without imposing an eigenvector equation, and write

\[
A_J=\operatorname{ad}_{X_J},\qquad
A_w=\operatorname{ad}_w,\qquad
u=\mathcal I_Xw,\qquad
A_u=\operatorname{ad}_u,\qquad
\Gamma_J=[A_J,A_w].
\tag{6}
\]

The operators \(A_J,A_w,A_u\) are self-adjoint, whereas \(\Gamma_J^*=-\Gamma_J\). Matrix-unit completeness and the adjoint bracket identity give

\[
\begin{gathered}
\operatorname{Tr}_{\rm ad}A_w^2=2N\|w\|_{\rm HS}^2,\qquad
\sum_J\|\Gamma_J\|_{\rm HS(ad)}^2
=2N\langle w,\mathcal I_Xw\rangle,\\
\sum_J[A_J,[A_J,A_w]]=A_u .
\end{gathered}
\tag{7}
\]

Apply the commutator product rule to \(A_w^2\). Expanding its double commutator yields the exact identity

\[
\boxed{\displaystyle
\sum_J A_JA_w^2A_J
=\frac12\{\mathcal I_X,A_w^2\}
-\frac12\{A_w,A_u\}
+\sum_J\Gamma_J^*\Gamma_J .
}
\tag{8}
\]

When \(w\) is an inertia eigenvector, the middle term reduces to the scalar eigenvalue term in the [earlier adjoint identity](global-inertia-hardy27.md#adjoint-identity). For a general low vector it must retain \(A_u\). It is neither dropped as negative nor replaced by a multiple of \(A_w^2\).

For a trace-orthonormal Hermitian coordinate direction \(a\) in the \(J\)-th matrix, differentiation gives

\[
(\partial_{J,a}\mathcal I_X)w
=-(A_JA_w+\Gamma_J)a .
\tag{9}
\]

The Hermitian coordinate basis is also a complex orthonormal basis of the complexified traceless space. Consequently its coordinate sum is exactly the complex adjoint Hilbert–Schmidt norm, without an extra real-dimension factor.

## Arbitrary-vector contraction

For this subsection the spectral assumptions may be relaxed to
\(\lambda_k\le\eta h\), \(\lambda_{k+1}\ge h\), with \(0\le\eta<1\). Define the operator on the full adjoint space

\[
R=Q S^{-1}Q,\qquad
0\le R\le h^{-1}Q,\qquad
R\mathcal I_X=\mathcal I_XR=Q,\qquad
\|u\|_{\rm HS}\le\eta h\|w\|_{\rm HS}.
\tag{10}
\]

The anticommutator trace in (8) is estimated in absolute value. Hilbert–Schmidt Cauchy–Schwarz gives

\[
\begin{aligned}
\left|\frac12\operatorname{Tr}_{\rm ad}R\{A_w,A_u\}\right|
&=\left|\operatorname{Re}\operatorname{Tr}_{\rm ad}R A_wA_u\right|\\
&\le\|A_wR^{1/2}\|_{\rm HS(ad)}
       \|A_uR^{1/2}\|_{\rm HS(ad)}\\
&\le\frac{2N}{h}\|w\|_{\rm HS}\|u\|_{\rm HS}
\le2N\eta\|w\|_{\rm HS}^2 .
\end{aligned}
\tag{11}
\]

No commutation between \(R\) and \(A_w\) or \(A_u\) is used. The other two traces in (8) obey

\[
\begin{gathered}
\operatorname{Tr}_{\rm ad}
R\,\frac12\{\mathcal I_X,A_w^2\}
=\operatorname{Tr}_{\rm ad}Q A_w^2
\le2N\|w\|_{\rm HS}^2,\\
\operatorname{Tr}_{\rm ad}R\sum_J\Gamma_J^*\Gamma_J
\le\frac{2N}{h}\langle w,\mathcal I_Xw\rangle
\le2N\eta\|w\|_{\rm HS}^2 .
\end{gathered}
\tag{12}
\]

Tracing (8), and using \(\Gamma_J\Gamma_J^*=\Gamma_J^*\Gamma_J\), therefore gives

\[
\begin{gathered}
\sum_J\|R^{1/2}A_JA_w\|_{\rm HS(ad)}^2
\le2N(1+2\eta)\|w\|_{\rm HS}^2,\\
\sum_J\|R^{1/2}\Gamma_J\|_{\rm HS(ad)}^2
\le2N\eta\|w\|_{\rm HS}^2 .
\end{gathered}
\tag{13}
\]

Apply the triangle inequality in the direct sum of these nine Hilbert–Schmidt spaces, before squaring. Equations (9) and (13) prove the simultaneous operator bound

\[
\begin{gathered}
\sum_\alpha
\|S^{-1/2}Q(\partial_\alpha\mathcal I_X)w\|^2
\le b(\eta)N\|w\|_{\rm HS}^2,\\
b(\eta)=2\bigl(\sqrt{1+2\eta}+\sqrt\eta\bigr)^2 .
\end{gathered}
\tag{14}
\]

This holds for every low vector at once. It is an operator-norm bound for a single stacked coordinate map, rather than a collection of diagonal bounds followed by a trace.

## Weighted Sylvester series

Set \(B_\alpha=Q(\partial_\alpha\mathcal I_X)V\). Differentiating \(\mathcal I_XV=VH\), then projecting onto \(Q\), gives

\[
S Z_\alpha-Z_\alpha H=-B_\alpha,\qquad
Z_\alpha=-\sum_{r=0}^\infty S^{-r-1}B_\alpha H^r .
\tag{15}
\]

The series is the inverse of this separated Sylvester map. To control the entire coordinate column, put
\(\mathcal Wv=(S^{-1/2}B_\alpha v)_\alpha\), and let
\(\mathcal S^{-r}\) act as \(S^{-r}\) on every output summand. Then

\[
\begin{gathered}
\widetilde{\mathcal Z}v=(S^{1/2}Z_\alpha v)_\alpha
=-\sum_{r=0}^\infty\mathcal S^{-r}\mathcal W H^r v,\\
\|\mathcal W\|^2\le b(\eta)N,\qquad
\|\mathcal S^{-r}\mathcal W H^r\|
\le\eta^r\|\mathcal W\|,\\
D=\widetilde{\mathcal Z}^*\widetilde{\mathcal Z}
\le\frac{b(\eta)}{(1-\eta)^2}N I_k .
\end{gathered}
\tag{16}
\]

The geometric estimate proves convergence in operator norm and permits the triangle inequality for the entire stack. It introduces no factor from the number of input or output summands.

Both factors in \(b(\eta)/(1-\eta)^2\) increase with \(\eta\). At the gap ratio used in (1),

\[
\frac{b(\eta)}{(1-\eta)^2}
\le\frac{32(19+6\sqrt2)}{225}
<\frac{896}{225}<4,\qquad
D\ge hC .
\tag{17}
\]

Here \(\sqrt2<3/2\) gives the first strict numerical comparison. Equations (16)–(17) prove (3), uniformly in \(k\).

## Sphere connection and logarithm

Let \(\nabla^h\) denote horizontal differentiation on the unit-sphere bundle and covariant differentiation of the endomorphism \(H\). The [weak-plane identity](two-weak-charge-heat33.md#weak-plane-connection) extends verbatim to every cluster dimension:

\[
\begin{aligned}
\nabla_\alpha H&=V^*(\partial_\alpha\mathcal I_X)V,\\
\Delta^hH
&=V^*(\Delta_X\mathcal I_X)V
+\sum_\alpha
\left[Z_\alpha^*(\partial_\alpha\mathcal I_X)V
+V^*(\partial_\alpha\mathcal I_X)Z_\alpha\right]\\
&=36N I_k+\{C,H\}-2D
\ge\frac{55}{2}N I_k .
\end{aligned}
\tag{18}
\]

For completeness, the second line differentiates the first identity covariantly; the off-plane terms are precisely the displayed \(Z_\alpha\) terms. Substituting \(Q(\partial_\alpha\mathcal I_X)V=Z_\alpha H-SZ_\alpha\) proves the third line. The ambient identity \(\Delta_X\mathcal I_X=36N I_{\rm ad}\) has the original nine-coordinate factor. Finally,
\(\{C,H\}\ge-2\|C\|\|H\|I_k\ge-(N/2)I_k\).
Thus the final lower bound is \(36N-8N-N/2\); positivity of the anticommutator is not assumed.

Along horizontal motion, the ambient derivative of a unit vector is \(Z_\alpha v\), orthogonal to the low cluster. The first derivative of its energy therefore contains only the derivative of \(\mathcal I_X\). The commutator derivative gives

\[
\begin{gathered}
0\le E\le\lambda_k,\qquad
\Delta^hE\ge\frac{55}{2}N,\\
|\nabla^hE|^2\le16\|v\|_{\rm op}^2E,\qquad
|\nabla^hE|^2\le8E,\\
F_\delta=\log(E+\delta),\qquad
\Delta^hF_\delta\ge\frac{20N}{E+\delta},\qquad
|\nabla^hF_\delta|^2\le\frac8{E+\delta}
\quad(\delta>0).
\end{gathered}
\tag{19}
\]

The second gradient estimate follows from
\(\|\operatorname{ad}_v\|^2\le2\|v\|_{\rm HS}^2=2\).
The logarithmic lower bound uses
\(55N/2-8\ge20N\), valid for every \(N\ge2\).

In a local orthonormal frame let \(\Omega_\alpha=V^*\partial_\alpha V\), a skew-symmetric matrix. The horizontal vector field on the sphere is
\(D_\alpha=\partial_\alpha-(\Omega_\alpha v)\cdot\nabla_v\).
Its vertical part generates a rotation, hence has zero divergence for normalized sphere measure. Its base part also has zero divergence for the original Euclidean measure. Thus \(D_\alpha^*=-D_\alpha\) for \(dX\,d\nu_X\). All \(O(k)\) frame changes preserve this measure, including orientation reversal. For \(k=1\), the statement reduces to the base derivative on each of two local sheets.

For a smooth positive scalar \(\phi\) and a compactly supported coefficient-valued bundle test \(g\), integration by parts yields

\[
\int|\nabla^h g|^2
=\int\phi^2\left|\nabla^h(g/\phi)\right|^2
+\int\left(-\frac{\Delta^h\phi}{\phi}\right)\|g\|^2 .
\tag{20}
\]

This identity neither adds a vertical kinetic term nor commutes horizontal derivatives. Connection curvature therefore creates no omitted commutator term. Local identities glue over the sphere bundle.

## Ordinary Hardy form

Choose \(\phi_\delta=(E+\delta)^{-5N/4}\). Equation (19) gives

\[
-\frac{\Delta^h\phi_\delta}{\phi_\delta}
\ge\frac{25N^2}{2(E+\delta)} .
\tag{21}
\]

Lift a compactly supported base test by \(g(X,v)=f(X)\). The fiber measure has total one, so this lift preserves the norm and has exactly the original base gradient energy. Applying (20), dividing by \(2N\), and then using \(E\le\lambda_k\), gives

\[
T[f]\ge\frac{25N}{4}
\int\|f(X)\|^2\int\frac{d\nu_X(v)}{E(X,v)+\delta}\,dX
\ge\frac{25N}{4}
\int\frac{\|f(X)\|^2}{\lambda_k(X)+\delta}\,dX .
\tag{22}
\]

Monotone convergence and the ordinary Dirichlet extension described below prove (5).

## Operator-norm cutoff

Fix \(K\ge1\), and define

\[
\begin{gathered}
\mu(X)=\min_{\substack{v\in S_X\\\|v\|_{\rm HS}=1}}\|v\|_{\rm op},
\qquad
\mathcal D_{k,h,K}=\{X\in\mathcal U_{k,h}:\mu(X)<2/\sqrt K\},\\
a_1=1,\qquad
a_k=\frac{|S^{k-2}|}{|S^{k-1}|(k-1)2^{k-2}}
\quad(k\ge2).
\end{gathered}
\tag{23}
\]

Here \(|S^j|\) is the ordinary surface area of the unit \(j\)-sphere. In particular \(a_2=1/\pi\). Choose a scalar Lipschitz cutoff \(\zeta\) equal to one on \([0,3]\), zero on \([4,\infty)\), with \(0\le\zeta\le1\) and \(|\zeta'|\le2\). On the unit-sphere bundle above \(\mathcal D_{k,h,K}\), set

\[
\chi(X,v)=\zeta(\sqrt K\|v\|_{\rm op}),\qquad
A(X)=\int\chi^2\,d\nu_X,\qquad
w(X,v)=\frac{\chi(X,v)}{\sqrt{A(X)}},\qquad
A(X)\ge a_kK^{-(k-1)/2}.
\tag{24}
\]

To prove the last estimate for \(k\ge2\), take any minimizing vector at the fixed base point. On its spherical cap of angular radius \(r=K^{-1/2}\le1\), the ambient Hilbert–Schmidt displacement is at most \(r\). The operator norm is one-Lipschitz in that distance, so \(\chi=1\) on this cap. Its normalized measure is
\[
\frac{|S^{k-2}|}{|S^{k-1}|}
\int_0^r\sin^{k-2}\theta\,d\theta
\ge a_kr^{k-1},
\]
using \(\sin\theta\ge\theta/2\) on \([0,1]\). No minimizing vector is differentiated. If \(k=1\), the two vectors have identical operator norm, so \(\chi=1\) on both and \(A=1\).

The ambient horizontal motion of a unit vector has squared coordinate row
\(\sum_\alpha\|Z_\alpha v\|_{\rm HS}^2=\langle v,Cv\rangle\).
Consequently,

\[
\begin{gathered}
|\nabla^h\chi|^2\le\frac{16NK}{h},\qquad
\int wD_\alpha w\,d\nu_X=0,\\
\int|\nabla^h w|^2\,d\nu_X
=\frac1A\int|\nabla^h\chi|^2\,d\nu_X
-\frac{|\nabla_X A|^2}{4A^2}
\le\frac{16N}{a_kh}K^{(k+1)/2}.
\end{gathered}
\tag{25}
\]

Parallel fiber measure justifies differentiation under the integral. The displayed negative Fisher term keeps the normalization exact, and prevents a second loss of \(A^{-1}\). For \(k=1\), the actual derivative of \(w=1\) vanishes, though the stated upper bound remains valid.

The minimum \(\mu\) is locally Lipschitz without selecting a differentiable minimizer. Parallel transport identifies the whole unit spheres along a base path. For a base velocity \(b\) and a transported unit vector,
\(\|\sum_\alpha b_\alpha Z_\alpha v\|_{\rm HS}^2\le|b|^2\langle v,Cv\rangle\).
Taking infima over the identified spheres in both directions proves

\[
|\nabla_X\mu|^2\le\|C\|\le\frac{4N}{h}
\quad\text{almost everywhere}.
\tag{26}
\]

In particular \(\mathcal D_{k,h,K}\) is open, and its scalar concentration cutoff has the needed weak-gradient regularity.

For any compact base test \(f\) in this open set, the lift \(wf\) is isometric. The middle identity in (25) cancels its cross term for arbitrary complex Hilbert-space coefficients, giving

\[
\frac1{2N}\int|\nabla^h(wf)|^2\,dX\,d\nu_X
\le T[f]+\frac8{a_kh}K^{(k+1)/2}\|f\|^2 .
\tag{27}
\]

On the support of this lift, \(\|v\|_{\rm op}\le4/\sqrt K\). Equation (19) therefore strengthens the logarithmic gradient estimate to
\(|\nabla^hF_\delta|^2\le256/[K(E+\delta)]\).
For \(\phi_\delta=(E+\delta)^{-5NK/128}\), the same horizontal ground-state calculation gives

\[
-\frac{\Delta^h\phi_\delta}{\phi_\delta}
\ge\frac{25N^2K}{64(E+\delta)}
\quad\text{on the support of }wf .
\tag{28}
\]

Combining (20), (27), and (28), and then letting \(\delta\downarrow0\), proves

\[
\boxed{\displaystyle
\frac{25NK}{128}
\int_{\mathcal D_{k,h,K}}
\frac{\|f(X)\|^2}{\lambda_k(X)}\,dX
\le T[f]+\frac8{a_kh}K^{(k+1)/2}\|f\|^2
\qquad
\bigl(f\in H_0^1(\mathcal D_{k,h,K})\bigr).
}
\tag{29}
\]

More precisely, the same bound holds with the reciprocal \(\lambda_k^{-1}\) replaced by \(\int w(X,v)^2/E(X,v)\,d\nu_X(v)\), defined by monotone regularization. The weaker form displayed in (29) uses \(E\le\lambda_k\) and \(\int w^2\,d\nu_X=1\).

If the source is further restricted to the ordinary open Dirichlet region
\(\mathcal D_{k,h,K,\varepsilon}=\mathcal D_{k,h,K}\cap\{\lambda_k<2\varepsilon\}\), where \(\varepsilon>0\), this yields the explicit kinetic floor

\[
\boxed{\displaystyle
T[f]\ge
\left[
\frac{25NK}{256\varepsilon}
-\frac8{a_kh}K^{(k+1)/2}
\right]\|f\|^2
\qquad
\bigl(f\in H_0^1(\mathcal D_{k,h,K,\varepsilon})\bigr).
}
\tag{30}
\]

This compact-cutoff floor may be negative for some parameters; no positivity is asserted without comparing its two terms. At fixed \(k,h\), its normalization remainder is negligible compared with the positive term when
\(\varepsilon K^{(k-1)/2}/N\to0\). For growing \(k\), both the power of \(K\) and the coefficient \(a_k^{-1}\) belong to this particular comparison. The positive angular weight below avoids this cap-volume factor in its final remainder.

## Soft angular weight

Write \(G(X,v)=\|v\|_{\rm op}^2\). It is locally Lipschitz on the sphere bundle, and the Hilbert–Schmidt normalization gives a strictly positive lower bound. Equations (3) and (19) imply

\[
\begin{gathered}
\frac1N\le G\le1,\qquad
|\nabla^hG|^2\le\frac{16NG}{h},\qquad
|\nabla^hE|^2\le16GE,\\
Y_\delta=\frac{N}{2G}\nabla^h\log(E+\delta)
\qquad(\delta>0).
\end{gathered}
\tag{31}
\]

The horizontal vector field \(Y_\delta\) is locally Lipschitz. Its weak divergence only differentiates \(G\) once. With \(\operatorname{div}^hY=\sum_\alpha D_\alpha Y_\alpha\), the product rule and Cauchy–Schwarz give

\[
\begin{aligned}
\operatorname{div}^hY_\delta-|Y_\delta|^2
&\ge
\frac{N^2}{2G(E+\delta)}
\left[
\frac{55}{2}
-\frac{16GE}{N(E+\delta)}
-16\sqrt{\frac{E}{Nh}}
-\frac{8E}{E+\delta}
\right]\\
&\ge
\frac{N^2}{2G(E+\delta)}
\left(\frac{23}{2}-2\sqrt2\right)
\ge\frac{4N^2}{G(E+\delta)} .
\end{aligned}
\tag{32}
\]

The three subtractions in the first line come respectively from the logarithmic Laplacian, differentiation of \(G^{-1}\), and the square of \(Y_\delta\). For the second line, \(G\le1\), \(N\ge2\), and \(E<h/16\) bound them by \(8\), \(2\sqrt2\), and \(8\). The bracket exceeds \(8\). No correlation between \(G\) and \(E\) is discarded.

For a compactly supported coefficient-valued bundle test \(g\), the same divergence-free horizontal fields give the exact square completion

\[
\int|\nabla^h g|^2
=\int|\nabla^h g+Y_\delta g|^2
+\int\bigl(\operatorname{div}^hY_\delta-|Y_\delta|^2\bigr)\|g\|^2
\ge4N^2\int\frac{\|g\|^2}{G(E+\delta)} .
\tag{33}
\]

The reciprocal operator norm in this everywhere-positive potential permits a weight supported on the full sphere. No angular cutoff support or second derivative of the operator norm is needed.

On \(\mathcal D_{k,h,K}\), retain the cap estimate (24) only to bound the normalization of a positive weight. Define constants and functions

\[
\begin{gathered}
b_{k,K}=a_kK^{-(k-1)/2},\qquad
s=s_{k,K}=\max\{1,\log(1/b_{k,K})\},\\
\mathcal Z_X(t)=\int e^{-tKG(X,v)}\,d\nu_X(v),\qquad
w_s(X,v)=\frac{e^{-sKG(X,v)/2}}{\sqrt{\mathcal Z_X(s)}},\\
\mathcal Z_X(0)=1,\qquad
\mathcal Z_X(s)\ge b_{k,K}e^{-9s}.
\end{gathered}
\tag{34}
\]

The last bound uses the cap on which \(G<9/K\). For \(k=1\), both sphere points satisfy \(G<4/K\), so it also holds with \(b_{1,K}=1\). The parameter \(s\) depends only on \(k,K\), and is constant under differentiation in \(X\).

Write \(\langle\cdot\rangle_s\) for normalized sphere averaging with density \(w_s^2\). The function \(\log\mathcal Z_X(t)\) is convex in \(t\). Its derivative at \(s>0\) is at least the secant slope from zero, so

\[
\begin{gathered}
\langle KG\rangle_s
=-\partial_s\log\mathcal Z_X(s)
\le-\frac{\log\mathcal Z_X(s)}{s}
\le9+\frac{\log(1/b_{k,K})}{s}\le10,\\
\left\langle\frac1G\right\rangle_s
\ge\frac1{\langle G\rangle_s}\ge\frac K{10}.
\end{gathered}
\tag{35}
\]

The last line is the convex reciprocal inequality. The first line controls the operator-norm moment under the chosen angular density, without an inverse-energy weight. It is used only after the factor \(1/(E+\delta)\) is bounded below by \(1/(\lambda_k+\delta)\).

Parallel sphere measure and exact normalization give

\[
\begin{aligned}
\int|\nabla^h w_s|^2\,d\nu_X
&=\frac{s^2K^2}{4}
\left(\langle|\nabla^hG|^2\rangle_s
-|\langle\nabla^hG\rangle_s|^2\right)\\
&\le\frac{4s^2K^2N}{h}\langle G\rangle_s
\le\frac{40s^2KN}{h},\\
\int w_sD_\alpha w_s\,d\nu_X&=0 .
\end{aligned}
\tag{36}
\]

In particular, there is no inverse cap-volume factor in this Fisher remainder. Apply (33) to \(g=w_sf\). Its kinetic energy is at most \(T[f]+20s^2K\|f\|^2/h\) after division by \(2N\), by (36). Its potential is at least
\(2N\langle G^{-1}\rangle_s/(\lambda_k+\delta)\ge NK/[5(\lambda_k+\delta)]\).
Monotone convergence and ordinary Dirichlet closure therefore prove the stronger refinement

\[
\boxed{\displaystyle
\frac{NK}{5}
\int_{\mathcal D_{k,h,K}}
\frac{\|f(X)\|^2}{\lambda_k(X)}\,dX
\le T[f]+\frac{20s_{k,K}^2K}{h}\|f\|^2
\qquad
\bigl(f\in H_0^1(\mathcal D_{k,h,K})\bigr).
}
\tag{37}
\]

On the further weak-eigenvalue region used in (30), this gives

\[
\boxed{\displaystyle
T[f]\ge
\left[\frac{NK}{10\varepsilon}
-\frac{20s_{k,K}^2K}{h}\right]\|f\|^2
\qquad
\bigl(f\in H_0^1(\mathcal D_{k,h,K,\varepsilon})\bigr).
}
\tag{38}
\]

The dimension dependence can be bounded explicitly. For \(k\ge2\), the normalized polar integration formula gives
\(|S^{k-2}|/|S^{k-1}|=1/\int_0^\pi\sin^{k-2}\theta\,d\theta\ge1/\pi\).
Thus \(a_k\ge[\pi(k-1)2^{k-2}]^{-1}\). Together with \(\pi(k-1)\le2^{k+2}\), this implies, also for \(k=1\),

\[
s_{k,K}\le2k\log(2K),\qquad
\frac{20s_{k,K}^2K}{h}
\le\frac{80k^2K}{h}\log^2(2K).
\tag{39}
\]

Hence the negative term in (38) is negligible compared with its positive term if
\(\varepsilon k^2\log^2(2K)/(Nh)\to0\).
This condition does not by itself assert a superextensive kinetic floor; for that purpose the positive scale \(NK/\varepsilon\) must also be compared with \(N^2\). The lemma supplies no geometry or heat comparison to accompany such a choice.

## Dirichlet extension and scope

On a compact base support inside the separated-cluster region, the sphere bundle is compact over that support and admits finitely many local trivializations. For each fixed \(\delta>0\), the auxiliary functions in (21) and (28) are smooth and positive, including where \(E=0\). The local skew-symmetric connection coefficients and the regularized functions are bounded on each compact chart. Hence the horizontal identity extends to compactly supported Lipschitz bundle functions by weak integration by parts or local \(H^1\) approximation and a partition of unity.

For the normalized cutoff lift, (24) bounds \(A\) below, and the operator norm is locally Lipschitz. Thus \(w\) is an admissible compact-support multiplier, with exactly the finite row (25). The pointwise potential estimate (28) is needed only on the support of \(wf\). For the soft lift, (34) gives a positive normalization and (36) controls its weak derivative. The lower bound \(G\ge1/N\) makes the vector field in (31) locally Lipschitz at every fixed \(\delta>0\), so (33) follows by weak integration by parts without smoothing away an operator-norm crossing. Both lifts are independent of \(\delta\), so monotone convergence applies to the nonnegative inverse-energy integrals. This passage keeps all zero-energy fibers and all low-cluster crossings.

Approximate an arbitrary ordinary Dirichlet form vector by compactly supported smooth base tests in the indicated open set. Their kinetic forms converge. The resulting nonnegative multiplication integrals pass by lower semicontinuity, or by an almost-everywhere convergent subsequence and Fatou's lemma. This proves (5), (29)–(30), and (37)–(38) on their full stated domains. It adds no boundary at \(\lambda_1=0\), at \(\lambda_k=0\), or at a low-cluster crossing. No boundary regularity of the open spectral or concentration region is assumed.

The proof is componentwise before imposing gauge symmetry. All base sets and scalar quantities are gauge invariant. Gauge averaging therefore gives the same approximation on the corresponding equivariant subspaces, including arbitrary external carrier factors and the complete physical fermion fiber. The original coefficient \(1/(2N)\) is retained throughout. These pure kinetic inequalities require no change of mass, interaction, or trace normalization.

The result extends the spectral connection mechanism to every separated low-cluster dimension. It does not extend the two-cut geometric classification from the two-dimensional case. Already a three-dimensional traceless kernel can come from a nonabelian \(M_2\) commutant; the abelian three-block rounding argument cannot simply be repeated. No charged-to-singlet heat comparison, actual Gibbs localization, unrestricted rank limit, mass-removal limit, or low-temperature coefficient follows from this lemma alone.

## Provenance

The complete entry and problem were reread for continuation 34. The author, root, and the same existing focused reviewer independently derived the generalized adjoint identity and weighted Sylvester estimate, then compared their calculations. The reviewer separately checked the sphere measure, both Hardy exponents, the cap normalizer, and the Fisher remainder before source assembly. Root supplied the reciprocal-operator-norm vector field and exponential angular weight; the author independently checked their divergence, normalization, and physical constants. The argument extends the exact identities in the linked complete earlier sources; it does not assume any new geometric classification. The fresh full-source verification passed and is recorded in the sole [rank-free-weak-plane-hardy-review34.md](rank-free-weak-plane-hardy-review34.md), including all 39 numbered displays, the unnumbered formulas, and the complete domain and scope arguments. The author and root also read and passed the complete source; the author read and passed the sole review. This records shared development followed by complete verification, without claiming blind independent discovery.
