# Fixed-rank Mellin plateau current

Date: 2026-10-20. Batch: 061. Status: a repaired bounded-current construction for homogeneous degrees $5\le p<9$, including the exact radial obstruction for the initially proposed fixed weight and the new adaptive-weight normal transition estimate. The fixed-rank geometry and contraction induction are inputs from [fixed-rank cluster plateau current](fixed-rank-cluster-plateau-current.md); they are not re-proved here. These deductions await independent review. The unit [ENTRY](../ENTRY.md) was read in full. This note supplies center and product currents, not the physical retained-row source needed for a BFSS eigenvector application.

## Result and necessary repair

Fix a finite rank ceiling and its finite family of positive integer mass lists. Fix

$$
5\le p<9,\qquad m=p-1,\qquad \alpha_p=\frac{p+5}{2},
\qquad \kappa_p=\alpha_p(7-\alpha_p)=\frac{(p+5)(9-p)}4>0.
\tag{1}
$$

There is a common convex homogeneous degree-$p$ potential $\Phi_p$, with exact protected plateaus for every proper cluster partition. Put

$$
q=(p\Phi_p)^{1/p},\qquad
h_L=(1+q/L)^{-m},\qquad
\Psi_L'(v)=v^m(1+v/L)^{-m},\qquad
U_L=\Psi_L(q).
\tag{2}
$$

The natural degree-$p$ tree weight is

$$
w_p=\sum_Tw_{p,T},\qquad
w_{p,T}=\rho^{-\alpha_p}
\prod_{C\text{ proper internal in }T}\rho_C^{-9/2}.
\tag{3}
$$

The required positive weight for the bounded family is instead

$$
\boxed{W_{p,L}=w_p h_L^{-1/2}.}
\tag{4}
$$

For one finite choice of all profile parameters, uniformly for $L>0$,

$$
\boxed{
\operatorname{Hess}U_L\ge0,
\qquad
\mathcal R_{W_{p,L}}[U_L]\ge c_p h_L\rho^{p-4},
\qquad c_p>0.
}
\tag{5}
$$

Here $\mathcal R_w[U]=-w^{-1}\operatorname{div}(\operatorname{Hess}U\nabla w)-\Delta^2U/4$. The common adaptive factor in (4) multiplies every tree, so every compatible/incompatible tree-weight ratio is unchanged. The potential $\Phi_p$ and its plateaus are fixed before $L$ varies.

A source estimate with weight $\rho^{p/2}$ follows below. Constants can be chosen uniformly when $p$ ranges over a fixed compact interval $[5,p_1]$ with $p_1<9$. No positive constant uniform up to $p=9$ is claimed.

## Homogeneous tree identity

In center dimension $D=9(n-1)$, the degree of (3) is

$$
-\eta_p=-\frac{D+p-4}{2}.
\tag{6}
$$

The root coefficient in the laminar Laplacian identity is $-\kappa_p$, while every proper node retains coefficient $-45/4$. Hence

$$
-\frac{\Delta w_p}{w_p}
=\frac{\kappa_p}{\rho^2}
+\frac{45}{4}\sum_T\pi_T
\sum_{C\text{ proper internal in }T}\rho_C^{-2},
\qquad \pi_T=w_{p,T}/w_p.
\tag{7}
$$

For the isotropic potential $\Phi_{p,0}=\rho^p/p$, the homogeneity (6) cancels the radial fourth-derivative coefficient:

$$
\mathcal R_{w_p}[\Phi_{p,0}]
=-\rho^{p-2}\frac{\Delta w_p}{w_p}
\ge\kappa_p\rho^{p-4}.
\tag{8}
$$

Equation (8) is an unbounded-current identity. It does not by itself imply a positive bounded regularization.

## Fixed-weight cutoff obstruction

In the outer nine-dimensional space use $w=r^{-\alpha_p}$ and write $b=f'$. The exact radial operator is

$$
\mathcal R_w[f]
=-\tfrac14b'''+(\alpha_p-4)\frac{b''}{r}
+(\kappa_p-12)\frac{b'}{r^2}+12\frac b{r^3}.
\tag{9}
$$

For the cutoff in (2), set $u=L/(L+r)$. Then $b=r^m u^m$, $Du=u^2-u$ for $D=r\partial_r$, and

$$
\begin{aligned}
rb'/b&=mu,\\
r^2b''/b&=m(m+1)u^2-2mu,\\
r^3b'''/b&=m(m+1)(m+2)u^3-6m(m+1)u^2+6mu.
\end{aligned}
\tag{10}
$$

Substitution into (9) gives

$$
\frac{\mathcal R_w[f]}{r^{p-4}h_L}
=P_m(u)
=12-\frac{m(m^2+2m-2)}4u
+\frac{m(m+1)^2}{2}u^2
-\frac{m(m+1)(m+2)}4u^3.
\tag{11}
$$

For $p=8$, $m=7$, and $r=L$, this is

$$
P_7(1/2)=-9/8<0,
\qquad P_7(1)=13/4>0.
\tag{12}
$$

Thus the failure occurs inside the cutoff transition, even though the unbounded endpoint is strictly positive.

There is also an obstruction to repairing the whole range merely by slowing a fixed-weight cutoff. For a local power $b=r^\mu$, the normalized coefficient of (9) is

$$
C_p(\mu)
=\frac{(\mu+6)(8-\mu)-\mu(m-\mu)^2}{4}.
\tag{13}
$$

If $b>0$ has the ordinary cutoff boundary behavior $b\sim r^m$ at zero and is constant at infinity, Mellin integration by parts gives, for $0<\mu<m$,

$$
\int_0^\infty r^{-\mu}
\left(r^3\mathcal R_w[f]\right)\frac{dr}{r}
=C_p(\mu)\int_0^\infty r^{-\mu}b\frac{dr}{r}.
\tag{14}
$$

The same identity holds for more general bounded cutoffs when the corresponding derivative boundary terms vanish. At $p=8$, $C_8(2)=-1/2$. Thus such a fixed-weight cutoff cannot have nonnegative remainder everywhere. This explains why the weight change (4), rather than a claim that convexity preserves positivity, is material to the construction.

## Adaptive radial positivity

For an arbitrary positive radial weight, let $a=-D\log w$. In nine dimensions the variable-exponent version of (9) is

$$
\mathcal R_w[f]
=-\tfrac14b'''+(a-4)\frac{b''}{r}
+\left[a(7-a)+Da-12\right]\frac{b'}{r^2}
+12\frac b{r^3}.
\tag{15}
$$

For $w=r^{-\alpha_p}h_L^{-1/2}$,

$$
a=\frac{6+mu}{2},\qquad
\mu_r:=D\log b=mu,
\qquad Da=\tfrac12D\mu_r.
\tag{16}
$$

Direct substitution, or completion of the quadratic expression in $a$, gives

$$
\frac{r^3\mathcal R_w[f]}b
=\frac{(\mu_r+6)(8-\mu_r)
+(\mu_r-1)D\mu_r-D^2\mu_r}{4}.
\tag{17}
$$

The cutoff derivatives reduce this to

$$
\boxed{
Q_m(u):=\frac{\mathcal R_w[f]}{r^{p-4}h_L}
=12+\frac m2u-\frac{m(m-1)}2u^2
+\frac{m(m-2)}4u^3.
}
\tag{18}
$$

This polynomial has a simple exact positivity certificate. It is concave as a function of $m$, and

$$
\begin{aligned}
Q_4(u)-10&=2(1-u)(1+2u-u^2)\ge0,\\
Q_8(u)&=(1-u)(12+16u-12u^2)\ge0,\\
Q_m(u)&\ge\frac{8-m}{4}Q_4(u)
+\frac{m-4}{4}Q_8(u)
\ge\frac52(8-m)>0
\quad(4\le m<8).
\end{aligned}
\tag{19}
$$

Every inequality holds on $0\le u\le1$. The concavity gap is exactly $u^2(2-u)(m-4)(8-m)/4$.

## Full isotropic starting field

The same bound holds in every center dimension and with the complete tree sum. For the isotropic field, $q=\rho$ and the adaptive factor is radial. Multiplication by it leaves $\pi_T$ and the angular part of each weight unchanged. The exact identity is

$$
\boxed{
\frac{\mathcal R_{w_ph_L^{-1/2}}[\Psi_L(\rho)]}
{\rho^{p-4}h_L}
=Q_m(u)+\frac{45}{4}\rho^2
\sum_T\pi_T\sum_{C\text{ proper internal in }T}\rho_C^{-2}.
}
\tag{20}
$$

For a direct dimensional check, write $w_p=\rho^{-\eta_p}\omega(\widehat z)$. The adaptive radial logarithmic exponent is $(D-3+mu)/2$. The dimension-dependent frozen coefficient is $[(D-2)^2-(mu-1)^2]/4$, while the angular term is determined from (7). Subtracting its original homogeneity contribution leaves $[49-(mu-1)^2]/4$ plus the displayed cluster sum. The derivative correction is $[(mu-1)D(mu)-D^2(mu)]/4$, exactly as in (17). This gives (20) without dropping any angular tree factor.

Equation (20) provides the bounded positive starting field on every mass list, including the two-center macro input.

## One normal floor

The geometric hierarchy from the fixed-rank note can now use the same critical normal-radius construction at every stage, including stage two. There is no need to extrapolate the special degree-five binary logarithmic gauge formulas.

For a selected partition, write $z=y+x$, $R=|y|$, $s=|x|$, and $t=s/R$. Aggregate normal radiality gives an old potential $\Phi_*(y,s)$; the coherent earlier-stage contraction gives the completed positive macro field

$$
\phi_0(y)=\Phi_*(y,0).
\tag{21}
$$

At the binary stage the old field is simply $(R^2+s^2)^{p/2}/p$, and (21) is $R^p/p$. Binary tubes are disjoint, so this first floor has no additional overlap issue.

Use the explicit floor $\mathsf G(R,s)=R\sqrt{2H(t)}$ from [convex normal radius floor](convex-normal-radius-floor.md), with

$$
b=H',\qquad X=b'-b/t,\qquad
\kappa=\max(|X|,|DX|,|D^2X|),\qquad D=t\partial_t.
\tag{22}
$$

The floor is constant below $\eta R$, equals $s$ above $\delta R$, and satisfies $H\le\delta^2/2$, $b\le t$, and bounded logarithmic slope on its slow ramp. Its finite logarithmic length makes $\kappa$ small, and its flat start adds the already specified losses $C\beta\eta$ and $C\beta\eta^3$.

The normal compatible factor $A(x)$ is unchanged from the degree-five argument: its degree is $-d/2$ in the $d$ normal dimensions and

$$
\lambda_A=-s^2\Delta A/A\ge45/4.
\tag{23}
$$

Only the root exponent changes. The exact compatible factor is $A(x)B_p(y,\mathbf v)$, where $v_i=|x_i|^2$ and

$$
B_p(y,\mathbf v)
=(R^2+s^2)^{-\alpha_p/2}
\sum_{T^{\rm mac}}\prod_{J\text{ proper internal}}
\left[r_J(y)^2+\sum_{i\in J}v_i\right]^{-9/4}.
\tag{24}
$$

On the active macro-angular compact set,

$$
Q:=B_p/B_{p,0}
=1-\sum_i k_i(y)v_i+O(s^4/R^4),
\qquad k_i\ge0,
\tag{25}
$$

with bounded finite scaled derivatives. The old identity $L_AQ=4\sum_i v_iQ_{v_iv_i}$, for $L_A=\Delta_x+2\nabla_x\log A\cdot\nabla_x$, still annihilates the entire anisotropic quadratic term. This identity depends on the critical internal exponent, which remains $9/2$, and not on the degree of the outer potential.

## Uniform cutoff jet

Let $J_L(v)=\Psi_L((pv)^{1/p})$, $q_0=(p\phi_0)^{1/p}$, and $h_0=(1+q_0/L)^{-m}$. Write the new potential exactly as

$$
\begin{aligned}
U_L(y,s)&=U_{0,L}(y)+h_0R^p f_{L,y}(H(t)),\\
U_{0,L}&=J_L(\phi_0),\\
f_{L,y}(v)&=
\frac{J_L(\Phi_*(y,R\sqrt{2v}))-J_L(\phi_0)}{h_0R^p}.
\end{aligned}
\tag{26}
$$

The complete first derivative of $f_{L,y}$ is nonnegative. Its required finite scaled macro and $v$ derivatives are bounded uniformly in $L$. Indeed $J_L'=h_L$ and

$$
J_L^{(j)}(v)=h_L(v)v^{1-j}P_{j-1}(\tau),
\qquad
\tau=\frac{(pv)^{1/p}}{L+(pv)^{1/p}},
\tag{27}
$$

where $P_0=1$ and

$$
P_j=\left(1-j-\frac mp\tau\right)P_{j-1}
+\frac{\tau(1-\tau)}pP_{j-1}'.
\tag{28}
$$

The positive normalized old profile has compact range on the fixed active angular set. Equations (27)–(28) therefore bound the needed jets without dividing by any old normal curvature. Also $h_L/h_0=1+O(\delta^2)$ on the floor region.

First use the product comparison weight

$$
W_0=A(x)B_{p,0}(y)h_0(y)^{-1/2}.
\tag{29}
$$

The pure-normal operator and the exact mixed identity are unchanged from the fixed-rank proof. They use only $A$ of degree $-d/2$; macro logarithmic derivatives of $B_{p,0}h_0^{-1/2}$ cost $R^{-1}$ uniformly in $L$. The normal scalar composition identity and (23), applied to (26), give

$$
\mathcal R_{W_0}[U_L]
\ge h_0R^{p-4}
[c_0-C\kappa-C\delta^2-C\beta\eta].
\tag{30}
$$

The macro constant $c_0>0$ is the preceding-stage bounded-current constant with its adaptive weight. At stage two it is supplied by (18)–(19). The scaling changes from $R$ to $R^{p-4}$; the critical normal differential identities do not change.

Applying the general anisotropic weight correction from the fixed-rank note to $Q$ in (25) gives the same bound for $W_0Q$. In particular its quadratic contribution remains $2sU_{sss}(\sum k_iv_i)/(s^2Q)$ and is controlled by $\kappa+\delta^2+\beta\eta^3$. The macro Laplacian term $-(\Delta_yU_s)E_xQ/(sQ)$ is retained and costs $C h_0R^{p-4}[tb+t^2(|X|+|DX|)]$, which is $O(h_0R^{p-4}\delta^2)$.

## New adaptive-weight transition

The remaining ratio is the genuinely new term. Define

$$
\begin{aligned}
K(y,H)&=\left(\frac{1+q(y,H)/L}{1+q_0(y)/L}\right)^{m/2},\\
q(y,H)&=\left[p\Phi_*(y,R\sqrt{2H})\right]^{1/p}.
\end{aligned}
\tag{31}
$$

Then the actual compatible adaptive weight is exactly

$$
W_{p,L}^{\rm comp}=W_0\,Q(y,\mathbf v)\,K(y,H(t)).
\tag{32}
$$

For $\tau_0=q_0/(L+q_0)$, another useful expression is

$$
K(y,H)=\left[1-\tau_0+\tau_0
\left(\frac{\Phi_*(y,R\sqrt{2H})}{\phi_0(y)}\right)^{1/p}\right]^{m/2}.
\tag{33}
$$

Thus $K(y,0)=1$ and its finite derivatives in the normalized macro variables and $H$ are uniformly bounded for all $L$, including $\tau_0=0,1$. Each scaled macro derivative of $\tau_0$ is a bounded polynomial in $\tau_0$ times fixed scaled jets of $q_0$, so this includes macro radial derivatives at fixed $L$. In particular $K$ is bounded above and below by positive fixed constants.

Relative to $A$ times a macro-only factor, for a radial normal ratio $K$ and critical internal weight $A$, the pure-normal weight change is exactly

$$
\boxed{
-\frac1K\left[
U_{ss}(K_{ss}-K_s/s)+U_{sss}K_s
\right].
}
\tag{34}
$$

Here

$$
K_s=R^{-1}K_Hb,\qquad
K_{ss}-K_s/s=R^{-2}(K_HX+K_{HH}b^2).
\tag{35}
$$

Writing derivatives of $f=f_{L,y}$ with respect to $H$, the potential derivatives in (26) are

$$
\begin{aligned}
U_{ss}&=h_0R^{p-2}(f'b'+f''b^2),\\
U_{sss}&=h_0R^{p-3}(f'b''+3f''bb'+f'''b^3).
\end{aligned}
\tag{36}
$$

After division by $h_0R^{p-4}$, (34) is therefore

$$
-\frac{(f'b'+f''b^2)(K_HX+K_{HH}b^2)
+(f'b''+3f''bb'+f'''b^3)K_Hb}{K}.
\tag{37}
$$

Every term is controlled by $C(\kappa+\delta^2+\beta\eta^3)$. The exact logarithmic identities needed for this estimate and the macro terms are

$$
\begin{aligned}
bb''&=(b/t)(DX+X),\\
Db&=b+tX,\qquad D^2b=b+2tX+tDX,\\
DH&=tb,\qquad D^2H=2tb+t^2X,\\
D^3H&=4tb+4t^2X+t^2DX,\\
D^4H&=8tb+12t^2X+6t^2DX+t^2D^2X.
\end{aligned}
\tag{38}
$$

Since $b/t\le1$, these identities control $b'X$ and $bb''$ without an inverse normal radius. The other terms in (37) contain at least $b^2$ and cost $C\delta^2$.

Macro derivatives of $K(y,H(t))-1$ through order four cost $C\delta^2R^{-j}$: the exact identity $K(y,0)=1$ cancels the constant macro term, and (38) proves $D^jH=O(\delta^2)$ through order four, including the flat start. Also $E_xK=tK_Hb=O(t^2)$ and its first two scaled macro derivatives have the same bound. A macro derivative at fixed $x$ acts on the profile through a bounded angular derivative and $R^{-1}D$; no ordinary unweighted bound on $b''$ is needed.

In particular $|\Delta_yU_s|\le C h_0R^{p-3}[b+t(|X|+|DX|)]$ and $|\nabla_yU_s|\le C h_0R^{p-2}(b+t|X|)$. These bounds remain valid where a flat-start cutoff has unbounded logarithmic derivative relative to its own small value. In the macro Laplacian term they pair with $E_xK/s=K_Hb/R$, giving at most $C h_0R^{p-4}[b^2+tb(|X|+|DX|)]$. The mixed term pairs $\nabla_yU_s/s$ with $\nabla_y(E_xK)=O(R^{-1}[tb+t^2|X|])$, again costing $C h_0R^{p-4}\delta^2$. The other terms use $\nabla_y(U_{ss}-U_s/s)=O(h_0R^{p-3}[\kappa+\delta^2+\beta\eta^3])$ and the already bounded macro jets. Thus the complete mixed weight-change formula, including its macro Laplacian term, costs $C h_0R^{p-4}(\kappa+\delta^2+\beta\eta^3)$.

Finally the passage from the product base $W_0$ to $W_0Q$ adds the cross term $-2\operatorname{Hess}U(\nabla\log Q,\nabla\log K)$. The original ratio has normal gradient $O(s/R^2)$; the new one has radial normal gradient $O(b/R)$ and macro gradient $O(\delta^2/R)$. Using (36) and the bounded mixed Hessian jets, this extra term is $O(h_0R^{p-4}\delta^2)$. Combining (30)–(38) proves the positive compatible adaptive-current estimate throughout the complete normal transition.

## Incompatible tree and parameter order

The ratio of incompatible to compatible weights remains at most $Ct^{9/2}$ because the adaptive factor in (4) is common to every tree. For one incompatible tree factor its unregularized weight as $A_T(x)B_T(y,x)$, where $A_T$ contains all nodes internal to retained blocks. The current expansion retains the favorable term $-(U_s/s)\Delta A_T/A_T$.

The adaptive multiplier only changes the smooth factor to $B_T h_L(q)^{-1/2}$. Its first two scaled derivatives are uniformly bounded: the new normal first derivative costs $b/R$, and its second derivative costs $(|b'|+b^2)/R^2$. The additional contraction with the singular internal gradient is radial and reduces to the Euler derivative,

$$
\nabla_x\log A_T\cdot
\nabla_x\log h_L(q)^{-1/2}
=O\!\left(\frac b{sR}\right)
=O(R^{-2}).
\tag{39}
$$

All older crossing-node contractions are still controlled by laminarity. The incompatible lower bound is therefore

$$
\mathcal R_{W_{p,L,T}}[U_L]
\ge-C h_0R^{p-4}
\left(1+\frac b{t^3}+\frac{|b'|}{t^2}
+\frac{|b''|}{t}+|b'''|\right).
\tag{40}
$$

Its weighted negative contribution is at most $C h_0R^{p-4}(\delta^{9/2}+\delta^{5/2})$ on the ramp, with the usual $C\delta^{9/2}(1+\beta\eta)$ flat-start bound. Shared arbitrarily small internal radii cancel before this estimate.

Choose the logarithmic length first so that the compatible $C\kappa$ loss is small relative to $c_0$, then choose $\delta$ below every geometric margin and every finite $\delta^2,\delta^{5/2},\delta^{9/2}$ budget, then compute $\beta$ and choose $\eta$. This closes one stage with a positive constant uniform in $L$. The parameter choice is finite for every fixed $p<9$ and uniform on compact subintervals below nine.

## Assembly and macro restriction

Apply the preceding floor from stage two through stage $n-1$ on every mass list, using one scalar floor at each stage across the finite family. The join and replacement-point bounds, aggregate normal radiality, and exact earlier-stage contraction from the fixed-rank note depend on the orthogonal geometry and scalar radius replacement, not on degree five. They apply unchanged to degree $p$.

Same-stage corrections vanish on their protected overlaps. Every old plateau persists on a smaller fixed tube. At any point the field is either the old convex field or one convex composition, so the final $\Phi_p$ is convex. Radius inflation and monotonicity keep $c\rho^p\le\Phi_p\le C\rho^p$, and hence its positive homogeneous gauge $q$ is convex. Since $\Psi_L$ is increasing and convex, $\operatorname{Hess}U_L\ge0$.

The final actual macro value on a partition plateau is the old scalar field evaluated at that stage's constant floor. It need not equal the canonical quotient field used before the stage. Its current uses the quotient tree weight multiplied by its own $h_L^{-1/2}$. The plateau calculation above gives that macro-current positivity directly, or by letting the normal radius tend to zero after canceling its compatible internal factor. Later refinements agree with this actual macro field on their protected collars. Thus neither the adaptive weight nor the new degree breaks the required plateau matching.

This completes the induction proving (5), rather than merely a positive isotropic endpoint.

## Product source estimate and moment

Let $M_L=\operatorname{Hess}U_L$ and define the positive current energy with the adaptive weight,

$$
\mathcal E_L[f]
=\int W_{p,L}^2M_L\left(
\nabla(f/W_{p,L}),\nabla(\overline f/W_{p,L})\right)
+\int\mathcal R_{W_{p,L}}[U_L]|f|^2.
\tag{41}
$$

The final protected cluster plateaus kill every sufficiently small cluster-gradient direction, exactly as in the fixed-rank source proof. The added logarithmic derivative is harmless:

$$
\nabla\log W_{p,L}
=\nabla\log w_p+\frac m2\frac{q}{L+q}\frac{\nabla q}{q}.
\tag{42}
$$

Thus $|\nabla U_L\cdot\nabla\log W_{p,L}|\le Ch_L\rho^{p-2}$ and $|M_L\nabla\log W_{p,L}|\le Ch_L\rho^{p-3}$, with the same statements on each actual macro plateau. The coefficient bounds become

$$
M_L^2\le Ch_L\rho^{p-2}M_L,\qquad
|\nabla M_L|\le Ch_L\rho^{p-3},\qquad
\rho^{-p}(\Psi_L')^2/\Psi_L''\le C.
\tag{43}
$$

For $A_L=\tfrac12(\nabla U_L\cdot p+p\cdot\nabla U_L)$ and a complete retained product charge $S$, the source estimates on $\rho\ge R_0$ are

$$
\boxed{
\|\rho^{-p/2}A_Lf\|^2\le C\mathcal E_L[f],\qquad
\|\rho^{-p/2}i[S,A_L]f\|^2
\le CR_0^{-2}\mathcal E_L[f].
}
\tag{44}
$$

The macro current is extended independently of every full retained child variable, so no child spectral projection or inverse child energy occurs. For each finite $L$ its first-order coefficients are bounded. The standard complete product resolvent regularization therefore permits weak matched-source pairing on the form domain. A fixed inner modification adds only a fixed unweighted form error. Collision cutoffs are justified by their codimension and exact normal inactivity on protected plateaus.

For a complete charge-orbit product coefficient with its matched $\langle\rho\rangle^{p/2}$-weighted source, (44) bounds $\mathcal E_L$ uniformly in $L$. Since $h_L\uparrow1$, (5) and Fatou give the center moment

$$
\int\rho^{p-4}|f|^2<\infty.
\tag{45}
$$

Writing $p=4+2s$, this is the $s$-weighted norm for $1/2\le s<5/2$, with required matched source weight $\rho^{2+s}$. The dependence of $W_{p,L}$ on $L$ causes no problem: only its positive mass lower bound is used in Fatou's lemma.

The actual physical source at these stronger weights remains a separate requirement. Equation (45) is not asserted for an arbitrary BFSS eigenvector without that input. The endpoint $p=9$ loses the strictly positive two-center homogeneous constant, so it is also outside the proved claim.
