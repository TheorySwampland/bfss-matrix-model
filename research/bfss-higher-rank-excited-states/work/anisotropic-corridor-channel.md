# Anisotropic coupling and channel separation

Date: 2026-10-16. Batch: 052. Status: an exact constrained transverse block, its first nonzero quantum mixing coefficient, and a uniform finite-segment separation from the binary and three-body fast-vacuum phase bundles. The unit [ENTRY](../ENTRY.md) was read in full. The calculation retains the full physical operator and Clifford fiber; restricting the scalar classical equations below does not define a quantum invariant subspace.

The [central outgoing branch](central-branch-global-return.md) returns within a symmetric equilateral corridor. This note identifies an actual transverse mechanism which breaks that symmetry. It also shows why a finite excursion of the shrinking physical packet does not, by that mechanism alone, populate an asymptotic ground channel at leading order. The companion [finite central return response](finite-central-return-response.md) transports the same prepared source through a finite return. None of the overlap statements below bounds the complete stationary resolvent response or the exact scattering projection.

## Exact extension

Use the Cartesian principal generators and Cartan profiles

$$
(T_i)_{jk}=-i\epsilon_{ijk},\qquad
D=\operatorname{diag}(1,-1,0),\qquad
E=\frac1{\sqrt3}\operatorname{diag}(1,1,-2).
$$

All five profiles have squared trace norm two and are pairwise orthogonal. Consider

$$
X_1=uT_1,\quad X_2=uT_2,\quad X_3=vT_3,
\quad X_4=dD,\quad X_5=eE,
\quad X_6=\cdots=X_9=0.
\tag{1}
$$

This four-coordinate family is exactly invariant under the full bosonic principal equations. Its kinetic and potential energies are

$$
\begin{aligned}
T&=2\dot u^2+\dot v^2+\dot d^2+\dot e^2,\\
V&=u^4+2u^2v^2+2u^2(d^2+3e^2)+4v^2d^2,
\end{aligned}
\tag{2}
$$

and its equations are

$$
\begin{aligned}
\ddot u&=-u(u^2+v^2+d^2+3e^2),\\
\ddot v&=-2u^2v-4d^2v,\\
\ddot d&=-2u^2d-4v^2d,\\
\ddot e&=-6u^2e.
\end{aligned}
\tag{3}
$$

For example, direct double commutation gives

$$
-\sum_J[X_J,[X_J,X_1]]
=-u(u^2+v^2+d^2+3e^2)T_1,
$$

and the other four components give precisely (3), with no source in an omitted color or spatial direction. These identities and the complete polynomial (2) were checked symbolically. The equality of the first two active coefficients is essential: three arbitrary active coefficients would in general create a second Cartan component in the equation for each of $dD$ and $eE$.

Each $[X_I,\dot X_I]$ vanishes, so Gauss holds identically. Trace orthogonality gives every ordinary angular momentum zero. This is therefore a constrained physical deformation, including its nonlinear terms. The central branch is

$$
u=v=x,\qquad d=e=q,
\qquad \ddot x=-2x^3-4xq^2,
\quad \ddot q=-6x^2q.
\tag{4}
$$

The extension also contains an exact binary subfamily. At $u=\dot u=0$, the profiles $vT_3,dD$ lie in the upper-left $\mathfrak{su}(2)$, while $eE$ commutes with them. Thus $\ddot e=0$ and the internal child has

$$
H_{\rm child}=\dot v^2+\dot d^2+4v^2d^2.
\tag{5}
$$

For bounded child motion and $|e|\to\infty$, this is a $12|3$ binary geometry, with cross-block root length $\sqrt3|e|$. A central trajectory cannot enter the exact subfamily $u=\dot u=0$ at a finite time: uniqueness in (3) would make $u$ vanish identically. This does not exclude asymptotic approach to a binary region by a trajectory outside the central family.

## Physical transverse block

Introduce coordinates about (4) by

$$
u=x+a,\qquad v=x-2a,\qquad
d=q+b,\qquad e=q-b.
\tag{6}
$$

The kinetic energy is exactly

$$
T=3\dot x^2+2\dot q^2+6\dot a^2+2\dot b^2.
$$

There is no term linear in $a,b$. The complete potential is

$$
\begin{aligned}
V={}&3x^4+12x^2q^2
+24q^2a^2-48xqab+12x^2b^2\\
&+12xa^3+24qa^2b+9a^4+24a^2b^2.
\end{aligned}
\tag{7}
$$

The variations $a,b$ satisfy the linearized Gauss and angular constraints. They are orthogonal to the central tangent and to the gauge and rotation tangents. Because (1) is invariant and the kinetic metric is constant, their two-dimensional normal block is an invariant block of the full physical variational equation. It is not a Hessian obtained by discarding a nonzero transverse force.

Set $A=\sqrt{12}\,a$, $B=2b$. With their canonical momenta, the exact quadratic normal Hamiltonian is

$$
H_\perp(t)=\frac12(P_A^2+P_B^2)
+\frac12\begin{pmatrix}A&B\end{pmatrix}
K(t)\begin{pmatrix}A\\B\end{pmatrix},
\qquad
K=\begin{pmatrix}
4q^2&-4\sqrt3xq\\
-4\sqrt3xq&6x^2
\end{pmatrix}.
\tag{8}
$$

In particular,

$$
\det K=-24x^2q^2.
\tag{9}
$$

There is one negative instantaneous stiffness whenever $xq\ne0$. Its eigenvalues are

$$
\kappa_\pm=2q^2+3x^2
\pm\sqrt{4q^4+36x^2q^2+9x^4}.
\tag{10}
$$

The negative direction couples active shear to the Cartan imbalance which a binary configuration requires. For instance, at fixed $b$ and $q\ne0$, choosing $a=xb/q$ changes the quadratic potential by $-12x^2b^2$. At the diagonal orbit $x=q$, the two stiffnesses are $12q^2$ and $-2q^2$; the latter, with $b=3a/2$, gives $\ddot Y=2q(t)^2Y$. Thus this distinct anisotropic block has the same exact unstable full-period multiplier $(m+\sqrt{m^2-1})^2$, $m=\sqrt2\cosh(\pi\sqrt{15}/12)$, as the scalar equation solved in the [diagonal gate](diagonal-hyperbolic-gate.md), approximately $17.4018$. No approach of the prepared central branch to that orbit is presumed. Away from this explicitly solvable orbit, indefiniteness of a time-dependent Hessian alone does not prove growth of its full monodromy or escape of a nonlinear trajectory.

Both coordinates in (8) are even under the exact color-conjugation/perpendicular-rotation involution used in [nonlinear transverse transport](nonlinear-transverse-flux-transport.md). They belong to its 22 even directions. At a fixed positive outgoing section their position and momentum scales are $O(\sqrt h)$. The other ten odd directions can have the larger scale $O(\varepsilon)$, where $\varepsilon=h^{1/3}$; no common $\sqrt h$ width for all 32 modes is assumed.

## First nonzero quantum mixing

Choose a crossing of the actual central branch with

$$
x(0)=0,\qquad q(0)=q_0\ne0,
\qquad \dot x(0)=\alpha\ne0.
$$

The nonzero velocity follows from uniqueness for the equation of $x$. Taylor expansion of the exact coefficients gives $xq=\alpha q_0t+O(t^2)$. The actual symplectic flow $S(t)$ of (8) therefore has the entries

$$
S_{P_B,A}(t)=2\sqrt3\,\alpha q_0t^2+O(t^3),
\qquad
S_{B,A}(t)=\frac{2\sqrt3}{3}\alpha q_0t^3+O(t^4).
\tag{11}
$$

These are nonzero shear-to-imbalance transfers on a sufficiently short fixed interval; no numerical monodromy or frozen-stiffness argument is needed.

Quantize the exact quadratic flow, and remove the two uncoupled diagonal quadratic propagators and the full central Clifford/representation transport. With $A=\sqrt h\,\xi$, $B=\sqrt h\,\zeta$, the interaction propagator is, on every fixed Schwartz profile,

$$
U_{\rm int}(t)
=I+i\,2\sqrt3\,\alpha q_0t^2\xi\zeta+O_{\mathcal S}(t^3).
\tag{12}
$$

The remainder is bounded between any specified finite collection of Schwartz seminorms. In particular a product of the two unit Hermite ground states, with an arbitrary retained spectator and Clifford vector, has amplitude

$$
\langle 1,1|U_{\rm int}(t)|0,0\rangle
=i\sqrt3\,\alpha q_0t^2+O(t^3),
\tag{13}
$$

and joint first-excitation probability $3\alpha^2q_0^2t^4+O(t^5)$. Equation (13) specifies a coherent test polarization of the physical normal block; it does not assert that the whole prepared source is this product polarization. For that source, (12) instead gives the directly evaluable leading vector $i2\sqrt3\alpha q_0t^2\xi\zeta v$ and all of its selected matrix elements.

This is a genuine scalar normal coupling in the complete operator. The central finite-dimensional transport acts on the Clifford and representation fiber and commutes with the displayed scalar quadratic flow. Its unitarity cannot cancel (11). Fluctuation-dependent matrix terms enter the finite-flight comparison at positive powers of the physical widths. The complete normal transport and its finite-order physical error are retained in the companion return construction. Equations (11)--(13) do not replace that construction or supply a channel emission probability.

## Configuration separation from a binary tube

Regard $X$ as a linear map from the spatial space into trace-metric color space. On the central corridor its nonzero singular values are

$$
\sqrt2|x|\quad\hbox{three times},
\qquad \sqrt2|q|\quad\hbox{twice}.
\tag{14}
$$

Thus the largest singular value obeys $\sigma_1(X)^2\le\|X\|^2/2$. For any normalized proposed color-center direction $H$, decompose

$$
X=y\otimes H+Z,\qquad Z\perp H.
$$

Then

$$
|y|^2\le\sigma_1(X)^2,
\qquad
\|Z\|^2=\|X\|^2-|y|^2\ge |y|^2.
\tag{15}
$$

In particular no nonzero central configuration lies in any proper binary tube $\|B+Y\|\le\kappa|y|$ with $\kappa<1$. This is invariant under all color conjugations and spatial rotations and allows every possible binary pair. It does not depend on choosing $E$ as the center direction.

There is a quantitative distance statement. Let $\mathcal C_\kappa$ be the union of those tubes, allowing even arbitrary normalized color-center directions. The angle between a normalized central configuration and any rank-one tensor is at least $\pi/4$, whereas a point of $\mathcal C_\kappa$ makes angle at most $\arctan\kappa$ with its center tensor. Hence

$$
\operatorname{dist}(X,\mathcal C_\kappa)
\ge\frac{1-\kappa}{\sqrt{2(1+\kappa^2)}}\,\|X\|.
\tag{16}
$$

This excludes a binary configuration on a fixed compact corridor away from $X=0$. The next argument also handles a commuting configuration crossing and treats the three-body channel.

## Phase separation from both fast vacua

Use the complete phase matrix $\mathsf Z=[X,P]$, viewed as a map from $\mathbb R^{18}$ to color space. Here the ambient matrix momenta on the central solution are $P_i=\dot xT_i$ and $P_4=\dot qD$, $P_5=\dot qE$. Its five nonzero singular values are

$$
s_x=\sqrt{2(x^2+\dot x^2)}\quad\hbox{three times},
\qquad
s_q=\sqrt{2(q^2+\dot q^2)}\quad\hbox{twice}.
\tag{17}
$$

Neither $s_x$ nor $s_q$ vanishes at a finite time on a nontrivial central outgoing trajectory. A simultaneous zero of a coordinate and its velocity would, by uniqueness in (4), force that coordinate to vanish identically. On every compact time segment $I$, therefore,

$$
c_I:=\min_{t\in I}\min(s_x(t),s_q(t))>0.
\tag{18}
$$

At a binary fast-vacuum principal phase point all $X_I,P_I$ lie in a single conjugate of $\mathfrak{su}(2)\oplus\mathfrak u(1)$. The internal child phase point is unrestricted, but this color space has dimension four. Its complete phase matrix has rank at most four. At a three-body fast-vacuum principal phase point they lie in a common Cartan, so its rank is at most two. The singular-value approximation inequality gives

$$
\begin{aligned}
\operatorname{dist}(\mathsf Z(t),\mathcal V_{\rm bin})&\ge c_I,\\
\operatorname{dist}(\mathsf Z(t),\mathcal V_{\rm 3body})&\ge\sqrt3\,c_I,
\qquad t\in I.
\end{aligned}
\tag{19}
$$

The sets on the right are allowed all gauges, rotations, child phase points, and channel orientations. The rank constraints are only necessary conditions on a fast-vacuum phase point, which is sufficient for the lower bounds. In particular $x=0$ makes the configuration commuting but does not remove the three-body phase gap: $\dot x\ne0$ supplies the three active color momenta. At $q=0$, the nonzero $\dot q$ similarly retains the other two color directions.

The principal fast-vacuum conditions mean zero fast coordinate and zero fast momentum. In a compact regular channel chart the actual oscillator vacuum has widths $O(\sqrt h)$ about that set. Its complete Clifford line, the unrestricted child Clifford module, and the fixed ordinary representation are retained. Fermionic Gauss corrections, Berry terms, and the original fixed angular momentum contribute subprincipal shifts; they do not add an order-one color direction to the fast-vacuum principal phase point. A finite-order covariant dressing has the same principal microsupport.

Let $v_h$ be the complete prepared finite-flight packet, localized to a compact central segment and with the scaled moments supplied by the transverse transport. At a fixed section these are $\sqrt h$ in the 22 even directions and $\varepsilon$ in the ten odd directions. Its overlap with a local physical fast-vacuum reconstruction supported in a compact regular binary or three-body chart is consequently smaller than any prescribed algebraic power of $h$, provided the preparation controls sufficiently many moments for that power. One way to see this is to partition into phase-space charts separated by (19): a fast coordinate gap uses the vacuum's Gaussian localization; a fast momentum gap uses its semiclassical Fourier localization. The complementary packet tails are bounded by its scaled moments. Exact finite-time microlocal propagation preserves this separation. A fixed finite-order approximation to that propagation or dressing retains, in addition, its stated approximation error.

This is a local overlap statement for the specified propagated packet. An exact global scattering projector can include subsequent returns and departures, and is not a local fast-vacuum projector. The forced resolvent can likewise have other components not represented by this one packet. Neither is estimated by (19).

## Consequence

The exact transverse dynamics do couple the returning shear to the binary Cartan imbalance, already through the nonzero coefficient (11). Their finite metaplectic transfer changes a rescaled normal profile by an order-one amount while its physical width still tends to zero. That fact is compatible with the channel gap (19).

A radiation argument based on this corridor therefore needs evolution on a time or excursion scale that makes the transverse departure comparable with the fixed channel gap, or another independently controlled component of the complete state. A finite central excursion, its local negative stiffness, and its nonzero rescaled mixing do not establish that step. The present result gives the exact coupling to follow and the geometric size of the departure required; it gives no real-axis width, positive eigenvalue, resonance, or exclusion of eigenstates.
