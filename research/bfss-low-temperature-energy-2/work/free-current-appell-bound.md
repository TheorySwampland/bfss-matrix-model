# Free current Appell bound

Free-vacuum normalization removes the closed vacuum contributions from a quadratic-current insertion vector. The resulting Appell tensor has the rank-uniform bound
\[
\boxed{\qquad
\|\mathcal A_q\|_{\ell^2(\mathrm{label})^{\otimes q}\to\mathscr F_{\mathrm{AW}}}
\le q!\,[40\sec(L/2)]^q.
\qquad}
\tag{1}
\]
This is the operator norm on the full Hilbert tensor product, not only a bound on repeated or decomposable source vectors. It holds both for symmetrized source derivatives and for currents kept in a prescribed chronological order. Different fixed replica labels at different positions do not change the constant.

Pairing (1) with the actual doubled Brownian state gives simultaneous \(\ell^2\) control of all Appell current numerators through zeros of the pathwise spin trace. The estimate does not control the product of Brownian weights at arbitrarily many tree vertices.

The [entry](../ENTRY.md) was reread in full. The setup and Brownian weight are those of [clustered Brownian minor](clustered-brownian-minor.md); the single-current endpoint geometry is in [Brownian current covariance](brownian-current-covariance.md). The following constructive deductions await independent review.

## One-particle frame

Let \(s=\sec(L/2)\), \(d=n^2-1\), and
\[
L_\ell=\sqrt{\frac2n}\,\jmath_T(B_\ell),
\qquad \ell=(I,a),
\]
on the doubled vacuum Fock space. Let \(\xi=(a,a^\dagger)^{\mathsf T}\) be its Nambu column, and define the one-particle matrices \(F_\ell\) by
\[
[L_\ell^\dagger,\xi]=F_\ell\xi.
\]
This definition fixes any sign or transpose convention. Those conventions do not affect the estimates below.

For the original quadratic coefficient matrices
\(h_{Ia}=i\Gamma^I\otimes f_a\), the exact identities are
\[
\operatorname{Tr}(h_\ell^\dagger h_m)=32n\,\delta_{\ell m},
\qquad
\sum_\ell h_\ell^\dagger h_\ell
=\sum_\ell h_\ell h_\ell^\dagger=18nI.
\]
Multiplication by \(\sqrt{2/n}\) gives Hilbert–Schmidt frame constant \(8\) and row/column-square bound \(36\). The doubled congruence by \(T\), with \(\|T\|^2\le s\), costs at most \(s\) in the Hilbert–Schmidt synthesis norm and \(s^2\) in the row/column-square bound. The Nambu change of basis is unitary. Hence
\[
\boxed{
\begin{aligned}
\left\|\sum_\ell z_\ell F_\ell\right\|_{\mathrm{HS}}
&\le a_0\|z\|_{\ell^2},
&a_0&=8s,\\
\left\|\sum_\ell F_\ell^\dagger F_\ell\right\|,
\quad
\left\|\sum_\ell F_\ell F_\ell^\dagger\right\|
&\le b_0^2,
&b_0&=6s.
\end{aligned}}
\tag{2}
\]
The Hilbert–Schmidt frame statement is equivalent to
\(\sum_\ell|\operatorname{Tr}(X^\dagger F_\ell)|^2\le a_0^2\|X\|_{\mathrm{HS}}^2\).

All subsequent estimates permit a different family \(F_\ell^{(j)}\) at each fixed position \(j\), as long as each family separately satisfies (2).

## Open-chain estimate

Let \(P_0,\ldots,P_q\) be contractions of the appropriate one-particle spaces. Define the chain synthesis map
\[
\mathcal T_q(c)=
\sum_{\ell_1,\ldots,\ell_q}
c_{\ell_1\cdots\ell_q}\,
P_0F_{\ell_1}^{(1)}P_1
F_{\ell_2}^{(2)}P_2\cdots
F_{\ell_q}^{(q)}P_q.
\]
Then
\[
\boxed{\quad
\|\mathcal T_q\|_{\ell^2{}^{\otimes q}\to\mathrm{HS}}
\le a_0b_0^{q-1}.
\quad}
\tag{3}
\]
For a proof, take the adjoint synthesis map against a Hilbert–Schmidt test matrix \(X\). Sum the squared trace coefficients over one endpoint label using the frame estimate in (2). Sum successive labels using the row or column inequality in (2), with each intervening \(P_j\) a contraction. This gives
\[
\sum_{\ell_1,\ldots,\ell_q}
\left|
\operatorname{Tr}
X^\dagger P_0F_{\ell_1}^{(1)}P_1\cdots
F_{\ell_q}^{(q)}P_q
\right|^2
\le a_0^2b_0^{2q-2}\|X\|_{\mathrm{HS}}^2.
\]
Duality proves (3). No matrix index is summed in absolute value. The endpoint \(X\) remains Hilbert–Schmidt; replacing it by the identity would introduce its dimension-dependent norm.

## Normalized Gaussian vacuum

First consider one common current family and a source \(z\in\ell^2(\mathrm{label})\). Put
\[
Q(z)=\sum_\ell z_\ell L_\ell^\dagger,\qquad
S(z)=\langle\Omega,e^{Q(z)}\Omega\rangle,\qquad
v(z)=\frac{e^{Q(z)}\Omega}{S(z)}.
\tag{4}
\]
The denominator is the free vacuum overlap. It contains no Brownian path or interacting trace.

Let \(U(z),V(z)\) be the top blocks of the Bogoliubov matrix
\[
e^{F(z)},\qquad F(z)=\sum_\ell z_\ell F_\ell,
\qquad
e^{Q(z)}a\,e^{-Q(z)}=U(z)a+V(z)a^\dagger.
\]
Since \(\|F(z)\|\le8s\|z\|_{\ell^2}\),
\[
\|U(z)-I\|
\le e^{8s\|z\|_{\ell^2}}-1<1
\quad\text{if}\quad
\|z\|_{\ell^2}<\frac{\log2}{8s}.
\]
In this ball \(U(z)\) is invertible, and
\[
K(z)=-U(z)^{-1}V(z)
\]
is skew-symmetric by the Bogoliubov CAR. The common kernel of
\(a-K(z)a^\dagger\) is one-dimensional and is spanned by the vector with vacuum coefficient one
\[
\exp\!\left(\frac12a^\dagger K(z)a^\dagger\right)\Omega.
\]
The nonzero vector \(e^{Q(z)}\Omega\) lies in this kernel, so its vacuum coefficient cannot vanish. This proves both \(S(z)\ne0\) in the stated uniform ball and the exact formula
\[
\boxed{\quad
v(z)=
\exp\!\left(\frac12a^\dagger K(z)a^\dagger\right)\Omega.
\quad}
\tag{5}
\]
No choice of a square root of a determinant is needed.

## Pair coefficient

Write the homogeneous expansion
\[
K(z)=\sum_{q\ge1}K_q(z^{\otimes q}),
\]
where the coefficient maps are allowed on the full ordered tensor product before symmetrization.

Expand \(U^{-1}\) as a geometric series in \(U-I\), and expand each block of \(e^{F(z)}\). Every resulting term of degree \(q\) is an open chain of \(q\) current matrices with fixed block projections inserted between them. Equation (3) controls its full tensor synthesis norm.

The sum of its absolute scalar coefficients is bounded by
\[
w_q=[x^q]\frac{e^x-1}{2-e^x}.
\]
Indeed \(V\) contributes a nonempty exponential block and every factor \(U-I\) contributes another. The coefficients of this scalar series are nonnegative. At \(r_0=\log(3/2)\), its value is one, so \(w_q\le r_0^{-q}\). Consequently
\[
\|K_q\|
\le a_0b_0^{q-1}w_q
\le\left[\frac{8s}{\log(3/2)}\right]^q
\le(20s)^q.
\tag{6}
\]
This estimate is on the entire current-label Hilbert tensor. Analytic boundedness on an \(\ell^2\) ball alone would not imply it; the chain estimate is the needed additional input.

## Exterior coefficient

For a skew matrix \(K\), the two-form associated to
\(\frac12a^\dagger Ka^\dagger\Omega\) has norm
\(\|K\|_{\mathrm{HS}}/\sqrt2\). The wedge multiplication map
\[
(\Lambda^2\mathfrak h)^{\otimes r}\longrightarrow
\Lambda^{2r}\mathfrak h
\]
has norm
\(\sqrt{(2r)!/(2!)^r}\). Thus the Hilbert–Schmidt-to-two-form factors, wedge multiplication, and the exponential factor \(1/r!\) together cost at most
\[
\frac{\sqrt{(2r)!}}{2^r r!}
=\frac{\sqrt{\binom{2r}{r}}}{2^r}
\le1.
\tag{7}
\]

At total source degree \(q\), each term in (5) has \(r\) positive pair degrees \(m_1+\cdots+m_r=q\). Equations (6)–(7) bound the norm of each such tensor map by \((20s)^q\). There are \(\binom{q-1}{r-1}\) ordered positive compositions. Summing over \(r\) yields a coefficient synthesis norm at most \((40s)^q\).

Define the symmetric Appell tensor
\[
\mathcal A_q=D^qv(0):
\ell^2(\mathrm{label})^{\otimes q}
\longrightarrow\mathscr F_{\mathrm{AW}}.
\]
Passing from a homogeneous coefficient to its derivative multiplies by \(q!\) and symmetrizes the domain by a contraction. This proves (1) for the symmetric tensor.

The norm in (1) is not the Hilbert–Schmidt norm of the synthesis operator itself. That latter norm can grow with the number of labels already at \(q=1\). The uniform operator norm is precisely what bounds all endpoint contractions against one fixed Fock vector.

## Chronological coefficient

Now fix \(q\) ordered positions, possibly with a different current family \(L_\ell^{(j)}\) at each position. For fixed labels \(\ell_1,\ldots,\ell_q\), put
\[
\begin{aligned}
F_{\ell_1\cdots\ell_q}(z_1,\ldots,z_q)
&=
e^{z_q L_{\ell_q}^{(q)\dagger}}\cdots
e^{z_1 L_{\ell_1}^{(1)\dagger}}\Omega,\\
S_{\ell_1\cdots\ell_q}(z)
&=\langle\Omega,F_{\ell_1\cdots\ell_q}(z)\rangle,\\
v_{\ell_1\cdots\ell_q}(z)
&=F_{\ell_1\cdots\ell_q}(z)/
S_{\ell_1\cdots\ell_q}(z).
\end{aligned}
\]
Define \(\mathcal A_q^{\mathrm{ord}}\) on the label basis by the coefficient of \(z_1\cdots z_q\) in this last vector. This is a multilinear coefficient, with no permutation of the displayed currents.

The corresponding Bogoliubov matrix is the ordered product determined by conjugating the Nambu column with the displayed Fock product. The matrix order follows that convention exactly. Each squarefree source-subset coefficient is one fixed open word, and \(K=-U^{-1}V\) still holds. In a sufficiently small neighborhood of zero, for example where
\(\sum_j8s|z_j|<\log2\), the vacuum normalization is nonzero and (5) remains exact.

For a source subset \(A\), the geometric inverse expands into ordered nonempty set partitions of \(A\). Its pair coefficient therefore obeys
\[
\|K_A\|
\le |A|!\,a_0b_0^{|A|-1}w_{|A|}
\le |A|!(20s)^{|A|}.
\]
The first factorial counts assignments of the distinct source labels to the exponential blocks; their internal chronological order is fixed.

In the pair-creation exponential, for ordered block sizes \(m_1+\cdots+m_r=q\), there are \(q!/\prod_jm_j!\) assignments of the source labels. This count cancels the product of the block factorials in the preceding bound. Equation (7) includes the \(1/r!\) from the exponential. Each composition consequently costs at most \(q!(20s)^q\), and their sum gives
\[
\boxed{\quad
\|\mathcal A_q^{\mathrm{ord}}\|_{\ell^2{}^{\otimes q}\to\mathscr F_{\mathrm{AW}}}
\le q!(40s)^q.
\quad}
\tag{8}
\]
The proof retains chronological order throughout.

For the usual positive replica weakening, a fixed replica \(v\) has a real unit Gram vector \(r_v\). Its current coefficient matrices are the original ones tensored with
\(|r_v\rangle\langle r_v|\), before the common gauge-dependent doubled transformation. Each fixed replica family separately satisfies (2). Thus (8) applies when the replica label is prescribed at each position. It does not sum the replica index as an additional independent current label.

## Exact free partition identity

For either source construction above, write \(M_A\) for the raw vector coefficient on a source subset \(A\), \(m_A=\langle\Omega,M_A\rangle\) for its scalar free-vacuum coefficient, and \(\mathcal A_A\) for its normalized coefficient. The identity \(F=S\,v\) gives exactly
\[
\boxed{\quad
M_S=\sum_{A\subseteq S}m_A\,\mathcal A_{S\setminus A},
\qquad m_\varnothing=1,\quad
\mathcal A_\varnothing=\Omega.
\quad}
\tag{9}
\]
For symmetric sources the same formula is the multilinear Leibniz rule, with the supplied source arguments retained. For ordered sources, each subset inherits its original relative order.

The physical first free-current coefficient vanishes, \(m_{\{j\}}=0\). At order two,
\[
\mathcal A_{\{1,2\}}
=M_{\{1,2\}}-m_{\{1,2\}}\Omega.
\tag{10}
\]
Equation (9), or its recursive inversion, keeps the scalar free vacuum contributions explicit. It does not assert that the interacting Brownian mean of every \(\mathcal A_A\) vanishes, or that a general connected forest has already performed precisely these subtractions.

## Actual Brownian numerator

Let \(\widetilde{\mathcal U}_u\) be the actual doubled Itô evolution, and
\[
R_u=\|\widetilde{\mathcal U}_u\Omega\|,
\qquad
\mathbb ER_u^2\le
e^{15360s^2du}.
\]
Form the complete endpoint tensor by pairing every Appell basis vector with that same Brownian vector:
\[
\mathcal J_q(\ell_1,\ldots,\ell_q)
=\left\langle
\mathcal A_q(e_{\ell_1}\otimes\cdots\otimes e_{\ell_q}),
\widetilde{\mathcal U}_u\Omega
\right\rangle.
\]
The adjoint of the synthesis map in (1), or (8), gives
\[
\boxed{
\begin{aligned}
\|\mathcal J_q\|_{\ell^2{}^{\otimes q}}
&\le q!(40s)^qR_u,\\
\mathbb E\|\mathcal J_q\|_{\ell^2{}^{\otimes q}}^2
&\le (q!)^2(40s)^{2q}e^{15360s^2du}.
\end{aligned}}
\tag{11}
\]
This controls all label components simultaneously. The only normalization used in constructing \(\mathcal A_q\) was the free vacuum overlap in (4), or its ordered counterpart. The Brownian pathwise trace is never divided out, so (11) remains valid through its zeros.

Tree contraction of \(\ell^2\) edge labels can use the vertex tensor norms in (11) without an additional rank factor. However, a tree with several vertices also carries several Brownian weights \(R_u\). The single-weight second moment does not bound their product uniformly in the number of vertices; a direct high-moment estimate can introduce an exponent proportional to the square of that number times \(du\). Establishing the exact connected partition cancellation and an appropriate joint weight bound remains necessary before inferring a rank-uniform logarithmic expansion.
