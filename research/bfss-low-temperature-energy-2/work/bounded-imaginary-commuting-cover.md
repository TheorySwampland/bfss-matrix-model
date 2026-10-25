# Bounded imaginary commuting cover

Suppose a Hermitian tuple \(C\) is the real part of a commuting complex tuple \(C+iY\), where the Hermitian imaginary part has operator radius at most \(K\). Then \(C\) lies within normalized Hilbert–Schmidt distance \(3K\) of a commuting Hermitian tuple. This gives a gap-free invariant operator net with

\[
\boxed{
\log M\le
35n^2+9n^2\log\!\left(1+\frac{12K}{\epsilon}\right)
+9n\log\!\left(1+\frac{8D}{\epsilon}\right)
}
\tag{1}
\]

when \(\max_I\|C_I\|_{\rm op}\le D\). Every net center can be selected from the actual class under consideration.

The commuting complex realization requires both the curvature identity
\([C,C]_R=[Y,Y]_R\) and the mixed equation \(\mathcal L_CY=0\).
The curvature identity alone, including the identity obtained from a zero Mehler penalty, does not provide the mixed equation. Thus this is a conditional geometric statement, not a completed implication from small penalty.

The [entry](../ENTRY.md) was read in full, and the Markdown style skill was applied. The only covering input is the proven fixed-space estimate in [weak coordinate operator net](weak-coordinate-operator-net.md). The triangularization and the Hilbert–Schmidt approximation are proved below.

## Exact complex realization

Let \(C=(C_1,\ldots,C_9)\) and \(Y=(Y_1,\ldots,Y_9)\) be Hermitian \(n\times n\) tuples, and put

\[
Z_I=C_I+iY_I.
\tag{2}
\]

The real bracket \([A,B]_R=-i[A,B]\) extends complex bilinearly. Expansion gives

\[
[Z_I,Z_J]_R
=[C_I,C_J]_R-[Y_I,Y_J]_R
+i\left([C_I,Y_J]_R+[Y_I,C_J]_R\right).
\tag{3}
\]

Both two-forms in the real and imaginary positions are Hermitian. Hence the complex tuple commutes exactly if and only if

\[
\boxed{
[C_I,C_J]_R=[Y_I,Y_J]_R,
\qquad
[C_I,Y_J]_R+[Y_I,C_J]_R=0
\quad\text{for all }I,J.
}
\tag{4}
\]

Assume (4) and

\[
\max_I\|C_I\|_{\rm op}\le D,
\qquad
\max_I\|Y_I\|_{\rm op}\le K.
\tag{5}
\]

Tracelessness of \(C\) will be retained when imposed, but is not needed for the triangularization.

## Simultaneous unitary triangularization

A finite commuting family of complex matrices has a common eigenvector. One elementary proof starts with an eigenspace of the first nonscalar member; this space is invariant under every member because they commute. Restrict the remaining matrices to that eigenspace and repeat until a common eigenvector is obtained. If all restrictions are scalar, any nonzero vector in the current space works.

Choose a unit common eigenvector as the first vector of an orthonormal basis. Every matrix then has the form

\[
\begin{pmatrix}
\lambda_I&*\\
0&Z_I'
\end{pmatrix}.
\tag{6}
\]

The lower-right matrices \(Z_I'\) still commute: their products are the lower-right blocks of the original products. Induction on the dimension gives a unitary \(U\) such that

\[
T_I=U^\dagger Z_IU
\quad\text{is upper triangular for every }I.
\tag{7}
\]

Multiplying \(U\) by a scalar phase can make its determinant one without changing any conjugated matrix. Thus \(U\) may be chosen in \(SU(n)\).

Write

\[
\widehat C_I=U^\dagger C_IU=\frac{T_I+T_I^\dagger}{2},
\qquad
\widehat Y_I=U^\dagger Y_IU=\frac{T_I-T_I^\dagger}{2i}.
\tag{8}
\]

For \(a<b\),

\[
(\widehat C_I)_{ab}=\frac{(T_I)_{ab}}2,
\qquad
(\widehat Y_I)_{ab}=\frac{(T_I)_{ab}}{2i}.
\tag{9}
\]

Their off-diagonal Hilbert–Schmidt norms are therefore equal.

Let \(D_I^{\rm diag}\) be the diagonal part of \(\widehat C_I\), and define

\[
E_I=\widehat C_I-D_I^{\rm diag}.
\tag{10}
\]

The tuple \(D^{\rm diag}\) is commuting and Hermitian. Its entries are diagonal expectations of \(C_I\), so

\[
\|D_I^{\rm diag}\|_{\rm op}\le D.
\tag{11}
\]

If \(C_I\) is traceless, so is \(D_I^{\rm diag}\), and \(E_I\) is always traceless. Equation (9) gives

\[
\boxed{
|E|^2
=\sum_I\|\operatorname{offdiag}\widehat Y_I\|_{\rm HS}^2
\le|Y|^2
\le9nK^2.
}
\tag{12}
\]

Conjugating the diagonal tuple back proves

\[
\boxed{
\frac1{\sqrt n}
\operatorname{dist}_{\rm HS}
\bigl(C,\{\text{commuting Hermitian tuples}\}\bigr)
\le3K.
}
\tag{13}
\]

No spectral gap appears in the construction.

## Operator net with actual center

For completeness, the covering argument keeps the bounded-noise and large-diagonal parameters separate.

The fixed-space operator-net theorem states that, in any real coordinate subspace of Hermitian nine-tuples of dimension \(q\), its Hilbert–Schmidt ball of radius \(\sqrt n\,A\) has an operator net of mesh \(h\) with

\[
\log M_{\rm noise}\le35n^2+q\log(1+A/h).
\tag{14}
\]

Apply (14) to the fixed off-diagonal coordinate space containing \(E\), with
\(A=3K\) and \(h=\epsilon/4\).
Its dimension is \(9(n^2-n)\le9n^2\). Thus

\[
\log M_{\rm noise}
\le35n^2+9n^2\log\!\left(1+\frac{12K}{\epsilon}\right).
\tag{15}
\]

The diagonal tuples satisfying (11) form a radius-\(D\) ball in the maximum-coordinate norm on \(\mathbb R^{9n}\).
Volumetric packing at mesh \(\epsilon/4\) gives

\[
M_{\rm diag}\le
\left(1+\frac{8D}{\epsilon}\right)^{9n}.
\tag{16}
\]

For every original tuple \(C\) in the class, choose one witness \(Y\) and one triangularizer \(U\), then assign the pair \((D^{\rm diag},E)\) to a pair of net cells in (15)–(16). Store \(C\) together with its conjugated representative \(\widehat C\). For each nonempty pair of cells select one such pair and report its original tuple \(C\) as the net center.
Any two conjugated representatives assigned to the same cell pair are at operator distance at most

\[
2(\epsilon/4)+2(\epsilon/4)=\epsilon.
\tag{17}
\]

This bounds the quotient distance between their original tuple preimages. The reported original tuples therefore give an \(\epsilon\)-net of the quotient image under simultaneous \(SU(n)\) conjugation. Multiplying the two cell counts proves (1).
The centers retain every additional exact condition defining the original class, including conditions that are not gauge invariant, because the reported centers are the original tuple preimages. No condition is imposed on the auxiliary product-grid centers or on the conjugated representatives used only to compare distances.

## Actual reducing exceptional block

There is a useful extension under an additional reduction hypothesis.
Suppose a subspace \(W\subset\mathbb C^n\), of dimension \(r\), reduces every \(C_I\), and write \(s=n-r\). Assume the complement tuple \(Q C_IQ\), \(Q=I-P_W\), has a commuting complex realization

\[
Q C_IQ+iY_I^{Q},
\qquad
Y_I^{Q}=(Y_I^{Q})^\dagger,
\qquad
\|Y_I^{Q}\|_{\rm op}\le K.
\tag{18}
\]

No condition is imposed on the \(r\times r\) block \(P_WC_IP_W\), apart from its operator radius \(D\).
Triangularize only the complement. Every representative then has the form

\[
\widehat C_I=
A_I\oplus D_I^{Q}+E_I,
\tag{19}
\]

where \(A_I\) is Hermitian of size \(r\), \(D_I^Q\) is real diagonal of size \(s\), \(E_I\) is supported in the off-diagonal complement coordinates, and

\[
|E|\le3\sqrt s\,K\le3\sqrt n\,K.
\tag{20}
\]

The base tuples \(A\oplus D^Q\) belong to a fixed real normed space of dimension

\[
q_{\rm base}=9(r^2+s)
\tag{21}
\]

and have operator radius at most \(D\). The same volume argument as (16) bounds their mesh-\(\epsilon/4\) net by
\((1+8D/\epsilon)^{q_{\rm base}}\).
Together with the bounded-noise cover and actual-center selection, this proves

\[
\boxed{
\log M
\le
35n^2+9n^2\log\!\left(1+\frac{12K}{\epsilon}\right)
+9(r^2+n-r)\log\!\left(1+\frac{8D}{\epsilon}\right).
}
\tag{22}
\]

For fixed \(K,\epsilon\), this is bounded by
\(C n^2+C(nr+n)\log(\mathrm e+D)\), since \(r^2\le nr\).

If \(W\) is fixed, (22) covers modulo \(SU(W^\perp)\), which acts only on the complement. If \(W\) varies with the tuple, a full \(SU(n)\) conjugation first moves it to the fixed coordinate subspace, and the same count covers the full-gauge quotient.
When \(s=0\) or \(s=1\), the complement noise is zero and the corresponding step can simply be omitted.

The requirement that \(W\) reduce the actual matrices is strong. A common support bound for their commutators does not establish this requirement, and no such implication is used here.

## Missing mixed equation at zero penalty

The small-penalty construction gives a bounded tuple \(\delta\) and a remainder

\[
R=\mathcal L_BZ_{\rm low}+[\delta,\delta]_R.
\tag{23}
\]

Even in the special zero-penalty case, this does not automatically give (4).
Indeed, if

\[
\mathcal P_{\tau,L}(B)=0,
\qquad
\mathcal L_B(B/2+Y)=0,
\qquad
C=B+Y,
\tag{24}
\]

then expansion yields

\[
[C,C]_R=[Y,Y]_R,
\qquad
\mathcal L_CY=-[B,B]_R+2[Y,Y]_R.
\tag{25}
\]

There is no reason for the second expression to vanish.

For an explicit example, let \(n=2\), \(0<a\le L\), and use the Pauli matrices:

\[
B_1=2a\sigma_x,\qquad
B_2=2a\sigma_z,\qquad
B_I=0\ (I>2),\qquad
Y=-B/2,\qquad C=B/2.
\tag{26}
\]

The penalty is zero because \(B/2+Y=0\).
The tuples satisfy

\[
[C,C]_R=[Y,Y]_R\ne0,
\qquad
\boxed{\mathcal L_CY=-2[C,C]_R\ne0.}
\tag{27}
\]

Thus the displayed bounded realization \(C+iY=(1-i)C\) is not commuting.
This example demonstrates the missing implication for the given bounded witness. It does not rule out some different correction or realization.

The proved result is therefore conditional: an exact commuting complex realization with bounded imaginary part, or its reducing-block version, supplies the desired entropy scale without inverse gaps. Extracting such a realization from the current small-penalty remainder would require an additional argument controlling or eliminating the mixed curvature.
