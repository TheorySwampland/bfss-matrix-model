# Quartic spectral response

The actual Gibbs response bound \(\langle\operatorname{Tr}K_0^2\rangle=O(N^4)\) remains open. This probe proves a new deterministic estimate
\[
\boxed{\operatorname{Tr}K_0^2\le\operatorname{Tr}K^2
\le288N B_5\le9216N^2 A_8,}
\tag{1}
\]
where \(A_8=\sum_I\operatorname{Tr}X_I^8\) and \(B_5\ge0\) is the variation of the original quartic potential under \(\delta X_I=P_0(X_I^5)\). It also extends the actual singlet Gibbs Ward identity to the fifth and seventh power fields, with explicit positive quantum corrections and a Yukawa allowance of order \(N^2\). Consequently either the actual estimate \(\langle B_5\rangle=O(N^3)\), the stronger sufficient stress estimate \(\langle\mathcal T_5\rangle=O(N^3)\), or the proposed \(\langle A_8\rangle=O(N^2)\) would close the response target. None of these new thermal estimates is established here.

Lacia read the complete [entry](../ENTRY.md), [problem](../input/problem.md), [new task](../msg/quartic-response-task18.md), [physical separated pin](physical-separated-pin.md), [prior moment response](../msg/single-trace-moment-response18.md), [its independent review](../msg/single-trace-moment-review18.md), and [prior cubic domain argument](../msg/single-trace-stress-response18.md) before extending that work. The earlier \(A_4=O(N)\) question is already reduced to a genuine thermal kinetic stress and is still open. The positive conditional Gaussian argument does not apply to the complete fermionic, holonomy-projected weight. The present note does not assume that prior moment estimate or duplicate the separate \(\nabla V\) stress investigation.

The complete new supporting derivations are the [matrix estimate](../msg/quartic-spectral-response18-schatten.md), [physical Ward argument](../msg/quartic-spectral-response18-ward.md), and [conditional hierarchy and obstruction](../msg/quartic-spectral-response18-obstruction.md). The [independent main review](quartic-spectral-response-review.md) records the final audit. Every statement concerns the prescribed nine matrices, sixteen adjoint Majoranas, ordinary complete singlet trace, fixed \(m>0\), and inverse temperature in a compact positive interval. This canonical source preserves every displayed and inline mathematical block from the frozen [derivation](../msg/quartic-spectral-response18.md).

## Definition

Write \(H=T+V+F+M\), where \(F\) is the full Yukawa multiplication operator and
\[
T=\frac1{2N}\sum_{I,a}(p_I^a)^2,\quad
V=\frac N4\sum_{I,J}\|[X_I,X_J]\|_{\rm HS}^2,\quad
M=\frac{Nm^2}{2}R^2,\quad
R^2=\sum_I\operatorname{Tr}X_I^2.
\tag{2}
\]
Set \(A_{2p}=\sum_I\operatorname{Tr}X_I^{2p}\), \(P_0(Y)=Y-\operatorname{Tr}(Y)1/N\), and retain the response matrices from the completed [corner variance theorem](quartic-corner-variance.md):
\[
G_I=\nabla_I V=N\sum_J[X_J,[X_J,X_I]],\qquad
K=\frac12\sum_I\{X_I,G_I\},\qquad
K_0=K-\frac{4V}{N}1.
\tag{3}
\]
In particular \(\operatorname{Tr}K=4V\), so \(\operatorname{Tr}K_0^2=\operatorname{Tr}K^2-16V^2/N\). The notation \(\mathcal T_q\) below distinguishes a scalar kinetic stress from the matrix \(K\).

For \(q=3,5,7\), define
\[
\begin{aligned}
f_{q,I}&=P_0(X_I^q),&
\mathcal T_q&=\frac1N\sum_{I,a,b}p_I^a(Df_{q,I})_{ab}p_I^b,\\
B_q&=\delta_{f_q}V,&
J_q&=\delta_{f_q}F,&
Q_q&=\frac1{4N}\Delta\operatorname{div}f_q.
\end{aligned}
\tag{4}
\]
The stress is a nonnegative quadratic form: the derivative of the odd monotone scalar function \(t^q\) has nonnegative divided differences, and restriction to traceless Hermitian tangent vectors preserves that sign. The quartic variation is also nonnegative:
\[
B_q=N\sum_{I,J}\operatorname{Re}\operatorname{Tr}
[X_I,X_J]^*[X_I^q,X_J]\ge0.
\tag{5}
\]
In an eigenbasis of \(X_I\), its ordered-pair summand is
\[
N\sum_{a,b}(x_a-x_b)^2D_q(x_a,x_b)|(X_J)_{ab}|^2,\qquad
D_q(x,y)=\frac{x^q-y^q}{x-y}\ge0,
\tag{6}
\]
with the continuous diagonal value. Trace subtraction affects neither (5) nor the mass derivative \(\delta_{f_q}M=Nm^2A_{q+1}\).

## Matrix estimate

For one unordered flavor pair put \(X=X_I\), \(Y=X_J\), \(C=[X,Y]\), and \(S=X^2+Y^2\). Its contribution to \(K\) is
\[
K_{IJ}=N(-C^2+XCY-YCX).
\tag{7}
\]
To verify this, combine the two ordered terms in the anticommutator definition (3); they give \(N(\{Y,[X,C]\}-\{X,[Y,C]\})/2\), which expands to (7).

Let \(D=iC\), a Hermitian matrix. Since
\[
S\pm D=(X\pm iY)^*(X\pm iY)\ge0,
\tag{8}
\]
an eigenbasis of \(D\) gives \(|d_a|\le S_{aa}\) and \(S_{aa}^2\le(S^2)_{aa}\). Thus
\[
\operatorname{Tr}D^4\le\operatorname{Tr}(D^2S^2)
\le2\operatorname{Tr}\bigl(D^2(X^4+Y^4)\bigr).
\tag{9}
\]
The last step uses the valid operator inequality \(S^2\le2(X^4+Y^4)\), which follows from \((X^2-Y^2)^2\ge0\). The first step is a trace argument in the \(D\) eigenbasis; it does not assert an operator-square monotonicity theorem.

Put \(u_X=\operatorname{Tr}(C^*C X^4)\) and \(u_Y=\operatorname{Tr}(C^*C Y^4)\). Left multiplication by \(X^2\) and right multiplication by \(Y^2\) commute as nonnegative operators on Hilbert–Schmidt matrices, so their product is at most half the sum of their squares. Since \(CC^*=C^*C\), this gives
\[
\|C^2\|_{\rm HS}^2\le2(u_X+u_Y),\qquad
\|XCY\|_{\rm HS}^2,\ \|YCX\|_{\rm HS}^2
\le\frac{u_X+u_Y}{2}.
\tag{10}
\]
The triangle inequality in (7) therefore implies
\[
\|K_{IJ}\|_{\rm HS}^2\le8N^2(u_X+u_Y).
\tag{11}
\]
The exact scalar identity
\[
D_5(x,y)-\frac{x^4+y^4}{2}
=\frac12(x^2+y^2)(x+y)^2\ge0
\tag{12}
\]
and symmetry of \(|C_{ab}|^2\) show that the pair contribution to (5) satisfies \(B_{5,IJ}\ge N(u_X+u_Y)\). Hence \(\|K_{IJ}\|_{\rm HS}^2\le8NB_{5,IJ}\). There are \(36\) unordered pairs, and Hilbert–Schmidt Cauchy–Schwarz proves \(\operatorname{Tr}K^2\le288NB_5\).

For the last inequality in (1), let \(a_I=\operatorname{Tr}X_I^8\). Expanding one ordered trace in \(B_5/N\) gives four words, each with six copies of \(X_I\) and two of \(X_J\). Schatten Hölder bounds the absolute trace of each word by \(a_I^{3/4}a_J^{1/4}\). Weighted Young and summation over \(I\ne J\) give
\[
B_5\le4N\sum_{I\ne J}a_I^{3/4}a_J^{1/4}
\le32N A_8.
\tag{13}
\]
This proves (1) without a Gaussian or Gibbs hypothesis. The matrix-estimate note also checks simultaneous sharpness of the two uncentered constants using nine equal-amplitude anticommuting Hermitian Clifford matrices in dimension sixteen. Embedding the same matrices into a fixed sixteen-dimensional block of growing rank gives \(\operatorname{Tr}K_0^2=(1-16/N)\operatorname{Tr}K^2\), proving that the constants cannot be reduced uniformly in rank for the centered response either.

## Physical Ward identity

The exact full-singlet Gibbs identity is
\[
\boxed{Nm^2\langle A_{q+1}\rangle+\langle B_q+J_q\rangle
=\langle\mathcal T_q\rangle-\langle Q_q\rangle,
\qquad q=3,5,7.}
\tag{14}
\]
For completeness the analytic mechanism is specified here; the Ward note supplies its full bounds. For \(q=2p-1\), use
\[
h_{q,L}(t)=\int_0^t
\frac{q s^{q-1}}{(1+s^2/L^2)^{p-1}}\,ds,\qquad
f_{q,L,I}=P_0h_{q,L}(X_I).
\tag{15}
\]
At fixed \(N,L\) this field is smooth, globally Lipschitz, and grows at most linearly. Its complete coordinate flow is equivariant; its unitary pullback with Jacobian half-density preserves the full physical Hilbert space and entropy. The Gibbs variational principle gives zero first variation along that flow. On the smooth core the kinetic variation is precisely \(\mathcal T_{q,L}-(4N)^{-1}\Delta\operatorname{div}f_{q,L}\), including the half-density correction.

The scalar derivatives obey \(0\le h'_{q,L}(t)\uparrow q t^{q-1}\), \(0\le t h_{q,L}(t)\uparrow t^{q+1}\), and \(|h'''_{q,L}(t)|\le C_q|t|^{q-3}\), uniformly in \(L\), with the exponent interpreted as zero at \(q=3\). Consequently the positive kinetic forms and positive quartic variations increase to those in (4). The radial Laplacian formula and the divided-difference representation give a bound
\[
\left|\frac1{4N}\Delta\operatorname{div}f_{q,L}(X)\right|
\le C_q N^2(1+R^{q-3}).
\tag{16}
\]
The harmless \(1\) permits a common statement at the origin. This bound is used for fixed-rank domination, not as the final rank estimate for the quantum correction.

The established actual Gibbs moments \(\langle R^{2j}\rangle=O(N^j)\) make every limiting multiplication term integrable. Indeed
\[
0\le B_q\le4qR^{q-1}V,\qquad
\|J_{q,L}\|\le8(N-1)\sum_I\operatorname{Tr}|X_I|^q.
\tag{17}
\]
The truncated Ward identity and (16) first bound \(\langle\mathcal T_{q,L}\rangle\) at each fixed rank, so monotone convergence proves finiteness of the limiting stress rather than presupposing it. Dominated convergence for the remaining terms then gives (14). No bare cyclic trace of an unbounded commutator, charged-coordinate KMS identity, or classical equipartition is used.

## Quantum correction

For one matrix write \(s_j=\operatorname{Tr}X^j\), \(s_0=N\), \(s_1=0\). Traceless completeness gives
\[
\operatorname{div}P_0(X^q)
=\sum_{j=0}^{q-1}s_js_{q-1-j}-\frac qN s_{q-1},
\quad
\Delta s_r=r\sum_{j=0}^{r-2}s_js_{r-2-j}
-\frac{r(r-1)}N s_{r-2}.
\tag{18}
\]
For products one also uses
\[
\nabla s_r\cdot\nabla s_s
=rs\left(s_{r+s-2}-\frac{s_{r-1}s_{s-1}}N\right).
\tag{19}
\]
Taking one more Laplacian in (18), summing over flavors, and dividing by \(4N\) gives
\[
\begin{aligned}
Q_3&=\frac{9(2N^2-3)(N^2-1)}{2N^2},\\
Q_5&=\left(5N-\frac{15}N+\frac{15}{N^3}\right)A_2,\\
Q_7&=\left(7N-\frac{49}{2N}+\frac{105}{2N^3}\right)A_4
+\left(7-\frac{21}{N^2}\right)
\sum_I(\operatorname{Tr}X_I^2)^2.
\end{aligned}
\tag{20}
\]
Every coefficient is positive for \(N\ge2\). The explicit useful bounds are
\[
0\le Q_3\le9N^2,\qquad
0\le Q_5\le5NA_2,\qquad
0\le Q_7\le7NA_4+7R^4,\qquad Q_7\le14NA_4.
\tag{21}
\]
The last expression in (21) uses the separate inequality \(\sum_I(\operatorname{Tr}X_I^2)^2\le NA_4\) directly in (20); it is not deduced by bounding \(R^4\) by \(NA_4\). Thus the existing actual radial moments give \(\langle Q_5\rangle=O(N^2)\) and \(\langle Q_7\rangle=O(N^3)\), while a future \(A_4=O(N)\) estimate would reduce the latter to \(O(N^2)\).

## Yukawa allowance

The previously checked root-CAR norm retains all sixteen Majoranas:
\[
\|F_I(Y)\|=8\sum_{a<b}|y_a-y_b|.
\tag{22}
\]
For ordered eigenvalues of \(X_I\), let \(w_a=2a-N-1\). Hölder over eigenvalues and the nine flavors, followed by midpoint convexity of \(|t|^{2p}\), gives
\[
\begin{aligned}
\|J_{2p-1}\|
&\le8\,9^{1/(2p)}
\left(\sum_a|w_a|^{2p}\right)^{1/(2p)}
A_{2p}^{(2p-1)/(2p)}\\
&\le8\left(\frac9{2p+1}\right)^{1/(2p)}
N^{1+1/(2p)}A_{2p}^{1-1/(2p)}.
\end{aligned}
\tag{23}
\]
In the second line the \(w_a\) are midpoints of \(N\) intervals of length two partitioning \([-N,N]\), so \(\sum_a|w_a|^{2p}\le N^{2p+1}/(2p+1)\). Maximizing \(bs^{1-1/(2p)}-\varepsilon Nm^2s\) proves
\[
\|J_{2p-1}\|\le\varepsilon Nm^2A_{2p}
+C_{p,\varepsilon,m}N^2,\quad
C_{p,\varepsilon,m}=
\frac{9\,8^{2p}(2p-1)^{2p-1}}
{(2p+1)(2p)^{2p}\varepsilon^{2p-1}m^{4p-2}}.
\tag{24}
\]
For \(p=4\), this simplifies to \(C_{4,\varepsilon,m}=7^7/(\varepsilon^7m^{14})\). Thus the full fermionic current causes no excess rank power in this hierarchy.

## Conditional closure

Dropping only the nonnegative \(Q_q\), and using (24), gives the actual inequality
\[
(1-\varepsilon)Nm^2\langle A_{q+1}\rangle+\langle B_q\rangle
\le\langle\mathcal T_q\rangle+C_{p,\varepsilon,m}N^2,
\qquad 0<\varepsilon<1.
\tag{25}
\]
Combining \(q=5\) with (1) gives the explicit new response bound
\[
\boxed{\langle\operatorname{Tr}K_0^2\rangle
\le288N\langle B_5\rangle
\le288N\langle\mathcal T_5\rangle
+288C_{3,\varepsilon,m}N^3.}
\tag{26}
\]
Therefore \(\langle\mathcal T_5\rangle=O(N^3)\) is sufficient for the desired response and also forces \(\langle A_6\rangle=O(N^2)\). An absorbable hypothesis
\[
\langle\mathcal T_5\rangle
\le\theta Nm^2\langle A_6\rangle+C N^3,\qquad\theta<1,
\tag{27}
\]
is also sufficient: choose \(0<\varepsilon<1-\theta\) in (25). These are upper bounds on the actual state, not operator inequalities proved in this note.

For the original eighth-moment route, put \(\mathcal E_q=\mathcal T_q-B_q\). The exact identity retains a simpler scalar relation:
\[
(1-\varepsilon)Nm^2\langle A_{q+1}\rangle+\langle Q_q\rangle-CN^2
\le\langle\mathcal E_q\rangle
\le(1+\varepsilon)Nm^2\langle A_{q+1}\rangle+\langle Q_q\rangle+CN^2.
\tag{28}
\]
Since \(\langle Q_7\rangle=O(N^3)\) is already established, (28) proves the precise equivalence
\[
\boxed{\langle A_8\rangle=O(N^2)
\quad\Longleftrightarrow\quad
\langle\mathcal E_7\rangle\le C N^3.}
\tag{29}
\]
The right side is deliberately an upper bound; the lower inequality in (28) prevents an unbounded negative excess from being mistaken for success. A bound on \(\mathcal T_7\) is stronger and also sufficient.

The fifth excess \(\mathcal E_5=\mathcal T_5-B_5\) has a different consequence: an upper bound of order \(N^3\) controls \(A_6\), but it subtracts the quantity \(B_5\) needed in (26). It therefore cannot replace the raw stress there. As a pointwise diagnostic, put \(D=\operatorname{diag}(1,-1,0,\ldots)\), \(B=E_{12}+E_{21}\), \(X_1=N^{1/3}D\), and \(X_2=N^{1/6}B\), with other matrices zero. Then \(R^2=2(N^{2/3}+N^{1/3})\), \(V=4N^2\), and \(A_6=2(N^2+N)\), whereas \(B_5=8(N^{10/3}+N^{8/3})\). Thus even the scalar conclusion \(A_6=O(N^2)\), together with the displayed radius and potential scales, does not imply \(B_5=O(N^3)\). This configuration is not a claim about Gibbs probability.

A possible closed natural-moment hierarchy would be the family of actual-state estimates
\[
\langle\mathcal E_{2p-1}\rangle
\le\theta_p Nm^2\langle A_{2p}\rangle
+C_pN\langle A_{2p-2}\rangle+C_pN^2,\qquad
\theta_p<1,\quad p=2,3,4.
\tag{30}
\]
Starting from the proved \(A_2=O(N)\), choose \(\varepsilon<1-\theta_p\) in (28), discard \(Q_{2p-1}\ge0\), and divide by \(N\). This yields \(A_4,A_6,A_8=O(N)\) successively. Equation (30) is an explicit additional hypothesis; the Ward identity alone does not establish it.

## Established scale

The safe radial multiplier theorem in the completed [corner result](quartic-corner-variance.md) gives \(\langle R^{2j}V\rangle=O(N^{j+2})\). Therefore (17), with \(j=p-1\), and the known \(\langle A_{2p}\rangle\le\langle R^{2p}\rangle=O(N^p)\) prove only
\[
\langle B_{2p-1}\rangle=O(N^{p+1}),\qquad
\langle\mathcal T_{2p-1}\rangle=O(N^{p+1}),
\quad p=2,3,4.
\tag{31}
\]
The stress estimate follows from the already justified Ward identity, (20), and (24). In particular the current bound for \(B_5\) is \(O(N^4)\), one power above that needed in (26), and the new deterministic bridge recovers the existing \(\langle\operatorname{Tr}K_0^2\rangle=O(N^5)\) without improving it.

There is also a precise optional spectral-tail input for the \(A_8\) route. If \(L_*=\max_I\|X_I\|_{\rm op}\), then
\[
\Pr_\rho\{L_*>L_0N^{1/6}\}\le C N^{-4}
\quad\Longrightarrow\quad
\langle A_8\rangle=O(N^2).
\tag{32}
\]
On the complementary event use \(A_8\le L_*^6R^2\); on the event use \(A_8\le R^8\), Cauchy–Schwarz, and \(\langle R^{16}\rangle=O(N^8)\). The existing radial tail does not prove (32): a single eigenvalue of this size has quadratic mass cost of order \(N^{4/3}\), below its \(e^{CN^2}\) comparison allowance.

The separate obstruction note constructs invariant smooth physical states with \(\langle H^2\rangle=O(N^4)\), \(\langle V^2\rangle=O(N^4)\), and \(\langle R^{2j}\rangle=O_j(N^j)\) for every fixed \(j\), but much larger nonlinear kinetic stress. Multiplication of its real scalar amplitude by the invariant phase \(e^{icNR^2}\) changes that stress by exactly \(4c^2qN\langle A_{q+1}\rangle\), without changing any position moments. This family is not claimed to be Gibbs. It rules out replacing the required actual thermal input by a state-universal kinematic assertion.

The new unconditional conclusion is the estimate (1), together with the complete fifth/seventh physical Ward identity and explicit corrections. A new sufficient actual Gibbs input for improving corner variance is the positive weighted-commutator estimate \(\langle B_5\rangle=O(N^3)\), or one of the sufficient stress or spectral criteria above. These inputs remain open. No full-sequence rank limit, mass-removal limit, or low-temperature coefficient follows.
