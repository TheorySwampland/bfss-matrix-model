# Exact Gibbs operator innovation and a Gaussian prefix floor

**Batch 85 update.** The [integrated Gibbs drift identity](core-thermal-gibbs-drift-entropy.md) charges the drift cost of every finite-entropy path tilt. Combined with graph observability, it proves an [actual weighted multiplicative heat bound](core-thermal-gibbs-observability.md) with a positive extensive time rate, retaining killing and endpoint integration without an exceptional-path remainder. The explicit rate remains too small to overcome the scalar well. This integrated result does not identify the local future-kernel gradient with the bare force in the innovation formula below.

## Result

The conditional mean in the [actual Gibbs midpoint identity](core-thermal-gibbs-midpoint.md) has an exact full-Fock martingale. Its quadratic variation is a weighted Dirichlet integral of the actual future matrix kernel. This identifies the spatial derivatives that must transmit path noise into cancellation of the conditional operator mean, without dropping the scalar Gibbs weight, killing, endpoints or Fock phase.

There is also a quantitative actual-path input. Every positive prefix density is exactly Gaussian, even under the scalar Gibbs conditioning. The complete force variance in that density is at least $64$ in the original potential normalization, or $64d^2$ for the native generator. The constant is sharp over Gaussian states and retains all soft modes. Under the actual native Gibbs diffusion it yields centered force-noise power at least $128d$ per unit time.

The theorem does not yet transfer this force floor to a lower bound on the future-kernel Dirichlet integral, or to an exponentially small conditional mean. The [replica curvature calculation](core-thermal-gibbs-curvature.md) proves why a uniform conditional innovation bound cannot be inferred from bulk curvature alone. The [graph calculation](core-thermal-gibbs-graph.md) supplies a complementary actual noise floor and a sharp limitation of absolute pair-overlap comparisons. These are batch-84 forward results, pending independent review.

## Exact killed Gibbs martingale

Fix $\beta=td>0$, $d=N^2-1$, $h=d^{-1}$, and an actual bounded Dirichlet domain. Freeze the thermal parameter $\beta$. Put

$$
\begin{aligned}
V(y)&=2\Phi(y),\qquad
F_\beta(y)=\log\operatorname{Tr}_{\mathcal F}e^{-\beta V(y)},\\
V_{{\rm sc},\beta}(y)&=2U(y)-F_\beta(y)/\beta,\\
W_\beta(y)&=V(y)+F_\beta(y)I/\beta\ge0,\\
\mathscr L_\beta&=-h^2\Delta_D+V_{{\rm sc},\beta},\qquad
\mathscr H_D=\mathscr L_\beta\otimes I+W_\beta.
\end{aligned}
\tag{1}
$$

Let $S=\beta/2$. Denote the scalar and matrix kernels at duration $r$ by $k_r(y,x)$ and $K_r(y,x)$ respectively. For endpoints $x,z$ with $k_S(z,x)>0$, use the actual killed scalar Gibbs bridge $\Pi_{x,z}$ of duration $S$. Its interior diffusion is

$$
dY_u=2h^2\nabla_y\log k_{S-u}(z,Y_u)\,du
+\sqrt2\,h\,dB_u,
\qquad 0<u<S.
\tag{2}
$$

The kernel includes the original scalar potential and the domain. Equation (2) is localized away from the boundary and terminal time when applying Itô's formula; the resulting martingale will be bounded and admits the required limits.

Define the scalar-normalized prefix and the future conditional mean by

$$
\begin{aligned}
A_u'&=-W_\beta(Y_u)A_u,\qquad A_0=I,\\
B_u(y)&=\frac{K_{S-u}(z,y)}{k_{S-u}(z,y)},\\
N_u&=B_u(Y_u)A_u.
\end{aligned}
\tag{3}
$$

The future propagator multiplies the prefix on the left. The actual bridge Markov property therefore gives

$$
\boxed{
N_u=\mathbb E_{\Pi_{x,z}}[A_S\mid\mathcal F_u],
\qquad
N_0=\frac{K_S(z,x)}{k_S(z,x)}=:M_{x,z},
\qquad N_S=A_S.
}
\tag{4}
$$

At the half time, the exact changing-Schatten identity gives $\|A_S\|_{\rm HS}=e^{-\mathcal E_{\beta,1/2}}\le1$. Consequently $\|N_u\|_{\rm HS}\le1$ almost surely. This bound concerns the conditional operator itself and does not replace its Fock phase by an absolute trace.

The kernel equation in its starting coordinate is right-multiplicative in the matrix potential:

$$
\partial_r\!\left(\frac{K_r(z,y)}{k_r(z,y)}\right)
=h^2\Delta_y\!\left(\frac{K_r}{k_r}\right)
+2h^2\nabla_y\log k_r\cdot\nabla_y\!\left(\frac{K_r}{k_r}\right)
-\left(\frac{K_r}{k_r}\right)W_\beta(y).
\tag{5}
$$

Combining (2), (3), and (5), the finite-variation terms cancel exactly:

$$
\boxed{
dN_u=\sqrt2\,h\sum_j
(\partial_jB_u)(Y_u)A_u\,dB_u^j.
}
\tag{6}
$$

This is a noncommuting operator martingale. Its diffusion is not inferred from a free bridge or an independent fermion state.

## Exact Dirichlet innovation identity

Hilbert-space Itô isometry applied to (6) yields

$$
\boxed{
\begin{aligned}
\|M_{x,z}\|_{\rm HS}^2
={}&\mathbb E_{\Pi_{x,z}}e^{-2\mathcal E_{\beta,1/2}}\\
&-2h^2\mathbb E_{\Pi_{x,z}}\int_0^S
\sum_j\|(\partial_jB_u)(Y_u)A_u\|_{\rm HS}^2\,du.
\end{aligned}
}
\tag{7}
$$

To justify the formula at the singular bridge endpoint or an irregular boundary, first stop inside a compact subdomain and before $S$. The stopped Itô identity holds with smooth interior kernels. The bounded martingale (4) converges in $L^2$, so its quadratic variation converges in expectation to the displayed nonnegative integral. This establishes (7) without a separate bound on the Gibbs bridge drift.

Let

$$
\nu_\beta(dx\,dz)=
\frac{k_S(z,x)^2}{Z_{\rm sc}(\beta)}\,dx\,dz,
\qquad
Z_{\rm sc}(\beta)=\operatorname{Tr}e^{-\beta\mathscr L_\beta}.
\tag{8}
$$

This is the exact midpoint endpoint probability. The matrix semigroup property and (7) give the complete weighted identity

$$
\boxed{
\begin{aligned}
1-\frac{Z_{\mathscr H}(\beta)}{Z_{\rm sc}(\beta)}
={}&
\mathbb E_{\nu_\beta,\Pi}
\left(1-e^{-2\mathcal E_{\beta,1/2}}\right)\\
&+
2h^2\mathbb E_{\nu_\beta,\Pi}\int_0^S
\sum_j\|(\partial_jB_u)(Y_u)A_u\|_{\rm HS}^2\,du.
\end{aligned}
}
\tag{9}
$$

Thus the conditional pair variance in the midpoint theorem is exactly an actual Gibbs Dirichlet integral. The future kernel, the prefix, and the scalar bridge all belong to the same physical path representation.

The second term in (9) can be written using the positive prefix density

$$
\rho_u^{\rm pre}=
\frac{A_uA_u^*}{\|A_u\|_{\rm HS}^2}:
\qquad
\sum_j\|(\partial_jB_u)A_u\|_{\rm HS}^2
=\|A_u\|_{\rm HS}^2
\sum_j\operatorname{Tr}\!\left[
\rho_u^{\rm pre}(\partial_jB_u)^*(\partial_jB_u)\right].
\tag{10}
$$

This density is exactly Gaussian: the scalar factor in $A_u$ cancels, and the positive product of the actual quadratic-Majorana prefix with its adjoint is Gaussian. It is distinct from the density of the conditional mean, which need not be Gaussian.

## A sharp force-variance floor on every prefix

Write $m=16d$ and let $Q(a)$ be the complete quadratic-Majorana observable with one-particle generator $a$, in the convention $\operatorname{Tr}_{\mathcal F}e^{-Q(a)} =\det(2\cosh(a/2))^{1/2}$. The native linear generator and its Cartesian directions are

$$
a_y=2d\delta A_y,\qquad
a_j=2\sqrt{d/N}\,B_j,\qquad
B_{ia}=\gamma_i\otimes\operatorname{ad}_{t_a},
\qquad
Q(a_y)=dV(y).
\tag{11}
$$

A fixed simultaneous sign convention does not change the variances below. The actual Casimir identities are

$$
\sum_j a_j^2=72dI_m,\qquad
\sum_j\|[a_j,J]\|_{\rm HS}^2
\ge64d\|J\|_{\rm HS}^2
\quad(J\in i\mathfrak{so}(m)).
\tag{12}
$$

The second line is the [sharp force Casimir](core-sharp-force-casimir.md), scaled from its $16N$ constant.

For any complete Gaussian density with physical polarization $J$, including pure limits, one has $J^*=J$, $J^T=-J$, $\|J\|\le1$, and $\operatorname{Tr}J=0$. Wick contraction gives the exact quadratic variance

$$
\operatorname{Var}_{\rho_J}Q(a)
=\frac18\left[
\operatorname{Tr}a^2-\operatorname{Tr}(aJaJ)
\right].
\tag{13}
$$

For clarity, this formula follows by expanding $Q(a)^2$ in Majorana coordinates, using the three pairings of the four-point function, and subtracting the square of the quadratic mean. The disconnected pairing cancels the mean square; the two remaining pairings give the two traces in (13). The normalization agrees with a single mode: for eigenvalues $\pm\lambda$ and polarization $\pm j$, the variance is $\lambda^2(1-j^2)/4$.

Summing (13), using $\sum_j a_j^2=72dI$ and expanding the commutator square, gives the exact decomposition

$$
\boxed{
\sum_j\operatorname{Var}_{\rho_J}Q(a_j)
=9d\left(m-\operatorname{Tr}J^2\right)
+\frac1{16}\sum_j\|[a_j,J]\|_{\rm HS}^2.
}
\tag{14}
$$

The soft part is the first term; the hard rotated part is the second. Neither can be discarded when finding a uniform lower bound. Equations (12) and (14) imply

$$
\boxed{
\sum_j\operatorname{Var}_{\rho_J}Q(a_j)
\ge9dm-5d\operatorname{Tr}J^2
\ge4dm=64d^2.
}
\tag{15}
$$

This constant is sharp over the complete Gaussian class. Take the pure polarization $J=i\gamma_1\gamma_2\otimes I_d$, for which $J^2=I$ and the sharp Casimir equality holds. Mixed Gaussian polarizations approaching this one attain the same infimum. This sharpness example is not a claim that the actual Gibbs prefixes concentrate at that polarization.

Since $\partial_jV=Q(a_j)/d$ and the added scalar in $W_\beta$ does not change variance, every actual prefix, with every actual scalar Gibbs weight, satisfies

$$
\boxed{
\sum_j\operatorname{Var}_{\rho_u^{\rm pre}}\partial_jV
=\sum_j\operatorname{Var}_{\rho_u^{\rm pre}}\partial_jW_\beta
\ge64.
}
\tag{16}
$$

There is no color cap, annulus, fermion gap or low-temperature Hessian factor in (16). In particular, the uncentered force action obeys $\sum_j\|(\partial_jW_\beta)A_u\|_{\rm HS}^2\ge64\|A_u\|_{\rm HS}^2$; its additional mean-square terms are nonnegative.

In native time, the Gibbs bridge has diffusion coefficient $2/d$. Center the operator noise of the native force $dV$ by its instantaneous prefix mean. Its quadratic-variation power in that density is therefore

$$
\boxed{
\frac2d\sum_j
\operatorname{Var}_{\rho_u^{\rm pre}}Q(a_j)
\ge128d.
}
\tag{17}
$$

The Gibbs and endpoint drifts do not change this local quadratic variation. They do affect how the future conditional mean responds to it.

## Caloric amplitude and actual conditional density

There is an equivalent local description in the final coordinate. For a fixed initial endpoint $x$, set

$$
M_r(y)=\frac{K_r(y,x)}{k_r(y,x)},\qquad
q_r(y)=\|M_r(y)\|_{\rm HS}^2,\qquad
\mathcal D_r=\partial_r-h^2\Delta
-2h^2\nabla\log k_r(y,x)\cdot\nabla.
\tag{18}
$$

The exact kernel equation now has left multiplication by $W_\beta$, and gives the globally nonsingular identity

$$
\boxed{
\mathcal D_r q_r
=-2h^2\sum_j\|\partial_jM_r\|_{\rm HS}^2
-2\operatorname{Tr}(M_r^*W_\beta M_r).
}
\tag{19}
$$

On the open set $q_r>0$, put $E_r=M_r/\sqrt{q_r}$ and $\rho_r^{\rm mean}=M_rM_r^*/q_r$. Differentiating the norm gives

$$
\boxed{
\mathcal D_r\sqrt{q_r}
=-\Gamma_r\sqrt{q_r},\qquad
\Gamma_r=
h^2\sum_j\|\partial_jE_r\|_{\rm HS}^2
+\operatorname{Tr}(\rho_r^{\rm mean}W_\beta)\ge0.
}
\tag{20}
$$

Equation (19) remains valid at zeros. Equation (20) is asserted on its stated nonzero set; no invertibility of every off-diagonal matrix kernel is assumed. The conditional kernel has the full number of Fock columns, so a low-column-rank hypothesis cannot be inserted automatically either.

Let $\rho_\beta(y)=e^{-\beta V(y)-F_\beta(y)}$ be the instantaneous full thermal state. The complete entropy identity for an arbitrary density gives

$$
\operatorname{Tr}(\rho_r^{\rm mean}W_\beta)
=\frac{
D(\rho_r^{\rm mean}\Vert\rho_\beta)
+S(\rho_r^{\rm mean})}{\beta}.
\tag{21}
$$

The normalized factor $E_r$ is a purification of $\rho_r^{\rm mean}$. Minimizing purification speed gives the Bures metric lower bound

$$
\boxed{
\Gamma_r\ge
h^2\sum_j g_{\rho_r^{\rm mean}}
(\partial_j\rho_r^{\rm mean},\partial_j\rho_r^{\rm mean})
+\frac{
D(\rho_r^{\rm mean}\Vert\rho_\beta)
+S(\rho_r^{\rm mean})}{\beta}.
}
\tag{22}
$$

This uses the actual conditional mean density. It does not assume that it is Gaussian or matches thermal moments. The [thermal moment calibration](core-thermal-moment-calibration.md) identifies the explicit second- and fourth-moment terms needed to compare an arbitrary such density with a thermal reference. The [nonthermal force-Fisher theorem](core-nonthermal-force-fisher.md) separately controls unitary force directions; transferring that bound to the spatial derivatives in (22) remains an additional step.

## What the new floor does and does not control

The force floor (16) is already under the actual scalar Gibbs measure, path by path. However the exact integrand in (7) contains $\partial_jB_u$, not the bare force $\partial_jW_\beta$. The future kernel contains the remaining killed bridge, its potential and its noncommuting operator average. Replacing its gradient by a bare force, or treating the prefix density as the conditional-mean density, would omit the central response problem.

The Gaussian prefix floor, the graph-velocity noise and the replica curvature comparison are mutually consistent. A local noise floor can coexist with arbitrarily small conditional finite-time innovation near the killed boundary. Moreover an additive lower bound in (9) gives only a bounded deficit from one; an extensive heat rate requires the remaining conditional mean to be exponentially small. Equations (19)–(22) display the corresponding relative amplitude production without discarding the operator phase, but no sufficient integrated bound on that production is proved here.

Even spatially constant $V$ illustrates the thermal debit: the scalar-normalized half propagator is $e^{-\beta V/2}/\sqrt{\operatorname{Tr}e^{-\beta V}}$, whose Hilbert–Schmidt norm equals one. Its amplitude falls from $\sqrt{D_F}$ at time zero to one at $S$, consuming the initial Fock entropy without providing extra midpoint suppression. Thus positivity of $\Gamma_r$ alone cannot be counted as an additional decay rate.

## Provenance

The own-unit ENTRY was reread in full. Accepted inputs are the actual Gibbs midpoint identity, matrix heat kernels, full-Fock Gaussian normalization, Bures purification inequality and sharp adjoint–Clifford force Casimir. The exact future-kernel martingale, weighted Dirichlet innovation identity, Gaussian prefix force-variance decomposition and sharp floor, and actual caloric-amplitude identities are derived here. No external premise, independent broad review, numerical certificate, other research unit, forum, partner material, AGENTS2.md, old-file edit, shared metadata edit or commit was used. The required increasing-rank weighted suppression and original spectral question remain unresolved.
