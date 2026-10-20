# Actual incoming critical tail variation

Date: 2026-10-20. Batch: 068. The unit [ENTRY](../ENTRY.md) was reread in full during this batch.

This note proves the actual incoming-tail derivative statement needed after the incoming intermediate bridge. It uses the exact symplectic inverse of the backward tail map. The growing ordinary action derivatives at the outer section are retained throughout. The output keeps the original child angle and is then expressed in the exact target gain-center coordinate.

The accepted inputs are the actual outward-tail variation argument in the [batch-067 tail note](anisotropic-critical-tail-variation.md), the exact frozen estimate in the [incoming frozen-tail note](anisotropic-critical-frozen-incoming-tail.md), and the exact canonical section construction in the [canonical-section note](anisotropic-critical-canonical-section.md). Only their composition and the new inverse derivative estimate are proved here.

## Scale and incoming tangent

Work on the stable side before one high resonance, with

$$
\kappa=\widehat\kappa_n,\qquad
v\asymp\kappa^2,\qquad
d=r_n-r,\qquad
m=M\kappa,\qquad
h=\kappa^{3/4}.
\tag{1}
$$

Fix a sufficiently large \(M\), then take \(n\) sufficiently large. The scalar values lie in positive compact sets, with physical speed \(s/v\) bounded above and bounded away from zero. A constant or polynomial carrying the subscript \(M\) may depend on this fixed \(M\); constants in a displayed \(O(M^{-j})\) do not.

At either intrinsic section use the exact canonical coordinates

$$
p=(\iota,k),\qquad q=(\theta,B),\qquad
\iota=I_{\rm f}/v^2,\qquad
k=(K_{\rm f}-K_H)/v^2,
$$

$$
\omega_{\rm section}
=v^2(d\iota\wedge d\theta+dk\wedge dB).
\tag{2}
$$

Here \(I_{\rm f}\) is twice the physical metric action to leading order, \(\theta\) is the clockwise metric phase with its exact canonical correction, and \(B\) is the completed child angle. The exact completion and the short actual transport defining this chart are those of the canonical-section note. In particular this is a canonical chart of the actual fixed energy section.

Let \(\epsilon_n=e^{-\gamma n}\), where
\(3\pi/4<\gamma<\pi\). For a tangent at the outer section \(d=h\), suppose a nonnegative number \(N\) satisfies

$$
\begin{aligned}
|\delta\iota_h|&\le C(1+E_n/h^3)N,\\
|\delta k_h|&\le C(1+E_n/h^2)N,\\
v|\delta\theta_h|+v|\delta B_h|&\le CN,
\end{aligned}
\qquad E_n=P(n)\epsilon_n.
\tag{3}
$$

The polynomial \(P\) can be enlarged finitely many times below. The inequalities are homogeneous in the tangent; they apply separately to every source column. In particular a small original-child source column retains its small value of \(N\).

The exact endpoint conversion from the incoming bridge to (2) preserves (3). Its distinct exponents are essential: the energy identity gives
\(\delta k=-(2c/\omega_c)\delta c-(\Omega_{\rm f}/\omega_c)\delta\iota+\cdots\), with \(\Omega_{\rm f}=O(h)\). It therefore converts the bridge's speed bound \(1+E_n/h^2\), and not its action bound \(1+E_n/h^3\), into the child-action bound.

## Result

The actual incoming flow from \(h\) to \(m\) has the following tangent block:

$$
\boxed{
\begin{aligned}
v\delta\theta_m
&=a_{n,M}\,v\delta\theta_h+o_n(1)N,\\
v\delta B_m
&=v\delta B_h+b_{n,M}\,v\delta\theta_h+o_n(1)N,\\
v\delta\iota_m
&=g_{n,M}\,v\delta\theta_h+o_n(1)N,\\
v\delta c_m&=o_n(1)N,
\end{aligned}}
\tag{4}
$$

where \(c=s/v\), all small terms are uniform on the compact tube at fixed \(M\), and

$$
a_{n,M}=1+O(M^{-3})+o_n(1),\qquad
b_{n,M}=O(M^{-1})+o_n(1),\qquad
g_{n,M}=O(M^{-3})+o_n(1).
\tag{5}
$$

The same statement holds with the canonical variables replaced by the physical clockwise metric phase, original child angle, and normalized metric action. The factor two between the two actions merely changes \(g_{n,M}\) by a fixed factor.

This is a weighted statement. It does not bound the ordinary output action derivative uniformly: its phase contribution can have size \(1/(M^3v)\).

## Backward actual tail

Consider the actual map \(F:m\longrightarrow h\), obtained by following the positive-speed physical orbit backward. It is the inverse of the incoming map under consideration. The stable-tail existence argument applies on this side as well: on a shrinking tail the physical speed changes by a relative \(O(h)\), so the positive speed margin persists, and the transverse action stays comparable to its input value.

Here are the changes of sign in the batch-067 argument. Put

$$
H(d)=Q_n(r_n-d)^{1/2},\qquad
\Omega(d)=-\omega_n(r_n-d)>0.
$$

In increasing \(d\), the frozen transverse equation is

$$
U_d=[\lambda_0\Omega(d)\mathsf J+H_dH^{-1}]U,\qquad
\lambda_0=a_0^2/s_0,
\tag{6}
$$

whereas the leading original child clock has
\(\beta_d=-2\alpha\lambda_0\). The exact equations have the same metric connection bounds as on the right tail. The nonzero-child Fourier reduction has the operator with child term \(-2\alpha\partial_\beta\); its denominators still stay separated from zero since \(\Omega=O(h)\). All radial and child-clock inequalities used in the outward proof are absolute inequalities. Reversing the direction changes their signed identities and leaves their bounds unchanged.

More explicitly, with bounded source coordinates
\((c_0,\iota_0,\theta_0,B_0)\), use

$$
\Phi_0(d)=\lambda_0\int_m^d\Omega(t)\,dt,\qquad
V(d)=R(-\Phi_0(d))U(d)/\sqrt{I_0}.
\tag{7}
$$

The finite bootstrap norms are the same as in the outward proof: the \(C^1\) norm of \(V\), the derivative of the relative corrected-speed change divided by \(d\), and \(v|D\beta|/(d+v)\). The metric-frame frozen propagator is uniformly \(C^1\) by the exact integration by parts in that proof. The mean-zero child gauge, the corrected radial equation, and the skew dispersion remainder give, with the same signs replaced as above,

$$
\begin{aligned}
K_p&\le C(1+K_V)+\eta_n K_p+
(C/M+C/n+\eta_n)K_\beta,\\
K_\beta&\le C+ChK_p+CnhK_\beta+P(n)h^2K_V,\\
K_V&\le C_M+C_M\eta_n(1+K_V+K_p+K_\beta),
\end{aligned}
\tag{8}
$$

where one may take

$$
\eta_n=P_M(n)\left[
h+\frac{h^3}{v}
+\kappa\left(1+\log\frac hm\right)+v
\right]\longrightarrow0.
\tag{9}
$$

The \(C/M\) term in the first line is multiplied by \(h\) upon substitution from the second line. First solve the first two inequalities in terms of \(1+K_V\), then absorb \(\eta_n K_V\) in the third. This proves the same actual comparison on the backward tail:

$$
\|V-V_{\rm fr}\|_{C^1}\le C_M\eta_n,\qquad
\|c(d)-c_0\|_{C^1}\le P_M(n)d.
\tag{10}
$$

The physical-speed version of the second inequality follows by undoing the exact radial virial correction, just as in the outward proof. The mixed canonical endpoint corrections are smaller than the displayed bounds.

No new infinite-time estimate is involved in (8)–(10): these are finite actual first-hitting maps. The reflected proof differentiates the actual child clock and the actual intrinsic section.

## Forward Jacobian block

Write the exact Jacobian of \(F\) in the order \((p,q)\):

$$
DF=
\begin{pmatrix}
A&\mathcal B\\
C&D
\end{pmatrix}.
\tag{11}
$$

The estimates needed for the inverse are

$$
\boxed{
A=
\begin{pmatrix}
1+O(M^{-3})+o_n(1)&O(M^{-1})+o_n(1)\\
O(P_M(n)h)&1+O(P_M(n)h)
\end{pmatrix},
}
\tag{12}
$$

$$
\boxed{
\mathcal B=
\begin{pmatrix}
O(M^{-3})+o_n(1)&o_n(1)\\
O(P_M(n)h)&O(P_M(n)h)
\end{pmatrix},
}
\tag{13}
$$

$$
\boxed{
|C|\le \frac{P_M(n)}v
\begin{pmatrix}h^3&h^2\\h^2&h\end{pmatrix},
\qquad
|D|\le P_M(n)(1+h^2/v).
}
\tag{14}
$$

The absolute value of a matrix in (14) is entrywise. These estimates are for the exact canonical coordinates, not a noncanonical physical-action chart.

### Metric-action row

Use the fixed anchor \(d_*\) and \(\Xi(d)\) in the frozen incoming-tail note. Its inverse renormalized transfer satisfies

$$
T^{-1}=I+O(M^{-3})+o_n(1),\qquad
\partial_{\log\lambda}T^{-1}=O(M^{-1})+o_n(1).
\tag{15}
$$

The source-anchored transfer in (7) differs by conjugation with \(R(\lambda_0\Xi(m))\). Since \(\lambda_0\Xi(m)=O(M^2)\), its speed derivative still has size \(O(M^{-1})+o_n(1)\): the additional commutator has size \(M^2O(M^{-3})\). Thus its metric gain \(G\) satisfies

$$
G=1+O(M^{-3})+o_n(1),\qquad
G_{\theta_0}=O(M^{-3})+o_n(1),\qquad
G_{c_0}=O(M^{-1})+o_n(1).
\tag{16}
$$

There is no explicit frozen child-phase dependence. The frozen dependence on the source amplitude is covered by the exact energy derivatives.

The physical-speed derivatives in the canonical source chart are

$$
(c_0)_{\iota_0}=O(m+P(n)v^2),\qquad
(c_0)_{k_0}=O(1),\qquad
(c_0)_{\theta_0},(c_0)_{B_0}=O(P(n)v^2).
\tag{17}
$$

These are the energy cancellation established in the canonical-section note. Combining \(\iota_h=\iota_0G+o_{C^1}(1)\), (10), (16), and (17) proves the first row of (12) and (13).

The canonical action differs from twice the metric action by a relative \(O_{C^1}(P(n)v^2L(d))\), where \(L(d)=1+\kappa/d^2\). Even after the output clock derivatives in (14) are included, this endpoint change contributes \(o_n(1)\) to this row. The estimates below also justify that statement directly without a bounded weighted-equivalence assumption.

### Folded child-action row

The exact physical-speed energy identity on a fixed section is

$$
c^2+\frac{H_c(K_H+v^2k)-H_c(K_H)}{v^2}
+\Omega_{\rm f}(e,K_H+v^2k)\iota
+\frac{R_4}{v^2}=0,
\tag{18}
$$

where \(\Omega_{\rm f}=O(d)\) and \(R_4=O(P(n)v^4)\). On an intrinsic section the short actual transport changes \(c\) only by \(O_{C^1}(P(n)v^2)\).

Subtract (18) at \(m\) and \(h\). Equation (10), the bounded action derivatives just established, and \(\Omega_{\rm f}(h)=O(h)\) give

$$
\|k_h-k_0\|_{C^1}\le P_M(n)h.
\tag{19}
$$

Terms in the quartic remainder differentiated through a long output clock are smaller: their normalized coefficient is \(P(n)v^2\), and the largest clock derivative is \(P_M(n)h/v\). Their product is \(P_M(n)vh=o(h)\). Equation (19) proves the second rows of (12) and (13).

### Clock row

The slow phase has the exact representation

$$
\theta_h=\lambda_0\int_m^h\Omega(d)\,dd
+\arg_{\rm cw}V(h)
+\text{canonical endpoint correction}.
\tag{20}
$$

The integral is \(O(h^2)\). At fixed canonical source \(k_0\), (17) gives
\(\partial_{\iota_0}\log\lambda_0=O(P_M(n)\kappa)\); at fixed \(\iota_0\), its \(k_0\) derivative is bounded. Thus the leading phase columns have sizes \(P_M(n)\kappa h^2/v\) and \(P_M(n)h^2/v\). The renormalized actual derivative error is bounded by (9). Since \(\kappa\le h\) and \(\eta_n\le P_M(n)h^3/v\) for sufficiently large \(n\), this proves

$$
|C_{\theta\iota}|\le P_M(n)h^3/v,\qquad
|C_{\theta k}|\le P_M(n)h^2/v.
\tag{21}
$$

For the child clock, differentiate its exact integral, keeping the physical radial feedback. Its leading part on this backward tail is

$$
\beta_h=\beta_0-2\alpha\lambda_0(h-m)
-2\alpha\int_m^h(F-\lambda_0)\,dd
+\text{child remainder},
\tag{22}
$$

where \(F=a^2/(s-ra_t)>0\), so the leading coefficient is \(\lambda_0>0\) and the minus signs come from \(d=r_n-r\). The differentiated correction in (22) is bounded by \(P_M(n)h^2/v\): this is the same pointwise \(v(F-\lambda_0)=O_{C^1}(P_M(n)d)\) bound used in the batch-067 clock estimate. The remaining child term and the canonical endpoint correction are smaller. Consequently

$$
|C_{B\iota}|\le P_M(n)h^2/v,\qquad
|C_{Bk}|\le P_M(n)h/v.
\tag{23}
$$

Here the leading \(\iota_0\) derivative is only \(P_M(n)\kappa h/v\), while the correction in (22) is allowed the larger \(h^2/v\) bound. This is a derivative estimate for the actual child clock; it does not assert an unweighted approximation by a frozen affine clock.

For either phase source column, (17) makes the leading-speed contribution negligible. The actual transverse remainder has derivative \(O(\eta_n)\), while the child-clock correction is bounded by \(P_M(n)h^2/v\). This proves the bound for \(D\) in (14).

The chart corrections used above also satisfy these block estimates. At \(m\), their local derivatives have sizes at most
\(P_M(n)v^2L(m)\), \(P_M(n)[vm+v^2L(m)]\), and \(P_M(n)v\) in the action, slow-phase, and child-phase rows. At \(h\) the same formulas hold with \(m\) replaced by \(h\). Multiplying these by the just established source clock bounds gives terms smaller than the corresponding entries of (12)–(14); normalized action shifts in \(k\) have the same small size. This checks the endpoint corrections in the actual coordinates used for (11).

## Exact symplectic inverse

The section map is exactly symplectic for (2). Therefore

$$
D(F^{-1})=
\begin{pmatrix}
D^T&-\mathcal B^T\\
-C^T&A^T
\end{pmatrix},
\tag{24}
$$

with every block on the right evaluated at the actual preimage. No estimate of an inverse norm is required.

For example,

$$
\begin{aligned}
v\delta\theta_m
={}&A_{11}v\delta\theta_h+A_{21}v\delta B_h\\
&-vC_{11}\delta\iota_h-vC_{21}\delta k_h,
\end{aligned}
\tag{25}
$$

and

$$
\begin{aligned}
v\delta B_m
={}&A_{12}v\delta\theta_h+A_{22}v\delta B_h\\
&-vC_{12}\delta\iota_h-vC_{22}\delta k_h.
\end{aligned}
\tag{26}
$$

Using (3) and (14), the scalar terms in (25) are bounded by

$$
P_M(n)[h^3+h^2+E_n]N=o_n(1)N,
\tag{27}
$$

and those in (26) by

$$
P_M(n)[h^2+h+E_n/h]N=o_n(1)N.
\tag{28}
$$

The latter uses the distinct \(h^{-2}\) weight of \(\delta k_h\). Assigning the action's \(h^{-3}\) weight to both outer scalar rows would lose this conclusion.

The action rows of (24) are

$$
\begin{aligned}
v\delta\iota_m
={}&-\mathcal B_{11}v\delta\theta_h-\mathcal B_{21}v\delta B_h\\
&+vD_{11}\delta\iota_h+vD_{21}\delta k_h,\\
v\delta k_m
={}&-\mathcal B_{12}v\delta\theta_h-\mathcal B_{22}v\delta B_h\\
&+vD_{12}\delta\iota_h+vD_{22}\delta k_h.
\end{aligned}
\tag{29}
$$

All scalar terms on the right have bound

$$
P_M(n)(v+h^2)
\left(1+\frac{E_n}{h^3}+\frac{E_n}{h^2}\right)N
=o_n(1)N.
\tag{30}
$$

The strongest factors are \(E_n/h\) and \(vE_n/h^3\), both tending to zero. Equations (12)–(13) now imply the first three rows of (4), and also

$$
v\delta k_m=o_n(1)N.
\tag{31}
$$

Finally the inner-section energy derivatives give

$$
v\delta c_m
=O(m)\,v\delta\iota_m
+O(1)\,v\delta k_m
+O(P(n)v^2)\,[v\delta\theta_m+v\delta B_m].
\tag{32}
$$

Equations (4) for the first three rows and (31), followed by \(m=M\kappa\to0\), prove the last row of (4).

## Physical endpoint and both gain centers

It remains to undo the exact canonical section chart. The local first derivatives of its difference from the physical metric chart at \(m\) tend to zero, with bounds given after (23). Equations (4) and (31) imply

$$
v\bigl(
|\delta\iota_m|+|\delta k_m|
+|\delta\theta_m|+|\delta B_m|
\bigr)\le C_M N.
\tag{33}
$$

Multiplying the local coordinate errors by this bound proves that their weighted derivative errors are \(o_n(1)N\). This establishes the physical version of (4), including the original \(\beta\), on the intrinsic endpoint. Ordinary closeness of the charts was not used to assert an unproved weighted equivalence.

Write the exact target center coordinate as

$$
Z=\psi-\psi_0(x,q_{\rm phys}),
\tag{34}
$$

where \(x\) is normalized physical speed and \(q_{\rm phys}\) is the physical-action ratio used for the critical strip. The transverse angle and center use the same orientation. The exact endpoint-coordinate calculation gives, in the physical metric chart,

$$
Z_\vartheta=1+O(M^{-1}+n^{-1}),\qquad
Z_\beta=O(n^{-1}+M\kappa),\qquad
|Z_{\iota_{\rm met}}|\le C,\qquad
|Z_c|\le C(1+M^2).
\tag{35}
$$

Inserting the physical version of (4) yields

$$
\boxed{
v\delta Z_m
=\mathfrak a_{n,M}\,v\delta\vartheta_h+o_n(1)N,
\qquad
\mathfrak a_{n,M}=1+O(M^{-1})+o_n(1)>0.
}
\tag{36}
$$

The action-center term is a bounded coefficient times \(O(M^{-3})v\delta\vartheta_h\). The speed-center term tends to zero at fixed \(M\) by the last row of (4), even though its coefficient can grow like \(M^2\). The original-child term tends to zero because its coefficient in (35) does. Thus the actual target centering preserves the leading orientation.

The physical action itself has the phase micromotion

$$
J_{\rm phys}=I_{\rm met}h_{n,M}(\beta,\vartheta)
+O(I_{\rm met}^2/n^3),
$$

$$
(h_{n,M})_\vartheta=O(M^{-1}+n^{-1}),\qquad
(h_{n,M})_\beta=O(n^{-1}+M\kappa).
\tag{37}
$$

Consequently the weighted derivative of normalized physical action is
\(O(M^{-1})v\delta\vartheta_h+o_n(1)N\). It is not assigned the smaller \(O(M^{-3})\) metric-action bound.

At the source of a full return the other center is retained by the exact chain rule

$$
\delta Z_n
=(Z_n)_\vartheta\delta\vartheta_n
+(Z_n)_\beta\delta\beta_n
+(Z_n)_c\delta c_n
+(Z_n)_{\iota_{\rm met}}\delta\iota_{{\rm met},n}.
\tag{38}
$$

Its transverse coefficient has the same positive estimate as (35). The source center is not replaced by the target center or held constant when source scalars vary. The [return-assembly note](anisotropic-critical-return-assembly.md) uses the transported regular gain branch to control this source change and its base derivatives.

If both the source and target slow phases are given the opposite orientation, (36) keeps the same positive coefficient. This is the convention used when the leading bulk twist is written with positive sign.

## Scope

Equations (4)–(5) are an actual incoming-tail theorem for the entire tangent class supplied by the incoming bridge. Equation (36) is its actual target-center conversion. Together with the actual local window, outgoing tail, bridge, and bulk statements, these supply the final derivative block required by the return assembly.

The proof uses an exact canonical section chart and an exact symplectic inverse. It never assumes that the incoming ordinary scalar Jacobian is bounded, never freezes the original child clock, and does not convert metric action to physical action before estimating its amplified phase derivative. An infinite survivor conclusion additionally uses the compact strip and cone construction; it is not a conclusion of an isolated tail map.
