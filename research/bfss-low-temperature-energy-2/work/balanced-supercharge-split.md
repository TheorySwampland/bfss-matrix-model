# Balanced supercharge split

The smooth commuting probe gives an exact decomposition of the original physical supercharge into two symmetric operators. Their positive squares retain the fast supersymmetric cancellation. The defects are explicit: the Hessian's failure to be a projection, the derivative of the probe's commutator, the residual Yukawa term, and a signed quartic cross term. The kinetic defect also contains a first-order Clifford term; it is not replaced by its principal metric.

The [entry](../ENTRY.md) was read in full. The smooth field is the one in [smooth Moreau quantum transport](smooth-moreau-quantum-transport.md). The coordinate pullback is treated in [homogeneous Moreau transport](homogeneous-moreau-transport.md); the present note concerns a decomposition in the original Cartesian variables. All operator identities first hold on the physical compact smooth core. No minimum root gap, gauge slice, fast-state factorization, or conditional Gibbs law is assumed.

## Definition

Let \(A=(I,a)\) index the \(D=9(N^2-1)\) real configuration coordinates, and put

\[
c_{A,\alpha}=\Gamma^I_{\alpha\beta}\psi_\beta^a,
\qquad
K_\alpha=\frac1{\sqrt N}\sum_Ac_{A,\alpha}p_A,
\]

\[
L_\alpha(Z)=\frac{\sqrt N}{2}
f_{abc}z_I^bz_J^c\Gamma^{IJ}_{\alpha\beta}\psi_\beta^a,
\qquad Q_\alpha=K_\alpha+L_\alpha(X).
\tag{1}
\]

For every fixed \(\alpha\), \(\{c_{A,\alpha},c_{B,\alpha}\}=\delta_{AB}\). Write \(\overline{T_\alpha}=16^{-1}\sum_\alpha T_\alpha\). The original massless physical Hamiltonian is \(\mathsf H_0=\overline{Q_\alpha^2}\).

Use the real Hermitian commutator two-form and its linearization,

\[
\mathcal B(Z)_{IJ}=[Z_I,Z_J]/i,
\qquad
(\mathcal L_ZY)_{IJ}=([Z_I,Y_J]+[Y_I,Z_J])/i,
\quad I<J.
\tag{2}
\]

Their norm sums over \(I<J\) and the real color metric. In particular,

\[
V(Z)=\frac N2\|\mathcal B(Z)\|^2,\qquad
\overline{L_\alpha(Z)^2}=V(Z),\qquad
\overline{dL_{Z,\alpha}[Y]^2}=\frac N2\|\mathcal L_ZY\|^2.
\tag{3}
\]

Let \(B=\nabla\Psi\) be a smooth gauge-equivariant gradient field, with

\[
H=DB,\qquad 0\le H\le2I,\qquad r=X-B,\qquad
E_H=H^2-H.
\tag{4}
\]

The letter \(E_H\) denotes a matrix defect, not a configuration displacement. For a real symmetric matrix field \(M\), define the symmetric differential operators

\[
\pi_{M,A}=\frac12\sum_B\{M_{AB},p_B\}
=-i\left(\sum_BM_{AB}\partial_B+
\frac12\sum_B\partial_BM_{AB}\right),
\qquad
K_{M,\alpha}=\frac1{\sqrt N}\sum_Ac_{A,\alpha}\pi_{M,A}.
\tag{5}
\]

Thus \(K_H+K_{I-H}=K\), with all divergence terms retained. Set

\[
\boxed{
\begin{aligned}
Q_{{\rm s},\alpha}
&=K_{H,\alpha}+L_\alpha(r)-L_\alpha(B),\\
Q_{{\rm f},\alpha}
&=K_{I-H,\alpha}+dL_{B,\alpha}[X].
\end{aligned}}
\tag{6}
\]

Quadratic polarization gives \(L(r)-L(B)+dL_B[X]=L(X)\), so

\[
\boxed{Q_{\rm s}+Q_{\rm f}=Q.}
\tag{7}
\]

Both summands are symmetric and preserve the physical gauge-singlet space. Their subscripts describe the commuting reference limit; no projection of the actual state is made.

## Yukawa defect

For a tuple \(Z\) and a real configuration-space matrix \(M\), define the Hermitian quadratic-fermion multiplication operator

\[
\boxed{
\mathcal Y_Z(M)
=-\frac{i}{16\sqrt N}
\sum_{\alpha,A}c_{A,\alpha}\,
dL_{Z,\alpha}[M e_A].
}
\tag{8}
\]

Here \(dL_Z\) is the algebraic derivative of the quadratic polynomial \(L\), not the derivative of a chosen field \(Z(X)\). Its normalization is

\[
\mathcal Y_Z(I)=\mathcal F(Z),
\tag{9}
\]

where \(\mathcal F\) is the original BFSS Yukawa operator.

There is no surviving first-order momentum operator in the spinor-averaged kinetic–potential cross term. Before averaging, that term contains \(\{c_{A,\alpha},L_\alpha\}\pi_{M,A}\). Its average is zero because
\(\operatorname{tr}(\Gamma^I\Gamma^{JK})=0\), for every \(I,J,K\). The remaining term is exactly the derivative contraction (8). This cancellation applies to a general matrix field \(H\), not only a constant projection.

Define

\[
\boxed{Z_H=\mathcal Y_B(H)+\mathcal Y_X(E_H).}
\tag{10}
\]

The two terms have different meanings. The first depends on

\[
dL_B\circ H=D(L\circ B),
\qquad
\mathcal L_BH=D(\mathcal B\circ B),
\tag{11}
\]

and therefore vanishes when the field is commuting valued. The second measures the Hessian's failure to be a projection.

Differentiating the two multiplication coefficients in (6) gives

\[
\begin{aligned}
D\bigl(L(r)-L(B)\bigr)[v]
&=dL_r[v]-dL_X[Hv],\\
D\bigl(dL_B[X]\bigr)[v]
&=dL_B[v]+dL_X[Hv].
\end{aligned}
\tag{12}
\]

Consequently their exact averaged kinetic–potential terms are

\[
\boxed{
\begin{aligned}
\overline{\{K_H,L(r)-L(B)\}}&=-Z_H,\\
\overline{\{K_{I-H},dL_B[X]\}}&=\mathcal F(B)-Z_H.
\end{aligned}}
\tag{13}
\]

The kinetic–potential part of the cross anticommutator
\(\overline{\{Q_{\rm s},Q_{\rm f}\}}\) is therefore

\[
\boxed{\mathcal F(r)+2Z_H.}
\tag{14}
\]

This retains the residual Yukawa operator. It does not take an absolute norm of the large background term \(\mathcal F(B)\).

There is a direct full-module estimate for (8):

\[
\boxed{
\|\mathcal Y_Z(M)\|
\le\frac{\sqrt D}{2}\|\mathcal L_ZM\|_{\rm HS}.
}
\tag{15}
\]

Indeed \(\|c_{A,\alpha}\|=1/\sqrt2\), and (3) implies
\(\sum_{\alpha,A}\|dL_{Z,\alpha}[Me_A]\|^2
=8N\|\mathcal L_ZM\|_{\rm HS}^2\).
The triangle inequality followed by Cauchy–Schwarz over \(16D\) summands gives (15). The norm on the left is the actual fermion operator norm. In particular,

\[
2\|Z_H\|
\le\sqrt D\left[
\|D(\mathcal B\circ B)\|_{\rm HS}
+\|\mathcal L_X E_H\|_{\rm HS}\right].
\tag{16}
\]

This is quantitative and has no inverse-gap coefficient. It leaves the displayed tensor moments to be controlled.

## Complete kinetic defect

The lower-order Clifford part of the kinetic square must also be retained. Define the constant anti-Hermitian fermion tensors

\[
\mathfrak C_{AB}
=\overline{[c_{A,\alpha},c_{B,\alpha}]}
=\frac1{16}\sum_{\beta,\gamma}
(\Gamma^I\Gamma^J)_{\beta\gamma}
[\psi_\beta^a,\psi_\gamma^b],
\quad A=(I,a),\ B=(J,b).
\tag{17}
\]

For vector fields \(V_A=\sum_BH_{AB}\partial_B\), let

\[
\Omega_{AB}=[V_A,V_B],\qquad
\pi_{\Omega_{AB}}
=-i\left(\Omega_{AB}\cdot\nabla+
\frac12\operatorname{div}\Omega_{AB}\right).
\tag{18}
\]

The half-divergence convention gives
\([\pi_{H,A},\pi_{H,B}]=-i\pi_{\Omega_{AB}}\).
Clifford multiplication then proves

\[
\boxed{
\overline{K_{H,\alpha}^2}
=\frac1{2N}\sum_A\pi_{H,A}^2
-\frac i{4N}\sum_{A,B}\mathfrak C_{AB}\pi_{\Omega_{AB}}.
}
\tag{19}
\]

The second term is a genuine first-order operator. It has not disappeared in the spinor average.

Hessian symmetry supplies an additional cancellation:

\[
\boxed{
\Omega_{AB}^{\ C}
=\partial_B(E_H)_{AC}-\partial_A(E_H)_{BC}.
}
\tag{20}
\]

To verify (20), expand the derivative of \(H^2-H\). The terms involving
\(\partial_AH_{BC}-\partial_BH_{AC}\) cancel, and the remaining terms are exactly \(H_{AD}\partial_DH_{BC}-H_{BD}\partial_DH_{AC}\). Also
\[
[\partial_A-V_A,\partial_B-V_B]=\Omega_{AB}.
\tag{21}
\]
Thus the two frames have the same bracket, and it is a derivative of the same metric defect \(E_H\).

Let \(h=\operatorname{tr}H\) and define
\[
\mathcal C_H=\overline{\{K_{H,\alpha},K_{I-H,\alpha}\}}.
\]
Using (19) for both frames gives the exact expression

\[
\boxed{
\begin{aligned}
\mathcal C_H={}&-\frac1N p^{\mathsf T}E_Hp\\
&+\frac1{4N}\left[
\Delta\operatorname{tr}E_H
-2|\nabla H|_{\rm HS}^2+|\nabla h|^2\right]\\
&+\frac i{2N}\sum_{A,B}\mathfrak C_{AB}\pi_{\Omega_{AB}}.
\end{aligned}}
\tag{22}
\]

For the scalar part, the identity
\[
\sum_A\pi_{M,A}^2
=p^{\mathsf T}M^{\mathsf T}Mp
-\frac12\sum_AV_{M,A}(\operatorname{div}V_{M,A})
-\frac14\sum_A(\operatorname{div}V_{M,A})^2
\]
is applied to \(M=H,I-H\). Since
\(\operatorname{div}H=\nabla h\) and
\[
\Delta\operatorname{tr}E_H
=2|\nabla H|_{\rm HS}^2
+2\operatorname{Tr}(H\nabla^2h)-\Delta h,
\]
it gives the second line of (22). All sums in (17)–(22) use the original Cartesian coordinates.

Equations (20) and (22) identify the precise metric cancellation. If \(H\) is a constant orthogonal projection, the entire kinetic defect vanishes. Merely retaining \(p^{\mathsf T}E_Hp\) would omit both the scalar connection and the Clifford bracket term.

## Positive square comparison

Put

\[
\begin{aligned}
\mathcal B_{\rm s}&=\mathcal B(r)-\mathcal B(B),&
V_{\rm s}&=\frac N2\|\mathcal B_{\rm s}\|^2,\\
\mathcal B_{\rm f}&=\mathcal L_BX,&
V_{\rm f}&=\frac N2\|\mathcal B_{\rm f}\|^2,\\
V_\times&=N\langle\mathcal B_{\rm s},\mathcal B_{\rm f}\rangle.
\end{aligned}
\tag{23}
\]

Then \(\mathcal B_{\rm s}+\mathcal B_{\rm f}=\mathcal B(X)\), so
\(V_{\rm s}+V_{\rm f}+V_\times=V(X)\). Equations (13) give the two full squares:

\[
\boxed{
\begin{aligned}
\overline{Q_{{\rm s},\alpha}^2}
&=\overline{K_{H,\alpha}^2}+V_{\rm s}-Z_H,\\
\overline{Q_{{\rm f},\alpha}^2}
&=\overline{K_{I-H,\alpha}^2}+V_{\rm f}
+\mathcal F(B)-Z_H.
\end{aligned}}
\tag{24}
\]

In particular, each right side of (24) is nonnegative as a quadratic form, despite its signed multiplication and curvature terms. Combining (7), (14), and (22) yields

\[
\boxed{
\overline{Q_{\rm s}^2}+\overline{Q_{\rm f}^2}
=\mathsf H_0-\mathcal C_H
-V_\times-\mathcal F(r)-2Z_H.
}
\tag{25}
\]

This is an identity in the original physical state, not a frozen fast-sector replacement. Positivity of the second square proves, for every physical compact smooth \(\psi\),

\[
\boxed{
\begin{aligned}
\frac1{16}\sum_\alpha\|Q_{{\rm s},\alpha}\psi\|^2
\le{}&\langle\psi,\mathsf H_0\psi\rangle
-\langle\psi,\mathcal C_H\psi\rangle\\
&+\int\left[
|V_\times|+\|\mathcal F(r)+2Z_H\|
\right]|\psi(X)|^2\,dX .
\end{aligned}}
\tag{26}
\]

Thus a projected-supercharge square can be compared with the complete supersymmetric energy without first replacing it by the full kinetic energy. The price is the explicit defect (22) and the multiplication terms in (26). Bound (16) controls the Yukawa tensor by concrete derivatives of the smooth probe. The existing force bound can additionally be used only on the residual:
\[
\|\mathcal F(r)\|
\le\sqrt{240N(N^2-1)}\,|r|.
\tag{27}
\]
No bound on \(\mathcal F(B)\) is required in (26).

## Commuting reference and gauge direction

At a regular commuting tuple \(C\), let \(P\) be the orthogonal projection onto \(T_C\mathcal M\), and put \(Q=I-P\). In a joint diagonal frame, the tangent consists of all traceless diagonal tuple variations and both real gauge directions parallel to each joint root vector \(c_i-c_j\). The normal part of that root is the complex eight-dimensional space orthogonal to \(c_i-c_j\).

The linearized potential supercharge obeys

\[
\ell_C=dL_C,\qquad \boxed{\ell_CP=0.}
\tag{28}
\]

Diagonal tangent variations commute with \(C\). Gauge tangent variations differentiate the identity \([C_I,C_J]=0\), giving the other part of (28). With \(C,P\) frozen, the normal oscillator therefore satisfies

\[
\overline{(K_Q+\ell_C(E))^2}
=T_Q+V_2(C;E)+\mathcal F(C),
\qquad
\overline{\{K_P,K_Q+\ell_C(E)\}}=0.
\tag{29}
\]

All gauge directions remain in \(T_P\). No gauge momentum has been discarded or replaced by a fermion trace.

For the balanced inverse linearization \(u=t^{-1/2}\), the tangent and normal kinetic coefficients are \(t,u\), while
\(\ell_{C/t}(E/u)=u\ell_C(E)\). Hence the averaged linearized square is exactly

\[
\boxed{
\overline{\left[tK_P+u(K_Q+\ell_C(E))\right]^2}
=t^2T_P+\frac1t\left[T_Q+V_2(C;E)+\mathcal F(C)\right].
}
\tag{30}
\]

This is the local supersymmetric cancellation sought by the balanced transport. In the actual smooth field, (10), (20), (22), and (23) retain its departures from this reference.

There is also a useful gauge-weighted estimate without dividing by a joint eigenvalue gap. At a regular nearest decomposition \(X=C+E\), equivariance gives \(H K_A X=K_A B\), where \(K_AZ=i[A,Z]\). Since \(PK_AC=K_AC\),

\[
(H-P)K_AC=K_A(B-C)-H K_AE.
\tag{31}
\]

For an orthonormal color basis \(t_a\), the adjoint Casimir identity and \(0\le H\le2I\) imply

\[
\boxed{
\sum_a\|(H-P)K_{t_a}C\|^2
\le4N|B-C|^2+16N|E|^2.
}
\tag{32}
\]

For the Gaussian-smoothed Moreau field, its residual estimate further gives
\[
\sum_a\|(H-P)K_{t_a}C\|^2
\le32N|E|^2+8ND\sigma^2.
\tag{33}
\]
These are estimates on the naturally weighted gauge vectors. They do not assert a bound after normalizing each such vector by its root length.

## Principal absorption

The second normalized Moreau envelope in [homogeneous Moreau transport](homogeneous-moreau-transport.md) improves the Hessian bound to \(0\le H\le4I/3\): if the preceding Hessian is \(K\le2I\), the new Hessian is \(2K(I+K)^{-1}\), at the appropriate proximal point. Under this improved bound,

\[
\boxed{
2E_H\le\frac34H^2-\frac13H.
}
\tag{34}
\]

This is the scalar inequality \(2(h^2-h)\le3h^2/4-h/3\) on \(0\le h\le4/3\), applied by spectral calculus. It retains a negative term proportional to \(H\), which is useful for estimating curvature against \(H^{1/2}p\). Factoring a single \(H\) out of \(\Omega\) does not by itself bound curvature against \(Hp\): that factor sits on a derivative index, not necessarily on the momentum index.

The following precise relative condition supplies a form estimate. Let \(H^\dagger\) be the Moore–Penrose inverse, assume
\((\partial_AH)\ker H=0\), and define the Hermitian fermionic coefficients

\[
\mathfrak a_C=-\frac i4\sum_{A,B}
\mathfrak C_{AB}\Omega_{AB}^{\ C},
\qquad
\mathscr R_H=\sum_{C,D}
\mathfrak a_C(H^\dagger)_{CD}\mathfrak a_D\ge0.
\tag{35}
\]

The range condition is automatic if \(H>0\). It also holds for a positive fixed-width Gaussian Hessian average: a vector in its kernel lies in the kernel of the nonnegative Hessian integrand almost surely, hence also in the kernel of every averaged derivative. No positive lower eigenvalue bound is imposed.

The Clifford curvature operator in (19) is
\(\mathcal A_H=(2N)^{-1}\sum_C\{\mathfrak a_C,p_C\}\).
The range condition and third-derivative symmetry imply that the vector \((\mathfrak a_C\psi)_C\) belongs to \(\operatorname{ran}H\). Cauchy–Schwarz in the two vectors \(H^{1/2}p\psi\) and \(H^{\dagger/2}\mathfrak a\psi\) therefore gives, for every \(\varepsilon>0\),

\[
\boxed{
|\langle\mathcal A_H\rangle_\psi|
\le\varepsilon\,\frac{\langle p^{\mathsf T}Hp\rangle_\psi}{2N}
+\frac{\langle\mathscr R_H\rangle_\psi}{2\varepsilon N}.
}
\tag{36}
\]

This estimate retains the full first-order curvature before bounding its form.

For an explicit absorption, write the scalar connections of the two frames as

\[
\begin{aligned}
w_H&=-\frac1{4N}\operatorname{Tr}(H\nabla^2h)
-\frac1{8N}|\nabla h|^2,\\
w_{I-H}&=\frac1{4N}\Delta h
-\frac1{4N}\operatorname{Tr}(H\nabla^2h)
-\frac1{8N}|\nabla h|^2.
\end{aligned}
\tag{37}
\]

Thus \(\overline{K_H^2}=(2N)^{-1}p^{\mathsf T}H^2p+w_H+\mathcal A_H\), and the complementary frame has the same \(\mathcal A_H\). Substitute (34) into (25), then use (24) to replace three quarters of the \(H^2\)-weighted kinetic form by three quarters of the slow square. Before bounding curvature, the result is

\[
\begin{aligned}
\frac14q_{\rm s}[\psi]+q_{\rm f}[\psi]
+\frac13\frac{\langle p^{\mathsf T}Hp\rangle_\psi}{2N}
+\frac34\langle V_{\rm s}\rangle_\psi
\le{}&\langle\mathsf H_0\rangle_\psi\\
&+\left\langle
\frac14w_H+w_{I-H}+\frac54\mathcal A_H
-V_\times-\mathcal F(r)-\frac54Z_H
\right\rangle_\psi.
\end{aligned}
\tag{38}
\]

Here \(q_{\rm s},q_{\rm f}\) denote the positive averaged squared norms in (24). Apply (36) with \(\varepsilon=4/15\). Its weighted kinetic contribution cancels the third term on the left of (38). Dropping the other nonnegative terms gives the actual physical form bound

\[
\boxed{
q_{\rm s}[\psi]\le
4\langle\mathsf H_0\rangle_\psi
+\left\langle
W_{\rm geom}-4V_\times-4\mathcal F(r)-5Z_H
+\frac{75}{8N}\mathscr R_H
\right\rangle_\psi,
}
\tag{39}
\]

where the remaining scalar connection is

\[
W_{\rm geom}
=\frac1N\Delta h
-\frac5{4N}\operatorname{Tr}(H\nabla^2h)
-\frac5{8N}|\nabla h|^2.
\tag{40}
\]

Every error in (39) is multiplication. A nonnegative scalar upper bound follows by replacing \(W_{\rm geom},V_\times\) by their absolute values and the signed fermion terms by their operator norms. In particular (39) does not reintroduce the full kinetic energy or an absolute background Yukawa term.

## Relative curvature budget

The remaining rank issue can be stated explicitly. Put
\[
\mathscr I_H
=\sum_A\operatorname{Tr}
\bigl[(\partial_AH)H^\dagger(\partial_AH)\bigr].
\]
For each fixed spinor label, the norm of a Clifford bivector with antisymmetric coefficient matrix \(\omega\) is bounded by
\(\operatorname{Tr}|i\omega|\le\sqrt D\|\omega\|_{\rm HS}\).
Applying this to (35), then using
\(\Omega_{AB}^{\ C}=H_{AD}\partial_DH_{BC}-H_{BD}\partial_DH_{AC}\), proves

\[
\boxed{
\mathscr R_H
\le\frac{D\|H\|^2}{4}\mathscr I_H\,I
\le\frac{4D}{9}\mathscr I_H\,I.
}
\tag{41}
\]

For clarity, the intermediate weighted tensor estimate is
\[
\sum_{A,B,C,D}\Omega_{AB}^{\ C}
(H^\dagger)_{CD}\Omega_{AB}^{\ D}
\le4\|H\|^2\mathscr I_H.
\]
The extra factor \(D\) in (41) comes from the Clifford bivector norm, not from this tensor contraction.

A fixed-width Gaussian Hessian average has a stronger relative derivative bound than separate component estimates would suggest. If
\(H_\sigma=\mathbb E H_0(X+\sigma G)\), with \(0\le H_0\le LI\), vector-valued Gaussian Bessel gives
\[
\sum_A(\partial_AH_\sigma)^2
\le\sigma^{-2}\bigl(\mathbb E H_0^2-H_\sigma^2\bigr)
\le\sigma^{-2}(LH_\sigma-H_\sigma^2).
\]
Multiplication by \(H_\sigma^\dagger\), taking the trace, and cyclicity therefore yield
\[
\boxed{
\mathscr I_{H_\sigma}
\le\frac{L\,\operatorname{rank}H_\sigma-\operatorname{Tr}H_\sigma}{\sigma^2}
\le\frac{LD}{\sigma^2}.
}
\tag{42}
\]
This argument uses no lower bound on the spectrum of \(H_\sigma\). A homogeneous smoothing and a subsequent Moreau envelope require their corresponding chain-rule estimate; (42) is stated here only for the displayed fixed-width average.

Equations (39)–(42) separate a proved physical energy absorption from the remaining rank estimate. The generic bound (41) still loses an additional configuration-dimension factor. Thus (39) has not yet produced the desired rank-uniform infrared bound. The unresolved step is a sharper estimate of \(\mathscr R_H\), or a cancellation of its actual expectation with the other retained terms. The signed potential cross term and the tensor moments in (16) also remain explicit inputs.
