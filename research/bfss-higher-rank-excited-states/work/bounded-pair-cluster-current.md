# Bounded pair cluster current

Date: 2026-10-16. Batch: 052. Status: a uniform bounded-coefficient positive regularization of the assembled pair-flat field, with the weighted current and charge-commutator estimates needed for the physical source argument. The unit [ENTRY](../ENTRY.md) was read in full. The geometric assembly and radius profile are those of [convex normal radius floor](convex-normal-radius-floor.md) and [pair stratum current](su4-pair-stratum-current.md). These deductions await independent review. The actual retained-row eigenvector identity and its matched source are separate inputs.

## Field and parameter choice

Let $\Phi_{\rm pair}$ be the global convex homogeneous degree-five potential obtained by the six compatible pair modifications of $\Phi_{\rm bin}$. In one pair tube, write

$$
y\in\mathbb R^{18},\quad R=|y|,\quad
x\in\mathbb R^9,\quad s=|x|,\quad t=s/R,
\qquad
\Phi_{\rm pair}(y,x)=\Phi_*(y,R\sqrt{2H(t)}).
\tag{1}
$$

Here $\Phi_*$ is the old binary field, radial in the selected normal variable. The profile $H$ equals $t^2/2$ for $t\ge\delta$, is constant for $t\le\eta$, and satisfies $t^2/2\le H\le\delta^2/2$ inside the tube. Let

$$
b=H',\qquad D=t\partial_t,\qquad X=b'-b/t.
$$

On its logarithmic ramp, $b\le t$, $1\le D\log b\le4$, and the first two logarithmic derivatives of this slope are bounded. The quantity
$\max(|X|,|DX|,|D^2X|)$ can be made arbitrarily small by the finite logarithmic length $L$. Its flat start adds at most $C_\theta\beta\eta^3$, and its purely normal negative-current budget is at most $C_\theta\beta\eta$. These are the explicit estimates of the radius-floor construction.

Use its parameter order, with the constants enlarged for the finite-$N$ estimates below: choose $L$ first, then the pair width $\delta$, then compute the coefficient $\beta$ and choose $\eta$. All choices are made once, before taking a cutoff limit. Every nonzero modification lies in a macro-angular compact set where all macro gaps exceed $\gamma R$ for a fixed $\gamma>0$ inherited from the old binary plateaus. This $\gamma$ is independent of the new $\delta$. Intersections of distinct pair tubes lie in protected old binary plateaus, where every modification is exactly zero.

Set

$$
q=(5\Phi_{\rm pair})^{1/5},\qquad
h_N=(1+q/N)^{-4},\qquad
\Psi_N'(u)=u^4(1+u/N)^{-4},\qquad
U_N=\Psi_N(q).
\tag{2}
$$

The result is

$$
\boxed{
\operatorname{Hess}U_N\ge0,\qquad
\mathcal R_w[U_N]\ge c_*h_N\rho,
\qquad N>0,
}
\tag{3}
$$

for the same global common tree weight $w$, with one fixed $c_*>0$. Here $\rho$ is the full center radius. On the selected pair's inner tube $U_N$ is exactly independent of $x$ for every $N$. All protected $31$ and $22$ plateaus remain exactly independent of their full child coordinates. Thus the finite cutoff preserves the required whole-child commutation statements, including child ground states.

## Uniform cutoff jets

Let

$$
J_N(v)=\Psi_N((5v)^{1/5}),\qquad
\tau=\frac{(5v)^{1/5}}{N+(5v)^{1/5}}.
$$

Its derivatives have the finite polynomial form

$$
J_N^{(j)}(v)=h_N(v)v^{1-j}P_{j-1}(\tau),\qquad j\ge1,
\quad P_0=1,
\tag{4}
$$

with recurrence

$$
P_j=\left(1-j-\frac45\tau\right)P_{j-1}
+\frac{\tau(1-\tau)}5P_{j-1}'.
$$

In particular $J_N'=h_N>0$ and $J_N''=-4\tau h_N/(5v)$. Equation (4) gives every required normalized finite jet uniformly on $0\le\tau\le1$. This is the only cutoff compactification needed below.

Write $\phi(y)=\Phi_*(y,0)$ and $q_0=(5\phi)^{1/5}$. The pair-plane restriction is exactly the three-block binary field, with the contracted masses and inherited compatible-tree coefficients. Its bounded-current theorem is therefore the one already proved in [bounded binary cluster current](bounded-binary-cluster-current.md). Put $h_0=(1+q_0/N)^{-4}$ and define

$$
f_{N,y}(u)
=\frac{J_N(\Phi_*(y,R\sqrt{2u}))-J_N(\phi(y))}{h_0R^5}.
\tag{5}
$$

The fixed macro geometry and the smooth even normal dependence imply

$$
f_{N,y}(0)=0,\qquad
\partial_u f_{N,y}\ge0,\qquad
\left|(R\partial_y)^\alpha\partial_u^j f_{N,y}\right|
\le C_{\alpha,j}
\tag{6}
$$

for the finite jets used below, uniformly in $N$. One may use a fixed combined $C^6$ bound on the old normalized profile. To verify (6), apply (4) to that compact profile. Ratios of cutoff factors are uniformly bounded because

$$
\frac{h_N(v)}{h_N(v_0)}
=\left(1-\tau_0+\tau_0(v/v_0)^{1/5}\right)^{-4}
$$

and the positive ratio $v/v_0$ stays in a fixed compact interval. All its finite derivatives have the same property. No inverse normal curvature occurs. Since $H\le\delta^2/2$, the actual $h_N$ and $h_0$ differ by a factor $1+O(\delta^2)$, uniformly in $N$.

The modified potential is exactly

$$
U_N(y,s)=U_{0,N}(y)+h_0R^5f_{N,y}(H(t)),
\qquad U_{0,N}=J_N(\phi).
\tag{7}
$$

Subtracting $U_{0,N}$ in (5) makes the macro perturbation explicit. It also avoids a Taylor expansion in the normal variable.

## Exact normal composition

For normal dimension nine and normal weight $s^{-9/2}$, use

$$
\mathcal I_s[U]
=-\tfrac14U_{ssss}+\frac{U_{sss}}{2s}
-\frac{3U_{ss}}{4s^2}+\frac{12U_s}{s^3}.
\tag{8}
$$

For any smooth scalar $f$, direct differentiation gives

$$
\boxed{
\begin{aligned}
I[f(H)]={}&f'(H)I[H]
+f''(H)\left[-\frac34X^2-bb''\right]\\
&+f'''(H)\left[-\frac{b^3}{t}-\frac32b^2X\right]
-\frac14f^{(4)}(H)b^4.
\end{aligned}
}
\tag{9}
$$

The complete coefficient $f'(H)$ is retained. For (7), it is nonnegative by (6), even where the old normal curvature vanishes. On the logarithmic ramp $I[H]\ge7b/t^3\ge0$. Also

$$
tb''=DX+X,\qquad b/t\le1,
$$

so the three error brackets in (9) are bounded respectively by
$C(\kappa+\kappa^2)$, $C\delta^2(1+\kappa)$, and $\delta^4/4$, where $\kappa$ includes the flat-start bound for $X,DX,D^2X$. On the flat start, the possibly negative first term is paid by $I[H]\ge-C_\theta\beta\eta$ and the uniform upper bound on $f'$. Therefore

$$
\mathcal I_s[U_N]
\ge-Ch_0R\left(\kappa+\delta^2+C_\theta\beta\eta\right).
\tag{10}
$$

This proves the normal estimate uniformly in $N$. In particular, the negative quartic coefficient that a Taylor expansion of $J_N\circ\Phi_*$ would produce is already included in (9). Neither a lower bound on the quadratic coefficient nor a relative estimate for a higher Taylor remainder is required.

## Full product mixed identity

The compatible pair weight first factors as
$w_0=s^{-9/2}B_0(y)$. For any potential radial in $x$, the complete product identity is

$$
\boxed{
\mathcal R_{w_0}[U]
=\mathcal I_s[U]+\mathcal R_{B_0}^{,y}[U]
-\left(\nabla_y\log B_0\cdot\nabla_y
+\tfrac12\Delta_y\right)
\left(U_{ss}-\frac{U_s}s\right).
}
\tag{11}
$$

Thus no mixed Hessian or differentiated-Laplacian term is omitted. The critical normal exponent gives the coefficients $1$ and $1/2$ in the last operator.

For (7), the last argument is exactly

$$
W_N:=U_{ss}-U_s/s
=h_0R^3\left[f_{N,y}'(H)X+f_{N,y}''(H)b^2\right].
\tag{12}
$$

The finite jets in (6), the first two $D$ derivatives of $X$, and $D^j(b^2)=O(\delta^2)$ for $j\le2$ imply

$$
|\partial_y^jW_N|
\le Ch_0R^{3-j}(\kappa+\delta^2),\qquad j\le2.
\tag{13}
$$

Since $f(0)=0$ and $D^jH=O_\theta(\delta^2)$ for $j\le4$, the macro perturbation also satisfies

$$
|\partial_y^j(U_N-U_{0,N})|
\le Ch_0\delta^2R^{5-j},\qquad j\le4.
\tag{14}
$$

All cutoff derivatives caused by differentiating $h_0$ or $f_{N,y}$ have already been included in (6). On the working macro set, $|\partial_y^jB_0|\le CR^{-j}B_0$ for $j\le2$. The bounded three-block theorem gives
$\mathcal R_{B_0}^{,y}[U_{0,N}]\ge c_0h_0R$.
Equations (10)–(14) therefore prove

$$
\mathcal R_{w_0}[U_N]
\ge h_0R\left[c_0-C\kappa-C_\theta\delta^2
-C_\theta\beta\eta\right].
\tag{15}
$$

## Actual compatible weight

The compatible tree sum is $w_c=s^{-9/2}B(y,s^2)$, not the product $w_0$. Write $Q=B(y,s^2)/B_0(y)$. The exact cluster contraction gives

$$
Q=1-k(y)s^2+O(s^4/R^4),\qquad k=O(R^{-2}),
\tag{16}
$$

with the corresponding finite macro and normal derivatives on the working set. The sign of $k$ is not needed for the estimate below.

For any such positive radial $Q$, the part of the weight change involving only its normal derivatives is exactly

$$
\boxed{
\Delta\mathcal R_{\rm normal}
=-\frac{Q_s}{Q}U_{sss}
-\frac{Q_{ss}-Q_s/s}{Q}U_{ss}.
}
\tag{17}
$$

In particular the apparent unrestricted quadratic term cancels. From (7),

$$
sU_{sss}
=h_0R^3\left[
f'(H)(DX+X)+3f''(H)tbb'+f'''(H)tb^3
\right].
\tag{18}
$$

Here and in this formula only, $f=f_{N,y}$. Since $Q_s/Q=O(s/R^2)$ and
$(Q_{ss}-Q_s/s)/Q=O(s^2/R^4)$, (18) bounds (17) by
$Ch_0R(\kappa+\delta^2)$.

Every remaining term in the full weight-change identity

$$
\mathcal R_{Qw_0}[U]-\mathcal R_{w_0}[U]
=-\operatorname{Hess}U:D^2Q/Q
-\nabla\Delta U\cdot\nabla Q/Q
-2\operatorname{Hess}U(\nabla\log w_0,\nabla\log Q)
$$

has a macro derivative of $Q$. Such a derivative is $O(s^2/R^3)$, a mixed derivative is $O(s/R^3)$, and the normal remainders beyond (17)'s leading coefficient have an additional factor $s^2/R^2$. Inserting the same jets as in (12)–(14) bounds their total by $Ch_0R\delta^2$. For example the potentially large normal third derivative always appears multiplied by $t$, and (18) applies. Hence (15) persists for the actual compatible weight:

$$
\mathcal R_{w_c}[U_N]
\ge h_0R\left[c_0-C\kappa-C_\theta\delta^2
-C_\theta\beta\eta\right].
\tag{19}
$$

## Full tree sum and assembly

On the working macro set, an incompatible tree has uniformly bounded scaled logarithmic jets through order two, while its total relative weight is at most $Ct^{9/2}$. The absolute current estimate obtained from (7) and (4) is

$$
\mathcal R_{w_T}[U_N]
\ge-Ch_0R\left(
1+b/t^3+|b'|/t^2+|b''|/t+|b'''|
\right),
\tag{20}
$$

uniformly in $N$. On the logarithmic ramp the parenthesis is $O(1+b/t^3)$, and $b\le t$. Averaging (20) with its actual tree fraction therefore costs at most

$$
Ch_0R(t^{9/2}+bt^{3/2})
\le Ch_0R(\delta^{9/2}+\delta^{5/2}).
\tag{21}
$$

On the flat start the derivative parenthesis is bounded by
$C_\theta(1+\beta\eta)$; on the exact normal plateau it is bounded because the field is independent of $x$. All constants are independent of $N$. The finite profile bounds from the radius-floor construction ensure that subsequently reducing $\eta$ does not invalidate the constants chosen before it.

Choose the finite $L$ so that the $\kappa$ cost is small compared with $c_0$, then choose $\delta$ for the geometric margins and the costs in (19), (21), and finally choose $\eta$ for $\beta\eta$. The compatible weight fraction is $1/(1+O(t^{9/2}))$. Since the remainder is linear in the weight before division by that weight, these choices give

$$
\mathcal R_w[U_N]\ge c_1h_0R\ge c_2h_N\rho
\tag{22}
$$

on every modified pair tube. Constants can be chosen uniformly over the finite six-pair family.

The local fields agree with the old field to all orders at the outer tube boundary. Their overlaps lie in protected binary plateaus, where the modifications are identically zero. Outside the pair modifications, $U_N$ is exactly the already positive bounded binary family. The global radius-floor construction proves convexity of $\Phi_{\rm pair}$, so its gauge $q$ is convex and

$$
\operatorname{Hess}U_N
=\frac{4q^3h_N}{1+q/N}\,dq\otimes dq
+q^4h_N\operatorname{Hess}q\ge0.
$$

This proves (3) globally. Compact-test form bounds extend across collisions by the accepted cutoff-density argument. On a new pair plateau the normal Hessian vanishes exactly, so the cutoff in that vanishing coordinate has zero current energy. Deeper collision sets lie in unchanged binary plateaus or regions covered by the bounded binary proof.

## Uniform source estimate

Let $M_N=\operatorname{Hess}U_N$ and define

$$
\begin{aligned}
\mathcal E_N[f]
&=\int w^2M_N\left(\nabla\frac fw,
\nabla\frac{\overline f}w\right)
+\int\mathcal R_w[U_N]|f|^2,\\
A_N&=\tfrac12(\nabla U_N\cdot p+p\cdot\nabla U_N),
\qquad D_N=i[S,A_N].
\end{aligned}
\tag{23}
$$

Here $S$ is the complete product charge in the retained coefficient space. The current is scalar on every retained child factor; exact pair and binary inactivity ensures this on their respective deep channels. There is no child spectral projection or exclusion of a zero mode.

The finite angular jets of the final fixed field imply, uniformly in $N$,

$$
M_N^2\le Ch_N\rho^3M_N,\qquad
|\nabla M_N|\le Ch_N\rho^2,\qquad
\rho^{-5}\frac{(\Psi_N')^2}{\Psi_N''}\le C.
\tag{24}
$$

The last estimate controls the component of $A_N$ acting on $f/w$ by the first term of (23). Its scalar terms are controlled by the positive mass term, because
$|\nabla U_N\cdot\nabla\log w|\le Ch_N\rho^3$.

For completeness, the new pair regions cause no unbounded weight-gradient loss in $D_N$. In an active normal annulus $\eta\le s/R\le\delta$, all macro gaps are at least $\gamma R$ and the fixed normal lower bound gives $|\nabla\log w|\le C_{\eta,\gamma}/R$. On a deeper new pair plateau, the only possibly singular normal logarithmic derivative is killed by the exactly zero normal and mixed blocks of $M_N$; the remaining macro derivative is $O(R^{-1})$. Therefore $|M_N\nabla\log w|\le Ch_N R^2$ there. On unchanged regions, the retained singular-cluster estimate in the bounded binary note gives the same required control. The constants may depend on the final fixed $\eta$ and the fixed old plateau margin; they do not depend on an arbitrarily small actual child radius or on $N$.

Using (24), these bounds give on $\rho\ge R_0$

$$
\boxed{
\|\rho^{-5/2}A_Nf\|^2\le C\mathcal E_N[f],\qquad
\|\rho^{-5/2}D_Nf\|^2
\le CR_0^{-2}\mathcal E_N[f].
}
\tag{25}
$$

A fixed smooth inner modification adds only a fixed unweighted product-form error, uniformly in $N$. For every finite $N$, the first-order coefficients are bounded, so these pairings are defined on the existing complete product form domain. The standard product resolvent regularization commutes with $S$ and is bounded on the $5/2$ center-weighted source space; no derivative of a source is introduced.

In particular, for a finite charge-orbit coefficient family with
$Sf_I=h_I+F_I$, $Sh_I=Ef_I+G_I$, $h_I=\pm\sqrt E f_{I'}$, and
$G_I=\pm\sqrt E F_{I'}$, the exact weak current identity and (25) give

$$
\sup_N\sum_I\mathcal E_N[f_I]
\le C_{M,R_0}\sum_I
\left(\|\langle\rho\rangle^{5/2}F_I\|^2
+\|f_I\|_{D(K^{1/2})}^2\right),\qquad 0<E\le M.
\tag{26}
$$

The constant has no inverse-energy or child-threshold factor. Since $h_N\uparrow1$, (3) and Fatou's lemma yield the first center moment for a coefficient with this complete matched source. In an actual eigenvector application, conic cutoff terms must still enter through the established matched Hamiltonian or covariant row identity. The present note provides the uniform principal current and the source-domain estimates for that application; it does not assume that each separate conic source has a $5/2$ norm.
