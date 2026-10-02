# Scalar fermion heat reduction

The complete regulated BFSS singlet heat trace is bounded above by a scalar bosonic singlet trace that retains the full kinetic and quartic operators and uses the exact instantaneous fermion free energy. A Gibbs purification proves a mass-independent \(O(N^2)\) lower bound for this scalar operator and for the operator using the exact fermion minimum. An explicit, weaker subtraction expressed through the joint adjoint frequency matrix is also available.

The full [entry](../ENTRY.md), [problem](../input/problem.md), [bounded transverse heat comparison](bridge-trace-control.md), [global scalar obstruction](global-scalar-comparison-obstruction.md), [directional supercharge comparison](directional-supercharge-comparison.md), and [block normal quadratic comparison](block-normal-quadratic.md) were read. The purification uses the [ambient positivity identity](operator-audit.md#positivity) and the [Yukawa coefficient Casimir bound](cluster-trace-upper.md#cross-coordinate-yukawa-estimate). The reduction below is a trace statement. A mass-uniform scalar heat estimate remains unproved.

All thirty-two equations, including the exact gauge projection, purification metric, massless stability, and charged and gapped-domain bounds, passed the [independent review](scalar-fermion-heat-reduction-review.md).

## Statement

Let \(d=N^2-1\), and let \(\mathfrak g_{\mathbb C}\) be the space of complex traceless \(N\times N\) matrices with its Hilbert–Schmidt inner product. The commutator operator \(\operatorname{ad}_{X_I}:Z\mapsto[X_I,Z]\) is self-adjoint on this complex Hilbert space. Define

\[
S(X)=\sum_{I=1}^9(\operatorname{ad}_{X_I})^2\ge0,\qquad
\operatorname{Tr}_{\rm ad}S(X)=2N\sum_I\operatorname{Tr}X_I^2.
\tag{1}
\]

The trace in (1) has complex dimension \(d\). For fixed \(\beta>0\), put

\[
f_\beta(s)=\log\!\left(2\cosh\frac{\beta\sqrt s}{2}\right),
\qquad
h_\beta(X)=\frac8\beta\operatorname{Tr}_{\rm ad}f_\beta(S(X)),
\]
\[
u_\beta^F(X)=\frac1\beta\log\operatorname{Tr}_{\mathcal F_N}e^{-\beta F(X)},
\qquad
\epsilon_F(X)=\lambda_{\min}(F(X)).
\tag{2}
\]

Use exactly the original bosonic operators and regulator,

\[
T=-\frac{\Delta_X}{2N},\qquad
V=\frac N2\sum_{I<J}\|[X_I,X_J]\|_{\rm HS}^2,\qquad
M_m=\frac{Nm^2}{2}|X|^2.
\tag{3}
\]

Write \(\widehat H_{N,m}\) for the same BFSS differential expression on the full ambient \(L^2\otimes\mathcal F_N\), with its compact-core Friedrichs realization. Its restriction to the original singlet space is \(H_{N,m}\). The hat is needed below when an external gauge representation is added or when nonsinglet test columns are used.

Initially for \(m>0\), define the following scalar Friedrichs operators on the bosonic singlet space \([L^2(\mathbb R^{9d})]^{SU(N)}\):

\[
\begin{aligned}
\mathcal A_{\beta,N,m}&=T+V+M_m-u_\beta^F(X),\\
\mathcal H^{\min}_{N,m}&=T+V+M_m+\epsilon_F(X),\\
\mathcal L_{\beta,N,m}&=T+V+M_m-h_\beta(X),\\
\mathcal H^\star_{N,m}&=T+V+M_m-4\operatorname{Tr}_{\rm ad}\sqrt{S(X)}.
\end{aligned}
\tag{4}
\]

All four scalar operators are bounded below and have finite heat traces at positive time, as checked below. The actual full-singlet BFSS trace satisfies

\[
\boxed{
\begin{aligned}
Z_{N,m}(\beta)
&\le
\operatorname{Tr}_{\rm bos,sing}
e^{-\beta\mathcal A_{\beta,N,m}}
\le
2^{8d}\operatorname{Tr}_{\rm bos,sing}
e^{-\beta\mathcal H^{\min}_{N,m}},\\
\operatorname{Tr}_{\rm bos,sing}
e^{-\beta\mathcal A_{\beta,N,m}}
&\le
\operatorname{Tr}_{\rm bos,sing}
e^{-\beta\mathcal L_{\beta,N,m}}
\le
2^{8d}\operatorname{Tr}_{\rm bos,sing}
e^{-\beta\mathcal H^\star_{N,m}}.
\end{aligned}
}
\tag{5}
\]

The scalar kinetic and quartic coefficients in (4) are unchanged. In particular, no transverse commutator term or bosonic orbit kinetic square has been removed. The fermion space in the left side is the original \(2^{8d}\)-dimensional space, with all sixteen Majorana components retained. The purification argument below additionally constructs the massless Friedrichs realizations of \(\mathcal H^{\min}_{N,0}\) and \(\mathcal A_{\beta,N,0}\) and proves their mass-independent lower bounds. It makes no such massless assertion for the weaker inertia-based operator \(\mathcal H^\star\).

## Gauge-twisted path estimate

First restrict every operator to a centered finite-radius ball in the full \(X\)-space with Dirichlet boundary conditions. This domain is gauge invariant. All multiplication coefficients are bounded on it, so finite-dimensional matrix Feynman–Kac and time-sliced product limits apply directly.

Let \(U_{\mathcal F}(g)\) be the original unitary action of \(g\in SU(N)\) on the complete fermion space. The singlet projection is the normalized Haar average of the joint bosonic and fermionic action. Its trace is therefore an integral of matrix heat kernels over gauge-twisted endpoints \(X\) and \(gX\), with an insertion \(U_{\mathcal F}(g)\) or its inverse according to endpoint convention.

For any positive time steps \(\tau_j\) with \(\sum_j\tau_j=\beta\), and any sampled path points \(X_j\), Schatten Hölder gives

\[
\begin{aligned}
\left|
\operatorname{Tr}_{\mathcal F_N}
\left(U_{\mathcal F}(g)\prod_j e^{-\tau_jF(X_j)}\right)
\right|
&\le
\prod_j\|e^{-\tau_jF(X_j)}\|_{\beta/\tau_j}\\
&=
\prod_j
\left(\operatorname{Tr}_{\mathcal F_N}
e^{-\beta F(X_j)}\right)^{\tau_j/\beta}\\
&=\exp\left(\sum_j\tau_ju_\beta^F(X_j)\right)
\le\exp\left(\sum_j\tau_jh_\beta(X_j)\right).
\end{aligned}
\tag{6}
\]

The endpoint insertion has operator norm one. The product need not be positive or commute at different times. Its absolute trace is bounded only after the unitary insertion is included.

The bosonic scalar kernels and the path weight from \(V+M_m\) are nonnegative. Taking absolute values inside the Haar and path integrals, applying (6), and passing to the time-sliced limit gives

\[
Z_{N,m}^{D,R}(\beta)
\le
\int_{SU(N)}dg\int dX\,
k_{\mathcal A_{\beta,N,m}}^{D,R}(\beta;X,gX)
=
\operatorname{Tr}_{\rm bos,sing}
e^{-\beta\mathcal A_{\beta,N,m}^{D,R}}
\le
\operatorname{Tr}_{\rm bos,sing}
e^{-\beta\mathcal L_{\beta,N,m}^{D,R}}.
\tag{7}
\]

Here \(R\) denotes the ball radius, not a rank. The exact scalar potential \(u_\beta^F\) is gauge invariant because \(F(gX)\) is unitarily conjugate to \(F(X)\). The potential \(h_\beta\) is gauge invariant as well. Therefore the Haar average is exactly the scalar bosonic singlet trace. No enlargement to all bosonic gauge charges and no presumed positivity of a fermion path weight occurs in (7).

## Purification stability

The exact scalar potentials have a mass-independent lower bound. This assertion uses the original supersymmetric positivity on the full nonsinglet compact core, not positivity only after gauge projection. Write \(F(X)=\sum_\mu x_\mu B_\mu\), with \(\mu=(I,a)\), and use the established all-state coefficient bound

\[
\sum_\mu B_\mu^2\le240Nd\,1,\qquad
\rho_s(X)=\frac{e^{-sF(X)}}{\operatorname{Tr}e^{-sF(X)}},
\qquad W_s=\rho_s^{1/2},\qquad s>0.
\tag{8}
\]

The constant in (8) is nine times the fixed-direction bound \(80Nd/3\). The latter follows from the [color Casimir bound](gram-entropy.md#color-casimir-bound), by splitting one gamma matrix into its positive and negative eight-dimensional eigenspaces and applying the squared difference inequality to their two four-flavor gauge generators. In particular (8) acts on the complete physical fermion space.

Here is the needed purification metric estimate with its coefficient. At a given \(X\), diagonalize \(F\), with eigenvalues \(e_j\) and Gibbs weights \(p_j\). For a Hermitian perturbation \(B\), let \(\bar B=\operatorname{Tr}(\rho_sB)\). Matrix divided differences and differentiation of the scalar normalization give

\[
\begin{aligned}
(\partial_BW_s)_{jj}
&=-\frac s2\sqrt{p_j}(B_{jj}-\bar B),\\
(\partial_BW_s)_{jk}
&=\frac{\sqrt{p_j}-\sqrt{p_k}}{e_j-e_k}\,B_{jk}
\quad(j\ne k).
\end{aligned}
\tag{9}
\]

At coincident eigenvalues, the divided difference has its continuous value. If \(u=s(e_j-e_k)/4\), the squared off-diagonal coefficient is \((s^2/4)\sqrt{p_jp_k}(\sinh u/u)^2\), which is at most \(s^2(p_j+p_k)/8\). For example, integral Cauchy gives \((\sinh u/u)^2\le\sinh(2u)/(2u)\le\cosh(2u)\). Summing the diagonal and off-diagonal terms proves

\[
\begin{aligned}
\|\partial_BW_s\|_{\rm HS}^2
&\le\frac{s^2}{4}
\left[\operatorname{Tr}(\rho_sB^2)-\bar B^2\right],\\
\frac1{2N}\sum_\mu\|\partial_\mu W_s\|_{\rm HS}^2
&\le30s^2d.
\end{aligned}
\tag{10}
\]

For any scalar \(f\in C_c^\infty(\mathbb R^{9d})\), and any orthonormal basis \(e_j\) of the complete fermion space, form the finitely many vectors \(\psi_j=fW_se_j\). The matrix exponential is smooth, so every vector belongs to the original ambient compact core. Since \(\operatorname{Tr}W_s^2=1\) and \(\operatorname{Tr}(W_s\partial_\mu W_s)=0\), the kinetic cross terms cancel exactly:

\[
\begin{aligned}
0\le\sum_jq_{\widehat H_{N,0}}[\psi_j]
={}&q_{T+V+\operatorname{Tr}(\rho_sF)}[f]\\
&+\frac1{2N}\int |f(X)|^2
\sum_\mu\|\partial_\mu W_s(X)\|_{\rm HS}^2\,dX.
\end{aligned}
\tag{11}
\]

The first inequality is the ambient identity \(\widehat H_{N,0}=\frac1{16}\sum_\alpha Q_\alpha^2\). No column \(\psi_j\) is presumed to be a singlet. The auxiliary column multiplicity contributes neither entropy to the proposed scalar model nor any factor in its kinetic term.

Let \(S(\rho_s)=-\operatorname{Tr}\rho_s\log\rho_s\). The finite-dimensional Gibbs identity and the lowest fermion eigenvalue imply

\[
0\le\operatorname{Tr}(\rho_sF)-\epsilon_F
\le\frac{S(\rho_s)}s\le\frac{8d\log2}s,
\qquad
T+V+\epsilon_F
\ge-d\left(30s^2+\frac{8\log2}s\right).
\tag{12}
\]

Thus the initially defined scalar compact-core form is semibounded independently of mass and rank after division by \(d\). Optimizing over \(s>0\) gives

\[
s_*=\left(\frac{2\log2}{15}\right)^{1/3},
\qquad
C_*=90\left(\frac{2\log2}{15}\right)^{2/3},
\qquad
\boxed{\mathcal H^{\min}_{N,m}\ge-C_*d\quad(m\ge0).}
\tag{13}
\]

The minimum eigenvalue \(\epsilon_F\) is locally bounded and continuous. The semibounded symmetric scalar differential operator on the compact core therefore has its Friedrichs realization, including \(m=0\); the form inequality passes to its closure. Restricting to scalar singlets or any Dirichlet domain preserves it.

For the exact soft potential, \(-u_\beta^F=\operatorname{Tr}(\rho_\beta F)-S(\rho_\beta)/\beta\). Equations (10)–(11) with \(s=\beta\) consequently give a direct lower bound. Moreover \(\partial_\beta(-u_\beta^F)=S(\rho_\beta)/\beta^2\ge0\), so a bound at any \(s\le\beta\) also holds at \(\beta\). In particular,

\[
\boxed{
\mathcal A_{\beta,N,m}\ge
\begin{cases}
-d(30\beta^2+8\log2/\beta),&0<\beta\le s_*,\\
-C_*d,&\beta\ge s_*,
\end{cases}
\qquad m\ge0.
}
\tag{14}
\]

This also establishes the massless exact-soft Friedrichs form. The weaker bound \(\mathcal A_{\beta,N,m}\ge-d(C_*+8\log2/\beta)\) follows directly from (21) and (13). Neither (13) nor (14) transfers to \(\mathcal H^\star\) or \(\mathcal L\): those scalar operators have lower potentials. No massless semiboundedness for the inertia relaxation is asserted.

## Instantaneous fermion trace

Set

\[
\mathscr D(X)=\sum_{I=1}^9\Gamma^I\otimes\operatorname{ad}_{X_I}.
\tag{15}
\]

In a real orthonormal Hermitian color basis, the adjoint matrices are purely imaginary and antisymmetric. Thus \(\mathscr D\) is Hermitian, with eigenvalues in pairs \(\pm\nu_k\), \(1\le k\le8d\). Up to a common sign that does not affect the following even function, this is \(i\) times the real antisymmetric one-particle matrix of the original Yukawa operator \(F(X)\).

For clarity about normalization, let \(c=\sqrt2\psi\), so \(\{c_j,c_k\}=2\delta_{jk}\). An antisymmetric block \(\left(\begin{smallmatrix}0&\nu\\-\nu&0\end{smallmatrix}\right)\) in \(F=ic^{\mathsf T}\mathsf A c/4\) contributes \(\nu(a^\dagger a-\tfrac12)\). Consequently

\[
\begin{aligned}
\operatorname{Tr}_{\mathcal F_N}e^{-\beta F(X)}
&=\prod_{k=1}^{8d}2\cosh\frac{\beta\nu_k}{2},\\
\log\operatorname{Tr}_{\mathcal F_N}e^{-\beta F(X)}
&=\frac12\operatorname{Tr}_{16d}f_\beta(\mathscr D(X)^2).
\end{aligned}
\tag{16}
\]

At \(X=0\), this gives exactly \(2^{8d}\), not its square or square root.

The Clifford identity gives

\[
\mathscr D^2
=1_{16}\otimes S
+\sum_{I<J}\Gamma^I\Gamma^J\otimes
[\operatorname{ad}_{X_I},\operatorname{ad}_{X_J}].
\tag{17}
\]

Every Clifford-curvature term in (17) has zero spin trace. No bound on its operator norm or on the amplitude of \(X\) will be used.

The scalar function \(f_\beta\) is concave on \([0,\infty)\). Indeed, for \(u=\beta\sqrt s/2>0\),

\[
f_\beta'(s)=\frac{\beta^2}{8}\frac{\tanh u}{u},
\qquad
f_\beta''(s)=
\frac{\beta^4}{64u^3}
\left(u\,\operatorname{sech}^2u-\tanh u\right)\le0.
\tag{18}
\]

The last sign follows because the derivative of \(\tanh u-u\operatorname{sech}^2u\) is \(2u\operatorname{sech}^2u\tanh u\ge0\), and its value at zero is zero. The derivatives extend continuously, with \(f_\beta'(0)=\beta^2/8\) and \(f_\beta''(0)=-\beta^4/96\).

For any differentiable concave scalar function \(f\) on the nonnegative axis and positive semidefinite finite matrices \(A,B\), the trace tangent inequality is

\[
\operatorname{Tr}f(B)
\le\operatorname{Tr}f(A)
+\operatorname{Tr}\bigl(f'(A)(B-A)\bigr).
\tag{19}
\]

To prove it, diagonalize \(A\). For each eigenvector \(e_j\), scalar Jensen applied to the spectral measure of \(B\) gives \(\langle e_j,f(B)e_j\rangle\le f(\langle e_j,Be_j\rangle)\). Apply the scalar tangent inequality at the eigenvalue of \(A\) and sum. Thus (19) does not require operator concavity.

Apply (19) with \(A=1_{16}\otimes S\) and \(B=\mathscr D^2\). The linear term vanishes by the zero spin trace in (17). Equations (16)–(19) therefore prove

\[
\boxed{
\log\operatorname{Tr}_{\mathcal F_N}e^{-\beta F(X)}
\le8\operatorname{Tr}_{\rm ad}f_\beta(S(X))
=\beta h_\beta(X).
}
\tag{20}
\]

Zero adjoint frequencies cause no problem because \(f_\beta\) is differentiable at zero. This estimate applies to the complete fermion trace, rather than a selected vacuum.

## Positive-mass passage

The elementary identity \(\log(2\cosh v)=v+\log(1+e^{-2v})\), for \(v\ge0\), and the bounds between the largest summand and the complete finite fermion trace give

\[
0\le
h_\beta(X)-4\operatorname{Tr}_{\rm ad}\sqrt{S(X)}
\le\frac{8d\log2}{\beta}.
\qquad
0\le u_\beta^F(X)+\epsilon_F(X)
\le\frac{8d\log2}{\beta}.
\tag{21}
\]

By Hilbert–Schmidt Cauchy and (1),

\[
4\operatorname{Tr}_{\rm ad}\sqrt S
\le4\sqrt{d\,\operatorname{Tr}_{\rm ad}S}
=\sqrt{32Nd}\,|X|.
\tag{22}
\]

For every fixed \(m>0\), this linear term can be absorbed into half the scalar mass. For example, \(a|X|\le Nm^2|X|^2/4+a^2/(Nm^2)\), with \(a=\sqrt{32Nd}\). Consequently, on either scalar singlet form domain,

\[
\begin{aligned}
\mathcal H^\star_{N,m}
&\ge T+\frac{Nm^2}{4}|X|^2-\frac{32d}{m^2},\\
\mathcal L_{\beta,N,m}
&\ge T+\frac{Nm^2}{4}|X|^2-\frac{32d}{m^2}
-\frac{8d\log2}{\beta}.
\end{aligned}
\tag{23}
\]

Equation (20) implies \(\mathcal A_{\beta,N,m}\ge\mathcal L_{\beta,N,m}\). Its zero-temperature limit gives \(\epsilon_F\ge-4\operatorname{Tr}_{\rm ad}\sqrt S\), hence \(\mathcal H^{\min}_{N,m}\ge\mathcal H^\star_{N,m}\). Thus (23) establishes semiboundedness, compact resolvent, and finiteness of every scalar heat trace in (5) by comparison with the full finite-dimensional oscillator. The deteriorating constant in (23) is used solely to justify the operators and limits at fixed positive mass. It is not the mass-independent estimate proved above.

The defining compact form cores can be exhausted by the gauge-invariant balls. Dirichlet form convergence and min–max imply convergence of the heat traces under this exhaustion: each eigenvalue decreases to the corresponding full-space eigenvalue, and monotone convergence applies to the positive eigenvalue sums. The same exhaustion applies to the original regulated singlet Hamiltonian. Thus \(R\to\infty\) in (7) proves the first inequality in (5).

Equation (21) gives both \(\mathcal A_{\beta,N,m}\ge\mathcal H^{\min}_{N,m}-8d\log2/\beta\) and \(\mathcal L_{\beta,N,m}\ge\mathcal H^\star_{N,m}-8d\log2/\beta\) as scalar closed forms. Min–max, not operator monotonicity of the exponential, proves the remaining inequalities in (5).

## Commuting frequency check

At a commuting diagonal background, write its joint eigenvalues as \(b_a\in\mathbb R^9\), \(\sum_ab_a=0\), and put \(R_{ab}=|b_a-b_b|\). The adjoint spectrum of \(S\) consists of \(R_{ab}^2\) twice for each positive root and zero with multiplicity \(N-1\). Hence

\[
h_\beta(B)
=8\sum_{a<b}R_{ab}
+\frac{16}{\beta}\sum_{a<b}\log(1+e^{-\beta R_{ab}})
+\frac{8(N-1)\log2}{\beta}.
\tag{24}
\]

The first term has the exact bosonic normal zero-point coefficient.

One can check this while staying in a single-matrix spectral chart. For a root with distinguished gap \(\delta=b_{a,1}-b_{b,1}\ne0\), let \(\mu=(b_{a,2}-b_{b,2},\ldots,b_{a,9}-b_{b,9})\). For each of the two real root orientations, the leading transverse inverse metric from the retained bosonic angular square and the full quadratic quartic Hessian are

\[
G=1_8+\frac{\mu\mu^{\mathsf T}}{\delta^2},
\qquad
K=(\delta^2+|\mu|^2)1_8-\mu\mu^{\mathsf T},
\qquad
GK=R_{ab}^2 1_8.
\tag{25}
\]

The quartic Hessian follows from \(\delta^2|y|^2+\sum_{2\le I<J\le9}|\mu_Iy_J-\mu_Jy_I|^2\). The additional kinetic term is \(\delta^{-2}|\mu\cdot p|^2\), obtained from the linearization of the exact bosonic orbit generator. Thus all sixteen real root oscillators have frequency \(R_{ab}\), even when the distinguished gap is much smaller than the joint distance. Omitting either the transverse quartic or that angular square destroys this identity.

For the oscillator with these coefficients and with \(h_\beta\) frozen at \(B\), its complete positive-root thermal factor is

\[
\left[2\sinh\frac{\beta R_{ab}}2\right]^{-16}
\left[2\cosh\frac{\beta R_{ab}}2\right]^{16}
=\coth\!\left(\frac{\beta R_{ab}}2\right)^{16}.
\tag{26}
\]

The remaining Cartan fermion factor is \(2^{8(N-1)}\). Equations (24)–(26) check the commuting frozen-oscillator scale. They do not identify the complete Taylor expansion of the actual scalar operator with that oscillator: \(h_\beta(B+Y)\) has additional \(Y\)-dependent terms, the full metric varies, and collision clusters require separate control.

## External charge

Let \(\mathcal R\) be any finite-dimensional unitary representation of \(SU(N)\), and let \(\mathcal O\) be a gauge-invariant open Dirichlet domain, possibly all configuration space. For \(m>0\), define

\[
Z_{\mathcal R,N,m}^{\mathcal O}(\beta)
=\operatorname{Tr}_{[L^2(\mathcal O)\otimes\mathcal F_N\otimes\mathcal R]^{SU(N)}}
e^{-\beta(\widehat H_{N,m}^{D,\mathcal O}\otimes1_{\mathcal R})}.
\tag{27}
\]

The gauge insertion now also contains the character \(\chi_{\mathcal R}(g)\). Using \(|\chi_{\mathcal R}(g)|\le\dim\mathcal R\) in the same positive scalar path integral proves

\[
\boxed{
Z_{\mathcal R,N,m}^{\mathcal O}(\beta)
\le(\dim\mathcal R)
\operatorname{Tr}_{\rm bos,sing}
e^{-\beta\mathcal A_{\beta,N,m}^{D,\mathcal O}}
\le(\dim\mathcal R)\,2^{8d}
\operatorname{Tr}_{\rm bos,sing}
e^{-\beta\mathcal H^{\min,D,\mathcal O}_{N,m}}.
}
\tag{28}
\]

Taking \(\mathcal R=V_\lambda^*\) gives the multiplicity heat trace for gauge type \(\lambda\). The full isotypic trace is \((\dim V_\lambda)\) times that multiplicity trace, and hence receives a factor \((\dim V_\lambda)^2\) in this comparison. Equation (28) is not a charged-to-physical-singlet comparison: its scalar comparison trace has a different Hamiltonian.

## Full adjoint gap

There is an unconditional mass-uniform heat bound on every invariant open domain \(\mathcal O\) on which \(S(X)\ge r^2 1_{\mathfrak g_{\mathbb C}}\), for a fixed \(r>0\). This is a gap for the entire joint adjoint operator, not merely a single-matrix root gap. The exact quartic identity and (22) imply

\[
V=\frac N4\sum_I\langle X_I,S(X)X_I\rangle_{\rm HS}
\ge\frac{Nr^2}{4}|X|^2,
\qquad
\frac V2-4\operatorname{Tr}_{\rm ad}\sqrt S
\ge-\frac{64d}{r^2}.
\tag{29}
\]

The second inequality is the minimum of \(Nr^2|X|^2/8-\sqrt{32Nd}|X|\). It follows from (20), (21), and \(M_m\ge0\) that \(\mathcal A_{\beta,N,m}^{D,\mathcal O}\ge(T+V/2)^{D,\mathcal O}-64d/r^2-8d\log2/\beta\). Apply the first inequality in (28), then forget the scalar singlet restriction and enlarge the scalar Dirichlet domain. For every \(m\ge0\),

\[
\boxed{
Z_{\mathcal R,N,m}^{\mathcal O}(\beta)
\le(\dim\mathcal R)\,2^{8d}
e^{64\beta d/r^2}
\operatorname{Tr}_{L^2(\mathbb R^{9d})}
e^{-\beta 2^{-1/3}H_b},
\qquad H_b=T+V.
}
\tag{30}
\]

The factor \(2^{-1/3}\) is exact: dilation by \(2^{1/6}\) makes \(T+V/2\) unitarily equivalent to \(2^{-1/3}(T+V)\). The [bosonic heat bound](bosonic-heat-bound.md) gives

\[
Z_{\mathcal R,N,m}^{\mathcal O}(\beta)
\le(\dim\mathcal R)
\exp\left(CN^2+8d\log2+\frac{64\beta d}{r^2}\right)
(\beta 2^{-1/3})^{-\frac{27}{4}(N^2+N-2)}.
\tag{31}
\]

For \(m=0\), first exhaust \(\mathcal O\) by bounded invariant subdomains. The same proof on each subdomain has the uniform finite upper bound (30); form convergence and positive trace lower semicontinuity prove trace finiteness and (30) on the full Dirichlet domain. Thus no positive-mass confinement is used in this last extension. At fixed \(\beta,r\), (31) is \((\dim\mathcal R)\exp(C_{\beta,r}N^2)\), uniformly for all \(m\ge0\) and all amplitudes within the indicated domain. It does not control the complementary region where the joint adjoint inertia has small eigenvalues.

## Remaining scalar problem

The reduction makes the needed next estimate explicit. It would suffice, for every fixed \(\beta>0\), to prove constants \(C_\beta,c_\beta>0\), independent of \(N\ge2\) and \(0<m\le1\), such as

\[
\operatorname{Tr}_{\rm bos,sing}
e^{-\beta\mathcal H^{\min}_{N,m}}
\le
\exp(C_\beta N^2)
(1-e^{-c_\beta m})^{-9(N-1)}.
\tag{32}
\]

Its precise infrared factor can be replaced by any factor whose normalized logarithm vanishes at fixed mass in the rank limit. Equation (32) is a sufficient hypothesis, not a result of this note. Together with (5), it would give a mass-uniform ordered planar pressure upper envelope. Replacing \(\mathcal H^{\min}\) by the lower operator \(\mathcal H^\star\) is another, stronger sufficient hypothesis, but is unnecessary for the exact reduction.

The exact scalar operator retains the full quartic potential and the singlet kinetic geometry, including all bosonic angular penalties. It therefore differs from both artificial operators in the global scalar obstruction source. The purification proves its mass-independent stability, and (31) controls its heat comparison on a full-adjoint-gap domain. These results do not prove the global heat bound (32): the low-inertia region and the number of low-energy states remain uncontrolled.

The \(\beta\)-dependent comparison is a heat-trace inequality; no derivative of its upper bound is identified with the actual Gibbs energy. No full-sequence rank limit, mass limit, or low-temperature coefficient is obtained. The advance is a global, gauge-preserving trace reduction with a stable exact scalar potential, together with charged and full-adjoint-gap bounds, without a loss in the original kinetic or quartic coefficients.
