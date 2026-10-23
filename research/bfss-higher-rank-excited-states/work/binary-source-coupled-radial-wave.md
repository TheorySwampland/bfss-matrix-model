# Binary source coupled radial wave

Date: 2026-10-23. Batch: 088. Status: an exact forced reduction of the actual scalar-reference observation hierarchy to two coupled radial equations with the same effective dimension, and a smooth auxiliary wave realization of its homogeneous Taylor rows. This identifies a concrete mechanism for studying the completed graph $T_0q_n=r_n$. It does not establish closability, an adjoint-domain estimate, or exhaustive physical source observation.

The unit [ENTRY](../ENTRY.md) was read fully. Inputs are the literal scalar equation and ordered recurrence in [source observation module](binary-source-observation-module.md), the full forcing in [source potential return](binary-source-potential-return.md), and the completed graph specified in [all-order nonclosure](binary-source-all-order-nonclosure.md). The earlier finite-order result is used without another calculation or audit.

## Exact scalar equation

Fix $h>0$ and the energy $E$. Write $t=h^2$ and retain the original shape operator and potential,

$$
A=-\frac t2(\partial_R^2+\partial_C^2)+2\sqrt2R-E,\qquad
\delta(x)=\sqrt{a_+^2+\tfrac32x}
+\sqrt{a_-^2+\tfrac32x}-a_+-a_-,
$$
$$
a_\pm=R/\sqrt2\pm\sqrt{3/2}\,C,\qquad x=s^2.
\tag{1}
$$

The notation $\delta(x)$ retains its full $(R,C)$ dependence. On the fixed regular chart, $a_\pm$ are positive. The derivative below is with respect to $x$:

$$
\delta_x(x)=\frac34\left[
(a_+^2+\tfrac32x)^{-1/2}
+(a_-^2+\tfrac32x)^{-1/2}\right].
\tag{2}
$$

For the two actual harmonic contractions, set

$$
u_l(s)=s^l v_l(x),\qquad F_l(s)=s^l f_l(x),\qquad l=5,7.
\tag{3}
$$

Here $F_l$ is the corresponding component of the complete scalar-reference forcing. It includes the retained occupation and matrix couplings, axis and density terms, fixed filters, physical fast complement and collar/Cauchy terms already specified in the input notes. No component is set to zero for an actual eigenfield.

Since the normal dimension is eight,

$$
s^{-l}\mathscr L_l(s^lv_l)=4\left[xv_l''+(l+4)v_l'\right].
$$

Define the shape-operator-valued radial expression

$$
L_b=A+\delta(x)-2t\left(x\partial_x^2+b\partial_x\right).
\tag{4}
$$

The exact pair is therefore $L_9v_5=f_5$, $L_{11}v_7=f_7$. These identities may be read distributionally away from $x=0$; Taylor statements require the actual indicated regularity at zero.

## Common radial equation

Introduce

$$
\boxed{z=v_5+xv_7,\qquad
w=v_5'+(x\partial_x+10)v_7.}
\tag{5}
$$

For the uncut contractions, the radial combination is exactly

$$
(\mathsf T-5)Gu_5+(\mathsf T+13)Gu_7=2s^7Gw,
\qquad \mathsf T=s\partial_s,
\tag{6}
$$

where $Gv=\langle g,v\rangle$ uses the unchanged compact Gaussian/odd-Hermite shape row. On the original normal cutoff plateau, the source therefore observes $Gw$. The full cut expression retains its exact collar term:

$$
\mathscr D(\kappa Gu_5,\kappa Gu_7)
=2s^7\kappa Gw+s^6\kappa'(s)Gz.
$$

The Taylor hierarchy is taken where $\kappa=1$; no collar observation is discarded outside that neighborhood.

The pair (5) satisfies

$$
\boxed{
\begin{aligned}
L_{10}z&=f_z-2tw,& f_z&=f_5+xf_7,\\
L_{10}w&=f_w-\delta_x(x)z,&
f_w&=f_5'+(x\partial_x+10)f_7.
\end{aligned}}
\tag{7}
$$

For the first line, $L_{10}v_5=f_5-2tv_5'$ and $L_{10}(xv_7)=xf_7-2t(xv_7'+10v_7)$. For the second line, the exact identities

$$
L_{10}v_5'=\partial_x(L_9v_5)-\delta_xv_5,\qquad
L_{10}(x\partial_x+10)v_7
=(x\partial_x+10)L_{11}v_7-x\delta_xv_7
$$

give (7). Tangential derivatives remain inside $A$ in the same order; no shape multiplier is commuted through the preparation or through $A$.

This is an equivalent coupled system, with explicit inverse

$$
\boxed{v_7=\frac{w-z'}9,\qquad v_5=z-xv_7.}
\tag{8}
$$

Indeed differentiating the first line of (7), subtracting it from the second, and using $f_w-f_z'=9f_7$ gives $L_{11}(w-z')=9f_7$. The remaining equation recovers $L_9v_5=f_5$. The equivalence keeps the original two regular initial shape data; it introduces no freely chosen extra Cauchy datum.

If $v_l(0)=c_l$ and $d=Ac_5+180t\,c_7$, then the first original equation at $x=0$ gives

$$
z(0)=c_5,\qquad
w(0)=\frac{d-f_5(0)}{18t}.
\tag{9}
$$

The forcing correction in (9) is necessary.

## Exact infinite jet

Retain the ordered polynomials and forcing combinations from the observation module:

$$
\Delta_{l,n}=(2t)^n n!(l+4)_n,\qquad
v_{l,n}=\frac{P_{l,n}c_l-F_{l,n}}{\Delta_{l,n}},
$$
$$
q_n=P_{7,n}^*g,\qquad
r_n=(P_{5,n+1}-P_{7,n}A)^*g,\qquad
R_{n+1}=F_{5,n+1}+180tF_{7,n}.
\tag{10}
$$

The coefficient of $x^n$ in $w$ is $(n+1)v_{5,n+1}+(n+10)v_{7,n}$. Since

$$
\frac{(n+1)\Delta_{7,n}}{\Delta_{5,n+1}}
=\frac{n+10}{180t},
$$

its actual observed coefficient is

$$
\boxed{
[x^n]Gw=
\frac{n+10}{180t\,\Delta_{7,n}}
\left(\langle q_n,d\rangle+\langle r_n,c_5\rangle
-\langle g,R_{n+1}\rangle\right).
}
\tag{11}
$$

Equation (11) holds at each available Taylor order. It identifies the entire previously defined row hierarchy with one specified observation of the coupled system. It does not assert convergence of a Taylor series.

## Auxiliary wave realization

For the homogeneous scalar-reference problem only, the coefficients in (1) can also be evaluated at $x=-\tau^2$. Choose a compact regular shape neighborhood containing the support of $g$, and take $\tau_*>0$ small enough that $a_\pm^2-\tfrac32\tau^2$ stay positive there. Define a new real auxiliary problem with $Z(\tau)=z(-\tau^2)$ and $W(\tau)=w(-\tau^2)$ understood as formal notation for this coefficient substitution, not as an analytic continuation of an unknown smooth physical field.

The regular auxiliary equations are

$$
\boxed{
\begin{aligned}
D_{20}Z+\frac2t[A+\delta(-\tau^2)]Z&=-4W,\\
D_{20}W+\frac2t[A+\delta(-\tau^2)]W
&=-\frac2t\delta_x(-\tau^2)Z,
\end{aligned}
\qquad
D_{20}=\partial_\tau^2+\frac{19}{\tau}\partial_\tau.
}
\tag{12}
$$

Their regular initial data are $Z(0)=c_5$, $W(0)=d/(18t)$ and vanishing first $\tau$ derivatives. The label 20 records this radial differential expression; it introduces no additional physical dimension into the BFSS model.

There is a direct fixed-chart smooth realization. On a slightly larger bounded regular shape region, impose an auxiliary Dirichlet boundary and take smooth compactly supported initial data. Put $Y=(Z,W)$. The principal equation is

$$
Y_{\tau\tau}+\frac{19}{\tau}Y_\tau-\Delta_{R,C}Y
+\mathsf V(\tau,R,C)Y=0,
$$
$$
\mathsf V=
\begin{pmatrix}
2(2\sqrt2R-E+\delta(-\tau^2))/t&4\\
2\delta_x(-\tau^2)/t&2(2\sqrt2R-E+\delta(-\tau^2))/t
\end{pmatrix}.
\tag{13}
$$

All entries and their fixed finite derivatives are bounded on this region for $0\le\tau\le\tau_*$. For the energy $\mathcal E=\|Y_\tau\|^2+\|\nabla Y\|^2+\|Y\|^2$, the equation gives

$$
\mathcal E'(\tau)
+\frac{38}{\tau}\|Y_\tau\|^2
\le C_{h,E,\mathrm{chart}}\mathcal E(\tau).
\tag{14}
$$

No symmetry of the off-diagonal matrix is needed for this estimate. Finite-dimensional regular-singular approximations, the integral identity $(\tau^{19}Y_\tau)'=\tau^{19}(\Delta Y-\mathsf VY)$ and (14) give the regular solution. Commuting fixed spatial derivatives gives the corresponding smooth estimates; the coefficients are even in $\tau$, so the regular solution is smooth and even at zero. Before the finite propagation cone reaches the auxiliary boundary, the result is independent of that boundary. This is a local scalar-reference construction, not a new physical boundary condition or a change of the original source.

The homogeneous observed jet is exactly

$$
\boxed{
\left.\partial_\tau^{2n}GW(\tau)\right|_{\tau=0}
=(-1)^n(2n)!\frac{n+10}{180t\,\Delta_{7,n}}
\left(\langle q_n,d\rangle+\langle r_n,c_5\rangle\right).
}
\tag{15}
$$

This supplies a smooth family realizing all the exact row pairings simultaneously.

## Limit of the mechanism

The estimate (14) controls the auxiliary solution and each fixed differentiated problem with its required initial graph. It does not control arbitrary linear combinations of the derivatives in (15) by the norm of the corresponding combination of $q_n$. In particular it does not prove

$$
\left|\sum_{n=0}^N a_n\langle r_n,c_5\rangle\right|
\le C_{c_5}\left\|\sum_{n=0}^N a_nq_n\right\|
\quad\text{uniformly in }N\text{ and the coefficients}.
\tag{16}
$$

For the actual graph $T_0q_n=r_n$, (16) is the missing adjoint-domain bound. Neither the smooth wave energy nor the rational plateau argument from the finite-order note establishes it. The latter does not control sequences concentrating in the literal cutoff transition.

The compact preparation is smooth, and no analytic-vector estimate for the actual auxiliary observation has been proved. Consequently its full zero-time jet cannot simply be identified with the observation on an interval. Smoothness alone does not justify that implication. This note does not construct a nonzero flat observation for this system, nor an invisible scalar solution.

The concrete advance is the exact forced equivalence (7)–(9), the full jet identity (11), and the smooth auxiliary realization (12)–(15). The attempt to deduce a completed-graph theorem from that realization stops at the missing bound (16). Closability, the actual adjoint domain and vertical limits remain unresolved. The complete physical forcing, nonunitary filters, normal collar and global eigenfield domain remain separate from this auxiliary homogeneous problem.
