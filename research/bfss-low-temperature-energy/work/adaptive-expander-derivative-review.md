# Adaptive expander derivative review

All nineteen equations of [adaptive-expander-derivative-obstruction.md](adaptive-expander-derivative-obstruction.md) pass this independent audit. The scalar block reduction remains exact for noncommuting spectator matrices, and the spectator adjoint gap can be bounded below independently of rank. The previously established charged derivative obstruction therefore persists under the additional expander hypothesis, for the prescribed frame and squeeze.

The complete [entry](../ENTRY.md), [problem](../input/problem.md), [normal frame](normal-screen-frame.md), [normal screen](normal-screen.md), [preceding charged obstruction](adaptive-charged-derivative-obstruction.md), and source were read. The underlying carrier and generator were independently checked in [adaptive-charged-derivative-review.md](adaptive-charged-derivative-review.md). The expander input was also checked directly against its primary source.

## Expander and center

For a unitary \(U\), its Hermitian real and imaginary parts commute and satisfy
\((\operatorname{Re}U)^2+(\operatorname{Im}U)^2=1\).
For the four matrices in source (1), this gives \(\sum_I B_I^2=d1\), \(d=2\varepsilon^2\). Moreover, for every complex matrix \(X\),

\[
\begin{aligned}
\sum_I\|[B_I,X]\|_{\rm HS}^2
&=\varepsilon^2\sum_{a=1}^2\|[U_a,X]\|_{\rm HS}^2\\
&=4\varepsilon^2\langle X,(1-\Phi)X\rangle_{\rm HS}.
\end{aligned}
\tag{1}
\]

The first equality follows by adding the real- and imaginary-part commutator squares and using the equality of the \(U_a\) and \(U_a^*\) commutator norms. For traceless \(X\), the assumed norm bound on the self-adjoint channel \(\Phi\) therefore gives the source gap \(4\varepsilon^2(1-\rho)\).

[Hastings, *Random Unitaries Give Quantum Expanders*, pages 1–2](https://arxiv.org/pdf/0706.0556) explicitly treats the Hermitian construction with even \(D\ge4\), using \(D/2\) independent Haar unitaries and their adjoints. The nontrivial spectral radius converges in probability to \(2\sqrt{D-1}/D\). Hence \(D=4\) supplies such pairs for every sufficiently large \(q\), with any fixed \(\rho\in(\sqrt3/2,1)\). This supports the source's deterministic existence statement at each rank; no uniform probability estimate over an infinite sequence is needed.

The raw \(B_I\) may have nonzero traces. With \(\tau_I=q^{-1}\operatorname{Tr}B_I\), \(B_I^0=B_I-\tau_I1\), the actual blocks

\[
D_{A,I}=A_I-\frac qM\tau_I1_n,\qquad
D_{B,I}=B_I^0+\frac nM\tau_I1_q
\tag{2}
\]

satisfy \(\operatorname{Tr}D_{A,I}+\operatorname{Tr}D_{B,I}=0\) and

\[
D_{A,I}Z-ZD_{B,I}=A_IZ-ZB_I.
\tag{3}
\]

Scalar shifts change neither the adjoint gap nor the unit ninth-coordinate derivative. Also \(\sum_I\tau_I^2\le d\), by trace Cauchy and \(\sum_I\operatorname{Tr}B_I^2=dq\). Direct expansion gives

\[
\sum_I\operatorname{Tr}D_I^2
=\sum_I\operatorname{Tr}A_I^2+dq-\frac{q^2}{M}\sum_I\tau_I^2.
\tag{4}
\]

This checks source (1)–(4), its physical trace removal, and its later full-radius statement. The adaptive \(p\) is explicitly built from the retained internal traceless \(A\), not from an implicitly substituted shifted block.

## Exact main block

The nonzero \(A\)- and \(B\)-matrices have disjoint spatial indices. Expanding \(\sum_I(A_I^{\rm left}-B_I^{\rm right})^2\) therefore has no mixed term and gives source (5) exactly. In particular the cross gap is at least \(1+d\).

Each vector symbol below is an isometry from the spectator \(\mathbb C^q\). The right multiplication convention is represented by \(B_I^{\mathsf T}\). For the column map \(\beta\) in retained color \(2\),
\(\beta^*\beta=\sum_I(B_I^2)^{\mathsf T}=d1_q\).
Its spatial support is orthogonal to that of
\(a=(e_{2,1}+e_{3,3})/\sqrt2\) and
\(v=(e_{2,1}-e_{3,3})/\sqrt2\).
Thus \(b=\beta/\sqrt d\), and

\[
u=\frac{\sqrt2a+\sqrt d b}{s},\qquad
w=\frac{\sqrt d a-\sqrt2b}{s},\qquad
s=\sqrt{d+2},
\tag{5}
\]

are mutually orthonormal with \(v\).

The second orbit column is \(su\). The exact Kato sign gives \(Vu=-ie_{9,2}\), while \(Vv=v\), \(Vw=w\). On \((a,v)\), the ambient \(P\) has matrix
\(\bigl(\begin{smallmatrix}f&D\\D&f\end{smallmatrix}\bigr)\), with \(f=(5R^2+4)/2\), \(D=-3R^2/2\). On the spectator column \(b\), \(P\) equals \(3\). Consequently its normal compression is exactly

\[
F|_{(v,w,u)}
=
\begin{pmatrix}
f&D\sqrt d/s&0\\
D\sqrt d/s&(df+6)/s^2&0\\
0&0&3
\end{pmatrix}\otimes1_q.
\tag{6}
\]

The complementary spectator directions in the same retained color have the same scalar \(P\) and do not couple to this block. This verifies invariance, rather than merely a matrix element compression.

For the unit variation \(H=\operatorname{diag}(1,-1,0,\ldots)/\sqrt2\) in coordinate \(9\), \(\partial P=0\). Removing the intrinsic frame derivative gives the ambient extrinsic derivative
\(\nabla V=-LG^{-1}(\partial L)^*V\).
It vanishes on \(v,w\), and sends the input \(u\) to the ambient orbit vector \(-iu/(\sqrt2s)\). Therefore, for the high block \(h=(v,w)\),

\[
(\nabla F)_{hu}
=-i
\begin{pmatrix}
D/s^2\\
\sqrt d(f-3)/s^3
\end{pmatrix}\otimes1_q
=-\frac{i}{\sqrt d\,s}(F_h-3\,1_2)e_2\otimes1_q.
\tag{7}
\]

This checks source (6)–(10), including the meaning of \(u\) in the frame-derivative formula and the sign of both high-to-low entries.

## Skew logarithmic derivative

Write \(Q=F_h^{1/4}\), \(y=3^{1/4}\). Applying the divided difference of the fourth-root function to (7) gives

\[
(\nabla T)_{hu}
=-\frac{i}{\sqrt d\,s}(Q-y1)e_2\otimes1_q.
\tag{8}
\]

The formula remains valid at a coincident eigenvalue by continuity. For \(J=(\nabla T)T^{-1}\), the high-to-low entry of \(J\) is (8) divided by \(y\), whereas the adjoint of its low-to-high entry is (8) multiplied on the left by \(Q^{-1}\). Thus

\[
K_{hu}
=-\frac{i}{2\sqrt d\,s}
\left(\frac Qy+yQ^{-1}-2\,1_2\right)e_2\otimes1_q.
\tag{9}
\]

This reproduces source (11)–(12), including the order of multiplication.

The limiting matrix

\[
C_d=
\begin{pmatrix}
5/2&-3\sqrt d/(2s)\\
-3\sqrt d/(2s)&5d/(2s^2)
\end{pmatrix}
\tag{10}
\]

has positive leading diagonal and determinant \(4d/s^2>0\). It is therefore strictly positive for each fixed \(d>0\). Its off-diagonal entry is nonzero, so its two eigenvalues are distinct. For any such real symmetric \(2\times2\) matrix, the off-diagonal entry of a function of the matrix is the original off-diagonal entry times the scalar divided difference at its two eigenvalues. The strictly increasing function \(x^{1/4}\) makes \((C_d^{1/4})_{12}<0\).

Since \(R^{-2}F_h\to C_d>0\), positive powers and inverse powers in this fixed dimension give

\[
\frac{k_v(R)}{\sqrt R}
\longrightarrow
-\frac{(C_d^{1/4})_{12}}{2y\sqrt d\,s}
=\kappa_d>0.
\tag{11}
\]

In particular the \(Q^{-1}\) term in (9) is lower order. This proves source (13)–(14) without a spectator-rank-dependent continuity estimate.

## Flavor trace and remainder

In the original input coordinates, the \(k_v\) term in (9) gives diagonal entries \(i\sqrt2k_v/s\) and \(-i\sqrt2k_v/s\) in \(e_{2,1}\) and \(e_{3,3}\), respectively. The \(k_w\) term gives the same additional entry in those two positions. The remaining part of the latter term is supported in retained color \(2\). Thus the color \(1\) minus color \(3\) trace difference from this block is exactly \(2i\sqrt2k_v/s\) per spectator color.

For the first orbit column, define the color \(1\) isometry
\(c=(R e_{1,1}\otimes1_q+\beta_1)/t\), \(t=\sqrt{R^2+d}\).
Its low-color companion is \(e_{2,2}\otimes1_q\). Put \(g=t^2+1\) and

\[
u_1=\frac{tc+e_{2,2}}{\sqrt g},\qquad
v_1=\frac{c-te_{2,2}}{\sqrt g}.
\tag{12}
\]

Then \(Vu_1=-ie_{9,1}\), \(Vv_1=v_1\), and

\[
F_{u_1u_1}=R^2+2,\qquad
F_{v_1v_1}=\frac{4R^2+3d+2}{g},\qquad
(\nabla F)_{v_1u_1}
=\frac{it(R^2-1)}{\sqrt2g^{3/2}}.
\tag{13}
\]

The two-plane fourth-root calculation therefore gives exactly the \(k_1\) and \(\delta_d=2tk_1/g\) in source (15). More precisely,

\[
\lim_{R\to\infty}R^{5/2}\delta_d(R)=-\frac12.
\tag{14}
\]

The factor \(2t/g\) is important: the skew coefficient on this plane is of order \(R^{-3/2}\), but its diagonal color trace is of order \(R^{-5/2}\).

All other orbit columns have zero \(H_{jj}\), and the unused spectator complements have zero coupling in \(\nabla F\). Taking the full flavor partial trace therefore gives source (16) exactly:

\[
\overline K_{11}-\overline K_{33}
=\frac i8
\left(\frac{2\sqrt2}{s}k_v+\delta_d\right),
\qquad
\frac{\mu_d(R)}{\sqrt R}
\longrightarrow
\frac{\sqrt2\kappa_d}{4s}=\gamma_d>0.
\tag{15}
\]

This argument uses the spectator matrices only through their exact square identity; it does not assume that they commute.

As an independent arithmetic check, dense complex matrices with \(n=4,q=3,\varepsilon=0.7\) and two random unitary spectator matrices were used to reconstruct \(V,F,\nabla F\), the fourth-root derivative, and the full flavor trace. At \(R=2,10,100\), the absolute discrepancies in (15) were respectively \(5.3\cdot10^{-18}\), \(1.3\cdot10^{-16}\), and \(1.1\cdot10^{-14}\). This tests the transpose convention and noncommuting-spectator reduction. It is not the evidence for the asymptotic expander existence statement.

The complete maintained [finite check](check-adaptive-expander-derivative.py) was also inspected. It constructs the full orbit map and Kato frame, checks the Gram and normal identities, computes the full covariant derivative before its spectral fourth-root divided difference, and divides on the correct right-hand eigenvalue for \(J\). Its final tensor contraction traces both spatial and spectator flavor indices. The separate commutator Laplacian computes the sampled spectator adjoint gap. These checks cover the finite algebra claimed by the source; the script's finite positive gaps do not replace the expander theorem.

## Carrier and rank

The source uses the same original clipped carrier whose representation, Casimir, and derivative generator were checked in the preceding review. The exact pullback remains
\(U_T^*\nabla U_T=\mathsf D(J-\alpha)\).
The frame theorem gives \(\|\alpha\|\le12\pi\), uniformly in \(q,n,R\); the improved cross gap \(1+d\) only strengthens that bound. Pair creation and annihilation have zero expectation on the original fixed bidegree, whereas (15) gives passive mean expectation \(-i\ell\mu_d(R)\). The fixed fermion factor adds no derivative. Cauchy and Jensen therefore prove source (17), with the subtraction \(24\pi\) unchanged.

For \(q=\zeta n\), \(R=\sqrt n\), and \(\ell=\lfloor\zeta^2n^{3/2}\rfloor\), the retained core is exactly \(7n\). The cross gap is at least \(1+d\), while (1) gives the spectator adjoint gap \(2d(1-\rho)\). The clipped highest weight is
\(\lambda=(\ell+8q,0,\ldots,0,-\ell-8q)\), with
\(C_\lambda/n^3\to2\zeta^4\).
All assertions in source (18), including the physical full-radius bound from (4), follow.

Finally, \(\ell^2\sim\zeta^4n^3\), \(\mu_d(\sqrt n)^2\sim\gamma_d^2\sqrt n\), and \(M=(1+\zeta)n\). Dividing the source derivative lower bound by \(2Mn^2\sqrt n\) yields precisely

\[
\liminf_{n\to\infty}
\frac1{\sqrt n}\frac1{2Mn^2}
\int\|\nabla(U_T\psi_{\ell,g})\|^2\,dg
\ge\frac{\gamma_d^2\zeta^4}{2(1+\zeta)}>0,
\tag{16}
\]

which verifies source (19).

The scope qualification is essential and correctly stated. This is a pointwise obstruction for the specified uncut isometry, with both geometric gaps present. Its passive color rotation can be changed by a base-dependent unitary choice of excited carrier, and an input-section derivative can compensate it. The source neither excludes such choices nor supplies an integrated full-Hamiltonian lower bound. A carrier with an additional normal operator-norm support cutoff is also a different object. No conclusion about the prescribed thermal limits follows from this derivative obstruction alone.
