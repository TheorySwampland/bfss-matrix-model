# Hermitian fractional escape repair

The scalar quadratic pair \(x^2,\ xy-z^2\) occurs exactly as the part of a Hermitian commutator outside a fixed rank-two source space. Its familiar fractional path has a bounded commutator residual and entries of size \(L^{1/2}\). Nevertheless, the full matrix pair lies at operator distance one from an exact common-support pair with a different source. A restriction to the original linear ansatz would incorrectly exclude this bounded repair.

The [entry](../ENTRY.md) was read in full, and the Markdown style skill was applied. This is a direct matrix calculation for the approximate-source entropy exploration. It does not establish a general repair theorem or an entropy obstruction.

## Matrix realization

Let \(W=\operatorname{span}(e_2,e_3)\subset\mathbb C^3\). For real \(x,y,z\), set
\[
X(x,y,z)=
\begin{pmatrix}
0&x&z\\
x&0&y\\
z&y&z
\end{pmatrix},
\qquad
Y(x,y,z)=
\begin{pmatrix}
0&0&z\\
0&x&y\\
z&y&0
\end{pmatrix}.
\tag{1}
\]
Both matrices are real symmetric and hence Hermitian. Direct multiplication gives the complete commutator
\[
\boxed{
[X,Y]=
\begin{pmatrix}
0&x^2&xy-z^2\\
-x^2&0&xz-xy-yz\\
-(xy-z^2)&-(xz-xy-yz)&0
\end{pmatrix}.}
\tag{2}
\]
Write \(K_{ab}=E_{ab}-E_{ba}\). The part supported on \(W\) and the remaining residual are therefore
\[
J=(xz-xy-yz)K_{23},
\qquad
R=x^2K_{12}+(xy-z^2)K_{13},
\qquad
[X,Y]=J+R.
\tag{3}
\]
Their Hilbert–Schmidt norms are
\[
\|J\|_{\rm HS}^2=2(xz-xy-yz)^2,
\qquad
\|R\|_{\rm HS}^2=2x^4+2(xy-z^2)^2.
\tag{4}
\]
Thus the two displayed scalar quadratics are exactly the independent entries outside the source support; no further residual entry has been omitted.

## Fractional path

For \(L\ge1\), choose
\[
x=1,\qquad y=L,\qquad z=\sqrt L.
\tag{5}
\]
Then
\[
R=K_{12},
\qquad
\|R\|_{\rm HS}=\sqrt2,
\qquad
\|R\|_{\rm op}=1,
\tag{6}
\]
while
\[
J=(\sqrt L-L-L^{3/2})K_{23},
\qquad
\|J\|_{\rm HS}
=\sqrt2\,|\sqrt L-L-L^{3/2}|.
\tag{7}
\]
The source amplitude is unrestricted and grows like \(L^{3/2}\), whereas the residual is constant.

The tuple has operator radius of order \(L\). Its \(23\) entries give the lower bound \(L\). Since a Hermitian matrix has operator norm at most its largest absolute row sum, (1) gives
\[
\begin{aligned}
\|X\|_{\rm op}&\le L+2\sqrt L,\\
\|Y\|_{\rm op}&\le L+\sqrt L.
\end{aligned}
\qquad
L\le\max(\|X\|_{\rm op},\|Y\|_{\rm op})\le3L.
\tag{8}
\]
The entry \(z=\sqrt L\) is therefore a genuine fractional power of this radius.

Inside the three-parameter ansatz (1), exact support on \(W\) would require
\[
x^2=0,\qquad xy-z^2=0,
\]
and hence \(x=z=0\). Every exact pair remaining in that ansatz differs from the pair (5) by at least \(\sqrt L\) in operator norm, because its \(13\) entry vanishes. This statement concerns only the restricted ansatz.

## Bounded correction in the full matrix space

Keep \(X\) unchanged and replace
\[
\widetilde Y=Y-xE_{22}.
\tag{9}
\]
The relevant elementary commutator is
\[
[X,E_{22}]=xK_{12}-yK_{23}.
\tag{10}
\]
Using (2) and (10) gives the complete corrected commutator
\[
\boxed{
[X,\widetilde Y]
=(xy-z^2)K_{13}+z(x-y)K_{23}.}
\tag{11}
\]
Along (5), the first term vanishes, so
\[
[X,\widetilde Y]
=\widetilde J
=\sqrt L(1-L)K_{23},
\qquad
\|\widetilde J\|_{\rm HS}
=\sqrt2\,\sqrt L\,|1-L|.
\tag{12}
\]
This is an exact common-support pair with the same \(W\), still of operator radius at most \(3L\). Its distance from the original pair is
\[
\boxed{
\max\{\|X-X\|_{\rm op},\|Y-\widetilde Y\|_{\rm op}\}=1.}
\tag{13}
\]
The source changes by
\[
\boxed{\widetilde J-J=L K_{23}.}
\tag{14}
\]
Thus this is a variable-source repair: its source change is unbounded, and it does not prove closeness to an exact fiber with the original prescribed \(J\). Source variability is part of the class considered here.

The correction leaves the relation \(X_{12}=x\) intact while freeing \(Y_{22}\) from the imposed equality \(Y_{22}=x\). It therefore leaves the linear ansatz (1), which is exactly why restricting the repair to that ansatz gave the growing lower bound.

## Traceless version and scope

The same example belongs to the traceless Hermitian setting after scalar subtraction:
\[
X^0=X-\frac z3I_3,
\qquad
Y^0=Y-\frac x3I_3.
\tag{15}
\]
Scalar subtraction changes no commutator. Since \(\operatorname{Tr}\widetilde Y=0\), the exact corrected traceless pair is \((X^0,\widetilde Y)\), and along (5)
\[
\boxed{
\|Y^0-\widetilde Y\|_{\rm op}
=\left\|E_{22}-\frac13I_3\right\|_{\rm op}
=\frac23.}
\tag{16}
\]
Its residual and source formulas remain (6), (7), (12), and (14). The centered tuple still has radius between \(L\) and \(4L\), by (8) and the triangle inequality. Additional matrix components may be set to zero to obtain a nine-matrix example without introducing further commutators.

Here \(n=3\) and \(r=2\), so the dimension scale \(nr+n\) is already of the same order as the full ambient dimension. Direct sums of this example also increase the source rank proportionally. Consequently the example supplies no entropy lower bound exceeding the proposed \(O(nr+n)\) radius exponent. Its conclusion is narrower: an actual Hermitian realization of a generic fractional quadratic escape can admit a bounded correction available only in the full matrix space, and the scalar ansatz alone cannot establish failure of a variable-source approximation or entropy bound.
