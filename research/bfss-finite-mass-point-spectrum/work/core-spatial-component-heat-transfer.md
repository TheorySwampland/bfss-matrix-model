# Actual spatial-component capture and conditional nonlinear heat

Forward notice (batch 82): [The chronological component heat](core-component-chronological-heat.md) and [complete Wick influence](core-component-wick-influence.md) retain the full Fock chronology and actual killed-domain indicator. The sharp current variance is $320/3$; on this captured source, the order-$t^2d$ determinant gain exceeds the order-$t^3d$ fluctuation debit at sufficiently small fixed time. The remaining mean-path Fock trace and eight-component heat integral are not controlled at the required rate, so no total heat-rate or spectral conclusion follows.

## Result

One whole spatial matrix component can be integrated in the moving-fermion scalar heat comparison without freezing the remaining tuple or weakening any quartic term. Conditional on the other eight matrix paths, all quartic couplings involving the chosen component are exactly quadratic. The full fermion free energy is even in that component, so its conditional expansion has no linear force. The resulting time-dependent Gaussian determinant is explicit, including every color kernel.

There is an actual source entry for this comparison. Ordinary uncertainty in the eight retained matrix components forces a fixed fraction of any bounded-radius small-form source into a domain whose eight-component projection stays away from zero. A single scalar cutoff performs this capture at an $O(h^2)$ form cost, smaller than the existing mass-order energy. Its full original-space Gram and covariance are retained. This is not a translation-window construction and has no small-ball Fisher or wave-overlap term.

The conditional determinant then gives a strictly extensive positive gain on the captured native domain. The complete bound also retains a thermal prefactor, the actual endpoint fiber weight, and an eight-component scalar heat with the entire original Fock free energy. These remaining terms are not proved small. The result is a new actual heat/source comparison, not a completed capacity estimate or a spectral exclusion.

This batch-81 derivation is pending independent review. The accepted inputs are the original full-Clifford norm bound, scalar native IMS, the [moving-fermion trace comparison](core-moving-fermion-heat.md), and ordinary uncertainty as used in [the packet-width calculation](core-pauli-packet-width.md). No frozen local-pressure estimate or previous certificate is rerun.

## Native source and eight-component capture

Use the original doubled native operator on an actual bounded open domain $D$,

$$
\mathscr H_D=-h^2\Delta+2U+2\Phi\ge0,
\qquad d=N^2-1,\quad h=d^{-1},\quad
m=hN^{-4/3},\quad |x|\le R.
\tag{1}
$$

All bosonic variables, the complete Fock module and the native boundary remain. Fix one spatial direction, say the ninth, and write

$$
x=(y,\xi),\qquad y=x_9\in\mathbb R^d,
\qquad \xi=(x_1,\ldots,x_8)\in\mathbb R^{8d}.
\tag{2}
$$

Suppose the actual source $X:\mathscr V\to\mathcal H_D$ satisfies

$$
\|X\|\le1,\qquad X^*X\ge aI,
\qquad q_D[Xf]\le e_N\|f\|^2,
\qquad e_N=O(m),\quad a>0.
\tag{3}
$$

For a native form vector $u$, integration by parts in the $8d$ retained coordinates gives

$$
\||\xi|u\|^2\,\|h\nabla_\xi u\|^2
\ge16\|u\|^4.
\tag{4}
$$

This follows first on supported compact cores from $2\operatorname{Re}\langle\xi u,h\nabla_\xi u\rangle=-8dh\|u\|^2=-8\|u\|^2$, and then by native form closure. No fermion state or rotation type is selected.

The complete Fock bound $\|\Phi(x)\|\le4\sqrt2|x|$, with $U\ge0$, gives

$$
\|h\nabla u\|^2
\le q_D[u]+8\sqrt2R\|u\|^2.
\tag{5}
$$

For $u=Xf$, equations (3)–(5) imply

$$
\||\xi|Xf\|^2
\ge\frac{16}{8\sqrt2R+e_N/a}\,\|Xf\|^2.
\tag{6}
$$

For all sufficiently large $N$, let the fixed number

$$
\gamma=\min\left\{\frac{R^2}{4},
\frac8{8\sqrt2R+1}\right\}>0,
\qquad e_N/a\le1.
\tag{7}
$$

Choose a real cosine/sine cutoff pair $\chi,\widetilde\chi$ depending only on $|\xi|/\sqrt\gamma$, with

$$
\chi^2+\widetilde\chi^2=1,
\qquad
\chi=0\text{ on }|\xi|^2\le\gamma/2,
\qquad
\chi=1\text{ on }|\xi|^2\ge\gamma,
\qquad
|\nabla\chi|^2+|\nabla\widetilde\chi|^2\le C/\gamma.
\tag{8}
$$

Pointwise $|\xi|^2\le\gamma+R^2\chi^2$. Since (6) is at least $2\gamma\|Xf\|^2$, the unchanged actual source followed by this scalar observation,

$$
Y=\chi X,
\qquad
D_\chi=D\cap\{|\xi|^2>\gamma/2\},
\tag{9}
$$

obeys

$$
\boxed{
Y^*Y\ge\frac{a\gamma}{R^2}I,
\qquad
q_{D_\chi}[Yf]
\le\left(e_N+\frac{Ch^2}{\gamma}\right)\|f\|^2.
}
\tag{10}
$$

The second estimate is the native scalar IMS identity, with the complementary energy nonnegative. The source belongs to the actual Dirichlet form on $D_\chi$ by the cutoff plateau and zero extension. Since $h^2/m=hN^{4/3}=O(N^{-2/3})$, its added energy is $o(m)$ at fixed $R$ and $\gamma$.

The scalar observation preserves the Gauss condition and acts on every Fock state. It does not restrict the original Spin(9) content; a fixed spatial coordinate is used only to construct an observation of the full source. If the source has other actual labels, the proof is applied before integrating them, with common constants, and its original-space operator inequalities remain valid. The full source covariance is literally changed by $C\mapsto\chi C\chi$, with every cross block retained.

Write

$$
D_8=\{\xi:\text{there exists }y\text{ with }(y,\xi)\in D_\chi\},
\qquad
D_\xi=\{y:(y,\xi)\in D_\chi\}.
\tag{11}
$$

The actual projected domain satisfies $|\xi|^2>\gamma/2$. If the original source domain has $\tau(x)\le M_0/\sqrt N$, then $\tau(\xi)\le M_0/\sqrt N$ throughout $D_8$, since omitting $y^2$ decreases the positive sum of squares. These are genuine support properties of the captured domain, not an assumed distribution of physical configurations.

## Exact conditional quartic and even free energy

Keep $\beta=td$ and the full Fock free energy

$$
F_\beta(x)=8d\log2+\frac12\operatorname{Tr}\log\cosh(cA_x),
\qquad c=t\sqrt{d/N},
\qquad A_x=\sum_{i=1}^9\gamma_i\otimes\operatorname{ad}_{x_i}.
\tag{12}
$$

The Clifford identity

$$
-\gamma_9A_{(y,\xi)}\gamma_9=A_{(-y,\xi)}
\tag{13}
$$

and evenness of $\log\cosh$ imply $F_\beta(y,\xi)=F_\beta(-y,\xi)$. Thus the derivative in the entire color vector $y$ vanishes at $y=0$. The proved global Hessian bound for $F_\beta$ consequently gives

$$
\boxed{F_\beta(y,\xi)
\le F_\beta(0,\xi)+8t^2d|y|^2.}
\tag{14}
$$

The complete quartic potential splits exactly as

$$
\begin{gathered}
2U(y,\xi)=2U_8(\xi)+\langle y,B_\xi y\rangle,\\
B_\xi=\frac dN\sum_{j=1}^8\operatorname{ad}_{\xi_j}^2\ge0,
\qquad
\operatorname{Tr}_{\rm color}B_\xi=2d|\xi|^2,\\
0\le B_\xi\le4a_NM_0^2I
\quad\text{on }D_8,
\qquad a_N=d/N^2.
\end{gathered}
\tag{15}
$$

The traces are on the original real traceless-Hermitian color space, whose complexification has the same multiplicities. Every commutator among the eight remaining matrices stays in $U_8$. There is no stiffness parameter and no quartic remainder in (15).

Define the scalar eight-component potential

$$
V_{8,\beta}(\xi)=2U_8(\xi)-\beta^{-1}F_\beta(0,\xi).
\tag{16}
$$

The Fock space in $F_\beta(0,\xi)$ is still the original $2^{8d}$ dimensional module. Removing a bosonic integration variable has not removed any fermionic modes or replaced the remaining operator by a child kernel.

## Exact conditional Gaussian bridge

Use normalized path time $u\in[0,1]$. Let

$$
\begin{gathered}
\kappa=\sqrt{32t^3},\qquad 0<t<t_*=(\pi^2/32)^{1/3},\\
G_t=(-\partial_u^2-\kappa^2)^{-1}_{\rm Dir},
\qquad j_t=\frac{\sin\kappa}{\kappa}>0,\\
\mu_t(u)=\frac{\cos(\kappa(u-1/2))}{\cos(\kappa/2)},
\qquad a_t=\sqrt{8t}\tan(\kappa/2).
\end{gathered}
\tag{17}
$$

The scalar Green operator acts on $L^2(0,1)$ and is tensored with the full color identity below. Given any continuous retained path $\xi_u\in D_8$, let $\mathcal B$ be multiplication by $B_{\xi_u}$ on $L^2((0,1);\mathbb R^d)$ and define the positive trace-class operator

$$
K_t[\xi]=4t^2G_t^{1/2}\mathcal B G_t^{1/2},
\qquad
\mathcal L_t[\xi]
=\mathcal B^{1/2}
(I+4t^2\mathcal B^{1/2}G_t\mathcal B^{1/2})^{-1}
\mathcal B^{1/2}\ge0.
\tag{18}
$$

Every inverse in (18) exists without a lower bound on $B_{\xi_u}$. For the constant endpoint color vector $y$, put

$$
R_t[\xi;y]
=t\langle\mu_t y,\mathcal L_t[\xi]\mu_t y\rangle_{L^2(0,1)}\ge0.
\tag{19}
$$

Let $z_u$ be the centered $d$-component Brownian bridge with generator $h^2\Delta$ at physical time $\beta$, so its covariance in normalized time is $(2t/d)(-\partial_u^2)^{-1}_{\rm Dir}$. Then the exact conditional Gaussian integral is

$$
\boxed{
\begin{aligned}
&\mathbb E_z\exp\left[-td\int_0^1
\langle y+z_u,(B_{\xi_u}-8tI)(y+z_u)\rangle\,du\right]\\
&\qquad=j_t^{-d/2}\det(I+K_t[\xi])^{-1/2}
\exp\left[d a_t|y|^2-dR_t[\xi;y]\right].
\end{aligned}
}
\tag{20}
$$

To prove (20), first tilt the bridge by $\exp(8t^2d\int|y+z|^2)$. Its sine-mode covariance is positive exactly when $\kappa<\pi$. The scalar determinant product is $\prod_{k\ge1}(1-\kappa^2/(\pi^2k^2))=j_t$, its new covariance is $(2t/d)G_t$, and its mean path is $\mu_t(u)y$. Completing the endpoint quadratic action gives the factor $\exp(d a_t|y|^2)$. Integrating the remaining nonnegative quadratic multiplication $\mathcal B$ against this Gaussian gives the determinant and positive residual in (18)–(20). These steps follow first by finite sine-mode integration and then by Gaussian convergence; the negative tilt is uniformly integrable for $\kappa<\pi$, and the subsequent quadratic weight is at most one.

The formula is a positive finite bridge integral. It asserts no nonnegative whole-space Hamiltonian with the inverted thermal oscillator. All zero color frequencies and all time variation of the other eight matrices remain.

## Complete endpoint-weighted heat

Let $W\ge0$ be any bounded scalar endpoint weight on $D_\chi$. Write $\mathbb E_{\xi,\xi}^{\beta}$ for the $8d$-component Brownian bridge with endpoints $\xi$ and generator $h^2\Delta$, and let $\mathbf1_{D_8}[\xi_\cdot]$ be its actual killed-domain indicator. Equations (14)–(20), inserted in the moving-fermion comparison, give

$$
\boxed{
\begin{aligned}
\operatorname{Tr}\bigl(W e^{-\beta\mathscr H_{D_\chi}}\bigr)
\le{}&\left(\frac d{4\pi t}\right)^{9d/2}j_t^{-d/2}
\int_{D_8}d\xi\;\mathbb E_{\xi,\xi}^{\beta}
\Biggl[\mathbf1_{D_8}[\xi_\cdot]
 e^{-td\int_0^1V_{8,\beta}(\xi_u)\,du}\\
&\quad\times\det(I+K_t[\xi_\cdot])^{-1/2}
\int_{D_\xi}W(y,\xi)
 e^{d a_t|y|^2-dR_t[\xi_\cdot;y]}\,dy
\Biggr].
\end{aligned}
}
\tag{21}
$$

The endpoint fiber $D_\xi$, including its actual color and joint constraints, has not been enlarged. The only path-domain relaxation is explicit: after scalarization, the original joint killed-path indicator is bounded by the killed indicator of the projected eight-component path, while the ninth-component bridge is integrated over its full space. The integrand is positive at this stage, so this relaxation is a genuine upper bound. It is not Neumann bracketing or a change in the source domain.

The endpoint weight remains in its original fiber integral. If it arises from an established scalar density domination for the actual source, that domination may be used at its existing interface. No scalar weight is substituted for an unestimated coherent covariance. The unweighted case $W=1$ always supplies the complete native heat required by ordinary min–max on the captured source (10).

## Explicit positive determinant gain

On the actual color cap, define

$$
\ell_t=\frac{16a_Nt^2M_0^2}{\pi^2-32t^3},
\qquad
\vartheta(\ell)=\frac{\log(1+\ell)}\ell,
\quad\vartheta(0)=1,
\qquad
 g_t(u)=G_t(u,u)
=\frac{\sin(\kappa u)\sin(\kappa(1-u))}{\kappa\sin\kappa}.
\tag{22}
$$

The actual cap and the largest eigenvalue of $G_t$ imply $0\le K_t\le\ell_t I$. Its exact trace is

$$
\operatorname{Tr}K_t
=4t^2\int_0^1g_t(u)\operatorname{Tr}_{\rm color}B_{\xi_u}\,du
=8t^2d\int_0^1g_t(u)|\xi_u|^2\,du.
\tag{23}
$$

The scalar inequality $\log(1+s)\ge\vartheta(\ell_t)s$ for $0\le s\le\ell_t$, applied to every eigenvalue, proves

$$
\boxed{
\frac12\log\det(I+K_t)
\ge4t^2d\,\vartheta(\ell_t)
\int_0^1g_t(u)|\xi_u|^2\,du.
}
\tag{24}
$$

This gain is not inferred from a frozen oscillator. It is the determinant of the complete time-dependent conditional quadratic action.

Because the captured projected domain has $|\xi|^2>\gamma/2$, define

$$
\Gamma_t=4t^2\vartheta(\ell_t)\operatorname{Tr}G_t
=4t^2\vartheta(\ell_t)
\left(\frac1{2\kappa^2}-\frac{\cot\kappa}{2\kappa}\right)>0.
\tag{25}
$$

Then (24) gives the actual uniform factor $\det(I+K_t)^{-1/2}\le\exp(-d\Gamma_t\gamma/2)$ on every remaining killed path. The source premise needed for this factor was proved in (4)–(11); it is not an additional capture hypothesis.

The endpoint residual has a separate lower bound,

$$
\boxed{
R_t[\xi;y]\ge
\frac t{1+\ell_t}
\int_0^1\mu_t(u)^2\langle y,B_{\xi_u}y\rangle\,du.
}
\tag{26}
$$

Indeed the positive operator inside the inverse in (18) has norm at most $\ell_t$. This retains the actual mixed endpoint/remaining-path commutator energy and may be used instead of discarding the residual. No color gap is assumed.

For a simpler complete corollary, set

$$
\begin{gathered}
A_{t,W}(\xi)=
\left(\frac d{4\pi t}\right)^{d/2}
\int_{D_\xi}W(y,\xi)e^{d a_t|y|^2}\,dy,\\
S_{8,\beta}=-h^2\Delta_{D_8}+V_{8,\beta}.
\end{gathered}
\tag{27}
$$

Dropping only $R_t\ge0$ in (21) and using the uniform determinant gain proves

$$
\boxed{
\operatorname{Tr}\bigl(W e^{-td\mathscr H_{D_\chi}}\bigr)
\le j_t^{-d/2}e^{-d\Gamma_t\gamma/2}
\operatorname{Tr}_{L^2(D_8)}
\bigl(A_{t,W}e^{-td S_{8,\beta}}\bigr).
}
\tag{28}
$$

The scalar operator on the right is not asserted nonnegative. The genuine bounded domain makes its heat well-defined. Its potential still contains every quartic commutator among the eight matrices and the full original Fock free energy.

If the actual native source also contains ordinary auxiliary children or relative centers, condition on all of those paths together with the eight displayed bulk paths in (20)–(21). Their kinetic kernels, complete quartic potentials, full Fock free energies, endpoint variables and joint native restrictions remain in the outer integral. The capture proof still applies to this bulk when the auxiliary form is nonnegative: its bulk form is bounded above by the complete source form, so (5)–(10) retain their displayed constants. In that case the right side of (28) is the complete remaining scalar heat, including the auxiliary variables; it is not replaced by the eight-component trace alone. Exact parent-to-own scaling is required before using the displayed value of $h$.

## Size and limitation

At fixed cap and small $t$,

$$
\Gamma_t=\frac23t^2+O(t^4),
\qquad
-\frac12\log j_t=\frac83t^3+O(t^6),
\qquad
 a_t=8t^2+O(t^5).
\tag{29}
$$

Thus the gained conditional determinant has a strictly extensive $t^2$ contribution on the actually captured branch, while its standalone inverted-bridge normalization starts at order $t^3$. The endpoint fiber weight in (27) also has a genuine order-$t^2$ term. That term, the remaining scalar heat, and any ordinary auxiliary factors cannot be omitted when assessing the total rate. Formula (21) is stronger than (28) because it retains the negative mixed-commutator residual as well as the full time-dependent determinant.

This mechanism changes both earlier interfaces: capture uses one collective retained radius with a paid $o(m)$ native cost, and heat integrates an exact quartic component without a frozen spatial window. The complete original nonlinear interaction and Fock content have a traceable remaining representation. A negative total capacity bound has not been proved, and the original increasing-rank finite-mass point-spectrum question remains unresolved.

The exact entry was reread in full. No forum, partner material, other research unit or AGENTS2.md was used. A focused exploration of source-dependent window normalization and Neumann cells supplied no additional applicable bound and was not treated as a premise. The new source capture and conditional Gaussian calculation are analytic; no external theorem, numerical spectrum or old certificate rerun is required.
