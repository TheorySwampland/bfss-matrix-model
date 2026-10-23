# Gaussian horizontal contact

Gaussian smoothing gives a global soft horizontal-contact bound without counting active faces or differentiating a nearest selector. The estimate uses the Gaussian operator norm of a quadratic commutator form, rather than its full Hilbert–Schmidt norm. Increasing the smoothing width together with the soft inertia scale makes the distance and smoothing remainders mass integrable under the existing actual Gibbs bounds.

The soft inertia trace remains explicit. The proof does not estimate the complementary angular or potential current. The [entry](../ENTRY.md) was read in full; the [active variance budget](moreau-active-face.md) and [soft-filter comparison](regular-branch-horizontal-contact.md) supply two algebraic inputs.

## Field and target

Let \(S\) be any nonempty closed set of commuting traceless Hermitian tuples. Let \(B=B_\lambda\) be the normalized Moreau field for

\[
\Phi_S(Z)=\sup_{D\in S}\left\{Z\cdot D-\frac12|D|^2\right\},
\qquad B_\lambda=(1+\lambda)\nabla(\Phi_S)_\lambda,
\qquad L=\frac{1+\lambda}{\lambda}.
\tag{1}
\]

Its natural target is \(\mathcal S=(1+\lambda)S\). The field is globally \(L\)-Lipschitz, with \(0\le DB\le LI\) almost everywhere, and

\[
B(C)=C\qquad(C\in\mathcal S).
\tag{2}
\]

Indeed, for \(C=(1+\lambda)D\) with \(D\in S\), the proximal point is \(Z=D\), since \(D\in\partial\Phi_S(D)\) and \(C-D=\lambda D\). This verifies (2) without assuming conicity. The original commuting cone is the special case \(\mathcal S=\mathcal M\).

Fix \(X\), and choose any nearest \(C\in\mathcal S\). Write

\[
r=X-C,\qquad d_X=|r|=\operatorname{dist}(X,\mathcal S),
\qquad e_{\mathcal S}(X)=\frac{d_X^2}{2N}.
\tag{3}
\]

The choice of \(C\) is held fixed throughout the Gaussian calculation. It is never differentiated.

Let \(G\) be a standard Gaussian in the real tuple space of dimension \(D_N=9(N^2-1)\), and set

\[
Y=X+\nu G,\qquad
\nu^2=\frac{a_0}{2N},\qquad
\overline B(X)=\mathbb E B(Y),\qquad
\overline H(X)=D\overline B(X)=\mathbb E DB(Y),
\quad a_0>0.
\tag{4}
\]

For every \(Y\), take any active convex representation of the Moreau subgradient, and scale its active nearest points by \(1+\lambda\). Denote the resulting commuting tuples by \(D'\), with barycenter \(B(Y)\). The active variance budget and (2) imply

\[
\begin{aligned}
\mathbb E_{\rm act}|D'-C|^2
&=|B(Y)-C|^2
+(1+\lambda)^2\operatorname{Var}_{\rm act}(D)\\
&\le\bigl(L^2+1+\lambda\bigr)|Y-C|^2.
\end{aligned}
\tag{5}
\]

Here \(\operatorname{Var}_{\rm act}(D)\le\operatorname{dist}(Y,\mathcal S)^2/(1+\lambda)\), and \(\operatorname{dist}(Y,\mathcal S)\le|Y-C|\). Equation (5) is a pointwise statement for every active representation; no globally measurable choice of that representation is needed below.

## Strong normal projection

For a commuting tuple \(C\), use

\[
A_Ch=(-i[C_I,h])_I,\qquad
\mathcal I_C=A_C^*A_C,\qquad
(\ell_CU)_{IJ}=-i([C_I,U_J]+[U_I,C_J]),\ I<J.
\tag{6}
\]

Choose a simultaneous eigenbasis for \(C\). For each real color root, let \(\mu=|c_i-c_j|^2\) be its joint gap squared. The map \(\ell_C^*\ell_C\) is zero on the one-dimensional gauge tangent of that root and equals \(\mu I\) on its eight-dimensional perpendicular tuple space. Zero-gap and Cartan directions are included in the kernel.

Let \(P_{\rm n}\) be the orthogonal projection onto these normal root spaces with \(\mu\ge a\), for any \(a>0\). Define

\[
\Lambda_G
=\ell_C(\ell_C^*\ell_C)^\dagger P_{\rm n}G.
\tag{7}
\]

The inverse is only taken on the displayed strong subspace. Therefore

\[
\ell_C^*\Lambda_G=P_{\rm n}G,
\qquad
\operatorname{Cov}(\Lambda_G)\le\frac1a I
\quad\text{on the real two-form tuple space}.
\tag{8}
\]

For every commuting \(D'\), set \(\Delta=D'-C\). The exact quadratic commutator identity is

\[
\ell_C\Delta=-\mathcal B(\Delta),
\qquad
\mathcal B(U)_{IJ}=-i[U_I,U_J].
\tag{9}
\]

Thus

\[
\langle P_{\rm n}G,\Delta\rangle
=-\langle\Lambda_G,\mathcal B(\Delta)\rangle.
\tag{10}
\]

This is valid for every commuting chord, regardless of its length or of the number of active nearest points.

## Gaussian quadratic form

For a real Hermitian two-form tuple \(\Lambda\), define the self-adjoint operator \(K_\Lambda\) on the tuple space by

\[
\frac12\langle U,K_\Lambda U\rangle
=\langle\Lambda,\mathcal B(U)\rangle.
\tag{11}
\]

Commutator trace estimates give

\[
\|K_\Lambda\|\le2\sum_{I<J}\|\Lambda_{IJ}\|_{\rm op}.
\tag{12}
\]

For example, \(|\operatorname{Tr}(\Lambda[U,V])|\le2\|\Lambda\|_{\rm op}|U||V|\), and \(2|U||V|\le|U|^2+|V|^2\), prove this bound on quadratic forms.

Each matrix \((\Lambda_G)_{IJ}\) is a centered Gaussian Hermitian matrix whose real coefficient covariance is bounded by \(a^{-1}I\), by (8). This implies

\[
\mathbb E\| (\Lambda_G)_{IJ}\|_{\rm op}^2
\le C\frac Na.
\tag{13}
\]

A direct proof avoids any independence assumption on its entries. For each unit vector \(v\in\mathbb C^N\), the variance of \(v^*\Lambda v\) is at most \(a^{-1}\), because the traceless part of \(vv^*\) has Hilbert–Schmidt norm at most one. A \(1/4\)-net of the complex unit sphere has at most \(9^{2N}\) points, and the operator norm is at most twice the maximum absolute quadratic form over that net. The union bound for scalar Gaussian tails, followed by integration of the tail, gives (13). Correlations among different two-form components do not affect this proof.

There are only thirty-six spatial pairs. Equations (12)–(13), together with Minkowski's inequality, therefore yield

\[
\boxed{
\bigl(\mathbb E\|K_{\Lambda_G}\|^2\bigr)^{1/2}
\le C\sqrt{\frac Na}.
}
\tag{14}
\]

This is an operator-norm bound. Replacing it by the Hilbert–Schmidt norm would introduce an unnecessary rank loss.

## Stein contact estimate

Gaussian integration by parts for the globally Lipschitz field gives

\[
\operatorname{Tr}(P_{\rm n}\overline H(X))
=\frac1\nu\mathbb E\langle P_{\rm n}G,B(Y)-C\rangle.
\tag{15}
\]

Write \(B(Y)-C\) as its active convex average, apply (10)–(11), and then use (5). Since \(\overline H\ge0\), this proves

\[
\begin{aligned}
0\le\operatorname{Tr}(P_{\rm n}\overline H(X))
&\le\frac{L^2+1+\lambda}{2\nu}
\mathbb E\!\left[\|K_{\Lambda_G}\|\,|r+\nu G|^2\right]\\
&\le C_\lambda\sqrt{\frac Na}
\left(\frac{d_X^2}{\nu}+\nu D_N\right).
\end{aligned}
\tag{16}
\]

The second line uses \(|r+\nu G|^2\le2d_X^2+2\nu^2|G|^2\), (14), and \(\mathbb E|G|^4=D_N(D_N+2)\). It requires no independence between \(\Lambda_G\) and \(G\).

In normalized variables, (4) and (16) become

\[
\boxed{
\frac{\operatorname{Tr}(P_{\rm n}\overline H(X))}{N^2}
\le C_\lambda\left[
\frac{e_{\mathcal S}(X)}{\sqrt{a a_0}}
+\sqrt{\frac{a_0}a}\right].
}
\tag{17}
\]

All active transitions are included in this estimate.

## Soft horizontal contact

Use the actual configuration filter and its color trace

\[
Q_a(X)=I-A_X(\mathcal I_X+a)^{-1}A_X^*,
\qquad
J_a(X)=\operatorname{Tr}_{\mathfrak{su}(N)}
\frac{a}{\mathcal I_X+a}.
\tag{18}
\]

At the commuting reference \(C\), \(Q_a(C)\) equals the identity on \(P_{\rm n}\). On its orthogonal complement, each weak color mode contributes at most nine, while \(a/(\mu+a)\ge1/2\) for \(\mu<a\); each strong gauge mode contributes exactly \(a/(\mu+a)\). Hence

\[
\operatorname{Tr}\!\left[Q_a(C)(I-P_{\rm n})\right]
\le18J_a(C).
\tag{19}
\]

Using \(0\le\overline H\le LI\), followed by the soft-filter comparison twice, gives

\[
\begin{aligned}
\operatorname{Tr}[Q_a(X)\overline H]
&\le2\operatorname{Tr}[Q_a(C)\overline H]
+\frac{LN}{a}d_X^2\\
&\le36LJ_a(C)+2\operatorname{Tr}(P_{\rm n}\overline H)
+\frac{LN}{a}d_X^2,\\
J_a(C)&\le2J_a(X)+\frac Na d_X^2.
\end{aligned}
\tag{20}
\]

These comparison estimates use \(\|A_X-A_C\|_{\rm HS}^2=2Nd_X^2\). Combining (17)–(20) proves the global result:

\[
\boxed{
\frac{\operatorname{Tr}[Q_a(X)\overline H(X)]}{N^2}
\le C_\lambda\left[
\frac{J_a(X)}{N^2}
+\frac{e_{\mathcal S}(X)}a
+\frac{e_{\mathcal S}(X)}{\sqrt{a a_0}}
+\sqrt{\frac{a_0}a}
\right].
}
\tag{21}
\]

The constants are independent of \(N\), \(X\), \(a\), \(a_0\), and the active-face dimension. The target set enters only through its distance. Degenerate joint eigenspaces of \(C\) are counted by \(J_a(C)\) in (19); no regular-nearest-point assumption was made.

## Actual Gibbs scaling

For the original commuting cone, the existing actual Gibbs estimate is

\[
\langle e_{\mathcal M}\rangle
\le C_I s^{-1+\varepsilon}\log(e/s)^{1-\varepsilon},
\qquad \varepsilon=\frac1{8748}.
\tag{22}
\]

Choose

\[
a=s^{-2\alpha},\qquad a_0=s^{-2\gamma},
\qquad
0<\gamma<\alpha<\frac12,
\qquad \alpha+\gamma>1-\varepsilon.
\tag{23}
\]

Then every term on the right of (21), apart from the explicitly retained soft inertia trace, has a positive power of \(s\) after taking the actual Gibbs expectation. In particular, the concrete choice

\[
\alpha=\frac12-\frac\varepsilon8,
\qquad
\gamma=\frac12-\frac\varepsilon4
\tag{24}
\]

gives

\[
\boxed{
\frac{\langle\operatorname{Tr}(Q_a\overline H)\rangle}{N^2}
\le C_I\left[
\frac{\langle J_a\rangle}{N^2}
+s^{\varepsilon/8}\log(e/s)
\right].
}
\tag{25}
\]

The second term is mass integrable after division by \(s\). The widening Gaussian remains an admissible source replacement: its extra Ward error divided by \(s\) is bounded by \(C_I\sqrt{a_0}\,s^{-1/2}\log(e/s)^{1/2}=C_I s^{-1+\varepsilon/4}\log(e/s)^{1/2}\), which is also integrable. Each Ward identity is applied at fixed \(s\), so no derivative of the mass-dependent smoothing field is introduced.

Equation (25) does not prove that \(\langle J_a\rangle/N^2\) is small. The [established crowding estimate](eigenvalue-crowding.md) gives only

\[
\frac{\langle J_a\rangle}{N^2}
\le\frac{N-1}{N^2}
+C_I\sqrt a\,s^{-1/4}\log(e/s)^{1/4}.
\tag{26}
\]

At the growing cutoff \(a=s^{-2\alpha}\) used here, its second term grows like \(s^{-\alpha-1/4}\); it is noninformative compared with \(J_a\le N^2-1\). The [radial exclusion estimate](radial-weighted-exclusion.md) controls a shrinking gap threshold such as \(w^{-3}\), and cannot be substituted at this growing absolute cutoff. A compatible actual estimate of the retained soft inertia trace is therefore still an essential premise for making the full contact small.

The retained term is also necessary in a pointwise statement of this type. For the original commuting cone at \(X=0\), \(Q_a(0)=I\), \(J_a(0)=N^2-1\), and homogeneity plus Gaussian Stein gives

\[
\operatorname{Tr}\overline H(0)
=\frac{2}{\nu^2}\mathbb E\Psi_\lambda(\nu G)
\ge\frac{D_N}{9}=N^2-1.
\tag{27}
\]

Here \(\Psi_\lambda\ge\Phi\ge|X|^2/18\): diagonalizing the largest of the nine component matrices proves the last inequality. This calibration concerns the coincident tuple itself, rather than its probability in an actual Gibbs state.

Nor does a scalar contact bound alone estimate the remaining spin, momentum, or potential correlation in the complete ordinary current. Those quantities retain their separate roles. What is now global is the contact reduction (21), including every Moreau transition and every Gaussian connection in the coefficient field.
