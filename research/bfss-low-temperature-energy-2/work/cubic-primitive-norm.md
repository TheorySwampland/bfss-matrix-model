# Cubic primitive norm

Status: a full operator-norm bound for the thermal primitive of the three-fast/one-center current, for three separated blocks. An exact CAR identity writes the square of a cubic fermion operator as a scalar minus positive shifted charge squares. Equal ranks give the sharp cubic norm. A norm-contractive random-sign average extends the bound to unequal outer-root gaps, without replacing operator norm by Hilbert–Schmidt norm.

The [entry](../ENTRY.md) was read in full. This continues the explicit creation operator in [occupation-current obstruction](occupation-current-obstruction.md). It controls the primitive on arbitrary fermion states, not only its vacuum column. An additional operator estimate bounds the sum of squares of its Yukawa derivatives. These results do not by themselves prove a mass-integrable actual Gibbs-current bound. No forum or partner unit was used.

## Cubic CAR identity

Let \(A_{ab},B_{bc},C_{ac}\) be three disjoint complex CAR families, with

\[
a=1,\ldots,p,\qquad b=1,\ldots,q,\qquad c=1,\ldots,r.
\]

All families mutually anticommute. Define

\[
\mathfrak q^\dagger=\sum_{a,b,c}A_{ab}^\dagger B_{bc}^\dagger C_{ac}^\dagger,
\qquad \mathfrak q=(\mathfrak q^\dagger)^\dagger,\qquad Q=\mathfrak q+\mathfrak q^\dagger .
\tag{1}
\]

Since a pure creation polynomial of odd degree squares to zero, \((\mathfrak q^\dagger)^2=\mathfrak q^2=0\), and

\[
Q^2=\{\mathfrak q,\mathfrak q^\dagger\}.
\]

Write \(N_A,N_B,N_C\) for the number operators of the three families. The positive quartic terms are

\[
\begin{aligned}
W_{AB}
&=\sum_{a,c}\left(\sum_b A_{ab}^\dagger B_{bc}^\dagger\right)
\left(\sum_{b'} B_{b'c}A_{ab'}\right),\\
W_{AC}
&=\sum_{b,c}\left(\sum_a A_{ab}^\dagger C_{ac}^\dagger\right)
\left(\sum_{a'} C_{a'c}A_{a'b}\right),\\
W_{BC}
&=\sum_{a,b}\left(\sum_c B_{bc}^\dagger C_{ac}^\dagger\right)
\left(\sum_{c'} C_{ac'}B_{bc'}\right).
\end{aligned}
\tag{2}
\]

Normal ordering gives the exact polynomial identity

\[
\boxed{
Q^2=pqr-rN_A-pN_B-qN_C+W_{AB}+W_{AC}+W_{BC}.
}
\tag{3}
\]

The degree-six terms cancel between \(\mathfrak q\mathfrak q^\dagger\) and \(\mathfrak q^\dagger\mathfrak q\). Three contractions give \(pqr\); two contractions give the three negative number terms; each single contraction gives one of (2). This is an operator identity on the finite fermion module.

For any rectangular \(m\times n\) CAR family \(X\), define its row and column number matrices by

\[
(E_X^L)_{ij}=\sum_\alpha X_{i\alpha}^\dagger X_{j\alpha},
\qquad
(E_X^R)_{\alpha\beta}=\sum_iX_{i\alpha}^\dagger X_{i\beta}.
\]

For an operator-valued matrix with \(E_{ij}^\dagger=E_{ji}\), put

\[
\mathcal C(E)=\sum_{ij}E_{ij}E_{ji}
=\sum_{ij}E_{ij}^\dagger E_{ij}\ge0.
\]

A second elementary CAR identity is

\[
\boxed{
\mathcal C(E_X^L)+\mathcal C(E_X^R)=(m+n)N_X.
}
\tag{4}
\]

Indeed, expanding the two products gives respectively \(mN_X\) and \(nN_X\), together with quartic terms whose two annihilators occur in opposite order. Those quartic terms cancel.

Define the three Hermitian operator-valued matrices

\[
G_a=E_A^L-(E_C^L)^{\mathsf T},\qquad
G_b=E_A^R-(E_B^L)^{\mathsf T},\qquad
G_c=E_B^R-(E_C^R)^{\mathsf T}.
\tag{5}
\]

Their dimensions are respectively \(p,q,r\). Even polynomials from different CAR families commute. For example,

\[
W_{AB}=\sum_{b,b'}(E_A^R)_{bb'}(E_B^L)_{bb'}
=\frac12\left[
\mathcal C(E_A^R)+\mathcal C(E_B^L)-\mathcal C(G_b)
\right].
\tag{6}
\]

The analogous identities hold for \(W_{AC}\) and \(W_{BC}\). Combining (3), (4), and (6) gives

\[
\begin{aligned}
Q^2={}&pqr
+\left(\frac{p+q}{2}-r\right)N_A
+\left(\frac{q+r}{2}-p\right)N_B\\
&+\left(\frac{p+r}{2}-q\right)N_C
-\frac12\left[
\mathcal C(G_a)+\mathcal C(G_b)+\mathcal C(G_c)
\right].
\end{aligned}
\tag{7}
\]

For equal dimensions \(p=q=r=n\), the number terms disappear:

\[
\boxed{
Q^2=n^3-\frac12\left[
\mathcal C(G_a)+\mathcal C(G_b)+\mathcal C(G_c)
\right]\le n^3I.
}
\tag{8}
\]

The vacuum has zero charge matrices and attains \(Q^2=n^3\). Consequently

\[
\boxed{\|Q\|=n^{3/2}.}
\tag{9}
\]

This is a sharp operator-norm statement. No estimate of an operator by its normalized fermion trace is used.

## Rectangular completion

For arbitrary \(p,q,r\), put

\[
k_a=\frac{q-r}{2},\qquad
k_b=\frac{p-r}{2},\qquad
k_c=\frac{q-p}{2}.
\]

The traces of (5) are \(N_A-N_C,N_A-N_B,N_B-N_C\), respectively. Completing the three squares in (7) therefore gives

\[
\boxed{
Q^2=\mathcal K(p,q,r)
-\frac12\left[
\mathcal C(G_a-k_aI_p)
+\mathcal C(G_b-k_bI_q)
+\mathcal C(G_c-k_cI_r)
\right],
}
\tag{10}
\]

where

\[
\begin{aligned}
\mathcal K(p,q,r)
&=pqr+\frac{p(q-r)^2+q(p-r)^2+r(q-p)^2}{8}\\
&=\frac{(p+q+r)^3-p^3-q^3-r^3}{24}\\
&\le\frac{(p+q+r)^3}{27}.
\end{aligned}
\tag{11}
\]

The last bound uses \(p^3+q^3+r^3\ge(p+q+r)^3/9\). Thus \(\|Q\|\le\sqrt{\mathcal K(p,q,r)}\), with equality in the equal-rank case. A bound by a constant times \(\sqrt{pqr}\) would not hold uniformly for highly unequal rectangles: for \(p=q=1\), \(Q\) reduces to one fermion multiplying a collective pair-creation operator, whose norm grows linearly in \(r\).

## Outer-root weight

The primitive has an inverse-gap-squared coefficient depending on \(a,c\), independent of the middle index \(b\). For real weights \(w_{ac}\), define

\[
Q_w=\sum_{a,b,c}w_{ac}
\left(A_{ab}^\dagger B_{bc}^\dagger C_{ac}^\dagger
+C_{ac}B_{bc}A_{ab}\right).
\tag{12}
\]

Let \(M=\max_{a,c}|w_{ac}|\). The case \(M=0\) is immediate. Otherwise choose independent signs \(\varepsilon_{ac}\in\{-1,1\}\), with \(\mathbb E\varepsilon_{ac}=w_{ac}/M\). The even unitary

\[
U_\varepsilon
=\prod_{\varepsilon_{ac}=-1}(-1)^{C_{ac}^\dagger C_{ac}}
\]

multiplies \(C_{ac}\) and \(C_{ac}^\dagger\) by \(\varepsilon_{ac}\) and leaves the other two families fixed. Consequently

\[
Q_w=M\,\mathbb E_\varepsilon(U_\varepsilon Q U_\varepsilon^\dagger),
\]

so convexity of operator norm proves

\[
\boxed{\|Q_w\|\le M\sqrt{\mathcal K(p,q,r)}.}
\tag{13}
\]

This is a norm-contractive unitary average, not a coefficientwise comparison of operator squares. It permits arbitrary nonconstant outer-root weights.

## Thermal primitive

Now take exactly three ordered spectral blocks with ranks \(n_1,n_2,n_3\), total rank \(N\), and a block-center vector \(v\). Use the quasiparticle convention of the preceding note. For an opposite-polarization spin pair \((\beta,\gamma)\), identify

\[
A_{ab}=d_{ab,\gamma},\qquad
B_{bc}=d_{bc,\gamma},\qquad
C_{ac}=d_{ac,\beta},\qquad
\zeta_\beta=v\cdot\psi_\beta^{\rm slow}.
\]

They are disjoint CAR families because their root planes are different. The slow Majorana anticommutes with every fast fermion and satisfies \(\zeta_\beta^2=\|v\|^2/2\). There are \(128\) opposite-polarization spin pairs.

Let \(r_{ab}=\lambda_b-\lambda_a>0\). The normal-ordered pure creation part of the current is

\[
Z_3=\sum_{\substack{a\in1,b\in2,c\in3\\s_\beta=-s_\gamma}}
\frac{d_{ab,\gamma}^\dagger d_{bc,\gamma}^\dagger
d_{ac,\beta}^\dagger\zeta_\beta}{8r_{ac}}.
\tag{14}
\]

The fast excitation Hamiltonian \(K_f=\sum r_{ab}d_{ab,\alpha}^\dagger d_{ab,\alpha}\) gives each monomial energy
\(r_{ab}+r_{bc}+r_{ac}=2r_{ac}\). Define the anti-Hermitian primitive termwise by dividing \(Z_3-Z_3^\dagger\) by that energy. Since the slow Majorana anticommutes with the cubic fast operator, this is

\[
\boxed{
D_3=\sum_{s_\beta=-s_\gamma}
Q_{w,\beta\gamma}\zeta_\beta,
\qquad w_{ac}=\frac1{16r_{ac}^2},
\qquad [K_f,D_3]=Z_3+Z_3^\dagger .
}
\tag{15}
\]

For each spin pair, \(Q_w^2\) commutes with \(\zeta_\beta\), and hence

\[
\|Q_w\zeta_\beta\|
=\frac{\|v\|}{\sqrt2}\|Q_w\|.
\]

Writing \(r_{\rm out}=\min_{a\in1,c\in3}r_{ac}\), (13), (15), and the finite spin sum give the full operator bound

\[
\boxed{
\|D_3\|
\le\frac{4\sqrt2\,\|v\|}{r_{\rm out}^2}
\sqrt{\mathcal K(n_1,n_2,n_3)}
\le\frac{4\sqrt2}{3\sqrt3}
\frac{\|v\|N^{3/2}}{r_{\rm out}^2}.
}
\tag{16}
\]

If every adjacent-block gap is at least \(g>0\), then \(r_{\rm out}\ge2g\), so

\[
\boxed{
\|D_3\|
\le\frac{\sqrt2}{3\sqrt3}
\left(\frac{\|v\|}{\sqrt N\,g}\right)\frac{N^2}{g}.
}
\tag{17}
\]

For three equal blocks with centers \((-R,0,R)\) and \(v\) equal to their arithmetic center field, this gives

\[
\boxed{\|D_3\|\le\frac{2n^2}{R}=\frac{2N^2}{9R}.}
\tag{18}
\]

The previous vacuum-column norm is \(\|D_3P_0\|=N^2/(36\sqrt2R)\); (18) is a full-state upper bound at the same powers of rank and gap. Its numerical constant is not claimed optimal because the \(128\) spin channels were combined by the triangle inequality.

The bound (17) allows unequal block ranks and noncentral eigenvalues inside each separated band. It has been proved here for exactly three blocks. Summing it over all triples in a growing block partition would introduce an additional counting problem; no rank-uniform many-block extension is asserted.

## Yukawa derivative

There is a separate operator estimate for the sum of squares of the Yukawa derivatives. Let \(D\) be any Clifford polynomial of degree at most four, with position fixed, and put \(B_{ia}=\partial_{x_i^a}F\). Then, for \(N\ge2\),

\[
\boxed{
\sum_{i=2}^9\sum_{a=1}^{N^2-1}
[B_{ia},D]^\dagger[B_{ia},D]
\le21504\,N\|D\|^2I .
}
\tag{19}
\]

The sum may also be restricted to any subset of the color generators, since its omitted terms are positive. This bound follows from Clifford degree and operator norm, rather than from the norm of the full many-fermion Yukawa Hamiltonian.

For completeness, the needed operator-valued Bernstein estimate has an elementary finite-dimensional form. If \(F(t)\) is a finite exponential polynomial with frequencies in \([-\Omega,\Omega]\), then

\[
F'(0)=\frac{4\Omega}{\pi^2}
\sum_{k\in\mathbb Z}\frac{(-1)^k}{(2k+1)^2}
F\left(\frac{(2k+1)\pi}{2\Omega}\right).
\tag{20}
\]

The scalar identity follows from the absolutely convergent Fourier series of the linear function on this frequency interval, and applies to each frequency separately. The absolute coefficients sum to \(\Omega\), so
\(\|F'(0)\|\le\Omega\sup_t\|F(t)\|\). The zero-bandwidth case has zero derivative.

At fixed \(i\), let \(X=\sum_a g_at_a\), where the \(g_a\) are independent standard real Gaussians and \(\operatorname{Tr}(t_at_b)=\delta_{ab}\). Write \(B_i(X)=\sum_ag_aB_{ia}\). Diagonalizing \(\Gamma^i\) shows that conjugation by \(e^{itB_i(X)}\) rotates each Majorana through the color actions \(\operatorname{Ad}(e^{\pm itX})\). A single Majorana therefore has frequencies of magnitude at most \(2\|X\|_{\rm op}\). The orbit of a degree-at-most-four polynomial has bandwidth at most \(8\|X\|_{\rm op}\). Applying (20) gives

\[
\|[B_i(X),D]\|
\le8\|X\|_{\rm op}\|D\|.
\tag{21}
\]

An elementary Gaussian matrix estimate is

\[
\mathbb E\|X\|_{\rm op}^2\le42N.
\tag{22}
\]

To see this without a matrix trace-to-norm conversion, take a \(1/4\)-net of the complex unit sphere with at most \(9^{2N}\) points, obtained by a maximal separated set and Euclidean volume comparison. For Hermitian \(X\), its largest quadratic form on this net is at least \(\|X\|_{\rm op}/2\). Each fixed quadratic form \(u^\dagger Xu\) is a centered real Gaussian with variance \(1-1/N\le1\). The union bound gives

\[
\mathbb P(\|X\|_{\rm op}>2t)
\le2\,9^{2N}e^{-t^2/2}.
\]

Integrating the smaller of this bound and one yields
\(\mathbb E\|X\|_{\rm op}^2\le8(2N\log9+\log2+1)\le42N\) for \(N\ge2\).

For every fermion vector \(\xi\), independence of the Gaussian coefficients gives

\[
\begin{aligned}
\sum_a\|[B_{ia},D]\xi\|^2
&=\mathbb E\|[B_i(X),D]\xi\|^2\\
&\le64\,\mathbb E\|X\|_{\rm op}^2\,\|D\|^2\|\xi\|^2.
\end{aligned}
\]

Summing eight directions proves (19). In particular, (18) gives, for the equal-block configuration,

\[
\boxed{
\sum_{i=2}^9\sum_a
[B_{ia},D_3]^\dagger[B_{ia},D_3]
\le\frac{28672}{27}\frac{N^5}{R^2}I .
}
\tag{23}
\]

The constants in (19) and (23) are not optimized. A direct degree-four orbit estimate for the complete \(F_\perp(X)\), retaining its one-particle matrix norm, can be stronger than first summing these derivative squares.

The exact primitive identity (15), the norm bound, and the derivative estimate still leave the kinetic commutator and the appropriate actual-state amplitude moments. No estimate here makes those moments uniformly mass integrable or determines the low-temperature coefficient.
