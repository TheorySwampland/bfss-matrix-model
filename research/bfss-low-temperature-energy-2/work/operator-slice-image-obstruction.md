# Operator slice image obstruction

A full Coulomb slice can fail to cover any rank-independent operator-norm neighborhood of its commuting reference, even after arbitrary gauge saturation. The example has minimum root gap one and no retained weak off-diagonal directions. Its linear horizontal projection has norm growing like \(\log N\); an exact nonlinear construction prevents a different gauge representative from repairing that growth.

This refutes an unrestricted operator-norm image estimate for the [spectral inertia partial chart](spectral-inertia-partial-chart.md). It does not refute a bound with a loss depending on the spectral spread, nor a bound under a uniform cloud-density hypothesis. The example is exponentially inhomogeneous. The [entry](../ENTRY.md) was read in full, and the Markdown style skill was applied. The following deductions have not undergone independent review.

## Commuting reference

Let \(N=2n\), \(n\ge2\), and start with vector centers

\[
a_i=(2^i,0),\qquad b_j=(0,2^j),
\qquad 0\le i,j\le n-1.
\tag{1}
\]

Subtract the mean in each coordinate and embed these two directions in \(\mathbb R^9\). Denote the resulting traceless commuting tuple by \(C=C_n\). Every nonzero root length is at least one, and the minimum is exactly one. Thus the spectral cutoff at \(r=1\) eliminates every off-diagonal color direction. Its retained complement is only the Cartan stabilizer.

Write

\[
S=\ker\mathcal G_C^*,\qquad P=P_S.
\tag{2}
\]

The horizontal projection acts on each off-diagonal spatial vector by

\[
(PY)_{I,ab}
=Y_{I,ab}
-\frac{(c_a-c_b)_I}{|c_a-c_b|^2}
\sum_J(c_a-c_b)_JY_{J,ab}.
\tag{3}
\]

Diagonal entries are unchanged. Use
\(M(Y)=\max_{1\le I\le9}\|Y_I\|_{\rm op}\).

## Unbounded horizontal projection

Let

\[
B_{ij}=\begin{cases}
[\pi(i-j)]^{-1},&i\ne j,\\
0,&i=j,
\end{cases}
\qquad
Y_1=\begin{pmatrix}0&B\\B^*&0\end{pmatrix},
\quad Y_I=0\quad(I>1).
\tag{4}
\]

The matrix with entries \(1/(i-j)\) is a finite compression of the Laurent operator whose Fourier multiplier is \(i(\pi-\theta)\), \(0<\theta<2\pi\). Its nonzero Fourier coefficients are \(1/k\), and its multiplier norm is at most \(\pi\). Therefore

\[
M(Y)=\|B\|\le1.
\tag{5}
\]

On the cross block between the two color families, the first component of \(V:=PY\) is

\[
(V_1)_{a_i b_j}
=\frac{1}{1+4^{i-j}}B_{ij}.
\tag{6}
\]

Let \(e=(1,\ldots,1)/\sqrt n\). Pairing the matrix in (6) with \(e\), then grouping the offsets \(k=i-j\), gives

\[
\begin{aligned}
\left|e^*\big((V_1)_{AB}\big)e\right|
&=\frac1\pi\sum_{k=1}^{n-1}
\frac{1-k/n}{k}\tanh(k\log2)\\
&\ge\frac3{5\pi}\left(h_n-1\right),
\qquad h_n=\sum_{k=1}^n\frac1k.
\end{aligned}
\tag{7}
\]

Here \(\tanh(\log2)=3/5\). Consequently

\[
\boxed{L_n:=M(V)\ge\frac3{5\pi}(h_n-1)\longrightarrow\infty.}
\tag{8}
\]

This is an obstruction for the full Coulomb projection. It does not arise from a discontinuity at a selected weak-root cutoff, and there are no weak orbit directions available to change the first-order horizontal component.

## Exact nonlinear perturbation

Use anti-Hermitian matrices for compact gauge generators. Define

\[
W_{ij}=\frac{2^i}{4^i+4^j}B_{ij},
\qquad
w=\begin{pmatrix}0&W\\-W^*&0\end{pmatrix}.
\tag{9}
\]

Direct computation of the two commutators gives

\[
\boxed{\mathcal G_Cw=V-Y.}
\tag{10}
\]

For \(i\ne j\), \(|W_{ij}|\le2^{-\max(i,j)}\), and \(W_{ii}=0\). Its absolute row and column sums are bounded by
\((i+1)2^{-i}\le1\). The ordinary matrix Schur test therefore gives

\[
\|w\|_{\rm op}=\|W\|_{\rm op}\le1.
\tag{11}
\]

Fix

\[
\alpha=\frac{21}{400}>\frac1{20},
\qquad t_n=\frac{\alpha}{L_n},
\qquad
X_n=\operatorname{Ad}(e^{-t_nw})(C_n+t_nV).
\tag{12}
\]

Its displayed Coulomb representative has exactly \(M(t_nV)=\alpha\). On the other hand, the linear term in (12) is \(C_n+t_nY\), by (10). The integral form of the exponential remainder gives

\[
\begin{aligned}
M(X_n-C_n)
&\le t_n+t_n^2\|w\|_{\rm op}(3L_n+1)\\
&\le\frac{\alpha+3\alpha^2}{L_n}
+\frac{\alpha^2}{L_n^2}
\longrightarrow0.
\end{aligned}
\tag{13}
\]

For the first remainder, use
\(M[(e^{-t\operatorname{ad}w}-1+t\operatorname{ad}w)C]
\le t^2\|w\|_{\rm op}M(\mathcal G_Cw)\).
For the second, use
\(M[(e^{-t\operatorname{ad}w}-1)tV]
\le2t^2\|w\|_{\rm op}M(V)\).
No estimate of \(M(C_n)\) is needed in (13).

To show that another gauge choice cannot produce a representative of width \(1/20\), it remains to control every orbit intersection with a small slice ball.

## Small slice orbit uniqueness

For this particular commuting family, any two points \(C+Z\) and \(C+Z'\) with

\[
Z,Z'\in S,
\qquad M(Z),M(Z')\le\frac1{18}
\tag{14}
\]

that lie on the same gauge orbit differ only by a diagonal unitary conjugation. In particular, they have equal operator-norm width.

The auxiliary diagonal matrix

\[
D=C_1-C_2=\operatorname{diag}(2^0,\ldots,2^{n-1},-2^0,\ldots,-2^{n-1})
\tag{15}
\]

has a one-separated real spectrum. For any such diagonal spectrum \((d_a)\), the inverse-commutator Schur symbol
\(K_{ab}=(d_a-d_b)^{-1}\) for \(a\ne b\), \(K_{aa}=0\), satisfies

\[
\sup_a\sum_b|K_{ab}|^2\le\frac{\pi^2}{3}.
\tag{16}
\]

Indeed, after ordering the spectrum, the \(k\)-th neighbor on either side is at distance at least \(k\). Factor the Schur symbol as
\(K_{ab}=\langle\xi_a,e_b\rangle\), where \(\xi_a\) is its \(a\)-th row. The standard compression identity
\(K\circ B=V^*(B\otimes1)W\), with
\(Ve_a=e_a\otimes\xi_a\), \(We_b=e_b\otimes e_b\), gives

\[
\boxed{\|\operatorname{offdiag}g\|_{\rm op}
\le\frac\pi{\sqrt3}\|[D,g]\|_{\rm op}.}
\tag{17}
\]

Suppose \(C+Z'=g(C+Z)g^*\). Equation (14) implies

\[
\|[D,g]\|_{\rm op}
=\|gDg^*-D\|_{\rm op}
\le\frac4{18}.
\]

Thus \(\eta:=\|\operatorname{offdiag}g\|_{\rm op}\le2\pi/(9\sqrt3)<0.404\).
Choose a diagonal unitary \(T\) so that every diagonal entry of \(k=Tg\) is positive real. Unitarity gives
\(1-|g_{aa}|\le\eta^2\), whence

\[
\|k-1\|_{\rm op}\le\eta+\eta^2<0.568,
\qquad
u:=\log k\quad\text{satisfies}\quad\|u\|_{\rm op}<\frac35.
\tag{18}
\]

The logarithm is the principal compact logarithm. The last bound follows from
\(\|u\|_{\rm op}=2\arcsin(\|k-1\|_{\rm op}/2)\).
A scalar phase is irrelevant to conjugation, so \(T\) may be taken in \(U(N)\); the possible central component of \(u\) acts trivially below.

Decompose \(u=u_E+u_F\) into its off-diagonal and diagonal parts, including the central part in \(F\). Since the diagonal of \(e^u\) is real and the diagonal of \(u\) is purely imaginary,

\[
\|u_F\|_{\rm HS}
\le\|e^u-1-u\|_{\rm HS}
\le\frac12\|u\|_{\rm op}\|u\|_{\rm HS}
\le\frac3{10}\|u\|_{\rm HS}.
\]

Orthogonality of the two parts therefore implies

\[
\|u\|_{\rm HS}\le\frac{10}{\sqrt{91}}\|u_E\|_{\rm HS}.
\tag{19}
\]

Conjugating \(Z'\) by \(T\) preserves its membership in \(S\) and its width. Pair

\[
TZ'T^*-Z=(e^{\operatorname{ad}u}-1)(C+Z)
\tag{20}
\]

with \(\mathcal G_Cu_E\), and let \(a=\|\mathcal G_Cu_E\|\). The left side vanishes. Since \(u_F\) commutes with \(C\), the linear term on the right is \(a^2\). The reference remainder is at most \((3/5)a^2\). The \(Z\) term is at most

\[
6M(Z)\|u\|_{\rm HS}a
\le\frac{10}{3\sqrt{91}}a^2,
\tag{21}
\]

using the minimum root gap one and (19). But

\[
\frac35+\frac{10}{3\sqrt{91}}<1.
\tag{22}
\]

It follows that \(a=0\), hence \(u_E=0\). Equation (19) then forces \(u=0\). Thus \(k=1\) and \(g\) is diagonal, proving the claimed uniqueness modulo the stabilizer.

## Failure after gauge saturation

The representative \(t_nV\) in (12) has width \(\alpha=21/400<1/18\). If any gauge transformation produced another representative \(Z'_n\in S\) of width at most \(1/20\), the uniqueness result would force

\[
M(Z'_n)=M(t_nV)=\alpha>1/20,
\]

a contradiction. Combining this with (13) proves

\[
\boxed{
M(X_n-C_n)\longrightarrow0,
\qquad
X_n\notin SU(2n)\cdot
\{C_n+Z:Z\in S_n,\ M(Z)\le1/20\}.}
\tag{23}
\]

Therefore there is no universal \(c>0\) such that the gauge saturation of the partial spectral slice of width \(r/20\) contains the entire operator-norm ball of radius \(cr\) about every reference. The example already has \(r=1\) equal to its actual minimum root gap and uses a full Coulomb slice.

The obstruction also survives restriction to the sphere through \(C_n\). Since \(V\) has zero diagonal, \(\langle C_n,V\rangle=0\). Also \(|V|\le|Y|\le\sqrt N\), while \(|C_n|^2\) is of order \(4^n\) and \(M(C_n)\le2^n\). Set

\[
\lambda_n=\frac{|C_n|}{\sqrt{|C_n|^2+t_n^2|V|^2}},
\qquad \widehat X_n=\lambda_nX_n.
\]

Then \(|\widehat X_n|=|C_n|\), and
\((1-\lambda_n)M(C_n)=O(Nt_n^22^{-n})\to0\).
Its displayed slice representative is
\((\lambda_n-1)C_n+\lambda_nt_nV\); its width tends to \(\alpha\), remains below \(1/18\), and remains above \(1/20\) for all sufficiently large \(n\). The same uniqueness proof applies, while
\(M(\widehat X_n-C_n)\to0\).

## Scope for the thermal cover

The retained color dimension is only \(N-1\). Since the reference radius satisfies
\(D_n=|C_n|/\sqrt N\asymp2^n/\sqrt N\), one also has
\(N-1=O(N^2/\log D_n)\). Thus a small retained dimension by itself does not restore operator-norm coverage. Moreover, (13) implies
\(|X_n-C_n|^2/N\to0\), so an unscaled small Hilbert–Schmidt residual alone does not restore it either.

The decisive missing geometric restriction is that this cloud does not obey a uniform local-density estimate relative to \(D_n\). A unit-scale neighbor contributes order \(1/N\) to a ball count, while \(D_n\) grows exponentially. No fixed positive exponent \(\nu\) and rank-independent constant can bound that count by \(A(R/D_n)^\nu\) at the small scales used here.

The [operator-norm cover](hs-to-operator-cover.md) and [invariant IMS partition](operator-tube-ims-partition.md) remain valid. What fails is the unrestricted inference that each of their operator tubes lies in the gauge saturation of a fixed-width Coulomb slice. This does not affect the exact partial-slice density or the Hilbert–Schmidt chart inclusion already proved.

A loss depending on \(\log(2+D/g)\), a cloud-profile assumption, or a cover constructed directly in the slice metric remains possible. In this example the projection growth is only \(\log N\), whereas \(\log(D_n/g)\) is of order \(N\). The counterexample therefore leaves substantial room for a spectral-spread-dependent image estimate useful in the thermal argument.
