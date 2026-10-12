# Coupled channel escape

## Result

A child escape observable can be localized to the actual $2+1$ tube before it is used in a weighted commutator. This has two consequences. Its entire charge-source pairing lies in the region where the physical connection and diagonal already have the improved five-halves source estimate. Its extra child commutator is an explicit current on the growing neck, with a quantitative bound by a neck mass and an interior mass. Neither current is discarded.

The construction uses bounded radial truncations. The observable and its charge commutator are bounded for every truncation, so the identity holds on the ordinary charge domain without a second derivative of the state or a differentiated source. Smooth positive-energy filtering turns its observation term into the desired interior mass and turns the neck charge-graph norm into a slightly enlarged neck mass, with finite errors.

This is a concrete localized part of the coupled escape argument. At the close of the seventeenth batch, the remaining step was a positive far-channel commutator, matching the actual neck current and controlling the critical geometric connection on a common domain. This note does not infer a full first moment from a global one-power source and a near-cone five-halves source. The free beam construction in [Local continuous-child propagation](continuous-child-channel.md#limit-of-a-source-only-neck-estimate) rules out that inference without additional cross-channel structure. A separate radial multiplier below gives a stronger center-gradient estimate when the five-halves source is genuinely global. Written 2026-10-12, seventeenth batch.

The eighteenth-batch [Coupled channel propagation](coupled-channel-propagation.md) supplies those additional inputs for the actual rank-three eigenstate. A convex differential Graf field and normalized local-current matching bound the enlarged neck mass and local center kinetic energy required here. The resulting full physical first moment is uniform on compact positive parent-energy intervals, including child thresholds. The source-only limitation below remains valid.

The variable-radius integral input is [Local continuous-child propagation](continuous-child-channel.md#radius-derivative-of-the-escape-observable). The exact near-tube physical source is [Quadratic two-core comparison](two-core-second-jet.md#unprojected-near-tube-row). The direct-versus-nested interface comparison is [Three-center channel](three-center-channel.md). The `variable_escape_identity` and `three_center_normal` subagents contributed the form identity, bounded truncation, and covariant scalar-frame cancellation below.

## Product realization

Use the actual canonical $SU(2)$ child and relative center,

$$
D=D_c+M,\qquad D_c=-\frac{i}{\sqrt2}\Gamma\cdot\nabla_c,
\qquad M^2=h=H_2,\qquad D^2=H=h-\frac12\Delta_c.
\tag{1}
$$

The child charge anticommutes with the center Clifford matrices. Even child observables commute with those matrices. Write $\rho=\langle c\rangle$ and $r_x=|x|$ for physical child radius. All constants below concern a fixed compact positive child-energy window and a fixed positive parent charge value $q$, or a bounded set of such $q$ with the indicated constants retained.

Let $u$ be the actual full scalar synthesis of the root coefficient in [Local continuous-child propagation](continuous-child-channel.md#actual-synthesized-equation). It satisfies

$$
(D-q)u=f,\qquad u\in D(D),\qquad \|\rho f\|<\infty.
\tag{2}
$$

For a fixed sufficiently small $a>0$, the unprojected physical near-tube row gives in addition

$$
\|\mathbf1_{r_x\le a\rho}\rho^{5/2}f\|<\infty.
\tag{3}
$$

Here $f$ is the complete source. Explicitly, before the right charge involution is diagonalized, it is

$$
f_\alpha=\mathsf V^*s_{f,\alpha}
+\mathsf V^*(K_{ff,\alpha}-C_{\mathsf V,\alpha}-W_{f,\alpha})\eta_f
+\mathsf V^*K_{f0,\alpha}\eta_0.
\tag{4}
$$

The near row estimate applies to the second term, and the core term has compact center output. Thus (3) retains the physical critical correction rather than assuming it is absent. Outside the near tube only the weaker global estimate in (2) is presently used.

Choose real smooth child-energy filters $g_0,g_1$ with compact support in $(0,\infty)$, with $g_1=1$ on a neighborhood of $\operatorname{supp}g_0$. Let $P_*$ be the finite point projection on a slightly larger compact interval and put

$$
G_j=g_j(h)(1-P_*),\qquad v=G_0u,\qquad f_0=G_0f.
\tag{5}
$$

Then $(D-q)v=f_0$ and $G_1v=v$. These equations use the exact energy filters before any spatial localization.

Take $0<\delta<a/16$ and work outside a fixed center ball large enough that

$$
L(c)=\delta\rho\ge1.
\tag{6}
$$

Smooth charge functional calculus gives rapid off-diagonal decay between child regions separated by a distance comparable to $\rho$. The finite positive-energy point states removed in (5) have all polynomial child moments, so their projection has the same required decay in this separated-region estimate. Splitting $f$ into $r_x\le a\rho$ and its complement therefore gives

$$
\boxed{\quad
\|\mathbf1_{r_x\le 4L}\rho^{5/2}f_0\|<\infty.
\quad}
\tag{7}
$$

For example, a filter bound $O(\rho^{-m})$ on the far-to-near map is applied to $\rho f$; $m\ge2$ pays the remaining $\rho^{3/2}$. Constants depend on the fixed filters and $\delta$. No spatial-support assertion about $G_0u$ is made.

## Local escape observable

Choose real scalar cutoffs $\kappa_L(x)=\kappa(r_x/L)$, with $\kappa=1$ on $[0,1]$ and zero on $[2,\infty)$. Choose a fixed observation profile $\chi$ and a fixed $C>4$ so that $\chi_{CL}=1$ on the support of $\kappa_L$. The reduced child smoothing theorem and its polarized version construct

$$
A_{CL}=\int_0^\infty e^{-ith}G_1\chi_{CL}^2G_1e^{ith}\,dt,
\tag{8}
$$

as a positive bounded operator, with

$$
\begin{aligned}
i[h,A_{CL}]&=G_1\chi_{CL}^2G_1,\\
\|A_{CL}\|+\|MA_{CL}\|+\|A_{CL}M\|&\le C_gL,\\
\|\partial_LA_{CL}\|+\|M\partial_LA_{CL}\|
 +\|\partial_LA_{CL}M\|&\le C_g.
\end{aligned}
\tag{9}
$$

The norm derivatives follow by differentiating the observation profile inside the time integral and applying polarized local smoothing to its Taylor remainder. They are not consequences of a bare limiting absorption principle without the radius-dependent smoothing estimate. Only the first derivative is needed below; a second derivative is avoidable by retaining the center current as a kinetic-form pairing.

For $R\ge1$, put

$$
w_R(c)=\frac{\rho}{(1+\rho/R)^3},\qquad
Z_R=w_R\kappa_LA_{CL}\kappa_L.
\tag{10}
$$

Then $w_R\uparrow\rho$, $|\nabla_cw_R|\le2w_R/\rho$, and $w_RL$ is bounded for each fixed $R$. Consequently $Z_R$ is bounded and self-adjoint. Since $[M,\kappa_L]$ is a bounded multiplier of norm $O(1/L)$, (9) shows that $MZ_R$ and $Z_RM$ are bounded as well. Center differentiation differentiates both cutoffs and $A_{CL}$, and gives

$$
\|\partial_c Z_R(c)\|\le C_g\delta w_R(c).
\tag{11}
$$

Thus $[D,Z_R]$ is bounded for each fixed $R$, and $Z_R$ preserves $D(D)$. This avoids an unproved domain assertion for the unbounded formal observable $\rho A_{\delta\rho}$.

All terms in $Z_R$ and $[D,Z_R]$ have output in $r_x\le2L$. For the child commutator this follows by writing

$$
M\kappa_LA_{CL}\kappa_L
=\kappa_LMA_{CL}\kappa_L+[M,\kappa_L]A_{CL}\kappa_L.
\tag{12}
$$

Their sizes obey, uniformly in $R$ on (6),

$$
\|Z_R(c)\|+\|[D,Z_R](c)\|\le C_g\delta\rho^2.
\tag{13}
$$

The derivative terms of size $w_R$ are included because $1/\rho\le\delta$ on this exterior region.

## Charge-source identity

Use an inner product linear in the second entry. For any bounded self-adjoint $Z$ with bounded $[D,Z]$, an actual solution $(D-q)v=f_0$ satisfies the exact form identity

$$
\boxed{
\langle v,i[H,Z]v\rangle
=2\operatorname{Im}\langle(2qZ+[D,Z])v,f_0\rangle.
}
\tag{14}
$$

Indeed the weak squared equation first gives $2\operatorname{Im}\langle(D+q)Zv,f_0\rangle$. Substitute

$$
(D+q)Zv=(2qZ+[D,Z])v+Zf_0.
\tag{15}
$$

The last pairing is real because $Z$ is self-adjoint. It cancels before an estimate is taken. This proves (14) on $D(D)$; neither $Df_0$ nor $v\in D(H)$ is assumed.

Equations (7), (12), and (13) therefore give a uniform finite source bound

$$
\left|2\operatorname{Im}
\langle(2qZ_R+[D,Z_R])v,f_0\rangle\right|
\le C_{g,q}\delta
\|\mathbf1_{r_x\le2L}\rho^2f_0\|\,\|v\|.
\tag{16}
$$

In particular, the actual near five-halves source is more than sufficient. This bound pays the entire critical term (4) in this localized identity; it is not an operator-norm estimate of $[K_{ff},A_L]$.

## Exact neck current

Suppress the radius subscript on $\kappa$ and $A$ temporarily. Let

$$
C_\kappa=i[M,\kappa_L],\qquad
\|C_\kappa\|\le C/L,\qquad
\operatorname{supp}C_\kappa\subset S_L:=\{L\le r_x\le2L\}.
\tag{17}
$$

The exact child commutator is

$$
i[h,\kappa A\kappa]
=\kappa G_1\chi_{CL}^2G_1\kappa
+\{M,C_\kappa\}A\kappa
+\kappa A\{M,C_\kappa\}.
\tag{18}
$$

Consequently, writing $p_c=-i\nabla_c$, (14) becomes

$$
\begin{aligned}
\int w_R\|\chi_{CL}G_1\kappa_Lv\|^2\,dc
 +\mathcal E_{x,R}+\mathcal E_{c,R}
&=\mathcal S_R,\\
\mathcal E_{x,R}
&=2\operatorname{Re}\int w_R
\left(\langle C_\kappa v,MA\kappa v\rangle
+\langle Mv,C_\kappa A\kappa v\rangle\right)dc,\\
\mathcal E_{c,R}
&=\operatorname{Re}\sum_j\int
\langle p_{c,j}v,(\partial_{c,j}Z_R)v\rangle dc.
\end{aligned}
\tag{19}
$$

The source $\mathcal S_R$ is precisely the right side of (14), bounded in (16). These identities are quadratic-form identities. In particular, (19) does not require a bounded second center derivative of $Z_R$.

Define

$$
\begin{aligned}
M_{\kappa,R}&=\int w_R\|\kappa_Lv\|^2dc,\\
M_{S,R}&=\int w_R\|\mathbf1_{S_L}v\|^2dc,\qquad
Q_{S,R}=\int w_R\|\mathbf1_{S_L}Mv\|^2dc,\\
T_{\kappa,R}&=\int w_R\|\kappa_Lp_cv\|^2dc,\qquad
T_{S,R}=\int w_R\|\mathbf1_{S_L}p_cv\|^2dc.
\end{aligned}
\tag{20}
$$

The spectral bounds in (9) and the shell multiplier bound in (17) imply

$$
|\mathcal E_{x,R}|
\le C_g(M_{S,R}+Q_{S,R})^{1/2}M_{\kappa,R}^{1/2}.
\tag{21}
$$

Differentiating every factor of (10), rather than just the parameter in $A$, gives

$$
|\mathcal E_{c,R}|
\le C_g\delta
(T_{\kappa,R}+T_{S,R})^{1/2}
(M_{\kappa,R}+M_{S,R})^{1/2}.
\tag{22}
$$

The shell contribution is needed because $\partial_c\kappa_L$ is supported there. It cannot be bounded by $\kappa_L$ pointwise without a separate cutoff convention.

## Spectral localization error

The observation in (19) controls the interior mass modulo a finite error. Since $G_1v=v$ and $\chi_{CL}\kappa_L=\kappa_L$,

$$
\chi_{CL}G_1\kappa_Lv
=\kappa_Lv+\chi_{CL}[G_1,\kappa_L]v.
\tag{23}
$$

For the smooth function of $h$, write $g_1(h)=\varphi(M)$ with $\varphi\in C_c^\infty(\mathbb R)$. Fourier functional calculus and $\|[M,\kappa_L]\|\le C/L$ give $\|[\varphi(M),\kappa_L]\|\le C_g/L$. The point term is handled separately: $\kappa_L=1$ for $r_x\le L$, and the finitely many positive-energy point states in $P_*$ have all polynomial moments. Thus

$$
\|[G_1,\kappa_L]\|\le C_g/L.
\tag{24}
$$

This rate uses actual point-state regularity; qualitative finite tails would not suffice. Equations (23)--(24) imply

$$
\int w_R\|\chi_{CL}G_1\kappa_Lv\|^2dc
\ge\frac12M_{\kappa,R}-C_g\int\frac{w_R}{L^2}\|v(c)\|^2dc.
\tag{25}
$$

The error is bounded uniformly in $R$, because $w_R/L^2\le\delta^{-2}/\rho$.

There is also a useful reduction of the shell graph norm. Choose $\tau_L=1$ on $S_L$, supported in $L/2\le r_x\le3L$. Since $Mv=MG_1v$ and $MG_1$ is a smooth compact spectral function of the charge with the same finite point subtraction, its off-diagonal decay gives, for any fixed $m$,

$$
\|\mathbf1_{S_L}Mv\|
\le C_g\|\tau_Lv\|+C_{g,m}L^{-m}\|v\|.
\tag{26}
$$

For example, this follows by inserting $\tau_L$ in $MG_1v$ and using finite propagation of $e^{itM}$ on the complementary term, with a slightly enlarged shell cutoff to maintain a positive buffer. Therefore

$$
Q_{S,R}\le C_gM_{\tau,R}+C_{g,\delta}\|v\|^2,
\qquad M_{\tau,R}=\int w_R\|\tau_Lv\|^2dc,
\tag{27}
$$

using $m\ge1$ and $w_RL^{-2m}\le C_\delta$. The bounded child energy of $v$ alone would not justify (27); the spatial off-diagonal estimate is what localizes it.

## Absorption coefficient

Suppose the local observable is added to a proposed far/center observable with a coefficient $\epsilon>0$. For any fixed $\eta>0$, equations (21)--(22) yield

$$
\begin{aligned}
\epsilon|\mathcal E_{x,R}|
&\le\eta(M_{S,R}+Q_{S,R})
 +C_g\eta^{-1}\epsilon^2M_{\kappa,R},\\
\epsilon|\mathcal E_{c,R}|
&\le\eta(T_{\kappa,R}+T_{S,R})
 +C_g\eta^{-1}\epsilon^2\delta^2
 (M_{\kappa,R}+M_{S,R}).
\end{aligned}
\tag{28}
$$

The interior terms proportional to $\epsilon^2$ absorb into the positive term $\epsilon M_{\kappa,R}/2$ from (25), by taking $\epsilon$ small after $\eta$ is fixed. The child graph-shell term can be replaced by the enlarged neck mass using (27). This leaves the exact target for a coupled estimate:

$$
\boxed{\quad M_{\tau,R},\qquad T_{\kappa,R}+T_{S,R}.
\quad}
\tag{29}
$$

A far-channel positive commutator controlling these terms with a fixed coefficient would close this part of the absorption. The current calculation does not provide that commutator or identify its boundary current with $\mathcal E_{x,R}$.

For comparison, a purely center vector field has an appropriate bounded truncation:

$$
a_R(c)=\frac{c\rho}{(1+\rho/R)^2},\qquad
A_R^c=\frac12(a_R\cdot p_c+p_c\cdot a_R).
\tag{30}
$$

Its symmetric derivative obeys $\nabla_ca_R\ge w_RI$, and $|\Delta_c\operatorname{div}_ca_R|\le C/\rho$. Thus its canonical kinetic commutator controls $\int w_R|p_cv|^2$, modulo a uniformly bounded mass term. For fixed $R$, $a_R$ and its derivatives are bounded, and the associated complete center flow preserves $D(D)$. Bounded symmetric difference quotients of this flow justify the charge-source identity before letting their increment tend to zero. In that identity the derivative of the source cancels as in (15).

The center-source pairing is bounded by $C\|\rho^{3/2}f_0\|(\int w_R|p_cv|^2)^{1/2}$ plus finite lower-order terms, using $|a_R|/\sqrt{w_R}\le C\rho^{3/2}$. This would suffice with a global three-halves source. The actual global equation (2) has only one power after its full correction is moved right. Consequently (30) cannot simply be appended to (19) while ignoring the retained critical correction.

## Geometric connection

There is one exact cancellation available before any physical approximation. Let $V=(a_j)_j$ be an exact scalar Parseval frame over one canonical product, let $\mathcal D=\operatorname{diag}(D)$, and set

$$
L=\mathcal DV-VD,\qquad
C=LV^*+VL^*,\qquad V^*V=1,\qquad V^*L=0.
\tag{31}
$$

Then $(\mathcal D-C)V=VD$. For an observable $Z$ transported as $Z^{\rm cov}=VZV^*$, zero on the orthogonal complement of $\operatorname{ran}V$,

$$
\boxed{
[\mathcal D-C,iZ^{\rm cov}]=V[D,iZ]V^*.
}
\tag{32}
$$

Indeed differentiating both $V$ factors produces $iLZV^*-iVZL^*$, which is exactly $[C,iVZV^*]$. The equality includes the center dependence of $L(c)$ in the escape. Applying it to the reducing range also gives the corresponding squared-charge form identity. It holds for bounded $Z_R$ on the ordinary domain; center flow approximations give its permitted unbounded-generator versions.

Thus estimating a geometric connection against a separately diagonal observable loses an exact cancellation. Equation (32) applies to the full scalar frame over the same product and to the explicitly identified local Cartan germs. It does not assert that the physical forest map is an isometry.

For an actual same-space symmetric residual $E$, if $\rho^{5/2}E\eta\in L^2$ is already known, its first-order form commutator with $Z_R$ satisfies

$$
|\langle\eta,i[E,Z_R]\eta\rangle|
\le C_g\delta\|\rho^{5/2}E\eta\|\,
\|\rho^{-1/2}\eta\|.
\tag{33}
$$

This uses symmetry to put $E$ on the actual state. It does not require a bound on $EZ_R\eta$. Where no symmetric same-space residual has been constructed, the canonical identity (14) and the complete source (4) are the justified formulation instead.

The recursive physical correction has the exact structure and critical bounds of [Recursive eigenstate source](recursive-eigenstate-source.md), including contractions and inherited diagonals. Those bounds alone do not prove a form-$C^1$ estimate for (30), nor a covariant identity of the form (32) across different terminal products. The unproved passage would have to keep the Gram operator and the contraction defects; it cannot replace a fully broken subframe by a Parseval frame.

## Global center weight

There is a stronger canonical estimate when the full source has weight $5/2$. It does not need a child spectral gap or a decomposition into allowed and forbidden center energies. Let $D$ be the ordinary product charge in (1), with center dimension nine and an arbitrary self-adjoint child charge $M$, and suppose

$$
(D-q)u=f,\qquad u\in D(D),\qquad
\|\langle c\rangle^{5/2}f\|<\infty.
\tag{34}
$$

Then

$$
\boxed{
\int\bigl(|c|^3|\nabla_cu|^2+|c||u|^2\bigr)
\le C(1+q^2)\|\langle c\rangle^{5/2}f\|^2.
}
\tag{35}
$$

Adding $\|u\|^2$ on the right supplies the inhomogeneous first moment. The constant in (35) is independent of the internal spectrum and multiplicity. This strengthens the center-gradient conclusion while giving a second proof of the moment mechanism in [Threshold-uniform charge division](threshold-uniform-charge.md).

Put $r=|c|$, $p=-i\nabla_c$, and use

$$
b_R(r)=\frac{r^3}{(1+r/R)^3},\qquad
a_R(r)=rb_R(r),\qquad
K_R=\frac12(cb_R\cdot p+p\cdot cb_R).
\tag{36}
$$

In polar measure $dr\,d\omega$, set $v(r,\omega)=r^4u(r\omega)$. The internal Hamiltonian commutes with $K_R$. The exact center kinetic commutator is

$$
\begin{aligned}
\langle u,i[H,K_R]u\rangle
=\int\biggl[
a_R'|\partial_rv|^2
+\frac{b_R}{r^2}|\nabla_{S^8}v|^2
+\left(\frac{12b_R}{r^2}-\frac{a_R'''}4\right)|v|^2
\biggr]dr\,d\omega.
\end{aligned}
\tag{37}
$$

The products are also integrated in the child Hilbert space. For $t=r/R$,

$$
a_R'=b_R\frac{4+t}{1+t}\ge b_R,
\qquad
\frac{r^3a_R'''}{a_R}
=\frac{12(2-3t)}{(1+t)^3}\le24.
\tag{38}
$$

Hence (37) is at least

$$
\int b_R\left(
|\partial_rv|^2+r^{-2}|\nabla_{S^8}v|^2
+6r^{-2}|v|^2\right)dr\,d\omega.
\tag{39}
$$

Since $r^4\partial_ru=\partial_rv-4v/r$, this controls, with a numerical constant,

$$
\mathcal E_R^2=\int b_R\bigl(|\nabla_cu|^2+r^{-2}|u|^2\bigr)dc.
\tag{40}
$$

Use the same cancellation as in (14)--(15), now with $K_R$: the pairing of $K_Rf$ with $f$ is real and is canceled before either factor is estimated. The remaining source is $2\operatorname{Im}\langle(2qK_R+[D,K_R])u,f\rangle$. The coefficient inequalities

$$
r\sqrt{b_R}\le r^{5/2},\qquad
\sqrt{b_R}\le r^{3/2},\qquad
|\partial_c(cb_R)|\le Cb_R,
\qquad |\partial_c^2(cb_R)|\le Cb_R/r
\tag{41}
$$

give its bound by $C(1+|q|)\mathcal E_R\|\langle c\rangle^{5/2}f\|$. Equations (39)--(41) therefore bound $\mathcal E_R$ uniformly in $R$. Monotone convergence of $b_R$ proves (35).

For the domain argument, first convolve in the center coordinate and insert an outer center cutoff at radius $L$. Convolution commutes with the ordinary product charge. Keep the self-adjoint-source cancellation before removing these regularizations. At fixed $R$, the vector field in (36) grows at most linearly, and the outer cutoff errors are bounded by

$$
CR^3\left(
\int_{L<r<2L}|\nabla_cu|^2
+L^{-2}\int_{L<r<2L}|u|^2
\right)\longrightarrow0.
\tag{42}
$$

Center form regularity follows from $u\in D(D)$. A smooth approximation at $r=0$ has vanishing local errors, since $cb_R=O(r^4)$ and the lower-order commutator coefficient is $O(r)$. Thus the limit uses no second derivative of the state, derivative of $f$, or internal derivative of $f$.

The assumption in (34) is global. Treating an arbitrary correction $Bu$, with $B=O(\rho^{-1})$, as its source would require $\rho^{3/2}u\in L^2$, a third moment. A near-tube version of (34) does not imply (35). Neither substitution is made for the actual full BFSS coefficient.

## Weighted graph overlap

The direct/nested comparison can also be upgraded to a first derivative on a smaller regular overlap. All coordinates and vacuum phases in this statement are the actual ones from [Three-center channel](three-center-channel.md#actual-coefficient-overlap). Write $u_d,u_n$ for the ungated direct and nested coefficient germs in common Cartan coordinates on that overlap; gates are inserted only outside a larger regular collar. The radius there is comparable to the center radius in (6).

Let $J_n$ be the actual nested joint vacuum in its own slice. Pull the direct constant-coefficient lift into that slice and normalize its fiber Gram to obtain $J_{\rm ref}$. Retain the nonlinear slow-coordinate shift $\Delta b=O(|t|^2/\rho)$. Gaussian integration and differentiation of the existing overlap majorants give

$$
\begin{aligned}
J_{\rm ref}^*Q_\alpha J_{\rm ref}
 &=D_{C,\alpha}+O(\rho^{-3})p_b+O(\rho^{-4}),\\
\delta J:=J_n-J_{\rm ref},\qquad
\|\delta J\|_f&\le C_\kappa\rho^{-3/2},\\
\|\partial_t\delta J\|_f&\le C_\kappa\rho^{-1},
\qquad\|\partial_b\delta J\|_f\le C_\kappa\rho^{-5/2},
\qquad\|Q_\alpha\delta J\|_f\le C_\kappa\rho^{-1}.
\end{aligned}
\tag{43}
$$

For the reference zeroth-order term, change the fast integration variable back to the direct slice. Its diagonal integrand has zero integral at fixed direct base. The remaining base displacement has Gaussian size $\rho^{-2}$ and multiplies a base derivative of size $\rho^{-2}$. Fiber normalization has the same or smaller order. The differentiated difference estimates follow in the scaled fast variable $\sqrt\rho\,t$, with Gaussian-polynomial majorants; no derivative of the physical eigenvector is taken here.

The nested principal symbol has an additional cancellation. Its slow part is

$$
\sigma_Q(db)=c_C(db)
+O(t/\rho)\theta_f+O(t^2/\rho^2)\theta_C.
\tag{44}
$$

A single off-diagonal gauge commutator takes Cartan color into fast color, so a Cartan correction starts quadratically. The linear fast-Clifford contribution has zero vacuum expectation by the fast parity of the joint line. The Gaussian expectation of the quadratic term is $O(\rho^{-3})$, with base derivative $O(\rho^{-4})$.

For the zeroth-order cross term, integration by parts writes $J_{\rm ref}^*Q_\alpha\delta J$ as $(Q_\alpha J_{\rm ref})^*\delta J$ plus a base derivative of $J_{\rm ref}^*\sigma_Q(db)\delta J$. Both have order $\rho^{-5/2}$; the other cross term has that order as well. Finally $\delta J^*Q_\alpha\delta J=O(\rho^{-5/2})$ by (43). Thus the actual symmetric compressed charge is

$$
\boxed{
J_n^*Q_\alpha J_n
=D_{C,\alpha}+\frac12\sum_\mu\{a_{\alpha\mu},p_{b_\mu}\}+v_\alpha,
\quad
a_{\alpha\mu}=O(\rho^{-3}),
\quad\partial_ba_{\alpha\mu}=O(\rho^{-4}),
\quad v_\alpha=O(\rho^{-5/2}).
}
\tag{45}
$$

The nested projection differs from the commuting pair projection by $O(\rho^{-3/2})$. The compact restricted complement consequently retains a gap $c_\kappa\rho$; its static normal row remains $O(\rho^{-1})$ and its derivative row $O(\rho^{-3/2})$. Small-principal-symbol ellipticity first gives the ordinary $H^1$ estimate for $u_n$. The same actual eigenstate multiplier as in the three-center note then gives the $3/2$ discard and $5/2$ normal source. The compressed correction itself obeys

$$
\left\|\rho^{5/2}
\left(\frac12\{a,p_b\}+v\right)u_n\right\|
\le C_\kappa\left(
\|\rho^{-1/2}\nabla_bu_n\|+\|u_n\|
\right).
\tag{46}
$$

Thus both actual ungated germs have free local equations $(D_C-q)u_d=s_d$, $(D_C-q)u_n=s_n$ with sources of weight $5/2$ on the larger regular overlap. This statement is local: it does not claim that an individual angularly truncated germ has no chart-cutoff source.

Set $e=u_d-u_n$. The already proved coefficient comparison is $\rho^{3/2}e\in L^2$. Choose $\xi$ equal to one on the desired smaller neck, supported in the larger overlap, with $|d\xi|\le C_\kappa/\rho$. Its exact equation is

$$
(D_C-q)(\xi e)=\xi(s_d-s_n)+[D_C,\xi]e.
\tag{47}
$$

Multiplying by $\rho^{3/2}$ and commuting the scalar weight shows that $D_C(\rho^{3/2}\xi e)\in L^2$. Free ellipticity therefore gives

$$
\boxed{
\|\rho^{3/2}\nabla_be\|_{\rm smaller\ overlap}
\le C_\kappa\left[
(1+|q|)\|\rho^{3/2}e\|
+R^{-1}\bigl(\|\rho^{5/2}s_d\|+\|\rho^{5/2}s_n\|\bigr)
\right].
}
\tag{48}
$$

The norms on the right are on the enlarged overlap at radius at least $R$. Ordinary $H^1$ control of the germs and (48) pay representation-change terms of the form $\int\rho\langle e,\nabla_bu\rangle$ and $\int\rho\langle u,\nabla_be\rangle$, with an exterior factor $R^{-1/2}$. This requires no physical second derivative of the eigenstate. It pays the difference between equivalent current representations; it does not supply positivity or a bound for the current common to both representations.

## Remaining coupled estimate

The positive term and every term in the localized identity (19) now have a precise meaning on the actual product-charge domain. The critical physical source is paid in that identity by (3)--(7). The unavoidable errors are the growing-neck current (18) and the center current (22), reducible to the quantities in (29).

The direct/nested comparison now supplies a $3/2$-weighted coefficient difference and, on a smaller overlap, its first derivative by (48). That pays auxiliary cutoff-source cancellation and current representation errors. It does not identify a positive far-channel Graf form controlling the current (18), or control the commutator of that generator with the full retained physical correction.

A complete proof still needs a single coupled form identity with positive far/center terms covering (29), an exact or controlled matching of the physical neck currents, and a domain argument for its generator retaining the physical Gram and contraction-defect terms. None of these is inferred here from ordinary local smoothing. The new localized identity makes those missing terms explicit and keeps them separate from the source estimates that are already proved.
