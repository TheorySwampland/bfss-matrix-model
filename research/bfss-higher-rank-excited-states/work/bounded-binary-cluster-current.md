# Bounded binary cluster current

Date: 2026-10-16. Batch: 052. Status: a uniformly positive bounded-coefficient regularization of the global logarithmic binary potential, using its actual common tree weight. The regularization preserves every complete binary child plateau. The unit [ENTRY](../ENTRY.md) was read in full. Nested retained-pair flattening remains a separate requirement; no unrestricted SU(4) eigenvector moment theorem is claimed. These deductions await independent review.

## Global family

Use the common tree weight $w$ and the specified global potential $\Phi_{\rm bin}$ from [common cluster tree weight](common-cluster-tree-weight.md). Its one-cone profile is the [logarithmic flattening](logarithmic-cluster-flattening.md). Choose the free parameters of that construction once, including the additional finite budgets below. Thus the outer cone width $\delta$ is chosen before the logarithmic ramp and its coefficient $\beta_0$, and the flat-start width $\eta$ is chosen last. This selects a member of the same explicit family; the assertion is not that every earlier illustrative parameter value already satisfies the new budget.

Set

$$
q=(5\Phi_{\rm bin})^{1/5},\qquad
h_N=(1+q/N)^{-4},\qquad
\Psi_N'(u)=u^4(1+u/N)^{-4},\qquad
U_N=\Psi_N(q),\qquad
A_N=\tfrac12(\nabla U_N\cdot p+p\cdot\nabla U_N).
\tag{1}
$$

The additive constant of $\Psi_N$ is immaterial. Since $\Phi_{\rm bin}$ is positive, convex, and homogeneous of degree five, its gauge $q$ is convex and $q\asymp\rho$. Consequently

$$
\operatorname{Hess}U_N
=\frac{4q^3h_N}{1+q/N}\,dq\otimes dq
+q^4h_N\operatorname{Hess}q\ge0.
\tag{2}
$$

At fixed $N$, the first-order coefficients of $A_N$ are bounded. Their derivatives through the order used below satisfy
$|\partial^j\nabla U_N|\le C_jh_N\rho^{4-j}$, $j\le3$, with constants for the final fixed field and independent of $N$.

On a deep binary plateau, $\Phi_{\rm bin}=c r_P^5$, so $q=\kappa r_P$, where $\kappa=(5c)^{1/5}$ is common to the binary partitions. The finite-$N$ vector field is exactly

$$
\nabla U_N
=\frac{\kappa^5r_P^4}{(1+\kappa r_P/N)^4}\,\widehat y_P.
\tag{3}
$$

It differentiates no internal child variable. Hence the entire retained $H_3$, or the entire sum of two retained $H_2$ operators, commutes with it on the corresponding plateau. Rescaling $\Phi_{\rm bin}$ first to make $c=1/5$ gives the usual outer profile with $\kappa=1$.

The result is

$$
\boxed{
\mathcal R_w[U_N]
:=-\frac{\operatorname{div}(\operatorname{Hess}U_N\nabla w)}w
-\frac14\Delta^2U_N
\ge c_*h_N\rho,\qquad N>0,
}
\tag{4}
$$

where $c_*>0$ is fixed. The same common sum of tree weights is used in every region. The proof also retains positive singular-cluster terms, which are useful for the source estimate below.

## Exact isotropic calculation

The common weight has homogeneity $-\alpha$, with $\alpha=(D+1)/2$, and

$$
K(\omega):=-\rho^2\Delta w/w
=10+\frac{45}{4}\rho^2\sum_T\pi_T
\sum_{C\text{ proper in }T}\rho_C^{-2}\ge10.
$$

For any radial vector field $a(\rho)e_\rho$, direct use of this homogeneity gives the dimension-independent identity

$$
\mathcal R_w
=(K+2)\frac a{\rho^3}
-2\frac{a'}{\rho^2}
+\frac{a''}\rho-\frac14a'''.
\tag{5}
$$

Outside the flattened cones, $q=\rho$ and $a=\rho^4h_N$. Write $\tau=\rho/(N+\rho)$. Substitution into (5) yields

$$
\mathcal R_w[U_N]
=\rho h_N\left[K+12\tau-40\tau^2+30\tau^3\right].
\tag{6}
$$

The polynomial

$$
P(\tau)=10+12\tau-40\tau^2+30\tau^3
\tag{7}
$$

has cubic Bernstein coefficients $(10,14,14/3,12)$. Therefore $P\ge14/3$ on $[0,1]$, and (6) retains the whole positive contribution $(K-10)\rho h_N$. This covers all of the isotropic region, including its arbitrarily deep cluster collisions. For two labeled centers there is no nontrivial inner transition, and this calculation is sufficient.

## Compatible plateau

In a flattened binary cone, let $r=|y|$, $s=|x|$, $t=s/r$, and let $d=\dim x$. A compatible tree sum has the exact form

$$
\widetilde w=\rho^{-5}A(x),\qquad
A(\lambda x)=\lambda^{-d/2}A(x),\qquad
\lambda_A=-s^2\Delta_xA/A\ge45/4.
\tag{8}
$$

The symbol $\lambda_A$ is an angular quantity, not an upper-bounded parameter. All estimates below are uniform in it.

For an exactly outer radial field $a(r)e_r$, set $v=r^2/(r^2+s^2)$. Direct differentiation of the root factor gives

$$
\mathcal R_{\widetilde w}
=12\frac a{r^3}
+(45v-35v^2-12)\frac{a'}{r^2}
+(5v-4)\frac{a''}r-\frac14a'''.
\tag{9}
$$

For $a=\kappa^5r^4h_N$, write $z=s^2/(r^2+s^2)$ and $\tau=\kappa r/(N+\kappa r)$. Equation (9) becomes

$$
\boxed{
\frac{\mathcal R_{\widetilde w}[U_N]}{\kappa^5rh_N}
=P(\tau)+20z(1-\tau)(2+5\tau-7z).
}
\tag{10}
$$

The root-factor correction is nonnegative when $z\le2/7$, in particular throughout a cone with $t\le1/8$. Thus the exact compatible plateau has the same positive margin $14/3$ as the product-root model, uniformly in $N$.

## Dimension-free transition identity

For an arbitrary radial two-variable potential $U(r,s)$, first use $w_0=r^{-5}A(x)$. Its exact remainder is

$$
\begin{aligned}
\mathcal R_{w_0}[U]={}&12\frac{U_r}{r^3}
+(\lambda_A+3/4)\frac{U_s}{s^3}
-\tfrac14(\partial_r^2+\partial_s^2)^2U\\
&+\frac{U_{rrr}+U_{rss}}r
+\frac{U_{rrs}+U_{sss}}{2s}
-2\frac{U_{rr}}{r^2}
-\frac{3U_{ss}}{4s^2}
-\frac{U_{rs}}{rs}.
\end{aligned}
\tag{11}
$$

The internal dimension cancels because the homogeneity of $A$ is $-d/2$. Equivalently, after both radial half-density transformations the relevant radial ground-state factor is $r^{-1}s^{-1/2}$, and its internal angular contribution is isolated in $\lambda_A$.

The replacement of $r^{-5}$ by $\rho^{-5}$ is also dimension independent. With $S=1+t^2$, the exact difference is

$$
\begin{aligned}
\mathcal R_{\widetilde w}[U]-\mathcal R_{w_0}[U]
={}&-\frac{5t^2(2t^2-5)}{r^2S^2}U_{rr}
-\frac{5t(5-9t^2)}{r^2S^2}U_{rs}
-\frac{35t^2}{r^2S^2}U_{ss}\\
&-\frac{5t^2}{rS}(U_{rrr}+U_{rss})
+\frac{5t}{rS}(U_{rrs}+U_{sss}).
\end{aligned}
\tag{12}
$$

Equations (11)–(12) are used for the actual logarithmic profile. In particular, the earlier separable-profile regularization is not substituted for this calculation.

The independent algebraic representation in [gauge composition current](gauge-composition-current.md) gives the general chain rule and rational cutoff polynomial for the same composition. The direct radial calculation below also keeps the internal singular term visible.

## Logarithmic ramp

On the slow ramp write $\Phi=r^5F(t)$, $b=F'$, $g=(5F)^{1/5}$, $q=rg$, $v=b/t$, and $\tau=q/(N+q)$. The fixed profile satisfies

$$
F\ge59/320,\quad b\le2t,\quad
1\le m=\frac{d\log b}{d\log t}\le4,\quad
|\dot m|,|\ddot m|\le1.
\tag{13}
$$

The inner part of (11) is

$$
I_N=(\lambda_A+3/4)U_s/s^3
-3U_{ss}/(4s^2)+U_{sss}/(2s)-U_{ssss}/4.
$$

Set $B=5F$. Direct differentiation of $U_N=\Psi_N(rg)$ gives the exact formula

$$
\begin{aligned}
\frac{I_N}{rh_N}={}&I
+\frac{\tau v^2}{B}(7m^2-10m+3+4\dot m)\\
&+\frac{(1-3m)(8\tau+10\tau^2)t^2v^3}{B^2}
+\frac{(36\tau+60\tau^2+30\tau^3)t^4v^4}{B^3},\\
I={}&\frac b{4t^3}
\left[4\lambda_A+(3-m)(m-1)^2
+(5-3m)\dot m-\ddot m\right].
\end{aligned}
\tag{14}
$$

In particular the angular term is exactly $\lambda_A b/t^3$; it is never estimated in absolute value. The three composition corrections in (14) are bounded below by $-24v$ for $t\le1/8$. For the first term use $7m^2-10m+3\ge0$ and $v^2\le2v$. The second costs at most $792v/(64B^2)$, and the last is nonnegative. Also

$$
I\ge(\lambda_A-17/4)b/t^3
\ge(\lambda_A/2+11/8)b/t^3.
\tag{15}
$$

The remaining mixed, outer, and root-factor terms have a finite uniform variation budget. Freeze $g$ at its value at the point under consideration. Its outer and root contribution is then exactly

$$
5F\left[P(\tau)+20z(1-\tau)(2+5\tau-7z)\right],
\qquad z=t^2/(1+t^2).
$$

All deviations from this frozen expression, after removing $I_N$, are bounded by $C_{
\rm var}v$ in the normalization $rh_N$. One explicit finite recipe is to substitute

$$
b=tv,\quad b'=mv,\quad
b''=(m^2-m+\dot m)v/t,\quad
b'''=[m(m-1)(m-2)+3(m-1)\dot m+\ddot m]v/t^2
$$

into (11)–(12), subtract the frozen expression and $I_N$, divide by $v$, and take the absolute supremum over
$0\le t\le1/8$, $59/320\le F\le1$, $0\le v\le2$, $1\le m\le4$, $|\dot m|,|\ddot m|\le1$, $0\le\tau\le1$.
This is a finite compact jet budget. The quotient extends continuously to $v=0$ and $t=0$: the only four-inner-derivative singular term has already been removed in (14), while

$$
\frac{U_{rs}}{h_Nr^3}=O(tv),\quad
\frac{U_{ss}}{h_Nr^3}=O(v),\quad
\frac{U_{rss}}{h_Nr^2}=O(v),\quad
\frac{U_{rrs}}{h_Nr^2}=O(tv),\quad
\frac{U_{sss}}{h_Nr^2}=O(v/t).
$$

In (12), the last estimate is multiplied by $t$. The mixed terms in (11) have the same cancellation. For the cutoff endpoint, $h^{(j)}/h=(-1)^j(4)_j\tau^j/q^j$, so there is no divergent $N$ denominator after this normalization.

Let $C_{\rm ramp}$ include $24$ and this finite variation budget. Choose

$$
\delta\le1/8,\qquad \delta^2C_{\rm ramp}\le3/8.
\tag{16}
$$

Then (10), (14), and (15) give throughout the slow ramp

$$
\frac{\mathcal R_{\widetilde w}[U_N]}{rh_N}
\ge\frac{14}3(5F)+(\lambda_A/2+1)b/t^3
\ge4+(\lambda_A/2+1)b/t^3.
\tag{17}
$$

The bound is uniform in $N$, in the internal angular function, and in all smaller cluster radii.

## Flat start

Write the flat-start profile as
$F=F_0+\beta_0\eta^5H(t/\eta)$ and let $e=\beta_0\eta\le1$. On its switching interval $t=\eta z$, $1\le z\le2$, the four relevant jets are

$$
\begin{aligned}
b&=e\eta^3z^4\theta,\\
b'&=e\eta^2(4z^3\theta+z^4\theta'),\\
b''&=e\eta(12z^2\theta+8z^3\theta'+z^4\theta''),\\
b'''&=e(24z\theta+36z^2\theta'+12z^3\theta''+z^4\theta''').
\end{aligned}
\tag{18}
$$

In (11), the $\lambda_A$ contribution is still exactly $\lambda_A b/t^3$ after division by $rh_N$. Subtract it and the frozen-$F$ plateau expression in (10). The remaining normalized expression is bounded in absolute value by
$C_{\rm flat}e$, uniformly in $N$. Indeed each possible inner cost $b'''$, $b''/t$, $b'/t^2$, or $b/t^3$ is $O_\theta(e)$ by (18); mixed terms have extra factors of $\eta$. Products introduced by composition are no larger because $e\le1$ and $F$ stays bounded away from zero.

A precise constant is the supremum of the resulting quotient by $e$ on the compact set $0\le\eta\le1/4$, $0\le e\le1$, $1\le z\le2$, $59/320\le F_0\le1$, and $0\le\tau\le1$. The preceding jet bounds show continuous extension at $e=0$ and $\eta=0$. Only the fixed derivatives of $\theta$ through order three occur. Thus this is a finite analytic budget, not an assumption about a limiting flat profile.

Choose $\eta$ to satisfy the original flat-start constraints and additionally

$$
\beta_0\eta C_{\rm flat}\le1,\qquad \beta_0\eta\le1.
\tag{19}
$$

The frozen mass term is at least $(14/3)(59/64)>4$, so

$$
\frac{\mathcal R_{\widetilde w}[U_N]}{rh_N}
\ge3+\lambda_A b/t^3
\tag{20}
$$

on the flat-start switch. On its exact plateau, (10) applies directly. Equations (17) and (20) prove compatible positivity through the full bounded interpolation, while retaining at least half the internal Laplacian term.

## Incompatible tree

The suppression of incompatible weights is unchanged: their total fraction is at most $Ct^{9/2}$. What must also be checked is their differentiated remainder at finite $N$.

For one such tree write $w_T=A_0(x)B_0(x,y)$, where $A_0$ contains all within-block nodes and $B_0$ contains the root and crossing nodes. Its forest identities remain

$$
\Delta A_0/A_0=-\frac{45}{4}\sum_{C\text{ within}}\rho_C^{-2},
\quad x\cdot\nabla A_0=-\gamma A_0,
\quad x^TD^2A_0x=\gamma(\gamma+1)A_0,
$$

with $\gamma=9k/2$. Also $|D^jB_0|\le Cr^{-j}B_0$ for $j\le2$ and $\nabla\log A_0\cdot\nabla\log B_0=O(r^{-2})$ by the exact laminar contraction. These statements do not bound a deep internal gradient separately.

For any radial $U$, put $\beta=U_s/s$, $g=U_{ss}-\beta$, $j=U_{sr}$, and $D_U=\Delta U$. The exact expansion is

$$
\begin{aligned}
\mathcal R_{A_0B_0}[U]={}&-\beta\frac{\Delta A_0}{A_0}
-\frac{\gamma(\gamma+1)g}{s^2}
+\frac{\gamma\partial_sD_U}s
-2\beta\nabla\log A_0\cdot\nabla\log B_0\\
&+\frac{2\gamma g}s\partial_s\log B_0
+\frac{2\gamma j}s\partial_r\log B_0
+\mathcal R_{B_0}[U].
\end{aligned}
\tag{21}
$$

For the regularized potential, the inner tangential coefficient is exactly

$$
\beta=\frac{(U_N)_s}s=h_Nr^3b/t\ge0,
\qquad
\nabla U_N=h_N\nabla\Phi_{\rm bin}.
\tag{22}
$$

Thus the full singular forest term in (21) is favorable. All other derivatives of $A_0$ have already reduced to its Euler identities or the bounded laminar contraction. On the slow ramp, the profile bounds and the cutoff derivative ratios used above give

$$
\mathcal R_{w_T}[U_N]
\ge\frac{45}{4}h_Nr^3\frac bt
\sum_{C\text{ within}}\rho_C^{-2}
-Crh_N(1+b/t^3).
\tag{23}
$$

To see the finite-$N$ bound, differentiate $\nabla U_N=h_N\nabla\Phi$ through order three in (21). The existing losses are $b/t^3$, $|b'|/t^2$, $|b''|/t$, and $|b'''|$. They are all $O(b/t^3)$ on the ramp. Every extra composition product contains derivatives of $F$ divided only by a positive power of $F$; using $b\le2t$ reduces these products to the same bound. The ratios $h^{(j)}/h$ are uniformly bounded after the indicated powers of $q$ have been removed. No smaller cluster radius enters these estimates.

On the flat-start switch, (18) instead bounds the last negative term by $Crh_N(1+\beta_0\eta)$; on the exact plateau it is $Crh_N$. Constants here depend only on the finite tree geometry and the fixed cutoff jets.

Average (23) with the same $\pi_T=c_Tw_T/w$. The negative incompatible contribution on the ramp is at most

$$
Crh_N(t^{9/2}+bt^{3/2})
\le Crh_N(t^{9/2}+2t^{5/2}),
\tag{24}
$$

and the flat-start cost is $O(t^{9/2})rh_N$. Choose $\delta$ small enough also for these finite losses and the compatible weight fraction, before constructing the ramp and choosing $\eta$. Combining (17), (20), and (23) proves (4) on every binary cone. Since those cones are disjoint and their profiles equal the isotropic field to all orders at their boundaries, (6) completes the global proof.

More precisely, on a cone one retains

$$
\mathcal R_w[U_N]
\ge c_*h_N\rho
+\frac{45}{8}h_Nr^3\frac bt
\sum_T\pi_T\sum_{C\text{ within the binary blocks}}\rho_C^{-2}.
\tag{25}
$$

All bounds are uniform when shared internal radii vanish. The collision sets can be removed by shrinking cutoffs, as in the common-tree construction: their codimension is at least nine, and at fixed $N$ the Hessian is bounded on a compact set away from the total origin. This extends the compact-test current inequality across collisions without presupposing a boundary trace of the singular weight.

## Current and source domain

Let $M_N=\operatorname{Hess}U_N$ and use the full positive energy

$$
\mathcal E_N[f]
=\int w^2M_N\left(\nabla\frac fw,\nabla\frac{\overline f}w\right)
+\int\mathcal R_w[U_N]|f|^2.
\tag{26}
$$

It equals the free current on compact tests and is at least $c_*\int h_N\rho|f|^2$. For a fixed exterior cutoff $\rho\ge R_0$, the relevant coefficient estimates are

$$
\|\rho^{-5/2}A_Nf\|^2\le C\mathcal E_N[f],\qquad
\|\rho^{-5/2}i[S,A_N]f\|^2
\le CR_0^{-2}\mathcal E_N[f],
\tag{27}
$$

where $S$ is a product charge whose center square is $-\Delta_Z/2$. The constants may depend on the final fixed profile, but not on $N$.

For the first estimate, use $(\Psi_N')^2/(\rho^5\Psi_N'')\le C$, together with (2). The extra derivative of $w$ is harmless: in the isotropic region it is an exact homogeneity contraction; in a binary cone each within-tree factor contributes through $x\cdot\nabla\log A_0=-\gamma$, while crossing factors have derivatives $O(r^{-1})$. Thus $|\nabla U_N\cdot\nabla\log w|\le Ch_N\rho^3$.

For the second estimate, $M_N^2\le Ch_N\rho^3M_N$ and $|\nabla M_N|\le Ch_N\rho^2$ control the derivative and scalar coefficients. The only additional issue is $M_N\nabla\log w$. In a binary cone, split each within-tree gradient into its radial part $-\gamma e_s/s$ and its tangential part. The latter is multiplied exactly by $h_Nr^3b/t$; its squared singularity is controlled by (25). The radial part is bounded by $C/r$ wherever the internal coefficient is active, since the final flat-start scale is fixed; on the deeper plateau that coefficient and its mixed block vanish exactly. Crossing factors are again $O(r^{-1})$. Jensen's inequality passes these tree estimates to the logarithmic derivative of the sum. In the isotropic region, the positive cluster term in (6) gives the same control. These observations prove (27); no deep radius is replaced by the outer radius.

A smooth modification inside one fixed ball adds only an unweighted product-form error, uniformly in $N$. At fixed $N$, bounded coefficients make the weak two-column charge identity applicable without assuming a spatial first moment. Therefore the source-pairing argument in [exact child outer current](exact-child-outer-current.md), with the estimates (27), gives a uniform bound on $\mathcal E_N$ whenever the matched coefficient has the complete $5/2$-weighted charge source. Fatou's lemma then gives its first center moment, since $h_N\uparrow1$.

This last implication is a product-coefficient statement. Ordinary conic source terms still require their actual matched current identity. More importantly, $\Phi_{\rm bin}$ has not yet been flattened along every nested retained-pair direction in a $211$ chart. The present proof closes the bounded regularization and source-domain step for the actual binary field; it does not remove that separate geometric obstruction.
