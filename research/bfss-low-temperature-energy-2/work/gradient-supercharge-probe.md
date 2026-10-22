# Gradient supercharge probe

A weighted odd supercharge probe exposes a fermionic curl that is absent for ordinary dilation. The full-inertia vector field used in the [interacting mass response](interacting-mass-response.md) has an uncontrolled curl. A different vector field, defined through bosonic gradient flow, removes this curl while retaining the exact radius force identity. Its Hessian, however, is not controlled by the available local inertia resolvent. These are compact-core algebraic results and a smooth finite-dimensional construction; no interacting Gibbs bound follows.

## Odd probe identity

Use the [normalization](normalization.md) of the supercharges,

\[
Q_\alpha=N^{-1/2}P_i^a\Gamma^i_{\alpha\beta}\psi_\beta^a
+\frac{\sqrt N}{2}f_{abc}x_i^bx_j^c
\Gamma^{ij}_{\alpha\beta}\psi_\beta^a,
\qquad \Gamma^{ij}=\tfrac12[\Gamma^i,\Gamma^j].
\tag{1}
\]

Let \(v=(v_i^a)\) be a smooth real gauge-equivariant vector field. On the invariant compactly supported smooth core define

\[
C_{v,\alpha}=\sqrt N\,v_i^a\Gamma^i_{\alpha\beta}\psi_\beta^a,
\qquad
G_v=\frac12\sum_{i,a}(v_i^aP_i^a+P_i^av_i^a).
\tag{2}
\]

The CAR imply \(C_{v,\alpha}^2=N|v|^2/2\). Direct multiplication gives

\[
\{Q_\alpha,C_{v,\alpha}\}
=G_v+R_{v,\alpha}
+Nf_{abc}x_i^bx_j^cv_j^a\Gamma^i_{\alpha\alpha},
\tag{3}
\]

where

\[
R_{v,\alpha}
=-\frac i2\sum_{i,j,a,b,\beta,\gamma}
\Gamma^i_{\alpha\beta}\Gamma^j_{\alpha\gamma}
(\partial_{ia}v_j^b)
[\psi_\beta^a,\psi_\gamma^b].
\tag{4}
\]

For the kinetic part, the CAR scalar term is \(-i\operatorname{div}v/2\), producing \(G_v\). For the potential part use \(\Gamma^{ij}\Gamma^k=\Gamma^{ijk}+\delta_{jk}\Gamma^i-\delta_{ik}\Gamma^j\); the real antisymmetric matrix \(\Gamma^{ijk}\) has zero diagonal. Averaging over \(\alpha\) removes the last term of (3), since \(\operatorname{tr}\Gamma^i=0\). Thus

\[
\frac1{16}\sum_{\alpha=1}^{16}\{Q_\alpha,C_{v,\alpha}\}
=G_v+R_v,
\qquad
R_v=-\frac i{32}
\sum_{i,j,a,b,\beta,\gamma}
(\Gamma^i\Gamma^j)_{\beta\gamma}
(\partial_{ia}v_j^b)
[\psi_\beta^a,\psi_\gamma^b].
\tag{5}
\]

Only the antisymmetric part of the configuration-space Jacobian contributes. Equivalently, with \(\Omega_{ia,jb}=\partial_{ia}v_j^b-\partial_{jb}v_i^a\), replace \(\partial_{ia}v_j^b\) in (5) by \(\Omega_{ia,jb}/2\).

If \(v=\nabla\Phi\), then every \(R_{v,\alpha}\) vanishes, since the Jacobian is symmetric. If \(\Phi\) is also gauge invariant, its gradient is orthogonal to the gauge orbit:

\[
\sum_{j,a,c}f_{abc}x_j^cv_j^a=0
\qquad\text{for every }b.
\tag{6}
\]

In that case the remaining potential term in (3) vanishes as well, and

\[
\boxed{\{Q_\alpha,C_{\nabla\Phi,\alpha}\}=G_{\nabla\Phi}}
\qquad(\alpha=1,\ldots,16).
\tag{7}
\]

## Full-inertia curl

For the previously proposed field \(v_i=(\mathcal I_X+s)^{-1}X_i\), the curl in (5) cannot be bounded pointwise by the available resolvent trace. Work at \(N=2\), with \(t_a=\sigma_a/\sqrt2\), and set

\[
X_1=a t_1,\qquad X_2=b t_2,\qquad X_3=\cdots=X_9=0,
\quad A=2b^2+s,\quad B=2a^2+s.
\tag{8}
\]

Then

\[
\Omega_{11,22}=4ab(A^{-2}-B^{-2}),
\qquad \Omega_{21,12}=0.
\tag{9}
\]

The second identity follows because both crossed derivatives are \(2ab/(AB)\). In particular, the component of \(R_v\) proportional to the color pair \((1,2)\) and the spin matrix \(\Gamma^{12}\) is

\[
-\frac{i\Omega_{11,22}}{16}
\sum_{\beta,\gamma}\Gamma^{12}_{\beta\gamma}
\psi_\beta^1\psi_\gamma^2.
\tag{10}
\]

Distinct Clifford bilinears are orthogonal for normalized fermion trace. Since \(\|\Gamma^{12}\|_{\mathrm{HS}}^2=16\), the operator in (10) has normalized Hilbert–Schmidt norm \(|\Omega_{11,22}|/8\). Consequently \(\|R_v\|\ge|\Omega_{11,22}|/8\). At fixed \(b,s>0\) this diverges linearly in \(a\), whereas

\[
\operatorname{Tr}_{\mathrm{ad}}(\mathcal I_X+s)^{-1}
=A^{-1}+B^{-1}+[2(a^2+b^2)+s]^{-1}
\longrightarrow A^{-1}.
\tag{11}
\]

The spinor average therefore does not remove the geometric obstruction of the full-inertia field. This pointwise example does not determine the thermal expectation of its signed curl.

## Gradient-flow construction

There is nevertheless a gauge-invariant gradient field satisfying the exact radius force identity. Keep \(s>0\) fixed, write

\[
U_s=\frac{V+sW}{N},\qquad
\nabla_{X_i}U_s=(\mathcal I_X+s)X_i,
\qquad W=\frac N2|X|^2,
\tag{12}
\]

and let \(\varphi_t(X)\) solve

\[
\dot\varphi_t=-\nabla U_s(\varphi_t),
\qquad \varphi_0=X.
\tag{13}
\]

The polynomial vector field is locally smooth, and

\[
\frac d{dt}|\varphi_t|^2
=-2\sum_i\langle(\varphi_t)_i,
\mathcal I_{\varphi_t}(\varphi_t)_i\rangle
-2s|\varphi_t|^2
\le-2s|\varphi_t|^2.
\tag{14}
\]

Hence the solution exists for all \(t\ge0\), and the scalar function

\[
\Phi_s(X)=\int_0^\infty|\varphi_t(X)|^2\,dt
\tag{15}
\]

is finite, with \(0\le\Phi_s(X)\le|X|^2/(2s)\). It is gauge invariant because the flow is gauge equivariant.

For completeness, smoothness follows locally uniformly in the initial point, not from radial contraction alone. Every compact set of initial conditions enters a fixed sufficiently small ball in a uniform finite time by (14). In that ball \(\nabla^2U_s=sI+O(|X|^2)\); choose it so that \(\nabla^2U_s\ge sI/2\). The first variational equation then gives exponential decay of the flow derivative. Higher variational equations have the same stable linear part and forcing built from lower derivatives, which also decays; induction gives integrable exponential bounds on every initial-point derivative of \(|\varphi_t(X)|^2\). The finite initial time interval has bounded smooth derivatives on compact sets. Differentiation under the integral in (15) is therefore justified to every finite order, so \(\Phi_s\) is globally smooth at each fixed \(s>0\).

The flow property yields

\[
\Phi_s(\varphi_h(X))
=\int_h^\infty|\varphi_t(X)|^2dt,
\qquad
\nabla U_s\cdot\nabla\Phi_s=|X|^2.
\tag{16}
\]

Thus the new field \(\widetilde v=\nabla\Phi_s\) satisfies both

\[
\boxed{D_{\widetilde v}(V+sW)=2W},
\qquad
\boxed{\{Q_\alpha,C_{\widetilde v,\alpha}\}=G_{\widetilde v}}.
\tag{17}
\]

All identities involving the unbounded quantum operators here are statements on the compact smooth core. No Gibbs-trace cutoff removal or uniform estimate is claimed.

## Hessian obstruction

The clean algebra in (17) comes with dependence on an entire gradient-flow trajectory, rather than on the inertia at the initial configuration. This distinction is visible in the same rank-two family (8). For \(a>b>0\), put \(\delta=a^2-b^2\). The flow remains in this family and obeys

\[
\dot a=-(2b^2+s)a,\qquad
\dot b=-(2a^2+s)b.
\tag{18}
\]

Substitute \(a(t)=e^{-st}\alpha(\tau)\), \(b(t)=e^{-st}\beta(\tau)\), with \(\tau=(1-e^{-2st})/(2s)\). Then \(\alpha^2-\beta^2=\delta\) and \(\beta^2/\alpha^2=(b^2/a^2)e^{-4\delta\tau}\). Integrating \(\alpha^2+\beta^2=-\frac12\partial_\tau\log(\alpha\beta)\) gives the exact restricted formula

\[
\Phi_s(a t_1,b t_2,0,\ldots,0)
=\frac{a^2-b^2}{2s}
+\frac12\log\left(
\frac{a^2-b^2e^{-2(a^2-b^2)/s}}{a^2-b^2}
\right).
\tag{19}
\]

At fixed \(s>0\), along \(a=b^2\), \(b\to\infty\), this implies

\[
\partial_a^2\Phi_s\longrightarrow\frac1s,
\qquad
\operatorname{Tr}_{\mathrm{ad}}(\mathcal I_X+s)^{-1}
\sim\frac1{2b^2}\longrightarrow0.
\tag{20}
\]

Thus even for this curl-free field there is no finite constant \(C(s)\) giving the pointwise quadratic-form bound \(\nabla^2\Phi_s\le C(s)\operatorname{Tr}_{\mathrm{ad}}(\mathcal I_X+s)^{-1}I\) at all configurations. At fixed \(a>b\), (19) also retains an explicit \(1/s\) Hessian contribution as \(s\downarrow0\).

The gradient-flow field removes the odd-probe curl without losing the desired force identity. It does not close the quantum hypervirial estimate: the momentum-weighted Hessian, its divergence correction, and the Yukawa current still need an actual Gibbs-state bound. The surviving \(1/s\) behavior reflects flow toward a commuting valley. Any useful refinement would have to exploit its effective dimension or a thermal cancellation, instead of relying only on the local resolvent trace.
