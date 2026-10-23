# Finite balanced transport square

The complete supercharge defect of a finite balanced Moreau transport has a rank-uniform radius-weighted bound in the original physical Gibbs state. A positive mixture of coherent widths controls the nonlinear coefficient produced by the inverse coordinate map. Combining that estimate with the exact half-density kinetic formula retains every Jacobian and frame term.

The result gives a genuine finite-energy, entropy-preserving transport comparison. It does not yet prove the signed infrared pressure bound: the variational energy contains an unweighted supercharge cross correlation. Its infinitesimal form is identified below, together with the already integrable mass-approximation error.

## Field and map

Use the fixed-width field of [coherent weighted supercharge](coherent-weighted-supercharge.md),

\[
B=B_\sigma=e^{\sigma^2\Delta/4}B_0,
\qquad H=DB,
\qquad B_0=(1+\lambda)\nabla\Phi_\lambda,
\qquad \lambda\ge3,
\qquad \sigma^2=\frac aN.
\tag{1}
\]

Write \(L=(1+\lambda)/\lambda\le4/3\), so \(0\le H\le LI\). The residual \(r_B=I-B\) is 1-Lipschitz, and both fields are odd and equivariant. The Gaussian variance in each real coordinate is \(\sigma^2/2\).

For \(t\ge1\), set

\[
u=t^{-1/2},\qquad \alpha=t-u,\qquad
S(Y)=uY+\alpha B(Y),\qquad R=S^{-1},
\qquad
A(Y)=DS(Y)=uI+\alpha H(Y),
\qquad \Lambda=u+\alpha L.
\tag{2}
\]

Thus \(uI\le A\le\Lambda I\), and \(S,R\) are global smooth equivariant diffeomorphisms. Let \(J=\det A\), \(b=\nabla_Y\log J\). Use the physical half-density unitary convention

\[
(U_R\psi)(Y)=J(Y)^{1/2}\psi(S(Y)).
\tag{3}
\]

It maps the original input coordinate \(X=S(Y)\) to the output coordinate \(Y=R(X)\), acts trivially on fermion indices, and preserves the singlet Hilbert space. Unitary conjugation preserves the density spectrum and its von Neumann entropy exactly.

## Exact supercharge defect

Write the original supercharge as

\[
Q_\nu=\frac1{\sqrt N}c_\nu\cdot p+L_\nu(X),
\qquad
\{c_{A,\nu},c_{B,\nu}\}=\delta_{AB}.
\tag{4}
\]

With \(Y=R(X)\), the kinetic pullback is

\[
U_R^*Q_{{\rm kin},\nu}U_R
=\frac1{\sqrt N}c_\nu\cdot
\left[A(Y)p_X-\frac i2b(Y)\right].
\tag{5}
\]

At this same point put \(r=r_B(Y)=Y-B(Y)\), so \(X=tB(Y)+ur\). Quadratic polarization of \(L_\nu\), using \(tu^2=1\), gives

\[
L_\nu(Y)=uL_\nu(X)
+\alpha\left[u^2L_\nu(r)-u^{-1}L_\nu(B(Y))\right].
\tag{6}
\]

Consequently the exact finite identity is

\[
\boxed{
U_R^*Q_\nu U_R=uQ_\nu+\alpha\mathscr D_\nu,
\qquad
\mathscr D_\nu=\mathscr K_\nu+\mathscr P_\nu,}
\tag{7}
\]

where

\[
\begin{aligned}
\mathscr K_\nu
&=\frac1{\sqrt N}c_\nu\cdot
\left[H(Y)p_X-\frac i{2\alpha}b(Y)\right]
=K_{H\circ R,\nu},\\
\mathscr P_\nu
&=u^2L_\nu(r_B(Y))-u^{-1}L_\nu(B(Y)).
\end{aligned}
\tag{8}
\]

The first equality is interpreted by continuity at \(\alpha=0\). The notation \(K_M\) means the fully symmetrized coefficient operator, even when \(M\) is not a Hessian in the input coordinate. In fact
\(\operatorname{div}_X H(RX)=b(RX)/\alpha\); the chain rule and Hessian symmetry prove this equality. Thus (8) contains its complete symmetric connection.

## Positive estimate for the finite coefficient

Put

\[
M(Y)=H(Y)(uI+\alpha H(Y))^{-1}.
\]

The exact half-density covariance of first-order operators gives

\[
\boxed{
U_R\mathscr K_\nu U_R^*=K_{M,\nu}.}
\tag{9}
\]

This identity includes the divergence term. It is not a principal-symbol substitution. The nonlinear coherent estimate in [coherent resolvent transport](coherent-resolvent-transport.md) proves

\[
\boxed{
\|K_{M,\nu}\xi\|^2
\le\frac{L^2}{u^2}
\left[q_T[\xi]
+\frac{\Lambda}{u}\frac{D}{4N\sigma^2}\|\xi\|^2\right],
\qquad D=9(N^2-1).}
\tag{10}
\]

For orientation, its positive representation expands the matrix resolvent in powers of \(I-H/L\). A product of \(k+1\) independent Gaussian averages is a Gaussian average at width \(\sigma/\sqrt{k+1}\) of a real matrix symbol of norm at most \(L\). A geometric mixture of the corresponding coherent isometries has mean \(k+1=\Lambda/u\). The pointwise CAR square then proves (10) without an additional Clifford-dimension factor.

The fixed-width Jacobian estimate, with the variance convention in (1), is

\[
|b(Y)|^2\le\frac{2\alpha^2L^2D}{u^2\sigma^2}.
\tag{11}
\]

The exact inverse kinetic form therefore gives, for every input vector \(\phi\in H^1\),

\[
q_T[U_R\phi]
\le2\Lambda^2q_T[\phi]
+\frac{\alpha^2L^2D}{2Nu^2\sigma^2}\|\phi\|^2.
\tag{12}
\]

Here all derivatives are ambient Cartesian derivatives. Apply (10) to \(\xi=U_R\phi\), use (9), and then (12):

\[
\boxed{
\|\mathscr K_\nu\phi\|^2
\le\frac{2L^2\Lambda^2}{u^2}q_T[\phi]
+\left[\frac{\alpha^2L^4}{2u^4}
+\frac{L^2\Lambda}{4u^3}\right]
\frac{D}{N\sigma^2}\|\phi\|^2.}
\tag{13}
\]

Thus the finite coefficient is estimated directly in the input state. No energy estimate for a transported Gibbs replacement is required.

## Complete finite square

Equivariant Lipschitz maps obey \(V(F(X))\le\operatorname{Lip}(F)^4V(X)\). Since \(\operatorname{Lip}(R)\le u^{-1}\), \(\operatorname{Lip}(r_B)\le1\), and \(\operatorname{Lip}(B)\le L\), the multiplication part satisfies

\[
\begin{aligned}
\frac1{16}\sum_\nu\|\mathscr P_\nu\phi\|^2
&\le2u^4\langle V(r_B(RX))\rangle_\phi
+2u^{-2}\langle V(B(RX))\rangle_\phi\\
&\le2(1+L^4u^{-6})\langle V(X)\rangle_\phi.
\end{aligned}
\tag{14}
\]

The norm-square triangle inequality and (13)–(14) prove the full form estimate

\[
\boxed{
\frac1{16}\sum_\nu\|\mathscr D_\nu\phi\|^2
\le C_Tq_T[\phi]+C_V\langle V\rangle_\phi
+C_A\frac{D}{N\sigma^2}\|\phi\|^2,}
\tag{15}
\]

with explicit constants

\[
C_T=\frac{4L^2\Lambda^2}{u^2},\qquad
C_V=4(1+L^4u^{-6}),\qquad
C_A=\frac{\alpha^2L^4}{u^4}+\frac{L^2\Lambda}{2u^3}.
\tag{16}
\]

These constants are uniform in rank and bounded when \(t\) ranges over a fixed compact subset of \([1,\infty)\). Formula (15) controls the complete square; no separate curvature potential remains.

## Actual weighted form

Let \(\rho=\rho_{\beta,s}\) be the original physical Gibbs state, \(u_E=N^{-2}\langle H_s\rangle\), and \(g_R=f_R/\sqrt W\) as in [coherent weighted supercharge](coherent-weighted-supercharge.md). Its actual-state input is

\[
\langle g_RTg_R\rangle+\langle g_R^2V\rangle
\le E_R:=\frac{u_E}{R^2}+\frac8R+\frac{C_\chi}{N^4R^4},
\qquad
\langle g_R^2\rangle\le\frac1{N^2R^2}.
\tag{17}
\]

This combines the original supersymmetric energy with the Yukawa bound and the exact localization cost. It does not use separate unweighted component-energy estimates.

Apply (15) to \(g_R\) times the Gibbs eigenvectors. With \(C_*=\max(C_T,C_V)\) and \(\sigma^2=a/N\),

\[
\boxed{
\frac1{16}\sum_\nu\|\mathscr D_\nu g_R\|_\rho^2
\le C_*E_R+\frac{9C_A}{aR^2}.}
\tag{18}
\]

The same bound, up to a constant and another \(O_\chi(N^{-4}R^{-4})\) term, holds for \(g_R\mathscr D_\nu\): the only reordering commutator is
\(-iN^{-1/2}c_\nu\cdot H(RX)\nabla g_R\).
Every potential term commutes with \(g_R\).

The statewise extension also holds. For any physical density \(\varrho\) of finite \(H_s\) energy, replace \(E_R\) by
\(2u_\varrho/R^2+8/R+C_\chi/(N^4R^4)\), using the supercharge localization argument in the linked weighted note. No stationarity of \(\varrho\) is needed for this version.

For fixed \(a=1\), the actual logarithmic energy bound and \(R^2=s^{-\delta}\), \(0<\delta<1\), make (18) vanish and remain integrable after division by \(s\), uniformly in rank and in bounded transport parameters. Decreasing widths \(a=s^\kappa\), \(0<\kappa<\delta<1\), also work. The finite map has therefore inherited the weighted bound previously proved only for the infinitesimal slow operator.

## Mass and entropy

The source approximation also controls the finite mass defect. The unsmoothed residual \(r_0=I-B_0\) is homogeneous of degree one. At \(Y=RX\),

\[
Y=\frac Xt+\frac\alpha t r_B(Y).
\]

The 1-Lipschitz residual, together with this homogeneity before convolution, gives

\[
|r_B(Y)|
\le\frac1u|r_{t\sigma}(X)|
\le\frac1u
\sqrt{d_{\mathcal M}(X)^2+\frac{Dt^2\sigma^2}{2}},
\qquad |Y|\le\frac{|X|}{u}.
\tag{19}
\]

Let \(e=d_{\mathcal M}(X)^2/(2N)\) and \(h=D\sigma^2/(4N)=Da/(4N^2)\). Expanding \(X=tY-\alpha r_B(Y)\) proves

\[
\boxed{
\frac{s[t^2W(RX)-W(X)]}{N^2}
\le\frac{2st\alpha}{u^2}
\sqrt{w(X)[e(X)+t^2h]}.}
\tag{20}
\]

In the original Gibbs state, the right side per unit small \(\alpha\) is bounded by

\[
C_I\left[
s^{1/17496}\ell(s)^{1-1/17496}
+\sqrt a\,\sqrt{s\ell(s)}
\right],
\qquad \ell(s)=\log(e/s),
\tag{21}
\]

on bounded transport-parameter intervals. It is integrable after division by \(s\) for the widths used above. This retains the actual squared-mass comparison from \(s\) to \(t^2s\).

Because (3) is a physical unitary,

\[
S_{\rm vN}(U_R\rho U_R^*)=S_{\rm vN}(\rho).
\tag{22}
\]

There is no classical Jacobian entropy term. The Jacobian contribution to kinetic energy has already been included in (11)–(13).

## Variational pressure and remaining correlation

Set

\[
u_0=\frac{\langle H_0\rangle}{N^2},\qquad
d_t^2=\frac1{16N^2}\sum_\nu\|\mathscr D_\nu\|_\rho^2,\qquad
c_t=\frac1{16N^2}\sum_\nu
\operatorname{Re}\operatorname{Tr}(\rho Q_\nu\mathscr D_\nu),
\]

and
\(\mathfrak m_t=s\langle t^2W(RX)-W(X)\rangle/N^2\).
The exact physical square identity (7) gives the energy change

\[
\boxed{
\Delta\mathcal E_t
:=\frac{\operatorname{Tr}(H_{t^2s}U_R\rho U_R^*)
-\operatorname{Tr}(H_s\rho)}{N^2}
=(u^2-1)u_0+2u\alpha c_t+\alpha^2d_t^2+\mathfrak m_t.}
\tag{23}
\]

All terms are finite at positive mass. The two unitary trials give a genuine two-sided Gibbs variational interval:

\[
\boxed{
-\beta N^2\Delta\mathcal E_t
\le\log Z_{\beta,t^2s}-\log Z_{\beta,s}
\le
\beta\left\langle
U_RH_sU_R^*-H_{t^2s}
\right\rangle_{\rho_{\beta,t^2s}}.}
\tag{24}
\]

The reverse trial has finite energy by the same global derivative and multiplication bounds. This interval retains both the actual entropy and kinetic transformation. It is not yet a rank-uniform infrared pressure estimate, because its endpoints contain unweighted energy correlations.

For example, (15) supplies the coarse finite bound

\[
d_t^2\le C_*\left[u_0+8\langle\sqrt w\rangle\right]
+\frac{9C_A}{a},
\qquad
|c_t|\le\sqrt{u_0}\,d_t.
\tag{25}
\]

The first inequality uses \(T+V=H_0-\mathcal F\), not a separate component-energy theorem. Nevertheless the \(\langle\sqrt w\rangle\) term does not have the needed logarithmic-mass integrability. The sharper weighted bound (18) does not control \(c_t\): removing \(W^{-1/2}\) from that bound requires an additional growing-radius correlation.

This obstruction is explicit in the infinitesimal limit. Let \(Q_{\rm s}\) be the operator (12) of the weighted note and define

\[
c_0=\frac1{16N^2}\sum_\nu
\operatorname{Re}\langle Q_\nu Q_{{\rm s},\nu}\rangle.
\]

For the gradient velocity \(v=(3B-X)/2\) and \(G_v=\{v,p\}/2\), the exact identities are

\[
i[Q_\nu,G_v]=-\frac12Q_\nu+\frac32Q_{{\rm s},\nu},
\qquad
3c_0-u_0=\frac{s}{2N}
\left\langle3X\cdot B-|X|^2\right\rangle.
\tag{26}
\]

The second follows from actual Gibbs stationarity, including the regulator commutator. Writing
\(\theta_B=\langle X\cdot B\rangle/(2N)\), it becomes

\[
\boxed{
\beta\langle w\rangle
=\frac{\beta}{2s}(3c_0-u_0)
+\frac{3\beta}{2}(\langle w\rangle-\theta_B),
\qquad
|\langle w\rangle-\theta_B|
\le\sqrt{\langle w\rangle\langle e+h\rangle}.}
\tag{27}
\]

The final term is the established rank-uniform mass-integrable source error. At two temperatures, the remaining signed quantity is therefore the difference of \(\beta(3c_0-u_0)\). Equations (18) and (27) do not prove that cancellation; (26) alone would only restate the hypervirial relation. The finite coherent theorem removes the transport-domain and curvature losses, while leaving this specific unweighted signed correlation as the pressure/current task.
