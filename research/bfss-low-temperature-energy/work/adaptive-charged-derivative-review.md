# Adaptive charged derivative review

All twenty-one equations of [adaptive-charged-derivative-obstruction.md](adaptive-charged-derivative-obstruction.md) pass this independent audit. The result concerns the derivative of the specified Kato-frame and positive-quarter-power-squeeze isometry, acting on its original charged carrier. Its rank divergence follows from a passive color rotation which survives flavor averaging. The proof does not infer divergence of the full BFSS energy or prohibit a different carrier connection.

The complete [entry](../ENTRY.md), [problem](../input/problem.md), [normal frame](normal-screen-frame.md), [normal screen](normal-screen.md), and [quadratic generator](adaptive-quadratic-generator.md), together with the representation construction in [radial screen](radial-screen-control.md#representation), were read. The source's clipped boson–fermion carrier was checked separately from its bosonic calculation.

## Frame sign

For the committed convention \(N_t=L+itJ_9\), an eigenvector of \(G=L^*L\) gives the normalized moving orbit vector

\[
w(\theta)=(\cos\theta,i\sin\theta).
\tag{1}
\]

Its Kato generator is \(w'w^*-w(w')^*=i\theta'\sigma_x\). The endpoint propagator is \(i\sigma_x\), whereas the frame uses its adjoint. Consequently, with \(U=L_8G^{-1/2}\),

\[
V=\begin{pmatrix}1-UU^*\\-iU^*\end{pmatrix}.
\tag{2}
\]

This checks the sign in source (5). A positive \(iU^*\) would give the opposite off-diagonal signs later; the source consistently uses (2).

The source matrices have mutually orthogonal orbit columns. Direct multiplication gives
\(G=\operatorname{diag}(R^2+1,2,4R^2+1,R^2,1,\ldots,1)\otimes1_q\),
and their radial trace is \(6R^2+n\). Thus source (1)–(4) are exact, including tracelessness, the cross gap, and the unit norm of the ninth-coordinate variation \(H\).

## Main plane

Use

\[
u=\frac{e_{2,1}+e_{3,3}}{\sqrt2},
\qquad
v=\frac{e_{2,1}-e_{3,3}}{\sqrt2}.
\tag{3}
\]

The second orbit column is \(\sqrt2u\), so \(Vu=-ie_{9,2}\) and \(Vv=v\). The ambient quadratic matrix \(P\) is diagonal in the spatial-color basis. The compressed eigenvalues are therefore

\[
F_{uu}=3,\qquad F_{vv}=f=\frac{5R^2+4}{2}.
\tag{4}
\]

No component outside this plane contributes to these two eigenvector equations. Since \(\partial P=0\), the covariant compression derivative is

\[
\nabla F=-V^*PLG^{-1}(\partial L)^*V
-V^*(\partial L)G^{-1}L^*PV.
\tag{5}
\]

Here \((\partial L)^*Vu=ie_2/\sqrt2\), while \((\partial L)^*Vv=0\). Also \(\langle v,Pu\rangle=-3R^2/2\). These identities give

\[
(\nabla F)_{vu}=\frac{3iR^2}{4},
\qquad
(\nabla F)_{uv}=-\frac{3iR^2}{4}.
\tag{6}
\]

This independently checks source (6)–(8), including the imaginary sign.

For \(T=F^{1/4}\), \(J=(\nabla T)T^{-1}\), \(K=(J-J^*)/2\), put \(x=f^{1/4}\), \(y=3^{1/4}\). The divided difference gives

\[
K_{vu}=K_{uv}=ik_R,\qquad
k_R=\frac{3R^2(x-y)}
{8xy(x+y)(x^2+y^2)}.
\tag{7}
\]

The original spatial-color basis therefore has diagonal entries \(+ik_R\) on \(e_{2,1}\) and \(-ik_R\) on \(e_{3,3}\). Taking the limit in (7) gives

\[
\lim_{R\to\infty}\frac{k_R}{\sqrt R}
=\frac{3}{8\,3^{1/4}(5/2)^{3/4}}
=\frac3{20}\left(\frac56\right)^{1/4}=k_*>0.
\tag{8}
\]

Thus source (9)–(11) are verified without assuming that \(F\) commutes with its derivative.

## Remaining flavor trace

The other relevant orbit column is the first. Set

\[
\begin{aligned}
g&=R^2+1,&
u_1&=\frac{R e_{1,1}+e_{2,2}}{\sqrt g},&
v_1&=\frac{e_{1,1}-R e_{2,2}}{\sqrt g},\\
x_1&=\left(\frac{4R^2+2}{R^2+1}\right)^{1/4},&
y_1&=(R^2+2)^{1/4},&
a_1&=\frac{R(R^2-1)}{\sqrt2(R^2+1)^{3/2}}.
\end{aligned}
\tag{9}
\]

The exact values are \(F_{u_1u_1}=y_1^4\), \(F_{v_1v_1}=x_1^4\), and \((\nabla F)_{v_1u_1}=ia_1\). The skew logarithmic derivative on this plane is \(ik_1\) in both off-diagonal entries, with

\[
k_1=\frac{a_1(x_1-y_1)}
{2x_1y_1(x_1+y_1)(x_1^2+y_1^2)}.
\tag{10}
\]

Returning to the original basis yields diagonal entries \(i\epsilon_R,-i\epsilon_R\), where

\[
\begin{aligned}
\epsilon_R
&=\frac{2R}{R^2+1}k_1\\
&=\frac{R^2(R^2-1)(x_1-y_1)}
{\sqrt2(R^2+1)^{5/2}
x_1y_1(x_1+y_1)(x_1^2+y_1^2)},\\
\lim_{R\to\infty}R^{5/2}\epsilon_R&=-\frac12.
\end{aligned}
\tag{11}
\]

This sharper limit proves the source's \(O(R^{-5/2})\) remainder. The diagonal variation \(H\) is zero on every other orbit column. The supports of the first and second orbit-column planes are disjoint, and \(P\) preserves each support; hence no omitted off-diagonal block can contribute to their flavor traces. Repeating all matrices on the \(q\) spectator columns and dividing by \(8q\) gives exactly

\[
\frac1{8q}\operatorname{Tr}_{\mathrm F}K
=\frac i8\operatorname{diag}
(k_R+\epsilon_R,-\epsilon_R,-k_R,0,\ldots,0).
\tag{12}
\]

This independently verifies source (12)–(13), including the cancellation of the spectator multiplicity.

As a separate arithmetic check, direct dense-matrix construction of \(V,F,\nabla F\), spectral divided differences for \(F^{1/4}\), and flavor tracing for \(n=4,q=1\) reproduces (12). The maximum entry discrepancies at \(R=2,10,100,1000\) were \(3.1\cdot10^{-18}\), \(3.9\cdot10^{-17}\), \(3.7\cdot10^{-15}\), and \(4.8\cdot10^{-12}\), respectively. This checks matrix order and signs; the asymptotic result rests on the exact formulas, not on the numerical calculation.

## Physical connection

Let \(\alpha=V^*\partial V\). A horizontally transported normal coordinate satisfies \(\partial z=-\alpha z\). For the unitary dilation
\((U_T\psi)(z)=\det_{\mathbb C}(T)\psi(Tz)\),
substitution of \(y=Tz\) after differentiating gives

\[
U_T^*\nabla U_T
=\mathsf D\big((\partial T)T^{-1}-T\alpha T^{-1}\big)
=\mathsf D\big((\nabla T)T^{-1}-\alpha\big).
\tag{13}
\]

This checks source (14). In particular, replacing the connection term by zero would not be a valid proof of the claimed actual-section derivative; keeping it as the unamplified \(-\alpha\) is exact.

The committed directional frame estimate gives
\(\|\alpha\|\le\|\partial V\|\le12\pi\)
because \(G\ge1\) and \(\|H\|_{\rm HS}=1\). The sharper value \(\|H\|_{\rm op}=1/\sqrt2\) is not needed. Therefore source (15) has no hidden factor of \(n\) or \(q\).

On the original carrier with \(\ell\) positive bosons in color \(1\) and \(\ell\) negative bosons in color \(3\), pair creation and annihilation have zero expectation because they change the bidegree. The number-preserving generator is
\(-d\Gamma_a(K-\alpha)+d\Gamma_b((K-\alpha)^{\mathsf T})\).
Common flavor averaging makes each occupied flavor's one-body density \(1_{8q}/(8q)\), without averaging color. Equation (12) consequently gives

\[
\int\langle\psi_{\ell,g},\mathsf D(J)\psi_{\ell,g}\rangle\,dg
=-\frac{i\ell}{8}(2k_R+\epsilon_R).
\tag{14}
\]

The \(\alpha\) term has absolute expectation at most \(2\ell\|\alpha\|\). For normalized vectors, Cauchy followed by Jensen gives
\(\int\|A\psi_g\|^2dg\ge|\int\langle\psi_g,A\psi_g\rangle dg|^2\).
Applying this to (13)–(14) proves source (17)–(18), with precisely the subtraction \(24\pi\) inside its positive part.

## Original clipped carrier

The normalization \(1/\ell!\) in source (16) is correct: the two independent occupied boson modes each have squared unnormalized norm \(\ell!\). Their occupied flavors are disjoint and their occupied colors differ, so both contraction-annihilation identities of the radial screen hold. Ordering color \(1\) first and color \(3\) last makes this the Cartan highest vector of signed weight \((\ell,0,\ldots,0,-\ell)\).

For the full specified input weight
\(\lambda=(\ell+8q,0,\ldots,0,-\ell-8q)\),
the radial screen's exact clipping rule at width \(8q\) gives the bosonic weight
\(\mu=(\ell,0,\ldots,0,-\ell)\)
and the fermionic weight
\(\nu=(8q,0,\ldots,0,-8q)\).
All \(8q\) positive fermion flavors can be occupied in color \(1\), and all \(8q\) negative flavors in color \(3\); these are distinct physical modes. Their tensor is the Cartan highest vector of \(\nu\) after the same color ordering. Tensoring with the bosonic highest vector therefore gives the Cartan component of \(\lambda=\mu+\nu\).

The bosonic flavor rotations commute with color, so the same statement remains true after their common flavor average. The construction acts as the identity on this fixed fermion factor, which adds no derivative contribution. Thus the example belongs to the actual clipped boson–fermion carrier, rather than merely having a numerically comparable Casimir.

The trace-normalized \(SU(n)\) Casimir is

\[
C_\lambda
=2(\ell+8q)^2+2(n-1)(\ell+8q),
\tag{15}
\]

as asserted in source (20). For its rank sequence, this is eventually less than \(32nq^2\), so the sufficient charge cap used to construct the radial screen is satisfied as well.

## Rank and scope

For fixed rational \(0<\zeta\le1/64\), set \(q=\zeta n\), \(R=\sqrt n\), \(\ell=\lfloor\zeta^2n^{3/2}\rfloor\), and \(M=n+q\). Then the radial trace is exactly \(7n\), \(G\ge1\), and \(8q\le n/4\). Equation (15) gives \(C_\lambda/n^3\to2\zeta^4\). Since the square in source (18) is asymptotic to \(k_*^2R/16\), its physical and planar normalization gives

\[
\liminf_{n\to\infty}
\frac1{\sqrt n}\frac1{2Mn^2}
\int\|\nabla(U_T\psi_{\ell,g})\|^2\,dg
\ge\frac{k_*^2\zeta^4}{32(1+\zeta)}>0.
\tag{16}
\]

This checks source (19)–(21) and its numerical coefficient. It is one unit corner direction, so the full summed derivative cannot be smaller.

The result is a pointwise obstruction to the proposed uniform derivative bound for the specified isometry on all original carrier vectors satisfying these hypotheses. The large passive expectation depends on that choice of carrier connection; an input section with a compensating derivative, or a different adaptive frame, is outside the assertion. Moreover \(B=0\) has no spectator adjoint gap for \(q>1\), so a theorem using an irreducible expander spectator is not excluded. The result gives no integrated full-Hamiltonian lower bound, no negative-energy state, and no thermal counterexample.
