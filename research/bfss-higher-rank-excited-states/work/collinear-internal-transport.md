# Collinear internal transport

Date: 2026-10-14. Status: identification of the complete resonant internal order-$h$ generator at a regular collinear SU(3) contact, including its geometric connection and the covariant derivative formula relevant to derivative-dark data. The unit [ENTRY](../ENTRY.md) was reread in full. This uses the accepted subprincipal expansion without reviewing its proof. No new passage coefficient or radiation estimate is claimed.

## Result

Let the labeled collinear centers be $c_1=-ae$, $c_2=0$, $c_3=be$, with $a,b>0$ and $s=a+b$. Keep the complete decorated triangle, long-pair, and double-short-pair blocks, including the Cartan Clifford factor. Their common fast energy is $2s$.

In a natural rootwise oscillator frame, the actual resonant internal subprincipal generator on an occupation block $j$ is

$$
\boxed{G_j(c,\xi)=Y_j(c)-i\mathcal A_j(c)[\xi].}
\tag{1}
$$

Here $\mathcal A_j$ is its skew-Hermitian Berry connection and $Y_j$ is the resonant Cartan–root Yukawa operator. There is no additional slow-momentum Gauss-spin, cubic-potential, or density multiplier of order $h$ at this collinear point. A rootwise parallel oscillator/spin frame along the contact ray makes $\mathcal A_j[\dot c]=0$ simultaneously on these blocks. In that frame,

$$
\boxed{G_T(0)=Y_T,\qquad G_P(0)=Y_P,\qquad G_D(0)=Y_D.}
\tag{2}
$$

The frame change is geometrically specified and preserves the occupation decomposition. It does not use the full internal evolution to gauge away $Y_j$.

Consequently the exact decorated identity in [the crossing kernel calculation](decorated-crossing-kernel.md#result) applies to the full internal generator at the event in this parallel frame:

$$
\boxed{
\|L_DG_T(0)\psi\|^2
=\frac{2s^2(a^2+ab+b^2)}{a^4b^4}\|\psi\|^2,
\qquad \psi\in\ker L_D.
}
\tag{3}
$$

Equation (3) is an instantaneous covariant statement. Varying coupling jets can contribute at the same subsequent order, and the centered cubic-phase integral of a quadratic amplitude vanishes. Thus (3) does not identify the first surviving passage coefficient for derivative-dark data.

## Hamiltonian coefficient

The source is the exact spectral slice in [fast analysis](../input/openai/threshold-bound-state/sections/04-fast-analysis.tex), especially `fast:gauge-momentum` and `fast:density`, with the version and authority fixed in [input/README](../input/README.md). Choose its spatial axis to be the collinearity direction $e$, so that $t_e=0$. The same choice remains a valid smooth chart near the event, since all signed $e$ separations stay nonzero.

The eliminated off-diagonal momentum, divided by $\sqrt L$, has the semiclassical structure

$$
\begin{aligned}
\mathcal G_{ab}
&=K_{0,ab}(c,p_t)+hK_{1,ab}(c,t,p_t,\xi,\theta),\\
K_{0,ab}
&=-\frac{\sum_{r\perp e}(c_r^a-c_r^b)p_{ab,r}}
{c_e^a-c_e^b},\qquad \xi=hp_c.
\end{aligned}
\tag{4}
$$

The three types in $K_1$ are the orbital commutator $[t_r,p_{t_r}]$, the slow-momentum commutator $[t_r,\xi_r]$, and the quadratic Clifford Gauss-spin term, each divided by a nonzero signed color separation. Their exact signs are fixed by the source formula and are immaterial to the following vanishing, which applies to all of them.

At the collinear point, $K_0=0$. The order-$h$ part of the missing-momentum kinetic form $\frac12\sum\|\mathcal G_{ab}u\|^2$ is its cross pairing between $K_0$ and $K_1$, and therefore vanishes. This also excludes an internal order-$h$ term proportional to the slow symbol $\xi$ and Cartan–root Gauss spin.

Operator ordering does not restore such a term. A slow derivative inside $hK_1(c,t,p_t,hp_c,\theta)$ differentiating the coefficient of $K_0$ has the additional semiclassical commutator factor $h$, hence starts at $h^2$. A fast derivative cannot differentiate that coefficient, which depends only on $c$. This is consistent with the intrinsic description: Cartan–Cartan second fundamental form vanishes, and constrained gauge-orbit kinetic derivatives contribute first at $h^2$ for fixed occupation.

The slow slice density $j(c)$ produces no real order-$h$ Hamiltonian multiplier after the positive half-density unitary. Its apparent first-order cross term integrates to a scalar term of order $h^2$. In the intrinsic tube, the corresponding vertical density term vanishes at first order because the linear density coefficient is linear in $t$, while the horizontal density term already starts at $h^2$. These facts are recorded in the accepted [subprincipal coefficient calculation](regular-band-subprincipal.md#density-and-connection).

The cubic potential is zero at collinearity: the nonzero linearized commutators have an $e$ index, whereas the quadratic fast commutator with that index is zero because $t_e=0$. Therefore the only order-$h$ multiplication term left at the event is the fast-linear Yukawa coefficient

$$
Y=-\frac i2\theta^t\operatorname{ad}(t_r)\gamma^r\theta,
\qquad r\perp e.
\tag{5}
$$

The three-root part has zero compression to every collinear fast energy eigenspace by the chirality calculation in [triangle–pair transition](triangle-pair-transition.md#clifford-selection). Its surviving Cartan–root part is exactly

$$
\boxed{
Y_{\rm res}=\sum_{a\ne b,r}
\left[-\frac{(F_{ab}^\dagger)^t\gamma^r\eta_{ab}B_{ab,r}}
{\sqrt{2r_{ab}}}+\mathrm{h.c.}\right],
\qquad \eta_{ab}=\theta_{aa}-\theta_{bb}.
}
\tag{6}
$$

This converts a boson to a same-edge, same-charge fast fermion, and conversely. It preserves each oriented edge's total occupation and acts nontrivially on the Cartan Clifford module.

There is no extra scalar subprincipal potential in the positive half-density and symmetric differential-ordering convention used here. A scalar phase assigned to a moving basis belongs to its connection in (1); it is not an additional BFSS interaction. Ordinary packet focusing and scalar principal phases are handled by diagonal spatial propagation, not folded into $Y_j$.

The conclusion is unchanged by passing to the intrinsic normal representation. After the exact leading linear identification, a near-identity chart change alters the first-order matrix by a commutator with $H_f$. Its compression to one resonant fast energy is zero. The fixed-$e$ calculation therefore identifies the actual resonant internal coefficient of the intrinsic model as well.

## Rootwise parallel frame

Consider a smooth labeled regular Cartan curve $c(t)$ through the event, with principal velocity $\dot c(0)=\xi$. For each unordered root write

$$
\lambda_\rho=c^a-c^b,
\quad r_\rho=|\lambda_\rho|,
\quad n_\rho=\lambda_\rho/r_\rho,
\quad \Gamma_\rho=\gamma(n_\rho).
\tag{7}
$$

Choose orthonormal transverse bosonic vectors and fermion frames along the curve by

$$
\begin{aligned}
\dot e_{\rho,i}&=-n_\rho(\dot n_\rho\cdot e_{\rho,i}),\\
\dot s_{\rho,\pm}&=\mathcal K_\rho s_{\rho,\pm},
\qquad
\mathcal K_\rho=\tfrac12\gamma(\dot n_\rho)\gamma(n_\rho).
\end{aligned}
\tag{8}
$$

The spin generator equals $[\dot P_\pm,P_\pm]$, where $P_\pm=(1\pm\Gamma_\rho)/2$. It is skew Hermitian and interchanges the two chiral subspaces. Thus

$$
e_{\rho,i}\cdot\dot e_{\rho,j}=0,
\qquad s_{\rho,\pm}^*\dot s_{\rho,\pm}=0.
\tag{9}
$$

A changing oscillator frequency gives a quadratic bosonic squeezing generator, proportional to $(\dot r_\rho/r_\rho)(aa-a^\dagger a^\dagger)$ in real-mode notation. Its number changes are $\pm2$. In the horizontal spin frame, the derivative of the relative-vacuum fermionic polarization similarly has only pair creation/annihilation terms. They change the relative fermionic number by $\pm2$. The Cartan Clifford frame can remain fixed in the labeled diagonal color basis.

Consequently the projected connection on **each fixed oriented-root occupation** is zero along this curve. The residual same-root squeezing/pair terms have nonzero fast energy shift and vanish under the collinear resonant compression. The positive ground normalization supplies no scalar phase. This constructs the frame used in (2).

The fixed-occupation or exact-energy qualification matters: neutrality alone, or compression to the entire band $N\le M$, does not remove these $\pm2$ pair terms. In complex fermion frames the hole connection is the dual $-\alpha_-^t$; compatible real Spin frames identify it with $\alpha_-$, and the horizontal choice sets both to zero. The displayed rootwise formula describes the leading uncut oscillator geometry. For fixed $M$, the cutoff and Gram-normalized actual tube embedding agrees with it to $O_M(h^K)$ for every fixed $K$, so these modifications do not alter the order-$h$ coefficient.

This is a one-curve parallelization, not a global trivialization or a claim of zero Berry curvature. A different horizontal initial frame differs by the usual rootwise transverse/spin rotation. Such changes preserve separate bosonic and fermionic counts and act trivially on the Cartan factor; they do not imitate the boson–fermion conversion in (6).

## Occupation block

The explicit internal operator on the triangle orientations is the graded sum

$$
\begin{aligned}
Y_{T_+}&=Y_{12}+Y_{23}+Y_{31},\\
Y_{T_-}&=Y_{13}+Y_{21}+Y_{32},\\
Y_P&=Y_{13}+Y_{31},\\
Y_D&=Y_{12}+Y_{23}+Y_{21}+Y_{32}.
\end{aligned}
\tag{10}
$$

Each term acts on its indicated one-quantum factor and the common Cartan module, with the graded signs fixed in the [decorated kernel convention](decorated-crossing-kernel.md#graded-cancellation). On an edge of length $r_j$, the useful one-quantum expression is

$$
Y_j=\frac{i}{\sqrt{2r_j}}\sum_{A=1}^8q_{j,A}\eta_{j,A},
\qquad
\{q_{j,A},q_{j,B}\}=2\delta_{AB}.
\tag{11}
$$

The fast and Cartan factors in (11) are odd and anticommute, making $Y_j$ Hermitian. Equations (6), (10), and (11) specify the entire within-occupation matrix, rather than a selected bosonic entry or a Cartan expectation value. They also make clear why a pure-bosonic triangle is not internally invariant.

Since the actual geometric generator at the event is (10) in the parallel frame, the exact Clifford defect already established for $Y_T$ proves (3). In particular, there is no nonzero frozen derivative-dark subspace invariant under this actual parallel-frame internal generator. At $a=b=1$, the squared defect constant is $24$.

## Covariant jet

Let $C(t)$ be a cross-occupation coefficient from triangle to an output block, with $C(0)=0$ and $C'(0)=L$. Let the exact within-block transport matrices solve

$$
i\dot U_j(t)=G_j(t)U_j(t),\qquad U_j(0)=I.
\tag{12}
$$

The interaction-frame coefficient is $\widehat C(t)=U_D(t)^*C(t)U_T(t)$. Its first two derivatives at the contact are exactly

$$
\boxed{
\widehat C'(0)=L,\qquad
\widehat C''(0)=C''(0)+2iG_D(0)L-2iLG_T(0).
}
\tag{13}
$$

For a derivative-dark source, $L\psi=0$, the quadratic coefficient is therefore

$$
\boxed{
\tfrac12\widehat C''(0)\psi
=\tfrac12 C''(0)\psi-iLY_T\psi
}
\tag{14}
$$

in the rootwise parallel frame. The outgoing internal generator drops out of this particular expression because it multiplies $L\psi$.

An arbitrary time-dependent change of block frame can make its displayed generator zero at the event. It simultaneously changes the displayed second derivative of $C$ by the connection terms in (13). Thus it cannot remove the invariant content of (14). Conversely, the nonzero norm of $LY_T\psi$ does not rule out cancellation with the actual second geometric coefficient $C''(0)\psi/2$.

To make the statement independent of this frame, define

$$
\nabla C=\dot C+\mathcal A_D C-C\mathcal A_T,
\qquad G_j=B_j-i\mathcal A_j,
\qquad B_j(0)=Y_j.
\tag{15}
$$

Here the connections are evaluated on the curve velocity and $B_j$ is the intrinsic internal endomorphism. Since $C(0)=0$, $L=\nabla C(0)$. Equation (13) is equivalently

$$
\boxed{
\widehat C''(0)=\nabla^2C(0)+2i(B_D(0)L-LB_T(0)).
}
\tag{16}
$$

In particular, for $\psi\in\ker L$,

$$
\boxed{
\tfrac12\widehat C''(0)\psi
=\tfrac12\nabla^2C(0)\psi-iLY_T\psi.
}
\tag{17}
$$

The norm identity for $LY_T$ is intrinsic because $Y_T$ is an endomorphism. A product of $L$ with a general frame-dependent transport matrix $G_T$ would not have that meaning. Explicitly, under a block-frame change $g_j(0)=I$ with $k_j=\dot g_j(0)$, the changes

$$
C''(0)\longmapsto C''(0)+2(Lk_T-k_D L),
\qquad G_j(0)\longmapsto G_j(0)-ik_j
\tag{18}
$$

cancel in (13).

Even if that quadratic coefficient is nonzero, the centered quadratic-contact phase obeys

$$
\int_{\mathbb R}t^2e^{i\kappa t^3/(3h)}\,dt=0
\tag{19}
$$

in its stationary/oscillatory interpretation. It is a total phase derivative. The scalar-ray higher passage term therefore still requires the covariant jets, cutoff/centering convention and possible multiple-transition paths. The separate [transverse packet theorem](transverse-crossing-wavepacket.md) resolves a larger $h^{5/6}$ packet-width effect into the double-short-pair block, while its long-pair coefficient vanishes. The new conclusion is the precise actual internal generator (1)–(2), which makes the algebraic defect applicable without inventing an omitted order-$h$ Gauss-spin term.
