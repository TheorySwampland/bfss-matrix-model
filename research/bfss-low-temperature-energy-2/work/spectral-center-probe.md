# Spectral band and center probe

Status: a global actual-state reduction with a mass-integrable error, and an explicit obstruction to treating its center probe as a free center current. Smooth spectral bands cover the linear radius source without a partition of the Gibbs density or an IMS estimate. Spin(9) symmetry permits a further reduction to a single matrix and its rounded spectral centers. The ordinary current of those centers still couples to internal block fermions, even at an exactly block-diagonal configuration. No bound on that remaining Gibbs correlation is proved here.

The [entry](../ENTRY.md) was read in full. This exploration uses the full interacting mixed Ward identity from [exterior current](exterior-supercharge-current.md), the actual energy bounds recorded in [soft-inertia probe](soft-inertia-supercharge-probe.md), and the original [supercharge normalization](supercharge-mass-response.md). It does not independently review those results.

## Source estimate

For a smooth gauge-equivariant real matrix field \(v=(v_i)\), with every \(v_i\) traceless Hermitian, define

\[
C_{v,\alpha}=\sqrt N\,v_i^a\Gamma^i_{\alpha\beta}\psi_\beta^a,
\qquad W_v=\frac N2\sum_i\|v_i\|_{\rm HS}^2,
\qquad
k_N(v)=\frac1{16N^2}\sum_\alpha
\langle i[Q_\alpha,C_{v,\alpha}]\rangle_{\beta,s}.
\tag{1}
\]

Here \(Q_\alpha\) is always the original full supercharge. In particular, derivatives of the field and its spectral projectors are included in (1). The CAR give \(C_{v,\alpha}^2=W_v\), and the mixed Ward identity gives

\[
k_N(v)=\frac{\beta s}{16N^2}
\sum_\alpha(C_\alpha,C_{v,\alpha})_{\beta,s}.
\tag{2}
\]

Consequently, for \(e=X-v\),

\[
\boxed{
\frac{|j_N-k_N(v)|}{s}
\le\beta\sqrt{\frac{u_N}{s}\,
\frac{\langle W_e\rangle}{N^2}}.
}
\tag{3}
\]

Every field used below grows at most linearly in \(X\) for fixed parameters. Its smooth finite-dimensional functional calculus and the existing positive-mass Gibbs moment estimates justify (2). No separate derivative estimate is used in (3).

## Smooth band cover

Fix \(L>4R>0\), and let the grid shift \(\theta\) be uniform on \([0,L)\). In each bin

\[
I_{k,\theta}=[\theta+kL,\theta+(k+1)L],\qquad k\in\mathbb Z,
\]

choose a smooth function \(0\le p_{k,\theta}\le1\), supported at distance at least \(R/2\) from the endpoints and equal to one at distance at least \(R\). All functions are translates of the same window. Their supports are disjoint. Put

\[
v_{i,\theta}
=\left(\sum_kp_{k,\theta}(X_1)X_ip_{k,\theta}(X_1)\right)_0,
\qquad
A_0=A-\frac{\operatorname{Tr}A}{N}\mathbf1.
\tag{4}
\]

The sum is locally finite. Formula (4) is globally smooth and gauge equivariant, including at eigenvalue collisions. Its image is block diagonal on the separated retained spectral bands. The scalar trace projection preserves gauge covariance and can only decrease the error relative to a traceless \(X_i\).

Diagonalize \(X_1\) only to prove the estimate, with eigenvalues \(\lambda_a\). Before the scalar trace projection, the coefficient of \((X_i)_{ab}\) in (4) is

\[
m_{ab,\theta}=\sum_kp_{k,\theta}(\lambda_a)p_{k,\theta}(\lambda_b),
\qquad0\le m_{ab,\theta}\le1.
\]

Let \(b_\theta(t)\) indicate distance less than \(R\) from a bin endpoint. If neither eigenvalue is in that buffer, then both windows equal one. The coefficient is then either one, or zero with \(|\lambda_a-\lambda_b|\ge2R\). Hence

\[
(1-m_{ab,\theta})^2
\le b_\theta(\lambda_a)+b_\theta(\lambda_b)
+\frac{|\lambda_a-\lambda_b|^2}{R^2}.
\tag{5}
\]

Since \(\mathbb E_\theta b_\theta(t)=2R/L\), summation proves

\[
\boxed{
\mathbb E_\theta W_{X-v_\theta}
\le4\frac RL W+\frac{V_1}{R^2},
\qquad
V_1=\frac N2\sum_{i>1}\|[X_1,X_i]/i\|_{\rm HS}^2\le V.
}
\tag{6}
\]

This is a pointwise matrix estimate followed by an auxiliary shift average; it is not a probability assertion about the Gibbs eigenvalues. Jensen's inequality, (3), and (6) give the actual-state current estimate

\[
\boxed{
\mathbb E_\theta\frac{|j_N-k_N(v_\theta)|}{s}
\le2\beta\sqrt{\frac RL}\frac{u_N}{s}
+\frac\beta R\sqrt{\frac{u_Nv_N}{s}},
\qquad v_N=\frac{\langle V\rangle}{N^2}.
}
\tag{7}
\]

For a compact positive temperature interval, write \(\ell(s)=\log(e/s)\). The established bounds \(u_N\le C\ell(s)\) and \(v_N\le C s^{-1/2}\ell(s)^{1/2}\) make the right side of (7) at most

\[
C\left[\sqrt{R/L}\,s^{-1}\ell(s)
+R^{-1}s^{-3/4}\ell(s)^{3/4}\right].
\tag{8}
\]

Thus fixed \(R>0\) and \(L=s^{-\gamma}\), for any \(\gamma>0\), give a mass-integrable error for sufficiently small \(s\). The same conclusion applies to the signed temperature difference by using (7) at both temperatures. This supplies a global band decomposition of the complete current source, including all window derivatives, with no localization multiplicity or IMS budget. It gives no bound on the surviving block current \(k_N(v_\theta)\).

## Rounded single-matrix probe

The directional probe

\[
C^{(1)}_\alpha=\sqrt N\,X_1^a\Gamma^1_{\alpha\beta}\psi_\beta^a
\]

has spinor-averaged current exactly \(j_N/9\). Indeed, the ordinary Gibbs density is Spin(9) invariant, a rotation permutes the nine directions, and the spinor sum is invariant. Consequently, a center reduction of this one probe already suffices for the full mass-response target.

Choose a smooth one-periodic function \(h_\rho\ge0\), supported within distance \(\rho/2\) of the integers, with integral one per period; here \(0<\rho<1/4\). Let \(q_\rho\) be the periodic primitive of \(1-h_\rho\), normalized to have mean zero. It has a uniform bound \(|q_\rho|\le1\), independent of \(\rho\). Define the smooth monotone staircase

\[
f_\theta(t)=t-Lq_\rho((t-\theta)/L),
\qquad
f_\theta'(t)=h_\rho((t-\theta)/L),
\tag{9}
\]

and the field

\[
w_{1,\theta}=(f_\theta(X_1))_0,
\qquad w_{i,\theta}=0\quad(i>1).
\tag{10}
\]

Away from the buffers of width \(\rho L\), \(f_\theta\) is constant on each spectral band. Thus (10) is a spectral-center field there. It is also the gradient of the gauge-invariant scalar \(\operatorname{Tr}F_\theta(X_1)\), where \(F_\theta'=f_\theta\), on the traceless matrix space.

Since scalar trace removal is an orthogonal projection,

\[
\|(f_\theta(X_1))_0-X_1\|_{\rm HS}^2\le NL^2.
\]

Applying the same full Ward estimate to the difference from \(C^{(1)}\) proves, for every shift,

\[
\boxed{
\frac{|k_N(w_\theta)-j_N/9|}{s}
\le\frac{\beta L}{\sqrt2}\sqrt{\frac{u_N}{s}}.
}
\tag{11}
\]

For \(L=s^{-\gamma}\), \(0<\gamma<1/2\), this error is uniformly mass-integrable. No deletion of buffer eigenvalues or pinching of the other eight matrices is needed for (11).

Two exact facts prevent treating (11) as a current estimate by itself. First,

\[
\mathbb E_\theta f_\theta(t)=t,
\qquad
\mathbb E_\theta w_{1,\theta}=X_1,
\qquad
\boxed{\mathbb E_\theta k_N(w_\theta)=j_N/9.}
\tag{12}
\]

The shift average is therefore exactly the original directional target. Small average buffer width does not on its own control the remaining center current. Second, even where eigenvalues stay inside plateaus, the matrix derivative contains the off-diagonal divided difference

\[
(D f_\theta(X_1)[A])_{ab}
=\frac{f_\theta(\lambda_a)-f_\theta(\lambda_b)}
{\lambda_a-\lambda_b}A_{ab}\quad(a\ne b).
\tag{13}
\]

Only equal-band entries vanish. Distinct-band entries retain the motion of the spectral subspaces. The Ward estimates above retain all these terms; they do not bound them separately.

## Internal cubic obstruction

Block centrality makes the potential anticommutator with the probe vanish in the example below. It does not make the ordinary commutator vanish. The distinction matters because (1) uses an ordinary thermal trace and an ordinary commutator.

At \(N=3\), choose orthonormal Hermitian color matrices

\[
t_0=\frac{\operatorname{diag}(1,1,-2)}{\sqrt6},
\qquad t_r=\frac{\sigma_r\oplus0}{\sqrt2}\quad(r=1,2,3).
\]

Set

\[
X_1=D t_0,\quad X_2=a t_1,\quad X_3=b t_2,
\qquad w_1=q t_0,\quad w_{i>1}=0.
\tag{14}
\]

The two eigenvalues of \(X_1\) can be chosen well inside distinct retained bands. A staircase probe has \(q=D+O(L)\), and all \([X_i,w_j]\) vanish exactly. The only nonzero part of the potential supercharge is

\[
L_\alpha=\sqrt{2N}\,ab\,
\Gamma^{23}_{\alpha\beta}\psi_\beta^3,
\qquad
C_{w,\alpha}=\sqrt N\,q\,
\Gamma^1_{\alpha\gamma}\psi_\gamma^0.
\]

The distinct fermion color sectors give \(\{L_\alpha,C_{w,\alpha}\}=0\), and hence \(i[L_\alpha,C_{w,\alpha}]=2iL_\alpha C_{w,\alpha}\). Since \((\Gamma^{23})^{\mathsf T}\Gamma^1=-\Gamma^{123}\), spinor averaging gives the nonzero operator

\[
\boxed{
\overline J_{L,w}
=-\frac{iN\sqrt2\,abq}{8}
\sum_{\beta,\gamma}\Gamma^{123}_{\beta\gamma}
\psi_\beta^3\psi_\gamma^0.
}
\tag{15}
\]

For an explicit norm computation, set \(\eta_\beta=\Gamma^{123}_{\beta\gamma}\psi_\gamma^0\). Orthogonality of \(\Gamma^{123}\) makes \(i\psi_\beta^3\eta_\beta\) sixteen commuting Hermitian operators with eigenvalues \(\pm1/2\). Therefore

\[
\boxed{
\|\overline J_{L,w}\|=N\sqrt2|abq|
=\sqrt{2N}\,|q|\sqrt V,
\qquad V=Na^2b^2.
}
\tag{16}
\]

At fixed nonzero \(a,b\), the block gap grows with \(D\), the quartic potential is independent of \(D\), and the center-current norm grows linearly with \(D\). In particular, centrality and a large cross-block gap cannot provide a decreasing pointwise bound on this internal cubic contribution.

The physical gauge constraint does not delete (15). The simultaneous stabilizer of (14) is \(H=\{\operatorname{diag}(e^{i\vartheta}I_2,e^{-2i\vartheta})\}\cong U(1)\). The fermions in colors \(0,1,2,3\) are neutral. The remaining two complex root colors give 32 complex charged modes with charge proportional to their total occupation minus 16. A neutral-sector eigenvector with nonzero value of (15), tensored with a half-filled charged state, is an \(H\)-singlet. A compact invariant slice bump extends this fiber equivariantly to a physical gauge-singlet wavefunction; continuity preserves a nonzero current expectation near (14). This only establishes that the operator survives on physical states. It does not assert a nonzero value in the actual Gibbs state.

For the decoupled ordinary Gibbs state of the internal block and free center, the cross bilinear in (15) has zero expectation by separate fermion parity. The static conditional Gaussian fermion state likewise kills it, because the central color vector is in the kernel of the instantaneous Yukawa matrix. Neither condition has been proved for the full interacting Gibbs density. The surviving task is precisely a dynamical estimate of these center/internal correlations, together with the divided-difference kinetic terms. The smooth band and staircase reductions provide globally defined targets for such an estimate; they do not supply the missing cancellation or settle the original thermal proposition.
