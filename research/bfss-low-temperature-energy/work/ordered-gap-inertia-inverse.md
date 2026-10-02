# Ordered-gap inertia inverse

A separated spectral interval in one spatial direction controls the joint two-block inertia inverse in operator norm, independently of every internal amplitude and of both block ranks. The bound holds at every matrix amplification. It also controls resolvents, negative fractional powers, the inertia semigroup, and the fast fermion Dirac gap. It does not bound the mixed normal projection needed for a physical heat comparison.

The complete [entry](../ENTRY.md) and [problem](../input/problem.md) were reread. The joint two-block inertia is the operator in the [normal quadratic comparison](block-normal-quadratic.md). The present argument uses the ordered spectral gap directly, rather than requiring each block to be close to a scalar center.

The complete twelve-equation source passed the [independent review](ordered-gap-inertia-inverse-review.md), including the rectangular amplification, functional calculus, added Dirac-gap corollary, sharpness, and physical limitations.

## Statement

Let \(A_I\in\operatorname{Herm}(p)\) and \(B_I\in\operatorname{Herm}(q)\), \(1\le I\le d_{\rm sp}\), with no amplitude bound. On rectangular matrices define

\[
D_I Z=A_IZ-ZB_I,\qquad
G=\sum_{I=1}^{d_{\rm sp}}D_I^2.
\tag{1}
\]

The rectangular matrix space has its usual operator norm and, separately, its Hilbert--Schmidt inner product. Assume that for some real \(a\) and \(r>0\),

\[
A_1\ge(a+r/2)I_p,\qquad
B_1\le(a-r/2)I_q.
\tag{2}
\]

For a linear map \(\Phi\) on rectangular matrices, write
\(\|\Phi\|_{\rm cb}=\sup_{k\ge1}\|\operatorname{id}_{M_k}\otimes\Phi\|_{{\rm op}\to{\rm op}}\).
The amplification acts on rectangular \(kp\times kq\) matrices after the standard tensor-factor identification. Then

\[
\boxed{
\|(G+zI)^{-1}\|_{\rm cb}
\le\frac1{r^2+\operatorname{Re}z}
\quad(\operatorname{Re}z\ge0),
\qquad
\|G^{-\alpha}\|_{\rm cb}\le r^{-2\alpha}
\quad(\alpha\ge0).
}
\tag{3}
\]

Here \(G^{-\alpha}\) is defined by the positive Hilbert--Schmidt self-adjoint functional calculus. In particular, the operator-norm inverse and inverse square root satisfy \(r^{-2}\) and \(r^{-1}\) bounds. The constants are sharp.

## Singular-vector estimate

Normalize \(\|Z\|_{\rm op}=1\). Choose unit right and left top singular vectors \(v,u\), so that

\[
Zv=u,\qquad Z^*u=v.
\tag{4}
\]

For arbitrary Hermitian \(A,B\), the corresponding squared difference obeys

\[
\begin{aligned}
\operatorname{Re}\langle u,(A^2Z-2AZB+ZB^2)v\rangle
&=\|Au\|^2+\|Bv\|^2
-2\operatorname{Re}\langle Au,ZBv\rangle\\
&\ge(\|Au\|-\|Bv\|)^2\ge0.
\end{aligned}
\tag{5}
\]

Thus every direction other than the ordered one contributes a nonnegative quantity at this same singular pair. No simultaneous diagonalization is used.

For the ordered direction, put
\(P=A_1-(a+r/2)I_p\ge0\) and
\(Q=(a-r/2)I_q-B_1\ge0\). Then
\(D_1Z=rZ+PZ+ZQ\), and

\[
\begin{aligned}
\operatorname{Re}\langle u,D_1^2Zv\rangle
={}&r^2
+2r\bigl(\langle u,Pu\rangle+\langle v,Qv\rangle\bigr)\\
&+\|Pu\|^2+\|Qv\|^2
+2\operatorname{Re}\langle Pu,ZQv\rangle\\
\ge{}&r^2.
\end{aligned}
\tag{6}
\]

The last three terms are nonnegative by Cauchy--Schwarz and \(\|Z\|_{\rm op}=1\); the two linear terms are nonnegative because \(P,Q\ge0\). Combining (5) and (6), and restoring the norm of a general nonzero \(Z\), gives

\[
\operatorname{Re}\langle u,(G+zI)Zv\rangle
\ge(r^2+\operatorname{Re}z)\|Z\|_{\rm op},
\qquad
\|(G+zI)Z\|_{\rm op}
\ge(r^2+\operatorname{Re}z)\|Z\|_{\rm op}.
\tag{7}
\]

At each finite rank the map is injective, hence invertible, proving the ordinary operator-norm resolvent bound. Replacing every \(A_I,B_I\) by its tensor product with \(I_k\) preserves (2) and every step of (4)--(7). The same bound therefore holds uniformly in \(k\), proving its completely bounded version. This statement does not assert positivity of the rectangular map.

## Functional calculus

Each \(D_I\) is Hilbert--Schmidt self-adjoint. Moreover, the eigenvalues of \(D_1\) are differences of eigenvalues of \(A_1,B_1\), so (2) gives \(D_1\ge rI\) in that Hilbert space. Consequently

\[
G\ge D_1^2\ge r^2I
\quad\hbox{as Hilbert--Schmidt self-adjoint operators}.
\tag{8}
\]

For \(0<\alpha<1\), the positive resolvent representation and (3) imply

\[
\begin{aligned}
G^{-\alpha}
&=\frac{\sin(\pi\alpha)}{\pi}
\int_0^\infty t^{-\alpha}(G+tI)^{-1}\,dt,\\
\|G^{-\alpha}\|_{\rm cb}
&\le\frac{\sin(\pi\alpha)}{\pi}
\int_0^\infty\frac{t^{-\alpha}}{r^2+t}\,dt
=r^{-2\alpha}.
\end{aligned}
\tag{9}
\]

The integrals converge in operator norm at every amplification, and the displayed scalar majorant is independent of the amplification. The cases \(\alpha=0,1\) follow directly. Products of the integer and fractional powers extend the conclusion to every \(\alpha\ge0\).

The resolvent estimate also gives a useful semigroup bound. At every amplification,

\[
\|(I+tG/j)^{-j}\|_{{\rm op}\to{\rm op}}
\le(1+tr^2/j)^{-j}.
\]

The finite-dimensional exponential limit yields

\[
\boxed{\|e^{-tG}\|_{\rm cb}\le e^{-tr^2}\qquad(t\ge0).}
\tag{10}
\]

Sharpness in (3) and (10) already occurs for
\(A_1=(a+r/2)I_p\), \(B_1=(a-r/2)I_q\), and
\(A_I=B_I=0\) for \(I>1\): then \(G=r^2I\).

## Fast Dirac gap

Let the Hermitian Clifford matrices obey
\(\{\Gamma^I,\Gamma^J\}=2\delta_{IJ}I\).
On spinors valued in the rectangular Hilbert--Schmidt space, put
\(\mathscr D=\sum_I\Gamma^I\otimes D_I\).
The operator \(\mathscr D\) is self-adjoint, while (2) gives \(D_1\ge rI\).
The anticommutator identity therefore yields

\[
\begin{aligned}
\{\Gamma^1\otimes I,\mathscr D\}
&=2I\otimes D_1,\\
r\|\psi\|^2
&\le\operatorname{Re}
\langle(\Gamma^1\otimes I)\psi,\mathscr D\psi\rangle
\le\|\psi\|\,\|\mathscr D\psi\|,\\
&\boxed{|\mathscr D|\ge rI.}
\end{aligned}
\tag{11}
\]

Here the norm is the spinor Hilbert--Schmidt norm and
\(\Gamma^1\otimes I\) is unitary. Thus the fast fermion gap follows directly from the ordered projected gap, without bounding any internal commutator or upper frequency. In particular, bounding the Clifford curvature in \(\mathscr D^2\) is unnecessary for this conclusion. Reversing the spectral ordering gives the same proof with \(-\Gamma^1\).

## Physical scope

The same theorem applies when (2) holds for a unit spatial projection
\(A_e=\sum_Ie_IA_I\), \(B_e=\sum_Ie_IB_I\). An orthogonal rotation of spatial indices leaves \(\sum_ID_I^2\) unchanged. Thus broad internal blocks with separated projected spectra satisfy the conclusion, even if their diameters are arbitrarily large compared with \(r\).

The theorem supplies an amplitude-independent inverse for the actual joint cross-block inertia. It does not establish a rank-uniform operator-norm bound for any of the mixed operators

\[
DG^{-1}D^*,\qquad
G^{-1/2}D^*,\qquad
D^*(1\otimes G)^{-1/2},
\tag{12}
\]

where \(D\) is the column with entries \(D_I\). The norms at issue here are operator norms on matrices and their spatial tuples, not Schatten-\(4\) norms. In particular, the complete normal projection \(I-DG^{-1}D^*\), its moving derivatives, and the physical inverse metric remain additional problems. The Dirac gap (11) does not establish normal-tube injectivity, a recursive heat comparison, or a global thermal bound.
