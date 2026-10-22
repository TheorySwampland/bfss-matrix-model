# Spectator planar geometric row

Date: 2026-10-22. Batch: 074. Status: exact symmetry separation, convergent geometric growing rows, and their coisotropic and constraint geometry along the actual connected tail; new deductions await independent review. The unit [ENTRY](../ENTRY.md) was read fully. Inputs are the accepted [fixed-space symmetries](spectator-fixed-section-outgoing-map.md#concrete-reduced-attachment-system), [actual connected tail](spectator-planar-finite-flight.md#actual-attachment), [full variational coefficient bound](spectator-planar-tail-indicial.md#regular-singular-system), and [constraint slice](spectator-planar-constraint-slice.md). No numerical calculation, old certificate, or Hessian is rerun.

## Result

Fix a finite input time on the actual batch-069 trajectory, its true endpoint \(T\), and

$$
u=T-t,\qquad u_0=T-t_0,\qquad
r=\frac{u}{u_0},\qquad \tau=\log(u_0/u).
\tag{1}
$$

Let \(\Psi(t,t_0)\) be its full ninety-dimensional canonical Jacobi transfer. For a variation \(z=(y,\pi)\), define the three geometric shear rows at the output time:

$$
\begin{aligned}
U_{\rm ax}(u)z&=\frac{u^2\pi_A+4u y_A}{7},\\
U_{13}(u)z&=\frac{u^2\pi_{13}+3u y_{13}}5,\\
U_{23}(u)z&=\frac{u^2\pi_{23}+3u y_{23}}5.
\end{aligned}
\tag{2}
$$

Here \(A\) is the mass-one axial shear coordinate, and \(13,23\) are mass-one off-axis shear coordinates. Their physical momenta equal their velocities. These are fluctuation observables; centering an absolute linear observable at the base changes only a scalar.

Put \(R_j(r)=U_j(u)\Psi(t,t_0)\), and \(k_{\rm ax}=2\), \(k_{13}=k_{23}=1\). There are fixed nonzero input rows \(L_j\) such that

$$
\boxed{\quad
r^{k_j}R_j(r)=L_j+O(r^{1/2}),
\qquad j={\rm ax},13,23.
\quad}
\tag{3}
$$

The error is in the operator norm of rows on the full input phase space. The three limiting rows have distinct exact symmetry characters and are independent. They commute under the canonical Poisson bracket, so

$$
\operatorname{rank}L=3,\qquad
L_i\mathbb J L_j^{\mathsf T}=0,\qquad
\ker L\subset\mathbb R^{90}
\text{ is coisotropic of dimension }87.
\tag{4}
$$

At the actual trajectory, \(\ker L\) is the tangent of the accepted local eighty-seven-dimensional planar escape family, transported to the chosen finite input. The rows retain rank three after the linearized energy, physical moment, and characteristic quotients. They also retain rank three on the actual thirty-two-dimensional fixed rank-one orbit-type stratum.

The symmetry is essential to (3). The generic near-identity left conjugacy alone would permit a faster axial contribution to a raw off-axis row. The actual fixed-space involutions forbid that contribution exactly.

## Exact character

The base trajectory is fixed at every time by \(SO(5)\) acting on the unused perpendicular spatial copies and by the two commuting canonical scalar symmetries

$$
g_x=R_x(\pi)P_aP_b,\qquad
g_y=R_y(\pi)P_aP_bP_c.
\tag{5}
$$

The block parities act simultaneously on their positions and momenta. Since the scalar Hamiltonian is invariant and the base is fixed, its actual full Jacobian commutes with \(g_x,g_y\) and \(SO(5)\) at every time. The same holds for the Jacobi transfer and the projective change of variables. This is an exact statement along the coupled trajectory, including every mixed Hessian entry.

The extra parities in (5) do not act on shear. Under \(R_x(\pi)=\operatorname{diag}(1,-1,-1)\) and \(R_y(\pi)=\operatorname{diag}(-1,1,-1)\), its characters are

| Shear coordinate | \(g_x\) | \(g_y\) | Positive projective root in this character |
| --- | ---: | ---: | --- |
| Axial diagonal \(A\) | \(+\) | \(+\) | \(2\), simple and largest |
| Planar diagonal | \(+\) | \(+\) | No additional shear positive root |
| Off-axis \(13\) | \(-\) | \(+\) | \(1\), simple and largest |
| Off-axis \(23\) | \(+\) | \(-\) | \(1\), simple and largest |
| Planar off-diagonal \(12\) | \(-\) | \(-\) | None |

The radial \(c\) clock root \(1\) is in the \((+,+)\) character, because the base cubic has that character for the full involutions (5). The accepted full spectrum has no other positive roots. Thus each off-axis character has largest real part exactly \(1\), with no axial root \(2\), while the axial character has the unique largest root \(2\).

All three geometric rows are also \(SO(5)\)-invariant. Their pullbacks vanish on the nontrivial \(SO(5)\) representations carried by variations in unused spatial copies. This does not delete those variables from the full variational equation or from the original operator.

## Direct row convergence

Use the projective variation

$$
X=(uy,u^2G\pi),\qquad
X'=(\mathcal A_*+E(\tau))X,\qquad
\|E(\tau)\|\le C e^{-\tau/2}.
\tag{6}
$$

The coefficient bound and semisimplicity of \(\mathcal A_*\) are accepted actual-tail inputs. On each of the three relevant character spaces, write \(k=2\) or \(1\) for its largest root. The constant geometric functional \(\ell\) corresponding to (2) is a left eigenrow:

$$
\ell\mathcal A_*=k\ell.
\tag{7}
$$

Indeed, the axial unstable and stable eigenvectors have momentum components \(3y\) and \(-4y\), so \((P_A+4Q_A)/7\) is their growing projection. The off-axis components are \(2y\) and \(-3y\), giving \((P_{ij}+3Q_{ij})/5\).

Semisimplicity and maximality of \(k\) within this exact character imply

$$
\|e^{\mathcal A_*(\tau-s)}\|\le M e^{k(\tau-s)}
\qquad(\tau\ge s).
$$

Duhamel's formula and Gronwall's inequality therefore give

$$
\|\Phi(\tau,s)\|
\le M e^{k(\tau-s)}
\exp\left(M\int_s^\tau\|E(a)\|\,da\right)
\le C_s e^{k(\tau-s)}
\tag{8}
$$

on that character. The derivative of the normalized row is exactly

$$
\frac{d}{d\tau}
\left(e^{-k\tau}\ell\Phi(\tau,0)\right)
=e^{-k\tau}\ell E(\tau)\Phi(\tau,0).
\tag{9}
$$

Its norm is \(O(e^{-\tau/2})\), which is integrable. Integrating from \(\tau\) to infinity proves a row limit with remainder \(O(e^{-\tau/2})\). Multiplying by the fixed input conversion
\(D_0=\operatorname{diag}(u_0 I,u_0^2G)\) gives exactly (3).

The limiting row is nonzero. To see this without a generic scattering assumption, start (9) at a sufficiently late time \(s\). With normalization \(e^{-k(\tau-s)}\), its limit is

$$
\ell+O(e^{-s/2}),
\tag{10}
$$

by (8). It is therefore nonzero. Pulling it back to the original finite input through the invertible transfer preserves nonvanishing. Different characters have disjoint row spaces, so the three limits are independent.

This proof concerns three dominant rows within exact invariant characters. It does not assert convergence of the full interaction-picture matrix \(e^{-\mathcal A_*\tau}\Phi\). In particular, it avoids the erroneous inference that a left factor \(I+O(r^\gamma)\) automatically gives every raw row its nominal power. Without (5), an \(O(r^\gamma)\) entry from axial to off-axis could produce \(r^{-2+\gamma}\), which is larger than \(r^{-1}\) for the available \(\gamma<1/2\).

## Coisotropic tangent

The physical output rows in (2) commute exactly: they use distinct canonical shear pairs. Since \(\Psi\) is symplectic,

$$
R_i(r)\mathbb J R_j(r)^{\mathsf T}=0
\qquad\text{for every }r>0.
\tag{11}
$$

Multiplying by \(r^{k_i+k_j}\) and taking the row limits proves (4). Independence then gives
\((\ker L)^\omega=\operatorname{span}\{X_{L_j}\}\subset\ker L\).

The tangent identification with the accepted escape family is also local and precise. At a late actual point, its eighty-three fixed-endpoint, fixed-orientation stable tangent directions decay in projective variables. The three orientation tangent directions are rotation Jacobi fields with bounded projective behavior. All these directions are annihilated by the limits in (3).

The remaining tangent direction can be represented by the actual clock Jacobi field \(X_H\). Its full projective size is \(O(r^{-1})\), so the axial normalization \(r^2\) annihilates it. Its off-axis shear coordinates vanish identically on the actual fixed-space base, so both off-axis rows annihilate it exactly. These \(83+3+1\) directions span the accepted local escape-family tangent. Since \(\ker L\) also has dimension eighty-seven,

$$
\ker L=T_{\gamma(t_0)}\mathscr E.
\tag{12}
$$

At an earlier finite input, use the inverse finite flow to transport the local family and this equality. Equation (12) is a tangent statement at the connected orbit, not an open escape-basin assertion.

## Constraint compatibility

The limits annihilate the actual Hamiltonian time and physical rotation fields. The clock statement was just proved. For a physical \(SO(3)\) rotation, the shear part of the projective Jacobi field is the rotation of the base \((Q_s,P_s)=O(r^{1/2})\), so every normalized row in (3) tends to zero on it. An \(SO(6)\) rotation changes no shear coordinate, so the geometric rows vanish on its Jacobi field at every time. Thus, at the fixed input,

$$
\{L_j,dH\}=0,\qquad
\{L_j,dJ_\xi\}=0,
\tag{13}
$$

where \(dH,dJ_\xi\) are the linearized constraint functions on the input tangent space. Equation (13) is a statement about those linear functions, not global commutation with the nonlinear constraints away from the base.

The rank does not disappear on imposing these constraints. On the accepted local escape family, the four stable \(c\) duals give independent energy and \(SO(3)\)-charge corrections. Its full perpendicular phase projection is a submersion, so the actual five independent \(SO(6)\)-moment differentials also remain available. These are five, not fifteen, because the actual spatial phase stabilizer is \(SO(5)\). Consequently

$$
\operatorname{rank}d(H,J_3,J_6)|_{T\mathscr E}=9.
$$

The full linear constraint kernel has dimension eighty-one. By (12), its intersection with \(\ker L\) has dimension \(87-9=78\), so \(L\) has rank three on that kernel. Quotienting its nine-dimensional characteristic space preserves this rank and gives the rank-three commuting rows on the seventy-two-dimensional linear symplectic slice.

There is also a nonsingular version within the actual fixed rank-one orbit-type stratum. Fixing the active spatial direction leaves the forty-dimensional symplectic \(SO(5)\)-fixed space. The escape family has dimension thirty-seven there, and its four regular energy and \(SO(3)\) corrections remain independent. The same dimension argument, followed by time and physical rotation reduction, gives rank three on the thirty-two-dimensional reduced stratum.

The residual forty-dimensional \(SO(5)\) representation in the larger linear slice still has the quadratic moment
\(KN^{\mathsf T}-NK^{\mathsf T}=0\), followed by the residual quotient. The \(L_j\) lie in the \(SO(5)\)-trivial sector; they neither erase this condition nor turn the entire linear slice into a smooth quantum channel.

## Fixed conjugate rows

On the unrestricted full canonical input space, one explicit fixed choice is

$$
W_j=\frac{L_j\mathbb J}{\|L_j\|^2}.
\tag{14}
$$

The involutions (5) are orthogonal and symplectic in the mass-one canonical coordinates. Hence \(W_j\) has the same character as \(L_j\). Distinct character spaces are symplectically orthogonal, and

$$
L_i\mathbb J W_j^{\mathsf T}=\delta_{ij},
\qquad
W_i\mathbb J W_j^{\mathsf T}=0.
\tag{15}
$$

Moreover, the finite-time rows \(R_i(r)\) retain their exact characters. Therefore

$$
\boxed{
R_i(r)\mathbb J W_j^{\mathsf T}
=
\begin{cases}
0,&i\ne j,\\
r^{-k_i}\bigl(1+O(r^{1/2})\bigr),&i=j.
\end{cases}}
\tag{16}
$$

In particular, each diagonal entry is nonzero sufficiently late. Every matching nonempty subset minor has size
\(r^{-\sum_{i\in I}k_i}(1+O(r^{1/2}))\); for all three rows the exponent is four.

The Euclidean choice (14) need not annihilate the characteristic gauge directions. If compatible conjugates are needed, first use the rank-three commuting classes established above on the thirty-two-dimensional fixed-stratum symplectic quotient. Extend them to a linear Darboux frame separately in their three characters, and lift the conjugates to the full input space through an invariant symplectic complement. These lifted rows annihilate the characteristic directions, remain \(SO(5)\)-invariant, and satisfy (15)–(16). This is a finite-dimensional linear construction; it imposes no new quantum constraint prescription.

For Weyl quantization of these linear functions on the full forty-five-coordinate Schwartz space, (11), (15), and (16) give the corresponding exact canonical commutators, with the Poisson constants multiplied by \(ih\). Those full-space identities are available to a metaplectic aperture estimate. The scalar parities used to prove them do not by themselves define reducing sectors of the complete quartic Clifford operator, and no such quantum reduction or inherited-domain claim is made here.
