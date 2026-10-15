# Recurrent torus outgoing collar

Date: 2026-10-16. Batch: 053. Status: a full-variable classical escape wedge and an actual-domain quantum transfer from that wedge to a fixed outer collar; pending independent review. The unit [ENTRY](../ENTRY.md) and current status were read on resumption. Inputs are the accepted [recurrent torus](zero-charge-recurrent-torus.md), [actual hyperbolic splitting](recurrent-torus-cubic-normal-form.md), and [exact spectator factorization](recurrent-torus-finite-order-normal-form.md). No higher normal-form step, old coefficient calculation, or previous Floquet computation is performed.

## Result

There is a fixed sufficiently small phase-space neighborhood of the symmetry-saturated recurrent torus, a fixed outer collar $\Gamma$, and an outgoing family $\chi_r$, $0<r<r_0$, with the following property. In the notation below, its inner support has

$$
|U|\asymp r,\qquad |S|+|Z|\le a|U|,
\qquad |(W,p_W)|\le aR(r/R)^m,
\tag{1}
$$

where $U,S$ are all actual unused-column unstable and stable coordinates, $Z$ contains every remaining $ab$ normal coordinate, and $W=(s,c)$. The constants $R,a,m$ are fixed, and $m$ is finite. Both spectator positions and momenta vary on an open set in (1).

For every sufficiently small fixed $\alpha>0$, set $r=h^\alpha$. There is $\epsilon_\alpha>0$ such that every vector in the actual inherited minimal domain satisfies

$$
\boxed{\quad
\|\chi_r^w v\|^2
\le C\|\Gamma^w v\|^2
+C h^{-1}\|P_{h,R_\infty}v\|\,\|v\|
+C_\alpha h^{\epsilon_\alpha}\|v\|^2.
\quad}
\tag{2}
$$

Here $P_{h,R_\infty}$ is the full rescaled 45-variable operator, $h=R_\infty^{-3}$; the local radius $R$ in (1) is fixed and is unrelated to the dilation parameter $R_\infty$. The full Clifford coefficient and inherited finite covariance remain. The cutoff $\Gamma$ is independent of $h$ and is supported outside a smaller fixed recurrent neighborhood. For a fixed $r$, the final error in (2) is $O_r(h)$.

Thus a normalized target candidate with residual $o(h^{4/3})$ and a positive amount of mass in this outgoing part of a shrinking collar must have a positive amount of mass in a fixed outer collar. The transfer has a constant mass factor, rather than a logarithmically vanishing factor. The backward version holds with $U$ and $S$ interchanged.

This is a genuine fixed-neighborhood observation estimate for an outgoing sector, not a residual gap on the whole recurrent neighborhood. A collar dominated by center variables, or by spectator phase amplitude larger than the last condition in (1), is not covered. The outer mass may return later. No outgoing condition at infinity is imposed.

## Actual local equation

Work first in the fixed equivariant $ab$ tube used before the higher normal forms. The accepted complete off-unit splitting of the unused-column periodic system has a positive minimum exponent. The other $ab$ normal evolution is polynomially bounded in both time directions, including its Jordan blocks and all longitudinal action variables. It is important here that all off-unit unused modes are retained in $U,S$; the analytically selected five pairs alone need not leave a polynomially bounded complement.

Smooth bundle metrics can be chosen so that, along the torus flow,

$$
\frac d{dt}|U|\ge\eta|U|,\qquad
\frac d{dt}|S|\le-\eta|S|,\qquad
\frac d{dt}|Z|\le\frac\eta8|Z|
\tag{3}
$$

for some $\eta>0$. For the center, one explicit metric is the integral of the squared center propagator against $e^{-\delta|t|}$ over $\mathbb R$, with $\delta$ chosen small compared with $\eta$. Polynomial bounds make this integral and the needed derivatives converge. Differentiating after a time shift bounds its logarithmic derivative by $\delta$. The unstable and stable Lyapunov metrics are the corresponding one-sided integrals. All constructions commute with the actual symmetries and finite identifications.

The exact full scalar Hamiltonian in these coordinates is

$$
p=p_{ab}(\theta,U,S,Z)+p_W(W,p_W)
+\sum_{j,k}W_jW_k V_{jk}(\theta,U,S,Z).
\tag{4}
$$

The canonical tube acts only on $ab$, so (4) leaves Cartesian $W,p_W$ unchanged. Its spectator zero section is exactly invariant. In a fixed compact tube, the full equations therefore have bounds

$$
\begin{aligned}
\frac d{dt}u&\ge\eta u-C(u+v)^2-Cw^2,\\
D^+v&\le\frac\eta4v+C(u+v)^2+Cw^2,\\
D^+w&\le K w,
\end{aligned}
\qquad
u=|U|,\quad v=|S|+|Z|,\quad w=|(W,p_W)|.
\tag{5}
$$

Upper Dini derivatives handle a vanishing norm. The harmless increase from $\eta/8$ to $\eta/4$ absorbs the variation of the metric and base velocity off the torus. All spectator momentum components occur in $w$. Its last inequality follows from the actual first-order system

$$
\dot W=G_Wp_W,\qquad
\dot p_W=-2V(\theta,U,S,Z)W-\nabla V_{W,4}(W),
\tag{6}
$$

whose coefficients are bounded on this compact set. No stability, reducibility, or kinetic-energy sign is assumed for the spectator system. Increase the fixed constant $K$ so that $K\ge\eta$ and it bounds both forward and backward evolution.

## Escape wedge

Fix a small aperture $a>0$. Choose the outer radius $R>0$ sufficiently small that, whenever

$$
0<u\le 2R,\qquad v\le 2au,\qquad w\le 2au,
$$

the quadratic terms in (5) are small compared with $\eta u$ and $a\eta u$. In particular the cone $v\le au$ is forward invariant while $w\le au$, and

$$
\dot u\ge\eta_0u,\qquad \eta_0=\eta/2.
\tag{7}
$$

For example, at $v=au$ the derivative of $v-au$ is at most

$$
-\frac{a\eta}{4}u+C_aRu,
$$

which is negative after the stated choice of $R$. Apertures and radii may be nested to leave strict margins for the cutoffs below.

Choose any fixed

$$
m>1+\frac K{\eta_0}.
\tag{8}
$$

Suppose $u(0)=u_0\in[r,2r]$, $v(0)\le au_0/2$, and

$$
w(0)\le\frac a2R(r/R)^m.
\tag{9}
$$

While the trajectory remains in the cone and $u\le R$, (6)–(7) give

$$
\frac{w(t)}{u(t)}
\le\frac{w(0)}{u_0}e^{(K-\eta_0)t}
\le\frac a2(r/R)^{m-K/\eta_0}
\le\frac a2,
\tag{10}
$$

using the upper exit-time bound from (7). The strict margin closes the bootstrap. The actual trajectory hits $u=R$ in time

$$
T_r\le\eta_0^{-1}\log(R/r).
\tag{11}
$$

Up to that first crossing, it remains in the fixed compact full-variable tube, with $v,w\le au$. This proves classical escape from its smaller fixed inner neighborhood. In particular, the unknown spectator dynamics cannot prevent this escape for the open wedge (9). The exponent $m$ compensates for its possible growth; its momenta have not been set to zero.

The symmetric argument in negative time gives an incoming wedge. This statement uses only the original quadratic splitting, the smooth nonlinear remainder, and exact invariance of $W=p_W=0$. It is not an iteration of the finite normal form.

## Stopped transport symbol

Take a nonnegative smooth source $c_r$ supported strictly inside the wedge above and in $r<u<2r$, equal to one on the smaller support of $\chi_r$. The entire forward flowout until $u=R$ remains in a slightly larger cone. Since $u$ is strictly increasing there, each orbit crosses $u=r/2$ at most once before this first exit. This gives a transverse flow chart on the flowout.

In that chart define

$$
a_r(\Phi_t x_0)=\int_0^t c_r(\Phi_sx_0)\,ds,
\tag{12}
$$

with zero data on $u=r/2$. Since $c_r$ is supported away from the lateral edge of the chart, the solution extends smoothly by zero across that edge. The time spent in its source shell is at most $\eta_0^{-1}\log2$. Hence $0\le a_r\le C$ independently of $r$.

Multiply (12) by a fixed nonincreasing function of $u$ which is one for $u\le R/2$ and zero for $u\ge3R/4$. Extend the result by zero beyond the first-exit flowout. The resulting real compact symbol, still denoted $a_r$, satisfies exactly

$$
H_pa_r=c_r-b_r,\qquad
0\le b_r\le C\Gamma^2,
\tag{13}
$$

where $\Gamma$ is a fixed cutoff supported in $R/2\le u\le3R/4$ and a slightly enlarged outgoing cone. No evaluation after a possible later return is included. The negative term in (13) is precisely the first-exit collar, not a boundary condition on the original operator.

For each derivative order, differentiation of the compact classical flow and its transverse hitting time gives

$$
|\partial^j a_r|+|\partial^j b_r|+|\partial^j c_r|
\le C_j r^{-Aj}
\tag{14}
$$

after increasing a fixed finite $A$. One can obtain (14) directly from the variational equations: on a compact set the order-$j$ flow derivative is bounded by $C_j e^{jC_*|t|}$, with polynomial factors absorbed by increasing $C_*$; the initial spectator cutoff costs $r^{-mj}$; (11) converts both factors into fixed powers of $r$. Differentiating the hitting-time equation divides by $\dot u\ge\eta_0u$, adding another finite power per derivative. Constants $C_j$ need not be uniform in $j$.

Thus for $r=h^\alpha$ and $\delta=A\alpha<1/2$, these are bounded symbols in $S_\delta$, with compact support in one fixed phase-space neighborhood. This is ordinary subcritical semiclassical calculus. No critical logarithmic symbol or unknown long-time dispersive estimate is invoked.

## Full operator and domain

The exact rescaled operator is

$$
P_{h,R_\infty}=\tfrac12(hD)^TG(hD)+V_4(y)I
+hF(y)-\lambda R_\infty^{-4}I.
\tag{15}
$$

For the scalar observable $A_r=\operatorname{Op}_h^w(a_r)\otimes I_F$, the complete polynomial Weyl commutator consists of $\operatorname{Op}_h^w(H_pa_r)$, the order-$h$ matrix term involving $\partial F\,\partial_\eta a_r$, and the order-$h^2$ cubic-derivative term involving $\partial^3V_4\,\partial_\eta^3a_r$. Therefore

$$
\left\|\frac ih[P_{h,R_\infty},A_r]
-\operatorname{Op}_h^w(c_r-b_r)\right\|
\le C\bigl(h^{1-\delta}+h^{2-3\delta}\bigr).
\tag{16}
$$

The $S_\delta$ operator bound gives $\|A_r\|\le C$. Positivity and composition in the same calculus, with remainder $O(h^{1-2\delta})$, give

$$
\langle v,c_r^wv\rangle\ge\|\chi_r^wv\|^2-Ch^{1-2\delta}\|v\|^2,
$$

$$
\langle v,b_r^wv\rangle\le C\|\Gamma^wv\|^2+Ch^{1-2\delta}\|v\|^2.
\tag{17}
$$

Equations (13), (16), (17), and residual pairing prove (2), with for example $\epsilon_\alpha=1-2A\alpha>0$.

All symbols can be averaged over the compact inherited symmetries and finite identifications. The scalar Hamiltonian commutes with that averaging, so (13) remains true, with corresponding invariant source and collar cutoffs. Positivity and the fixed exterior support are preserved. This retains the actual covariance space and complete Clifford fiber.

For each fixed $h$, the phase support of $a_r$ is compact. Both $A_r$ and $PA_r$ are bounded on $L^2$; equivalently, $A_rv$ belongs to the maximal distributional domain for every $v\in L^2$. For $v\in\mathcal D(P_{\min})$, the minimal–maximal adjoint pairing therefore justifies the commutator identity used above. No self-adjoint extension is selected, no spectator weighted-domain assumption is needed, and the actual candidate may have arbitrarily large momentum or configuration tails outside the observed compact phase region.

## Consequence and remaining alternative

For normalized candidates with $\|P_{h,R_\infty}v_h\|=o(h^{4/3})$, (2) reduces to

$$
\|\chi_{h^\alpha}^wv_h\|^2
\le C\|\Gamma^wv_h\|^2+o(1).
\tag{18}
$$

The observed shell can approach the recurrent torus at a fixed small power of $h$, while its mass transfers to an $h$-independent outer collar. A target candidate whose mass is confined to the smaller fixed recurrent neighborhood must consequently have vanishing mass in these outgoing and incoming wedges.

The new [spectator calculation](recurrent-torus-spectator-dynamics.md) explains why this does not exhaust the collar: the shear equation is periodically driven and numerically elliptic, while the spin-three coefficient has phase-dependent inertia. The separate [persistence obstruction](recurrent-torus-persistent-escape.md) explains why the existing structural information does not supply a smooth retained manifold for arbitrary spectator excitation. Those issues concern the central or spectator-dominated collar. Equation (18) handles the genuine outgoing part without freezing any variable, but it proves neither a whole-neighborhood gap nor a normalized quasimode with the target residual.
