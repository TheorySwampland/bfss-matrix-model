# Energy-filtered plateau obstruction

Date: 2026-10-20. Batch: 063. Status: a fixed-free-energy obstruction to relative second-current control for the quadratic Mellin plateau generator, robust under every compact correction with fixed free-energy support. A complete normal kinetic addition repairs the local free-model estimate. Neither assertion identifies the matched physical BFSS current with this free generator. The unit [ENTRY](../ENTRY.md) was read in full. These deductions await independent review.

The [exterior Dirichlet current](exterior-dirichlet-current.md#flat-collar-obstruction) established the principal obstruction using arbitrarily high frequency at a fixed regular point. The question here is different: does a fixed bounded free-energy filter, or a compact correction of the type used in [threshold current reduction](fixed-rank-threshold-current-reduction.md), remove it? The answer is no. A finite-time argument proves the compact robustness without assuming that the correction has a bounded second commutator.

## Model and filter

Write \(z=(y,x)\), \(r=|y|\), \(s=|x|\), \(t=s/r\), with \(\dim x\ge2\). On a conic collar around \(t=\eta>0\), let

$$
q=r f(t),\qquad
V=\frac{q^2}{2},\qquad
X=\nabla V,\qquad M=\nabla^2V,
\qquad
H=-\Delta,\qquad
A=\frac12(X\cdot p+p\cdot X).
\tag{1}
$$

Assume \(f\) is smooth, convex and positive, \(f'=0\) for \(t\le\eta\), and \(f'>0\) immediately above \(\eta\). Only a smaller collar is used, so \(f-tf'\) is bounded below by a positive constant there. This is the exact flat-start geometry already present in the quadratic Mellin potential; the factor \(1/3\) used in the [spectral current](su4-mellin-spectral-current.md) only changes constants and the time parameter.

Extend \(V\) smoothly through a fixed core and outside the chosen angular patch, keeping \(|X(z)|\le C\langle z\rangle\), bounded first derivatives of \(X\), and the usual homogeneous derivative bounds outside the core. No positivity of this arbitrary extension is assumed. Its complete flow gives the self-adjoint closure of \(A\). All packets below remain, up to rapidly vanishing tails, inside the original collar at radii tending to infinity.

Let \(I\Subset(0,\infty)\) be any nonempty open interval, choose a real \(F\in C_c^\infty(\mathbb R)\) equal to one on a neighborhood of \(\overline I\), and define

$$
A_F=\overline{F(H)AF(H)},\qquad
B=i[H,A]=2p\cdot Mp-\frac12\Delta^2V,\qquad
B_F=i[H,A_F]=F(H)BF(H).
\tag{2}
$$

Here \(B_F\) is bounded. The closure defining \(A_F\) is self-adjoint: on the Schwartz core the smooth free multipliers and linear growth of \(X\) give \(\|A_Fu\|\le C\|\langle z\rangle u\|\), and the commutator with the comparison operator \(1+|z|^2\) is bounded as a quadratic form by \(C\|\langle z\rangle u\|^2\). The usual comparison-operator essential self-adjointness argument applies. The same estimates, or the resolvent commutator on this core, justify the last identity in (2).

Choose a bounded interval \(J\) containing \(\operatorname{supp}F\), and put \(E_J=1_J(H)\). The subspace \(E_JL^2\) reduces \(A_F\), and \(A_F\) is zero on its orthogonal complement. Thus the no-go result concerns a genuinely bounded free-energy space. The argument also applies to a band containing zero, by choosing \(I\) inside its positive-energy interior.

## Fixed-frequency second current

For a unit vector tangent to the \(x\)-sphere, the Hessian eigenvalue and angular flow derivative are

$$
\lambda(t)=\frac{f(t)f'(t)}{t},\qquad
Xt=f\bigl[(1+t^2)f'-tf\bigr].
\tag{3}
$$

Both are homogeneous of degree zero. The principal matrix of the second current is

$$
T=i[B,A]
=2p\cdot Np+\text{a scalar term of order }|z|^{-2},
\qquad
N=2M^2-X\cdot\nabla M.
\tag{4}
$$

The tangential eigenvalue of \(N\) is \(\nu=2\lambda^2-X\lambda\). As \(t\downarrow\eta\), \(Xt\) tends to a strictly negative constant. Smooth flat onset forces \(f''/f'\) to be unbounded above along a sequence; otherwise integrating a bounded logarithmic derivative back to \(\eta\) would contradict \(f'(\eta)=0<f'(t)\). Hence

$$
\frac{\nu(t)}{\lambda(t)}
=2\lambda-X\log\lambda
=-Xt\,\frac{f''}{f'}+O(1)
\longrightarrow+\infty
\quad\text{along a sequence }t_n\downarrow\eta .
\tag{5}
$$

The divergence can be tested at fixed frequency. Fix \(k\ne0\), tangent to the \(x\)-sphere, with \(|k|^2\in I\). For a point \(z_t\) of the chosen ratio and fixed directions, take

$$
u_{R,t}(z)
=R^{-D/4}a\!\left(\frac{z-Rz_t}{R^{1/2}}\right)
e^{ik\cdot(z-Rz_t)},
\qquad
\|a\|_2=1,\quad
\widehat a\in C_c^\infty,\quad D=\dim z.
\tag{6}
$$

For large \(R\), these normalized Schwartz vectors belong exactly to \(1_I(H)L^2\), because their Fourier supports are contained in \(k+R^{-1/2}\operatorname{supp}\widehat a\). They converge weakly to zero. Freezing the homogeneous coefficients at \(Rz_t\), with envelope derivatives of order \(R^{-1/2}\), gives

$$
\begin{aligned}
\langle u_{R,t},B_Fu_{R,t}\rangle
&\longrightarrow 2|k|^2\lambda(t),\\
\langle u_{R,t},i[B_F,A_F]u_{R,t}\rangle
&\longrightarrow 2|k|^2\nu(t).
\end{aligned}
\tag{7}
$$

The second limit includes the filter terms. Since \(F=1\) on a fixed momentum neighborhood of \(k\), applying \(1-F(H)\) to either \(Au_{R,t}\) or \(Bu_{R,t}\) gives a rapidly vanishing norm. This follows by Fourier integration by parts on the slowly varying coefficient times the Schwartz packet; the at-most-linear coefficient growth can be absorbed by taking additional integrations. Thus the intervening \(F(H)^2\) in the filtered second commutator does not change its limit.

For each \(t_n\), choose \(R\) large enough that the errors in (7) are small compared with \(\lambda(t_n)\). Equations (5)--(7) rule out a finite constant in

$$
i[B_F,A_F]\le C B_F
\tag{8}
$$

even when tests are restricted to the single prescribed interval \(I\). No momentum tending to infinity is used. If both current blocks in (7) are changed by bounded compact operators, the same diagonal choice proves the same conclusion.

## Finite-time crossing

There is a stronger version that does not require compactness, or even existence as a bounded operator, of the corrected second current. Start the packet (6) at a fixed point \(z_0\) with \(t_0<\eta\), sufficiently close to \(\eta\), and retain a nonzero child-tangential momentum \(k_0\) with \(|k_0|^2\) in the interior of \(I\).

Write \(U_A(\tau)=e^{i\tau A}\). If \(\Phi_\tau\) is the position flow of \(X\), then

$$
(U_A(\tau)u)(z)
=|\det D\Phi_\tau(z)|^{1/2}u(\Phi_\tau(z)).
\tag{9}
$$

The transported packet center and covector therefore satisfy

$$
\dot z=-X(z),\qquad
\dot\xi=M(z)\xi,\qquad
\dot t=f\bigl[tf-(1+t^2)f'\bigr].
\tag{10}
$$

Near \(\eta\), the last expression is strictly positive. The directions of \(y\) and \(x\) are fixed by this radial field. An initially child-tangential covector stays child-tangential and satisfies

$$
\xi(\tau)=\exp\!\left(\int_0^\tau\lambda(t(v))\,dv\right)k_0 .
\tag{11}
$$

Choose \(t_0<\eta<t_1\) sufficiently close together. There is a fixed finite \(\tau_1>0\) at which the trajectory reaches \(t_1\), while \(|\xi(\tau)|^2\) stays in a compact subinterval of \(I\) for \(0\le\tau\le\tau_1\). Since \(\lambda(t_0)=0\) and \(\lambda(t_1)>0\), the unfiltered flow gives

$$
\begin{aligned}
\langle u_R,B_Fu_R\rangle&\longrightarrow0,\\
\langle U_A(\tau_1)u_R,B_FU_A(\tau_1)u_R\rangle
&\longrightarrow b_1
:=2\lambda(t_1)|\xi(\tau_1)|^2>0 .
\end{aligned}
\tag{12}
$$

Here and below \(u_R=u_{R,t_0}\). Its initial vanishing current is the missing child derivative on the exact plateau, rather than a small nonzero eigenvalue of the first current.

## Filtered propagation

For clarity, the spatial scaling behind (12) is explicit. Put \(h=R^{-1}\) and rescale \(z=R\zeta\). The packet becomes an \(h\)-coherent packet of width \(h^{1/2}\), the free filter is \(F(|hD_\zeta|^2)\), and the unfiltered generator is \(h^{-1}\) times the symmetric quantization of \(X(\zeta)\cdot\xi\). Thus a fixed \(\tau\) follows (10), rather than a vanishing classical time.

Equation (9) also proves the needed propagation estimate directly. On the packet neighborhood the flow map has bounded first derivatives and \(j\)-th physical derivatives of order \(R^{1-j}\). The transported amplitude remains concentrated on width \(R^{1/2}\), and its local phase gradient differs from \(\xi(\tau)\) by \(O(R^{-1/2})\). The momentum trajectory has a fixed positive distance from the region where \(F\ne1\).

Split off a slightly larger packet neighborhood. Its complement has arbitrary inverse-power tails from the Schwartz envelope. On the neighborhood, Fourier integration by parts against momenta outside the \(F=1\) region has a uniformly nonzero phase gradient. Repeating this with polynomial weights and finitely many derivatives proves, for every \(N\),

$$
\sup_{0\le\tau\le\tau_1}
\left(
\|(1-F(H))U_A(\tau)u_R\|
+\|A(1-F(H))U_A(\tau)u_R\|
+\|(1-F(H))AU_A(\tau)u_R\|
\right)
=O(R^{-N}).
\tag{13}
$$

The same estimate holds with the bounded first-current coefficients inserted. A core modification contributes only the already separated tails. Since
\(A_F-A=F(H)A(F(H)-1)+(F(H)-1)A\), Duhamel's formula and (13) yield

$$
\sup_{0\le\tau\le\tau_1}
\|(e^{i\tau A_F}-e^{i\tau A})u_R\|
=O(R^{-N})
\quad\text{for every }N .
\tag{14}
$$

The vectors in (9) are Schwartz for the fixed finite time interval, so the Duhamel identity first holds on the common core and then closes. In particular (12) holds with \(U_A(\tau_1)\) replaced by \(e^{i\tau_1A_F}\).

## Compact correction theorem

Let \(K=K^*\) be any bounded compact operator with \(K=E_JKE_J\), and define

$$
A_K=A_F+K,\qquad
C=i[H,K],\qquad
B_K=i[H,A_K]=B_F+C .
\tag{15}
$$

The bounded operator \(HE_J\) shows that \(C\) is bounded and compact. No derivative of \(K\) under the \(A_F\) flow is needed. Moreover,

$$
e^{i\tau A_K}-e^{i\tau A_F}
=i\int_0^\tau
e^{i(\tau-v)A_K}K e^{ivA_F}\,dv
\quad\text{is compact}.
\tag{16}
$$

The integral is a norm integral of compact operators: multiplication of a compact operator by a strongly continuous unitary group is norm continuous. Since \(u_R\rightharpoonup0\), (12)--(16) imply

$$
\boxed{
\langle u_R,B_Ku_R\rangle\longrightarrow0,\qquad
\langle e^{i\tau_1A_K}u_R,
B_Ke^{i\tau_1A_K}u_R\rangle\longrightarrow b_1>0 .
}
\tag{17}
$$

Therefore no finite constant \(C_{\tau_1}\) can give
\(e^{-i\tau_1A_K}B_Ke^{i\tau_1A_K}\le C_{\tau_1}B_K\) on \(E_JL^2\). In particular, if \(B_K\ge0\), the homogeneous relative second-current condition

$$
\left|
\langle v,i[B_K,A_K]v\rangle
\right|
\le C\langle v,B_Kv\rangle
\tag{18}
$$

cannot hold on \(D(A_K)\cap E_JL^2\), with the commutator interpreted as its weak quadratic form. Indeed boundedness of \(B_K\) makes (18) a bounded Hilbert-space commutator form, so differentiation of its unitary orbit and Gronwall's inequality give the contradicted comparison with \(C_{\tau_1}=e^{C\tau_1}\).

This proves more than persistence of a principal symbol. Every compact, fixed-energy correction to this \(A_F\) fails to make its positive first current relatively \(C^1\) under its own flow. The finite-rank atom removal and compact negative-part averaging in the threshold-reduction note belong to this correction class whenever they are attached to this free filtered generator. Their actual second commutators need not be checked. The theorem does not say that the other conjugate operators in that note coincide with \(A_F\), or that their established ordinary Hölder/Dini regularity fails.

If a proposed compact correction does not make \(B_K\) nonnegative, it already fails the positive-current premise. If it does, (17) blocks the additional homogeneous regularity premise. This distinguishes the obstruction from removal of point-spectrum atoms.

## Complete child kinetic repair

There is a concrete local free-model repair, and it is noncompact. On a slightly enlarged collar assume

$$
f\ge f_0>0,\qquad f-tf'\ge a_0>0,\qquad
B[u]\ge c_0\|\rho^{-1}u\|^2,\qquad \rho=|z|.
\tag{19}
$$

The last premise is the actual Hardy positivity supplied by the common-weight Mellin construction, not a consequence of convexity alone. It is imposed on smooth compact tests in this collar. For any fixed \(\varepsilon>0\), set

$$
D_x=\frac12(x\cdot p_x+p_x\cdot x),\qquad
A_\varepsilon=A+\varepsilon D_x,\qquad
M_\varepsilon=M+\varepsilon P_x,\qquad
S_\varepsilon=i[H,A_\varepsilon]=B+2\varepsilon p_x^2 .
\tag{20}
$$

Here \(P_x\) is the orthogonal projector onto the complete normal coordinate space. The radial \(y,x\) block of \(M\) is

$$
\begin{pmatrix}
(f-tf')^2+t^2ff''&
ff'-t(f'^2+ff'')\\
ff'-t(f'^2+ff'')&
f'^2+ff''
\end{pmatrix}.
\tag{21}
$$

Its determinant is \(f^3f''\ge0\). Adding \(\varepsilon\) to its lower-right entry makes the determinant at least \(\varepsilon(f-tf')^2\). The macro tangential eigenvalue is \(f(f-tf')\), and the child tangential eigenvalue becomes \(\lambda+\varepsilon\). On the compact angular collar these facts prove \(M_\varepsilon\ge c_\varepsilon I\), including the mixed radial block.

Since \(|\Delta^2V|\le C\rho^{-2}\), equations (19)--(20) give

$$
\|\nabla u\|^2+\|\rho^{-1}u\|^2
\le C_\varepsilon S_\varepsilon[u].
\tag{22}
$$

Indeed the Hardy term is controlled first by \(S_\varepsilon\ge B\), and the gradient then follows from its uniformly positive Hessian term after retaining the biharmonic term. No inverse-square term is discarded.

The second current has principal matrix

$$
N_\varepsilon
=2M_\varepsilon^2-
(X+\varepsilon x)\cdot\nabla M_\varepsilon .
\tag{23}
$$

Here \(\varepsilon x\) means the vector with zero macro component. Its coefficients are bounded on the collar, while its scalar term is bounded by \(C_\varepsilon\rho^{-2}\). Thus (22) proves the full local form estimate

$$
\boxed{
\left|i[S_\varepsilon,A_\varepsilon][u]\right|
\le C_\varepsilon S_\varepsilon[u].
}
\tag{24}
$$

The original critical source estimate is retained: the additional term satisfies
\(\|\rho^{-1}D_xu\|\le C(\|p_xu\|+\|\rho^{-1}u\|)\), which is controlled by \(S_\varepsilon[u]^{1/2}\). Thus the repair supplies the derivative direction and the source control required by the model homogeneous method.

Equation (24) is a local collar estimate. A global realization must control padded collar cutoff terms and preserve its form domain; local ellipticity does not prove that its flow preserves the collar. Compatibility also requires the entire child dilation. Under an orthogonal Jacobi refinement,

$$
D_x=D_{\rm new\ center}+\sum_jD_{\rm final\ child,j}.
\tag{25}
$$

Omitting the new center term would change the operator on the common refinement. No child continuum is projected out in (20) or (25). The energy-filtered child kinetic term is noncompact: the translated fixed-frequency packets on the exact plateau have a nonzero limiting \(p_x^2\) expectation.

For an interacting BFSS child, its ordinary coordinate dilation instead gives \(i[H_{\rm child},D_x]=2T_{\rm child}-4U_{\rm child}-Y_{\rm child}\), with the quartic bosonic and linear fermionic terms retained. It does not supply the positive term in (20). A physical repair must therefore establish a positive complete-child current with the necessary normal derivative control and compatible refinement behavior. The already proved compact atom and core corrections cannot supply this missing noncompact derivative form for the unmodified Mellin plateau generator.
