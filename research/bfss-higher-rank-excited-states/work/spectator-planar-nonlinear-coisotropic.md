# Spectator planar nonlinear coisotropic geometry

Date: 2026-10-22. Batch: 075. Status: coisotropy of the whole local planar escape family, its characteristic distribution, and exact defining-ideal identities; new deductions await independent review. The unit [ENTRY](../ENTRY.md) was read fully. Inputs are the accepted [nonlinear escape family](spectator-planar-c-escape.md#nonlinear-escape-manifold), its complete principal spectrum, the [variational transfer argument](spectator-planar-tail-indicial.md#asymptotic-transfer-theorem), and the [constraint geometry](spectator-planar-constraint-slice.md). No numerical calculation, old certificate, or Hessian is rerun.

## Result

The accepted local eighty-seven-dimensional escape family \(\mathscr E\) is coisotropic in the full ninety-dimensional physical phase space, after its normalized neighborhood is chosen sufficiently small:

$$
\boxed{\quad
(T_z\mathscr E)^\omega\subset T_z\mathscr E,\qquad
\dim(T_z\mathscr E)^\omega=3
\quad(z\in\mathscr E).
\quad}
\tag{1}
$$

This holds throughout that local family, including perpendicular data in all six spatial copies. It does not require the discrete fixed-space symmetries of the particular connected orbit used in the preceding geometric-row result.

There are local canonical defining functions \(D_1,D_2,D_3\), with independent differentials, for which

$$
\mathscr E=\{D=0\},\qquad
\{D_i,D_j\}=0
\tag{2}
$$

on a full finite neighborhood. Invariance gives \(X_HD=B_DD\) for a smooth matrix \(B_D\). An arbitrary canonical choice in (2) does not automatically have the homogeneous weights or the positive Euclidean normal matrix of a chosen geometric escape chart.

For any smooth homogeneous degree-zero geometric defining triple \(f\), the useful exact alternative is

$$
\boxed{\quad
\{f_i,f_j\}
=\rho^{-3}\sum_k C_{ij}^{\,k}f_k,\qquad
Yf=Bf,\qquad
\rho=|c|,\quad
Y=\frac{a_*}{\rho}X_H,\quad
a_*=\sqrt{\frac2{3\mu}}.
\quad}
\tag{3}
$$

The coefficients are smooth and homogeneous of degree zero in the corresponding projective chart. The first identity is an exact first-order closure of the defining ideal. It does not assert that arbitrary geometric components commute away from \(\mathscr E\).

## Fixed-endpoint sheet

Use \(u=T-t\), \(Q=uq\), \(P=u^2Gp\). The autonomous rescaled flow is

$$
Q'=P-Q,\qquad P'=-2P-G\nabla V_4(Q),
\tag{4}
$$

and its constant symplectic form is

$$
\Omega_0=dQ\wedge G^{-1}dP.
$$

The flow in (4), denoted by \(\phi^\tau\), satisfies the exact conformal identity

$$
(\phi^\tau)^*\Omega_0=e^{-3\tau}\Omega_0.
\tag{5}
$$

Indeed, its Hamiltonian part has Hamiltonian
\(\frac12P^{\mathsf T}G^{-1}P+V_4(Q)\), while the remaining vector field is
\(-(Q,2P)\), whose Lie derivative of \(\Omega_0\) is \(-3\Omega_0\).

Let \(M\) be the accepted eighty-six-dimensional center-stable manifold in these rescaled coordinates. It consists of the eighty-three-dimensional stable disks over the three-dimensional orientation orbit. For every \(z\in M\), its tangent transfer is bounded forward:

$$
\|D\phi^\tau(z)v\|\le C_z\|v\|,
\qquad v\in T_zM,\quad \tau\ge0.
\tag{6}
$$

The stable-parameter derivatives decay in the weighted norm of the accepted stable-disk construction. The three orientation derivatives are rotations of a bounded rescaled orbit and hence stay bounded. These span \(T_zM\), proving (6). No estimate on arbitrary transverse variations is claimed in (6).

At every limiting planar equilibrium, the four fastest stable roots are

$$
-5,\qquad -4,\ -4,\ -4.
\tag{7}
$$

Every remaining principal root has real part at least \(-3\). Consequently, along each sufficiently small orbit in \(M\), the actual variational equation has a four-dimensional fast stable subspace \(F_z\subset T_zM\) satisfying, for example,

$$
\|D\phi^\tau(z)v\|\le C_z e^{-7\tau/2}\|v\|,
\qquad v\in F_z.
\tag{8}
$$

Only the gap between \(-4\) and \(-3\) is used here. To obtain (8), split the principal linear equation at the line \(\operatorname{Re}\lambda=-7/2\), use the stable-forward and complementary-backward Green operators in the weight \(e^{7\tau/2}\), and treat the actual small derivative of the nonlinear remainder by contraction. The stable dimension is four. Its solutions decay and therefore belong to the tangent of the accepted eighty-three-dimensional stable disk. This is the same elementary linear graph construction used in the accepted transfer argument, with a different spectral cut; it requires no new spectrum calculation.

For \(v\in F_z\) and \(w\in T_zM\), equations (5)–(8) give

$$
|\Omega_0(v,w)|
=e^{3\tau}
|\Omega_0(D\phi^\tau v,D\phi^\tau w)|
\le C_z e^{-\tau/2}\|v\|\,\|w\|
\longrightarrow0.
$$

Thus \(F_z\subset(T_zM)^{\Omega_0}\). Both spaces have dimension four, so

$$
\boxed{\quad
(T_zM)^{\Omega_0}=F_z\subset T_zM.
\quad}
\tag{9}
$$

This proves coisotropy of every fixed-endpoint center-stable sheet. In particular, no assertion about an independently constructed smooth fast foliation is needed: the fast subspace in (9) is identified with the symplectic orthogonal of an already smooth manifold.

## Physical escape family

At a fixed physical input time, the fixed-\(u\) map from rescaled to physical coordinates is

$$
S_u(Q,P)=\left(\frac Qu,\frac{G^{-1}P}{u^2}\right),
\qquad S_u^*\omega=u^{-3}\Omega_0.
\tag{10}
$$

Hence every physical fixed-endpoint sheet \(M_u=S_uM\) is coisotropic of codimension four. The accepted escape family \(\mathscr E\) is obtained by allowing \(u\) to vary, and has dimension eighty-seven. At a point on one such sheet,

$$
T_zM_u\subset T_z\mathscr E.
$$

Symplectic orthogonality reverses inclusion. Therefore

$$
(T_z\mathscr E)^\omega
\subset(T_zM_u)^\omega
\subset T_zM_u
\subset T_z\mathscr E,
$$

which proves (1) on the entire local family.

The characteristic distribution has a more precise description. The endpoint remaining-time function is smooth on \(\mathscr E\), and decreases at unit speed under the physical Hamiltonian flow. Thus \(X_H\) is transverse to the fixed-endpoint sheet and

$$
T_z\mathscr E=T_zM_u+\mathbb R X_H(z).
$$

Writing \(F_z^{\rm phys}=DS_u F_z\), equation (9) gives

$$
\boxed{\quad
(T_z\mathscr E)^\omega
=F_z^{\rm phys}\cap\ker dH(z).
\quad}
\tag{11}
$$

The energy differential has rank one on this four-dimensional fast space. At the limiting ray, the stable radial vector
\((\delta Q,\delta P)=(\epsilon n,-3\epsilon n)\) has
\(d\mathcal H=5a_*\epsilon/\mu\), with \(n\) the oriented planar unit cubic. The actual fast graph and this differential stay close to their principal values. Hence the rank persists throughout a sufficiently small local family.

At the ray, (11) removes the radial energy dual and retains the three stable shear duals: one root \(-5\) and two roots \(-4\). Along a coupled member of \(\mathscr E\), these are transported directions with their nonlinear dependence included, rather than raw coordinate entries set to zero.

The characteristic leaves also preserve every physical angular momentum. In rescaled variables,
\(\mathcal J_\xi=u^3J_\xi\), so a fast variation from (8) has

$$
|\delta J_\xi|
=u^{-3}|\delta\mathcal J_\xi|
\le C u^{-3}u^{7/2}
\longrightarrow0.
$$

The physical moment variation is conserved; it is therefore identically zero. Together with (11), this shows that the three characteristic directions are tangent to every simultaneous \(H,J\) level within \(\mathscr E\).

## Defining function

Since \(\omega\) is closed, the null distribution
\((T\mathscr E)^\omega\) is involutive. Locally quotienting its three-dimensional leaves gives an eighty-four-dimensional symplectic space. Choosing Darboux coordinates on this quotient, leaf coordinates on \(\mathscr E\), and conjugate normal momenta gives the local coisotropic Darboux form

$$
\omega=\sum_{i=1}^3 dx_i\wedge dD_i+\omega_{\rm red},
\qquad
\mathscr E=\{D_1=D_2=D_3=0\}.
\tag{12}
$$

This proves (2). The construction is local near a finite phase point. It is not a uniform canonical normal form reaching the singular endpoint.

Hamiltonian invariance means \(X_HD_i=0\) on \(\mathscr E\). The smooth division lemma in the coordinates \(D\) therefore gives

$$
X_HD_i=\sum_j(B_D)_{ij}D_j
\tag{13}
$$

throughout a sufficiently small neighborhood. Likewise, any other smooth defining triple has Poisson brackets in its own vanishing ideal, because coisotropy makes those brackets vanish on \(\mathscr E\).

There is a useful homogeneous version. Quartic homogeneity makes \(\mathscr E\) invariant under

$$
(q,p)\longmapsto(\lambda q,\lambda^2p),
\qquad
\omega\longmapsto\lambda^3\omega.
\tag{14}
$$

Choose a projective chart with \(\rho=|c|>0\), and let \(f_1,f_2,f_3\) be degree-zero defining functions there. Their Poisson bracket has degree \(-3\). Thus
\(\rho^3\{f_i,f_j\}\) is a smooth degree-zero function vanishing on the projected escape manifold. Division by its local defining coordinates gives the first identity in (3), with degree-zero smooth coefficients.

Similarly, \(\{f_i,H\}\) has degree one and vanishes on \(\mathscr E\). The normalized vector field \(Y=a_*\rho^{-1}X_H\) is homogeneous of degree zero, so division gives the second identity in (3). This time choice agrees with the fixed-endpoint logarithmic time at the pure ray. The argument does not assume that the individual geometric \(f_i\) commute away from their zero set.

## Expansion metric and symmetry

The canonical functions \(D\) in (12) and a geometric expanding triple \(f\) need not have the same normal matrix. In particular, a finite local coordinate change can absorb apparent expansion into the defining functions. Coisotropy alone does not prove that the symmetric part of \(B_D\) in the Euclidean norm is positive, or that its diagonal entries are the geometric roots \(2,1,1\).

Suppose a geometric projective chart supplies a positive normal metric \(M\) and an expansion estimate

$$
Q_f=f^{\mathsf T}Mf,\qquad YQ_f\ge c Q_f
\tag{15}
$$

on its stated neighborhood. Since \(D\) and \(f\) define the same submanifold, locally
\(f=A(z)D\), with \(A\) smooth and invertible after shrinking the patch. The exact same observable becomes

$$
Q_f=D^{\mathsf T}(A^{\mathsf T}MA)D.
\tag{16}
$$

Thus the positive estimate transports to a weighted metric on the commuting canonical definers. On a fixed finite patch this metric is smooth and uniformly positive. Equation (16) does not supply uniform bounds for an arbitrary Darboux chart as \(\rho\to\infty\); such bounds belong to the geometric chart and its chosen normalization.

The local escape construction can be chosen invariant under the compact physical group \(G=SO(3)\times SO(6)\). Its unstable normal coordinates may require local frames, but a squared block norm or a scalar tube cutoff can be chosen \(G\)-invariant by using an invariant bundle metric. Equivalently, on a \(G\)-saturated neighborhood, averaging a scalar estimate such as (15) over \(G\) preserves its inequality when the constants are uniform, because \(Y\) is equivariant. For every resulting smooth invariant scalar cutoff \(\chi\),

$$
\boxed{\qquad \{J_\xi,\chi\}=0
\quad\text{for every }\xi\in\mathfrak{so}(3)\oplus\mathfrak{so}(6).
\qquad}
\tag{17}
$$

This exact moment compatibility concerns scalar invariant observables. It does not require choosing every local defining component to be invariant, and averaging canonical components is not asserted to preserve their exact off-manifold commutation.

## Constraint stratum

The characteristic distribution in (11) is tangent to \(H,J\) levels. At regular points where the accepted stable corrections make \(d(H,J)|_{T\mathscr E}\) surjective, coisotropy descends through the local energy/time and compact-group reductions. The resulting escape submanifold remains codimension three and coisotropic.

For a nearby principal rank-five perpendicular configuration, the reduced energy section has dimension fifty-two and the reduced escape family has dimension forty-nine. For the actual rank-one phase stratum, apply the same proof inside the forty-dimensional symplectic \(SO(5)\)-fixed space, then perform the four regular energy and \(SO(3)\) reductions. Its reduced energy section has dimension thirty-two and the reduced escape family has dimension twenty-nine.

These are stratum-specific statements. The actual connected trajectory still has \(SO(6)\) stabilizer \(SO(5)\), and the larger seventy-two-dimensional linear slice still carries the residual quadratic constraint
\(KN^{\mathsf T}-NK^{\mathsf T}=0\) and its \(SO(5)\) quotient. Whole-family coisotropy does not erase that singular geometry, replace it by a smooth unconstrained slice, or justify a quantum reduction.

The new conclusion is nonlinear scalar geometry: a coisotropic local escape family, a three-dimensional characteristic foliation preserving the physical constraints, and exact defining-ideal identities available to a local flux construction. Uniform nonlinear quantum propagation to the endpoint, an unrestricted incoming estimate, and a normalizable state do not follow from these identities alone.
