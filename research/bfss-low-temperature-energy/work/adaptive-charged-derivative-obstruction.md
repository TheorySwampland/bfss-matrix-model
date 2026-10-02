# Adaptive charged derivative obstruction

The imaginary-coordinate Kato frame followed by the positive-quarter-power squeeze can have a large derivative on the original charged screen, even on a fixed radial core and with a fixed positive cross gap. The example below uses \(B=0\), so it does not have a spectator adjoint gap. Its conclusion is a limitation of a proposed derivative estimate from the radial core, cross gap, and input Casimir alone. It is not a statement about the full BFSS heat trace or about every possible adaptive frame.

The complete [entry](../ENTRY.md), [problem](../input/problem.md), [normal frame](normal-screen-frame.md), [normal screen](normal-screen.md), and [radial screen](radial-screen-control.md) were read. The coordinate-generator convention is that of [adaptive-quadratic-generator.md](adaptive-quadratic-generator.md). All twenty-one equations and the exact clipped-carrier realization passed the [independent review](adaptive-charged-derivative-review.md).

## Radial family

Take even \(n\ge6\), \(q\ge1\), and \(R\ge2\). In the first four corner colors put

\[
A_1=\operatorname{diag}(R,0,-2R,R),\qquad
A_2=E_{12}+E_{21},\qquad
A_3=E_{23}+E_{32}.
\tag{1}
\]

Append equally many \(+1\) and \(-1\) entries to \(A_1\) in the remaining \(n-4\) colors. The other entries of \(A_2,A_3\), and all of \(A_4,\ldots,A_9\), are zero. All nine matrices are traceless Hermitian. Set \(B_I=0\) on the spectator block. On \(W=M_{n,q}(\mathbb C)\), let \(L_I Z=A_I Z\). Then

\[
\begin{aligned}
G=L^*L
&=\operatorname{diag}
(R^2+1,\,2,\,4R^2+1,\,R^2,\,1,\ldots,1)\otimes1_q
\ge1,\\
\sum_I\operatorname{Tr}A_I^2&=6R^2+n.
\end{aligned}
\tag{2}
\]

Use the actual compressed frequency from the normal screen with \(\omega=\kappa=1\):

\[
p=1_n+\sum_I A_I^2,\qquad
P=1_9\otimes p\otimes1_q,\qquad
F=V^*PV,\qquad
T=F^{1/4}.
\tag{3}
\]

The letter \(T\) here denotes the positive coordinate-dilation matrix, not the Kato propagator. The section in the normal fiber is obtained by applying \(U_T\) to a fixed input oscillator vector, where
\((U_T\psi)(z)=\det(T)\psi(Tz)\).

Differentiate in the single unit Hilbert–Schmidt direction

\[
\partial A_9=H,\qquad
H=\frac1{\sqrt2}\operatorname{diag}(1,-1,0,\ldots,0).
\tag{4}
\]

Since \(A_9=0\), this direction has \(\partial p=0\).

## Exact Kato frame at the base point

Write \(L_8=(L_1,\ldots,L_8)^{\mathsf T}\), \(U=L_8G^{-1/2}\), so \(U^*U=1\). For the committed frame convention \(N_t=L+itJ_9\), the imaginary-coordinate Kato construction at \(A_9=0\) gives exactly

\[
V=
\begin{pmatrix}
1-UU^*\\
-iU^*
\end{pmatrix}.
\tag{5}
\]

To check the sign as well as the range, diagonalize \(G\). On the two-plane spanned by \(Ue\) and \(J_9e\), the normalized moving orbit vector is \((\cos\theta,i\sin\theta)\). The Kato generator is \(i\dot\theta\,\sigma_x\), so its endpoint propagator is \(i\sigma_x\). The normal frame is the adjoint endpoint applied to the first eight coordinates, giving \(-i\sigma_x\) on that plane. The orthogonal complement is fixed. This proves (5).

Let \(e_{I,j}\) denote an input spatial-color basis vector, suppressing a spectator index. The formulas below repeat identically on all \(q\) spectator colors. For the second orbit column define

\[
u=\frac{e_{2,1}+e_{3,3}}{\sqrt2},\qquad
v=\frac{e_{2,1}-e_{3,3}}{\sqrt2}.
\tag{6}
\]

Then \(Vu=-i e_{9,2}\), \(Vv=v\), and these are eigenvectors of the compressed \(F\):

\[
F u=3u,\qquad
F v=fv,\qquad f=\frac{5R^2+4}{2}.
\tag{7}
\]

The normal covariant derivative of \(V\) is
\(\nabla V=-LG^{-1}(\partial L)^*V\).
It gives \(\nabla Vv=0\) and
\(\nabla Vu=-iL e_2/(2\sqrt2)\).
Consequently

\[
(\nabla F)_{vu}=\frac{3iR^2}{4},\qquad
(\nabla F)_{uv}=-\frac{3iR^2}{4}.
\tag{8}
\]

All eigenvectors in (7) are input-frame vectors; no replacement of the moving normal space by a constant normal space is made.

## Logarithmic derivative

Set

\[
J=(\nabla T)T^{-1},\qquad
K=\frac{J-J^*}{2}.
\tag{9}
\]

For positive fourth roots \(x=f^{1/4}\), \(y=3^{1/4}\), the divided difference of \(s^{1/4}\) is
\(\big[(x+y)(x^2+y^2)\big]^{-1}\).
Equations (7)–(8) therefore give, on the ordered basis \((v,u)\),

\[
K_{vu}=K_{uv}=ik_R,\qquad
k_R=\frac{3R^2(x-y)}
{8xy(x+y)(x^2+y^2)}.
\tag{10}
\]

Thus, in the original input spatial-color basis, this contribution to \(K\) is \(+ik_R\) on \(e_{2,1}\), \(-ik_R\) on \(e_{3,3}\), and zero on the complementary direction. In particular,

\[
\lim_{R\to\infty}\frac{k_R}{\sqrt R}
=k_*:=\frac3{20}\left(\frac56\right)^{1/4}>0.
\tag{11}
\]

There is just one further orbit-column contribution to the diagonal flavor trace in direction (4), since \(H\) is supported on colors \(1,2\). It can be computed explicitly. Put

\[
\begin{gathered}
s=\sqrt{R^2+1},\qquad
u_1=\frac{R e_{1,1}+e_{2,2}}s,\qquad
v_1=\frac{e_{1,1}-R e_{2,2}}s,\\
f_1=\frac{4R^2+2}{R^2+1},\qquad
x_1=f_1^{1/4},\qquad y_1=(R^2+2)^{1/4},\\
d_1=\frac{R(R^2-1)}{\sqrt2(R^2+1)^{3/2}},\qquad
k_1=\frac{d_1(x_1-y_1)}
{2x_1y_1(x_1+y_1)(x_1^2+y_1^2)},\qquad
\epsilon_R=\frac{2R}{R^2+1}k_1.
\end{gathered}
\tag{12}
\]

Here \(Vu_1=-ie_{9,1}\), \(Vv_1=v_1\), the two \(F\)-eigenvalues are \(R^2+2,f_1\), and
\((\nabla F)_{v_1u_1}=id_1\).
The same divided-difference calculation gives \(K_{v_1u_1}=K_{u_1v_1}=ik_1\). Returning to \(e_{1,1},e_{2,2}\) yields diagonal entries \(i\epsilon_R,-i\epsilon_R\). In particular
\(\epsilon_R=O(R^{-5/2})\).

The two displayed planes are orthogonal and invariant under \(F\). The diagonal direction \(H\) maps the ninth-coordinate color \(j\) only into orbit column \(j\); it cannot couple these planes to each other. The other orbit columns have \(H_{jj}=0\). Therefore the normalized partial trace over the full \(r=8q\) input flavors is exactly

\[
\boxed{
\overline K:=\frac1{8q}\operatorname{Tr}_{\mathrm F}K
=\frac i8\operatorname{diag}
(k_R+\epsilon_R,\,-\epsilon_R,\,-k_R,\,0,\ldots,0).
}
\tag{13}
\]

The factor \(q\) cancels in this flavor mean. The large term is a color rotation and survives common flavor averaging.

## Actual section derivative

Let \(\alpha=V^*\partial V\) be the connection matrix of the actual Kato frame. In frame coordinates the normal covariant derivative on wavefunctions is \(\partial-\mathsf D(\alpha)\), where \(\mathsf D\) is the anti-self-adjoint coordinate generator. Conjugating by \(U_T\) gives exactly

\[
U_T^*\nabla U_T
=\mathsf D\big((\partial T)T^{-1}-T\alpha T^{-1}\big)
=\mathsf D(J-\alpha).
\tag{14}
\]

The last equality uses \(\nabla T=\partial T+[\alpha,T]\). It is important that the intrinsic connection occurs as the unamplified term \(-\alpha\) in (14). The global derivative theorem for the Kato frame, together with \(G\ge1\) and \(\|H\|_{\rm HS}=1\), implies the uniform bound

\[
\|\alpha\|\le\|\partial V\|\le12\pi.
\tag{15}
\]

Choose distinct input flavors \(f_+,f_-\), with \(f_+\) among the first four spatial species and \(f_-\) among the last four. The original normalized bosonic vector is

\[
\psi_\ell
=\frac{(a_{1,f_+}^\dagger)^\ell
(b_{3,f_-}^\dagger)^\ell}{\ell!}|0\rangle,
\qquad \ell\ge1.
\tag{16}
\]

This has the positive and negative partitions \((\ell),(\ell)\), total bosonic degree \(2\ell\), zero relative \(U(1)\) charge, and lies in the Cartan component with signed highest weight \((\ell,0,\ldots,0,-\ell)\), after a color permutation. Both contraction-annihilation identities in the radial screen source hold: the occupied flavors are disjoint and the occupied positive and negative colors are orthogonal.

The vector can also be placed in precisely the clipped boson–fermion carrier of that source. Take the input highest weight \(\lambda=(\ell+8q,0,\ldots,0,-\ell-8q)\). Its bosonic part is the partition pair just displayed, and its clipped fermionic part has signed weight \((8q,0,\ldots,0,-8q)\). Occupying all \(8q\) fundamental fermion flavors in color \(1\), and all \(8q\) antifundamental flavors in color \(3\), gives the corresponding Cartan vector after the same color permutation. Tensor this fixed physical fermion vector with (16). The normal frame and coordinate dilation act identically on the fermions, so every derivative computation below is unchanged.

Let \(g\in U(8q)\) act on the positive oscillators by \(g\) and on the negative oscillators by \(\overline g\), and write \(\psi_{\ell,g}\) for this common flavor rotation. The expectation of the pair creation and annihilation part of \(\mathsf D(J-\alpha)\) vanishes on its fixed bidegree. Its number-preserving part is
\(-d\Gamma_a(K-\alpha)+d\Gamma_b((K-\alpha)^{\mathsf T})\).
Using (13) and Haar averaging, its \(K\) contribution has expectation

\[
\int
\langle\psi_{\ell,g},\mathsf D(J)\psi_{\ell,g}\rangle\,dg
=-\frac{i\ell}{8}(2k_R+\epsilon_R).
\tag{17}
\]

The absolute value of the corresponding \(\alpha\) contribution is at most \(2\ell\|\alpha\|\). Jensen's inequality and (14)–(17) give the actual covariant derivative lower bound

\[
\boxed{
\int\|\nabla(U_T\psi_{\ell,g})\|^2\,dg
\ge
\ell^2\left(
\frac{2k_R+\epsilon_R}{8}-24\pi
\right)_+^2.
}
\tag{18}
\]

This bound uses the original fixed Schur carrier and the exact squeeze. It does not assign its old Casimir to the squeezed state.

## Rank consequence

Fix a rational \(0<\zeta\le1/64\), take even ranks along a sequence for which \(q=\zeta n\) is integral, and choose

\[
R=\sqrt n,\qquad
\ell=\left\lfloor\zeta^2 n^{3/2}\right\rfloor,\qquad
M=n+q.
\tag{19}
\]

Then \(8q\le n/4\), the cross gap is at least one, and the radial core is exactly \(\sum_I\operatorname{Tr}A_I^2=7n\). For the original clipped boson–fermion carrier just specified, the Casimir is

\[
C_\lambda=2(\ell+8q)^2+2(n-1)(\ell+8q),\qquad
\lim_{n\to\infty}\frac{C_\lambda}{n^3}=2\zeta^4.
\tag{20}
\]

Thus its rank and charge scaling is the same type of scaling sought in the partial-screen recovery argument. However (11), (18), and the physical kinetic coefficient imply

\[
\liminf_{n\to\infty}
\frac1{\sqrt n}\,
\frac1{2Mn^2}
\int\|\nabla(U_T\psi_{\ell,g})\|^2\,dg
\ge
\frac{k_*^2\zeta^4}{32(1+\zeta)}>0.
\tag{21}
\]

In particular the normalized derivative contribution is unbounded in rank for every fixed \(\zeta\) in this range. Since this is one unit corner derivative, the full summed corner derivative is at least as large.

The example rules out a rank-uniform estimate for this particular frame and squeeze based solely on the radial-core constant, the cross gap, and \(C_\lambda/n^3=O(\zeta^4)\). In particular it rules out a proposed bound of the form
\(C[nq+nq/c+C_\lambda/(qc)]\)
for its physical averaged derivative energy under only those hypotheses: the proposed right side is \(O_\zeta(n^2)\), while (21) grows faster.

The tuple \(B=0\) has zero spectator adjoint gap for \(q>1\). Consequently (21) does not rule out a more restrictive theorem that uses an irreducible expander spectator, an additional color-amplitude correlation bound on the input corner state, or a different adaptive frame. It also does not prohibit an input section whose own derivative is chosen to compensate the induced color rotation. It identifies a failure of the uniform derivative error bound for this prescribed isometry on all admissible fixed input carrier vectors.
