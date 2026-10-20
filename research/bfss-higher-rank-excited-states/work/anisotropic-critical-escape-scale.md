# Critical scale for a nonturning outward end

Date: 2026-10-20. Batch: 063. Status: a terminal radial-work law for every hypothetical bounded-child escape; an explicit capture region for arbitrary low-action outward states; and actual high-gap transitions with prescribed finite action contraction. The unit [ENTRY](../ENTRY.md) was reread in full. The AI forum is closed and there is no partner unit.

The [finite return of the selected pulse family](anisotropic-secular-return.md) does not classify arbitrary outward states. This note treats that distinction directly. Its universal statements allow a general bounded two-coordinate child. Its high-gap transition theorem uses the symmetric child, retains its original phase and the exact nonlinear feedback, and constructs only finite crossings.

The results do **not** exclude every nonzero logarithmic escape and do **not** construct an infinite escaping trajectory. They identify a remaining scale at which the radial-work requirement and actual local gap attenuation are compatible. The unresolved step is a single full-state construction through infinitely many gaps and intervening bands.

## General bounded child

Use the exact system

$$
\begin{aligned}
u''&=-(3e^2+v^2+d^2+u^2)u,& e''&=-6eu^2,\\
v''&=-2u^2v-4d^2v,& d''&=-2u^2d-4v^2d,
\end{aligned}
$$

at fixed energy $H>0$. In this section $v$ denotes a child coordinate; initial radial speed will be denoted by $\sigma$.

Put

$$
s=e',\quad b=v^2+d^2,\quad q=3e^2+b,\quad
A=u'^2+qu^2+\tfrac12u^4,\quad Q=A+\tfrac12s^2,
$$

$$
J=\frac{A}{\sqrt3e},\qquad
r=\frac{3euu'}q,\qquad p=s-r.
$$

Assume $u\not\equiv0$, the child coordinates are bounded on a terminal half-line, and $e(t)\to+\infty$. The accepted [terminal estimate](anisotropic-terminal-child-dynamics.md) gives, for suitable constants depending on the energy and child bound,

$$
s>0,\quad s\to0,\quad
Q\le C\frac{s}{e}e^{-ce},\qquad
s\le C\frac{e^{-ce}}e.
\tag{1}
$$

These are hypotheses supplied by the previous theorem, not assumptions about a selected family.

### Terminal radial work

Differentiation, using the exact equations, gives

$$
p'=-\frac{3eA}{q}+\frac{9e}{2q}u^4
-\left(\frac{3e}{q}\right)'uu'.
\tag{2}
$$

Bounded child coordinates and energy-bounded velocities imply bounded $b,b'$. Also

$$
|uu'|\le C\frac A e,\qquad |r|\le C\frac A{e^2}.
$$

Consequently

$$
p'=-\frac A e\,[1+O(e^{-2})]
=-\sqrt3J[1+O(e^{-2})].
\tag{3}
$$

No averaging or Floquet frame enters (2)--(3). By (1),

$$
\frac{|r|}{s}\le C\frac{e^{-ce}}{e^3}.
$$

Thus $p>0$ eventually, $p/s=1+O(e^{-ce}/e^3)$, and $p\to0$. Using $e$ as the independent variable in (3) gives

$$
\frac{d(p^2)}{de}
=-2\sqrt3J(e)[1+O(e^{-2})].
$$

Integration to the actual zero terminal value proves

$$
\boxed{
s(e)^2=2\sqrt3[1+O(e^{-2})]\int_e^\infty J(z)\,dz.
}
\tag{4}
$$

The relative error is uniform for large starting $e$, since the integrand is positive and the pointwise coefficient error is bounded by $C/e^2$ throughout its future. In particular, (4) also proves the required spatial integrability of $J$.

Define the dimensionless work ratio

$$
\kappa(e)=\frac{A(e)}{e\,p(e)^2}
=\frac{\sqrt3J(e)}{p(e)^2}.
$$

Then

$$
-\frac{d\log p}{de}
=\kappa(e)[1+\epsilon(e)],\qquad
|\epsilon(e)|\le C/e^2.
\tag{5}
$$

Combining (5) with (1) yields, for each sufficiently large fixed $R$,

$$
\int_R^E\kappa(z)[1+\epsilon(z)]\,dz
\ge cE+\log E-C_R.
\tag{6}
$$

This is a necessary condition on every nontrivial bounded-child spatial escape. In particular,

$$
\boxed{
\frac{A(e)}{e\,s(e)^2}\longrightarrow0
\quad\Longrightarrow\quad
\text{no such escaping end}.
}
\tag{7}
$$

Indeed the left side tending to zero would make the integral in (6) equal to $o(E)$. The exclusion includes the apparently natural coasting bound $A=O(s^2)$, and more generally $A=o(es^2)$. Any candidate must have $J/s^2$ bounded below by a positive constant along an unbounded sequence of radii. Equation (6) is stronger than this subsequence statement: it imposes a positive long spatial average of the work ratio.

It does not force that ratio to be positive at every radius. A thin resonance interval with very small action is compatible with (6).

## Capture of arbitrary sufficiently small action

The corrected multiplier in [Batch 062](anisotropic-secular-return.md#corrected-action-across-all-high-gaps) extends to the general bounded child. To see the scope of this extension, retain the autonomous child field and the coefficients $f_j(y)$ from [Batch 055](anisotropic-terminal-child-dynamics.md#autonomous-child-derivative), and set

$$
\mathcal I_R=
a_NA-a_N'uu'+\tfrac12a_N''u^2,\qquad
a_N=\frac{f_N(y,\sqrt3e)}{\sqrt3e}.
$$

Here $N$ is chosen proportional to the starting radius $R$ and is fixed thereafter. All derivatives of the multiplier are actual time derivatives. The proof uses only the compact child phase-space bound, the autonomous derivative estimates already proved in Batch 055, and

$$
y'=F_0(y)+u^2F_1(y),\qquad D_1b=0.
$$

It does not use a periodic child. The same estimates therefore give

$$
\mathcal I_R=J[1+O(e^{-2})]>0,
\qquad
|(\log\mathcal I_R)'|
\le C\left(\frac{s}{e^5}+\frac{u^2}{e}
+\frac{e^{-cR}}{e^2}\right).
\tag{8}
$$

On any part of an outward leg starting at $(e,s)=(R,\sigma)$ and satisfying $s\ge\sigma/2$, this implies

$$
e^{-D}\mathcal I_R(R)\le\mathcal I_R(t)
\le e^D\mathcal I_R(R),
\qquad
D=C\left(R^{-4}+\frac{\sigma}{R^2}
+\frac{e^{-cR}}{\sigma R}\right).
\tag{9}
$$

The finite-interval estimate for the other multiplier, which approximates $Q$, also uses only these general-child bounds. If an outward interval starts at radius $E$ with radial speed at most $\sigma$, then

$$
|Q(t)-Q(E)|
\le C\left[
\frac{Q(E)+\sigma^2}{E^2}
+\frac{\sigma e^{-cE}}E
\right]
\tag{10}
$$

throughout that interval. Its proof integrates the exact multiplier defect against $u^2$ and uses $-s'=6eu^2$; its bound is independent of the duration and final height.

### Explicit capture region

Fix the energy and a child-coordinate bound, hence the multiplier constants $C,c$ in (8)--(10). Fix $L>2/c$. There are then $R_0,\sigma_0>0$ and a sufficiently small $\varepsilon>0$ with the following property. Choose

$$
R\ge R_0,\quad 0<\sigma\le\sigma_0<1,\quad
E=R+L\log(1/\sigma),
$$

with fixed units understood in the logarithm. Let $D$ be as in (9). If an arbitrary outward state at $R$ has

$$
\boxed{
0<I_0:=\mathcal I_R(R)
\le \frac{\varepsilon\sigma^2}{E}\,e^{-D},
}
\tag{11}
$$

then its outward leg has a finite-time radial turn, provided the child remains within the stated bound while the motion stays outward. There is no restriction on its child or transverse phase, or on its earlier history.

For the symmetric child the energy supplies the child bound automatically. For a general two-coordinate child this is a conditional statement about bounded-child outward legs; it does not forbid a trajectory from leaving that child bound.

Here is the proof. Until the first half-speed section, (9) and (11) give

$$
\mathcal I_R\le I_{\max}:=I_0e^D
\le\varepsilon\sigma^2/E.
$$

Equation (3), $|p-s|\le C\mathcal I_R/e$, and $dt\le2\,de/\sigma$ show that the speed loses at most $C\varepsilon\sigma$ before radius $E$. Taking $\varepsilon$ small closes this bootstrap: $E$ is reached in finite time, with

$$
s(E)=\sigma[1+O(\varepsilon)],\qquad
A(E)\le C\varepsilon\sigma^2,\qquad
Q(E)=\tfrac12\sigma^2[1+O(\varepsilon)].
$$

By (10), increasing $R_0$ and decreasing $\sigma_0$ if necessary gives

$$
Q(t)=\tfrac12\sigma^2[1+O(\varepsilon)+o(1)]
\tag{12}
$$

throughout the remaining outward leg. The exponential term in (10) is small compared with $\sigma^2$ because $cL>2$.

The first half-speed section exists at a finite time. Otherwise (9) supplies the positive lower bound $I_{\min}=I_0e^{-D}$ forever, so (3) forces $p$ to become negative while $s\ge\sigma/2$ and $|p-s|\le CI_{\max}/R$ keep it positive. This is impossible.

After that section, $s\le\sigma/2$ and (12) imply

$$
A\ge c_1\sigma^2,\qquad Q\le C_1\sigma^2.
$$

Thus $p'\le-c_2\sigma^2/e$ and $|p-s|\le C_2\sigma^2/e^2$. The same direct integration as in Batch 062 bounds the remaining outward radius by a fixed multiple of the half-speed radius. Staying outward forever in that bounded interval is impossible because $p'$ is then bounded above by a negative constant. A finite-time turn follows.

For example, the proof gives the finite bound

$$
e_{\mathrm{turn}}\le C\left(R+\frac{\sigma^2}{I_{\min}}\right),
\qquad I_{\min}=I_0e^{-D}.
\tag{13}
$$

This extends the previously selected-pulse return mechanism to an explicit region of arbitrary initial states below the additive action threshold. It does not fill the entire region below that threshold: when $\sigma$ is much smaller than $e^{-cR}/R$, the factor $e^{-D}$ in (11) can be extremely small.

Every hypothetical escaping end must avoid (11) at every sufficiently large radius, in addition to satisfying (4)--(6). The remaining possibility includes $J\asymp s^2$, for which the transverse energy is $A\asymp es^2$, rather than $A=O(s^2)$.

## Actual high-gap transition

Now restrict to the invariant symmetric child

$$
v=w,\quad d=\pm w,\qquad
w=a\,C(\theta),\quad w'=2a^2C'(\theta),
\quad C(\theta)=\operatorname{cn}(\theta\mid1/2).
$$

The exact equations are

$$
a'=-u^2CC',\qquad
\theta'=2a+\frac{u^2}{a}C^2,\qquad
4a^4=H-2Q.
\tag{14}
$$

Let $a_*=(H/4)^{1/4}$, $K=K(1/2)$, $\alpha=\pi/(2K)$, and $T=K/a_*$. Thus $T$ is the period of the squared frozen child, and $2T$ is the full child period.

### Frozen logarithm without an edge singularity

For each large gap index $n$, set

$$
\omega_n=\frac{n\pi}{T}=2a_*\alpha n,\qquad
X=\begin{pmatrix}\sqrt{\omega_n}\,u\\u'/\sqrt{\omega_n}\end{pmatrix}.
$$

For the frozen child $a=a_*$, $\theta=2a_*t$, the transverse equation has coefficient matrix

$$
A_n(t,e)=
\begin{pmatrix}
0&\omega_n\\
-(3e^2+2a_*^2C(2a_*t)^2)/\omega_n&0
\end{pmatrix}.
$$

Write $F_n(0,e)=I$ for its fundamental matrix. On a fixed sufficiently small window

$$
|e-\omega_n/\sqrt3|\le\delta,
$$

the free matrix is

$$
F_n^0(t,e)=
\begin{pmatrix}
\cos(\lambda t)&(\omega_n/\lambda)\sin(\lambda t)\\
-(\lambda/\omega_n)\sin(\lambda t)&\cos(\lambda t)
\end{pmatrix},\qquad \lambda=\sqrt3e.
$$

For $|t|\le2T$, this differs from the rotation $R(\lambda t)$ by $O(1/n)$, with the same bound after one $e$ derivative. The bounded child potential changes the coefficient matrix by $O(1/n)$. Duhamel's formula and its differentiated version therefore give

$$
F_n(t,e)=R(\sqrt3et)+O_{C^1_e}(1/n).
\tag{15}
$$

The signed monodromy $(-1)^nF_n(T,e)$ lies in a fixed neighborhood of the identity if $\delta$ is chosen small. Define its real principal logarithm

$$
B_n(e)=T^{-1}\log\!\left((-1)^nF_n(T,e)\right).
$$

It is traceless and analytic. With

$$
\mathsf J=\begin{pmatrix}0&1\\-1&0\end{pmatrix},
$$

decompose

$$
B_n=b_n\mathsf J+S_n^{\mathrm{sym}},
\qquad (S_n^{\mathrm{sym}})^T=S_n^{\mathrm{sym}},
\qquad \operatorname{tr}S_n^{\mathrm{sym}}=0.
$$

Equation (15) implies

$$
b_n'=\sqrt3+O(1/n),\qquad
(S_n^{\mathrm{sym}})'=O(1/n).
\tag{16}
$$

There is a unique $e_n=\omega_n/\sqrt3+O(1/n)$ with $b_n(e_n)=0$. Set

$$
\kappa_n=\|S_n^{\mathrm{sym}}(e_n)\|_{\mathrm{op}}.
$$

This number is positive. If it vanished, (16) would give
$\|S_n^{\mathrm{sym}}(e)\|\le C|e-e_n|/n$ and
$|b_n(e)|\ge c|e-e_n|$, so the eigenvalues of $B_n$ would be imaginary on both punctured sides. That contradicts the known openness of this Lamé gap. The gap lies in this window by the accepted spectral localization.

A constant rotation $Q_n\in SO(2)$, chosen at $a=a_*$, makes

$$
Q_n^{-1}S_n^{\mathrm{sym}}(e_n)Q_n
=\kappa_n\mathsf K,\qquad
\mathsf K=\begin{pmatrix}1&0\\0&-1\end{pmatrix}.
$$

Because the frozen squared exponent is
$\|S_n^{\mathrm{sym}}\|_{\mathrm{op}}^2-b_n^2$, (16) gives

$$
e_{n,+}-e_{n,-}
=\frac{2\kappa_n}{\sqrt3}[1+O(1/n)],
$$

$$
\boxed{
\mathcal S_n
:=\int_{e_{n,-}}^{e_{n,+}}\gamma_n(e)\,de
=\frac{\pi\kappa_n^2}{2\sqrt3}[1+O(1/n)].
}
\tag{17}
$$

The second formula follows by changing from $e$ to $b_n$ and bounding the symmetric part between $\kappa_n(1-C/n)$ and $\kappa_n(1+C/n)$ on the gap.

The accepted high-index spectral-width bound from [Batch 062](anisotropic-secular-return.md#bound-on-the-entire-later-gap-area) yields

$$
0<\kappa_n\le C e^{-2n}/n.
\tag{18}
$$

Only this upper bound and gap openness are used. No asymptotic ratio $\mathcal S_{n+1}/\mathcal S_n$ is assumed.

For every fixed $M<\infty$, put $x=\sqrt3(e-e_n)/\kappa_n$. Equations (16)--(17) give

$$
\frac{Q_n^{-1}B_n(e_n+\kappa_n x/\sqrt3)Q_n}{\kappa_n}
=x\mathsf J+\mathsf K+O_M(1/n),
\qquad |x|\le M.
\tag{19}
$$

This logarithm remains regular at both gap edges. There is no diagonalization by coalescing Floquet eigenvectors.

### Original child phase and nonlinear feedback

Allow $|a-a_*|\le n^{-2}$, and construct the frozen Floquet factor $P_n(\theta,e,a)$ from the same logarithm branch and the fixed normalization $\omega_n$. It satisfies

$$
2a(P_n)_\theta=A_n(\theta,e,a)P_n-P_nB_n(e,a).
\tag{20}
$$

It is $2K$-antiperiodic for odd $n$ and $4K$-periodic for every $n$. Its determinant is one, and $P_n,P_n^{-1}$ are uniformly bounded in the neighborhood in use. Differentiating the finite-period ODE and the matrix logarithm gives polynomial-in-$n$ bounds for the finitely many parameter derivatives needed below. In particular, $(P_n)_\theta=O(n)$ and $(B_n)_a=O(n)$. None of these bounds divides by $\kappa_n$ or a gap-edge eigenvalue.

The rotation $Q_n$ remains fixed at $a_*$. Rotating again with the varying amplitude would introduce an unnecessary derivative of the very small symmetric part.

Set, along the actual trajectory,

$$
X=P_n(\theta,e,a)Q_n\kappa_n^2Y,\qquad
\tau=\kappa_n t,\qquad
x=\frac{\sqrt3(e-e_n)}{\kappa_n},\qquad
\sigma=\frac{s}{\kappa_n^2}.
$$

Before scaling time, the exact transformed generator is

$$
\begin{aligned}
Q_n^{-1}B_n(e,a)Q_n
&-Q_n^{-1}P_n^{-1}
\left[s(P_n)_e+a'(P_n)_a+(\theta'-2a)(P_n)_\theta\right]Q_n\\
&+Q_n^{-1}P_n^{-1}N_uP_nQ_n,
\end{aligned}
\tag{21}
$$

where $N_u$ has only its lower-left entry nonzero and
$\|N_u\|\le u^2/\omega_n$. This retains the original child phase, its feedback in (14), the radial drift, and the cubic transverse term.

On a fixed window $|x|\le M$, bootstrap $Y$ in a bounded set and $\sigma$ in a fixed positive compact interval. Then

$$
u^2=O_M(\kappa_n^4/n),\qquad
A,Q=O_M(n\kappa_n^4),\qquad
a-a_*=O_M(n\kappa_n^4).
$$

Equation (14) bounds $a'$ and $\theta'-2a$ by $O_M(\kappa_n^4/n)$. Thus the amplitude shift in $B_n$ is $O_M(n^2\kappa_n^4)$, and all remaining terms of (21), after division by $\kappa_n$, are bounded by a polynomial in $n$ times $\kappa_n$. Equations (18)--(19) give

$$
\boxed{
\begin{aligned}
Y_\tau&=(x\mathsf J+\mathsf K+\mathcal R_n)Y,
&\|\mathcal R_n\|&\le C_M\bigl[n^{-1}+\operatorname{poly}(n)\kappa_n\bigr],\\
x_\tau&=\sqrt3\sigma,
&\sigma_\tau&=O_M(\kappa_n).
\end{aligned}}
\tag{22}
$$

Finite-interval Gronwall closes the bootstrap. Every such normalized input crosses $x=-M$ to $x=M$ with positive speed, and its exact transition map converges uniformly to

$$
Y_\tau=(x\mathsf J+\mathsf K)Y,\qquad
x_\tau=\sqrt3\sigma_{\mathrm{in}}.
\tag{23}
$$

The convergence is uniform in the original child phase modulo $4K$, in normalized transverse directions and amplitudes in a fixed compact set, and in normalized positive input speeds in a fixed compact set. It is a $C^0$ transition statement. No uniform $C^1$ assertion in the original child phase is needed here or claimed.

Also,

$$
\frac{s_{\mathrm{out}}}{s_{\mathrm{in}}}=1+O_M(\kappa_n),
\qquad
J=\kappa_n^4|Y|^2[1+O_M(1/n)].
\tag{24}
$$

For prescribed physical $J_{\mathrm{in}}$, speed, and phases, the exact energy equation determines $a$ near $a_*$ by the implicit function theorem. Thus the construction takes place on the actual energy surface $H$.

### Prescribed finite contraction

Choose the input speed

$$
s_{\mathrm{in}}=k\mathcal S_n,\qquad k>0.
$$

By (17), the limiting slope in (23) is $x_\tau=\pi k/2$. For $z=Y_1+iY_2$, the limiting equation is

$$
z_\tau=-ixz+\overline z,\qquad x_\tau=\pi k/2.
\tag{25}
$$

This is the real symplectic Weber, or non-Hermitian Landau--Zener, crossing. After the asymptotic rotations are removed, its scattering map is

$$
z_+=\mathfrak a z_-+\mathfrak b\overline{z_-},\qquad
|\mathfrak a|=e^{1/k},\qquad
|\mathfrak b|=\sqrt{e^{2/k}-1}.
\tag{26}
$$

The parabolic-cylinder connection formula is given, with explicit diagonal slopes, in Appendix A of [Malla, Cen, Kort-Kamp, and Saxena, *Quantum dynamics of non-Hermitian many-body Landau--Zener systems*](https://arxiv.org/pdf/2304.03471). In the normalization (25), eliminating $\overline z$ gives
$z_{\tau\tau}+(x^2-1+i\pi k/2)z=0$; this fixes the slope convention in (26).

As the input direction varies, the action gain ranges between

$$
G_{\min}=
\left(e^{1/k}-\sqrt{e^{2/k}-1}\right)^2,
\qquad
G_{\max}=G_{\min}^{-1}.
\tag{27}
$$

Fix any target $\chi\in(0,1)$ and choose $k$ with the strict inequality

$$
\boxed{
\frac1k>\log\cosh\!\left(\frac12\log\frac1\chi\right).
}
\tag{28}
$$

Then $G_{\min}<\chi<G_{\max}$. There are two limiting input directions whose gains lie strictly on opposite sides of $\chi$.

The order of choices is important:

1. Fix $\chi,k$ satisfying (28), and a compact interval
   $0<\zeta_-\le\zeta\le\zeta_+<\infty$.
2. Choose one sufficiently large but finite $M$, so the Weber transfer from $-M$ to $M$ retains these strict inequalities. The existence of its scattering limit justifies this finite choice.
3. Keep $M$ fixed and take $n$ sufficiently large for the exact convergence (22)--(24) to preserve both signs.

For every such $n$, every prescribed original child phase, and every

$$
J_{\mathrm{in}}=\zeta s_{\mathrm{in}}^2,\qquad
s_{\mathrm{in}}=k\mathcal S_n,
$$

continuity in the transverse direction gives an **actual nonzero energy-$H$ crossing** from $e_n-M\kappa_n/\sqrt3$ to $e_n+M\kappa_n/\sqrt3$ with

$$
\boxed{
J_{\mathrm{out}}=\chi J_{\mathrm{in}},\qquad
0\le s_{\mathrm{in}}-s_{\mathrm{out}}
\le C_M\kappa_n s_{\mathrm{in}}.
}
\tag{29}
$$

The two sections lie in the adjacent stable bands when $M$ is sufficiently large. The transverse direction is selected after the original child phase is fixed. Uniform convergence, strict signs, and the intermediate value theorem suffice; a unique or continuous selected phase branch is not asserted.

Equation (29) is a finite transition theorem for the exact coupled equations. It is not an assertion about transmission across a whole stable band or about matching the selected state to any later crossing.

## Remaining spatial mechanism

The scale in (29) is

$$
s_n\asymp\mathcal S_n\asymp\kappa_n^2,\qquad
J_n\asymp s_n^2.
$$

The relative speed loss within the narrow gap tends to zero, while a fixed factor of action can be removed. A stable band of order-one physical width can then consume an order-one fraction of $s_n^2$ through the radial-work law. This is a different mechanism from the selected low-action pulse, whose output entered the capture region of Batch 062.

For clarity, the following recurrence is a **reduced scalar model**, not a construction of an exact orbit. Suppose the action stays equal to $I_n$ across a stable flight of length $\ell_n$, and the speed changes from $v_n$ to $v_{n+1}$. Its leading work equation is

$$
v_{n+1}^2=v_n^2-2\sqrt3\,\ell_n I_n.
\tag{30}
$$

With fixed $\ell_n=\ell$ and $v_{n+1}=\rho v_n$, choose

$$
I_n=\frac{1-\rho^2}{2\sqrt3\,\ell}v_n^2.
$$

The next gap must reduce the carried action by $\rho^2$. The finite-gap theorem permits every such fixed contraction after $k$ is chosen sufficiently small. This shows why neither the finite total gap area nor (4)--(6) alone forces a turn in this scale. It does not assert that the actual gap areas have any particular consecutive ratio.

There is also a useful leading phase calculation. For a stable flight of length $\ell$ with
$s(x)=\sqrt{v^2-2\sqrt3 I x}$ and final speed $w>0$,

$$
\mathcal T=\int_0^\ell\frac{dx}{s(x)}
=\frac{2\ell}{v+w},
$$

$$
\mathcal M=\int_0^\ell\frac{x\,dx}{s(x)}
=\frac{2\ell^2(2v+w)}{3(v+w)^2},
\qquad
\det\frac{\partial(\mathcal T,\mathcal M)}{\partial(v,w)}
=\frac{4\ell^3}{3(v+w)^4}>0.
\tag{31}
$$

The leading child phase and the transverse phase after subtracting a resonant multiple of the child phase involve independent combinations of $\mathcal T$ and $\mathcal M$. Thus the leading flight has two independent scalar phase controls. This rank calculation is exact for the displayed reduced flight, not a proved uniform approximation of the exact return map.

It also does not solve full-state matching: fixing the target speed and action fixes the leading flight profile and uses those scalar freedoms. A phase-surjectivity statement by itself would not establish a four-dimensional covering relation.

## Unresolved statement

The proven conclusions now cover:

* Every hypothetical nonzero bounded-child escape must obey the terminal tail law (4), the spatial work condition (6), and must avoid the arbitrary-state capture region (11).
* For every sufficiently high symmetric-child gap, actual states at the remaining scale admit any prescribed fixed action contraction allowed by (28), with vanishing relative speed loss and with the original child phase retained.

The second conclusion prevents a universal exclusion based solely on saying that arbitrarily narrow gaps cannot attenuate sufficiently small actions. It does not prove that these finite transitions concatenate.

The missing construction must retain speed, action, transverse phase, and child phase simultaneously, with errors controlled through infinitely many passages. Conversely, a universal nonexistence theorem must rule out that complete matching mechanism, rather than only the already excluded pulse family or the coasting region.

No infinite logarithmic escape has been constructed here. No general bounded-child nonescape theorem has been proved. The unrestricted child has the additional terminal-dynamics issue recorded in Batch 055. None of the classical results in this note resolves the higher-rank quantum BFSS spectral question.
