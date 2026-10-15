# Quartic compact deformation obstruction

Date: 2026-10-16. Batch: 047. Status: a local dissipative estimate for the complete normal expression and an exact obstruction to obtaining its proposed constant contour from a physical configuration deformation that fixes the core configuration projection. Neither statement selects a boundary condition for the actual physical normal resolvent. The deduction awaits independent review. The unit [ENTRY](../ENTRY.md) was read in full.

The inputs are the [weighted quartic operator](weighted-quartic-core-operator.md), the [Floquet frame](averaged-cubic-core.md#periodic-symplectic-frame), the [actual graph transfer](squeezed-quantum-core.md), the [minimum escape cone](quartic-escape-maximal-domain.md#minimum-orbit-and-hessian), and the [physical response construction](quartic-forced-physical-response.md). The existing physical balanced deformation, for example [the SU(3) common form](su3-cluster-compatible-deformation.md), is a deformation of physical configuration followed by its actual half-density pullback. The normal Floquet position is not physical configuration.

## Local normal estimate

Retain all 45 normal coordinates and the full Clifford module. Write

$$
y_+=(s,b),\qquad y_-=(c,a),
$$

$$
T_+=\frac12|D_s|^2+\frac14|D_b|^2,
\qquad
T_-=-\frac\mu2|D_c|^2-\frac{3\mu}{4}|D_a|^2,
\qquad F(y_+)=\mathcal F_1(s)+\mathcal F_r(b).
\tag{1}
$$

The scalar canonical-conjugation symmetry is
$(s,c,a,b)\mapsto(s,-c,-a,-b)$. The central element $-I\in\operatorname{SO}(6)$ changes $b$ to $-b$ and fixes the other blocks. Their product proves

$$
V_4(y_+,-y_-)=V_4(y_+,y_-).
\tag{2}
$$

Since $V_4$ is homogeneous of degree four, it has the exact decomposition

$$
V_4(y)=V_+(y_+)+V_-(y_-)+V_{2,2}(y_+,y_-),
\tag{3}
$$

where the last summand has degree two in each argument. This does not discard any mixed coefficient or charge correction: (2) applies to the complete periodic-cell polynomial.

Consider the constant complex contour

$$
y_+\longmapsto e^{i\theta}y_+,
\qquad y_-\longmapsto e^{-i\theta}y_-.
\tag{4}
$$

Here (4) means the polynomial continuation of the real unitary coordinate pullback; no operator value of a smooth test function at a complex point is required. Its differential expression on the real parameter coordinate is

$$
K_\theta=e^{-2i\theta}T_++e^{2i\theta}T_-
+e^{4i\theta}V_++e^{-4i\theta}V_-+V_{2,2}
+e^{i\theta}F.
\tag{5}
$$

With the inner product conjugate-linear in its first argument, every compact smooth test satisfies the exact identity

$$
\begin{aligned}
\operatorname{Im}\langle u,K_\theta u\rangle
={}&-\sin(2\theta)\langle u,(T_+-T_-)u\rangle\\
&+\sin(4\theta)\langle u,(V_+-V_-)u\rangle
+\sin\theta\langle u,Fu\rangle.
\end{aligned}
\tag{6}
$$

In particular every normal derivative contributes with the same dissipative sign. The three negative-kinetic $a$ directions must be rotated inward along with $c$ for this full derivative estimate.

Let $\mathcal M$ be the compact unit minimum orbit in the perpendicular block, so $V_4(\omega)=-1/21$ for $\omega\in\mathcal M$. Set $r=|b|$ and choose a sufficiently small fixed $\delta>0$. On the full-dimensional cone

$$
\mathcal U_\delta=
\left\{r>0:\ \operatorname{dist}(b/r,\mathcal M)<\delta,
\quad |s|+|c|+|a|<\delta r\right\},
\tag{7}
$$

homogeneity and compactness give

$$
V_+(s,b)-V_-(c,a)\le -c_0r^4.
\tag{8}
$$

Indeed the left side equals $-1/21$ on the compact normalized central orbit and is continuous. The full Clifford matrix obeys $\|F(s,b)\|\le C(|s|+|b|)\le C_\delta r$. Therefore, for any fixed $0<\theta_0<\pi/4$, there are positive constants independent of $0<\theta\le\theta_0$ such that

$$
\boxed{
-\operatorname{Im}\langle u,K_\theta u\rangle
\ge c\theta\left(\|D_yu\|^2+\|r^2u\|^2\right)
-C\theta\|u\|^2,
\qquad u\in C_c^\infty(\mathcal U_\delta).
}
\tag{9}
$$

For tests supported where $r$ exceeds a fixed sufficiently large constant, the last term can be absorbed in the quartic term. The proof uses $\sin(2\theta)\gtrsim\theta$, $\sin(4\theta)\gtrsim\theta$, and the elementary absorption of $Cr$ into $c_0r^4$. Equation (9) includes the 25 massive transverse variables, all seven flat spin-three variables, the orbit directions, and the radial variable. It also holds on the inherited equivariant Hom-valued sector: (4) commutes with the block-preserving stabilizer, canonical conjugation, and half-return action. No fermion eigenprojection or transverse freezing is used.

This is a local estimate on a constant normal contour. It gives neither a transition estimate for a contour made identical near a source nor a closed global realization or resolvent bound.

## Turning-point obstruction

Let the physical core orbit be

$$
X_{0,i}(t)=Aq(At)T_i\quad(i=1,2,3),
\qquad X_{0,\alpha}(t)=0\quad(\alpha=4,\ldots,9),
$$

$$
P_0=X_0',\qquad q''=-2q^3,\qquad r=q',
\qquad q(0)=1,\quad r(0)=0.
\tag{10}
$$

The matrices satisfy $\operatorname{Tr}(T_iT_j)=2\delta_{ij}$. With the accepted Hamiltonian convention, $V(x\mathbf T)=3x^4$ and the orbit energy is $3A^4$; one may set $3A^4=1$.

The actual Jacobi configuration profile is

$$
Z_Y(t)=s+q(At)c+q(At)r(At)a+r(At)b.
\tag{11}
$$

Consequently, at the turning point, a pure $b$ normal position has first physical variation

$$
\delta X_b=0,\qquad \delta P_b=-2A b.
\tag{12}
$$

It is a vertical physical momentum direction. This fact remains true in the cubic-cancelled canonical chart, whose cubic transformation changes the physical map only at quadratic order.

The following exact family places that direction on the correct physical energy surface. Fix any finite $b\ne0$ in the perpendicular spin-two block and set $\epsilon=h^{1/3}$. For sufficiently small $\epsilon$, define

$$
x_\epsilon^4=A^4-\frac23 A^2\epsilon^2|b|^2,
\tag{13}
$$

$$
X_{\epsilon,i}=x_\epsilon T_i,\quad
X_{\epsilon,\alpha}=0,\quad
P_{\epsilon,i}=0,\quad
P_{\epsilon,\alpha}=-2A\epsilon b_\alpha.
\tag{14}
$$

Then

$$
p(X_\epsilon,P_\epsilon)
=3x_\epsilon^4+2A^2\epsilon^2|b|^2
=3A^4.
\tag{15}
$$

Its physical gauge and spatial-rotation momenta vanish exactly. The gauge sum $\sum_I[X_I,P_I]$ is zero because the occupied position and momentum indices are disjoint. The only potentially nonzero spatial momenta are proportional to $\operatorname{Tr}(T_i b_\alpha)$, which vanishes by spin-one/spin-two trace orthogonality.

Moreover,

$$
x_\epsilon=A-\frac{\epsilon^2|b|^2}{6A}+O_b(\epsilon^4),
\qquad 0<x_\epsilon<A.
\tag{16}
$$

Thus $X_\epsilon$ lies **exactly** in the configuration projection of the original core orbit: it is $X_0(t_\epsilon)$ for an appropriate nearby time, even though its momentum in (14) is different from $P_0(t_\epsilon)$.

Let $\Sigma$ include the core orbit and its compact group orbit. Consider any family of physical configuration maps $\Phi_{h,z}$ that is the identity on an open set containing $\pi_X\Sigma$. The open set may shrink arbitrarily with $h$. For real parameter, use the actual unitary half-density pullback, with its cotangent map; continue its coefficients to complex parameter where defined. Equation (16) implies for every sufficiently small $h$

$$
\Phi_{h,z}(X_\epsilon)=X_\epsilon,
\qquad D\Phi_{h,z}(X_\epsilon)=I,
\tag{17}
$$

and hence

$$
\left(X_\epsilon,P_\epsilon\right)
\longmapsto
\left(\Phi_{h,z}(X_\epsilon),
D\Phi_{h,z}(X_\epsilon)^{-T}P_\epsilon\right)
=\left(X_\epsilon,P_\epsilon\right).
\tag{18}
$$

The same conclusion holds for the inverse cotangent convention. It does not depend on the width of an identity collar.

These fixed points lie in bounded weighted normal phase sets, rather than escaping the normal energy scale. Let $(t,g,Q;\tau,\eta,P_{\rm n})$ be the accepted real canonical chart, including the cubic cancellation. From (12), (14), and smoothness,

$$
Q=\epsilon b+O_b(\epsilon^2),\qquad
P_{\rm n}=O_b(\epsilon^2),\qquad
(t,g)=(0,e)+O_b(\epsilon^2).
\tag{19}
$$

Here the notation $\epsilon b$ means that only the perpendicular component of $Q$ is nonzero to first order. The exact zero physical charges give $\eta=O_b(\epsilon^3)$ in the equivariant cotangent model; the possible slice term $QP_{\rm n}$ and cubic gauge shifts both have that order. The scalar symbol after cubic cancellation is $3A^4+\tau+R_{\ge4}$, with weights $w(Q)=1$, $w(P_{\rm n})=2$, and $w(\tau)=w(\eta)=3$. Using (15) and the implicit energy equation gives $\tau=O_b(\epsilon^4)$. In particular

$$
\left(Q/\epsilon,\ P_{\rm n}/\epsilon^2,
\tau/\epsilon^3,\eta/\epsilon^3\right)
\quad\hbox{stays bounded},\qquad Q/\epsilon\longrightarrow b.
\tag{20}
$$

Equations (18)–(20) prove the precise obstruction: the induced maps cannot converge uniformly on compact weighted normal phase sets to a contour which, at the turning point and for every normal momentum, rotates $b$ to $e^{i\theta}b$ outside a fixed normal source radius. Choose a fixed $|b|$ beyond that radius, pass to a convergent subsequence of the bounded remaining coordinates in (20), and compare its unchanged $Q/\epsilon$ with $e^{i\theta}b$. For $\theta\ne0$ sufficiently small these are different.

The vector $b$ in this argument is arbitrary. It can lie on the minimum cone, or be a full-rank vector arbitrarily close to that cone where the inherited high-angular coefficient is nonzero. The argument therefore does not depend on treating a lower-dimensional classical subsystem as a quantum subspace. Group translates preserve the exact fixed-point construction.

The assumption in (17) is what a configuration deformation implements when it fixes a tube containing the whole fast core orbit. It is stronger than an abstract operator identity on one selected source vector. The conclusion rules out the stated uniform normal contour within this configuration-map class; it does not rule out a deformation depending on physical momentum, or a phase-dependent normal contour that leaves the family (14) fixed.

## Consequence for physical boundary selection

The local sign in (9) explains why an outgoing normal contour is attractive: it damps all kinetic directions and the negative quartic throughout a full escape cone, with the complete Clifford term retained. The exact turning-point family shows why this calculation cannot simply be transferred by replacing the normal coordinate with physical configuration in an existing balanced deformation.

A physical deformation with a fixed configuration identity neighborhood is even more restrictive: every fixed bounded weighted normal phase set eventually lies in that neighborhood, so its local normal differential expression is the undeformed one. Such a deformation can still influence a limiting boundary condition through matching at a diverging normal radius. The local identity does not by itself exclude that possibility, and does not determine the reflection operator.

To turn (9) into actual outgoing selection, a new argument must therefore supply either a controlled complex canonical deformation in physical phase space, or a nonuniform physical-to-normal matching estimate reaching the activation region. It must also control the scaled actual distorted inverse on the inherited physical domain. A common holomorphic form or knowledge of the distorted spectrum alone does not supply that nonnormal resolvent estimate. No such bound or domain convergence is proved here. The physical reflection term in the forced-response construction remains undetermined.
