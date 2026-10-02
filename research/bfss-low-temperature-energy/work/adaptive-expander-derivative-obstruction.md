# Adaptive expander derivative obstruction

The charged derivative obstruction for the prescribed imaginary-coordinate Kato frame and positive-quarter-power squeeze persists with a bounded irreducible expander spectator. The construction below has a fixed positive cross gap, a fixed positive spectator adjoint gap, and a fixed radial-core constant. Its averaged derivative energy on the original clipped carrier still grows faster than \(n^2\).

This is a pointwise statement about the specified isometry. It does not exclude another unitary choice of excited states with the same Gaussian covariance, a compensating derivative of the input section, or a different physical recovery construction. In particular the growing term is a passive color rotation, whose cancellation at a point is possible; a globally controlled cancellation requires a separate connection argument.

The complete [entry](../ENTRY.md), [problem](../input/problem.md), [normal frame](normal-screen-frame.md), and [normal screen](normal-screen.md) were read. The exact coordinate generator and clipped carrier are developed in [adaptive-quadratic-generator.md](adaptive-quadratic-generator.md) and [adaptive-charged-derivative-obstruction.md](adaptive-charged-derivative-obstruction.md). All nineteen equations, the primary expander input, physical trace compensation, and the maintained finite check passed the [independent review](adaptive-expander-derivative-review.md).

## Spectator

Fix \(\varepsilon>0\). At each sufficiently large spectator rank \(q\), choose unitaries \(U_1,U_2\) such that

\[
\Phi(K)=\frac14\sum_{a=1}^2
(U_aKU_a^*+U_a^*KU_a)
\]

has operator norm at most \(\rho<1\) on traceless matrices, with the same \(\rho\) at every rank. Such pairs exist by the Hermitian \(D=4\) theorem in Hastings, [*Random Unitaries Give Quantum Expanders*, page 2, equation (3) and the following main-result paragraph](https://arxiv.org/pdf/0706.0556). This is the same input already used in the [spectator rotor](spectator-rotor.md#expander-background).

Put

\[
\begin{aligned}
B_4&=\varepsilon\operatorname{Re}U_1,&
B_5&=\varepsilon\operatorname{Im}U_1,&
B_6&=\varepsilon\operatorname{Re}U_2,&
B_7&=\varepsilon\operatorname{Im}U_2,
\end{aligned}
\qquad B_I=0\quad(I\notin\{4,5,6,7\}).
\tag{1}
\]

These raw spectator matrices need not be traceless. Their exact scalar square identity and commutator gap are

\[
\sum_I B_I^2=d1_q,\qquad d=2\varepsilon^2>0,
\qquad
\sum_I\|[B_I,K]\|_{\rm HS}^2
\ge4\varepsilon^2(1-\rho)\|K\|_{\rm HS}^2
\quad(\operatorname{Tr}K=0).
\tag{2}
\]

Indeed \((\operatorname{Re}U)^2+(\operatorname{Im}U)^2=1\) for a unitary \(U\), and the commutator identity is the one proved in the rotor source. Also \(\|B_I\|\le\varepsilon\).

To place this tuple in the center-removed physical configuration space, set \(\tau_I=q^{-1}\operatorname{Tr}B_I\), \(B_I^0=B_I-\tau_I1_q\), \(M=n+q\), and use the actual blocks

\[
D_I=
\begin{pmatrix}
A_I-\frac qM\tau_I1_n&0\\
0&B_I^0+\frac nM\tau_I1_q
\end{pmatrix}.
\tag{3}
\]

The retained internal coordinate \(A_I\) is traceless. The full matrix \(D_I\) is traceless, the spectator adjoint gap is unchanged by scalar shifts, and the actual cross map is exactly

\[
\left(A_I-\frac qM\tau_I1_n\right)Z
-Z\left(B_I^0+\frac nM\tau_I1_q\right)
=A_I Z-ZB_I.
\tag{4}
\]

The adaptive matrix \(p=1+\sum_I A_I^2\) below uses the retained internal coordinate, as in the normal screen source. The fixed scalar centers in (3) do not alter its derivative in a traceless corner direction.

## Corner and frequency

Take the even-rank corner tuple of the charged obstruction: \(A_1\) has first four diagonal entries \(R,0,-2R,R\), followed by balanced \(+1,-1\) entries; \(A_2=E_{12}+E_{21}\), \(A_3=E_{23}+E_{32}\); all other \(A_I\) vanish. Thus the nonzero \(A\)- and \(B\)-matrices occupy disjoint spatial coordinates. Therefore

\[
\begin{aligned}
G=L^*L
&=\left(\sum_I A_I^2\right)\otimes1_q
+1_n\otimes\left(\sum_I B_I^2\right)^{\mathsf T}\\
&=\operatorname{diag}
(R^2+1+d,\,2+d,\,4R^2+1+d,\,R^2+d,\,1+d,\ldots,1+d)
\otimes1_q.
\end{aligned}
\tag{5}
\]

In particular \(G\ge1+d\). Keep

\[
p=1_n+\sum_I A_I^2,\qquad
P=1_9\otimes p\otimes1_q,\qquad
F=V^*PV,\qquad T=F^{1/4}.
\tag{6}
\]

Since \(L_9=0\), the committed Kato frame at the base point is exactly
\(V=(1-UU^*,-iU^*)^{\mathsf T}\), \(U=L_8G^{-1/2}\), with the sign derived in the preceding obstruction source. Differentiate in the same unit direction
\(\partial A_9=H=\operatorname{diag}(1,-1,0,\ldots,0)/\sqrt2\).
Again \(\partial p=0\).

## Main invariant block

All vectors in this paragraph denote isometries from \(\mathbb C^q\) into the input space of the first eight spatial coordinates. Put

\[
a=\frac{e_{2,1}+e_{3,3}}{\sqrt2}\otimes1_q,\qquad
v=\frac{e_{2,1}-e_{3,3}}{\sqrt2}\otimes1_q.
\tag{7}
\]

Let \(\beta\) be the column map whose components in spatial coordinates \(4,\ldots,7\), at corner color \(2\), are \(-B_I^{\mathsf T}\), with all other components zero. Equation (2) gives \(\beta^*\beta=d1_q\). Define \(b=\beta/\sqrt d\), \(s=\sqrt{d+2}\), and

\[
u=\frac{\sqrt2\,a+\sqrt d\,b}{s},\qquad
w=\frac{\sqrt d\,a-\sqrt2\,b}{s}.
\tag{8}
\]

The three maps \(u,v,w\) have mutually orthogonal isometric ranges. The second orbit column is \(su\), so \(Vu=-ie_{9,2}\otimes1_q\), \(Vv=v\), and \(Vw=w\).

Write \(f=(5R^2+4)/2\), \(D=-3R^2/2\). The restriction of \(F\) to the input span \((v,w,u)\) is the scalar matrix

\[
F\big|_{(v,w,u)}
=
\begin{pmatrix}
F_h(R)&0\\
0&3
\end{pmatrix}\otimes1_q,\qquad
F_h(R)=
\begin{pmatrix}
f&D\sqrt d/s\\
D\sqrt d/s&(df+6)/s^2
\end{pmatrix}.
\tag{9}
\]

This is an exact invariant block, not an asymptotic compression. The first two coordinates mix the two high-color components with the spectator column; \(P\) is scalar on that spectator column because its retained color is \(2\).

The covariant frame derivative is \(\nabla V=-LG^{-1}(\partial L)^*V\). It vanishes on \(v,w\), and equals \(-iu/(\sqrt2s)\) on \(u\). Consequently

\[
(\nabla F)_{hu}=iz_R\otimes1_q,\qquad
z_R=
\begin{pmatrix}
3R^2/(2s^2)\\
-\sqrt d(f-3)/s^3
\end{pmatrix}
=-\frac{(F_h(R)-3\,1_2)e_2}{\sqrt d\,s}.
\tag{10}
\]

Here \(h\) labels the two-dimensional high block \((v,w)\), and \(e_2=(0,1)^{\mathsf T}\) is a scalar two-vector. The remaining derivative entry is the adjoint of (10); diagonal entries of this block vanish.

## Exact skew coefficient

Put \(Q_R=F_h(R)^{1/4}\), \(y=3^{1/4}\), \(J=(\nabla T)T^{-1}\), and \(K=(J-J^*)/2\). The factor \(F_h-3\) in (10) cancels its divided difference exactly, including by continuity at a coincident eigenvalue:

\[
(\nabla T)_{hu}
=-\frac i{\sqrt d\,s}(Q_R-y1_2)e_2.
\tag{11}
\]

Multiplying on the right by \(T^{-1}\) and taking the skew part gives

\[
K_{hu}=ik(R)\otimes1_q,\qquad
k(R)=
-\frac1{2\sqrt d\,s}
\left(\frac{Q_R}{y}+yQ_R^{-1}-2\,1_2\right)e_2.
\tag{12}
\]

Let \(k_v(R)\) denote the first component of \(k(R)\). The high block has the positive leading matrix

\[
R^{-2}F_h(R)\longrightarrow
C_d=
\begin{pmatrix}
5/2&-3\sqrt d/(2s)\\
-3\sqrt d/(2s)&5d/(2s^2)
\end{pmatrix},
\qquad
\det C_d=\frac{4d}{s^2}>0.
\tag{13}
\]

Continuity of positive matrix powers in this fixed two-dimensional space proves

\[
\boxed{
\lim_{R\to\infty}\frac{k_v(R)}{\sqrt R}
=\kappa_d:=
-\frac{(C_d^{1/4})_{12}}{2y\sqrt d\,s}>0.
}
\tag{14}
\]

For positivity, the two eigenvalues of \(C_d\) are positive and distinct. The off-diagonal entry of \(C_d^{1/4}\) is the off-diagonal entry of \(C_d\) multiplied by the positive scalar divided difference of \(x^{1/4}\). It is therefore strictly negative. No estimate depending on \(q\) or on individual entries of \(U_1,U_2\) occurs in (14).

## Flavor mean

Only the difference between retained colors \(1\) and \(3\) is needed. In the original input basis, the \(k_v\) term contributes opposite diagonal entries on \(e_{2,1}\) and \(e_{3,3}\). The \(k_w\) term contributes equal entries there and hence cancels in their difference. Their combined unnormalized difference is \(2i\sqrt2\,k_v/s\) per spectator color.

The first orbit column supplies the remaining term. Its high-color component is
\(R e_{1,1}\otimes1_q+\beta_1\), where \(\beta_1\) is the same spectator column now in retained color \(1\); its norm squared is \(R^2+d\). Set

\[
\begin{gathered}
t=\sqrt{R^2+d},\qquad g=R^2+d+1,\qquad
f_1=\frac{4R^2+3d+2}{g},\\
x_1=f_1^{1/4},\qquad y_1=(R^2+2)^{1/4},\qquad
a_1=\frac{t(R^2-1)}{\sqrt2\,g^{3/2}},\\
k_1=
\frac{a_1(x_1-y_1)}
{2x_1y_1(x_1+y_1)(x_1^2+y_1^2)},\qquad
\delta_d(R)=\frac{2t}{g}k_1=O_d(R^{-5/2}).
\end{gathered}
\tag{15}
\]

These are the same two-plane divided differences as in the preceding obstruction, with the high-color norm \(R\) replaced by \(t\). The diagonal flavor trace in retained color \(1\) is \(i\delta_d(R)\) per spectator color; the opposite entry is in color \(2\). All other orbit columns have \(H_{jj}=0\). Their invariant supports are disjoint, and the normal complements of the displayed spectator columns have constant scalar \(P\) and zero coupling in \(\nabla F\).

Consequently, for the normalized flavor partial trace \(\overline K=(8q)^{-1}\operatorname{Tr}_{\mathrm F}K\),

\[
\overline K_{11}-\overline K_{33}=i\mu_d(R),\qquad
\mu_d(R)=\frac18\left(
\frac{2\sqrt2}{s}k_v(R)+\delta_d(R)\right),
\qquad
\frac{\mu_d(R)}{\sqrt R}\longrightarrow
\gamma_d:=\frac{\sqrt2\,\kappa_d}{4s}>0.
\tag{16}
\]

Thus the normalized mean is independent of spectator rank even for a noncommuting expander tuple.

## Carrier and derivative

Use exactly the clipped carrier in the preceding obstruction: \(\ell\) positive bosons in retained color \(1\), \(\ell\) negative bosons in retained color \(3\), with disjoint occupied flavor sets; tensor the fixed fermion Cartan vector of signed weight \((8q,0,\ldots,0,-8q)\). The full original charge is
\(\lambda=(\ell+8q,0,\ldots,0,-\ell-8q)\).
Let \(\psi_{\ell,g}\) denote its common bosonic flavor rotation, \(g\in U(8q)\).

The exact pullback of the normal covariant derivative is
\(U_T^*\nabla U_T=\mathsf D(J-\alpha)\),
where \(\alpha=V^*\partial V\).
The frame theorem gives \(\|\alpha\|\le12\pi\), since \(G\ge1+d\). Pair terms have zero expectation on the fixed bidegree, and (16) gives the passive mean expectation \(-i\ell\mu_d(R)\). Cauchy and Jensen therefore give

\[
\int_{U(8q)}
\|\nabla(U_T\psi_{\ell,g})\|^2\,dg
\ge
\ell^2\bigl(\mu_d(R)-24\pi\bigr)_+^2.
\tag{17}
\]

This controls the specified actual isometry, including its intrinsic connection term. The fermion factor is unchanged by the normal frame and coordinate squeeze.

For fixed rational \(0<\zeta\le1/64\), choose even ranks with \(q=\zeta n\), put \(R=\sqrt n\), \(\ell=\lfloor\zeta^2n^{3/2}\rfloor\), and \(M=n+q\). Then

\[
\sum_I\operatorname{Tr}A_I^2=7n,\qquad
G\ge1+d,\qquad
\Gamma_{B^0}\ge2d(1-\rho),\qquad
\frac{C_\lambda}{n^3}\longrightarrow2\zeta^4.
\tag{18}
\]

The physical total trace radius from (3) is also bounded:
\(\sum_I\operatorname{Tr}D_I^2
=7n+qd-(q^2/M)\sum_I\tau_I^2\le7n+qd\).
All spectator operator norms and scalar centers are bounded independently of rank.

Finally (16)–(17) imply

\[
\boxed{
\liminf_{n\to\infty}
\frac1{\sqrt n}\frac1{2Mn^2}
\int\|\nabla(U_T\psi_{\ell,g})\|^2\,dg
\ge
\frac{\gamma_d^2\zeta^4}{2(1+\zeta)}>0.
}
\tag{19}
\]

This disproves a rank-uniform derivative-error bound for the prescribed Kato-frame and positive-quarter-power-squeeze construction based only on the displayed core, cross gap, spectator gap, and input Casimir scaling. The counterexample is pointwise in the base and concerns the uncut Gaussian carrier. It does not by itself give an integrated full-Hamiltonian lower bound or a statement about a carrier modified to satisfy an operator-norm support cutoff.

The Gaussian vacuum derivative remains compatible with the positive bound in [adaptive-normal-vacuum.md](adaptive-normal-vacuum.md). The divergence in (19) is carried by an excited color rotation. Allowing a base-dependent unitary before the squeeze changes that rotation while preserving the covariance; this source does not exclude that freedom or settle the curvature needed to use it globally.

## Finite check

The reproducible [matrix check](check-adaptive-expander-derivative.py), run with \(\texttt{uv run}\), independently constructs the full rectangular orbit map, its exact Kato frame, the full compressed \(F\), and its covariant logarithmic derivative before taking the flavor trace. At corner rank \(6\), spectator ranks \(2,3\), amplitudes \(2,7,31\), and \(\varepsilon=0.3,1\), all twelve noncommuting spectator cases agree with the exact formula (16); the maximum absolute difference was \(7.272\cdot10^{-15}\). The sampled spectator adjoint gaps are positive. These finite checks test the block reduction and signs; uniform expander existence and the rank asymptotic follow from the analytic arguments above.
