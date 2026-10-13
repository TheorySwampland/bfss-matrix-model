# Binary phase space capture

Date: 2026-10-14. Status: an exact, smoothly energy filtered channel propagation estimate. It retains the full SU(2) child, including its point and continuous spectrum, and permits internal collisions. The conversion of a small local long-pair output into the required channel datum remains a separate hypothesis. This derivation has not been independently reviewed.

The unit [ENTRY](../ENTRY.md) was read in full. The channel and symmetry identification is [low-rank superspin channel](low-rank-superspin-channel.md). The Fourier argument below extends the finite wave propagation method in [regular tube interior propagation](regular-tube-interior-propagation.md) to a moving exterior cone. The distinction between a charge estimate and a Hamiltonian intertwining defect is explicit in [covariant channel diagonal form](covariant-channel-diagonal-form.md).

## Exact child propagation

Use the scaled physical child Hamiltonian and any one of its self-adjoint physical supercharges:

$$
H_{2,h}=Q_h^2\ge0,
\qquad
\|[Q_h,f(B)]\|\le c_Qh\|\nabla f\|_\infty.
\tag{1}
$$

Here $f$ is gauge invariant; the trace-metric normalization gives $c_Q=1/\sqrt2$. The argument remains valid with a larger proven constant. Under $B_{\rm phys}=LB$ and energy division by $L$, the high-energy scaling has $h=L^{-3/2}$. Large $h$-dependent multiplication coefficients in $Q_h$ do not change (1).

Let $\chi\in C_c^\infty(\mathbb R)$ with $\operatorname{supp}\chi\cap[0,\infty)\subset[0,\Lambda]$. Choose

$$
V>2c_Q\sqrt\Lambda.
\tag{2}
$$

For every $N$, every $d>0$, and $t\ge0$,

$$
\boxed{
\left\|\mathbf1_{|B|>R_0+Vt+d}
e^{-itH_{2,h}/h}\chi(H_{2,h})
\mathbf1_{|B|\le R_0}\right\|
\le C_N\left(\frac h{d+t}\right)^N.
}
\tag{3}
$$

The constant is uniform in $h,t,R_0$ and depends on the fixed cutoff and the strict velocity margin in (2). A harmless fixed comparison factor between $d+t$ and $d+Vt$ is absorbed into it.

To prove this, the first-order wave group $e^{isQ_h/h}$ has propagation distance at most $c_Q|s|$. This follows from the local energy estimate with a moving Lipschitz spatial cutoff; the Hermitian multiplication part of $Q_h$ contributes no propagation flux. The statement restricts to the physical gauge-singlet space because the radial cutoffs and the supercharge preserve that space.

The argument takes place in the full matrix coordinate $B$, before any singular quotient chart is introduced. Internal collision and the point $B=0$ therefore require no special coordinate continuation.

Put $a(\lambda)=\chi(\lambda^2)$. Fourier functional calculus gives

$$
e^{-itQ_h^2/h}\chi(Q_h^2)
=\int_{\mathbb R}K_{t,h}(s)e^{isQ_h/h}\,ds,
\qquad
K_{t,h}(s)=\frac1{2\pi h}
\int e^{-i(t\lambda^2+s\lambda)/h}a(\lambda)\,d\lambda.
\tag{4}
$$

The two position cutoffs in (3) annihilate the integrand whenever $c_Q|s|\le Vt+d$. On the remaining set,

$$
|s+2t\lambda|\ge\kappa(|s|+t),
\qquad \lambda\in\operatorname{supp}a,
\tag{5}
$$

with a fixed $\kappa>0$. Repeated integration by parts in $\lambda$ yields

$$
|K_{t,h}(s)|\le C_kh^{k-1}(|s|+t)^{-k}.
\tag{6}
$$

Integrating this bound over $|s|>(Vt+d)/c_Q$ and taking $k=N+1$ proves (3). No bound of the form $T_B\le CH_{2,h}$ is used. No internal eigenbasis, point-spectrum projection, or lower bound on $|B|$ occurs.

If $f_h$ already obeys $\chi(H_{2,h})f_h=f_h$ and has localization error $\eta_h=\|\mathbf1_{|B|>R_0}f_h\|$, the same proof gives

$$
\|\mathbf1_{|B|>R_0+Vt+d}e^{-itH_{2,h}/h}f_h\|
\le\|\chi\|_\infty\eta_h
+C_N\left(\frac h{d+t}\right)^N\|f_h\|.
\tag{7}
$$

An additional spectral localization error is added linearly if $f_h=\chi(H_{2,h})f_h+e_h$. Equations (3) and (7) hold unchanged for coefficients valued in the external center Hilbert space and any spectator Clifford factor.

## Moment consequence

For an exactly supported seed $g_h=\mathbf1_{|B|\le R_0}g_h$ of norm at most one, set $u_h(t)=e^{-itH_{2,h}/h}\chi(H_{2,h})g_h$. Integrating (3) over $d\ge1$ proves every prescribed finite position moment. In particular, for fixed $R_0$,

$$
\||B|u_h(t)\|\le C(1+t),\qquad t\ge0.
\tag{7a}
$$

This also supplies the child kinetic and quartic graph on each fixed time interval. In the stated scaling,

$$
H_{2,h}=\tfrac12|hD_B|^2+h^{-2}V_4(B)+V_F(B),
\qquad V_4\ge0,\quad\|V_F(B)\|\le C|B|.
\tag{7b}
$$

The energy cutoff and (7a) therefore imply

$$
\tfrac12\|hD_Bu_h(t)\|^2
+\|h^{-1}V_4^{1/2}u_h(t)\|^2
\le C(1+t).
\tag{7c}
$$

This is a bound on the prepared filtered datum, valid in the full child Hilbert space. It does not assert a global operator inequality $T_B+V_4\le CH_2$. For approximately supported data, a suitable weighted initial remainder is needed to infer (7a) and (7c); a small unweighted remainder alone does not control its moment.

## Free center and capture cone

The exact channel is

$$
H_{{\rm ch},h}=H_{2,h}+\frac12p_y^2,
\qquad p_y=-ih\nabla_y.
\tag{8}
$$

Its two factors commute strongly. Prepare an external coherent packet at

$$
y_0=Rn,\qquad p_0=vn,\qquad R\ge0,\quad v>0,\quad |n|=1.
\tag{9}
$$

Free propagation is exact: its center is $y_t=(R+vt)n$, its momentum stays $vn$, and its spatial covariance is of order $h(1+t^2)$. The exact first-moment identity, valid beyond Gaussian packets, is

$$
\|(y-y_t)U_{\rm ch}(t)f\|
\le\|(y-Rn)f\|+t\|(p_y-vn)f\|.
\tag{10}
$$

For a Gaussian and any fixed $0<\delta<1/4$, the norm outside

$$
|y-y_t|\le\delta(R+vt)
\tag{11}
$$

is $O(e^{-c/h})$ uniformly for $t\ge T>0$. Momentum outside a fixed small neighborhood of $vn$ has the same bound. The classical phase points in these two neighborhoods obey $\widehat y\cdot p_y\ge v/2$ after reducing the neighborhood once. Positive microlocal detection, or a smooth Weyl cutoff with its standard $O(h^\infty)$ off-support error, supplies the corresponding outgoing quantum statement. Free Weyl transport is exact because the generator is quadratic.

Choose a thin-cone ratio $\epsilon>0$ such that

$$
\epsilon(1-\delta)v>V.
\tag{12}
$$

For all times obeying

$$
t\ge T,
\qquad
T>\frac{(R_0+d-\epsilon(1-\delta)R)_+}
{\epsilon(1-\delta)v-V},
\tag{13}
$$

the localized child ball and external packet satisfy $|B|<\epsilon|y|$. Thus an internally energy filtered datum with the stated initial localization remains, up to (7) and the external tails, in an outgoing binary cone for every $t\ge T$. The child may collapse, re-expand, or enter its continuous spectral part during this evolution. The strict velocity inequality makes none of those possibilities an obstruction to cone capture.

For the symmetric graph pilot, the proposed normalized internal energy is near $4$ while the proposed external speed grows as $\sqrt{2/3}\,\nu$. Taking fixed sufficiently large $\nu$ makes (12) possible and allows the upper bound in (13) to be less than the graph's first internal collision time. These pilot values must still be verified for the actual extracted datum; the exact estimate itself only uses its energy cutoff and localization.

## Physical type and sign

Equations (3), (7), and the radial cone condition have constants independent of angular labels. They retain the full relative harmonic tower. Ordinary physical rotation and color-conjugation projectors commute with the radial localization, channel evolution, and the rotation-invariant outgoing detector. Projecting a rotational family of the packets above therefore preserves the bounds before normalization. If projection has a polynomial lower norm, an $O(h^\infty)$ tail remains $O(h^\infty)$ after normalization.

For an exact channel superspin, the [channel recoupling](low-rank-superspin-channel.md#exact-recoupling-of-an-excited-cluster) identifies the multiplicity with the full ordinary child tensor scalar external harmonics. It retains both child point and continuous spectrum. The relative harmonic sign is $(-1)^\ell$ in that convention, and the required physical sign is imposed on the complete harmonic sum.

There is a localization qualification: the exact Clifford recoupling depends on child energy and external momentum. Its nonlocal superspin projector cannot simply be commuted through a physical $B$-cutoff. The capture hypothesis must be verified on the physical product coefficient after undoing that recoupling, or a quantitative pseudolocal recoupling estimate must be supplied. Ordinary signed projection requires no such extra step.

## Small output and physical evolution

Suppose the local crossing supplies a long-pair coefficient of amplitude $\alpha_h=h^\gamma$, with $\gamma=4/3$ or $5/3$. To retain it after a later propagation, it is enough to have a normalized channel coefficient $f_h$ satisfying (7), (11), and (12), and a physical reconstruction $J_h(t)$ whose actual bounded operator defect on this evolving coefficient is

$$
D_h(t)f=(H_{3,h}J_h(t)-J_h(t)H_{{\rm ch},h}-ih\partial_tJ_h(t))f.
\tag{14}
$$

For an operator-domain reconstruction, Duhamel gives

$$
\|U_3(t,s)J_h(s)f_h-J_h(t)U_{\rm ch}(t,s)f_h\|
\le\frac1h\int_s^t\|D_h(\tau)U_{\rm ch}(\tau,s)f_h\|\,d\tau.
\tag{15}
$$

An $o(1)$ right side preserves the norm of the isolated $\alpha_hf_h$ branch relatively. To infer a nonzero outgoing observation of the complete physical crossing state, one additionally needs its unaccounted residual and the outgoing detector applied to the remaining branches to be $o(\alpha_h)$. An absolute $O(h)$ comparison on the whole normalized state is insufficient at these two exponents. An available $O(h^2)$ comparison would be sufficient on a fixed interval if the remaining hypotheses and detector separation were established.

The existing covariant embedding includes the exact physical density, gauge reconstruction and all finite fast-section moments. Its retained charge/form estimate and complementary charge bound do not by themselves supply the operator defect (14): squaring a charge produces additional mixed Hamiltonian blocks. A filtered or dressed operator-domain reconstruction is required, together with its actual cutoff-source bounds.

There is also a scale qualification when choosing a large external speed to enter the cone before a graph collision. At normalized time $t<1$, an external speed of order $\nu$ gives total center kinetic energy of order $\nu^2$, while the cross-block fast gap at $|y|\asymp\nu t$ is only of order $\nu t$. Thus the actual complementary operator need not lie above a cutoff containing the total packet energy. An early comparison cannot automatically invoke a theorem requiring that total-energy gap. A microlocal dressing that removes the common center kinetic symbol is a possible replacement, but must be established; the exact child capture estimate has no such gap requirement.

The sharp unresolved input is therefore the following concrete overlap statement: the local $P$ coefficient must reach a proper binary chart as a nonzero, outgoing, child-energy-localized product coefficient with an error smaller than $h^\gamma$ on the complete state, and it must admit a physical reconstruction satisfying (15). The exact channel estimate above resolves the subsequent internal spreading issue under a strict velocity margin. It does not on its own prove a BFSS radiation amplitude or asymptotic completeness.
