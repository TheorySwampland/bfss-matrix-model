# Exact noisy spin representation of balance-penalized heat

The genuine balance-penalized fermion evolution is an average of Gaussian Clifford evolutions with one real auxiliary noise. The scalar phase from the $2U$ part of $B=\Phi+2U$ is essential. Each noise realization has a well-defined spin lift and one-particle evolution, but the averaged evolution is generally not Gaussian. Its trace is not obtained by taking a principal square root of an averaged determinant.

A positive common-noise second moment loses the scalar balance offset exactly. Partially correlated replicas retain a fraction of the penalty, at the price of an interacting two-replica generator. A separate affine minorant gives a useful genuine quadratic-fermion comparison without averaging an absolute value. Its frozen free-energy gain is quantitatively positive away from thermal balance. The unclipped field used here has no completed moving-heat estimate; the companion clipped construction supplies a matrix-heat entropy bound, whose remaining scalar reference can still dominate that gain.

This is a batch-82 derivation, pending independent review. The own-unit entry was reread in full. The accepted inputs are the native bounded-domain heat framework in [the moving fermion calculation](core-moving-fermion-heat.md), the full Clifford convention in [the thermal path calculation](core-thermal-path-entropy.md), and the original operator in [the balance-penalized heat note](core-balance-penalized-heat.md). The accompanying [noise-memory limitation](core-joint-noise-memory-limit.md) estimates the loss after taking noise absolute values. No other unit, forum, or `AGENTS2.md` was accessed.

## Fixed actual bosonic path

Let $y_s$, $0\le s\le\beta$, be a continuous path inside a bounded native domain. Keep its actual fields

$$
\Phi_s=\Phi(y_s),\qquad U_s=U(y_s),\qquad
B_s=\Phi_s+2U_sI.
\tag{1}
$$

The fields are bounded Hermitian matrices on the complete Fock module $\mathcal F$, of dimension $D_F=2^{8d}$. The exact ordered fermion factor of the penalized heat solves

$$
\frac{d}{ds}T_{\kappa,s}
=-(2\Phi_s+\kappa B_s^2)T_{\kappa,s},
\qquad T_{\kappa,0}=I.
\tag{2}
$$

The scalar factor $\exp[-2\int_0^\beta U_s\,ds]$ is kept separately. No commuting assumption is made between fields at different times.

For one frozen time slice of length $\Delta s$, scalar Gaussian integration and spectral calculus give

$$
e^{-\kappa\Delta s B_s^2}
=\mathbb E_\xi e^{i\sqrt{2\kappa\Delta s}\,\xi B_s},
\qquad \xi\sim N(0,1).
\tag{3}
$$

At the same point $\Phi_s$ commutes with $B_s$, so the full slice factors as $e^{-2\Delta s\Phi_s}$ times (3). Independent noises on successive slices yield exactly the corresponding ordered product after expectation. The next continuous formulation fixes its limiting convention.

## Itô equation and scalar phase

Let $W_s$ be a real Brownian motion independent of the bosonic path. Define the matrix process $A_s$ by the Itô equation

$$
\boxed{\quad
dA_s=-(2\Phi_s+\kappa B_s^2)A_s\,ds
+i\sqrt{2\kappa}\,B_sA_s\,dW_s,
\qquad A_0=I.
\quad}
\tag{4}
$$

The coefficients are bounded and the equation is linear on a finite-dimensional matrix space. Its expectation satisfies (2), hence

$$
\boxed{\qquad T_{\kappa,\beta}=\mathbb E_W A_\beta.\qquad}
\tag{5}
$$

Equivalently, the stochastic product limit from (3) is written in Stratonovich form as

$$
dA_s=-2\Phi_sA_s\,ds
+i\sqrt{2\kappa}\,B_sA_s\circ dW_s.
\tag{6}
$$

The Itô correction is $-\kappa B_s^2A_s\,ds$. For the actual bosonic Brownian bridge, the auxiliary $W$ is independent, so the quadratic covariation of $\Phi(y_s)$ or $U(y_s)$ with $W$ is zero. Conditional on a fixed continuous bosonic path, (4) is the unambiguous definition; piecewise-constant coefficient approximation gives the same stochastic product and (6). No time derivative of a Brownian bosonic path is used.

There is a deterministic norm bound, uniform over the noise. For every fixed $u\in\mathcal F$, Itô's rule cancels the noise contribution to $d\|A_su\|^2$, leaving

$$
d\|A_su\|^2=-4\langle A_su,\Phi_sA_su\rangle\,ds,
\qquad
\|A_s\|\le\exp\left[2\int_0^s\|\Phi_r\|\,dr\right].
\tag{7}
$$

This proves the integrability needed in (5) and in the subsequent conditional expectations.

Separate the scalar part of the noise exactly:

$$
z_s=\exp\left[i\,2\sqrt{2\kappa}\int_0^sU_r\,dW_r\right],
\qquad A_s=z_sV_s,
\qquad |z_s|=1.
\tag{8}
$$

The remaining Gaussian Clifford process obeys

$$
\begin{aligned}
dV_s&=-2\Phi_sV_s\,ds
+i\sqrt{2\kappa}\,\Phi_sV_s\circ dW_s,\\
dV_s&=-(2\Phi_s+\kappa\Phi_s^2)V_s\,ds
+i\sqrt{2\kappa}\,\Phi_sV_s\,dW_s.
\end{aligned}
\tag{9}
$$

For clarity, $z_s$ has Itô drift $-4\kappa U_s^2z_s$, and the cross variation of its noise with that of $V_s$ is $-4\kappa U_s\Phi_sA_s\,ds$. These two terms together with $-\kappa\Phi_s^2$ reconstruct $-\kappa(\Phi_s+2U_s)^2$. Removing $z_s$ before noise expectation would remove this balance mechanism.

## One-particle evolution and trace branch

Use $m=16d$ Majorana generators $c_a$ with $\{c_a,c_b\}=2\delta_{ab}$ and the accepted quadratic convention

$$
\mathcal Q(J)=\frac14\sum_{a,b}c_aJ_{ab}c_b,
\qquad \Phi_s=\mathcal Q(J_s),
\qquad J_s^* =J_s,\quad J_s^T=-J_s.
\tag{10}
$$

Thus $J_s$ is purely imaginary and Hermitian. The CAR give $[\mathcal Q(J),c_a]=-J_{ab}c_b$. Define $R_s$ by $V_sc_aV_s^{-1}=(R_s)_{ab}c_b$. With the column-Majorana convention, conjugation matrices compose in reverse order. The resulting equation is therefore right multiplication:

$$
\boxed{\begin{aligned}
dR_s&=R_s\left(2J_s\,ds-i\sqrt{2\kappa}\,J_s\circ dW_s\right),
\qquad R_0=I,\\
dR_s&=R_s(2J_s-\kappa J_s^2)\,ds
-i\sqrt{2\kappa}\,R_sJ_s\,dW_s.
\end{aligned}}
\tag{11}
$$

In terms of the earlier thermal generator $G_s=2\beta J_s$, the noise coefficient is $-i\sqrt{\kappa/2}\,R_sG_s/\beta$. The sign and the right-multiplication order in (11) are fixed by the CAR calculation, not chosen independently.

The Stratonovich equation preserves

$$
R_s^TR_s=I,\qquad \det R_s=1.
\tag{12}
$$

The process $V_s$ is the spin lift starting at the identity. The full-Fock trace satisfies the character identity

$$
\boxed{\qquad
\left(\operatorname{Tr}_{\mathcal F}V_s\right)^2
=\det(I+R_s).
\qquad}
\tag{13}
$$

For an exponential of one quadratic generator this follows by its two-mode decomposition. Both sides are holomorphic class functions on the complex spin group, so the identity extends to products and their stochastic limit. The sign of $\operatorname{Tr}V_s$ is fixed by the actual spin lift and its initial value $D_F$. In particular, (13) is not a prescription to take the principal square root at each time. The determinant alone does not distinguish the two spin lifts; zeros also preclude choosing a global logarithmic branch without the lift.

The exact trace representation is

$$
\operatorname{Tr}_{\mathcal F}T_{\kappa,\beta}
=\mathbb E_W\left[
z_\beta\operatorname{Tr}_{\mathcal F}V_\beta\right].
\tag{14}
$$

Neither the scalar phase nor the lift sign may be discarded inside this expectation. By contrast, the positive polar trace has the branch-free formula

$$
\|A_s\|_{\rm HS}^2=\|V_s\|_{\rm HS}^2
=\det(I+R_s^*R_s)^{1/2},
\tag{15}
$$

where the square root is positive. Indeed $V_sV_s^*$ has one-particle action $R_s^*R_s$, is positive, and has no extra scalar spin factor. Its determinant on the full Fock space is one, since the Stratonovich quadratic generators in (9) have zero Fock trace. The accepted positive-polar character calculation then proves (15).

## Genuine heat kernel

Let $p_\beta^h(x,z)$ be the free scalar heat kernel for $-h^2\Delta$. With the original killed-domain event retained, the full native kernel has the representation

$$
\boxed{\quad
K_{\kappa,D}(x,z;\beta)
=p_\beta^h(x,z)\,
\mathbb E^{x,z}_{\rm bridge}\left[
\mathbf1_{\{y_s\in D\}}
e^{-2\int_0^\beta U(y_s)\,ds}
\mathbb E_W A_\beta[y,W]
\right].
\quad}
\tag{16}
$$

This follows either from bounded-potential matrix Feynman–Kac or from the ordered scalar-kinetic product with the exact slice identity (3). The bound (7) justifies exchanging the two expectations. Formula (16) preserves the actual bosonic path and its nonlinear potential. It does not replace its fermion factor by a function of instantaneous eigenvalues or a positive determinant.

## Positive replica and the offset loss

The most direct positive noise second moment is

$$
\rho_s^{\rm noise}=\mathbb E_W(A_sA_s^*),\qquad
\rho_0^{\rm noise}=I.
\tag{17}
$$

Itô multiplication gives the exact deterministic equation

$$
\boxed{\quad
\frac{d}{ds}\rho_s^{\rm noise}
=-2\{\Phi_s,\rho_s^{\rm noise}\}
-\kappa[B_s,[B_s,\rho_s^{\rm noise}]]
=-2\{\Phi_s,\rho_s^{\rm noise}\}
-\kappa[\Phi_s,[\Phi_s,\rho_s^{\rm noise}]].
\quad}
\tag{18}
$$

The scalar $2U_s$ disappears exactly from this auxiliary second moment. It is not the actual source covariance. Jensen gives the valid bound $\|T_{\kappa,\beta}\|_{\rm HS}^2\le\operatorname{Tr}\rho_\beta^{\rm noise}$, but it has lost the scalar balance offset. For a constant path all fields commute, and (18) reduces to $\rho_s^{\rm noise}=e^{-4s\Phi}$. Its trace is independent of $\kappa$, although the true $T_{\kappa,s}=e^{-s(2\Phi+\kappa B^2)}$ retains the full penalty.

There is a positive interpolation which keeps a residual penalty. Let two real noises have correlation parameter $0\le r\le1$ and define

$$
M_{r,s}=\mathbb E[A_s(W_1)\otimes\overline{A_s(W_2)}],
\qquad
Q_r(s)=\langle\Omega,M_{r,s}\Omega\rangle,
\qquad
\Omega=\sum_{a=1}^{D_F}e_a\otimes\overline e_a.
\tag{19}
$$

For a matrix $C$, let $C_L=C\otimes I$ and $C_R=I\otimes\overline C$. Direct Itô multiplication proves

$$
\boxed{\begin{aligned}
\frac{d}{ds}M_{r,s}
={}&-\left[2(\Phi_{s,L}+\Phi_{s,R})+
\kappa\mathcal B_{r,s}\right]M_{r,s},\qquad M_{r,0}=I,\\
\mathcal B_{r,s}
={}&B_{s,L}^2+B_{s,R}^2-2rB_{s,L}B_{s,R}\\
={}&(1-r)(B_{s,L}^2+B_{s,R}^2)
+r(\Phi_{s,L}-\Phi_{s,R})^2\ge0.
\end{aligned}}
\tag{20}
$$

The two replica copies commute at the same time. The last inequality is an ordinary Hermitian-matrix inequality. The residual term with coefficient $1-r$ still contains the actual scalar offset.

Write $W_i=\sqrt r\,W_0+\sqrt{1-r}\,W_i'$ with independent Brownian motions. Conditional independence gives

$$
Q_r(s)=\mathbb E_{W_0}
\left\|\mathbb E_{W'}A_s(\sqrt r\,W_0+\sqrt{1-r}\,W')\right\|_{\rm HS}^2,
\qquad
\boxed{0\le Q_0(s)\le Q_r(s)\le Q_1(s).}
\tag{21}
$$

The two inequalities are Jensen applied before and after conditioning. At the endpoints $Q_0=\|T_{\kappa,s}\|_{\rm HS}^2$ and $Q_1=\operatorname{Tr}\rho_s^{\rm noise}$. For a constant path, (20) evaluates exactly to

$$
Q_r(\beta)=\operatorname{Tr}_{\mathcal F}
e^{-4\beta\Phi-2\kappa(1-r)\beta B^2}.
\tag{22}
$$

Thus taking $r<1$ can preserve a real penalty in a positive upper bound. It does not restore free Gaussian solvability: the generator (20) contains quartic Clifford terms, and $Q_r$ is a matrix element in the doubled space, not its unrestricted trace. The simpler consequence $|\operatorname{Tr}T_{\kappa,\beta}|\le\sqrt{D_FQ_r(\beta)}$ also carries an explicit extensive $D_F^{1/2}$ cost. The replica formula is an exact retained-penalty interface, not a completed heat estimate.

## A genuine quadratic comparison

There is a different constructive bound which stays quadratic in fermions. Let $v(y)$ be any bounded real scalar function. Pointwise spectral calculus gives

$$
\kappa B^2-vB+\frac{v^2}{4\kappa}I
=\kappa\left(B-\frac v{2\kappa}I\right)^2\ge0,
\qquad \kappa>0.
\tag{23}
$$

On the unchanged native Dirichlet form domain this implies

$$
\boxed{\begin{aligned}
\mathscr H_\kappa&\ge\mathscr H_v^{\rm aff},\\
\mathscr H_v^{\rm aff}
&=-h^2\Delta_D+2(1+v)U
+(2+v)\Phi-\frac{v^2}{4\kappa}.
\end{aligned}}
\tag{24}
$$

No derivative of $v$ occurs because it is only a bounded potential field. On a bounded domain the comparator is semibounded and has trace-class heat. Eigenvalue monotonicity therefore gives

$$
\boxed{\qquad
\operatorname{Tr}e^{-\beta\mathscr H_\kappa}
\le\operatorname{Tr}e^{-\beta\mathscr H_v^{\rm aff}}.
\qquad}
\tag{25}
$$

Equation (25) is a trace comparison; exponential operator order or pointwise matrix-kernel order is not asserted. A gauge-invariant choice of $v$ preserves the physical restriction when that restriction is used. The full ambient comparison remains available for a physical input embedded in the ambient space.

The right side has a genuine moving quadratic fermion generator $(2+v(y_s))\Phi(y_s)$ and the scalar path weight from $2(1+v)U-v^2/(4\kappa)$. Its Gaussian spin transport and thermal-memory identities are therefore legitimate. They concern this modified field. The old linear relation between the one-particle generator and the coordinates, and any path-separation estimate using that relation, must be re-established before being applied to $(2+v(y))\Phi(y)$.

## Quantified frozen gain of the affine field

The scalar field $v$ can be chosen explicitly using the actual thermal mean. At a fixed center define, for real $v$,

$$
f_y(v)=2vU(y)-\frac{v^2}{4\kappa}
-\frac1\beta\log
\frac{\operatorname{tr}_{\mathcal F}e^{-\beta(2+v)\Phi(y)}}
{\operatorname{tr}_{\mathcal F}e^{-2\beta\Phi(y)}}.
\tag{26}
$$

At $\beta=\tau d$, its derivatives are

$$
f_y(0)=0,\qquad
f_y'(0)=2U+\langle\Phi\rangle_{2\beta}=m_\tau(y),
\qquad
f_y''(v)=-\frac1{2\kappa}
-\beta\operatorname{Var}_{\beta(2+v)}(\Phi).
\tag{27}
$$

Every real tilt still has independent binary occupations, including when $2+v$ is negative. The complete second-frequency moment gives

$$
\operatorname{Var}_{\beta(2+v)}(\Phi)
\le\frac1{4d^2}\sum_j\lambda_j^2
\le\frac{4x_+^2}{d},\qquad
f_y''(v)\ge-C_{\tau,\kappa},\quad
C_{\tau,\kappa}:=\frac1{2\kappa}+4\tau x_+^2.
\tag{28}
$$

Integrating the Hessian bound and choosing the bounded scalar field

$$
v(y)=\frac{m_\tau(y)}{C_{\tau,\kappa}}
\tag{29}
$$

therefore proves the exact frozen gain

$$
\boxed{\quad
f_y(v(y))\ge\frac{m_\tau(y)^2}{2C_{\tau,\kappa}},
\qquad
|m_\tau(y)|\ge a\quad\Longrightarrow\quad
e^{-\beta f_y(v(y))}
\le\exp\left[-d\frac{\tau a^2}{2C_{\tau,\kappa}}\right].
\quad}
\tag{30}
$$

This uses the exact finite-Fock trace once, with no quadratic-penalty Gaussian approximation. On the capped domain $m_\tau$ is bounded and uniformly Lipschitz by [the two-temperature cover](core-balance-temperature-cover.md), so (29) is a legitimate bounded scalar potential. Combining that cover with (30) gives a positive fixed-Fock rate on each of its two buffered native domains, now through a genuine quadratic moving-field comparator rather than the interacting penalty trace.

For the optional scalar heat upper bound, let $L_0(\beta)=H_B-\beta^{-1}\log\operatorname{tr}_{\mathcal F}e^{-2\beta\Phi(y)}$. Applying the moving-fermion trace inequality to the comparator gives

$$
\operatorname{Tr}e^{-\beta\mathscr H_\kappa}
\le\operatorname{Tr}e^{-\beta\mathscr H_v^{\rm aff}}
\le\operatorname{Tr}_B e^{-\beta[L_0(\beta)+f_y(v(y))]}.
\tag{31}
$$

The middle term retains the full matrix kinetics and is the potentially stronger object. The last scalarization can suffer the previously proved negative-well loss. Neither (30) nor (31) proves that its total trace is small.

Even for a constant $v$, the coefficients in (24) do not preserve the original supersymmetric oscillator ratio:

$$
\left(\frac{2+v}{2}\right)^2-(1+v)=\frac{v^2}{4}.
\tag{32}
$$

Thus the comparator is not asserted nonnegative and has no automatic supersymmetric gap. Its complete scalar weight, modified moving fermion field, native kinetic energy and boundary must all remain in a subsequent heat argument.

The [linear-dual analysis](core-linear-dual-instability.md) addresses stability. The [clipped dual construction](core-joint-clipped-dual-heat.md) uses $v=\tfrac12\tanh(2m_\tau/C_{\tau,\kappa})$ and bounds the genuine quadratic matrix heat by a scalar reference with an entropy loss. The remaining scalar growth still has to be controlled. The unclipped choice (29) is used here only for its proved bounded-domain trace comparison and frozen gain.

## Remaining scope

The auxiliary-noise representation is exact for the actual bounded-path fields and retains the scalar phase, spin-lift branch and original killed bosonic path. Common-noise positivity removes the balance offset; partially correlated replicas retain it but introduce a genuine interacting doubled generator. The separate affine comparison gives a quadratic-fermion reference with a quantified frozen gain and an unchanged native kinetic operator.

No determinant or positive-noise norm bound has been substituted for the full penalized heat. The companion clipped matrix-heat estimate, or a future residual-replica or noise-cancellation estimate, still has to beat the complete scalar growth and the costs of the actual source and its covariance. The increasing-rank finite-mass point-spectrum question remains unresolved.
