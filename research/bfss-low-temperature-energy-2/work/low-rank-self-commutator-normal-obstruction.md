# Low-rank self-commutator and normal-repair obstruction

For arbitrarily large dimensions, a matrix with self-commutator of rank two can require an unbounded rank perturbation to become normal. The explicit family below has dimension \(n=2j^2\), for odd \(j\), and satisfies

\[
\operatorname{rank}[M^*,M]=2,
\qquad
\inf_{N\ \mathrm{normal}}\operatorname{rank}(M-N)
\ge \frac j2=\sqrt{\frac n8}.
\tag{1}
\]

This is an obstruction to perturbation within the original dimension. It uses no normal-completion argument. It rules out an exact repair bound depending only on self-commutator rank, including a linear bound in that rank. It does not rule out dimension-dependent sublinear rank repair.

The same family, amplified at each fixed dimension, rules out fixed operator width plus a rank budget depending only on self-commutator rank. A further corollary rules out a dimension-independent linear transfer from the logarithmic singular-value profile of the self-commutator to that of a normal-approximation residual. These statements allow arbitrary matrix amplitude; they do not provide a useful uniform estimate for the required amplitude as \(j\) grows.

Status: frozen algebraic derivation, 2026-10-25. The construction and proof are given in full here. No separate numerical test or independent review is asserted.

## Power-commutator rank bound

Write

\[
D_j(X)=[(X^*)^j,X^j].
\tag{2}
\]

Suppose \(M=N+F\), where \(N\) is normal and \(\operatorname{rank}F=k\). Telescoping gives

\[
M^j-N^j=\sum_{a=0}^{j-1}M^{j-1-a}FN^a,
\qquad
\operatorname{rank}(M^j-N^j)\le jk.
\tag{3}
\]

Put \(P=N^j\), \(E=M^j-P\), and \(X=P+E\). Since \(P\) is normal,

\[
[X^*,X]=X^*E-EP^*+E^*P-XE^*.
\tag{4}
\]

Each of the four summands has rank at most \(\operatorname{rank}E\). Therefore

\[
\boxed{\operatorname{rank}D_j(M)\le4jk.}
\tag{5}
\]

## Explicit Hermitian pair

Fix an odd positive integer \(j\), and put

\[
m=j^2,\qquad n=2m,\qquad
\omega=e^{2\pi i/j},\qquad L=2^{j+1}.
\tag{6}
\]

Use the \(m\) complex nodes

\[
z_{\ell,k}=2^\ell\omega^k,
\qquad
w_{\ell,k}=z_{\ell,k}+L,
\qquad 0\le\ell,k<j.
\tag{7}
\]

Enumerate them as \(z_a=x_a+iy_a\) and \(w_b=s_b+it_b\). All node coordinates are algebraic. Moreover,

\[
|x_a|\le2^{j-1},\qquad
s_b\ge L-2^{j-1}>2^{j-1},
\tag{8}
\]

so every denominator in the real matrix

\[
C_{ab}=\frac1{x_a-s_b}
\tag{9}
\]

is nonzero. Define real symmetric, hence Hermitian, matrices

\[
A=\operatorname{diag}(x_1,\ldots,x_m,s_1,\ldots,s_m),
\tag{10}
\]

\[
B_\varepsilon=
\operatorname{diag}(y_1,\ldots,y_m,t_1,\ldots,t_m)
+\varepsilon\begin{pmatrix}0&C\\C^T&0\end{pmatrix},
\qquad M_\varepsilon=A+iB_\varepsilon,
\quad\varepsilon\in\mathbb R.
\tag{11}
\]

Let \(J\) be the \(m\times m\) all-ones matrix. The Cauchy denominator cancels in \([A,B_\varepsilon]\), giving the exact identity

\[
[M_\varepsilon^*,M_\varepsilon]
=2i[A,B_\varepsilon]
=2i\varepsilon
\begin{pmatrix}0&J\\-J^T&0\end{pmatrix}.
\tag{12}
\]

Thus the self-commutator has rank two whenever \(\varepsilon\ne0\). Its two nonzero singular values both equal \(2|\varepsilon|m\).

## Invertible derivative

Set

\[
S_j(u,v)=\sum_{p=0}^{j-1}u^pv^{j-1-p}.
\tag{13}
\]

At \(\varepsilon=0\), \(M_0=\operatorname{diag}(z,w)\) is diagonal and \(D_j(M_0)=0\). Differentiation of a matrix power gives, in its upper-right block,

\[
\left.\frac{d}{d\varepsilon}M_\varepsilon^j\right|_0{}_{ab}
=iC_{ab}S_j(z_a,w_b),
\qquad
\left.\frac{d}{d\varepsilon}(M_\varepsilon^*)^j\right|_0{}_{ab}
=-iC_{ab}S_j(\bar z_a,\bar w_b).
\tag{14}
\]

Consequently,

\[
\begin{aligned}
\left.\frac{d}{d\varepsilon}D_j(M_\varepsilon)\right|_0{}_{ab}
&=iC_{ab}\bigl[(\bar z_a^j-\bar w_b^j)S_j(z_a,w_b)
+(z_a^j-w_b^j)S_j(\bar z_a,\bar w_b)\bigr]\\
&=2iC_{ab}(x_a-s_b)
S_j(z_a,w_b)S_j(\bar z_a,\bar w_b)\\
&=2i\,|S_j(z_a,w_b)|^2.
\end{aligned}
\tag{15}
\]

The derivative has zero diagonal blocks. If

\[
K_{ab}=|S_j(z_a,w_b)|^2,
\tag{16}
\]

then \(K\) is real and

\[
\left.\frac{d}{d\varepsilon}D_j(M_\varepsilon)\right|_0
=2i\begin{pmatrix}0&K\\-K^T&0\end{pmatrix}.
\tag{17}
\]

To prove \(K\) invertible, form the square evaluation matrices

\[
(V_z)_{a,(p,q)}=z_a^p\bar z_a^q,
\qquad
(V_w)_{b,(p,q)}=w_b^p\bar w_b^q,
\qquad0\le p,q<j.
\tag{18}
\]

Expanding (16) gives

\[
K=V_zRV_w^T,
\tag{19}
\]

where \(R\) is the permutation matrix taking \((p,q)\) to \((j-1-p,j-1-q)\).

For \(V_z\), Fourier transformation in the node index \(k\) separates columns according to \(p-q\pmod j\). Each congruence class contains exactly \(j\) pairs \((p,q)\). Within one class their sums \(p+q\) are distinct: equal sums and congruent differences imply \(2(p-p')\equiv0\pmod j\), hence \(p=p'\) and \(q=q'\), because \(j\) is odd. The block indexed by that class is therefore the Vandermonde matrix

\[
\bigl[(2^{p+q})^\ell\bigr]_{0\le\ell<j,\ (p,q)\ \mathrm{in\ the\ class}},
\tag{20}
\]

with distinct positive nodes \(2^{p+q}\). Every block is invertible, so \(V_z\) is invertible.

Translation \((z,\bar z)\mapsto(z+L,\bar z+L)\) is an invertible linear change on the polynomial space spanned by \(z^p\bar z^q\), \(0\le p,q<j\). Hence \(V_w\) is also invertible. Equations (19) and (17) prove that the derivative of \(D_j(M_\varepsilon)\) at zero is invertible.

## Algebraic parameter and rank obstruction

Every entry of \(D_j(M_\varepsilon)\) is a polynomial in the real variable \(\varepsilon\) with algebraic coefficients. Since

\[
D_j(M_\varepsilon)=\varepsilon H_j+O(\varepsilon^2),
\qquad
H_j=2i\begin{pmatrix}0&K\\-K^T&0\end{pmatrix},
\quad\det H_j\ne0,
\tag{21}
\]

its determinant is a nonzero polynomial with algebraic coefficients; its leading nonzero term is \(\varepsilon^n\det H_j\). Every root of a nonzero polynomial with algebraic coefficients is algebraic. The explicit transcendental choice

\[
\boxed{\varepsilon=\pi,\qquad M=M_\pi}
\tag{22}
\]

therefore gives

\[
\operatorname{rank}D_j(M)=n=2j^2.
\tag{23}
\]

Combining (5) and (23), every normal \(N\) satisfies

\[
\operatorname{rank}(M-N)\ge\frac j2.
\tag{24}
\]

Since the rank is an integer and \(j\) is odd, the sharper integer statement is \(\operatorname{rank}(M-N)\ge(j+1)/2\).

## Hermitian pair and normalization

For Hermitian \(A,B\), the identity \([M^*,M]=2i[A,B]\), \(M=A+iB\), shows that normality of \(M\) is equivalent to commutativity of \(A,B\).

If \(C,D\) are commuting Hermitian matrices, then \(N=C+iD\) is normal and

\[
\operatorname{rank}(M-N)
\le\operatorname{rank}(A-C)+\operatorname{rank}(B-D).
\tag{25}
\]

Thus (24) also gives a lower bound \(j/2\) on the sum of the two Hermitian repair ranks. Conversely, a complex repair \(M=N+F\) of rank \(k\) gives Hermitian repairs \(A-\operatorname{Re}N=\operatorname{Re}F\), \(B-\operatorname{Im}N=\operatorname{Im}F\), each of rank at most \(2k\). These are comparisons up to fixed constants, not equality of the rank budgets.

The operator-norm comparisons are

\[
\max\{\|\operatorname{Re}F\|,\|\operatorname{Im}F\|\}\le\|F\|,
\qquad
\|E_1+iE_2\|\le\|E_1\|+\|E_2\|
\tag{26}
\]

for Hermitian \(E_1,E_2\). All operator norms in this note are unnormalized.

Multiplication by a nonzero scalar preserves the ranks in (12) and (24). In particular, the exact-rank example can be normalized to \(\|M\|=1\). Subtracting \((\operatorname{tr}M/n)I\) preserves the self-commutator and preserves the normal-repair rank distance by translation of the normal comparison matrix. Hence a traceless Hermitian pair can be used as well. In the centered version, (24) is transported by this translation; no invertibility claim about its newly centered power commutator is needed.

## Fixed operator width

For an integer \(k\ge0\), let

\[
\mathcal S_k=\{N+F:N\ \mathrm{normal},\ \operatorname{rank}F\le k\}.
\tag{27}
\]

Choose odd \(j>2k\) and its matrix \(M\). Every \(X\in\mathcal S_k\) satisfies \(\operatorname{rank}D_j(X)\le4jk<n\). This necessary condition is a closed determinantal condition which \(M\) violates. Therefore

\[
\operatorname{dist}_{\mathrm{op}}(M,\mathcal S_k)>0.
\tag{28}
\]

No assertion that \(\mathcal S_k\) itself is closed is required. For an explicit positive bound, set \(a_j=\|M\|\) and \(\sigma_j=s_n(D_j(M))>0\). Telescoping powers and taking two product differences give

\[
\|D_j(X)-D_j(M)\|
\le4j\max\{\|X\|,\|M\|\}^{2j-1}\|X-M\|.
\tag{29}
\]

Since \(D_j(X)\) is singular for \(X\in\mathcal S_k\),

\[
\operatorname{dist}_{\mathrm{op}}(M,\mathcal S_k)
\ge c_j,
\qquad
c_j=\min\left\{1,\frac{\sigma_j}{4j(a_j+1)^{2j-1}}\right\}>0.
\tag{30}
\]

The set \(\mathcal S_k\) is a cone under nonzero scalar multiplication, so

\[
\operatorname{dist}_{\mathrm{op}}(tM,\mathcal S_k)
=t\operatorname{dist}_{\mathrm{op}}(M,\mathcal S_k)
\ge tc_j,\qquad t>0.
\tag{31}
\]

Given any fixed width \(w\), taking \(t>w/c_j\) excludes a decomposition \(tM=N+F+E\) with \(N\) normal, \(\operatorname{rank}F\le k\), and \(\|E\|\le w\). The self-commutator still has rank two. In a decomposition \([tM^*,tM]=J+R\), one may take \(J=[tM^*,tM]\) and \(R=0\). Thus this obstruction already occurs with no Hilbert–Schmidt remainder.

No useful lower bound for \(c_j\) uniform in \(j\) has been established. Equation (31) is a fixed-dimension amplitude argument.

## Limited logarithmic-profile consequence

Use the dyadic singular-value profile from [Spectral residual operator cover](spectral-residual-operator-cover.md), extended to arbitrary complex matrices:

\[
\nu_u(T)=\#\{a:s_a(T)\ge u\},
\qquad
J_w(T)=\sum_{s\ge0}\nu_{2^s w}(T).
\tag{32}
\]

Set \(k=(j-1)/2\), so \(j>2k\). For every normal \(N\), truncation of \(tM-N\) to its largest \(k\) singular values, followed by (31), yields

\[
s_{k+1}(tM-N)\ge tc_j.
\tag{33}
\]

For fixed \(j,w\), uniformly over normal \(N\),

\[
J_w(tM-N)\ge(k+1)\log_2t-O_{j,w}(1).
\tag{34}
\]

The two nonzero singular values of \([tM^*,tM]\) equal \(2\pi j^2t^2\), by (12). Consequently,

\[
J_{w^2}([tM^*,tM])=4\log_2t+O_{j,w}(1),
\tag{35}
\]

and

\[
\liminf_{t\to\infty}
\frac{\inf_{N\ \mathrm{normal}}J_w(tM-N)}
{J_{w^2}([tM^*,tM])}
\ge\frac{k+1}{4}=\frac{j+1}{8}.
\tag{36}
\]

This ratio is unbounded as odd \(j\) grows. In particular, there is no dimension-independent constant \(C\) such that the left profile can always be bounded by \(C\) times the self-commutator profile, even allowing an arbitrary finite additive term depending on dimension and width. One first chooses \(j\) and then lets \(t\) grow; a uniform lower bound on \(c_j\) is unnecessary.

The Hermitian tuple version follows directly. For any commuting Hermitian \(C,D\), put \(Y_1=tA-C\), \(Y_2=tB_\pi-D\). If \(\nu_u(Y_1)+\nu_u(Y_2)\le k\), retaining their singular values at least \(u\) would give a complex rank-at-most-\(k\) correction with operator remainder at most \(2u\). Equation (31) excludes this whenever \(2u<tc_j\). Summing over dyadic \(u\) gives

\[
J_w(Y_1)+J_w(Y_2)
\ge(k+1)\log_2t-O_{j,w}(1).
\tag{37}
\]

Meanwhile \([tA,tB_\pi]\) has two nonzero singular values \(\pi j^2t^2\), so its profile again has leading coefficient \(4\log_2t\). Thus the same failure holds for a linear transfer from the commutator profile to the summed Hermitian residual profile.

This corollary targets that specific linear profile transfer. It does not contradict the Hilbert–Schmidt-input estimate in [Logarithmic profile of pinching curvature](log-profile-pinch-curvature.md), which uses a different source quantity. It does not by itself settle a BFSS heat or entropy bound, nor exclude a nonlinear or dimension-dependent profile conversion.
